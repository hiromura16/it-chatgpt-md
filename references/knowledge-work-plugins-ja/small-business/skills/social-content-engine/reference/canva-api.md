# Canva は API の参照を接続します

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/social-content-engine/reference/canva-api.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/social-content-engine/reference/canva-api.md`

# Canva は API の参照を接続します

ベース URL: `https://api.canva.com/rest/v1` 
Auth: Bearerトークン(OAuth 2.0)。スコープは必要です: `design:content:read` , `design:content:write` , `asset:read` , `asset:write` , `brandtemplate:content:read` (エンタープライズのみ)。

---

## コンテンツの表

1. 層の要件
2. ブランドテンプレート(エンタープライズ)
3. オートフィル(エンタープライズ)
4. デザインコピー(プロ/チーム)
5. アセットアップロード
6. 輸出入
7. エラーコード

---

## 層の要件

| 機能 | 無料で無料 | プロフィール | チーム | エンタープライズ |
|---------|------|-----|-------|------------|
| デザインを作成する | ✓ | ✓ | ✓ | ✓ |
| リスト独自のデザイン | ✓ | ✓ | ✓ | ✓ |
| ブランドテンプレート(読み込み) | — | — | — | ✓ |
| オートフィルのブランドテンプレート | — | — | — | ✓ |
| アセットアップロード(ブランドキット) | — | — | — | ✓ |
| アセットアップロード(ユーザー) | — | ✓ | ✓ | ✓ |

---

## ブランドテンプレート(エンタープライズ)

**リストのブランドのテンプレート:**
``````text
GET /brand-templates?query={keyword}&ownership=organization
``````
関心のある応答フィールド:
- `id` — これをオートフィルに渡します
- `title` — 人間に読まれた名前
- `thumbnail.url` — プレビュー画像
- `dataset[].label` — フィールドラベルの自動入力 (例: "Headline", "ProductName")

`title` でフィルタは、アセットタイプキーワード(例: "square post", "story", "email header") が含まれています。

---

## オートフィル(エンタープライズ)

テンプレートの変数フィールドを出力し、新しいデザインを作成します。

``````text
POST /autofills
{
  "brand_template_id": "<template_id>",
  「タイトル」:「夏セール — 投稿 1」
  コンテンツ
    「見出し」:「タイプ」:「テキスト」「テキスト」:「サマーセール:30%オフキャンドル」
    「ProductImage」:「type」:「image」, 「 asset_id」:「 `<uploaded_asset_id>`」
  }
}
``````

応答: `{ "job": { "id": "&lt;job_id>", "status": "queued" } }`

投票 `GET /autofills/{job_id}` まで `status == "success"` . 応答
以下は `result.design.id` を含んでいます。エクスポートにこれを使用します。

---

## デザインコピー(プロ/チーム)

Pro/Teams ユーザの「コピーテンプレート」エンドポイントは直接ありません。ワークフロー:

1. `GET /designs?ownership=any&query={template name}` — 名前でデザインをリストする
2. 上位3を表示して、確認を
3. `POST /designs` 右側の空白のデザインを作成するには、 `asset_type`
   寸法は、ユーザーがCanvaで手動で更新する必要があるものを記述します。

プロ/チームアセット生成はセミマニュアルです。Claudeはデザインシェルを作成し、
ユーザーがCanvaでブランド固有の編集を適用しているAPIがどのような機能かを宣言します。
設計 ID をエクスポートに返し、

---

## アセットアップロード

ユーザーのデスクトップに保存されている製品写真を参照する際、または
ファイルシステム。

**ステップ1 —アップロードを初期化:**
``````text
POST /asset-uploads
{ " name_base64 ": " `<base64(filename)>` 作品の「種」: [「イメージ/jpeg」]
``````
応答: `{ "job": { "id": "&lt;job_id>" }, "upload_url": "&lt;presigned_s3_url>" }` 

**ステップ2 — アップロードファイル:**
``````text
ピット `<upload_url>`
コンテンツタイプ:イメージ/jpeg
ボディ: `<raw file bytes>`
``````

**ステップ3 - 準備が整うまで投票します。**
`GET /asset-uploads/{job_id}` → 待ち時間 `status == "success"` → キャプチャ `asset.id` .

最大ファイルサイズ:100 MB。サポートされているタイプ: `image/jpeg` , `image/png` , `image/webp` .

---

## 輸出入

**なぜ輸出あらゆる設計:** 返されたオートフィル応答サムネイル
`design.canva.ai/...` は、ショート・ライブ認証のCDN URLで、期限切れです。
数分で埋め込まれた場合、壊れた「イメージを表示」プレースホルダーとしてレンダリング
余計なイメージで。 `POST /exports` 出力は
**パーマ URL** チャットプレビューに埋め込むのは安全です。 HubSpot に添付してください。
オーナーとシェアする

プレビュー表示前に、世代を超えて各デザインをエクスポートします。

``````text
POST /exports
{
  "design_id": "<design_id>",
  フォーム:
    "type": "png",
    「 export_quality」:「通常」
    ページの先頭へ: [1]
  }
}
``````

投票 `GET /exports/{job_id}` まで `status == "success"` . 応答は含まれます
`urls[]` — プレビューリンクと HubSpot の添付 URL として `urls[0]` を使用します。

**Canva MCP の同等性** (CoworkのCanvaコネクターを代わりに使用する場合)
直接REST:

| おすすめ | MCPツール | 返品について |
|------|---------|---------|
| パーマプレビュー URL | `export-design` | 永久ダウンロードURL(埋め込みに安全) |
| パーページサムネイル(オートフィル応答よりも安定) | `get-design-thumbnail` | ページのサムネイル URL |
| メタデータのみの設計 | `get-design` | タイトル、所有者、ページ数、サムネイル |
| オーナーズマシンからアップロード | `upload-asset-from-url` | `asset_id` (電話1回 URL) |

**チャンネルによるフォーマットのガイダンス:**

| チャンネル | 種類 | 寸法: |
|---------|------|-----------|
| Instagramフィード | `png` | 1080×1080 (正方形) |
| Instagramのストーリー/リールカバー | `png` | 1080×1920 |
| Facebookフィード | `png` | 1200×630 |
| メールヘッダー | `png` | 600×200 |

---

## レート制限と世代の予算

**堅い限界:** トークンごとの1分あたりの100リクエスト。

**設計ごとの費用:** ～5 API 呼び出し — 1 `POST /autofills` + 1 `POST /exports`
+ ~3 ポーリングラウンド ( `GET /autofills/{job_id}` , `GET /exports/{job_id}` ).
ポーリングのcadenceは3-5秒であるべき;より速い苗木は無水クオートマを焼きます
完了をスピードアップ。

**安全な天井:**～15-20 分あたりデザインが快適なヘッドルーム
100のreq/minの帽子の下。

**推奨パッシング(ステージ3で使用):**

``````text
列ごとの3つの候補× 1列の時× 30秒の列間のギャップ
= 30秒あたりの6つの設計(~30 APIの呼び出し)
= 12の設計/分、約半分の天井
``````

**予備フライト予算の方式:**

``````text
total_designs = (Canva-bound rows) × (行ごとに日付、デフォルト3)
total_api_calls ≈ total_designs × 5
generation_time ≈ ( total_designs/12) 分
``````

**`RATE_LIMIT_EXCEED` のバックオフパターン:**

1. セッションで最初にヒット → 60秒待ち、その1つの候補を再試行する。 治療
   一時的なスパイクとしてエラー。
2. 同じセッションで2度目のヒット、またはいずれかのセッション `quota_exceeded` / 日用品キャップ
   エラー→生成を中止し、所有者に表面が進行します。 しないでください
   再試行。スキルは、所有者に1つの候補にドロップするか尋ねます
   残り行ごとに、(b) 休止し、60分に再開するか(c) 停止
   すでに生成したものを使ってキャプションに移動します。

---

## エラーコード

| コード | 意味する | 対応方法 |
|------|---------|-----------|
| `PERMISSION_DENIED` | スコープ欠落または誤った層 | チェック層; 正しいスコープでカンバを再接続するためにユーザーに尋ねる |
| `DESIGN_NOT_FOUND` | 間違った設計 ID | リストのデザインを再確認し、IDを確認する |
| `AUTOFILL_FIELD_NOT_FOUND` | テンプレートフィールド名 ミスマッチ | コール `GET /brand-templates/{id}` 再読まれた `dataset[].label` |
| `RATE_LIMIT_EXCEEDED` | リクエスト数が多い | ヒット: 60秒待ってから、一度再試行してください。 第二ヒット:停止して所有者に尋ねる(上記のレート制限を参照してください) |
| `JOB_FAILED` | Async ジョブが失敗しました | チェック `job.error.message` ; 一般的な原因は、特大資産である |

---

<details>
<summary>原文を開く</summary>

````text
# Canva Connect API Reference

Base URL: `https://api.canva.com/rest/v1`  
Auth: Bearer token (OAuth 2.0). Scopes needed: `design:content:read`, `design:content:write`, `asset:read`, `asset:write`, `brandtemplate:content:read` (Enterprise only).

---

## Table of contents

1. [Tier requirements](#tier-requirements)
2. [Brand templates (Enterprise)](#brand-templates-enterprise)
3. [Autofill (Enterprise)](#autofill-enterprise)
4. [Design copy (Pro/Teams)](#design-copy-proteams)
5. [Asset upload](#asset-upload)
6. [Export](#export)
7. [Error codes](#error-codes)

---

## Tier requirements

| Feature | Free | Pro | Teams | Enterprise |
|---------|------|-----|-------|------------|
| Create designs | ✓ | ✓ | ✓ | ✓ |
| List own designs | ✓ | ✓ | ✓ | ✓ |
| Brand templates (read) | — | — | — | ✓ |
| Autofill brand templates | — | — | — | ✓ |
| Asset upload (brand kit) | — | — | — | ✓ |
| Asset upload (user) | — | ✓ | ✓ | ✓ |

---

## Brand templates (Enterprise)

**List brand templates:**
```
GET /brand-templates?query={keyword}&ownership=organization
```
Response fields of interest:
- `id` — pass this to autofill
- `title` — human-readable name
- `thumbnail.url` — preview image
- `dataset[].label` — autofill field labels (e.g., "Headline", "ProductName")

Filter by `title` contains the asset type keyword (e.g., "square post", "story", "email header").

---

## Autofill (Enterprise)

Populates a brand template's variable fields and creates a new design:

```
POST /autofills
{
  "brand_template_id": "<template_id>",
  "title": "Summer Sale — Post 1",
  "data": {
    "Headline": { "type": "text", "text": "Summer Sale: 30% off candles" },
    "ProductImage": { "type": "image", "asset_id": "<uploaded_asset_id>" }
  }
}
```

Response: `{ "job": { "id": "<job_id>", "status": "queued" } }`

Poll `GET /autofills/{job_id}` until `status == "success"`. The response
includes `result.design.id` — use this for export.

---

## Design copy (Pro/Teams)

There is no direct "copy template" endpoint for Pro/Teams users. Workflow:

1. `GET /designs?ownership=any&query={template name}` — list designs by name
2. Show top 3 to user; get confirmation
3. `POST /designs` with `asset_type` to create a blank design of the right
   dimensions, then describe what the user needs to update manually in Canva.

Pro/Teams asset generation is semi-manual: Claude creates the design shell and
populates what the API allows; the user applies brand-specific edits in Canva
and returns the design ID for export.

---

## Asset upload

Use when the brief references product photos stored on the user's Desktop or
file system.

**Step 1 — Initialize upload:**
```
POST /asset-uploads
{ "name_base64": "<base64(filename)>", "types": ["image/jpeg"] }
```
Response: `{ "job": { "id": "<job_id>" }, "upload_url": "<presigned_s3_url>" }` 

**Step 2 — Upload file:**
```
PUT <upload_url>
Content-Type: image/jpeg
Body: <raw file bytes>
```

**Step 3 — Poll until ready:**
`GET /asset-uploads/{job_id}` → wait for `status == "success"` → capture `asset.id`.

Maximum file size: 100 MB. Supported types: `image/jpeg`, `image/png`, `image/webp`.

---

## Export

**Why export every design:** the autofill response thumbnail returned at
`design.canva.ai/...` is a short-lived authenticated CDN URL — it expires
within minutes and renders as a broken "Show Image" placeholder if embedded
in a markdown image after expiry. The `POST /exports` output is a
**permanent URL** that's safe to embed in chat previews, attach to HubSpot
posts, and share with the owner.

Always export each design after generation, before showing previews.

```
POST /exports
{
  "design_id": "<design_id>",
  "format": {
    "type": "png",
    "export_quality": "regular",
    "pages": [1]
  }
}
```

Poll `GET /exports/{job_id}` until `status == "success"`. Response includes
`urls[]` — use `urls[0]` as the preview link and HubSpot attachment URL.

**Canva MCP equivalents** (when using Cowork's Canva connector instead of
direct REST):

| Need | MCP tool | Returns |
|------|---------|---------|
| Permanent preview URL | `export-design` | Permanent download URL (safe to embed) |
| Per-page thumbnail (more stable than autofill response, not permanent) | `get-design-thumbnail` | Page thumbnail URL |
| Design metadata only | `get-design` | Title, owner, page count, thumbnail |
| Upload from owner's machine | `upload-asset-from-url` | `asset_id` (one URL per call) |

**Format guidance by channel:**

| Channel | Type | Dimensions |
|---------|------|-----------|
| Instagram feed | `png` | 1080×1080 (square) |
| Instagram story / Reels cover | `png` | 1080×1920 |
| Facebook feed | `png` | 1200×630 |
| Email header | `png` | 600×200 |

---

## Rate limits & generation budgeting

**Hard limit:** 100 requests per minute per token.

**Cost per design:** ~5 API calls — 1 `POST /autofills` + 1 `POST /exports`
+ ~3 polling rounds (`GET /autofills/{job_id}`, `GET /exports/{job_id}`).
Polling cadence should be 3-5 seconds; faster polling burns quota without
speeding up completion.

**Safe ceiling:** ~15-20 designs per minute leaves comfortable headroom
under the 100 req/min cap.

**Recommended pacing (used by Stage 3):**

```
3 candidates per row × 1 row at a time × 30s gap between rows
= 6 designs (~30 API calls) per 30 seconds
= 12 designs / minute, about half the ceiling
```

**Pre-flight budget formula:**

```
total_designs = (Canva-bound rows) × (candidates per row, default 3)
total_api_calls ≈ total_designs × 5
generation_time ≈ (total_designs / 12) minutes
```

**Back-off pattern for `RATE_LIMIT_EXCEEDED`:**

1. First hit in a session → wait 60s, retry that one candidate. Treats
   the error as a transient spike.
2. Second hit in the same session, or any `quota_exceeded` / daily-cap
   error → stop generation and surface progress to the owner. Do not
   retry. The skill asks the owner whether to (a) drop to 1 candidate
   per remaining row, (b) pause and resume in 60 minutes, or (c) stop
   and move to captions with what's already generated.

---

## Error codes

| Code | Meaning | What to do |
|------|---------|-----------|
| `PERMISSION_DENIED` | Scope missing or wrong tier | Check tier; ask user to reconnect Canva with correct scopes |
| `DESIGN_NOT_FOUND` | Wrong design ID | Re-list designs and confirm ID |
| `AUTOFILL_FIELD_NOT_FOUND` | Template field name mismatch | Call `GET /brand-templates/{id}` and re-read `dataset[].label` |
| `RATE_LIMIT_EXCEEDED` | Too many requests | First hit: wait 60s, retry once. Second hit: stop and ask owner (see Rate limits above) |
| `JOB_FAILED` | Async job failed | Check `job.error.message`; common cause is oversized asset |
````

</details>
