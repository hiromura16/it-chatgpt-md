# ファーストメッセージ(Team Chat API)を送信します。

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/examples/send-message.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/examples/send-message.md`

# ファーストメッセージ(Team Chat API)を送信します。

は、 **チームチャット API** (認証されたユーザに送信されるメッセージ)

## エンドポイント

`POST https://api.zoom.us/v2/chat/users/me/messages`

## 最小ペイロード

``````text
{
  "message": "Hello from my integration",
  "to_channel": "CHANNEL_ID"
}
``````

## 注意点

- `to_channel` ユーザーがアクセスできるチャネルでなければなりません。
- 正しいスコープを使用する:
  - `chat_message:write`

---

<details>
<summary>原文を開く</summary>

````text
# Send Your First Message (Team Chat API)

This is for **Team Chat API** (messages sent as the authenticated user).

## Endpoint

`POST https://api.zoom.us/v2/chat/users/me/messages`

## Minimal Payload

```json
{
  "message": "Hello from my integration",
  "to_channel": "CHANNEL_ID"
}
```

## Common Pitfalls

- `to_channel` must be a channel the user can access.
- Use the correct scopes:
  - `chat_message:write`

````

</details>
