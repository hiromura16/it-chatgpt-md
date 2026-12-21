# Zoomコンタクトセンター環境変数

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/references/environment-variables.md`

# Zoomコンタクトセンター環境変数

## 標準 `.env` キー

| 変数 | 必須 | 用途 | どこからでも見つけられますか |
| --- | --- | --- | --- |
| `ZOOM_CLIENT_ID` | はい(API/OAuth 統合) | コンタクトセンターAPI用のOAuthアプリID | Zoomマーケットプレイス → OAuth アプリ -> App Credentials |
| `ZOOM_CLIENT_SECRET` | はい(API/OAuth 統合) | OAuthトークン交換 | Zoomマーケットプレイス → OAuth アプリ -> App Credentials |
| `ZOOM_REDIRECT_URI` | ユーザー OAuth フロー | OAuthコールバックURL | Zoomマーケットプレイス → OAuth リダイレクト/許可リスト |
| `ZCC_CHAT_ENTRY_ID` | Web/チャットのエントリーフロー | コンタクトセンターチャットエントリーポイントルーティング | コンタクトセンター管理者→フロー→エントリーポイント |
| `ZCC_VIDEO_ENTRY_ID` | ビデオエンゲージメントの流れ | コンタクトセンタービデオエントリーポイントルーティング | コンタクトセンター管理者→フロー→エントリーポイント |
| `ZCC_ZVA_ENTRY_ID` | オプション(仮想エージェント) | バーチャルエージェントエントリールーティング | コンタクトセンター管理者→フロー→エントリーポイント |
| `ZCC_CAMPAIGN_API_KEY` | キャンペーン/ウェブ埋め込みモード | ウェブ埋め込みキャンペーンの承認 | コンタクトセンター管理者→キャンペーン管理→Webとアプリ内→Webタグを埋め込む |
| `ZCC_WEB_API_KEY` | Web SDK/埋め込みモード | クライアント・サイド・コンタクトセンターが初期化を組み込む | コンタクトセンター管理者→キャンペーン管理→Webとアプリ内→Webタグを埋め込む |
| `ZCC_SCHEDULED_CALLBACK_API_KEY` | スケジュールされたコールバックフロー | コールバックスケジューリング認可 | コンタクトセンターキャンペーン/フローコールバック構成 |

## Runtime のみの値

- `ZOOM_ACCESS_TOKEN`
- コンタクトセンターのランタイムAPIで発行された連絡先/セッションID

## 補足

- コンタクトセンターの実装は、OAuth 認証情報をフロー/キャンペーンキーで混入することが多いです。
- OAuth の秘密とキャンペーンキーをクライアント側のソース制御から保持します。

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Contact Center Environment Variables

## Standard `.env` keys

| Variable | Required | Used for | Where to find |
| --- | --- | --- | --- |
| `ZOOM_CLIENT_ID` | Yes (API/OAuth integrations) | OAuth app identity for Contact Center APIs | Zoom Marketplace -> OAuth app -> App Credentials |
| `ZOOM_CLIENT_SECRET` | Yes (API/OAuth integrations) | OAuth token exchange | Zoom Marketplace -> OAuth app -> App Credentials |
| `ZOOM_REDIRECT_URI` | User OAuth flow | OAuth callback URL | Zoom Marketplace -> OAuth redirect/allow list |
| `ZCC_CHAT_ENTRY_ID` | Web/chat entry flows | Contact Center chat entry point routing | Contact Center Admin -> Flows -> Entry Points |
| `ZCC_VIDEO_ENTRY_ID` | Video engagement flows | Contact Center video entry point routing | Contact Center Admin -> Flows -> Entry Points |
| `ZCC_ZVA_ENTRY_ID` | Optional (Virtual Agent) | Virtual agent entry routing | Contact Center Admin -> Flows -> Entry Points |
| `ZCC_CAMPAIGN_API_KEY` | Campaign/web embed mode | Campaign authorization for web embed | Contact Center Admin -> Campaign Management -> Web and In-App -> Embed Web Tag |
| `ZCC_WEB_API_KEY` | Web SDK/embed mode | Client-side Contact Center embed initialization | Contact Center Admin -> Campaign Management -> Web and In-App -> Embed Web Tag |
| `ZCC_SCHEDULED_CALLBACK_API_KEY` | Scheduled callback flows | Callback scheduling authorization | Contact Center campaign/flow callback configuration |

## Runtime-only values

- `ZOOM_ACCESS_TOKEN`
- Contact/session IDs issued by Contact Center runtime APIs

## Notes

- Contact Center implementations often mix OAuth credentials with flow/campaign keys.
- Keep OAuth secrets and campaign keys out of client-side source control.
````

</details>
