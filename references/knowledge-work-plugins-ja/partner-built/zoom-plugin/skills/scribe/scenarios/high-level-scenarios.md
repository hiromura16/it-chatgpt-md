# 高レベルシナリオ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/scribe/scenarios/high-level-scenarios.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/scribe/scenarios/high-level-scenarios.md`

# 高レベルシナリオ

## シナリオ1:オンデマンドアップロードの転写

ユーザーが1つのファイルをアップロードし、すぐにトランスクリプトを期待するときに高速モードを使用します。

流れ:
1. ブラウザーは、バックエンドにファイルをアップロードします。
2. バックエンドはビルドJWTを生成します。
3. バックエンドコール `POST /aiservices/scribe/transcribe`
4. バックエンドは、トランスクリプトJSONを呼び出し者に返します。

共通の下流の使用:
- ポストコールの要約
- チケットの充実
- 検索可能なクリップライブラリ
- 内部レビューまたは手渡メモ

## シナリオ2:S3アーカイブの転写をバッチ

既にS3に住んでいるアーカイブやメディアライブラリを呼び出すときにバッチモードを使用します。

流れ:
1. バッチリクエストを入力プレフィックスと出力プレフィックスでビルドします。
2. 提出する `POST /aiservices/scribe/jobs` .
3. webhook または polling で状態を追跡します。
4. 読み込みます `/jobs/{jobId}/files` ファイルの成功/失敗のため.
5. 出力を検索、分析、またはストレージに誘導します。

共通の下流の使用:
- コンプライアンスと監査のロギング
- 検索可能なウェビナーまたはポッドキャストのアーカイブ
- バルクトランスクリプトのバックフィル
- QAのスコアリング入力

## シナリオ3:Zoom録画エクスポート+再配信

独自のトランスクリプト設定でZoom録画を再処理する必要がある場合に使用します。

スキルチェーン:
- `zoom-rest-api` 取得/ダウンロード録画
- `scribe` 輸出メディアの転写

典型的な理由:
- あなた自身の保持/調査のパイプラインを必要として下さい
- Zoom管理のデフォルトよりも異なるトランスクリプト設定が必要です
- 自分の要約やタグ付けフローで録画を豊かにしたい

## シナリオ4:コンプライアンス/QA処理

監査、QAスコアリング、またはアーカイブ検索のためにトランスクリプトがオフラインで生成する必要がある場合は、バッチモードを使用します。

プレッダー:
- `word_time_offsets=true` 審査官が正確な抜粋を必要とする場合
- `channel_separation=true` ステレオコール録画用
- webhook + 大量の同期ポーリングではなくキューの摂取

## シナリオ5:顧客サポートボイスツーインサイトパイプライン

サポートコール録音が、生のトランスクリプトテキストで停止する代わりに、運用分析をフィードする必要がある場合に使用します。

流れ:
1. ストレージやミーティングアセットのエクスポートからコール録音を促します。
2. と説明する `scribe` .
3. トランスクリプトを、スピーカー/タイミングメタデータに保存します。
4. 独自のパイプラインで、下流の感情、キーワード、エスカレーション、またはQAロジックを実行します。

ガードレール:
- トランスクリプションに重点を置いた `scribe`
- トランスクリプト生成後のダウンストリームサービスにおける感情解析、キーワード検出、またはスコアリング

## シナリオ6:ブラウザマイクの解釈トランスクリプト

ウェブページがマイクの音声をキャプチャし、RTMS に切り替えることなく、数秒ごとにトランスクリプトの更新を表示するときに使用します。

流れ:
1. ブラウザはマイクオーディオをキャプチャします `MediaRecorder` .
2. ブラウザは1つのチャンクを全てフラッシュします `5 seconds` .
3. バックエンドは、非同期ラッパーを介して通常の高速モードアップロードとして各チャンクを受け入れます。
4. リクエストIDでフロントエンドの投票を行い、注文時にトランスクリプトのチャンクを付加します。

ガードレール:
- これは、繰り返しファイルアップロードを上回る擬似ストリーミングです
- これは、軽量のデモや禁忌のフォールバックとして保持される最善です
- 実際の商品には、まず最初に選択しないでください。
- 要求が本当にライブメディアストリームの摂取または低遅延連続オーディオの場合、ルートを`rtms`に

---

<details>
<summary>原文を開く</summary>

````text
# High-Level Scenarios

## Scenario 1: On-Demand Upload Transcription

Use fast mode when a user uploads one file and expects a transcript immediately.

Flow:
1. Browser uploads file to your backend.
2. Backend generates Build JWT.
3. Backend calls `POST /aiservices/scribe/transcribe`.
4. Backend returns transcript JSON to the caller.

Common downstream uses:
- post-call summaries
- ticket enrichment
- searchable clip libraries
- internal review or handoff notes

## Scenario 2: Batch S3 Archive Transcription

Use batch mode when call archives or media libraries already live in S3.

Flow:
1. Build a batch request with input prefix and output prefix.
2. Submit `POST /aiservices/scribe/jobs`.
3. Track state by webhook or polling.
4. Read `/jobs/{jobId}/files` for per-file success/failure.
5. Ingest outputs into search, analytics, or storage.

Common downstream uses:
- compliance and audit logging
- searchable webinar or podcast archives
- bulk transcript backfills
- QA scoring inputs

## Scenario 3: Zoom Recording Export + Re-Transcription

Use when you must re-process Zoom-managed recordings with your own transcript settings.

Skill chain:
- `zoom-rest-api` to fetch/download recordings
- `scribe` to transcribe exported media

Typical reasons:
- you need your own retention/search pipeline
- you need different transcript settings than Zoom-managed defaults
- you want to enrich recordings with your own summarization or tagging flow

## Scenario 4: Compliance / QA Processing

Use batch mode when transcripts must be generated offline for audits, QA scoring, or archival search.

Prefer:
- `word_time_offsets=true` when reviewers need precise excerpts
- `channel_separation=true` for stereo call recordings
- webhook + queue ingestion instead of synchronous polling for large volumes

## Scenario 5: Customer Support Voice-to-Insights Pipeline

Use when support call recordings should feed operational analytics instead of stopping at raw transcript text.

Flow:
1. Ingest call recordings from storage or exported meeting assets.
2. Transcribe with `scribe`.
3. Store transcript plus speaker/timing metadata.
4. Run downstream sentiment, keyword, escalation, or QA logic in your own pipeline.

Guardrail:
- keep `scribe` focused on transcription
- do sentiment analysis, keyword detection, or scoring in downstream services after transcript generation

## Scenario 6: Browser Microphone Incremental Transcript

Use when a web page should capture microphone audio and show transcript updates every few seconds without switching to RTMS.

Flow:
1. Browser captures microphone audio with `MediaRecorder`.
2. Browser flushes one chunk every `5 seconds`.
3. Backend accepts each chunk as a normal fast-mode upload through the async wrapper.
4. Frontend polls by request ID and appends transcript chunks in order.

Guardrail:
- this is pseudo-streaming over repeated file uploads
- this is best kept as a lightweight demo or constrained fallback
- do not choose it first for a true live-transcription product
- if the requirement is truly live media stream ingestion or lower-latency continuous audio, route to `rtms`
````

</details>
