"""Notion用の資料検算とページ下書き。入力は許可済みの構造化された抜粋だけ。"""
import html
import re
from collections import defaultdict
from datetime import date, timedelta

TOOLS = {}


def check(ok, message):
    if not ok:
        raise ValueError(message)


def validate(value, example):
    check(type(value) is type(example), "型が見本と違います。数値と文字列を確認してください")
    if type(value) is dict:
        check(value.keys() == example.keys(), "項目は見本と同じ名前・数にしてください")
        for k in example:
            validate(value[k], example[k])
    elif type(value) is list:
        check(len(value) <= 2000, "対象を2000件以内に絞ってください")
        for item in value:
            validate(item, example[0])
    elif type(value) is int:
        check(0 <= value <= 1000000, "件数と日数は0〜1000000の整数にしてください")
    elif type(value) is str:
        check(value == value.strip() and value.replace("　", " ").isprintable() and len(value) <= 500,
              "各値は前後の空白・改行なしの500文字以内で指定してください")


def tool(name, desc, *, validator=validate, **sample):
    def register(fn):
        def run(d):
            validator(d, sample)
            for k, value in d.items():
                if type(value) is str:
                    check(value, f"{k}は必須です")
                if isinstance(value, list) and isinstance(sample[k][0], dict):
                    check(value, f"{k}の行を指定してください")
                    if "ID" in sample[k][0] and name != "relations":
                        unique([row["ID"] for row in value])
            return fn(d)
        TOOLS["notion-" + name] = (desc, sample, run)
        return run
    return register


def unique(values):
    check(all(values) and len(set(values)) == len(values), "識別子・項目名の空欄や重複を確認してください")


def day(text):
    try:
        value = date.fromisoformat(text)
        if value.isoformat() == text:
            return value
    except ValueError:
        pass
    raise ValueError("日付は実在する日をYYYY-MM-DD形式で指定してください")


def shift(text, delta):
    try:
        return (day(text) + timedelta(days=delta)).isoformat()
    except OverflowError:
        raise ValueError("日付の計算範囲を超えました") from None


def md(text):
    return re.sub(r"([\\`*_{}\[\]()#+.!|~@])", r"\\\1", html.escape(text or "未設定"))


def required(row, keys):
    check(all(row[k] for k in keys.split()), f"次の欄は必須です　{keys}")


def known(value):
    # マニュアルで「不明」と記入する項目を実在する識別子や確認済みの情報と区別する。
    return value.casefold() not in {"", "不明", "未定", "未確認", "未設定", "未記入", "要確認", "unknown", "tbd", "?"}


def hold(result, condition, why):
    if condition:
        result["_hold"] = why
    return result


def section(title, entries):
    return "## " + title + "\n" + ("\n".join("- " + e for e in entries) or "記載なし")


@tool("formula", "日付のみの期限式を完了優先で設計し、基準日の前後を検算する",
      基準日="2026-04-02", 明細=[{"ID": "A", "期限": "2026-04-01", "完了": False}])
def formula(d):
    base = d["基準日"]
    day(base)

    def classify(row):
        due = row["期限"]
        if due:
            day(due)
        status = ("完了" if row["完了"] else "未設定" if not due else
                  "超過" if due < base else "本日" if due == base else "予定")
        return dict(row, 判定=status)
    tests = [{"期限": t, "完了": done} for t, done in
             [("", True), ("", False), (shift(base, -1), False), (base, False), (shift(base, 1), False)]]
    return {"判定表": [classify(r) for r in d["明細"]], "検算": [classify(x) for x in tests],
            "数式案": 'ifs(prop("完了"), "完了", empty(prop("期限")), "未設定", prop("期限") < today(), "超過", prop("期限") == today(), "本日", "予定")',
            "前提": "期限は時刻なし、完了はチェック欄。today()が基準日となる環境で別途確認。実機未検証"}


@tool("views", "未完了を期限順に並べ、未設定を別のビューに分ける。閲覧権限は別途確認",
      基準日="2026-04-02", 明細=[{"ID": "T1", "期限": "", "完了": False},
                            {"ID": "T2", "期限": "2026-04-02", "完了": False}])
def views(d):
    rows = formula(d)["判定表"]
    pending = [r for r in rows if not r["完了"]]
    return {"期限順": sorted((r for r in pending if r["期限"]), key=lambda r: (r["期限"], r["ID"])),
            "期限未設定": [r["ID"] for r in pending if not r["期限"]],
            "完了除外件数": len(rows) - len(pending), "条件": "未完了かつ期限あり、期限の昇順。空欄は別ビュー。権限は変化しない"}


@tool("relations", "親子の関連延べ件数と子の実数を分け、未設定・参照先なし・子のない親を検出",
      親ID=["P1", "P2"], 子=[{"ID": "C1", "親": "P1"}, {"ID": "C2", "親": "P1"}, {"ID": "C3", "親": ""}])
def relations(d):
    unique(d["親ID"])
    counts = dict.fromkeys(filter(known, d["親ID"]), 0)
    unique([(r["ID"],r["親"]) for r in d["子"]])
    children = {r["ID"] for r in d["子"]}
    check(all(known(child) for child in children), "子の識別子を確認してください")
    blank, dangling = [], []
    for row in d["子"]:
        parent = row["親"]
        if parent in counts:
            counts[parent] += 1
        elif not known(parent):
            blank.append(row["ID"])
        else:
            dangling.append(row["ID"])
    return hold({"件数": counts, "未設定": blank, "参照先なし": dangling, "子の総数": len(children),
                 "関連延べ件数": sum(counts.values()),
                 "関連案": "親ごとの子IDを数え、全体の実数は子IDを一意に数える"},
                blank or dangling or len(counts) != len(d["親ID"]), "親未設定や不明な参照を解消するまで集計の確定を保留")


@tool("database", "台帳行の識別子と日付を検査する。行番号は1始まり、空文字は未設定",
      行=[{"識別子": "001", "名称": "資料A", "日付": "2026-04-01"}, {"識別子": "1", "名称": "資料B", "日付": ""},
         {"識別子": "001", "名称": "資料C", "日付": ""}])
def database(d):
    ids = defaultdict(list)
    missing = []
    for i, row in enumerate(d["行"], 1):
        if row["日付"]:
            day(row["日付"])
        if row["識別子"]:
            ids[row["識別子"]].append(i)
        if not row["識別子"] or not row["名称"]:
            missing.append(i)
    dup = {k: v for k, v in ids.items() if len(v) > 1}
    return hold({"プロパティ案": {"識別子": "文字列・必須・重複検査", "名称": "タイトル・必須", "日付": "日付・空欄可"},
                 "重複行": dup, "必須欄不足": missing, "日付未設定件数": sum(not r["日付"] for r in d["行"])},
                dup or missing, "重複と必須欄を確認してください。先頭ゼロは保持します")


@tool("permissions", "閲覧者の別名を親継承・個別共有の和集合と照合。グループは展開済みが前提",
      ページ="P1", 想定=["業務担当"], 継承=["業務担当", "外部"], 個別=["業務担当"], 共有リンク=False)
def permissions(d):
    for k in ["想定", "継承", "個別"]:
        unique(d[k])
    unknown = [k for k in ("想定", "継承", "個別") if not all(map(known, d[k]))]
    if unknown or not known(d["ページ"]):
        return {"対象": d["ページ"], "未確認欄": unknown + ([] if known(d["ページ"]) else ["ページ"]),
                "_hold": "対象ページと閲覧者を特定できるまで権限の比較は保留"}
    expected = set(d["想定"])
    actual = set(d["継承"]) | set(d["個別"])
    return hold({"対象": d["ページ"], "範囲外": sorted(actual - expected), "不足": sorted(expected - actual),
                 "親から": d["継承"], "個別": d["個別"], "別途確認": "グループ、埋め込み、リンク先の実効権限"},
                expected != actual or d["共有リンク"], "閲覧差分・共有リンクの到達範囲を管理担当に確認")


@tool("license", "暦日で通知期限を逆算し最低契約席を差し引く。解約可否は規約を確認",
      契約=[{"ID": "A", "更新日": "2026-05-01", "通知前暦日": 30, "契約席": 20, "利用席": 13, "最低席": 16}])
def license_table(d):
    rows = []
    for r in d["契約"]:
        seats = r["契約席"]
        check(seats >= max(r["利用席"], r["最低席"]), "契約席数と利用席・最低席を照合してください")
        rows.append(dict(r, 通知期限=shift(r["更新日"], -r["通知前暦日"]),
                         未使用=seats - r["利用席"], 削減候補上限=seats - max(r["利用席"], r["最低席"])))
    return {"更新表": sorted(rows, key=lambda r: r["通知期限"]), "要確認": "通知の到達条件、休日、減席可能時期。解約・減席は未実施"}


@tool("review-cycle", "最終確認日と周期から期限を算出し、影響度の高い記事を先に表示",
      基準日="2026-04-10", 記事=[{"ID": "A", "最終確認": "2026-04-01", "周期日": 7, "影響度": 2},
                              {"ID": "B", "最終確認": "", "周期日": 30, "影響度": 3}])
def review_cycle(d):
    day(d["基準日"])
    result = {"超過": [], "本日": [], "予定": [], "未設定": []}
    for r in sorted(d["記事"], key=lambda r: -r["影響度"]):
        check(r["周期日"] > 0 and 1 <= r["影響度"] <= 5, "周期日は正の整数、影響度は1〜5です")
        if not r["最終確認"]:
            result["未設定"].append(r["ID"])
            continue
        due = shift(r["最終確認"], r["周期日"])
        check(r["最終確認"] <= d["基準日"], "最終確認日が基準日より後です")
        status = "超過" if due < d["基準日"] else "本日" if due == d["基準日"] else "予定"
        result[status].append(dict(r, 次回確認=due))
    return hold(result, result["未設定"], "未設定の記事は編集日で代用せず確認記録を照会")


@tool("meeting", "議事を区分し、決定と提案を分けたページ草案と宿題を作成",
      件名="帳票の見直し", 記録=[{"区分": "決定", "内容": "一部で試行", "担当": "", "期限": ""},
                           {"区分": "保留", "内容": "全体展開", "担当": "", "期限": ""},
                           {"区分": "宿題", "内容": "試行結果を集計", "担当": "担当A", "期限": "2026-04-08"}])
def meeting(d):
    groups = {k: [] for k in ["決定", "提案", "保留", "宿題"]}
    missing = []
    for i, r in enumerate(d["記録"], 1):
        check(r["区分"] in groups and r["内容"], "区分は決定・提案・保留・宿題。内容も必須です")
        if r["期限"]:
            day(r["期限"])
        task = r["区分"] == "宿題"
        if task and not (known(r["担当"]) and r["期限"]):
            missing.append(i)
        suffix = f'（{md(r["担当"])}／{md(r["期限"])}）' if task or r["担当"] or r["期限"] else ""
        groups[r["区分"]].append(("[ ] " if task else "") + md(r["内容"]) + suffix)
    page = ["# " + md(d["件名"])] + [section(k, v) for k, v in groups.items()]
    return hold({"下書き": "\n\n".join(page), "宿題の不足行": missing}, missing, "担当か期限を確認")


@tool("manual", "版と操作権限を比較し、手順を止める箇所と引継ぎを生成する。役割名は完全一致",
      版="v2", 読者="閲覧者", 操作=[{"手順": "対象ページを開く", "期待表示": "対象版", "担当": "閲覧者"},
                            {"手順": "承認依頼", "期待表示": "依頼済み", "担当": "編集者"}])
def manual(d):
    steps = []
    handoff = ""
    for i, r in enumerate(d["操作"], 1):
        required(r, "手順 期待表示 担当")
        if not all(map(known, [d["版"], d["読者"], *r.values()])):
            handoff = f'{i}番目の操作の前で停止し、版、読者・担当の権限、手順と期待表示を確認'
            break
        if d["読者"] != r["担当"]:
            handoff = f'{i}番目の操作「{md(r["手順"])}」の前で停止し、{md(r["担当"])}へ引き継ぐ案。権限変更・連絡は未実施'
            break
        steps.append(f'{i}. {md(r["手順"])} → {md(r["期待表示"])}を確認')
    return hold({"対象版": d["版"], "操作手順": "\n".join(steps) or "該当なし", "引継ぎ": handoff or "なし",
                 "異常時": "表示が異なればその場で停止。再操作せず反映状況を正規の方法で照会。未反映と確認できた場合だけ手順を再確認"},
                handoff, "操作に必要な条件が未確認、または読者と操作担当が異なります")


@tool("wiki", "質問を分類ごとに整理し、正本IDのない項目を作成候補に分ける",
      項目=[{"分類": "利用", "問い": "どこで申請する？", "正本ID": "P1"}, {"分類": "利用", "問い": "変更方法は？", "正本ID": ""}])
def wiki(d):
    topics = defaultdict(list)
    gaps = []
    destinations = defaultdict(set)
    for r in d["項目"]:
        required(r, "分類 問い")
        if known(r["正本ID"]):
            key = (r["分類"], r["問い"])
            destinations[key].add(r["正本ID"])
            topics[r["分類"]].append(md(r["問い"]) + " → " + md(r["正本ID"]))
        else:
            gaps.append(r["問い"])
    conflicts = [list(k) for k, v in destinations.items() if len(v) > 1]
    return hold({"ホーム案": "\n\n".join(section(md(k), v) for k, v in topics.items()),
                 "作成候補": gaps, "複数正本": conflicts}, conflicts or gaps, "正本を確定するまでリンク作成は保留")


@tool("adr", "選択肢と採択IDを照合し、利点と代償を併記した判断記録を作成",
      判断ID="D2", 旧判断="D1", 背景="日次では確認が遅れる", 採択ID="B", 再検討条件="処理量が倍増",
      候補=[{"ID": "A", "方式": "日次", "利点": "転送回数が少ない", "代償": "最大1日待つ"},
          {"ID": "B", "方式": "毎時", "利点": "確認が早い", "代償": "転送回数が増える"}])
def adr(d):
    check(d["判断ID"] != d["旧判断"], "旧判断に自身は指定できません")
    check(d["採択ID"] in {r["ID"] for r in d["候補"]}, "採択IDが候補にありません")
    lines = []
    for r in d["候補"]:
        required(r, "方式 利点 代償")
        tag = "採択" if r["ID"] == d["採択ID"] else "見送り"
        lines.append(f'{tag} {md(r["ID"])} {md(r["方式"])} ／ 利点 {md(r["利点"])} ／ 代償 {md(r["代償"])}')
    return {"判断記録案": "\n\n".join(["# " + md(d["判断ID"]), md(d["背景"]), section("比較", lines),
                              "再検討条件　" + md(d["再検討条件"]), "以前の判断　" + md(d["旧判断"])])}


@tool("catalog", "連携元と連携先を採番し、送受信方向と停止時の対応漏れを抽出",
      連携=[{"ID": "F1", "業務": "検収", "送信元": "受領", "受信先": "在庫", "周期": "毎時", "確認日": "2026-04-01",
           "停止時": "送信を保留", "再送": "手動", "重複防止": "伝票ID", "保管期限": "7日", "期限後": ""}])
def catalog(d):
    codes = {}
    systems = {}
    missing = {}
    edges = []
    for r in d["連携"]:
        required(r, "業務 送信元 受信先")
        if r["確認日"]:
            day(r["確認日"])
        business = codes.setdefault(r["業務"], f"B{len(codes) + 1}")
        src, dest = [systems.setdefault(r[k], f"S{len(systems) + 1}") for k in ("送信元", "受信先")]
        edges.append(f'{business}　{src} → {dest}（{r["ID"]}）')
        gaps = [k for k, v in r.items() if not known(v)]
        if gaps:
            missing[r["ID"]] = gaps
    return hold({"業務仮ID": codes, "システム仮ID": systems, "依存図": edges, "台帳": d["連携"], "確認待ち": missing},
                missing, "記録の空欄を確認。再送や重複防止の可否は推定しません")


@tool("cleanup", "用途が一致するページを集約し、承認済み正本候補と内容差・参照元を検出",
      ページ=[{"ID": "A", "用途": "申請", "要点": "締切は金曜", "承認済": True, "参照元": ["X"]},
          {"ID": "B", "用途": "申請", "要点": "締切は木曜", "承認済": False, "参照元": ["Y"]}])
def cleanup(d):
    groups = defaultdict(list)
    result = []
    review = []
    for r in d["ページ"]:
        required(r, "用途 要点")
        unique(r["参照元"])
        groups[r["用途"]].append(r)
    for use, rows in groups.items():
        if len(rows) < 2:
            continue
        approved = [r["ID"] for r in rows if r["承認済"]]
        facts = defaultdict(list)
        for r in rows:
            facts[r["要点"]].append(r["ID"])
        result.append({"用途": use, "承認済み候補": approved, "内容別ID": dict(facts),
                       "参照元": {r["ID"]: r["参照元"] for r in rows}})
        if len(facts) > 1 or len(approved) != 1:
            review.append(use)
    return hold({"統合候補": result, "要確認": review, "移行順案": ["内容と承認を照合", "参照元と権限を確認", "試行と復元確認"]},
                review, "内容差または正本候補数を確認。統合・削除は未実施")


@tool("digest", "ページごとに手順変更と表記修正を束ね、発効日・操作の不足を抽出",
      更新=[{"ページ": "A", "区分": "手順変更", "変更点": "確認欄を追加", "発効日": "2026-05-01", "操作": "確認欄を記入"},
          {"ページ": "A", "区分": "表記修正", "変更点": "誤字を修正", "発効日": "", "操作": ""}])
def digest(d):
    groups = {"手順変更": defaultdict(list), "表記修正": defaultdict(list)}
    missing = set()
    for r in d["更新"]:
        required(r, "ページ 変更点")
        category = r["区分"]
        check(category in groups, "区分は手順変更か表記修正です")
        if r["発効日"]:
            day(r["発効日"])
        if category == "手順変更" and not (r["発効日"] and known(r["操作"])):
            missing.add(r["ページ"])
        groups[category][r["ページ"]].append(r)
    result = {k: dict(v) for k, v in groups.items()}
    return hold(dict(result, 要確認=sorted(missing)), missing, "発効日・必要な操作を確認")


@tool("glossary", "見出し語と別名の索引を作成し、複数の定義に結びつく語を抽出",
      用語=[{"ID": "A", "見出し語": "注文", "別名": ["オーダー"], "定義": "顧客の注文", "対象業務": "受注", "出典": "用語集1"},
          {"ID": "B", "見出し語": "指図", "別名": ["オーダー"], "定義": "製造の指示", "対象業務": "生産", "出典": "用語集2"}])
def glossary(d):
    terms = defaultdict(list)
    meanings = defaultdict(set)
    for r in d["用語"]:
        required(r, "見出し語 定義 対象業務 出典")
        labels = [r["見出し語"]] + r["別名"]
        unique(labels)
        for label in labels:
            terms[label].append(r["ID"])
            meanings[label].add(r["定義"])
    conflicts = {k: terms[k] for k, v in meanings.items() if len(v) > 1}
    return hold({"索引": dict(terms), "同名異義候補": conflicts, "定義表": d["用語"]}, conflicts, "業務ごとの意味を確認")


@tool("handover", "次回期限が早い順に定例表を作り、未引継ぎ・担当未定を抽出",
      定例=[{"ID": "印刷", "次回": "2026-04-01", "実施者": "担当A", "確認者": "担当B", "依存先": "月末集計", "引継済": False}])
def handover(d):
    for r in d["定例"]:
        day(r["次回"])
    rows = sorted(d["定例"], key=lambda r: r["次回"])
    todo = [r["ID"] for r in rows if not r["引継済"]
            or not all(known(r[k]) for k in ("実施者", "確認者", "依存先"))]
    return hold({"定例表": rows, "直近の期限": rows[0]["次回"], "引継ぎ確認": todo},
                todo, "担当者・依存先・引継ぎ状況を確認。依存なしは「なし」と明記")


@tool("knowledge", "症状から対象版限定の診断記事を作り、同一条件で異なる対処を検知",
      症状="集計が表示されない", 対象版="v2", 検索語=["集計", "空欄"], 適用外="旧版",
      分岐=[{"確認": "対象月が空欄", "暫定策": "対象月を確認", "恒久策": "入力規則を見直す", "関連記録": "R1"}])
def knowledge(d):
    unique(d["検索語"])
    options = defaultdict(set)
    steps = []
    for r in d["分岐"]:
        required(r, "確認 暫定策 恒久策 関連記録")
        options[r["確認"]].add((r["暫定策"], r["恒久策"]))
        steps.append(section(md(r["確認"]), [k + "　" + md(r[k]) for k in ("暫定策", "恒久策", "関連記録")]))
    conflicts = [k for k, v in options.items() if len(v) > 1]
    missing = [i for i, r in enumerate(d["分岐"], 1) if not all(map(known, r.values()))]
    page = ["# " + md(d["症状"]), "対象　" + md(d["対象版"]), "適用外　" + md(d["適用外"])]
    return hold({"記事案": "\n\n".join(page + steps), "検索語": d["検索語"], "対処不一致": conflicts, "未確認行": missing},
                conflicts or missing or not known(d["対象版"]) or not known(d["適用外"]),
                "対象版・適用外、分岐の不足や対処の食い違いを確認")


@tool("migration", "旧ID・単位ごとに移行先を突合し、未移行と添付・内部リンク・権限・版履歴の未照合を抽出",
      旧ID=["A", "B"], 対応=[{"旧": "A", "単位": "本文", "新": "X", "添付": True, "内部リンク": True, "権限": True, "版履歴": False}],
      戻し方="試行先の共有を停止し旧版へ案内を戻す")
def migration(d):
    unique(d["旧ID"])
    sources = set(d["旧ID"])
    mapped = defaultdict(set)
    reverse = defaultdict(set)
    missed = []
    seen = set()
    for r in d["対応"]:
        required(r, "旧 単位 新")
        a, b = r["旧"], r["新"]
        check(a in sources, "指定された旧IDが一覧にありません")
        key = (a, r["単位"], b)
        check(key not in seen, "同じ旧ID・単位・新IDが複数あります")
        seen.add(key)
        gaps = [k for k, v in r.items() if v is False or (isinstance(v, str) and not known(v))]
        if gaps:
            missed.append({"対応": list(key), "未照合": gaps})
        if not all(map(known, key)):
            continue
        mapped[a].add(b)
        reverse[b].add(a)
    def multiple(groups):
        return {k: sorted(v) for k, v in groups.items() if len(v) > 1}
    missing = sorted(sources - set(mapped))
    return hold({"未移行": missing, "確認待ち": missed, "分割": multiple(mapped), "統合": multiple(reverse),
                 "戻し方": d["戻し方"], "前提": "trueは照合済み。旧ID内の全単位が網羅されたかは別に確認"},
                missing or missed or not known(d["戻し方"]) or d["戻し方"] == "なし",
                "未移行、未照合、戻し方を確認するまで切替を保留")


@tool("onboarding", "権限の有無と閲覧・操作の別で初日と初週の課題を振り分ける",
      課題=[{"ID": "案内", "閲覧のみ": True, "利用可": True, "確認課題": "相談先を説明", "代替": ""},
          {"ID": "登録", "閲覧のみ": False, "利用可": False, "確認課題": "練習用に登録", "代替": "記入例を読む"}])
def onboarding(d):
    result = {"初日": [], "初週": [], "申請待ち": [], "代替演習": []}
    missing = []
    for r in d["課題"]:
        required(r, "確認課題")
        if r["利用可"]:
            result["初日" if r["閲覧のみ"] else "初週"].append([r["ID"], r["確認課題"]])
        else:
            result["申請待ち"].append(r["ID"])
            if r["代替"]:
                result["代替演習"].append([r["ID"], r["代替"]])
            else:
                missing.append(r["ID"])
    return hold(dict(result, 代替不足=missing), missing, "権限がなくても実施できる代替演習を確認")


@tool("release-notes", "反映済みと適用予定を分け、利用者の操作変更と制約を日付順にまとめる",
      変更=[{"対象": "入力画面", "状態": "適用予定", "日付": "2026-04-01", "変更前": "自由入力", "変更後": "一覧選択",
           "必要操作": "候補を選ぶ", "制約": "候補にない値は要相談"}])
def release_notes(d):
    groups = {"反映済み": [], "適用予定": []}
    missing = []
    def key(r):
        return (r["日付"], r["対象"], r["変更前"], r["変更後"])
    statuses = defaultdict(set)
    for r in d["変更"]:
        statuses[key(r)].add(r["状態"])
    for r in sorted(d["変更"], key=lambda r: r["日付"]):
        day(r["日付"])
        required(r, "対象 変更前 変更後")
        check(r["状態"] in groups, "状態は反映済みか適用予定です")
        if len(statuses[key(r)]) > 1:
            if r["対象"] not in missing:
                missing.append(r["対象"])
            continue
        if not all(map(known, r.values())) or r["変更前"] == r["変更後"]:
            missing.append(r["対象"])
        groups[r["状態"]].append("　".join(md(r[k]) for k in ("日付", "対象", "変更前")) + " → " + md(r["変更後"])
                                + " ／ 操作　" + md(r["必要操作"]) + " ／ 制約　" + md(r["制約"]))
    return hold({"下書き": "\n\n".join(section(k, v) for k, v in groups.items()), "要確認": missing},
                missing, "反映状態の矛盾、変更差分、必要操作、制約を確認。該当しなければ「なし」と記入")


@tool("research", "適用版に一致する出典を問い別にまとめ、回答の食い違いと証拠不足を抽出",
      対象版="v2", 問い=["保存期間"], 資料=[{"ID": "旧版", "版": "v1", "問い": "保存期間", "回答": "7日", "箇所": "第1節"},
                               {"ID": "新版", "版": "v2", "問い": "保存期間", "回答": "10日", "箇所": "第2節"}])
def research(d):
    unique(d["問い"])
    check(d["問い"], "問いを指定してください")
    groups = {k: defaultdict(list) for k in d["問い"]}
    excluded = []
    for r in d["資料"]:
        required(r, "版 問い 回答 箇所")
        if not all(map(known, r.values())) or r["版"] != d["対象版"] or r["問い"] not in groups:
            excluded.append(r["ID"])
        else:
            groups[r["問い"]][r["回答"]].append([r["ID"], r["箇所"]])
    gaps = {k: "回答不一致" if v else "根拠なし" for k, v in groups.items() if len(v) != 1}
    return hold({"対象版": d["対象版"], "対象外": excluded, "根拠表": {k: dict(v) for k, v in groups.items()},
                 "未解決": gaps, "再調査": "対象版の改訂時または未解決の出典確認時。回答は文字列の完全一致で比較"},
                gaps, "未解決の問いは正本を確認")


def validate_risks(d, sample):
    check(type(d) is dict and d.keys() == sample.keys(), "基準日と案件を確認してください")
    if d["基準日"] is not None:
        validate(d["基準日"], sample["基準日"])
    check(type(d["案件"]) is list and len(d["案件"]) <= 2000, "案件は2000件以内の配列にしてください")
    fields = dict(sample["案件"][0], 兆候="")
    for row in d["案件"]:
        check(type(row) is dict and {"ID", "発生済"} <= row.keys(), "案件のIDと発生済は必須です")
        check(row.keys() <= fields.keys(), "案件に未定義の項目があります")
        for key, value in row.items():
            validate(value, fields[key])


@tool("risks", "発生済みの問題と将来のリスクを分け、次回確認を過ぎた案件と対応漏れを抽出",
      validator=validate_risks,
      基準日="2026-04-01", 案件=[{"ID": "R1", "発生済": False, "影響": "出荷遅延", "予防": "残数確認",
                             "発動条件": "残数ゼロ", "対応": "担当へ相談", "次回確認": "2026-03-31"}])
def risks(d):
    base = d["基準日"]
    if base is not None:
        day(base)
    result = {"問題": [], "リスク": [], "本日までに確認": [], "不足欄": {}}
    for row in sorted(d["案件"], key=lambda r: r.get("次回確認", "")):
        r = row.copy()
        for field in ("影響", "予防", "発動条件", "対応", "次回確認"):
            r.setdefault(field, "")
        if r["次回確認"]:
            day(r["次回確認"])
            if base is not None and r["次回確認"] <= base:
                result["本日までに確認"].append(r["ID"])
        issue = r["発生済"]
        result["問題" if issue else "リスク"].append(r)
        fields = ["影響", "対応", "次回確認"] + ([] if issue else ["予防", "発動条件"])
        gaps = [k for k in fields if not known(r[k])]
        if gaps:
            result["不足欄"][r["ID"]] = gaps
    if base is None:
        result["期限判定"] = "保留"
        return hold(result, True, "基準日が未設定のため期限判定を保留。案件別の不足欄を確認")
    return hold(result, result["不足欄"], "対応と確認予定を補完")


@tool("spec", "要求ID順の対応表から合意済みの受入例を作成し、提案と検証条件の不足を分離",
      目的="登録漏れを防ぐ", 版="v2", 要求=[{"ID": "R1", "内容": "空欄の登録を防止", "合意済": True,
                                  "条件": "必須欄が空欄", "期待結果": "警告が表示される"}])
def spec(d):
    checks = []
    missing = []
    proposed = []
    for r in sorted(d["要求"], key=lambda r: r["ID"]):
        required(r, "内容")
        if not r["合意済"]:
            proposed.append(r)
        elif not all(known(r[k]) for k in ("内容", "条件", "期待結果")):
            missing.append(r["ID"])
        else:
            checks.append({"要求ID": r["ID"], "内容": r["内容"], "受入例": r["条件"] + " → " + r["期待結果"]})
    return hold({"目的": d["目的"], "版": d["版"], "受入例": checks, "未合意案": proposed, "受入条件不足": missing},
                missing, "合意済み要求に対応する検証条件を確認")


@tool("template", "検索属性と本文を振り分けて初期値入りの雛形と記入例を作る。空欄と該当なしを区別",
      名称="確認記録", 項目=[{"欄": "分類", "検索用": True, "必須": True, "初期値": "", "例": "帳票"},
                        {"欄": "確認内容", "検索用": False, "必須": True, "初期値": "", "例": "前月と合計が一致"}])
def template(d):
    unique([r["欄"] for r in d["項目"]])
    result = {}
    for source, key in [("初期値", "雛形"), ("例", "記入例")]:
        props = {}
        sections = []
        gaps = []
        for r in d["項目"]:
            value = r[source]
            name = r["欄"]
            if r["必須"] and value in ("", "該当なし"):
                gaps.append(name)
            if r["検索用"]:
                props[name] = value or "未記入"
            else:
                sections.append("## " + md(name) + "\n" + md(value or "未記入"))
        result[key] = {"属性": props, "本文": "\n\n".join(["# " + md(d["名称"])] + sections), "記入必須": gaps}
    return hold(result, result["記入例"]["記入必須"], "記入例の必須欄を確認")
