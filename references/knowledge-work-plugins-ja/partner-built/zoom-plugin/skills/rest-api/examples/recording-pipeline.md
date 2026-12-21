# 録画パイプライン(Webhook -> ダウンロード -> ストア)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/examples/recording-pipeline.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/examples/recording-pipeline.md`

# 録画パイプライン(Webhook -> ダウンロード -> ストア)

ゴール:ミーティング終了後に自動的にクラウド録画を摂取します。

## 高レベルステップ

1. 録画関連Webhooks(例: `recording.completed`)を購読してください。
2. webhook:録画エンドポイントを介して録画ファイルを取得します。
3. 認証されたリクエストを使用してファイルをダウンロードします(多くの場合、 `download_url`はAuthorizationヘッダーが必要です)。
4. システム( S3/GCS/etc)に保存し、ステータスを追跡します。

## 注意点

- フォロー `download_url` ベアトークンを取り付けずに。
- リダイレクト応答を処理しない `download_url` .
- 会議終了後に録画を再開(処理遅延)できます。

---

<details>
<summary>原文を開く</summary>

````text
# Recording Pipeline (Webhook -> Download -> Store)

Goal: automatically ingest cloud recordings after meetings end.

## High-Level Steps

1. Subscribe to recording-related webhooks (e.g. `recording.completed`).
2. On webhook: fetch recording files via the recordings endpoints.
3. Download files using authenticated requests (often `download_url` requires an Authorization header).
4. Store in your system (S3/GCS/etc) and track status.

## Common Pitfalls

- Following `download_url` without attaching a bearer token.
- Not handling redirect responses from `download_url`.
- Assuming recording is available immediately after meeting ends (processing delays).

````

</details>
