# Zoom MCP

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-mcp/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-mcp/SKILL.md`

## 定義情報

- 登録名　`zoom-mcp`
- 用途　バンドルされたZoom MCPコネクタのガイド。会議、録画、ミーティングアセット、またはトランスクリプトへのツールベースのアクセスを計画またはトラブルシューティングする際にMCPワークフローにルーティングした後に使用します。 ルートZoomDocsは専用のDocs MCPサーバーとWhiteboard固有のリクエストを`zoom-mcp/whiteboard`に要求します。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「Zoommcp」
  - 「Zoommcpサーバー」
  - 「Zoommcpツール」
  - 「Zoomツール/リスト」
  - 「Zoomツール/コール」
  - 「仲間のトランスクリプト」
  - 「アタニカル検索」
  - 「Zoomセマンティックミーティング検索」
  - 「コンテンツによるZoom検索会議」
  - 「Zoomミーティングアセットmcp」
  - 「Zoom録画リソースmcp」
  - "mcp 経由でZoomドキュメント"
  - 「mcpでZoomトランスクリプトをZoom」
  - 「mcpによるトランスクリプトの変換」


# ZoomMCP

このClaudeプラグインのバンドルされたZoom MCPコネクタのガイド。 優先`design-mcp-workflow`または[setup-zoom-mcp](../setup-zoom-mcp/SKILL.ja.md)最初に、ツール表面の詳細、authの期待、およびMCP固有の制約については、ここでルートします。

# ZoomMCPサーバー

このプラグインは、AI エージェントのアクセスの `mcp-us.zoom.us` で、Zoom のホストされている MCP サーバーをバンドルします。

- 面会検索
- 会議リンク資産の取得
- 記録リソース検索

Zoomドキュメントは、別々のバンドルされたサーバーで公開されます。

- `zoom-docs-mcp` で `mcp.zoom.us`
- Zoomドキュメントの作成と検索のための目的構築

メインのZoom MCPサーバーから現在のツール名:

- `get_meeting_assets`
- `search_meetings`
- `get_recording_resource`
- `recordings_list`

たとえば、UI の MCP クライアントの名前空間 サーバー ツールは `zoom-mcp:recordings_list` です。
上記の未加工工具名をauthoritativeとして扱います。

Docs 固有の MCP の動作は、専用の `zoom-docs-mcp` サーバーを使用する必要があります。

専用MCPのホワイトボード固有の作業は、専用のスキルで覆われています
[whiteboard/SKILL.md](whiteboard/SKILL.ja.md).

## 最初の手順

**1. バンドルされたコネクターによって期待されるトークンを輸出して下さい:**

``````text
export ZOOM_MCP_ACCESS_TOKEN="your_zoom_user_oauth_access_token"
``````

**2. プラグインを有効にまたは再起動すると、Claude はバンドルされた MCP サーバーの定義を再起動します。**

**3. 発見を検証して下さい:**
- クライアントが確認できる `recordings_list` , `search_meetings` , `get_meeting_assets` ,
  と `get_recording_resource` .
- クライアントが生のプロトコル検査を調べた場合、 `tools/list` は権威ある発見ソースです。
- 現行のカタログは、 [references/tools.md](references/tools.md) .

**4. 最初の有用な呼び出しを実行します。**
``````text
recordings_list
  userId: "me" の使い方
  から: "2026-03-01"
  宛先: "2026-03-06"
  page_size: 10
``````

## 重要なメモ

**1. ユーザー OAuth は、文書化された実行パスです。**

ZoomMCPの実行パスとして **一般的なアプリ** と **ユーザーレベルの OAuth** を使用します。
このプラグインでツールの使用。サーバーからサーバーへ、OAuth をサポートしている MCP のオースモデルとして使用しないでください。

**2.ZoomMCPはMCP固有の粒度スコープを使用します**

ZoomMCPスコープセットは、旧幅なRESTスコープと同じではありません。
メインのZoom MCPサーバーのキースコープは以下の通りです。
- `ai_companion:read:search` — Zoom会議、Zoomチャット、Zoomドキュメントを横断検索し、クエリに基づいて最も関連性の高い結果を返します。
- `meeting:read:search` — ミーティングを検索し、ビュー
- `meeting:read:assets` — 会議の資産を見る
- `cloud_recording:read:list_user_recordings` — ユーザーのすべてのクラウド録画をリストします。
- `cloud_recording:read:content` — 録画コンテンツのスコープを読み込む
- `docs:write:import` — インポートで新しいファイルを作成する
- `docs:read:export` — Markdown形式のファイルコンテンツを読み込む

特にZoom Docs MCPでは、公式のドキュメントページでは、これらの詳細な文書化されたツールのスコープが表示されます。
- `docs:write:import` — インポートで新しいファイルを作成する
- `docs:read:export` — Markdown形式のファイルコンテンツを読み込む

**3. AIのコンパニオンの特徴は規模の取り替えではなく特徴の前提条件です**

会員検索、ミーティングアセット、録画コンテンツ検索はアカウントによって異なります
のような特徴 **スマート録画** とりあえず **会議概要** 有用な結果のために。 これらの機能
設定は、必要な OAuth スコープを置き換えません。

**4. Whiteboardは別のMCPの表面です**

ZoomMCPエンドポイントとホワイトボードMCPエンドポイントは別々です。 ホワイトボード固有のルート
リクエストは[whiteboard/SKILL.md](whiteboard/SKILL.ja.md)に。

**5. 決定的な会合のCRUDのためのRESTを使用して下さい**

現在のZoomMCPツール表面は決定論を明らかにしません
ミーティング作成、更新、削除ツール。ユーザーがCRUD操作を明示的に会合する必要がある場合は、
. [../rest-api/SKILL.md](../rest-api/SKILL.ja.md) までのルート

## サーバーエンドポイント

| 交通アクセス | URL |
|-----------|-----|
| ストリーム可能なHTTP(推奨) | `https://mcp-us.zoom.us/mcp/zoom/streamable` |
| SSE (フォールバック) | `https://mcp-us.zoom.us/mcp/zoom/sse` |

専用ドキュメント MCP サーバー:

| 交通アクセス | URL |
|-----------|-----|
| ストリーム可能なHTTP(推奨) | `https://mcp.zoom.us/mcp/docs/streamable` |
| SSE (フォールバック) | `https://mcp.zoom.us/mcp/docs/sse` |

専用のホワイトボード MCP スキル:
- [whiteboard/SKILL.md](whiteboard/SKILL.ja.md)

## サーチとリトリバルモデル

`search_meetings` 単なるメタデータフィルタではなくAI Companion検索を使用します。
応答スキーマとスコープの動作を宣言するために、ライブ MCP サーバーを使用します。

ほとんどの2つの結果の家族:

- **要約指向の結果** : AI 概要、会議連動文書、記録、関連資産
- **記録指向の結果** : クラウド録画参照とトランスクリプト対応リソース

利用条件 [examples/transcript-retrieval.md](examples/transcript-retrieval.md) 主任の検索
ワークフロー。

## ツールカタログ

| ツール | 主変数 | 必須範囲 |
|------|---------------|----------------|
| `get_meeting_assets` | `meetingId`* | `meeting:read:assets` |
| `search_meetings` | `q`, `from`, `to`, `page_size`, `next_page_token` | `meeting:read:search` |
| `get_recording_resource` | `meetingId`*, `types`, `clip_num`, `play_time`, `raw_passcode`, `encode_passcode` | `cloud_recording:read:content` |
| `recordings_list` | `userId`*, `from`, `to`, `meeting_id`, `trash`, `trash_type`, `page_size`, `next_page_token` | `cloud_recording:read:list_user_recordings` |

\* 必須パラメータ

フルパラメータと出力ガイダンス: [references/tools.md](references/tools.md)

## 主要ワークフロー

**ミーティングコンテンツを検索し、アセットを取得:**
``````text
search_meetings
  q:「Q4計画ディスカッション」
  から: "2026-03-01"
  宛先: "2026-03-06"
→ 返されたミーティングを選択
→ get_meeting_assets 会議: " MEETING_ID_OR_UUID"
``````

**録画をリストし、録音リソースを取得:**
``````text
recordings_list
  userId: "me" の使い方
  から: "2026-03-01"
  宛先: "2026-03-06"
→ 録画対象を選択します
→ get_recording_resource 会議: " MEETING_UUID_OR_RECORDING_ID"
``````

**Zoomドキュメントを作成または取得します。**
- 専用の使用 `zoom-docs-mcp` サーバはメインではなく `zoom-mcp` サーバ
- ZoomドキュメントMCPページに関する公式の文書化ツールは次のとおりです。
  - `create_file_with_content`
  - `get_file_content`

## エラー参照

| コード | 意味する | 修正方法 |
|------|---------|-----|
| `401 Unauthorized` | エンドポイントでベアトークンを欠損または拒否 | `ZOOM_MCP_ACCESS_TOKEN` を設定し、Claude を再起動するか、プラグインを再有効にします。 |
| `-32001 Invalid access token` | トークンの有効期限が切れ、誤字、または欠落した必要なスコープ | OAuthトークンをリフレッシュし、MCP固有のスコープを確認します。 |
| `-32602 Can not found tool` | リクエストされたツール名は、アクティブなMCPサーバーによって公開されていません | `tools/list` を再実行し、そのエンドポイントの現在のツール名を使用します。 |
| `404` | リソース非組み込みの応答を下流可能 | ターゲットを`search_meetings`または`recordings_list`で再発見する |

完全な間違いの参照: [references/error-codes.md](references/error-codes.md)

## ドキュメント

### コンセプト
- [concepts/mcp-architecture.md](concepts/mcp-architecture.md) — MCP プロトコル、ホストエンドポイント、発見、および機能モデル
- [concepts/oauth-setup.md](concepts/oauth-setup.md) — OAuth アプリ作成、MCP 固有のスコープ、AI Companion 前提条件、トークンライフサイクル

### 使用例
- [examples/transcript-retrieval.md](examples/transcript-retrieval.md) — 検索/アセットと記録リソースのワークフロー
- [examples/create-zoom-doc.md](examples/create-zoom-doc.md) — 検証済みのZoomドキュメントの作成フロー
- [examples/search-and-act.md](examples/search-and-act.md) — 必要に応じてCRUDの作業をRESTに検索、検査資産、および手渡する
- [examples/meeting-lifecycle.md](examples/meeting-lifecycle.md) — CRUD が REST に所属する理由、MCP-to-REST ハンドオフパターン

### 参考資料
- [references/tools.md](references/tools.md) — 現在のZoomMCPツール参照
- [references/error-codes.md](references/error-codes.md) — MCP と API のエラーを修正してZoom
- [whiteboard/SKILL.md](whiteboard/SKILL.ja.md) — 専用ホワイトボード MCP スキル

### 問題への対処
- [troubleshooting/common-errors.md](troubleshooting/common-errors.md) — スコープ障害、エンドポイントのミックスアップ、検索/記録の問題

### オペレーション
- [RUNBOOK.md](RUNBOOK.md) — プレッションとデバッギングチェックリストの5分

## 関連スキル

- [zoom-rest-api](../rest-api/SKILL.ja.md) — 会議CRUDを含む REST API アクセスの決定
- [zoom-oauth](../oauth/SKILL.ja.md) — OAuth 実装パターン
- [zoom-webhooks](../webhooks/SKILL.ja.md) — イベント主導の録画と会議ワークフロー
- [zoom-rtms](../rtms/SKILL.ja.md) — ライブメディアとトランスクリプトがアクティブなミーティング中にストリームを流します

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-mcp
description: Guidance for the bundled Zoom MCP connectors. Use after routing to an MCP workflow when planning or troubleshooting tool-based access to meetings, recordings, meeting assets, or transcripts. Route Zoom Docs requests to the dedicated Docs MCP server and Whiteboard-specific requests to `zoom-mcp/whiteboard`.
user-invocable: false
triggers:
  - "zoom mcp"
  - "zoom mcp server"
  - "zoom mcp tools"
  - "zoom tools/list"
  - "zoom tools/call"
  - "ai companion transcript"
  - "agentic retrieval"
  - "zoom semantic meeting search"
  - "zoom search meetings by content"
  - "zoom meeting assets mcp"
  - "zoom recording resource mcp"
  - "zoom docs via mcp"
  - "zoom transcript via mcp"
  - "meeting transcript via mcp"
---

# Zoom MCP

Guidance for the bundled Zoom MCP connector in this Claude plugin. Prefer `design-mcp-workflow` or [setup-zoom-mcp](../setup-zoom-mcp/SKILL.md) first, then route here for tool-surface details, auth expectations, and MCP-specific constraints.

# Zoom MCP Server

This plugin bundles Zoom's hosted MCP server at `mcp-us.zoom.us` for AI-agent access to:

- semantic meeting search
- meeting-linked asset retrieval
- recording resource retrieval

Zoom Docs are exposed through a separate bundled server:

- `zoom-docs-mcp` at `mcp.zoom.us`
- purpose-built for Zoom Docs creation and retrieval

Current tool names from the main Zoom MCP server:

- `get_meeting_assets`
- `search_meetings`
- `get_recording_resource`
- `recordings_list`

Some MCP clients namespace server tools in the UI, for example `zoom-mcp:recordings_list`.
Treat the raw tool names above as authoritative.

Zoom Docs-specific MCP work should use the dedicated `zoom-docs-mcp` server.

Whiteboard-specific MCP work is covered by the dedicated skill
[whiteboard/SKILL.md](whiteboard/SKILL.md).

## Quick Start

**1. Export the token expected by the bundled connector:**

```bash
export ZOOM_MCP_ACCESS_TOKEN="your_zoom_user_oauth_access_token"
```

**2. Enable or restart the plugin so Claude restarts the bundled MCP server definition.**

**3. Verify discovery:**
- Confirm the client can see `recordings_list`, `search_meetings`, `get_meeting_assets`,
  and `get_recording_resource`.
- If the client exposes raw protocol inspection, `tools/list` is the authoritative discovery source.
- The current catalog is documented in [references/tools.md](references/tools.md).

**4. Run the first useful call:**
```text
recordings_list
  userId: "me"
  from: "2026-03-01"
  to: "2026-03-06"
  page_size: 10
```

## Critical Notes

**1. User OAuth is the documented execution path**

Use a **General app** with **user-level OAuth** as the execution path for Zoom MCP
tool use in this plugin. Do not rely on Server-to-Server OAuth as a supported MCP auth model here.

**2. Zoom MCP uses MCP-specific granular scopes**

The Zoom MCP scope set is not the same as the older broad REST scopes.
The key scopes for the main Zoom MCP server are:
- `ai_companion:read:search` — Search across Zoom Meeting, Zoom Chat, and Zoom Doc, returning the most relevant results based on the query
- `meeting:read:search` — Search and view meetings
- `meeting:read:assets` — View a meeting's assets
- `cloud_recording:read:list_user_recordings` — Lists all cloud recordings for a user.
- `cloud_recording:read:content` — read recording content scope
- `docs:write:import` — Create a new file by import
- `docs:read:export` — Read file content in Markdown format

For Zoom Docs MCP specifically, the official docs page shows these granular scopes for the documented tools:
- `docs:write:import` — Create a new file by import
- `docs:read:export` — Read file content in Markdown format

**3. AI Companion features are feature prerequisites, not scope substitutes**

Semantic meeting search, meeting assets, and recording-content retrieval depend on account
features such as **Smart Recording** and **Meeting Summary** for useful results. These feature
settings do not replace the required OAuth scopes.

**4. Whiteboard is a separate MCP surface**

The Zoom MCP endpoint and the Whiteboard MCP endpoint are separate. Route Whiteboard-specific
requests to [whiteboard/SKILL.md](whiteboard/SKILL.md).

**5. Use REST for deterministic meeting CRUD**

The current Zoom MCP tool surface does not expose deterministic
meeting create, update, or delete tools. If the user needs explicit meeting CRUD operations,
route to [../rest-api/SKILL.md](../rest-api/SKILL.md).

## Server Endpoints

| Transport | URL |
|-----------|-----|
| Streamable HTTP (recommended) | `https://mcp-us.zoom.us/mcp/zoom/streamable` |
| SSE (fallback) | `https://mcp-us.zoom.us/mcp/zoom/sse` |

Dedicated Docs MCP server:

| Transport | URL |
|-----------|-----|
| Streamable HTTP (recommended) | `https://mcp.zoom.us/mcp/docs/streamable` |
| SSE (fallback) | `https://mcp.zoom.us/mcp/docs/sse` |

Dedicated Whiteboard MCP skill:
- [whiteboard/SKILL.md](whiteboard/SKILL.md)

## Search and Retrieval Model

`search_meetings` uses AI Companion retrieval rather than a plain metadata filter. In this
use the live MCP server as authoritative for response schema and scope behavior.

Two result families matter most:

- **Recap-oriented results**: AI summary, meeting-linked documents, recordings, and related assets
- **Recording-oriented results**: cloud recording references and transcript-capable resources

Use [examples/transcript-retrieval.md](examples/transcript-retrieval.md) for the main retrieval
workflow.

## Tool Catalog

| Tool | Key Parameters | Required Scope |
|------|---------------|----------------|
| `get_meeting_assets` | `meetingId`* | `meeting:read:assets` |
| `search_meetings` | `q`, `from`, `to`, `page_size`, `next_page_token` | `meeting:read:search` |
| `get_recording_resource` | `meetingId`*, `types`, `clip_num`, `play_time`, `raw_passcode`, `encode_passcode` | `cloud_recording:read:content` |
| `recordings_list` | `userId`*, `from`, `to`, `meeting_id`, `trash`, `trash_type`, `page_size`, `next_page_token` | `cloud_recording:read:list_user_recordings` |

\* Required parameter

Full parameter and output guidance: [references/tools.md](references/tools.md)

## Key Workflows

**Search meeting content, then retrieve assets:**
```text
search_meetings
  q: "Q4 planning discussion"
  from: "2026-03-01"
  to: "2026-03-06"
→ choose a returned meeting
→ get_meeting_assets  meetingId: "MEETING_ID_OR_UUID"
```

**List recordings, then retrieve recording resources:**
```text
recordings_list
  userId: "me"
  from: "2026-03-01"
  to: "2026-03-06"
→ choose a recording target
→ get_recording_resource  meetingId: "MEETING_UUID_OR_RECORDING_ID"
```

**Create or fetch a Zoom Doc:**
- use the dedicated `zoom-docs-mcp` server rather than the main `zoom-mcp` server
- official documented tools on the Zoom Docs MCP page are:
  - `create_file_with_content`
  - `get_file_content`

## Error Reference

| Code | Meaning | Fix |
|------|---------|-----|
| `401 Unauthorized` | Missing or rejected bearer token at the endpoint | Set `ZOOM_MCP_ACCESS_TOKEN`, then restart Claude or re-enable the plugin |
| `-32001 Invalid access token` | Token expired, malformed, or missing required scopes | Refresh OAuth token and verify the MCP-specific scopes |
| `-32602 Can not found tool` | Requested tool name is not exposed by the active MCP server | Re-run `tools/list` and use the current tool names for that endpoint |
| `404` | Possible downstream resource-not-found response | Re-discover the target with `search_meetings` or `recordings_list` |

Full error reference: [references/error-codes.md](references/error-codes.md)

## Documentation

### Concepts
- [concepts/mcp-architecture.md](concepts/mcp-architecture.md) — MCP protocol, hosted endpoints, discovery, and capability model
- [concepts/oauth-setup.md](concepts/oauth-setup.md) — OAuth app creation, MCP-specific scopes, AI Companion prerequisites, token lifecycle

### Examples
- [examples/transcript-retrieval.md](examples/transcript-retrieval.md) — Search/assets and recording-resource workflows
- [examples/create-zoom-doc.md](examples/create-zoom-doc.md) — Verified Zoom Docs creation flow
- [examples/search-and-act.md](examples/search-and-act.md) — Search, inspect assets, and hand off CRUD work to REST when needed
- [examples/meeting-lifecycle.md](examples/meeting-lifecycle.md) — Why meeting CRUD belongs in REST, plus the MCP-to-REST handoff pattern

### References
- [references/tools.md](references/tools.md) — Current Zoom MCP tool reference
- [references/error-codes.md](references/error-codes.md) — MCP and Zoom API errors with fixes
- [whiteboard/SKILL.md](whiteboard/SKILL.md) — Dedicated Whiteboard MCP skill

### Troubleshooting
- [troubleshooting/common-errors.md](troubleshooting/common-errors.md) — Scope failures, endpoint mixups, search/recording issues

### Operations
- [RUNBOOK.md](RUNBOOK.md) — 5-minute preflight and debugging checklist

## Related Skills

- [zoom-rest-api](../rest-api/SKILL.md) — Deterministic REST API access, including meeting CRUD
- [zoom-oauth](../oauth/SKILL.md) — OAuth implementation patterns
- [zoom-webhooks](../webhooks/SKILL.md) — Event-driven recording and meeting workflows
- [zoom-rtms](../rtms/SKILL.md) — Live media and transcript streams during active meetings
````

</details>
