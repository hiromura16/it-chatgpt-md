# 一般的なエラー - HTTPステータスコードとZoomエラーコード

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/troubleshooting/common-errors.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/troubleshooting/common-errors.md`

# 一般的なエラー - HTTPステータスコードとZoomエラーコード

ZoomREST API エラーコード、HTTP ステータスコード、およびソリューションの完全リファレンス

## HTTP ステータス コード

### 2XXX - 成功

| 状態 | 説明 | 対応 |
|--------|-------------|--------|
| `200 OK` | リクエストの成功 | パース応答体 |
| `201 Created` | リソース作成 | 新規リソース URL の `Location` ヘッダをチェックする |
| `204 No Content` | リクエストは成功し、体を傷つけません | UPDATE/DELETE 操作の共通 |

### 4XX - クライアントエラー

| 状態 | 説明 | 一般的な原因 | 解決方法 |
|--------|-------------|---------------|----------|
| `400 Bad Request` | 無効な要求 | 必須フィールド、無効なJSON、検証エラーの欠如 | ボディのフォーマットおよび必須分野を点検して下さい |
| `401 Unauthorized` | 認証失敗 | 無効/有効期限切れのトークン、欠落 `Authorization`ヘッダー | アクセストークンをリフレッシュし、トークンフォーマットをチェック |
| `403 Forbidden` | 許可拒否 | スコープを欠くと、ユーザは権限を欠い、共有アクセスが付与されていない | 必要なスコープを追加し、ユーザーロールを確認します |
| `404 Not Found` | リソースが存在しません | Invalid userId/meetingId の間違った `me` キーワードの使用 | リソース ID の確認、チェック `me` キーワードルール |
| `409 Conflict` | リソースの競合 | 既に存在するメール、重複操作 | 独自の識別子を使用する |
| `429 Too Many Requests` | 超過料金の上限 | 毎秒/日あたりのリクエスト数が多い | 指数関数的なバックオフ、スロットルリクエストを実行 |

### 5XX - サーバーエラー

| 状態 | 説明 | 対応 |
|--------|-------------|--------|
| `500 Internal Server Error` | Zoomサーバエラー | 指数関数的なバックオフでリトライ |
| `502 Bad Gateway` | ゲートウェイエラー | 遅延後の再試行 |
| `503 Service Unavailable` | Zoomサービスダウン | チェック [ステータス.zoom.us](https://status.zoom.us) , 後で再試行 |

## Zoomエラーコード

API 呼び出しが失敗すると、Zoom はエラー応答を返します。

``````text
{
  "code": 300,
  "message": "Request Body should be a valid JSON object."
}
``````

### 一般的なZoomエラーコード

| コード | HTTP | 新着情報 | 原因 | 解決方法 |
|------|------|---------|-------|----------|
| `300` | 400 | 無効な要求 | 悪い JSON、検証エラー | ボディ構造の要求を点検して下さい |
| `124` | 400 | Invalid パラメータ | 間違った変数 タイプ/値 | API ドキュメントに対するパラメータの検証 |
| `200` | 401 | 無効な資格情報 | OAuthトークンが間違っている | アクセストークンをリフレッシュ |
| `201` | 401 | アクセストークンが期限切れ | トークンが期限切れ | 新規トークンをリクエストする |
| `1001` | 404 | ユーザは存在しません | 無効な userId か間違った `me` 使用法 | userId をチェックする、レビュー `me` キーワードルール |
| `300` | 404 | 見つかりませんでした会議 | 無効な会議Id | 会議の検証 |
| `3000` | 404 | Webinar情報にアクセスできません | Webinar が存在しない、アクセスがない | webinarId とスコープをチェックする |
| `200` | 429 | 超過料金の上限 | リクエスト数が多い | 率の制限を実装する |
| `4700` | 401 | 無効なアクセストークン | トークン欠落したスコープ | アプリ設定で必要なスコープを追加します。 |
| `3001` | 403 | ご利用いただけません | 許可を欠く | ユーザー ロールをアップグレードするか、スコープを追加 |

## 詳細なエラーシナリオ

### 401 不正承認

#### シナリオ1:トークン有効期限

``````text
{
  "code": 201,
  "message": "Access token is expired."
}
``````

**ソリューション:**
``````text
async function apiCallWithRetry(url, options) {
  try {
    const response = await fetch(url, options);
    
    if (response.status === 401) {
      const error = await response.json();
      
      if (error.code === 201) {
        // トークンが期限切れ - リフレッシュと再試行
        const newToken = await refreshAccessToken();
        options.headers['Authorization'] = `Bearer ${newToken}`;
        return await fetch(url, options);
      }
    }
    
    return response;
  } catch (error) {
    console.error('API call failed:', error);
    throw error;
  }
}
``````

#### シナリオ2: ミス/無効なトークン

``````text
{
  "code": 200,
  "message": "Invalid credentials."
}
``````

**ソリューション:**
- `Authorization` ヘッダーが現在あることを確認します。`Authorization: Bearer ACCESS_TOKEN`
- トークンフォーマットを検証(JWT が必要)
- トークンが正しいアカウントにあることを確認します

#### シナリオ3: スコープを欠く

``````text
{
  "code": 4700,
  "message": "Invalid access token, does not contain scopes."
}
``````

**ソリューション:**
1. Zoomマーケットプレイスでアプリに行く
2. 必要なスコープを追加(例: `meeting:write:admin` )
3. 更新されたスコープで新しいアクセストークンをリクエストする

### 403 禁じられた

#### シナリオ1: 欠損

``````text
{
  "code": 3001,
  "message": "This user is not allowed to access this resource."
}
``````

**ソリューション:**
- ユーザが適切な役割を担っていることを確認します(管理者、所有者)
- エンドポイントが管理者レベルのスコープを必要とするかどうかをチェック
- 口座レベルのスコープ(例: `meeting:write:admin` ではなく `meeting:write` ) を使用する

#### シナリオ2:アクセス許可の共有

``````text
{
  "code": 3001,
  "message": "Authenticated user has not permitted access to the targeted resource."
}
``````

**原因:** 利用者は、アプリの共有アクセス権限を付与していない。

**ソリューション:** ダイレクトユーザー: [共有アクセス許可のアプリへのアクセスを許可する](https://support.zoom.us/hc/en-us/articles/4413265586189)

### 404が見つかりませんでした

#### シナリオ1: ユーザが見つかりません([`me`間違った)

``````text
{
  "code": 1001,
  "message": "User does not exist: user@example.com"
}
``````

**原因:** 利用する `userId` ユーザー OAuth アプリ (利用方法 `me` ) を使って.

**ソリューション:**
``````text
// WRONG(ユーザー OAuth アプリ)
fetch('https://api.zoom.us/v2/users/user@example.com', {
  headers: { 'Authorization': `Bearer ${userToken}` }
});

// CORRECT(ユーザーOAuthアプリ)
fetch('https://api.zoom.us/v2/users/me', {
  headers: { 'Authorization': `Bearer ${userToken}` }
});
``````

#### シナリオ2:会議/リソースが見つかりません

``````text
{
  "code": 300,
  "message": "Meeting not found."
}
``````

**原因:**
- 会議削除
- 会期中(最終利用後30日)
- 無効な会議Id
- UUIDエンコーディングが間違っている

**UUID の解決:**
``````text
// UUID は / または // → のダブルエンコードで起動します。
const uuid = '/xyzAbC123==';
const encoded = encodeURIComponent(encodeURIComponent(uuid));
fetch(`https://api.zoom.us/v2/meetings/${encoded}`, { headers });
``````

### 429 あまりにも多くのリクエスト

``````text
{
  "code": 200,
  "message": "You have reached the maximum per-second rate limit for this API."
}
``````

**ソリューション:** 指数関数的なバックオフの実装

``````text
async function apiCallWithBackoff(url, options, maxRetries = 3) {
  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    const response = await fetch(url, options);

    if (response.status === 429) {
      const retryAfter = response.headers.get('Retry-After') || Math.pow(2, attempt);
      console.log(`Rate limited. Retrying after ${retryAfter}s`);
      await sleep(retryAfter * 1000);
      continue;
    }

    return response;
  }

  throw new Error('Max retries exceeded');
}

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}
``````

**レート制限ヘッダーをチェック:**
``````text
const remaining = response.headers.get('X-RateLimit-Remaining');
const type = response.headers.get('X-RateLimit-Type');

console.log(`Rate limit remaining: ${remaining} (${type})`);
``````

## 検証エラー応答

### フィールド検証エラー

``````text
{
  "code": 300,
  "message": "Validation Failed.",
  "errors": [
    {
      "field": "start_time",
      "message": "Invalid field."
    },
    {
      "field": "type",
      "message": "Invalid field."
    }
  ]
}
``````

**ソリューション:**
- フィールドのフォーマットを API ドキュメントでチェック
- 必須項目を提示する
- データ型マッチ(数値対文字列)

### 一般的なフィールドエラー

| 項目 | エラー | 原因 | 修正方法 |
|-------|-------|-------|-----|
| `start_time` | 無効なフィールド | 間違ったフォーマット | 利用条件 `yyyy-MM-ddTHH:mm:ssZ` |
| `type` | 無効なフィールド | 無効な会議タイプ | 利用時間:1,2,3,8 |
| `email` | 無効なフィールド | 無効なメール形式 | 電子メールの形式をチェックする |
| `duration` | 無効なフィールド | 所要時間 長すぎ | プランにより最大期間が異なります |

## エラー応答構造

### 標準的な間違い

``````text
{
  "code": 300,
  "message": "Descriptive error message"
}
``````

### 検証エラー

``````text
{
  "code": 300,
  "message": "Validation Failed.",
  "errors": [
    {
      "field": "field_name",
      "message": "Error description"
    }
  ]
}
``````

## エラー処理ベストプラクティス

### 1. エラー応答を解析

``````text
async function handleApiResponse(response) {
  if (!response.ok) {
    const error = await response.json();
    
    console.error(`API Error ${response.status}:`, error);
    
    // 検証エラーをチェック
    if (error.errors && Array.isArray(error.errors)) {
      error.errors.forEach(err => {
        console.error(`- Field "${err.field}": ${err.message}`);
      });
    }
    
    throw new Error(`${error.code}: ${error.message}`);
  }
  
  return await response.json();
}
``````

### 2. 指数関数のバックオフへの再試行

``````text
async function retryWithBackoff(fn, maxRetries = 3, baseDelay = 1000) {
  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    try {
      return await fn();
    } catch (error) {
      const isRetryable = error.status >= 500 || error.status === 429;
      
      if (!isRetryable || attempt === maxRetries) {
        throw error;
      }
      
      const delay = baseDelay * Math.pow(2, attempt - 1);
      const jitter = Math.random() * 1000;  // ランダムネスを追加
      
      console.log(`Retry attempt ${attempt} after ${delay + jitter}ms`);
      await sleep(delay + jitter);
    }
  }
}
``````

### 3. コンテキストでエラーをログに

``````text
function logApiError(error, context) {
  const logEntry = {
    timestamp: new Date().toISOString(),
    status: error.status,
    code: error.code,
    message: error.message,
    context: {
      endpoint: context.endpoint,
      method: context.method,
      userId: context.userId
    }
  };
  
  console.error('API Error:', JSON.stringify(logEntry, null, 2));
  
  // 監視サービスへの送信
  // 監視。トラック(logEntry)。
}
``````

### 4. ユーザーフレンドリーエラーメッセージ

``````text
function getUserFriendlyError(error) {
  const errorMap = {
    1001: 'User not found. Please check the email address.',
    300: 'Invalid request. Please check your input.',
    201: 'Your session has expired. Please sign in again.',
    4700: 'Permission denied. Please contact your administrator.',
    200: 'Too many requests. Please try again in a few moments.'
  };
  
  return errorMap[error.code] || 'An unexpected error occurred. Please try again.';
}
``````

## チェックリストのトラブルシューティング

### 速い診断ステップ

1. **HTTP ステータスコードを確認する** - エラーカテゴリ(認証、サーバー)を指示します
2. **エラーメッセージを読む** - 特定の詳細を提供
3. **Zoomエラーコードをチェック** - 特定の問題へのマップ
4. **認証の確認** - 有効なトークン、スコープ
5. **レート制限をチェック** - モニター `X-RateLimit-Remaining`ヘッダー
6. **郵便利用者によるテスト** - 分離コードとAPIの問題
7. **Zoom状態をチェック** - 訪問 [ステータス.zoom.us](https://status.zoom.us)

### 一般的な修正

| シンプトム | チェック | 修正方法 |
|---------|-------|-----|
| 401 不正承認 | トークン有効期限 | アクセストークンをリフレッシュ |
| 404 ユーザーが見つかりませんでした | `me` キーワード利用 | ユーザ OAuth で利用する `me` |
| 404 会議が見つからない場合 | UUIDエンコーディング | 二重エンコード UUID が始まる `/` |
| 403 禁じられた | スコープ | アプリ設定で必要なスコープを追加します。 |
| 429 レート制限 | リクエスト率 | スロットリングを実装 |
| 400 検証エラー | リクエストボディ | ドキュメントのフィールド形式をチェックする |

## 関連文書

- [APIアーキテクチャ](../concepts/api-architecture.md) - `me` キーワード、UIDエンコーディング、時間フォーマット
- [戦略の制限率](../concepts/rate-limiting-strategy.md) - ハンドル 429 エラー
- [認証フロー](../concepts/authentication-flows.md) - トークンのリフレッシュパターン
- [よくある問題](common-issues.md) - 実用的なトラブルシューティング

## 参考資料

- [エラーコードのドキュメント](https://developers.zoom.us/docs/api/errors/)
- [Zoomステータスページ](https://status.zoom.us/)
- [開発者フォーラム](https://devforum.zoom.us/)

---

<details>
<summary>原文を開く</summary>

````text
# Common Errors - HTTP Status Codes and Zoom Error Codes

Complete reference for Zoom REST API error codes, HTTP status codes, and solutions.

## HTTP Status Codes

### 2XX - Success

| Status | Description | Action |
|--------|-------------|--------|
| `200 OK` | Request succeeded | Parse response body |
| `201 Created` | Resource created | Check `Location` header for new resource URL |
| `204 No Content` | Request succeeded, no body | Common for UPDATE/DELETE operations |

### 4XX - Client Errors

| Status | Description | Common Causes | Solution |
|--------|-------------|---------------|----------|
| `400 Bad Request` | Invalid request | Missing required fields, invalid JSON, validation errors | Check request body format and required fields |
| `401 Unauthorized` | Authentication failed | Invalid/expired token, missing `Authorization` header | Refresh access token, check token format |
| `403 Forbidden` | Permission denied | Missing scopes, user lacks permission, shared access not granted | Add required scopes, check user role |
| `404 Not Found` | Resource doesn't exist | Invalid userId/meetingId, wrong `me` keyword usage | Verify resource ID, check `me` keyword rules |
| `409 Conflict` | Resource conflict | Email already exists, duplicate operation | Use unique identifiers |
| `429 Too Many Requests` | Rate limit exceeded | Too many requests per second/day | Implement exponential backoff, throttle requests |

### 5XX - Server Errors

| Status | Description | Action |
|--------|-------------|--------|
| `500 Internal Server Error` | Zoom server error | Retry with exponential backoff |
| `502 Bad Gateway` | Gateway error | Retry after delay |
| `503 Service Unavailable` | Zoom service down | Check [status.zoom.us](https://status.zoom.us), retry later |

## Zoom Error Codes

When an API call fails, Zoom returns an error response:

```json
{
  "code": 300,
  "message": "Request Body should be a valid JSON object."
}
```

### Common Zoom Error Codes

| Code | HTTP | Message | Cause | Solution |
|------|------|---------|-------|----------|
| `300` | 400 | Invalid request | Bad JSON, validation error | Check request body structure |
| `124` | 400 | Invalid parameter | Wrong parameter type/value | Validate parameters against API docs |
| `200` | 401 | Invalid credentials | Incorrect OAuth token | Refresh access token |
| `201` | 401 | Access token expired | Token expired | Request new token |
| `1001` | 404 | User does not exist | Invalid userId or wrong `me` usage | Check userId, review `me` keyword rules |
| `300` | 404 | Meeting not found | Invalid meetingId | Verify meeting exists |
| `3000` | 404 | Cannot access webinar info | Webinar doesn't exist or no access | Check webinarId and scopes |
| `200` | 429 | Rate limit exceeded | Too many requests | Implement rate limiting |
| `4700` | 401 | Invalid access token | Token missing scopes | Add required scopes in app config |
| `3001` | 403 | Not allowed to access | Missing permission | Upgrade user role or add scope |

## Detailed Error Scenarios

### 401 Unauthorized

#### Scenario 1: Token Expired

```json
{
  "code": 201,
  "message": "Access token is expired."
}
```

**Solution:**
```javascript
async function apiCallWithRetry(url, options) {
  try {
    const response = await fetch(url, options);
    
    if (response.status === 401) {
      const error = await response.json();
      
      if (error.code === 201) {
        // Token expired - refresh and retry
        const newToken = await refreshAccessToken();
        options.headers['Authorization'] = `Bearer ${newToken}`;
        return await fetch(url, options);
      }
    }
    
    return response;
  } catch (error) {
    console.error('API call failed:', error);
    throw error;
  }
}
```

#### Scenario 2: Missing/Invalid Token

```json
{
  "code": 200,
  "message": "Invalid credentials."
}
```

**Solution:**
- Check `Authorization` header is present: `Authorization: Bearer ACCESS_TOKEN`
- Verify token format (should be JWT)
- Ensure token is for the correct account

#### Scenario 3: Missing Scopes

```json
{
  "code": 4700,
  "message": "Invalid access token, does not contain scopes."
}
```

**Solution:**
1. Go to your app on Zoom Marketplace
2. Add required scopes (e.g., `meeting:write:admin`)
3. Request new access token with updated scopes

### 403 Forbidden

#### Scenario 1: Missing Permission

```json
{
  "code": 3001,
  "message": "This user is not allowed to access this resource."
}
```

**Solution:**
- Verify user has appropriate role (Admin, Owner)
- Check if endpoint requires admin-level scopes
- Use account-level scope (e.g., `meeting:write:admin` instead of `meeting:write`)

#### Scenario 2: Shared Access Permissions

```json
{
  "code": 3001,
  "message": "Authenticated user has not permitted access to the targeted resource."
}
```

**Cause:** User hasn't authorized shared access permissions for your app.

**Solution:** Direct user to: [Allowing Apps Access to Shared Access Permissions](https://support.zoom.us/hc/en-us/articles/4413265586189)

### 404 Not Found

#### Scenario 1: User Not Found (Wrong `me` Usage)

```json
{
  "code": 1001,
  "message": "User does not exist: user@example.com"
}
```

**Cause:** Using `userId` with User OAuth app (should use `me`).

**Solution:**
```javascript
// WRONG (User OAuth app)
fetch('https://api.zoom.us/v2/users/user@example.com', {
  headers: { 'Authorization': `Bearer ${userToken}` }
});

// CORRECT (User OAuth app)
fetch('https://api.zoom.us/v2/users/me', {
  headers: { 'Authorization': `Bearer ${userToken}` }
});
```

#### Scenario 2: Meeting/Resource Not Found

```json
{
  "code": 300,
  "message": "Meeting not found."
}
```

**Causes:**
- Meeting deleted
- Meeting expired (30 days after last use)
- Invalid meetingId
- Wrong UUID encoding

**Solution for UUID:**
```javascript
// UUID starts with / or contains // → double-encode
const uuid = '/xyzAbC123==';
const encoded = encodeURIComponent(encodeURIComponent(uuid));
fetch(`https://api.zoom.us/v2/meetings/${encoded}`, { headers });
```

### 429 Too Many Requests

```json
{
  "code": 200,
  "message": "You have reached the maximum per-second rate limit for this API."
}
```

**Solution:** Implement exponential backoff

```javascript
async function apiCallWithBackoff(url, options, maxRetries = 3) {
  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    const response = await fetch(url, options);

    if (response.status === 429) {
      const retryAfter = response.headers.get('Retry-After') || Math.pow(2, attempt);
      console.log(`Rate limited. Retrying after ${retryAfter}s`);
      await sleep(retryAfter * 1000);
      continue;
    }

    return response;
  }

  throw new Error('Max retries exceeded');
}

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}
```

**Check rate limit headers:**
```javascript
const remaining = response.headers.get('X-RateLimit-Remaining');
const type = response.headers.get('X-RateLimit-Type');

console.log(`Rate limit remaining: ${remaining} (${type})`);
```

## Validation Error Responses

### Field Validation Errors

```json
{
  "code": 300,
  "message": "Validation Failed.",
  "errors": [
    {
      "field": "start_time",
      "message": "Invalid field."
    },
    {
      "field": "type",
      "message": "Invalid field."
    }
  ]
}
```

**Solution:**
- Check each field's format in API documentation
- Verify required fields are present
- Ensure data types match (number vs string)

### Common Field Errors

| Field | Error | Cause | Fix |
|-------|-------|-------|-----|
| `start_time` | Invalid field | Wrong format | Use `yyyy-MM-ddTHH:mm:ssZ` |
| `type` | Invalid field | Invalid meeting type | Use 1, 2, 3, or 8 |
| `email` | Invalid field | Invalid email format | Check email format |
| `duration` | Invalid field | Duration too long | Max duration varies by plan |

## Error Response Structure

### Standard Error

```json
{
  "code": 300,
  "message": "Descriptive error message"
}
```

### Validation Error

```json
{
  "code": 300,
  "message": "Validation Failed.",
  "errors": [
    {
      "field": "field_name",
      "message": "Error description"
    }
  ]
}
```

## Error Handling Best Practices

### 1. Parse Error Response

```javascript
async function handleApiResponse(response) {
  if (!response.ok) {
    const error = await response.json();
    
    console.error(`API Error ${response.status}:`, error);
    
    // Check for validation errors
    if (error.errors && Array.isArray(error.errors)) {
      error.errors.forEach(err => {
        console.error(`- Field "${err.field}": ${err.message}`);
      });
    }
    
    throw new Error(`${error.code}: ${error.message}`);
  }
  
  return await response.json();
}
```

### 2. Retry with Exponential Backoff

```javascript
async function retryWithBackoff(fn, maxRetries = 3, baseDelay = 1000) {
  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    try {
      return await fn();
    } catch (error) {
      const isRetryable = error.status >= 500 || error.status === 429;
      
      if (!isRetryable || attempt === maxRetries) {
        throw error;
      }
      
      const delay = baseDelay * Math.pow(2, attempt - 1);
      const jitter = Math.random() * 1000;  // Add randomness
      
      console.log(`Retry attempt ${attempt} after ${delay + jitter}ms`);
      await sleep(delay + jitter);
    }
  }
}
```

### 3. Log Errors with Context

```javascript
function logApiError(error, context) {
  const logEntry = {
    timestamp: new Date().toISOString(),
    status: error.status,
    code: error.code,
    message: error.message,
    context: {
      endpoint: context.endpoint,
      method: context.method,
      userId: context.userId
    }
  };
  
  console.error('API Error:', JSON.stringify(logEntry, null, 2));
  
  // Send to monitoring service
  // monitoring.track(logEntry);
}
```

### 4. User-Friendly Error Messages

```javascript
function getUserFriendlyError(error) {
  const errorMap = {
    1001: 'User not found. Please check the email address.',
    300: 'Invalid request. Please check your input.',
    201: 'Your session has expired. Please sign in again.',
    4700: 'Permission denied. Please contact your administrator.',
    200: 'Too many requests. Please try again in a few moments.'
  };
  
  return errorMap[error.code] || 'An unexpected error occurred. Please try again.';
}
```

## Troubleshooting Checklist

### Quick Diagnostic Steps

1. **Check HTTP status code** - Indicates error category (auth, validation, server)
2. **Read error message** - Provides specific details
3. **Check Zoom error code** - Maps to specific issue
4. **Verify authentication** - Token valid, scopes present
5. **Check rate limits** - Monitor `X-RateLimit-Remaining` header
6. **Test with Postman** - Isolate code vs API issue
7. **Check Zoom Status** - Visit [status.zoom.us](https://status.zoom.us)

### Common Fixes

| Symptom | Check | Fix |
|---------|-------|-----|
| 401 Unauthorized | Token expiry | Refresh access token |
| 404 User not found | `me` keyword usage | Use `me` for User OAuth |
| 404 Meeting not found | UUID encoding | Double-encode UUIDs starting with `/` |
| 403 Forbidden | Scopes | Add required scopes in app config |
| 429 Rate limit | Request rate | Implement throttling |
| 400 Validation error | Request body | Check field formats in docs |

## Related Documentation

- **[API Architecture](../concepts/api-architecture.md)** - `me` keyword, UUID encoding, time formats
- **[Rate Limiting Strategy](../concepts/rate-limiting-strategy.md)** - Handle 429 errors
- **[Authentication Flows](../concepts/authentication-flows.md)** - Token refresh patterns
- **[Common Issues](common-issues.md)** - Practical troubleshooting

## Resources

- [Error Codes Documentation](https://developers.zoom.us/docs/api/errors/)
- [Zoom Status Page](https://status.zoom.us/)
- [Developer Forum](https://devforum.zoom.us/)
````

</details>
