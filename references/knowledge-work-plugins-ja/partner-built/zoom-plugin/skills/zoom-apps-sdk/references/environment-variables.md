# Zoomアプリ SDK 環境変数

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/references/environment-variables.md`

# Zoomアプリ SDK 環境変数

## 標準 `.env` キー

| 変数 | 必須 | 用途 | どこからでも見つけられますか |
| --- | --- | --- | --- |
| `ZOOM_APP_CLIENT_ID` | はい | OAuth とアプリのアイデンティティ | Zoomマーケットプレイス → Zoomアプリ -> アプリの認証 |
| `ZOOM_APP_CLIENT_SECRET` | はい | OAuthトークン交換 | Zoomマーケットプレイス → Zoomアプリ -> アプリの認証 |
| `ZOOM_APP_REDIRECT_URI` | はい | OAuthコールバックURL | Zoomマーケットプレイス -> Zoomアプリ -> OAuth では、リスト/リダイレクト設定が可能 |
| `ZOOM_APP_URL` | 普通 | Zoomクライアントが読み込まれたURL | Zoomマーケットプレイス→Zoomアプリ→基本情報(開発URL/ホームURL) |
| `ZOOM_APP_BASE_URL` | 任意 | 内部ベース URL エイリアス | デプロイされたアプリの原点を設定する |
| `SESSION_SECRET` | 推奨 | セッション署名/暗号化 | 自社の秘密管理者を生成し、管理 |

## Runtime のみの値

- `ZOOM_ACCESS_TOKEN`
- `ZOOM_REFRESH_TOKEN`

OAuth フロー中にこれらを生成します。リポジトリファイルではハードコードしません。

## 補足

- 保存する `ZOOM_APP_CLIENT_SECRET` サーバ側のみ。
- 別々の開発と制作アプリの資格情報を使用します。

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Apps SDK Environment Variables

## Standard `.env` keys

| Variable | Required | Used for | Where to find |
| --- | --- | --- | --- |
| `ZOOM_APP_CLIENT_ID` | Yes | OAuth and app identity | Zoom Marketplace -> your Zoom App -> App Credentials |
| `ZOOM_APP_CLIENT_SECRET` | Yes | OAuth token exchange | Zoom Marketplace -> your Zoom App -> App Credentials |
| `ZOOM_APP_REDIRECT_URI` | Yes | OAuth callback URL | Zoom Marketplace -> your Zoom App -> OAuth allow list / redirect settings |
| `ZOOM_APP_URL` | Usually | URL loaded by Zoom client | Zoom Marketplace -> your Zoom App -> Basic Information (Development URL / Home URL) |
| `ZOOM_APP_BASE_URL` | Optional | Internal base URL alias | Set to your deployed app origin |
| `SESSION_SECRET` | Recommended | Session signing/encryption | Generate and manage in your own secret manager |

## Runtime-only values

- `ZOOM_ACCESS_TOKEN`
- `ZOOM_REFRESH_TOKEN`

Generate these during OAuth flow; do not hardcode them in repo files.

## Notes

- Keep `ZOOM_APP_CLIENT_SECRET` server-side only.
- Use separate development and production app credentials.
````

</details>
