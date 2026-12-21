import copy
import json
import unittest
from engine.work import TOOLS


def run(skill, **kw):
    _, example, fn = TOOLS[skill]
    return fn({**copy.deepcopy(example), **kw})


class TestWork(unittest.TestCase):
    def test_all(self):
        self.assertEqual(len(TOOLS), 22)
        for key, (_, sample, fn) in TOOLS.items():
            with self.subTest(key):
                orig = copy.deepcopy(sample)
                result = run(key)
                self.assertTrue(result)
                json.dumps(result, allow_nan=False)
                self.assertEqual(orig, sample)
                with self.assertRaises(ValueError):
                    fn({})

    def test_dependencies(self):
        self.assertEqual(run("asana-dependencies")["着手可能"], ["B"])
        result = run("asana-dependencies", 作業=[
            {"ID": "A", "完了": False, "前提": ["B"]}, {"ID": "B", "完了": False, "前提": ["A"]},
            {"ID": "C", "完了": False, "前提": ["X"]}])
        self.assertTrue(result["循環"])
        self.assertEqual(result["未登録"], ["X"])
        self.assertFalse(result["着手可能"])

    def test_risk(self):
        result = run("asana-risk")
        self.assertEqual(result["影響先"], ["B", "C"])

    def test_deadlines(self):
        result = run("asana-progress")
        self.assertEqual(result["超過"], ["A"])
        self.assertEqual(result["待ち"], ["B"])
        self.assertEqual(result["期限なし"], ["C"])

    def test_workload(self):
        result = run("asana-workload")
        self.assertEqual(result["担当別"]["甲"]["超過分"], 60)
        self.assertIn("_hold", result)

    def test_asana_forms(self):
        result = run("asana-intake", 緊急=True)
        self.assertIn("緊急", result["_hold"])
        self.assertIn("再現条件", str(result))

    def test_date(self):
        self.assertEqual(run("asana-project")["工程案"][0]["開始"], "2026-04-01")
        with self.assertRaises(ValueError):
            run("asana-task", 期限="2026-02-31")

    def test_week(self):
        self.assertEqual(run("asana-weekly")["期末未完了"], ["B", "C"])
        self.assertIn("_hold", run("asana-weekly", 期末=["B"]))

    def test_collaboration(self):
        self.assertEqual(len(run("collaboration-meeting-to-asana")["起票案"]), 1)
        self.assertEqual(len(run("collaboration-spec-to-asana")["対応表"]), 2)
        self.assertNotIn("除外例", str(run("collaboration-weekly-to-notion")))
        self.assertLess(str(run("collaboration-incident-to-notion")).index("検知"),
                        str(run("collaboration-incident-to-notion")).index("暫定復旧"))

    def test_research(self):
        self.assertEqual(run("research-compare")["比較対象ms"]["B"], 500)
        self.assertEqual(run("research-eol")["着手目安"], "2026-04-01")
        self.assertIn("_hold", run("research-evidence"))
        self.assertIn("翌朝", str(run("research-interview")))
        self.assertIn("_hold", run("research-plan"))
        self.assertIn("_hold", run("research-poc", 費用円=20000))

    def test_plans(self):
        self.assertEqual(run("brief")["決定"], ["仕様確認"])
        self.assertEqual(run("sprint-plan")["着手順"], ["A", "B"])
        self.assertEqual(run("vendor-review")["同条件総額円"]["甲"], 1300)
        self.assertEqual(run("dx-trial")["短縮分"], -5)
        for v in (True, -1, 0, "1"):
            with self.assertRaises(ValueError):
                run("dx-trial", 件数=v)

    def test_bad_graph_inputs(self):
        for pre in (["X", "X"], [None], [[]], [" "]):
            with self.assertRaises(ValueError):
                run("asana-dependencies", 作業=[{"ID": "A", "完了": False, "前提": pre}])

    def test_eol_extension(self):
        self.assertIn("_hold", run("research-eol", 延長契約済=True))
        extended = run("research-eol", 延長契約済=True, 延長終了="2026-06-01")
        self.assertEqual(extended["着手目安"], "2026-05-02")
        with self.assertRaises(ValueError):
            run("research-eol", 延長終了="2026-01-01")

    def test_confidential(self):
        result = run("collaboration-incident-to-notion", 原因="非掲載例", 確認済=False)
        self.assertNotIn("非掲載例", str(result))
        self.assertIn("_hold", result)
        with self.assertRaises(ValueError):
            run("collaboration-incident-to-notion", 記録=[
                {"ID": "1", "日付": "2026-01-01", "時刻": "24:01", "区分": "復旧", "事実": "記録"}])

    def test_trial_limits(self):
        r = run("research-poc", 最低回数=2, 上限ms=480, 費用円=10000)
        self.assertNotIn("_hold", r)
        self.assertIn("_hold", run("research-poc", 最低回数=3))
        self.assertIn("_hold", run("research-poc", 上限ms=479))

    def test_graph_cycle_does_not_hide_other_ready_tasks(self):
        r = run("asana-dependencies", 作業=[
            {"ID": "A", "完了": False, "前提": ["A"]}, {"ID": "B", "完了": True, "前提": []},
            {"ID": "C", "完了": False, "前提": ["B"]}])
        self.assertEqual(r["着手可能"], ["C"])
        self.assertIn("_hold", r)

    def test_first_day_is_valid(self):
        r = run("asana-project", 終了日="0001-01-05")
        self.assertEqual(r["工程案"][0]["開始"], "0001-01-01")

    def test_recurrence(self):
        key = "collaboration-incident-to-notion"
        rows = TOOLS[key][1]["記録"] + [
            {"ID": "3", "日付": "2026-04-05", "時刻": "11:00", "区分": "再発", "事実": "再び停止"}]
        result = run(key, 記録=rows, 確認済=True)
        self.assertIn("再発", result["_hold"])
        self.assertIn("_hold", run(key, 確認済=True, 次回確認="2026-04-04"))
        with self.assertRaises(ValueError):
            run(key, 確認済=True, 次回確認="2026-02-31")

    def test_missing_context_never_matches(self):
        for value in ("未定", "不明", "未確認", "unknown"):
            row = {"ID": "S", "版": value, "時点": value, "支持": True}
            result = run("research-evidence", 版=value, 時点=value, 資料=[row])
            self.assertFalse(result["支持"])
            self.assertIn("_hold", result)
