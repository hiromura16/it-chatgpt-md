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


def process(key, payload):
    _, sample, func = lookup(key)
    validate(payload)
    if not isinstance(payload, dict) or payload.keys() != sample.keys():
        raise ValueError("入力項目の不足または過剰です。必要な項目は " + "、".join(sample))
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
