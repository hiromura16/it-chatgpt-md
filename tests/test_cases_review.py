"""Independent checks for dependency gates, invalidation, retries and output scope."""
import unittest
from copy import deepcopy
from unittest.mock import patch

from engine import cases
from engine.core import load


def by_id(rows):
    return {row["id"]: row for row in rows}


class CaseReview(unittest.TestCase):
    def test_branching_dependencies_in_reverse_order(self):
        a, b = cases.new_plan("estimate")
        c = {**deepcopy(a), "id": "terms"}
        d = {**deepcopy(a), "id": "decision", "after": ["benefit", "terms"]}
        plan = [d, c, b, a]
        current = cases.advance(plan, [])
        for name in ("estimate", "benefit"):
            current = cases.advance(plan, current, accept=name)
        self.assertEqual(by_id(current)["decision"]["state"], "WAIT")
        current = cases.advance(plan, current, accept="terms")
        self.assertEqual(by_id(current)["decision"]["state"], "REVIEW")
        current = cases.advance(plan, current, accept="decision")
        # An independent branch keeps its review when another source changes.
        a["source"] = "架空資料@estimate#2"
        rows = by_id(cases.advance(plan, current))
        self.assertEqual(rows["terms"]["state"], "REVIEWED")
        self.assertEqual(rows["estimate"]["state"], "REVIEW")
        for key in ("benefit", "decision"):
            self.assertEqual(rows[key]["state"], "WAIT")
            self.assertNotIn("result", rows[key])

    def test_reference_must_be_a_direct_dependency(self):
        plan = cases.new_plan("estimate")
        plan[1]["after"] = []
        rows = cases.advance(plan, [])
        rows = cases.advance(plan, rows, accept="estimate")
        self.assertEqual(rows[1]["state"], "INVALID")
        plan[1]["after"] = ["estimate"]
        plan[1]["input"]["支払額円"]["key"] = "存在しない項目"
        fresh = cases.advance(plan, [])
        self.assertEqual(cases.advance(plan, fresh, accept="estimate")[1]["state"], "INVALID")

    def test_duplicate_and_unknown_dependencies(self):
        for deps in (["missing"], ["estimate", "estimate"], ["benefit"]):
            plan = cases.new_plan("estimate")
            plan[1]["after"] = deps
            with self.subTest(deps=deps), self.assertRaises(ValueError):
                cases.advance(plan, [])

    def test_key_order_is_not_a_new_attempt(self):
        plan = cases.new_plan("budget")
        plan[0]["input"]["月数"] = 0
        first = cases.advance(plan, [])
        plan[0]["input"] = dict(reversed(plan[0]["input"].items()))
        again = cases.advance(plan, first)
        self.assertEqual(again[0]["attempts"], 1)
        self.assertEqual(again[0]["state"], "INVALID")

    def test_no_seventh_evaluation(self):
        plan = cases.new_plan("budget")
        rows = []
        for qty in range(1, 7):
            plan[0]["input"]["数量"] = qty
            rows = cases.advance(plan, rows)
        self.assertEqual(rows[0]["attempts"], 6)
        plan[0]["input"]["数量"] = 7
        with patch.object(cases, "evaluate", wraps=cases.evaluate) as evaluate:
            rows = cases.advance(plan, rows)
            evaluate.assert_not_called()
        self.assertEqual(rows[0]["state"], "STOP")

    def test_scope_stop_does_not_publish_source_or_input(self):
        plan = cases.new_plan("budget")
        plan[0].update(allowed=False, source="公開対象外の資料名", input={"未許可入力": True})
        with patch.object(cases, "evaluate", wraps=cases.evaluate) as evaluate:
            rows = cases.advance(plan, [])
            evaluate.assert_not_called()
        self.assertEqual(rows[0]["state"], "STOP_SCOPE")
        for value in ("公開対象外の資料名", "未許可入力"):
            self.assertNotIn(value, cases.report(rows))

    def test_invalid_and_oversized_inputs(self):
        for raw in (b'\xff', b'{"a":"\\ud800"}', b'{"d":{"k":1,"k":1}}',
                    "[" * 25 + "0" + "]" * 25, '["a"' + ',"a"' * 2000 + "]",
                    '"'+("大" * 32769)+'"', '{"a":1}' + ' ' * 1048576):
            with self.subTest(size=len(raw)), self.assertRaises(ValueError):
                load(raw)
