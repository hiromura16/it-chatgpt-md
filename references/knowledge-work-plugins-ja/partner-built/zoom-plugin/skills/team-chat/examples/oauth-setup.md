# OAuth セットアップ (Team Chat API)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/examples/oauth-setup.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/examples/oauth-setup.md`

# OAuth セットアップ (Team Chat API)

以下は**チームチャット API**(ユーザーレベルのアクション)です。

## 用意するもの

- アプリの種類: **一般的なアプリ(OAuth)**
- リモート URL: アプリのコールバック URL
- スコープ(典型的な):
  - `chat_message:write`
  - `chat_channel:read`

## フローの概要

1. ユーザをリダイレクトしてURLを認証する。
2. リダイレクトURLで`code`を受け取る。
3. 取引銀行 `code` のための `access_token` + `refresh_token` .
4. トークンをユーザごとに保存します。
5. 有効期限が切れるときにアクセストークンをリフレッシュします。

## アプリ内Webフローパターン(推奨)

ブラウザのデモでは、手動でのコピー/ペーストミスを避けるために、アプリ内のフロー全体を維持します。

1. ユーザーが**Zoomユーザーを接続**をクリックする。
2. バックエンドは生成された URL の URL ( `https://zoom.us/oauth/authorize` ) を生成します。 `state` .
3. ブラウザをリダイレクトして、同意画面をZoomします。
4. コールバックのルートは`state`と`code`を`https://zoom.us/oauth/token`で検証します。
5. コールバックページは、アプリストレージ(デモ用: localStorage、プロダクション向け: server session/DB)でトークンを保存し、アプリに戻ってリダイレクトします。

## トークン交換(サーバー側)

プセudo-code(ノードスタイル):

``````text
// ポスト https://zoom.us/oauth/token
// grant_type = authorization_code &code=...& redirect_uri =...
// 認可:基本ベース64(client_id : client_secret)
``````

## よくあるエラー

- `Invalid redirect` : コード交換とマーケットプレースの設定間でURLの不一致をリダイレクトします。
- `Invalid access token, does not contain scopes` : アプリやユーザのスコープが変更後に再構成されていない範囲を欠落しました。

## とりあえず

- `send-message.md` ユーザトークンを持たせてメッセージを投稿する
- `token-management.md` 更新戦略のため。

---

<details>
<summary>原文を開く</summary>

````text
# OAuth Setup (Team Chat API)

This is for the **Team Chat API** (user-level actions).

## What You Need

- App type: **General App (OAuth)**
- Redirect URL: your app's callback URL
- Scopes (typical):
  - `chat_message:write`
  - `chat_channel:read`

## Flow Summary

1. Redirect user to Zoom authorize URL.
2. Receive `code` at your redirect URL.
3. Exchange `code` for `access_token` + `refresh_token`.
4. Store tokens per-user.
5. Refresh the access token when it expires.

## In-App Web Flow Pattern (Recommended)

For browser demos, keep the whole flow in your app to avoid manual copy/paste mistakes:

1. User clicks **Connect Zoom User** in your UI.
2. Backend returns authorize URL (`https://zoom.us/oauth/authorize`) with a generated `state`.
3. Redirect browser to Zoom consent screen.
4. Callback route validates `state` and exchanges `code` at `https://zoom.us/oauth/token`.
5. Callback page stores token in app storage (for demo: localStorage, for production: server session/DB) and redirects back to app.

## Token Exchange (Server Side)

Pseudo-code (Node style):

```js
// POST https://zoom.us/oauth/token
// grant_type=authorization_code&code=...&redirect_uri=...
// Authorization: Basic base64(client_id:client_secret)
```

## Common Errors

- `Invalid redirect`: redirect URL mismatch between code exchange and Marketplace config.
- `Invalid access token, does not contain scopes`: missing scopes on the app or user didn't re-consent after scope change.

## Next

- `send-message.md` to post a message once you have a user token.
- `token-management.md` for refresh strategy.
````

</details>
