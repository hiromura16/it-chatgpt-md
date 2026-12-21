# マルチステップワークフロー(チャットボットAPI)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/examples/multi-step-workflows.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/examples/multi-step-workflows.md`

# マルチステップワークフロー(チャットボットAPI)

## パターン

1. ボタンでカードを送信します(ステップ1)。
2. クリックすると、保存状態を更新し、2枚のカードで応答します。
3. 完了まで繰り返します。

## ピットフォールズ

- 一度以上はWebhooksが配信できます。イベントIDで重複して利用することができます。
- ログにPIIを保存しないでください。

---

<details>
<summary>原文を開く</summary>

````text
# Multi-Step Workflows (Chatbot API)

## Pattern

1. Send a card with buttons (step 1).
2. On click, update stored state and respond with step 2 card.
3. Repeat until completion.

## Pitfalls

- Webhooks can be delivered more than once; de-dupe by event ID if available.
- Avoid storing PII in logs.

````

</details>
