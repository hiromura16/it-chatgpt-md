# ZoomAIサービス Scribe APIリファレンス

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/scribe/references/api-reference.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/scribe/references/api-reference.md`

# ZoomAIサービス Scribe APIリファレンス

キヤノンのソース:
- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/ai-services/methods/endpoints.json
- ドキュメントの概要: https://developers.zoom.us/docs/ai-services/scribe/
- ベース URL: `https://api.zoom.us/v2`

## エンドポイント在庫

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/aiservices/scribe/transcribe` | スクライブ(同期) | `createFastAsr` |
| POST | `/aiservices/scribe/jobs` | バッチ スクライブ ジョブを提出 | `submitBatchAsr` |
| GET | `/aiservices/scribe/jobs` | リスト バッチジョブ | `listBatchJobs` |
| GET | `/aiservices/scribe/jobs/{jobId}` | バッチジョブステータスの取得 | `getBatchJobStatus` |
| DELETE | `/aiservices/scribe/jobs/{jobId}` | バッチジョブのキャンセル | `cancelBatchJob` |
| GET | `/aiservices/scribe/jobs/{jobId}/files` | リスト バッチジョブファイル | `listBatchJobFiles` |

## リクエスト形状

### `POST /aiservices/scribe/transcribe`

必須トップレベルフィールド:
- `file`
- `config`

共通の構成の分野:
- `language`
- `word_time_offsets`
- `channel_separation`
- `timestamps`
- `output_format`
- `profanity_filter`
- `diarization`

応答のキー:
- `request_id`
- `duration_sec`
- `model`
- `result`

### `POST /aiservices/scribe/jobs`

必須トップレベルフィールド:
- `input`
- `output`
- `config`

入力サブフィールド:
- `mode` (`SINGLE`, `PREFIX`, `MANIFEST`)
- `source` ( `S3` 現行の仕様)
- `uri`
- `manifest`
- `filters.include_globs`
- `filters.exclude_globs`
- `auth.aws.access_key_id`
- `auth.aws.secret_access_key`
- `auth.aws.session_token`

出力サブフィールド:
- `destination`
- `uri`
- `layout` (`SINGLE`, `PREFIX`, `ADJACENT`)
- `auth.aws.*`

サブフィールドの設定:
- `language`
- `word_time_offsets`
- `channel_separation`
- `diarization`
- `profanity_filter`
- `output_format`
- `segmentation_mode`

オプション:
- `reference_id`
- `notifications.webhook_url`
- `notifications.secret`

応答のキー:
- `job_id`
- `state`
- `submitted_at`

### `GET /aiservices/scribe/jobs`

パラメータのクエリ:
- `state`
- `page_size`
- `next_page_token`

応答のキー:
- `jobs`
- `next_page_token`

### `GET /aiservices/scribe/jobs/{jobId}`

パスのparams:
- `jobId`

応答のキー:
- `job_id`
- `state`
- `submitted_at`
- `summary`

### `GET /aiservices/scribe/jobs/{jobId}/files`

パスのparams:
- `jobId`

パラメータのクエリ:
- `page_size`
- `next_page_token`

応答のキー:
- `files`
- `next_page_token`

## 現在の限界とソースで観察された制約

- バッチマニフェスト max: `1000` ファイル URIs.
- `include_globs` 最大の項目: `10`
- `exclude_globs` 最大の項目: `10`
- docsで呼び出されるオーディオ/メディア形式: `WAV` , `MP3` , `M4A` , `MP4` .
- OpenAPI 記述のバッチジョブレート制限ラベル: `LIGHT` .

---

<details>
<summary>原文を開く</summary>

````text
# Zoom AI Services Scribe API Reference

Canonical sources:
- OpenAPI JSON: https://developers.zoom.us/api-hub/ai-services/methods/endpoints.json
- Docs overview: https://developers.zoom.us/docs/ai-services/scribe/
- Base URL: `https://api.zoom.us/v2`

## Endpoint Inventory

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/aiservices/scribe/transcribe` | Scribe (Synchronous) | `createFastAsr` |
| POST | `/aiservices/scribe/jobs` | Submit Batch Scribe Job | `submitBatchAsr` |
| GET | `/aiservices/scribe/jobs` | List Batch Jobs | `listBatchJobs` |
| GET | `/aiservices/scribe/jobs/{jobId}` | Get Batch Job Status | `getBatchJobStatus` |
| DELETE | `/aiservices/scribe/jobs/{jobId}` | Cancel Batch Job | `cancelBatchJob` |
| GET | `/aiservices/scribe/jobs/{jobId}/files` | List Batch Job Files | `listBatchJobFiles` |

## Request Shapes

### `POST /aiservices/scribe/transcribe`

Required top-level fields:
- `file`
- `config`

Common config fields:
- `language`
- `word_time_offsets`
- `channel_separation`
- `timestamps`
- `output_format`
- `profanity_filter`
- `diarization`

Response keys:
- `request_id`
- `duration_sec`
- `model`
- `result`

### `POST /aiservices/scribe/jobs`

Required top-level fields:
- `input`
- `output`
- `config`

Input subfields:
- `mode` (`SINGLE`, `PREFIX`, `MANIFEST`)
- `source` (`S3` in current spec)
- `uri`
- `manifest`
- `filters.include_globs`
- `filters.exclude_globs`
- `auth.aws.access_key_id`
- `auth.aws.secret_access_key`
- `auth.aws.session_token`

Output subfields:
- `destination`
- `uri`
- `layout` (`SINGLE`, `PREFIX`, `ADJACENT`)
- `auth.aws.*`

Config subfields:
- `language`
- `word_time_offsets`
- `channel_separation`
- `diarization`
- `profanity_filter`
- `output_format`
- `segmentation_mode`

Optional:
- `reference_id`
- `notifications.webhook_url`
- `notifications.secret`

Response keys:
- `job_id`
- `state`
- `submitted_at`

### `GET /aiservices/scribe/jobs`

Query params:
- `state`
- `page_size`
- `next_page_token`

Response keys:
- `jobs`
- `next_page_token`

### `GET /aiservices/scribe/jobs/{jobId}`

Path params:
- `jobId`

Response keys:
- `job_id`
- `state`
- `submitted_at`
- `summary`

### `GET /aiservices/scribe/jobs/{jobId}/files`

Path params:
- `jobId`

Query params:
- `page_size`
- `next_page_token`

Response keys:
- `files`
- `next_page_token`

## Current Limits and Constraints Observed in Sources

- Batch manifest max: `1000` file URIs.
- `include_globs` max items: `10`.
- `exclude_globs` max items: `10`.
- Audio/media formats called out in docs: `WAV`, `MP3`, `M4A`, `MP4`.
- Batch job rate limit label in the OpenAPI description: `LIGHT`.
````

</details>
