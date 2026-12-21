# ビデオSDK - 認可

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/references/authorization.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/references/authorization.md`

# ビデオSDK - 認可

ビデオSDK認証用のJWT署名を生成します。

## 概要

ビデオSDKは、JWT(JSON Web Token)署名を使用して、ビデオセッションに参加するユーザーの認証を行います。署名は、SDKシークレットを保護するためにサーバーサイドで生成する必要があります。

**重要** : Zoom会議とは異なり、ビデオSDKセッションは未作成です。JWTの`tpc`(トピック)は、選択した文字列であってもよいでしょう。最初の参加者がそのトピックに参加したときにセッションが作成されます。

## 前提条件

- ビデオSDKキーとシークレットから [マーケットプレイス](https://marketplace.zoom.us/) (サインイン必須)
- 署名を生成するためのサーバー・サイド・コード

## JWTの構造

| クラム | 説明 |
|-------|-------------|
| `app_key` | SDKキー |
| `tpc` | トピック(セッション名) - **選択した文字列** |
| `role_type` | 0 = 参加者、1 = ホスト |
| `user_identity` | (オプション) 独自のユーザー識別子 |
| `iat` | タイムスタンプで発行 |
| `exp` | 有効期限のタイムスタンプ |

**注意: `tpc` (トピック)**:
- 任意の文字列(例、 `"room-123"` 、 `"consultation-abc"` 、 `"game-lobby-5"` )
- 同じ`tpc`値で参加するすべてのユーザーは同じセッションに参加します
- 初回の参加時にセッションが自動的に作成されます。
- 事前にセッションを作成する API 呼び出しは必要ありません。

## ロールタイプによるホストと共同ホスト

Video SDKでは、ホスト/ホストの状態が完全に決定されます。 `role_type` 実行時 API 呼び出しではなく JWT で。

| role_type | まずは参加 | サブシーケント・ジョイナー |
|-----------|--------------|-------------------|
| 1 | ホスト | 共同ホスト |
| 0 | 参加資格 | 参加資格 |

- ホストまたはホストのみが`client.leave(true)`をエンドセッションに呼び出すことができます。
- 参加者が呼び出す `leave(true)` 自分だけを離れる
- `makeHost()` または `makeManager()` API 呼び出しを必要としません。JWT roleType は、代わりに使用しません。

### セッション作成パターン(ホストとしてボット)

ボットが必要なシナリオでは、セッションの作成と管理を行います。

1. **ボット** 参加する `role_type: 1` → 主催者になる (セッションの作成)
2. **ユーザー A** 参加してみる `role_type: 1` → 共催
3. **ボット葉** → ユーザ A はホストとして残っているので、セッションを終了できます。
4. **ユーザーB** 参加する `role_type: 0` → 参加者

このパターンは、ランタイムホストの割り当てからレース条件を回避します。

``````text
// JWT 生成例
generateJWT(key, secret, sessionName, 1, 'SessionBot');    // ボット:ホスト
generateJWT(key, secret, sessionName, 1, 'Advisor');       // アドバイザー:共同ホスト
generateJWT(key, secret, sessionName, 0, 'Customer');      // 顧客: 参加者
``````

## 署名された世代ベストプラクティス

### ショートライブトークン(推奨)

セキュリティのために、短い有効期限でトークンを生成します。

``````text
const iat = Math.floor(Date.now() / 1000) - 7200; // 過去2時間
const exp = Math.floor(Date.now() / 1000) + 10;   // これから10秒

const payload = {
  app_key: SDK_KEY,
  tpc: topic,
  role_type: role,
  user_identity: userIdentity,
  iat: iat,
  exp: exp
};
``````

**なぜこの作品が**
- `exp`は、発電後10秒(セキュリティの短縮)
- `iat` 過去に2時間セットして、Zoomの要件を満たすように設定します。 `exp - iat >= 2 hours`
- トークンは結合直前に生成されるので、10秒のウィンドウが十分

### Server-Side の例 (Node.js)

``````text
const jwt = require('jsonwebtoken');

function generateSignature(sdkKey, sdkSecret, topic, role, userIdentity) {
  const iat = Math.floor(Date.now() / 1000) - 7200; // 2日前
  const exp = Math.floor(Date.now() / 1000) + 10;   // これから10秒
  
  const payload = {
    app_key: sdkKey,
    tpc: topic,
    role_type: role,
    user_identity: userIdentity || '',
    iat: iat,
    exp: exp
  };
  
  return jwt.sign(payload, sdkSecret, { algorithm: 'HS256' });
}
``````

## セキュリティガイドライン

| ドキドキ | してはならない |
|----|-------|
| 署名サーバー側を生成 | クライアントコードでSDKシークレットを公開 |
| 短い時間の使用 | 長時間のトークンを使用する |
| 生成前のユーザを検証する | 未認証のユーザーのために生成 |

## 参考資料

- **Auth ドキュメント**: https://developers.zoom.us/docs/video-sdk/auth/

---

<details>
<summary>原文を開く</summary>

````text
# Video SDK - Authorization

Generate JWT signatures for Video SDK authentication.

## Overview

Video SDK uses JWT (JSON Web Token) signatures to authenticate users joining video sessions. Signatures must be generated server-side to protect your SDK Secret.

**Important**: Unlike Zoom Meetings, Video SDK sessions are NOT pre-created. The `tpc` (topic) in your JWT can be any string you choose - the session is created when the first participant joins with that topic.

## Prerequisites

- Video SDK Key and Secret from [Marketplace](https://marketplace.zoom.us/) (sign-in required)
- Server-side code to generate signatures

## JWT Structure

| Claim | Description |
|-------|-------------|
| `app_key` | Your SDK Key |
| `tpc` | Topic (session name) - **any string you choose** |
| `role_type` | 0 = participant, 1 = host |
| `user_identity` | (Optional) Unique user identifier |
| `iat` | Issued at timestamp |
| `exp` | Expiration timestamp |

**Note on `tpc` (Topic)**:
- Can be any string (e.g., `"room-123"`, `"consultation-abc"`, `"game-lobby-5"`)
- All users joining with the same `tpc` value join the same session
- Session is created automatically when first user joins
- No API call needed to create the session beforehand

## Host and Co-Host via roleType

In Video SDK, host/co-host status is determined entirely by `role_type` in the JWT — not by runtime API calls.

| role_type | First to Join | Subsequent Joiners |
|-----------|--------------|-------------------|
| 1 | Host | Co-host |
| 0 | Participant | Participant |

- Only host or co-host can call `client.leave(true)` to end session for all
- A participant calling `leave(true)` only leaves themselves
- No need for `makeHost()` or `makeManager()` API calls — use JWT roleType instead

### Session Creation Pattern (Bot as Host)

For scenarios where you need a bot to create and manage the session:

1. **Bot** joins with `role_type: 1` → becomes host (creates session)
2. **User A** joins with `role_type: 1` → becomes co-host
3. **Bot leaves** → User A remains as co-host, can end session
4. **User B** joins with `role_type: 0` → participant

This pattern avoids race conditions from runtime host assignment.

```javascript
// JWT generation examples
generateJWT(key, secret, sessionName, 1, 'SessionBot');    // Bot: host
generateJWT(key, secret, sessionName, 1, 'Advisor');       // Advisor: co-host
generateJWT(key, secret, sessionName, 0, 'Customer');      // Customer: participant
```

## Signature Generation Best Practices

### Short-Lived Tokens (Recommended)

For security, generate tokens with short expiry:

```javascript
const iat = Math.floor(Date.now() / 1000) - 7200; // 2 hours in the past
const exp = Math.floor(Date.now() / 1000) + 10;   // 10 seconds from now

const payload = {
  app_key: SDK_KEY,
  tpc: topic,
  role_type: role,
  user_identity: userIdentity,
  iat: iat,
  exp: exp
};
```

**Why this works:**
- `exp` is only 10 seconds after generation (short-lived for security)
- `iat` is set 2 hours in the past to satisfy Zoom's requirement that `exp - iat >= 2 hours`
- Token is generated just before joining, so 10 second window is sufficient

### Server-Side Example (Node.js)

```javascript
const jwt = require('jsonwebtoken');

function generateSignature(sdkKey, sdkSecret, topic, role, userIdentity) {
  const iat = Math.floor(Date.now() / 1000) - 7200; // 2 hours ago
  const exp = Math.floor(Date.now() / 1000) + 10;   // 10 seconds from now
  
  const payload = {
    app_key: sdkKey,
    tpc: topic,
    role_type: role,
    user_identity: userIdentity || '',
    iat: iat,
    exp: exp
  };
  
  return jwt.sign(payload, sdkSecret, { algorithm: 'HS256' });
}
```

## Security Guidelines

| Do | Don't |
|----|-------|
| Generate signatures server-side | Expose SDK Secret in client code |
| Use short expiry times | Use long-lived tokens |
| Validate user before generating | Generate for unauthenticated users |

## Resources

- **Auth docs**: https://developers.zoom.us/docs/video-sdk/auth/
````

</details>
