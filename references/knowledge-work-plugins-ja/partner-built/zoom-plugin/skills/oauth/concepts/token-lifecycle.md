# トークンのライフサイクル

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/oauth/concepts/token-lifecycle.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/oauth/concepts/token-lifecycle.md`

# トークンのライフサイクル

Zoom OAuth トークンの作成、有効期限切れ、更新、およびリボケの理解は、信頼性の高い統合の構築に不可欠です。

## トークンタイプ

### アクセストークン
- **目的:** API リクエストの認証
- **ライフタイム:** 1時間(全OAuthフロー)
- **使用法:** `Authorization: Bearer {access_token}` ヘッダ
- **フォーマット:** 不透明文字列(JWTではありません)

### トークンをリフレッシュ
- **目的:** ユーザ再認証なしで新しいアクセストークンを取得する
- **ライフタイム:** ヴァリー・バイ・ザ・ flow/account/app 設定;~90日は、一部のユーザーベースのフロー(変更可能な動作として扱われる)に共通しています。
- **利用状況:** S2S OAuth とチャットボットがリフレッシュトークンを持たない
- **回転:** 更新されたトークンは、新しいリフレッシュトークン(古いものが無効になります)を返します。

### 認証コード
- **目的:** アクセストークンに交換される一時コード
- **ライフタイム:** 5分
- **使用法:** ユーザーOAuthとデバイスフローのみ
- **ワンタイムの使用:** 交換後のコードが無効になります

---

## 有効期限の概略

| フローリング | アクセストークン | トークンをリフレッシュ | 戦略 |
|------|--------------|---------------|----------|
| **S2S OAuthの特長** | 1時間 | なし | 有効期限前のトークンをリクエストする |
| **ユーザー OAuth** | 1時間 | ～90日(通常) | リフレッシュトークンを使用して、新しいアクセストークンを取得 |
| **デバイスフロー** | 1時間 | ～90日(通常) | リフレッシュトークンを使用して、新しいアクセストークンを取得 |
| **チャットボット** | 1時間 | なし | 有効期限前のトークンをリクエストする |

---

## S2S OAuth & Chatbotトークンのライフサイクル

### タイムライン

``````text
┌────────────────────────────────────────────────────┐
│                                                    │
│ トークンリクエスト │
│       │                                            │
│       v                                            │
│ [ アクセストークン有効 ] │
│                                                    │
│ ├─────
│                                                    │
│ トークン │
│ 終了 │
│                                                │   │
│                                                v   │
│ 新規トークンのリクエスト ─────> [ 新アクセストークンの有効化]
│                                                    │
└────────────────────────────────────────────────────┘
``````

### 戦略: TTL でキャッシュ

``````text
const redis = require('redis');
const client = redis.createClient();

const getToken = async () => {
  // キャッシュを最初にチェックする
  let token = await client.get('zoom_access_token');
  
  if (!token) {
    // 新規トークンをリクエストする
    const response = await axios.post('https://zoom.us/oauth/token', ...);
    const { access_token, expires_in } = response.data;
    
    // TTL でキャッシュ (10 秒バッファ)
    await client.setex('zoom_access_token', expires_in - 10, access_token);
    
    token = access_token;
  }
  
  return token;
};
``````

**主要ポイント:**
- ✅ RedisのキャッシュトークンをTTLマッチング有効期限でキャッシュ
- ✅ レース条件を防止するために10秒の緩衝を使用して下さい
- ✅ すべてのリクエスト間で共有される単一トークン
- 〇 新規トークンをリクエストしない
- 〇 「リフレッシュ」を試みない(リフレッシュトークンは存在しない)

---

## ユーザー OAuth およびデバイスフロートークンのライフサイクル

### タイムライン

``````text
┌────────────────────────────────────────────────────────────────────┐
│                                                                    │
│ ユーザー認証 │
│       │                                                            │
│       v                                                            │
│ [ アクセストークン有効 ] │
│ 【 リフレッシュトークン 有効 】─────
│                                                                 │  │
│ ├──── ─ │
│                                                                 │  │
│ アクセストークンの有効期限 │ │
│                                     │                           │  │
│                                     v                           │  │
│ リクエストをリフレッシュ ────────── ─ [ 新アクセストークン有効 ] │
│ 【 新改築トークン有効】──────ーーーーー
│                                                            │   │  │
│ ├──── ─ │ │ │
│                                                            │   │  │
│ アクセストークンの有効期限 │ │ │
│                                     │                      │   │  │
│                                     v                      │   │  │
│ リクエストをリフレッシュ ────────── ─ [ 新アクセストークン有効 ] │ │ │
│ 【 新改築トークン有効】 │ │ │
│                                                            │   │  │
│ ... さわやかな～90日(だいたい)まで・・・ │ │ │
│                                                            │   │  │
│ ├─────～90日( ́∀`) ─────
│                                                                │  │
│ トークン・エクスプレッションを新たにする │ │
│                                            │                   │  │
│                                            v                   │  │
│ ユーザー再認証(OAuthフローの再起動) │ │
│                                                                    │
└────────────────────────────────────────────────────────────────────┘
``````

### 戦略:オートリフレッシュミドルウェア

``````text
const tokenMiddleware = async (req, res, next) => {
  const userId = req.session.userId;
  
  // データベースからユーザーのトークンを取得する
  let { access_token, refresh_token, token_expiry } = await getUserTokens(userId);
  
  // アクセストークンが期限切れになったか、期限切れになるかどうか確認(5分バッファ)
  const now = Date.now();
  const expiresIn = token_expiry - now;
  
  if (expiresIn < 300000) { // 残り5分以内
    // トークンをリフレッシュ
    const response = await axios.post(
      'https://zoom.us/oauth/token',
      qs.stringify({
        grant_type: 'refresh_token',
        refresh_token: refresh_token
      }),
      {
        headers: {
          'Authorization': `Basic ${Buffer.from(
            `${CLIENT_ID}:${CLIENT_SECRET}`
          ).toString('base64')}`,
          'Content-Type': 'application/x-www-form-urlencoded'
        }
      }
    );
    
    const { access_token: new_access_token, refresh_token: new_refresh_token, expires_in } = response.data;
    
    // CRITICAL: データベースにBOTHトークンを更新する
    await updateUserTokens(userId, {
      access_token: new_access_token,
      refresh_token: new_refresh_token, // 新しくリフレッシュトークン
      token_expiry: now + (expires_in * 1000)
    });
    
    access_token = new_access_token;
  }
  
  // リクエストするトークンを添付
  req.zoomToken = access_token;
  next();
};
``````

**主要ポイント:**
- ✅ BEFOREトークンが期限切れになるように変更します(推奨5分バッファ)
- ✅ **ALWAYSは新しいリフレッシュトークンを保存します** (旧1つが無効になります)
- ✅ データベース内のユーザごとのトークンを保存
- ✅ トークンを残りの部分で暗号化する(AES-256 最小値)
- *2 リフレッシュ後のリフレッシュトークンを再利用しないでください。
- 〇 API 401 エラーが更新をトリガーするのを待ちません。

---

## トークンの回転を新たにして下さい

**臨床:** Zoomはリフレッシュトークンを毎回回転させます。

### リフレッシュ中に何が起こるか

``````text
リフレッシュする前に:
  access_token : "abc123" (有効期限)
  refresh_token : "xyz789" (有効)

リクエスト:
  POST /oauth/token
  grant_type=refresh_token
  refresh_token =xyz789 の

応答:
  {
    " access_token": "def456", // 新しいアクセストークン
    " refresh_token": "uvw012", // 新しいリフレッシュトークン
    "expires_in": 3600
  }

リフレッシュした後:
  access_token : "def456" (1時間有効)
  refresh_token : "uvw012" (寿命は異なります。~90日は一般的です)

  OLD refresh_token "xyz789" は、現在使用中です
``````

### 共通ミズタケ

``````text
// 〇 WRONG: 新しいリフレッシュトークンを保存しない
const response = await refreshToken(old_refresh_token);
const { access_token } = response.data; // アクセストークンを保存するだけ

await updateUserTokens(userId, { access_token }); // トークンの更新は完了しません!

// 次の更新はエラー4735 "無効なリフレッシュトークン"で失敗します
``````

``````text
// ✅ CORRECT: トークンを両方保存する
const response = await refreshToken(old_refresh_token);
const { access_token, refresh_token } = response.data;

await updateUserTokens(userId, {
  access_token,
  refresh_token // 新しくリフレッシュトークンを保存する必要があります
});
``````

---

## 認証コードの有効期限

**ライフタイム:** 5分

### タイムライン

``````text
ユーザは「許可」をクリック
       │
       v
認可コード発行(5分)
       │
       │ ← 5分以内のトークンの交換コード
       v
[アクセストークン+トークンをリフレッシュ]

交換しないコードが5分以内にない場合:
  → エラー4733「無効な認可コード」
  → ユーザは再承認しなければなりません
``````

### 導入事例

``````text
app.get('/callback', async (req, res) => {
  const { code } = req.query;
  
  try {
    // トークンの交換コード IMMEDIATELY
    const response = await axios.post('https://zoom.us/oauth/token', {
      grant_type: 'authorization_code',
      code: code,
      redirect_uri: process.env.REDIRECT_URI
    }, ...);
    
    // トークンを保存
    await saveTokens(response.data);
    
  } catch (error) {
    if (error.response?.data?.error === 'invalid_grant') {
      // 期限切れのコード(4733) または既に使用済み
      res.send('Authorization code expired. Please re-authorize.');
    }
  }
});
``````

**主要ポイント:**
- ✅ 交換許可コード **すぐに** 受取時に
- ✅ 認証コードは1回限りの使い分けです。
- 〇 認証コードをキャッシュまたは保存しないでください
- 〇トークン交換を遅らせないでください

---

## トークンの取消

### トークンが再発されるとき

1. **ユーザーのアプリを再承認します。**
   - 以前のトークンが無効になるため、
   - 新規トークンが発行されます

2. **ユーザーはアプリを削除します。**
   - ユーザーが無効になるトークンは、全て無効になります。
   - ユーザーは、再度アクセスを許可する権限を付与する必要があります

3. **明示的な取消:**
   - アプリの呼び出しは `https://zoom.us/oauth/revoke` エンドポイント
   - トークンがすぐに無効になります

4. **トークンの有効期限が切れる(ライフタイムは異なります):**
   - リフレッシュできない
   - ユーザは再承認しなければなりません

### トークンAPIの再発行

``````text
const revokeToken = async (access_token) => {
  await axios.post(
    'https://zoom.us/oauth/revoke',
    qs.stringify({
      token: access_token
    }),
    {
      headers: {
        'Authorization': `Basic ${Buffer.from(
          `${CLIENT_ID}:${CLIENT_SECRET}`
        ).toString('base64')}`,
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    }
  );
  
  // トークンが再発されるようになりました
  // データベースから削除する
  await deleteUserTokens(userId);
};
``````

**受け取るもの:**
- アクセストークンが無効になってしまう
- トークンが無効に即座に更新される
- トークンを返したすべての API リクエストは 401 を返します。

---

## エラーコード

| コード | エラー | 意味する | 対応 |
|------|-------|---------|--------|
| **4733** | 無効な認証コード | 有効期限が切れる(5分) | ユーザは再承認しなければなりません |
| **4735** | 無効なリフレッシュトークン | トークンが期限切れまたは回転された状態をリフレッシュ | ユーザは再承認しなければなりません |
| **4741** | トークンが再発されました | トークンは明示的に再発されました | ユーザは再承認しなければなりません |
| **401** | 不正な権限 | アクセストークンが期限切れまたは無効 | トークンをリフレッシュ(利用可能な場合)または再認証 |

---

## 推奨事項

### 1.キャッシュS2Sトークン

``````text
// ✅ TTL で Redis のキャッシュ
await redis.setex('zoom_token', expires_in - 10, access_token);
``````

``````text
// 〇 あらゆる API 呼び出しで新しいトークンをリクエストする
const token = await getToken(); // 毎回? なし!
await makeAPIRequest(token);
``````

### 2. リフレッシュBEFOREの有効期限

``````text
// ✅ バッファでリフレッシュ(5分前に)
if (expiresIn < 300000) {
  await refreshToken();
}
``````

``````text
// 〇 401 エラー待ち
try {
  await makeAPIRequest(token);
} catch (err) {
  if (err.status === 401) {
    await refreshToken(); // 後半!
  }
}
``````

### 3. 常に新しい保存トークンを新たに更新

``````text
// ✅ トークンを両方更新する
const { access_token, refresh_token } = await refresh();
await saveTokens({ access_token, refresh_token });
``````

``````text
// 〇アクセストークンのみ保存
const { access_token } = await refresh();
await saveTokens({ access_token }); // 保存されていないトークンをリフレッシュ!
``````

### 4. トークンを残りの部分で暗号化する

``````text
// ✅ 保存する前に暗号化する
const encrypted = encrypt(access_token, CIPHER_KEY);
await db.query('UPDATE users SET token = ? WHERE id = ?', [encrypted, userId]);
``````

``````text
// 〇 文脈の保存
await db.query('UPDATE users SET token = ? WHERE id = ?', [access_token, userId]);
``````

### 5. ハンドルの取消は優雅に

``````text
// ✅ 再発されたトークンを検知し、再発行を促す
if (error.code === 4741) {
  await deleteUserTokens(userId);
  res.redirect('/auth'); // 再認証
}
``````

---

## トークンの問題のデバッグ

### 症状:「トークンが期限切れ」すぐに取得

**原因:** サーバークロックが間違っている

**ソリューション:**
``````text
# サーバーの時間を同期
sudo ntpdate -s time.nist.gov
``````

### 症状:「無効なリフレッシュトークン」で失敗するリフレッシュ(4735)

**原因:** 回転後、旧リフレッシュトークンを使用

**ソリューション:**
- データベースをチェック: 新しいリフレッシュトークンを保存しますか?
- チェックコード:BOTH access_tokenとrefresh_tokenを更新しますか?

### 症状:承認コードは「無効な付与」で失敗します(4733)

**原因:** 有効期限が切れる(5分経過)

**ソリューション:**
- コールバックですぐにコードを交換
- コードは一回限りの使用です(キャッシュしません)

### 症状: 予期しないとすべてのトークンが呼び出される

**原因:** ユーザーがアプリを再承認するか、削除する

**ソリューション:**
- 検出 401/4741 エラー
- ユーザが再承認する

---

## 次の手順

- **自動リフレッシュを実施** → [../examples/token-refresh.md](../examples/token-refresh.md)
- **Fix トークンエラー** → [../troubleshooting/token-issues.md](../troubleshooting/token-issues.md)
- **OAuth フローを理解する** → [oauth-flows.mdの特長](oauth-flows.md)

---

<details>
<summary>原文を開く</summary>

````text
# Token Lifecycle

Understanding how Zoom OAuth tokens are created, expire, refresh, and revoke is critical for building reliable integrations.

## Token Types

### Access Token
- **Purpose:** Authenticate API requests
- **Lifetime:** 1 hour (all OAuth flows)
- **Usage:** `Authorization: Bearer {access_token}` header
- **Format:** Opaque string (not JWT)

### Refresh Token
- **Purpose:** Obtain new access tokens without user re-authorization
- **Lifetime:** Varies by flow/account/app configuration; ~90 days is common for some user-based flows (treat as changeable behavior)
- **Availability:** S2S OAuth and Chatbot do NOT have refresh tokens
- **Rotation:** Each refresh returns a NEW refresh token (old one becomes invalid)

### Authorization Code
- **Purpose:** Temporary code exchanged for access token
- **Lifetime:** 5 minutes
- **Usage:** User OAuth and Device Flow only
- **One-time use:** Code becomes invalid after exchange

---

## Expiration Summary

| Flow | Access Token | Refresh Token | Strategy |
|------|--------------|---------------|----------|
| **S2S OAuth** | 1 hour | None | Request new token before expiration |
| **User OAuth** | 1 hour | ~90 days (commonly) | Use refresh token to get new access token |
| **Device Flow** | 1 hour | ~90 days (commonly) | Use refresh token to get new access token |
| **Chatbot** | 1 hour | None | Request new token before expiration |

---

## S2S OAuth & Chatbot Token Lifecycle

### Timeline

```
┌────────────────────────────────────────────────────┐
│                                                    │
│  Token Request                                     │
│       │                                            │
│       v                                            │
│  [ Access Token Valid ]                            │
│                                                    │
│  ├───────────────────── 1 hour ──────────────────┤ │
│                                                    │
│                                           Token    │
│                                           Expires  │
│                                                │   │
│                                                v   │
│  Request New Token ────────────────> [ New Access Token Valid ]
│                                                    │
└────────────────────────────────────────────────────┘
```

### Strategy: Cache with TTL

```javascript
const redis = require('redis');
const client = redis.createClient();

const getToken = async () => {
  // Check cache first
  let token = await client.get('zoom_access_token');
  
  if (!token) {
    // Request new token
    const response = await axios.post('https://zoom.us/oauth/token', ...);
    const { access_token, expires_in } = response.data;
    
    // Cache with TTL (10 second buffer before actual expiration)
    await client.setex('zoom_access_token', expires_in - 10, access_token);
    
    token = access_token;
  }
  
  return token;
};
```

**Key Points:**
- ✅ Cache token in Redis with TTL matching expiration
- ✅ Use 10-second buffer to prevent race conditions
- ✅ Single token shared across all requests
- ❌ Do NOT request new token on every API call
- ❌ Do NOT try to "refresh" (no refresh token exists)

---

## User OAuth & Device Flow Token Lifecycle

### Timeline

```
┌────────────────────────────────────────────────────────────────────┐
│                                                                    │
│  User Authorizes                                                   │
│       │                                                            │
│       v                                                            │
│  [ Access Token Valid ]                                            │
│  [ Refresh Token Valid ]────────────────────────────────────────┐  │
│                                                                 │  │
│  ├───────────── 1 hour ────────────┤                            │  │
│                                                                 │  │
│                            Access Token Expires                 │  │
│                                     │                           │  │
│                                     v                           │  │
│  Refresh Request ──────────> [ New Access Token Valid ]         │  │
│                              [ New Refresh Token Valid ]────┐   │  │
│                                                            │   │  │
│  ├───────────── 1 hour ────────────┤                       │   │  │
│                                                            │   │  │
│                            Access Token Expires            │   │  │
│                                     │                      │   │  │
│                                     v                      │   │  │
│  Refresh Request ──────────> [ New Access Token Valid ]    │   │  │
│                              [ New Refresh Token Valid ]   │   │  │
│                                                            │   │  │
│  ... Continue refreshing up to ~90 days (commonly) ...      │   │  │
│                                                            │   │  │
│  ├──────────────────────── ~90 days (commonly) ───────────┤   │  │
│                                                                │  │
│                                    Refresh Token Expires       │  │
│                                            │                   │  │
│                                            v                   │  │
│  User Must Re-Authorize (restart OAuth flow)                   │  │
│                                                                    │
└────────────────────────────────────────────────────────────────────┘
```

### Strategy: Auto-Refresh Middleware

```javascript
const tokenMiddleware = async (req, res, next) => {
  const userId = req.session.userId;
  
  // Get user's tokens from database
  let { access_token, refresh_token, token_expiry } = await getUserTokens(userId);
  
  // Check if access token is expired or will expire soon (5 minute buffer)
  const now = Date.now();
  const expiresIn = token_expiry - now;
  
  if (expiresIn < 300000) { // Less than 5 minutes remaining
    // Refresh the token
    const response = await axios.post(
      'https://zoom.us/oauth/token',
      qs.stringify({
        grant_type: 'refresh_token',
        refresh_token: refresh_token
      }),
      {
        headers: {
          'Authorization': `Basic ${Buffer.from(
            `${CLIENT_ID}:${CLIENT_SECRET}`
          ).toString('base64')}`,
          'Content-Type': 'application/x-www-form-urlencoded'
        }
      }
    );
    
    const { access_token: new_access_token, refresh_token: new_refresh_token, expires_in } = response.data;
    
    // CRITICAL: Update BOTH tokens in database
    await updateUserTokens(userId, {
      access_token: new_access_token,
      refresh_token: new_refresh_token, // NEW refresh token
      token_expiry: now + (expires_in * 1000)
    });
    
    access_token = new_access_token;
  }
  
  // Attach token to request
  req.zoomToken = access_token;
  next();
};
```

**Key Points:**
- ✅ Refresh BEFORE token expires (5-minute buffer recommended)
- ✅ **ALWAYS save the NEW refresh token** (old one becomes invalid)
- ✅ Store tokens per user in database
- ✅ Encrypt tokens at rest (AES-256 minimum)
- ❌ Do NOT reuse old refresh token after refresh
- ❌ Do NOT wait for API 401 errors to trigger refresh

---

## Refresh Token Rotation

**CRITICAL:** Zoom rotates refresh tokens on every refresh.

### What Happens During Refresh

```
Before Refresh:
  access_token: "abc123"  (expired)
  refresh_token: "xyz789" (valid)

Request:
  POST /oauth/token
  grant_type=refresh_token
  refresh_token=xyz789

Response:
  {
    "access_token": "def456",      // NEW access token
    "refresh_token": "uvw012",     // NEW refresh token
    "expires_in": 3600
  }

After Refresh:
  access_token: "def456"  (valid for 1 hour)
  refresh_token: "uvw012" (lifetime varies; ~90 days is common)
  
  OLD refresh_token "xyz789" is NOW INVALID
```

### Common Mistake

```javascript
// ❌ WRONG: Not saving new refresh token
const response = await refreshToken(old_refresh_token);
const { access_token } = response.data; // Only saving access token

await updateUserTokens(userId, { access_token }); // Refresh token not updated!

// Next refresh will fail with error 4735 "Invalid refresh token"
```

```javascript
// ✅ CORRECT: Saving both tokens
const response = await refreshToken(old_refresh_token);
const { access_token, refresh_token } = response.data;

await updateUserTokens(userId, {
  access_token,
  refresh_token // MUST save new refresh token
});
```

---

## Authorization Code Expiration

**Lifetime:** 5 minutes

### Timeline

```
User Clicks "Allow"
       │
       v
Authorization Code Issued (expires in 5 minutes)
       │
       │  ← Exchange code for token within 5 minutes
       v
[ Access Token + Refresh Token ]

If code not exchanged within 5 minutes:
  → Error 4733 "Invalid authorization code"
  → User must re-authorize
```

### Implementation

```javascript
app.get('/callback', async (req, res) => {
  const { code } = req.query;
  
  try {
    // Exchange code for token IMMEDIATELY
    const response = await axios.post('https://zoom.us/oauth/token', {
      grant_type: 'authorization_code',
      code: code,
      redirect_uri: process.env.REDIRECT_URI
    }, ...);
    
    // Store tokens
    await saveTokens(response.data);
    
  } catch (error) {
    if (error.response?.data?.error === 'invalid_grant') {
      // Code expired (4733) or already used
      res.send('Authorization code expired. Please re-authorize.');
    }
  }
});
```

**Key Points:**
- ✅ Exchange authorization code **immediately** upon receiving it
- ✅ Authorization codes are one-time use
- ❌ Do NOT cache or store authorization codes
- ❌ Do NOT delay token exchange

---

## Token Revocation

### When Tokens Are Revoked

1. **User re-authorizes your app:**
   - All previous tokens for that user become invalid
   - New tokens are issued

2. **User removes your app:**
   - All tokens for that user become invalid
   - User must re-authorize to grant access again

3. **Explicit revocation:**
   - Your app calls `https://zoom.us/oauth/revoke` endpoint
   - Tokens become invalid immediately

4. **Refresh token expires (lifetime varies):**
   - Can no longer refresh
   - User must re-authorize

### Revoke Token API

```javascript
const revokeToken = async (access_token) => {
  await axios.post(
    'https://zoom.us/oauth/revoke',
    qs.stringify({
      token: access_token
    }),
    {
      headers: {
        'Authorization': `Basic ${Buffer.from(
          `${CLIENT_ID}:${CLIENT_SECRET}`
        ).toString('base64')}`,
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    }
  );
  
  // Token is now revoked
  // Delete from database
  await deleteUserTokens(userId);
};
```

**What Gets Revoked:**
- Access token becomes invalid immediately
- Refresh token becomes invalid immediately
- All API requests with revoked token return 401

---

## Error Codes

| Code | Error | Meaning | Action |
|------|-------|---------|--------|
| **4733** | Invalid authorization code | Code expired (5 min) or already used | User must re-authorize |
| **4735** | Invalid refresh token | Refresh token expired or rotated | User must re-authorize |
| **4741** | Token has been revoked | Token was explicitly revoked | User must re-authorize |
| **401** | Unauthorized | Access token expired or invalid | Refresh token (if available) or re-authorize |

---

## Best Practices

### 1. Cache S2S Tokens

```javascript
// ✅ Cache in Redis with TTL
await redis.setex('zoom_token', expires_in - 10, access_token);
```

```javascript
// ❌ Request new token on every API call
const token = await getToken(); // Every time? No!
await makeAPIRequest(token);
```

### 2. Refresh BEFORE Expiration

```javascript
// ✅ Refresh with buffer (5 minutes before expiry)
if (expiresIn < 300000) {
  await refreshToken();
}
```

```javascript
// ❌ Wait for 401 error
try {
  await makeAPIRequest(token);
} catch (err) {
  if (err.status === 401) {
    await refreshToken(); // Too late!
  }
}
```

### 3. Always Save New Refresh Token

```javascript
// ✅ Update both tokens
const { access_token, refresh_token } = await refresh();
await saveTokens({ access_token, refresh_token });
```

```javascript
// ❌ Only save access token
const { access_token } = await refresh();
await saveTokens({ access_token }); // Refresh token not saved!
```

### 4. Encrypt Tokens at Rest

```javascript
// ✅ Encrypt before storing
const encrypted = encrypt(access_token, CIPHER_KEY);
await db.query('UPDATE users SET token = ? WHERE id = ?', [encrypted, userId]);
```

```javascript
// ❌ Store in plain text
await db.query('UPDATE users SET token = ? WHERE id = ?', [access_token, userId]);
```

### 5. Handle Revocation Gracefully

```javascript
// ✅ Detect revoked tokens and prompt re-auth
if (error.code === 4741) {
  await deleteUserTokens(userId);
  res.redirect('/auth'); // Re-authorize
}
```

---

## Debugging Token Issues

### Symptom: "Token expired" immediately after getting it

**Cause:** Server clock is incorrect

**Solution:**
```bash
# Sync server time
sudo ntpdate -s time.nist.gov
```

### Symptom: Refresh fails with "Invalid refresh token" (4735)

**Cause:** Using old refresh token after it was rotated

**Solution:**
- Check database: Are you saving the NEW refresh token?
- Check code: Are you updating BOTH access_token AND refresh_token?

### Symptom: Authorization code fails with "Invalid grant" (4733)

**Cause:** Code expired (5 minutes passed) or already used

**Solution:**
- Exchange code immediately in callback
- Codes are one-time use (don't cache)

### Symptom: All tokens revoked unexpectedly

**Cause:** User re-authorized your app or removed it

**Solution:**
- Detect 401/4741 errors
- Prompt user to re-authorize

---

## Next Steps

- **Implement auto-refresh** → [../examples/token-refresh.md](../examples/token-refresh.md)
- **Fix token errors** → [../troubleshooting/token-issues.md](../troubleshooting/token-issues.md)
- **Understand OAuth flows** → [oauth-flows.md](oauth-flows.md)
````

</details>
