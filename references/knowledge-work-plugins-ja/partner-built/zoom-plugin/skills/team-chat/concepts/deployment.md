# 展開ガイド(チームチャット/チャットボット)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/concepts/deployment.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/concepts/deployment.md`

# 展開ガイド(チームチャット/チャットボット)

## 基本要件

- Zoom(public HTTPS)でWebhookエンドポイントが到達可能である必要があります。
- リポジトリから秘密を守ってください。
  - `ZOOM_CLIENT_ID`
  - `ZOOM_CLIENT_SECRET`
  - `ZOOM_BOT_JID` (チャットボット)
  - `ZOOM_SECRET_TOKEN` (チャットボット検証)

## 推奨生産セットアップ

- 逆プロキシ(TLS終了)の後ろに実行します。
- 永続店を以下に使用してください。
  - OAuthトークン(TeamチャットAPI)
  - インストール状態(チャットボットAPI)
  - webhooks の idempotency キー (二重処理を空けて下さい)

## ローカルテスト

- トンネルを掘るツールを使用して、HTTPS 上でローカル開発ホストを Webhook テストに公開します。
- 反復中に、制作を中断することなく「開発」アプリと「プロド」アプリをキープします。

---

<details>
<summary>原文を開く</summary>

````text
# Deployment Guide (Team Chat / Chatbot)

## Basic Requirements

- Your webhook endpoint must be reachable by Zoom (public HTTPS).
- Keep secrets out of the repo:
  - `ZOOM_CLIENT_ID`
  - `ZOOM_CLIENT_SECRET`
  - `ZOOM_BOT_JID` (chatbot)
  - `ZOOM_SECRET_TOKEN` (chatbot verification)

## Recommended Production Setup

- Run behind a reverse proxy (TLS termination).
- Use a persistent store for:
  - OAuth tokens (Team Chat API)
  - installation state (Chatbot API)
  - idempotency keys for webhooks (avoid double-processing)

## Local Testing

- Use a tunneling tool to expose your local development host over HTTPS for webhook testing.
- Keep a "dev" app and "prod" app to avoid breaking production while iterating.
````

</details>
