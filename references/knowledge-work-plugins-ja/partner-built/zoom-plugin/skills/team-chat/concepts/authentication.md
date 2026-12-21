# 認証フロー(チームチャットとチャットボット)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/concepts/authentication.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/concepts/authentication.md`

# 認証フロー(チームチャットとチャットボット)

Zoomチームチャットの統合は、一般的に2つのユースモデルのいずれかを使用します。

## チームチャット API (ユーザーレベル)

ユーザとしてメッセージ/アクションを表示したい場合に**ユーザー OAuth (認証コード)**を使用します。

- 典型的なエンドポイント:
  - 送信メッセージ(ユーザーとして): `POST /v2/chat/users/me/messages`
- 典型的な規模:
  - `chat_message:write`
  - `chat_channel:read`(チャンネルリスト用)

## チャットボット API (ボットレベル)

ボットとして表示するメッセージ/アクションをしたい場合に**クライアントの資格情報**を使用します。

- 典型的なエンドポイント:
  - ボットメッセージを送信する: `POST /v2/im/chat/messages`
- 典型的な「スコープ」:
  - `imchat:bot`(アプリ上でチャットボット機能を有効にすることで追加)

## 決定チェックリスト

- チャンネル「ボットとして」に投稿し、slashコマンドのインタラクションを処理する必要がある場合: use **チャットボット API** .
- 「ユーザーとして」を投稿する必要がある場合(そしてユーザーのチャンネルのメンバーシップを尊重します):**チームチャット API**を使用します。

## 注意点

- **サーバー・ツー・サーバー OAuth** Zoomチームチャットボット機能には適していません。
- チームチャット API 呼び出しは、適切なスコープでユーザートークンを必要とします。 「無効なアクセストークン」エラーは、ほぼ常にスコープや間違ったアプリタイプが欠落しています。
- OAuth URL の分割は、簡単にミックスできます。
  - 作者ステップ: `https://zoom.us/oauth/authorize`
  - トークンステップ(すべての助成金タイプ): `https://zoom.us/oauth/token`
- ブラウザのデモでは、OAuth がアプリ内エンドツーエンド (state check -> callback -> code exchange -> token store) でコピー/ペーストミスを回避します。

---

<details>
<summary>原文を開く</summary>

````text
# Authentication Flows (Team Chat vs Chatbot)

Zoom Team Chat integrations commonly use one of two auth models:

## Team Chat API (user-level)

Use **User OAuth (authorization code)** when you want messages/actions to appear as a user.

- Typical endpoints:
  - Send message (as the user): `POST /v2/chat/users/me/messages`
- Typical scopes:
  - `chat_message:write`
  - `chat_channel:read` (for listing channels)

## Chatbot API (bot-level)

Use **client credentials** when you want messages/actions to appear as a bot.

- Typical endpoint:
  - Send bot message: `POST /v2/im/chat/messages`
- Typical “scope”:
  - `imchat:bot` (added by enabling Chatbot feature on the app)

## Decision Checklist

- If you need to post to a channel “as a bot” and handle slash command interactions: use **Chatbot API**.
- If you need to post “as the user” (and respect the user’s channel membership): use **Team Chat API**.

## Common Pitfalls

- **Server-to-Server OAuth** is not a fit for Zoom Team Chat chatbot features.
- Team Chat API calls require a user token with the right scopes; “invalid access token” errors are almost always missing scopes or wrong app type.
- OAuth URL split is easy to mix up:
  - authorize step: `https://zoom.us/oauth/authorize`
  - token step (all grant types): `https://zoom.us/oauth/token`
- In browser demos, complete OAuth end-to-end in app (state verify -> callback -> code exchange -> token store) to avoid copy/paste mistakes.
````

</details>
