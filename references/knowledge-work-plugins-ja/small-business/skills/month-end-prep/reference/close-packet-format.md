# クローズ パケット形式 参照

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/month-end-prep/reference/close-packet-format.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/month-end-prep/reference/close-packet-format.md`

# クローズ パケット形式 参照

クローズパケットは xlsx のワークブックと 1 ページ PDF のまとめの 2 つのファイルです。

## ファイルネーミング

``````text
クローズ パケット-2024-03.xlsx
クローズ パケット-2024-03-summary.pdf
``````

ファイル名にISO 8601年月( `YYYY-MM`)を使用します。 デフォルト保存場所は、
デスクトップ;指定された場合は、ユーザーの優先パスを使用します。

---

## xlsx ワークブック — 3枚のシート

### シート1:P&L

対象月の ledger の P&L のフォーマットされたコピー。 2 列のレイアウト:
**分類** と **株式について**

必須行(注文):
1. 収益のサブトータル
2. COGSの副産物
3. **利益総額** (ボルト)
4. **総売上高 %** (ボルト、フォーマット)
5. 営業費カテゴリ別(各自)
6. 営業費用合計
7. **ネット収入** (ボルト)

月間データが利用可能な場合は、MoMの比較欄を同梱してください。 フォーマットの量は次のようにします
取引のISOコードを使用して通貨, 決してベア記号: `"AUD "#,##0.00` ,
`"GBP "#,##0.00`, `"USD "#,##0.00` (`../../../shared/currency-and-locale.md`).
赤の負の値。

### シート2:調整

レジャー預金とプロセッサ決済の両面比較。

コラム:
| コラム | 出典 |
|---|---|
| 日程(レディーガー) | Ledgerの預金日 |
| 数量(レッジャー) | レジャー預金額 |
| プロセッサ | PayPal / Shopify / スクエア / ストライプ |
| 日程(加工者) | プロセッサの到着日 |
| 数量(加工者) | プロセッサ純ペイアウト |
| デルタ | レジャーの量 マイナスプロセッサの量 |
| 状態 | 再構成 / MISSING_IN_LEDGER / UNMATCHED_DEPOSIT / DATE_MISMATCH / UNRECONCILED_IN_LEDGER |

`UNRECONCILED_IN_LEDGER` 銀行フィードの場合: 支払いは、持っているレジャーラインです
文書にまだマッチされていない(通常のXero形状)。

ステータス列のカラーコード:
- 再構成→緑充填
- DATE_MISMATCH または UNRECONCILED_IN_LEDGER → 黄色の塗りつぶし
- MISSING_IN_LEDGER または UNMATCHED_DEPOSIT → 赤の塗りつぶし

### シート3:アクションアイテム

チェックリストから任意のオープンフラグ。 列:
| コラム | 補足 |
|---|---|
| 分類 | 必要事項(非分類または解約) / 受取人欠損 / 重複 / 再調整フラグ |
| 日 時 | 取引日 |
| 株式について | 取引通貨の額 |
| ベンダー/顧客 | 名称 |
| 説明 | 何が間違っているのか、何をすべきか |

開いている項目がない場合、単一の行が表示されます。 「オープンアクションアイテムなし - 本はきれいです」

### シート4:ペイロール(ペイロールコネクターが接続される場合のみ)

レジャーが記録されたものの横にあるステップ5a合計。 1列あたりのペイロール実行
請負業者の行と総行。 列:

| コラム | 出典 |
|---|---|
| 実行する | 契約者支払い行の日付、または「契約者」をチェックする |
| 総支払額 | ペイロールコネクター `totals.gross_pay` |
| 雇用税 | `totals.employer_taxes` |
| 従業員税 | `totals.employee_taxes` |
| ネットペイ | `totals.net_pay` ; 請負業者の行は使用します。 `total.wages` |
| Ledgerの給与計算 | 月間給与計算行は、日付で一致したレジャーから |
| デルタ | レジャーマイナス(ネットペイ+雇用税)、0.50以上フラグ |

集計のみ。このシートの従業員名や一人分の金額は、実行されません
カウントと月合計は会計士のニーズです。 Gustoのときの脚注
契約者列を「契約者決済カバー米国請負業者のみ」に供給

---

## PDF 概要 — 1ページ

レイアウト(最下まで):

``````text
[商号] 閉じるパケット — [月間年]
────────────────────────────────────────────────────────────

主繊維
収益 AUD XX、XXX
総合証拠金 XX%
純収入 AUD XX、XXX
Payroll AUD XX,XXX (X が動く) [ペイロールコネクターが接続されている場合のみ]

P&L サブモーリ
[150–250 単語のプレーン・イングリッシュ・ナレーション(ステップ7)]

アクション・ITEMS
X アイテムは注意が必要です · X 欠落レシート · X オープンフラグ
[または「本はきれいで、開いている項目がない」とすべてのクリアの場合

────────────────────────────────────────────────────────────
準備完了 [日付] · クラウデによって動力を与えられた
``````

きれいなサンセリフフォント(ヘレヴェチカまたは等価)を使用してください。ロゴは必要ありません。
証拠金は、すべての側面で0.75以上、きれいに印刷します。キーの通貨コード
数字は、ビジネスの所有物です( `AUD` 上記は例です。

**PDF の生成:** 実行時に`xlsxwriter`または`reportlab`のPythonライブラリを使用する
スクリプト、またはClaudeを指示して、デスクトップを介してコンテンツとエクスポートをレンダリングします。
コネクタのプリント-PDF機能。また、xlsxからPDFを印刷することもできます
スクリプトが利用できない場合は、P&Lシート。

---

<details>
<summary>原文を開く</summary>

````text
# Close Packet Format Reference

The close packet is two files: an xlsx workbook and a one-page PDF summary.

## File naming

```
close-packet-2024-03.xlsx
close-packet-2024-03-summary.pdf
```

Use ISO 8601 year-month (`YYYY-MM`) in the filename. Default save location is the
Desktop; use the user's preferred path if specified.

---

## xlsx workbook — three sheets

### Sheet 1: P&L

A formatted copy of the ledger's P&L for the target month. Two-column layout:
**Category** and **Amount**.

Required rows (in order):
1. Revenue subtotal
2. COGS subtotal
3. **Gross Profit** (bold)
4. **Gross Margin %** (bold, formatted as %)
5. Operating expenses by category (each on its own row)
6. Total Operating Expenses
7. **Net Income** (bold)

Include a MoM comparison column if prior-month data is available. Format amounts as
currency using the business's ISO code, never a bare symbol: `"AUD "#,##0.00`,
`"GBP "#,##0.00`, `"USD "#,##0.00` (`../../../shared/currency-and-locale.md`).
Negative values in red.

### Sheet 2: Reconciliation

Side-by-side comparison of ledger deposits vs. processor settlements.

Columns:
| Column | Source |
|---|---|
| Date (Ledger) | Ledger deposit date |
| Amount (Ledger) | Ledger deposit amount |
| Processor | PayPal / Shopify / Square / Stripe |
| Date (Processor) | Processor arrival date |
| Amount (Processor) | Processor net payout |
| Delta | Ledger amount minus processor amount |
| Status | RECONCILED / MISSING_IN_LEDGER / UNMATCHED_DEPOSIT / DATE_MISMATCH / UNRECONCILED_IN_LEDGER |

`UNRECONCILED_IN_LEDGER` is the bank-feed case: the payout is a ledger line that has
not yet been matched to a document (the usual Xero shape).

Color-code the Status column:
- RECONCILED → green fill
- DATE_MISMATCH or UNRECONCILED_IN_LEDGER → yellow fill
- MISSING_IN_LEDGER or UNMATCHED_DEPOSIT → red fill

### Sheet 3: Action Items

Any open flags from the checklist. Columns:
| Column | Notes |
|---|---|
| Category | Needs Attention (uncategorized or unreconciled) / Missing Receipt / Duplicate / Reconciliation Flag |
| Date | Transaction date |
| Amount | Amount, in the business's currency |
| Vendor / Customer | Name |
| Description | What's wrong and what to do |

If there are no open items, show a single row: "No open action items — books are clean."

### Sheet 4: Payroll (only when a payroll connector is connected)

The Step 5a totals beside what the ledger recorded. One row per payroll run
plus a contractor row and a total row. Columns:

| Column | Source |
|---|---|
| Run | Check date, or "Contractors" for the contractor-payments row |
| Gross pay | Payroll connector `totals.gross_pay` |
| Employer taxes | `totals.employer_taxes` |
| Employee taxes | `totals.employee_taxes` |
| Net pay | `totals.net_pay`; contractor row uses `total.wages` |
| Ledger payroll expense | The month's payroll expense lines from the ledger, matched by date |
| Delta | Ledger minus (net pay + employer taxes), flagged above 0.50 |

Totals only. No employee names or per-person amounts on this sheet — the run
count and the month totals are what an accountant needs. Footnote when Gusto
supplied the contractor row: "Contractor payments cover US contractors only."

---

## PDF summary — one page

Layout (top to bottom):

```
[Business Name]                    Close Packet — [Month Year]
────────────────────────────────────────────────────────────

KEY FIGURES
Revenue        AUD XX,XXX
Gross Margin   XX%
Net Income     AUD XX,XXX
Payroll        AUD XX,XXX (X runs)     [only when a payroll connector is connected]

P&L SUMMARY
[150–250 word plain-English narrative from Step 7]

ACTION ITEMS
X items needing attention · X missing receipts · X open flags
[or "Books are clean — no open items." if all clear]

────────────────────────────────────────────────────────────
Prepared [Date] · Powered by Claude
```

Use a clean sans-serif font (Helvetica or equivalent). No logo required. Keep
margins ≥ 0.75 in on all sides so it prints cleanly. The currency code in the key
figures is the business's own (`AUD` above is an example).

**Generating the PDF:** Use the `xlsxwriter` or `reportlab` Python library if running
a script, or instruct Claude to render the content and export via the Desktop
connector's print-to-PDF capability. The user can also print the PDF from the xlsx
P&L sheet if a script isn't available.
````

</details>
