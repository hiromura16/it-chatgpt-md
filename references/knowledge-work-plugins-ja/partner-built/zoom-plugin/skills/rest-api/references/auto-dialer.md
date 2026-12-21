# Zoomオートダイアラー API

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/auto-dialer.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/auto-dialer.md`

# Zoomオートダイアラー API

自動ダイアラーの正規エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/auto-dialer/methods/endpoints.json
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
| 投稿ナビゲーション | 3 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| コール履歴とレポート | 2 |
| コールリスト管理 | 5 |
| 経営方針 | 7 |

## タグによるエンドポイント

### コール履歴とレポート

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/dialer/call-histories/{callHistoryId}` | IDで通話履歴を取得する | `GetCallDetailsbyCallID` |
| GET | `/dialer/call-history` | コール履歴の取得 | `GetCallHistory` |

### コールリスト管理

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/dialer/call-lists` | リストのコールリスト | `ListCallLists` |
| POST | `/dialer/call-lists` | コールリストを作成する | `CreateCallList` |
| DELETE | `/dialer/call-lists/{callListId}` | コールリストの削除 | `DeleteCallList` |
| GET | `/dialer/call-lists/{callListId}` | IDでコールリストを取得 | `GetCallListbyID` |
| PATCH | `/dialer/call-lists/{callListId}` | コールリストの更新 | `UpdateCallList` |

### 経営方針

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/dialer/call-lists/{callListId}/prospects` | コールリスト内のすべての見通しを一覧表示 | `ListAllProspectsInCallList` |
| PATCH | `/dialer/call-lists/{callListId}/prospects` | 更新の見通しのバッチ | `UpdateProspects` |
| POST | `/dialer/call-lists/{callListId}/prospects` | 提案を作成する | `CreateProspect` |
| POST | `/dialer/call-lists/{callListId}/prospects/batch` | バッチを作成する | `CreateProspects` |
| DELETE | `/dialer/call-lists/{callListId}/prospects/{prospectId}` | 検査の削除 | `DeleteProspect` |
| PATCH | `/dialer/call-lists/{callListId}/prospects/{prospectId}` | アップデートの見通し | `UpdateProspect` |
| GET | `/dialer/prospects/{prospectId}` | IDでプロスペクトをゲット | `GetProspectbyID` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Auto Dialer API

Authoritative endpoint inventory for Auto Dialer. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/auto-dialer/methods/endpoints.json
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
| Tags | 3 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Call History & Reporting | 2 |
| Call List Management | 5 |
| Prospect Management | 7 |

## Endpoints by Tag

### Call History & Reporting

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/dialer/call-histories/{callHistoryId}` | Get Call History by ID | `GetCallDetailsbyCallID` |
| GET | `/dialer/call-history` | Get Call History | `GetCallHistory` |

### Call List Management

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/dialer/call-lists` | List Call Lists | `ListCallLists` |
| POST | `/dialer/call-lists` | Create Call List | `CreateCallList` |
| DELETE | `/dialer/call-lists/{callListId}` | Delete Call List | `DeleteCallList` |
| GET | `/dialer/call-lists/{callListId}` | Get Call List by ID | `GetCallListbyID` |
| PATCH | `/dialer/call-lists/{callListId}` | Update Call List | `UpdateCallList` |

### Prospect Management

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/dialer/call-lists/{callListId}/prospects` | List All Prospects in Call List | `ListAllProspectsInCallList` |
| PATCH | `/dialer/call-lists/{callListId}/prospects` | Update Prospects batch | `UpdateProspects` |
| POST | `/dialer/call-lists/{callListId}/prospects` | Create Prospect | `CreateProspect` |
| POST | `/dialer/call-lists/{callListId}/prospects/batch` | Create Prospects batch | `CreateProspects` |
| DELETE | `/dialer/call-lists/{callListId}/prospects/{prospectId}` | Delete Prospect | `DeleteProspect` |
| PATCH | `/dialer/call-lists/{callListId}/prospects/{prospectId}` | Update Prospect | `UpdateProspect` |
| GET | `/dialer/prospects/{prospectId}` | Get Prospect by ID | `GetProspectbyID` |
````

</details>
