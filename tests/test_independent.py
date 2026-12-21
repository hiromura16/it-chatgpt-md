"""Independent end-to-end checks using synthetic records, without service access."""
import unittest

from engine.core import execute


class IndependentReview(unittest.TestCase):
    def test_unknown_is_not_a_version_identifier(self):
        payload = {"稼働ビルド": "不明", "配布改訂": "不明",
                   "候補": [{"ID": "A", "ビルド": "不明", "改訂": "不明"}]}
        result = execute("case-version", payload)
        self.assertIn(result["state"], ("INVALID", "HOLD"))
        self.assertFalse(result.get("result", {}).get("一致"))

    def test_duplicate_build_match_must_stop(self):
        payload = {"稼働ビルド": "B", "配布改訂": "R",
                   "候補": [{"ID": k, "ビルド": "B", "改訂": "R"} for k in ("A", "Z")]}
        self.assertEqual(execute("case-version", payload)["state"], "HOLD")

    def test_missing_response_is_not_permission_to_resend(self):
        payload = {"受信伝票あり": "不明", "一意対応": "はい", "二重処理防止": "はい",
                   "下流計上済み": "いいえ", "締め済み": "いいえ", "復旧可能": "はい"}
        report = execute("case-repair", payload)
        self.assertEqual(report["state"], "HOLD")
        self.assertIn("受信伝票あり", report["result"]["保留要因"])

    def test_short_budget_period_does_not_prorate_lump_sum(self):
        report = execute("budget", {"予算円": 10000, "初期費円": 1000, "一括年額円": 6000,
                                    "月単価円": 100, "数量": 2, "月数": 3})
        self.assertEqual(report["result"]["見込額円"], 7600)
        self.assertEqual(report["result"]["差額円"], -2400)

    def test_posting_has_evidence_in_chronological_order(self):
        stages = ["確定", "送信対象", "送信済", "受領", "業務処理", "伝票反映"]
        events = [[stage, f"E{i}"] for i, stage in enumerate(stages)]

        def status(rows):
            return execute("mes-posting", {"取引": "T1", "証跡": rows})["state"]

        self.assertEqual(status(events), "REVIEW")
        self.assertIn(status(events[::-1]), ("HOLD", "INVALID"))
        self.assertIn(status(events[:-1] + [["伝票反映", "不明"]]), ("HOLD", "INVALID"))

    def test_balanced_totals_cannot_hide_two_quantity_mismatches(self):
        payload = {"MES": [["X", "1", 1.1], ["X", "2", 1.2]],
                   "ERP": [["X", "2", 1.1], ["X", "1", 1.2]]}
        report = execute("erp-reconcile", payload)
        self.assertEqual(report["state"], "HOLD")
        self.assertEqual(report["result"]["分類数"]["値差"], 2)
        self.assertEqual(float(report["result"]["比較可能な差の計"]), 0)

    def test_python_path_open_mode_is_the_first_argument(self):
        source = 'from pathlib import Path\nPath("sample").open("w")\nopen("other", "r")'
        report = execute("reverse-python", {"ソース": source})
        calls = [r for r in report["result"]["呼出候補"] if r["呼出名"] == "open"]
        self.assertEqual([(r["行"], r["区分"]) for r in calls], [(2, "出力候補"), (3, "入力候補")])

    def test_ordered_identity_in_change_review(self):
        equivalent = execute("change-review", {"変更前": "n >= -1", "変更後": "n > -2"})
        self.assertEqual(equivalent["state"], "REVIEW")
        self.assertEqual(equivalent["result"]["真偽差"], [])
        self.assertEqual(execute("change-review", {"変更前": "n > 2", "変更後": "m > 2"})["state"], "HOLD")
