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
        for prompt in prompts:
            self.assertIn(prompt, re.findall(pattern, guide, re.S))

    def test_short_prompts_have_rules(self):
        """Short prompts only work when BRAIN.md carries the matching rules."""
        rules = (START / "BRAIN.md").read_text(encoding="utf-8")
        for heading in ("Start a chat", "Save a checkpoint", "Create a BizSpec", "File my documents", "Give me advice",
                        "Hand work to another assistant"):
            self.assertIn("## " + heading + "\n", rules)
        self.assertIn("- Auto-file my documents: off\n", rules)
        for rule in ("Wait for my approval", "Reopen it and confirm", "Never say something is saved"):
            self.assertIn(rule, rules)

    def test_personalized_example_keeps_rules(self):
        """The sample adds personal sections; the starter rules stay word for word."""
        rules = (START / "BRAIN.md").read_text(encoding="utf-8")
        sample = (ROOT / "examples/personalized-brain.md").read_text(encoding="utf-8")
        self.assertIn(rules[rules.index("## Start a chat"):].strip(), sample)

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
