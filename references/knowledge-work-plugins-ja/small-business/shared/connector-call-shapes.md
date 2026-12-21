# コネクタコール形状 — 誤って取得しやすいパラメータ

[総合目次](../../README.md) ｜ [小規模事業の実務](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/shared/connector-call-shapes.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/shared/connector-call-shapes.md`

# コネクタコール形状 — 誤って取得しやすいパラメータ

**プラグインを横断共有** 下記の各行は、失敗する呼び出しです。
明らかな形状で、正しいものを使って動作します。 どれも
バグ; コネクタが必要とする形状であり、ツールの説明は不要
明らかになります。 コネクタの行を最初に呼び出しる前に読みます。

**任意の行の前に: 呼び出しにエントリ.** コネクタを2回登録可能
所有者のエントリとプラグインのマニフェストコピー(「小企業:&lt;manifest
key> `, tools prefixed ` mcp__plugin_small-business_` )。 呼び出しは、
承認済み、所有者のどちらの場合。プラグインコピーから拒否された呼び出しは、
オーナーのエントリーは「接続されていない」ではなく、
スキルの劣化経路や輸出を求める。ルールは
`connector-neutrality.md` 「ワンコネクター、2つの登録」

| コネクタ | ツール | 作品の形状 |
|---|---|---|
| エアウォールックス | `list_billing_invoices` | 「未払い」の場合、両 `status: FINALIZED` と `payment_status: UNPAID` ; `VOIDED` 請求書はまだ報告します。 `UNPAID` 列の運送 `billing_customer_id` 顧客名ではなく、 `retrieve_billing_customer` お名前、メールアドレス Airwallexの`number`は独自の番号です。 レジャーインボイス番号、現時点では `metadata` です。 デイトフィルタ (Date filter) `from_created_at` , `to_created_at` ) 取る `+0000` オフセットフォーム; 追跡 `Z` 請求書リスト(Airwallexのトラップリスト)で拒否されます。 接続されたサーバーのツールリストからツール名をとります。 |
| ぐっす | `update_payroll` | `get_payroll` はじめての 値 **交換する** : `hours: "45"` 45 をセットし、45 は追加しません。現在の値から合計を計算し、呼び出し前に「40 → 45」を表示します。 入社員・線は、単独で(一部更新) マテリアル化されたロスター(`employee_compensations`空、`calculated_at` null)のないペイロールは、空の`employee_compensations`配列で1呼び出して、それをポップアップし、実際の呼び出します。 ノンフFLSAステータスのみのタイムリーなライン編集。 サラリードの人の調整が行われる `fixed_compensations` 既存の名前の下に。 送信できません。 `run_payroll` です。このプラグインは呼び出しません。 |
| ガスト | `list_time_records` | 期間の開始日と終了日を奪います。 読む `source` フィールドの前に: `native` プレゼント `shifts` , `third_party` プレゼント `timesheets` , `none` どちらも同じようにします。 どちらの会社がサードパーティのみを返す。 管理者が入力しない限り、契約者のクロックタイムはnullに戻ります。 |
| ガスト | `record_time` | 必須: `company_uuid` , `company_member_uuid` (`list_time_records`から、従業員の尿素ではなく), `shift_started_at` および `shift_ended_at` を ISO8601 **明示的な UTC オフセット** とし、過去に `timezone` を IANA 名とします。 `on_existing` デフォルトは `add`; パス `update` プラス `shift_id` エントリを修正するには、または2回土地を上陸させます。 `shift_id` は、ネイティブトラッキングの`shifts`の下にあるシフトのidで、タイムシートの**top-level** IDをサードパーティ(ネストエントリIDが拒否)に割り当てます。 ネイティブトラッキングでは、 `update` も必要とされます。 `job_uuid` 、および `add` 複数のジョブを持つワーカーは、 `ambiguous_job` で選択されるまでを拒否します。 `job_uuid` を契約者のために省略します。 ネイティブ対応は、結果時間がありません。`list_time_records`を再読み込みすることにより確認します。そして、契約者の再読込みは、成功、失敗ではなく、空白の時計時刻で時間を表示します。再び書き込みしないでください。 |
| ガスト | `list_payrolls` | ベアコールは、過去6ヶ月に終わる期限を今日までカバーします。そのため、まだ終了していない現在の期間が欠落しています。ステージへの実行を見つけるには: `processing_statuses: unprocessed` with `end_date` 先の3か月間、その項目は`check_date`に最も近いです。 `calculated_at: null` は、ロースターはまだ材料化されていない給与(`update_payroll`参照)を示しています。 |
| HubSpot | `get_crm_objects` | 明示的なオブジェクト ID のみをとります。リストやフィルタクエリ(「オープン取引」、月が作成される連絡先)の使用には `search_crm_objects` フィルターを使って、それから `get_crm_objects` 必要な場合、完全なレコードの |
| HubSpot | `query_crm_data` | 必須パラメータ1個、 `sql` : HubSpot-dialectクエリ(1つのクエリあたり1つのオブジェクトタイプ、JOINなし、 `hs_object_id` id) フィールド名をしない未加工「メッセージ必須フィールド」エラーで、テキストやパラメータ名が失敗します。 コール `tool_guidance` 最初に (独自のルール) プロパティ名を `search_properties` で確認します。 シンプルなフィルタ `search_crm_objects` は簡単なパスです。 |
| 直感的なクイックブック | `qbo_contact_search_customer` | パラメータは`customer_name`で、`query`ではありません。 |
| 直感的なクイックブック | `qbo_accounting_get_ap_aging_summary` | ネットベンダーは、任意の本で負の残余合計を報告し、バケットにクレジットを発行します。`qbo_accounting_get_ap_aging_detail` を読んで、`transaction_type` 行をアンセットし、バケット ( `quickbooks-report-traps.md` , ゴミ 6). |
| 直感的なクイックブック | `profit_loss_quickbooks_account` | 応答の`totalExpenses`、`grossProfit`、および`grossProfitMargin`は行と`monthlyBreakdown`が実際の数字を運ぶ間0 / 100%を報告します。それら(Trap 2)を読みます。 |
| 直感的なクイックブック | `qbo_payroll_get_company_payroll_readiness` | 答えることができる `has_employees: false` しばらくの間 `qbo_payroll_get_employees` 戻り値 `total_count` 同じ会社で。両方を読んで、両方を言う、準備が整っていないと述べている間何もステージを言います(Trap 7)。 |
| 電子メール | `get_capabilities` | 両方の必要性 `user_request` (所有者が何をしようとしているのか、言葉で) `category` コネクターの指示に従って応答の動詞を、提示して下さい。 |
| セールスフォース | `discover` , `describe` , `dispatch_readonly` , `dispatch` | 四道具, 1 流れ, 毎回: `discover` 文言でやりたいことなら、ランクされた操作を返す; `describe` 呼び出しの前にパラメータを受け取り、読み取るもの。 `dispatch_readonly` 読み出し(カウント、SOQLクエリ、検索)の実行 `dispatch` 所有者が承認した書き込みのみで、署名付きユーザーのアクセスを強制します。 決して `dispatch` 読みません。 `dispatch` 操作を行わない `describe` 削除はありません。 ヘッドレス360サーバは、オーナー追加(カスタムコネクタ、パーオーガナアドレス)です。 |
| ショップ | `get-inventory-levels` | 1 コールあたり 1 個 `productId`; バルク読み取りはありません。. 実行ニーズをループします。, と、カタログが大きい場合は、どのくらいの読み方. |
| スクエア | `get_service_info` と `get_type_info` | 最初に`service`文字列(例:`payments`、`refunds`、`inventory`、 `customers`)が必要です。 それから`make_api_request`はそのサービスに対して失敗します。 |

**行を追加します。** 呼び出しが形状に失敗し、再試行に成功すると、
ここに行かないと、ひとつのスキル:コネクタに触れるすべてのスキル
一度に修正を取得します。それを形づけるために保って下さい;行動台はコネクターの行きます
独自のトラップファイル ( `quickbooks-report-traps.md` , `gmail-inbox-traps.md` ).

---

<details>
<summary>原文を開く</summary>

````text
# Connector call shapes — parameters that are easy to get wrong

**Shared across the plugin.** Each line below is a call that fails
on the obvious shape and works with the right one. None is a
bug; all are shapes the connector requires and the tool description does not
make obvious. Read the row for a connector before the first call to it.

**Before any row: which entry to call.** A connector can be registered twice —
the owner's own entry and the plugin's manifest copy (`small-business:<manifest
key>`, tools prefixed `mcp__plugin_small-business_`). Call whichever is
authorized, the owner's if both. A refused call from the plugin copy while the
owner's entry is live is not "not connected" and not a reason to take a
skill's degradation path or ask for exports. The rule is
`connector-neutrality.md`, "One connector, two registrations".

| Connector | Tool | Shape that works |
|---|---|---|
| Airwallex | `list_billing_invoices` | For "what is unpaid" pass both `status: FINALIZED` and `payment_status: UNPAID`; a `VOIDED` invoice still reports `UNPAID`. Rows carry `billing_customer_id`, not a customer name — `retrieve_billing_customer` for the name and email. Airwallex's `number` is its own numbering; the ledger invoice number, when present, is in `metadata`. Date filters (`from_created_at`, `to_created_at`) take the `+0000` offset form; a trailing `Z` is rejected on the invoice list (Airwallex's own trap list). Take tool names from the connected server's tool list. |
| Gusto | `update_payroll` | `get_payroll` first, always. Values **replace**: `hours: "45"` sets 45, it does not add 45 — compute the total from the current value and show "40 → 45" before calling. Omitted employees and lines are left alone (partial update). A payroll with no materialized roster (`employee_compensations` empty, `calculated_at` null) takes one call with an empty `employee_compensations` array to populate it, then the real call. Hourly lines edit only for nonexempt FLSA statuses; a salaried person's adjustment goes in `fixed_compensations` under an existing name. Cannot submit — that is `run_payroll`, which this plugin never calls. |
| Gusto | `list_time_records` | Takes the period's start and end dates. Read `source` before any field: `native` gives `shifts`, `third_party` gives `timesheets`, `none` gives neither. A company with both returns only third-party. Contractor clock times come back null unless an admin entered them. |
| Gusto | `record_time` | Required: `company_uuid`, `company_member_uuid` (from `list_time_records`, not an employee uuid), `shift_started_at` and `shift_ended_at` as ISO8601 **with an explicit UTC offset** and in the past, and `timezone` as an IANA name. `on_existing` defaults to `add`; pass `update` plus `shift_id` to correct an entry, or the hours land twice. `shift_id` is the shift's id under `shifts` on native tracking, and the timesheet's **top-level** id on third-party (the nested entry id refuses). On native tracking an `update` also requires `job_uuid`, and an `add` for a worker with several jobs refuses with `ambiguous_job` until one is chosen; omit `job_uuid` for a contractor. The native response carries no resulting hours: confirm by re-reading `list_time_records` — and a contractor's re-read shows the hours with blank clock times, which is success, not failure; do not write again. |
| Gusto | `list_payrolls` | A bare call covers pay periods ending in the past six months up to today, so a current period that has not ended yet is missing. To find the run to stage: `processing_statuses: unprocessed` with `end_date` up to three months ahead, then the item whose `check_date` is nearest. `calculated_at: null` marks a payroll whose roster is not yet materialized (see `update_payroll`). |
| HubSpot | `get_crm_objects` | Takes explicit object IDs only. For any list or filter query ("open deals," "contacts created this month") use `search_crm_objects` with filters, then `get_crm_objects` for the full records if needed. |
| HubSpot | `query_crm_data` | One required parameter, `sql`: a HubSpot-dialect query (one object type per query, no JOINs, `hs_object_id` as the id). Free text or any other parameter name fails with a raw "Missing required field" error that does not name the field. Call `tool_guidance` first (its own rule) and confirm property names with `search_properties`; for simple filters `search_crm_objects` is the easier path. |
| Intuit QuickBooks | `qbo_contact_search_customer` | The parameter is `customer_name`, not `query`. |
| Intuit QuickBooks | `qbo_accounting_get_ap_aging_summary` | Nets vendor credits into buckets and reports negative overdue totals with any books; read `qbo_accounting_get_ap_aging_detail` with `transaction_type` unset and bucket the rows (`quickbooks-report-traps.md`, Trap 6). |
| Intuit QuickBooks | `profit_loss_quickbooks_account` | The response's `totalExpenses`, `grossProfit`, and `grossProfitMargin` report 0 / 100% while the rows and `monthlyBreakdown` carry the real figures; read those (Trap 2). |
| Intuit QuickBooks | `qbo_payroll_get_company_payroll_readiness` | Can answer `has_employees: false` while `qbo_payroll_get_employees` returns a `total_count` on the same company. Read both, say both, stage nothing while readiness says not ready (Trap 7). |
| Mailchimp | `get_capabilities` | Needs both `user_request` (what the owner is trying to do, in words) and a `category` from its enum. Present the reply verbatim, per the connector's own instruction. |
| Salesforce | `discover`, `describe`, `dispatch_readonly`, `dispatch` | Four tools, one flow, every time: `discover` with what you are trying to do in plain words returns ranked operations; `describe` the one you pick and read its parameters before calling; `dispatch_readonly` runs it for any read (a count, a SOQL query, a search); `dispatch` only for the write the owner approved, and it enforces the signed-in user's access. Never `dispatch` a read, never `dispatch` an operation you did not `describe`, and there is no delete. The Headless 360 server is owner-added (custom connector, per-org address). |
| Shopify | `get-inventory-levels` | One `productId` per call; there is no bulk read. Loop the products the run needs, and say how many were read if the catalog is large. |
| Square | `get_service_info` and `get_type_info` | Need a `service` string first (e.g. `payments`, `refunds`, `inventory`, `customers`); a bare call fails. Then `make_api_request` against that service. |

**Adding a row.** When a call fails on shape and succeeds on retry, add the
row here rather than to one skill: every skill that touches the connector
gets the fix at once. Keep it to shape; behaviour traps go in the connector's
own trap file (`quickbooks-report-traps.md`, `gmail-inbox-traps.md`).
````

</details>
