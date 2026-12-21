# ZoomSCIM2 API

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/scim2.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/scim2.md`

# ZoomSCIM2 API

SCIM2の認証エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/scim2/methods/endpoints.json
- ベース URL: `https://api.zoom.us`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 11 |
| パステンプレート | 4 |
| 投稿ナビゲーション | 2 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| グループ会社 | 5 |
| ユーザー | 6 |

## タグによるエンドポイント

### グループ会社

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/scim2/Groups` | リストグループ | `groupSCIM2List` |
| POST | `/scim2/Groups` | グループを作成する | `groupScim2Create` |
| DELETE | `/scim2/Groups/{groupId}` | グループを削除します。 | `groupSCIM2Delete` |
| GET | `/scim2/Groups/{groupId}` | グループをゲット | `groupSCIM2Get` |
| PATCH | `/scim2/Groups/{groupId}` | グループを更新する | `groupSCIM2Update` |

### ユーザー

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/scim2/Users` | ユーザリスト | `userSCIM2List` |
| POST | `/scim2/Users` | ユーザを作成する | `userScim2Create` |
| DELETE | `/scim2/Users/{userId}` | ユーザを削除 | `userSCIM2Delete` |
| GET | `/scim2/Users/{userId}` | ユーザを取得する | `userSCIM2Get` |
| PATCH | `/scim2/Users/{userId}` | ユーザを無効化 | `userADSCIM2Deactivate` |
| PUT | `/scim2/Users/{userId}` | ユーザの更新 | `userSCIM2Update` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom SCIM2 API

Authoritative endpoint inventory for SCIM2. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/scim2/methods/endpoints.json
- Base URL: `https://api.zoom.us`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 11 |
| Path templates | 4 |
| Tags | 2 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Group | 5 |
| User | 6 |

## Endpoints by Tag

### Group

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/scim2/Groups` | List groups | `groupSCIM2List` |
| POST | `/scim2/Groups` | Create a group | `groupScim2Create` |
| DELETE | `/scim2/Groups/{groupId}` | Delete a group | `groupSCIM2Delete` |
| GET | `/scim2/Groups/{groupId}` | Get a group | `groupSCIM2Get` |
| PATCH | `/scim2/Groups/{groupId}` | Update a group | `groupSCIM2Update` |

### User

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/scim2/Users` | List users | `userSCIM2List` |
| POST | `/scim2/Users` | Create a user | `userScim2Create` |
| DELETE | `/scim2/Users/{userId}` | Delete a user | `userSCIM2Delete` |
| GET | `/scim2/Users/{userId}` | Get a user | `userSCIM2Get` |
| PATCH | `/scim2/Users/{userId}` | Deactivate a user | `userADSCIM2Deactivate` |
| PUT | `/scim2/Users/{userId}` | Update a user | `userSCIM2Update` |
````

</details>
