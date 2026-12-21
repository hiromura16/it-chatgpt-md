# ZoomREST API環境変数

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/environment-variables.md`

# ZoomREST API環境変数

## 標準 `.env` キー

| 変数 | 必須 | 用途 | どこからでも見つけられますか |
| --- | --- | --- | --- |
| `ZOOM_CLIENT_ID` | はい | APIアクセス用のOAuthアプリID | Zoomマーケットプレイス → OAuth アプリ -> App Credentials |
| `ZOOM_CLIENT_SECRET` | はい | OAuth アプリシークレット | Zoomマーケットプレイス → OAuth アプリ -> App Credentials |
| `ZOOM_ACCOUNT_ID` | S2S OAuthモード | 口座トークン付与 | Zoomマーケットプレイス -> サーバー・ツー・サーバー OAuth アプリの認証情報 |
| `ZOOM_REDIRECT_URI` | ユーザー OAuth モード | 認証コールバックURL | Zoomマーケットプレイス → OAuth リダイレクト/許可リスト |
| `ZOOM_WEBHOOK_SECRET` | イベントの受取の場合 | Webhookイベントのシグネチャ検証 | Zoomマーケットプレイス → イベントサブスクリプション -> シークレットトークン |

## Runtime のみの値

- `ZOOM_ACCESS_TOKEN`
- `ZOOM_REFRESH_TOKEN`

## 補足

- サーバー・ツー・サーバー サービス統合には `ZOOM_ACCOUNT_ID` を使用します。
- ユーザーレベルの統合には、認証コードフローと`ZOOM_REDIRECT_URI`が必要です。

---

<details>
<summary>原文を開く</summary>

````text
# Zoom REST API Environment Variables

## Standard `.env` keys

| Variable | Required | Used for | Where to find |
| --- | --- | --- | --- |
| `ZOOM_CLIENT_ID` | Yes | OAuth app identity for API access | Zoom Marketplace -> OAuth app -> App Credentials |
| `ZOOM_CLIENT_SECRET` | Yes | OAuth app secret | Zoom Marketplace -> OAuth app -> App Credentials |
| `ZOOM_ACCOUNT_ID` | S2S OAuth mode | Account token grant | Zoom Marketplace -> Server-to-Server OAuth app credentials |
| `ZOOM_REDIRECT_URI` | User OAuth mode | Authorization callback URL | Zoom Marketplace -> OAuth redirect/allow list |
| `ZOOM_WEBHOOK_SECRET` | If receiving events | Signature validation for webhook events | Zoom Marketplace -> Event Subscriptions -> Secret Token |

## Runtime-only values

- `ZOOM_ACCESS_TOKEN`
- `ZOOM_REFRESH_TOKEN`

## Notes

- Use `ZOOM_ACCOUNT_ID` for server-to-server service integrations.
- User-level integrations require authorization code flow and `ZOOM_REDIRECT_URI`.
````

</details>
