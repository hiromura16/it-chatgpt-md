# より多くのソース

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/month-end-prep/reference/v2_sources.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/month-end-prep/reference/v2_sources.md`

# より多くのソース

より多くのシステムが再構成される。同じ近い順序、同じパケット。

---

## Ledger — 接続される

Ledgers はピア ( `../../../shared/connector-neutrality.md`) です。接続されているのは、閉じます。

| 出典 | 供給する |
|---|---|
| MYOB | P&L、AR、AP 残高、売上合計。銀行残高なし: 銀行側は文面のアップロードから来ています |
| NetSuite | P&L レポートと SuiteQL で登録します。セグメントの大きい端で共通 |
| QuickBooks | P&L とトランザクションリスト。 [クイックブックス・レコシル.md](quickbooks-reconcile.md) でマッピング |
| サインイン | P&L、請求書、請求書、銀行取引のキュー; にマップ [エクセロ・レコンシル.md](xero-reconcile.md) |
| 蔵書・書籍 | 請求書、費用、購入注文、顧客決済、銀行およびキャッシュ残高(口座ごとに無数のカウント)。 請求対象物なし、銀行取引手数料なし、レポートエンドポイントなし:P&Lと銀行口座の明細は輸出として来ます。 [zoho-books-reconcile.md - ブックス・レコシル](zoho-books-reconcile.md) |

**接続されている2つのレジャー:両方を読みます, 合計 1から.** 記録のソースとして、本を閉じてパケットに名前を付けているか尋ねます。そのほかには、ユニークに保持しているもの(銀行は最初の1つの欠如、請求書レジスタ)がすべてありますが、すべての合計、および調整自体が、名前付きレジャーに対して実行されます。両方と反して、二つに数字を要約することはありません。

---

## 決済の調整

一流の足と、未明なギャップの一般的なソース。

罠:注文、支払い、およびその手数料は異なる日付と異なる金額ですべての土地。 ネットペイアウトに対するグロスオーダー値を調整することは決して結びません、差はエラーではありません。

それぞれ3つのものを引っ張って下さい:

- **注文** — gross, 日付別
- **ペイアウト** — 決済日によるネット
- **手数料と払い戻し** — 2つの違い

銀行への支払いを調節し、収益への注文。これらは2つの異なる調整であり、それらを混乱させると毎月の幻覚不快感が生成されます。

ペイアウトが失敗した場合(コネクタのスコープはShopify支払いを除外します)、注文から到着したレッグはまだ実行されます。 ペイアウト・ツー・バンク・レッグは、チェックアウトレポートに所有者の輸出をShopifyから受け取るか、今月は調整されていないと記載されています。 これ。

``````text
Shopify: 米ドル 38,400 注文で, USD 36,910 支払いました, USD 1,490 手数料と払い戻しで.
銀行にペイアウトが結びます。手数料は商人料金にコードされます。
``````

---

## ランプと費用

カードの支出と費用の詳細。 これらは、実際に費やされたものとコードされているものの間のギャップを閉じます。

未登録の取引と手数料を引き出し、閉じたパケットで開いている項目として符号化されていないものをフラグします。

``````text
アイテムを開く:
  ランプカードでのUSD 4,180、23取引、まだコードされていない
  提出されたが承認されていない費用対効果の高いレポートのUSD 610
``````

月を閉じる所有者は、間違った番号に閉じるのを見ずに。

それらを引っ張る間、上に保持する2つのこと:

- **値引きは読み取り専用検索です。** 経費、報告書、領収書、承認状態を報告し、何も変更しません。 受取フィルターは、防備ギャップを「USD 2,140 に 17 の入出金なしの費用」が、会計士が実際に使用するクローズパケットラインです。
- **ランプは書き込むことができ、その場所が書けない。** 請求書の承認や、それ自体の支払いゲートの後ろにある`ap-processor`に同期する準備が整いました。 ここでは、ランプは、カードの支出、請求書のステータス、および口座残高のみを読みます。 払い戻しは、一度にそれらをカウントします。

---

## ペイロール — どの位が接続されているか

GustoとQuickBooks Payrollはピアです。 ステップ5aは月の合計をから読みます
どの位接続され、レジャーの給与費用に対してそれらをチェックします。

**ガスト。** 2つの読み方:

| フィードバック | パラメーター | 使用される分野 |
|---|---|---|
| `list_payrolls` | `include=totals` ; 月内の`check_date`のフィルター(リストも`pay_period.start_date`/`end_date`)を運ぶことができます) | `totals.gross_pay`, `totals.employer_taxes`, `totals.employee_taxes`, `totals.net_pay`, `check_date` |
| `list_contractor_payments` | `start_date` , `end_date` = 月の最初の最後の日; `group_by_date=true` | `total.wages`, `total.reimbursements` |

処理したペイロールだけを保ち、リスト内の未処理の実行は計画ではなく、
支払い、および所属する `payroll-prep` . 請負業者の支払いは米国にカバーします
契約者のみ — 行がゼロでないと足音に言って、
業務が国際請負業者に支払う場合、欠員です。

**QuickBooksのペイロール。** `qbo_payroll_get_company_last_payroll_run` 返し
最新実行総数; 月が早い実行は、給与
要約エクスポート。フィールド名を最初に閉じる前に確認します。

**交差チェック。** ネットペイ+雇用税+契約者賃金、比較
月間レジャーの給与計算行:

``````text
給与(Gusto): 2 実行、GBP 18,420 gros、GBP 1,660 雇用主税、
ポンド 14,210 ネット. 請負業者: GBP 2,400.
レジャーの給与:GBP 18,270. Delta GBP 150 — 28 Marが4月に投稿した。
``````

**パケットを入力しないもの:** 従業員名、料金、時間、控除
アドレス、または一人の金額。 コネクタはそれらを返します。
閉じる必要はありません。それらを必要とせず、それらを再現しません。

---

## 変更しない

- 連鎖配列、P&Lの物語、および近いパケットフォーマット
- 重複検出と分割処理
- CSV とステートメント・アップロードのパスは、まだ完全なクローズを生成します。
- 決して数を発明しません。未利用可能なソースは使用不可と名付けられており、パケットはそう言っています

---

## パケット内のソースを浪費

閉じたパケットは、会計士や貸し手に転送されます。 そこから構築されたものと、利用可能なものではないことを言う必要があります。

``````text
合意:Xero(レガー:請求書、請求書、銀行取引)、Shopify
(決済)、PayPal、Ramp(カード)。
利用不可:ストライプ — auth が 7月 24 日を期限切れに。ストライプアクティビティは含まれていません
ここまで。
``````

レジャー名と、そのレジスタが部品から組み立てられた場所の名前は、どの部分を言います。

2行目は所有者を保護します。 サイレントなオムツがプロセッサを疑ったものよりも悪いのに近いパケットです。

---

<details>
<summary>原文を開く</summary>

````text
# More sources

More systems reconciled. Same close sequence, same packet.

---

## Ledger — whichever is connected

Ledgers are peers (`../../../shared/connector-neutrality.md`). Whichever is connected runs the close.

| Source | What it supplies |
|---|---|
| MYOB | P&L, AR and AP balances, sales totals. No bank balances: the bank side comes from a statement upload |
| NetSuite | P&L and register via reports and SuiteQL. Common at the larger end of the segment |
| QuickBooks | P&L and transaction list; mapped in [quickbooks-reconcile.md](quickbooks-reconcile.md) |
| Xero | P&L, bills, invoices, bank-transaction queue; mapped in [xero-reconcile.md](xero-reconcile.md) |
| Zoho Books | Invoices, expenses, purchase orders, customer payments, bank and cash balances with an uncategorised count per account. No bill object, no bank-transaction feed, no report endpoints: the P&L and the bank statement come as exports; mapped in [zoho-books-reconcile.md](zoho-books-reconcile.md) |

**Two ledgers connected: read both, total from one.** Ask which holds the books being closed and name it in the packet as the source of record. Read the other for anything it uniquely holds (a bank feed the first one lacks, a bill register), but every total, and the reconciliation itself, runs against the named ledger. Never reconcile against both, and never sum a figure across two — that double-counts.

---

## Shopify settlement reconciliation

A first-class leg, and a common source of unexplained gaps.

The trap: an order, its payout, and its fees all land on different dates and in different amounts. Reconciling gross order value against a net payout will never tie, and the difference is not an error.

Pull three things separately:

- **Orders** — gross, by date
- **Payouts** — net, by settlement date
- **Fees and refunds** — the difference between the two

Then reconcile payout to bank, and orders to revenue. Those are two different reconciliations and conflating them produces a phantom discrepancy every month.

If the payout read fails (the connector's scopes exclude Shopify Payments), the orders-to-revenue leg still runs; the payout-to-bank leg takes the payout report the owner exports from Shopify, or is listed as not reconciled this month. Say which.

```
Shopify: USD 38,400 in orders, USD 36,910 paid out, USD 1,490 in fees and refunds.
Payouts tie to the bank. Fees are coded to merchant fees.
```

---

## Ramp and Expensify

Card spend and expense detail. These close the gap between what was actually spent and what has been coded.

Pull outstanding transactions and unsubmitted expenses, and flag anything uncoded as an open item in the close packet rather than letting it disappear:

```
Open items:
  USD 4,180 in Ramp card spend, 23 transactions, not yet coded
  USD 610 in Expensify reports submitted but not approved
```

An owner who closes the month without seeing those closes on a number that is wrong.

Two things to hold on to while pulling them:

- **Expensify is read-only search.** It reports expenses, reports, receipts, and approval states; it changes nothing. The has-receipt filter is what surfaces the substantiation gap — "USD 2,140 across 17 expenses with no receipt attached" is a close-packet line an accountant will actually use.
- **Ramp can write, and the close is not where it writes.** Approving a bill or marking it ready to sync belongs to `ap-processor` behind its own payment gate. Here, Ramp is read only: card spend, bill status, and account balances. Reimbursements overlap Expensify — count them once.

---

## Payroll — whichever is connected

Gusto and QuickBooks Payroll are peers. Step 5a reads the month's totals from
whichever is connected and checks them against the ledger's payroll expense.

**Gusto.** Two reads:

| Read | Parameters | Fields used |
|---|---|---|
| `list_payrolls` | `include=totals`; filter on `check_date` within the month (the list may also carry `pay_period.start_date` / `end_date`) | `totals.gross_pay`, `totals.employer_taxes`, `totals.employee_taxes`, `totals.net_pay`, `check_date` |
| `list_contractor_payments` | `start_date`, `end_date` = first and last day of the month; `group_by_date=true` | `total.wages`, `total.reimbursements` |

Keep only processed payrolls; an unprocessed run in the list is a plan, not a
payment, and belongs to `payroll-prep`. Contractor payments cover US
contractors only — say so in the footnote when the row is non-zero, and say it
is absent when the business pays international contractors.

**QuickBooks Payroll.** `qbo_payroll_get_company_last_payroll_run` returns the
most recent run with its totals; runs earlier in the month are in the payroll
summary export. Confirm the field names before the first close.

**The cross-check.** Net pay + employer taxes + contractor wages, compared to
the ledger's payroll expense lines for the month:

```
Payroll (Gusto): 2 runs, GBP 18,420 gross, GBP 1,660 employer taxes,
GBP 14,210 net. Contractors: GBP 2,400.
Ledger payroll expense: GBP 18,270. Delta GBP 150 — the 28 Mar run posted to April.
```

**What never enters the packet:** employee names, rates, hours, deductions,
home addresses, or any per-person amount. The connector returns them; the
close does not need them and does not reproduce them.

---

## What doesn't change

- The reconcile sequence, the P&L narrative, and the close packet format
- Duplicate detection and split-transaction handling
- The CSV and statement-upload path, which still produces a full close
- Never invent a number. An unavailable source is named as unavailable, and the packet says so

---

## Naming the sources in the packet

The close packet gets forwarded to accountants and lenders. It has to say what it was built from and what wasn't available:

```
Reconciled: Xero (ledger: bills, invoices, and bank transactions), Shopify
(settlements), PayPal, Ramp (cards).
Not available: Stripe — auth expired Jul 24. Stripe activity is not included
in this close.
```

Name the ledger and, where its register was assembled from parts, say which parts.

The second line protects the owner. A close packet that silently omits a processor is worse than one that says it did.
````

</details>
