# ZoomMcp RUNBOOK — 5分 優先ライト

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-mcp/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-mcp/RUNBOOK.md`

# ZoomMcp RUNBOOK — 5分 優先ライト

ZoomMCPサーバーを使用する前に速い診断チェックリスト。

## プレライトチェックリスト

**1. バンドルされたコネクターのために輸出されるトークンか。**
``````text
echo "${ZOOM_MCP_ACCESS_TOKEN:+set}"
echo "${ZOOM_DOCS_MCP_ACCESS_TOKEN:+set}"
``````
空にすると、関連するトークンを[concepts/oauth-setup.md](concepts/oauth-setup.md)でエクスポートします。

**2. 工具の発見は働きますか。**
- クライアントが確認できる `recordings_list` , `search_meetings` , `get_meeting_assets` ,
  と `get_recording_resource` .
- 専用のZoom Docsサーバーでは、クライアントが`create_file_with_content`を参照できることを確認します。
  と `get_file_content` .
- クライアントが生のプロトコル検査を露出している場合は、`tools/list` が成功します。
- 可視ツールを[references/tools.md](references/tools.md)と比較します。

**3. トークンの OAuth スコープを修正する?**

このガイドの最小ZoomMCPスコープ:
- `ai_companion:read:search` — Zoom会議、Zoomチャット、Zoomドキュメントの検索
- `meeting:read:search` — ミーティングを検索し、ビュー
- `meeting:read:assets` — 会議の資産を見る
- `cloud_recording:read:list_user_recordings` — ユーザーのすべてのクラウド録画をリストします。
- `cloud_recording:read:content` — 録画コンテンツのスコープを読み込む

最小Zoomドキュメント MCP スコープ:
- `docs:write:import` — インポートで新しいファイルを作成する
- `docs:read:export` — Markdown形式のファイルコンテンツを読み込む

Whiteboard は別のスコープセットを使用します。[whiteboard/SKILL.md](whiteboard/SKILL.ja.md) を参照してください。

**4. AI Companionの機能が有効になっていますか?**

Zoomウェブポータル → **管理者 → アカウント管理 → アカウント設定 → AI Companion** に移動します。
確認 **スマート録画** と **会議概要** は、 意味検索を期待している場合は有効です。
アセットのミーティング、または、役に立つように、トランスクリプトが豊富な録画コンテンツ。

## クイックフィックス

| シンプトム | 原因は、 | 修正方法 |
|---------|-------------|-----|
| `-32001 Access token is required` | トークンエンブ var 欠落または空 | エクスポート `ZOOM_MCP_ACCESS_TOKEN` , その後、Claudeコードを再起動します |
| `-32001 Invalid access token, does not contain scopes:[meeting:read:search]` | 人的調査スコープの欠損 | Add `meeting:read:search` 新規ユーザートークンをミントト |
| `-32001 Invalid access token, does not contain scopes:[meeting:read:assets,...]` | 会議の要点を見逃す | Add `meeting:read:assets` 新規ユーザートークンをミントト |
| `-32001 Invalid access token, does not contain scopes:[cloud_recording:read:list_user_recordings,...]` | 録音リストのスコープを欠損 | 追加された `cloud_recording:read:list_user_recordings` |
| `-32001 Invalid access token, does not contain scopes:[cloud_recording:read:content]` | 録音コンテンツのスコープを欠く | 追加された `cloud_recording:read:content` |
| `-32602 Can not found tool: ... in this MCP Server` | 間違ったエンドポイントの表面か間違った用具の名前 | `tools/list` を再実行し、アクティブな MCP サーバーの現在のツール名を使用します。 |
| `-32603 Call handle error` | 必須パラメータやサーバ側の呼び出し処理の失敗を欠く | ライブスキーマとリトライに対する必要な引数を再チェック |
| `Upstream API returned error status code: 400 ... invalid param` | アンダーリーティングのZoom APIに渡される無効なパラメータ値 | 特定の引数値を修正するなど `parent_id` 専用のDocsサーバーでDocs作成 |
| 有用なミーティングコンテンツが返らない検索 | AI Companion は、インデックスされていないデータや不足しているデータを機能します。 | スマート録画+会議サマリーを有効にし、検索ウィンドウを広げたり、`recordings_list`に戻ることができます。 |

## Auth 現実 チェック

このプラグインで、Zoom MCP コンテンツツールのドキュメント実行パスとしてユーザー OAuth を使用します。
サーバからサーバーへ OAuth をサポートしている MCP のauth モデルとして使用しないでください。

## ヘルプを取得する場所

- 開発者フォーラム: https://devforum.zoom.us/
- Zoomサポート: https://support.zoom.com/
- MCPプロトコル docs: https://modelcontextprotocol.io/

---

<details>
<summary>原文を開く</summary>

````text
# zoom-mcp RUNBOOK — 5-Minute Preflight

Quick diagnostic checklist before using the Zoom MCP server.

## Preflight Checklist

**1. Token exported for the bundled connector?**
```bash
echo "${ZOOM_MCP_ACCESS_TOKEN:+set}"
echo "${ZOOM_DOCS_MCP_ACCESS_TOKEN:+set}"
```
If empty, export the relevant token using [concepts/oauth-setup.md](concepts/oauth-setup.md).

**2. Tool discovery working?**
- Confirm the client can see `recordings_list`, `search_meetings`, `get_meeting_assets`,
  and `get_recording_resource`.
- For the dedicated Zoom Docs server, confirm the client can see `create_file_with_content`
  and `get_file_content`.
- If your client exposes raw protocol inspection, verify `tools/list` succeeds.
- Compare the visible tools with [references/tools.md](references/tools.md).

**3. Correct OAuth scopes on the token?**

Minimum Zoom MCP scopes for this guide:
- `ai_companion:read:search` — Search across Zoom Meeting, Zoom Chat, and Zoom Doc
- `meeting:read:search` — Search and view meetings
- `meeting:read:assets` — View a meeting's assets
- `cloud_recording:read:list_user_recordings` — Lists all cloud recordings for a user.
- `cloud_recording:read:content` — read recording content scope

Minimum Zoom Docs MCP scopes:
- `docs:write:import` — Create new file by import
- `docs:read:export` — Read file content in Markdown format

Whiteboard uses a separate scope set. See [whiteboard/SKILL.md](whiteboard/SKILL.md).

**4. AI Companion features enabled?**

Go to Zoom web portal → **Admin → Account Management → Account Settings → AI Companion**.
Confirm **Smart Recording** and **Meeting Summary** are enabled if you expect semantic search,
meeting assets, or transcript-rich recording content to be useful.

## Quick Fixes

| Symptom | Likely cause | Fix |
|---------|-------------|-----|
| `-32001 Access token is required` | Token env var missing or empty | Export `ZOOM_MCP_ACCESS_TOKEN`, then restart Claude Code |
| `-32001 Invalid access token, does not contain scopes:[meeting:read:search]` | Missing semantic-search scope | Add `meeting:read:search` and mint a new user token |
| `-32001 Invalid access token, does not contain scopes:[meeting:read:assets,...]` | Missing meeting-assets scope | Add `meeting:read:assets` and mint a new user token |
| `-32001 Invalid access token, does not contain scopes:[cloud_recording:read:list_user_recordings,...]` | Missing recordings-list scope | Add `cloud_recording:read:list_user_recordings` |
| `-32001 Invalid access token, does not contain scopes:[cloud_recording:read:content]` | Missing recording-content scope | Add `cloud_recording:read:content` |
| `-32602 Can not found tool: ... in this MCP Server` | Wrong endpoint surface or wrong tool name | Re-run `tools/list` and use the current tool names for the active MCP server |
| `-32603 Call handle error` | Missing required parameters or server-side call handling failure | Re-check required arguments against the live schema and retry |
| `Upstream API returned error status code: 400 ... invalid param` | Invalid parameter value passed through to the underlying Zoom API | Fix the specific argument value, such as `parent_id` for Docs creation on the dedicated Docs server |
| Search returns no useful meeting content | AI Companion features missing or data not indexed | Enable Smart Recording + Meeting Summary, widen the search window, or fall back to `recordings_list` |

## Auth Reality Check

Use user OAuth as the documented execution path for Zoom MCP content tools in this plugin.
Do not rely on Server-to-Server OAuth as a supported MCP auth model here.

## Where to Get Help

- Developer forum: https://devforum.zoom.us/
- Zoom support: https://support.zoom.com/
- MCP protocol docs: https://modelcontextprotocol.io/
````

</details>
