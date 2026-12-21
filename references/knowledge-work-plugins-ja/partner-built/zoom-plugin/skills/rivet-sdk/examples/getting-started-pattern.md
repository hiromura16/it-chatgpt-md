# パターン開始の取得(単一モジュール)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rivet-sdk/examples/getting-started-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rivet-sdk/examples/getting-started-pattern.md`

# パターン開始の取得(単一モジュール)

このパターンは、OAuth インストールサポートでチームチャット用の最小限のリベットブーツトラップを示しています。

``````text
import { TeamChatClient } from "@zoom/rivet/teamchat";

(async () => {
  const teamchatClient = new TeamChatClient({
    clientId: process.env.RIVET_CLIENT_ID,
    clientSecret: process.env.RIVET_CLIENT_SECRET,
    webhooksSecretToken: process.env.RIVET_WEBHOOK_SECRET_TOKEN,
    installerOptions: {
      redirectUri: process.env.RIVET_REDIRECT_URI,
      stateStore: process.env.RIVET_STATE_STORE_SECRET,
    },
    port: Number(process.env.RIVET_PORT || 8080),
  });

  teamchatClient.webEventConsumer.event("chat_message.sent", ({ payload }) => {
    console.log("event", payload);
  });

  const server = await teamchatClient.start();
  console.log("rivet server", server.address());
})();
``````

## 必須のマーケットプレース配線

- エンドポイント URL をイベントサブスクリプションに `/zoom/events` suffix に追加します。
- OAuth リダイレクト URI を正確にマッチすることを確認します。 `installerOptions.redirectUri` + コールバックパスの動作.
- `endpoints.*` 呼び出しで必要なすべてのスコープを含める。

## 共通の延長

型付きラッパーで API 呼び出しを追加します。

``````text
const channels = await teamchatClient.endpoints.chatChannels.listUsersChannels({
  path: { userId: "me" },
});
``````

---

<details>
<summary>原文を開く</summary>

````text
# Getting Started Pattern (Single Module)

This pattern shows a minimal Rivet bootstrap for Team Chat with OAuth installation support.

```javascript
import { TeamChatClient } from "@zoom/rivet/teamchat";

(async () => {
  const teamchatClient = new TeamChatClient({
    clientId: process.env.RIVET_CLIENT_ID,
    clientSecret: process.env.RIVET_CLIENT_SECRET,
    webhooksSecretToken: process.env.RIVET_WEBHOOK_SECRET_TOKEN,
    installerOptions: {
      redirectUri: process.env.RIVET_REDIRECT_URI,
      stateStore: process.env.RIVET_STATE_STORE_SECRET,
    },
    port: Number(process.env.RIVET_PORT || 8080),
  });

  teamchatClient.webEventConsumer.event("chat_message.sent", ({ payload }) => {
    console.log("event", payload);
  });

  const server = await teamchatClient.start();
  console.log("rivet server", server.address());
})();
```

## Required Marketplace Wiring

- Add endpoint URL to event subscription with `/zoom/events` suffix.
- Ensure OAuth redirect URI exactly matches `installerOptions.redirectUri` + callback path behavior.
- Include all scopes needed by `endpoints.*` calls.

## Common Extension

Add API calls with typed wrappers:

```javascript
const channels = await teamchatClient.endpoints.chatChannels.listUsersChannels({
  path: { userId: "me" },
});
```
````

</details>
