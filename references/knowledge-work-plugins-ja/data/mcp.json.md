# 外部サービスへの接続設定

[総合目次](../README.md) ｜ [データ分析](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/.mcp.json)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`data/.mcp.json`

外部サービスと接続するためのMCPサーバー設定です。サーバー名、通信方式、接続先などが記載されています。

---

## 原文

````text
{
  "mcpServers": {
    "snowflake": {
      "type": "http",
      "url": ""
    },
    "databricks": {
      "type": "http",
      "url": ""
    },
    "bigquery": {
      "type": "http",
      "url": "https://bigquery.googleapis.com/mcp"
    },
    "hex": {
      "type": "http",
      "url": "https://app.hex.tech/mcp"
    },
    "amplitude": {
      "type": "http",
      "url": "https://mcp.amplitude.com/mcp"
    },
    "amplitude-eu": {
      "type": "http",
      "url": "https://mcp.eu.amplitude.com/mcp"
    },
    "atlassian": {
      "type": "http",
      "url": "https://mcp.atlassian.com/v1/mcp"
    },
    "definite": {
      "type": "http",
      "url": ""
    }
  }
}
````
