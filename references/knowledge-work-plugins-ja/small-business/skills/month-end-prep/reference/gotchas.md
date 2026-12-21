# ゴッチャ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/month-end-prep/reference/gotchas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/month-end-prep/reference/gotchas.md`

# ゴッチャ

月間クローズの一般的な間違いやエッジケース。各エントリはパターンを持ちます、
問題の理由と悪い/良い例。

---

## Gotcha: 重複したトランザクションをフラグリングする

**重要な理由** 複数のGLカテゴリに1つの購入分割が表示される
QuickBooksエクスポートの複数の行として — 同じベンダー、同じ日付、異なる量。
重複としてこれらをフラグを立てると、所有者が野生のグースチェイスに送信します。

### ✗ Bad

> 重複するフラグ: オフィスデポ USD 47.50 3月12日とオフィスデポ USD 62.50
> 3月12日 — 同じベンダー、同じ日付。

両行は同じを共有します。 `TxnID` — それらは、USD 110の購入の分割を全体にしています
「事務用品」と「備品」

### ✓ グッド

重複をフラグする前に、レジャーのトランザクション ID によるグループ行 ( `TxnID` in
QuickBooks)。 異なるIDで取引を比較するだけです。 同じの分割
トランザクションは重複しません。 Xero で分割されたドキュメントは 1 つ
`line_item_cardinality` 上記1: ドキュメントを比較し、決して行いません。

---

## Gotcha: Xero Ledgerで重複するための銀行ラインをスキャン

**重要な理由** Xero に 2 回入る請求書は、2 つの未払いの文書として座っています。
銀行回線は、銀行が支払われるまで生成しません。銀行側のスキャンは、レジャーをクリーンに報告します
重複が2回支払われるのを待ちます。

### ✗ Bad

> 月間212の銀行取引をスキャン。重複したペアが見つかりません。

重複は、銀行フィードではなく、請求書リストにあります。

### ✓ グッド

Xeroのledgerのために、請求書および請求書をスキャンして下さい:同じ接触、5内の同じ合計
日、未払いまたは既にウィンドウ内で支払われた方(有料)
有料のチケットケースは、コストリーなものです。スキャンされたことを言う(ビルと請求書ではなく銀行線)
オーナーは、きれいな結果がカバーしているものを知っている。マッピング
[エクセロ・レコンシル.md](xero-reconcile.md).

---

## Gotcha: 不在な決済として返金を処理する

**重要な理由** PayPalの払い戻しは、負の取引として表示されます
決算報告。比類のないアウトフローとして扱うと、フラグをつけます
問題として正当な払い戻し。

### ✗ Bad

> フラグが付けられる: 3月18日のUSD 89.00のPayPalの流出はQBの沈殿物に一致しません。
> トランザクションが欠落する可能性があります。

–USD 89.00は顧客に返金されます。 QBクレジットメモと一致すべきではありません。
入金する

### ✓ グッド

調整前のアウトフロー(負)から分離するインフロー(陽性)。マッチ
負のプロセッサは、QBクレジットメモや払い戻し取引に対しての金額を、
入金。クレジットメモがQBに存在しない場合にのみ、比類のない負をフラグします。

---

## Gotcha: gross PayPalの純QB入金への比較

**重要な理由** QuickBooksは、ネット銀行預金(PayPal後)を記録することが多い
手数料)、しかしPayPalの取引レポートは総販売額を示しています。比較
ネットへのグロスは常に手数料に等しい不透明度を示すでしょう。

### ✗ Bad

> 受審者: PayPal の決済 USD 500.00、QB の預金 USD 484.80 — delta USD 15.20.
> 再調整エラーとしてフラグが付けられます。

米ドル15.20は、PayPalの3.04%処理手数料です。 これは期待どおりに正しいです。

### ✓ グッド

PayPal決済レポートから**純ペイアウト**フィールドを使用する
( `transaction_info.transaction_amount.value` マイナス
`transaction_info.fee_amount.value` QB銀行預金と比較した場合
手数料調整後、デルタが&lt;米ドル0.50ドルの場合、再構成としてマークします。

---

## Gotcha: 未解決のフラグがあるときに、過去のステップ6を前進させる

**重要な理由** 閉じたパケットは、所有者のファイルまたは
会計士と共有します。 開いたフラグでエクスポートすると、エラーをバケします
レコード。

### ✗ Bad

> 所有者は3つの無分類取引について応答していません。 生成
> パケットを閉じるので、見ているものがあります。

### ✓ グッド

所有者がすべてのフラグを認めるまで、ステップ6ゲートで保持する
解決(「オフィス用品としてこれを分類する」)、または明示的にそれを解読
(「後でレビューする」というマーク)。 のみ、エクスポートします。 所有者がいる項目を開く
アクションアイテムシートに、未開封のドロップは行わない。

---

<details>
<summary>原文を開く</summary>

````text
# Gotchas

Common mistakes and edge cases in month-end close. Each entry has the pattern,
the reason it matters, and a Bad / Good example.

---

## Gotcha: Flagging split transactions as duplicates

**Why it matters:** A single purchase split across multiple GL categories appears
as multiple rows in a QuickBooks export — same vendor, same date, different amounts.
Flagging these as duplicates sends the owner on a wild goose chase.

### ✗ Bad

> Flagged as duplicate: Office Depot USD 47.50 on March 12 and Office Depot USD 62.50
> on March 12 — same vendor, same date.

Both rows share the same `TxnID` — they're splits of a USD 110 purchase across
"Office Supplies" and "Equipment."

### ✓ Good

Before flagging duplicates, group rows by the ledger's transaction id (`TxnID` in
QuickBooks). Only compare transactions with distinct IDs. Splits of the same
transaction are never duplicates. In Xero a split is one document whose
`line_item_cardinality` is above 1: compare documents, never lines.

---

## Gotcha: Scanning bank lines for duplicates in a Xero ledger

**Why it matters:** A bill entered twice in Xero sits as two unpaid documents and
produces no bank line until one is paid. A bank-side scan reports the ledger clean
while the duplicate waits to be paid twice.

### ✗ Bad

> Scanned 212 bank transactions for the month. No duplicate pairs found.

The duplicate is in the bills list, not the bank feed.

### ✓ Good

For a Xero ledger, scan bills and invoices: same contact, same total, within 5
days, both unpaid or one already paid inside the window (the paid-once-about-to-be-
paid-twice case is the costly one). Say what was scanned ("bills and invoices, not bank lines") so
the owner knows what the clean result covers. Mapping in
[xero-reconcile.md](xero-reconcile.md).

---

## Gotcha: Treating a refund as a missing settlement

**Why it matters:** A PayPal refund appears as a negative transaction in the
settlement report. If you treat it as an unmatched outflow, you'll flag a
legitimate refund as a problem.

### ✗ Bad

> Flagged: PayPal outflow of –USD 89.00 on March 18 has no matching QB deposit.
> Possible missing transaction.

The –USD 89.00 is a refund to a customer. It should match a QB credit memo, not
a deposit.

### ✓ Good

Separate inflows (positive) from outflows (negative) before reconciling. Match
negative processor amounts against QB credit memos or refund transactions, not
deposits. Only flag an unmatched negative if no credit memo exists in QB.

---

## Gotcha: Comparing gross PayPal amount to net QB deposit

**Why it matters:** QuickBooks often records the net bank deposit (after PayPal
fees), but PayPal's transaction report shows the gross sale amount. Comparing
gross to net will always show a discrepancy equal to the fee.

### ✗ Bad

> Discrepancy: PayPal settlement USD 500.00, QB deposit USD 484.80 — delta USD 15.20.
> Flagged as reconciliation error.

The USD 15.20 is PayPal's 3.04% processing fee. This is expected and correct.

### ✓ Good

Use the **net payout** field from the PayPal settlement report
(`transaction_info.transaction_amount.value` minus
`transaction_info.fee_amount.value`) when comparing to the QB bank deposit.
If the delta is < USD 0.50 after fee adjustment, mark as RECONCILED.

---

## Gotcha: Advancing past Step 6 when there are unresolved flags

**Why it matters:** The close packet is the final artifact the owner files or
shares with their accountant. Exporting it with open flags bakes errors into
the record.

### ✗ Bad

> Owner hasn't responded about the 3 uncategorized transactions. Generating
> the close packet now so they have something to look at.

### ✓ Good

Hold at the Step 6 gate until the owner acknowledges every flag — either
resolving it ("categorize this as office supplies") or explicitly deferring it
("mark that as 'to review later'"). Only then export. Open items that the owner
deferred should appear in the Action Items sheet, not be silently dropped.
````

</details>
