# Zoomタスク API

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/tasks.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/tasks.md`

# Zoomタスク API

タスクの正規エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/tasks/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 14 |
| パステンプレート | 8 |
| 投稿ナビゲーション | 4 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| スタッフ | 3 |
| コラボレーション | 3 |
| とりあえず | 3 |
| タスク | 5 |

## タグによるエンドポイント

### スタッフ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/tasks/items/{taskId}/assignees` | タスクの割り当てを取得する | `GetAssigneesOfATask` |
| POST | `/tasks/items/{taskId}/assignees` | タスクに割り当てる | `addTasksAssignees` |
| DELETE | `/tasks/items/{taskId}/assignees/{userId}` | タスクからAssigneeを削除 | `removeTaskAssignee` |

### コラボレーション

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/tasks/items/{taskId}/collaborators` | タスクの協力者を取得する | `Getcollaboratorsofatask` |
| POST | `/tasks/items/{taskId}/collaborators` | 作業に協力者を追加 | `addTasksCollaborators` |
| DELETE | `/tasks/items/{taskId}/collaborators/{userId}` | タスクからコラビエーターを削除 | `removeTaskCollaborator` |

### とりあえず

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/tasks/items/{taskId}/comments` | タスクのコメントをゲット | `GetAV1TasksComment` |
| POST | `/tasks/items/{taskId}/comments` | タスクにコメントを追加する | `addComment` |
| DELETE | `/tasks/items/{taskId}/comments/{commentId}` | タスクのコメントを削除します | `DeleteTaskComment` |

### タスク

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/tasks/items` | タスクをリストする | `getMyTasks` |
| POST | `/tasks/items` | 新規タスクを作成する | `createTask` |
| DELETE | `/tasks/items/{taskId}` | タスクの削除 | `deleteTask` |
| GET | `/tasks/items/{taskId}` | タスクの詳細を取得する | `getTaskDetail` |
| PATCH | `/tasks/items/{taskId}` | タスクフィールドの更新 | `updateTask` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Tasks API

Authoritative endpoint inventory for Tasks. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/tasks/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 14 |
| Path templates | 8 |
| Tags | 4 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Assignee | 3 |
| Collaborator | 3 |
| Comment | 3 |
| Tasks | 5 |

## Endpoints by Tag

### Assignee

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/tasks/items/{taskId}/assignees` | Get assignees of a task | `GetAssigneesOfATask` |
| POST | `/tasks/items/{taskId}/assignees` | Add assignees to a task | `addTasksAssignees` |
| DELETE | `/tasks/items/{taskId}/assignees/{userId}` | Remove Assignee from task | `removeTaskAssignee` |

### Collaborator

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/tasks/items/{taskId}/collaborators` | Get collaborators of a task | `Getcollaboratorsofatask` |
| POST | `/tasks/items/{taskId}/collaborators` | Add collaborators to a task | `addTasksCollaborators` |
| DELETE | `/tasks/items/{taskId}/collaborators/{userId}` | Remove collaborator from task | `removeTaskCollaborator` |

### Comment

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/tasks/items/{taskId}/comments` | Get a task's comments | `GetAV1TasksComment` |
| POST | `/tasks/items/{taskId}/comments` | Add a comment to task | `addComment` |
| DELETE | `/tasks/items/{taskId}/comments/{commentId}` | Delete a task's comment | `DeleteTaskComment` |

### Tasks

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/tasks/items` | List tasks | `getMyTasks` |
| POST | `/tasks/items` | Create a new task | `createTask` |
| DELETE | `/tasks/items/{taskId}` | Delete a task | `deleteTask` |
| GET | `/tasks/items/{taskId}` | Get task details | `getTaskDetail` |
| PATCH | `/tasks/items/{taskId}` | Update task fields | `updateTask` |
````

</details>
