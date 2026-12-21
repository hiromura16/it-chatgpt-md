# レコードの1つのCRM

[総合目次](../../README.md) ｜ [小規模事業の実務](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/shared/crm-of-record.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/shared/crm-of-record.md`

# レコードの1つのCRM

同じルールのレジャーがフォロー, CRMに適用: ** ビジネスには1つがあります
CRM, スキルは、それを読んで - 一緒にブレンドされていない2.** HubSpot, Monday.com,
セールスフォース、Zoho CRMはピア( `connector-neutrality.md`)です。 どちらが接続されているか
レコードのCRM。 2つが接続されている場合、所有者名1(ルータ)
ステップ5の複数の選択)、スキルは、その1つだけを読んでいると言います
リードプールとパイプラインの合計. 2つのCRMは、合併された生成重複
コンタクト、二重カウントパイプライン、およびそれの同じ人が付いているコールリスト
週2回

**記録が回答に寄与する前に、組織を検証します。** ゾホーの
`getOrganization` 会社名を返し、その場合は、会社に一致しない
他社の報告ではなく、やり直し、止まり、言い換える
パイプライン。

**アウスバナーは、オナージュではありません。** 安価な読み取り値の1つをプローブ
利用できないCRMを宣言し、CSVに戻って落ちる.

---

## フィールドマッピング — HubSpot, Salesforce, Zoho CRM

これら3つのモデルは異なる、相違はより多くのより重要になります
フィールド名。 Monday.comは鉛オブジェクトを持っていません。そのボード・アス・CRMの形は、
crm-autopilot のスキルボディ。 Salesforce 名は標準オブジェクトとフィールド API 名です。
彼らはヘッドレス360の4つのツール( `discover`、 `describe`)を介して到達されます。
`dispatch_readonly` , `dispatch` ), 自分のツールとして決して — 参照
`connector-call-shapes.md`.

| スキルが必要とするもの | HubSpot | Salesforce | ゾーホCRM |
|---|---|---|---|
| リードプール | コンタクトフィルタ `lifecyclestage` = `Lead` / `MQL` | **`Lead` オブジェクト** と `IsConverted = false` — 変換されたリードの行は、主張し、除外する必要があります | **`Leads` モジュール** — コンタクトのステージではなく、別々のモジュール |
| リードステータス | `hs_lead_status` (除外 `Unqualified`) | `Status` (org の非修飾値を除く。ピックリストは、 `discover` , 説明, と実行します。 `dispatch_readonly` — `describe` オブジェクトではなく、操作自体が記述される | `Lead_Status` (除外 `Not Qualified` / `Junk Lead` ) |
| 営業品目 | An **関連する会社の記録** — 第二ホップ | `Company` , リードの明白なフィールド; 連絡先上, `AccountId` → `Account.Name` | **リードそのものの平原分野である「企業」** — ホップなし |
| どこから来たのか | `hs_analytics_source` | `LeadSource` | `Lead_Source` |
| 最終タッチ | `notes_last_contacted` | `LastActivityDate` — タスクとイベントの完了、レコードに null が記録されたものがない | `Last_Activity_Time` — **ディールに頻繁にヌルをオン リード** (以下参照) |
| 制作実績 | `createdate` | `CreatedDate` | `Created_Time` |
| お得な情報 | 取引: `dealname` , `dealstage` , `amount` , `closedate` | `Opportunity`: `Name`, `StageName`, `Amount`, `CloseDate`, `NextStep`, `IsClosed` | 取引: `Deal_Name` , `Stage` , `Amount` , `Closing_Date` |
| ディールの会社 | 関連する会社 | `AccountId` → `Account.Name` | `Account_Name` (ルックアップ — 読みます `.name`) |
| 活動ログ | 連絡のタイムラインに注意してください。 | a `Task` (コール、メール) または `Event` (ミーティング) with `WhoId` = コンタクトと `WhatId` = 機会 | レコードに `Calls` / `Tasks` または注記 |
| 無料のテキスト検索 | `search_crm_objects` | `discover` 「検索記録」, `describe` それ, `dispatch_readonly`; クエリ操作によるSOQL, 同じ3拍, 選択的なもののために | `searchRecords` , または `executeCOQLQuery` 選択的なもの |

### 知っておくべき構造の違い

**ゾホーでは、自社の会社名をリードしています。** HubSpotは連絡先の問い合わせが必要です
会社の適合をスコアするために、関連する会社レコード, そしてその関連付けが
フィット寸法をサイレントに平らにスコアを欠落させます。 Zohoのフラット
`Company` フィールドは、企業がリードをまっすぐオフにすることで、会社がフィットすることを意味します。
ZohoはレコードのCRMです, 会社のフィットは、*もっと*信頼性があります, あまりありません.

### null または同一の 2 つの事

どちらでも、寸法スコアをフラットにすることができます
フィールドを信頼:

- **`Last_Activity_Time` は、すべてのオープンリードで null を使用できます。** 上に表示されている間
  あらゆる取引。その保有場所、レジデンシーおよびエンゲージメントの寸法は、
  ランク上の点数とスコアが崩壊するのは同じフラットスコアの失敗
  HubSpotは異なる方向からヒットしました。 シグナルが空にしていると言います
  注文をランキングとして提示し、メールボックスのクロスチェックでリーンします。
- **開いたリードは、同じ `Created_Time` を 2 番目のものに運ぶことができます。** — バルク
  インポートスタンプ、一度に到着した12リードではなく。 リード年齢はそれを強制オフ
  意味がない。これは HubSpot の `createdate` と同じトラップで、Shopify の
  `createdAt` : レコードがインポートされた日付は、日付ではなく
  関係が始まりました。** タイムスタンプが疑わしいかどうかを確認してください
  年齢を問わず、何かをスコアリングする前のもの。

### COQLはWHERE句を必要とします

`select Deal_Name, Amount from Deals limit 12` で失敗
`SYNTAX_ERROR: missing clause` . COQLのクエリは、 `where` , なので、それを与えます
許された 1 ( `where Amount > 0` , `where Lead_Status != 'Not Qualified'` )
クエリを想定するのではなく、誤りが生じる。

### 変換されたリード

Zohoは、連絡先+アカウント+ディールにリードを変換し、元の葉を変換します
開いたプール。 作業リードを引っ張るときに`converted=false`を渡して下さい(デフォルト)
リスト、またはクローズドウォンの顧客は、電話する何かとして再登場します。

### Zohoが置き換えないもの

Zoho CRMは、連絡先を保持します, リード, 取引, そして、活動. それはあります **なし** 代替
メールコネクタ、カレンダー、または収益源。 電子メールを必要とするスキル
コンテキストまたはオープンタイムスロットは、Gmailやカレンダーがどのものであっても必要です
CRMは、それの背後にある.

---

<details>
<summary>原文を開く</summary>

````text
# One CRM of record

The same rule the ledger follows, applied to the CRM: **a business has one
CRM, and skills read it — not two blended together.** HubSpot, Monday.com,
Salesforce, and Zoho CRM are peers (`connector-neutrality.md`); whichever is connected is
the CRM of record. If two are connected, the owner names one (the router's
Step 5 multiple-choice), the skill says which, and reads only that one for
the lead pool and pipeline totals. Two CRMs merged produce duplicate
contacts, double-counted pipeline, and a call list with the same person on it
twice.

**Verify the org before any record contributes to an answer.** Zoho's
`getOrganization` returns the company name; if it doesn't match the business
you're working for, stop and say so rather than reporting another company's
pipeline.

**An auth banner is not an outage.** Probe with one cheap read before
declaring a CRM unavailable and falling back to CSV.

---

## Field mapping — HubSpot, Salesforce, Zoho CRM

These three model leads differently, and the difference matters more than the
field names. Monday.com has no lead object; its board-as-CRM shape is in the
crm-autopilot skill body. Salesforce names are the standard object and field API names;
they are reached through Headless 360's four tools (`discover`, `describe`,
`dispatch_readonly`, `dispatch`), never as tools of their own — see
`connector-call-shapes.md`.

| What the skill needs | HubSpot | Salesforce | Zoho CRM |
|---|---|---|---|
| The lead pool | Contacts filtered `lifecyclestage` = `Lead`/`MQL` | **The `Lead` object** with `IsConverted = false` — a converted lead's row persists and must be excluded | **The `Leads` module** — a separate module, not a stage on a contact |
| Lead status | `hs_lead_status` (exclude `Unqualified`) | `Status` (exclude the org's unqualified values; the picklist comes from an object-describe operation found with `discover`, described, then run with `dispatch_readonly` — `describe` itself describes operations, not objects) | `Lead_Status` (exclude `Not Qualified` / `Junk Lead`) |
| Company | An **associated company record** — a second hop | `Company`, a plain field on the lead; on a contact, `AccountId` → `Account.Name` | **`Company`, a plain field on the lead itself** — no hop |
| Where it came from | `hs_analytics_source` | `LeadSource` | `Lead_Source` |
| Last touch | `notes_last_contacted` | `LastActivityDate` — set by completed Tasks and Events, null on a record nothing was ever logged against | `Last_Activity_Time` — **populated on Deals, frequently null on Leads** (see below) |
| Created | `createdate` | `CreatedDate` | `Created_Time` |
| Deals | Deals: `dealname`, `dealstage`, `amount`, `closedate` | `Opportunity`: `Name`, `StageName`, `Amount`, `CloseDate`, `NextStep`, `IsClosed` | Deals: `Deal_Name`, `Stage`, `Amount`, `Closing_Date` |
| Deal's company | associated company | `AccountId` → `Account.Name` | `Account_Name` (a lookup — read `.name`) |
| Activity logging | note on the contact timeline | a `Task` (call, email) or `Event` (meeting) with `WhoId` = the contact and `WhatId` = the opportunity | a record in `Calls` / `Tasks`, or a Note |
| Free-text search | `search_crm_objects` | `discover` "search records", `describe` it, then `dispatch_readonly`; SOQL through the query operation, same three beats, for anything selective | `searchRecords`, or `executeCOQLQuery` for anything selective |

### The one structural difference worth knowing

**In Zoho, a lead carries its own company name.** HubSpot needs the contact's
associated company record to score company fit, and when that association is
missing the fit dimension silently scores flat. Zoho's flat
`Company` field means company fit is readable straight off the lead. Where
Zoho is the CRM of record, company fit is *more* reliable, not less.

### Two things that can be null or identical

Both make a dimension score flat if you
trust the field:

- **`Last_Activity_Time` can be null on every open lead** while being populated on
  every deal. Where that holds, the recency and engagement dimensions have
  nothing to rank on and the scores collapse — the same flat-score failure
  HubSpot hit from a different direction. Say the signals are empty rather than
  presenting the order as a ranking, and lean on the mailbox cross-check.
- **Every open lead can carry the same `Created_Time` to the second** — a bulk
  import stamp, not twelve leads that arrived at once. Lead age computed off it
  is meaningless. This is the same trap as HubSpot's `createdate` and Shopify's
  `createdAt`: **the date a record was imported is not the date the
  relationship started.** Check whether the timestamps are suspiciously
  identical before scoring anything on age.

### COQL needs a WHERE clause

`select Deal_Name, Amount from Deals limit 12` fails with
`SYNTAX_ERROR: missing clause`. Every COQL query needs a `where`, so give it a
permissive one (`where Amount > 0`, `where Lead_Status != 'Not Qualified'`)
rather than assuming the query is malformed.

### Converted leads

Zoho converts a lead into Contact + Account + Deal and the original leaves the
open pool. Pass `converted=false` (the default) when pulling a working lead
list, or a closed-won customer reappears as something to call.

### What Zoho does not replace

Zoho CRM holds contacts, leads, deals, and activity. It is **not** a substitute
for a mail connector, a calendar, or a revenue source. A skill needing email
context or open time slots still needs Gmail and Calendar regardless of which
CRM is behind it.
````

</details>
