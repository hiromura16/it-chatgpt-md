# Zoomヘルスケア API

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/healthcare.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/healthcare.md`

# Zoomヘルスケア API

ヘルスケアの認証エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/healthcare/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 3 |
| パステンプレート | 2 |
| 投稿ナビゲーション | 1 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| 臨床ノート | 3 |

## タグによるエンドポイント

### 臨床ノート

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/clinical_notes/notes` | 臨床ノートをリストする | `GetClinicalNote` |
| GET | `/clinical_notes/notes/{noteId}` | 臨床ノートを入手 | `GetaClinicalNote` |
| PATCH | `/clinical_notes/notes/{noteId}` | 臨床ノートの更新 | `UpdateClinicalNote` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Healthcare API

Authoritative endpoint inventory for Healthcare. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/healthcare/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 3 |
| Path templates | 2 |
| Tags | 1 |

## Tag Index

| Tag | Operations |
|-----|------------|
| clinicalnotes | 3 |

## Endpoints by Tag

### clinicalnotes

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/clinical_notes/notes` | List clinical notes | `GetClinicalNote` |
| GET | `/clinical_notes/notes/{noteId}` | Get a Clinical Note | `GetaClinicalNote` |
| PATCH | `/clinical_notes/notes/{noteId}` | Update a Clinical Note | `UpdateClinicalNote` |
````

</details>
