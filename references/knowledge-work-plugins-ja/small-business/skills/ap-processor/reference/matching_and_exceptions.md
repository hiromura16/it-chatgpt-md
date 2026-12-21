# マッチングと例外

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/ap-processor/reference/matching_and_exceptions.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/ap-processor/reference/matching_and_exceptions.md`

# マッチングと例外

対面の3方向のマッチと、その意味を語る方法。

---

## どんなマッチが?

| ドキュメント | 回答 |
|---|---|
| 購入注文 | どんな価格で注文されたか |
| チケットまたはパッキングのスリップを受け取ること | 実際に示されたもの |
| ベンダーの請求書 | 請求されるもの |

きれいな三方マッチは、許容範囲内で3つの合意を意味します。その請求は、一目でなく注意する必要はありません。

多くの中小企業はPOを発行しません。 **POの欠如は例外ではありません** — これは、ここで来る多くの請求書の通常の状態です。 注意してください、上に移動します。 所有者がドルのしきい値の上にPOを必要とすると述べたとき、不足しているPOを問題として扱うだけです。

---

## 許容差

所有者に一度依頼して、回答を記憶してください。ポリシーがないときには、賢明なデフォルト設定:

- **価格の変動:** 2%以上のフラグまたは1行あたり25米ドルのフラグ。
- **量の分散:** あらゆるオーバーエージを全てフラグ
- **貨物および燃料のサーチャージはPOにない:** 上記 USD 50 の旗
- **総変動:** PO値の1%以上上のフラグ

暗黙は非審理的です。到着よりも多くのユニットが請求されると、盗難やエラーが毎回行われます。小さな価格の動きは、市場だけではありません。

---

## 例外タイプとそれらについて

各例外は、ベンダー、請求書番号、数字、ドルの影響を取得します。 ヴァグ例外は無視されます。

**POの上の価格**
> ファーグソンinv 88231、ライン2:USD 1,240/単位、POはUSD 1,160を言います。 2ユニット。 USD 160オーバー。

**受取人以上**
> Johnstone inv 4471: 請求された12のフィルタ、受信チケットは8. USD 84オーバーです。 他の4のために署名されたものはありません。

**受取されたが、請求されることはありません**
> フェルグソンから2201のチケットを受け取る、3/14は、マッチング請求書はありません。 来場または見逃された場合でも。 月が閉じる前に知っておく価値があります。

**請求される、決して受け取らない**
> グラウンダーinv 55019 USD 612用。 受信記録なし。 この出荷されたかどうかを尋ねます。

**重複する**
> ファーグソンinv 88231は2回登場します。 3/2をPDFとしてメールし、再び3月文で表示されます。 同じ請求書番号。 そのうちの1つはコピーです。

**未読フィールド**
> ワッツコの請求書の写真、まぶしさから読み取らない合計。ベンダーと日付が明確です。これの前に合計が必要になる。

---

## コンテンツ

Vendor ステートメントは、エントリを作成するためにではなく、ギャップを見つけることです。

レジャーのものに対するステートメントのオープンアイテムを一致させます。

- 文上、本ではなく、所有者が決して受け取らない請求書。 コピーのベンダーに依頼してください。
- 書籍では、文ではなく、既に支払われて適用されます。 チャッキングの前に確認します。
- 金額が不一致→クレジットメモまたは部分的な支払いは通常理由です。

**決して明細線から請求書を作成しません。** 文行は、請求書の詳細情報、行目項目、および税金の内訳はありません。 1つを入力すると、誰も後で監査できないエントリが生成されます。

---

## エスカレーション

例外は所有者の問題であり、ベンダーのことです。 それらを提示する前にソートします:

- **所有者は決定します。:** コーディング質問, 値の増加を受け入れるかどうか, 短期支払いに
- **ベンダーは答えなければなりません:** 数量不足、欠損請求書、未配達商品代
- **ブックキーパーハンドル:** 事前の修正、既に終了した事項

ベンダーのメッセージが2つ目の Bucket に書き込まれますが、承認なしに送信しません。 紛争がスケジュールされた支払いとどのように相互作用するかについては、`payment_run.md`を参照してください。

---

<details>
<summary>原文を開く</summary>

````text
# Matching and Exceptions

The three-way match, and how to word what it finds.

---

## What matches what

| Document | Answers |
|---|---|
| Purchase order | What was ordered, at what price |
| Receiving ticket or packing slip | What actually showed up |
| Vendor bill | What is being charged |

A clean three-way match means all three agree within tolerance. That bill needs no attention beyond a glance.

Many small businesses do not issue POs. **Absence of a PO is not an exception** — it is the normal state for a lot of the bills that come through here. Note it and move on. Only treat a missing PO as a problem when the owner has said they require POs above a dollar threshold.

---

## Tolerances

Ask the owner once and remember the answer. Sensible defaults when they have no policy:

- **Price variance:** flag above 2% or USD 25 per line, whichever is larger
- **Quantity variance:** flag any overage at all
- **Freight and fuel surcharges not on the PO:** flag above USD 50
- **Total variance:** flag above 1% of PO value

The asymmetry is deliberate. Being billed for more units than arrived is theft or error every time; a small price move is often just a market.

---

## Exception types and how to say them

Each exception gets the vendor, the invoice number, both numbers, and the dollar impact. Vague exceptions get ignored.

**Price above PO**
> Ferguson inv 88231, line 2: billed USD 1,240 per unit, PO says USD 1,160. Two units. USD 160 over.

**Billed more than received**
> Johnstone inv 4471: billed 12 filters, receiving ticket shows 8. USD 84 over. Nothing was signed for the other 4.

**Received but never billed**
> Receiving ticket 2201 from Ferguson, 3/14, has no matching bill. Either it is coming or it was missed. Worth knowing before the month closes.

**Billed, never received**
> Grainger inv 55019 for USD 612. No receiving record. Ask whether this shipped.

**Duplicate**
> Ferguson inv 88231 appears twice — emailed 3/2 as a PDF and again on the March statement. Same invoice number. One of them is a copy.

**Unreadable field**
> Photo of a Watsco invoice, total unreadable from glare. Vendor and date are clear. I need the total before this can be staged.

---

## Statements

Vendor statements are for finding gaps, not for creating entries.

Reconcile the statement's open items against what is in the ledger:

- On the statement, not in the books → a bill the owner never received. Ask the vendor for a copy.
- In the books, not on the statement → often already paid and applied. Confirm before chasing.
- Amounts disagree → a credit memo or a partial payment is usually the reason.

**Never create a bill from a statement line.** A statement line has no invoice detail, no line items, and no tax breakdown. Entering one produces an entry nobody can audit later.

---

## Escalation

Some exceptions are the owner's problem and some are the vendor's. Sort them before presenting:

- **Owner decides:** coding questions, whether to accept a price increase, whether to short-pay
- **Vendor must answer:** quantity shorts, missing invoices, charges for undelivered goods
- **Bookkeeper handles:** prior-period corrections, anything already closed

Draft the vendor-facing message for the second bucket, but it does not send without approval. See `payment_run.md` for how disputes interact with a scheduled payment.
````

</details>
