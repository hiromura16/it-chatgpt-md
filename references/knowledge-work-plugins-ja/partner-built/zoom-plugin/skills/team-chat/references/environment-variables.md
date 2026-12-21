# Zoomチームチャット環境変数

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/references/environment-variables.md`

# Zoomチームチャット環境変数

## 標準 `.env` キー

| 変数 | 必須 | 用途 | どこからでも見つけられますか |
| --- | --- | --- | --- |
| `ZOOM_CLIENT_ID` | はい | チームチャットアプリ OAuth ID | Zoomマーケットプレイス → チームチャットアプリ → アプリの認証 |
| `ZOOM_CLIENT_SECRET` | はい | OAuthトークン交換 | Zoomマーケットプレイス → チームチャットアプリ → アプリの認証 |
| `ZOOM_REDIRECT_URI` | OAuthコードフロー | インストール/ユース用のコールバックURL | Zoomマーケットプレイス → OAuth リダイレクト/許可リスト |
| `ZOOM_BOT_JID` | チャットボットフロー | ターゲットボット識別子 | セットアップ後のチームチャットアプリ/チャットボット設定 |
| `ZOOM_SECRET_TOKEN` | 推奨 | イベント/webhook 署名検証 | Zoomマーケットプレイス → イベントサブスクリプション -> シークレットトークン |
| `ZOOM_VERIFICATION_TOKEN` | レガシーのみ | 遺産検証パス | Zoomマーケットプレースレガシーフィールド(旧アプリ) |

## Runtime のみの値

- `ZOOM_ACCESS_TOKEN`
- `ZOOM_REFRESH_TOKEN`

## 補足

- 従来の検証トークンに対する秘密トークンの署名検証を優先します。

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Team Chat Environment Variables

## Standard `.env` keys

| Variable | Required | Used for | Where to find |
| --- | --- | --- | --- |
| `ZOOM_CLIENT_ID` | Yes | Team Chat app OAuth identity | Zoom Marketplace -> Team Chat app -> App Credentials |
| `ZOOM_CLIENT_SECRET` | Yes | OAuth token exchange | Zoom Marketplace -> Team Chat app -> App Credentials |
| `ZOOM_REDIRECT_URI` | OAuth code flow | Callback URL for installs/auth | Zoom Marketplace -> OAuth redirect/allow list |
| `ZOOM_BOT_JID` | Chatbot flows | Target bot identifier | Team Chat app/chatbot configuration after setup |
| `ZOOM_SECRET_TOKEN` | Recommended | Event/webhook signature verification | Zoom Marketplace -> Event Subscriptions -> Secret Token |
| `ZOOM_VERIFICATION_TOKEN` | Legacy only | Legacy verification path | Zoom Marketplace legacy fields (older apps) |

## Runtime-only values

- `ZOOM_ACCESS_TOKEN`
- `ZOOM_REFRESH_TOKEN`

## Notes

- Prefer secret-token signature verification over legacy verification token.
````

</details>
