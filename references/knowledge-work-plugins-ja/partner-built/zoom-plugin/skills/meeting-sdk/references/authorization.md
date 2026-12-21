# 会議SDK - 認証

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/references/authorization.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/references/authorization.md`

# 会議SDK - 認証

ミーティングSDK認証用のJWT署名を生成します。

## 概要

ミーティングSDKは、JWT(JSON Web Token)署名を使用して、ミーティングに参加するユーザーの認証を行います。署名は、SDKシークレットを保護するためにサーバー側で生成する必要があります。

## 前提条件

- SDKキーとシークレットのミーティング [マーケットプレイス](https://marketplace.zoom.us/) (サインイン必須)
- 署名を生成するためのサーバー・サイド・コード

## JWTの構造

| クラム | 説明 |
|-------|-------------|
| `sdkKey` | SDKキー |
| `mn` | 会議番号 |
| `role` | 0 = 参加者、1 = ホスト |
| `iat` | タイムスタンプで発行 |
| `exp` | 有効期限のタイムスタンプ |
| `tokenExp` | トークンの有効期限タイムスタンプ |

## 署名された世代ベストプラクティス

### ショートライブトークン(推奨)

セキュリティのために、短い有効期限でトークンを生成します。

``````text
const iat = Math.floor(Date.now() / 1000) - 7200; // 過去2時間
const exp = Math.floor(Date.now() / 1000) + 10;   // これから10秒

const payload = {
  sdkKey: SDK_KEY,
  mn: meetingNumber,
  role: role,
  iat: iat,
  exp: exp,
  tokenExp: exp
};
``````

**なぜこの作品が**
- `exp`は、発電後10秒(セキュリティの短縮)
- `iat` 過去に2時間セットして、Zoomの要件を満たすように設定します。 `exp - iat >= 2 hours`
- トークンは結合直前に生成されるので、10秒のウィンドウが十分

### Server-Side の例 (Node.js)

``````text
const jwt = require('jsonwebtoken');

function generateSignature(sdkKey, sdkSecret, meetingNumber, role) {
  const iat = Math.floor(Date.now() / 1000) - 7200; // 2日前
  const exp = Math.floor(Date.now() / 1000) + 10;   // これから10秒
  
  const payload = {
    sdkKey: sdkKey,
    mn: meetingNumber,
    role: role,
    iat: iat,
    exp: exp,
    tokenExp: exp
  };
  
  return jwt.sign(payload, sdkSecret, { algorithm: 'HS256' });
}
``````

## ロール値

| 役割 | バリュー | 説明 |
|------|-------|-------------|
| 参加資格 | 0 | 参加者として参加 |
| ホスト | 1 | ホストとして参加(ホストキーやミーティングオーナーが必要) |

## セキュリティガイドライン

| ドキドキ | してはならない |
|----|-------|
| 署名サーバー側を生成 | クライアントコードでSDKシークレットを公開 |
| 短い時間の使用 | 長時間のトークンを使用する |
| 生成前のユーザを検証する | 未認証のユーザーのために生成 |

## 参考資料

- **Auth ドキュメント**: https://developers.zoom.us/docs/meeting-sdk/auth/

---

<details>
<summary>原文を開く</summary>

````text
# Meeting SDK - Authorization

Generate JWT signatures for Meeting SDK authentication.

## Overview

Meeting SDK uses JWT (JSON Web Token) signatures to authenticate users joining meetings. Signatures must be generated server-side to protect your SDK Secret.

## Prerequisites

- Meeting SDK Key and Secret from [Marketplace](https://marketplace.zoom.us/) (sign-in required)
- Server-side code to generate signatures

## JWT Structure

| Claim | Description |
|-------|-------------|
| `sdkKey` | Your SDK Key |
| `mn` | Meeting number |
| `role` | 0 = participant, 1 = host |
| `iat` | Issued at timestamp |
| `exp` | Expiration timestamp |
| `tokenExp` | Token expiration timestamp |

## Signature Generation Best Practices

### Short-Lived Tokens (Recommended)

For security, generate tokens with short expiry:

```javascript
const iat = Math.floor(Date.now() / 1000) - 7200; // 2 hours in the past
const exp = Math.floor(Date.now() / 1000) + 10;   // 10 seconds from now

const payload = {
  sdkKey: SDK_KEY,
  mn: meetingNumber,
  role: role,
  iat: iat,
  exp: exp,
  tokenExp: exp
};
```

**Why this works:**
- `exp` is only 10 seconds after generation (short-lived for security)
- `iat` is set 2 hours in the past to satisfy Zoom's requirement that `exp - iat >= 2 hours`
- Token is generated just before joining, so 10 second window is sufficient

### Server-Side Example (Node.js)

```javascript
const jwt = require('jsonwebtoken');

function generateSignature(sdkKey, sdkSecret, meetingNumber, role) {
  const iat = Math.floor(Date.now() / 1000) - 7200; // 2 hours ago
  const exp = Math.floor(Date.now() / 1000) + 10;   // 10 seconds from now
  
  const payload = {
    sdkKey: sdkKey,
    mn: meetingNumber,
    role: role,
    iat: iat,
    exp: exp,
    tokenExp: exp
  };
  
  return jwt.sign(payload, sdkSecret, { algorithm: 'HS256' });
}
```

## Role Values

| Role | Value | Description |
|------|-------|-------------|
| Participant | 0 | Join as attendee |
| Host | 1 | Join as host (requires host key or being meeting owner) |

## Security Guidelines

| Do | Don't |
|----|-------|
| Generate signatures server-side | Expose SDK Secret in client code |
| Use short expiry times | Use long-lived tokens |
| Validate user before generating | Generate for unauthenticated users |

## Resources

- **Auth docs**: https://developers.zoom.us/docs/meeting-sdk/auth/
````

</details>
