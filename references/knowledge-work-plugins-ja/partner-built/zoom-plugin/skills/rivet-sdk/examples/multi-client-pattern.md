# マルチクリエントパターン(2つのモジュール、2つのポート)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rivet-sdk/examples/multi-client-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rivet-sdk/examples/multi-client-pattern.md`

# マルチクリエントパターン(2つのモジュール、2つのポート)

チャットボットコマンドをチームチャットAPIの検索と組み合わせて使うときに使用します。

``````text
import { ChatbotClient } from "@zoom/rivet/chatbot";
import { TeamChatClient } from "@zoom/rivet/teamchat";

const CHATBOT_PORT = Number(process.env.RIVET_CHATBOT_PORT || 4001);
const TEAMCHAT_PORT = Number(process.env.RIVET_TEAMCHAT_PORT || 4002);

(async () => {
  const chatbotClient = new ChatbotClient({
    clientId: process.env.RIVET_CLIENT_ID,
    clientSecret: process.env.RIVET_CLIENT_SECRET,
    webhooksSecretToken: process.env.RIVET_WEBHOOK_SECRET_TOKEN,
    port: CHATBOT_PORT,
  });

  const teamchatClient = new TeamChatClient({
    clientId: process.env.RIVET_CLIENT_ID,
    clientSecret: process.env.RIVET_CLIENT_SECRET,
    webhooksSecretToken: process.env.RIVET_WEBHOOK_SECRET_TOKEN,
    installerOptions: {
      redirectUri: process.env.RIVET_REDIRECT_URI,
      stateStore: process.env.RIVET_STATE_STORE_SECRET,
    },
    port: TEAMCHAT_PORT,
  });

  chatbotClient.webEventConsumer.onSlashCommand("help", async ({ say }) => {
    await say("Rivet bot ready.");
  });

  chatbotClient.webEventConsumer.onSlashCommand("channels", async ({ say, payload }) => {
    const result = await teamchatClient.endpoints.chatChannels.listUsersChannels({
      path: { userId: payload.userId },
    });

    const names = (result.data?.channels || []).map((x) => x.name).join(", ");
    await say(`Channels: ${names || "none"}`);
  });

  await teamchatClient.start();
  await chatbotClient.start();
})();
``````

## 運用上の注意

- チャットボットイベントを`CHATBOT_PORT`エンドポイントに購読します。
- チームチャット OAuth のインストールフローを完全にクリア `TEAMCHAT_PORT` .
- ドキュメントとデプロイメントの設定で、ユニークで明示的なポートを保ちます。

---

<details>
<summary>原文を開く</summary>

````text
# Multi-Client Pattern (Two Modules, Two Ports)

Use this when combining chatbot command handling with Team Chat API lookups.

```javascript
import { ChatbotClient } from "@zoom/rivet/chatbot";
import { TeamChatClient } from "@zoom/rivet/teamchat";

const CHATBOT_PORT = Number(process.env.RIVET_CHATBOT_PORT || 4001);
const TEAMCHAT_PORT = Number(process.env.RIVET_TEAMCHAT_PORT || 4002);

(async () => {
  const chatbotClient = new ChatbotClient({
    clientId: process.env.RIVET_CLIENT_ID,
    clientSecret: process.env.RIVET_CLIENT_SECRET,
    webhooksSecretToken: process.env.RIVET_WEBHOOK_SECRET_TOKEN,
    port: CHATBOT_PORT,
  });

  const teamchatClient = new TeamChatClient({
    clientId: process.env.RIVET_CLIENT_ID,
    clientSecret: process.env.RIVET_CLIENT_SECRET,
    webhooksSecretToken: process.env.RIVET_WEBHOOK_SECRET_TOKEN,
    installerOptions: {
      redirectUri: process.env.RIVET_REDIRECT_URI,
      stateStore: process.env.RIVET_STATE_STORE_SECRET,
    },
    port: TEAMCHAT_PORT,
  });

  chatbotClient.webEventConsumer.onSlashCommand("help", async ({ say }) => {
    await say("Rivet bot ready.");
  });

  chatbotClient.webEventConsumer.onSlashCommand("channels", async ({ say, payload }) => {
    const result = await teamchatClient.endpoints.chatChannels.listUsersChannels({
      path: { userId: payload.userId },
    });

    const names = (result.data?.channels || []).map((x) => x.name).join(", ");
    await say(`Channels: ${names || "none"}`);
  });

  await teamchatClient.start();
  await chatbotClient.start();
})();
```

## Operational Notes

- Subscribe chatbot events to `CHATBOT_PORT` endpoint.
- Complete Team Chat OAuth install flow against `TEAMCHAT_PORT`.
- Keep ports unique and explicit in documentation and deployment configs.
````

</details>
