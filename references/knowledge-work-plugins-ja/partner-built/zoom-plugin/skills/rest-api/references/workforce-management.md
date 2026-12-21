# Zoomワークフォース管理API

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/workforce-management.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/workforce-management.md`

# Zoomワークフォース管理API

労働力管理のための定性エンドポイントの在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/workforce-management/methods/endpoints.json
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
| 投稿ナビゲーション | 5 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| 予測 | 2 |
| インポート | 2 |
| 組織グループ | 5 |
| レポート | 2 |
| スケジュール | 1 |

## タグによるエンドポイント

### 予測

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/workforce-management/forecasts` | リストの予測 | `Listforecasts` |
| GET | `/workforce-management/forecasts/{forecastId}/scheduling-groups/{schedulingGroupId}` | スケジュールグループへの予測 | `Getforecastofschedulinggroup` |

### インポート

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/workforce-management/imports/historical-queue-metrics` | 履歴キューメトリックをアップロードする | `Uploadhistoricalqueuemetrics` |
| GET | `/workforce-management/imports/{importId}/historical-queue-metrics` | 履歴キューメトリックのインポートメタデータを取得する | `Viewhistoricalqueuemetricimoprtmeta` |

### 組織グループ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/workforce-management/organizational-groups` | 複数の組織グループをゲット | `getMultipleOrganizationalGroups` |
| POST | `/workforce-management/organizational-groups` | 組織グループを作成する | `createOrganizationalGroup` |
| DELETE | `/workforce-management/organizational-groups/{organizationalGroupId}` | 組織グループを削除します。 | `deleteOrganizationalGroup` |
| GET | `/workforce-management/organizational-groups/{organizationalGroupId}` | 組織グループを1つ取得 | `getOrganizationalGroup` |
| PATCH | `/workforce-management/organizational-groups/{organizationalGroupId}` | 組織グループを更新 | `updateOrganizationalGroup` |

### レポート

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/workforce-management/reports/adherence/agents` | リストエージェントの遵守データ | `listAdherenceAgents` |
| GET | `/workforce-management/reports/schedules/agents` | スケジュールエージェントをすべてリスト | `listScheduleAgents` |

### スケジュール

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/workforce-management/schedules/agents` | スケジュールエージェントをすべてリスト | `listSchedules` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Workforce Management API

Authoritative endpoint inventory for Workforce Management. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/workforce-management/methods/endpoints.json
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
| Tags | 5 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Forecasts | 2 |
| Imports | 2 |
| Organizational Groups | 5 |
| Reports | 2 |
| Schedules | 1 |

## Endpoints by Tag

### Forecasts

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/workforce-management/forecasts` | List forecasts | `Listforecasts` |
| GET | `/workforce-management/forecasts/{forecastId}/scheduling-groups/{schedulingGroupId}` | Get a forecast for a scheduling group | `Getforecastofschedulinggroup` |

### Imports

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/workforce-management/imports/historical-queue-metrics` | Upload historical queue metrics | `Uploadhistoricalqueuemetrics` |
| GET | `/workforce-management/imports/{importId}/historical-queue-metrics` | Get historical queue metrics import metadata | `Viewhistoricalqueuemetricimoprtmeta` |

### Organizational Groups

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/workforce-management/organizational-groups` | Get multiple organizational groups | `getMultipleOrganizationalGroups` |
| POST | `/workforce-management/organizational-groups` | Create an organizational group | `createOrganizationalGroup` |
| DELETE | `/workforce-management/organizational-groups/{organizationalGroupId}` | Delete organizational group | `deleteOrganizationalGroup` |
| GET | `/workforce-management/organizational-groups/{organizationalGroupId}` | Get a single organizational group | `getOrganizationalGroup` |
| PATCH | `/workforce-management/organizational-groups/{organizationalGroupId}` | Update an organizational group | `updateOrganizationalGroup` |

### Reports

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/workforce-management/reports/adherence/agents` | List agents' adherence data | `listAdherenceAgents` |
| GET | `/workforce-management/reports/schedules/agents` | List all schedule agents | `listScheduleAgents` |

### Schedules

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/workforce-management/schedules/agents` | List all schedule agents | `listSchedules` |
````

</details>
