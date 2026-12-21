# ZoomAIサービスAPI

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/ai-services.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/ai-services.md`

# ZoomAIサービスAPI

AIサービス/Scribe の認証エンドポイント在庫。このファイルは、この製品領域の公式のZoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/ai-services/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 製品のスキル: [../../scribe/SKILL.md](../../scribe/SKILL.ja.md)
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- 現在のOpenAPI表面はScribe-focusedです。
- Auth は、ほとんどの REST API 製品領域における標準 OAuth 中心パスと異なる Build-platform JWT を使用します。
- エンドポイントの検出と在庫をこのファイルで使用してください。ワークフロー、Webhook、およびモード選択ガイダンスの`scribe`スキルを使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 6 |
| パステンプレート | 4 |
| 投稿ナビゲーション | 1 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| スクライブ | 6 |

## タグによるエンドポイント

### スクライブ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/aiservices/scribe/jobs` | リスト バッチジョブ | `listBatchJobs` |
| POST | `/aiservices/scribe/jobs` | バッチ スクライブ ジョブを提出 | `submitBatchAsr` |
| GET | `/aiservices/scribe/jobs/{jobId}` | バッチジョブステータスの取得 | `getBatchJobStatus` |
| DELETE | `/aiservices/scribe/jobs/{jobId}` | バッチジョブのキャンセル | `cancelBatchJob` |
| GET | `/aiservices/scribe/jobs/{jobId}/files` | リスト バッチジョブファイル | `listBatchJobFiles` |
| POST | `/aiservices/scribe/transcribe` | スクライブ(同期) | `createFastAsr` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom AI Services API

Authoritative endpoint inventory for AI Services / Scribe. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/ai-services/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Product skill: [../../scribe/SKILL.md](../../scribe/SKILL.md)
- Authentication details: [authentication.md](authentication.md)

## Notes

- Current OpenAPI surface is Scribe-focused.
- Auth uses Build-platform JWT, which differs from the standard OAuth-centric paths in most REST API product areas.
- Use this file for endpoint discovery and inventory. Use the `scribe` skill for workflow, webhook, and mode-selection guidance.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 6 |
| Path templates | 4 |
| Tags | 1 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Scribe | 6 |

## Endpoints by Tag

### Scribe

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/aiservices/scribe/jobs` | List Batch Jobs | `listBatchJobs` |
| POST | `/aiservices/scribe/jobs` | Submit Batch Scribe Job | `submitBatchAsr` |
| GET | `/aiservices/scribe/jobs/{jobId}` | Get Batch Job Status | `getBatchJobStatus` |
| DELETE | `/aiservices/scribe/jobs/{jobId}` | Cancel Batch Job | `cancelBatchJob` |
| GET | `/aiservices/scribe/jobs/{jobId}/files` | List Batch Job Files | `listBatchJobFiles` |
| POST | `/aiservices/scribe/transcribe` | Scribe (Synchronous) | `createFastAsr` |
````

</details>
