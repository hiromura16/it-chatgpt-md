# 会議ライフサイクル — クラウドでREST を使う

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-mcp/examples/meeting-lifecycle.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-mcp/examples/meeting-lifecycle.md`

# 会議ライフサイクル — クラウドでREST を使う

現在のZoomMCP面は **なし** 決定的な会議を明らかにします
ツールの作成、更新、リストの作成、削除

ライフサイクル管理を会議する必要がある場合は、REST API のスキルをルートします。
- [../../rest-api/SKILL.md](../../rest-api/SKILL.ja.md)

## MCP がよいZoomレンズは何ですか

ZoomMCPの使用:
- 会議を横断するセマンティック検索
- 会議連動資産の回収
- レコーディングリソース検索
- MarkdownからDocsの作成をZoom

## クラウドの代わりに使用する方法

REST API を使用する:
- 会議を作成
- ミーティングのスケジュール変更または更新
- スケジュールされた会議を決定的にリスト
- ミーティングやイベントを削除

## ハイブリッドパターン

ユーザーがコンテンツやリキャップの意図を打ち合わせ、REST に渡したときに最初に MCP を使用する
次のアクションが決定的なリソース管理ステップになる場合だけ。

事例:

``````text
1. search_meetings
   q: "クライアントのオンボーディング"
   から: "2026-03-01"
   宛先: "2026-03-06"

2. get_meeting_assets
   会議: " MEETING_ID_OR_UUID"

3. ユーザーがミーティングを再スケジュールするか、または削除したい場合は、
   Zoomレスト・APIへのルートとCRUDの動作を実行します。
``````

## REST へのルートをすべきサンプルのプロンプト

- 「翌火曜日45分デザインレビューを作成」
- 「Q1計画会議を3pm Pacificで金曜日に実施する」
- 「3月10日予定のチーム同期会議を解除」
- 「今週の予定通りに会議を全部見てくれ」

---

<details>
<summary>原文を開く</summary>

````text
# Meeting Lifecycle — Use REST for CRUD

The current Zoom MCP surface does **not** expose deterministic meeting
create, update, list, or delete tools.

If the user needs meeting lifecycle management, route to the REST API skill:
- [../../rest-api/SKILL.md](../../rest-api/SKILL.md)

## What Zoom MCP Is Good For

Use Zoom MCP for:
- semantic search across meetings
- retrieval of meeting-linked assets
- recording-resource retrieval
- Zoom Docs creation from Markdown

## What To Use Instead for CRUD

Use the REST API for:
- create a meeting
- reschedule or update a meeting
- list scheduled meetings deterministically
- delete a meeting or occurrence

## Hybrid Pattern

Use MCP first when the user starts with meeting content or recap intent, then hand off to REST
only if the next action becomes a deterministic resource-management step.

Example:

```text
1. search_meetings
   q: "client onboarding"
   from: "2026-03-01"
   to: "2026-03-06"

2. get_meeting_assets
   meetingId: "MEETING_ID_OR_UUID"

3. If the user then wants to reschedule or delete the meeting,
   route to zoom-rest-api and perform the CRUD operation there.
```

## Example Prompts That Should Route to REST

- "Create a 45-minute design review for next Tuesday."
- "Move my Q1 planning meeting to Friday at 3pm Pacific."
- "Delete the team sync meeting scheduled for March 10th."
- "Show me all my scheduled meetings for this week."
````

</details>
