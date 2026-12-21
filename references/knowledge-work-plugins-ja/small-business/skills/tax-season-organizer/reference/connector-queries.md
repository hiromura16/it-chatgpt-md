# コネクターの問い合わせガイド

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/tax-season-organizer/reference/connector-queries.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/tax-season-organizer/reference/connector-queries.md`

# コネクターの問い合わせガイド

各モードのコネクタから適切なデータをプルする方法。レジャーはピアーズです
( `../../../shared/connector-neutrality.md` ): 接続されているものは、それぞれ使用してください。
米国連邦税; 国のチェックのスキルのステップ 0 の実行前に、この.

---

## Xero — 四半期モード (P&L)

`get_profit_and_loss` 1月1日～最終日まで
四半期。同じ3つの数字をQuickBooksパスとしてキャプチャ:総所得、合計
費用、純利益。

読む `get_organisation_info` ビジネスコンテキストが国や通貨を持たない場合は、まず最初に:
両方を返す、プラスのベース通貨はP&Lです。 `get_organisation_financial_year`
年末を返し、米国政府のカレンダー年は、このパスが
ビルドされた、非カレンダーの年末の「YTD」がカバーする変更は、
見積りを1回し、見積もりに基づいていると言います。

**先頭の実行前に、このセクションの各ツール名を確認します。**

---

## Xero — 年末モード(契約者支払い)

二つの読み物、この順序で:

1. **`get_1099_report_summary`** — 米国組織の場合、Xeroは既に計算しています
   1099 ビュー: 受取人、年のための合計、および連絡先の税金IDステータス。 これは、
   期待されるパス2の出力を1つの呼び出しで出力します。候補リストとして使用し、スキップします
   W-9チェック
2. **`get_bills`** と `include_line_items=true` , ステータス `PAID` , グループ化
   `contact.name` — 集計が利用できなくなったり、それを交差させるとき。**Attribute
   支払われた年への各請求書は、年が日付ではなく、** 1099合計は、
   お支払い日は12月に発行された請求書と1月には、後日発行されます。
   年。請求書の支払いから支払い日を読みます(または1 `fully_paid_on_date` どこ
   コネクターはそれを露出します)、境界のまわりのカレンダー年のからの引きの手形、
   年払いで連絡を取ると、商品や払い戻し、および
   転送。

各連絡先、キャプチャ:名前、税金IDが提示されていない(W-9信号)、合計支払われる
支払日。 Xeroの連絡先レコードは、税務番号フィールドを保持しています。 空の手段なしW-9オン
ファイルの拡張子

作業例、形状のみ:

``````text
Xero 1099 概要、納税年 2025:
  河川設計Co USD 14,200 税抜きのIDファイル
  M. 岡本 USD 2,850 税抜き — W-9 を収集
  ノースゲート電気 USD 580 しきい値下 — しきい値リスト
``````

ここから他のすべてのソースと同じ集計、しきい値、およびW-9ロジック。

---

## QuickBooks — 四半期モード(P&L)

プルする **利益と損失** 最終日1月1日～最終日は、最終回までを報告します。

キャプチャするキーフィールド:
- `Total Income` (総収入)
- `Total Expenses`(全営業費用)
- `Net Ordinary Income`(=所得-費用;これは税金計算の基礎です)

QuickBooks が複数の所得/経費のカテゴリを返す場合、それらを合計します。 1 つを望む
ボトムライン純利益フィギュア。

**ユーザーのQuickBooksがキャッシュベースの場合** , 使用します。. accrual なら, 出力で注意してください —
会計士は、推定税に使用する基準を定めるべきである。

---

## QuickBooks — 年末モード(契約者支払い)

満税1年～12月31日(金)のベンダーに全**請求書の支払いとチェック**を請求します。

フィルター:
- ベンダータイプ = "1099 対象" (ユーザーがQuickBooks のベンダーにタグ付けされている場合)
- またはカテゴリが:コンサルティング、契約労務、請負業者、フリーランス、設計、法的、会計、マーケティング、スタッフのスタッフ

各ベンダーレコードのキャプチャ:
- ベンダー名(利用可能な場合の法的名)
- EIN/SSN(ベンダープロファイルから、W-9をファイル上に表示)
- 年間合計支払い
- 支払日と金額(クロスリファレンス)
- ベンダータイプ/1099の資格の旗

**共通問題:** 多くのQuickBooks ユーザーは 1099 の対象外でベンダーにタグ付けしません。もし
`1099 eligible` 結果が少ないか、結果がなかったり、すべてのベンダーを重要な支払いで引き出す
ユーザ/会計士がそれらを分類するように合計し、許可して下さい。出力でこれに注意して下さい。

### コネクターがペイリーの故障なしで合計を戻すとき

ライブコネクターを最初に試し、それから落ちて下さい。3つのステップ:

1. **ライブコネクターをお試しください。** ベンダーレベルの支払い記録を経由して引き込むこと
   QuickBooks MCP。名前、金額、アカウントで個々のペイのレコードを返す場合
   カテゴリは、それらを直接使用し、このセクションの残りの部分をスキップします。

2. **集合応答を検知します。** 応答がカテゴリレベルのみを運ぶ場合
   コネクタは、ペイアウトなしで "労働を請負:USD 7,500" - コネクタは、
   このアカウントでベンダーレベルの問い合わせをサポート。エクスポートを依頼してください:

   > 「QuickBooks は、サマリーデータのみを返しました。1099 ビルドにはペイリーレベルの詳細が必要です
   > リスト。**ベンダーによる取引リスト**レポート(QuickBooks→レポート)をエクスポートしてください
   > 費用 → ベンダーによる取引リスト、この納税年にフィルタリング) CSVをアップロード
   > ここに。自動処理します。

3. **CSV の処理** 地図の列: ペイ名、金額、日付、支払方法、および
   EIN/SSN ステータス。集計と閾値のロジックは、関係なく同一です
   データをどこからでも受けたか。

QuickBooks MCP が後でベンダーの支払い記録を直接公開する場合、ステップ 1 は単に
成功し、フォールバックがスキップされます。スキル変更は必要ありません。
ハンドルを

---

## PayPal — 年末モード

すべてを引っ張る **「商品・サービス」の支払いが送信されました** 納税年額(未納)

主分野:
- 受取人名/Eメール
- 受取人1名当たりの合計額(年収)
- 取引タイプ=「支払い」または「ビジネス決済」
- 日 時

**除外:** 個人的な支払い(「友人と家族」)、払い戻し、紛争、転送
自分のアカウントを保有する。

**1099-K ノート:** PayPalは、≥USD 600を受け取るすべての受取人に1099-Kを発行します
商品とサービスの支払いで。 出力にこれをフラグ付け — 会計士は、かどうかを判断します
取引は1099-NECを発行するか、PayPalの1099-Kに依存する必要があります。

---

## ストライプ — 年末モード

引きすべて **外部アカウントへの転送** (請負業者への支払い、支払いなし)
経営陣の銀行

主分野:
- 受取人名/ID
- 年間受領者1名につき合計転送
- 支払説明/メタデータ(サービスについては、これらが確認する)

**除外:** 業務の銀行口座への支払いをストライプします。

**1099-K ノート:** PayPalと同じ — 上記契約者に1099-Kをストライプ
しきい値。 会計士にフラグを付けて、差し控えます。

---

## スクエア — 両方のモード

スクエアはペイパルとストライプの支払いカテゴリの仲間で、それは何の少ないを保持しています
このスキルは、ひとつのラインで、できないことを言い、上に移動します。

**四半期モード:** P&Lは、スクエアではなく、レジャーから来ています。 正方形の支払い
リスト(全拠点 — `ListPayments` なし `location_id` メインの 1 つのみ)
期間の総カードレシートを付与します。, レジャーのクロスチェックとしてのみ有用
所得線は場所を欠落させません。 P&L に代入しないでください。

**年末モード:** スクエアは、支払いなし*外部パーティーを介した
コネクタ — 支払いは、ビジネスの銀行に行き、契約者はスクエアでの生活を支払います
コネクタが到達しないペイロール。スクエアは1099-NECに何も貢献しません
リスト。 静かにそれを出さるのではなく、ソースセクションの名前でそう言ってください。

**1099-K ノート:** PayPalやストライプのように、スクエアは1099-Kを*ビジネス*に発行します
しきい値の上にカードレシート。それは、ビジネスの収入報告ではなく、
契約者;会計士のためにそれに注意して下さい従ってリターンの逆行の総領収書
プロセッサ。

---

## ランプ — 両方のモード

承認履歴を持つGLおよびカテゴリのコーディング、ベンダー請求書によるカード取引
ベンダーレコード、および払い戻し。

- **四半期モード:** 見積りの費用面で、カテゴリー別でカード支出。レジャーにまだ同期されていないものはP&Lがわからない - 静かに折りたむよりも調整として名前を付けてください。
- **年末モード:** ベンダーと請求書のレコードは、レジャーから構築されたペイリストを確認するのに役立ちます。 Rampは、真実のソースではなく、クロスチェックです。

Ramp は、請求書を承認し、同期する準備をマークすることができます。 **どんなスキルでも書いています。** のみ読みます。

---

## 値引き — 両方のモード

**読み取り専用検索。** 経費の報告、個人費用、領収書、請求書、旅行、
カテゴリグループ合計、および承認状態のステータス。

- **四半期モード:** 控除側におけるカテゴリー別費用合計。
- **受信サブストレーションは、クラストップクラスのフィルタです。** 受取なしの費用を検索し、合計とカウントを報告します。これは会計士が行動する行です:受領のない費用は、保持できない控除です。
- 契約者ペイリーの詳細は1099リストに適していません。 そこから1つをビルドしないでください。

---

## NetSuite — 両方のモード

経由P&L `ns_runReport` 四半期パスの場合、受取人によるベンダー請求書の支払い
`ns_runCustomSuiteQL` 年末パスの場合。QuickBooks のパスと同じフィールド。NetSuite
ベンダーレコードは、W-9信号のスタンドを占める税務IDフィールドを保有しています。

---

## MYOB — 四半期モードのみ

**読み取り専用、P&L側のみ** MYOBは月間または四半期別一括で純利益を付与
四半期の見積もりニーズを正確に入力する、そして前年比 - 。

できないこと:

- **契約者またはペイリーの細部無し。** MYOBは1099の事前登録での役割はありません。 ペイパル、ストライプ、またはペイリストのCSVにそうして落ちると言う。
- **銀行残高なし**
- **3つの財務年数のみ** — 現行と前記の2つ。 旧バージョンは利用できません。

P&Lを引っ張り、再利用する前に、ビジネスの財政的な日付を一度解決します。 どれも
「最後の四半期」または「FYTD」の参照は、カレンダー年ではなく、財政年を意味します。
所有者はそうでなければ言います。そして財政年が暦年ではないならば、その
会計士が記載したニーズのため、見積りをベースとしています。

---

## ゾホブックス — 両方のモード

レポートエンドポイントがないため、ドキュメントリストから両方のモードが組み込まれてラベルが付けられます。
など。

**四半期モード。** `list_invoices` 1月1日～4月1日
`response_option=3`(予定 `total`)、および `list_expenses` 同じ範囲
まとめて `total` . マイナスの費用は、推定のための純数字です —
**請求されたと記録された推定値ではなく、P&L.** 出力で言う。
会計士が基本を確認します。 `get_organization` 用品 `country_code` 、
`currency_code` , と `fiscal_year_start_month` ステップ 0 国チェック
とYTDの日付。

**年末モード。** `list_contacts` と `contact_type=vendor` , 読書
`track_1099` (ゾホーの1099の有資格旗)と `tax_id_type` / 税ID
W-9信号として存在します。. それから `list_expenses` 1 `vendor_id` 税
年、要約される `total` 支払年によって。

**できないこと:** 請求対象物がなく、ベンダーの支払いリストがない場合
ペイの合計金額にのみ費用が加算されます。請求書で支払われたベンダー
ゾホブックスは、ここに見えないので、そう言って、 **お支払い方法** または
**ベンダーバランス** 業務の受取人リストのレポートからエクスポート
請求書を使用します。

---

## デスクトップ/CSVフォールバック

コネクターが利用できなくなったら、ユーザーに次のことを要求して下さい:
1. 彼らのレジャーからCSV(QuickBooks: Reports → Profit & Loss → Export; Xero: Reports → 利益と損失 → Export; Zoho Books: Reports → 利益と損失 → Export; and the Yearend path, Xeroの1099レポートまたは連絡先による支払可能な請求書要約、または Zoho Booksの支払いはベンダーによって行われた報告)
2. PayPal(アクティビティ→ダウンロード→CSV)から取引履歴をエクスポート
3. Stripe(ダッシュボード→ペイアウト→エクスポート)から支払いレポートをエクスポート

アップロードしたCSVを読み込みた場合は、これらの列(名前はエクスポートによって変わります)を参照してください。
- P&L: `Description` , `Amount` , `Type` (収入 / 費用)
- ペイパル: `Name` , `Type` , `Amount` , `Date` , `Transaction ID`
- ストライプ: `Description` , `Amount` , `Created date` , `Status`

列が一致しない場合は、ユーザにペイの名と量列を識別するように依頼してください。

---

<details>
<summary>原文を開く</summary>

````text
# Connector Query Guide

How to pull the right data from each connector for each mode. Ledgers are peers
(`../../../shared/connector-neutrality.md`): use whichever is connected. Both modes are
US federal tax; the country check in the skill's Step 0 runs before any of this.

---

## Xero — Quarterly mode (P&L)

`get_profit_and_loss` for January 1 through the last day of the most recently completed
quarter. Capture the same three figures as the QuickBooks path: total income, total
expenses, net profit.

Read `get_organisation_info` first if the business context has no Country or Currency:
it returns both, plus the base currency the P&L is in. `get_organisation_financial_year`
returns the year end; a US organisation on a calendar year is the case this path was
built for, and a non-calendar year end changes which months "YTD" covers — resolve the
dates once and say which basis the estimate is on.

**Confirm each tool name in this section before the first live run.**

---

## Xero — Year-end mode (contractor payments)

Two reads, in this order:

1. **`get_1099_report_summary`** — for a US organisation, Xero already computes the
   1099 view: payees, totals for the year, and the contact's tax-ID status. This is the
   expected output of Path 2 in one call. Use it as the candidate list and skip to the
   W-9 check.
2. **`get_bills`** with `include_line_items=true`, status `PAID`, grouped by
   `contact.name` — when the summary is unavailable, or to cross-check it. **Attribute
   each bill to the year it was paid, not the year it was dated:** 1099 totals are by
   payment date, so a bill dated in December and paid in January belongs to the later
   year. Read the payment date from the bill's payments (or `fully_paid_on_date` where
   the connector exposes it), pull bills from both calendar years around the boundary,
   and sum per contact by payment year. Exclude bills coded to goods, refunds, and
   transfers.

For each contact, capture: name, tax ID present or not (the W-9 signal), total paid,
payment dates. Xero's contact record holds a tax number field; empty means no W-9 on
file.

Worked example, shape only:

```
Xero 1099 summary, tax year 2025:
  Rivera Design Co        USD 14,200   tax ID on file
  M. Okafor               USD  2,850   no tax ID — collect W-9
  Northgate Electrical    USD    580   under threshold — near-threshold list
```

Same aggregation, threshold, and W-9 logic as every other source from here.

---

## QuickBooks — Quarterly mode (P&L)

Pull a **Profit & Loss** report for the period January 1 through the last day of the most recently completed quarter.

Key fields to capture:
- `Total Income` (gross revenue)
- `Total Expenses` (all operating expenses)
- `Net Ordinary Income` (= income − expenses; this is the basis for tax calculation)

If QuickBooks returns multiple income/expense categories, sum them. You want the single
bottom-line net profit figure.

**If the user's QuickBooks is on cash basis**, use that. If accrual, note it in output —
the accountant should confirm which basis to use for estimated taxes.

---

## QuickBooks — Year-end mode (contractor payments)

Pull all **bill payments and checks** to vendors for the full tax year (Jan 1 – Dec 31).

Filter for:
- Vendor type = "1099 eligible" (if the user has tagged vendors in QuickBooks)
- OR any vendor whose category is: consulting, contract labor, subcontractor, freelance, design, legal, accounting, marketing, staffing

For each vendor record, capture:
- Vendor name (legal name if available)
- EIN / SSN (from vendor profile — indicates W-9 on file)
- Total payments for the year
- Payment dates and amounts (for cross-reference)
- Vendor type / 1099 eligibility flag

**Common issue:** Many QuickBooks users do not tag vendors as 1099-eligible. If
`1099 eligible` returns few or no results, pull ALL vendors with significant payment
totals and let the user / accountant classify them. Note this in output.

### When the connector returns totals with no payee breakdown

Try the live connector first, then fall back. Three steps:

1. **Try the live connector.** Attempt to pull vendor-level payment records via the
   QuickBooks MCP. If it returns individual payee records with name, amount, and account
   category, use them directly and skip the rest of this section.

2. **Detect an aggregate-only response.** If the response carries only category-level
   totals — "Contract labor: USD 7,500" with no payee breakdown — the connector does not
   support vendor-level queries on this account. Ask for an export:

   > "QuickBooks returned summary data only — I need payee-level detail to build your 1099
   > list. Please export a **Transaction List by Vendor** report (QuickBooks → Reports →
   > Expenses → Transaction List by Vendor, filtered to this tax year) and upload the CSV
   > here. I'll process it automatically."

3. **Process the CSV.** Map columns: payee name, amount, date, payment method, and
   EIN/SSN status. From there the aggregation and threshold logic is identical regardless
   of which source the data came from.

If the QuickBooks MCP later exposes vendor payment records directly, step 1 simply
succeeds and the fallback is skipped. No skill change is needed — the try-first order
handles it.

---

## PayPal — Year-end mode

Pull all **"Goods & Services" payments sent** (not received) for the tax year.

Key fields:
- Recipient name / email
- Total amount per recipient (aggregate for the year)
- Transaction type = "Payment" or "Business Payment"
- Date

**Exclude:** personal payments ("Friends & Family"), refunds, disputes, transfers
to own accounts.

**1099-K note:** PayPal issues its own 1099-K to any recipient who receives ≥ USD 600
in goods & services payments. Flag this in output — the accountant determines whether
the business must also issue a 1099-NEC or can rely on PayPal's 1099-K.

---

## Stripe — Year-end mode

Pull all **transfers to external accounts** (payouts to contractors, not payouts to the
business owner's own bank).

Key fields:
- Recipient name / ID
- Total transferred per recipient for the year
- Payment description / metadata (to confirm these are for services)

**Exclude:** Stripe payouts to the business's own bank account.

**1099-K note:** Same as PayPal — Stripe issues 1099-K to contractors above the
threshold. Flag and defer to accountant.

---

## Square — both modes

Square is a peer of PayPal and Stripe in the payments category, and it holds less of what
this skill needs. Say what it cannot do, in one line, and move on.

**Quarterly mode:** the P&L comes from the ledger, not from Square. Square's payments
list (all locations — `ListPayments` without `location_id` returns only the main one)
gives gross card receipts for the period, useful only as a cross-check that the ledger's
income line is not missing a location. Never substitute it for the P&L.

**Year-end mode:** Square exposes no payments *to* external parties through the
connector — its payouts go to the business's own bank, and contractor pay lives in Square
Payroll, which the connector does not reach. Square contributes nothing to the 1099-NEC
list. Say so by name in the Sources section rather than leaving it out silently.

**1099-K note:** like PayPal and Stripe, Square issues a 1099-K to the *business* for
card receipts above the threshold. That is the business's own income reporting, not a
contractor's; note it for the accountant so gross receipts on the return reconcile to the
processors.

---

## Ramp — both modes

Card transactions with GL and category coding, vendor bills with their approval history,
vendor records, and reimbursements.

- **Quarterly mode:** card spend by category, for the expense side of the estimate. Anything not yet synced to the ledger is spend the P&L does not know about — name it as an adjustment rather than folding it in silently.
- **Year-end mode:** vendor and bill records help confirm a payee list built from the ledger. Ramp is a cross-check, not the source of truth.

Ramp can approve bills and mark them ready to sync. **Nothing in this skill writes.** Read only.

---

## Expensify — both modes

**Read-only search.** Expense reports, individual expenses, receipts, invoices, trips,
category-grouped totals, and approval-state statuses.

- **Quarterly mode:** category-grouped expense totals, for the deduction side.
- **Receipt substantiation is a first-class filter.** Search for expenses with no receipt attached and report the total and the count. That is the line the accountant acts on: an expense without a receipt is a deduction that may not hold.
- Expensify does not carry contractor payee detail suitable for a 1099 list. Do not build one from it.

---

## NetSuite — both modes

P&L via `ns_runReport` for the quarterly path; vendor bill payments by payee via
`ns_runCustomSuiteQL` for the year-end path. Same fields as the QuickBooks path. NetSuite
vendor records carry the tax-ID field that stands in for the W-9 signal.

---

## MYOB — quarterly mode only

**Read-only, and P&L-side only.** MYOB gives net profit with monthly or quarterly breakdown
and a prior-year comparison — which is exactly the input the quarterly estimate needs.

What it cannot do:

- **No contractor or payee detail.** MYOB has no role in 1099 prep. Say so and fall back to PayPal, Stripe, or a CSV for the payee list.
- **No bank balances.**
- **Three financial years only** — the current and prior two. Anything older is unavailable.

Resolve the business financial-year dates once before pulling the P&L and reuse them. Any
"last quarter" or "FYTD" reference means the financial year, not the calendar year, unless
the owner says otherwise — and if the financial year is not the calendar year, say which
basis the estimate is on, because the accountant needs that stated.

---

## Zoho Books — both modes

No report endpoints, so both modes are assembled from document lists and labelled
as such.

**Quarterly mode.** `list_invoices` for January 1 through the quarter end with
`response_option=3` (summed `total`), and `list_expenses` for the same range
summed on `total`. Income minus expenses is the net figure for the estimate —
**an invoiced-and-recorded estimate, not a P&L.** Say that in the output; the
accountant confirms basis. `get_organization` supplies `country_code`,
`currency_code`, and `fiscal_year_start_month` for the Step 0 country check
and the YTD dates.

**Year-end mode.** `list_contacts` with `contact_type=vendor`, reading
`track_1099` (Zoho's own 1099-eligible flag) and `tax_id_type` / tax ID
presence as the W-9 signal. Then `list_expenses` per `vendor_id` for the tax
year, summed on `total` by payment year.

**What it cannot do:** there is no bill object and no vendor-payment list, so
only expenses count toward each payee's total. A vendor paid through bills in
Zoho Books is invisible here — say so, and ask for the **Payments Made** or
**Vendor Balances** export from Reports for the payee list when the business
uses bills.

---

## Desktop / CSV fallback

If any connector is unavailable, ask the user to:
1. Export a P&L from their ledger as CSV (QuickBooks: Reports → Profit & Loss → Export; Xero: Reports → Profit and Loss → Export; Zoho Books: Reports → Profit and Loss → Export; and for the year-end path, Xero's 1099 report or a Payable Invoice Summary by contact, or Zoho Books' Payments Made report by vendor)
2. Export a transaction history from PayPal (Activity → Download → CSV)
3. Export a payout report from Stripe (Dashboard → Payouts → Export)

When reading uploaded CSVs, look for these columns (names vary by export):
- P&L: `Description`, `Amount`, `Type` (Income / Expense)
- PayPal: `Name`, `Type`, `Amount`, `Date`, `Transaction ID`
- Stripe: `Description`, `Amount`, `Created date`, `Status`

If columns don't match, ask the user to identify the payee name and amount columns.
````

</details>
