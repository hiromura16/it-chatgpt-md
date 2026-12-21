# Zoomクリップ API

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/clips.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/clips.md`

# Zoomクリップ API

クリップの正規エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/clips/methods/endpoints.json
- ベース URL: `https://api.zoom.us/`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 13 |
| パステンプレート | 11 |
| 投稿ナビゲーション | 7 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| クリップ | 3 |
| コラボレーション | 1 |
| とりあえず | 2 |
| 資料ダウンロード | 1 |
| シングル | 1 |
| トランスファー | 2 |
| 投稿ナビゲーション | 3 |

## タグによるエンドポイント

### クリップ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/clips` | すべてのクリップをリスト | `GetUserClips` |
| GET | `/clips/{clipId}` | クリップをゲット | `GetClipById` |
| GET | `/clips/{clipId}/collaborators` | クリップのコラボレーターを入手 | `GetClipCollaborators` |

### コラボレーション

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/clips/{clipId}/collaborators` | クリップからコラビエーターを削除します。 | `DeleteCollaborator` |

### とりあえず

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/clips/{clipId}/comments` | クリップコメントをリストする | `Listclipcomments` |
| DELETE | `/clips/{clipId}/comments/{commentId}` | コメントを削除 | `Deleteacomment` |

### 資料ダウンロード

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/clips/{clipId}/download` | クリップをダウンロード | `downloadClip` |

### シングル

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/clips/{clipId}` | クリップを削除(ソフト削除) | `DeleteClip` |

### トランスファー

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/clips/transfers` | クリップの所有者を転送する | `Transferclipsowner` |
| GET | `/clips/transfers/{taskId}` | タスクステータスのチェックを転送する | `Transfertaskstatuscheck` |

### 投稿ナビゲーション

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/clips/files` | クリップファイルをアップロードする | `UploadClipFile` |
| POST | `/clips/files/multipart` | クリップのマルチパートファイルをアップロードする | `UploadIqMultipartClipFile` |
| POST | `/clips/files/multipart/upload_events` | クリップ用のマルチパートファイルアップロードを初期化して完了 | `InitiateAndCompleteAClipMultipartUpload.` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Clips API

Authoritative endpoint inventory for Clips. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/clips/methods/endpoints.json
- Base URL: `https://api.zoom.us/`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 13 |
| Path templates | 11 |
| Tags | 7 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Clips | 3 |
| Collaborator | 1 |
| Comment | 2 |
| Download | 1 |
| Single | 1 |
| Transfer | 2 |
| Upload | 3 |

## Endpoints by Tag

### Clips

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/clips` | List all clips | `GetUserClips` |
| GET | `/clips/{clipId}` | Get a clip | `GetClipById` |
| GET | `/clips/{clipId}/collaborators` | Get collaborators of a clip | `GetClipCollaborators` |

### Collaborator

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/clips/{clipId}/collaborators` | Remove the collaborator from a clip | `DeleteCollaborator` |

### Comment

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/clips/{clipId}/comments` | List clip comments | `Listclipcomments` |
| DELETE | `/clips/{clipId}/comments/{commentId}` | Delete a comment | `Deleteacomment` |

### Download

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/clips/{clipId}/download` | Download a clip | `downloadClip` |

### Single

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/clips/{clipId}` | Delete a clip(soft delete) | `DeleteClip` |

### Transfer

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/clips/transfers` | Transfer clips owner | `Transferclipsowner` |
| GET | `/clips/transfers/{taskId}` | Transfer task status check | `Transfertaskstatuscheck` |

### Upload

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/clips/files` | Upload clip file | `UploadClipFile` |
| POST | `/clips/files/multipart` | Upload clip multipart files | `UploadIqMultipartClipFile` |
| POST | `/clips/files/multipart/upload_events` | Initiate and complete the multipart file upload for a clip | `InitiateAndCompleteAClipMultipartUpload.` |
````

</details>
