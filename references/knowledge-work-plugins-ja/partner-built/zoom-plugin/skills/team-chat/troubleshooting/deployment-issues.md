# 展開課題

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/troubleshooting/deployment-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/troubleshooting/deployment-issues.md`

# 展開課題

## ローカルで機能する, 問題の失敗

- DNS/HTTPS の誤設定
- 環境から発信された発信をブロック
- 行方不明 env vars / 秘密
- 実行時に読み込まれたファイル(`team-chat-api/.env`と`chatbot-api/.env`のような分割設定)

## クイックプロッドチェックリスト

- トークンエンドポイントの確認は `https://zoom.us/oauth/token`
- ユーザ認証 URL がユーザの OAuth 認可 URL を確認する `https://zoom.us/oauth/authorize`
- 現在のUIルートを確認します。 `/team-chat/user-demo` と `/team-chat/bot-demo`
- 逆プロキシの転送を確認します。 `/team-chat/api/*` 正しく

## Webhooks タイムアウト

- 迅速な対応と長時間の作業を非同期ジョブに移行します。

---

<details>
<summary>原文を開く</summary>

````text
# Deployment Issues

## Works Locally, Fails in Prod

- DNS/HTTPS misconfiguration
- blocked outbound calls from your environment
- missing env vars / secrets
- wrong env file loaded at runtime (for split setups like `team-chat-api/.env` and `chatbot-api/.env`)

## Quick Prod Checklist

- Confirm token endpoint is `https://zoom.us/oauth/token`
- Confirm user OAuth authorize URL is `https://zoom.us/oauth/authorize`
- Confirm current UI routes are `/team-chat/user-demo` and `/team-chat/bot-demo`
- Confirm reverse proxy forwards `/team-chat/api/*` correctly

## Webhooks Time Out

- Respond fast and move long-running work to async jobs.
````

</details>
