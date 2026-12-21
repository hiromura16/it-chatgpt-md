"""外部接続を行わず、匿名化済みの記録から運用上の矛盾や影響を調べる。"""
import re
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from functools import wraps
from math import isfinite


TOOLS = {}


def check(valid, why):
    if not valid:
        raise ValueError(why)


def tool(name, title, sample):
    def register(func):
        @wraps(func)
        def call(data):
            check(isinstance(data, dict) and data.keys() == sample.keys(), "入力欄を見本に合わせてください")
            try:
                return func(data)
            except OverflowError:
                raise ValueError("日付または数量が計算範囲を超えています") from None
        TOOLS[name] = (title, sample, call)
        return call
    return register


def text(value):
    check(isinstance(value, str) and 0 < len(value) <= 240 and value == value.strip()
          and value.isprintable() and not re.search(
              r"(?i)://|@|bearer |password|token|secret|api[_-]?key|private key|パスワード", value),
          "機密やリンクを含まない、匿名化した短い文字列を指定してください")
    return value


def integer(n, low=0, high=2**63-1):
    check(type(n) is int and low <= n <= high, f"{low} から {high} の整数を指定してください")
    return n


def flag(value):
    check(type(value) is bool, "true または false を指定してください")
    return value


def items(values, empty=False):
    check(isinstance(values, list) and (empty or values) and len(values) <= 2000, "一覧の件数を確認してください")
    return values


def rows(values, columns, empty=False):
    for row in items(values, empty):
        check(isinstance(row, dict) and row.keys() == set(columns.split()), "各行に必要な欄は " + columns)
        yield row


def moment(value):
    try:
        value = text(value)
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if dt.tzinfo and re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d(:\d\d(\.\d{1,6})?)?(Z|[+-]\d\d:[0-5]\d)", value):
            return dt.astimezone(timezone.utc)
    except ValueError:
        pass
    raise ValueError("日時は時差付きで記入してください（例 2026-01-01T08:30+09:00）")


def day(value):
    try:
        dt = date.fromisoformat(text(value))
        if dt.isoformat() == value:
            return dt
    except ValueError:
        pass
    raise ValueError("日付は YYYY-MM-DD で指定してください")


def report(result, condition, why):
    if condition:
        result["_hold"] = why
    return result


@tool("airflow-interval", "日次の開始と終了（終了を含まない）から固定24時間処理のずれを検算",
      {"開始": "2024-03-10T00:00-05:00", "終了": "2024-03-11T00:00-04:00", "起動": "2024-03-11T00:10-04:00"})
def interval(d):
    start, end = moment(d["開始"]), moment(d["終了"])
    check(start < end, "開始は終了より前に設定してください")
    fixed = start + timedelta(days=1)
    gap = (fixed - end).total_seconds()
    launch = None if d["起動"] is None else (moment(d["起動"]) - end).total_seconds()
    return report({"開始地の対象日候補": d["開始"][:10], "開始UTC": start.isoformat(), "終了UTC未満": end.isoformat(),
                   "区間時間": (end - start).total_seconds() / 3600,
                   "24時間固定時": "重複" if gap > 0 else "欠落" if gap < 0 else "一致",
                   "ずれ秒": abs(gap), "終了から起動までの秒": launch},
                  gap or launch is None or launch < 0, "実際の対象範囲と起動記録を別々に照合してください")


@tool("airflow-dag", "直接の上流状態を3種の規則で判定し、プールの不足枠を別に算出",
      {"上流": [{"タスク": "集計", "状態": "success"}, {"タスク": "分岐先", "状態": "skipped"}],
       "規則": "none_failed_min_one_success", "必要枠": 1, "空き枠": 2})
def dag(d):
    statuses = {}
    for r in rows(d["上流"], "タスク 状態"):
        key, state = text(r["タスク"]), text(r["状態"])
        check(key not in statuses, "直接上流のタスクを一度ずつ指定してください")
        check(state in ("success", "skipped", "failed", "upstream_failed", "queued", "running",
                        "deferred", "up_for_retry", "none"), "対応していない上流状態です")
        statuses[key] = state
    states = set(statuses.values())
    rules = {"all_success": states == {"success"},
             "all_done": states <= {"success", "failed", "skipped", "upstream_failed"},
             "none_failed_min_one_success": states <= {"success", "skipped"} and "success" in states}
    rule = text(d["規則"])
    check(rule in rules, "対応する規則は " + ", ".join(rules))
    required = None if d["必要枠"] is None else integer(d["必要枠"], 1)
    available = None if d["空き枠"] is None else integer(d["空き枠"])
    need = None if None in (required, available) else max(0, required - available)
    return report({"上流条件": rules[rule], "不足枠": need, "成功以外": {k: v for k, v in statuses.items() if v != "success"},
                   "未確認": "同時実行数の上限、スケジューラ、ワーカーの状態"},
                  not rules[rule] or need is None or need, "上流条件と実行枠の両方を確認してください")


@tool("airflow-backfill", "最大1800日の連続日程（両端を含む）から欠損と後続移動集計の検算日を抽出",
      {"開始日": "2026-01-01", "終了日": "2026-01-05", "処理済み": ["2026-01-01", "2026-01-03", "2026-01-05"],
       "移動窓日数": 2, "通常処理日": ["2026-01-06"]})
def backfill(d):
    start, end = day(d["開始日"]), day(d["終了日"])
    span = (end - start).days + 1
    check(1 <= span <= 1800, "開始日から終了日を1〜1800日間にしてください")
    window = integer(d["移動窓日数"], 1, 180)
    done = [day(x) for x in items(d["処理済み"], True)]
    schedule = {day(x) for x in items(d["通常処理日"], True)}
    missing = {start + timedelta(days=i) for i in range(span)} - set(done)
    affected = {x + timedelta(days=i) for x in missing for i in range(window)}
    conflicts = affected & schedule
    duplicates = {x for x, n in Counter(done).items() if n > 1}
    return report({"補完候補": sorted(map(str, missing)), "検算日": sorted(map(str, affected)),
                   "通常処理と競合": sorted(map(str, conflicts)), "重複処理日": sorted(map(str, duplicates)),
                   "停止条件": "日別の入力件数・処理キー・出力合計が期待値と合わないとき"},
                  conflicts or duplicates, "通常処理との競合または処理済み記録の重複を解消してください")


@tool("airflow-retry", "単一処理区間で試行の成否と書込確定を分け、同じ宛先とキーへの再送候補を検出",
      {"試行": [{"番号": 1, "結果": "失敗", "宛先": "台帳", "キー": "A", "書込": "確定"},
              {"番号": 2, "結果": "成功", "宛先": "台帳", "キー": "A", "書込": "不明"}]})
def retry(d):
    seen, uncertain, confirmed_failure = set(), [], []
    outcomes, writes = defaultdict(set), defaultdict(set)
    possible = defaultdict(list)
    for r in rows(d["試行"], "番号 結果 宛先 キー 書込"):
        num = integer(r["番号"], 1)
        key = text(r["宛先"]), text(r["キー"])
        check((num, key) not in seen, "同じ試行・宛先・キーの行が重複しています")
        seen.add((num, key))
        check(r["結果"] in ("失敗", "成功") and r["書込"] in ("確定", "未書込", "不明"), "結果か書込状態を確認してください")
        outcomes[num].add(r["結果"])
        writes[num].add(r["書込"])
        if r["書込"] != "未書込":
            possible[key].append(num)
        if r["書込"] == "不明" or (r["書込"] == "未書込" and r["結果"] == "成功"):
            uncertain.append(num)
        if r["書込"] == "確定" and r["結果"] == "失敗":
            confirmed_failure.append(num)
    dup = [{"宛先": a, "キー": b, "試行番号": sorted(ns)} for (a, b), ns in possible.items() if len(ns) > 1]
    partial = sorted(n for n, states in writes.items() if {"確定", "未書込"} <= states)
    inconsistent = sorted(n for n, states in outcomes.items() if len(states) > 1)
    return report({"重複候補": dup, "書込要確認の試行": sorted(set(uncertain)), "書込後に失敗した試行": sorted(set(confirmed_failure)),
                   "一部確定の試行": partial, "結果が矛盾する試行": inconsistent},
                  dup or uncertain or confirmed_failure or partial or inconsistent,
                  "再試行前に試行結果、宛先ごとの確定履歴と重複排除の条件を照合してください")


# 正規化した単一ストリーム。順序は一意な通番であり、DBのログ位置そのものではない。
def change(order, op, key, before, after):
    return {"順序": order, "op": op, "キー": key, "前": before, "後": after}


def scalar(value):
    if type(value) in (float, int):
        check(abs(value) <= 2**63 and isfinite(value), "数値を確認してください")
        return value
    return text(value)


def replay_changes(records, initial=None, cutoff=None):
    current = {} if initial is None else initial.copy()
    observed = set(current)
    pending_delete = set()
    seen, anomalies, deletes = {}, [], Counter()
    duplicate = tombstone = later = 0
    for r in rows(records, "順序 op キー 前 後", initial is not None):
        seq, key, op = integer(r["順序"]), text(r["キー"]), text(r["op"])
        a, b = r["前"], r["後"]
        for val in (a, b):
            if val is not None:
                scalar(val)
        check(op in ("r", "c", "u", "d", "null") and (a is not None) == (op in ("u", "d"))
              and (b is not None) == (op in ("r", "c", "u")), "op と前後値が矛盾しています。値なしは null です")
        if cutoff is not None and seq > cutoff:
            later += 1
        elif seq not in seen:
            seen[seq] = (key, op, a, b)
        elif seen[seq] == (key, op, a, b):
            duplicate += 1
        else:
            anomalies.append({"順序": seq, "理由": "同一通番で内容が不一致"})
    for seq, (key, op, a, b) in sorted(seen.items()):
        if op == "null":
            tombstone += 1
            if key not in pending_delete:
                anomalies.append({"順序": seq, "理由": "対応する削除を特定できない値null"})
            pending_delete.discard(key)
            continue
        if key not in observed and initial is None and a is not None:
            anomalies.append({"順序": seq, "理由": "最初の変更前の値は検証できません"})
        elif current.get(key) != a:
            anomalies.append({"順序": seq, "理由": "変更前の値が直前の状態と不一致"})
        observed.add(key)
        if op == "d":
            current.pop(key, None)
            deletes[key] += 1
            pending_delete.add(key)
        else:
            pending_delete.discard(key)
            current[key] = b
    return report({"現在値": current, "再配信": duplicate, "削除回数": dict(deletes),
                   "値null件数": tombstone, "要確認": anomalies, "対象外の後続件数": later},
                  anomalies, "復元値は暫定です。記録の範囲と通番、変更前の値を照合してください")


@tool("debezium-events", "一意な通番と単一項目の前後値から復元し、再配信や履歴の矛盾を検出（r/c/u/d/null）",
      {"記録": [change(1, "r", "A", None, 10), change(2, "u", "A", 10, 12), change(2, "u", "A", 10, 12)]})
def events(d):
    return replay_changes(d["記録"])


@tool("debezium-delete", "通番順に削除 d と値なし通知 op='null' を区別し、再作成後の値を確認",
      {"記録": [change(1, "r", "A", None, 2), change(2, "d", "A", 2, None),
              change(3, "null", "A", None, None), change(4, "c", "A", None, 4)]})
def deletion(d):
    result = replay_changes(d["記録"])
    result["削除後に存在するキー"] = sorted(result["現在値"].keys() & result["削除回数"].keys())
    return result


def mapping(d):
    check(isinstance(d, dict), "キーと値の組で指定してください")
    return {text(k): scalar(v) for k, v in d.items()}


@tool("debezium-snapshot", "初期状態直後から指定通番までの変更を反映し、同時点の照合先とキー別比較",
      {"初期状態": {"A": 10}, "比較通番": 2, "記録": [change(2, "u", "A", 10, 12), change(3, "u", "A", 12, 13)],
       "照合先": {"A": 12}})
def snapshot(d):
    result = replay_changes(d["記録"], mapping(d["初期状態"]), integer(d["比較通番"]))
    state = result.pop("現在値")
    other = mapping(d["照合先"])
    result["比較時点の値"] = state
    result["差異"] = [{"キー": k, "復元": state.get(k), "照合先": other.get(k)}
                    for k in sorted(state.keys() | other.keys()) if state.get(k) != other.get(k)]
    return report(result, result["差異"], "比較通番と初期状態、反映済み範囲を照合してください")


@tool("debezium-latency", "同じ変更の3時点をUTCで比較し、取得と下流の遅延秒を分離",
      {"変更": "2026-04-01T00:00+09:00", "取得": "2026-04-01T00:01+09:00",
       "反映": "2026-04-01T00:08+09:00", "時計同期済み": True})
def latency(d):
    start, mid, end = (moment(d[k]) for k in ("変更", "取得", "反映"))
    return report({"取得秒": (mid-start).total_seconds(), "下流秒": (end-mid).total_seconds(),
                   "全体秒": (end-start).total_seconds()},
                  not flag(d["時計同期済み"]) or not start <= mid <= end, "時計同期とイベントの対応を確認してください")


@tool("kafka-lag", "区画別に末尾とコミット（ともに次の位置）の差を検算し、保持外や未設定を分離",
      {"位置": [{"区画": 0, "先頭": 2, "末尾": 10, "コミット": 9}, {"区画": 1, "先頭": 0, "末尾": 10, "コミット": 5}]})
def lag(d):
    gaps, problems = {}, []
    seen = set()
    for r in rows(d["位置"], "区画 先頭 末尾 コミット"):
        p, start, end = (integer(r[k]) for k in ("区画", "先頭", "末尾"))
        check(p not in seen and start <= end, "区画の重複または先頭・末尾の逆転があります")
        seen.add(p)
        c = r["コミット"]
        if c is None:
            problems.append({"区画": p, "理由": "未設定"})
        elif not start <= integer(c) <= end:
            problems.append({"区画": p, "理由": "保持開始より前" if c < start else "末尾より後"})
        else:
            gaps[str(p)] = end-c
    largest = max(gaps.values(), default=None)
    return report({"区画別位置差": gaps, "合計位置差": None if problems else sum(gaps.values()),
                   "最大差の区画": [int(p) for p, v in gaps.items() if v == largest],
                   "要確認": problems, "注意": "位置差は実際のメッセージ件数や時間ではありません"},
                  problems, "位置が不明または保持範囲外の区画があります")


@tool("kafka-ordering", "区画別のオフセット順に同一キーの版逆転・同版を検出し、複数区画のキーを分離",
      {"記録": [{"区画": 0, "位置": 1, "キー": "A", "版": 3}, {"区画": 0, "位置": 2, "キー": "A", "版": 2},
              {"区画": 1, "位置": 9, "キー": "A", "版": 1}]})
def ordering(d):
    records, last, first = {}, {}, {}
    parts = defaultdict(set)
    reversed_versions, repeated = [], []
    for r in rows(d["記録"], "区画 位置 キー 版"):
        p, offset = integer(r["区画"]), integer(r["位置"])
        check((p, offset) not in records, "同じ区画と位置が重複しています")
        records[p, offset] = text(r["キー"]), integer(r["版"])
    for (p, offset), (key, version) in sorted(records.items()):
        parts[key].add(p)
        prev = last.get((p, key))
        observed = {"区画": p, "位置": offset, "キー": key, "直前版": prev, "版": version}
        if prev is not None and version < prev:
            reversed_versions.append(observed)
        if (p, key, version) in first:
            repeated.append({**observed, "初出位置": first[p, key, version]})
        else:
            first[p, key, version] = offset
        last[p, key] = version
    split = sorted(k for k, ps in parts.items() if len(ps) > 1)
    reasons = []
    if reversed_versions:
        reasons.append("同一区画で業務版が逆転。後着順で採用せず版の優先規則を確認")
    if repeated:
        reasons.append("同じ業務版が再登場。内容と再処理の有無を確認")
    if split:
        reasons.append("区画間で順序は比較できません。キーの割当と業務版を照合")
    return report({"版逆転": reversed_versions, "同版": repeated, "複数区画": split},
                  reasons, "。".join(reasons))


@tool("kafka-replay", "単一区画の開始位置以上・終了位置未満で既反映キーと重複候補を集計",
      {"保持開始": 19, "末尾": 22, "開始": 20, "終了": 21, "反映済み": ["A"],
       "記録": [{"位置": 20, "キー": "A"}, {"位置": 21, "キー": "B"}]})
def replay(d):
    floor, end, left, right = (integer(d[k]) for k in ("保持開始", "末尾", "開始", "終了"))
    check(floor <= end and left < right, "開始・終了と保持範囲の大小を確認してください")
    known = {text(x) for x in items(d["反映済み"], True)}
    records = {}
    for r in rows(d["記録"], "位置 キー", True):
        pos = integer(r["位置"])
        check(pos not in records, "同じ位置が重複しています")
        records[pos] = text(r["キー"])
    counts = Counter(records[i] for i in sorted(records) if left <= i < right)
    risks = sorted(k for k, n in counts.items() if k in known or n > 1)
    outside = left < floor or right > end
    missing = right-left-sum(counts.values())
    return report({"対象キー": list(counts), "対象記録数": sum(counts.values()), "重複候補": risks,
                   "範囲外": outside, "記録のない位置数": missing},
                  risks or outside or missing, "保持範囲、圧縮や記録漏れ、宛先での重複防止条件を確認してください")


@tool("kafka-rebalance", "同じ観測区間で担当変更の有無ごとに位置差の増減を比較（末尾と読取は次の位置）",
      {"区画別": [{"区画": 0, "旧担当": "X", "新担当": "Y", "前末尾": 10, "前読取": 5, "後末尾": 20, "後読取": 15},
               {"区画": 1, "旧担当": "X", "新担当": "X", "前末尾": 10, "前読取": 5, "後末尾": 60, "後読取": 10}]})
def rebalance(d):
    seen, details, bad = set(), [], []
    totals = {"担当変更": 0, "変更なし": 0}
    observed = Counter()
    for r in rows(d["区画別"], "区画 旧担当 新担当 前末尾 前読取 後末尾 後読取"):
        p = integer(r["区画"])
        check(p not in seen, "区画が重複しています")
        seen.add(p)
        group = "変更なし" if text(r["旧担当"]) == text(r["新担当"]) else "担当変更"
        a, b, c, e = (integer(r[k]) for k in ("前末尾", "前読取", "後末尾", "後読取"))
        if a < b or c < e or a > c or b > e:
            bad.append(p)
            continue
        delta = (c-e) - (a-b)
        totals[group] += delta
        observed[group] += 1
        details.append({"区画": p, "群": group, "末尾増分": c-a, "読取増分": e-b, "位置差増分": delta})
    missing = [k for k in totals if not observed[k]]
    return report({**{k+"の位置差増分": None if bad or k in missing else v for k, v in totals.items()},
                   "比較できない群": missing, "内訳": details, "位置矛盾の区画": bad,
                   "注意": "担当の前後比較だけでは再割当の有無や因果は不明です"},
                  bad or missing, "両群の観測有無、巻き戻りや観測時刻の違いを確認してください")


def intraday(d):
    before = integer(d["朝使用GB"]) + integer(d["日中増GB"])
    after = before - integer(d["夜間削除GB"])
    check(after >= 0, "削除量が削除前の使用量を超えています")
    warning = integer(d["警戒GB"], 1)
    return {"削除前GB": before, "翌朝GB": after, "警戒超過GB": max(0, before - warning),
            "警戒値到達": before >= warning,
            "_hold": "日内の増加後に削除する想定。実測ピークと長期の増加傾向を別途確認してください"}


@tool("capacity", "整数GBで警戒値までの日数と調達の余裕を試算（標準と増加加速時）",
      {"使用GB": 600, "日増GB": 10, "加速時日増GB": 20, "警戒GB": 800, "調達日数": 14})
def capacity(d):
    free = integer(d["警戒GB"], 1) - integer(d["使用GB"])
    lead = None if d["調達日数"] is None else integer(d["調達日数"])
    normal = integer(d["日増GB"], -10**12)
    fast = None if d["加速時日増GB"] is None else integer(d["加速時日増GB"], -10**12)
    check(fast is None or fast >= normal, "加速時の日増は標準以上で指定してください")
    out = {"警戒までの残りGB": free, "前提": "毎日一定量増減。日数は切り上げ。増加なしで警戒未満なら null"}
    for label, rate in (("標準", normal), ("加速時", fast)):
        if rate is None:
            continue
        days = 0 if free <= 0 else None if rate <= 0 else (free+rate-1)//rate
        out[label+"到達日数"] = days
        out[label+"調達余裕日数"] = None if days is None or lead is None else days-lead
    if fast is None and normal > 0:
        days = max(0, (free + 2*normal - 1) // (2*normal))
        out["仮に日増が2倍の場合"] = {"到達日数":days, "調達余裕日数":None if lead is None else days-lead}
    if lead is None or fast is None:
        out["_hold"] = "調達日数と加速時の増加量の不足分、および日内ピークを確認してください"
        return out
    return report(out, free <= max(0, fast)*lead, "調達期間内に警戒値に達する可能性があります。ピーク使用量を確認してください")


@tool("ops-plan", "変更対象の下流をたどり、作業枠から確認・復旧・予備を引いて判断期限を算出",
      {"対象": "DB", "依存": [{"提供": "DB", "利用": "集計"}, {"提供": "集計", "利用": "帳票"}],
       "開始": "2026-04-01T09:00+09:00", "終了": "2026-04-01T10:30+09:00",
       "作業分": 30, "確認分": 10, "復旧分": 30, "予備分": 5})
def plan(d):
    source = text(d["対象"])
    graph = defaultdict(set)
    for r in rows(d["依存"], "提供 利用", True):
        graph[text(r["提供"])].add(text(r["利用"]))
    affected, pending = {source}, [source]
    while pending:
        new = graph[pending.pop()] - affected
        affected.update(new)
        pending.extend(new)
    start, end = moment(d["開始"]), moment(d["終了"])
    check(start < end, "終了は開始より後にしてください")
    work, verify, recovery, margin = (integer(d[k], 0 if k == "予備分" else 1) for k in ("作業分", "確認分", "復旧分", "予備分"))
    deadline = end - timedelta(minutes=recovery+margin)
    finish = start + timedelta(minutes=work+verify)
    spare = (deadline-finish).total_seconds()/60
    return report({"影響候補": sorted(affected), "確認完了予定UTC": finish.isoformat(), "復旧判断期限UTC": deadline.isoformat(),
                   "余裕分": spare, "確認事項": "依存関係の網羅性、復旧後の検算時間、復旧判断者と承認状況"},
                  spare < 0, "作業枠に復旧と確認を含められません")


@tool("runbook", "一意な処理キーの欠落・余分・重複を照合し、停止と引き継ぎの手順案を作成",
      {"入力キー": ["A", "B"], "出力キー": ["A", "A"], "連絡先区分": "当番"})
def runbook(d):
    before, after = (Counter(text(k) for k in items(d[c], True)) for c in ("入力キー", "出力キー"))
    target = text(d["連絡先区分"])
    errors = before != after or not before or max(before.values()) > 1
    return report({"欠落": sorted((before-after).elements()), "余分": sorted((after-before).elements()),
                   "入力重複": sorted(k for k, v in before.items() if v > 1),
                   "出力重複": sorted(k for k, v in after.items() if v > 1),
                   "照合手順案": ["対象日と抽出条件を照合する", "キーの出現回数を比較する",
                              f"作業を止め、差分と対象範囲を{target}に引き継ぐ" if errors else "金額や内容も別途照合し、承認を待つ"]},
                  errors, "空入力、キーの重複または差異があります。再実行の前に確定状況を確認してください")


@tool("incident", "観測記録をUTC順に並べ、最終正常と最初の検知を区別した初報案を作成",
      {"観測": [{"時刻": "2026-04-01T10:15+09:00", "種別": "検知", "内容": "帳票が未着"},
              {"時刻": "2026-04-01T10:00+09:00", "種別": "最終正常", "内容": "出力を確認"}],
       "確認済み影響": "帳票の閲覧遅延", "次報": "2026-04-01T11:00+09:00"})
def incident(d):
    times = []
    for r in rows(d["観測"], "時刻 種別 内容"):
        kind = text(r["種別"])
        check(kind in ("最終正常", "検知", "観測", "復旧確認"), "観測種別を確認してください")
        times.append({"時刻UTC": moment(r["時刻"]).isoformat(), "原時刻": r["時刻"], "種別": kind, "内容": text(r["内容"])})
    times.sort(key=lambda x: x["時刻UTC"])
    normal = [r["時刻UTC"] for r in times if r["種別"] == "最終正常"]
    alarm = [r["時刻UTC"] for r in times if r["種別"] == "検知"]
    next_at = moment(d["次報"]).isoformat()
    impact = text(d["確認済み影響"])
    first = alarm[0] if alarm else "未確認"
    draft = f"初回検知は{first}。確認済みの影響は「{impact}」です。発生時刻は未確定で、原因を調査中です。次報予定は{next_at}です。"
    return report({"時系列": times, "初回検知UTC": alarm[0] if alarm else None, "発生": "未確定", "原因": "調査中",
                   "確認済み影響": impact, "次報UTC": next_at, "初報案": draft},
                  not alarm or (normal and normal[-1] >= alarm[0]) or next_at <= times[-1]["時刻UTC"],
                  "初回検知と最終正常の関係、次報予定を確認してください")


@tool("ticket-triage", "期限切迫・回避不可・影響人数の順で仮整列し、同一事象の問合せを併記",
      {"問合せ": [{"ID": "T1", "事象": "表示遅延", "期限切迫": False, "回避可": True, "影響人数": 20},
               {"ID": "T2", "事象": "決算", "期限切迫": True, "回避可": False, "影響人数": 2}]})
def triage(d):
    seen, groups, ranking = set(), defaultdict(list), []
    for r in rows(d["問合せ"], "ID 事象 期限切迫 回避可 影響人数"):
        key = text(r["ID"])
        check(key not in seen, "問合せIDが重複しています")
        seen.add(key)
        groups[text(r["事象"])].append(key)
        flag(r["期限切迫"])
        flag(r["回避可"])
        integer(r["影響人数"])
        ranking.append(r.copy())
    ranking.sort(key=lambda x: (not x["期限切迫"], x["回避可"], -x["影響人数"]))
    dup = {k: v for k, v in groups.items() if len(v) > 1}
    return report({"仮順": ranking, "同一事象候補": dup, "基準": "期限切迫を優先し、回避不可、影響人数の順。同順位は入力順"},
                  dup, "同じ事象名の問合せは重複や影響範囲を確認してください。人数は合算していません")


@tool("kb-article", "対象版と読者権限が一致した検証済みの手順からFAQ案を作成",
      {"質問": "帳票が見つからない", "対象版": "v1", "読者権限": "閲覧者", "相談先区分": "サポート窓口",
       "手順": [{"版": "v1", "権限": "閲覧者", "確認済み": True, "操作": "対象月の表示を確認する", "期待": "当月を表示"}]})
def faq(d):
    question, version, role, contact = (text(d[k]) for k in ("質問", "対象版", "読者権限", "相談先区分"))
    steps, blocked = [], []
    for i, r in enumerate(rows(d["手順"], "版 権限 確認済み 操作 期待"), 1):
        pair = text(r["版"]), text(r["権限"])
        verified = flag(r["確認済み"])
        action, expect = text(r["操作"]), text(r["期待"])
        if pair != (version, role) or not verified:
            blocked.append(i)
        steps.append({"順": i, "操作": action, "期待結果": expect})
    if blocked:
        return {"要確認の手順番号": blocked, "_hold": "対象版、読者権限または確認状況に不一致があるため手順の掲載を保留します"}
    return {"下書き": {"質問": question, "対象版": version, "対象権限": role, "確認手順": steps,
                    "期待と違う場合": f"操作を止め、版と手順番号を{contact}に伝えてください"}}


def relative_daily(d):
    """連続する現地の午前0時が両端。暦日や夏時間規則そのものは推測しない。"""
    start = integer(d["開始UTC差分"], -720, 840)
    end = integer(d["終了UTC差分"], -720, 840)
    delay = d["終了から起動までの分"]
    minutes = 1440 + start - end
    check(minutes > 0, "実時間が正になるUTC差を確認してください")
    return {"区間時間": minutes / 60,
            "24時間固定時": "重複" if minutes < 1440 else "欠落" if minutes > 1440 else "一致",
            "ずれ秒": abs(minutes - 1440) * 60,
            "終了から起動までの秒": None if delay is None else integer(delay, -10**6, 10**6)*60,
            "_hold": "相対的な区間長のみ。暦日・地域の時差・実行履歴の一致は未確認"}
