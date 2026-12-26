import json
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
from tools.incremental_patch import plan, apply

class IncrementalPatchTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "BIZSPEC INDEX").write_text("003 Example Domain\n", encoding="utf-8")
        (self.root / "003.md").write_text("Status: Draft\nRequirement A\n", encoding="utf-8")
        (self.root / "004.md").write_text("Unrelated and unchanged\n", encoding="utf-8")
        self.req = {"changes": [{"path": "003.md", "find": "Status: Draft", "replace": "Status: Proposed"}]}
    def tearDown(self):
        self.tmp.cleanup()
    def test_two_names_for_one_target(self):
        first = self.req["changes"][0]
        other = dict(first, path="./003.md", find="Requirement A", replace="Requirement B")
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            plan(self.root, {"changes": [first, other]})
        proposed = plan(self.root, self.req)
        proposed["changes"].extend(plan(self.root, {"changes": [other]})["changes"])
        proposed["files_touched"] = 2
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            apply(self.root, proposed, approved=True)
        self.assertIn("Draft", (self.root / "003.md").read_text())

    def test_report_cannot_overwrite_input_or_target(self):
        script = Path(__file__).resolve().parents[1] / "tools/incremental_patch.py"
        target = self.root / "003.md"
        source = self.root / "request.json"
        for mode in ("plan", "apply"):
            data = self.req if mode == "plan" else plan(self.root, self.req)
            source.write_text(json.dumps(data), encoding="utf-8")
            for out in (target, source):
                before = (source.read_bytes(), target.read_bytes())
                result = subprocess.run([sys.executable, "-B", script, mode, "--root",
                                         self.root, "--input", source, "--output", out,
                                         "--approve"], capture_output=True, timeout=10)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(before, (source.read_bytes(), target.read_bytes()))

    def test_empty_plan(self):
        proposed = plan(self.root, self.req)
        proposed["changes"].clear()
        with self.assertRaises(ValueError):
            apply(self.root, proposed, approved=True)

    def test_flush_failure_preserves_original(self):
        target = self.root / "003.md"
        original = target.read_bytes()
        proposed = plan(self.root, self.req)
        with patch("tools.incremental_patch.os.fsync", side_effect=OSError("disk full")):
            with self.assertRaisesRegex(OSError, "disk full"):
                apply(self.root, proposed, approved=True)
        self.assertEqual(target.read_bytes(), original)
        self.assertFalse(list(self.root.glob(".brain-*")))

    def test_edit_during_staging_is_preserved(self):
        target = self.root / "003.md"
        proposed = plan(self.root, self.req)
        with patch("tools.incremental_patch.os.fsync",
                   side_effect=lambda fd: target.write_bytes(b"another writer")):
            with self.assertRaisesRegex(ValueError, "Revision conflict"):
                apply(self.root, proposed, approved=True)
        self.assertEqual(target.read_bytes(), b"another writer")

    def test_failed_second_file_restores_first(self):
        target = self.root / "003.md"
        original = target.read_bytes()
        other = {"path": "004.md", "find": "Unrelated", "replace": "Related"}
        proposed = plan(self.root, {"changes": self.req["changes"] + [other]})
        with patch("tools.incremental_patch.os.fsync", side_effect=[None, OSError("stall"), None]):
            with self.assertRaisesRegex(OSError, "stall"):
                apply(self.root, proposed, approved=True)
        self.assertEqual(target.read_bytes(), original)
        self.assertIn("Unrelated", (self.root / "004.md").read_text())

    def test_plan_is_read_only_and_apply_is_scoped(self):
        untouched = (self.root / "004.md").read_bytes()
        proposed = plan(self.root, self.req)
        self.assertEqual(proposed["files_touched"], 1)
        self.assertIn("Draft", (self.root / "003.md").read_text())
        with self.assertRaisesRegex(ValueError, "approval"):
            apply(self.root, proposed)
        result = apply(self.root, proposed, approved=True)
        self.assertTrue(result["verified"])
        self.assertIn("Proposed", (self.root / "003.md").read_text())
        self.assertEqual(untouched, (self.root / "004.md").read_bytes())
    def test_revision_conflict_blocks_write(self):
        proposed = plan(self.root, self.req)
        (self.root / "003.md").write_text("Status: Draft\nChanged elsewhere\n")
        with self.assertRaisesRegex(ValueError, "Revision conflict"):
            apply(self.root, proposed, approved=True)
    def test_rejects_ambiguous_match(self):
        (self.root / "003.md").write_text("Draft Draft")
        with self.assertRaisesRegex(ValueError, "exactly one"):
            plan(self.root, {"changes":[{"path":"003.md","find":"Draft","replace":"Approved"}]})
    def test_rejects_path_escape(self):
        with self.assertRaisesRegex(ValueError, "outside workspace"):
            plan(self.root, {"changes":[{"path":"../secret","find":"x","replace":"y"}]})
    def test_all_targets_verified_before_write(self):
        (self.root / "004.md").write_text("Status: Draft\n")
        request={"changes":self.req["changes"]+[{"path":"004.md","find":"Draft","replace":"Approved"}]}
        proposed=plan(self.root, request)
        (self.root / "004.md").write_text("changed")
        with self.assertRaisesRegex(ValueError, "Revision conflict"):
            apply(self.root, proposed, approved=True)
        self.assertIn("Draft", (self.root / "003.md").read_text())

if __name__ == "__main__":
    unittest.main()
