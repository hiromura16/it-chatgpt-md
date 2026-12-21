# REST API 5分プリフライトのランブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/RUNBOOK.md`

# REST API 5分プリフライトのランブック

ディープデバッグの前にこれを使用してください。 一般的なZoomREST API統合の失敗を高速にキャッチします。

## スキル Doc 標準ノート

- エージェントスキル標準のエントリーポイントは`SKILL.md`です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- `SKILL.md` より大きなスキルのドキュメントのナビゲーション・コンベンションです。

## 1) Auth Flow とエンドポイントの確認

- ご使用の場合の OAuth フローをマッチングする ( S2S/User/PKCE/Device ) を選択します。
- トークン URL `https://zoom.us/oauth/token` を使用します。

間違ったフローやトークンエンドポイントは、即時のauth失敗を引き起こします。

## 2) スコープとアカウントのコンテキストの確認

- トークンに必須のスコープが含まれていることを確認します。
- 管理者/アカウントレベルの操作については、アプリ/アカウント権限を確認します。
- スコープ変更後の再承認

## 3)IDのセマティクスの確認

- 会議IDとUUIDのミーティングを区別します。
- 必要な URL エンコーディング (必要に応じて UUID の二重エンコーディング) を適用します。

### ID の聖域規則

- 数値会議IDは、多くの標準会議の操作に使用します。
- ミーティングUUIDをpast-instance/recording/reportの操作に使用する。
- エンドポイントのドキュメントが UUID と値に `/` または `+` が含まれている場合は、慎重にエンコードします。

UI の「exists」が返されたが、API が見つけられないリソースが見つかった場合は、ID タイプ/エンコードミスマッチはトップ原因です。

## 4) 変更および率の限界を確かめて下さい

- ハンドル `next_page_token` 該当する場合。
- 429 と 5xx のリトライ/バックオフを実行します。

### 最小限のリトライポリシー

- 429 または 5xx: ジッタ付き指数関数的なバックオフ。
- 提供した時に再試行ヘッダーをリスペクトします。
- キュー/バッチワーカーの背後にある、大量のエンドポイントを置きます。

## 5) Webhook-Driven ワークフローの確認

- パイプラインがイベント主導の場合、webhook 署名とリトライの動作を検証します。
- 迅速かつ非同期的に処理する。

## 6) 速い調査

- `GET /v2/users/me` 現在のトークンで成功
- 代表エンドポイント(リストミーティングなど)は、期待されるスキーマを返します。
- エラーペイロードには、アクション可能なコード/詳細(HTML応答ではありません)が含まれています。

### コピー/ペースト検証コマンド

``````text
# 1) S2Sアクセストークンの取得
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic $(printf '%s:%s' "$ZOOM_CLIENT_ID" "$ZOOM_CLIENT_SECRET" | base64)" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=account_credentials&account_id=$ZOOM_ACCOUNT_ID"

# 2) 有効なトークンはアカウントのコンテキストにアクセスすることができます
curl -X GET "https://api.zoom.us/v2/users/me" \
  -H "Authorization: Bearer $ZOOM_ACCESS_TOKEN"

# 3) 現行ユーザー向けリストミーティング(スキーマの聖性を把握)
curl -X GET "https://api.zoom.us/v2/users/me/meetings?page_size=30" \
  -H "Authorization: Bearer $ZOOM_ACCESS_TOKEN"
``````

期待: HTTP 200 (またはクリアJSONエラーコード) の JSON 応答、HTML エラーページではなく。

## 7) 速い決定の木

- **401/無効トークン** -> 間違った流れ、トークンを期限切れ、またはスコープの不一致。
- **404-like 動作** -> 間違ったエンドポイントパス/バージョンまたは間違ったリソースID。
- **429 スパイク** -> バックオフ/キュー戦略の欠如

## 8) 共通の統合のミックスアップ

- REST `join_url`は、ミーティングSDKの参加ペイロードではなく、ブラウザリンクです。
- REST API は、Zoomリソースの作成/管理、SDK 会議およびビデオ SDK は、統合面を分離します。
- authが機能するが、動作が失敗した場合は、エンドポイントのデバッグ前にスコープとリソースの所有権を確認してください。

---

<details>
<summary>原文を開く</summary>

````text
# REST API 5-Minute Preflight Runbook

Use this before deep debugging. It catches common Zoom REST API integration failures fast.

## Skill Doc Standard Note

- Agent-skill standard entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- `SKILL.md` is also a navigation convention for larger skill docs.

## 1) Confirm Auth Flow and Endpoint

- Choose matching OAuth flow for use case (S2S/User/PKCE/Device).
- Use token URL `https://zoom.us/oauth/token`.

Wrong flow or token endpoint causes immediate auth failures.

## 2) Confirm Scope and Account Context

- Verify token contains required scopes.
- For admin/account-level operations, verify app/account permissions.
- Re-authorize after scope changes.

## 3) Confirm ID Semantics

- Distinguish Meeting ID vs Meeting UUID.
- Apply required URL encoding (double-encoding for UUID where needed).

### ID Sanity Rules

- Use numeric Meeting ID for many standard meeting operations.
- Use Meeting UUID for some past-instance/recording/report operations.
- If endpoint docs mention UUID and your value contains `/` or `+`, encode carefully.

If a resource "exists" in UI but API returns not found, ID type/encoding mismatch is a top cause.

## 4) Confirm Pagination and Rate Limits

- Handle `next_page_token` where applicable.
- Implement retry/backoff on 429 and transient 5xx.

### Minimal Retry Policy

- 429 or 5xx: exponential backoff with jitter.
- Respect retry headers when provided.
- Put high-volume endpoints behind queue/batch workers.

## 5) Confirm Webhook-Driven Workflows

- If pipeline is event-driven, validate webhook signatures and retry behavior.
- Respond quickly and process asynchronously.

## 6) Quick Probes

- `GET /v2/users/me` succeeds with current token.
- Representative endpoint (e.g., list meetings) returns expected schema.
- Error payload includes actionable code/details (not HTML response).

### Copy/Paste Validation Commands

```bash
# 1) Get S2S access token
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic $(printf '%s:%s' "$ZOOM_CLIENT_ID" "$ZOOM_CLIENT_SECRET" | base64)" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=account_credentials&account_id=$ZOOM_ACCOUNT_ID"

# 2) Validate token can access account context
curl -X GET "https://api.zoom.us/v2/users/me" \
  -H "Authorization: Bearer $ZOOM_ACCESS_TOKEN"

# 3) List meetings for current user (quick schema sanity)
curl -X GET "https://api.zoom.us/v2/users/me/meetings?page_size=30" \
  -H "Authorization: Bearer $ZOOM_ACCESS_TOKEN"
```

Expected: JSON responses with HTTP 200 (or clear JSON error codes), not HTML error pages.

## 7) Fast Decision Tree

- **401/invalid token** -> wrong flow, expired token, or scope mismatch.
- **404-like behavior** -> wrong endpoint path/version or wrong resource ID.
- **429 spikes** -> missing backoff/queue strategy.

## 8) Common Integration Mixups

- REST `join_url` is a browser link, not a Meeting SDK join payload.
- REST API creates/manages Zoom resources; Meeting SDK and Video SDK are separate integration surfaces.
- If auth works but operation fails, check scope and resource ownership before endpoint debugging.
````

</details>
