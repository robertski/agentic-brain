#!/usr/bin/env python3
"""Incremental Brain file patch planner. Python standard library only.

Plan files are advisory. Apply requires an explicit --approve flag and a
matching SHA-256 baseline for every targeted file.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

def digest(data):
    return hashlib.sha256(data).hexdigest()

def within(root, name):
    root = root.resolve()
    path = (root / name).resolve()
    if path == root or root not in path.parents:
        raise ValueError("Path outside workspace: " + name)
    if not path.is_file():
        raise ValueError("Not a file: " + name)
    return path

def unique_target(root, name, seen):
    path = within(root, name)
    stat = path.stat()
    key = (stat.st_dev, stat.st_ino) if stat.st_ino else path
    if key in seen:
        raise ValueError("Duplicate target: " + name)
    seen.add(key)
    return path

def plan(root, request):
    """Request: {changes:[{path, find, replace}], context:[optional paths]}."""
    changes = request.get("changes", [])
    if not changes:
        raise ValueError("No changes supplied")
    items = []
    seen = set()
    for change in changes:
        name, old, new = change["path"], change["find"], change["replace"]
        if not old or old == new:
            raise ValueError("Change requires distinct nonempty find/replace")
        path = unique_target(root, name, seen)
        raw = path.read_bytes()
        text = raw.decode("utf-8")
        count = text.count(old)
        if count != 1:
            raise ValueError(f"Expected exactly one match in {name}, found {count}")
        updated = text.replace(old, new, 1).encode("utf-8")
        items.append({"path": name, "before_sha256": digest(raw),
                      "after_sha256": digest(updated), "find": old,
                      "replace": new, "matches": count})
    return {"schema": 1, "status": "PROPOSED", "approval_required": True,
            "changes": items, "files_touched": len(items),
            "context_pointers": request.get("context", [])}

def replace_checked(path, original, output):
    """Stage a complete sibling file before replacing the current version."""
    temp = tempfile.NamedTemporaryFile(dir=path.parent, prefix=".brain-", delete=False)
    staged = Path(temp.name)
    try:
        with temp:
            temp.write(output)
            temp.flush()
            os.fsync(temp.fileno())
        if staged.read_bytes() != output:
            raise OSError("Staged file verification failed")
        if not os.access(path, os.W_OK) or path.stat().st_nlink > 1:
            raise ValueError("Expected a writable, unshared file: " + path.name)
        staged.chmod(path.stat().st_mode & 0o777)
        if path.read_bytes() != original:
            raise ValueError("Revision conflict: " + path.name)
        staged.replace(path)
    finally:
        staged.unlink(missing_ok=True)

def apply(root, document, approved=False):
    if not approved:
        raise ValueError("Explicit approval required")
    if document.get("schema") != 1 or document.get("status") != "PROPOSED":
        raise ValueError("Invalid plan")
    if not document.get("changes") or len(document["changes"]) != document.get("files_touched"):
        raise ValueError("Invalid change count")
    prepared = []
    seen = set()
    for item in document["changes"]:
        name = item["path"]
        path = unique_target(root, name, seen)
        raw = path.read_bytes()
        if digest(raw) != item["before_sha256"]:
            raise ValueError("Revision conflict: " + name)
        old, new = item["find"], item["replace"]
        current = raw.decode("utf-8")
        if current.count(old) != 1:
            raise ValueError("Content conflict: " + name)
        output = current.replace(old, new, 1).encode("utf-8")
        if digest(output) != item["after_sha256"]:
            raise ValueError("Plan integrity mismatch: " + name)
        prepared.append((path, raw, output))
    # Verify all targets before any write; this is not a transactional
    # filesystem commit. For multi-file production writes use a lock/adapter.
    written = []
    try:
        for path, original, output in prepared:
            replace_checked(path, original, output)
            written.append((path, original, output))
    except Exception:
        for path, original, output in reversed(written):
            replace_checked(path, output, original)
        raise
    return {"status": "APPLIED", "files_touched": len(written),
            "verified": all(digest(path.read_bytes()) == digest(out)
                            for path, _, out in prepared)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["plan", "apply"])
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--approve", action="store_true")
    args = parser.parse_args()
    if args.output and (args.output.exists() or args.output.is_symlink()):
        parser.error("Choose a new output file. Existing files are never replaced.")
    source = json.loads(args.input.read_text(encoding="utf-8"))
    result = plan(args.root, source) if args.mode == "plan" else apply(args.root, source, args.approve)
    encoded = json.dumps(result, indent=2, ensure_ascii=False)
    if args.output:
        with args.output.open("x", encoding="utf-8") as stream:
            stream.write(encoded + "\n")
    else:
        print(encoded)

if __name__ == "__main__":
    main()
