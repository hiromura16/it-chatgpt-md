# 管理者向けの報告をまとめる

[総合目次](../../../../README.md) ｜ [Common Roomによる顧客調査](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/common-room/skills/manager-report/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/common-room/skills/manager-report/SKILL.md`

## 定義情報

- 登録名　`manager-report`
- 用途　「セールスマネージャーは、チームがCommon Roomを使用する方法を参照してください。週1回または月間のチームスナップショット、1:1の担当者のためのプレップ、コーチングフラグ(非アクティブ、研究ではなく送信、タスクバックログ)、チームが作業し、トレンドを再生し、レポート内の任意のリストをセグメントに変えます。 チーム全体で管理者レポートも提供しています。 チームをやっているのは、そのチームで、リプ活動、採用、プレイ活動に利用します。 パイプライン、会議、またはその活動に結びつく収益のために、ロイアトリビューションを使用します。


# マネージャーレポート

回答は、サーバーの合計が1つである`commonroom_query_analytics`から来ています。 1つのコールは小さなテーブルを返します。 アクション行を通して物事を自分でカウントするページはありません。

名付けされた担当者をスコア、ランク、比較しないでください。チーム合計は細く、それでメトリックによってソートされていないアルファベット順にリストされている1枚の生数です。

## 1. 「マイチーム」を検索(会話ごとにオンス)

1. `commonroom_list_objects` objectType `Me` → 呼び出し者の `id` と `personas` .
2. 管理するチーム: objectType `Persona` , filter `{"type":"and","clauses":[{"type":"stringFilter","field":"managedBy","params":{"op":"eq","value":"&lt;Me.id>"}}]}` . これらの ID を `filters.personaIds` に渡します。サブチームが含まれています。
3. 返しなし → チームを Common Room で管理しません。 `Me.personas` のチームの戻りは、そのチームを言うか、どのチームに尋ねるかだけです。
4. マネージャーは、管理するチームとサブチームのみを問い合わせることができます。他のチームが拒否されます。リクエストがその方法に失敗した場合は、そう明白に言ってください。管理者や所有者は、任意のチームを照会することができます。ワークスペース全体、リストペルソス(フィルタなし、1000を制限)、すべてのIDをnullで渡すことができます`parentId`。

名称別チーム→リストペルソスとマッチで、略語(BDR)→「ビジネス開発担当者」を割り当てます。 `groupBy: ["rep"]` チームで読む `repId` . 名前 → objectType で再生する `Segment` , `stringFilter` にほんご `segmentName` `like` ; ほぼ重複は共通なので、使用したか尋ねるか、または言う。

## 2. 時間

パス `time.timeZone` (ユーザーゾーン) 「今週」/「最終月」→ `start` / `end` 各エッジのゾーンのオフセットで、排他的に終了します。 オフセットは、日光節約の変更を渡る2つのエッジ間で異なることができます。 圧延 → `range` ( `P7D` , `P30D` )。 1年マックス。 マネージャーは数週間で考えます: 要求がない限り、月曜日から月曜日まで、最終週にデフォルトです。

## 3. マネージャーの質問

**チームスナップショット** 「私のチームをやってみる」
1. コンテキスト: `actions` によって `["rep","week"]` 最後の 8 週間を含む. このショーは、新しいです, 休眠, 破裂または衝突. 誰をフラグを立てる前にそれを読む.
2. 担当者: `contactsResearched` , `recordsActioned` , `tasksMarkedDone` , `tasksDisqualified` , `["rep"]` . リストは、すべての担当者 `lastActiveAt` (最新のページビュー) と `lastActionedAt` (最新のアクション), ウィンドウに限らず.
3. シーケンスは1件につき1件ずつ: `records` by `["rep"]` , `filters.repMetrics: ["recordsAddedToSep"]` , `sepDestinations` = 順序先 (**送信する** 参照) を送信します。これらは異なる連絡先なので、 `actions` カウントよりも下がります。
4. タスクを開く: `tasksOpen` によって `["rep"]`, `time.asOf` 今日と再び週の前に、変更のために.
5. 変更欄は、前の期間の2～3呼び出しとなります。
表1つを表示し、アルファベット順に返します。 担当者・研究・行動・シーケンス・タスクの送信・不特定・オープンタスク(変更)・変更・最終期間・最後のアクション。 その後、チームに関する2つまたは3つの文。

**コーチングフラグ** — 1:1 プレップのみ (番号名; 自分の前の週にのみ、担当者やチームと決して比較)
- 新規または返送: 最後の2週間前に8週間のコンテキストでアクションなし。 コンテキストは、長いギャップの後、新しい担当者を1つのバックから伝えることができないので、「新規または戻り」と言います。 低数のフラグを付けないでください。
- ドミトリー:90日( `lastActionedAt`)の行動なし。チームを離れるかもしれない。チェックをおすすめします。
- アクティブではなく、機能しない:ウィンドウ内のページビュー、すべてのメトリックで0。
- 大きい低下:前週の4週の半分の自身の平均、ちょうど先週の下。
- リサーチが送信されない:シーケンスは、自分の四半期に送信 `contactsResearched` .
- 多くを解散: `tasksDisqualified` 以上 `tasksMarkedDone` .
- バックログの増大: `tasksOpen` 週に1回以上、タスクが落ちる間に。オープンタスクの合計は、自動的に割り当てられたセグメント全体で、変更事項はサイズではなく、大きくなります。
- アウトリア: 週平均10倍以上の値が、通常はバルクまたは自動アクティビティを意味します。 「パフォーマンスとして読み込む前に検証」と言います。
これらは、予測ではなく会話のプロンプトです。そういったん言ってください。

**1:1 プレップ** — 1 件のフィードバック:
1. チームスナップショットから行を再利用する。そうしないと、スナップショットのステップ1〜5を`memberIds: [rep]`で実行します。
2. トレンド: `records` によって `["week","repMetric"]` とりあえず `repMetrics: ["contactsResearched","tasksMarkedDone"]` 最後の 8 週間以上経過すると、シーケンスは別々に送信されます。 `records` によって `["week"]` とりあえず `repMetrics: ["recordsAddedToSep"]` とりあえず `sepDestinations` = 順序の宛先 (参照) **送信する** )。 0で欠落した週を記入し、それらを最初に最も古いリストにしてください。
3. 彼らが働いたこと: `records` によって `["segment"]` と `repMetrics: ["recordsActioned"]` 過去4週間以上.
4. 最近の5つのアクション(**ドリルダウン**参照)、名前とタイトル。
出力: 前の期間、一行の傾向、トッププレイ、最近の行動、適用するコーチングフラグ、および2〜3の話ポイントは数字から描画されます。

**チームが働いていたのは、** : `records` によって `["segment"]` とりあえず `repMetrics: ["recordsActioned"]` (またはシーケンスは1つずつ送る **送信する** )、descを分類して下さい、10を制限して下さい;それから `records` によって `["segment","rep"]` とりあえず `segmentIds` 上位3位のNullセグメント=任意のプレイの外で動作します。

**トレンド** : `records` によって `["week"]` または `["month"]` 、プラス `["rep"]` または `["repMetric"]` と、 `filters.repMetrics` . 1つの呼び出しは、1つの期間ではなく、

**導入事例**(「私の担当者の多くがそれを使用する」): `repsActive` , `repCount` , `groupBy: []` , 1チームあたり。 パーレプグループ化はありません。 1つの担当者が使用するために `memberIds` .

## 4. メトリック参照

| メトリック | カウント数 | グループ会社 |
| --- | --- | --- |
| `contactsResearched` | 連絡する 返信 閲覧、開いた プロフィール の、 コピーされた電子メール/電話 の 電子メールで送信 | `rep` , `team` , `segment` , ペア |
| `recordsActioned` | 返信を録音し、どこかに送信し、セグメントの状態を変更し、タスクを完了します。 | 同じ |
| `tasksMarkedDone` / `tasksDisqualified` | タスクを分割して完了/解体 | 同じ |
| `tasksOpen` / `tasksAssigned` | タスクが割り当てられた(毎日スナップショットを関連付ける) | `rep`, `team`; `time.asOf` |
| `recordsAddedToSep` | 目的地、成功、またはない各目的地に送信された連絡先 | 含める必要があります。 `sepDestination` |
| `repsActive`, `repCount` | あらゆるアクションやページビュー/カバーされた担当者にフィードバック | `[]` ( `repCount` もももまた `team` ) |
| `actions`, `records` | アクションカウント/異なるレコード、フィルタリングされた1`repMetrics` | 担当者、チーム、セグメント、sepDestination、repMetric、actionType、レコードタイプ、月、週 |

`filters.repMetrics` と `sepDestinations` は `actions`/ `records` のみで動作します。別のメトリックのエラーを「repAction metrics だけに適用する」と渡すことで、これを実行します。

**送信する** ワークフローは、複数の宛先(Outreach シーケンスとSalesforceエクスポート)に1つの連絡先を送信します。一度使用して先の名を取得する: `actions` によって `["sepDestination"]` とりあえず `repMetrics: ["recordsAddedToSep"]` . シーケンスは `addTo…Sequence` ; `exportTo…` とりあえず `create…Prospect` CRMレコードを作成します。. レポートシーケンスは、そうでなければ送信, そして、シーケンスとCRMの番号を一緒に追加しません.

**読書結果。** 行が欠落している rep/week/segment 0 は、0 を意味します。 `team` 行は各担当者のチームなので、サブチームが別々に現れます。マネージャーが1つのチームを考えているなら、それらをロールアップします。 チーム合計は、毎回値を追加(担当者が2回働いた連絡先)。 `records` レコードは、毎回1回しかカウントされないため、週単位でウィンドウ全体にまとめて集計できます。 400 では、メッセージは許可された組み合わせの名前をつけます。一度に修正し、再試行します。

## 5. ドリルダウン

要求される場合のみ、1:1のプレップの5列: `metrics: ["actions"]`、 `groupBy: ["action"]`、同じフィルタ、 `limit` 25(大ページは応答サイズを超えた)。 行:日付、担当者、アクションタイプ、プレイ、目的地、 `status`(有料送信を含む)、連絡先メール、ドメイン、 `recordId`。 お名前、タイトルなど `list_objects` とりあえず `id` とりあえず `properties: ["fullName","title"]` , 1つの連絡先あたりの呼び出し, そのため、表示された行のみ.

## 6. プレゼント

- 管理者が「週2回の担当者が、先週の順番に何も送信しない」と機能できる1つの文をリードします。
- ウィンドウ、タイムゾーン、およびどのチームがカバーされているかをステータスします。
- 重要なときにメトリックがカウントされるか(「カウントの試み、成功またはない」)
- クライアントがサポートしている場合、チャートまたはドキュメントアーティファクトとしてトレンドのグラフを提供します。
- 活動は成果ではありません。パイプラインや会議のために、ロイアトリビューションに手を離します。

## 7. リストをセグメントに変える

ドリルダウンが管理者に行動する価値のあるリストを与えるとき — 「サムの調査を連絡しますが、送信されず」と「ジョブ変更プレイでアクションしたチームレコード」 — セグメントとして保存することができます。

1. ドリルダウン行から`recordId` sを収集します(リストが完了するまでカーソルでページ)。連絡先と組織を分離し、 1つのセグメントはレコードタイプを保持します。
2. セグメントを生成 commonroom_create_segment (フィルターなし、 `entityType` `contact` または `organization` レポートとウィンドウの後に名前付けられたレコードに一致させるために、レコードを commonroom_update_object お電話で最大100名まで
3. 作成前に尋ねる:名前、レコードの種類とカウントを表示し、その名の既存のセグメントをチェックしてください。 commonroom_list_objects 。その後、追加されたものや拒否されたものについても、理由で報告します。
4. 次のステップ: セグメントの連絡先を登録するか、コールリストに追加する(連絡先アクション)。

---

<details>
<summary>原文を開く</summary>

````text
---
name: manager-report
description: "Help a sales manager see how their team uses Common Room — a weekly or monthly team snapshot, 1:1 prep for one rep, coaching flags (inactive, researching but not sending, task backlog), which plays the team worked, and trends — and turn any list in the report into a segment. Also serves admins reporting across teams. Use for 'how's my team doing', rep activity, adoption and play activity. For pipeline, meetings or revenue tied to that activity, use roi-attribution."
---

# Manager Report

Answers come from `commonroom_query_analytics`, which totals on the server: one call returns a small table. Never page through action rows to count things yourself.

Don't score, rank or compare named reps. Team totals are fine, and so are per-rep raw counts listed in alphabetical order, not sorted by a metric.

## 1. Find "my team" (once per conversation)

1. `commonroom_list_objects` objectType `Me` → the caller's `id` and `personas`.
2. Teams they manage: objectType `Persona`, filter `{"type":"and","clauses":[{"type":"stringFilter","field":"managedBy","params":{"op":"eq","value":"<Me.id>"}}]}`. Pass those ids as `filters.personaIds`; sub-teams are included.
3. None returned → they manage no team in Common Room. Fall back to the team in `Me.personas` only if they say it's theirs, or ask which team.
4. Managers can query only the teams they manage and their sub-teams; anything else is denied. Say so plainly if a request fails that way. Admins and owners can query any team; for the whole workspace, list Personas (no filter, limit 1000) and pass every id with null `parentId`.

Other names: a team by name → list Personas and match, allowing abbreviations ("BDR" → "Business Development Representative"). A rep by name → `groupBy: ["rep"]` on the team and read `repId`. A play by name → objectType `Segment`, `stringFilter` on `segmentName` `like`; near-duplicates are common, so ask or say which you used.

## 2. Time

Pass `time.timeZone` (the user's zone). "This week" / "last month" → `start`/`end` with the zone's offset at each edge, end exclusive. The offset can differ between the two edges across a daylight-saving change. Rolling → `range` (`P7D`, `P30D`). Max one year. Managers think in weeks: default to the last full week, Monday to Monday, unless asked.

## 3. Manager questions

**Team snapshot** — "how's my team doing?"
1. Context: `actions` by `["rep","week"]` over the last 8 weeks including the current partial week. This shows who is new, dormant, bursty or collapsing. Read it before flagging anyone.
2. Per rep: `contactsResearched`, `recordsActioned`, `tasksMarkedDone`, `tasksDisqualified` by `["rep"]`. Lists every rep with `lastActiveAt` (latest page view) and `lastActionedAt` (latest action), both not limited to the window.
3. Sequence sends per rep: `records` by `["rep"]`, `filters.repMetrics: ["recordsAddedToSep"]`, `sepDestinations` = the sequence destinations (see **Sends**). These are distinct contacts, so they're lower than an `actions` count.
4. Open tasks: `tasksOpen` by `["rep"]`, `time.asOf` today and again a week ago, for the change.
5. Calls 2–3 for the previous period, for the change column.
Show one table, reps in alphabetical order: rep · researched · actioned · sent to sequence · tasks done · disqualified · open tasks (change) · change vs last period · last action. Then two or three sentences about the team.

**Coaching flags** — 1:1 prep only (name the number; compare the rep only with their own earlier weeks, never with other reps or the team):
- New or returning: no actions in the 8-week context before the last two weeks. The context can't tell a new rep from one back after a long gap, so say "new or returning"; don't flag them for low numbers.
- Dormant: no action for 90+ days (`lastActionedAt`). May have left the team; suggest checking.
- Active but not acting: page views in the window, 0 on every metric.
- Big drop: under half their own average of the previous 4 weeks, not just under last week.
- Researching but not sending: sequence sends under a quarter of their own `contactsResearched`.
- Disqualifying a lot: `tasksDisqualified` more than half of `tasksMarkedDone`.
- Backlog growing: `tasksOpen` up week over week while their tasks done fall. Open-task totals are often whole segments assigned automatically, so the change matters, not the size.
- Outlier: a value over 10× the rep's own weekly average usually means bulk or automated activity. Say "verify before reading as performance".
These are prompts for a conversation, not verdicts; say so once.

**1:1 prep** — one rep:
1. Reuse their rows from the team snapshot if you have it; otherwise run snapshot steps 1–5 with `memberIds: [rep]`.
2. Trend: `records` by `["week","repMetric"]` with `repMetrics: ["contactsResearched","tasksMarkedDone"]` over the last 8 weeks, and sequence sends separately: `records` by `["week"]` with `repMetrics: ["recordsAddedToSep"]` and `sepDestinations` = the sequence destinations (see **Sends**). Fill missing weeks with 0 and list them oldest first.
3. What they worked: `records` by `["segment"]` with `repMetrics: ["recordsActioned"]` over the last 4 weeks.
4. Five recent actions (see **Drill-down**), with names and titles.
Output: their numbers beside their previous period, the trend in one line, top plays, the recent actions, the coaching flags that apply, and 2–3 talking points drawn from the numbers.

**Which plays my team worked**: `records` by `["segment"]` with `repMetrics: ["recordsActioned"]` (or sequence sends per **Sends**), sort desc, limit 10; then `records` by `["segment","rep"]` with `segmentIds` for the top 3. Null segment = work outside any play.

**Trend**: `records` by `["week"]` or `["month"]`, plus `["rep"]` or `["repMetric"]`, with `filters.repMetrics`. One call, not one per period.

**Adoption** ("how many of my reps use it"): `repsActive`, `repCount`, `groupBy: []`, per team. There is no per-rep grouping; for one rep use `memberIds`.

## 4. Metric reference

| Metric | Counts | Groupings |
| --- | --- | --- |
| `contactsResearched` | Contacts the rep viewed, opened profiles of, copied email/phone of, emailed | `rep`, `team`, `segment`, pairs |
| `recordsActioned` | Records the rep messaged, sent somewhere, changed segment status on, completed a task for | same |
| `tasksMarkedDone` / `tasksDisqualified` | Segment tasks the rep completed / disqualified | same |
| `tasksOpen` / `tasksAssigned` | Tasks assigned now (latest daily snapshot) | `rep`, `team`; `time.asOf` |
| `recordsAddedToSep` | Contacts sent to each destination, success or not | must include `sepDestination` |
| `repsActive`, `repCount` | Reps with any action or page view / reps covered | `[]` (`repCount` also `team`) |
| `actions`, `records` | Action count / distinct records, filtered by `repMetrics` | any of rep, team, segment, sepDestination, repMetric, actionType, recordType, month, week |

`filters.repMetrics` and `sepDestinations` work only with `actions`/`records`; passing them with another metric errors with "applies only to repAction metrics".

**Sends.** A workflow often sends one contact to several destinations (an Outreach sequence plus a Salesforce export). Get the destination names in use once: `actions` by `["sepDestination"]` with `repMetrics: ["recordsAddedToSep"]`. Sequences are `addTo…Sequence`; `exportTo…` and `create…Prospect` create CRM records. Report sequence sends unless asked otherwise, and never add sequence and CRM numbers together.

**Reading results.** A missing rep/week/segment row means 0. `team` rows are each rep's own team, so sub-teams appear separately — roll them up if the manager thinks of one team. Team totals add per-rep values (a contact two reps worked counts twice). `records` counts a record once per rep per period, so weekly rows can sum to more than the whole window. On a 400, the message names the allowed combination; fix and retry once.

## 5. Drill-down

Only when asked, or five rows for 1:1 prep: `metrics: ["actions"]`, `groupBy: ["action"]`, same filters, `limit` 25 at most (larger pages exceed the response size). Rows: date, rep, action type, play, destination, `status` (failed sends included — show it), contact email, domain, `recordId`. For names and titles, `list_objects` with `id` and `properties: ["fullName","title"]`, one call per contact, so only for the rows shown.

## 6. Present

- Lead with one sentence a manager can act on ("Two of your eight reps sent nothing to sequences last week."), then the table.
- State the window, time zone and which teams are covered.
- Say what a metric counts when it matters ("sends count attempts, successful or not").
- Offer a chart for trends, as a chart or doc artifact if the client supports one.
- Activity isn't an outcome. For pipeline or meetings, hand off to roi-attribution.

## 7. Turn a list into a segment

When a drill-down gives the manager a list worth acting on — "contacts Sam researched but never sent", "records the team actioned in the Job Change play" — offer to save it as a segment.

1. Collect the `recordId`s from the drill-down rows (page with the cursor until the list is complete). Keep contacts and organizations separate; one segment holds one record type.
2. Create the segment with commonroom_create_segment (no filter, `entityType` `contact` or `organization` to match the records, named after the report and window), then add the records with commonroom_update_object, up to 100 per call.
3. Ask before creating: show the name, record type and count, and check for an existing segment of that name with commonroom_list_objects. Then report what was added and anything rejected, with the reason.
4. Offer the next step: enrolling the segment's contacts or adding them to a call list (contact-actions).
````

</details>
