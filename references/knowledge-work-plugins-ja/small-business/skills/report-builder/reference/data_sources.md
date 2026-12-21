# データの出典

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/report-builder/reference/data_sources.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/report-builder/reference/data_sources.md`

# データの出典

メトリック・ツー・コレクターマッピング。1つの平行バッチですべてを引き出し、シリアル化しません。

---

## レジャー — ほとんどのレポートの背骨

ほとんどのSMBレポートは、会計のレジャーに解決します。 どの接続が接続されているか — MYOB、NetSuite、QuickBooks、Xero、または Zoho Books — はソースです。それらはピアーズ( `../../../shared/connector-neutrality.md`)です。 下記のメトリックファミリーは、QuickBooksのレポート名に書かれています。NetSuite、Xero、MYOB、Zoho Booksセクションでは、各家族がどこから来ているかを説明します。 株式は、ビジネスの通貨コード( `../../../shared/currency-and-locale.md` )を運ぶ。

### QuickBooks

| メトリックファミリー | どこから来るか |
|---|---|
| 収入、費用、純利益 | 利益と損失報告 — 行または`monthlyBreakdown`から、決して要約 `totalExpenses` / `grossProfit` / `grossProfitMargin`、実際の行に対して0 / 100%を報告する(Trap 2) |
| 所在地やクラスによる収入 | クラスまたは場所の分裂の P&L |
| AR エイジング | AR 老化の要約、常に禁忌 — 以下を参照してください。 |
| APエイジング | APエイジング **インフォメーション** ( `qbo_accounting_get_ap_aging_detail` ), 制約は`vendor_name`または`due_before`によって行を自分でバケットします。APエイジングの要約:それは、ベンダーがバケツにクレジットを送って負の残余合計を報告する(そのツールに欠陥がある`../../../shared/quickbooks-report-traps.md`トラップ6) |
| キャッシュポジション | バランスシート |
| 顧客による販売 | 顧客による販売の要約、ロールアップ行をフィルタリング — 以下を参照してください。 |
| 商品別販売 | 製品概要による販売 |
| 給与計算 | P&L のペイロール ライン |

**フォールバック:** QuickBooks が空に戻り、同期進行状態、またはauth エラーが返された場合、影響を受けるメトリック "n/a — QuickBooks が利用できなくなった" をマークし、他のソースを続行します。ループに再試行しないでください。所有者はミッドレポートを再接続するように依頼しないでください。

### 老化レポートは、毎回制約されなければならない

未禁の老化コールは、任意の実際の本に失敗します。 中型レジャーでは、ARエイジングサマリーは、100万文字を超える文字でうまく返り、ツールの出力限界をオーバーフローし、使用可能なものは何もありません。 これはエッジケースではありません。数百人の顧客を持つビジネスのための通常の結果です。

常に狭い引数を渡します。その3つが重要です:

- 一番上のNキャップなので、最大の残高が戻ってくる
- 最小の日経境界、現在のバケットを完全にドロップ
- 最小ドルのしきい値、小残高の長い尾をドロップ

報告書では、「少なくとも1日経つと最大残高」が有用な形状であり、常に適合しています。所有者が本物にすべてのラインを必要とする場合は、一回に全体ブックを求めるのではなく、顧客ごとの詳細レポートを引き出します。

同じルールは、ベンダーや期限によってそれを狭くする、詳細レポートから来るAPエイジングに適用されます。 それは2の小さな報告ですが、それは同じ方法で成長します。

### 顧客による販売倍数の親顧客

セールスバイカスタムサマリーは、サブ顧客やジョブを下下に任意の顧客に2行を返します。親のサマリ行と同じ親のための別の合計行。 彼らは同じ図を運ぶ。 レポートのトップカスタムリストには、両方が含まれています。

きちんと読んで、これはあなたのランキングで2回顧客を置きます。名前の下に1回、そして名前の「合計」として一度 — そしてあなたがそれを計算するすべての濃度図を上書きします。

メタデータ型がランク、合計、またはコンピュート濃度の前に合計としてマークする行をドロップします。親のサマリー行を保持してください。それは本当のものです。非濾過列に構築された集中は、時々間違っています。

---

## HubSpot - パイプラインと顧客

| メトリックファミリー | どこから来るか |
|---|---|
| ステージ別料金 | CRMのお得な情報検索 |
| 勝率、サイクルタイム | 最終日と結果の取引 |
| 重くされたパイプライン | 価値の時間段階の確率 |
| 新規連絡先、リードソース | コンタクトと日付とソースのプロパティを作成する |
| ディーラーオーナーのパフォーマンス | オーナーがグループ化したお得な情報 |

**観る:** CRMの取引値は予測です。 レポートがCRMと会計データを混合するとき、収益は常に本から来ます。 各番号がどこから来たのかを言いなさい。

---

## 支払プロセッサ

| 出典 | 何がいいのか |
|---|---|
| PayPal | 決済、手数料、紛争、取引詳細 |
| ストライプ | 決済、手数料、返金、サブスクリプション収益 |
| スクエア | 営業・店舗分割・チップ |

**リスクを倍増** ストライプで解決するShopifyの注文は両方に表示されます。レポートごとの収益源として1つのシステムを選び、まとめの選択を述べ、手数料とタイミングだけ他の使用。

---

## ショップ

注文、SKUレベルの収益、バリアント性能、フルフィルメントステータス、払い戻し。製品によってグループ化されているものの最高のソース。

COGSは通常Shopifyではありません。 証拠金メトリックはQuickBooksまたはアップロードされたコストファイルが必要です。

---

## NetSuite

セグメントの大きい端で共通。QuickBooksセクションと同じメトリックファミリー `ns_runReport` とりあえず `ns_runCustomSuiteQL` 、プラス項目レベルのCOGSおよび在庫評価。

---

## サインイン

同じメトリックファミリーは、QuickBooksセクションと同じです。 `get_profit_and_loss`(収入、費用、純利益、期間別)、 `get_aged_receivables`(ARエイジング、同じ老化対照規則)、および `get_bills`(AP)。組織は、ベース通貨と金融年を供給しているため、ビジネスの年末に対する定期的な参照が解決します。

---

## ランプと費用

カードの支出、費用のカテゴリ、領収書、払い戻し。 経費面のレポートに有用であり、まだ本をヒットしていない支出をキャッチするために。

**ランプ** 実際のビジネスと財務会計のバランスを歴史に、ベンダーの請求書の詳細と自然言語による分析を実施します。その書き込み操作 — 法案承認または拒否、同期する準備金マーク - に属します `ap-processor` 、レポートには絶対にありません。 ここにのみお読みください。

**値引きは読み取り専用検索です。** 経費報告書、個人費用、請求書、旅行、カテゴリーグループ合計、承認状態。 受取減免は、一流フィルタである:「受取なしの米ドル75を超える支出」が実質的なクエリと本物的に有用な報告である。

**払い戻しは両方で表示されます。** ここに重複して値下げを調べます。レポートごとのリマインスソースとして1つを選び、そのほかのものをユニークに保持し、プロセッサがフォローするのと同じルールで詳細に使用します。

---

## MYOB

MYOBショップのレジャー。 **読み込み専用。** 同じP&Lと受信可能な形状はQuickBooksで、中途を調べるよりも、レポートに固定する価値が3つのハードリミットがあります。

| メトリックファミリー | どこから来るか |
|---|---|
| 収入、費用、純利益 | P&L、月間または四半期ごとの故障および前年比の比較 |
| 顧客によるARの老化 | 優れた顧客バランス、リスクのフラグ |
| AP | 優れた支払能力 |
| 売上総数 | セールスインボイス合計 |
| 支払条件 | 標準的な支払の言葉 |

- **銀行や現金残高はありません。** MYOBはARとAPの脚を手元にキャッシュしません。MYOBから出されたキャッシュポジションメトリックは利用できず、ARの置換ではなく、ARを代用するというわけではありません。
- **顧客接点の細部無し。** 名称と残高のみ
- **3年財務年** 決算は、現在および前年2回をカバーしています。4年分の比較は利用できず、それで見栄えの短いシリーズを返す代わりに、完了です。
- 期間参照 — 「Last Quarter」、 "FYTD" — 所有者がカレンダーを言う場合を除き、*Business Financial Year*を意味します。 財政的な年日を一度解決し、実行中に再使用してください。

---

## 蔵書・書籍

Zohoショップのレジャー。文書レベルの読み込み、レポートエンドポイントなし —
メトリックファミリーはリストから組み立てられ、レポートはそう言います。

| メトリックファミリー | どこから来るか |
|---|---|
| 収入(請求) | `list_invoices` 集計合計の日付範囲 `response_option=3`; 顧客による `customer_id` , 経由項目 `item_id` |
| 費用について | `list_expenses` 日付範囲で、グループ化 `account_name` または `vendor_name` |
| AR エイジング | `list_invoices` と `status=overdue` , にバケットをオン `due_date` ; `list_contacts` と `filter_by=Invoice.OverDue` の 1 人あたり `outstanding_receivable_amount` |
| AP(オープンコミットメント) | `list_purchase_orders` 開いて、+ `list_expenses` と `status=unbilled` |
| キャッシュポジション | `list_bank_accounts` — `current_balance` アクティブなアカウントごとに |
| 顧客・製品別販売 | `list_invoices` によってグループ化される `customer_name` またはラインによって `item_name` ; `list_sales_orders` 注文はまだ請求されていません |
| 給与計算 | 利用不可 — P&L. ペイロールコネクターから取り出します ( `month-end-prep` ステップ5a)または輸出 |

- **P&L、キャッシュフロー、またはエイジングレポートエンドポイントはありません。** 「純利益」は、収入マイナスの記録費で、 ラベル付けされたもの。 実際のP&Lはレポートエクスポートから来ています。
- **請求オブジェクトとベンダーの支払いなし。** 購入注文と費用は、AP が負担します。
- **銀行取引フィードなし。** バランスのみ、 `uncategorized_transactions` 口座ごとにカウントします。
- 組織の記録( `get_organization` )は `country_code`、 `currency_code`、および `fiscal_year_start_month` を供給します。したがって、期間の基準は、事業年度末に解決します。

---

## アップロードされたファイルパス

**劣化したものではなく、一流モードです。** オーナーの大きなシェアは、ツールスプロールとクリーンコネクタがありません。

コネクターがメートルをカバーしないとき:

1. 「期間の営業報告をエクスポートし、ここにドロップ」という必要なことを具体的に言ってください。
2. CSV または XLSX を受け付けます。ヘッダ行とマップの列を spec のメトリックに読みます。
3. 必要な列が存在しない場合は、具体的に名前を付けてください。 "コストカラムがないため、マージンを計算できません" ではなく、メトリックをサイレントにドロップします。
4. 保存されたspecでファイルの列マッピングを録画して、次の実行が再利用できます。

ファイルが作成されたレポートは、実際のレポートです。同じチャットの要約と同じワークブックを配信します。

---

## 並列プルルール

ソースの呼び出しは1つのバッチでアウトします。レポートは一般的に4つまたは5つのシステムに触れ、シリアルプルは3秒のスキルを2分の2回待機させ、所有者が2回通過しないことを待っています。

社内でエラーを記録します。レポート付録にそれらを表面し、中間ストリームをしません。

---

<details>
<summary>原文を開く</summary>

````text
# Data Sources

Metric-to-connector mapping. Pull everything in one parallel batch; never serially.

---

## The ledger — the spine of most reports

Most SMB reports resolve to the accounting ledger. Whichever is connected — MYOB, NetSuite, QuickBooks, Xero, or Zoho Books — is the source; they are peers (`../../../shared/connector-neutrality.md`). The metric families below are written against QuickBooks report names; the NetSuite, Xero, MYOB, and Zoho Books sections say where each family comes from there. Amounts carry the business's currency code (`../../../shared/currency-and-locale.md`).

### QuickBooks

| Metric family | Where it comes from |
|---|---|
| Revenue, expenses, net income | Profit and Loss report — from the rows or `monthlyBreakdown`, never the summary's `totalExpenses` / `grossProfit` / `grossProfitMargin`, which report 0 / 100% against real rows (Trap 2) |
| Revenue by location or class | P&L with class or location split |
| AR aging | AR aging summary, always constrained — see below |
| AP aging | AP aging **detail** (`qbo_accounting_get_ap_aging_detail`), constrained by `vendor_name` or `due_before`; bucket the rows yourself. Never the AP aging summary: it nets vendor credits into the buckets and reports negative overdue totals (a defect in that tool, `../../../shared/quickbooks-report-traps.md` Trap 6) |
| Cash position | Balance sheet |
| Sales by customer | Sales by customer summary, rollup rows filtered — see below |
| Sales by product | Sales by product summary |
| Payroll expense | P&L payroll lines |

**Fallback:** if QuickBooks returns empty, a sync-in-progress state, or an auth error, mark the affected metrics "n/a — QuickBooks unavailable" and continue with other sources. Do not retry in a loop and do not ask the owner to reconnect mid-report.

### Aging reports must be constrained, every time

An unconstrained aging call fails on any real book. On a mid-size ledger the AR aging summary returns well over a hundred thousand characters, overflows the tool output limit, and comes back as nothing usable. This is not an edge case; it is the normal result for a business with a few hundred customers.

Always pass narrowing arguments. The three that matter:

- a top-N cap, so only the biggest balances come back
- a minimum days-overdue threshold, which drops the current bucket entirely
- a minimum dollar threshold, which drops the long tail of small balances

For a report, "the twenty largest balances at least one day overdue" is the useful shape and it always fits. If the owner genuinely needs every line, pull the detail report per customer rather than asking for the whole book at once.

The same rule applies to AP aging, which comes from the detail report: narrow it by vendor or due date. It is the smaller report of the two, but it grows the same way.

### Sales by customer double-counts parent customers

The sales-by-customer summary returns two rows for any customer with sub-customers or jobs underneath it: a summary row for the parent, and a separate total row for the same parent. They carry the same figure. The report's own top-customer list contains both.

Read naively, this puts a customer in your rankings twice — once under its own name and once as "Total for" that name — and overstates every concentration figure you compute from it.

Drop rows whose metadata type marks them as a total before you rank, sum, or compute concentration. Keep the parent summary row; it is the real one. Concentration built on unfiltered rows is wrong every time, not occasionally.

---

## HubSpot — pipeline and customers

| Metric family | Where it comes from |
|---|---|
| Deal counts by stage | CRM deals search |
| Win rate, cycle time | Deals with close dates and outcomes |
| Weighted pipeline | Deal value times stage probability |
| New contacts, lead sources | Contacts with create date and source property |
| Deal owner performance | Deals grouped by owner |

**Watch out:** CRM deal values are forecasts. When a report mixes CRM and accounting data, revenue always comes from the books. Say which source each number came from.

---

## Payment processors

| Source | What it's good for |
|---|---|
| PayPal | Settlements, fees, disputes, transaction detail |
| Stripe | Settlements, fees, refunds, subscription revenue |
| Square | In-person sales, per-location splits, tips |

**Double-count risk.** A Shopify order settled through Stripe appears in both. Pick one system as the revenue source per report, state the choice in the summary, and use the other only for fees and timing.

---

## Shopify

Orders, SKU-level revenue, variant performance, fulfillment status, refunds. Best source for anything grouped by product.

COGS usually is not in Shopify. Margin metrics need QuickBooks or an uploaded cost file.

---

## NetSuite

Common at the larger end of the segment. Same metric families as the QuickBooks section via `ns_runReport` and `ns_runCustomSuiteQL`, plus item-level COGS and inventory valuation.

---

## Xero

Same metric families as the QuickBooks section, from `get_profit_and_loss` (revenue, expenses, net income, by period), `get_aged_receivables` (AR aging, same aging-constraint rules), and `get_bills` (AP). The organisation record supplies the base currency and financial year, so period references resolve against the business's year end.

---

## Ramp and Expensify

Card spend, expense categories, receipts, reimbursements. Useful for expense-side reports and for catching spend that has not yet hit the books.

**Ramp** also carries real business and treasury account balances with history, plus vendor bill detail and natural-language spend analytics. Its write actions — approve or reject a bill, mark a bill ready to sync — belong to `ap-processor`, never to a report. Read only, here.

**Expensify is read-only search.** Expense reports, individual expenses, invoices, trips, category-grouped totals, and approval-state statuses. Receipt substantiation is a first-class filter: "expenses over USD 75 with no receipt attached" is a real query and a genuinely useful report.

**Reimbursements appear in both.** Ramp and Expensify overlap here. Pick one as the reimbursement source per report, say which, and use the other for detail it uniquely holds — the same rule the processors follow.

---

## MYOB

The ledger for MYOB shops. **Read-only.** Same P&L and receivables shape as QuickBooks, with three hard limits worth stating in the report rather than discovering mid-run.

| Metric family | Where it comes from |
|---|---|
| Revenue, expenses, net profit | P&L, with monthly or quarterly breakdown and prior-year comparison |
| AR aging by customer | Outstanding customer balances, with at-risk flags |
| AP | Outstanding payables |
| Sales totals | Sales invoice totals |
| Payment terms | Standard payment terms |

- **No bank or cash balances.** MYOB gives the AR and AP legs, never cash on hand. A cash-position metric sourced from MYOB is not available — say so rather than substituting AR.
- **No customer contact detail.** Names and balances only.
- **Three financial years.** Reporting covers the current and prior two financial years. A four-year comparison is not available; say so instead of returning a short series that looks complete.
- Any period reference — "last quarter", "FYTD" — means the *business financial year* unless the owner says calendar. Resolve the financial-year dates once and reuse them across the run.

---

## Zoho Books

The ledger for Zoho shops. Document-level reads, no report endpoints — the
metric families are assembled from lists, and the report says so.

| Metric family | Where it comes from |
|---|---|
| Revenue (invoiced) | `list_invoices` by date range with `response_option=3` for the summed total; by customer via `customer_id`, by item via `item_id` |
| Expenses | `list_expenses` by date range, grouped on `account_name` or `vendor_name` |
| AR aging | `list_invoices` with `status=overdue`, bucketed on `due_date`; `list_contacts` with `filter_by=Invoice.OverDue` for per-customer `outstanding_receivable_amount` |
| AP (open commitments) | `list_purchase_orders` open, plus `list_expenses` with `status=unbilled` |
| Cash position | `list_bank_accounts` — `current_balance` per active account |
| Sales by customer / product | `list_invoices` grouped by `customer_name` or by line `item_name`; `list_sales_orders` for orders not yet invoiced |
| Payroll expense | Not available — no P&L. Take it from the payroll connector (`month-end-prep` Step 5a) or an export |

- **No P&L, cash-flow, or aging report endpoints.** "Net income" is invoiced revenue minus recorded expenses, labelled as such; a true P&L comes from the Reports export.
- **No bill object and no vendor payments.** AP is purchase orders and expenses only.
- **No bank-transaction feed.** Balances only, with an `uncategorized_transactions` count per account.
- The organisation record (`get_organization`) supplies `country_code`, `currency_code`, and `fiscal_year_start_month`, so period references resolve against the business's year end.

---

## The uploaded-file path

**This is a first-class mode, not a degraded one.** A large share of owners have tool sprawl and no clean connector.

When no connector covers a metric:

1. Say plainly what you need: "Export your sales report for the period and drop it here."
2. Accept CSV or XLSX. Read the header row and map columns to the spec's metrics.
3. If a needed column is absent, name it specifically — "there's no cost column, so I can't compute margin" — rather than silently dropping the metric.
4. Record the file's column mapping in the saved spec so the next run can reuse it.

A report built from a file is a real report. Deliver the same chat summary and the same workbook.

---

## Parallel-pull rule

Every source call goes out in one batch. Reports commonly touch four or five systems, and serial pulls turn a thirty-second skill into a two-minute wait that owners will not sit through twice.

Record failures internally. Surface them in the report appendix, never mid-stream.
````

</details>
