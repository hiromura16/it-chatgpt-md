# 一般的なドリフトとブレイク

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/scribe/troubleshooting/common-drift-and-breaks.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/scribe/troubleshooting/common-drift-and-breaks.md`

# 一般的なドリフトとブレイク

## 1. 認証が正しいかどうかは、認証情報が失敗します。

同様に原因:
- ポータルからの間違ったクレデンシャルペア
- 期限切れのJWT
- ビルドプラットフォームの認証を非ビルドZoomアプリの認証情報と混合
- AIサービスScribeの承認されていない有効な見栄えのキー/秘密の組

チェック:
- `iss` 値
- `exp` ウィンドウ
- ポータル内の現在の認証ラベル
- API が `{"code":124,"message":"Invalid Access token"}` で応答する場合、輸送問題ではなく、実際の上流のauth 障害として処理します。

## 2. 速いモード要求は不一致を形づけます

DocsはJSONを`file` URLで表示しますが、公式のクイックスタートはマルチパートアップロードをプロキシし、`FormData`リクエストを転送します。

サービス境界ごとの1つの明確なモデルを使用して下さい:
- クライアントのアップロード -> バックエンドのマルチパート
- バックエンドアップロードプロキシ → `multipart/form-data` へ `/aiservices/scribe/transcribe`
- バックエンド URL ベースの投稿 -> JSON ボディ with `file` URL

症状:
- ブラウザは長時間のリクエストを保留
- 最終的にはタイムアウトまたは空のアップストリームの応答を返す

プレパールの修正:
- アップロードされたファイルとURLベースのファイルを1つのJSON形状を両方強制する代わりに2つの別々のリクエストパスとして扱います

## 3. 速いモードはリターンします `413 Request Entity Too Large`

同様に原因:
- 逆プロキシは、リクエストがアプリに到達する前にアップロードを拒否しました

既知の展開チェック:
- nginxがアプリをフロントにしている場合、サーバー側のアップロード制限の一致または上回るには`client_max_body_size`を上げます

現在のScribeの高速モードAPIは制限します:
- 最大ファイルサイズ: `100 MB`
- 最長の期間: `2 hours`

## 4. 速いモードはリターンします `504 Gateway time-out`

同様に原因:
- リクエストが返されたが、同期処理はエッジ/プロキシパスで長すぎて

展開動作を観察:
- 同じリクエストパスが有効で、バックエンドが健康である場合でも、HTTPSはタイムアウトできます
- 観察されたホストされたサンプルのタイミング:
  - 日: 17.2 MB MP4: ~26s
  - 日 時 分 分 分 時 分 分 時 分 時 分 分 時 分 分 時 分 時 時 分 分 分 時 分 時 時 分 時 時 時 時 時
  - 〜59.2 MB MP4:〜32-34s バックエンド完了、しかし一部のブラウザ要求は最初にタイムアウトしました

ガードレール:
- より小さい、相互ファイルのための速いモードを使用して下さい
- 大量のアップロードや、Web UIを介した同期待ちの長いメディア用のバッチモードを使用する
- レベルリクエストログを追加:
  - ファイル名
  - ファイル サイズ
  - mime 型
  - アップストリームの経過時間
  - 応答のペイロードのサイズおよび最上レベルのキー
  ブラウザ/エッジがタイムアウトしたときに、元の完成が正常に完了しているかどうかを伝えることができます
- ホストされたUIの場合、ブラウザーを上流応答全体で開くのではなく、非同期リクエスト/ポーリングフローで高速モードをラップします。
- nginxアクセスログが`499`に表示されていると、アプリが後で`zoom_request_finished status: 200`を表示し、トランジションが成功し、ブラウザ側のリクエストパスのみが失われました

## 5. バッチジョブが受け入れられるが、出力は決して現れません

同様に原因:
- S3 URI/auth ミスマッチ
- 期限切れのSTS認証
- 出力レイアウト/URIの不一致
- コールバックに依存している場合は、webhookエンドポイントが到達できない

チェック:
- `/jobs/{jobId}` まとめ
- `/jobs/{jobId}/files`
- クラウドストレージの許可

## 6. Webhook 検証が失敗

現在のサンプルパターンは使用します:
- `x-zm-signature`
- `x-zm-request-timestamp`
- HMAC-SHA256 with `sha256=`プレフィックス

検証が失敗した場合:
- JSON 解析前の生体キャプチャを確認する
- 署名された文字列にタイムスタンプヘッダーが含まれていることを確認します
- 共有シークレットがジョブ通知コンフィグにマッチすることを確認します

## 7. 健康チェックは、資格情報が存在しているが、API呼び出しはまだ失敗していると述べています

同様に原因:
- 環境ファイルには、リテラルプレースホルダなどが含まれます。 `${ZOOM_API_KEY}` または `${ZOOM_API_SECRET}`

ガードレール:
- 実際の値である場合、未解決のシェルプレースホルダーではなく、現在クレデンシャルを扱います
- Zoomコールを試みる前に明確なクレデンシャルエラーで失敗する

## 8. 選ばれる間違ったプロダクト

症状:
- ライブ・イン・メットメディアにScribeを使用しようと
- RTMS をオフラインでアーカイブする転写に使用する

ガードレール:
- ファイル/ストレージの転写 -> `scribe`
- ライブミーティングメディア-> `rtms`

## 9. ブラウザマイクチャンク 1 作品が、後々のチャンクは空です

同様に原因:
- ブラウザは、有効な最初のコンテナチャンクを放出しましたが、後で`MediaRecorder`のタイムスラストブロブは、新しいコンテナヘッダなしで部分的なWebM / Opusクラスターでした

症状:
- チャンク 1 は通常トランジクス
- chunk 2 以降は空のトランスクリプトテキストや、より弱い結果を返します。
- authと要求の流れは、健康的です

プレパールの修正:
- スタンドアローンのチャンクアップロードのための1つの長い`MediaRecorder.start(timeslice)`セッションに依存しません
- 代わりにチャンクあたりのレコーダーを回転させます。
  - スタートレコーダー
  - 1つのチャンクウィンドウを記録
  - ストップレコーダー
  - 空白をアップロードする
  - 次のチャンクの新しいレコーダーを開始します

ガードレール:
- ブラウザのマイクを偽りストリーミングファイルコンテナの問題として最初に処理します。, ない Scribe-language-model 問題

---

<details>
<summary>原文を開く</summary>

````text
# Common Drift and Breaks

## 1. Auth fails even though credentials look correct

Likely causes:
- wrong credential pair from the portal
- expired JWT
- mixing Build-platform credentials with non-Build Zoom app credentials
- valid-looking key/secret pair that is not authorized for AI Services Scribe

Check:
- `iss` value
- `exp` window
- current credential labels in portal
- if the API responds with `{"code":124,"message":"Invalid Access token"}`, treat that as a real upstream auth failure, not a transport problem

## 2. Fast mode request shape mismatch

Docs show JSON with `file` URL, but the official quickstart also proxies multipart upload and forwards a `FormData` request.

Use one clear model per service boundary:
- client upload -> your backend multipart
- backend upload proxy -> `multipart/form-data` to `/aiservices/scribe/transcribe`
- backend URL-based submit -> JSON body with `file` URL

Symptoms:
- browser request stays pending for a long time
- backend eventually returns timeout or empty upstream reply

Preferred fix:
- treat uploaded files and URL-based files as two separate request paths instead of forcing both through one JSON shape

## 3. Fast mode returns `413 Request Entity Too Large`

Likely cause:
- reverse proxy rejected the upload before the request reached your app

Known deployment check:
- if nginx fronts the app, raise `client_max_body_size` to match or exceed your server-side upload limit

Current Scribe fast-mode API limits:
- maximum file size: `100 MB`
- maximum duration: `2 hours`

## 4. Fast mode returns `504 Gateway time-out`

Likely cause:
- the request reached your backend, but synchronous processing took too long for the edge/proxy path

Observed deployment behavior:
- public HTTPS can time out even when the same request path is valid and the backend is healthy
- observed hosted sample timings:
  - ~17.2 MB MP4: ~26s
  - ~38.6 MB MP4: ~26-37s
  - ~59.2 MB MP4: ~32-34s backend completion, but some browser requests still timed out first

Guardrail:
- use fast mode for smaller, interactive files
- use batch mode for large uploads or longer media where waiting synchronously through the web UI is brittle
- add request-level logging for:
  - file name
  - file size
  - mime type
  - upstream elapsed time
  - response payload size and top-level keys
  so you can tell whether the origin completed successfully while the browser/edge timed out
- for hosted UIs, wrap fast mode in an async request/polling flow instead of holding the browser open for the entire upstream response
- if nginx access logs show `499` while app logs later show `zoom_request_finished status: 200`, the transcription succeeded and only the browser-side request path was lost

## 5. Batch job accepted but outputs never appear

Likely causes:
- S3 URI/auth mismatch
- expired STS credentials
- output layout/URI mismatch
- webhook endpoint unreachable if you rely on callbacks

Check:
- `/jobs/{jobId}` summary
- `/jobs/{jobId}/files`
- cloud storage permissions

## 6. Webhook verification fails

Current sample pattern uses:
- `x-zm-signature`
- `x-zm-request-timestamp`
- HMAC-SHA256 with `sha256=` prefix

If verification fails:
- confirm raw body capture before JSON parsing
- confirm timestamp header was included in the signed string
- confirm the shared secret matches the job notification config

## 7. Health check says credentials exist, but API calls still fail

Likely cause:
- environment file contains literal placeholders such as `${ZOOM_API_KEY}` or `${ZOOM_API_SECRET}`

Guardrail:
- only treat credentials as present if they are real values, not unresolved shell placeholders
- fail fast with a clear credential error before attempting Zoom calls

## 8. Wrong product chosen

Symptoms:
- trying to use Scribe for live in-meeting media
- trying to use RTMS for offline archive transcription

Guardrail:
- file/storage transcription -> `scribe`
- live meeting media -> `rtms`

## 9. Browser microphone chunk 1 works but later chunks are empty

Likely cause:
- the browser emitted a valid first container chunk, but later `MediaRecorder` timeslice blobs were partial WebM/Opus clusters without fresh container headers

Symptoms:
- chunk 1 transcribes normally
- chunk 2 onward returns empty transcript text or much weaker results
- auth and request flow still look healthy

Preferred fix:
- do not rely on one long `MediaRecorder.start(timeslice)` session for standalone chunk uploads
- rotate the recorder per chunk instead:
  - start recorder
  - record one chunk window
  - stop recorder
  - upload that blob
  - start a new recorder for the next chunk

Guardrail:
- treat browser microphone pseudo-streaming as a file-container problem first, not a Scribe-language-model problem
````

</details>
