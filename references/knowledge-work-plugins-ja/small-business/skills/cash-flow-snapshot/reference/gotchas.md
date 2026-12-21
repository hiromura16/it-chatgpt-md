# Gotchas — キャッシュフロースナップショット

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/cash-flow-snapshot/reference/gotchas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/cash-flow-snapshot/reference/gotchas.md`

# Gotchas — キャッシュフロースナップショット

エッジケースとコネクタの故障モードを知っています。

---

## 1. QuickBooks ARの老化は既に集められた請求書を含んでいます

**悪い:** AR 老化レポートの完全払いされた請求書を含む流入
予測。QuickBooksは、老化エクスポートでUSD 0バランスの請求書を提示する場合があります。

**よい:** 計算の流入の前にAR列を`balance_due > 0`にフィルタリングします。 もし、
コネクターは不明な balance_due、既定のPayPal/Stripeの決済を割込みません
上記を含む前の請求書から。

---

## 2. 取引形態によりPayPal決済遅延が異なります

**悪い:** ペイパルの受領が1～2営業日で決済されると仮定。 PayPalは保持している
紛争、新規販売者、高額取引の異なる資金 — 使用
平坦な決済仮定により、過度の不透明度が生成されます。

**よい:** 実際のところ、計算された遅延 `transaction_date` → `completed_date`
PayPal取引履歴でペアリングします。計算された平均とstddev perを使用してください
顧客またはトランザクションタイプ。

---

## 3. CSV カラム名は、経理エクスポート全体に矛盾しています

**悪い:** 「日付」「金額」「タイプ」などの正確な列名を要求します。QuickBooks
CSVエクスポートは「トランザクションの日付」「マウント」「トランザクションタイプ」を使用します。ウェーブは、
「日付」「金額」「口座タイプ」。 硬質解析はサイレントに失敗します。

**よい:** 偽物マッチ列ヘッダ(日付→取引日→txn日)
値 → debit/credit; type → カテゴリ → アカウントタイプ)。ヘッダー行を表示する
ユーザにマッピングをし、計算の前にマッピングを確認 — 1 つの質問はサイレントを打ち負かす
間違った予測。

---

## 4. ワンオフAPエントリーで隠される固定コスト

**悪い:** QuickBooks で「再発」とラベル付けされた再発ライン項目のみを引っ張ります。
多くのSMBは一貫して固定コストをタグ付けしません。家賃は一回限り表示できます
毎月のベンダー請求書。

**よい:** 同じ3+連続して3ヶ月連続で表示されるAPエントリーを探します
ベンダーと類似の量(±10%)。これらを再発する固定コストとして扱います
予測。 リストをユーザに表します: 「固定月間これらを扱う」
コスト — 正しいか?

---

## 5. 支払の遅れがゼロである場合の機密のバンド方式は壊れます

**悪い:** 即時決済顧客0の平均遅延によるstddevを分割する
正方形POSのように、分割バイゼロエラーや無限のバンドが生成されます。

**よい:** 平均のラグ ≤ 1 日、セット band_pct 最少値5%(低分散、近接)
決済)。分割を試みないでください。

---

<details>
<summary>原文を開く</summary>

````text
# Gotchas — cash-flow-snapshot

Known edge cases and connector failure modes.

---

## 1. QuickBooks AR aging includes invoices already collected

**Bad:** Including fully-paid invoices from the AR aging report inflates inflow
projections. QuickBooks sometimes shows USD 0-balance invoices in aging exports.

**Good:** Filter AR rows to `balance_due > 0` before computing inflows. If the
connector doesn't expose balance_due, subtract known PayPal/Stripe settlements
from the invoice total before including it.

---

## 2. PayPal settlement lag varies by transaction type

**Bad:** Assuming all PayPal receipts settle in 1–2 business days. PayPal holds
funds differently for disputes, new sellers, and high-value transactions — using
a flat settlement assumption produces overconfident inflow timing.

**Good:** Compute settlement lag from actual `transaction_date` → `completed_date`
pairs in the PayPal transaction history. Use the computed mean and stddev per
customer or transaction type.

---

## 3. CSV column names are inconsistent across accounting exports

**Bad:** Requiring exact column names like "Date", "Amount", "Type". QuickBooks
CSV exports use "Transaction Date", "Amount", "Transaction Type". Wave uses
"Date", "Amount", "Account Type". Rigid parsing fails silently.

**Good:** Fuzzy-match column headers (date → transaction date → txn date;
amount → debit/credit; type → category → account type). Show the header row
to the user and confirm mapping before computing — one question beats a silent
wrong forecast.

---

## 4. Fixed costs hidden in one-off AP entries

**Bad:** Only pulling recurring line items labeled as "recurring" in QuickBooks.
Many SMBs don't tag fixed costs consistently — rent may appear as a one-off
vendor bill each month.

**Good:** Look for AP entries that appear in 3+ consecutive months with the same
vendor and similar amount (±10%). Treat these as recurring fixed costs in the
forecast. Surface the list to the user: "I'm treating these as fixed monthly
costs — does that look right?"

---

## 5. Confidence band formula breaks when mean payment lag is zero

**Bad:** Dividing stddev by a mean lag of 0 (e.g. immediate payment customers
like Square POS) produces a divide-by-zero error or an infinite band.

**Good:** If mean lag ≤ 1 day, set band_pct to 5% (low variance, near-immediate
settlement). Don't attempt the division.
````

</details>
