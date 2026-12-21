"""Offline evidence graph. One caller-supplied case, one recommendation, no side effects."""
import json
import re
import sys
from collections import Counter, deque


def check(condition):
    if not condition:
        raise ValueError("invalid worksheet")


def unique(pairs):
    result = dict(pairs)
    check(len(pairs) == len(result))
    return result


def token(value):
    check(isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,47}", value))
    return value


def rows(data, key, fields, minimum, maximum):
    items = data[key]
    check(isinstance(items, list) and minimum <= len(items) <= maximum)
    for item in items:
        check(isinstance(item, dict) and set(item) == set(fields.split()))
        for value in item.values():
            token(value)
        yield item


def walk(start, adjacency):
    queue = deque([start])
    paths = {start: [start]}
    while queue:
        here = queue.popleft()
        for other in sorted(adjacency[here]):
            if other not in paths:
                paths[other] = paths[here] + [other]
                queue.append(other)
    del paths[start]
    return paths


def decide(data):
    check(isinstance(data, dict) and type(data.get("approved")) is bool)
    if not data["approved"]:
        return {"state": "STOP_SCOPE", "action": "対象資料と利用目的の許可を確認する"}
    check(set(data) == set("approved focus nodes edges attempts".split()))
    nodes = {}
    for node in rows(data, "nodes", "id status source version line", 1, 100):
        key = node["id"]
        check(key not in nodes and node["status"] in ("ok", "error", "missing", "unknown", "conflict"))
        nodes[key] = node
    start = token(data["focus"])
    check(start in nodes)
    forward, reverse = ({key: [] for key in nodes} for _ in range(2))
    pending, conflicts, verified, seen = [], [], [], set()

    def incomplete(row):
        return ("unknown" in (row["source"].lower(), row["version"].lower()) or
                not re.fullmatch(r"[1-9][0-9]{0,7}", row["line"]))

    for node in nodes.values():
        if node["status"] == "conflict":
            conflicts.append(node["id"])
        elif node["status"] == "unknown" or incomplete(node):
            pending.append(node["id"])
    for edge in rows(data, "edges", "src dst status source version line", 0, 300):
        a, b = edge["src"], edge["dst"]
        check(a in nodes and b in nodes and a != b and (a, b) not in seen)
        seen.add((a, b))
        status = edge["status"]
        check(status in ("verified", "unknown", "mismatch", "conflict"))
        if status in ("mismatch", "conflict"):
            conflicts.append(a + "->" + b)
        elif status == "unknown" or incomplete(edge):
            pending.append(a + "->" + b)
        else:
            forward[a].append(b)
            reverse[b].append(a)
            verified.append(edge)
    versions = {}
    for row in data["nodes"] + data["edges"]:
        ref, version = row["source"], row["version"]
        if "unknown" not in (ref.lower(), version.lower()):
            versions.setdefault(ref, set()).add(version)
    conflicts.extend(ref for ref, values in versions.items() if len(values) > 1)
    attempts = list(rows(data, "attempts", "tactic result", 0, 100))
    failures = Counter()
    for attempt in attempts:
        check(attempt["result"] in ("failed", "progress"))
        if attempt["result"] == "failed":
            failures[attempt["tactic"].lower()] += 1
    upstream = walk(start, reverse)
    downstream = walk(start, forward)
    related = {start, *upstream, *downstream}
    detached = sorted(set(nodes) - related)
    boundaries = [[e["src"], e["dst"]] for e in verified
                  if e["src"] in related and e["dst"] in related
                  and nodes[e["src"]]["status"] == "ok"
                  and nodes[e["dst"]]["status"] in ("error", "missing")
                  and not any(incomplete(nodes[x]) for x in (e["src"], e["dst"]))]
    report = dict(upstream_from_focus=upstream, downstream_from_focus=downstream,
                  observations=nodes, verified_edges=verified, unresolved=pending,
                  conflicts=conflicts, outside_paths=detached, candidate_boundaries=boundaries,
                  remaining=max(0, 6-len(attempts)), failures=dict(failures))
    if conflicts:
        state, action = "HOLD_CONFLICT", "case-version で版と相反する根拠を人が照合する"
    elif len(attempts) >= 6 or max(failures.values(), default=0) >= 2:
        state, action = "STOP_LOOP", "試行履歴を渡し、前提を人が見直す"
    elif pending:
        state, action = "NEED_SOURCE", "case-find で出典・版・行・観測内容を一件確認する"
    elif detached or not boundaries:
        state, action = "CHECK_PATH", "case-trace で対象との経路、正常側と異常側の記録を確認する"
    else:
        state, action = "REVIEW", "候補ごとに別原因と反証を人が照合する。修復の許可は含まない"
    if state in ("HOLD_CONFLICT", "STOP_LOOP"):
        report["remaining"] = 0
    return dict(report, state=state, action=action)


if __name__ == "__main__":
    try:
        raw = sys.stdin.buffer.read(65537)
        check(len(raw) <= 65536)
        result = decide(json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique))
    except (ValueError, TypeError, KeyError, RecursionError):
        print('{"state":"INVALID"}')
        sys.exit(2)
    sys.stdout.buffer.write((json.dumps(result, ensure_ascii=False, indent=2)+"\n").encode())
