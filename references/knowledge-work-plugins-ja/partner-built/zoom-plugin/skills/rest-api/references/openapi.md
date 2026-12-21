# OpenAPI/Swagger 仕様

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/openapi.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/openapi.md`

# OpenAPI/Swagger 仕様

Zoom は API クライアントの生成とツーリング統合のための OpenAPI 仕様を提供します。

## オフィシャル仕様

### Zoom API v2 (現行)

| プロパティ | バリュー |
|----------|-------|
| 形式 | Swagger 2.0 (JSON) の仕様 |
| 状態 | **推奨される** - 更新済み 2018年11月 |
| カバー | ～103エンドポイント(フルAPIのサブセット) |
| 資料ダウンロード | [openapi.v2.json の使い方](https://raw.githubusercontent.com/zoom/api/442998230a148f403c3d1de1fe7aa54937354fa9/openapi.v2.json) |
| リポジトリ | [github.com/zoom/api](https://github.com/zoom/api) |

### Zoom API v1 (レガシー)

| プロパティ | バリュー |
|----------|-------|
| 形式 | Swagger 2.0 (JSON) の仕様 |
| 状態 | **推奨される** |
| カバー | ～93 エンドポイント |
| 資料ダウンロード | [openapi.v2.json の使い方](https://raw.githubusercontent.com/zoom/api-v1/5478bfe304a827f97acfed9aa5a0ba840b8d1aa9/openapi.v2.json) |
| リポジトリ | [github.com/zoom/api-v1](https://github.com/zoom/api-v1) |

## 補償制限

OpenAPI の公式仕様は、唯一のカバーを **小さなサブセット** Zoomの600+エンドポイント:

| カバー | カバーされていない |
|---------|-------------|
| 会議 | 携帯電話API |
| ユーザー | チームチャット API |
| 口座名 | 電子メール API |
| グループ | カレンダー API |
| レポート | ルーム API |
| ウェビナー | Clips API の使い方 |
| H.323 デバイス | Whiteboard APIのホワイトボードAPI |
| IMグループ | コンタクトセンターAPI |
| | AI Companion API の使い方 |
| | 20以上の他の近代的なAPI |

## 推奨代替:Zoomリベット

外部のOpenAPI仕様を使用する代わりに、Zoomは**Zoomリベット** - 専用のAPIクライアントライブラリを使用することをお勧めします。

### インストール

``````text
npm install @zoom/rivet
``````

### 使い方

``````text
import Zoom from '@zoom/rivet';

const zoom = new Zoom({
  accountId: process.env.ZOOM_ACCOUNT_ID,
  clientId: process.env.ZOOM_CLIENT_ID,
  clientSecret: process.env.ZOOM_CLIENT_SECRET,
});

// 会議の作成
const meeting = await zoom.meetings.create({
  userId: 'me',
  body: {
    topic: 'My Meeting',
    type: 2,
    duration: 60,
  },
});

// ユーザリスト
const users = await zoom.users.list();

// レコーディングを入手
const recordings = await zoom.cloudRecordings.list({
  userId: 'me',
  from: '2024-01-01',
  to: '2024-01-31',
});
``````

### なぜOpenAPIをリベットするのか?

| ビジョン | OpenAPI の仕様 | Zoomリベット |
|--------|---------------|------------|
| カバー | ～103 エンドポイント | 完全な API |
| メンテナンス | (2018年) 廃止 | アクティブに維持される |
| タイプ 安全 | 必須コード | 組み込み型スクリプト |
| Auth の処理 | マニュアル | 自動トークン管理 |
| パージネーション | マニュアル | 組み込みヘルパー |
| レート制限 | マニュアル | 組み込みのリトライロジック |

## OpenAPI の仕様をとにかく使います

OpenAPI の仕様(カスタムツーリングなど)が必要な場合は、以下の方法を使用します。

### 仕様をダウンロード

``````text
# Zoom API v2 スペックをダウンロード
curl -o zoom-api-v2.json \
  https://raw.githubusercontent.com/zoom/api/442998230a148f403c3d1de1fe7aa54937354fa9/openapi.v2.json
``````

### TypeScriptクライアントの生成

``````text
# openapi-generator の使用
npm install @openapitools/openapi-generator-cli -g

openapi-generator-cli generate \
  -i zoom-api-v2.json \
  -g typescript-fetch \
  -o ./zoom-client
``````

### Pythonクライアントの生成

``````text
openapi-generator-cli generate \
  -i zoom-api-v2.json \
  -g python \
  -o ./zoom-client-python
``````

### コード生成で知られる問題

ZoomOpenAPI仕様は、コード生成時にエラーを引き起こす可能性がある既知の問題があります。

| 問題 | ワークアラウンド |
|-------|------------|
| 列型ミスマッチ | 手動で整数/文字列列定義を修正 |
| 必須フィールドを欠く | 生成されたモデルに必要なフィールドを追加します。 |
| 無効な構文 | 生成前にJSONを検証し修正 |
| アウトダットエンドポイント | マニュアルAPIコールで新しいエンドポイントを補完 |

## ポストマンコレクション

インタラクティブな API の探索のために、Zoom はポストマンのコレクションを提供します:

- **ポストマンコレクション**: https://marketplace.zoom.us/docs/api-reference/postman

``````text
# 郵便利用者へのインポート
# 1. ポストマンを開く
# 2. インポートをクリック
# 3. エントリーURL: https://www.postman.com/zoom-developer/zoom-developer-api
``````

## API リファレンスドキュメント

最新の API ドキュメントでは、公式のリファレンスを使用します。

- **REST API リファレンス**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/
- **API 変更ログ**: https://developers.zoom.us/changelog/

## 参考資料

- [Zoomリベット(公式SDK)](https://github.com/zoom/rivet-javascript)
- [OpenAPIジェネレーター](https://openapi-generator.tech/)
- [Swaggerエディタ](https://editor.swagger.io/)
- [ポストマンコレクション](https://marketplace.zoom.us/docs/api-reference/postman)

---

<details>
<summary>原文を開く</summary>

````text
# OpenAPI / Swagger Specifications

Zoom provides OpenAPI specifications for API client generation and tooling integration.

## Official Specifications

### Zoom API v2 (Current)

| Property | Value |
|----------|-------|
| Format | Swagger 2.0 (JSON) |
| Status | **Deprecated** - Last updated November 2018 |
| Coverage | ~103 endpoints (subset of full API) |
| Download | [openapi.v2.json](https://raw.githubusercontent.com/zoom/api/442998230a148f403c3d1de1fe7aa54937354fa9/openapi.v2.json) |
| Repository | [github.com/zoom/api](https://github.com/zoom/api) |

### Zoom API v1 (Legacy)

| Property | Value |
|----------|-------|
| Format | Swagger 2.0 (JSON) |
| Status | **Deprecated** |
| Coverage | ~93 endpoints |
| Download | [openapi.v2.json](https://raw.githubusercontent.com/zoom/api-v1/5478bfe304a827f97acfed9aa5a0ba840b8d1aa9/openapi.v2.json) |
| Repository | [github.com/zoom/api-v1](https://github.com/zoom/api-v1) |

## Coverage Limitations

The official OpenAPI specs only cover a **small subset** of Zoom's 600+ endpoints:

| Covered | NOT Covered |
|---------|-------------|
| Meetings | Phone API |
| Users | Team Chat API |
| Accounts | Mail API |
| Groups | Calendar API |
| Reports | Rooms API |
| Webinars | Clips API |
| H.323 Devices | Whiteboard API |
| IM Groups | Contact Center API |
| | AI Companion API |
| | 20+ other modern APIs |

## Recommended Alternative: Zoom Rivet

Instead of using the outdated OpenAPI specs, Zoom recommends using **Zoom Rivet** - their official API client library.

### Installation

```bash
npm install @zoom/rivet
```

### Usage

```typescript
import Zoom from '@zoom/rivet';

const zoom = new Zoom({
  accountId: process.env.ZOOM_ACCOUNT_ID,
  clientId: process.env.ZOOM_CLIENT_ID,
  clientSecret: process.env.ZOOM_CLIENT_SECRET,
});

// Create a meeting
const meeting = await zoom.meetings.create({
  userId: 'me',
  body: {
    topic: 'My Meeting',
    type: 2,
    duration: 60,
  },
});

// List users
const users = await zoom.users.list();

// Get recordings
const recordings = await zoom.cloudRecordings.list({
  userId: 'me',
  from: '2024-01-01',
  to: '2024-01-31',
});
```

### Why Rivet Over OpenAPI?

| Aspect | OpenAPI Specs | Zoom Rivet |
|--------|---------------|------------|
| Coverage | ~103 endpoints | Full API |
| Maintenance | Deprecated (2018) | Actively maintained |
| Type Safety | Requires codegen | Built-in TypeScript |
| Auth Handling | Manual | Automatic token management |
| Pagination | Manual | Built-in helpers |
| Rate Limiting | Manual | Built-in retry logic |

## Using OpenAPI Specs Anyway

If you still need the OpenAPI specs (e.g., for custom tooling), here's how to use them:

### Download the Spec

```bash
# Download Zoom API v2 spec
curl -o zoom-api-v2.json \
  https://raw.githubusercontent.com/zoom/api/442998230a148f403c3d1de1fe7aa54937354fa9/openapi.v2.json
```

### Generate TypeScript Client

```bash
# Using openapi-generator
npm install @openapitools/openapi-generator-cli -g

openapi-generator-cli generate \
  -i zoom-api-v2.json \
  -g typescript-fetch \
  -o ./zoom-client
```

### Generate Python Client

```bash
openapi-generator-cli generate \
  -i zoom-api-v2.json \
  -g python \
  -o ./zoom-client-python
```

### Known Issues with Code Generation

The Zoom OpenAPI specs have known issues that may cause errors during code generation:

| Issue | Workaround |
|-------|------------|
| Enum type mismatches | Manually fix integer/string enum definitions |
| Missing required fields | Add required fields to generated models |
| Invalid syntax | Validate and fix JSON before generation |
| Outdated endpoints | Supplement with manual API calls for new endpoints |

## Postman Collection

For interactive API exploration, Zoom provides a Postman collection:

- **Postman Collection**: https://marketplace.zoom.us/docs/api-reference/postman

```bash
# Import to Postman
# 1. Open Postman
# 2. Click Import
# 3. Enter URL: https://www.postman.com/zoom-developer/zoom-developer-api
```

## API Reference Documentation

For the most up-to-date API documentation, use the official reference:

- **REST API Reference**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/
- **API Changelog**: https://developers.zoom.us/changelog/

## Resources

- [Zoom Rivet (Official SDK)](https://github.com/zoom/rivet-javascript)
- [OpenAPI Generator](https://openapi-generator.tech/)
- [Swagger Editor](https://editor.swagger.io/)
- [Postman Collection](https://marketplace.zoom.us/docs/api-reference/postman)
````

</details>
