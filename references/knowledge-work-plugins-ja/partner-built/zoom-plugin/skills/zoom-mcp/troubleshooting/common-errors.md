# 一般的なエラー — MCP サーバーをZoom

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-mcp/troubleshooting/common-errors.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-mcp/troubleshooting/common-errors.md`

# 一般的なエラー — MCP サーバーをZoom

ZoomMCPサーバーを使用する際の最も頻繁な問題の診断ガイド。

## 認証の問題

### `Access token is required` (`-32001`)　（アクセストークンが必要です）

**原因:** バンドルされたコネクターはトークンが利用できないので、Authorizationのヘッダーはありません
ZoomMCPエンドポイントに送信。

**修正:** `ZOOM_MCP_ACCESS_TOKEN` を設定し、Claude コードを再起動するか、プラグインを再有効にします。

``````text
export ZOOM_MCP_ACCESS_TOKEN="YOUR_ACCESS_TOKEN"
``````

### `Invalid access token` (`-32001`)

**原因:** アクセストークンが期限切れとなった、再発された、または必要な正確なMCPスコープが含まれていない
呼び出されるツールについて。

**修正:** トークンをリフレッシュし、更新 `ZOOM_MCP_ACCESS_TOKEN` 、Claudeコードを再起動し、MCP 固有の粒状スコープを確認します。

## スコープの問題

### `search_meetings` スコープに失敗

**サーバー必須のスコープ:** `meeting:read:search`

### `get_meeting_assets` スコープに失敗

**サーバー必須のスコープ:** `meeting:read:assets`

### `recordings_list` スコープに失敗

**サーバー必須のスコープ:** `cloud_recording:read:list_user_recordings`

### `get_recording_resource` スコープに失敗

**サーバー必須のスコープ:** `cloud_recording:read:content`

### `create_file_with_content` スコープに失敗

**必須の規模:** `docs:write:import`

### `get_file_content` スコープに失敗

**必須の規模:** `docs:read:export`

## 調査および検索問題

### 調査結果は有用な結果を返す

一般的な原因:
- ミーティングではAI Companionの機能が有効になっていなかった
- クエリが狭すぎる
- 日付ウィンドウが狭くなりすぎます
- 会議は、簡単に見つけることができます `recordings_list`

**修正:**
- スマート録画と会議のまとめを有効にします
- ワイド `from` と `to`
- より短い検索条件を試す
- 戻り値 `recordings_list`

### ミーティングアセットの検索は、有効なトークンでも失敗します

ほとんどの場合、これはこれらの1つを意味します。
- 行方不明 `meeting:read:assets`
- 正しいUIDまたは数値IDの代わりに`meetingId`を推測しました
- ユーザーは、そのミーティングのアセットにアクセスできない

### 記録指向の検索失敗

`get_recording_resource` が対象外の場合:
- 利用条件 `recordings_list` 初めて
- ライブリストフローで返された識別子を使用する
- スケジュールされたミーティング番号を想定して、記録フローで使われる同一の識別子は避けてください。

### 直接リソースのダウンロードリターン `401`

リソース URL が返されたまま、ベアラートークンが必要です。

**修正:** 直接URLを取得すると、`Authorization: Bearer YOUR_TOKEN`を含める。

## 関係の問題

### `Can not found tool: ... in this MCP Server` (`-32602`)

**原因:** 要求されたツールは、アクティブなMCPサーバーに存在しません。またはリクエストが
間違ったMCP表面に送られます。

**修正:**
- ZoomMCP: `https://mcp-us.zoom.us/mcp/zoom/streamable`
- Zoomドキュメント MCP: `https://mcp.zoom.us/mcp/docs/streamable`
- ホワイトボード MCP: `https://mcp-us.zoom.us/mcp/whiteboard/streamable`
- 再実行 `tools/list`
- サーバが露出した現在のツール名を使用する
- リクエストがZoom Docs-specificの場合、専用のDocs MCPサーバーを使用します。
- リクエストがWhiteboard固有の場合は、[../whiteboard/SKILL.md](../whiteboard/SKILL.ja.md) にルートをルートします。

### クライアントにMCPサーバーが表示されない

**修正:**
- プラグインが有効になっていることを確認します
- 確認 `ZOOM_MCP_ACCESS_TOKEN` が設定されている
- Claudeコードを再起動して、バンドルされたMCPサーバーが再起動します

## パラメーターとコール処理の問題

### `Call handle error` (`-32603`)

**原因:** プロトコルレイヤーでツールコールが受け入れられていましたが、サーバーはしばらく失敗しました
呼び出しを処理する。観察されたケースは、呼び出していた `recordings_list` なし
必須引数。

**修正:**
- ライブスキーマに対する必要なパラメータを1から再チェックする `tools/list`
- 不足している引数をretryして追加

### アップストリーム `400 invalid param`

**原因:** MCP ツールは、下流Zoom API に達したが、渡された引数の 1 つが
無効。1つの観察されたケースは`create_file_with_content`を呼び出して、
ぼうぎょ `parent_id`

**修正:**
- 悪い引数を削除したり、有効な値で置き換えたりします。
- ツールコールを再試行する

---

<details>
<summary>原文を開く</summary>

````text
# Common Errors — Zoom MCP Server

Diagnostic guide for the most frequent issues when using the Zoom MCP server.

## Authentication Issues

### `Access token is required` (`-32001`)

**Cause:** The bundled connector does not have a token available, so no Authorization header is
sent to the Zoom MCP endpoint.

**Fix:** Set `ZOOM_MCP_ACCESS_TOKEN` and restart Claude Code or re-enable the plugin.

```bash
export ZOOM_MCP_ACCESS_TOKEN="YOUR_ACCESS_TOKEN"
```

### `Invalid access token` (`-32001`)

**Cause:** The access token expired, was revoked, or does not contain the exact MCP scopes needed
for the tool you called.

**Fix:** Refresh the token, update `ZOOM_MCP_ACCESS_TOKEN`, restart Claude Code, and verify the MCP-specific granular scopes.

## Scope Issues

### `search_meetings` fails on scope

**Server-required scope:** `meeting:read:search`

### `get_meeting_assets` fails on scope

**Server-required scope:** `meeting:read:assets`

### `recordings_list` fails on scope

**Server-required scope:** `cloud_recording:read:list_user_recordings`

### `get_recording_resource` fails on scope

**Server-required scope:** `cloud_recording:read:content`

### `create_file_with_content` fails on scope

**Required scope:** `docs:write:import`

### `get_file_content` fails on scope

**Required scope:** `docs:read:export`

## Search and Retrieval Issues

### Semantic search returns no useful results

Common causes:
- AI Companion features were not enabled for those meetings
- the query is too narrow
- the date window is too narrow
- the meeting is easier to locate through `recordings_list`

**Fixes:**
- enable Smart Recording and Meeting Summary
- widen `from` and `to`
- try shorter search terms
- fall back to `recordings_list`

### Meeting assets retrieval fails even with a valid token

Most often this means one of these:
- missing `meeting:read:assets`
- guessed `meetingId` instead of the right UUID or numeric ID
- user does not have access to that meeting's assets

### Recording-oriented retrieval fails

If `get_recording_resource` cannot find the target:
- use `recordings_list` first
- use the identifier returned by the live listing flow
- avoid assuming a scheduled meeting number is the same identifier used by the recording flow

### Direct resource download returns `401`

Returned resource URLs still require the bearer token.

**Fix:** Include `Authorization: Bearer YOUR_TOKEN` when fetching the URL directly.

## Connection Issues

### `Can not found tool: ... in this MCP Server` (`-32602`)

**Cause:** The requested tool does not exist on the active MCP server, or the request was
sent to the wrong MCP surface.

**Fix:**
- Zoom MCP: `https://mcp-us.zoom.us/mcp/zoom/streamable`
- Zoom Docs MCP: `https://mcp.zoom.us/mcp/docs/streamable`
- Whiteboard MCP: `https://mcp-us.zoom.us/mcp/whiteboard/streamable`
- re-run `tools/list`
- use the current tool names exposed by that server
- if the request is Zoom Docs-specific, use the dedicated Docs MCP server
- if the request is Whiteboard-specific, route to [../whiteboard/SKILL.md](../whiteboard/SKILL.md)

### MCP server not appearing in the client

**Fix:**
- confirm the plugin is enabled
- confirm `ZOOM_MCP_ACCESS_TOKEN` is set
- restart Claude Code so the bundled MCP server restarts

## Parameter and Call-Handling Issues

### `Call handle error` (`-32603`)

**Cause:** The tool call was accepted at the protocol layer, but the server failed while
handling the call. One observed case was calling `recordings_list` without the
required arguments.

**Fix:**
- re-check required parameters against the live schema from `tools/list`
- retry with the missing arguments added

### Upstream `400 invalid param`

**Cause:** The MCP tool reached the downstream Zoom API, but one of the passed arguments was
invalid. One observed case was calling `create_file_with_content` with a
bogus `parent_id`.

**Fix:**
- remove the bad argument or replace it with a valid value
- retry the tool call
````

</details>
