# 検証とドリフト

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/scribe/references/versioning-and-drift.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/scribe/references/versioning-and-drift.md`

# 検証とドリフト

## ドキュメントのDriftを浪費

現在のZoomドキュメントは、クレデンシャルネーミングについて矛盾しています。
- AIサービス auth ページでは、 `API key` / `API secret` を使用します。
- ビルドプラットフォームの認証ページは`SDK key`/`SDK secret`を使用します。
- Quickstart のコードは `ZOOM_API_KEY`/ `ZOOM_API_SECRET` を使用します。

これらをポータル/ドキュメントのネーミングドリフトの問題として扱い、生産コードを変更する前に、Zoom開発者UIで現在のクレデンシャルラベルを確認します。

## 製品の位置決めのドリフト

Scribeは `AI Services` の下に座っていますが、関連するZoom製品は、ユーザーに次の点を指す可能性があります。
- ライブミーティングストリームのRTMS
- 目に見えないキャプチャ用のSDK Linuxボットを会議
- Zoom生成の要約とトランスクリプト用のAI Companion/REST API
- より広いスピーチ/インスタンスワークフロー内でScribeをフレーム化するブログやマーケティング資料

ガードレールをクリアに保ちます:
- `scribe` = ファイル/ストレージの転写サービス
- `rtms` = ライブメディアストリームの摂取
- SDK Linux のミーティング = 参加者ボットキャプチャ/生記録

## ワークフロー・クレームドリフト

一部のAIサービスとScribeブログ素材は、次のような広範なボイス・インサイトワークフロー内でScribeをフレーム化します。
- ポストコールの要約
- チケットの充実
- コンプライアンス・ロギング
- サーチ可能なアーカイブ
- 顧客サポートQAパイプライン
- 送信またはキーワード主導のダウンストリーム分析

これらは有効な建築用ユースケースですが、現在の文書化されたScribeエンドポイント表面を拡張しません。

実施規則:
- トランスクリプト生成のために `scribe` を使用する
- 送信、分類、QA のスコアリング、または要約のためのあなた自身の下流パイプラインを使用して下さい
- ブログのフレーズだけでは、ドキュメントを非公開にリアルタイムまたは分析エンドポイントを侵入しません

## API 表面ドリフトウォッチポイント

変更点を監視:
- ストレージプロバイダを超えて `S3`
- `config` リクエストフィールド名
- webhook 署名ヘッダーの規則
- 応答の要約/ファイルスキーマ
- 言語/出力フォーマットのサポート

## Triggerレビュー

再確認する時にこのスキルを見直します。
- `api-hub/ai-services/methods/endpoints.json` 変更
- AI サービス ドキュメントは、ビルド/ API の認証情報を再び名前を変更します。
- クイックスタートサンプルは、Webhookまたはアップロードパターンを変更します

---

<details>
<summary>原文を開く</summary>

````text
# Versioning and Drift

## Naming Drift in Docs

The current Zoom docs are inconsistent about credential naming:
- AI Services auth page uses `API key` / `API secret`.
- Build-platform credentials page uses `SDK key` / `SDK secret`.
- Quickstart code uses `ZOOM_API_KEY` / `ZOOM_API_SECRET`.

Treat these as a portal/documentation naming drift issue and verify the current credential labels in the Zoom developer UI before changing production code.

## Product Positioning Drift

Scribe sits under `AI Services`, but related Zoom products may point users toward:
- RTMS for live meeting streams
- Meeting SDK Linux bots for visible in-meeting capture
- AI Companion / REST APIs for Zoom-generated summaries and transcripts
- blog or marketing material that frames Scribe inside broader speech/insights workflows

Keep the guardrail clear:
- `scribe` = file/storage transcription service
- `rtms` = live media stream ingestion
- Meeting SDK Linux = participant bot capture / raw recording

## Workflow-Claim Drift

Some AI Services and Scribe blog material frames Scribe inside broader voice-insights workflows such as:
- post-call summaries
- ticket enrichment
- compliance logging
- searchable archives
- customer-support QA pipelines
- sentiment or keyword-driven downstream analytics

These are valid architectural use cases, but they do not expand the current documented Scribe endpoint surface.

Implementation rule:
- use `scribe` for transcript generation
- use your own downstream pipeline for sentiment, classification, QA scoring, or summarization
- do not infer undocumented real-time or analytics endpoints from blog phrasing alone

## API Surface Drift Watchpoints

Watch for changes in:
- storage providers beyond `S3`
- request field names in `config`
- webhook signature header conventions
- response summary/file schemas
- language / output-format support

## Review Trigger

Re-review this skill when:
- `api-hub/ai-services/methods/endpoints.json` changes
- AI Services docs rename Build/API credentials again
- quickstart sample changes webhook or upload patterns
````

</details>
