# 十字プロダクト環境変数(Hub)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/references/environment-variables.md`

# 十字プロダクト環境変数(Hub)

正規化マップとしてこのファイルを使用します。製品固有の詳細は各製品のスキルリファレンスで保存されます。

## 共通 `.env` キー

| 変数 | 典型的なプロダクト | どこからでも見つけられますか |
| --- | --- | --- |
| `ZOOM_CLIENT_ID` | OAuth、REST API、チームチャット、WebSocket、RTMS(OAuthモード)、コンタクトセンターAPI | Zoomマーケットプレイス → アプリ -> アプリの認証 |
| `ZOOM_CLIENT_SECRET` | OAuth、REST API、チームチャット、WebSocket、RTMS(OAuthモード)、コンタクトセンターAPI | Zoomマーケットプレイス → アプリ -> アプリの認証 |
| `ZOOM_ACCOUNT_ID` | Server-to-Server OAuth フロー | Zoomマーケットプレイス -> サーバー・ツー・サーバー OAuth アプリの認証情報 |
| `ZOOM_REDIRECT_URI` | ユーザーレベルの OAuth アプリ | Zoomマーケットプレイス → OAuth リダイレクト/許可リスト |
| `ZOOM_WEBHOOK_SECRET` / `WEBHOOK_SECRET_TOKEN` | Webhooksとイベント検証 | Zoomマーケットプレイス → イベントサブスクリプション -> シークレットトークン |
| `ZOOM_SDK_KEY` / `ZOOM_SDK_SECRET` | SDKやSDKベースの製品 | Zoomマーケットプレイス → SDKアプリの認証 |
| `ZOOM_VIDEO_SDK_KEY` / `ZOOM_VIDEO_SDK_SECRET` | ビデオSDKとUIツールキット | Zoomマーケットプレイス → ビデオSDKアプリの資格情報 |
| `PROBE_JS_URL` / `PROBE_WASM_URL` | プローブSDK | アプリケーション/CDN は、プローブ SDK アセット (またはバンドル出力パス) をホストしました。 |
| `PROBE_DOMAIN` / `PROBE_CONNECT_TIMEOUT_MS` | プローブSDK | 製品ポリシー+プローブSDK診断設定 |

## 製品参考文献

- [../../zoom-apps-sdk/references/environment-variables.md](../../zoom-apps-sdk/references/environment-variables.md)
- [../../cobrowse-sdk/references/environment-variables.md](../../cobrowse-sdk/references/environment-variables.md)
- [../../meeting-sdk/references/environment-variables.md](../../meeting-sdk/references/environment-variables.md)
- [../../oauth/references/environment-variables.md](../../oauth/references/environment-variables.md)
- [../../rest-api/references/environment-variables.md](../../rest-api/references/environment-variables.md)
- [../../rtms/references/environment-variables.md](../../rtms/references/environment-variables.md)
- [../../team-chat/references/environment-variables.md](../../team-chat/references/environment-variables.md)
- [../../ui-toolkit/references/environment-variables.md](../../ui-toolkit/references/environment-variables.md)
- [../../video-sdk/references/environment-variables.md](../../video-sdk/references/environment-variables.md)
- [../../webhooks/references/environment-variables.md](../../webhooks/references/environment-variables.md)
- [../../websockets/references/environment-variables.md](../../websockets/references/environment-variables.md)
- [../../contact-center/references/environment-variables.md](../../contact-center/references/environment-variables.md)
- [../../phone/references/environment-variables.md](../../phone/references/environment-variables.md)
- [../../probe-sdk/references/environment-variables.md](../../probe-sdk/references/environment-variables.md)

## プローブSDKノート

- プローブSDKコア診断は、ZoomOAuth/Marketplace認証を必要としません。

---

<details>
<summary>原文を開く</summary>

````text
# Cross-Product Environment Variables (Hub)

Use this file as a normalization map. Product-specific details are maintained in each product skill reference.

## Common `.env` keys

| Variable | Typical products | Where to find |
| --- | --- | --- |
| `ZOOM_CLIENT_ID` | OAuth, REST API, Team Chat, WebSockets, RTMS (OAuth mode), Contact Center APIs | Zoom Marketplace -> your app -> App Credentials |
| `ZOOM_CLIENT_SECRET` | OAuth, REST API, Team Chat, WebSockets, RTMS (OAuth mode), Contact Center APIs | Zoom Marketplace -> your app -> App Credentials |
| `ZOOM_ACCOUNT_ID` | Server-to-Server OAuth flows | Zoom Marketplace -> Server-to-Server OAuth app credentials |
| `ZOOM_REDIRECT_URI` | User-level OAuth apps | Zoom Marketplace -> OAuth redirect/allow list |
| `ZOOM_WEBHOOK_SECRET` / `WEBHOOK_SECRET_TOKEN` | Webhooks and event validation | Zoom Marketplace -> Event Subscriptions -> Secret Token |
| `ZOOM_SDK_KEY` / `ZOOM_SDK_SECRET` | Meeting SDK or SDK-based products | Zoom Marketplace -> SDK app credentials |
| `ZOOM_VIDEO_SDK_KEY` / `ZOOM_VIDEO_SDK_SECRET` | Video SDK and UI Toolkit | Zoom Marketplace -> Video SDK app credentials |
| `PROBE_JS_URL` / `PROBE_WASM_URL` | Probe SDK | Your app/CDN hosted Probe SDK assets (or bundler output paths) |
| `PROBE_DOMAIN` / `PROBE_CONNECT_TIMEOUT_MS` | Probe SDK | Product policy + Probe SDK diagnostics configuration |

## Product references

- [../../zoom-apps-sdk/references/environment-variables.md](../../zoom-apps-sdk/references/environment-variables.md)
- [../../cobrowse-sdk/references/environment-variables.md](../../cobrowse-sdk/references/environment-variables.md)
- [../../meeting-sdk/references/environment-variables.md](../../meeting-sdk/references/environment-variables.md)
- [../../oauth/references/environment-variables.md](../../oauth/references/environment-variables.md)
- [../../rest-api/references/environment-variables.md](../../rest-api/references/environment-variables.md)
- [../../rtms/references/environment-variables.md](../../rtms/references/environment-variables.md)
- [../../team-chat/references/environment-variables.md](../../team-chat/references/environment-variables.md)
- [../../ui-toolkit/references/environment-variables.md](../../ui-toolkit/references/environment-variables.md)
- [../../video-sdk/references/environment-variables.md](../../video-sdk/references/environment-variables.md)
- [../../webhooks/references/environment-variables.md](../../webhooks/references/environment-variables.md)
- [../../websockets/references/environment-variables.md](../../websockets/references/environment-variables.md)
- [../../contact-center/references/environment-variables.md](../../contact-center/references/environment-variables.md)
- [../../phone/references/environment-variables.md](../../phone/references/environment-variables.md)
- [../../probe-sdk/references/environment-variables.md](../../probe-sdk/references/environment-variables.md)

## Probe SDK note

- Probe SDK core diagnostics do not require Zoom OAuth/Marketplace credentials.
````

</details>
