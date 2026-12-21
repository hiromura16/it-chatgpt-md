"""配布物から独立して起動できることと、対象外資料が混ざらないことを確認。"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from engine.core import ROOT, TOOLS


class BundleTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.base = Path(scratch.name)
        self.repo = self.base / "kit"
        self.market = self.repo / ".work/marketplace"
        self.plugin = self.market / "plugins/work-kit"
        self.repo.mkdir()
        for name in ("bundle.py", "run.py"):
            shutil.copyfile(ROOT / name, self.repo / name)
        self.sources = {"run.py"}
        for name, folder in {
            "engine": "__init__.py analysis.py business.py cases.py core.py desk.py development.py factory.py flow.py notion.py pipeline.py work.py",
            "examples": "Import.cs L1.md author.json case.md catalog.csv erp.csv flow.json mes.csv transfer.md",
        }.items():
            (self.repo / name).mkdir()
            for file in folder.split():
                relative = f"{name}/{file}"
                self.sources.add(relative)
                shutil.copyfile(ROOT / relative, self.repo / relative)
        for key in TOOLS:
            relative = f"skills/{key}/SKILL.md"
            path = self.repo / ".agents" / relative
            path.parent.mkdir(parents=True)
            shutil.copyfile(ROOT / ".agents" / relative, path)
            self.sources.add(relative)

    def invoke(self, *args, success=True):
        result = subprocess.run([sys.executable, "-B", *args], cwd=self.repo,
                                capture_output=True, encoding="utf-8", timeout=20)
        self.assertEqual(result.returncode, 0 if success else 2, result.stderr)
        return result.stdout

    def test_exact_bundle_and_cli(self):
        for relative in (".work/input.json", "engine/untracked.py", "examples/confidential.csv",
                         ".agents/skills/budget/report.md", ".agents/skills/extra/SKILL.md"):
            file = self.repo / relative
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text("private-canary", encoding="utf-8")
        with (self.repo / ".agents/skills/budget/SKILL.md").open("a", encoding="utf-8") as out:
            out.write("\npython -B ../../../run.py demo budget\n")
        self.invoke("bundle.py")
        marketplace = ".agents/plugins/marketplace.json"
        expected = {f"plugins/work-kit/{p}" for p in self.sources | {"plugin.json"}}
        expected.add(marketplace)
        self.assertEqual(len(TOOLS), 137)
        self.assertEqual({p.relative_to(self.market).as_posix()
                          for p in self.market.rglob("*") if p.is_file()}, expected)
        self.assertNotIn("private-canary", "".join((self.market/p).read_text(encoding="utf-8") for p in expected))
        manifest = json.loads((self.plugin / "plugin.json").read_bytes())
        store = json.loads((self.market / marketplace).read_bytes())
        self.assertEqual(manifest["$schema"], "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json")
        self.assertEqual(manifest["name"], "work-kit")
        self.assertEqual(len(store["plugins"]), 1)
        plugin = store["plugins"][0]
        self.assertEqual(plugin["name"], manifest["name"])
        self.assertEqual(plugin["source"], {"source": "local", "path": "./plugins/work-kit"})
        budget = (self.plugin / "skills/budget/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("python -B ../../run.py demo budget", budget)
        self.assertNotIn("../../../run.py", budget)
        listing = self.invoke(self.plugin/"run.py", "list")
        self.assertEqual({line.split()[0] for line in listing.splitlines()}, set(TOOLS))
        demo = json.loads(self.invoke(self.plugin/"run.py", "demo", "budget", "--json"))
        self.assertEqual(demo["id"], "budget")
        self.assertIn(demo["state"], ("HOLD", "REVIEW"))
        self.assertIn("budget", self.invoke(self.plugin/"run.py", "demo", "budget"))
        existing = self.plugin / "plugin.json"
        existing.write_text("keep", encoding="utf-8")
        self.invoke("bundle.py", success=False)
        self.assertEqual(existing.read_text(encoding="utf-8"), "keep")

    def test_reject_mismatched_skill_before_publication(self):
        (self.repo / ".agents/skills/budget/SKILL.md").write_text("---\nname: wrong\n---", encoding="utf-8")
        self.invoke("bundle.py", success=False)
        self.assertFalse(self.market.exists())

    def test_reject_links(self):
        for relative in (".work", "examples/author.json", "engine", ".agents/skills/budget"):
            path = self.repo / relative
            moved = self.base / path.name
            if path.exists():
                path.rename(moved)
            else:
                moved.mkdir()
            try:
                path.symlink_to(moved, target_is_directory=moved.is_dir())
            except (OSError, NotImplementedError):
                self.skipTest("この環境ではリンクを作成できません")
            self.invoke("bundle.py", success=False)
            self.assertFalse(self.market.exists())
            path.unlink()
            moved.rename(path)
