import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]


class CLI(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.cwd = Path(tmp.name)

    def command(self, *args, code=0, data=""):
        c = subprocess.run([sys.executable, "-B", str(ROOT/"run.py"), *args], cwd=self.cwd,
                           input=data, capture_output=True, encoding="utf-8")
        self.assertEqual(c.returncode, code, c.stderr)
        return c.stdout

    def test_run(self):
        data = self.command("sample","budget")
        self.assertEqual(json.loads(self.command("run","budget","-","--json",data=data))["result"]["差額円"],24000)
        self.assertIn("INVALID", self.command("run","budget","-","--json",data="{}",code=2))
        self.assertIn("HOLD",self.command("demo","case-repair"))
        self.assertIn("budget",self.command("list","予算"))
        self.assertIn("24000",self.command(data="budget\n"))

    def test_roundtrip(self):
        path = self.cwd/".work/trial"
        self.command("init","trial","estimate")
        self.command("init","trial","estimate",code=2)
        self.command("accept","trial","estimate")
        self.assertIn("324000",(path/"report.md").read_text(encoding="utf-8"))
        plan = json.loads((path/"plan.json").read_text(encoding="utf-8"))
        plan[0]["input"]["月数"] = 1
        (path/"plan.json").write_text(json.dumps(plan),encoding="utf-8")
        self.command("accept","trial","benefit",code=2)
        self.assertIn("WAIT", self.command("resume","trial"))
        self.assertNotIn("324000",(path/"report.md").read_text(encoding="utf-8"))
        self.command("init","../bad","budget",code=2)

    def test_output(self):
        self.command("sample","budget","--out",".work/input.json")
        self.command("sample","budget","--out",".work/input.json",code=2)
        self.assertIn("324000",self.command("run","budget",".work/input.json"))


    def test_unwritable_report_blocks_accept(self):
        self.command("init","trial","estimate")
        path = self.cwd/".work/trial"
        old = (path/"state.json").read_bytes()
        (path/"report.md").rename(path/"backup.md")
        (path/"report.md").mkdir()
        self.command("accept","trial","estimate",code=2)
        self.assertEqual((path/"state.json").read_bytes(),old)

    def test_redact(self):
        payload = json.loads(self.command("sample","brief"))
        payload["議題"] = "パスワード=TEST-GUARD-ONLY"
        result = self.command("run","brief","-","--json",data=json.dumps(payload),code=2)
        self.assertNotIn("TEST-GUARD",result)
