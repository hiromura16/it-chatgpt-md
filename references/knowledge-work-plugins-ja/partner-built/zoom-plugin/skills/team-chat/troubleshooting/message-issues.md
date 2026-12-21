# メッセージの問題

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/troubleshooting/message-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/troubleshooting/message-issues.md`

# メッセージの問題

## 送信しないメッセージ

- 正しい API を使用していることを確認してください。
  - Teamチャット API は、ユーザー OAuth トークンを使用する
  - Chatbot API はボットトークン + `robot_jid` を使用します。

## カード レンダリングしない

- 既知のよい例に対してカードJSONペイロードを検証します。
- 最小限のカードにシンプル化し、コンポーネントを増分に追加します。

---

<details>
<summary>原文を開く</summary>

````text
# Message Issues

## Messages Not Sending

- Confirm you're using the correct API:
  - Team Chat API uses user OAuth token
  - Chatbot API uses bot token + `robot_jid`

## Card Not Rendering

- Validate the card JSON payload against known-good examples.
- Simplify to a minimal card and add components incrementally.

````

</details>
