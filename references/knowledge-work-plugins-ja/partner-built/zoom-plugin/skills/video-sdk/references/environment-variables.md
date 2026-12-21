# ZoomビデオSDK環境変数

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/references/environment-variables.md`

# ZoomビデオSDK環境変数

## 標準 `.env` キー

| 変数 | 必須 | 用途 | どこからでも見つけられますか |
| --- | --- | --- | --- |
| `ZOOM_VIDEO_SDK_KEY` | はい | ビデオSDKアプリのID | Zoomマーケットプレイス → ビデオSDKアプリ -> アプリ認証 |
| `ZOOM_VIDEO_SDK_SECRET` | はい(サーバーのみ) | ビデオSDKトークン/署名生成 | Zoomマーケットプレイス → ビデオSDKアプリ -> アプリ認証 |
| `VIDEO_SDK_TOKEN_ENDPOINT` | はい | クライアントがショートライブビデオSDKトークンを取得するために呼び出すURL | バックエンドのデプロイメントの設定 |
| `VIDEO_SDK_BASE_URL` | 任意 | アプリケーションのバックエンドのベースURL | デプロイされた環境に設定 |
| `VIDEO_SDK_SESSION_NAME` | 実行時間 | セッション/トピック識別子 | アプリワークフローで作成した |
| `VIDEO_SDK_USER_NAME` | 実行時間 | セッションの名称を表示 | App ユーザープロファイル/コンテキスト |

## Runtime のみの値

- `VIDEO_SDK_TOKEN` / `VIDEO_SDK_JWT` (短縮、生成されたサーバー側)

## 補足

- 一部の古いサンプルの使用 `ZOOM_SDK_KEY` / `ZOOM_SDK_SECRET`;明示的な `ZOOM_VIDEO_SDK_*`名を好む。
- プラットフォーム固有のバリアント:
  - [Androidのエンブ vars](../android/references/environment-variables.md)
  - [iOSのエンブ vars](../ios/references/environment-variables.md)
  - [macOS env vars の使い方](../macos/references/environment-variables.md)
  - [Unity env vars の使い方](../unity/references/environment-variables.md)

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Video SDK Environment Variables

## Standard `.env` keys

| Variable | Required | Used for | Where to find |
| --- | --- | --- | --- |
| `ZOOM_VIDEO_SDK_KEY` | Yes | Video SDK app identity | Zoom Marketplace -> Video SDK app -> App Credentials |
| `ZOOM_VIDEO_SDK_SECRET` | Yes (server only) | Video SDK token/signature generation | Zoom Marketplace -> Video SDK app -> App Credentials |
| `VIDEO_SDK_TOKEN_ENDPOINT` | Yes | URL your clients call to fetch short-lived Video SDK token | Your backend deployment config |
| `VIDEO_SDK_BASE_URL` | Optional | Base URL for your app backend | Set to your deployed environment |
| `VIDEO_SDK_SESSION_NAME` | Runtime | Session/topic identifier | Created by your app workflow |
| `VIDEO_SDK_USER_NAME` | Runtime | Display name in session | App user profile/context |

## Runtime-only values

- `VIDEO_SDK_TOKEN` / `VIDEO_SDK_JWT` (short-lived; generated server-side)

## Notes

- Some older samples use `ZOOM_SDK_KEY`/`ZOOM_SDK_SECRET`; prefer explicit `ZOOM_VIDEO_SDK_*` names.
- Platform-specific variants:
  - [Android env vars](../android/references/environment-variables.md)
  - [iOS env vars](../ios/references/environment-variables.md)
  - [macOS env vars](../macos/references/environment-variables.md)
  - [Unity env vars](../unity/references/environment-variables.md)
````

</details>
