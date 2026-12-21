# スクライブのトランスクリプションパイプライン

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/scribe-transcription-pipeline.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/scribe-transcription-pipeline.md`

# スクライブのトランスクリプションパイプライン

入力が既にファイルまたはストレージオブジェクトであり、出力がトランスクリプトJSONペイロードまたはトランスクリプトファイルであるべきときにAIサービスScribeを使用します。

## スキルチェーン

- プライマリ: [../../scribe/SKILL.md](../../scribe/SKILL.ja.md)
- オプションのストレージ/ダウンロードソース: [../../rest-api/SKILL.md](../../rest-api/SKILL.ja.md)
- オプションのwebhook硬化: [../../webhooks/SKILL.md](../../webhooks/SKILL.ja.md)

## スクライブを使用するとき

用途 `scribe` 用:
- すぐに翻訳するべきアップロードされたファイル
- S3 アーカイブの転写
- エクスポートされたメディアファイルを検索可能なトランスクリプトデータに後処理

ご使用はしないでください。 `scribe` のために:
- ライブインメットメディアストリームの摂取
- ボットスタイルの参加者と生の録音

これらのために、使用して下さい:
- [../../rtms/SKILL.md](../../rtms/SKILL.ja.md) ライブメディアストリームの
- [../../meeting-sdk/linux/SKILL.md](../../meeting-sdk/linux/SKILL.ja.md) 目に見えない会議ボットの対象

## 最小限のフロー

``````text
入出力ファイルまたは保存プレフィックス
  -> ビルドJWTを生成する
  -> 速いモードかバッチ モードを選んで下さい
  -> スクライブリクエストの送信
  -> トランスクリプトJSONまたはバッチジョブの状態を受け取る
  -> パーシスストトランスクリプト出力
``````

## 典型的なバリアント

1. 速いモード
   - ショートファイル
   - 即時対応が必要
   - `POST /aiservices/scribe/transcribe`

2. バッチモード
   - 長い録音か多くのファイル
   - `POST /aiservices/scribe/jobs`
   - ポーリングまたはWebhook通知で監視

3. Zoom録画再転送
   - REST API を使用して、録画ファイルのダウンロードやエクスポートを行います。
   - 自分のトランスクリプト設定のためにScribeにそれらのファイルをフィード

## 一般的な失敗ポイント

- 間違ったクレデンシャルタイプ(JWTと通常のOAuthトークンをビルド)
- RTMS をオフラインでアーカイブする転写
- バッチジョブの有効期限が切れたS3認証
- 生体に代わってJSON解析後に実装されたwebhookシグニチャ検証

---

<details>
<summary>原文を開く</summary>

````text
# Scribe Transcription Pipeline

Use AI Services Scribe when the input is already a file or storage object and the output should be a transcript JSON payload or transcript files.

## Skill Chain

- Primary: [../../scribe/SKILL.md](../../scribe/SKILL.md)
- Optional storage/download source: [../../rest-api/SKILL.md](../../rest-api/SKILL.md)
- Optional webhook hardening: [../../webhooks/SKILL.md](../../webhooks/SKILL.md)

## When to Use Scribe

Use `scribe` for:
- one uploaded file that should be transcribed immediately
- S3 archive transcription in the background
- post-processing exported media files into searchable transcript data

Do not use `scribe` for:
- live in-meeting media stream ingestion
- bot-style participant join and raw recording

For those, use:
- [../../rtms/SKILL.md](../../rtms/SKILL.md) for live media streams
- [../../meeting-sdk/linux/SKILL.md](../../meeting-sdk/linux/SKILL.md) for visible meeting bots

## Minimal Flow

```text
input file or storage prefix
  -> generate Build JWT
  -> choose fast mode or batch mode
  -> submit Scribe request
  -> receive transcript JSON or batch job state
  -> persist transcript output
```

## Typical Variants

1. Fast mode
   - one short file
   - immediate response needed
   - `POST /aiservices/scribe/transcribe`

2. Batch mode
   - long recordings or many files
   - `POST /aiservices/scribe/jobs`
   - monitor with polling or webhook notifications

3. Zoom recording re-transcription
   - use REST API to download or export recording files
   - feed those files into Scribe for your own transcript settings

## Common Failure Points

- wrong credential type (Build JWT vs normal OAuth token)
- choosing RTMS for offline archive transcription
- expired S3 credentials for batch jobs
- webhook signature verification implemented after JSON parsing instead of on raw body
````

</details>
