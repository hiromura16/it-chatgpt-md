"""登録済みの処理だけを呼び出す。入力は JSON データに限定する。"""
import copy
import json
import math
import re
import unicodedata
from pathlib import Path

from . import analysis, business, development, factory, notion, pipeline, work

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT/".agents"/"skills" if (ROOT/".agents"/"skills").is_dir() else ROOT/"skills"
LIMIT = 1024 * 1024
TOOLS = {}
for module in (analysis, business, development, factory, notion, pipeline, work):
    for name, tool in module.TOOLS.items():
        if name in TOOLS:
            raise RuntimeError("スキルIDの重複 " + name)
        TOOLS[name] = tool


def unique(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("同じ項目が二重に指定されています")
    return fields


CREDENTIAL = re.compile(
    r"(?:password|passwd|パスワード|api[_ -]?key|access[_ -]?token|secret|秘密鍵)\s*[:=]"
    r"|bearer\s+\S+|-----begin [^-]*private key-----|(?:sk-|ghp_)[a-z0-9_-]{20,}", re.I)


def check_text(value):
    if CREDENTIAL.search(unicodedata.normalize("NFKC", value)):
        raise ValueError("認証情報を含む可能性があります。利用を止めて入力範囲を確認してください")


def validate(obj, depth=0):
    if depth > 20:
        raise ValueError("データの入れ子は20段以内にしてください")
    if isinstance(obj, (list, dict)):
        if len(obj) > 2000:
            raise ValueError("一つの配列・辞書は2000件までです")
        if isinstance(obj, dict):
            for key in obj:
                if not isinstance(key, str) or len(key) > 256:
                    raise ValueError("項目名を確認してください")
                check_text(key + "=")
        for item in (obj.values() if isinstance(obj, dict) else obj):
            validate(item, depth + 1)
    elif isinstance(obj, str):
        check_text(obj)
        if len(obj) > 32768:
            raise ValueError("文字列は32768文字以内にしてください")
    elif type(obj) in (int, float):
        if not -10**30 <= obj <= 10**30 or not math.isfinite(obj):
            raise ValueError("数値の範囲外です")
    elif obj is not None and not isinstance(obj, bool):
        raise ValueError("JSONにできない値です")


def dump(obj, indent=None):
    return json.dumps(obj, ensure_ascii=False, allow_nan=False, indent=indent)


def load(s):
    try:
        if isinstance(s, bytes):
            s = s.decode("utf-8-sig")
        if len(s.encode("utf-8")) > LIMIT:
            raise ValueError("入力は1 MiBまでです")
        obj = json.loads(s, object_pairs_hook=unique)
        validate(obj)
        dump(obj).encode("utf-8")
        return obj
    except json.JSONDecodeError as exc:
        raise ValueError(f"JSONの{exc.lineno}行目、{exc.colno}文字目を確認してください") from None
    except (UnicodeError, RecursionError):
        raise ValueError("UTF-8のJSONと入れ子の深さを確認してください") from None


def lookup(key):
    if not isinstance(key, str) or key not in TOOLS:
        raise ValueError("スキルIDを確認してください。list で検索できます")
    return TOOLS[key]


# 省略を許すのは、残る値だけで独立した部分結果を返せる項目に限る。
OPTIONAL = {
    "data-check": {"集計単位"},
    "dx-trial": {"品質確認済"},
    "notion-risks": {"基準日"},
    "test-design": {"空欄の扱い"},
    "cost-scenario": {"確認工数固定"},
    "airflow-interval": {"起動"},
    "airflow-dag": {"必要枠", "空き枠"},
    "bigquery-cost": {"方式", "TiB単価"},
    "capacity": {"加速時日増GB", "調達日数"},
    "admin-import": {"物理行数", "ヘッダー行数"},
}

# 別形式の入力を既定の例と取り違えないよう、全項目の一致を確認する。
ALTERNATIVES = {
    "test-design": [({"規則", "優先規則"}, development.rule_matrix)],
    "asana-weekly": [({"期間", "期首未完件数", "追加件数", "完了件数", "取消件数",
                      "再開件数", "転入件数", "転出件数"}, work.weekly_counts)],
    "admin-import": [({"論理件数", "新規", "更新", "失敗", "排他確認"}, factory.import_totals)],
    "capacity": [({"朝使用GB", "日中増GB", "夜間削除GB", "警戒GB"}, pipeline.intraday)],
    "airflow-interval": [({"開始UTC差分", "終了UTC差分", "終了から起動までの分"}, pipeline.relative_daily)],
    "research-poc": [
        ({"試行数", "成功数", "成功率下限％", "失敗件数上限未満"}, work.poc_rate),
        ({"平均ms", "実測p95ms", "p95上限ms"}, work.poc_percentile),
    ],
}


def process(key, payload):
    _, sample, func = lookup(key)
    validate(payload)
    if not isinstance(payload, dict):
        raise ValueError("入力は項目名と値の組を持つJSONオブジェクトにしてください")
    for fields, handler in ALTERNATIVES.get(key, ()):
        if payload.keys() == fields:
            func = handler
            break
    else:
        optional = OPTIONAL.get(key, set())
        missing = [k for k in sample if k not in payload and k not in optional]
        extra = len(payload.keys() - sample.keys())
        if missing or extra:
            details = []
            if missing:
                details.append("不足している項目は " + "、".join(missing))
            if extra:
                details.append(f"未定義の項目が{extra}件あります")
            raise ValueError("。".join(details))
        if optional:
            payload = {k:payload.get(k) for k in sample}
    if len(dump(payload).encode()) > LIMIT:
        raise ValueError("整形後の入力が1 MiBを超えました")
    result = func(copy.deepcopy(payload))
    if not isinstance(result, dict) or not result:
        raise ValueError("処理結果を確認してください")
    reason = result.pop("_hold", "")
    if len(dump(result).encode()) > 2 * LIMIT:
        raise ValueError("結果が2 MiBを超えました。対象を絞ってください")
    return {"state": "HOLD" if reason else "REVIEW", "reason": reason, "result": result}


def execute(key, payload):
    try:
        return process(key, payload)
    except (ArithmeticError, ValueError, LookupError, TypeError, AttributeError, RecursionError) as exc:
        message = "入力の形式、値、範囲をマニュアルと照合してください"
        if type(exc) is ValueError and any("\u3040" <= ch <= "\u9fff" for ch in str(exc)):
            message = str(exc)[:300]
        return {"state": "INVALID", "reason": message}
