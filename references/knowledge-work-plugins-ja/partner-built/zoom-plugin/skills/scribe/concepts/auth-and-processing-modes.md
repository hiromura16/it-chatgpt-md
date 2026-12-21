# Auth および処理モード

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/scribe/concepts/auth-and-processing-modes.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/scribe/concepts/auth-and-processing-modes.md`

# Auth および処理モード

## 認証モデル

ScribeはビルドプラットフォームJWTベアトークンを使用します。

JWTの形:
- アルゴリズム: `HS256`
- 発行者クレーム: Scribe API で使われるビルドプラットフォーム認証 ID
- 満了: 1 時間以下に保つ

ノード例:

``````text
import { KJUR } from 'jsrsasign';

export function generateJWT(apiKey, apiSecret) {
  const iat = Math.round(Date.now() / 1000) - 30;
  const exp = iat + 60 * 60;
  return KJUR.jws.JWS.sign(
    'HS256',
    JSON.stringify({ alg: 'HS256', typ: 'JWT' }),
    JSON.stringify({ iss: apiKey, iat, exp }),
    apiSecret,
  );
}
``````

## 認証名 ナンキングドリフト

Zoomドキュメントは、AI サービスページ全体で一貫性のあるラベルを使用します。
- `API key` / `API secret`
- `SDK key` / `SDK secret`
- `Build platform credentials`

実装のために、Scribeリクエストに署名するために使用されるビルドプラットフォームJWT発行者/シークレットペアとしてそれらを処理します。 出荷前に現在のポータルUIの正確なラベルを確認します。

## 速いモード対バッチ モード

| モード | 最安値 | 交通アクセス | 結果のタイミング |
|------|----------|-----------|---------------|
| 速いモード | 短いファイル、インタラクティブなUX | `POST /transcribe` | 即時同期JSON |
| バッチモード | 長いメディア、多くのファイル | `POST /jobs` ステータス/webhook | 同期 |

## 速いモード要求の形

- 必要: `file` , `config`
- 共通構成: `language` , `word_time_offsets` , `channel_separation` , `timestamps` , `output_format` , `profanity_filter` , `diarization`

## バッチモード要求の形

- 必要: `input` , `output` , `config`
- 入力モード: `SINGLE` , `PREFIX` , `MANIFEST`
- OpenAPI に現在表されているストレージプロバイダは、 `S3`
- オプションのwebhookコールバック: `notifications.webhook_url` + `notifications.secret`

## オペレーション・チョイス

速いモードを選んで下さい:
- ユーザは1つのファイルをアップロードします
- レイテンシは、スループット以上の問題
- ファイルサイズと期間は管理可能です
- ブラウザーUIから短いマイクチャンクの上に擬似ストリーミングを構築しています

バッチモードを選択してください:
- 複数のファイルを処理する必要があります
- トランスクリプトは後で到着できます
- ストレージ中心のワークフローは、直接アップロードよりも優れています

## ブラウザマイク プソド・ストラミング

Scribeはファイル指向なので、ブラウザのマイクUXは、長時間のストリームではなく、繰り返しの短いアップロードとしてモデル化する必要があります。

推奨パターン:
1. ブラウザマイクオーディオをキャプチャする `MediaRecorder`
2. 背中にショートパンクを洗い流します
3. 同期高速モードラッパーを介して各チャンクを提出
4. リクエストIDによる投票
5. 注文でトランスクリプトチャンクを付加

推奨開始値:
- チャンクサイズ: `5 seconds`
- 許容範囲: `5-10 seconds`
- 同時機内チャンク: `2-3`

なぜこの作品が
- フロントエンドのチャンスを下げる `504` 長い同期リクエスト
- リクエストを待ち受けずに、増分したトランスクリプトの更新を

ガードレール:
- これは、ファイルアップロード上の擬似ストリーミングです
- これはライブオーディオキャプチャの好みの生産設計ではありません
- 軽量なブラウザのデモや、粗段のトランスクリプトが許容される場合にのみ使用
- 安定した低遅延のライブトランスクリプション、オーバーヘッドを下げたり、またはターニングを介した連続性が向上したりする必要がある場合は避けてください。
- ライブメディアストリーム、低レイテンシサーバのインジェスト、または連続的なインメットオーディオのために、使用 `rtms`

---

<details>
<summary>原文を開く</summary>

````text
# Auth and Processing Modes

## Authentication Model

Scribe uses a Build-platform JWT bearer token.

JWT shape:
- algorithm: `HS256`
- issuer claim: Build-platform credential identifier used by the Scribe API
- expiration: keep to one hour or less

Node example:

```js
import { KJUR } from 'jsrsasign';

export function generateJWT(apiKey, apiSecret) {
  const iat = Math.round(Date.now() / 1000) - 30;
  const exp = iat + 60 * 60;
  return KJUR.jws.JWS.sign(
    'HS256',
    JSON.stringify({ alg: 'HS256', typ: 'JWT' }),
    JSON.stringify({ iss: apiKey, iat, exp }),
    apiSecret,
  );
}
```

## Credential Naming Drift

Zoom docs currently use inconsistent labels across AI Services pages:
- `API key` / `API secret`
- `SDK key` / `SDK secret`
- `Build platform credentials`

For implementation, treat them as the Build-platform JWT issuer/secret pair used to sign Scribe requests. Verify the exact labels in the current portal UI before shipping.

## Fast Mode vs Batch Mode

| Mode | Best for | Transport | Result timing |
|------|----------|-----------|---------------|
| Fast mode | One short file, interactive UX | `POST /transcribe` | Immediate synchronous JSON |
| Batch mode | Archives, long media, many files | `POST /jobs` then status/webhook | Asynchronous |

## Fast Mode Request Shape

- required: `file`, `config`
- common config: `language`, `word_time_offsets`, `channel_separation`, `timestamps`, `output_format`, `profanity_filter`, `diarization`

## Batch Mode Request Shape

- required: `input`, `output`, `config`
- input modes: `SINGLE`, `PREFIX`, `MANIFEST`
- storage provider currently surfaced in the OpenAPI as `S3`
- optional webhook callback: `notifications.webhook_url` + `notifications.secret`

## Operational Choice

Choose fast mode when:
- user uploads one file
- latency matters more than throughput
- file size and duration are manageable
- you are building pseudo-streaming over short microphone chunks from a browser UI

Choose batch mode when:
- many files must be processed
- transcripts can arrive later
- storage-centric workflows fit better than direct upload

## Browser Microphone Pseudo-Streaming

Scribe is file-oriented, so a browser microphone UX should be modeled as repeated short uploads, not a long-lived stream.

Recommended pattern:
1. capture browser microphone audio with `MediaRecorder`
2. flush short chunks to your backend
3. submit each chunk through the async fast-mode wrapper
4. poll by request ID
5. append transcript chunks in order

Recommended starting values:
- chunk size: `5 seconds`
- acceptable range: `5-10 seconds`
- concurrent in-flight chunks: `2-3`

Why this works:
- lowers the chance of frontend `504` on longer synchronous requests
- gives incremental transcript updates without waiting for one long request

Guardrail:
- this is pseudo-streaming over file uploads
- this is not the preferred production design for live audio capture
- use it only when a lightweight browser demo or rough incremental transcript is acceptable
- avoid it when you need stable low-latency live transcription, lower overhead, or stronger continuity across utterances
- for true live media streams, low-latency server ingest, or continuous in-meeting audio, use `rtms`
````

</details>
