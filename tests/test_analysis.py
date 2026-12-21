"""Local calculations using synthetic data only."""
from copy import deepcopy
import json
import unittest
from engine.analysis import TOOLS


def calculate(skill, **patch):
    _, sample, fn = TOOLS[skill]
    return fn({**sample, **patch})


class DataTests(unittest.TestCase):
    def test_fixtures(self):
        expected = {
            'analytics-profile': ('重複キー数', 1),
            'analytics-outliers': ('範囲外行', [4]),
            'analytics-weighted': ('統合率％', 19),
            'analytics-cohort': ('構成固定差pt', 0),
            'analytics-trend': ('日平均差', 0),
            'dashboard': ('未算出行', [2]),
            'data-check': ('計算値', 9),
            'sql-joins': ('内部結合行数', 6),
            'sql-latest': ('採用行', [3]),
            'sql-nulls': ('NOT IN', ['偽', '不明', '不明']),
            'sql-plan': ('最大絶対差行', 2),
            'sql-review': ('対象行', [1, 3]),
            'bigquery-cost': ('月額概算', 12.5),
            'bigquery-jobs': ('待機秒', 120),
            'bigquery-partition': ('UTC区画数', 2),
            'bigquery-unnest': ('直積行数', 6),
            'spark-skew': ('最長時間行', 3),
            'spark-shuffle': ('総転送MB', 300),
            'spark-stream': ('境界より前', [1]),
            'spark-files': ('平均MB', 0.1),
            'lakehouse-layers': ('重複候補数', 1),
            'lakehouse-schema': ('型変更', ['金額']),
            'lakehouse-snapshot': ('更新', ['B']),
            'lakehouse-retention': ('履歴不足日数', 5),
        }
        self.assertEqual(TOOLS.keys(), expected.keys())
        for k, (field, value) in expected.items():
            with self.subTest(k=k):
                _, sample, fn = TOOLS[k]
                before = deepcopy(sample)
                out = fn(sample)
                self.assertEqual(before, sample)
                self.assertEqual(out[field], value)
                json.dumps(out, allow_nan=False)
                with self.assertRaises(ValueError):
                    fn({})

    def test_null_join(self):
        result = calculate('sql-joins', 左=[None, 'A'], 右=[None])
        self.assertEqual(result['内部結合行数'], 0)
        self.assertEqual(result['左外部結合行数'], 2)
        self.assertEqual(calculate('sql-nulls', 内側=[])['NOT IN'], ['真'] * 3)
        result = calculate('sql-latest', 履歴=[['A', 8, 1, False], ['A', 8, 1, True]])
        self.assertIn('_hold', result)
        self.assertEqual(result['採用行'], [])

    def test_invalid_and_zero(self):
        for n in [False, -1, 1.5, '3', float('nan')]:
            with self.assertRaises(ValueError):
                calculate('bigquery-cost', 月回数=n)
        self.assertIn('_hold', calculate('analytics-weighted', 排他確認=False))
        self.assertIn('_hold', calculate('analytics-trend', 稼働日=[0, 1]))
        self.assertIn('_hold', calculate('spark-skew', 秒とMB=[[0, 3], [0, 3], [4, 5]]))

    def test_boundaries(self):
        self.assertEqual(calculate('bigquery-partition', 始端='2024-03-10T00:00-05:00',
                                   終端='2024-03-11T00:00-04:00')['実時間'], 23)
        with self.assertRaises(ValueError):
            calculate('bigquery-partition', 始端='2024-05-01T00:00')
        self.assertEqual(calculate('bigquery-unnest', 配列長=[[0, 2], [1, 3]])['左展開行数'], 5)
        self.assertIn('_hold', calculate('bigquery-cost', 方式='容量'))
        self.assertIn('_hold', calculate('lakehouse-layers', 業務キーと版と値=[['X', 1, 7], ['X', 1, 9]]))
        self.assertIn('_hold', calculate('analytics-outliers', 観測=[1000000]))

    def test_snapshot_deltas(self):
        change = calculate("lakehouse-snapshot")
        self.assertEqual(change["増減内訳"], {"追加": 4, "消失": -1, "更新": 1})
        self.assertEqual(sum(change["増減内訳"].values()), change["合計差"])
        self.assertEqual(calculate("lakehouse-snapshot", 旧版={})["追加"], ["B", "C"])
        self.assertIn("_hold", calculate("lakehouse-snapshot", 同一条件=False))

    def test_counterexamples(self):
        self.assertEqual(calculate("analytics-weighted")["単純平均％"], 55)
        self.assertEqual(calculate("bigquery-partition", 始端="2024-04-01T00:00Z",
                                   終端="2024-04-02T00:00Z")["UTC区画数"], 1)
        self.assertIn("_hold", calculate("sql-review", 抽出=["A", "A", "C"]))
        self.assertIn("_hold", calculate("sql-review", 復旧確認=False))
        with self.assertRaises(ValueError):
            calculate("bigquery-unnest", 配列長=[[1, 2], [1]])
        with self.assertRaises(ValueError):
            calculate("analytics-weighted", 内数と総数=[[11, 10]])
        with self.assertRaises(ValueError):
            calculate("spark-skew", 秒とMB=[[1e-320, 1], [1e-320, 1], [10, 3]])

    def test_timestamp_never_rounds_partition_boundary(self):
        for value in ("2026-03-02T00:00+09:60", "2026-03-02T00:00:00.0000009Z",
                      "2026-03-02T00:00.5Z", "2026-03-02T00:00+24:00"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                calculate("bigquery-partition", 終端=value)
        value = calculate("bigquery-partition", 始端="2026-03-01T00:00Z",
                          終端="2026-03-02T00:00:00.000001Z")
        self.assertEqual(value["UTC区画数"], 2)

    def test_time_peak_and_volume_peak_can_differ(self):
        separate = calculate("spark-skew", 秒とMB=[[30,2],[10,100],[5,1]])
        self.assertIn("_hold", separate)
        self.assertEqual(separate["最大入力行一覧"], [2])
        self.assertEqual(separate["最大入力倍率"], 50)
        tied = calculate("spark-skew", 秒とMB=[[30,2],[30,100],[5,1]])
        self.assertNotIn("_hold", tied)
        self.assertEqual(tied["最長時間行一覧"], [1, 2])
