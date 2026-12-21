"""説明中のデータをそのまま実行し、古くなった使用例を検出する。"""
import re
import unittest
from urllib.parse import unquote

from engine.core import ROOT, SKILLS, TOOLS, load, execute


class Guides(unittest.TestCase):
    def test_examples_and_expected_results(self):
        readme = (ROOT/"README.md").read_text(encoding="utf-8")
        for key, (title, sample, _) in TOOLS.items():
            with self.subTest(skill=key):
                manual = (ROOT/"manuals"/(key+".md")).read_text(encoding="utf-8")
                skill = (SKILLS/key/"SKILL.md").read_text(encoding="utf-8")
                self.assertIn(f"](manuals/{key}.md)", readme)
                self.assertIn(title, manual)
                self.assertIn(f"run.py run {key} - --json", skill)
                output, data = re.findall(r"```json\n(.*?)\n```",manual,re.S)
                self.assertEqual(load(data),sample)
                self.assertIn(data,skill)
                actual = execute(key,load(data))
                self.assertEqual(actual["result"],load(output))
                self.assertIn("（" + actual["state"] + "）",manual)

    def test_relative_links(self):
        for directory in (ROOT, ROOT/"docs", ROOT/"manuals"):
            for path in directory.glob("*.md"):
                body = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
                for dest in re.findall(r"\]\(([^ )]+)\)",body):
                    if "://" in dest or dest.startswith("#"):
                        continue
                    with self.subTest(file=path.name, dest=dest):
                        target = path.parent/unquote(dest.split("#")[0])
                        self.assertTrue(target.is_file())
