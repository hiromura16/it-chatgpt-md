# ボット認証 - JWT、ZAK、OBFトークン

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/references/bot-authentication.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/references/bot-authentication.md`

# ボット認証 - JWT、ZAK、OBFトークン

ミーティング SDK 認証の異なるトークンタイプを理解する、特にボットがミーティングに参加するためのトークンの種類を理解します。

## 概要

ミーティングSDK認証には、異なる目的に対応する複数のトークンタイプが含まれます。このガイドでは、JWT署名、ZAKトークン、OBFトークン間の混乱を明らかにします。

## トークンの種類の概要

| トークン | 目的 | 常に必要ですか? | 予報される? |
|-------|---------|------------------|-------------|
| **JWT 署名** | 初期化/認証会議SDK | **はい** | **いいえ** |
| **ZAKトークン** | Zoomユーザーとして認証 | なし(条件付き) | **いいえ** |
| **OBFトークン** | 外部ミーティングに参加して、ユーザーアトリビューションを | 要りえ(必須2月2026) | **いいえ** |

## 一般的な融合

### JWTアプリタイプ対JWTシグネチャ

**これは、混乱の1つのソースです。**

| 用語集 | 何が | 状態 |
|------|------------|--------|
| **JWTアプリタイプ** | REST API認証用のZoomアプリタイプ | **推奨される** (サーバー・ツー・サーバ OAuth に移行) |
| **JWT 署名** | SDK 認証情報を使用して生成されたトークンは、ミーティング SDK を認証する | **未推奨の未使用** |

**主ポイント:** JWTアプリタイプが非推奨化されては、ミーティングSDKには影響しません。また、SDK認証のJWT署名が必要です。

---

## 1. JWT 署名(必要に応じて)

### ????

JWT(JSON Web Token) は、アプリケーションを認証してミーティング SDK を使用するようにします。SDK クライアント ID と Client Secret を使用してサーバーサイドを生成します。

### 使用する場面

**常に。** ミーティングSDKの参加には、JWTの署名が必要です。

### 生成方法

``````text
// サーバ側(Node.js)
const KJUR = require('jsrsasign');

function generateSignature(sdkKey, sdkSecret, meetingNumber, role) {
  const iat = Math.round(Date.now() / 1000) - 30;  // 30 秒前
  const exp = iat + 60 * 60 * 2;                    // オートミールから2 時間
  
  const payload = {
    sdkKey: sdkKey,        // SDK クライアント ID
    mn: meetingNumber,     // 参加人数
    role: role,            // 0 = 参加者、1 = ホスト
    iat: iat,
    exp: exp,
    tokenExp: exp
  };
  
  const header = { alg: 'HS256', typ: 'JWT' };
  
  return KJUR.jws.JWS.sign('HS256', 
    JSON.stringify(header), 
    JSON.stringify(payload), 
    sdkSecret              // SDKクライアントの秘密
  );
}
``````

### ベストプラクティス: ショートライブトークン

``````text
// 参加直前にトークンを生成
const iat = Math.floor(Date.now() / 1000) - 7200;  // 過去2時間
const exp = Math.floor(Date.now() / 1000) + 10;    // これから10秒

// なぜこの作品が
// - expは短命(セキュリティ)
// - exp - iat >= 2 時間 (Zoom要件)
// - 使用する直前に生成されるトークン
``````

### ロール値

| 役割 | バリュー | 説明 |
|------|-------|-------------|
| 参加資格 | 0 | 参加者として参加 |
| ホスト | 1 | ホストとして参加(所有者またはホストキーを持っていることが必要) |

---

## 2. ZAKトークン(Zoomアクセスキー)

### ????

ボット/アプリが特定のZoomユーザーとして認証される、短命の認証情報です。Zoom REST API で生成します。

### 使用する場面

| シナリオ | 必要ですか? |
|----------|---------------|
| 会議は「認証されたユーザーのみが参加可能」 | **はい** |
| ホストとしてミーティングを開始(主催者が存在しない場合) | **はい** (ホストズク) |
| ボットのプロファイル画像を変更して、ユーザーと一致させます | **はい** |
| 定期会議参加 | いいえ |

### ZAKトークンを取得する方法

**ステップ1: OAuth Accessトークンを入手**

``````text
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic {BASE64(client_id:client_secret)}" \
  -d "grant_type=authorization_code&code={auth_code}&redirect_uri={redirect_uri}"
``````

**ステップ2:ZAKトークンを生成**

``````text
curl -X GET "https://api.zoom.us/v2/users/me/token?type=zak&ttl=7200" \
  -H "Authorization: Bearer {access_token}"
``````

**応答:**
``````text
{
  "token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
``````

### 必須 OAuthスコープ

``````text
ユーザ:read:zak
``````

### SDKでZAKを使用する 参加する

``````text
// Web SDK の
ZoomMtg.join({
  signature: signature,      // JWT 署名(必要に応じて)
  sdkKey: clientId,
  meetingNumber: meetingNumber,
  passWord: password,
  userName: "Meeting Bot",
  zak: zakToken,             // 認証された参加のためのZAKトークン
  success: (success) => console.log('Joined'),
  error: (error) => console.error(error)
});
``````

### 主要プロパティ

- **ショート・ライブ** : 設定可能なTTL(通常1-2時間)
- **ZAKのあらゆる作品** : ミーティング参加者からなくても
- **通貨制限なし** : 1つのサービスアカウントは無制限のトークンを生成することができます
- **参加時に確認した** : 既にミーティング中の場合、ZAKが終了してもボットは接続されます。

### 共通ミズタケ

**間違った:** ミーティング参加者からZAKを考える必要があります。

**右:** ZoomアカウントのZAKの満足度は「認証ユーザーのみ」です。すべてのボットに対して1つのサービスアカウント(例: `meeting-bot@company.com` )を作成します。

---

## 3. OBFトークン(On-Behalf-Ofトークン)

### ????

ボットを特定のユーザーにミーティングに存在するように結び付ける新しい資格。外部会議の開始に必要な **2026年2月23日** .

### なぜ導入されたのか?

説明責任と透明性のためにOBFトークンを導入しました。SDKアプリが会議の特定の人に所属していることは明確になります。

### 使用する場面

| 日 時 | 外部会議の要件 |
|------|------------------------------|
| 2026年2月23日 | ZAKまたはOBF(任意) |
| **以後 2月23日、2026** | **必要なザックまたはOBF** |

### 重要な違い:OBFとZAK

| ビジョン | ZAKトークン | OBFトークン |
|--------|-----------|-----------|
| ユーザの存在が必要 | いいえ | **はい** - 会議でなければいけないユーザ |
| ボット切断 | トークン所有者が葉を残すと、 | **すぐに切断** ユーザが残っている場合 |
| 会議の規模 | 会議の開催 | 特定の会議 ID のみ |
| 属性 | 汎用認証 | 特定の出席ユーザーへのTied |

### OBFトークンを取得する方法

**ステップ1: OAuth Accessトークンを入手** (ザクと同じ)

**ステップ2:OBFトークンを生成**

``````text
curl -X GET "https://api.zoom.us/v2/users/me/token?type=onbehalf&meeting_id={meeting_id}" \
  -H "Authorization: Bearer {access_token}"
``````

**応答:**
``````text
{
  "token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
``````

### 必須 OAuthスコープ

``````text
ユーザ:read:token
``````

### SDKでOBFを使う 参加する

``````text
// Web SDK の
ZoomMtg.join({
  signature: signature,      // JWT 署名(必要に応じて)
  sdkKey: clientId,
  meetingNumber: meetingNumber,
  passWord: password,
  userName: "Meeting Bot",
  obfToken: obfToken,        // OBFトークン(NOT zak)
  success: (success) => console.log('Joined'),
  error: (error) => console.error(error)
});
``````

**重要:** `zak` と `obfToken` は **相互に排他的な** です。 1 つだけを使用してください。

### 障害の処理

ボットがユーザーを承認する前に参加する場合:

``````text
// SDK v6.6.10+ は特定のエラーコードを返します
// MEETING_FAIL_AUTHORIZED_USER_NOT_INMEETING

async function joinWithRetry(joinOptions, maxRetries = 5) {
  for (let i = 0; i < maxRetries; i++) {
    try {
      await ZoomMtg.join(joinOptions);
      return; // 成功事例
    } catch (error) {
      if (error.code === 'MEETING_FAIL_AUTHORIZED_USER_NOT_INMEETING') {
        console.log(`User not in meeting yet. Retry ${i + 1}/${maxRetries}`);
        await sleep(3000); // 待ち時間 3秒
      } else {
        throw error; // 異なるエラー、再試行しない
      }
    }
  }
  throw new Error('Max retries exceeded - user never joined meeting');
}
``````

### OBFトークンマッピング

ユーザーは、ミーティングにユーザーをマッピングする必要があります。

1. **Zoom会議API**: `GET /users/{userId}/meetings`
2. **カレンダーの統合** : Google Calendar/Outlook からのパースミーティングの招待

---

## 完全なボットは流れに加わります

### 現行(前週2026)

``````text
// 1. JWT 署名を生成(必要に応じて)
const signature = await generateSignature(sdkKey, sdkSecret, meetingNumber, 0);

// 2. 認証のみのミーティングでZAKをオンに
let zakToken = null;
if (meetingRequiresAuth) {
  zakToken = await getZAKToken(accessToken);
}

// 3. ミーティングに参加する
await ZoomMtg.join({
  signature: signature,
  sdkKey: sdkKey,
  meetingNumber: meetingNumber,
  passWord: password,
  userName: "Meeting Bot",
  zak: zakToken,  // 任意
});
``````

### 後期2026年2月(社外会議)

``````text
// 1. JWT 署名を生成(必要に応じて)
const signature = await generateSignature(sdkKey, sdkSecret, meetingNumber, 0);

// 2. 外部ミーティングでは、OBFトークンを取得
const obfToken = await getOBFToken(accessToken, meetingNumber);

// 3. ユーザを認証するのを待ちます(OBF を使用する場合)
// ... 再試行ロジックを実装...

// 4. ミーティングに参加する
await ZoomMtg.join({
  signature: signature,
  sdkKey: sdkKey,
  meetingNumber: meetingNumber,
  passWord: password,
  userName: "Meeting Bot",
  obfToken: obfToken,  // 外部会議用
});
``````

---

## Linuxボット実装

ヘッドレスLinuxボットの場合、公式サンプルを使用します。

``````text
# サンプルリポジトリをクローンする
git clone git@github.com:zoom/meetingsdk-headless-linux-sample.git

# 設定(sample.config.toml)
[credentials]
client_id = "YOUR_CLIENT_ID"
client_secret = "YOUR_CLIENT_SECRET"

[meeting]
join_url = "https://zoom.us/j/123456789?pwd=xxx"
# OR
meeting_id = 123456789
password = "abc123"

# オプショントークン
zak_token = "..."   # 認証された参加のために
obf_token = "..."   # 外部会議用

# Docker で実行する
docker compose up
``````

---

## よくある間違い

| みずき | リアルな | 修正方法 |
|---------|---------|-----|
| JWT のシグネチャは非推奨です | JWTアプリタイプのみ非推奨 | 引き続き、SDK の JWT 署名を使用する |
| 参加者は、ミーティング参加者から参加する必要があります。 | ZoomアカウントのZAK作品 | シングルサービスアカウントの利用 |
| ZAKとOBFを共に使う | 相互に排他的な | 1つだけ使用して下さい |
| ミーティングの前にOBFを生成 | OBFはユーザーの存在を要求します | 再試行ロジックの実装 |
| 外部会議の策定資格 | Devの資格情報は、アカウントのみで機能します | 生産資格を取得(4-6週レビュー) |

---

## タイムライン

| 日 時 | 変更点 |
|------|--------|
| **とりあえず** | JWT 署名が必要; ZAK オプション |
| **2025年11月** | OBF固有のエラーコードでSDK v6.6.10 |
| **2026年2月23日** | **外部会議に必要なOBFまたはZAK** |

---

## OAuthスコープの概要

| トークン | 必須範囲 |
|-------|----------------|
| ZAKトークン | `user:read:zak` |
| OBFトークン | `user:read:token` |

## 参考資料

- **SDK のミーティング**: https://developers.zoom.us/docs/meeting-sdk/auth/
- **OBFトークン通知**: https://developers.zoom.us/blog/transition-to-obf-token-meetingsdk-apps/
- **Linux SDK サンプル**: https://github.com/zoom/meetingsdk-headless-linux-sample
- **開発者フォーラム**: https://devforum.zoom.us/

---

<details>
<summary>原文を開く</summary>

````text
# Bot Authentication - JWT, ZAK, and OBF Tokens

Understanding the different token types for Meeting SDK authentication, especially for bots joining meetings.

## Overview

Meeting SDK authentication involves multiple token types that serve different purposes. This guide clarifies the confusion between JWT signatures, ZAK tokens, and OBF tokens.

## Token Types Summary

| Token | Purpose | Always Required? | Deprecated? |
|-------|---------|------------------|-------------|
| **JWT Signature** | Initialize/authenticate Meeting SDK | **Yes** | **No** |
| **ZAK Token** | Authenticate as a Zoom user | No (situational) | **No** |
| **OBF Token** | Join external meetings with user attribution | No (required Feb 2026) | **No** |

## Common Confusion

### JWT App Type vs JWT Signature

**This is the #1 source of confusion.**

| Term | What It Is | Status |
|------|------------|--------|
| **JWT App Type** | A Zoom app type for REST API authentication | **Deprecated** (migrated to Server-to-Server OAuth) |
| **JWT Signature** | A token generated using SDK credentials to authenticate Meeting SDK | **Still required and NOT deprecated** |

**Key Point:** The deprecation of JWT App Type does NOT affect Meeting SDK. You still need JWT signatures for SDK authentication.

---

## 1. JWT Signature (Always Required)

### What Is It?

A JWT (JSON Web Token) signature authenticates your application to use the Meeting SDK. Generated server-side using your SDK Client ID and Client Secret.

### When to Use

**Always.** Every Meeting SDK join requires a JWT signature.

### How to Generate

```javascript
// Server-side (Node.js)
const KJUR = require('jsrsasign');

function generateSignature(sdkKey, sdkSecret, meetingNumber, role) {
  const iat = Math.round(Date.now() / 1000) - 30;  // 30 seconds ago
  const exp = iat + 60 * 60 * 2;                    // 2 hours from iat
  
  const payload = {
    sdkKey: sdkKey,        // Your SDK Client ID
    mn: meetingNumber,     // Meeting number to join
    role: role,            // 0 = participant, 1 = host
    iat: iat,
    exp: exp,
    tokenExp: exp
  };
  
  const header = { alg: 'HS256', typ: 'JWT' };
  
  return KJUR.jws.JWS.sign('HS256', 
    JSON.stringify(header), 
    JSON.stringify(payload), 
    sdkSecret              // Your SDK Client Secret
  );
}
```

### Best Practice: Short-Lived Tokens

```javascript
// Generate token just before joining
const iat = Math.floor(Date.now() / 1000) - 7200;  // 2 hours in past
const exp = Math.floor(Date.now() / 1000) + 10;    // 10 seconds from now

// Why this works:
// - exp is short-lived (security)
// - exp - iat >= 2 hours (Zoom requirement)
// - Token generated right before use
```

### Role Values

| Role | Value | Description |
|------|-------|-------------|
| Participant | 0 | Join as attendee |
| Host | 1 | Join as host (requires being meeting owner or having host key) |

---

## 2. ZAK Token (Zoom Access Key)

### What Is It?

A short-lived credential that proves your bot/app is authenticated as a specific Zoom user. Generated via the Zoom REST API.

### When to Use

| Scenario | ZAK Required? |
|----------|---------------|
| Meeting has "Only Authenticated Users Can Join" enabled | **Yes** |
| Starting a meeting as the host (when host not present) | **Yes** (host's ZAK) |
| Changing bot's profile picture to match a user | **Yes** |
| Regular meeting join | No |

### How to Get ZAK Token

**Step 1: Get OAuth Access Token**

```bash
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic {BASE64(client_id:client_secret)}" \
  -d "grant_type=authorization_code&code={auth_code}&redirect_uri={redirect_uri}"
```

**Step 2: Generate ZAK Token**

```bash
curl -X GET "https://api.zoom.us/v2/users/me/token?type=zak&ttl=7200" \
  -H "Authorization: Bearer {access_token}"
```

**Response:**
```json
{
  "token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### Required OAuth Scope

```
user:read:zak
```

### Using ZAK in SDK Join

```javascript
// Web SDK
ZoomMtg.join({
  signature: signature,      // JWT signature (always required)
  sdkKey: clientId,
  meetingNumber: meetingNumber,
  passWord: password,
  userName: "Meeting Bot",
  zak: zakToken,             // ZAK token for authenticated join
  success: (success) => console.log('Joined'),
  error: (error) => console.error(error)
});
```

### Key Properties

- **Short-lived**: Configurable TTL (typically 1-2 hours)
- **Any ZAK works**: Doesn't need to be from a meeting participant
- **No concurrency limit**: One service account can generate unlimited tokens
- **Expiry checked at join**: If already in meeting, bot stays connected even if ZAK expires

### Common Mistake

**Wrong:** Thinking ZAK must be from a meeting participant.

**Right:** Any Zoom account's ZAK satisfies "Only Authenticated Users" requirement. Create one service account (e.g., `meeting-bot@company.com`) for all your bots.

---

## 3. OBF Token (On-Behalf-Of Token)

### What Is It?

A new credential that ties your bot to a specific user who is present in the meeting. Required for external meetings starting **February 23, 2026**.

### Why Introduced?

Zoom introduced OBF tokens for accountability and transparency. It makes clear that an SDK app belongs to a specific person in the meeting.

### When to Use

| Date | External Meeting Requirement |
|------|------------------------------|
| Before Feb 23, 2026 | ZAK or OBF (optional) |
| **After Feb 23, 2026** | **ZAK or OBF required** |

### Critical Difference: OBF vs ZAK

| Aspect | ZAK Token | OBF Token |
|--------|-----------|-----------|
| User presence required | No | **Yes** - user MUST be in meeting |
| Bot disconnection | Stays if token owner leaves | **Immediately disconnected** if user leaves |
| Meeting scope | Any meeting | Specific meeting ID only |
| Attribution | Generic authentication | Tied to specific attending user |

### How to Get OBF Token

**Step 1: Get OAuth Access Token** (same as ZAK)

**Step 2: Generate OBF Token**

```bash
curl -X GET "https://api.zoom.us/v2/users/me/token?type=onbehalf&meeting_id={meeting_id}" \
  -H "Authorization: Bearer {access_token}"
```

**Response:**
```json
{
  "token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### Required OAuth Scope

```
user:read:token
```

### Using OBF in SDK Join

```javascript
// Web SDK
ZoomMtg.join({
  signature: signature,      // JWT signature (always required)
  sdkKey: clientId,
  meetingNumber: meetingNumber,
  passWord: password,
  userName: "Meeting Bot",
  obfToken: obfToken,        // OBF token (NOT zak)
  success: (success) => console.log('Joined'),
  error: (error) => console.error(error)
});
```

**Important:** `zak` and `obfToken` are **mutually exclusive**. Use only one.

### Handling Join Failures

If bot joins before authorizing user is in meeting:

```javascript
// SDK v6.6.10+ returns specific error code
// MEETING_FAIL_AUTHORIZED_USER_NOT_INMEETING

async function joinWithRetry(joinOptions, maxRetries = 5) {
  for (let i = 0; i < maxRetries; i++) {
    try {
      await ZoomMtg.join(joinOptions);
      return; // Success
    } catch (error) {
      if (error.code === 'MEETING_FAIL_AUTHORIZED_USER_NOT_INMEETING') {
        console.log(`User not in meeting yet. Retry ${i + 1}/${maxRetries}`);
        await sleep(3000); // Wait 3 seconds
      } else {
        throw error; // Different error, don't retry
      }
    }
  }
  throw new Error('Max retries exceeded - user never joined meeting');
}
```

### OBF Token Mapping

You must map users to their meetings:

1. **Zoom Meetings API**: `GET /users/{userId}/meetings`
2. **Calendar integration**: Parse meeting invites from Google Calendar/Outlook

---

## Complete Bot Join Flow

### Current (Pre-Feb 2026)

```javascript
// 1. Generate JWT signature (always required)
const signature = await generateSignature(sdkKey, sdkSecret, meetingNumber, 0);

// 2. Optionally get ZAK for authenticated-only meetings
let zakToken = null;
if (meetingRequiresAuth) {
  zakToken = await getZAKToken(accessToken);
}

// 3. Join meeting
await ZoomMtg.join({
  signature: signature,
  sdkKey: sdkKey,
  meetingNumber: meetingNumber,
  passWord: password,
  userName: "Meeting Bot",
  zak: zakToken,  // Optional
});
```

### Post-Feb 2026 (External Meetings)

```javascript
// 1. Generate JWT signature (always required)
const signature = await generateSignature(sdkKey, sdkSecret, meetingNumber, 0);

// 2. For external meetings, get OBF token
const obfToken = await getOBFToken(accessToken, meetingNumber);

// 3. Wait for authorizing user to join (if using OBF)
// ... implement retry logic ...

// 4. Join meeting
await ZoomMtg.join({
  signature: signature,
  sdkKey: sdkKey,
  meetingNumber: meetingNumber,
  passWord: password,
  userName: "Meeting Bot",
  obfToken: obfToken,  // For external meetings
});
```

---

## Linux Bot Implementation

For headless Linux bots, use the official sample:

```bash
# Clone sample repository
git clone git@github.com:zoom/meetingsdk-headless-linux-sample.git

# Configure (sample.config.toml)
[credentials]
client_id = "YOUR_CLIENT_ID"
client_secret = "YOUR_CLIENT_SECRET"

[meeting]
join_url = "https://zoom.us/j/123456789?pwd=xxx"
# OR
meeting_id = 123456789
password = "abc123"

# Optional tokens
zak_token = "..."   # For authenticated joins
obf_token = "..."   # For external meetings

# Run with Docker
docker compose up
```

---

## Common Mistakes

| Mistake | Reality | Fix |
|---------|---------|-----|
| JWT signatures are deprecated | Only JWT App Type is deprecated | Continue using JWT signatures for SDK |
| ZAK must be from meeting participant | Any Zoom account's ZAK works | Use single service account |
| Using both ZAK and OBF together | They're mutually exclusive | Use only one |
| Generating OBF before user in meeting | OBF requires user presence | Implement retry logic |
| Development credentials for external meetings | Dev credentials only work for your account | Get production credentials (4-6 week review) |

---

## Timeline

| Date | Change |
|------|--------|
| **Now** | JWT signatures required; ZAK optional |
| **Nov 2025** | SDK v6.6.10 with OBF-specific error codes |
| **Feb 23, 2026** | **OBF or ZAK required for external meetings** |

---

## OAuth Scopes Summary

| Token | Required Scope |
|-------|----------------|
| ZAK Token | `user:read:zak` |
| OBF Token | `user:read:token` |

## Resources

- **Meeting SDK Auth**: https://developers.zoom.us/docs/meeting-sdk/auth/
- **OBF Token Announcement**: https://developers.zoom.us/blog/transition-to-obf-token-meetingsdk-apps/
- **Linux SDK Sample**: https://github.com/zoom/meetingsdk-headless-linux-sample
- **Developer Forum**: https://devforum.zoom.us/
````

</details>
