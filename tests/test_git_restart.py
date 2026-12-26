"""Exercise the documented manual Git workflow without a network or a remote."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from uuid import uuid4


def git(folder, *args):
    return subprocess.check_output(
        ["git", "-c", "user.name=Workshop", "-c", "user.email=test@example.invalid",
         "-c", "commit.gpgSign=false", "-c", "core.autocrlf=false", *args],
        cwd=folder, text=True, stderr=subprocess.STDOUT, timeout=20).strip()


@unittest.skipUnless(shutil.which("git"), "Git is optional")
class GitRestart(unittest.TestCase):
    def test_clean_checkout_and_update(self):
        with tempfile.TemporaryDirectory() as tmp:
            source, reader = Path(tmp) / "My Brain", Path(tmp) / "New chat"
            shutil.copytree(Path(__file__).resolve().parents[1] / "starter", source)
            reader.mkdir()
            for folder in (source, reader):
                git(folder, "init", "-b", "main")
            git(source, "add", "--", "BRAIN.md", "CURRENT.md", "BIZSPEC_INDEX.md")
            current = source / "CURRENT.md"
            for marker in ("initial", uuid4().hex):
                if marker != "initial":
                    current.write_text(current.read_text(encoding="utf-8").replace(
                        "Checkpoint: initial", "Checkpoint: " + marker), encoding="utf-8")
                    git(source, "add", "--", "CURRENT.md")
                git(source, "commit", "-m", "Save workshop checkpoint")
                bundle = "../" + marker + ".bundle"
                git(source, "bundle", "create", bundle, "main")
                git(reader, "pull", "--ff-only", bundle, "main")
                self.assertEqual(git(reader, "rev-parse", "HEAD"), git(source, "rev-parse", "HEAD"))
                self.assertEqual(git(reader, "status", "--short"), "")
                self.assertEqual((reader / "CURRENT.md").read_bytes(), current.read_bytes())
                self.assertIn("Checkpoint: " + marker, git(reader, "show", "HEAD:CURRENT.md"))
