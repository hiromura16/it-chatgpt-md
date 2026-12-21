# Zoom電話環境変数

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/phone/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/phone/references/environment-variables.md`

# Zoom電話環境変数

## 標準 `.env` キー

| 変数 | 必須 | 用途 | どこからでも見つけられますか |
| --- | --- | --- | --- |
| `ZOOM_CLIENT_ID` | はい | OAuth の電話 API 用のアプリ ID | Zoomマーケットプレイス → 一般 OAuth アプリ → アプリ認証 |
| `ZOOM_CLIENT_SECRET` | はい | OAuthトークン交換 | Zoomマーケットプレイス → 一般 OAuth アプリ → アプリ認証 |
| `ZOOM_REDIRECT_URI` | はい(ユーザー OAuth) | OAuthコールバックURL | Zoomマーケットプレイス → OAuth リダイレクト/許可リスト |
| `ZOOM_ACCOUNT_ID` | オプション(S2Sパターン) | 口座レベルのサービス統合 | Zoomマーケットプレイス -> サーバー・ツー・サーバー OAuth アプリの認証情報 |
| `ZOOM_WEBHOOK_SECRET` または `WEBHOOK_SECRET_TOKEN` | 推奨 | Webhook の署名検証 | Zoomマーケットプレイス → 特徴 -> イベントサブスクリプション → シークレットトークン |
| `ZOOM_PHONE_SMART_EMBED_URL` | 任意 | スマートエンベッドiframe URLオーバーライド | Zoom電話スマートエンベッドドドキュメント( `applications.zoom.us`パス) |
| `ZOOM_PHONE_SMART_EMBED_ORIGIN` | 推奨 | 投稿を許可するメッセージの起源 | 設定する `https://applications.zoom.us` |

## 共通のランタイム キー

- `NEXTAUTH_URL` (NextAuth を使用した場合)
- `NEXTAUTH_SECRET` (NextAuth を使用した場合)
- `PORT`
- `NODE_ENV`

## 補足

- OAuth はサーバー側だけを秘密にします。
- Smart Embed は、マーケットプレイスアプリの設定で設定されています。`.env` ではありません。
- スコープを変更した後にアプリを再承認します。

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Phone Environment Variables

## Standard `.env` keys

| Variable | Required | Used for | Where to find |
| --- | --- | --- | --- |
| `ZOOM_CLIENT_ID` | Yes | OAuth app identity for Phone APIs | Zoom Marketplace -> General OAuth app -> App Credentials |
| `ZOOM_CLIENT_SECRET` | Yes | OAuth token exchange | Zoom Marketplace -> General OAuth app -> App Credentials |
| `ZOOM_REDIRECT_URI` | Yes (user OAuth) | OAuth callback URL | Zoom Marketplace -> OAuth redirect/allow list |
| `ZOOM_ACCOUNT_ID` | Optional (S2S patterns) | Account-level service integrations | Zoom Marketplace -> Server-to-Server OAuth app credentials |
| `ZOOM_WEBHOOK_SECRET` or `WEBHOOK_SECRET_TOKEN` | Recommended | Webhook signature verification | Zoom Marketplace -> Features -> Event Subscriptions -> Secret Token |
| `ZOOM_PHONE_SMART_EMBED_URL` | Optional | Smart Embed iframe URL override | Zoom Phone Smart Embed docs (`applications.zoom.us` path) |
| `ZOOM_PHONE_SMART_EMBED_ORIGIN` | Recommended | Allowed postMessage origin | Set to `https://applications.zoom.us` |

## Common runtime keys

- `NEXTAUTH_URL` (if using NextAuth)
- `NEXTAUTH_SECRET` (if using NextAuth)
- `PORT`
- `NODE_ENV`

## Notes

- Keep OAuth secrets server-side only.
- Smart Embed approved domains are configured in Marketplace app settings, not in `.env`.
- Re-authorize app after changing scopes.
````

</details>
