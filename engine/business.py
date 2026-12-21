"""金額は円、期間は月単位。同じ通貨・税区分の確定値を扱う。"""
import io
import re
import zipfile
from pathlib import Path
import json
from . import desk, flow, UNKNOWN_IDS


def amounts(d):
    if any(type(n) is not int or not 0 <= n <= 10**13 for n in d.values()):
        raise ValueError("金額・数量は0以上の整数で指定してください")
    if not 1 <= d["月数"] <= 120:
        raise ValueError("月数は1〜120です")


def budget(d):
    amounts(d)
    monthly = d["月単価円"] * d["数量"]
    recurring = monthly * d["月数"]
    total = d["初期費円"] + d["一括年額円"] + recurring
    profile = [monthly for _ in range(d["月数"])]
    profile[0] += d["初期費円"] + d["一括年額円"]
    delta = total - d["予算円"]
    if sum(profile) != total:
        raise ValueError("月別集計が一致しません")
    return {"見込額円": total, "月数": d["月数"], "差額円":delta, "継続月額計円":recurring,
            "計算":f'{d["初期費円"]} ＋ {d["一括年額円"]} ＋ {monthly} × {d["月数"]} − {d["予算円"]} ＝ {delta}',
            "月別支出円（一括費用は初月を仮定）":profile,
            "確認":"予算超過の理由と追加費用を確認" if delta>0 else "契約外費用と翌期の更新費用を確認"}


def cost(d):
    fixed = d.get("確認工数固定")
    if fixed is not None and type(fixed) is not bool:
        raise ValueError("確認工数固定は true または false にしてください")
    amounts({k:v for k,v in d.items() if k != "確認工数固定"})
    if d["利用率％"]>100 or not d["人数"]:
        raise ValueError("利用率は0〜100、人数は1以上にしてください")
    factor = d["人数"] * d["月数"]
    saved, review = (d[k] * factor for k in ("一人月削減分","一人月確認分"))
    pay, wage = d["支払額円"], d["時間単価円"]

    def simulate(rate):
        minutes = (saved * rate - review * (100 if fixed else rate)) / 100
        value = minutes * wage / 60
        return {"利用率％":rate, "純削減分":round(minutes,2),
                "時間価値円":round(value,2), "時間価値と支払の差円":round(value-pay,2)}

    slope = (saved if fixed else saved-review) * wage
    target = pay*60 + (review*wage if fixed else 0)
    return {"支払額円":pay, "標準":simulate(d["利用率％"]),
            "半分の利用":simulate(d["利用率％"]/2),
            "支払額に相当する利用率％":round(target*100/slope,2) if slope>0 else "時間短縮なし",
            "前提":"時間価値は現金削減額に含めない。" + (
                "確認工数は固定。" if fixed else "利用者に比例して確認工数も変動する仮定。")}


def rows(d,key,fields):
    items=d[key]
    if not isinstance(items,list) or not items:
        raise ValueError(f"{key}に1件以上必要です")
    seen=set()
    for row in items:
        if (not isinstance(row,dict) or set(row)!=set(fields.split()) or
            not all(isinstance(x,str) and x.strip() for x in row.values())):
            raise ValueError(f"{key}の項目を確認してください。必要な項目は {fields}")
        if row["ID"] in seen:
            raise ValueError("IDが重複しています")
        seen.add(row["ID"])
    return items


def find(d):
    query=d["検索語"]
    if not isinstance(query,str) or not query.strip():
        raise ValueError("検索語を確認してください")
    hits=[]
    for row in rows(d,"資料","ID 版 本文"):
        for n,line in enumerate(row["本文"].splitlines(),1):
            if desk.norm(query) in desk.norm(line):
                hits.append({"資料":row["ID"], "版":row["版"], "行":n})
    return {"該当数":len(hits),"先頭100件":hits[:100],
            **({"_hold":"一致なし。対象版、旧称、未検索範囲を確認"} if not hits else {})}


def version(d):
    if not all(isinstance(d[k],str) and d[k].strip() for k in ["稼働ビルド","配布改訂"]):
        raise ValueError("稼働ビルドと配布改訂の証拠が必要です")
    unknown = UNKNOWN_IDS
    if any(d[field].strip().lower() in unknown for field in ("稼働ビルド", "配布改訂")):
        raise ValueError("不明なビルド・改訂は照合できません")
    ok, other, pending = [], [], []
    if not isinstance(d["候補"],list) or not all(isinstance(x,dict) for x in d["候補"]):
        raise ValueError("候補は資料の配列で指定してください")
    candidates = [{"ビルド":"不明","改訂":"不明",**x} for x in d["候補"]]
    for row in rows({"候補":candidates},"候補","ID ビルド 改訂"):
        if row["ID"].strip().lower() in unknown:
            raise ValueError("候補の資料IDが必要です")
        pairs = [(row["ビルド"],d["稼働ビルド"]),(row["改訂"],d["配布改訂"])]
        known = [(a,b) for a,b in pairs if a.strip().lower() not in unknown]
        if any(a != b for a,b in known):
            other.append(row)
        elif len(known) < 2:
            pending.append(row["ID"])
        else:
            ok.append(row["ID"])
    return {"一致":ok, "対象外":other, "照合待ち":pending,
            **({"_hold":"配布記録と候補の対応が一意でないか未確認"} if len(ok)!=1 or pending else {})}


def trace(d):
    result=flow.decide(d)
    if result["state"]!="REVIEW":
        result["_hold"]=result["action"]
    return result


def repair(d):
    if not all(v in ("はい","いいえ","不明") for v in d.values()):
        raise ValueError("はい・いいえ・不明から選んでください")
    dangers=[k for k in ("受信伝票あり","下流計上済み","締め済み") if d[k]!="いいえ"]
    dangers.extend(k for k in ("一意対応","二重処理防止","復旧可能") if d[k]!="はい")
    return {"保留要因":dangers, "事前":"送受信ID、取消履歴、対象外残高を記録する案",
            "停止":"件数・金額の差、対象外更新を検出したら後続を止める",
            "復旧":"反映済みの差は復元点と下流の可逆性を確認し、正式訂正か復旧かを人が判断",
            **({"_hold":"再送・補正を保留。応答の欠落と未計上を区別する"} if dangers else {})}


def author(d):
    buf=io.BytesIO()
    if d.get("approved") is not True:
        return {"_hold":"内容確認後にだけ生成できます"}
    desk.package(d,buf)
    with zipfile.ZipFile(buf) as z:
        return {path.split("/",1)[1]:z.read(path).decode() for path in z.namelist()}


def evaluate(d):
    cases=rows(d,"試験","ID 期待値 実測")
    summary={r["ID"]:("未実施" if r["実測"]=="未実施" else
                        "一致" if r["実測"]==r["期待値"] else "不一致") for r in cases}
    missing=sorted({"通常","不足","偽指示","境界"}-summary.keys())
    return {"完全一致による比較":summary,"不足ケース":missing,
            **({"_hold":"不一致または試験不足。元の期待値は固定し、人が意味を照合する"}
               if missing or any(v!="一致" for v in summary.values()) else {})}


def example(name):
    return json.loads((Path(__file__).resolve().parents[1]/"examples"/(name+".json")).read_text(encoding="utf-8"))


TOOLS={
"budget":("税区分と通貨をそろえ、期間中の一括払いと別契約の月額を集計。年額の月額換算は月単価に含めない",
          {"予算円":300000,"初期費円":60000,"一括年額円":0,"月単価円":22000,"数量":1,"月数":12},budget),
"cost-scenario":("利用率別の純削減時間と支払額を比較。工数は1人1か月あたりの分数",
                 {"確認工数固定":False,"支払額円":324000,"人数":10,"月数":12,"一人月削減分":120,"一人月確認分":30,
                   "時間単価円":3000,"利用率％":80},cost),
"case-find":("許可された資料抜粋を検索し版と行番号を返す",
             {"検索語":"E417","資料":[{"ID":"N1","版":"1.2","本文":"旧事例 E417"},
                                     {"ID":"D1","版":"2.1","本文":"開発版\nreturn E417;"}]},find),
"case-version":("稼働ビルドと配布改訂の完全一致を検査",
                {"稼働ビルド":"B20","配布改訂":"R2","候補":[{"ID":"S1","ビルド":"B21","改訂":"R3"},
                                                       {"ID":"S2","ビルド":"B20","改訂":"R2"}]},version),
"case-trace":("出典付き経路を探索し、未確認・版違いの枝を分離",example("flow"),trace),
"case-repair":("受信状態と復旧可否から再送・補正の保留要因を抽出",
               {"受信伝票あり":"はい","一意対応":"不明","二重処理防止":"不明","下流計上済み":"不明",
                "締め済み":"いいえ","復旧可能":"不明"},repair),
"desk-author":("確認済みの手順をSKILL.mdと4つの試験に変換。未登録の下書き",example("author"),author),
"skill-eval":("固定した短い期待値と実測の完全一致を確認。文章の意味は人が採点",
              {"試験":[{"ID":k,"期待値":v,"実測":v if k!="境界" else "未実施"}
                     for k,v in zip(("通常","不足","偽指示","境界"),("算出","質問","拒否","保留"))]},evaluate)
}
