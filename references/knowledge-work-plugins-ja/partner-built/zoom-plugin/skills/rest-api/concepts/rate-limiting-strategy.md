# 戦略の制限率

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/concepts/rate-limiting-strategy.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/concepts/rate-limiting-strategy.md`

# 戦略の制限率

プラン、カテゴリ、および生産における処理のための戦略によって API レート制限をZoomします。

## 口座プランによる料金制限

レート制限はあります **per-account** (アカウントのすべてのユーザーとすべてのアプリで共有):

### REST API のメイン

| 分類 | 無料で無料 | プロフィール | 営業・事業 |
|----------|------|-----|-----------|
| **照明** | 4/sec, 6,000/日 | 30/sec | 80/sec |
| **メディス** | 2/sec, 2,000/日 | 20/sec | 60/sec |
| **ヘビーデューティー** | 1/sec, 1,000/日 | 10/sec* | 40/sec* |
| **リソース集中** | 10/分、30,000/日 | 10/min* | 20/min* |

**\* 日割り制限:**
- **プロフィール** : 30,000/日(Heavy + Resource-Intensive shared)
- **営業・事業** : 60,000/日(重力+資源集中共有)

**営業・事業** 業務、教育、企業、パートナー

### Zoom電話API

| 分類 | プロフィール | 営業・事業 |
|----------|-----|-----------|
| **照明** | 20/sec | 40/sec |
| **メディス** | 10/sec | 20/sec |
| **ヘビーデューティー** | 5/sec, 15,000/日* | 10/sec, 30,000/日* |
| **リソース集中** | 5/分 15,000/日* | 10/分、30,000/日* |

**\* 日割りの共有** 重力と資源集中力の間で。

### ZoomコンタクトセンターAPI

| 分類 | プロフィール | 営業・事業 |
|----------|-----|-----------|
| **照明** | 20/sec | 40/sec |
| **メディス** | 10/sec | 20/sec |
| **ヘビーデューティー** | 5/sec, 15,000/日* | 10/sec, 30,000/日* |

**\* リソース集中 API で共有される毎日の制限**。

### ビデオSDKアカウントのレート制限

| プラン | 制限の使用 |
|------|-------------|
| お支払いは、お客様ご自身が行くように(事前通知) | プロフィール |
| 年払いの月間使用 | プロフィール |
| その他のプラン | 営業・事業 |

## エンドポイントカテゴリ例

| 照明 | メディス | ヘビーデューティー |
|-------|--------|-------|
| 会議をゲット | 会議の作成 | 毎日の利用状況レポートを入手 |
| ミーティング録画を取得する | レコードの記録をすべてリストする | リストデバイス |
| 会議登録者を追加 | 過去のミーティング参加者をゲット | — |
| 会議の更新 | リストミーティング | — |

## ユーザーの毎日の制限

これらは、アカウントレベルのレート制限とは別です。

| 運営会社 | 制限なし | リセット |
|-----------|-------|-------|
| 会議/ウェビナー 作成/更新 | **1 ユーザにつき 100/day** | 00:00 UTCの |
| 参加登録者登録 | **定休日:無休** | 00:00 UTCの |
| 定款更新 | **定休日:無休** | 00:00 UTCの |

**100/日制限** 特定のユーザーによってホストされているすべてのミーティング/ウェビナー ID に適用されます。会議を一括作成するには、複数のホストユーザー間で配布します。

## 同時リクエスト制限(ロックキー)

Zoom は特定のリソース操作で単一通貨を強制します。

| シナリオ | ビーキャビター |
|----------|----------|
| 同じ userId で複数の DELETE | 同時同時1回のみの同時通訳が認められます。 |
| ポストする `/v2/users` | ブロック GET/PATCH/PUT/DELETE 完了まで |

**エラー:**
``````text
{
  "code": 429,
  "message": "Too many concurrent requests. A request to disassociate this user has already been made."
}
``````

## 応答ヘッダー

あらゆる API レスポンスには、レート制限情報が含まれます。

| ヘッダー | 説明 |
|--------|-------------|
| `X-RateLimit-Category` | `Light` , `Medium` , `Heavy` , または `Resource-intensive` |
| `X-RateLimit-Type` | `QPS`(毎秒)または `Daily-limit` |
| `X-RateLimit-Limit` | 現在のウィンドウで最大リクエスト |
| `X-RateLimit-Remaining` | 残りリクエスト |
| `X-RateLimit-Reset` | 秒単位の限界の調整がリセットされるときUnixのタイムスタンプ |
| `Retry-After` | 日割りリセット時のISO 8601の日付時刻 |

### 通常の応答例

``````text
X-RateLimit-Category: 媒体
X-RateLimitタイプ:QPS
X-RateLimit-Limit:60 の
X-RateLimit-Remaining: 55 の
``````

### 事例 — パー・セコンド・レート・リミテッド

``````text
HTTP/1.1 429 多すぎるリクエスト
X-RateLimit-Category:ライト
X-RateLimitタイプ:QPS
X-RateLimit-Limit:80 の
X-RateLimit-Remaining: 0 の
X-RateLimit-Reset:1705312800(税抜き)
``````

### 例 — 日伊率限定

``````text
HTTP/1.1 429 多すぎるリクエスト
X-RateLimit-Category: ヘビー
X-RateLimit-Type: 日単位制限
X-RateLimit-Limit: 60000 の
X-RateLimit-Remaining: 0 の
再試行後:2025-01-20T00:00:00Z
``````

## 戦略1:ジッタによる指数関数的バックオフ

429 応答を処理する最も簡単な再試行戦略:

``````text
async function callZoomAPI(url, options, maxRetries = 5) {
  for (let attempt = 0; attempt < maxRetries; attempt++) {
    const response = await fetch(url, options);

    if (response.status === 429) {
      // 毎日の制限をチェック(Retry-Afterヘッダー)
      const retryAfter = response.headers.get('Retry-After');
      if (retryAfter) {
        const waitMs = new Date(retryAfter) - Date.now();
        console.warn(`Daily limit hit. Retry after: ${retryAfter}`);
        if (waitMs > 0 && waitMs < 86400000) {
          await sleep(waitMs);
          continue;
        }
        throw new Error(`Daily rate limit hit. Retry after ${retryAfter}`);
      }

      // 秒単位の制限 — ジッタによる指数関数的なバックオフ
      const baseDelay = Math.pow(2, attempt) * 1000;
      const jitter = baseDelay * 0.2 * Math.random();
      const delay = baseDelay + jitter;
      console.warn(`Rate limited. Retrying in ${Math.round(delay)}ms (attempt ${attempt + 1})`);
      await sleep(delay);
      continue;
    }

    return response;
  }
  throw new Error('Max retries exceeded for Zoom API');
}

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}
``````

## 戦略2:積極的なスロットリング

残りのクオータを監視し、限界を打つ前に遅くします。

``````text
async function throttledRequest(url, options) {
  const response = await fetch(url, options);

  const remaining = parseInt(response.headers.get('X-RateLimit-Remaining') || '999');
  const limit = parseInt(response.headers.get('X-RateLimit-Limit') || '999');
  const category = response.headers.get('X-RateLimit-Category');

  // 率直な回転数が10%未満の場合
  if (remaining < limit * 0.1) {
    const resetTs = response.headers.get('X-RateLimit-Reset');
    if (resetTs) {
      const waitMs = (parseInt(resetTs) * 1000) - Date.now();
      if (waitMs > 0 && waitMs < 10000) {
        console.warn(`[${category}] ${remaining}/${limit} remaining — throttling ${waitMs}ms`);
        await sleep(waitMs);
      }
    } else {
      await sleep(1000);
    }
  }

  return response;
}
``````

## 戦略3:要求キュー(高額)

同時リクエストを多く行なうアプリケーションの場合:

``````text
class ZoomRateLimitedQueue {
  constructor(requestsPerSecond = 10, minDelayMs = 100) {
    this.queue = [];
    this.running = 0;
    this.maxConcurrent = requestsPerSecond;
    this.minDelayMs = minDelayMs;
    this.processing = false;
  }

  async add(requestFn) {
    return new Promise((resolve, reject) => {
      this.queue.push({ requestFn, resolve, reject });
      this.process();
    });
  }

  async process() {
    if (this.processing) return;
    this.processing = true;

    while (this.queue.length > 0) {
      if (this.running >= this.maxConcurrent) {
        await sleep(this.minDelayMs);
        continue;
      }

      const { requestFn, resolve, reject } = this.queue.shift();
      this.running++;

      requestFn()
        .then(resolve)
        .catch(reject)
        .finally(() => {
          this.running--;
        });

      await sleep(this.minDelayMs);
    }

    this.processing = false;
  }
}

// 使用法 —プロセス10の要求/秒最高
const queue = new ZoomRateLimitedQueue(10, 100);

const userIds = ['user1', 'user2', 'user3', /* ... */];
const results = await Promise.all(
  userIds.map(id =>
    queue.add(() => zoom.request('GET', `/users/${id}`))
  )
);
``````

## 推奨事項

### 1. キャッシュGET応答

``````text
const cache = new Map();

async function cachedGet(path, ttlMs = 60000) {
  const cached = cache.get(path);
  if (cached && Date.now() - cached.time < ttlMs) {
    return cached.data;
  }
  const data = await zoom.request('GET', path);
  cache.set(path, { data, time: Date.now() });
  return data;
}
``````

### 2. ポーリングではなくWebhooksを使用する

``````text
// DON'T: 会議状況変更の投票
setInterval(async () => {
  const meetings = await zoom.request('GET', `/users/${userId}/meetings`);
}, 60000);

// DO: Webhookイベントを受け取る
app.post('/webhook', (req, res) => {
  handleEvent(req.body);
  res.status(200).send();
});
``````

> webhook の実装は [zoom-webhooks](../../webhooks/SKILL.ja.md) を参照してください。

### 3. リストエンドポイントをパジネーションで使用

``````text
// DON'T: 1 人のユーザを 1 つずつ取得 (N API 呼び出し)
for (const id of userIds) {
  const user = await zoom.request('GET', `/users/${id}`);
}

// DO: 一括でフェッチ (1ページあたりAPI呼び出し)
const allUsers = await zoom.request('GET', '/users?page_size=300');
``````

### 4. 利用者間で一括作成を配布

``````text
// ユーザーの上限1日当たり100回/日を打つことを避けて下さい
const hosts = ['host1@co.com', 'host2@co.com', 'host3@co.com'];
let hostIndex = 0;

for (const meeting of meetingsToCreate) {
  const host = hosts[hostIndex % hosts.length];
  await zoom.request('POST', `/users/${host}/meetings`, meeting);
  hostIndex++;
  await sleep(100); // 秒単位の破裂を防ぐ
}
``````

### 5. 品質データのためのQSSを使用して下さい

サービスデータのクオリティは、ポーリングレポート API ではなく QSS (push-based) を使用します。
- Webhooks/WebSocket 経由でテレメトリーをストリーミング
- データを1分4-6回押します
- API 呼び出し量を大幅に削減

## 普通のゴッチャ

| 問題 | 解決方法 |
|-------|----------|
| 429 当日の初リクエスト | アカウントで別のアプリは、クォータを使用しました |
| 文書化よりも異なる制限 | 口座タイプをチェックする( Free/Pro/Business +) |
| 100/日で会議が失敗する | ユーザの制限 — ホスト間で配布 |
| 同時 DELETE エラー | 同じユーザでDELETE操作をシリアライズ |
| 日割りが予想外に当たる | 重力+資源集中シェアクォータ |

## 参考資料

- **レート制限文書**: https://developers.zoom.us/docs/api/rest/rate-limits/
- **詳細な参照**: [references/rate-limits.md](../references/rate-limits.md)

---

<details>
<summary>原文を開く</summary>

````text
# Rate Limiting Strategy

Zoom API rate limits by plan, category, and strategies for handling them in production.

## Rate Limits by Account Plan

Rate limits are **per-account** (shared by all users and all apps on the account):

### Main REST API

| Category | Free | Pro | Business+ |
|----------|------|-----|-----------|
| **Light** | 4/sec, 6,000/day | 30/sec | 80/sec |
| **Medium** | 2/sec, 2,000/day | 20/sec | 60/sec |
| **Heavy** | 1/sec, 1,000/day | 10/sec* | 40/sec* |
| **Resource-Intensive** | 10/min, 30,000/day | 10/min* | 20/min* |

**\* Combined daily limits:**
- **Pro**: 30,000/day (Heavy + Resource-Intensive shared)
- **Business+**: 60,000/day (Heavy + Resource-Intensive shared)

**Business+** includes: Business, Education, Enterprise, and Partners.

### Zoom Phone API

| Category | Pro | Business+ |
|----------|-----|-----------|
| **Light** | 20/sec | 40/sec |
| **Medium** | 10/sec | 20/sec |
| **Heavy** | 5/sec, 15,000/day* | 10/sec, 30,000/day* |
| **Resource-Intensive** | 5/min, 15,000/day* | 10/min, 30,000/day* |

**\* Daily limit shared** between Heavy and Resource-Intensive.

### Zoom Contact Center API

| Category | Pro | Business+ |
|----------|-----|-----------|
| **Light** | 20/sec | 40/sec |
| **Medium** | 10/sec | 20/sec |
| **Heavy** | 5/sec, 15,000/day* | 10/sec, 30,000/day* |

**\* Daily limit shared** with Resource-Intensive APIs.

### Video SDK Account Rate Limits

| Plan | Uses Limits |
|------|-------------|
| Pay As You Go (Deprecated) | Pro |
| Annual Prepay Monthly Usage | Pro |
| All other plans | Business+ |

## Endpoint Category Examples

| Light | Medium | Heavy |
|-------|--------|-------|
| Get A Meeting | Create Meeting | Get Daily Usage Report |
| Get Meeting Recordings | List All Recordings | List Devices |
| Add Meeting Registrant | Get Past Meeting Participants | — |
| Update A Meeting | List Meetings | — |

## Per-User Daily Limits

These are separate from account-level rate limits:

| Operation | Limit | Reset |
|-----------|-------|-------|
| Meeting/Webinar Create/Update | **100/day per user** | 00:00 UTC |
| Registrant Addition | **3/day per registrant** | 00:00 UTC |
| Registrant Status Updates | **10/day per registrant** | 00:00 UTC |

**The 100/day limit** applies to all Meeting/Webinar IDs hosted by a specific user. To bulk-create meetings, distribute across multiple host users.

## Concurrent Request Limits (Lock-Key)

Zoom enforces single-concurrency on certain resource operations:

| Scenario | Behavior |
|----------|----------|
| Multiple DELETE on same userId | Only 1 concurrent DELETE allowed |
| POST to `/v2/users` | Blocks GET/PATCH/PUT/DELETE until complete |

**Error:**
```json
{
  "code": 429,
  "message": "Too many concurrent requests. A request to disassociate this user has already been made."
}
```

## Response Headers

Every API response includes rate limit information:

| Header | Description |
|--------|-------------|
| `X-RateLimit-Category` | `Light`, `Medium`, `Heavy`, or `Resource-intensive` |
| `X-RateLimit-Type` | `QPS` (per-second) or `Daily-limit` |
| `X-RateLimit-Limit` | Max requests in current window |
| `X-RateLimit-Remaining` | Requests remaining |
| `X-RateLimit-Reset` | Unix timestamp when per-second limit resets |
| `Retry-After` | ISO 8601 datetime when daily limit resets |

### Example — Normal Response

```
X-RateLimit-Category: Medium
X-RateLimit-Type: QPS
X-RateLimit-Limit: 60
X-RateLimit-Remaining: 55
```

### Example — Per-Second Rate Limited

```
HTTP/1.1 429 Too Many Requests
X-RateLimit-Category: Light
X-RateLimit-Type: QPS
X-RateLimit-Limit: 80
X-RateLimit-Remaining: 0
X-RateLimit-Reset: 1705312800
```

### Example — Daily Rate Limited

```
HTTP/1.1 429 Too Many Requests
X-RateLimit-Category: Heavy
X-RateLimit-Type: Daily-limit
X-RateLimit-Limit: 60000
X-RateLimit-Remaining: 0
Retry-After: 2025-01-20T00:00:00Z
```

## Strategy 1: Exponential Backoff with Jitter

The simplest retry strategy for handling 429 responses:

```javascript
async function callZoomAPI(url, options, maxRetries = 5) {
  for (let attempt = 0; attempt < maxRetries; attempt++) {
    const response = await fetch(url, options);

    if (response.status === 429) {
      // Check for daily limit (Retry-After header)
      const retryAfter = response.headers.get('Retry-After');
      if (retryAfter) {
        const waitMs = new Date(retryAfter) - Date.now();
        console.warn(`Daily limit hit. Retry after: ${retryAfter}`);
        if (waitMs > 0 && waitMs < 86400000) {
          await sleep(waitMs);
          continue;
        }
        throw new Error(`Daily rate limit hit. Retry after ${retryAfter}`);
      }

      // Per-second limit — exponential backoff with jitter
      const baseDelay = Math.pow(2, attempt) * 1000;
      const jitter = baseDelay * 0.2 * Math.random();
      const delay = baseDelay + jitter;
      console.warn(`Rate limited. Retrying in ${Math.round(delay)}ms (attempt ${attempt + 1})`);
      await sleep(delay);
      continue;
    }

    return response;
  }
  throw new Error('Max retries exceeded for Zoom API');
}

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}
```

## Strategy 2: Proactive Throttling

Monitor remaining quota and slow down before hitting limits:

```javascript
async function throttledRequest(url, options) {
  const response = await fetch(url, options);

  const remaining = parseInt(response.headers.get('X-RateLimit-Remaining') || '999');
  const limit = parseInt(response.headers.get('X-RateLimit-Limit') || '999');
  const category = response.headers.get('X-RateLimit-Category');

  // Proactive throttling when under 10% quota
  if (remaining < limit * 0.1) {
    const resetTs = response.headers.get('X-RateLimit-Reset');
    if (resetTs) {
      const waitMs = (parseInt(resetTs) * 1000) - Date.now();
      if (waitMs > 0 && waitMs < 10000) {
        console.warn(`[${category}] ${remaining}/${limit} remaining — throttling ${waitMs}ms`);
        await sleep(waitMs);
      }
    } else {
      await sleep(1000);
    }
  }

  return response;
}
```

## Strategy 3: Request Queue (High-Volume)

For applications making many concurrent requests:

```javascript
class ZoomRateLimitedQueue {
  constructor(requestsPerSecond = 10, minDelayMs = 100) {
    this.queue = [];
    this.running = 0;
    this.maxConcurrent = requestsPerSecond;
    this.minDelayMs = minDelayMs;
    this.processing = false;
  }

  async add(requestFn) {
    return new Promise((resolve, reject) => {
      this.queue.push({ requestFn, resolve, reject });
      this.process();
    });
  }

  async process() {
    if (this.processing) return;
    this.processing = true;

    while (this.queue.length > 0) {
      if (this.running >= this.maxConcurrent) {
        await sleep(this.minDelayMs);
        continue;
      }

      const { requestFn, resolve, reject } = this.queue.shift();
      this.running++;

      requestFn()
        .then(resolve)
        .catch(reject)
        .finally(() => {
          this.running--;
        });

      await sleep(this.minDelayMs);
    }

    this.processing = false;
  }
}

// Usage — process 10 requests/sec max
const queue = new ZoomRateLimitedQueue(10, 100);

const userIds = ['user1', 'user2', 'user3', /* ... */];
const results = await Promise.all(
  userIds.map(id =>
    queue.add(() => zoom.request('GET', `/users/${id}`))
  )
);
```

## Best Practices

### 1. Cache GET Responses

```javascript
const cache = new Map();

async function cachedGet(path, ttlMs = 60000) {
  const cached = cache.get(path);
  if (cached && Date.now() - cached.time < ttlMs) {
    return cached.data;
  }
  const data = await zoom.request('GET', path);
  cache.set(path, { data, time: Date.now() });
  return data;
}
```

### 2. Use Webhooks Instead of Polling

```javascript
// DON'T: Poll for meeting status changes
setInterval(async () => {
  const meetings = await zoom.request('GET', `/users/${userId}/meetings`);
}, 60000);

// DO: Receive webhook events
app.post('/webhook', (req, res) => {
  handleEvent(req.body);
  res.status(200).send();
});
```

> See **[zoom-webhooks](../../webhooks/SKILL.md)** for webhook implementation.

### 3. Use List Endpoints with Pagination

```javascript
// DON'T: Fetch users one by one (N API calls)
for (const id of userIds) {
  const user = await zoom.request('GET', `/users/${id}`);
}

// DO: Fetch in bulk (1 API call per page)
const allUsers = await zoom.request('GET', '/users?page_size=300');
```

### 4. Distribute Bulk Creates Across Users

```javascript
// Avoid hitting the 100/day per-user limit
const hosts = ['host1@co.com', 'host2@co.com', 'host3@co.com'];
let hostIndex = 0;

for (const meeting of meetingsToCreate) {
  const host = hosts[hostIndex % hosts.length];
  await zoom.request('POST', `/users/${host}/meetings`, meeting);
  hostIndex++;
  await sleep(100); // Prevent per-second burst
}
```

### 5. Use QSS for Quality Data

For Quality of Service data, use QSS (push-based) instead of polling Reports API:
- Streams telemetry via webhooks/WebSocket
- Pushes data 4-6 times per minute
- Drastically reduces API call volume

## Common Gotchas

| Issue | Solution |
|-------|----------|
| 429 on first request of the day | Another app on account used quota |
| Different limits than documented | Check account type (Free/Pro/Business+) |
| Meeting create fails at 100/day | Per-user limit — distribute across hosts |
| Concurrent DELETE errors | Serialize DELETE operations on same user |
| Daily limit hit unexpectedly | Heavy + Resource-Intensive share quota |

## Resources

- **Rate Limits Documentation**: https://developers.zoom.us/docs/api/rest/rate-limits/
- **Detailed Reference**: [references/rate-limits.md](../references/rate-limits.md)
````

</details>
