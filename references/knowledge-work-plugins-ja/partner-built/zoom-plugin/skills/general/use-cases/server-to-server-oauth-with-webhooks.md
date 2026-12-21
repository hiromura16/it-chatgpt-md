# Webhooks による Server-to-Server OAuth (Common Enterprise Pattern)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/server-to-server-oauth-with-webhooks.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/server-to-server-oauth-with-webhooks.md`

# Webhooks による Server-to-Server OAuth (Common Enterprise Pattern)

このパターンは、高周波フォーラムクラスターで常に表示します。

- 「サーバーからサーバへ OAuth を webhook で使うことはできますか?
- 「Webhookリクエストを検証するにはどうすればよいですか?
- 「自動化する方法」 meeting/user/report アカウント全体での操作は?

## 必要なスキル

| 注文注文 | スキル | 目的 |
|------:|------|---------|
| 1 | **zoom-rest-api** | S2Sトークンを使用してサーバー側API呼び出しを行います |
| 2 | **zoom-oauth** | S2Sアクセストークンを正しくミント化 ( `account_credentials` ) |
| 3 | **zoom-webhooks** | イベントを受信し、URL の検証を処理します。署名の確認 |

## 建築設計

1. バックエンドは、S2Sアクセストークンを定期的にリクエストします。
2. バックエンドはREST APIエンドポイントを呼び出して、リソースを作成/更新します。
3. Zoomはイベント( meeting/webinar/recording/etc )のWebhookエンドポイントを呼び出します。
4. Webhookハンドラは、認証性を検証し、非同期作業を行ないます。

## 主クラリファイ

- **Webhooks は S2S トークンを「使用」しません** . Webhooks はエンドポイントにプッシュされ、webhook のシークレット/署名による検証されます。
- REST API 呼び出しと Webhook のインジェクションは、認証面を分離します。

## 堅い条件

- パブリック HTTPS webhook エンドポイント
- ハンドル `endpoint.url_validation`
- 署名要求の確認(および/またはZoom検証ガイダンスに従う)
- 回答 `200` 迅速に対応。重大処理非同期的に行う

## リンク集

- `../../rest-api/concepts/authentication-flows.md`
- `../../rest-api/examples/webhook-server.md`
- `../../webhooks/references/verification.md`
- `../references/automatic-skill-chaining-rest-webhooks.md`
- `../references/meeting-webhooks-oauth-refresh-orchestration.md`
- `../references/distributed-meeting-fallback-architecture.md`

---

<details>
<summary>原文を開く</summary>

````text
# Server-to-Server OAuth With Webhooks (Common Enterprise Pattern)

This pattern shows up constantly in high-frequency forum clusters:

- "Can I use Server-to-Server OAuth with webhooks?"
- "How do I validate webhook requests?"
- "How do I automate meeting/user/report operations across the account?"

## Skills Needed

| Order | Skill | Purpose |
|------:|------|---------|
| 1 | **zoom-rest-api** | Make server-side API calls using S2S tokens |
| 2 | **zoom-oauth** | Correctly mint S2S access tokens (`account_credentials`) |
| 3 | **zoom-webhooks** | Receive events, handle URL validation, verify signatures |

## Architecture

1. Your backend periodically requests an S2S access token.
2. Your backend calls REST API endpoints to create/update resources.
3. Zoom calls your webhook endpoint for events (meeting/webinar/recording/etc).
4. Your webhook handler verifies authenticity and enqueues async work.

## Key Clarifications

- **Webhooks do not "use" your S2S token**. Webhooks are pushed to your endpoint and verified via webhook secrets/signatures.
- REST API calls and webhook ingestion are separate authentication planes.

## Hard Requirements

- Public HTTPS webhook endpoint
- Handle `endpoint.url_validation`
- Verify request signatures (and/or follow Zoom verification guidance)
- Respond `200` quickly; do heavy processing asynchronously

## Links

- `../../rest-api/concepts/authentication-flows.md`
- `../../rest-api/examples/webhook-server.md`
- `../../webhooks/references/verification.md`
- `../references/automatic-skill-chaining-rest-webhooks.md`
- `../references/meeting-webhooks-oauth-refresh-orchestration.md`
- `../references/distributed-meeting-fallback-architecture.md`
````

</details>
