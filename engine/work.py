"""Local planning, research and collaboration tools. Dates count calendar days."""
from datetime import date, timedelta
from graphlib import TopologicalSorter, CycleError
from collections import defaultdict
from functools import wraps

TOOLS = {}


def unknown(value):
    return value.casefold() in {"不明", "未定", "未確認", "未確定", "unknown", "？", "?", "-", "n/a"}


def validate(value, sample, key):
    if key == "品質確認済" and value is None:
        return
    if type(value) is not type(sample):
        raise ValueError(f"{key} の型を見本に合わせてください")
    if isinstance(sample, dict):
        if key == "論点" and "影響点" not in value:
            sample = {k: v for k, v in sample.items() if k != "影響点"}
        if value.keys() != sample.keys():
            raise ValueError(f"{key} の項目を確認してください")
        for name, shape in sample.items():
            validate(value[name], shape, name)
    elif isinstance(sample, list):
        # 空の見本は前提IDなど文字列の配列を表す。
        shape = sample[0] if sample else ""
        for item in value:
            validate(item, shape, key)
        if isinstance(shape, str) and len(set(value)) != len(value):
            raise ValueError(f"{key} に重複があります")
    elif isinstance(sample, str):
        if len(value) > 512:
            raise ValueError(f"{key} は512文字までの要点にまとめてください")
        if not value.strip() or value.strip() != value:
            raise ValueError(f"{key} は空欄や前後の空白を避けてください")
        if key in ("期限", "基準日", "終了日", "通常終了", "延長終了") and value != "未定":
            day(value)
    elif type(sample) is int and not (0 <= value <= 10**12):
        raise ValueError(f"{key} は0以上1兆以下の整数です")


def tool(key, desc, example):
    def register(fn):
        @wraps(fn)
        def checked(data):
            validate(data, example, "入力")
            for name, items in data.items():
                if isinstance(items, list) and items and isinstance(items[0], dict):
                    ids = [row["ID"] for row in items]
                    if len(set(ids)) != len(ids):
                        raise ValueError(f"{name} にIDの重複があります")
            try:
                return fn(data)
            except OverflowError:
                raise ValueError("対象期間が日付の範囲外です") from None
        TOOLS[key] = (desc, example, checked)
        return checked
    return register


def day(s):
    try:
        d = date.fromisoformat(s)
        if d.isoformat() == s:
            return d
    except ValueError:
        pass
    raise ValueError("日付は YYYY-MM-DD 形式で指定してください")


def check(condition, msg):
    if not condition:
        raise ValueError(msg)


def report(fields, hold=False, why="未確定の項目を確認してください"):
    if hold:
        fields["_hold"] = why
    return fields


def graph(rows):
    check(rows, "作業を1件以上指定してください")
    deps = {row["ID"]: row["前提"] for row in rows}
    unknown = sorted({key for ls in deps.values() for key in ls} - deps.keys())
    sorter = TopologicalSorter(deps)
    cycle, order = [], []
    try:
        sorter.prepare()
    except CycleError as e:
        cycle = e.args[1]
    # 循環に依存しない作業だけは、完了済み前提の照合に使える。
    while sorter.is_active():
        ready = sorter.get_ready()
        order.extend(ready)
        sorter.done(*ready)
    return deps, order, {"未登録": unknown, "循環": cycle}


@tool("asana-dependencies", "前提の欠落と循環例を検出し着手可能なIDを抽出",
      {"作業": [{"ID": "A", "完了": True, "前提": []}, {"ID": "B", "完了": False, "前提": ["A"]},
             {"ID": "C", "完了": False, "前提": ["B"]}]})
def dependencies(d):
    deps, order, out = graph(d["作業"])
    done = {r["ID"] for r in d["作業"] if r["完了"]}
    valid = set()
    for key in order:
        if key in done and valid.issuperset(deps[key]):
            valid.add(key)
    ready = [k for k, pre in deps.items() if k not in done and valid.issuperset(pre)]
    mismatch = sorted(done - valid)
    return report({**out, "前提": deps, "着手可能": ready, "完了矛盾": mismatch},
                  mismatch or out["未登録"] or out["循環"], "未登録・循環・完了の前提を計画担当と照合")


@tool("asana-risk", "起点の遅延日数から影響先と余裕超過を算出（各タスクの累積余裕を使用）",
      {"起点": "A", "遅延日": 3, "作業": [{"ID": "A", "前提": [], "余裕日": 0},
        {"ID": "B", "前提": ["A"], "余裕日": 1}, {"ID": "C", "前提": ["B"], "余裕日": 4}]})
def risk(d):
    deps, order, info = graph(d["作業"])
    start = d["起点"]
    check(start in deps, "起点が作業にありません")
    if info["循環"] or info["未登録"]:
        return report(info, True, "依存関係を確定するまで日程計算を保留")
    found = {start}
    for k in order:
        if found.intersection(deps[k]):
            found.add(k)
    diff = {r["ID"]: r["余裕日"]-d["遅延日"] for r in d["作業"] if r["ID"] in found}
    return {"起点": start, "影響先": sorted(found-{start}), "残余裕日": diff,
            "代替日程の相談先ID": [k for k, v in diff.items() if v < 0]}


@tool("asana-progress", "完了を除外し基準日より前の期限と依存待ちを別集計",
      {"基準日": "2026-04-02", "作業": [{"ID": "A", "期限": "2026-04-01", "完了": False, "前提": []},
        {"ID": "B", "期限": "2026-04-02", "完了": False, "前提": ["A"]},
        {"ID": "C", "期限": "未定", "完了": False, "前提": []}]})
def progress(d):
    tasks = d["作業"]
    status = dependencies({"作業": [{k: r[k] for k in ("ID", "完了", "前提")} for r in tasks]})
    now = day(d["基準日"])
    todo = {r["ID"]: r["期限"] for r in tasks if not r["完了"]}
    status.update({"超過": [k for k, v in todo.items() if v != "未定" and day(v) < now],
                   "待ち": sorted(todo.keys()-set(status["着手可能"])),
                   "期限なし": [k for k, v in todo.items() if v == "未定"]})
    return status


@tool("asana-project", "節目と必要日数から逆算（配列順・両端を含む暦日）",
      {"終了日": "2026-04-05", "成果物": "移行案", "工程": [
        {"ID": "設計", "日数": 3, "承認要": False, "終了条件": "設計書作成"},
        {"ID": "確認", "日数": 2, "承認要": True, "終了条件": "差分確認済み"}]})
def project(d):
    check(d["工程"], "工程がありません")
    end = day(d["終了日"])
    parts = []
    for r in reversed(d["工程"]):
        check(r["日数"] > 0, "工程は1日以上必要です")
        start = end-timedelta(days=r["日数"]-1)
        parts.append({**r, "開始": str(start), "終了": str(end)})
        if len(parts) < len(d["工程"]):
            end = start-timedelta(days=1)
    return {"成果物": d["成果物"], "工程案": parts[::-1],
            "承認の節目": [r["ID"] for r in d["工程"] if r["承認要"]]}


@tool("asana-task", "依頼を作業単位に分解し完了条件と前提を付けた下書きを作成",
      {"依頼": "集計の検算", "担当": "甲", "期限": "2026-05-01", "作業": [
          {"ID": "A", "操作": "比較する", "成果物": "差分表", "前提": [], "完了条件": "全明細を照合"}]})
def task(d):
    _, order, info = graph(d["作業"])
    drafts = [{"ID": r["ID"], "件名": r["操作"]+"　"+r["成果物"], "説明": d["依頼"],
             "担当": d["担当"], "期限": d["期限"], "完了条件": r["完了条件"], "前提": r["前提"]}
            for r in d["作業"]]
    return report({**info, "下書き": drafts, "順序案": [] if info["未登録"] or info["循環"] else order},
                  info["循環"] or info["未登録"] or "未定" in [d["担当"], d["期限"]],
                  "依存関係・担当・期限を確認")


@tool("asana-intake", "受付に必要な項目と窓口の競合を点検。緊急時は既定の手順へ",
      {"種類": "不具合", "窓口候補": ["保守"], "緊急": False, "記入済み": ["対象サービス", "症状"]})
def intake(d):
    fields = {"不具合": ["症状", "再現条件", "発生環境", "直前の操作", "期待結果", "実際の結果"],
            "権限申請": ["権限種別"], "端末紛失": ["判明時刻"], "その他": ["目的"]}
    check(d["種類"] in fields, "種類は不具合、権限申請、端末紛失、その他のいずれかです")
    req = ["対象サービス"]+fields[d["種類"]]
    missing = [k for k in req if k not in d["記入済み"]]
    out = {"必須欄": req, "未記入": missing, "候補": d["窓口候補"], "注意": "実IDや秘密は不要。再現条件は不明も可。自動通知なし"}
    if d["緊急"] or d["種類"] == "端末紛失":
        return report(out, True, "通常受付を待たず既定の緊急連絡手順を優先")
    return report(out, len(d["窓口候補"]) != 1 or missing, "未記入項目と一次窓口を確認")


@tool("asana-weekly", "期首・期末の未完IDと時系列イベントを突合し再開や取消を区別",
      {"期間": "第1週", "期首": ["A", "B"], "履歴": [{"ID": "1", "作業": "A", "変更": "完了"},
         {"ID": "2", "作業": "C", "変更": "追加"}], "期末": ["B", "C"]})
def weekly(d):
    state = set(d["期首"])
    seen = set(state)
    buckets = {k: [] for k in ("完了", "追加", "再開", "取消")}
    for r in d["履歴"]:
        action, k = r["変更"], r["作業"]
        check(action in buckets, "変更は完了、追加、再開、取消で指定")
        if action == "追加":
            check(k not in seen, "既存IDが再追加されています")
        opening = action in ("追加", "再開")
        check(opening != (k in state), "履歴と未完状態が矛盾しています")
        if opening:
            state.add(k)
        else:
            state.remove(k)
        seen.add(k)
        buckets[action].append(k)
    diff = sorted(state.symmetric_difference(d["期末"]))
    return report({"期間": d["期間"], "変更順の種別集計": buckets, "期末未完了": sorted(state),
                   "期首から持越し": sorted(state.intersection(d["期首"])), "期末との差": diff},
                  diff, "差のあるIDの変更順と移動を確認")


def weekly_counts(d):
    """件数で週末残を検算する。移動と再開を新規追加から区別する。"""
    validate(d, {"期間": "", "期首未完件数": 0, "追加件数": 0, "完了件数": 0,
                 "取消件数": 0, "再開件数": 0, "転入件数": 0, "転出件数": 0}, "入力")
    added = d["追加件数"] + d["再開件数"] + d["転入件数"]
    removed = d["完了件数"] + d["取消件数"] + d["転出件数"]
    remaining = d["期首未完件数"] + added - removed
    check(remaining >= 0, "期末未完件数が負になります。増減の重複や集計範囲を確認してください")
    return report({**d, "増加件数": added, "減少件数": removed, "期末未完件数": remaining},
                  True, "ID別照合は未確認です。期首・期末の未完IDと変更履歴を突き合わせてください")


@tool("asana-workload", "担当別の稼働と見積を分単位で照合し休暇と未見積を区別",
      {"枠": [{"ID": "甲", "稼働分": 480, "休暇分": 60}], "作業": [
        {"ID": "A", "担当": "甲", "見積分": 480, "見積済": True},
        {"ID": "B", "担当": "甲", "見積分": 0, "見積済": False}]})
def workload(d):
    free = {r["ID"]: r["稼働分"]-r["休暇分"] for r in d["枠"]}
    check(free and min(free.values()) >= 0, "稼働枠と休暇の重複を確認")
    scheduled = defaultdict(int)
    unknown = []
    for r in d["作業"]:
        check(r["担当"] in free, "担当の稼働枠がありません")
        if r["見積済"]:
            scheduled[r["担当"]] += r["見積分"]
        else:
            unknown.append(r["ID"])
    out = {k: {"予定分": scheduled[k], "余力分": max(0, v-scheduled[k]),
            "超過分": max(0, scheduled[k]-v)} for k, v in free.items()}
    return report({"担当別": out, "未見積": unknown}, unknown or any(v["超過分"] for v in out.values()),
                  "未見積を確定し超過分の延期または再配分を相談")


@tool("sprint-plan", "依存を先に満たし、残り人日に入る作業を優先順で選択（整数人日）",
      {"人日": 6, "レビュー人日": 1, "作業": [{"ID": "B", "前提": ["A"], "人日": 2},
        {"ID": "A", "前提": [], "人日": 3}, {"ID": "C", "前提": [], "人日": 2}]})
def sprint(d):
    deps, _, out = graph(d["作業"])
    capacity = d["人日"]-d["レビュー人日"]
    check(capacity >= 0, "レビュー工数が容量を超えています")
    selected = {}
    while True:
        r = next((r for r in d["作業"] if r["ID"] not in selected
                and selected.keys() >= set(r["前提"]) and r["人日"] <= capacity), None)
        if not r:
            break
        selected[r["ID"]] = r["人日"]
        capacity -= r["人日"]
    left = {k: ("容量不足" if selected.keys() >= set(v) else "前提待ち") for k, v in deps.items() if k not in selected}
    return report({**out, "着手順": list(selected), "作業人日": sum(selected.values()),
                   "残人日": capacity, "持越し": left}, out["循環"] or out["未登録"], "前提の整合を確認")


@tool("collaboration-meeting-to-asana", "合意した作業を既存の議事項目IDと照合し、未登録分のみ起票案へ",
      {"会議": "M1", "登録済": ["B"], "項目": [
        {"ID": "A", "作業": "仕様を照合する", "担当": "甲", "期限": "2026-04-05", "合意": True},
        {"ID": "B", "作業": "差分を共有する", "担当": "乙", "期限": "2026-04-06", "合意": True},
        {"ID": "C", "作業": "日程を調整する", "担当": "未定", "期限": "未定", "合意": False}]})
def meeting(d):
    check(d["項目"], "議事項目がありません")
    drafts, existing, pending = [], [], []
    for r in d["項目"]:
        if r["ID"] in d["登録済"]:
            existing.append(r["ID"])
        elif not r["合意"] or "未定" in (r["担当"], r["期限"], r["作業"]):
            pending.append(r["ID"])
        else:
            drafts.append({"出典": d["会議"], "項目ID": r["ID"], "件名": r["作業"],
                           "担当": r["担当"], "期限": r["期限"]})
    return report({"起票案": drafts, "既存": existing, "保留": pending}, pending, "保留分は合意・担当・期限を確認")


@tool("collaboration-spec-to-asana", "承認済み要件を設計と受入試験に展開。受入条件が未定なら保留",
      {"仕様版": "v2", "要件": [{"ID": "R1", "内容": "出力列の追加", "承認済": True, "受入条件": "末尾に日付列がある"}]})
def spec(d):
    check(d["要件"], "要件がありません")
    rows, pending = [], []
    for r in d["要件"]:
        k = r["ID"]
        if not r["承認済"] or "未定" in (r["受入条件"], r["内容"], d["仕様版"]):
            pending.append(k)
            continue
        for step, deps in (("設計", []), ("試験", [k+"-設計"])):
            rows.append({"ID": k+"-"+step, "元要件": k, "仕様版": d["仕様版"],
                         "件名": step+"　"+r["内容"], "前提": deps, "受入条件": r["受入条件"]})
    return report({"対応表": rows, "保留": pending}, pending, "版・承認・受入条件を確認")


@tool("collaboration-weekly-to-notion", "転記可能と確認済みのタスクだけを週報案に分類。権限の自動確認なし",
      {"期間": "第1週", "作業": [{"ID": "A", "要点": "試験済", "区分": "完了", "転記可": True},
                         {"ID": "B", "要点": "除外例", "区分": "来週", "転記可": False}]})
def digest(d):
    sections = {k: [] for k in ("完了", "来週", "相談")}
    removed = 0
    for r in d["作業"]:
        if not r["転記可"]:
            removed += 1
            continue
        check(r["区分"] in sections, "区分は完了、来週、相談で指定")
        sections[r["区分"]].append({"元ID": r["ID"], "要点": r["要点"]})
    return report({"期間": d["期間"], "週報案": sections, "除外件数": removed},
                  not any(sections.values()), "転記可能な作業がありません")


@tool("collaboration-incident-to-notion", "同一時間帯の記録を並べ直し未検証の原因を伏せて追跡先を整理",
      {"障害ID": "I1", "時間帯": "JST", "原因": "処理の遅延", "確認済": False, "次回確認": "2026-04-06",
       "記録": [{"ID": "2", "日付": "2026-04-05", "時刻": "10:40", "区分": "暫定復旧", "事実": "再開を確認"},
              {"ID": "1", "日付": "2026-04-05", "時刻": "10:10", "区分": "検知", "事実": "更新が停止"}],
       "恒久対応の未完ID": ["T1"]})
def incident(d):
    check(d["記録"], "記録がありません")
    for r in d["記録"]:
        day(r["日付"])
        t = r["時刻"]
        check(len(t) == 5 and t[2] == ":" and t.replace(":", "").isascii()
              and t[:2].isdigit() and t[3:].isdigit() and int(t[:2]) < 24 and int(t[3:]) < 60,
              "時刻は24時間制の HH:MM で指定")
    rows = sorted(d["記録"], key=lambda r: (r["日付"], r["時刻"]))
    verified = d["確認済"] and not unknown(d["原因"])
    overdue = unknown(d["次回確認"]) or day(d["次回確認"]) < day(rows[-1]["日付"])
    repeats = [r["ID"] for r in rows if "再発" in r["区分"]]
    reasons = []
    if repeats:
        reasons.append("再発記録の時刻と関連IDを障害対応責任者に示し、影響と最新状態を確認")
    if not verified or overdue:
        reasons.append("原因の根拠と追跡予定を確認")
    return report({"障害ID": d["障害ID"], "時間帯": d["時間帯"], "時系列": rows,
                   "原因": d["原因"] if verified else "未確認", "未完の恒久対応": d["恒久対応の未完ID"],
                   "次回確認": d["次回確認"], "再発の確認対象ID": repeats}, reasons, "。".join(reasons))


@tool("brief", "議事メモを決定・提案・作業に整理し未合意の決定を提案に戻す",
      {"議題": "次期対応", "記録": [{"ID": "1", "種別": "決定", "内容": "仕様確認", "合意": True},
         {"ID": "2", "種別": "決定", "内容": "一括移行", "合意": False}]})
def brief(d):
    result = {"決定": [], "提案": [], "作業": []}
    check(d["記録"], "議事記録がありません")
    pending = []
    for r in d["記録"]:
        kind = r["種別"]
        check(kind in result, "種別は決定、提案、作業で指定")
        if kind != "提案" and not r["合意"]:
            kind = "提案"
            pending.append(r["ID"])
        result[kind].append(r["内容"])
    return report({"議題": d["議題"], **result, "未合意ID": pending}, pending, "未合意の内容を再確認")


@tool("research-compare", "同一測定条件かつ必須要件を満たす候補の応答時間をミリ秒に統一（整数msか整数s）",
      {"条件": "100件の中央値", "測定": [
        {"ID": "A", "条件": "100件の中央値", "単位": "s", "値": 1, "必須充足": True},
        {"ID": "B", "条件": "100件の中央値", "単位": "ms", "値": 500, "必須充足": True}]})
def compare(d):
    results, excluded = {}, {}
    for r in d["測定"]:
        check(r["単位"] in ("ms", "s"), "単位はmsかsです")
        if not r["必須充足"]:
            excluded[r["ID"]] = "必須未達"
        elif r["条件"] != d["条件"]:
            excluded[r["ID"]] = "条件不一致"
        else:
            results[r["ID"]] = r["値"]*(1000 if r["単位"] == "s" else 1)
    return report({"条件": d["条件"], "比較対象ms": results,
                   "応答時間の昇順": sorted(results, key=results.get), "対象外": excluded},
                  len(results) < 2, "同一条件の比較対象を2件以上確認")


@tool("research-eol", "通常・契約済み延長の終了日から移行着手目安を暦日で逆算（日付不明は未定）",
      {"製品版": "サンプル v2", "基準日": "2026-03-15", "通常終了": "2026-05-01",
       "延長契約済": False, "延長終了": "未定", "移行日数": 30})
def eol(d):
    normal, extra = d["通常終了"], d["延長終了"]
    base = day(d["基準日"])
    if "未定" not in (normal, extra):
        check(day(extra) >= day(normal), "延長終了が通常終了より前です")
    end = extra if d["延長契約済"] else normal
    out = {"製品版": d["製品版"], "適用終了": end, "契約区分": "延長" if d["延長契約済"] else "通常"}
    if end == "未定":
        return report(out, True, "対象版と契約の終了日を一次資料で確認")
    start = day(end)-timedelta(days=d["移行日数"])
    return report({**out, "着手目安": str(start), "着手までの日数": (start-base).days},
                  start < base, "着手目安を過ぎています。日程と暫定措置を相談")


@tool("research-evidence", "対象版と時点の一致する根拠を支持と反証に分け、矛盾を検出",
      {"論点": "出力に対応するか", "版": "v1", "時点": "2026-03", "資料": [
        {"ID": "手順書", "版": "v1", "時点": "2026-03", "支持": True},
        {"ID": "検証記録", "版": "v1", "時点": "2026-03", "支持": False}]})
def evidence(d):
    out = {"支持": [], "反証": [], "条件外": [], "条件不明": []}
    for r in d["資料"]:
        group = "支持" if r["支持"] else "反証"
        if any(unknown(v) for v in (r["版"], r["時点"], d["版"], d["時点"])):
            group = "条件不明"
        elif (r["版"], r["時点"]) != (d["版"], d["時点"]):
            group = "条件外"
        out[group].append(r["ID"])
    conflict = bool(out["支持"] and out["反証"])
    return report({"論点": d["論点"], **out, "矛盾": conflict}, conflict or out["条件不明"] or not (out["支持"] or out["反証"]),
                  "対象版の記載と検証条件を突合" if conflict else "同条件の根拠を収集")


@tool("research-interview", "工程別に手順と実態の差、引継ぎの有無から聞き取り順と確認資料を選定",
      {"工程": [{"ID": "締め処理", "規定": "当日", "実態": "翌朝", "交替あり": True, "資料": "締め記録"}]})
def interview(d):
    check(d["工程"], "対象工程がありません")
    questions = []
    for r in d["工程"]:
        items = ["直近の一件を開始から完了まで順に教えてください。"]
        if r["規定"] != r["実態"]:
            items.append(f'手順の「{r["規定"]}」と観察した「{r["実態"]}」はどんな条件で変わりますか。')
        if r["交替あり"]:
            items.append("交替時に未完了を誰にどう知らせ、受領を何で確認しますか。")
        items.append(f'{r["資料"]}で照合できる箇所と、記録に残らない例外はありますか。')
        questions.append({"工程": r["ID"], "質問順": items})
    return {"聞き取り案": questions, "差異の確認先": [r["ID"] for r in d["工程"] if r["規定"] != r["実態"]]}


@tool("research-plan", "根拠未収集の論点を必須優先・影響点降順で並べ、結論を保留する条件を抽出",
      {"目的": "移行可否", "論点": [{"ID": "互換性", "必須": True, "影響点": 5, "確認先": "対応表", "根拠あり": False},
                             {"ID": "帳票", "必須": False, "影響点": 3, "確認先": "見本", "根拠あり": False}]})
def plan(d):
    check(d["論点"], "論点がありません")
    unscored = [r["ID"] for r in d["論点"] if "影響点" not in r]
    # 必須・任意の各区分内で、未採点は採点済みの後ろに入力順で仮置きする。
    todo = sorted((r for r in d["論点"] if not r["根拠あり"]),
                  key=lambda r: (r["必須"], "影響点" in r, r.get("影響点")), reverse=True)
    blockers = [r["ID"] for r in todo if r["必須"]]
    out = {"目的": d["目的"], "調査順": [{"論点": r["ID"], "確認先": r["確認先"]} for r in todo],
           "判断に必要な未収集項目": blockers}
    if unscored:
        return report({**out, "未採点": unscored}, True, "調査順は必須優先の仮順です。未採点の影響点と必須項目の根拠を確認してください")
    return report(out, blockers, "必須項目の根拠を取得するまで判断を保留")


@tool("research-poc", "同条件の処理時間を抽出し試行数・最大時間・費用上限に対する未達を算出",
      {"条件": "1000行", "最低回数": 2, "上限ms": 500, "予算円": 10000, "費用円": 6000,
       "試行": [{"ID": "1", "条件": "1000行", "時間ms": 410}, {"ID": "2", "条件": "1000行", "時間ms": 480}]})
def poc(d):
    check(d["最低回数"] > 0, "最低回数は1以上です")
    times = [r["時間ms"] for r in d["試行"] if r["条件"] == d["条件"]]
    over = [r["ID"] for r in d["試行"] if r["条件"] == d["条件"] and r["時間ms"] > d["上限ms"]]
    remaining = d["予算円"]-d["費用円"]
    short = max(0, d["最低回数"]-len(times))
    return report({"有効回数": len(times), "条件外回数": len(d["試行"])-len(times),
                   "追加必要回数": short, "最大ms": max(times, default=None), "上限超過ID": over, "予算残円": remaining},
                  short or over or remaining < 0, "予算・超過ID・試行不足を確認して継続を判断")


@tool("vendor-review", "同じ税区分・契約月数の見積を初期費と月額で比較。必須要件の不足を別掲（円）",
      {"月数": 3, "税区分": "税抜", "必須": ["保守"], "見積": [
        {"ID": "甲", "税区分": "税抜", "初期円": 1000, "月額円": 100, "対応": ["保守"]},
        {"ID": "乙", "税区分": "税抜", "初期円": 500, "月額円": 200, "対応": ["保守"]}]})
def vendor(d):
    check(d["月数"] > 0 and d["税区分"] in ("税込", "税抜"), "月数は正数、税区分は税込か税抜です")
    totals, excluded = {}, {}
    for r in d["見積"]:
        missing = sorted(set(d["必須"])-set(r["対応"]))
        if missing or r["税区分"] != d["税区分"]:
            excluded[r["ID"]] = {"不足": missing, "税区分": r["税区分"]}
        else:
            totals[r["ID"]] = r["初期円"]+r["月額円"]*d["月数"]
    cheapest = min(totals.values(), default=0)
    return report({"月数": d["月数"], "税区分": d["税区分"], "同条件総額円": totals,
                   "最小額との差円": {k: v-cheapest for k, v in totals.items()}, "比較外": excluded},
                  len(totals) < 2, "同じ条件の見積を追加で確認")


@tool("dx-trial", "同件数の試行で確認・例外の人手を含む合計時間と1件あたりの差を検算（入力は各合計分）",
      {"件数": 5, "従来分": 40, "試行作業分": 10, "確認分": 15, "例外分": 20, "品質確認済": True})
def trial(d):
    check(d["件数"] > 0 and d["従来分"] > 0, "件数と従来分は正数です")
    total = d["試行作業分"]+d["確認分"]+d["例外分"]
    saved = d["従来分"]-total
    why = "品質未確認です。試行の品質記録を確認してください" if d["品質確認済"] is None else "効果と品質を確認し試行の継続を判断"
    return report({"試行合計分": total, "短縮分": saved, "1件あたり短縮分": round(saved/d["件数"], 3),
                   "短縮率%": round(100*saved/d["従来分"], 2), "品質確認済": d["品質確認済"]},
                  saved <= 0 or not d["品質確認済"], why)


def poc_rate(d):
    """全試行を分母とし、成功率と失敗件数を独立に照合する。"""
    validate(d, {"試行数": 0, "成功数": 0, "成功率下限％": 0, "失敗件数上限未満": 0}, "入力")
    total, success = d["試行数"], d["成功数"]
    check(total > 0, "試行数は1以上です")
    check(success <= total, "成功数が試行数を超えています")
    check(d["成功率下限％"] <= 100, "成功率の下限は100％以下です")
    check(d["失敗件数上限未満"] > 0, "失敗件数の上限は1以上です")
    failures = total - success
    rate_ok = success * 100 >= total * d["成功率下限％"]
    count_ok = failures < d["失敗件数上限未満"]
    passed = rate_ok and count_ok
    return report({**d, "成功率％": success * 100 / total, "失敗件数": failures,
                   "成功率合格": rate_ok, "失敗件数合格": count_ok, "総合合格": passed},
                  not passed, "不合格です。成功率は下限以上、失敗件数は上限未満の両方が必要です")


def poc_percentile(d):
    """平均値からp95を推定せず、実測値がある場合だけ上限と比較する。"""
    measured = d.get("実測p95ms") if isinstance(d, dict) else None
    validate(d, {"平均ms": 0, "実測p95ms": None if measured is None else 0, "p95上限ms": 0}, "入力")
    if measured is None:
        return report({**d, "p95合格": None}, True, "平均値だけでは判定できません。同条件の実測p95を確認してください")
    passed = measured <= d["p95上限ms"]
    return report({**d, "p95合格": passed}, not passed, "不合格です。実測p95が上限を超えています")
