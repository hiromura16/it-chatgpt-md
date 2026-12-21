# ツールのリファレンス — MCP Server をZoom

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-mcp/references/tools.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-mcp/references/tools.md`

# ツールのリファレンス — MCP Server をZoom

バンドルされたZoom MCPサーバーで利用可能なツール。 生のサーバーツール名をauthoritativeとして扱います。
一部のMCPクライアントは、UIに名前を付けるようにします。例えば `zoom-mcp:recordings_list` または
`zoom-docs-mcp:create_file_with_content`.

この参照は、現在の文書化および観察されたツール表面に基づいています。
- `https://mcp-us.zoom.us/mcp/zoom/streamable`
- `https://mcp.zoom.us/mcp/docs/streamable`

ライブMCPプロトコルを扱います `tools/list` 現行の認証ソースとして応答
ツールリストとスキーマ。

## メインZoomMCPサーバーツール

メインのZoom MCPサーバーは、これらのツールを説明します。

- `get_meeting_assets`
- `search_meetings`
- `get_recording_resource`
- `recordings_list`

サーバは **なし** のような古い推論ツール名を明示しました。 `list_meetings`
`get_meeting` , `create_meeting` , `get_user_profile` , `list_available_tools` , または
`get_tool_details` そのプローブで。

## ZoomMCPで広告するスコープファミリーをサポート

これらのスコープファミリーを広告したメインのZoom MCPサーバー用の保護されたリソースメタデータ:
- `ai_companion:read:search`
- `meeting:read:assets`
- `meeting:read:search`
- `cloud_recording:read:content`
- `cloud_recording:read:list_user_recordings`
- `docs:write:import`
- `docs:read:export`

## Zoomドキュメント MCP サーバー ツール

専用のZoom Docs MCPサーバーは、これらの文書化されたツールを公開します。

- `create_file_with_content`
- `get_file_content`

### `create_file_with_content`

Markdown コンテンツからZoomドキュメントを作成。

**検証対象範囲:** `docs:write:import`

| パラメータ | 種類 | 必須 | 説明 |
|-----------|------|----------|-------------|
| `content` | 文字列 | **はい** | マークダウンのフォーマットされたコンテンツ |
| `file_name` | 文字列 | いいえ | 新規文書の名前 |
| `parent_id` | 文字列 | いいえ | 親ファイル/フォルダID; 私のドキュメントの下に配置する省略 |

成功するコールのリターン:
- `file_id`
- `file_link`

### `get_file_content`

Markdown 形式のZoomドキュメントの取得

**検証対象範囲:** `docs:read:export`

| パラメータ | 種類 | 必須 | 説明 |
|-----------|------|----------|-------------|
| `fileId` | 文字列 | **はい** | ドキュメントファイルの一意の識別子 |

## 会議の発見と資産

### `search_meetings`

面会発見のための読み取り専用検索ツール。

**検証対象範囲:** `meeting:read:search`

| パラメータ | 種類 | 必須 | 説明 |
|-----------|------|----------|-------------|
| `q` | 文字列 | いいえ | クエリキーワードを検索 |
| `from` | 文字列 | いいえ | UTC の開始日 |
| `to` | 文字列 | いいえ | UTC 終了日時 |
| `page_size` | 整数 | いいえ | 1ページあたりの結果; デフォルト `50` , 最大 `300` |
| `next_page_token` | 文字列 | いいえ | トークンの移行;15分で期限切れ |

### `get_meeting_assets`

読み取り専用ミーティングアセットハブ。会議要約、録音、ホワイトボード、Zoomドキュメントの取得、
特定の会議のための関連アーティファクト。

**検証対象範囲:** `meeting:read:assets`

| パラメータ | 種類 | 必須 | 説明 |
|-----------|------|----------|-------------|
| `meetingId` | 文字列 | **はい** | 数値会議番号またはUUID; スキーマは、利用可能なときにUUIDを好む |

**重要なライブ・シューマのノート:**
- UUID スタイルの値には、`/` または `//` を含むときに二重エンコーディングが必要な場合があります。
- ツールの説明は、検索結果からミーティングを選択するときに明示的なユーザー選択を好む。

## レコーディング

### `recordings_list`

ユーザーのクラウド録画をリストします。

**検証対象範囲:** `cloud_recording:read:list_user_recordings`

| パラメータ | 種類 | 必須 | 説明 |
|-----------|------|----------|-------------|
| `userId` | 文字列 | **はい** | ユーザーID;ユーザー OAuth は一般的に受け付けています。 `me` |
| `from` | 文字列 | いいえ | 開始日 |
| `to` | 文字列 | いいえ | 終了日 |
| `meeting_id` | 整数 | いいえ | 会議番号によるフィルタ |
| `trash` | ブーリアン | いいえ | ゴミ箱の録音を含む |
| `trash_type` | 文字列 | いいえ | ゴミ箱フィルターカテゴリ |
| `mc` | 文字列 | いいえ | ライブスキーマから追加の録音フィルタフラグ |
| `page_size` | 整数 | いいえ | 1ページあたりの結果; デフォルト `30` , 最大 `300` |
| `next_page_token` | 文字列 | いいえ | トークンの移行 |

### `get_recording_resource`

トランスクリプトのような特定の会議のための録音指向のアセットを取得する,
要約型、再生指向のリソース。

**検証対象範囲:** `cloud_recording:read:content`

| パラメータ | 種類 | 必須 | 説明 |
|-----------|------|----------|-------------|
| `meetingId` | 文字列 | **はい** | UUID または録音可能 ID をミーティングする |
| `types` | 文字列 | いいえ | 資源型セレクター |
| `clip_num` | 整数 | いいえ | クリップ番号/セグメントセレクター |
| `play_time` | 整数 | いいえ | 再生位置 |
| `raw_passcode` | 文字列 | いいえ | プレーンテキストの録音のパスコード |
| `encode_passcode` | 文字列 | いいえ | 記録のパスコードをエンコードして下さい |

**ライブスキーマから出力形状は、以下のようなリソースファミリーを含みます。**
- トランスクリプトのタイムライン
- クーポン
- 次のステップ
- URL を再生する

## ディスカバリー・ノート

- 専用のZoomユーティリティツールではなく、MCPプロトコル`tools/list`を介してディスカバリーが起こります。
- 再実行 `tools/list` 現在のツールリストが変更されたかどうかを確認する必要がある場合は、いつでも。
- 使用する古い例に頼らないでください `query` , `startDate` , `endDate` , または `pageSize` ; 現在のライブスキーマが使用する `q` , `from` , `to` と `page_size` .
- Docs の作成をメインの`zoom-mcp`サーバーでルートする古い例に依存しないでください。Zoom Docs は、このプラグインに専用の `zoom-docs-mcp` サーバーを持っています。

---

<details>
<summary>原文を開く</summary>

````text
# Tool Reference — Zoom MCP Servers

Tools available on the bundled Zoom MCP servers. Treat the raw server tool names as authoritative.
Some MCP clients namespace them in the UI, for example `zoom-mcp:recordings_list` or
`zoom-docs-mcp:create_file_with_content`.

This reference is based on the current documented and observed tool surfaces of:
- `https://mcp-us.zoom.us/mcp/zoom/streamable`
- `https://mcp.zoom.us/mcp/docs/streamable`

Treat the live MCP protocol `tools/list` response as the authoritative source for the current
tool list and schemas.

## Main Zoom MCP Server Tools

The main Zoom MCP server exposes these tools:

- `get_meeting_assets`
- `search_meetings`
- `get_recording_resource`
- `recordings_list`

The server did **not** expose older inferred tool names such as `list_meetings`,
`get_meeting`, `create_meeting`, `get_user_profile`, `list_available_tools`, or
`get_tool_details` in that probe.

## Supported Scope Families Advertised by Zoom MCP

Protected-resource metadata for the main Zoom MCP server advertised these scope families:
- `ai_companion:read:search`
- `meeting:read:assets`
- `meeting:read:search`
- `cloud_recording:read:content`
- `cloud_recording:read:list_user_recordings`
- `docs:write:import`
- `docs:read:export`

## Zoom Docs MCP Server Tools

The dedicated Zoom Docs MCP server exposes these documented tools:

- `create_file_with_content`
- `get_file_content`

### `create_file_with_content`

Create a Zoom Docs document from Markdown content.

**Verified scope:** `docs:write:import`

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `content` | string | **Yes** | Markdown formatted content |
| `file_name` | string | No | Name of the new document |
| `parent_id` | string | No | Parent file/folder ID; omit to place under My Docs |

Successful calls return:
- `file_id`
- `file_link`

### `get_file_content`

Retrieve a Zoom Docs document in Markdown format.

**Verified scope:** `docs:read:export`

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `fileId` | string | **Yes** | The unique identifier of the document file |

## Meeting Discovery and Assets

### `search_meetings`

Read-only search tool for semantic meeting discovery.

**Verified scope:** `meeting:read:search`

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `q` | string | No | Search query keyword |
| `from` | string | No | UTC start datetime |
| `to` | string | No | UTC end datetime |
| `page_size` | integer | No | Results per page; default `50`, max `300` |
| `next_page_token` | string | No | Pagination token; expires in 15 minutes |

### `get_meeting_assets`

Read-only meeting asset hub. Retrieves meeting summary, recording, whiteboards, Zoom Docs,
and related artifacts for a specific meeting.

**Verified scope:** `meeting:read:assets`

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `meetingId` | string | **Yes** | Numeric meeting number or UUID; the schema prefers UUID when available |

**Important live-schema note:**
- UUID-style values may require double encoding when they contain `/` or `//`.
- The tool description strongly prefers explicit user selection when choosing a meeting from search results.

## Recordings

### `recordings_list`

List cloud recordings for a user.

**Verified scope:** `cloud_recording:read:list_user_recordings`

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `userId` | string | **Yes** | User ID; user OAuth commonly accepts `me` |
| `from` | string | No | Start date |
| `to` | string | No | End date |
| `meeting_id` | integer | No | Filter by meeting number |
| `trash` | boolean | No | Include trashed recordings |
| `trash_type` | string | No | Trash filter category |
| `mc` | string | No | Additional recording filter flag from the live schema |
| `page_size` | integer | No | Results per page; default `30`, max `300` |
| `next_page_token` | string | No | Pagination token |

### `get_recording_resource`

Retrieve recording-oriented assets for a specific meeting, including transcript-like,
summary-like, and playback-oriented resources.

**Verified scope:** `cloud_recording:read:content`

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `meetingId` | string | **Yes** | Meeting UUID or recording-capable identifier |
| `types` | string | No | Resource type selector |
| `clip_num` | integer | No | Clip number / segment selector |
| `play_time` | integer | No | Playback position |
| `raw_passcode` | string | No | Plaintext recording passcode |
| `encode_passcode` | string | No | Encoded recording passcode |

**Output shape from live schema includes resource families such as:**
- transcript timelines
- summaries
- next steps
- play URLs

## Discovery Notes

- Discovery happens through MCP protocol `tools/list`, not through a dedicated Zoom utility tool.
- Re-run `tools/list` whenever you need to confirm whether the current tool list has changed.
- Do not rely on older examples that use `query`, `startDate`, `endDate`, or `pageSize`; the current live schema uses `q`, `from`, `to`, and `page_size`.
- Do not rely on older examples that route Docs creation through the main `zoom-mcp` server; Zoom Docs now have a dedicated `zoom-docs-mcp` server in this plugin.
````

</details>
