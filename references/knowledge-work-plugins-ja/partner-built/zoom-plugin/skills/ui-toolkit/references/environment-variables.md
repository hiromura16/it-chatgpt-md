# ZoomUIツールキット(ビデオSDK)環境変数

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/ui-toolkit/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/ui-toolkit/references/environment-variables.md`

# ZoomUIツールキット(ビデオSDK)環境変数

## 標準 `.env` キー

| 変数 | 必須 | 用途 | どこからでも見つけられますか |
| --- | --- | --- | --- |
| `ZOOM_VIDEO_SDK_KEY` | はい | トークン生成用のビデオSDK ID | Zoomマーケットプレイス → ビデオSDKアプリ -> アプリ認証 |
| `ZOOM_VIDEO_SDK_SECRET` | はい | サーバー側トークン/署名生成 | Zoomマーケットプレイス → ビデオSDKアプリ -> アプリ認証 |
| `ZOOM_UI_TOOLKIT_BASE_URL` | 任意 | トークンサービスで使用されるアプリベースURL | デプロイされたアプリの原点を設定する |

## Runtime のみの値

- `VIDEO_SDK_JWT`

サーバ側を生成し、ショートライブトークンをブラウザに返します。

## 補足

- UI Toolkitは、ビデオSDKのauthに依存します。`ZOOM_VIDEO_SDK_SECRET`をクライアントから守ってください。

---

<details>
<summary>原文を開く</summary>

````text
# Zoom UI Toolkit (Video SDK) Environment Variables

## Standard `.env` keys

| Variable | Required | Used for | Where to find |
| --- | --- | --- | --- |
| `ZOOM_VIDEO_SDK_KEY` | Yes | Video SDK identity for token generation | Zoom Marketplace -> Video SDK app -> App Credentials |
| `ZOOM_VIDEO_SDK_SECRET` | Yes | Server-side token/signature generation | Zoom Marketplace -> Video SDK app -> App Credentials |
| `ZOOM_UI_TOOLKIT_BASE_URL` | Optional | App base URL used by your token service | Set to your deployed app origin |

## Runtime-only values

- `VIDEO_SDK_JWT`

Generate server-side and return short-lived tokens to the browser.

## Notes

- UI Toolkit depends on Video SDK auth; keep `ZOOM_VIDEO_SDK_SECRET` off the client.
````

</details>
