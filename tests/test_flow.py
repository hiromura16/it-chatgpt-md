"""Offline tests for the one-case evidence graph and its JSON interface."""
import json
import runpy
import subprocess
import sys
import unittest
from itertools import permutations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "engine" / "flow.py"
EXAMPLE = ROOT / "examples" / "flow.json"
decide = runpy.run_path(str(SCRIPT))["decide"]


def node(key, status="ok"):
    return dict(id=key, status=status, source="R1", version="2.0", line="1")


def edge(src, dst, status="verified"):
    return dict(src=src, dst=dst, status=status, source="F1", version="2.0", line="1")


def graph():
    return dict(approved=True, focus="receive", attempts=[],
                nodes=[node("send"), node("receive", "error"), node("post", "missing")],
                edges=[edge("send", "receive"), edge("receive", "post")])


def attempt(tactic, result="failed"):
    return dict(tactic=tactic, result=result)


class FlowTests(unittest.TestCase):
    def cli(self, raw, valid=True):
        proc = subprocess.run([sys.executable, "-I", "-B", str(SCRIPT)],
                              input=raw, capture_output=True, timeout=5)
        self.assertEqual(proc.returncode, 0 if valid else 2, proc.stderr)
        self.assertFalse(proc.stderr)
        result = json.loads(proc.stdout.decode("utf-8"))
        if not valid:
            self.assertEqual(result, {"state": "INVALID"})
        return result

    def test_shipped_case_prioritizes_mismatch_over_unknown(self):
        result = self.cli(EXAMPLE.read_bytes())
        self.assertEqual(result["state"], "HOLD_CONFLICT")
        self.assertIn("receive->posting", result["conflicts"])
        self.assertIn("posting", result["unresolved"])
        self.assertNotIn("posting", result["downstream_from_focus"])
        self.assertEqual(result["upstream_from_focus"], {"send": ["receive", "send"]})

    def test_no_approval_no_observation_or_echo(self):
        result = decide(dict(graph(), approved=False))
        self.assertEqual(result["state"], "STOP_SCOPE")
        self.assertEqual(set(result), {"state", "action"})
        for value in (0, 1, None, "yes", "false"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                decide(dict(graph(), approved=value))

    def test_complete_case_marks_only_transition_from_ok(self):
        result = decide(graph())
        self.assertEqual(result["state"], "REVIEW")
        self.assertEqual(result["candidate_boundaries"], [["send", "receive"]])
        self.assertEqual(result["downstream_from_focus"], {"post": ["receive", "post"]})
        self.assertEqual(result["remaining"], 6)

    def test_missing_is_observation_unknown_is_not(self):
        d = graph()
        d["nodes"][1]["status"] = "ok"
        self.assertEqual(decide(d)["candidate_boundaries"], [["receive", "post"]])
        d["nodes"][2]["status"] = "unknown"
        result = decide(d)
        self.assertEqual(result["state"], "NEED_SOURCE")
        self.assertFalse(result["candidate_boundaries"])

    def test_no_confirmed_transition(self):
        for status in ("ok", "error", "missing"):
            with self.subTest(status=status):
                d = graph()
                for n in d["nodes"]:
                    n["status"] = status
                self.assertEqual(decide(d)["state"], "CHECK_PATH")
        d = dict(graph(), nodes=[node("receive", "error")], edges=[])
        self.assertEqual(decide(d)["state"], "CHECK_PATH")

    def test_conflict_is_not_a_verified_connection(self):
        for status in ("conflict", "mismatch", "unknown"):
            with self.subTest(status=status):
                d = graph()
                d["edges"][0]["status"] = status
                result = decide(d)
                expected = "NEED_SOURCE" if status == "unknown" else "HOLD_CONFLICT"
                self.assertEqual(result["state"], expected)
                self.assertNotIn("send", result["upstream_from_focus"])
                self.assertFalse(result["candidate_boundaries"])

    def test_conflicting_node_with_other_evidence(self):
        d = graph()
        d["nodes"][0]["status"] = "conflict"
        result = decide(d)
        self.assertEqual(result["state"], "HOLD_CONFLICT")
        self.assertIn("send", result["conflicts"])
        self.assertFalse(result["candidate_boundaries"])

    def test_source_version_and_line_required_for_boundary(self):
        for key in ("nodes", "edges"):
            for field, value in (("line", "0"), ("line", "01"), ("line", "100000000"),
                                 ("line", "unknown"), ("version", "unknown"),
                                 ("source", "unknown"), ("source", "UNKNOWN"),
                                 ("version", "Unknown")):
                with self.subTest(key=key, field=field, value=value):
                    d = graph()
                    d[key][0][field] = value
                    result = decide(d)
                    self.assertEqual(result["state"], "NEED_SOURCE")
                    self.assertFalse(result["candidate_boundaries"])
                    if key == "edges":
                        self.assertNotIn("send", result["upstream_from_focus"])

    def test_unrelated_failure_is_not_a_boundary_for_focus(self):
        d = graph()
        d["nodes"] += [node("other"), node("failed", "error")]
        d["edges"].append(edge("other", "failed"))
        result = decide(d)
        self.assertEqual(result["state"], "CHECK_PATH")
        self.assertEqual(result["outside_paths"], ["failed", "other"])
        self.assertNotIn(["other", "failed"], result["candidate_boundaries"])

    def test_cycle_converges_and_shortest_path_is_stable(self):
        d = dict(graph(), focus="A", nodes=[node(k) for k in "ABCD"])
        branches = [edge("A", "C"), edge("C", "D"), edge("A", "B"), edge("B", "D")]
        for order in permutations(branches):
            result = decide(dict(d, edges=list(order) + [edge("D", "A")]))
            self.assertEqual(result["downstream_from_focus"]["D"], ["A", "B", "D"])
            self.assertEqual(result["upstream_from_focus"]["D"], ["A", "D"])
            self.assertNotIn("A", result["downstream_from_focus"])
            self.assertNotIn("A", result["upstream_from_focus"])

    def test_two_failures_of_same_tactic_are_enough(self):
        d = dict(graph(), attempts=[attempt("Search"), attempt("trace", "progress")])
        self.assertEqual(decide(d)["state"], "REVIEW")
        d["attempts"].append(attempt("SEARCH"))
        result = decide(d)
        self.assertEqual(result["state"], "STOP_LOOP")
        self.assertEqual(result["failures"], {"search": 2})

    def test_total_attempt_cap_is_separate_from_failure_cap(self):
        for count, state in [(5, "REVIEW"), (6, "STOP_LOOP"), (7, "STOP_LOOP"),
                             (100, "STOP_LOOP")]:
            with self.subTest(count=count):
                attempts = [attempt("check", "progress") for _ in range(count)]
                result = decide(dict(graph(), attempts=attempts))
                self.assertEqual(result["state"], state)
                self.assertEqual(result["remaining"], max(0, 6-count))

    def test_same_source_has_two_versions(self):
        # One approved alias identifies one edition, even across nodes and edges.
        for owner, key in (("nodes", "R1"), ("edges", "F1"), ("edges", "R1")):
            with self.subTest(owner=owner, source=key):
                d = graph()
                d[owner][0].update(source=key, version="2.1")
                result = decide(d)
                self.assertEqual(result["state"], "HOLD_CONFLICT")
                self.assertTrue(result["conflicts"])

    def test_separate_aliases_can_have_different_versions(self):
        # A build and its reference document can legitimately use different version schemes.
        d = graph()
        d["nodes"][0].update(source="R2", version="3.4")
        self.assertEqual(decide(d)["state"], "REVIEW")

    def test_graph_limits(self):
        keys = [str(i) for i in range(101)]
        edges = [edge(a, b) for a in keys[:4] for b in keys[:100] if a != b]
        d = dict(graph(), focus="0", nodes=[node(k) for k in keys[:100]], edges=edges[:300])
        self.assertEqual(len(decide(d)["observations"]), 100)
        for extra in (dict(nodes=d["nodes"] + [node("100")]), dict(edges=edges[:301]),
                      dict(attempts=[attempt("check")] * 101)):
            with self.assertRaises(ValueError):
                decide(dict(d, **extra))

    def test_reject_ambiguous_and_invalid_fields(self):
        d = graph()
        for change in (dict(nodes=[]), dict(nodes=d["nodes"] + [node("send", "error")]),
                       dict(edges=d["edges"] + [edge("send", "receive", "conflict")]),
                       dict(edges=[edge("send", "send")]), dict(edges=[edge("send", "other")]),
                       dict(edges=[edge("send", "receive", "ok")]), dict(focus="absent"),
                       dict(nodes=[node("receive", "verified")]), dict(nodes=[node("receive"),
                       node("a" * 49)]), dict(extra="unexpected"),
                       dict(attempts=[attempt("search", "approved")])):
            with self.subTest(change=change), self.assertRaises(ValueError):
                decide(dict(d, **change))

    def test_reject_duplicate_json_keys_and_malformed_input(self):
        raw = json.dumps(graph()).encode()
        for value in (b'{"approved":false,' + raw[1:],
                      raw.replace(b'"id": "send"', b'"id":"other","id":"send"'),
                      b"[]", b"null", b"\xff", raw[:-1]):
            with self.subTest(raw=value[:40]):
                self.cli(value, valid=False)

    def test_utf8_bom_and_size_boundary(self):
        raw = b"\xef\xbb\xbf" + json.dumps(graph()).encode()
        self.assertEqual(self.cli(raw.ljust(65536))["state"], "REVIEW")
        self.cli(raw.ljust(65537), valid=False)


if __name__ == "__main__":
    unittest.main()
