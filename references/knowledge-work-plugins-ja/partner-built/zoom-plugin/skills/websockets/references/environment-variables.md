# ZoomWebSockets環境変数

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/websockets/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/websockets/references/environment-variables.md`

# ZoomWebSockets環境変数

## 標準 `.env` キー

| 変数 | 必須 | 用途 | どこからでも見つけられますか |
| --- | --- | --- | --- |
| `ZOOM_CLIENT_ID` | はい | WebSocketサブスクリプション用のOAuthアプリのID | Zoomマーケットプレイス → OAuth アプリ -> App Credentials |
| `ZOOM_CLIENT_SECRET` | はい | OAuth アプリシークレット | Zoomマーケットプレイス → OAuth アプリ -> App Credentials |
| `ZOOM_ACCOUNT_ID` | S2S OAuthモード | サービスアプリのアカウントレベルのトークン付与 | Zoomマーケットプレイス -> サーバー・ツー・サーバー OAuth アプリの認証情報 |
| `ZOOM_SUBSCRIPTION_ID` | セットアップ後 | 再接続/再開のための永続サブスクリプション識別子 | サブスクリプションで返されるAPIレスポンスを作成する |

## Runtime のみの値

- `ZOOM_ACCESS_TOKEN`

## 補足

- `ZOOM_SUBSCRIPTION_ID` は Marketplace UI ではなく、サブスクリプション API を呼び出すとアプリが保存されます。

---

<details>
<summary>原文を開く</summary>

````text
# Zoom WebSockets Environment Variables

## Standard `.env` keys

| Variable | Required | Used for | Where to find |
| --- | --- | --- | --- |
| `ZOOM_CLIENT_ID` | Yes | OAuth app identity for WebSocket subscriptions | Zoom Marketplace -> OAuth app -> App Credentials |
| `ZOOM_CLIENT_SECRET` | Yes | OAuth app secret | Zoom Marketplace -> OAuth app -> App Credentials |
| `ZOOM_ACCOUNT_ID` | S2S OAuth mode | Account-level token grant for service apps | Zoom Marketplace -> Server-to-Server OAuth app credentials |
| `ZOOM_SUBSCRIPTION_ID` | After setup | Persisted subscription identifier for reconnect/resume | Returned by subscription create API response |

## Runtime-only values

- `ZOOM_ACCESS_TOKEN`

## Notes

- `ZOOM_SUBSCRIPTION_ID` is not from Marketplace UI; your app stores it after calling the subscription API.
````

</details>
