"""Offline acceptance checks for the three-file preview."""
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import uuid

ROOT = Path(__file__).resolve().parents[1]
START = ROOT / "starter"
FILES = {"BRAIN.md", "CURRENT.md", "BIZSPEC_INDEX.md"}


class StarterTests(unittest.TestCase):
    def test_starter(self):
        self.assertEqual({p.name for p in START.iterdir()}, FILES)
        data = {p.name: p.read_text(encoding="utf-8") for p in START.iterdir()}
        self.assertLessEqual(len(" ".join(data.values()).split()), 2000)
        self.assertIn("Read only by default", data["BRAIN.md"])
        self.assertEqual(data["CURRENT.md"].count("Checkpoint: initial"), 1)
        for phrase in ("five minutes", "Which example", "ten-minute exercise"):
            self.assertIn(phrase, data["CURRENT.md"])

    def test_first_prompts_match(self):
        readme, guide = [p.read_text(encoding="utf-8") for p in
                         (ROOT / "README.md", ROOT / "docs/getting-started.md")]
        pattern = r"```text\n(.*?)\n```"
        prompts = re.findall(pattern, readme, re.S)
        self.assertEqual(len(prompts), 2)
        self.assertEqual(prompts, re.findall(pattern, guide, re.S))

    def test_example_prompts_match(self):
        page = (ROOT / "docs/see-it-in-action.md").read_text(encoding="utf-8")
        prompts = {p.stem: p.read_text(encoding="utf-8") for p in (ROOT / "prompts").glob("*.md")}
        for name in ("checkpoint", "create-bizspec"):
            text = re.search(r"```text\n(.*?)\n```", prompts[name], re.S).group(1)
            self.assertIn(text.replace("[topic]", "online cake orders"), page)
        for name in ("create-handoff", "receive-handoff"):
            self.assertIn(prompts[name].split("\n", 1)[1].strip(), page)

    def test_restart(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "My Brain"
            shutil.copytree(START, folder)
            current = folder / "CURRENT.md"
            marker = uuid.uuid4().hex
            text = current.read_text(encoding="utf-8")
            current.write_text(text.replace("Checkpoint: initial",
                                            "Checkpoint: " + marker), encoding="utf-8")
            read = subprocess.check_output(
                [sys.executable, "-B", "-c",
                 "from pathlib import Path; print(Path('CURRENT.md').read_text(encoding='utf-8'))"],
                cwd=folder, text=True, timeout=15)
            self.assertIn(marker, read)
            self.assertIn("ten-minute exercise", read)
            self.assertNotIn(marker, (START / "CURRENT.md").read_text(encoding="utf-8"))

    def test_links(self):
        for directory in (ROOT, ROOT / "docs", ROOT / "prompts", ROOT / "templates",
                          ROOT / "starter", ROOT / "examples", ROOT / "adapters", ROOT / "tools"):
            files = directory.glob("*.md") if directory == ROOT else directory.rglob("*.md")
            for page in files:
                for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
                    if "://" in link:
                        continue
                    rel, _, anchor = link.partition("#")
                    dest = (page.parent / rel).resolve() if rel else page.resolve()
                    self.assertIn(ROOT, dest.parents)
                    self.assertTrue(dest.exists(), (page, link))
                    if anchor:
                        heads = re.findall(r"^#+\s+(.+)$", dest.read_text(encoding="utf-8"), re.M)
                        slugs = [re.sub(r"[^a-z0-9 -]", "", h.lower()).replace(" ", "-") for h in heads]
                        self.assertIn(anchor, slugs, (page, link))


if __name__ == "__main__":
    unittest.main()
