# MCPアーキテクチャ — MCP サーバーのZoom

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-mcp/concepts/mcp-architecture.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-mcp/concepts/mcp-architecture.md`

# MCPアーキテクチャ — MCP サーバーのZoom

## MCPとは?

モデルコンテキストプロトコル(MCP)は、AIシステムが外部ツールやデータに接続する方法を標準化
ソース。顧客がMCPを調べ、呼び出しることができるMCP表面をホストするZoom露出。

## ホスト型ZoomMCP表面

### ZoomMCP

| 交通アクセス | URL |
|-----------|-----|
| ストリーム可能なHTTP(推奨) | `https://mcp-us.zoom.us/mcp/zoom/streamable` |
| SSE (フォールバック) | `https://mcp-us.zoom.us/mcp/zoom/sse` |

### ホワイトボード MCP

| 交通アクセス | URL |
|-----------|-----|
| ストリーム可能なHTTP(推奨) | `https://mcp-us.zoom.us/mcp/whiteboard/streamable` |
| SSE (フォールバック) | `https://mcp-us.zoom.us/mcp/whiteboard/sse` |

専用スキルでホワイトボードMCPをカバー
[../whiteboard/SKILL.md](../whiteboard/SKILL.ja.md).

## ディスカバリーモデル

クライアントロジックでツールのカウントをハードコードしないでください。

真実の現在のソースとして、MCP プロトコル`tools/list` 応答を使用します。
- ツール名
- 説明
- パラメータスキーマ
- 新しく追加されたか、削除されたツール

## 現在の機能形状

現在のZoomMCP表面は中心にされます:
- 面会検索
- 会議資産の取得
- 記録リソース検索
- MarkdownからDocsの作成をZoom

タスクが決定的なミーティングCRUDを必要とする場合、想定する代わりにREST APIのスキルを使用してください。
現在のZoomMCP面に存在する操作。

## 認証モデル

ユーザー OAuth は、第一次ドキュメントのパスです。
このプラグインのbundle の Zoom MCP サーバーで、ユーザーの OAuth を想定した auth モデルとして使用してください。

## 保護された資源メタデータ

ホストされているMCP表面は、OAuth保護リソースメタデータを通じてサポートされたスコープを広告します。
Zoom MCP 保護リソースメタデータは現在公開しています。
- `ai_companion:read:search`
- `meeting:read:assets`
- `meeting:read:search`
- `cloud_recording:read:content`
- `cloud_recording:read:list_user_recordings`
- `docs:write:import`
- `docs:read:export`

メタデータを保護したホワイトボード MCP は、現在公開しています。
- `whiteboard:write:whiteboard`
- `whiteboard:read:list_whiteboards`
- `whiteboard:read:whiteboard`

## トリバルモデル

`search_meetings` タイトルフィルタだけでなく、会議の上での準則経路です。
コンテンツ、リキャップ・リンクされたアセット、および記録連動したアーティファクト。

有用な結果の家族:
- AIの要約とリンクされたアセットで、リキャップ指向の結果
- 投稿前処理のコンテンツ検索のための録画指向の結果

パーサを書くとき、サーバからライブレスポンスのシェイプを検証するのではなく、
フィールド名が古い例です。

## 特徴 前提条件

**スマート録画**や **会議概要**などのAI Companion機能が特徴
有用な皮脂質およびrecap-linkedコンテンツの前提条件。それらは取り替えません
OAuth スコープが必要です。

## エラーレイヤー

失敗は2つのレイヤーで起こることができます。
- MCP プロトコルレイヤー ( `-32001` , `-32602` , `-32603` )
- ZoomAPIスタイルの許可/再ソースの失敗をMCP応答で監視

おすすめ [../references/error-codes.md](../references/error-codes.md) .

---

<details>
<summary>原文を開く</summary>

````text
# MCP Architecture — Zoom MCP Server

## What is MCP?

Model Context Protocol (MCP) standardizes how AI systems connect to external tools and data
sources. Zoom exposes hosted MCP surfaces that clients can discover and call over MCP.

## Hosted Zoom MCP Surfaces

### Zoom MCP

| Transport | URL |
|-----------|-----|
| Streamable HTTP (recommended) | `https://mcp-us.zoom.us/mcp/zoom/streamable` |
| SSE (fallback) | `https://mcp-us.zoom.us/mcp/zoom/sse` |

### Whiteboard MCP

| Transport | URL |
|-----------|-----|
| Streamable HTTP (recommended) | `https://mcp-us.zoom.us/mcp/whiteboard/streamable` |
| SSE (fallback) | `https://mcp-us.zoom.us/mcp/whiteboard/sse` |

Whiteboard MCP is covered by the dedicated skill
[../whiteboard/SKILL.md](../whiteboard/SKILL.md).

## Discovery Model

Do not hardcode tool counts in client logic.

Use the MCP protocol `tools/list` response as the current source of truth for:
- tool names
- descriptions
- parameter schemas
- newly added or removed tools

## Current Capability Shape

The current Zoom MCP surface is centered on:
- semantic meeting search
- meeting asset retrieval
- recording resource retrieval
- Zoom Docs creation from Markdown

If the task requires deterministic meeting CRUD, use the REST API skill instead of assuming
those operations exist on the current Zoom MCP surface.

## Authentication Model

User OAuth is the primary documented path.
Use user OAuth as the expected auth model for the bundled Zoom MCP servers in this plugin.

## Protected Resource Metadata

The hosted MCP surfaces advertise supported scopes through OAuth protected-resource metadata.
Zoom MCP protected-resource metadata currently exposes:
- `ai_companion:read:search`
- `meeting:read:assets`
- `meeting:read:search`
- `cloud_recording:read:content`
- `cloud_recording:read:list_user_recordings`
- `docs:write:import`
- `docs:read:export`

Whiteboard MCP protected-resource metadata currently exposes:
- `whiteboard:write:whiteboard`
- `whiteboard:read:list_whiteboards`
- `whiteboard:read:whiteboard`

## Retrieval Model

`search_meetings` is not just a title filter. It is a semantic retrieval path over meeting
content, recap-linked assets, and recording-linked artifacts.

Useful result families:
- recap-oriented results with AI summaries and linked assets
- recording-oriented results for post-meeting content retrieval

When writing parsers, validate the live response shape from the server rather than relying on
older example field names.

## Feature Prerequisites

AI Companion features such as **Smart Recording** and **Meeting Summary** are feature
prerequisites for useful semantic retrieval and recap-linked content. They do not replace the
required OAuth scopes.

## Error Layering

Failures can happen at two layers:
- MCP protocol layer (`-32001`, `-32602`, `-32603`)
- underlying Zoom API-style permission/resource failures surfaced through the MCP response

See [../references/error-codes.md](../references/error-codes.md).
````

</details>
