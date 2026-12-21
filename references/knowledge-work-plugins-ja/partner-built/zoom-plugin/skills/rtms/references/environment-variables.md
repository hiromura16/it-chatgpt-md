# ZoomRTMS環境変数

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rtms/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rtms/references/environment-variables.md`

# ZoomRTMS環境変数

## 標準 `.env` キー

| 変数 | 必須 | 用途 | どこからでも見つけられますか |
| --- | --- | --- | --- |
| `ZOOM_CLIENT_ID` | OAuthモード | RTMS サブスクリプション/ユース (ミーティング/ウェビナーモード) | Zoomマーケットプレイス → OAuth アプリの認証 |
| `ZOOM_CLIENT_SECRET` | OAuthモード | RTMS サブスクリプション/ユース (ミーティング/ウェビナーモード) | Zoomマーケットプレイス → OAuth アプリの認証 |
| `ZOOM_ACCOUNT_ID` | S2S OAuthモード | 口座レベルのRTMSトークン付与 | Zoomマーケットプレイス -> サーバー・ツー・サーバー OAuth アプリの認証情報 |
| `ZOOM_VIDEO_SDK_KEY` | ビデオSDK RTMSモード | RTMS とビデオ SDK セッション | Zoomマーケットプレイス → ビデオSDKアプリの資格情報 |
| `ZOOM_VIDEO_SDK_SECRET` | ビデオSDK RTMSモード | ビデオSDKセッションのauth/signing | Zoomマーケットプレイス → ビデオSDKアプリの資格情報 |
| `ZOOM_SECRET_TOKEN` または `WEBHOOK_SECRET_TOKEN` | 行事の有効化 | イベントのシグネチャ認証 | Zoomマーケットプレイス → イベントサブスクリプション -> シークレットトークン |

## 接続調整(オプション)

- `RTMS_CONNECTION_TIMEOUT_MS`
- `RTMS_CONNECTION_MAX_ATTEMPTS`
- `RTMS_CONNECTION_RETRY_DELAY_MS`
- `RTMS_RECONNECT_MAX_ATTEMPTS`
- `RTMS_RECONNECT_BASE_DELAY_MS`
- `RTMS_KEEPALIVE_INTERVAL_MS`
- `RTMS_KEEPALIVE_TIMEOUT_MS`

## 補足

- デプロイごとに1つのクレデンシャルモードを選択します。OAuthまたはVideo SDKの認証情報。

---

<details>
<summary>原文を開く</summary>

````text
# Zoom RTMS Environment Variables

## Standard `.env` keys

| Variable | Required | Used for | Where to find |
| --- | --- | --- | --- |
| `ZOOM_CLIENT_ID` | OAuth mode | RTMS subscription/auth (Meetings/Webinars mode) | Zoom Marketplace -> OAuth app credentials |
| `ZOOM_CLIENT_SECRET` | OAuth mode | RTMS subscription/auth (Meetings/Webinars mode) | Zoom Marketplace -> OAuth app credentials |
| `ZOOM_ACCOUNT_ID` | S2S OAuth mode | Account-level RTMS token grants | Zoom Marketplace -> Server-to-Server OAuth app credentials |
| `ZOOM_VIDEO_SDK_KEY` | Video SDK RTMS mode | RTMS with Video SDK sessions | Zoom Marketplace -> Video SDK app credentials |
| `ZOOM_VIDEO_SDK_SECRET` | Video SDK RTMS mode | Video SDK session auth/signing | Zoom Marketplace -> Video SDK app credentials |
| `ZOOM_SECRET_TOKEN` or `WEBHOOK_SECRET_TOKEN` | Yes when validating events | Event signature verification | Zoom Marketplace -> Event Subscriptions -> Secret Token |

## Connection tuning (optional)

- `RTMS_CONNECTION_TIMEOUT_MS`
- `RTMS_CONNECTION_MAX_ATTEMPTS`
- `RTMS_CONNECTION_RETRY_DELAY_MS`
- `RTMS_RECONNECT_MAX_ATTEMPTS`
- `RTMS_RECONNECT_BASE_DELAY_MS`
- `RTMS_KEEPALIVE_INTERVAL_MS`
- `RTMS_KEEPALIVE_TIMEOUT_MS`

## Notes

- Choose one credential mode per deployment: OAuth or Video SDK credentials.
````

</details>
