# ツール — ホワイトボード MCP

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-mcp/whiteboard/references/tools.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-mcp/whiteboard/references/tools.md`

# ツール — ホワイトボード MCP

現在の `tools/list` の結果は、 `https://mcp-us.zoom.us/mcp/whiteboard/streamable` から .

## ツールカタログ

| ツール | 目的 | ガイドの適用範囲 |
|------|---------|----------------|
| `create_a_whiteboard_for_brainstorming` | 問題、アイデア、次のステップなど、ブレインストーム入力からホワイトボードを作成する | Whiteboard MCP 表面で利用可能。使用前にリクエストスキーマを検証 |
| `list_whiteboards` | 現在のユーザーまたは管理者コンテキストのホワイトボードをリストする | このガイドで読み込まれたワークフローでカバー |
| `create_a_whiteboard` | ホワイトボードを作成する | Whiteboard MCP 表面で利用可能。使用前にリクエストスキーマを検証 |
| `get_a_whiteboard` | ホワイトボードをホワイトボードで取得 `whiteboard_id` | このガイドで読み込まれたワークフローでカバー |
| `create_a_whiteboard_by_script` | スクリプト化されたコンテンツや構造化された入力を使用してホワイトボードを作成する | Whiteboard MCP 表面で利用可能。使用前にリクエストスキーマを検証 |
| `update_a_whiteboard_metadata` | ホワイトボードメタデータの更新 | Whiteboard MCP 表面で利用可能。使用前にリクエストスキーマを検証 |
| `create_a_whiteboard_for_meeting_summary` | ミーティング・スモーメン式入力からホワイトボードを生成 | Whiteboard MCP 表面で利用可能。使用前にリクエストスキーマを検証 |
| `create_a_whiteboard_for_strategy_analysis` | 戦略分析コンテンツのホワイトボードを生成 | Whiteboard MCP 表面で利用可能。使用前にリクエストスキーマを検証 |

## 対応するスコープファミリーは、Whiteboard MCP で広告

広告対象のホワイトボードMCP用の保護されたリソースメタデータ:
- `whiteboard:write:whiteboard`
- `whiteboard:read:list_whiteboards`
- `whiteboard:read:whiteboard`

---

<details>
<summary>原文を開く</summary>

````text
# Tools — Whiteboard MCP

Current `tools/list` result from `https://mcp-us.zoom.us/mcp/whiteboard/streamable`.

## Tool Catalog

| Tool | Purpose | Guide coverage |
|------|---------|----------------|
| `create_a_whiteboard_for_brainstorming` | Create a whiteboard from brainstorm inputs such as problems, ideas, and next steps | Available on the Whiteboard MCP surface; validate request schema before use |
| `list_whiteboards` | List accessible whiteboards for the current user or admin context | Covered by the read workflow in this guide |
| `create_a_whiteboard` | Create a whiteboard | Available on the Whiteboard MCP surface; validate request schema before use |
| `get_a_whiteboard` | Retrieve a whiteboard by `whiteboard_id` | Covered by the read workflow in this guide |
| `create_a_whiteboard_by_script` | Create a whiteboard using scripted content or structured input | Available on the Whiteboard MCP surface; validate request schema before use |
| `update_a_whiteboard_metadata` | Update whiteboard metadata | Available on the Whiteboard MCP surface; validate request schema before use |
| `create_a_whiteboard_for_meeting_summary` | Generate a whiteboard from meeting-summary style input | Available on the Whiteboard MCP surface; validate request schema before use |
| `create_a_whiteboard_for_strategy_analysis` | Generate a whiteboard for strategy-analysis content | Available on the Whiteboard MCP surface; validate request schema before use |

## Supported Scope Families Advertised by Whiteboard MCP

Protected-resource metadata for Whiteboard MCP advertised:
- `whiteboard:write:whiteboard`
- `whiteboard:read:list_whiteboards`
- `whiteboard:read:whiteboard`
````

</details>
