# 環境変数

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/references/environment-variables.md`

# 環境変数

## Webエンベッドランタイム

- `ZVA_API_KEY` : キャンペーンSDKスクリプトの仮想エージェントAPIキー
- `ZVA_ENV` : 展開領域( `us01`または `eu01`)。
- `ZVA_CAMPAIGN_ID` : キャンペーンをプログラム的に切り替える際のオプションキャンペーン識別子。
- `ZVA_ENTRY_ID` : キャンペーンモードが使用されていない場合、オプションのエントリーIDパス。

## ナレッジベース API 自動化

- `ZOOM_ACCOUNT_ID` : サーバー・ツー・サーバー OAuth アプリのアカウント ID
- `ZOOM_CLIENT_ID` : S2S OAuth クライアント ID
- `ZOOM_CLIENT_SECRET` : S2S OAuthクライアントシークレット
- `ZOOM_ACCESS_TOKEN` : 実行時間ベアトークン(ショートライブ)
- `ZVA_KB_ID` : カスタムAPIの同期のためのナレッジベースID。

## 鍵を見つける場所

1. マーケットプレースアプリの認証情報:マーケットプレイスのOAuthアプリ。
2. バーチャルエージェントキャンペーン/エントリー設定:Zoom管理ポータルAI管理。
3. KB ID:AI管理におけるナレッジベース設定

---

<details>
<summary>原文を開く</summary>

````text
# Environment Variables

## Web Embed Runtime

- `ZVA_API_KEY`: Virtual Agent API key for campaign SDK script.
- `ZVA_ENV`: Deployment region (`us01` or `eu01`).
- `ZVA_CAMPAIGN_ID`: Optional campaign identifier when switching campaigns programmatically.
- `ZVA_ENTRY_ID`: Optional entry ID path when campaign mode is not used.

## Knowledge Base API Automation

- `ZOOM_ACCOUNT_ID`: Account ID for Server-to-Server OAuth app.
- `ZOOM_CLIENT_ID`: S2S OAuth client ID.
- `ZOOM_CLIENT_SECRET`: S2S OAuth client secret.
- `ZOOM_ACCESS_TOKEN`: Runtime bearer token (short-lived).
- `ZVA_KB_ID`: Knowledge base ID for custom API sync.

## Where to Find Keys

1. Zoom Marketplace app credentials: OAuth app in Marketplace.
2. Virtual Agent campaign/entry settings: Zoom admin portal AI Management.
3. KB ID: Knowledge Base settings in AI Management.
````

</details>
