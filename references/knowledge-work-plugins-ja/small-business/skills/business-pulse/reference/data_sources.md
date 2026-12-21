# データの出典

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/business-pulse/reference/data_sources.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/business-pulse/reference/data_sources.md`

# データの出典

各パルスセクションから出力するMCPツールへの正確なマッピング。 **単一の並列バッチですべての呼び出しをディスパッチ** — シリアルをプルしません。

## 現金&ファイナンス(レジャー)

どのレジャーが接続されているかは、このセクションをフィード — MYOB, NetSuite, QuickBooks, Xero, または Zoho Books, ピア ( `../../../shared/connector-neutrality.md` ). QuickBooksテーブルは、最も長いためだけです。; Xero, NetSuite, MYOB, そして Zoho Books 下の表は、同じメトリックをマップします。 Amounts は、ビジネスの通貨コードを運ぶ ( `../../../shared/currency-and-locale.md` ); しきいは、その通貨にあります。

### QuickBooks

| メトリック | ツール | 補足 |
|---|---|---|
| 現金/銀行残高 | `cash_flow_quickbooks_account` | 現在の残高; 利用可能な場合、事前に週にデルタ対を示す |
| MTD 収益 | `profit_loss_quickbooks_account` | 毎月の現在の対. レポート行または`monthlyBreakdown`から収入と経費を読んで; 応答のトップレベル `totalExpenses` , `grossProfit` , `grossProfitMargin` 実際の行に対して0 / 100%を報告します (応答形状に欠陥があります), ので、それらを読みません |
| 優れた受取人 | QuickBooks 請求書リスト | 開いた/unpaid にフィルターをろ過して下さい |
| AR エイジング | QuickBooks 請求書リスト | 実施日:0～30、31～60、61+ |
| 過剰な請求書 | QuickBooks 請求書リスト | due_dateにフィルターをかける> 30日過去; 顧客名+量+日が過ぎる |

**Ledger の状態の処理** : レジャーのキャッシュがエラー、空の応答、または「接続されていない」状態を返すと、キャッシュセクション全体を "n/a — ledger unavailable" (名前付けなし) マークし、続行します。 再試行しないでください。

### サインイン

| メトリック | ツール | 補足 |
|---|---|---|
| 現金/銀行残高 | `get_cash_position` | QuickBooks キャッシュ読み取りと同じ役割 |
| MTDの収益、P&Lの傾向 | `get_profit_and_loss` | 現行月と前 |
| 受精可能なARの老化、上書き | `get_aged_receivables` | 顧客名 + 日数 + 期限超過。 ( `get_contacts_and_receivables` は Xero サーバーで非推奨です。呼び出しないでください) |

### NetSuite

| メトリック | ツール | 補足 |
|---|---|---|
| 現金、受取人、P&L | `ns_runReport` / `ns_runCustomSuiteQL` | 同じメトリック、同じセクション |

### MYOB

| メトリック | ツール | 補足 |
|---|---|---|
| MTDの収益、P&Lの傾向 | `myob_get_profit_loss` | 金融年度を最初に解決する `myob_get_financial_year_dates` |
| 受取可能、残余 | `myob_get_outstanding_customer_balances` | MYOBに現金残高が存在しない。 「MYOBから利用できない」としてキャッシュラインを離れる |

### 蔵書・書籍

通話料は、 `organization_id` から `list_organizations` .

| メトリック | ツール | 補足 |
|---|---|---|
| 現金/銀行残高 | `list_bank_accounts` と `filter_by=Status.Active` | 銀行口座と現金口座( `bcy_balance`は、通貨の同じ数字です)を渡るSum `current_balance`。履歴エンドポイントがないので、WoWのデタは、以前のパルスの保存された数値を必要とするか、省略されています |
| MTD 収益 | `list_invoices` とりあえず `date_start` / `date_end` 月間と月の `response_option=3` | カウントと合計 `total` を返します。 請求された収益、P&Lではなく、そう言う。 Zoho BooksはP&Lレポートエンドポイントを明示しません |
| 優れた受取人 | `list_invoices` とりあえず `status=unpaid` とりあえず `response_option=3` | 召喚 `balance` |
| AR の老化、過剰なインボイス | `list_invoices` と `status=overdue` , ソート によって `due_date` | 各持ち運び `due_days`(「323日経」)、 `customer_name` 、 `balance` 、 `email` ; 期限までにバケットを自分で |

Zohoデスクは、別のコネクタと別の組織IDです。この1つではなく、以下のサポートセクションにフィードします。

## 収益・販売(PayPal/Square/Stripe)

| メトリック | ツール | 補足 |
|---|---|---|
| 7日間の決済合計 | PayPal 取引 | 窓にSumが決済を完了 |
| セールストレンド | PayPal 取引 | 昨日と7日前の7日間、計算式 |
| 失敗/取引の終了 | PayPal 取引 | 任意のフラグ > 200 (ビジネス通貨; `thresholds.md` ) |
| スクエア決済 | スクエア(接続されている場合) | PayPalと同じ — 合計 + トレンド |
| 収益のストライプ | ストライプ `list_invoices` (接続されている場合) | ウィンドウの有料請求書 |
| ストライプ失敗した支払い | ストライプ API 読み込み — 課金/支払いの意図 (接続されている場合) | ウィンドウの料金が無効になります。任意のフラグ> 200(ビジネス通貨) |
| ストライプ紛争 | Stripe API は、競合 (接続されている場合) を読み取ります。 | ウィンドウに開いた紛争は、時計リストに移動します。 |

どの支払い方法でも使用できます。 PayPalとSquareが接続されている場合は、レポートを組み合わせてソースごとに処理します。

## パイプライン(HubSpot)

| メトリック | ツール | 補足 |
|---|---|---|
| ステージによるパイプライン | `search_crm_objects` type=deals ( `get_crm_objects` は明示的なIDを必要とします。 `../../../shared/connector-call-shapes.md` を参照してください) | 取引段階によるグループ;合計金額 |
| 今週のお得な情報 | `search_crm_objects` | ウィンドウで閉じるフィルター, ステージ = クローズドウォン |
| 脱尿は風邪を失います | `search_crm_objects` | フィルタ `notes_last_updated` > 7日前、オープンステージ。 取引に関する HubSpot の「Last Activity Date」です。 `hs_last_activity_date` または `hs_lastactivitydate` プロパティ |
| 今週の新人公司 | `search_crm_objects` | ウィンドウで作成されるフィルター |
| 取引/スライディング | `search_crm_objects` | クローズドされた取引を開く &lt; 今日 |

## コミットメント(Googleカレンダー)

| メトリック | ツール | 補足 |
|---|---|---|
| 今週のキーアイテム | `list_events` | 今週のフィルター;顧客、期限、重要なホールドとの表面会議 |
| 翌日7日間 | `list_events` | フォワード・ビュー; 外部のパーティーで何かを強調表示 |

## 時計リスト(GmailまたはMicrosoft 365)

| メトリック | ツール | 補足 |
|---|---|---|
| 緊急スレッド | `search_threads` | クエリ:`is:important OR is:starred`は7日間で |
| 顧客エスカレーション | `search_threads` | 問い合わせ: 過去7日間に「エスカレーション」「苦情」「お荷物」「返金」「緊急」などの条件 |
| タイム感度要求 | `search_threads` | 問い合わせ: `is:unread` + "deadline"、"ASAP"、"today"などのキーワード |

**Gmailのフォールバック** : Gmail 呼び出しエラー(auth flaky) の場合、Watch List をサイレントにスキップし、付録に「Gmail unavailable」を追加してください。パルスボディのエラーは表面しないでください。

## 内部信号(Slack/チーム)

| メトリック | ツール | 補足 |
|---|---|---|
| 緊急スレッド | Slack検索(接続されている場合) | 所有者関連チャネルの@mentionsまたは緊急信号でスレッド |
| アクションアイテム | Slack検索 | オーナーまたはフォローアップのためにタグ付けされたメッセージ |

この点の下のセクションでは、同じルールに従います。コネクタが利用可能な場合のみが含まれます。 セクションを完全に省略してください。

## 商取引(コネクティッドならShopify)

| メトリック | ツール | 補足 |
|---|---|---|
| 注文、収益、販売傾向 | `list-orders`, `run-analytics-query` | 7日前～7日前 |
| 充実した問題 | `list-orders` 過去の約束を埋め立てないようにフィルタリング | 時計リストに名前付き注文 |

## 充填(接続されている場合は、正方形)

| メトリック | ツール | 補足 |
|---|---|---|
| 充実した問題 | 正方形の注文 API ビア `make_api_request` | Shopifyと同じ時計リストトリートメント |

## ペイロール(接続されている場合は、Gusto)

| メトリック | ツール | 補足 |
|---|---|---|
| 次のペイロールの実行 | `list_payrolls` / `list_pay_periods` | 週の最大のキャッシュコミットメント |

## 広告(TikTok Ads、接続されている場合)

| メトリック | ツール | 補足 |
|---|---|---|
| 広告費、結果、結果ごとの費用 | TikTok 報告 (TikTok) `report_integrated_get` ) | 最後の7日対前7;販売傾向の横に座る |

## カードの支出(ランプ/コネクティッド)

| メトリック | ツール | 補足 |
|---|---|---|
| 週のカード支出 | ランプ `ramp_get_transactions` | ウィンドウのSum。単一のトランザクションを呼び出します> 500(ビジネス通貨) |
| 口座残高 | ランプ `ramp_get_ramp_business_account_balance` | 読書だけ |
| カードの支出 + 欠落した領収書 | 報酬 `Search` | 読み取り専用; 受領なしの費用をカウント |

## 署名(接続されている場合はDocuSign)

| メトリック | ツール | 補足 |
|---|---|---|
| 署名されていない封筒 | `getEnvelopes` 送信された状態にフィルタリング | 署名されていない座って任意のフラグ > 3 日, 名前付き |

## 内部信号(接続されている場合、RingExチャット)

| メトリック | ツール | 補足 |
|---|---|---|
| 緊急チームチャット投稿 | `read_team_chat` | Slack:エスカレーションキーワード、所有者を必要とするスレッドと同じロール。チャットのみ — コールデータが存在しません |

## カスタマーサポート(接続されている場合は、Zohoデスク)

| メトリック | ツール | 補足 |
|---|---|---|
| チケットの開演、エスカレーション | `getTickets` (`status`, `priority`, `sortBy=recentThread`) / `getTicketsMetrics` | カウントが開いて、任意の > 48h 未解決と優先度の高いフラグをつけます。 `getTickets` 拒否する `include` パラメーター — 追加のリクエストフィールド `fields` |

## リスクスキャン

メトリックプルと一緒に実行します。メトリックが最初に終了するのを待ちません。

| リスク | 出典 | トリガー条件 |
|---|---|---|
| オーバーデューAR | Ledgerの請求書/高齢者の受取人 | due_date > 30日前、未払い |
| お得な情報 | HubSpot | 取引を開く, 活動なし 7 + 日 |
| スリップされたお得な情報 | HubSpot | 営業終了、閉店 |
| 緊急メールスレッド | Gmail または Microsoft 365 の | `is:important` またはエスカレーションキーワード |
| 失敗した支払い | PayPal / スクエア/ストライプ | 失敗または終了 > 200(ビジネス通貨) |
| 新規紛争 | ストライプ/ペイパル | ウィンドウに開かれる全ての紛争 — 常に時計リストアイテム |
| スタレの署名されていない封筒 | DocuSign | 送信された封筒は、3日分 |
| 受取人 piling アップ | 費用 | 窓に受領せずに5+の費用 |

## 並列化

上記のすべては、単一のツールコールバッチで火災する必要があります。 完全なパルスは通常8〜15並列呼び出しです。 1つのエラーが発生した場合は、残りの部分は正常に進行し、失敗したソースはパルスの下部にある「利用不能」に表示されます。

---

<details>
<summary>原文を開く</summary>

````text
# Data Sources

Exact mapping from each pulse section to the MCP tool that produces it. **Dispatch all calls in a single parallel batch** — do not pull serially.

## Cash & Finance (the ledger)

Whichever ledger is connected feeds this section — MYOB, NetSuite, QuickBooks, Xero, or Zoho Books, as peers (`../../../shared/connector-neutrality.md`). The QuickBooks table is first only because it is the longest; the Xero, NetSuite, MYOB, and Zoho Books tables below map the same metrics. Amounts carry the business's currency code (`../../../shared/currency-and-locale.md`); thresholds are in that currency.

### QuickBooks

| Metric | Tool | Notes |
|---|---|---|
| Cash / bank balance | `cash_flow_quickbooks_account` | Current balance; show delta vs. prior week if available |
| MTD revenue | `profit_loss_quickbooks_account` | Current month vs. prior month. Read income and expenses from the report rows or `monthlyBreakdown`; the response's top-level `totalExpenses`, `grossProfit`, and `grossProfitMargin` report 0 / 100% against real rows (a defect in the response shape), so never read them |
| Outstanding receivables | QuickBooks invoice list | Filter to open/unpaid |
| AR aging | QuickBooks invoice list | Group by days since due: 0–30, 31–60, 61+ |
| Overdue invoices | QuickBooks invoice list | Filter to due_date > 30 days past; name customer + amount + days overdue |

**Ledger state handling**: if the ledger's cash read returns an error, empty response, or "not connected" state, mark the entire Cash section as "n/a — ledger unavailable" (naming which) and continue. Do not retry.

### Xero

| Metric | Tool | Notes |
|---|---|---|
| Cash / bank balance | `get_cash_position` | Same role as the QuickBooks cash read |
| MTD revenue, P&L trend | `get_profit_and_loss` | Current month vs. prior |
| Receivables, AR aging, overdue | `get_aged_receivables` | Name customer + amount + days overdue. (`get_contacts_and_receivables` is deprecated in the Xero server; do not call it) |

### NetSuite

| Metric | Tool | Notes |
|---|---|---|
| Cash, receivables, P&L | `ns_runReport` / `ns_runCustomSuiteQL` | Same metrics, same section |

### MYOB

| Metric | Tool | Notes |
|---|---|---|
| MTD revenue, P&L trend | `myob_get_profit_loss` | Resolve the financial year first with `myob_get_financial_year_dates` |
| Receivables, overdue | `myob_get_outstanding_customer_balances` | No cash balance exists in MYOB; leave the cash line as "not available from MYOB" |

### Zoho Books

Every call takes `organization_id` from `list_organizations`.

| Metric | Tool | Notes |
|---|---|---|
| Cash / bank balance | `list_bank_accounts` with `filter_by=Status.Active` | Sum `current_balance` across bank and cash accounts (`bcy_balance` is the same figure in base currency). No history endpoint, so the WoW delta needs the prior pulse's stored figure or is omitted |
| MTD revenue | `list_invoices` with `date_start`/`date_end` for the month and `response_option=3` | Returns the count and the summed `total`; invoiced revenue, not a P&L — say so. Zoho Books exposes no P&L report endpoint |
| Outstanding receivables | `list_invoices` with `status=unpaid` and `response_option=3` | Summed `balance` |
| AR aging, overdue invoices | `list_invoices` with `status=overdue`, sorted by `due_date` | Each carries `due_days` ("Overdue by 323 days"), `customer_name`, `balance`, `email`; bucket by due date yourself |

Zoho Desk is a separate connector and a separate organisation ID; it feeds the support section below, not this one.

## Revenue & Sales (PayPal / Square / Stripe)

| Metric | Tool | Notes |
|---|---|---|
| 7-day settlement total | PayPal transactions | Sum completed settlements in window |
| Sales trend | PayPal transactions | This 7 days vs. prior 7 days; compute delta |
| Failed / pending transactions | PayPal transactions | Flag any > 200 (business currency; `thresholds.md`) |
| Square settlements | Square (if connected) | Same as PayPal — sum + trend |
| Stripe revenue | Stripe `list_invoices` (if connected) | Paid invoices in window |
| Stripe failed payments | Stripe API read — charges/payment intents (if connected) | Failed charges in window; flag any > 200 (business currency) |
| Stripe disputes | Stripe API read — disputes (if connected) | Any dispute opened in window goes to the watch list, named |

Use whichever payment connectors are available. If both PayPal and Square are connected, report combined and per-source.

## Pipeline (HubSpot)

| Metric | Tool | Notes |
|---|---|---|
| Pipeline by stage | `search_crm_objects` type=deals (`get_crm_objects` needs explicit IDs; see `../../../shared/connector-call-shapes.md`) | Group by deal stage; sum amount |
| Deals closed this week | `search_crm_objects` | Filter closedate in window, stage = closed-won |
| Deals gone cold | `search_crm_objects` | Filter `notes_last_updated` > 7 days ago, open stage. That is HubSpot's "Last Activity Date" on deals — there is no `hs_last_activity_date` or `hs_lastactivitydate` property |
| New leads this week | `search_crm_objects` | Filter createdate in window |
| Stalled/slipped deals | `search_crm_objects` | Open deals where closedate < today |

## Commitments (Google Calendar)

| Metric | Tool | Notes |
|---|---|---|
| This week's key items | `list_events` | Filter to current week; surface meetings with customers, deadlines, important holds |
| Next 7 days | `list_events` | Forward-looking view; highlight anything with external parties |

## Watch List (Gmail or Microsoft 365)

| Metric | Tool | Notes |
|---|---|---|
| Urgent threads | `search_threads` | Query: `is:important OR is:starred` in last 7 days |
| Customer escalations | `search_threads` | Query: terms like "escalation," "complaint," "cancel," "refund," "urgent" in last 7 days |
| Time-sensitive requests | `search_threads` | Query: `is:unread` + keywords like "deadline," "ASAP," "today" |

**Gmail fallback**: if the Gmail call errors (auth flaky), skip Watch List silently and add "Gmail unavailable" to the appendix. Do not surface the error in the pulse body.

## Internal Signals (Slack / Teams)

| Metric | Tool | Notes |
|---|---|---|
| Urgent threads | Slack search (if connected) | Threads with @mentions or urgency signals in owner-relevant channels |
| Action items | Slack search | Messages directed at the owner or tagged for follow-up |

Every section below this point follows the same rule: include only if the connector is available; omit the section entirely if not.

## Commerce (Shopify, if connected)

| Metric | Tool | Notes |
|---|---|---|
| Orders, revenue, sales trend | `list-orders`, `run-analytics-query` | This 7 days vs. prior 7 |
| Fulfillment issues | `list-orders` filtered to unfulfilled past promise | Named orders to the watch list |

## Fulfillment (Square, if connected)

| Metric | Tool | Notes |
|---|---|---|
| Fulfillment issues | Square orders API via `make_api_request` | Same watch-list treatment as Shopify |

## Payroll (Gusto, if connected)

| Metric | Tool | Notes |
|---|---|---|
| Next payroll run | `list_payrolls` / `list_pay_periods` | Date and expected amount — the week's biggest cash commitment |

## Ads (TikTok Ads, if connected)

| Metric | Tool | Notes |
|---|---|---|
| Ad spend, results, cost per result | TikTok reporting (`report_integrated_get`) | Last 7 days vs. prior 7; sits beside the sales trend |

## Card spend (Ramp / Expensify, if connected)

| Metric | Tool | Notes |
|---|---|---|
| Week's card spend | Ramp `ramp_get_transactions` | Sum for window; call out any single transaction > 500 (business currency) |
| Account balance | Ramp `ramp_get_ramp_business_account_balance` | Read-only |
| Card spend + missing receipts | Expensify `Search` | Read-only; count expenses without receipts |

## Signatures (DocuSign, if connected)

| Metric | Tool | Notes |
|---|---|---|
| Unsigned envelopes | `getEnvelopes` filtered to sent status | Flag any sitting unsigned > 3 days, named |

## Internal signals (RingEx Chat, if connected)

| Metric | Tool | Notes |
|---|---|---|
| Urgent team-chat posts | `read_team_chat` | Same role as Slack: escalation keywords, threads needing the owner. Chat only — no call data exists here |

## Customer Support (Zoho Desk, if connected)

| Metric | Tool | Notes |
|---|---|---|
| Open tickets, escalations | `getTickets` (`status`, `priority`, `sortBy=recentThread`) / `getTicketsMetrics` | Count open; flag any > 48h unresolved and any priority High, named. `getTickets` rejects an `include` parameter — request extra fields with `fields` |

## Risks scan

Run these alongside the metric pulls — don't wait for metrics to finish first.

| Risk | Source | Trigger condition |
|---|---|---|
| Overdue AR | Ledger invoices / aged receivables | due_date > 30 days past, unpaid |
| Stalled deals | HubSpot | Open deal, no activity 7+ days |
| Slipped deals | HubSpot | Open deal, closedate in past |
| Urgent mail threads | Gmail or Microsoft 365 | `is:important` or escalation keywords |
| Failed payments | PayPal / Square / Stripe | Failed or pending > 200 (business currency) |
| New dispute | Stripe / PayPal | Any dispute opened in window — always a watch-list item |
| Stale unsigned envelope | DocuSign | Sent envelope unsigned > 3 days |
| Missing receipts piling up | Expensify | 5+ expenses without receipts in window |

## Parallelization

All of the above should fire in a single tool-call batch. A complete pulse is typically 8–15 parallel calls. If one errors, the rest proceed normally and the failed source appears in "Sources unavailable" at the bottom of the pulse.
````

</details>
