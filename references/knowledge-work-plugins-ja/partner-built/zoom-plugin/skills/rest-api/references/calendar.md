# ZoomカレンダーAPI

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/calendar.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/calendar.md`

# ZoomカレンダーAPI

カレンダーの正規エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/calendar/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 28 |
| パステンプレート | 16 |
| 投稿ナビゲーション | 7 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| サインイン | 5 |
| カレンダーリスト | 5 |
| カレンダー | 4 |
| 彩色彩色 | 1 |
| イベント情報 | 9 |
| ノンバス | 1 |
| 設定 | 3 |

## タグによるエンドポイント

### サインイン

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/calendars/{calId}/acl` | 指定したカレンダーの ACL ルールを一覧表示 | `Listacl` |
| POST | `/calendars/{calId}/acl` | ACLルールを新規作成 | `Insertacl` |
| DELETE | `/calendars/{calId}/acl/{aclId}` | 既存の ACL ルールを削除 | `Deleteacl` |
| GET | `/calendars/{calId}/acl/{aclId}` | 指定された ACL ルールを取得する | `Getacl` |
| PATCH | `/calendars/{calId}/acl/{aclId}` | 指定された ACL ルールを更新する | `Patchacl` |

### カレンダーリスト

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/calendars/users/{userIdentifier}/calendarList` | ユーザーのカレンダーを一覧表示する カレンダーリスト | `ListcalendarList` |
| POST | `/calendars/users/{userIdentifier}/calendarList` | ユーザーのカレンダーに既存のカレンダーを入力リスト | `InsertcalendarList` |
| DELETE | `/calendars/users/{userIdentifier}/calendarList/{calendarId}` | ユーザーのカレンダーから既存のカレンダーを削除します。 | `DeletecalendarList` |
| GET | `/calendars/users/{userIdentifier}/calendarList/{calendarId}` | ユーザーのカレンダーから指定したカレンダーをゲットする | `GetcalendarList` |
| PATCH | `/calendars/users/{userIdentifier}/calendarList/{calendarId}` | ユーザーのカレンダーに既存のカレンダーを更新するリスト | `PatchcalendarList` |

### カレンダー

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/calendars` | 新規二次カレンダーを作成する | `Insertcalendar` |
| DELETE | `/calendars/{calId}` | ユーザーが保有するカレンダーを削除します。 | `Deletecalendar` |
| GET | `/calendars/{calId}` | 指定されたカレンダーを入手する | `Getcalendar` |
| PATCH | `/calendars/{calId}` | 指定したカレンダーを更新 | `Patchcalendar` |

### 彩色彩色

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/calendars/colors` | カレンダーやイベントのカラー定義を入手 | `Getcolor` |

### イベント情報

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/calendars/{calId}/events` | 指定されたカレンダーにイベントをリストする | `Listevent` |
| POST | `/calendars/{calId}/events` | 指定したカレンダーに新しいイベントをインサートする | `Insertevent` |
| POST | `/calendars/{calId}/events/import` | 指定されたカレンダーにイベントをインポートする | `Importevent` |
| POST | `/calendars/{calId}/events/quickAdd` | 指定したカレンダーにイベントをすばやく追加 | `Quickaddevent` |
| DELETE | `/calendars/{calId}/events/{eventId}` | 指定したカレンダーから既存のイベントを削除します | `Deleteevent` |
| GET | `/calendars/{calId}/events/{eventId}` | 指定されたカレンダーで指定したイベントをゲット | `Getevent` |
| PATCH | `/calendars/{calId}/events/{eventId}` | 指定したカレンダーに指定されたイベントを更新する | `Patchevent` |
| GET | `/calendars/{calId}/events/{eventId}/instances` | 指定された再発イベントのすべてのインスタンスをリスト | `Instanceevent` |
| POST | `/calendars/{calId}/events/{eventId}/move` | カレンダーから指定したイベントを別の指定されたカレンダーに移動します | `Moveevent` |

### ノンバス

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/calendars/freeBusy` | カレンダーのセットのためのフリーバス情報を取り込む | `Queryfreebusy` |

### 設定

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/calendars/users/{userIdentifier}/settings` | 認証されたユーザーのすべてのユーザーカレンダー設定をリスト | `Listsettings` |
| GET | `/calendars/users/{userIdentifier}/settings/{settingId}` | 認証されたユーザーの指定したユーザーカレンダー設定を取得します。 | `Getsetting` |
| PATCH | `/calendars/users/{userIdentifier}/settings/{settingId}` | 認証されたユーザーの指定したユーザーカレンダー設定をパッチ表示 | `Patchsetting` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Calendar API

Authoritative endpoint inventory for Calendar. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/calendar/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 28 |
| Path templates | 16 |
| Tags | 7 |

## Tag Index

| Tag | Operations |
|-----|------------|
| acl | 5 |
| calendar list | 5 |
| calendars | 4 |
| colors | 1 |
| events | 9 |
| freebusy | 1 |
| settings | 3 |

## Endpoints by Tag

### acl

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/calendars/{calId}/acl` | List ACL rules of specified calendar | `Listacl` |
| POST | `/calendars/{calId}/acl` | Create a new ACL rule | `Insertacl` |
| DELETE | `/calendars/{calId}/acl/{aclId}` | Delete an existing ACL rule | `Deleteacl` |
| GET | `/calendars/{calId}/acl/{aclId}` | Get the specified ACL rule | `Getacl` |
| PATCH | `/calendars/{calId}/acl/{aclId}` | Update the specified ACL rule | `Patchacl` |

### calendar list

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/calendars/users/{userIdentifier}/calendarList` | List the calendars in the user's own calendarList | `ListcalendarList` |
| POST | `/calendars/users/{userIdentifier}/calendarList` | Insert an existing calendar to the user's own calendarList | `InsertcalendarList` |
| DELETE | `/calendars/users/{userIdentifier}/calendarList/{calendarId}` | Delete an existing calendar from the user's own calendarList | `DeletecalendarList` |
| GET | `/calendars/users/{userIdentifier}/calendarList/{calendarId}` | Get a specified calendar from the user's own calendarList | `GetcalendarList` |
| PATCH | `/calendars/users/{userIdentifier}/calendarList/{calendarId}` | Update an existing calendar in the user's own calendarList | `PatchcalendarList` |

### calendars

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/calendars` | Create a new secondary calendar | `Insertcalendar` |
| DELETE | `/calendars/{calId}` | Delete a calendar owned by a user | `Deletecalendar` |
| GET | `/calendars/{calId}` | Get the specified calendar | `Getcalendar` |
| PATCH | `/calendars/{calId}` | Update the specified calendar | `Patchcalendar` |

### colors

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/calendars/colors` | Get the color definitions for calendars and events | `Getcolor` |

### events

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/calendars/{calId}/events` | List events on the specified calendar | `Listevent` |
| POST | `/calendars/{calId}/events` | Insert a new event to the specified calendar | `Insertevent` |
| POST | `/calendars/{calId}/events/import` | Import event to the specified calendar | `Importevent` |
| POST | `/calendars/{calId}/events/quickAdd` | Quick add an event to the specified calendar | `Quickaddevent` |
| DELETE | `/calendars/{calId}/events/{eventId}` | Delete an existing event from the specified calendar | `Deleteevent` |
| GET | `/calendars/{calId}/events/{eventId}` | Get the specified event on the specified calendar | `Getevent` |
| PATCH | `/calendars/{calId}/events/{eventId}` | Update the specified event on the specified calendar | `Patchevent` |
| GET | `/calendars/{calId}/events/{eventId}/instances` | List all instances of the specified recurring event | `Instanceevent` |
| POST | `/calendars/{calId}/events/{eventId}/move` | Move the specified event from a calendar to another specified calendar | `Moveevent` |

### freebusy

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/calendars/freeBusy` | Query freebusy information for a set of calendars | `Queryfreebusy` |

### settings

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/calendars/users/{userIdentifier}/settings` | List all user calendar settings of the authenticated user | `Listsettings` |
| GET | `/calendars/users/{userIdentifier}/settings/{settingId}` | Get the specified user calendar settings of the authenticated user | `Getsetting` |
| PATCH | `/calendars/users/{userIdentifier}/settings/{settingId}` | Patch the specified user calendar settings of the authenticated user | `Patchsetting` |
````

</details>
