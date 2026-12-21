# ZoomバーチャルエージェントAPI

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/virtual-agent.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/virtual-agent.md`

# ZoomバーチャルエージェントAPI

仮想エージェントの正規エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/virtual-agent/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 12 |
| パステンプレート | 9 |
| 投稿ナビゲーション | 2 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| 知識管理 | 7 |
| レポート | 5 |

## タグによるエンドポイント

### 知識管理

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/km/kbs/{kbId}/articles` | 投稿記事 | `GetArticles` |
| POST | `/km/kbs/{kbId}/articles` | 記事の作成 | `CreateArticle` |
| DELETE | `/km/kbs/{kbId}/articles/{articleId}` | 記事の削除 | `DeleteArticle` |
| GET | `/km/kbs/{kbId}/articles/{articleId}` | 投稿記事 | `GetArticle` |
| PUT | `/km/kbs/{kbId}/articles/{articleId}` | 更新記事 | `UpdateArticle` |
| POST | `/km/kbs/{kbId}/sync` | 同期リクエストを作成する | `CreateSyncRequest` |
| GET | `/km/kbs/{kbId}/sync/{syncId}` | 同期する | `GetSync` |

### レポート

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/virtual_agent/report/engagements` | ZVA エンゲージメントを得る | `GetZVAEngagements` |
| GET | `/virtual_agent/report/engagements/query_details` | ZVA クエリの詳細を取得する | `GetZVAQueryDetails` |
| GET | `/virtual_agent/report/engagements/variables` | ZVA変数の詳細を取得する | `GetZVAengagementvariabledetails` |
| GET | `/virtual_agent/report/surveys` | ZVA調査を入手 | `GetZVASurveys` |
| GET | `/virtual_agent/report/transcripts` | ZVAのトランスクリプトを入手する | `GetZVATranscripts` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Virtual Agent API

Authoritative endpoint inventory for Virtual Agent. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/virtual-agent/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 12 |
| Path templates | 9 |
| Tags | 2 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Knowledge Management | 7 |
| Report | 5 |

## Endpoints by Tag

### Knowledge Management

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/km/kbs/{kbId}/articles` | Get articles | `GetArticles` |
| POST | `/km/kbs/{kbId}/articles` | Create article | `CreateArticle` |
| DELETE | `/km/kbs/{kbId}/articles/{articleId}` | Delete article | `DeleteArticle` |
| GET | `/km/kbs/{kbId}/articles/{articleId}` | Get article | `GetArticle` |
| PUT | `/km/kbs/{kbId}/articles/{articleId}` | Update article | `UpdateArticle` |
| POST | `/km/kbs/{kbId}/sync` | Create sync request | `CreateSyncRequest` |
| GET | `/km/kbs/{kbId}/sync/{syncId}` | Get sync | `GetSync` |

### Report

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/virtual_agent/report/engagements` | Get ZVA engagements | `GetZVAEngagements` |
| GET | `/virtual_agent/report/engagements/query_details` | Get ZVA query details | `GetZVAQueryDetails` |
| GET | `/virtual_agent/report/engagements/variables` | Get ZVA variable details | `GetZVAengagementvariabledetails` |
| GET | `/virtual_agent/report/surveys` | Get ZVA Surveys | `GetZVASurveys` |
| GET | `/virtual_agent/report/transcripts` | Get ZVA transcripts | `GetZVATranscripts` |
````

</details>
