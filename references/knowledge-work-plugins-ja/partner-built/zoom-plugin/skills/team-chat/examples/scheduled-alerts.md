# スケジュールされたアラート(チームチャット)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/examples/scheduled-alerts.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/examples/scheduled-alerts.md`

# スケジュールされたアラート(チームチャット)

## 二つの共通のアプローチ

1. チームチャット API(ユーザーとして):
   - Cron は、ユーザトークンをトリガーし、更新し、メッセージをチャンネルに送信します。
2. チャットボット API (ボットとして):
   - Cron は、ボットトークンをリクエストし、メッセージカードを送信します。

## ピットフォールズ

- プレーンテキストにトークンを保存しないでください。
- cron ジョブが不正確であることを確認してください (重複メッセージがない場合)。

---

<details>
<summary>原文を開く</summary>

````text
# Scheduled Alerts (Team Chat)

## Two Common Approaches

1. Team Chat API (as user):
   - Cron triggers, refresh user token, send message to a channel.
2. Chatbot API (as bot):
   - Cron triggers, request bot token, send message card.

## Pitfalls

- Don’t store tokens in plaintext.
- Ensure your cron job is idempotent (avoid duplicate messages).

````

</details>
