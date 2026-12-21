# チームチャットを開始

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/get-started.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/get-started.md`

# チームチャットを開始

これはZoom Teamチャットの統合のための高速なパスです。

## ステップ1:統合タイプを最初に選ぶ

- **ユーザタイプ** (チームチャットAPI)
  - Auth: `authorization_code` (ユーザ OAuth)
  - エンドポイントファミリー: `/v2/chat/users/...`
  - ユーザとしてメッセージが表示される

- **ボットタイプ** (チャットボットAPI)
  - 著者: `client_credentials`
  - エンドポイントファミリー: `/v2/im/chat/messages`
  - ボットとしてメッセージが表示されます

この決定が間違っている場合は、 auth/scopes/endpoints はすべての不一致になります。

## ステップ2:アプリ+認証情報を設定する

1. Zoomマーケットプレイスで**一般的なアプリ(OAuth)**を作成します。
2. スコープと機能の設定を設定します。
3. app config から認証情報を取得:
   - `ZOOM_CLIENT_ID`
   - `ZOOM_CLIENT_SECRET`
   - `ZOOM_BOT_JID` (ボットタイプ)
   - `ZOOM_ACCOUNT_ID`(ボット式ユースケース)

参照: `concepts/environment-setup.md`

## ステップ3A:ユーザータイプ(チームチャットAPI)

1. OAuth コードフローの実装
2. コールセンター `POST /v2/chat/users/me/messages` ベアートークンを使って。
3. OAuth エンドポイントを正しく使用:
   - 作者: `https://zoom.us/oauth/authorize`
   - トークン交換: `https://zoom.us/oauth/token`

参照:
- `examples/oauth-setup.md`
- `examples/send-message.md`

## ステップ3B:ボットタイプ(チャットボットAPI)

1. トークンを`grant_type=client_credentials`から取得します。
2. コールセンター `POST /v2/im/chat/messages` .
3. インタラクティブなイベントに webhook エンドポイントを追加します。
4. 利用条件 `https://zoom.us/oauth/token` のための `client_credentials` トークンリクエスト。

参照:
- `examples/chatbot-setup.md`
- `concepts/webhooks.md`
- `references/message-cards.md`

## ステップ4:最小煙テストで検証

- ユーザタイプ: 1 つのプレーンテキスト チャネル メッセージを送信します。
- ボットタイプ: 1 つの文のボット メッセージを送信します。

次に、高度な機能(buttons/forms/slashコマンド)を追加します。

---

<details>
<summary>原文を開く</summary>

````text
# Team Chat Get Started

This is the fast path for Zoom Team Chat integrations.

## Step 1: Pick Integration Type First

- **User type** (Team Chat API)
  - Auth: `authorization_code` (User OAuth)
  - Endpoint family: `/v2/chat/users/...`
  - Messages appear as user

- **Bot type** (Chatbot API)
  - Auth: `client_credentials`
  - Endpoint family: `/v2/im/chat/messages`
  - Messages appear as bot

If this decision is wrong, auth/scopes/endpoints will all mismatch.

## Step 2: Set Up App + Credentials

1. Create **General App (OAuth)** in Zoom Marketplace.
2. Configure scopes and feature settings.
3. Gather credentials from app config:
   - `ZOOM_CLIENT_ID`
   - `ZOOM_CLIENT_SECRET`
   - `ZOOM_BOT_JID` (bot type)
   - `ZOOM_ACCOUNT_ID` (bot type use cases)

See: `concepts/environment-setup.md`

## Step 3A: User Type (Team Chat API)

1. Implement OAuth code flow.
2. Call `POST /v2/chat/users/me/messages` with bearer token.
3. Use OAuth endpoints correctly:
   - authorize: `https://zoom.us/oauth/authorize`
   - token exchange: `https://zoom.us/oauth/token`

See:
- `examples/oauth-setup.md`
- `examples/send-message.md`

## Step 3B: Bot Type (Chatbot API)

1. Get token via `grant_type=client_credentials`.
2. Call `POST /v2/im/chat/messages`.
3. Add webhook endpoint for interactive events.
4. Use `https://zoom.us/oauth/token` for `client_credentials` token requests.

See:
- `examples/chatbot-setup.md`
- `concepts/webhooks.md`
- `references/message-cards.md`

## Step 4: Validate with a Minimal Smoke Test

- User type: send one plain text channel message.
- Bot type: send one plain text bot message.

Then add advanced features (buttons/forms/slash commands).
````

</details>
