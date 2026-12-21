import copy
import json
import unittest
from engine import work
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

    def test_weekly_counts_needs_id_check(self):
        counts = {"期間": "第2週", "期首未完件数": 10, "追加件数": 5, "完了件数": 6,
                  "取消件数": 1, "再開件数": 2, "転入件数": 4, "転出件数": 3}
        result = work.weekly_counts(counts)
        self.assertEqual(result["増加件数"], 11)
        self.assertEqual(result["減少件数"], 10)
        self.assertEqual(result["期末未完件数"], 11)
        self.assertIn("ID", result["_hold"])
        self.assertEqual(work.weekly_counts({**counts, "完了件数": 17})["期末未完件数"], 0)
        for bad in (-1, 1.5, True, None, 18):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                work.weekly_counts({**counts, "完了件数": bad})

    def test_trial_without_quality_evidence(self):
        result = run("dx-trial", 品質確認済=None, 従来分=60)
        self.assertEqual(result["試行合計分"], 45)
        self.assertEqual(result["短縮分"], 15)
        self.assertIsNone(result["品質確認済"])
        self.assertIn("品質未確認", result["_hold"])
        with self.assertRaises(ValueError):
            run("dx-trial", 品質確認済=0)

    def test_plan_missing_scores(self):
        base = {"ID": "任意", "必須": False, "根拠あり": False, "確認先": "仕様"}
        rows = [{**base, "影響点": 10}, {**base, "ID": "地域", "必須": True},
                {**base, "ID": "互換", "必須": True, "影響点": 0}]
        result = run("research-plan", 論点=rows)
        self.assertEqual([r["論点"] for r in result["調査順"]], ["互換", "地域", "任意"])
        self.assertEqual(result["判断に必要な未収集項目"], ["互換", "地域"])
        self.assertEqual(result["未採点"], ["地域"])
        self.assertIn("_hold", run("research-plan", 論点=[base]))
        self.assertNotIn("未採点", run("research-plan"))
        for bad in ({**base, "影響点": None}, {**base, "影響点": False}, {"ID": "不足"}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                run("research-plan", 論点=[bad])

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

    def test_poc_rate_requires_both_conditions(self):
        data = {"試行数": 100, "成功数": 99, "成功率下限％": 99, "失敗件数上限未満": 1}
        result = work.poc_rate(data)
        self.assertEqual(result["成功率％"], 99)
        self.assertEqual(result["失敗件数"], 1)
        self.assertTrue(result["成功率合格"])
        self.assertFalse(result["失敗件数合格"])
        self.assertFalse(result["総合合格"])
        self.assertIn("_hold", result)
        passed = work.poc_rate({**data, "失敗件数上限未満": 2})
        self.assertTrue(passed["総合合格"])
        self.assertNotIn("_hold", passed)
        # 表示用に丸めると99%になる場合も、合否は元の分子と分母で判定する。
        below = work.poc_rate({**data, "試行数": 9999, "成功数": 9899, "失敗件数上限未満": 101})
        self.assertTrue(below["失敗件数合格"])
        self.assertFalse(below["成功率合格"])
        self.assertFalse(below["総合合格"])
        self.assertIn("_hold", below)

    def test_poc_percentile_needs_measurement(self):
        data = {"平均ms": 1000, "実測p95ms": None, "p95上限ms": 2000}
        result = work.poc_percentile(data)
        self.assertIsNone(result["p95合格"])
        self.assertIn("平均", result["_hold"])
        passed = work.poc_percentile({**data, "実測p95ms": 2000})
        self.assertTrue(passed["p95合格"])
        self.assertNotIn("_hold", passed)
        failed = work.poc_percentile({**data, "実測p95ms": 2001})
        self.assertFalse(failed["p95合格"])
        self.assertIn("_hold", failed)

    def test_poc_invalid_values(self):
        rate = {"試行数": 1, "成功数": 1, "成功率下限％": 100, "失敗件数上限未満": 1}
        for bad in ({"試行数": 0, "成功数": 0}, {"成功数": 2}, {"成功数": True},
                    {"成功率下限％": 101}, {"失敗件数上限未満": 0}, {"余分": 1}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                work.poc_rate({**rate, **bad})
        times = {"平均ms": 3, "実測p95ms": None, "p95上限ms": 5}
        for bad in ({"平均ms": -1}, {"実測p95ms": False}, {"実測p95ms": "5"}, {"p95上限ms": None}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                work.poc_percentile({**times, **bad})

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
