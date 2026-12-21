# スコープ参照(共通)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/references/scopes.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/references/scopes.md`

# スコープ参照(共通)

## チームチャット API

共通のスコープには以下のものが含まれます:

- `chat_message:write`
- `chat_channel:read`

## チャットボット API

Chatbot 機能は、ボット認証情報を使用します。典型的なセットアップには、機能を有効にし、ボットトークンを使用する機能が含まれています。

## ピットフォール

マーケットプレイスでスコープを追加した後、ユーザーはそれらを付与するために再承認する必要があります。

---

<details>
<summary>原文を開く</summary>

````text
# Scopes Reference (Common)

## Team Chat API

Common scopes include:

- `chat_message:write`
- `chat_channel:read`

## Chatbot API

The Chatbot feature uses bot credentials; typical setup includes enabling the feature and using the bot token.

## Pitfall

After adding scopes in Marketplace, users often need to reauthorize to grant them.

````

</details>
