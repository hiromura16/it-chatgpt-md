# 状態変数(CSRFの保護)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/oauth/concepts/state-parameter.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/oauth/concepts/state-parameter.md`

# 状態変数(CSRFの保護)

`state` パラメータは、OAuth フローにおけるクロスサイトリクエストフォアロジー(CSRF)攻撃を防止します。

## OAuthのCSRFとは?

### 攻撃シナリオ(国外)

``````text
1. 被害者のアカウントのOAuthフローを開始
2. 攻撃者はコールバックで認可コードを取得します
3. 攻撃者のトリックは、攻撃者のコードでコールバックURLを訪問するために犠牲者をトリック
4. 犠牲者のアプリアカウントに攻撃者のZoomアカウントをリンクするVictimのアプリ交換コード
5. 被害者のアプリデータにアクセスできるようになりました
``````

### 保護(国家と)

``````text
1. OAuth にリダイレクトする前に、アプリはランダムな状態を生成します。
2. ユーザーのセッションでアプリストアの状態
3. Zoomはコールバックの州を含んでいます
4. ステートマッチセッションを検証するアプリ
5. 状態が一致しない場合 → 拒否(検出されるCSRF)
``````

## 導入事例

### ステップ1:ランダム状態を生成

``````text
const crypto = require('crypto');

app.get('/auth', (req, res) => {
  // 暗号化された無作為な状態を生成
  const state = crypto.randomBytes(16).toString('hex');
  
  // セッションに保存(サーバー側)
  req.session.oauthState = state;
  
  const authURL = new URL('https://zoom.us/oauth/authorize');
  authURL.searchParams.set('response_type', 'code');
  authURL.searchParams.set('client_id', process.env.ZOOM_CLIENT_ID);
  authURL.searchParams.set('redirect_uri', process.env.ZOOM_REDIRECT_URL);
  authURL.searchParams.set('state', state); // 状態を含んで下さい
  
  res.redirect(authURL.toString());
});
``````

### ステップ2:コールバックの州を検証する

``````text
app.get('/callback', async (req, res) => {
  const { code, state } = req.query;
  const sessionState = req.session.oauthState;
  
  // 状態のマッチを検証
  if (state !== sessionState) {
    return res.status(403).send('Invalid state parameter - possible CSRF attack');
  }
  
  // クリーンアップ状態(ワンタイム使用)
  delete req.session.oauthState;
  
  // トークン交換で受ける
  const tokens = await exchangeCodeForToken(code);
  // ...
});
``````

## 状態変数 流れ

``````text
┌─────────────┐               ┌──────────────┐               ┌──────────────┐
│ アプリ │ │ ユーザーセッション │ │ Zoom OAuth │
└──────┬──────┘               └──────┬───────┘               └──────┬───────┘
       │                             │                              │
       │ 1. ステートを生成 │ │
       │ │ │
       │                             │                              │
       │ 2. セッション内の店舗 │ │
       │──── ‐ セッション.oauthState = "abc123"
       │                             │                              │
       │ 3. 国家と承認するリダイレクト │
       │https://zoom.us/oauth/authorize?state=abc123                │
       │───────────────────────────────────────────────────────────>│
       │                             │                              │
       │ 4. ユーザ認証 │ │
       │                             │                              │
       │ 5. 状態のコールバックへのリダイレクト │
       │ /callback?code=xyz&state=abc123 │
       │<───────────────────────────────────────────────────────────│
       │                             │                              │
       │ 6. セッション状態の取得 │ │
       │<─── セッション・スタッズ=abc123』 │
       │                             │                              │
       │ 7. 状態 ====セッションステータスを検証する │
       │ 「abc123」===「abc123」 ✓ │
       │                             │                              │
       │ 8.トークンの交換コード │ │
       │───────────────────────────────────────────────────────────>│
       │                             │                              │
``````

## よくある間違い

### 1. 国家の検証をしない

``````text
// 〇 WRONG: 任意の状態を受け入れる
app.get('/callback', async (req, res) => {
  const { code } = req.query;
  // 状態検証は不要!
  await exchangeCodeForToken(code);
});
``````

``````text
// ✅ CORRECT: 状態を検証する
app.get('/callback', async (req, res) => {
  const { code, state } = req.query;
  
  if (state !== req.session.oauthState) {
    return res.status(403).send('CSRF detected');
  }
  
  await exchangeCodeForToken(code);
});
``````

### 2. 予測可能な状態の使用

``````text
// 〇 WRONG:予測可能な状態
const state = Date.now().toString(); // 攻撃者は予測できます!
``````

``````text
// ✅ CORRECT: 暗号化されたランダムな状態
const state = crypto.randomBytes(16).toString('hex');
``````

### 3. 状態の再利用

``````text
// 〇 WRONG: 使用後の状態を削除しない
if (state === req.session.oauthState) {
  // セッション中の状態の残りは再利用できます!
}
``````

``````text
// ✅ CORRECT: 確認後の状態を削除します
if (state === req.session.oauthState) {
  delete req.session.oauthState; // ワンタイム使用
}
``````

## ステート + PKCE 一緒に

最大限のセキュリティのために、両方を使用して下さい:

``````text
app.get('/auth', (req, res) => {
  // 状態を発生(CSRFの保護)
  const state = crypto.randomBytes(16).toString('hex');
  req.session.oauthState = state;
  
  // PKCE(認証コードの相互認識保護)を生成
  const { code_verifier, code_challenge } = generatePKCE();
  req.session.pkceVerifier = code_verifier;
  
  const authURL = new URL('https://zoom.us/oauth/authorize');
  authURL.searchParams.set('response_type', 'code');
  authURL.searchParams.set('client_id', CLIENT_ID);
  authURL.searchParams.set('redirect_uri', REDIRECT_URI);
  authURL.searchParams.set('state', state); // CSRF の保護
  authURL.searchParams.set('code_challenge', code_challenge); // PKCE
  authURL.searchParams.set('code_challenge_method', 'S256');
  
  res.redirect(authURL.toString());
});

app.get('/callback', async (req, res) => {
  const { code, state } = req.query;
  
  // 状態(CSRF)を検証
  if (state !== req.session.oauthState) {
    return res.status(403).send('CSRF detected');
  }
  
  // 交換と交換 code_verifier (PKCE)
  const code_verifier = req.session.pkceVerifier;
  const tokens = await exchangeCode(code, code_verifier);
  
  // クリーンアップ
  delete req.session.oauthState;
  delete req.session.pkceVerifier;
});
``````

## モバイル アプリ

サーバー側のセッションなしでモバイルアプリの場合:

``````text
// 安全なストレージで状態を保存
const state = generateRandomString();
await SecureStore.setItemAsync('oauth_state', state);

// コールバックで検証
const storedState = await SecureStore.getItemAsync('oauth_state');
if (receivedState !== storedState) {
  throw new Error('CSRF detected');
}

// クリーンアップ
await SecureStore.deleteItemAsync('oauth_state');
``````

## 推奨事項

1. **常に状態を使用する** ユーザー OAuth およびデバイスフロー
2. **暗号化されたランダムな状態を生成** (タイムスタンプ、シーケンシャルIDなし)
3. **ステートサーバ側を格納** セッション(クライアント側クッキーではなく)
4. **確認後の状態を削除します**(ワンタイム使用)
5. **PKCE と組み合わせる** モバイル/SPAアプリ用

## 次の手順

- **状態+ PKCEの実装** → [../examples/pkce-implementation.md](../examples/pkce-implementation.md)
- **PKCE の理解** → [pkce.md](pkce.md)
- **OAuth エラーを修正** → [../troubleshooting/common-errors.md](../troubleshooting/common-errors.md)

---

<details>
<summary>原文を開く</summary>

````text
# State Parameter (CSRF Protection)

The `state` parameter prevents Cross-Site Request Forgery (CSRF) attacks in OAuth flows.

## What is CSRF in OAuth?

### Attack Scenario (Without State)

```
1. Attacker initiates OAuth flow for victim's account
2. Attacker gets authorization code in callback
3. Attacker tricks victim into visiting callback URL with attacker's code
4. Victim's app exchanges code and links attacker's Zoom account to victim's app account
5. Attacker now has access to victim's app data
```

### Protection (With State)

```
1. App generates random state before redirecting to OAuth
2. App stores state in user's session
3. Zoom includes state in callback
4. App verifies state matches session
5. If state doesn't match → Reject (CSRF detected)
```

## Implementation

### Step 1: Generate Random State

```javascript
const crypto = require('crypto');

app.get('/auth', (req, res) => {
  // Generate cryptographically secure random state
  const state = crypto.randomBytes(16).toString('hex');
  
  // Store in session (server-side)
  req.session.oauthState = state;
  
  const authURL = new URL('https://zoom.us/oauth/authorize');
  authURL.searchParams.set('response_type', 'code');
  authURL.searchParams.set('client_id', process.env.ZOOM_CLIENT_ID);
  authURL.searchParams.set('redirect_uri', process.env.ZOOM_REDIRECT_URL);
  authURL.searchParams.set('state', state); // Include state
  
  res.redirect(authURL.toString());
});
```

### Step 2: Verify State in Callback

```javascript
app.get('/callback', async (req, res) => {
  const { code, state } = req.query;
  const sessionState = req.session.oauthState;
  
  // Verify state matches
  if (state !== sessionState) {
    return res.status(403).send('Invalid state parameter - possible CSRF attack');
  }
  
  // Clean up state (one-time use)
  delete req.session.oauthState;
  
  // Proceed with token exchange
  const tokens = await exchangeCodeForToken(code);
  // ...
});
```

## State Parameter Flow

```
┌─────────────┐               ┌──────────────┐               ┌──────────────┐
│  Your App   │               │  User Session│               │  Zoom OAuth  │
└──────┬──────┘               └──────┬───────┘               └──────┬───────┘
       │                             │                              │
       │ 1. Generate state           │                              │
       │    state = "abc123"         │                              │
       │                             │                              │
       │ 2. Store in session         │                              │
       │────────────────────────────>│ session.oauthState = "abc123"
       │                             │                              │
       │ 3. Redirect to authorize with state                        │
       │https://zoom.us/oauth/authorize?state=abc123                │
       │───────────────────────────────────────────────────────────>│
       │                             │                              │
       │ 4. User authorizes          │                              │
       │                             │                              │
       │ 5. Redirect to callback with state                         │
       │  /callback?code=xyz&state=abc123                           │
       │<───────────────────────────────────────────────────────────│
       │                             │                              │
       │ 6. Retrieve session state   │                              │
       │<────────────────────────────│ sessionState = "abc123"      │
       │                             │                              │
       │ 7. Verify state === sessionState                           │
       │    "abc123" === "abc123" ✓  │                              │
       │                             │                              │
       │ 8. Exchange code for token  │                              │
       │───────────────────────────────────────────────────────────>│
       │                             │                              │
```

## Common Mistakes

### 1. Not Verifying State

```javascript
// ❌ WRONG: Accepting any state
app.get('/callback', async (req, res) => {
  const { code } = req.query;
  // No state verification!
  await exchangeCodeForToken(code);
});
```

```javascript
// ✅ CORRECT: Verifying state
app.get('/callback', async (req, res) => {
  const { code, state } = req.query;
  
  if (state !== req.session.oauthState) {
    return res.status(403).send('CSRF detected');
  }
  
  await exchangeCodeForToken(code);
});
```

### 2. Using Predictable State

```javascript
// ❌ WRONG: Predictable state
const state = Date.now().toString(); // Attacker can predict!
```

```javascript
// ✅ CORRECT: Cryptographically random state
const state = crypto.randomBytes(16).toString('hex');
```

### 3. Reusing State

```javascript
// ❌ WRONG: Not deleting state after use
if (state === req.session.oauthState) {
  // State remains in session - can be reused!
}
```

```javascript
// ✅ CORRECT: Delete state after verification
if (state === req.session.oauthState) {
  delete req.session.oauthState; // One-time use
}
```

## State + PKCE Together

For maximum security, use both:

```javascript
app.get('/auth', (req, res) => {
  // Generate state (CSRF protection)
  const state = crypto.randomBytes(16).toString('hex');
  req.session.oauthState = state;
  
  // Generate PKCE (authorization code interception protection)
  const { code_verifier, code_challenge } = generatePKCE();
  req.session.pkceVerifier = code_verifier;
  
  const authURL = new URL('https://zoom.us/oauth/authorize');
  authURL.searchParams.set('response_type', 'code');
  authURL.searchParams.set('client_id', CLIENT_ID);
  authURL.searchParams.set('redirect_uri', REDIRECT_URI);
  authURL.searchParams.set('state', state); // CSRF protection
  authURL.searchParams.set('code_challenge', code_challenge); // PKCE
  authURL.searchParams.set('code_challenge_method', 'S256');
  
  res.redirect(authURL.toString());
});

app.get('/callback', async (req, res) => {
  const { code, state } = req.query;
  
  // Verify state (CSRF)
  if (state !== req.session.oauthState) {
    return res.status(403).send('CSRF detected');
  }
  
  // Exchange with code_verifier (PKCE)
  const code_verifier = req.session.pkceVerifier;
  const tokens = await exchangeCode(code, code_verifier);
  
  // Clean up
  delete req.session.oauthState;
  delete req.session.pkceVerifier;
});
```

## Mobile Apps

For mobile apps without server-side sessions:

```javascript
// Store state in secure storage
const state = generateRandomString();
await SecureStore.setItemAsync('oauth_state', state);

// Verify in callback
const storedState = await SecureStore.getItemAsync('oauth_state');
if (receivedState !== storedState) {
  throw new Error('CSRF detected');
}

// Clean up
await SecureStore.deleteItemAsync('oauth_state');
```

## Best Practices

1. **Always use state** for User OAuth and Device Flow
2. **Generate cryptographically random state** (not timestamps, sequential IDs)
3. **Store state server-side** in session (not client-side cookies)
4. **Delete state after verification** (one-time use)
5. **Combine with PKCE** for mobile/SPA apps

## Next Steps

- **Implement state + PKCE** → [../examples/pkce-implementation.md](../examples/pkce-implementation.md)
- **Understand PKCE** → [pkce.md](pkce.md)
- **Fix OAuth errors** → [../troubleshooting/common-errors.md](../troubleshooting/common-errors.md)
````

</details>
