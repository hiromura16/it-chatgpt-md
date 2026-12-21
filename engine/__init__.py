"""Local skill execution modules. No network, no third-party packages."""

UNKNOWN_IDS = frozenset({"不明", "不詳", "不明確", "未定", "未取得", "未設定", "未確認", "未記録",
                         "なし", "-", "?", "？", "unknown", "tbd", "null", "none", "n/a"})


def known_id(value):
    return isinstance(value, str) and bool(value.strip()) and value.strip().casefold() not in UNKNOWN_IDS
