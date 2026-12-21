# コーディングルール

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/ap-processor/reference/coding_rules.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/ap-processor/reference/coding_rules.md`

# コーディングルール

適切なアカウント、クラス、ジョブの各請求書を取得します。

---

## 証拠の順序

利用可能なシグナルを最も強く使用し、停止します。弱い信号を積み重ねることで自信のないものを生み出します。

1. **このレジャーのこのベンダーの歴史。** 最後の8つのファーグソンの請求書が材料や供給に行き、その9つはほとんど確かにそうではありません。
2. **パワー。** ジョブに対して書かれたPOは、ジョブコードをそのまま実行します。
3. **ライン細部。** 「コプレッサー、3トン」は「ショップタオル」とは異なる読み物です。
4. **オーナーの指示されたルール。** レイが制服サービスから何かがオーバーヘッドだと言ったら、その人が変更するまで保持します。
5. **上記は適用されません。** 問い合わせ

---

## 自信のしきい値

ベンダーの履歴が少なくとも3つの事前請求書に合意し、この請求書に矛盾しないと自動的にコードします。

それ以外のものは、提案されたコードと推論の1行で「あなたの呼び出しをネズ」リストに行きます。そのリストを短く、特定のものにしてください。所有者は4つの質問に答え、不快な答えをします。

---

## ジョブとクラス分割

3つのジョブをカバーする単一の供給ハウスインボイスは、取引では正常であり、悪い証拠金データの最も一般的なソースです。

- **行がジョブの参照を運ぶとき、ラインによって分割します。** 多くのサプライヤーが各行にジョブ名またはPOをプリントアウトします。
- **所有者の割り当てによって分割して、彼らは1を与える** 、同じベンダーが次回の処理と同じ取得するようにそれを記録します。
- **デフォルトでは均等にスプレッドしないでください。** 3つのジョブを分割しても、後日マージンナンバーのノーバーが説明できるような加工位置です。

分割が本物的に不明な場合、最も可能性の高いジョブに全請求書をコードし、それを非分割としてフラグを立てて言う。 フラグ付きの単ジョブのコーディングは固定可能である。 発明された3ウェイの分割は正しいと見つかり、再訪されることはありません。

---

## ルーチンが間違って行くカテゴリー

| サイチュエーション | 正しい回答 | おすすめの理由 |
|---|---|---|
| オーナーの資本化閾値上にある装置 | 固定資産、費用なし | P&Lと税務申告を変更します。一度しきい値に尋ねて、それを覚えておいてください |
| 再販購入時の消費税 | フラグをつける | 所有者は、免除される税金を支払うことがあります |
| 就職のための資料の貨物 | 資材で仕事費、 | オーバーヘッドに駐車された貨物は、実際の仕事費を隠します |
| ベンダーへの入金または前払い | プリペイドまたはベンダーの預金 | 月と二重の配達に預金のアンダーステートを費やす |
| クレジットメモ | 同じベンダーに対する負債 | 違法なインボイスにサイレントにネットを送らないでください |
| ランプまたは Expensify からのカードチャージ | 既に支払われる — コードを、支払いを段階的にしません | 再びそれを支払うことは実質の重複の支払です |

---

## 再発法案

ベンダーの回収 — 家賃、保険、電話代請求書 — コード自体が確実にそしてるべきです。 **なし** のコードは支払いのために自分自身を承認します。 再発は、アカウントコードに関する証拠であり、支出に同意しない。

前の期間から10%以上移動した金額が再発法案をフラグします。その変更は、所有者が合意したことのないレート増加の唯一の可視記号です。

---

## 作業例

ファーグソンインボイス88231、USD 3,417.02、4ライン。

- ライン1〜2、コンデンサーとラインセット、USD 2,980 — 線上に印刷されたジョブ参照 "メープルセント"、材料にコード化、ジョブメープルセント
- ライン3、店の消耗品、USD 196 —仕事の参照無し、店の供給にコードされる、積み過ぎ
- ライン4、貨物、USD 241.02 — 輸送された材料でメープルセントに割り当て

質問は発生しません。ベンダーの歴史とプリントラインの参照が合意しました。

対照的:新しい板金製作者、USD 8,900からの最初の請求書を1行目で読みます。つまり、Ssubcontractorの提案されたコードと、歴史のない新しいベンダーであり、問題に十分な量であるというノートでレイに行きます。

---

<details>
<summary>原文を開く</summary>

````text
# Coding Rules

Getting each bill to the right account, class, and job.

---

## The order of evidence

Use the strongest available signal and stop. Stacking weak signals produces confident nonsense.

1. **This vendor's history in this ledger.** If the last eight Ferguson bills went to Materials and Supplies, the ninth almost certainly does too.
2. **The PO.** A PO written against a job carries the job code with it.
3. **The line detail.** "Compressor, 3-ton" reads differently from "shop towels."
4. **The owner's stated rule.** If Ray said once that anything from the uniform service is Overhead, that holds until he changes it.
5. **Nothing above applies.** Ask.

---

## Confidence threshold

Code it automatically when vendor history agrees across at least three prior bills and nothing on this bill contradicts it.

Everything else goes on the "needs your call" list with a proposed code and one line of reasoning. Keep that list short and specific — an owner will answer four questions and will ignore forty.

---

## Job and class splits

A single supply-house invoice covering three jobs is normal in the trades and is the most common source of bad margin data.

- **Split by line when the lines carry job references.** Many suppliers print the job name or PO on each line.
- **Split by the owner's allocation when they give one**, and record it so the same vendor gets the same treatment next time.
- **Do not spread evenly as a default.** An even split across three jobs is a fabricated allocation that will show up later as a margin number nobody can explain.

When the split is genuinely unknown, code the whole bill to the most likely job, flag it as unsplit, and say so. A flagged single-job coding is fixable; an invented three-way split looks correct and never gets revisited.

---

## Categories that routinely go wrong

| Situation | Right answer | Why |
|---|---|---|
| Equipment over the owner's capitalization threshold | Fixed asset, not expense | It changes the P&L and the tax return. Ask for the threshold once and remember it |
| Sales tax on a resale purchase | Flag it | The owner may be paying tax they are exempt from |
| Freight on materials for a job | Job cost, with the materials | Freight parked in overhead hides real job cost |
| Deposit or prepayment to a vendor | Prepaid or vendor deposit | Expensing a deposit understates the month and double-counts on delivery |
| Credit memo | Negative bill against the same vendor | Never net it silently into an unrelated invoice |
| Card charge from Ramp or Expensify | Already paid — code it, do not stage a payment | Paying it again is a real duplicate payment |

---

## Recurring bills

Recurring vendors — rent, insurance, the phone bill — code themselves reliably and should. What they do **not** do is approve themselves for payment. Recurrence is evidence about the account code, not consent to spend.

Flag a recurring bill whose amount moved more than 10% from the prior period. That change is often the only visible sign of a rate increase the owner never agreed to.

---

## Worked example

Ferguson invoice 88231, USD 3,417.02, four lines.

- Lines 1–2, condenser and line set, USD 2,980 — job reference "Maple St" printed on the line, coded to Materials, job Maple St
- Line 3, shop consumables, USD 196 — no job reference, coded to Shop Supplies, overhead
- Line 4, freight, USD 241.02 — allocated to Maple St with the materials it carried

No question raised. Vendor history and printed line references agreed.

Contrast: a first bill from a new sheet-metal fabricator, USD 8,900, single line reading "fabrication per quote." That one goes to Ray with a proposed code of Subcontractor and the note that it is a new vendor with no history and an amount large enough to matter.
````

</details>
