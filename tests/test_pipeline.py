"""Regression examples for read-only pipeline and operations tools."""
import json
import unittest
from copy import deepcopy

from engine.pipeline import TOOLS


def example(skill, **fields):
    _, data, fn = TOOLS[skill]
    return fn({**deepcopy(data), **fields})


class Tools(unittest.TestCase):
    def test_examples_are_pure_and_json(self):
        self.assertEqual(len(TOOLS), 18)
        for name, (_, data, func) in TOOLS.items():
            with self.subTest(name=name):
                before = deepcopy(data)
                result = func(data)
                self.assertEqual(before, data)
                self.assertTrue(result)
                self.assertEqual(json.loads(json.dumps(result, allow_nan=False)), result)
                self.assertEqual(func(data), result)
                with self.assertRaises(ValueError):
                    func({})

    def test_interval_offset(self):
        result = example("airflow-interval")
        self.assertEqual(result["区間時間"], 23)
        self.assertIn("重複", result["24時間固定時"])
        result = example("airflow-interval", 開始="2024-11-03T00:00-04:00", 終了="2024-11-04T00:00-05:00", 起動=None)
        self.assertIn("欠落", result["24時間固定時"])
        with self.assertRaises(ValueError):
            example("airflow-interval", 終了="2024-03-11T00:00")

    def test_dag(self):
        self.assertFalse(example("airflow-dag", 規則="all_success")["上流条件"])
        result = example("airflow-dag", 規則="all_done", 空き枠=0)
        self.assertTrue(result["上流条件"])
        self.assertEqual(result["不足枠"], 1)
        self.assertIn("_hold", result)

    def test_ranges(self):
        result = example("airflow-backfill")
        self.assertEqual(result["補完候補"], ["2026-01-02", "2026-01-04"])
        self.assertEqual(result["検算日"][-1], "2026-01-05")
        self.assertIn("_hold", example("airflow-backfill", 通常処理日=["2026-01-02"]))
        with self.assertRaises(ValueError):
            example("airflow-backfill", 終了日="3050-01-01")

    def test_retry(self):
        result = example("airflow-retry")
        self.assertIn("_hold", result)
        self.assertEqual(len(result["重複候補"]), 1)

    def test_reconstruction(self):
        result = example("debezium-events")
        self.assertEqual(result["現在値"], {"A": 12})
        self.assertEqual(result["再配信"], 1)
        events = deepcopy(TOOLS["debezium-events"][1]["記録"])
        events[1]["前"] = 0
        self.assertIn("_hold", example("debezium-events", 記録=events))
        events.pop()
        self.assertIn("_hold", example("debezium-events", 記録=events))

    def test_delete(self):
        result = example("debezium-delete")
        self.assertEqual(result["削除回数"], {"A": 1})
        self.assertEqual(result["値null件数"], 1)
        self.assertEqual(result["現在値"], {"A": 4})

    def test_snapshot(self):
        result = example("debezium-snapshot")
        self.assertEqual(result["比較時点の値"], {"A": 12})
        self.assertEqual(result["対象外の後続件数"], 1)
        self.assertIn("_hold", example("debezium-snapshot", 照合先={"A": 11}))

    def test_latency(self):
        self.assertEqual(example("debezium-latency")["全体秒"], 480)
        result = example("debezium-latency", 反映="2026-04-01T00:00+09:00")
        self.assertIn("_hold", result)
        self.assertLess(result["下流秒"], 0)

    def test_lag(self):
        result = example("kafka-lag")
        self.assertEqual(result["合計位置差"], 6)
        for value in (None, 0, 100):
            bad = [{"区画": 0, "先頭": 2, "末尾": 10, "コミット": value}]
            self.assertIn("_hold", example("kafka-lag", 位置=bad))
        for x in [False, 1.1, -1]:
            with self.assertRaises(ValueError):
                example("kafka-lag", 位置=[{"区画": x, "先頭": 2, "末尾": 10, "コミット": 4}])

    def test_order(self):
        result = example("kafka-ordering")
        self.assertIn("_hold", result)
        self.assertTrue(result["版逆転"])
        self.assertEqual(result["複数区画"], ["A"])

    def test_replay(self):
        result = example("kafka-replay")
        self.assertIn("_hold", result)
        self.assertEqual(result["対象キー"], ["A"])
        self.assertIn("_hold", example("kafka-replay", 保持開始=21))
        with self.assertRaises(ValueError):
            example("kafka-replay", 終了=10)

    def test_rebalance(self):
        result = example("kafka-rebalance")
        self.assertEqual(result["変更なしの位置差増分"], 45)
        self.assertEqual(result["担当変更の位置差増分"], 0)

    def test_capacity(self):
        self.assertEqual(example("capacity")["標準到達日数"], 20)
        self.assertIsNone(example("capacity", 日増GB=0)["標準到達日数"])
        self.assertEqual(example("capacity", 使用GB=800, 日増GB=-1)["標準到達日数"], 0)

    def test_plan(self):
        result = example("ops-plan")
        self.assertEqual(result["余裕分"], 15)
        self.assertIn("_hold", example("ops-plan", 復旧分=100))
        self.assertIn("帳票", result["影響候補"])

    def test_key_diff(self):
        result = example("runbook")
        self.assertEqual(result["欠落"], ["B"])
        self.assertIn("_hold", result)

    def test_incident(self):
        result = example("incident")
        self.assertEqual(result["発生"], "未確定")
        self.assertEqual(result["時系列"][0]["種別"], "最終正常")

    def test_ticket(self):
        self.assertEqual(example("ticket-triage")["仮順"][0]["事象"], "決算")
        with self.assertRaises(ValueError):
            example("ticket-triage", 問合せ=[{}])

    def test_kb(self):
        result = example("kb-article")
        self.assertIn("下書き", result)
        self.assertIn("_hold", example("kb-article", 対象版="v2"))
        self.assertIn("_hold", example("kb-article", 読者権限="管理者"))

    def test_incident_offsets_and_subseconds(self):
        rows = [{"時刻": "2026-04-01T09:00:00.500+09:00", "種別": "検知", "内容": "異常"},
                {"時刻": "2026-04-01T00:00Z", "種別": "最終正常", "内容": "正常"}]
        result = example("incident", 観測=rows)
        self.assertNotIn("_hold", result)
        self.assertEqual(result["時系列"][0]["原時刻"], "2026-04-01T00:00Z")
        self.assertIn("初報案", result)

    def test_duplicate_tombstone(self):
        data = deepcopy(TOOLS["debezium-delete"][1]["記録"][:3])
        data.append({**data[-1], "順序": 4})
        self.assertIn("_hold", example("debezium-delete", 記録=data))

    def test_interval_business_day(self):
        result = example("airflow-interval", 開始="2026-04-01T00:00+09:00", 終了="2026-04-02T00:00+09:00",
                         起動="2026-04-02T00:10+09:00")
        self.assertEqual(result["開始地の対象日候補"], "2026-04-01")
        self.assertEqual(result["終了から起動までの秒"], 600)

    def test_nonadjacent_repeated_version(self):
        events = [{"区画": 0, "位置": i, "キー": "A", "版": v} for i, v in enumerate([2, 1, 2])]
        result = example("kafka-ordering", 記録=events)
        self.assertEqual(result["版逆転"][0]["位置"], 1)
        self.assertEqual(result["同版"][0]["位置"], 2)
        self.assertEqual(result["同版"][0]["初出位置"], 0)

    def test_unobserved_assignment(self):
        groups = TOOLS["kafka-rebalance"][1]["区画別"]
        for i, absent in enumerate(("変更なし", "担当変更")):
            partial = example("kafka-rebalance", 区画別=[groups[i]])
            self.assertIsNone(partial[absent+"の位置差増分"])
            self.assertIn("_hold", partial)

    def test_retry_partial_confirmation(self):
        records = [{"番号": 1, "結果": "成功", "宛先": "A", "キー": "1", "書込": "確定"},
                   {"番号": 1, "結果": "失敗", "宛先": "B", "キー": "1", "書込": "未書込"}]
        result = example("airflow-retry", 試行=records)
        self.assertEqual(result["一部確定の試行"], [1])
        self.assertEqual(result["結果が矛盾する試行"], [1])
        self.assertIn("_hold", result)
        records[0]["結果"] = "失敗"
        result = example("airflow-retry", 試行=records)
        self.assertEqual(result["一部確定の試行"], [1])
        self.assertEqual(result["結果が矛盾する試行"], [])
        self.assertIn("_hold", result)
        for r in records:
            r.update(結果="成功", 書込="確定")
        self.assertNotIn("_hold", example("airflow-retry", 試行=records))
