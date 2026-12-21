# 施策別の投資効果を分析する

[総合目次](../../../../README.md) ｜ [Common Roomによる顧客調査](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/common-room/skills/roi-attribution/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/common-room/skills/roi-attribution/SKILL.md`

## 定義情報

- 登録名　`roi-attribution`
- 用途　「Salesforce 結果に対する一般的なルーム担当者の活動 (機会、パイプライン、クローズドウォン)。 顧客の定義を最初に(ステージ、オペタイプ、量、マッチルール、タイミング)、そしてデータが許すアクションを返し、属性のあるアカウントをセグメントとして保存できる結果と属性をカウントします。 ROI、アトリビューション、'did Common Room ソースまたはこのパイプラインに影響を与える、再生または応答の取引への影響、およびQBR/EBR値レポート。 活動のみの質問には、管理者レポートを使用します。


# ROIと利益

お客様が「パイプライン」「ウォン」「共通ルームタッチ」をそれぞれ定義しています。この定義は、実行前に、実行可能であり、すべての番号で繰り返します。

ツール: `commonroom_get_catalog` , `commonroom_list_objects` (CRMレコード), `commonroom_query_analytics` (バックアップアクション), `commonroom_list_action_logs` (連絡先のワークフロー履歴ごと; 連絡先のアクションが有効になっている場所のみ).

## 回答できるもの

| 質問の形 | パス | 結果 |
| --- | --- | --- |
| アウトカムカウントと金額(month/type/stageまでに作成) | ステップ3 | エクスチェンジ |
| 1つの担当者/ 1つのセグメント/ 1つの行動の月→アカウントが反対を開く | A | 口座レベルのアトリビューション |
| opps の 10 はそれらに最初に共通部屋を、示しました | B | コンタクトレベル、ワークフローのアクションのみ、アクションログが有効になっている必要があります |
| 「パイプライン/ウォンが共通ルームソースをどれだけ行っていたか」 | C | アウトカム+活動の傾向、分類された相関 |

アクション行を返すと、アカウント、連絡先、ドメインがフィルタリングできないため、全体的にファンネルアトリビューションは可能です。質問がそれを必要とするときにフロントに言ってください。上記の最も近いパスを提供します。サンプルからアトリビューションを推定し、合計として提示しないでください。

## ステップ0 — あらゆる分析コールの基礎

- `filters` は、 `personaIds` または `memberIds` です。全ワークスペース: `list_objects` オブジェクトタイプ `Persona` 、すべての ID を null `parentId` とします。チーム名は省略されます(「BDR」、 「AE」)。
- Windows: ほとんどの1年; `start` / `end` ユーザのオフセット([ `2026-09-01T00:00:00-04:00` ])と `timeZone` 。
- 2つのコール形状。 プレット数: `metrics: ["recordsAddedToSep"]` (等)、いいえ `repMetrics` / `sepDestinations` フィルター。 アクションカウントと行: `metrics: ["actions"]` または `["records"]` とりあえず `filters.repMetrics` (値: `contactsResearched` , `recordsActioned` , `recordsAddedToSep` , `tasksMarkedDone` , `tasksDisqualified` )および任意 `sepDestinations` . 「repAction metrics だけにのみ適用する」でエラーをミックスします。
- 使用中の宛先名: `actions` によって `["sepDestination"]` `repMetrics: ["recordsAddedToSep"]` . シーケンスは `addTo…Sequence` ; `exportTo…` と `create…Prospect` は、多くの場合、シーケンスと一緒に送信されたCRM/レコード作成です。 - ユーザがそうでなければ、シーケンスをカウントします。
- プレイはセグメントです。 `list_objects` objectType `Segment` , `stringFilter` にほんご `segmentName` `like` . ほぼ重複する名前は共通です: 要求するか、またはあなたが使用した状態。

## ステップ1 — 結果データを見つける

1. `commonroom_get_catalog` — 応答は大きい; 抽出だけ `objectTypeId` ( `cot_…` ) の 機会オブジェクト(CRM の機会レコード"), アカウント(CRMアカウントレコード) 任意の「機会連絡先ロール」ジャンクション. イベント/タスクオブジェクト, 場合、現在の, 候補を満たしています. いいえ 機会オブジェクト → 停止: Salesforce 機会はマッピングされません。.
2. `list_objects` objectType `CustomField` , filter `entityType` eq `&lt;cot_id>` , プロパティ `["id","name"]` , 機会とアカウントの. 機会: ステージ, 量, タイプ / レコードタイプ, 作成日, クローズ日付. アカウント: domain/website フィールド. 作成日時 → 「ソース」 タイミングはチェックできません。

フィールドの ID は `properties` で `cf_…` ; 値が下に移動します `customFields.cf_…` .

## ステップ2 — 実際の値を表示し、定義を提案し、確認します

1. ユーザが最初に(ほとんどのワークスペースは主に更新されます)、 opp 型にフィルターします。 前の 6 か月で作成されるプロパティ `[stage]` 、 `limit` 50 からステージ値を読みます。 その後、残りの部分を `stringListFilter none [stages seen so far]` で表し、古いウィンドウの 1 回繰り返します - ステージ名ドリフト ("7 - クローズドウォン" → "クローズドウォン".
2. 同じフィルタ + `stringListFilter any [value]` , プロパティ `["recordCount"]` , `limit` 1 で、候補値を確認します。 `total` をお読みください。
3. 質問がウィンドウ全体(四半期以上、多くの担当者)の場合、現在アクションのサイズ(ステップ4)なので、適用できないタイミングルールを確認するためにユーザーに尋ねないでください。

1つのメッセージで提案し、ユーザーが確認または編集するように依頼します。

``````text
definition: <customer> v1
outcome_object: Opportunity (cot_…)
fields: { created: cf_…, close: cf_…, amount: cf_…, stage: cf_…, type: cf_… }
opp_types: [New Business]
pipeline_stages: [...]
won_stages: [...]            # すべてのネーミングの変形
excluded: { name_contains: ["test"] }
match: Account domain (cf_…) = action's company domain, else contact email domain
sourced_actions: recordsAddedToSep to [sequence destinations]   # タスクのマークドドン
influenced_actions: [contactsResearched, recordsActioned]
timing: { sourced: first sourced action before opp created, within 90 days;
          influenced: any action before close }
``````

ユーザーが後でセッションに貼り付けることができるテキストとして保存してください。すべての回答は`Definition: &lt;name>`から始まり、任意の探求オーバーライドです。

## ステップ3 - アウトカム番号

- バケット ≤ 100 opps: プロパティで 1 つの呼び出し `[stage, amount, created, close, "recordCount"]`, `limit` 100; カウントし、自分自身を合計.
- より大きいバケツ: `recordCount` とりあえず `limit` 1 バケツ(月×ステージグループ×タイプ)、量だけをピアジングして数量。
- CRM日付フィルター: `between` / `after` / `before` ISOの日付で; ウィンドウの最終日が`max`として使用した後に使用します。 (排他的なウィンドウのために、その`end`日付自体). `op: "in"` 期間は、これらのフィールドに何も返しません.
- レポート $0/blank の量を別々にまとめ、作成したタイムスタンプを比較します。同じ秒で作成される複数のオップは一括インポートやマイグレーションです。そのため、「アクションの後に作成」はそれらに対する弱い証拠です。

## ステップ4 — 属性

サイズは最初に: `query_analytics` `metrics: ["actions"]` , no `groupBy` , スライスのフィルタで ( `personaIds` または `memberIds` , プラス `segmentIds` 再生のための, `repMetrics` , `repMetrics: ["recordsAddedToSep"]` と `sepDestinations` 宛先に制限するとき).

**A. アクションファーストドメインマッチ** — までスライスします。 ~150 アクション (6 ページ). ビッグガー: 狭い ( 1 つの担当者, 1 月, 順序の宛先のみ) とユーザが残っていたことを伝えます.
1. 行: `metrics: ["actions"]` , `groupBy: ["action"]` , `limit` 25(大ページは応答サイズを上回ります)、続いて下さい `cursor` 終了まで。 `status: "succeeded"` 行はソースできます() `started` とりあえず `failed` 連絡は複数回表示されます。
2. 行ごとのドメイン: アンダーケース, 任意のスキームをストリップ, `www.` またはパス ( `acme.com/legal` → `acme.com` ). マッチオン `domain` (会社); `domain` が null の場合のみ、`contactEmail` ドメインを使用して、ジョブチェンジャーのメールが以前の雇用主である場合、それらのラベルは弱い - にマッチします。 無料のメールをドロップします。 ドメインごとにすべてのアクション(`startedAt`、リプ、アクション、`status`)を保ちましょう。それらから5ラベルをステップし、最初に報告されたタッチは、最も早い行動です。 行を数える。
3. 一致したアカウント: `list_objects` objectType `Object` と Account `cot_` , `stringListFilter any` ドメインフィールド (呼び出しあたりの 50 ドメイン) **とりあえず** ネストされたグループ `{"type":"and","target":"Object","objectConfigId":"&lt;opp cot>","targetAssocPaths":null,"clauses":[type/stage filters, created after window start]}` . プロパティ: 名前, ドメイン フィールド.
4. 彼らの反対:チャンス `Object` ネストされたアカウントグループ、ドメインで開始した後に作成することによってフィルタリングされた`any [matched domains]`。 プロパティ:名前、ステージ、量、作成、閉じます。
5. Label: **ソース** = 作成前のドメインの成功したソースコードアクションと、参照元内にある; **影響を受ける** = 閉じる前に任意のアクション。他に属性がない。これはアカウントレベルのものです。oppは、必ずしもそれらの連絡先からではなく、その担当者が行動した会社です。
6. B.1 と一致した opps のコンタクトレベルへのアップグレード: 担当者が動作するかどうか ( `recordId` ) は、反対にあるので言う - それは最も強力な証拠です このパスを与える.

**B. アウトカムファーストスポットチェック** — opps という名前の 10 点以下。
1. opps の連絡先(アクションログなしの作業): `list_objects` フィルタがグループである連絡先 `target: "Object"` , 機会の接触の役割 `cot_` , グループをグループに含む `target: "Object"` , 機会 `cot_` , 含んだ `stringFilter` `objectName` `eq &lt;opp name>` (アット) `or` これらを複数のオペスのためにグループ; `stringListFilter` エラー `objectName` ジャンクションを明示的に置く。それをスキップすると何も返さない。 名前の繰り返し(「更新」、 "拡張"):その名前の最初のカウント機会; 1つ以上のマッチがある場合、アカウントグループ(ドメイン)をフィルタに追加するか、いずれかのものを尋ねます。
2. `list_action_logs` が動作する場合のみ(連絡先の 1 つをテストします。"連絡先のアクションが有効になっていない" → ここに停止): `contactId` , `since` = 作成される — 見返し, `nextCursor` 以降 `hasMore` は false です。 以前に作成したアクションが合意された `sourced_actions` = ソース候補にマッチするログ `succeeded` をログに記録します。 他のワークフロー手順を無視します。 ワークフローは、フローが送信されセグメントの変更をカバーします。 参照あたりの 2 呼び出しについて。

**C. 相関関係** — 月別(ステップ3)による月別活動に加えて、( `records` によって `["month"]` ソース付き `repMetrics` ), ラベル付き **相関関係ではなく、アトリビューション** . これらのカウントには失敗と進行中の送信が含まれます, それらを試みをラベル付け, 成功したアクションではありません. CRMのリードソースフィールドは、顧客の自身のチャネルラベルとして表示することができます, 決してコモンズアトリビューションとして. トッププレイにパスAを提供.

## ステップ5 - プレゼント

1. `Definition: …` 行
2. 見出し、例えば「4 of 25」は9月に連続した担当者が新しいビジネスオプスを後に開いて($130kオープンパイプライン)。
3. 対面テーブル: opp、ドメイン、作成、ステージ、量、ラベル、最初のタッチ(rep、アクション、日付)、最初のタッチからoppへの日。
4. 適用範囲: パス、スライス、およびそれを除くもの、行動は(成功だけ)、ドメインの洞窟(会社、子会社、ジョブチェンジャー、比類のない行ごとの複数のドメイン)、$ 0の量、一括作成されたopps、テスト記録。
5. 「このプレイは価値がある」には、コントロールグループがないため、証拠が薄く強固なものなのか、そしてそれをしっかりしているのか(コンタクトレベルマッチ、2ヶ月目、対等プレイ)は、はい/いいえではなく、言う。

## ステップ6 — 結果をセグメントとして保存する

アトリビューションが演じる価値のあるリストを制作したときに、次のようにします。 「ジョブ変更再生後に反対を開くアカウント」 (見込み客の種目) または「1つを開いたことがないチームをカウント」(再エンゲージメントリスト)。

1. ドメイン別commonroom_list_objects(objectType Organization)で、Common Roomのマッチしたアカウントレコードの組織を検索します。
2. セグメントを生成 commonroom_create_segment (entityType 組織、フィルタなし)、定義、スライス、ウィンドウ後に名前付けられます。組織を commonroom_update_object お電話で最大100名まで
3. 作成前に依頼:名前とカウントを表示し、その名の既存のセグメントをチェックします。 commonroom_list_objects . そこで、理由で、追加されたものや拒否されたものについても報告します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: roi-attribution
description: "Tie Common Room rep activity to Salesforce outcomes (opportunities, pipeline, closed won). Agrees the customer's definitions first (stages, opp types, amount, match rule, timing), then counts outcomes and attributes them to rep actions where the data allows, and can save the attributed accounts as a segment. Use for ROI, attribution, 'did Common Room source or influence this pipeline', play or rep impact on deals, and QBR/EBR value reports. For activity-only questions use manager-report."
---

# ROI and Attribution

Every customer defines "pipeline", "won" and "touched by Common Room" differently. The definitions are the deliverable: agree them before computing, and repeat them with every number.

Tools: `commonroom_get_catalog`, `commonroom_list_objects` (CRM records), `commonroom_query_analytics` (rep actions), `commonroom_list_action_logs` (per-contact workflow history; only where contact actions are enabled).

## What can be answered

| Question shape | Path | Result |
| --- | --- | --- |
| Outcome counts and amounts (won, created, by month/type/stage) | Step 3 | Exact |
| One rep / one segment / one month of actions → which accounts opened opps | A | Account-level attribution |
| ≤ 10 named opps → was Common Room on them first | B | Contact-level, workflow actions only, needs action logs enabled |
| "How much of all our pipeline/won did Common Room source" | C | Outcomes + activity trend, labelled correlation |

Rep action rows can't be filtered by account, contact or domain, so whole-funnel attribution isn't possible yet. Say so up front when the question needs it, and offer the closest path above. Never estimate attribution from a sample and present it as a total.

## Step 0 — Basics for every analytics call

- `filters` needs `personaIds` or `memberIds`. Whole workspace: `list_objects` objectType `Persona`, every id with null `parentId`. Team names may be abbreviated ("BDR", "AE").
- Windows: at most one year; `start`/`end` with the user's offset (`2026-09-01T00:00:00-04:00`) and `timeZone`.
- Two call shapes. Per-rep counts: `metrics: ["recordsAddedToSep"]` (etc.), no `repMetrics`/`sepDestinations` filters. Action counts and rows: `metrics: ["actions"]` or `["records"]` with `filters.repMetrics` (values: `contactsResearched`, `recordsActioned`, `recordsAddedToSep`, `tasksMarkedDone`, `tasksDisqualified`) and optionally `sepDestinations`. Mixing them errors with "applies only to repAction metrics".
- Destination names in use: `actions` by `["sepDestination"]` with `repMetrics: ["recordsAddedToSep"]`. Sequences are `addTo…Sequence`; `exportTo…` and `create…Prospect` are CRM/record creation, often sent alongside the sequence — count sequences only unless the user says otherwise.
- A play is a segment: `list_objects` objectType `Segment`, `stringFilter` on `segmentName` `like`. Near-duplicate names are common: ask, or state which one you used.

## Step 1 — Find the outcome data

1. `commonroom_get_catalog` — the response is large; extract only the `objectTypeId` (`cot_…`) of the Opportunity object ("CRM Opportunity records"), Account ("CRM Account records") and any "Opportunity Contact Role" junction. Event/Task objects, if present, are meeting candidates. No Opportunity object → stop: Salesforce opportunities aren't mapped.
2. `list_objects` objectType `CustomField`, filter `entityType` eq `<cot_id>`, properties `["id","name"]`, for the Opportunity and then the Account. Opportunity: stage, amount, type / record type, created date, close date. Account: the domain/website field. No created-date field → "sourced" timing can't be checked; say so.

Field ids go in `properties` as `cf_…`; values come back under `customFields.cf_…`.

## Step 2 — Show real values, propose a definition, confirm

1. Filter to the opp type the user means first (most workspaces are mostly renewals). Read stage values from a small list: properties `[stage]`, `limit` 50, created in the last 6 months. Then surface the rest with `stringListFilter none [stages seen so far]` until it returns nothing, and repeat once for an older window — stage names drift ("7 - Closed Won" → "Closed Won").
2. Confirm candidate values with counts: same filter + `stringListFilter any [value]`, properties `["recordCount"]`, `limit` 1; read `total`.
3. If the question is window-wide (a quarter or more, many reps), size the actions now (Step 4) so you don't ask the user to confirm timing rules that can't be applied.

Propose in one message and ask the user to confirm or edit:

```yaml
definition: <customer> v1
outcome_object: Opportunity (cot_…)
fields: { created: cf_…, close: cf_…, amount: cf_…, stage: cf_…, type: cf_… }
opp_types: [New Business]
pipeline_stages: [...]
won_stages: [...]            # every naming variant
excluded: { name_contains: ["test"] }
match: Account domain (cf_…) = action's company domain, else contact email domain
sourced_actions: recordsAddedToSep to [sequence destinations]   # and/or tasksMarkedDone
influenced_actions: [contactsResearched, recordsActioned]
timing: { sourced: first sourced action before opp created, within 90 days;
          influenced: any action before close }
```

Keep it as text the user can paste into a later session. Every answer starts with `Definition: <name>` plus any per-question overrides.

## Step 3 — Outcome numbers

- Bucket ≤ 100 opps: one call with properties `[stage, amount, created, close, "recordCount"]`, `limit` 100; count and sum yourself.
- Larger buckets: `recordCount` with `limit` 1 per bucket (month × stage group × type); amounts by paging only the amount field.
- CRM date filters: `between`/`after`/`before` with ISO dates; use the day after the window's last day as `max` (for an end-exclusive window, its `end` date itself). `op: "in"` with a duration returns nothing on these fields.
- Report $0/blank amounts separately, and compare created timestamps: several opps created in the same second are a bulk import or migration, so "created after the action" is weak evidence for them.

## Step 4 — Attribution

Size first: `query_analytics` `metrics: ["actions"]`, no `groupBy`, with the slice's filters (`personaIds` or `memberIds`, plus `segmentIds` for a play, `repMetrics`, and `repMetrics: ["recordsAddedToSep"]` with `sepDestinations` when limiting to destinations).

**A. Action-first domain match** — slice up to ~150 actions (6 pages). Bigger: narrow (one rep, one segment, one month, sequence destinations only) and tell the user what was left out.
1. Rows: `metrics: ["actions"]`, `groupBy: ["action"]`, `limit` 25 (larger pages exceed the response size), follow `cursor` to the end. Only `status: "succeeded"` rows can source (`started` and `failed` can't); a contact can appear several times.
2. Domain per row: lowercase, strip any scheme, `www.` or path (`acme.com/legal` → `acme.com`). Match on `domain` (the company); use the `contactEmail` domain only when `domain` is null, and label those matches weak — for job changers the email is often the previous employer. Drop free-mail. Keep every action per domain (`startedAt`, rep, action, `status`); step 5 labels from them, and the first touch reported is the earliest action that qualifies. Count rows with neither.
3. Matched accounts: `list_objects` objectType `Object` with the Account `cot_`, `stringListFilter any` on its domain field (≤ 50 domains per call) **and** a nested group `{"type":"and","target":"Object","objectConfigId":"<opp cot>","targetAssocPaths":null,"clauses":[type/stage filters, created after window start]}`. Properties: name, domain field.
4. Their opps: opportunity `Object` filtered by created after window start with a nested Account group, domain `any [matched domains]`. Properties: name, stage, amount, created, close.
5. Label: **sourced** = a successful sourced action on the domain before created and within the lookback; **influenced** = any action before close; else not attributed. This is account-level: the opp is at a company the rep acted on, not necessarily from those contacts.
6. Upgrade to contact-level for the matched opps with B.1: if a contact the rep acted on (`recordId`) is on the opp, say so — that's the strongest evidence this path gives.

**B. Outcome-first spot check** — ≤ 10 named opps.
1. Contacts on opps (works without action logs): `list_objects` Contact whose filter is a group with `target: "Object"`, the Opportunity Contact Role `cot_`, containing a group with `target: "Object"`, the Opportunity `cot_`, containing `stringFilter` `objectName` `eq <opp name>` (an `or` group of these for several opps; `stringListFilter` on `objectName` errors). Put the junction in explicitly; skipping it returns nothing. Names repeat ("Renewal", "Expansion"): first count opportunities with that name; if more than one matches, add the Account group (its domain) to the filter, or ask which one.
2. Only if `list_action_logs` works (test one contact; "Contact actions are not enabled" → stop here): `contactId`, `since` = created − lookback, following `nextCursor` until `hasMore` is false. Earliest `succeeded` log before created whose action matches the agreed `sourced_actions` = sourced candidate; ignore other workflow steps. Covers workflow sends and segment changes, not research. About 2 calls per contact.

**C. Correlation** — outcomes by month (Step 3) beside activity by month (`records` by `["month"]` with the sourced `repMetrics`), labelled **correlation, not attribution**. These counts include failed and in-progress sends, so label them attempts, not successful actions. A CRM lead-source field can be shown as the customer's own channel label, never as Common Room attribution. Offer path A on the top play.

## Step 5 — Present

1. `Definition: …` line.
2. Headline, e.g. "4 of 25 accounts the rep sequenced in September opened New Business opps afterwards ($130k open pipeline)."
3. Per-opp table: opp, domain, created, stage, amount, label, first touch (rep, action, date), days from first touch to opp.
4. Coverage: path, slice and what it excludes, actions counted (successful only), domain caveats (multiple domains per company, subsidiaries, job changers, unmatched rows), $0 amounts, bulk-created opps, test records.
5. For "is this play worth it": there's no control group, so say whether the evidence is thin or strong and what would firm it up (contact-level matches, a second month, a comparable play) rather than a yes/no.

## Step 6 — Save the result as a segment

Offer it when the attribution produced a list worth acting on: "accounts that opened opps after the Job Change play" (a lookalike seed for prospect) or "accounts the team sequenced that never opened one" (a re-engagement list).

1. Find the matched Account records' organizations in Common Room by domain with commonroom_list_objects (objectType Organization).
2. Create the segment with commonroom_create_segment (entityType organization, no filter), named after the definition, slice and window; add the organizations with commonroom_update_object, up to 100 per call.
3. Ask before creating: show the name and count, and check for an existing segment of that name with commonroom_list_objects. Then report what was added and anything rejected, with the reason.
````

</details>
