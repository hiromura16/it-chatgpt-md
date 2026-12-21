"""Pure tabular diagnostics for approved small extracts. Input row numbers start at 1."""
import re
from collections import Counter
from datetime import datetime, timezone, timedelta
from fractions import Fraction
from math import isfinite, prod
from statistics import mean, median

TOOLS = {}


def check(ok, msg="入力の列、型、件数、単位を確認してください"):
    if not ok:
        raise ValueError(msg)


def operation(name, description, sample):
    def register(fn):
        def calculate(d):
            check(isinstance(d, dict) and d.keys() == sample.keys(), "入力項目が見本と一致しません")
            return fn(d)
        TOOLS[name] = description, sample, calculate
        return fn
    return register


def array(a, size=None, *, empty=False):
    check(isinstance(a, list) and len(a) <= 2000 and (empty or a))
    if size is not None:
        check(len(a) == size)
    return a


def text(x):
    check(isinstance(x, str) and x.strip() and len(x) <= 200)
    return x


def number(x):
    check(type(x) in (int, float) and abs(x) <= 10**30)
    return x


def count(x):
    check(type(x) is int and 0 <= x <= 10**30, "件数・日数・位置は非負整数で指定してください")
    return x


def switch(x):
    check(type(x) is bool, "確認欄は true または false で指定してください")
    return x


def timestamp(x):
    """Preserve the offset and reject lossy conversion across partition or shift boundaries."""
    match = re.fullmatch(r"(\d{4}-\d\d-\d\dT\d\d:\d\d)(?::(\d\d)(?:\.(\d{1,6}))?)?"
                         r"(Z|[+-]\d\d:[0-5]\d)", text(x), re.ASCII)
    if match:
        minute, second, fraction, offset = match.groups()
        # Python 3.10 accepts three or six fractional digits only.
        second = second or "00"
        micros = (fraction or "").ljust(6, "0")
        offset = "+00:00" if offset == "Z" else offset
        try:
            return datetime.fromisoformat(f"{minute}:{second}.{micros}{offset}")
        except ValueError:
            pass
    raise ValueError("日時は時差付きのISO 8601で指定してください。秒の小数は6桁までです")


def stamp(x):
    try:
        return timestamp(x).astimezone(timezone.utc)
    except OverflowError:
        raise ValueError("UTC換算後の日時が範囲外です") from None


def rows(a, *types):
    for row in array(a):
        yield tuple(fn(v) for fn, v in zip(types, array(row, len(types))))


def result(data, warning=None):
    if warning:
        data['_hold'] = warning
    return data


def rate(x, y):
    check(x <= y, "内数が総数を超えています")
    return 100 * x / y if y else None


def table(d):
    check(isinstance(d, dict) and d and all(text(k) for k in d))
    return d


@operation("analytics-profile", "標本の複合キー、列別欠損、数値範囲を検査。nullと空文字を欠損扱い",
           {"キー": ["注文", "明細"], "標本": [{"注文": "A", "明細": 1}, {"注文": "A", "明細": 1}, {"注文": "B", "明細": None}]})
def profile(d):
    keys = list(map(text, array(d["キー"])))
    data = list(map(table, array(d["標本"])))
    fields = sorted(set().union(*data))
    check(set(keys) <= set(fields) and len(set(keys)) == len(keys) and len(fields) <= 100)
    for r in data:
        for x in r.values():
            if x is not None and not isinstance(x, str):
                number(x)
    missing = {}
    ranges = {}
    for k in fields:
        present = [r[k] for r in data if r.get(k) not in (None, "")]
        missing[k] = len(data) - len(present)
        if present and all(not isinstance(v, str) for v in present):
            ranges[k] = [min(present), max(present)]
    ids = Counter(tuple(r[k] for k in keys) for r in data if all(r.get(k) not in (None, "") for k in keys))
    duplicates = sum(v > 1 for v in ids.values())
    return result({"標本行数": len(data), "欠損数": missing, "数値範囲": ranges, "重複キー数": duplicates,
                   "キー欠損行数": len(data) - sum(ids.values())},
                  "標本内に欠損・重複候補あり。一行の定義と抽出条件を照合" if duplicates or any(missing.values()) else None)


@operation("analytics-weighted", "排他的な区分の内数と総数を別々に合算。単純平均と比較",
           {"内数と総数": [[10, 10], [9, 90]], "排他確認": True})
def weighted(d):
    pairs = list(rows(d["内数と総数"], count, count))
    percentages = [rate(a, b) for a, b in pairs]
    if not switch(d["排他確認"]) or None in percentages:
        return {"区分率％": percentages, "_hold": "母集団の重複または分母ゼロを確認"}
    x, y = map(sum, zip(*pairs))
    return {"区分率％": percentages, "分子合計": x, "分母合計": y, "統合率％": rate(x, y),
            "単純平均％": mean(percentages), "差pt": rate(x, y) - mean(percentages)}


@operation("analytics-cohort", "前期と当期の良品率を比較。各品種を前期の構成比で固定した場合の差も計算",
           {"品種別の前良品数と総数と今良品数と総数": {"A": [90, 100, 9, 10], "B": [5, 10, 50, 100]}})
def cohort(d):
    groups = {}
    for k, values in table(d["品種別の前良品数と総数と今良品数と総数"]).items():
        a, b, c, e = map(count, array(values, 4))
        if not b or not e:
            return {"_hold": "共通の構成比で比較できない品種があります", "対象": k}
        groups[k] = [rate(a, b), b, rate(c, e), e]
    base, now = [sum(r[i] for r in groups.values()) for i in (1, 3)]
    first = sum(r[0] * r[1] for r in groups.values()) / base
    fixed = sum(r[2] * r[1] for r in groups.values()) / base
    last = sum(r[2] * r[3] for r in groups.values()) / now
    return {"品種別の前期率％と総数と当期率％と総数": groups, "前期％": first, "当期％": last,
            "構成固定差pt": fixed - first, "構成変化分pt": last - fixed, "留意点": "原因の判定には条件差の確認が必要"}


@operation("analytics-trend", "前期・当期の実績差と稼働日当たりの差を分けて計算",
           {"実績": [200, 180], "稼働日": [20, 18], "欠測あり": False})
def trend(d):
    a, b = map(number, array(d["実績"], 2))
    x, y = map(count, array(d["稼働日"], 2))
    if switch(d["欠測あり"]) or not x or not y:
        return {"_hold": "欠測期間と稼働日数を確認してください"}
    return {"総差": b - a, "日平均": [a / x, b / y], "日平均差": b / y - a / x}


@operation("analytics-outliers", "同一単位の測定範囲を両端込みで判定。候補を除外した場合の感度も計算",
           {"観測": [5, 6, 7, 80], "範囲": [0, 10]})
def outliers(d):
    values = list(map(number, array(d["観測"])))
    lo, hi = map(number, array(d["範囲"], 2))
    check(lo <= hi)
    good = [x for x in values if lo <= x <= hi]
    bad = [i for i, x in enumerate(values, 1) if not lo <= x <= hi]
    return result({"範囲外行": bad, "全平均": mean(values), "全中央値": median(values),
                   "範囲内だけの平均": mean(good) if good else None},
                  "原票・単位・品質フラグを確認。自動削除なし" if bad else None)


@operation("data-check", "明細の計上対象フラグで整数値を再集計し報告値との差を検算。重複は削除しない",
           {"キーと値と対象": [["A", 5, True], ["B", 4, True], ["C", 3, False]], "報告値": 9, "集計単位": "値合計"})
def reconcile(d):
    details = list(rows(d["キーと値と対象"], text, number, switch))
    reported = number(d["報告値"])
    check(type(reported) is int and all(type(x) is int for _, x, _ in details))
    ids = Counter(k for k, x, y in details if y)
    unit = d["集計単位"]
    check(unit in (None, "キー数", "値合計"), "集計単位はキー数または値合計です")
    total = len(ids) if unit == "キー数" else sum(x for k, x, y in details if y)
    dup = [k for k in ids if ids[k] > 1]
    return result({"集計単位": unit or "値合計", "計算値": total, "報告との差": total - reported, "対象行数": sum(ids.values()),
                   "対象キー数": len(ids), "重複候補": dup},
                  "対象期間・除外条件・粒度を原票と確認" if total != reported or dup or not ids else None)


@operation("dashboard", "上限超過を警戒する比率指標の一覧を作成。分母ゼロは未算出",
           {"指標と内数と総数と上限％": [["不良", 2, 50, 3], ["保留", 0, 0, 2]]})
def dashboard(d):
    cards, missing, unset = [], [], []
    for i, row in enumerate(array(d["指標と内数と総数と上限％"]), 1):
        check(isinstance(row, list) and 3 <= len(row) <= 5)
        k, a, b = text(row[0]), count(row[1]), count(row[2])
        limit = number(row[3]) if len(row)>3 and row[3] is not None else None
        rule = row[4] if len(row)==5 else "超過"
        check(rule in ("以上", "超過") and (limit is None or 0 <= limit <= 100))
        pct = rate(a, b)
        if pct is None:
            missing.append(i)
            state = "未算出"
        elif limit is None:
            unset.append(i)
            state = "基準未設定"
        else:
            actual, threshold = Fraction(a*100, b), Fraction(str(limit))
            alert = actual >= threshold if rule == "以上" else actual > threshold
            state = ("警戒" if rule == "以上" else "上限超過") if alert else "上限内"
        cards.append({"指標": k, "分母": b, "割合％": pct, "判定": state})
    return result({"上段の指標": cards, "未算出行": missing, "基準未設定行": unset,
                   "下段": "期間別推移と更新時刻を併記"},
                  "分母ゼロと判定基準の未設定を別々に確認" if missing or unset else None)


def keys(a):
    return [text(x) if x is not None else None for x in array(a, empty=True)]


@operation("sql-joins", "文字列キーの等値結合で件数を予測。null同士は一致しない",
           {"左": ["A", "A", "B"], "右": ["A", "A", "A", "C"]})
def joins(d):
    a, b = Counter(keys(d["左"])), Counter(keys(d["右"]))
    matches = {k: v * b[k] for k, v in a.items() if k is not None and b[k]}
    orphan = sum(n for k, n in a.items() if k not in matches)
    many = {k: n for k, n in matches.items() if n > a[k]}
    return result({"内部結合行数": sum(matches.values()), "左不一致行数": orphan,
                   "左外部結合行数": sum(matches.values()) + orphan, "左行増幅キーと結合件数": many},
                  "複数一致の粒度と事前集約の可否を確認" if many else None)


@operation("sql-latest", "キー・整数時刻・連番・取消の順で入力。時刻と連番が最大の行を選んだ後に取消を除外",
           {"履歴": [["A", 1, 0, False], ["A", 1, 1, True], ["B", 3, 1, False]]})
def latest(d):
    last = {}
    for i, (k, t, s, cancel) in enumerate(rows(d["履歴"], text, count, count, switch), 1):
        rank = (t, s)
        if k not in last or rank > last[k][0]:
            last[k] = (rank, i, cancel)
        elif rank == last[k][0]:
            last[k] = (rank, None, None)
    ties = [k for k in last if last[k][1] is None]
    return result({"採用行": sorted(i for _, i, del_ in last.values() if i and not del_),
                   "取消行": sorted(i for _, i, del_ in last.values() if del_), "同順位": ties},
                  "タイブレーク条件を確認" if ties else None)


@operation("sql-nulls", "文字列の完全一致でNOT INと相関NOT EXISTSを検算。JSON nullはSQL NULL",
           {"外側": ["A", "B", None], "内側": ["A", None]})
def nulls(d):
    outer, inner = keys(d["外側"]), set(keys(d["内側"]))
    exists = [x is not None and x in inner for x in outer]
    return {"NOT IN": ["偽" if hit else "不明" if inner and (None in inner or x is None) else "真"
                      for x, hit in zip(outer, exists)],
            "NOT EXISTS": ["偽" if hit else "真" for hit in exists], "注意": "外側NULLも除く場合は別条件が必要"}


@operation("sql-plan", "同一計画の各行の推定件数と実測件数を比較。行番号は1始まり",
           {"推定と実測": [[0, 5], [5, 1000], [1000, 990]]})
def plan(d):
    pairs = list(rows(d["推定と実測"], count, count))
    errors = [y - x for x, y in pairs]
    return {"実測と推定の差": errors, "最大絶対差行": max(range(len(errors)), key=lambda i: abs(errors[i])) + 1,
            "実測倍率": [y / x if x else None for x, y in pairs], "追加確認": "反復数、読み取り量、待機時間を別に照合"}


@operation("sql-review", "予定対象キーと事前抽出した一致行を照合。キー重複・NULL・過不足で保留。SQL実行なし",
           {"原表": ["A", "B", "C"], "予定": ["A", "C"], "抽出": ["A", "C"], "復旧確認": True})
def review(d):
    source, expected, actual = [keys(d[k]) for k in ("原表", "予定", "抽出")]
    recovery = switch(d["復旧確認"])
    found = set(actual) - {None}
    hold = (not actual or any(None in arr or len(arr) != len(set(arr)) for arr in (source, expected, actual))
            or set(expected) != found or not found <= set(source) or not recovery)
    return result({"対象行": [i for i, k in enumerate(source, 1) if k in found],
                   "予定外件数": len(found - set(expected)), "抽出漏れ件数": len(set(expected) - found),
                   "対象外照合": "ロックと復旧可否、条件式自体は別途確認"},
                  "対象・一意性・復旧根拠を再確認" if hold else None)


@operation("bigquery-cost", "従量課金の単価と1回の課金バイトから月額を概算。無料枠・割引・税は除く",
           {"方式": "従量", "課金バイト": 549755813888, "月回数": 4, "TiB単価": 6.25})
def cost(d):
    unit = None if d["TiB単価"] is None else number(d["TiB単価"])
    billed = count(d["課金バイト"]) * count(d["月回数"])
    check((unit is None or unit >= 0) and d["方式"] in ("容量", "従量", None))
    if d["方式"] == "容量":
        return {"_hold": "容量課金は予約・自動拡張と稼働時間、契約単価を別途確認"}
    if unit is None or d["方式"] is None:
        return {"月間課金TiB": billed / 2**40,
                "_hold": "課金方式と従量課金のTiB単価を確認するまで月額は未算出"}
    return {"月間課金TiB": billed / 2**40, "月額概算": billed / 2**40 * unit,
            "注意": "処理バイトと課金バイトを区別。金額の通貨は入力単価と同じ"}


@operation("bigquery-jobs", "完了ジョブの待機と実行を分け、実行中の平均スロット数を計算。日時には時差が必要",
           {"作成": "2026-04-01T01:00Z", "開始": "2026-04-01T01:02Z", "終了": "2026-04-01T01:03Z",
            "slot_ms": 240000, "キャッシュ利用": False})
def jobs(d):
    created, start, end = [stamp(d[k]) for k in ("作成", "開始", "終了")]
    check(created <= start <= end, "作成、開始、終了の時系列を確認してください")
    wait, run = (start - created).total_seconds(), (end - start).total_seconds()
    slots = count(d["slot_ms"])
    cached = switch(d["キャッシュ利用"])
    return result({"待機秒": wait, "実行秒": run, "実行中の平均スロット数": slots / 1000 / run if run else None,
                   "次の確認": "同時実行と予約枠" if wait > run else "走査量と実行ステージ"},
                  "キャッシュ利用時や実行時間ゼロのジョブは比較から分ける" if cached or not run else None)


@operation("bigquery-partition", "時差付き日時の半開区間をUTC日次区画へ変換。対象時刻が区画列の場合の候補",
           {"始端": "2026-03-01T00:00+09:00", "終端": "2026-03-02T00:00+09:00", "取込時刻区画": False})
def partition(d):
    start, end = stamp(d["始端"]), stamp(d["終端"])
    check(start < end, "終端は始端より後にしてください")
    last = (end - timedelta(microseconds=1)).date()
    return result({"UTC始端": start.isoformat(), "UTC終端未満": end.isoformat(), "UTC最終日": str(last),
                   "UTC区画数": (last - start.date()).days + 1, "実時間": (end - start).total_seconds() / 3600,
                   "確認": "実スキャン量は事前見積もりで検証"},
                  "取込日時と対象日時のずれを調べ、遅着分を含めて再計算" if switch(d["取込時刻区画"]) else None)


@operation("bigquery-unnest", "親ごとの独立配列の要素数で直積と各配列をLEFT JOINした行数を比較。空・NULL配列は0",
           {"配列長": [[2, 3], [0, 1]]})
def unnest(d):
    data = array(d["配列長"])
    n = len(array(data[0]))
    check(n <= 16, "配列は親ごとに16列以内で指定してください")
    lengths = [list(map(count, array(r, n))) for r in data]
    cross = [prod(r) for r in lengths]
    left = [prod(max(1, v) for v in r) for r in lengths]
    return result({"親数": len(cross), "直積行数": sum(cross), "左展開行数": sum(left),
                   "直積で消える親行": [i for i, v in enumerate(cross, 1) if not v],
                   "親ごとの直積倍率": cross},
                  "親金額は親単位で検算。配列の位置対応と事前集計を確認" if any(v != 1 for v in cross) else None)


def multiple(value, base):
    if not base:
        return None
    ratio = value / base
    check(isfinite(ratio), "倍率が大きすぎます。測定値の単位を確認してください")
    return ratio


def nonnegative(x):
    check(number(x) >= 0, "時間や容量は0以上で指定してください")
    return x


@operation("spark-skew", "同じステージの成功タスクの実行秒と入力MBを中央値と比較",
           {"秒とMB": [[2, 1], [3, 1], [15, 10]]})
def skew(d):
    pairs = list(rows(d["秒とMB"], nonnegative, nonnegative))
    seconds, mb = zip(*pairs)
    longest, largest = max(seconds), max(mb)
    slow = [i for i, value in enumerate(seconds, 1) if value == longest]
    heavy = [i for i, value in enumerate(mb, 1) if value == largest]
    t, m = median(seconds), median(mb)
    warning = None
    if not t or not m or len(seconds) < 2:
        warning = "中央値ゼロまたは比較対象不足"
    elif set(slow).isdisjoint(heavy):
        warning = "最長時間と最大入力が別タスク。実行先別の負荷と再試行を確認"
    return result({"最長時間行": slow[0], "中央値秒": t, "入力中央値MB": m, "最長秒": longest,
                   "最長時間行一覧": slow, "最大入力行一覧": heavy, "最大入力MB": largest,
                   "最大入力倍率": multiple(largest, m), "最長行の時間倍率": multiple(longest, t),
                   "最長行の入力倍率": multiple(mb[slow[0] - 1], m),
                   "追加確認": "偏ったキー、GC時間、スピル、リトライを照合"}, warning)


@operation("spark-shuffle", "物理計画のExchangeごとのリモート読取MBを集計。書込側と二重計上しない",
           {"処理と転送MBとスピルMB": [["join", 240, 40], ["aggregate", 60, 0]]})
def shuffle(d):
    stages = list(rows(d["処理と転送MBとスピルMB"], text, nonnegative, nonnegative))
    total = sum(x for _, x, _ in stages)
    ordered = sorted(stages, key=lambda r: r[1], reverse=True)
    return {"総転送MB": total, "総スピルMB": sum(s for _, _, s in stages),
            "転送量降順": [{"処理": k, "転送MB": v, "比率％": rate(v, total), "スピルMB": s} for k, v, s in ordered],
            "次の確認": "上位の処理で列の削減・事前集約が結果の粒度を変えないか確認"}


@operation("spark-stream", "同一バッチの発生時刻を処理前の観測ウォーターマークと比較。時差付き日時を指定",
           {"境界": "2026-02-01T02:00Z", "発生と到着": [["2026-02-01T01:59Z", "2026-02-01T02:05Z"],
                                                ["2026-02-01T02:01Z", "2026-02-01T02:06Z"]]})
def streaming(d):
    mark = stamp(d["境界"])
    pairs = list(rows(d["発生と到着"], stamp, stamp))
    delays = [(b - a).total_seconds() for a, b in pairs]
    return result({"境界より前": [i for i, (a, b) in enumerate(pairs, 1) if a < mark],
                   "境界と一致": [i for i, (a, b) in enumerate(pairs, 1) if a == mark], "到着遅延秒": delays,
                   "注意": "破棄は未確定。ウィンドウ終端、出力モード、破棄件数を照合"},
                  "負の遅延あり。時計と時差を確認" if min(delays) < 0 else None)


@operation("spark-files", "対象ファイル数と合計MBから平均サイズと目標サイズでの最少ファイル数を試算",
           {"ファイル数": 10000, "合計MB": 1000, "目標上限MB": 128, "一覧秒": 35, "読込秒": 10})
def files(d):
    n, total, target = [count(d[k]) for k in ("ファイル数", "合計MB", "目標上限MB")]
    check(n and target, "ファイル数と目標上限は正の整数にしてください")
    listing, reading = nonnegative(d["一覧秒"]), nonnegative(d["読込秒"])
    return {"平均MB": total / n, "区画を無視した理論最少数": (total + target - 1)//target,
            "一覧秒と読込秒の差": listing - reading,
            "次の確認": "区画別のサイズ分布、一覧取得時間、実効並列度を照合。ファイル変更なし"}


@operation("lakehouse-layers", "業務キーごとに最大の整数版を残した場合の集計を試算。値は加算できる整数",
           {"業務キーと版と値": [["X", 1, 7], ["X", 1, 7], ["Y", 1, 5], ["Y", 2, 4]]})
def layers(d):
    data = list(rows(d["業務キーと版と値"], text, count, number))
    versions, latest_values = {}, {}
    conflicts = set()
    for key, v, x in data:
        check(type(x) is int)
        if versions.setdefault((key, v), x) != x:
            conflicts.add((key, v))
        if key not in latest_values or latest_values[key][0] < v:
            latest_values[key] = v, x
    return result({"生データ行数": len(data), "重複候補数": len(data) - len(set(data)),
                   "同一版の競合数": len(conflicts), "整形後のキー数": len(latest_values),
                   "最新版合計": None if conflicts else sum(x for v, x in latest_values.values())},
                  "同一版の値が異なるため原本と優先順位を確認" if conflicts else None)


def difference(before, after, label):
    return {"追加": sorted(after.keys() - before.keys()), "消失": sorted(before.keys() - after.keys()),
            label: sorted(k for k in before.keys() & after.keys() if before[k] != after[k])}


@operation("lakehouse-schema", "列名から型名への対応を完全一致で比較。改名は追加と消失の候補",
           {"変更前": {"数量": "INT", "金額": "INT"}, "変更後": {"数量": "INT", "金額": "DECIMAL", "通貨": "STRING"}})
def schema(d):
    a, b = table(d["変更前"]), table(d["変更後"])
    for x in (a, b):
        for t in x.values():
            text(t)
    diff = difference(a, b, "型変更")
    diff["型の対応"] = {k: [a[k], b[k]] for k in diff["型変更"]}
    return result(diff, "下流の列指定・型変換・既定値・NULL許容を確認" if any(diff.values()) else None)


@operation("lakehouse-snapshot", "同一抽出条件の2版をキー別に比較。値は加算できる整数、キー欠落は差額計算上0",
           {"旧版": {"A": 1, "B": 2}, "新版": {"B": 3, "C": 4}, "同一条件": True})
def snapshot(d):
    a, b = d["旧版"], d["新版"]
    for x in (a, b):
        check(isinstance(x, dict))
        for k, v in x.items():
            text(k)
            check(type(number(v)) is int)
    if not switch(d["同一条件"]):
        return {"_hold": "絞り込み・時差・粒度・単位をそろえて再抽出"}
    diff = difference(a, b, "更新")
    diff["増減内訳"] = {k: sum(b.get(i, 0) - a.get(i, 0) for i in ids) for k, ids in diff.items()}
    diff["合計差"] = sum(b.values()) - sum(a.values())
    return diff


@operation("lakehouse-retention", "必要復旧日数とメタデータ履歴・実ファイル・再処理元の保持日数を別々に比較",
           {"復旧日数": 12, "履歴保持日数": 7, "ファイル保持日数": 10, "原本保持日数": 30})
def retention(d):
    need, hist, files_, raw = [count(d[k]) for k in ("復旧日数", "履歴保持日数", "ファイル保持日数", "原本保持日数")]
    return result({"履歴不足日数": max(0, need - hist), "実ファイル不足日数": max(0, need - files_),
                   "原本不足日数": max(0, need - raw), "設定上の直接参照上限日数": min(hist, files_),
                   "注意": "実在版・削除履歴・再処理用コードと復旧試験で確認。設定だけでは復旧を保証できない"},
                  "保持不足あり。履歴参照と原本再処理の経路を個別に確認" if min(hist, files_, raw) < need else None)
