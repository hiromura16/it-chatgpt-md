# Zoomドキュメントを作成する

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-mcp/examples/create-zoom-doc.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-mcp/examples/create-zoom-doc.md`

# Zoomドキュメントを作成する

専用の`zoom-docs-mcp`サーバーを使用して、Zoom Docsの作成と検索を行います。
ドキュメントの公式ツールは `create_file_with_content` と `get_file_content` です。

## 必須範囲

- `docs:write:import`

## 基本フロー

### ステップ1:ソースコンテンツを収集する

ソースがコンテンツに会う場合、まず現在のZoom MCP検索ツールを使用します。

``````text
search_meetings
  q:「Q1計画」
  から: "2026-03-01"
  宛先: "2026-03-06"
``````

``````text
get_meeting_assets
  会議: " MEETING_ID_OR_UUID"
``````

### ステップ2:Zoomドキュメントを作成する

``````text
create_file_with_content
  file_name : 「Q1 企画・行動項目」
  コンテンツ: "#アクションアイテム\n\n-所有者:..."
``````

任意変数:
- `parent_id` 特定のフォルダーまたは親オブジェクトの下にドキュメントを配置する

## 検証結果形状

成功するコールのリターン:
- `file_id`
- `file_link`

クライアントが作成したファイル ID を少なくとも取得し、実際には直接の Docs リンクが頻繁に実行されるように期待します。
MCP クライアントから受け取る実際の応答を常に解析します。

## 事例紹介

- 「今日の計画会議からアクションアイテムでZoomドキュメントを作成」
- 「製品レビューを検索し、Zoom Docとしてrecapを公開します。」
- 「これらのマークダウンノートをZoomドキュメントに書き込む」

---

<details>
<summary>原文を開く</summary>

````text
# Create a Zoom Doc

Use the dedicated `zoom-docs-mcp` server for Zoom Docs creation and retrieval.
The official documented docs tools are `create_file_with_content` and `get_file_content`.

## Required Scope

- `docs:write:import`

## Basic Flow

### Step 1: Gather the source content

If the source is meeting content, first use the current Zoom MCP retrieval tools.

```text
search_meetings
  q: "Q1 planning"
  from: "2026-03-01"
  to: "2026-03-06"
```

```text
get_meeting_assets
  meetingId: "MEETING_ID_OR_UUID"
```

### Step 2: Create the Zoom Doc

```text
create_file_with_content
  file_name: "Q1 Planning — Action Items"
  content: "# Action Items\n\n- Owner: ..."
```

Optional parameter:
- `parent_id` to place the document under a specific folder or parent object

## Verified Result Shape

Successful calls return:
- `file_id`
- `file_link`

Expect clients to expose at least the created file ID, and in practice often a direct Docs link.
Always parse the actual response you receive from the MCP client.

## Example Prompts

- "Create a Zoom Doc with the action items from today's planning meeting."
- "Search for the product review and publish the recap as a Zoom Doc."
- "Turn these Markdown notes into a Zoom Doc."
````

</details>
