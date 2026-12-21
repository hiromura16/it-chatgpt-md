# API リファレンスポインタ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/references/api-reference.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/references/api-reference.md`

# API リファレンスポインタ

このドキュメントは意図的に軽量です。 正規の REST リファレンスを正規のスキーマに優先します。

## チームチャット API (ユーザーレベル)

- 送信メッセージ: `POST /v2/chat/users/me/messages`
- 典型的な必要性:
  - リストチャネル
  - チャネル/DMへのポスト
  - スレッドの応答

## チャットボット API (ボットレベル)

- ボットメッセージを送信する: `POST /v2/im/chat/messages`

## 補足

- 「無効なアクセストークン」エラーが表示された場合、次の手順を確認してください。
  - アプリの種類(一般アプリ OAuth 対 その他)
  - スコープ
  - スコープ変更後のユーザが再構成したかどうか

---

<details>
<summary>原文を開く</summary>

````text
# API Reference Pointers

This doc is intentionally lightweight; prefer the official REST reference for the authoritative schema.

## Team Chat API (user-level)

- Send message: `POST /v2/chat/users/me/messages`
- Typical needs:
  - list channels
  - post to channel / DM
  - thread replies

## Chatbot API (bot-level)

- Send bot message: `POST /v2/im/chat/messages`

## Notes

- If you see "invalid access token" errors, check:
  - app type (General App OAuth vs others)
  - scopes
  - whether the user re-consented after scope changes

````

</details>
