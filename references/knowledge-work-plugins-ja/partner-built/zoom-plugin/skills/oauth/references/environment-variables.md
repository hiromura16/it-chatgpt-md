# OAuth 環境変数のZoom

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/oauth/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/oauth/references/environment-variables.md`

# OAuth 環境変数のZoom

## 標準 `.env` キー

| 変数 | 必須 | 用途 | どこからでも見つけられますか |
| --- | --- | --- | --- |
| `ZOOM_CLIENT_ID` | はい | OAuthクライアントのアイデンティティ | Zoomマーケットプレイス → OAuth アプリ -> App Credentials |
| `ZOOM_CLIENT_SECRET` | はい | OAuthクライアントシークレット | Zoomマーケットプレイス → OAuth アプリ -> App Credentials |
| `ZOOM_REDIRECT_URI` | ユーザーレベルの OAuth | 認証コードコールバック | Zoomマーケットプレイス → OAuth リダイレクト/許可リスト |
| `ZOOM_ACCOUNT_ID` | S2S OAuthの特長 | 口座レベルのトークン付与 | Zoomマーケットプレイス -> サーバー・ツー・サーバー OAuth アプリの認証情報 |

## Runtime のみの値

- `ZOOM_AUTH_CODE`
- `ZOOM_ACCESS_TOKEN`
- `ZOOM_REFRESH_TOKEN`

これらをランタイムで生成し、安全なストレージに保つ。

## 補足

- 利用者の同意が要求されないS2S OAuthを使用する。
- Zoomユーザの代りに行動するとき、Authorization Code フローを使用します。

---

<details>
<summary>原文を開く</summary>

````text
# Zoom OAuth Environment Variables

## Standard `.env` keys

| Variable | Required | Used for | Where to find |
| --- | --- | --- | --- |
| `ZOOM_CLIENT_ID` | Yes | OAuth client identity | Zoom Marketplace -> OAuth app -> App Credentials |
| `ZOOM_CLIENT_SECRET` | Yes | OAuth client secret | Zoom Marketplace -> OAuth app -> App Credentials |
| `ZOOM_REDIRECT_URI` | User-level OAuth | Authorization code callback | Zoom Marketplace -> OAuth redirect/allow list |
| `ZOOM_ACCOUNT_ID` | S2S OAuth | Account-level token grant | Zoom Marketplace -> Server-to-Server OAuth app credentials |

## Runtime-only values

- `ZOOM_AUTH_CODE`
- `ZOOM_ACCESS_TOKEN`
- `ZOOM_REFRESH_TOKEN`

Generate these at runtime and keep in secure storage.

## Notes

- Use S2S OAuth where user consent is not required.
- Use Authorization Code flow when acting on behalf of a Zoom user.
````

</details>
