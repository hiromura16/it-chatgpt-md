# サンプル検証

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/scribe/references/samples-validation.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/scribe/references/samples-validation.md`

# サンプル検証

検証対象:
- https://github.com/zoom/scribe-quickstart/
- ドキュメントの公式ページ `docs/ai-services/`
- AIサービス OpenAPI 在庫 `api-hub/ai-services/methods/endpoints.json`
- Zoomブログのコンテキスト:
  - `introducing-zoom-ai-services`
  - `voice-insights-modernize-customer-support-with-scribe`

## 正式なクイックスタートが確認する

- Node/Express プロキシアーキテクチャは、有効な実装モデルです。
- ドキュメントはJSON例を示すにもかかわらず、サーバー上でマルチパートのアップロード処理として高速モードをプロキシできます。
- バッチモードは、AWSの認証情報をリクエストペイロードに注入します。
- Webhook 検証は、HMAC-SHA256 と `sha256=` 接頭辞で `x-zm-signature` + `x-zm-request-timestamp` を使用します。
- クイックスタートは、`ZOOM_API_KEY`/`ZOOM_API_SECRET`のネーミングを使用します。

## サンプルから便利な実装の詳細

- `multer` 小さな高速モードのデモにはメモリストレージが十分です。
- バッチヘルパーのルートは、自然に以下のように表現されます。
  - `POST /batch/jobs`
  - `GET /batch/jobs`
  - `GET /batch/jobs/:jobId`
  - `GET /batch/jobs/:jobId/files`
  - `DELETE /batch/jobs/:jobId`
- 1つを保つことは実用的です `generateJWT()` ヘルパーを保ち、要求ごとのベアラートークンを注入します。

## 洞窟サンプルから

- Node `>=24` は、多くのデプロイ環境よりも厳しいものだと仮定します。その制約が変更されていないコピーする前に、ランタイムを検証してください。
- 環境注入されたAWS認証情報を使用します。 生産パイプラインは、事前署名されたURLや、STSのショート ライブ認証のみを好む場合があります。
- サンプルは、ジョブのリトライポリシー、耐久性のあるキュー、またはトランスクリプトストレージの完全な生産基準ではなく、アプリのデモです。

## ブログ投稿を追加する

- それらは最も価値のある下流の使用例を補強します:
  - ポストコールの要約
  - チケットの充実
  - コンプライアンス/監査ログ
  - サーチ可能なアーカイブ
  - 顧客サポートQAワークフロー
- シナリオのフラミングには有用ですが、Authoritative API の表面文書として使用できません。
- エンドポイントとリクエストの形状決定を、AI サービス ドキュメントや API Hub 在庫に固定し、ブログのワーディングではなく、要求の形状の決定を保ちましょう。

---

<details>
<summary>原文を開く</summary>

````text
# Samples Validation

Validated against:
- https://github.com/zoom/scribe-quickstart/
- official docs pages under `docs/ai-services/`
- AI Services OpenAPI inventory at `api-hub/ai-services/methods/endpoints.json`
- Zoom blog context:
  - `introducing-zoom-ai-services`
  - `voice-insights-modernize-customer-support-with-scribe`

## What the official quickstart confirms

- Node/Express proxy architecture is a valid implementation model.
- Fast mode can be proxied as multipart upload handling on your server even though the docs show JSON examples.
- Batch mode commonly injects AWS credentials into request payloads.
- Webhook verification uses `x-zm-signature` + `x-zm-request-timestamp` with HMAC-SHA256 and `sha256=` prefix.
- The quickstart uses `ZOOM_API_KEY` / `ZOOM_API_SECRET` naming.

## Useful implementation details from the sample

- `multer` memory storage is enough for a small fast-mode demo.
- Batch helper routes are naturally expressed as:
  - `POST /batch/jobs`
  - `GET /batch/jobs`
  - `GET /batch/jobs/:jobId`
  - `GET /batch/jobs/:jobId/files`
  - `DELETE /batch/jobs/:jobId`
- It is practical to keep one `generateJWT()` helper and inject the bearer token per request.

## Caveats from the sample

- It assumes Node `>=24`, which is stricter than many deployment environments actually need. Verify your runtime before copying that constraint unchanged.
- It uses environment-injected AWS credentials. Production pipelines may prefer pre-signed URLs or short-lived STS credentials only.
- The sample is an app demo, not a complete production reference for job retry policy, durable queues, or transcript storage.

## What the blog posts add

- They reinforce the highest-value downstream use cases:
  - post-call summaries
  - ticket enrichment
  - compliance/audit logging
  - searchable archives
  - customer-support QA workflows
- They are useful for scenario framing, but not as authoritative API surface documentation.
- Keep endpoint and request-shape decisions anchored to the AI Services docs and API Hub inventory, not the blog wording.
````

</details>
