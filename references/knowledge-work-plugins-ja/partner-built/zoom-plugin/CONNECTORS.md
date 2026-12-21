# 接続先と利用できる機能

[総合目次](../../README.md) ｜ [Zoomの開発・連携](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/CONNECTORS.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/CONNECTORS.md`

# 接続先

このプラグインは2つのモードで動作します。

- スタンドアローン: Claudeは、このプラグインに含まれているバンドルされたZoomスキルと参照材料を使用しています。
- 有料: Claude は、ライブツールアクセス用に、 [`.mcp.json`](mcp.json.md) からバンドルされたZoom MCP サーバーを使用できます。

## MCP サーバーを含む

| コネクタ | エンドポイント | 用途 用 |
|---|---|---|
| `zoom-mcp` | `https://mcp-us.zoom.us/mcp/zoom/streamable` | 会議、録画、要約、およびミーティングアセットのMCPワークフローをZoomホスト |
| `zoom-docs-mcp` | `https://mcp.zoom.us/mcp/docs/streamable` | ドキュメントの作成、検索、およびMarkdownベースの文書ワークフローをZoom |
| `zoom-whiteboard-mcp` | `https://mcp-us.zoom.us/mcp/whiteboard/streamable` | ホワイトボード固有のMCPワークフロー |

## 認証

バンドルされた MCP 定義は、これらの環境変数のベアラートークンを期待します。

``````text
export ZOOM_MCP_ACCESS_TOKEN="your_zoom_user_oauth_access_token"
export ZOOM_DOCS_MCP_ACCESS_TOKEN="your_zoom_docs_mcp_access_token"
export ZOOM_WHITEBOARD_MCP_ACCESS_TOKEN="your_zoom_user_oauth_access_token"
``````

- `ZOOM_MCP_ACCESS_TOKEN` はメインのZoomMCPサーバに使用されます。
- `ZOOM_DOCS_MCP_ACCESS_TOKEN` は、Zoom Docs MCP サーバーに使用されます。
- `ZOOM_WHITEBOARD_MCP_ACCESS_TOKEN` は、Whiteboard MCP サーバーに使用されます。
- 1つのOAuthトークンに、メインのZoom MCPスコープとZoom Docs MCPスコープの両方が含まれている場合、両方の変数は同じ値を使うことができます。
- これらのトークンのいずれかを設定または回転した後、Claudeコードを再起動するか、プラグインを再有効化して、MCPサーバーは新しい環境で再起動します。

## コネクターなしでできること

- 正しいZoom面を選択して、新しい統合を行います
- SDK、REST API、webhook、OAuth、MCP の実装を計画する
- ミーティングSDKとビデオSDK対ZoomアプリとREST APIを比較する
- アーキテクチャ、auth、イベント配信、統合ミスのデバッグ
- 深層Zoomリファレンスライブラリをバンドルして使用 `skills/`

## コネクターは加える何

- ライブMCPツールの発見とZoomホストのMCPサーバーとの実行
- リアルタイムのミーティング検索、録画リソース、およびドキュメントワークフロー
- 該当する場合のホワイトボード固有のツールアクセス

## 補足

- コマンドやスキルがコネクターに言及し、接続されていない場合は、リファレンスのドキュメントを使用してスタンドアローンモードを続けてください。
- コネクターが関連しているかわからない場合は、[`/setup-zoom-mcp`](skills/setup-zoom-mcp/SKILL.ja.md)から始めます。

---

<details>
<summary>原文を開く</summary>

````text
# Connectors

This plugin works in two modes:

- Standalone: Claude uses the bundled Zoom skills and reference material included with this plugin.
- Supercharged: Claude can also use the bundled Zoom MCP servers from [`.mcp.json`](./.mcp.json) for live tool access.

## Included MCP Servers

| Connector | Endpoint | Use For |
|---|---|---|
| `zoom-mcp` | `https://mcp-us.zoom.us/mcp/zoom/streamable` | Zoom-hosted MCP workflows for meetings, recordings, summaries, and meeting assets |
| `zoom-docs-mcp` | `https://mcp.zoom.us/mcp/docs/streamable` | Zoom Docs creation, retrieval, and Markdown-based document workflows |
| `zoom-whiteboard-mcp` | `https://mcp-us.zoom.us/mcp/whiteboard/streamable` | Whiteboard-specific MCP workflows |

## Authentication

The bundled MCP definitions expect bearer tokens in these environment variables:

```bash
export ZOOM_MCP_ACCESS_TOKEN="your_zoom_user_oauth_access_token"
export ZOOM_DOCS_MCP_ACCESS_TOKEN="your_zoom_docs_mcp_access_token"
export ZOOM_WHITEBOARD_MCP_ACCESS_TOKEN="your_zoom_user_oauth_access_token"
```

- `ZOOM_MCP_ACCESS_TOKEN` is used for the main Zoom MCP server.
- `ZOOM_DOCS_MCP_ACCESS_TOKEN` is used for the Zoom Docs MCP server.
- `ZOOM_WHITEBOARD_MCP_ACCESS_TOKEN` is used for the Whiteboard MCP server.
- If one OAuth token includes both the main Zoom MCP scopes and the Zoom Docs MCP scopes, both variables can use the same value.
- After setting or rotating any of these tokens, restart Claude Code or re-enable the plugin so the MCP servers restart with the new environment.

## What You Can Do Without Connectors

- Choose the right Zoom surface for a new integration
- Plan SDK, REST API, webhook, OAuth, and MCP implementations
- Compare Meeting SDK vs Video SDK vs Zoom Apps vs REST API
- Debug architecture, auth, event-delivery, and integration mistakes
- Use the deep Zoom reference library bundled in `skills/`

## What Connectors Add

- Live MCP tool discovery and execution against Zoom-hosted MCP servers
- Real meeting-search, recording-resource, and document workflows
- Whiteboard-specific tool access when applicable

## Notes

- If a command or skill mentions connectors and you are not connected, continue in standalone mode using the reference docs.
- If you are unsure which connector is relevant, start with [`/setup-zoom-mcp`](./skills/setup-zoom-mcp/SKILL.md).
````

</details>
