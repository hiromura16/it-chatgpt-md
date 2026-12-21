# Zoom会議ルームコネクタAPI

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/crc.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/crc.md`

# Zoom会議ルームコネクタAPI

会議室コネクタの正規エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/crc/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 20 |
| パステンプレート | 9 |
| 投稿ナビゲーション | 5 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| アカウント | 2 |
| Api のコネクター | 7 |
| Cisco/Polycom ルーム | 5 |
| 参加資格 | 1 |
| ルームテンプレート | 5 |

## タグによるエンドポイント

### アカウント

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/crc/managed_rooms/account_setting` | Cisco/Polycom ルームアカウント設定 | `getCiscoPolycomRoomAccountSetting` |
| PATCH | `/crc/managed_rooms/account_setting` | Cisco/Polycom ルームアカウント設定を更新 | `UpdateCiscoPolycomRoomAccountSetting` |

### Api のコネクター

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/crc/api_connectors` | API コネクタをリスト | `GetListAPIConnectors` |
| POST | `/crc/api_connectors` | API コネクタを作成する | `CreateAPIConnector` |
| DELETE | `/crc/api_connectors/{connectorId}` | API コネクタの削除 | `DeleteAPIConnector` |
| GET | `/crc/api_connectors/{connectorId}` | API コネクタを入手 | `GetAPIConnector` |
| PATCH | `/crc/api_connectors/{connectorId}` | API コネクタの更新 | `UpdateAPIConnector` |
| GET | `/crc/api_connectors/{connectorId}/private_key` | API コネクタのプライベートキーを取得する | `GetanAPIConnector'sprivatekey` |
| PATCH | `/crc/api_connectors/{connectorId}/private_key` | API コネクタのプライベートキーを更新 | `UpdateAPIConnectorPrivateKey` |

### Cisco/Polycom ルーム

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/crc/managed_rooms` | リスト管理された部屋 | `ListManagedRooms` |
| POST | `/crc/managed_rooms` | 管理された部屋を作成する | `CreateaManagedRoom` |
| DELETE | `/crc/managed_rooms/{deviceId}` | 管理された部屋を削除 | `Deleteamanagedroom` |
| GET | `/crc/managed_rooms/{deviceId}` | 管理された部屋を入手する | `GetaManagedRoom` |
| PATCH | `/crc/managed_rooms/{deviceId}` | 管理された部屋を更新する | `UpdateaManagedRoom` |

### 参加資格

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/crc/participant_identifier_code` | 参加者識別コードの取得 | `get_participant_identifier_code` |

### ルームテンプレート

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/crc/room_templates` | リストルームテンプレート | `ListRoomTemplates` |
| POST | `/crc/room_templates` | ルームテンプレートを作成する | `CreateaRoomTemplate` |
| DELETE | `/crc/room_templates/{templateId}` | ルームテンプレートの削除 | `Deletearoomtemplate` |
| GET | `/crc/room_templates/{templateId}` | ルームテンプレートを入手 | `GetaRoomTemplate` |
| PATCH | `/crc/room_templates/{templateId}` | ルームテンプレートの更新 | `UpdateaRoomTemplate` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Conference Room Connector API

Authoritative endpoint inventory for Conference Room Connector. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/crc/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 20 |
| Path templates | 9 |
| Tags | 5 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Account | 2 |
| Api Connector | 7 |
| Cisco/Polycom Rooms | 5 |
| Participant | 1 |
| Room Template | 5 |

## Endpoints by Tag

### Account

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/crc/managed_rooms/account_setting` | Get Cisco/Polycom Room Account Setting | `getCiscoPolycomRoomAccountSetting` |
| PATCH | `/crc/managed_rooms/account_setting` | Update Cisco/Polycom Room Account Setting | `UpdateCiscoPolycomRoomAccountSetting` |

### Api Connector

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/crc/api_connectors` | List API Connectors | `GetListAPIConnectors` |
| POST | `/crc/api_connectors` | Create an API Connector | `CreateAPIConnector` |
| DELETE | `/crc/api_connectors/{connectorId}` | Delete an API Connector | `DeleteAPIConnector` |
| GET | `/crc/api_connectors/{connectorId}` | Get an API Connector | `GetAPIConnector` |
| PATCH | `/crc/api_connectors/{connectorId}` | Update an API Connector | `UpdateAPIConnector` |
| GET | `/crc/api_connectors/{connectorId}/private_key` | Get an API Connector's private key | `GetanAPIConnector'sprivatekey` |
| PATCH | `/crc/api_connectors/{connectorId}/private_key` | Update an API Connector's private key | `UpdateAPIConnectorPrivateKey` |

### Cisco/Polycom Rooms

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/crc/managed_rooms` | List Managed Rooms | `ListManagedRooms` |
| POST | `/crc/managed_rooms` | Create a Managed Room | `CreateaManagedRoom` |
| DELETE | `/crc/managed_rooms/{deviceId}` | Delete a managed room | `Deleteamanagedroom` |
| GET | `/crc/managed_rooms/{deviceId}` | Get a Managed Room | `GetaManagedRoom` |
| PATCH | `/crc/managed_rooms/{deviceId}` | Update a Managed Room | `UpdateaManagedRoom` |

### Participant

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/crc/participant_identifier_code` | Get participant identifier code | `get_participant_identifier_code` |

### Room Template

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/crc/room_templates` | List Room Templates | `ListRoomTemplates` |
| POST | `/crc/room_templates` | Create a Room Template | `CreateaRoomTemplate` |
| DELETE | `/crc/room_templates/{templateId}` | Delete a room template | `Deletearoomtemplate` |
| GET | `/crc/room_templates/{templateId}` | Get a Room Template | `GetaRoomTemplate` |
| PATCH | `/crc/room_templates/{templateId}` | Update a Room Template | `UpdateaRoomTemplate` |
````

</details>
