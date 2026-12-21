# 文字起こし

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/scribe/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/scribe/SKILL.md`

## 定義情報

- 登録名　`scribe`
- 用途　「Zoom AI Services Scribe のリファレンススキル。アップロードされたメディアや保存したメディアを扱うときに、トランスクリプションワークフローにルーティングした後、ビルドプラットフォーム JWT auth、高速モードの転写、バッチジョブ、またはトランスクリプトパイプライン設計」
- 利用者による呼び出し　`false`
呼び出しの例
  - 説明する
  - 「サービス説明」
  - 「Zoomレック」
  - 「音声ファイルをトランジスト」
  - 「ビデオファイルをトランジスト」
  - 「バッチ転写」
  - 「高速モードの転写」
  - 「ビルドプラットフォームjwt」


# ZoomAIサービスScribe

ZoomAIサービスに関する背景参照:
- 同期単一ファイル転送 (1 `POST /aiservices/scribe/transcribe`)
- 非同期バッチジョブ() `/aiservices/scribe/jobs*` )
- ブラウザのマイクは、繰り返し短いファイルアップロードを介して擬似ストリーミング
- webhook 主導のバッチステータス更新
- ビルドプラットフォーム JWT 生成とクレデンシャル処理

公式の文書:
- https://developers.zoom.us/docs/ai-services/
- https://developers.zoom.us/docs/ai-services/scribe/
- https://developers.zoom.us/docs/api/ai-services/
- https://developers.zoom.us/api-hub/ai-services/methods/endpoints.json
- クイックスタートサンプル: https://github.com/zoom/scribe-quickstart/

## ルーティングガードレール

- ユーザが**テキストに転送された媒体をアップロードまたは保存**が必要な場合は、まずここからルートをルートします。
- ユーザーがファイルベースアップロード/バッチジョブなしで**ライブミーティングメディア**が必要な場合は、[../rtms/SKILL.md](../rtms/SKILL.ja.md)にルートします。
- ユーザーがAIサービスパスで**REST API の在庫をZoom**する必要がある場合、チェーン[../rest-api/SKILL.md](../rest-api/SKILL.ja.md)。
- ユーザが webhook 署名パターンや一般的な HMAC 受信機の硬化を必要とする場合、オプションでチェーン [../webhooks/SKILL.md](../webhooks/SKILL.ja.md) .

## クイックリンク

1. [concepts/auth-and-processing-modes.md](concepts/auth-and-processing-modes.md)
2. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
3. [examples/fast-mode-node.md](examples/fast-mode-node.md)
4. [examples/batch-webhook-pipeline.md](examples/batch-webhook-pipeline.md)
5. [references/api-reference.md](references/api-reference.md)
6. [references/environment-variables.md](references/environment-variables.md)
7. [references/samples-validation.md](references/samples-validation.md)
8. [references/versioning-and-drift.md](references/versioning-and-drift.md)
9. [troubleshooting/common-drift-and-breaks.md](troubleshooting/common-drift-and-breaks.md)
10. [RUNBOOK.md](RUNBOOK.md)

## コアワークフロー

1. ビルドプラットフォームの認証情報を取得し、HS256 JWT を生成します。
2. 保存したアーカイブ/大きなセットの**速いモード**または**バッチモード**を選択します。
3. 転写リクエストを提出してください。
4. バッチジョブ、投票ジョブ/ファイルの状態、またはWebhook通知を受信します。
5. パーシスストと後工程のトランスクリプトJSON。

## ホスト高速モードガードレール

- 正式な高速モード API の制限は `100 MB` と `2 hours` ですが、ホストされているブラウザフローは、上流応答が返される前にタイムアウトできます。
- 現行の-sample 観測:
  - 約17.2 MB MP4完成 `26s`
  - 〜38.6 MB MP4 完了 約 `26-37s`
  - 〜59.2 MB MP4 完成しました `32-34s` バックエンド
  - 一部 ~59.2 MB ブラウザーのリクエストは、フロントエンドとしてはまだ `504` バックエンドログが後で表示されている間 `200`
- フロントエンド `504` を、ブラウザ/エッジタイムアウトレースとしてバックエンド `200` に扱います。自動転写失敗ではありません。
- ホストされた UI の場合、ブラウザーをフルアップストリームの応答のために開くのではなく、高速モード用の非同期リクエスト/ポーリング ラッパーを好む。
- より大きいか予測可能な媒体のために、ファイルが正式な高速モードのサイズの限界内のまだあるときでさえバッチ モードを好みます。

## ブラウザマイクパターン

- `scribe` ドキュメントのリアルタイムストリーミング API 表面を露出しません。
- ブラウザのマイク体験が必要な場合は、擬似ストリーミングを使用します。
  1. 短いチャンクでマイクオーディオをキャプチャ
  2. 同期高速モードラッパーを介して各チャンクをアップロード
  3. 完成のための投票
  4. 順序でチャンクのトランスクリプトを付加します
- 推奨開始の10年:
  - チャンクサイズ: `5 seconds`
  - 許容範囲: `5-10 seconds`
  - 機内チャンクリクエスト: `2-3`
- これは、増分トランスクリプトの更新のための実用的なUIパターンです。, 代替ではありません `rtms` .
- 推奨生産アーキテクチャではなく、フォールバックのデモパターンとしてこれを扱う。
- 繰り返しアップロードのオーバーヘッド、チャンク・境界ドリフト、ブラウザコーデック/コンテナの分散性、およびトランスクリプトのステッチの複雑さを追加します。
- 実際のライブストリームの摂取、低遅延の連続メディア、またはサーバープッシュ メディア輸送を要求する場合、代わりに[../rtms/SKILL.md](../rtms/SKILL.ja.md)にルートします。

## エンドポイント 表面

| モード | メソッド | パス | 利用条件 |
|------|--------|------|-----|
| 速いです | `POST` | `/aiservices/scribe/transcribe` | 同期1つのファイルのためのトランスクリプション |
| バッチ | `POST` | `/aiservices/scribe/jobs` | 非同期バッチジョブを提出 |
| バッチ | `GET` | `/aiservices/scribe/jobs` | ジョブリスト |
| バッチ | `GET` | `/aiservices/scribe/jobs/{jobId}` | ジョブの要約/状態を調べる |
| バッチ | `DELETE` | `/aiservices/scribe/jobs/{jobId}` | キュード/処理ジョブのキャンセル |
| バッチ | `GET` | `/aiservices/scribe/jobs/{jobId}/files` | ファイルのパーファイル結果の特定 |

## 高レベルシナリオ

- ユーザが1つの録音をアップロードした後にオンデマンドクリップの転写。
- 保存されたS3コールアーカイブのバッチ変換。
- データベース/検索インデックスにトランスクリプトを記述するWebhook 主導の ETL パイプライン。
- Zoom管理録画の転写を、自分の記憶にエクスポートした後に再送信してください。
- タイムスタンプ、チャネルの分離、スピーカーのヒントが必要なオフラインのコンプライアンスまたはQAワークフロー。

## チェーン

- 保存されたZoom録画-> [../rest-api/SKILL.md](../rest-api/SKILL.ja.md) + `scribe`
- Webhook 検証硬化 → [../webhooks/SKILL.md](../webhooks/SKILL.ja.md)
- リアルタイムのライブトランスクリプト/メディア -> [../rtms/SKILL.md](../rtms/SKILL.ja.md)
- クロ製品ルーティング -> [../general/SKILL.md](../general/SKILL.ja.md)

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: scribe
description: "Reference skill for Zoom AI Services Scribe. Use after routing to a transcription workflow when handling uploaded or stored media, Build-platform JWT auth, fast mode transcription, batch jobs, or transcript pipeline design."
user-invocable: false
triggers:
  - "scribe"
  - "ai services scribe"
  - "zoom scribe"
  - "transcribe audio file"
  - "transcribe video file"
  - "batch transcription"
  - "fast mode transcription"
  - "build platform jwt"
---

# Zoom AI Services Scribe

Background reference for Zoom AI Services Scribe across:
- synchronous single-file transcription (`POST /aiservices/scribe/transcribe`)
- asynchronous batch jobs (`/aiservices/scribe/jobs*`)
- browser microphone pseudo-streaming via repeated short file uploads
- webhook-driven batch status updates
- Build-platform JWT generation and credential handling

Official docs:
- https://developers.zoom.us/docs/ai-services/
- https://developers.zoom.us/docs/ai-services/scribe/
- https://developers.zoom.us/docs/api/ai-services/
- https://developers.zoom.us/api-hub/ai-services/methods/endpoints.json
- Quickstart sample: https://github.com/zoom/scribe-quickstart/

## Routing Guardrail

- If the user needs **uploaded or stored media transcribed into text**, route here first.
- If the user needs **live meeting media** without file-based upload/batch jobs, route to [../rtms/SKILL.md](../rtms/SKILL.md).
- If the user needs **Zoom REST API inventory** for AI Services paths, chain [../rest-api/SKILL.md](../rest-api/SKILL.md).
- If the user needs webhook signature patterns or generic HMAC receiver hardening, optionally chain [../webhooks/SKILL.md](../webhooks/SKILL.md).

## Quick Links

1. [concepts/auth-and-processing-modes.md](concepts/auth-and-processing-modes.md)
2. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
3. [examples/fast-mode-node.md](examples/fast-mode-node.md)
4. [examples/batch-webhook-pipeline.md](examples/batch-webhook-pipeline.md)
5. [references/api-reference.md](references/api-reference.md)
6. [references/environment-variables.md](references/environment-variables.md)
7. [references/samples-validation.md](references/samples-validation.md)
8. [references/versioning-and-drift.md](references/versioning-and-drift.md)
9. [troubleshooting/common-drift-and-breaks.md](troubleshooting/common-drift-and-breaks.md)
10. [RUNBOOK.md](RUNBOOK.md)

## Core Workflow

1. Get Build-platform credentials and generate an HS256 JWT.
2. Choose **fast mode** for one short file or **batch mode** for stored archives / large sets.
3. Submit the transcription request.
4. For batch jobs, poll job/file status or receive webhook notifications.
5. Persist and post-process transcript JSON.

## Hosted Fast-Mode Guardrail

- The formal fast-mode API limits are `100 MB` and `2 hours`, but hosted browser flows can still time out before the upstream response returns.
- Current deployed-sample observations:
  - ~17.2 MB MP4 completed in about `26s`
  - ~38.6 MB MP4 completed in about `26-37s`
  - ~59.2 MB MP4 completed in about `32-34s` on the backend
  - some ~59.2 MB browser requests still surfaced as frontend `504` while backend logs later showed `200`
- Treat frontend `504` plus backend `200` as a browser/edge timeout race, not an automatic transcription failure.
- For hosted UIs, prefer an async request/polling wrapper for fast mode instead of holding the browser open for the full upstream response.
- For larger or less predictable media, prefer batch mode even when the file is still within the formal fast-mode size limit.

## Browser Microphone Pattern

- `scribe` does not expose a documented real-time streaming API surface.
- If you want a browser microphone experience, use pseudo-streaming:
  1. capture microphone audio in short chunks
  2. upload each chunk through the async fast-mode wrapper
  3. poll for completion
  4. append chunk transcripts in sequence
- Recommended starting cadence:
  - chunk size: `5 seconds`
  - acceptable range: `5-10 seconds`
  - in-flight chunk requests: `2-3`
- This is a practical UI pattern for incremental transcript updates, not a substitute for `rtms`.
- Treat this as a fallback demo pattern, not the preferred production architecture.
- It adds repeated upload overhead, chunk-boundary drift, browser codec/container variability, and transcript stitching complexity.
- If the user asks for actual live stream ingestion, low-latency continuous media, or server-push media transport, route to [../rtms/SKILL.md](../rtms/SKILL.md) instead.

## Endpoint Surface

| Mode | Method | Path | Use |
|------|--------|------|-----|
| Fast | `POST` | `/aiservices/scribe/transcribe` | Synchronous transcription for one file |
| Batch | `POST` | `/aiservices/scribe/jobs` | Submit asynchronous batch job |
| Batch | `GET` | `/aiservices/scribe/jobs` | List jobs |
| Batch | `GET` | `/aiservices/scribe/jobs/{jobId}` | Inspect job summary/state |
| Batch | `DELETE` | `/aiservices/scribe/jobs/{jobId}` | Cancel queued/processing job |
| Batch | `GET` | `/aiservices/scribe/jobs/{jobId}/files` | Inspect per-file results |

## High-Level Scenarios

- On-demand clip transcription after a user uploads one recording.
- Batch transcription of stored S3 call archives.
- Webhook-driven ETL pipeline that writes transcripts to your database/search index.
- Re-transcription of Zoom-managed recordings after exporting them to your own storage.
- Offline compliance or QA workflows that need timestamps, channel separation, and speaker hints.

## Chaining

- Stored Zoom recordings -> [../rest-api/SKILL.md](../rest-api/SKILL.md) + `scribe`
- Webhook verification hardening -> [../webhooks/SKILL.md](../webhooks/SKILL.md)
- Real-time live transcript/media -> [../rtms/SKILL.md](../rtms/SKILL.md)
- Cross-product routing -> [../general/SKILL.md](../general/SKILL.md)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
