# 外部サービスへの接続設定

[総合目次](../../README.md) ｜ [ブランドの表現方針](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/brand-voice/.mcp.json)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/brand-voice/.mcp.json`

外部サービスと接続するためのMCPサーバー設定です。サーバー名、通信方式、接続先などが記載されています。

---

## 原文

````text
{
  "mcpServers": {
    "notion": {
      "type": "http",
      "url": "https://mcp.notion.com/mcp"
    },
    "atlassian": {
      "type": "http",
      "url": "https://mcp.atlassian.com/v1/mcp"
    },
    "box": {
      "type": "http",
      "url": "https://mcp.box.com"
    },
    "figma": {
      "type": "http",
      "url": "https://mcp.figma.com/mcp"
    },
    "gong": {
      "type": "http",
      "url": "https://mcp.gong.io/mcp"
    },
    "granola": {
      "type": "http",
      "url": "https://mcp.granola.ai/mcp"
    }
  }
}
````
