# ZoomホワイトボードAPI

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/whiteboard.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/whiteboard.md`

# ZoomホワイトボードAPI

Whiteboard の正規エンドポイント在庫。このファイルは、この製品領域の公式の Zoom API Hub OpenAPI ドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/whiteboard/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 32 |
| パステンプレート | 21 |
| 投稿ナビゲーション | 8 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| アーチメイト | 3 |
| コラボレーション | 4 |
| ドキュメント | 5 |
| 輸出入 | 3 |
| ファイル | 2 |
| インポート | 2 |
| 作品紹介 | 12 |
| 設定 | 1 |

## タグによるエンドポイント

### アーチメイト

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/whiteboards/sessions` | ホワイトボードのセッションをリスト | `Createwhiteboardsarchivefiles` |
| GET | `/whiteboards/sessions/activity/download/{path}` | Whiteboardsアクティビティファイルをダウンロード | `Downloadwhiteboardsactivityfile` |
| GET | `/whiteboards/sessions/{seesionId}` | ホワイトボードのセッションアクティビティをリスト | `Listwhiteboardsessionsarchivedfiles` |

### コラボレーション

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/whiteboards/{whiteboardId}/collaborator` | ホワイトボードのコラボレーターを入手 | `GetAWhiteboardCollaborator` |
| PATCH | `/whiteboards/{whiteboardId}/collaborator` | ホワイトボードのコラボレーション者を更新 | `UpdateAWhiteboardCollaborator` |
| POST | `/whiteboards/{whiteboardId}/collaborator` | ホワイトボードを新規ユーザーやチームチャットチャネルに共有します。 | `AddAWhiteboardCollaborator` |
| DELETE | `/whiteboards/{whiteboardId}/collaborator/{collaboratorId}` | ホワイトボードからコラビエーターを削除します。 | `DeleteAWhiteboardCollaborator` |

### ドキュメント

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/whiteboards` | すべてのホワイトボードをリスト | `ListWhiteboards` |
| POST | `/whiteboards` | 新しいホワイトボードを作成する | `newWhiteboardCreate` |
| DELETE | `/whiteboards/{whiteboardId}` | ホワイトボードを削除します。 | `DeleteAWhiteboard` |
| GET | `/whiteboards/{whiteboardId}` | ホワイトボードを入手 | `GetAWhiteboard` |
| PUT | `/whiteboards/{whiteboardId}` | ホワイトボードの基本的な情報を更新する | `UpdateAWhiteboardMetadata` |

### 輸出入

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/whiteboards/export` | ホワイトボードのエクスポートを作成する | `Createwhiteboardsexport` |
| GET | `/whiteboards/export/task/{taskId}` | ホワイトボードのエクスポートをダウンロード | `Downloadwhiteboardexport` |
| GET | `/whiteboards/export/task/{taskId}/status` | ホワイトボードのエクスポート生成ステータスを取得する | `Getwhiteboardexportdatagenerationstatus` |

### ファイル

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/whiteboards/files` | アップロードファイル ホワイトボードのインポート | `Uploadfileforwhiteboardimport` |
| GET | `/whiteboards/{whiteboardId}/files/{fileId}` | インポートされたホワイトボードファイルのダウンロード | `Downloadembeddedwhiteboardfile` |

### インポート

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/whiteboards/import` | インポートで新しいホワイトボードを作成する | `CreateWhiteboardImport` |
| GET | `/whiteboards/import/{taskId}/status` | ホワイトボードのインポートステータスを取得する | `GetWhiteboardimportstatus` |

### 作品紹介

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/whiteboards/projects` | すべてのプロジェクトをリスト | `Listallprojects` |
| POST | `/whiteboards/projects` | 新規プロジェクトの作成 | `Createproject` |
| DELETE | `/whiteboards/projects/{projectId}` | プロジェクトを削除 | `Deleteproject` |
| GET | `/whiteboards/projects/{projectId}` | プロジェクトをゲット | `Getaproject` |
| PATCH | `/whiteboards/projects/{projectId}` | プロジェクト基本情報の更新 | `Updateproject` |
| GET | `/whiteboards/projects/{projectId}/collaborators` | プロジェクトを共同作業員に取得 | `Getcollaboratorsofaproject` |
| PATCH | `/whiteboards/projects/{projectId}/collaborators` | プロジェクト連携者を更新 | `Updateprojectcollaborators` |
| POST | `/whiteboards/projects/{projectId}/collaborators` | プロジェクトを新規ユーザーに共有する | `Shareaprojecttonewusers` |
| DELETE | `/whiteboards/projects/{projectId}/collaborators/{collaboratorId}` | プロジェクトからコラビエーターを削除します。 | `Removethecollaboratorfromaproject` |
| GET | `/whiteboards/projects/{projectId}/subprojects` | リストサブプロジェクト | `listSubProjects` |
| DELETE | `/whiteboards/projects/{projectId}/whiteboards` | プロジェクトからホワイトボードを削除 | `Removewhiteboardsfromaproject` |
| POST | `/whiteboards/projects/{projectId}/whiteboards` | ホワイトボードをプロジェクトに移動 | `Movewhiteboardstoproject` |

### 設定

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| PATCH | `/whiteboards/{whiteboardId}/share_setting` | ホワイトボード共有の設定を更新 | `UpdateAWhiteboardShareSetting` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Whiteboard API

Authoritative endpoint inventory for Whiteboard. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/whiteboard/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 32 |
| Path templates | 21 |
| Tags | 8 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Archiving | 3 |
| Collaborator | 4 |
| Document | 5 |
| Export | 3 |
| File | 2 |
| Import | 2 |
| Project | 12 |
| Settings | 1 |

## Endpoints by Tag

### Archiving

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/whiteboards/sessions` | List whiteboards sessions | `Createwhiteboardsarchivefiles` |
| GET | `/whiteboards/sessions/activity/download/{path}` | Download Whiteboards activity file | `Downloadwhiteboardsactivityfile` |
| GET | `/whiteboards/sessions/{seesionId}` | List whiteboard sessions activities | `Listwhiteboardsessionsarchivedfiles` |

### Collaborator

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/whiteboards/{whiteboardId}/collaborator` | Get collaborators of a whiteboard | `GetAWhiteboardCollaborator` |
| PATCH | `/whiteboards/{whiteboardId}/collaborator` | Update whiteboard collaborators | `UpdateAWhiteboardCollaborator` |
| POST | `/whiteboards/{whiteboardId}/collaborator` | Share a whiteboard to new users or team chat channels. | `AddAWhiteboardCollaborator` |
| DELETE | `/whiteboards/{whiteboardId}/collaborator/{collaboratorId}` | Remove the collaborator from a whiteboard | `DeleteAWhiteboardCollaborator` |

### Document

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/whiteboards` | List all whiteboards | `ListWhiteboards` |
| POST | `/whiteboards` | Create a new whiteboard | `newWhiteboardCreate` |
| DELETE | `/whiteboards/{whiteboardId}` | Delete a whiteboard | `DeleteAWhiteboard` |
| GET | `/whiteboards/{whiteboardId}` | Get a whiteboard | `GetAWhiteboard` |
| PUT | `/whiteboards/{whiteboardId}` | Update whiteboard basic information | `UpdateAWhiteboardMetadata` |

### Export

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/whiteboards/export` | Create whiteboard export | `Createwhiteboardsexport` |
| GET | `/whiteboards/export/task/{taskId}` | Download whiteboard export | `Downloadwhiteboardexport` |
| GET | `/whiteboards/export/task/{taskId}/status` | Get whiteboard export generation status | `Getwhiteboardexportdatagenerationstatus` |

### File

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/whiteboards/files` | Upload file for whiteboard import | `Uploadfileforwhiteboardimport` |
| GET | `/whiteboards/{whiteboardId}/files/{fileId}` | Download Imported Whiteboard File | `Downloadembeddedwhiteboardfile` |

### Import

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/whiteboards/import` | Create a new whiteboard by import | `CreateWhiteboardImport` |
| GET | `/whiteboards/import/{taskId}/status` | Get whiteboard import status | `GetWhiteboardimportstatus` |

### Project

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/whiteboards/projects` | List all projects | `Listallprojects` |
| POST | `/whiteboards/projects` | Create a new project | `Createproject` |
| DELETE | `/whiteboards/projects/{projectId}` | Delete a project | `Deleteproject` |
| GET | `/whiteboards/projects/{projectId}` | Get a project | `Getaproject` |
| PATCH | `/whiteboards/projects/{projectId}` | Update project basic information | `Updateproject` |
| GET | `/whiteboards/projects/{projectId}/collaborators` | Get collaborators of a project | `Getcollaboratorsofaproject` |
| PATCH | `/whiteboards/projects/{projectId}/collaborators` | Update project collaborators | `Updateprojectcollaborators` |
| POST | `/whiteboards/projects/{projectId}/collaborators` | Share a project to new users | `Shareaprojecttonewusers` |
| DELETE | `/whiteboards/projects/{projectId}/collaborators/{collaboratorId}` | Remove the collaborator from a project | `Removethecollaboratorfromaproject` |
| GET | `/whiteboards/projects/{projectId}/subprojects` | List subprojects | `listSubProjects` |
| DELETE | `/whiteboards/projects/{projectId}/whiteboards` | Remove whiteboards from a project | `Removewhiteboardsfromaproject` |
| POST | `/whiteboards/projects/{projectId}/whiteboards` | Move whiteboards to a project | `Movewhiteboardstoproject` |

### Settings

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| PATCH | `/whiteboards/{whiteboardId}/share_setting` | Update whiteboard share setting | `UpdateAWhiteboardShareSetting` |
````

</details>
