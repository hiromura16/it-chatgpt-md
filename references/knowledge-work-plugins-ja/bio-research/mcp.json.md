# 外部サービスへの接続設定

[総合目次](../README.md) ｜ [生命科学研究](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/.mcp.json)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/.mcp.json`

外部サービスと接続するためのMCPサーバー設定です。サーバー名、通信方式、接続先などが記載されています。

---

## 原文

````text
{
  "mcpServers": {
    "pubmed": {
      "type": "http",
      "url": "https://pubmed.mcp.claude.com/mcp"
    },
    "biorender": {
      "type": "http",
      "url": "https://mcp.services.biorender.com/mcp"
    },
    "biorxiv": {
      "type": "http",
      "url": "https://hcls.mcp.claude.com/biorxiv/mcp"
    },
    "consensus": {
      "type": "http",
      "url": "https://mcp.consensus.app/mcp"
    },
    "c-trials": {
      "type": "http",
      "url": "https://hcls.mcp.claude.com/clinical_trials/mcp"
    },
    "chembl": {
      "type": "http",
      "url": "https://hcls.mcp.claude.com/chembl/mcp"
    },
    "synapse": {
      "type": "http",
      "url": "https://mcp.synapse.org/mcp"
    },
    "wiley": {
      "type": "http",
      "url": "https://connector.scholargateway.ai/mcp"
    },
    "owkin": {
      "type": "http",
      "url": "https://mcp.k.owkin.com/mcp"
    },
    "ot": {
      "type": "http",
      "url": "https://mcp.platform.opentargets.org/mcp"
    },
    "benchling": {
      "type": "http",
      "url": ""
    }
  }
}
````
