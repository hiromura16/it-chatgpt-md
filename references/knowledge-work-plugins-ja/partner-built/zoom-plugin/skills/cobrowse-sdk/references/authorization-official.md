# 共同ブラウザ SDK - 正規化

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/cobrowse-sdk/references/authorization-official.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/cobrowse-sdk/references/authorization-official.md`

# 共同ブラウザ SDK - 正規化

共同閲覧セッションのJWT認証

## 概要

顧客とエージェントの両方が認証のためにJWTsを必要とする。トークンをサーバー側で生成する。

## JWTの構造

### ヘッダー

``````text
{
  "alg": "HS256",
  "typ": "JWT"
}
``````

### ペイロード

| クラム | 種類 | 説明 |
|-------|------|-------------|
| `user_id` | 文字列 | 独自のユーザー識別子 |
| `app_key` | 文字列 | SDKキー |
| `role_type` | 番号番号 | 1 = 顧客、2 = 代理店 |
| `user_name` | 文字列 | ディスプレイ名 |
| `iat` | 番号番号 | タイムスタンプで発行 |
| `exp` | 番号番号 | 有効期限のタイムスタンプ |

### 厳密なクレーム名(重要)

トークンの検証は厳格です。これらのクレーム名を正確に使用してください:

- `user_id` (ノット) `user_identity` )
- `app_key`
- `role_type`
- `user_name`
- `iat`
- `exp`

ZoomドキュメントがSDKバージョンの対応を明示的にサポートしない限り、認識されていないカスタムクレームを追加しないでください。
`Invalid token` (code `124` ) を参照すると、最初にクレーム名を検証します。

## ロールタイプ

| 役割 | バリュー | 説明 |
|------|-------|-------------|
| 顧客サービス | 1 | ユーザーがブラウザを共有 |
| エージェント | 2 | スタッフの視聴セッションをサポート |

## 顧客トークン例

``````text
const customerPayload = {
  user_id: "customer_123",
  app_key: "YOUR_SDK_KEY",
  role_type: 1,
  user_name: "John Customer",
  iat: Math.floor(Date.now() / 1000),
  exp: Math.floor(Date.now() / 1000) + 3600
};

const token = jwt.sign(customerPayload, SDK_SECRET, { algorithm: 'HS256' });
``````

## エージェントトークン例

``````text
const agentPayload = {
  user_id: "agent_456",
  app_key: "YOUR_SDK_KEY",
  role_type: 2,
  user_name: "Support Agent",
  iat: Math.floor(Date.now() / 1000),
  exp: Math.floor(Date.now() / 1000) + 3600
};

const token = jwt.sign(agentPayload, SDK_SECRET, { algorithm: 'HS256' });
``````

## セキュリティ

- トークンをサーバー側だけ生成
- クライアントコードでSDKシークレットを明示しないでください
- 適度な時間の使用

## 参考資料

- **Auth ドキュメント**: https://developers.zoom.us/docs/cobrowse-sdk/authorize/

---

<details>
<summary>原文を開く</summary>

````text
# Cobrowse SDK - Authorization

JWT authentication for Cobrowse sessions.

## Overview

Both customers and agents require JWTs for authentication. Generate tokens server-side.

## JWT Structure

### Header

```json
{
  "alg": "HS256",
  "typ": "JWT"
}
```

### Payload

| Claim | Type | Description |
|-------|------|-------------|
| `user_id` | string | Unique user identifier |
| `app_key` | string | Your SDK Key |
| `role_type` | number | 1 = customer, 2 = agent |
| `user_name` | string | Display name |
| `iat` | number | Issued at timestamp |
| `exp` | number | Expiration timestamp |

### Strict Claim Names (Important)

Cobrowse token validation is strict. Use these claim names exactly:

- `user_id` (not `user_identity`)
- `app_key`
- `role_type`
- `user_name`
- `iat`
- `exp`

Avoid adding unrecognized custom claims unless Zoom docs explicitly support them for your SDK version.
If you see `Invalid token` (code `124`), validate claim names first.

## Role Types

| Role | Value | Description |
|------|-------|-------------|
| Customer | 1 | User sharing their browser |
| Agent | 2 | Support staff viewing session |

## Customer Token Example

```javascript
const customerPayload = {
  user_id: "customer_123",
  app_key: "YOUR_SDK_KEY",
  role_type: 1,
  user_name: "John Customer",
  iat: Math.floor(Date.now() / 1000),
  exp: Math.floor(Date.now() / 1000) + 3600
};

const token = jwt.sign(customerPayload, SDK_SECRET, { algorithm: 'HS256' });
```

## Agent Token Example

```javascript
const agentPayload = {
  user_id: "agent_456",
  app_key: "YOUR_SDK_KEY",
  role_type: 2,
  user_name: "Support Agent",
  iat: Math.floor(Date.now() / 1000),
  exp: Math.floor(Date.now() / 1000) + 3600
};

const token = jwt.sign(agentPayload, SDK_SECRET, { algorithm: 'HS256' });
```

## Security

- Generate tokens server-side only
- Never expose SDK Secret in client code
- Use reasonable expiration times

## Resources

- **Auth docs**: https://developers.zoom.us/docs/cobrowse-sdk/authorize/
````

</details>
