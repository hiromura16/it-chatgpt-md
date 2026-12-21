# ZoomスケジューラAPI

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/scheduler.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/scheduler.md`

# ZoomスケジューラAPI

正規エンドポイントのスケジューラ。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/scheduler/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 21 |
| パステンプレート | 13 |
| 投稿ナビゲーション | 9 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| アナリティクス | 1 |
| 利用条件 | 5 |
| ルーティングフォーム | 1 |
| スケジュールイベント | 5 |
| スケジュール | 5 |
| スケジュールリンク | 1 |
| 株式について | 1 |
| チーム | 1 |
| ユーザ名 | 1 |

## タグによるエンドポイント

### アナリティクス

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/scheduler/analytics` | レポート分析 | `report_analytics` |

### 利用条件

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/scheduler/availability` | 在庫状況を一覧表示 | `list_availability` |
| POST | `/scheduler/availability` | 不在な可用性 | `insert_availability` |
| DELETE | `/scheduler/availability/{availabilityId}` | 可用性の削除 | `delete_availability` |
| GET | `/scheduler/availability/{availabilityId}` | 空室状況を見る | `get_availability` |
| PATCH | `/scheduler/availability/{availabilityId}` | パッチの可用性 | `patch_availability` |

### ルーティングフォーム

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/scheduler/routing/forms/{formId}/response/{responseId}` | ルーティング応答を取得する | `Getroutingresponse` |

### スケジュールイベント

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/scheduler/events` | スケジュールされたイベントをリストする | `list_scheduled_events` |
| DELETE | `/scheduler/events/{eventId}` | スケジュールされたイベントの削除 | `delete_scheduled_events` |
| GET | `/scheduler/events/{eventId}` | スケジュールされたイベントをゲット | `get_scheduled_events` |
| PATCH | `/scheduler/events/{eventId}` | パッチスケジュールイベント | `patch_scheduled_events` |
| GET | `/scheduler/events/{eventId}/attendees/{attendeeId}` | スケジュールされたイベントの出席者をゲット | `get_scheduled_event_attendee` |

### スケジュール

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/scheduler/schedules` | スケジュール一覧 | `list_schedules` |
| POST | `/scheduler/schedules` | インサートスケジュール | `insert_schedule` |
| DELETE | `/scheduler/schedules/{scheduleId}` | スケジュールの削除 | `delete_schedules` |
| GET | `/scheduler/schedules/{scheduleId}` | スケジュールを取得する | `get_schedule` |
| PATCH | `/scheduler/schedules/{scheduleId}` | パッチスケジュール | `patch_schedule` |

### スケジュールリンク

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/scheduler/schedules/single_use_link` | シングルユースリンク | `single_use_link` |

### 株式について

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/scheduler/shares` | 株式の創出 | `create_shares` |

### チーム

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/scheduler/teams` | チーム一覧 | `Listteam` |

### ユーザ名

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/scheduler/users/{userId}` | ユーザ登録 | `get_user` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Scheduler API

Authoritative endpoint inventory for Scheduler. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/scheduler/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 21 |
| Path templates | 13 |
| Tags | 9 |

## Tag Index

| Tag | Operations |
|-----|------------|
| analytics | 1 |
| availability | 5 |
| Routing Forms | 1 |
| scheduled events | 5 |
| schedules | 5 |
| scheduling links | 1 |
| shares | 1 |
| team | 1 |
| users | 1 |

## Endpoints by Tag

### analytics

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/scheduler/analytics` | Report analytics | `report_analytics` |

### availability

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/scheduler/availability` | List availability | `list_availability` |
| POST | `/scheduler/availability` | Insert availability | `insert_availability` |
| DELETE | `/scheduler/availability/{availabilityId}` | Delete availability | `delete_availability` |
| GET | `/scheduler/availability/{availabilityId}` | Get availability | `get_availability` |
| PATCH | `/scheduler/availability/{availabilityId}` | Patch availability | `patch_availability` |

### Routing Forms

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/scheduler/routing/forms/{formId}/response/{responseId}` | get routing response | `Getroutingresponse` |

### scheduled events

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/scheduler/events` | List scheduled events | `list_scheduled_events` |
| DELETE | `/scheduler/events/{eventId}` | Delete scheduled events | `delete_scheduled_events` |
| GET | `/scheduler/events/{eventId}` | Get scheduled events | `get_scheduled_events` |
| PATCH | `/scheduler/events/{eventId}` | Patch scheduled events | `patch_scheduled_events` |
| GET | `/scheduler/events/{eventId}/attendees/{attendeeId}` | Get scheduled event attendee | `get_scheduled_event_attendee` |

### schedules

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/scheduler/schedules` | List schedules | `list_schedules` |
| POST | `/scheduler/schedules` | Insert schedules | `insert_schedule` |
| DELETE | `/scheduler/schedules/{scheduleId}` | Delete schedules | `delete_schedules` |
| GET | `/scheduler/schedules/{scheduleId}` | Get schedules | `get_schedule` |
| PATCH | `/scheduler/schedules/{scheduleId}` | Patch schedules | `patch_schedule` |

### scheduling links

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/scheduler/schedules/single_use_link` | Single use link | `single_use_link` |

### shares

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/scheduler/shares` | Create shares | `create_shares` |

### team

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/scheduler/teams` | List team | `Listteam` |

### users

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/scheduler/users/{userId}` | Get user | `get_user` |
````

</details>
