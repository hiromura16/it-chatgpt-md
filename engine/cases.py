"""工程を依存順に評価し、入力・出力と上流の版に人の確認を結び付ける。"""
import copy
import hashlib
import json
import re
from graphlib import CycleError, TopologicalSorter

from .core import SKILLS, check_text, dump, execute, lookup

NEXT = {
    "REVIEW": "計算結果と原資料を照合してください。合わなければ入力や根拠を見直します。",
    "HOLD": "判定を保留しました。理由を確認し、追加の根拠をそろえてください。",
    "INVALID": "入力を直してください。見本の項目名・単位・型を確認します。",
    "WAIT": "先に必要な工程の照合を終えてください。",
    "STOP_SCOPE": "利用範囲の確認が必要です。未許可の情報は入力しないでください。",
    "NEED_SOURCE": "資料を特定できるID・版・箇所を source に記入してください。",
    "STOP": "自動反復を終了しました。前提と方針を人が再検討してください。",
    "REVIEWED": "人による照合の記録があります。業務上の承認は別途必要です。",
}


def new_plan(key):
    def step(name, skill, after):
        return {"id": name, "skill": skill, "after": after, "source": "架空資料@" + name + "#1",
                "allowed": True, "input": copy.deepcopy(lookup(skill)[1])}
    if key == "estimate":
        benefit = step("benefit", "cost-scenario", ["estimate"])
        benefit["input"]["支払額円"] = {"$from": "estimate", "key": "見込額円"}
        benefit["input"]["月数"] = {"$from":"estimate","key":"月数"}
        return [step("estimate", "budget", []), benefit]
    return [step(key, key, [])]


def valid_id(value):
    return isinstance(value, str) and re.fullmatch(r"[a-z][a-z0-9_-]{0,62}", value)


def order(plan):
    if not isinstance(plan, list) or not 1 <= len(plan) <= 40:
        raise ValueError("工程は1〜40件のリストにしてください")
    entries = {}
    for step in plan:
        if not isinstance(step, dict) or set(step) != {"id", "skill", "after", "source", "allowed", "input"}:
            raise ValueError("工程に id, skill, after, source, allowed, input が必要です")
        name, deps = step["id"], step["after"]
        lookup(step["skill"])
        if not valid_id(name) or name in entries:
            raise ValueError("工程IDは小文字英字で始まる英数字と - _ の63文字以内、重複不可です")
        if not isinstance(deps, list) or not all(valid_id(d) for d in deps) or len(set(deps)) != len(deps):
            raise ValueError("after は重複のない工程IDの配列です")
        if type(step["allowed"]) is not bool or not isinstance(step["source"], str) or len(step["source"]) > 256:
            raise ValueError("allowed は真偽値、source は256文字以内の文字列です")
        check_text(step["source"])
        entries[name] = step
    if any(dep not in entries for s in plan for dep in s["after"]):
        raise ValueError("存在しない工程を参照しています")
    try:
        names = list(TopologicalSorter({n:s["after"] for n,s in entries.items()}).static_order())
    except CycleError:
        raise ValueError("工程間の依存が循環しています") from None
    return [entries[n] for n in names]


def evaluate(step, rows):
    data = copy.deepcopy(step["input"])
    if isinstance(data, dict):
        for field, ref in data.items():
            if isinstance(ref, dict) and "$from" in ref:
                src = ref["$from"]
                if (set(ref) != {"$from","key"} or src not in step["after"]
                        or not isinstance(ref["key"], str) or ref["key"] not in rows[src]["result"]):
                    return {"state":"INVALID", "reason":"$from と key で直前の工程の出力項目を指定してください"}
                data[field] = rows[src]["result"][ref["key"]]
    return execute(step["skill"], data)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def advance(plan, previous, accept=None, reopen=None):
    old = {row["id"]: row for row in previous}
    rows = {}
    for step in order(plan):
        name, deps = step["id"], step["after"]
        last = old.get(name, {})
        status = last.get("state")
        attempts, failures = last.get("attempts", 0), last.get("failures", 0)
        if name == reopen:
            if status != "STOP":
                raise ValueError("STOP の工程だけ方針を見直して再開できます")
            last, status, attempts, failures = {}, None, 0, 0
        row = {k:step[k] for k in ("id","skill","source","after")}
        row.update(attempts=attempts, failures=failures)
        rows[name] = row
        inputs = digest([step, [rows[d].get("fingerprint") for d in deps]])
        if not step["allowed"]:
            row.pop("source")
            row.update(state="STOP_SCOPE")
        elif step["source"].strip().lower() in ("","不明","未定","未確認","unknown","?","-","n/a"):
            row.update(state="NEED_SOURCE")
        elif any(rows[d]["state"] != "REVIEWED" for d in deps):
            row.update(state="WAIT")
        elif status == "STOP" or last.get("locked"):
            row.update(state="STOP", reason=last.get("reason","試行上限です"))
        elif attempts >= 6 and inputs != last.get("inputs"):
            row.update(state="STOP", reason="6試行に到達しました")
        else:
            row["inputs"] = inputs
            result = evaluate(step, rows)
            # 記録から値を復元せず、現行の処理で再計算して比較する。
            fingerprint = digest([inputs, result])
            same = fingerprint == last.get("fingerprint")
            if same and status in ("REVIEW", "REVIEWED") and result["state"] == "REVIEW":
                result["state"] = "REVIEWED" if name == accept else status
            elif name == accept:
                raise ValueError("現在の入力で確認待ちになっている工程だけを指定してください")
            if not same:
                attempts += 1
                failures = failures + 1 if result["state"] in ("INVALID","HOLD") else 0
            if failures >= 2 or attempts > 6 or (attempts == 6 and failures):
                row.update(state="STOP", reason=result.get("reason") or "6試行に到達しました")
            else:
                row.update(result, fingerprint=fingerprint)
            row.update(attempts=min(attempts,6), failures=failures)
        row["locked"] = row["state"] == "STOP" or bool(last.get("locked"))
        if name == accept and row["state"] != "REVIEWED":
            raise ValueError("未確認の前提、保留理由または入力を確認してください")
    if any(name is not None and name not in rows for name in (accept, reopen)):
        raise ValueError("工程IDが見つかりません")
    return [rows[s["id"]] for s in plan]


def checks(key):
    text = (SKILLS/key/"SKILL.md").read_text(encoding="utf-8")
    return [s for s in text.splitlines() if s.startswith(("**独立した照合方法**","**保留と再開**"))]


def report(rows):
    lines = ["# 作業結果", "", "入力資料に基づく下書きです。外部への登録・実行は行っていません。", ""]
    for row in rows:
        key = row["skill"]
        lines.extend([f'## {row["id"]} 〔{row["state"]}〕', "", lookup(key)[0],
                      "", NEXT[row["state"]], ""])
        data = {k:row[k] for k in ("source","after","attempts","reason","result") if k in row}
        block = dump(data, 2).replace("`", "\\u0060")
        lines.extend(["```json", block, "```","",*checks(key),""])
    return "\n".join(lines)
