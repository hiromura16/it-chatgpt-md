# 認証と識別子 — ホワイトボード MCP

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-mcp/whiteboard/references/authentication-and-identifiers.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-mcp/whiteboard/references/authentication-and-identifiers.md`

# 認証と識別子 — ホワイトボード MCP

ガイド `https://mcp-us.zoom.us/mcp/whiteboard/streamable` とりあえず
`https://mcp-us.zoom.us/mcp/whiteboard/sse`.

## 認証行動

### ユーザー OAuth

Whiteboardスコープでユーザー OAuth は、以下の作業パスが検証済みです。

- `list_whiteboards`
- `get_a_whiteboard`

必須のユーザー OAuth スコープセットには、以下が含まれます。
- `whiteboard:read:list_whiteboards`
- `whiteboard:read:whiteboard`

### サーバー・ツー・サーバー OAuth

S2S OAuth は、Whiteboard MCP ゲートウェイと完全なプロトコルの検出を通し、
`tools/list` , しかし、ホワイトボードの読み取りツールの実行は、アプリごとに検証する必要があります.

S2S が期待するスコープを欠くときに、可能なランタイムエラーの形状は 1 つあります。

``````text
無効なアクセストークンは、スコープ:[whiteboard:read:admin,whiteboard:read] を含んでいません。
``````

これらのサポート対象範囲を広告するWhiteboard MCP 用の保護されたリソースメタデータ:
- `whiteboard:write:whiteboard`
- `whiteboard:read:list_whiteboards`
- `whiteboard:read:whiteboard`

実用的な指導:
- ユーザ OAuth をホワイトボード MCP で最初に使用してください。
- 必要なホワイトボードスコープでアプリをミントにして実行できる確認後、S2Sのみに依存します。

## ホワイトボードIDマッピング

MCP-facing `whiteboard_id` は、次の URL セグメントにマッチします。 `/wb/db/`

事例:

``````text
https://us05whiteboard.zoom.us/wb/db/6iktP8hJT3e5qaCuwFuAGg/p/180968285929472
``````

- 正しいMCP `whiteboard_id` : `6iktP8hJT3e5qaCuwFuAGg`
- 数値 `/p/...` セグメントは、ホワイトボード MCP 識別子ではありません。

## 応答の形

`get_a_whiteboard` マッチしたホワイトボードを含んだリストスタイルのペイロードを代わりに返しました
明らかに単体ペイロード。 実際にライブから受け取る応答形状を解析する
ツール名を想定する代わりにサーバは、一意のオブジェクト応答を意味します。

---

<details>
<summary>原文を開く</summary>

````text
# Authentication and Identifiers — Whiteboard MCP

Guidance for `https://mcp-us.zoom.us/mcp/whiteboard/streamable` and
`https://mcp-us.zoom.us/mcp/whiteboard/sse`.

## Authentication Behavior

### User OAuth

User OAuth with Whiteboard scopes was the verified working path for:

- `list_whiteboards`
- `get_a_whiteboard`

The required user OAuth scope set includes:
- `whiteboard:read:list_whiteboards`
- `whiteboard:read:whiteboard`

### Server-to-Server OAuth

S2S OAuth can reach the Whiteboard MCP gateway and complete protocol discovery through
`tools/list`, but Whiteboard read-tool execution must be validated separately for your app.

One possible runtime error shape when S2S lacks the expected scopes is:

```text
Invalid access token, does not contain scopes:[whiteboard:read:admin,whiteboard:read]
```

Protected-resource metadata for Whiteboard MCP advertised these supported scopes:
- `whiteboard:write:whiteboard`
- `whiteboard:read:list_whiteboards`
- `whiteboard:read:whiteboard`

Practical guidance:
- Use user OAuth first for Whiteboard MCP.
- Only rely on S2S after you have confirmed the app can mint and execute with the required Whiteboard scopes.

## Whiteboard ID Mapping

The MCP-facing `whiteboard_id` matches the URL segment after `/wb/db/`.

Example:

```text
https://us05whiteboard.zoom.us/wb/db/6iktP8hJT3e5qaCuwFuAGg/p/180968285929472
```

- Correct MCP `whiteboard_id`: `6iktP8hJT3e5qaCuwFuAGg`
- The numeric `/p/...` segment is not the Whiteboard MCP identifier.

## Response Shape

`get_a_whiteboard` returned a list-style payload containing the matched whiteboard rather than
an obviously single-object payload. Parse the response shape you actually receive from the live
server instead of assuming the tool name implies a unique-object response.
````

</details>
