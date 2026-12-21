# Zoomドキュメント API

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/zoom-docs.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/zoom-docs.md`

# Zoomドキュメント API

Zoomドキュメントの正規エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/zoom-docs/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 16 |
| パステンプレート | 11 |
| 投稿ナビゲーション | 6 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| コラボレーション | 4 |
| 輸出入 | 2 |
| ファイル管理 | 5 |
| ファイルのアップロード | 1 |
| 総合アクセス | 2 |
| インポート | 2 |

## タグによるエンドポイント

### コラボレーション

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/docs/files/{fileId}/collaborators` | ファイルの共同作業者をリスト | `ListCollaborators` |
| POST | `/docs/files/{fileId}/collaborators` | ファイルのコラビエーターを追加 | `AddCollaborators` |
| DELETE | `/docs/files/{fileId}/collaborators/{collaboratorId}` | ファイルのコラビエーターを削除します。 | `RemoveACollaborator` |
| PATCH | `/docs/files/{fileId}/collaborators/{collaboratorId}` | ファイルの共同作業者のロールを変更します | `ModifyCollaboratorRole` |

### 輸出入

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/docs/exports` | ファイルエクスポートを作成する | `Createafileexport` |
| GET | `/docs/exports/{exportId}/status` | ファイルエクスポートステータスの取得 | `Getfileexportstatus` |

### ファイル管理

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/docs/files` | 新規ファイルを作成する | `CreateDoc` |
| DELETE | `/docs/files/{fileId}` | ファイルの削除 | `DeleteFile` |
| GET | `/docs/files/{fileId}` | ファイルのメタデータを取得する | `QueryFileMetadata` |
| PATCH | `/docs/files/{fileId}` | ファイルのメタデータを変更する | `ModifyMetadata` |
| GET | `/docs/files/{fileId}/children` | ファイルのすべての子供をリストする | `ListAllChildren` |

### ファイルのアップロード

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/docs/file_uploads` | ドキュメントのインポートや添付ファイル用のファイルアップロードを作成する | `Uploadfilefordocsimportorattachments` |

### 総合アクセス

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/docs/files/{fileId}/general_access_setting` | ファイルの一般的なアクセス設定を取得する | `GetFileGeneralAccess` |
| PATCH | `/docs/files/{fileId}/general_access_setting` | ファイルの一般的なアクセス設定を変更 | `ModifyFileGeneralAccess` |

### インポート

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/docs/imports` | インポートで新しいファイルを作成する | `Createanewfilebyimport` |
| GET | `/docs/imports/{importId}/status` | ファイルのインポートステータスを取得する | `Getdocsfileimportstatus` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Docs API

Authoritative endpoint inventory for Zoom Docs. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/zoom-docs/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 16 |
| Path templates | 11 |
| Tags | 6 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Collaborator | 4 |
| Export | 2 |
| File Management | 5 |
| File Uploads | 1 |
| General Access | 2 |
| Import | 2 |

## Endpoints by Tag

### Collaborator

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/docs/files/{fileId}/collaborators` | List collaborators of a file | `ListCollaborators` |
| POST | `/docs/files/{fileId}/collaborators` | Add collaborators for a file | `AddCollaborators` |
| DELETE | `/docs/files/{fileId}/collaborators/{collaboratorId}` | Remove a collaborator from a file | `RemoveACollaborator` |
| PATCH | `/docs/files/{fileId}/collaborators/{collaboratorId}` | Modify a collaborator’s role on a file | `ModifyCollaboratorRole` |

### Export

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/docs/exports` | Create a file export | `Createafileexport` |
| GET | `/docs/exports/{exportId}/status` | Get file export status | `Getfileexportstatus` |

### File Management

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/docs/files` | Create a new file | `CreateDoc` |
| DELETE | `/docs/files/{fileId}` | Delete a file | `DeleteFile` |
| GET | `/docs/files/{fileId}` | Get metadata of a file | `QueryFileMetadata` |
| PATCH | `/docs/files/{fileId}` | Modify metadata of a file | `ModifyMetadata` |
| GET | `/docs/files/{fileId}/children` | List all children of a file | `ListAllChildren` |

### File Uploads

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/docs/file_uploads` | Create file upload for docs import or attachments | `Uploadfilefordocsimportorattachments` |

### General Access

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/docs/files/{fileId}/general_access_setting` | Get the general access setting of a file | `GetFileGeneralAccess` |
| PATCH | `/docs/files/{fileId}/general_access_setting` | Modify the general access setting of a file | `ModifyFileGeneralAccess` |

### Import

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/docs/imports` | Create a new file by import | `Createanewfilebyimport` |
| GET | `/docs/imports/{importId}/status` | Get file import status | `Getdocsfileimportstatus` |
````

</details>
