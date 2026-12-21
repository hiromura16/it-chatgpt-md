# Zoom MCPのホワイトボード

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-mcp/whiteboard/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-mcp/whiteboard/SKILL.md`

## 定義情報

- 登録名　`zoom-mcp/whiteboard`
用途
  バンドルされたZoomレンズのホワイトボードMCPのコネクターのための指導。Whiteboard MCPのauthのために使用して下さい、
  エンドポイント、IDマッピング、およびツールワークフロー( list_whiteboards や get_a_whiteboard など)。
  リクエストが一般的なZoomMCPではなく、ホワイトボードMCPについて具体的に考えているときにこのスキルを優先します。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「ホワイトボードmcp」
  - 「Zoomホワイトボードmcp」
  - 「Zoommcpホワイトボード」
  - 「Zoomホワイトボードツール」
  - 「リストZoomホワイトボード」
  - "get zoom ホワイトボード"
  - 「ZoomホワイトボードID」
  - "zoom wb/db" をZoom


# ZoomMCPホワイトボード

ZoomのホワイトボードMCPサーバー専用ガイド

## エンドポイント

| 交通アクセス | URL |
|-----------|-----|
| ストリーム可能なHTTP(推奨) | `https://mcp-us.zoom.us/mcp/whiteboard/streamable` |
| SSE (フォールバック) | `https://mcp-us.zoom.us/mcp/whiteboard/sse` |

## 認証

- **Whiteboardスコープでユーザー OAuth を** は、認証された作業経路です。 `list_whiteboards`
  と `get_a_whiteboard` .
- **S2S OAuthの特長** は、Whiteboard MCP ゲートウェイに到達し、完了することができます。 `tools/list` , しかし、ツール
  実行はアプリとホワイトボードスコープごとに検証する必要があります。
- 実用的なルール: 開始 **ユーザー OAuth** 既に存在していない限り、Whiteboard MCP の
  S2Sアプリが、必要なホワイトボードスコープでミントアンドランを実行できます。
- バンドルされたコネクターは `ZOOM_WHITEBOARD_MCP_ACCESS_TOKEN` のトークンを期待します。

参考: [references/authentication-and-identifiers.md](references/authentication-and-identifiers.md)

## 必要なスコープ

スコープを読み取り、MCP のホワイトボード:
- `whiteboard:read:list_whiteboards`
- `whiteboard:read:whiteboard`

ゲートウェイによって広告される書き込み可能ホワイトボードメタデータ:
- `whiteboard:write:whiteboard`

## ホワイトボードIDマッピング

Whiteboard MCP では、数値ではなく、`/wb/db/` の後の URL セグメントから識別子を使用します。
`/p/` 以降セグメント

事例:

``````text
https://us05whiteboard.zoom.us/wb/db/6iktP8hJT3e5qaCuwFuAGg/p/180968285929472
                                     ^^^^^^^^^^^^^^^^^^^^^^   ^^^^^^^^^^^^^^^
                                     whiteboard_id ページ/サブリソース ID
``````

## 利用可能なツール

現在のWhiteboard MCP用具の表面はです:

- `create_a_whiteboard_for_brainstorming`
- `list_whiteboards`
- `create_a_whiteboard`
- `get_a_whiteboard`
- `create_a_whiteboard_by_script`
- `update_a_whiteboard_metadata`
- `create_a_whiteboard_for_meeting_summary`
- `create_a_whiteboard_for_strategy_analysis`

UI の MCP クライアントの名前空間 サーバー ツール。上記の未加工ツール名をそのまま扱います。
著者。

参考: [references/tools.md](references/tools.md)

## ワークフローを読む

1. ユーザの OAuth トークンを Whiteboard 読み取りスコープで使用してください。
2. コール `list_whiteboards` にアクセスできるホワイトボードを発見し、正しいことを確認します。 `whiteboard_id`
3. コール `get_a_whiteboard` そのと `whiteboard_id` .

## チェーン

- 両親 MCP スキル: [../SKILL.md](../SKILL.ja.md)
- OAuth ガイダンス: [../concepts/oauth-setup.md](../concepts/oauth-setup.md)
- 全般ルーティング: [../../general/SKILL.md](../../general/SKILL.ja.md)

## 参考資料

- [references/authentication-and-identifiers.md](references/authentication-and-identifiers.md) - Auth の動作とホワイトボード ID マッピング。
- [references/tools.md](references/tools.md) - ホワイトボードMCPツールカタログ。

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-mcp/whiteboard
description: |
  Guidance for the bundled Zoom Whiteboard MCP connector. Use for Whiteboard MCP auth,
  endpoints, ID mapping, and tool workflows such as list_whiteboards and get_a_whiteboard.
  Prefer this skill when the request is specifically about Whiteboard MCP rather than general Zoom MCP.
user-invocable: false
triggers:
  - "whiteboard mcp"
  - "zoom whiteboard mcp"
  - "zoom mcp whiteboard"
  - "zoom whiteboard tools"
  - "list zoom whiteboards"
  - "get zoom whiteboard"
  - "zoom whiteboard id"
  - "zoom wb/db"
---

# Zoom MCP Whiteboard

Dedicated guidance for Zoom's Whiteboard MCP server.

## Endpoints

| Transport | URL |
|-----------|-----|
| Streamable HTTP (recommended) | `https://mcp-us.zoom.us/mcp/whiteboard/streamable` |
| SSE (fallback) | `https://mcp-us.zoom.us/mcp/whiteboard/sse` |

## Authentication

- **User OAuth with Whiteboard scopes** is the verified working path for `list_whiteboards`
  and `get_a_whiteboard`.
- **S2S OAuth** can reach the Whiteboard MCP gateway and complete `tools/list`, but tool
  execution must be validated separately for your app and Whiteboard scopes.
- Practical rule: start with **user OAuth** for Whiteboard MCP unless you have already
  proven your S2S app can mint and execute with the required Whiteboard scopes.
- The bundled connector expects the token in `ZOOM_WHITEBOARD_MCP_ACCESS_TOKEN`.

Reference: [references/authentication-and-identifiers.md](references/authentication-and-identifiers.md)

## Required Scopes

Whiteboard MCP read scopes:
- `whiteboard:read:list_whiteboards`
- `whiteboard:read:whiteboard`

Write-capable Whiteboard metadata advertised by the gateway:
- `whiteboard:write:whiteboard`

## Whiteboard ID Mapping

For Whiteboard MCP, use the identifier from the URL segment after `/wb/db/`, not the numeric
segment after `/p/`.

Example:

```text
https://us05whiteboard.zoom.us/wb/db/6iktP8hJT3e5qaCuwFuAGg/p/180968285929472
                                     ^^^^^^^^^^^^^^^^^^^^^^   ^^^^^^^^^^^^^^^
                                     whiteboard_id            page/subresource id
```

## Available Tools

The current Whiteboard MCP tool surface is:

- `create_a_whiteboard_for_brainstorming`
- `list_whiteboards`
- `create_a_whiteboard`
- `get_a_whiteboard`
- `create_a_whiteboard_by_script`
- `update_a_whiteboard_metadata`
- `create_a_whiteboard_for_meeting_summary`
- `create_a_whiteboard_for_strategy_analysis`

Some MCP clients namespace server tools in the UI. Treat the raw tool names above as
authoritative.

Reference: [references/tools.md](references/tools.md)

## Read Workflow

1. Use a user OAuth token with the Whiteboard read scopes.
2. Call `list_whiteboards` to discover accessible whiteboards and confirm the correct `whiteboard_id`.
3. Call `get_a_whiteboard` with that `whiteboard_id`.

## Chaining

- Parent MCP skill: [../SKILL.md](../SKILL.md)
- OAuth guidance: [../concepts/oauth-setup.md](../concepts/oauth-setup.md)
- General routing: [../../general/SKILL.md](../../general/SKILL.md)

## References

- [references/authentication-and-identifiers.md](references/authentication-and-identifiers.md) - Auth behavior and Whiteboard ID mapping.
- [references/tools.md](references/tools.md) - Whiteboard MCP tool catalog.
````

</details>
