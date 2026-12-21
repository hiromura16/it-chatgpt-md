# Zoom品質管理 API

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/quality-management.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/quality-management.md`

# Zoom品質管理 API

品質管理のための定性エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/quality-management/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 6 |
| パステンプレート | 5 |
| 投稿ナビゲーション | 2 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| アンケート | 3 |
| インターアクション | 3 |

## タグによるエンドポイント

### アンケート

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/qm/automated_evaluations` | リスト自動評価 | `ListAutomatedEvaluations` |
| GET | `/qm/evaluation` | リスト評価 | `Listevaluations` |
| GET | `/qm/evaluation/{evaluationId}` | 評価の詳細を見る | `EvaluationDetail` |

### インターアクション

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/qm/interactions` | リストのインタラクション | `ListInteractions` |
| POST | `/qm/interactions` | 相互作用を追加 | `Addinteraction` |
| GET | `/qm/interactions/{interactionId}` | 対話のディテールを表示 | `InteractionDetail` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Quality Management API

Authoritative endpoint inventory for Quality Management. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/quality-management/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 6 |
| Path templates | 5 |
| Tags | 2 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Evaluations | 3 |
| Interactions | 3 |

## Endpoints by Tag

### Evaluations

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/qm/automated_evaluations` | List automated evaluations | `ListAutomatedEvaluations` |
| GET | `/qm/evaluation` | List evaluations | `Listevaluations` |
| GET | `/qm/evaluation/{evaluationId}` | View evaluation detail | `EvaluationDetail` |

### Interactions

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/qm/interactions` | List interactions | `ListInteractions` |
| POST | `/qm/interactions` | Add an interaction | `Addinteraction` |
| GET | `/qm/interactions/{interactionId}` | View interaction detail | `InteractionDetail` |
````

</details>
