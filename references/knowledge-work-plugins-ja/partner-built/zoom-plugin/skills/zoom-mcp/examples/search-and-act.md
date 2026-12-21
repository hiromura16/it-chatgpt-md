# 検索と行動 — MCP パターンをZoom

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-mcp/examples/search-and-act.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-mcp/examples/search-and-act.md`

# 検索と行動 — MCP パターンをZoom

現在のZoomMCPツール表面を使用して会議やアクションを取るためのパターン。

## トピックまたは時間範囲で検索

``````text
search_meetings
  q: "バゲットレビュー"
  から: "2026-03-01"
  宛先: "2026-03-06"
  page_size: 10
``````

既知のミーティング ID ではなく、ユーザーが議論したものから始まるとき、これを使用してください。

## アセットを検索して、アセットを調べる

``````text
ステップ1:
search_meetings
  q:「製品ロードマップ」
  から: "2026-03-01"
  宛先: "2026-03-06"

ステップ2:
get_meeting_assets
  会議: " MEETING_ID_OR_UUID"
``````

これは、要約を回復するための主要なMCPパターンです, 記録参照, リンクされたドキュメント, そして
会議関連資産

## レコードリソースのインスペクト

``````text
ステップ1:
search_meetings
  q: 「すべての手」
  から: "2026-03-01"
  宛先: "2026-03-06"

ステップ2:
get_recording_resource
  会議: " MEETING_ID_OR_UUID"
``````

ユーザーがトランスクリプトのキャプチャ可能または再生指向のリソースを必要とするときにこれを使用する
ターゲット会議を特定しました。

## Zoomドキュメントを作成する

``````text
ステップ1:
search_meetings
  q:「Q1計画」

ステップ2:
get_meeting_assets
  会議: " MEETING_ID_OR_UUID"

ステップ3:
専用の zoom-docs-mcp サーバーに切り替える

ステップ4:
create_file_with_content
  file_name : 「Q1計画概要」
  コンテンツ: "# 決定\n-..."
``````

## REST に渡るとき

ユーザーが以下のような決定的な操作を求める場合:
- 会議を作成
- 会議のスケジュール
- ミーティングの設定を更新する
- ミーティングを削除

流れを想定するのではなく [../../rest-api/SKILL.md](../../rest-api/SKILL.ja.md)へのルート
MCP 表面をZoomして、CRUD のミーティングを露出します。

## 事例紹介

- 「2月発売の商品発表に関する会議をし、まとめてみる」
- 「先週のオールハンドを探し、記録リソースを引き出します。」
- 「Q1の計画ディスカッションを検索し、要約からZoomドキュメントを作成」
- 「会議をキャンセル」→REST API スキルにオフします。

---

<details>
<summary>原文を開く</summary>

````text
# Search and Act — Zoom MCP Patterns

Patterns for finding meetings and taking action using the current Zoom MCP tool surface.

## Search by Topic or Time Range

```text
search_meetings
  q: "budget review"
  from: "2026-03-01"
  to: "2026-03-06"
  page_size: 10
```

Use this when the user starts from what was discussed rather than from a known meeting ID.

## Search Then Inspect Assets

```text
Step 1:
search_meetings
  q: "product roadmap"
  from: "2026-03-01"
  to: "2026-03-06"

Step 2:
get_meeting_assets
  meetingId: "MEETING_ID_OR_UUID"
```

This is the main MCP pattern for retrieving summaries, recording references, linked docs, and
other meeting-related assets.

## Search Then Inspect Recording Resources

```text
Step 1:
search_meetings
  q: "all hands"
  from: "2026-03-01"
  to: "2026-03-06"

Step 2:
get_recording_resource
  meetingId: "MEETING_ID_OR_UUID"
```

Use this when the user needs transcript-capable or playback-oriented resources after they have
identified the target meeting.

## Search Then Create a Zoom Doc

```text
Step 1:
search_meetings
  q: "Q1 planning"

Step 2:
get_meeting_assets
  meetingId: "MEETING_ID_OR_UUID"

Step 3:
switch to the dedicated zoom-docs-mcp server

Step 4:
create_file_with_content
  file_name: "Q1 Planning Summary"
  content: "# Decisions\n\n- ..."
```

## When to Hand Off to REST

If the user asks for deterministic operations such as:
- create a meeting
- reschedule a meeting
- update meeting settings
- delete a meeting

route to [../../rest-api/SKILL.md](../../rest-api/SKILL.md) instead of assuming the current
Zoom MCP surface exposes meeting CRUD.

## Example Prompts

- "Find meetings about the product launch in February and summarize them."
- "Look up last week's all-hands and pull the recording resources."
- "Search for Q1 planning discussions and create a Zoom Doc from the recap."
- "I need to reschedule a meeting" → hand off to the REST API skill.
````

</details>
