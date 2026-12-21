# 外部サービスへの接続設定

[総合目次](../../README.md) ｜ [Zoomの開発・連携](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/.mcp.json)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/.mcp.json`

外部サービスと接続するためのMCPサーバー設定です。サーバー名、通信方式、接続先などが記載されています。

- `mcpServers.zoom-mcp.headers.Authorization`　ベアラー ${ ZOOM_MCP_ACCESS_TOKEN }
- `mcpServers.zoom-docs-mcp.headers.Authorization`　ベアラー ${ ZOOM_DOCS_MCP_ACCESS_TOKEN }
- `mcpServers.zoom-whiteboard-mcp.headers.Authorization`　ベアラー ${ ZOOM_WHITEBOARD_MCP_ACCESS_TOKEN }

---

## 原文

````text
{
  "mcpServers": {
    "zoom-mcp": {
      "type": "http",
      "url": "https://mcp-us.zoom.us/mcp/zoom/streamable",
      "headers": {
        "Authorization": "Bearer ${ZOOM_MCP_ACCESS_TOKEN}"
      }
    },
    "zoom-docs-mcp": {
      "type": "http",
      "url": "https://mcp.zoom.us/mcp/docs/streamable",
      "headers": {
        "Authorization": "Bearer ${ZOOM_DOCS_MCP_ACCESS_TOKEN}"
      }
    },
    "zoom-whiteboard-mcp": {
      "type": "http",
      "url": "https://mcp-us.zoom.us/mcp/whiteboard/streamable",
      "headers": {
        "Authorization": "Bearer ${ZOOM_WHITEBOARD_MCP_ACCESS_TOKEN}"
      }
    }
  }
}
````
