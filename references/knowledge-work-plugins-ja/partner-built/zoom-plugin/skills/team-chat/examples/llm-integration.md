# LLM の統合

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/examples/llm-integration.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/examples/llm-integration.md`

# LLM の統合

LLM を使用して、チームチャットメッセージからユーザーインテントを解釈し、Zoom API を呼び出すか、リッチなメッセージカードで応答します。

推奨フロー:

1. 受信する `bot_notification` イベント.
2. ユーザテキストとチャネルコンテキストを抽出します。
3. LLM(ミーティングのアクション、ヘルプ、ステータス)でインテントを分類します。
4. 安全なバックエンドアクションを実行します(例: create/list ミーティング)。
5. チームチャットに構造化された応答を戻します。

実装の参照:

- [チャットボットセットアップ](chatbot-setup.md)
- [サンプルリポジトリ](../references/samples.md)

---

<details>
<summary>原文を開く</summary>

````text
# LLM Integration

Use an LLM to interpret user intent from Team Chat messages, then call Zoom APIs or respond with rich message cards.

Recommended flow:

1. Receive `bot_notification` event.
2. Extract user text and channel context.
3. Classify intent with your LLM (meeting actions, help, status).
4. Execute safe backend actions (for example, create/list meetings).
5. Send structured response back to Team Chat.

Implementation references:

- [Chatbot Setup](chatbot-setup.md)
- [Sample Repositories](../references/samples.md)
````

</details>
