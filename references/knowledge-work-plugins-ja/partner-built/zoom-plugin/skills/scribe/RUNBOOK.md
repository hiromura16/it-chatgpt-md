# スクライブ5分プレライトランブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/scribe/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/scribe/RUNBOOK.md`

# スクライブ5分プレライトランブック

ディープデバッグの前にこれを使用してください。

## 1) 正しいプロダクトを確認して下さい

- ファイルベースまたはストレージベースの転写 -> に滞在します。 `scribe` .
- ライブミーティングメディアストリームまたはボットレスライブトランスクリプション-> 代わりに`rtms`を使用します。
- トランスクリプション -> チェーンミーティング SDK Linux の先頭に、参加およびレコードをミーティングするボット。

## 2) 認証情報の確認

- ビルドプラットフォーム発行者認証ペアが利用可能です。
- JWT世代の用途 `HS256` ワンタイムまたはレスなエクスパイリーで。
- シークレットはサーバー側をとどまります。
- `${ZOOM_API_KEY}` や `${ZOOM_API_SECRET}` などのプレースホルダーの値を取り除いてください。すべての実際の呼び出しが失敗したときに、ネイブヘルスチェックを構成できます。

## 3) モード選択の確認

- **速いモード** ショートファイルとJSON応答を1つに。
- **バッチモード** 複数のファイル、長い録画、またはアーカイブスタイルの処理
- **ブラウザマイク擬似ストリーミング** 同期高速モードラッパーでアップロードされたショートリピートチャンク用。
- API の仕様から高速モード電流制限:
  - 最大ファイルサイズ: `100 MB`
  - 最長の期間: `2 hours`
- ホストされているブラウザ UI で高速モードが露出している場合、非同期ラッパーを指定します。
  - ブラウザのアップロード
  - バックエンドのリターン `202` リクエスト ID
  - 完成のためのフロントエンドの投票
  これにより、エッジ/クライアントタイムアウトレースに成功した転写を失うことを避けます。
- 導入されたサンプルからホストされているタイミングを観察:
  - 〜17.2 MB MP4 完了〜26秒
  - 〜38.6 MB MP4 完成 ～26-37s
  - 〜59.2 MB MP4 が ~32-34s で完了しました
  - いくつか ~59.2 MB リクエストはまだフロントエンドとして表面 `504` 後者は、後から後ろに完了しても `200`
  これらをデプロイメントの観察として扱います。ハードなAPI保証はありません。
- 推奨ブラウザのmicのcadence:
  - チャンクサイズ: `5 seconds`
  - 許容範囲: `5-10 seconds`
  - 常に `2-3` フライトで一度にチャンク
  これは、単一の長いブラウザリクエストを開いたままにしようとせずに、増分したトランスクリプトの更新を与えます。
- ブラウザのマイクキャプチャでは、アップロードされたブロブはスタンドアローンファイルですので、チャンクあたりのレコーダーを回転させます。
  想定しないでください。 `MediaRecorder.start(timeslice)` 後チャンクは常に独立して譲渡可能です。
- ライブトランスクリプション用のデフォルトの生産ソリューションとしてこれを扱うことはありません。
  ブラウザのデモではなく、実際にライブオーディオ製品を必要とする場合`rtms`を優先します。

## 4) 貯蔵/Webhookの入力を確認して下さい

- 速いモード ファイル URL またはアップロードパスが解決します。
- バッチ入力/出力のURIが有効です。
- S3モードではAWSまたは事前署名されたアクセスが正しく設定されます。
- 通知を期待している場合は、Webhook URL は HTTPS を公開しています。

## 5) 郵便処理契約の確認

- ダウンストリームコードが `text_display`、セグメント、単語レベルのタイミングを期待しているかどうかを決定します。
- 出荷前にチャネルの分離か、または分裂が要求されるかどうか決定して下さい。

## 6) 速い調査

- 全国のJWT世代が活躍
- `POST /aiservices/scribe/transcribe` 既知の小さなファイルで成功。
- ブラウザでアップロードされたファイルの場合、バックエンド転送は`multipart/form-data`を使用してZoomではなく、JSON `data:` URIラッパーを使用する必要があります。
- バッチは`201`を`job_id`で返します。
- Webhook の署名検証は、設定されたシークレットで動作します。

## 7) 速い決定の木

- `401` /auth の失敗 → 間違ったクレデンシャルペアまたは期限切れの JWT.
- クイックモードはスキーマのエラー→間違ったボディやコンフィグフィールドを返します。
- 速いモードは、アプリが何かをログアウトする前に`413 Request Entity Too Large`を返す - >逆プロキシの制限、Scribeではなく。
- フロントエンドリターン `504` しかし、バックエンドログは後で表示します `200` → ブラウザ/エッジタイムアウトレース; 失敗を想定する代わりにリクエストIDで投票.
- ブラウザのマイク機能は、チャンクされたアップロード -> スイッチを`rtms`ではなく、真の連続低レイテンシメディアを必要とします。 `scribe` .
- ブラウザマイクチャンク1作品が、チャンク2以降は空の→レコーダー/コンテナ境界の問題です。各チャンクのレコーダーを再起動します。
- バッチジョブキューが完成しない → ストレージのauth / URI / webhookの問題。
- 一部のファイルでトランスクリプトを欠損する → バッチ全体を再送信する前に`/jobs/{jobId}/files`を検査する。

## 8) ソースチェックポイント

### 公式ドキュメント

- https://developers.zoom.us/docs/ai-services/
- https://developers.zoom.us/docs/ai-services/scribe/
- https://developers.zoom.us/api-hub/ai-services/methods/endpoints.json

### 出力をツールするリポジトリの未加工文書

- `tools/zoom-crawler/raw-docs/developers.zoom.us/docs/ai-services/`

---

<details>
<summary>原文を開く</summary>

````text
# Scribe 5-Minute Preflight Runbook

Use this before deep debugging.

## 1) Confirm the Right Product

- File-based or storage-based transcription -> stay on `scribe`.
- Live meeting media stream or botless live transcription -> use `rtms` instead.
- Meeting bot that joins and records before transcription -> chain Meeting SDK Linux first.

## 2) Confirm Credentials

- Build-platform issuer credential pair available.
- JWT generation uses `HS256` with one-hour-or-less expiry.
- Secret stays server-side.
- Reject placeholder values such as `${ZOOM_API_KEY}` and `${ZOOM_API_SECRET}`. They can make a naive health check look configured while every real call still fails.

## 3) Confirm Mode Selection

- **Fast mode** for one short file and immediate JSON response.
- **Batch mode** for many files, long recordings, or archive-style processing.
- **Browser microphone pseudo-streaming** for short repeated chunks uploaded through the async fast-mode wrapper.
- Fast mode current limits from the API spec:
  - maximum file size: `100 MB`
  - maximum duration: `2 hours`
- If fast mode is exposed through a hosted browser UI, prefer an async wrapper:
  - browser uploads once
  - backend returns `202` with a request ID
  - frontend polls for completion
  This avoids losing successful transcriptions to edge/client timeout races.
- Observed hosted timing from the deployed sample:
  - ~17.2 MB MP4 completed in ~26s
  - ~38.6 MB MP4 completed in ~26-37s
  - ~59.2 MB MP4 completed in ~32-34s on the backend
  - some ~59.2 MB requests still surfaced as frontend `504` even though the backend later completed with `200`
  Treat these as deployment observations, not hard API guarantees.
- Recommended starting browser mic cadence:
  - chunk size: `5 seconds`
  - acceptable range: `5-10 seconds`
  - keep only `2-3` chunks in flight at once
  This gives incremental transcript updates without trying to hold a single long browser request open.
- For browser mic capture, rotate the recorder per chunk so each uploaded blob is a standalone file.
  Do not assume `MediaRecorder.start(timeslice)` later chunks will always be independently transcribable.
- Do not treat this as the default production solution for live transcription.
  Prefer `rtms` when the user actually needs a live-audio product instead of a browser demo.

## 4) Confirm Storage / Webhook Inputs

- Fast mode file URL or upload path resolves.
- Batch input/output URIs are valid.
- AWS or pre-signed access is set correctly for S3 mode.
- Webhook URL is public HTTPS if you expect notifications.

## 5) Confirm Post-Processing Contract

- Decide whether downstream code expects `text_display`, segments, or word-level timings.
- Decide whether channel separation or diarization is required before shipping.

## 6) Quick Probes

- JWT generation works locally.
- `POST /aiservices/scribe/transcribe` succeeds with a known small file.
- For browser-uploaded files, backend forwarding should use `multipart/form-data` to Zoom, not a JSON `data:` URI wrapper.
- Batch submit returns `201` with `job_id`.
- Webhook signature verification works with the configured secret.

## 7) Fast Decision Tree

- `401`/auth failure -> wrong credential pair or expired JWT.
- Fast mode returns schema error -> wrong request body or config fields.
- Fast mode returns `413 Request Entity Too Large` before the app logs anything -> reverse proxy limit, not Scribe.
- Frontend returns `504` but backend logs later show `200` -> browser/edge timeout race; poll by request ID instead of assuming failure.
- Browser mic feature needs true continuous low-latency media instead of chunked uploads -> switch to `rtms`, not `scribe`.
- Browser mic chunk 1 works but chunk 2 onward is empty -> recorder/container boundary issue; restart the recorder for each chunk.
- Batch jobs queue but never complete -> storage auth / URI / webhook issues.
- Missing transcripts for some files -> inspect `/jobs/{jobId}/files` before re-submitting whole batch.

## 8) Source Checkpoints

### Official docs

- https://developers.zoom.us/docs/ai-services/
- https://developers.zoom.us/docs/ai-services/scribe/
- https://developers.zoom.us/api-hub/ai-services/methods/endpoints.json

### Raw docs in repo tooling output

- `tools/zoom-crawler/raw-docs/developers.zoom.us/docs/ai-services/`
````

</details>
