# エラーコード — MCP サーバーをZoom

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-mcp/references/error-codes.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-mcp/references/error-codes.md`

# エラーコード — MCP サーバーをZoom

エラーは、MCP プロトコルレイヤーまたは下層の Zoom API スタイルの動作から表面にすることができます。
ツールコールの後ろに。

## MCPプロトコルエラー

| コード | 新着情報 | 原因 | 修正方法 |
|------|---------|-------|-----|
| `-32001` | `Access token is required` | バンドルされたコネクターがトークンを持たないので認可のヘッダーを欠損させる | `ZOOM_MCP_ACCESS_TOKEN` を設定し、Claude コードを再起動するか、プラグインを再有効化します。 |
| `-32001` | `Invalid access token` | 期限切れ、再発、変形、欠落の要求範囲 | トークンをリフレッシュし、MCP固有のスコープを確認します。 |
| `-32602` | `Can not found tool: ... in this MCP Server` | ツール名が間違っているか、MCP サーバーの誤った面 | 再実行 `tools/list` そして、そのエンドポイントの現在のライブツール名を使用します |
| `-32603` | `Call handle error` | 必須パラメータやサーバ側の呼び出し処理の失敗を欠く | ライブスキーマとリトライに対する必要な引数を再チェック |

## 正確なスコープエラーのテストで観察

| ツール | 正確な欠損スコープエラー |
|------|---------------------------|
| `search_meetings` | `meeting:read:search` |
| `get_meeting_assets` | `meeting:read:assets` または `meeting:read:assets:admin` |
| `recordings_list` | `cloud_recording:read:list_user_recordings` または管理者/マスターの variants |
| `get_recording_resource` | `cloud_recording:read:content` |
| `create_file_with_content` | `docs:write:import` ユーザ OAuth で機能しました。S2S のランタイムエラーは、サーフェスド `docs_import:write` エイリアシング |
| `get_file_content` | `docs:read:export` |

## 記録とトランスクリプトの失敗

| シンプトム | 原因は、 | 修正方法 |
|---------|-------------|-----|
| `get_recording_resource` スコープに失敗 | ミス `cloud_recording:read:content` | スコープを追加し、新しいトークンをミント |
| 検索/リストのレコードを録音するが、トランスクリプトで処理できる検索結果が失敗します。 | トークンには、リストスコープが記載されているが、コンテンツスコープではない | 追加された `cloud_recording:read:content` |
| リソース URL が返された `401` | ベアアートークンはフォローアップフェッチに含まれていません | 直接リクエストに同じベアトークンを同梱 |

## アップストリーム API 検証エラー

MCP プロトコルレイヤーでツールコールが成功するが、ダウンストリームのZoom API を表面化できます。
結果ペイロードの検証エラー。

共通の下流の検証応答:

| ツール | エラー形状 | 原因 | 修正方法 |
|------|-------------|-------|-----|
| `create_file_with_content` | `Upstream API returned error status code: 400 ... "message":"invalid param"` | 腸のような無効なパラメータ値 `parent_id` | 引数値とリトリートを修正 |

## Whiteboard サーバーの割れ目

ZoomMCPサーバー( `mcp-us.zoom.us/mcp/zoom/streamable`)、ZoomDocs MCPサーバ
( `mcp.zoom.us/mcp/docs/streamable` )、Whiteboard MCP サーバー
( `mcp-us.zoom.us/mcp/whiteboard/streamable` ) は別々の表面です。

専用のホワイトボード MCP スキルを使用して、ホワイトボード固有のオース、スコープ、および識別子マッピングを行います。
- [../whiteboard/SKILL.md](../whiteboard/SKILL.ja.md)

## デバッグチェックリスト

1. クライアントが、現在の MCP ツールリストを `tools/list` から発見できるように確認します。
2. ベアトークンが新鮮であることを確認します。
3. 特定のMCPスコープを正確に確認し、隣接するRESTスコープだけではありません。
4. 対象となるIDを再利用する代わりに、ターゲットミーティングや録音を再発見します。

---

<details>
<summary>原文を開く</summary>

````text
# Error Codes — Zoom MCP Server

Errors can surface from the MCP protocol layer or from the underlying Zoom API-style behavior
behind a tool call.

## MCP Protocol Errors

| Code | Message | Cause | Fix |
|------|---------|-------|-----|
| `-32001` | `Access token is required` | Missing Authorization header because the bundled connector has no token | Set `ZOOM_MCP_ACCESS_TOKEN`, then restart Claude Code or re-enable the plugin |
| `-32001` | `Invalid access token` | Expired, revoked, malformed, or missing required scopes | Refresh the token and verify the MCP-specific scopes |
| `-32602` | `Can not found tool: ... in this MCP Server` | Wrong tool name or wrong MCP server surface | Re-run `tools/list` and use the current live tool names for that endpoint |
| `-32603` | `Call handle error` | Missing required parameter or server-side call handling failure | Re-check required arguments against the live schema and retry |

## Exact Scope Errors Observed in Testing

| Tool | Exact missing-scope error |
|------|---------------------------|
| `search_meetings` | `meeting:read:search` |
| `get_meeting_assets` | `meeting:read:assets` or `meeting:read:assets:admin` |
| `recordings_list` | `cloud_recording:read:list_user_recordings` or admin/master variants |
| `get_recording_resource` | `cloud_recording:read:content` |
| `create_file_with_content` | `docs:write:import` worked with user OAuth; S2S runtime error surfaced `docs_import:write` aliasing |
| `get_file_content` | `docs:read:export` |

## Recording and Transcript Failures

| Symptom | Likely cause | Fix |
|---------|-------------|-----|
| `get_recording_resource` fails on scope | Missing `cloud_recording:read:content` | Add the scope and mint a new token |
| Recording search/list works but transcript-capable retrieval fails | Token has list scope but not content scope | Add `cloud_recording:read:content` |
| Returned resource URL gives `401` | Bearer token not included on the follow-up fetch | Include the same bearer token on the direct request |

## Upstream API Validation Errors

Some tool calls can succeed at the MCP protocol layer but surface a downstream Zoom API
validation error in the result payload.

Common downstream validation response:

| Tool | Error shape | Cause | Fix |
|------|-------------|-------|-----|
| `create_file_with_content` | `Upstream API returned error status code: 400 ... "message":"invalid param"` | Invalid parameter value such as a bogus `parent_id` | Fix the argument value and retry |

## Whiteboard Server Split

The Zoom MCP server (`mcp-us.zoom.us/mcp/zoom/streamable`), the Zoom Docs MCP server
(`mcp.zoom.us/mcp/docs/streamable`), and the Whiteboard MCP server
(`mcp-us.zoom.us/mcp/whiteboard/streamable`) are separate surfaces.

Use the dedicated Whiteboard MCP skill for Whiteboard-specific auth, scopes, and identifier mapping:
- [../whiteboard/SKILL.md](../whiteboard/SKILL.md)

## Debugging Checklist

1. Confirm the client can discover the current MCP tool list through `tools/list`.
2. Confirm the bearer token is fresh.
3. Verify the exact MCP-specific scopes, not just adjacent REST scopes.
4. Re-discover the target meeting or recording instead of reusing guessed IDs.
````

</details>
