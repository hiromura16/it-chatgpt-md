# 外部サービスへの接続設定

[総合目次](../README.md) ｜ [PDFの閲覧](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/pdf-viewer/.mcp.json)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`pdf-viewer/.mcp.json`

外部サービスと接続するためのMCPサーバー設定です。サーバー名、通信方式、接続先などが記載されています。

---

## 原文

````text
{
  "mcpServers": {
    "pdf": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-pdf", "--stdio"]
    }
  }
}
````
