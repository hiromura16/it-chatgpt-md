# 外部サービスへの接続設定

[総合目次](../README.md) ｜ [小規模事業の実務](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/.mcp.json)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/.mcp.json`

外部サービスと接続するためのMCPサーバー設定です。サーバー名、通信方式、接続先などが記載されています。

---

## 原文

````text
{
  "mcpServers": {
    "airwallex": {
      "type": "http",
      "url": "https://mcp.airwallex.com/mcp"
    },
    "apollo-io": {
      "type": "http",
      "url": "https://mcp.apollo.io/mcp"
    },
    "atlassian": {
      "type": "http",
      "url": "https://mcp.atlassian.com/v2/mcp"
    },
    "canva": {
      "type": "http",
      "url": "https://mcp.canva.com/mcp"
    },
    "clay": {
      "type": "http",
      "url": "https://api.clay.com/v3/mcp"
    },
    "docusign": {
      "type": "http",
      "url": "https://mcp.docusign.com/mcp"
    },
    "emergent": {
      "type": "http",
      "url": "https://mcp.emergent.sh"
    },
    "expensify": {
      "type": "http",
      "url": "https://www.expensify.com/mcp"
    },
    "gmail": {
      "type": "http",
      "url": "https://gmailmcp.googleapis.com/mcp/v1"
    },
    "google-calendar": {
      "type": "http",
      "url": "https://calendarmcp.googleapis.com/mcp/v1"
    },
    "google-drive": {
      "type": "http",
      "url": "https://drivemcp.googleapis.com/mcp/v1"
    },
    "gusto": {
      "type": "http",
      "url": "https://mcp.api.gusto.com/anthropic"
    },
    "hubspot": {
      "type": "http",
      "url": "https://mcp.hubspot.com/anthropic"
    },
    "intuit-mailchimp": {
      "type": "http",
      "url": "https://ai-inc.mailchimp.com/claude/mcp/v2"
    },
    "intuit-quickbooks": {
      "type": "http",
      "url": "https://ai-inc.quickbooks.intuit.com/v1/mcp"
    },
    "monday-com": {
      "type": "http",
      "url": "https://mcp.monday.com/mcp"
    },
    "myob": {
      "type": "http",
      "url": "https://mcp.myob.com/mcp"
    },
    "notion": {
      "type": "http",
      "url": "https://mcp.notion.com/mcp"
    },
    "paypal": {
      "type": "http",
      "url": "https://mcp.paypal.com/mcp"
    },
    "ramp": {
      "type": "http",
      "url": "https://mcp.ramp.com/mcp"
    },
    "ringex-chat": {
      "type": "http",
      "url": "https://mcp.labs.ringcentral.com/ringex/v1.1.0/team-chat"
    },
    "shopify": {
      "type": "http",
      "url": "https://setup.shopify.com/mcp"
    },
    "slack": {
      "type": "http",
      "url": "https://mcp.slack.com/mcp",
      "oauth": {
        "clientId": "1601185624273.8899143856786",
        "callbackPort": 3118
      }
    },
    "square": {
      "type": "http",
      "url": "https://mcp.squareup.com/mcp"
    },
    "stripe": {
      "type": "http",
      "url": "https://mcp.stripe.com"
    },
    "tiktok": {
      "type": "http",
      "url": "https://business-api.tiktok.com/open_mcp/tt-ads-mcp-layer-anthropic"
    },
    "trello": {
      "type": "http",
      "url": "https://mcp.trello.com/v1"
    },
    "wix": {
      "type": "http",
      "url": "https://mcp.wix.com/mcp"
    },
    "xero": {
      "type": "http",
      "url": "https://mcp.xero.com/mcp"
    },
    "zapier": {
      "type": "http",
      "url": "https://mcp.zapier.com/api/v1/connect"
    },
    "zoho-books": {
      "type": "http",
      "url": "https://claude-zohobooks.zohomcp.com/mcp/message"
    },
    "zoho-crm": {
      "type": "http",
      "url": "https://claude-zohocrm.zohomcp.com/mcp/message"
    },
    "zoho-desk": {
      "type": "http",
      "url": "https://claude-zohodesk.zohomcp.com/mcp/message"
    },
    "zoho-projects": {
      "type": "http",
      "url": "https://claude-zohoprojects.zohomcp.com/mcp/message"
    },
    "zoom": {
      "type": "http",
      "url": "https://mcp.zoom.us/mcp/zoom/streamable"
    }
  }
}
````
