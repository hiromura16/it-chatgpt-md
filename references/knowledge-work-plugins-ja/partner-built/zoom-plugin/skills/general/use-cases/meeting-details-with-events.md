# イベントサブスクリプションとのミーティングの詳細

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/meeting-details-with-events.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/meeting-details-with-events.md`

# イベントサブスクリプションとのミーティングの詳細

ミーティングの詳細を取得し、リアルタイムミーティングイベントを購読します。

## 概要

共通統合パターン:REST API でミーティング情報を取得すると、ミーティングイベントが発生したときに webhooks 経由でリアルタイムの更新が受けられます(開始、終了、参加者の参加/リーブ)。

実装重いオーケストレーションパターン(トークンリフレッシュロック、レトリー、キューベースのWebhook処理、回路遮断器および再調整フォールバック)については、次の参照を参照してください。
- [../references/automatic-skill-chaining-rest-webhooks.md](../references/automatic-skill-chaining-rest-webhooks.md)
- [../references/meeting-webhooks-oauth-refresh-orchestration.md](../references/meeting-webhooks-oauth-refresh-orchestration.md)
- [../references/distributed-meeting-fallback-architecture.md](../references/distributed-meeting-fallback-architecture.md)

## 必要なスキル

| 注文注文 | スキル | 目的 |
|-------|-------|---------|
| 1 | **zoom-rest-api** | 会議の詳細を取得する |
| 2 | **ウェビオク** | ミーティングイベントの購読と受信 |

## スキルチェーンフロー

``````text
┌─────────────────────────────────────────────────────────────────────────┐
│ 完全統合フロー │
└─────────────────────────────────────────────────────────────────────────┘

セットアップ・パス(ワンタイム):
┌─────────────────────────────────────────────────────────────────────────┐
│ 1. イベントサブスクリプション(マーケットプレイスポータルまたはAPI)の設定 │
│ └── 購読する: meeting.started, meeting.ended, │
│        meeting.participant_joined, meeting.participant_left             │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
ランニングタイム・パス:
┌─────────────────────────────────────────────────────────────────────────┐
│ 2. GETミーティング詳細(Zoomレスト・api) │
│ └── GET /meetings/{meetingId} │
│ └── 会議情報(トピック、ホスト、設定、 join_url )を格納する │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ 3. 会議イベント(webhooks)の受け取り方 │
│ └── ミーティング・スタート → 更新状況、ユーザーへの通知 │
│ └ meeting.participant_joined → 交通アクセス │
│ └ meeting.participant_left → ログ出発時間 │
│ └── ミーティング・エンド → レコードの最終化、ポスト処理のトリガー │
└─────────────────────────────────────────────────────────────────────────┘
``````

## 前提条件

- OAuth または Server-to-Server OAuth でZoomアプリ
- スコープ: `meeting:read` (REST API の場合)
- ミーティングイベントの開催予定
- HTTPS エンドポイントで Webhooks を受信
- **[認証パターン](../references/authorization-patterns.md) を参照してください。** スコープ検証と許可チェックのため

## ステップ1:イベントサブスクリプションの設定

### オプションA:マーケットプレイスポータル(ほとんどのアプリで推奨)

1. 行き方 [マーケットプレイス.zoom.us](https://marketplace.zoom.us/) → アプリの検索
2. ナビゲート **機能** → **イベントのサブスクリプション**
3. クリック **イベントのサブスクリプションを追加**
4. 設定:
   - **サブスクリプション名** : 「ミーティングイベント」
   - **イベント通知エンドポイント URL**: `https://yourapp.com/webhooks/zoom`
5. イベントを選択:
   - ✅ `meeting.started`
   - ✅ `meeting.ended`
   - ✅ `meeting.participant_joined`
   - ✅ `meeting.participant_left`
6. 保存してアクティブに

### オプションB:プログラマティックセットアップ

マーケットプレイスポータルでアプリ作成時にイベントサブスクリプションが設定されます。ただし、API 経由でサブスクリプションステータスを確認することができます。

``````text
// アプリのWebhookサブスクリプションをリスト
const response = await fetch(
  'https://api.zoom.us/v2/webhooks',
  {
    headers: { 'Authorization': `Bearer ${accessToken}` }
  }
);

const webhooks = await response.json();
console.log('Active webhooks:', webhooks);
``````

## ステップ2:会議の詳細の取得(ZoomレストAPI)

``````text
const axios = require('axios');

/**
 * Get meeting details from Zoom REST API
 * @param {string} meetingId - The meeting ID
 * @param {string} accessToken - Valid OAuth access token
 * @returns {Promise<Object>} Meeting details
 */
async function getMeetingDetails(meetingId, accessToken) {
  try {
    const response = await axios.get(
      `https://api.zoom.us/v2/meetings/${meetingId}`,
      {
        headers: {
          'Authorization': `Bearer ${accessToken}`
        }
      }
    );
    
    const meeting = response.data;
    
    return {
      id: meeting.id,
      uuid: meeting.uuid,
      topic: meeting.topic,
      type: meeting.type,
      status: meeting.status,
      start_time: meeting.start_time,
      duration: meeting.duration,
      timezone: meeting.timezone,
      host_id: meeting.host_id,
      host_email: meeting.host_email,
      join_url: meeting.join_url,
      password: meeting.password,
      settings: meeting.settings
    };
  } catch (error) {
    if (error.response?.status === 404) {
      throw new Error(`Meeting ${meetingId} not found`);
    }
    if (error.response?.status === 401) {
      throw new Error('Invalid or expired access token');
    }
    throw error;
  }
}

// 使い方
const meeting = await getMeetingDetails('123456789', accessToken);
console.log(`Meeting: ${meeting.topic}`);
console.log(`Join URL: ${meeting.join_url}`);
console.log(`Host: ${meeting.host_email}`);
``````

## ステップ3: ハンドルミーティングイベント(webhooks)

``````text
const express = require('express');
const crypto = require('crypto');

const app = express();
app.use(express.json());

// 会議の状態を貯えて下さい(生産のデータベースを使用して下さい)
const meetingState = new Map();

/**
 * Verify Zoom webhook signature
 */
function verifyWebhookSignature(req, webhookSecret) {
  const signature = req.headers['x-zm-signature'];
  const timestamp = req.headers['x-zm-request-timestamp'];
  const payload = `v0:${timestamp}:${JSON.stringify(req.body)}`;
  
  const expectedSignature = `v0=${crypto
    .createHmac('sha256', webhookSecret)
    .update(payload)
    .digest('hex')}`;
  
  return signature === expectedSignature;
}

/**
 * Handle URL validation challenge (required for new subscriptions)
 */
function handleUrlValidation(req, res, webhookSecret) {
  const hashForValidation = crypto
    .createHmac('sha256', webhookSecret)
    .update(req.body.payload.plainToken)
    .digest('hex');
  
  return res.json({
    plainToken: req.body.payload.plainToken,
    encryptedToken: hashForValidation
  });
}

// Webhookエンドポイント
app.post('/webhooks/zoom', async (req, res) => {
  const WEBHOOK_SECRET = process.env.ZOOM_WEBHOOK_SECRET;
  
  // 1. URL 検証チャレンジの処理
  if (req.body.event === 'endpoint.url_validation') {
    return handleUrlValidation(req, res, WEBHOOK_SECRET);
  }
  
  // 2. webhook の署名を検証する
  if (!verifyWebhookSignature(req, WEBHOOK_SECRET)) {
    console.error('Invalid webhook signature');
    return res.status(401).send('Invalid signature');
  }
  
  // 3. プロセスミーティングイベント
  const { event, payload } = req.body;
  const meetingId = String(payload.object.id);
  
  console.log(`Received event: ${event} for meeting ${meetingId}`);
  
  try {
    switch (event) {
      case 'meeting.started':
        await handleMeetingStarted(meetingId, payload);
        break;
      case 'meeting.ended':
        await handleMeetingEnded(meetingId, payload);
        break;
      case 'meeting.participant_joined':
        await handleParticipantJoined(meetingId, payload);
        break;
      case 'meeting.participant_left':
        await handleParticipantLeft(meetingId, payload);
        break;
      default:
        console.log(`Unhandled event: ${event}`);
    }
    
    res.status(200).send();
  } catch (error) {
    console.error(`Error handling ${event}:`, error);
    // 再試行からZoomを防ぐ200を返す
    // 調査のためのログエラー
    res.status(200).send();
  }
});

// イベントハンドラ
async function handleMeetingStarted(meetingId, payload) {
  const { object } = payload;
  
  // 会議の状態を初期化
  meetingState.set(meetingId, {
    topic: object.topic,
    host_id: object.host_id,
    start_time: object.start_time,
    participants: [],
    status: 'in_progress'
  });
  
  console.log(`✅ Meeting started: ${object.topic} (ID: ${meetingId})`);
  
  // オプション:追加のコンテキストのためのフルミーティングの詳細をフェッチ
  // const fullDetails = getMeetingDetails(meetingId, accessToken) を待ち受ける。
}

async function handleMeetingEnded(meetingId, payload) {
  const { object } = payload;
  const state = meetingState.get(meetingId);
  
  if (state) {
    state.status = 'ended';
    state.end_time = object.end_time;
    state.duration = object.duration;
    
    console.log(`🏁 Meeting ended: ${state.topic}`);
    console.log(`   Duration: ${state.duration} minutes`);
    console.log(`   Total participants: ${state.participants.length}`);
    
    // トリガーポスト・メット加工
    await processMeetingRecords(meetingId, state);
  }
}

async function handleParticipantJoined(meetingId, payload) {
  const { object } = payload;
  const participant = object.participant;
  const state = meetingState.get(meetingId);
  
  if (state) {
    state.participants.push({
      user_id: participant.user_id,
      user_name: participant.user_name,
      email: participant.email,
      join_time: participant.join_time,
      status: 'in_meeting'
    });
    
    console.log(`👋 ${participant.user_name} joined meeting ${meetingId}`);
  }
}

async function handleParticipantLeft(meetingId, payload) {
  const { object } = payload;
  const participant = object.participant;
  const state = meetingState.get(meetingId);
  
  if (state) {
    const p = state.participants.find(p => p.user_id === participant.user_id);
    if (p) {
      p.leave_time = participant.leave_time;
      p.status = 'left';
    }
    
    console.log(`👋 ${participant.user_name} left meeting ${meetingId}`);
  }
}

async function processMeetingRecords(meetingId, state) {
  // データベースに保存、レポートの生成、利害関係者への通知など
  console.log('Processing meeting records...');
  
  // 例:出席統計を計算する
  const attendanceReport = {
    meeting_id: meetingId,
    topic: state.topic,
    duration_minutes: state.duration,
    total_participants: state.participants.length,
    participants: state.participants.map(p => ({
      name: p.user_name,
      email: p.email,
      joined: p.join_time,
      left: p.leave_time || state.end_time
    }))
  };
  
  console.log(JSON.stringify(attendanceReport, null, 2));
  
  // メモリー状態をクリーンアップ
  meetingState.delete(meetingId);
}

app.listen(3000, () => {
  console.log('Webhook server running on port 3000');
});
``````

## 完全な統合の例

``````text
/**
 * Complete example: Meeting Dashboard Integration
 * 
 * Skills used:
 * 1. zoom-rest-api - Get meeting details
 * 2. webhooks - Real-time event updates
 */

const express = require('express');
const axios = require('axios');
const crypto = require('crypto');

const app = express();
app.use(express.json());

// メモリーストア(生産中のRedis/databaseを使用)
const meetings = new Map();

// ============================================
// 空気のヘッパ
// ============================================

async function getAccessToken() {
  const credentials = Buffer.from(
    `${process.env.ZOOM_CLIENT_ID}:${process.env.ZOOM_CLIENT_SECRET}`
  ).toString('base64');
  
  const response = await axios.post(
    `https://zoom.us/oauth/token?grant_type=account_credentials&account_id=${process.env.ZOOM_ACCOUNT_ID}`,
    null,
    { headers: { 'Authorization': `Basic ${credentials}` } }
  );
  
  return response.data.access_token;
}

// ============================================
// STEP1: REST API - ミーティングの詳細を取得する
// ============================================

async function getMeetingDetails(meetingId) {
  const token = await getAccessToken();
  
  const response = await axios.get(
    `https://api.zoom.us/v2/meetings/${meetingId}`,
    { headers: { 'Authorization': `Bearer ${token}` } }
  );
  
  return response.data;
}

// APIエンドポイントでミーティングをフェッチし、追跡
app.get('/api/meetings/:meetingId', async (req, res) => {
  try {
    const { meetingId } = req.params;
    
    // Zoom API(ZoomレストAPI)のミーティングの詳細を取得する
    const details = await getMeetingDetails(meetingId);
    
    // トラッキングのためのストア(webhookイベントが更新されます)
    meetings.set(meetingId, {
      ...details,
      participants: [],
      events: [],
      tracking_status: 'active'
    });
    
    res.json({
      success: true,
      meeting: {
        id: details.id,
        topic: details.topic,
        start_time: details.start_time,
        join_url: details.join_url,
        host_email: details.host_email
      },
      message: 'Meeting tracked. Events will be received via webhook.'
    });
  } catch (error) {
    res.status(error.response?.status || 500).json({
      success: false,
      error: error.message
    });
  }
});

// ============================================
// STEP2:WEBHOOKS - 会議イベントの受け取り
// ============================================

function verifyWebhook(req) {
  const signature = req.headers['x-zm-signature'];
  const timestamp = req.headers['x-zm-request-timestamp'];
  const payload = `v0:${timestamp}:${JSON.stringify(req.body)}`;
  const expected = `v0=${crypto
    .createHmac('sha256', process.env.ZOOM_WEBHOOK_SECRET)
    .update(payload)
    .digest('hex')}`;
  
  return signature === expected;
}

app.post('/webhooks/zoom', async (req, res) => {
  // URL検証チャレンジ
  if (req.body.event === 'endpoint.url_validation') {
    const hash = crypto
      .createHmac('sha256', process.env.ZOOM_WEBHOOK_SECRET)
      .update(req.body.payload.plainToken)
      .digest('hex');
    return res.json({
      plainToken: req.body.payload.plainToken,
      encryptedToken: hash
    });
  }
  
  // 署名を検証する
  if (!verifyWebhook(req)) {
    return res.status(401).send('Invalid signature');
  }
  
  const { event, payload } = req.body;
  const meetingId = String(payload.object.id);
  
  // ミーティングレコードの取得または作成
  let meeting = meetings.get(meetingId);
  if (!meeting) {
    // 会議は、予報されなかった, 最小限のレコードを作成
    meeting = {
      id: meetingId,
      topic: payload.object.topic,
      participants: [],
      events: [],
      tracking_status: 'webhook_only'
    };
    meetings.set(meetingId, meeting);
  }
  
  // ログイベント
  meeting.events.push({
    type: event,
    timestamp: new Date().toISOString(),
    data: payload
  });
  
  // イベントに基づくミーティングの状態の更新
  switch (event) {
    case 'meeting.started':
      meeting.status = 'in_progress';
      meeting.actual_start_time = payload.object.start_time;
      console.log(`✅ Meeting started: ${meeting.topic}`);
      break;
      
    case 'meeting.ended':
      meeting.status = 'ended';
      meeting.end_time = payload.object.end_time;
      meeting.actual_duration = payload.object.duration;
      console.log(`🏁 Meeting ended: ${meeting.topic} (${meeting.actual_duration} min)`);
      break;
      
    case 'meeting.participant_joined':
      meeting.participants.push({
        ...payload.object.participant,
        status: 'in_meeting'
      });
      console.log(`👋 ${payload.object.participant.user_name} joined`);
      break;
      
    case 'meeting.participant_left':
      const p = meeting.participants.find(
        p => p.user_id === payload.object.participant.user_id
      );
      if (p) {
        p.status = 'left';
        p.leave_time = payload.object.participant.leave_time;
      }
      console.log(`👋 ${payload.object.participant.user_name} left`);
      break;
  }
  
  res.status(200).send();
});

// ============================================
// STEP3: ミーティング状況の照会
// ============================================

app.get('/api/meetings/:meetingId/status', (req, res) => {
  const meeting = meetings.get(req.params.meetingId);
  
  if (!meeting) {
    return res.status(404).json({ error: 'Meeting not tracked' });
  }
  
  res.json({
    id: meeting.id,
    topic: meeting.topic,
    status: meeting.status || 'scheduled',
    participants_in_meeting: meeting.participants.filter(p => p.status === 'in_meeting').length,
    total_participants: meeting.participants.length,
    events_count: meeting.events.length,
    last_event: meeting.events[meeting.events.length - 1]?.type
  });
});

// ============================================
// スタート・サーバー
// ============================================

app.listen(3000, () => {
  console.log('Server running on port 3000');
  console.log('');
  console.log('Endpoints:');
  console.log('  GET  /api/meetings/:id        - Fetch & track meeting (zoom-rest-api)');
  console.log('  GET  /api/meetings/:id/status - Get meeting status');
  console.log('  POST /webhooks/zoom           - Webhook receiver (webhooks)');
});
``````

## ミーティングイベントの種類 参照

| イベント情報 | トリガー | 主要なペイロード分野 |
|-------|---------|-------------------|
| `meeting.started` | ホストは会議を開始 | `id`, `topic`, `host_id`, `start_time` |
| `meeting.ended` | 会議終了 | `id`, `end_time`, `duration` |
| `meeting.participant_joined` | ユーザが参加する | `participant.user_id`, `participant.user_name`, `participant.join_time` |
| `meeting.participant_left` | ユーザの葉 | `participant.user_id`, `participant.leave_time` |
| `meeting.sharing_started` | 画面共有が始まります | `participant`, `sharing_details` |
| `meeting.sharing_ended` | スクリーンシェアエンド | `participant` |

## エラー処理

### 一般的なエラーとソリューション

| エラー | 原因 | 解決方法 |
|-------|-------|----------|
| GET /meetings の404 | 無効なミーティング ID | ミーティング ID が表示されることを確認します。 |
| API 呼び出しの 401 | 有効期限トークン | アクセストークンをリフレッシュ |
| 無効な webhook 署名 | 間違った秘密または変更されたペイロード | Verify WEBHOOK_SECRET はアプリのコンフィグにマッチします |
| ミス・イベント | サブスクリプションはアクティブではありません | マーケットプレイスでイベントのサブスクリプションをチェック |

### REST API のリトライロジック

``````text
async function getMeetingWithRetry(meetingId, maxRetries = 3) {
  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    try {
      return await getMeetingDetails(meetingId);
    } catch (error) {
      if (error.response?.status === 429) {
        // レート制限 - 待ち時間と再試行
        const retryAfter = error.response.headers['retry-after'] || 1;
        await new Promise(r => setTimeout(r, retryAfter * 1000));
        continue;
      }
      if (error.response?.status === 401 && attempt < maxRetries) {
        // トークンが期限切れ - リフレッシュと再試行
        await refreshAccessToken();
        continue;
      }
      throw error;
    }
  }
}
``````

## 推奨事項

1. **ミーティングの詳細はまず** - イベントが到着する前にコンテキストを取得
2. **ハンドルイベントが不在に処理** - Webhooks は複数回配信される
3. **UUID のトラッキング機能を使用する** - 会議のIDよりも信頼性が高い
4. **監査のためのイベントを保存** - デバッグとコンプライアンスのためのすべてのイベントをログに記録する
5. **再試行ロジックの実装** - REST API 呼び出しは、一時的な処理に失敗する可能性があります。
6. **webhooks の 200 を返す** - 処理エラーでも、レトリーを防止する

## 関連ユースケース

- [記録と転写](recording-transcription.md) - 会議終了後に録画をダウンロード
- [会議自動化](meeting-automation.md) - 会議をプログラム作成および管理
- [リアルタイムメディアストリーム](real-time-media-streams.md) - 会議中にライブオーディオ/ビデオにアクセスする

## 参考資料

- **API ミーティング**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#tag/Meetings
- **Webhookイベント**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/events/
- **イベントのサブスクリプション**: https://developers.zoom.us/docs/api/rest/webhook-reference/

---

<details>
<summary>原文を開く</summary>

````text
# Meeting Details with Event Subscription

Retrieve meeting details and subscribe to real-time meeting events.

## Overview

A common integration pattern: get meeting information via REST API, then receive real-time updates via webhooks when meeting events occur (started, ended, participants join/leave).

For implementation-heavy orchestration patterns (token refresh locks, retries, queue-based webhook handling, circuit-breaker and reconciliation fallbacks), see:
- [../references/automatic-skill-chaining-rest-webhooks.md](../references/automatic-skill-chaining-rest-webhooks.md)
- [../references/meeting-webhooks-oauth-refresh-orchestration.md](../references/meeting-webhooks-oauth-refresh-orchestration.md)
- [../references/distributed-meeting-fallback-architecture.md](../references/distributed-meeting-fallback-architecture.md)

## Skills Needed

| Order | Skill | Purpose |
|-------|-------|---------|
| 1 | **zoom-rest-api** | Retrieve meeting details |
| 2 | **webhooks** | Subscribe to and receive meeting events |

## Skill Chaining Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        COMPLETE INTEGRATION FLOW                         │
└─────────────────────────────────────────────────────────────────────────┘

SETUP PHASE (One-time):
┌─────────────────────────────────────────────────────────────────────────┐
│ 1. Configure Event Subscriptions (Marketplace Portal or API)            │
│    └── Subscribe to: meeting.started, meeting.ended,                    │
│        meeting.participant_joined, meeting.participant_left             │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
RUNTIME PHASE:
┌─────────────────────────────────────────────────────────────────────────┐
│ 2. GET Meeting Details (zoom-rest-api)                                  │
│    └── GET /meetings/{meetingId}                                        │
│    └── Store meeting info (topic, host, settings, join_url)             │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ 3. Receive Meeting Events (webhooks)                               │
│    └── meeting.started → Update status, notify users                    │
│    └── meeting.participant_joined → Track attendance                    │
│    └── meeting.participant_left → Log departure time                    │
│    └── meeting.ended → Finalize records, trigger post-processing        │
└─────────────────────────────────────────────────────────────────────────┘
```

## Prerequisites

- Zoom app with OAuth or Server-to-Server OAuth
- Scopes: `meeting:read` (for REST API)
- Event subscriptions configured for meeting events
- HTTPS endpoint for receiving webhooks
- **See [Authorization Patterns](../references/authorization-patterns.md)** for scope validation and permission checking

## Step 1: Configure Event Subscriptions

### Option A: Via Marketplace Portal (Recommended for most apps)

1. Go to [marketplace.zoom.us](https://marketplace.zoom.us/) → Your App
2. Navigate to **Feature** → **Event Subscriptions**
3. Click **Add Event Subscription**
4. Configure:
   - **Subscription name**: "Meeting Events"
   - **Event notification endpoint URL**: `https://yourapp.com/webhooks/zoom`
5. Select events:
   - ✅ `meeting.started`
   - ✅ `meeting.ended`
   - ✅ `meeting.participant_joined`
   - ✅ `meeting.participant_left`
6. Save and activate

### Option B: Programmatic Setup

Event subscriptions are configured at app creation time in the Marketplace portal. However, you can verify your subscription status via API:

```javascript
// List webhook subscriptions for your app
const response = await fetch(
  'https://api.zoom.us/v2/webhooks',
  {
    headers: { 'Authorization': `Bearer ${accessToken}` }
  }
);

const webhooks = await response.json();
console.log('Active webhooks:', webhooks);
```

## Step 2: Retrieve Meeting Details (zoom-rest-api)

```javascript
const axios = require('axios');

/**
 * Get meeting details from Zoom REST API
 * @param {string} meetingId - The meeting ID
 * @param {string} accessToken - Valid OAuth access token
 * @returns {Promise<Object>} Meeting details
 */
async function getMeetingDetails(meetingId, accessToken) {
  try {
    const response = await axios.get(
      `https://api.zoom.us/v2/meetings/${meetingId}`,
      {
        headers: {
          'Authorization': `Bearer ${accessToken}`
        }
      }
    );
    
    const meeting = response.data;
    
    return {
      id: meeting.id,
      uuid: meeting.uuid,
      topic: meeting.topic,
      type: meeting.type,
      status: meeting.status,
      start_time: meeting.start_time,
      duration: meeting.duration,
      timezone: meeting.timezone,
      host_id: meeting.host_id,
      host_email: meeting.host_email,
      join_url: meeting.join_url,
      password: meeting.password,
      settings: meeting.settings
    };
  } catch (error) {
    if (error.response?.status === 404) {
      throw new Error(`Meeting ${meetingId} not found`);
    }
    if (error.response?.status === 401) {
      throw new Error('Invalid or expired access token');
    }
    throw error;
  }
}

// Usage
const meeting = await getMeetingDetails('123456789', accessToken);
console.log(`Meeting: ${meeting.topic}`);
console.log(`Join URL: ${meeting.join_url}`);
console.log(`Host: ${meeting.host_email}`);
```

## Step 3: Handle Meeting Events (webhooks)

```javascript
const express = require('express');
const crypto = require('crypto');

const app = express();
app.use(express.json());

// Store meeting state (use database in production)
const meetingState = new Map();

/**
 * Verify Zoom webhook signature
 */
function verifyWebhookSignature(req, webhookSecret) {
  const signature = req.headers['x-zm-signature'];
  const timestamp = req.headers['x-zm-request-timestamp'];
  const payload = `v0:${timestamp}:${JSON.stringify(req.body)}`;
  
  const expectedSignature = `v0=${crypto
    .createHmac('sha256', webhookSecret)
    .update(payload)
    .digest('hex')}`;
  
  return signature === expectedSignature;
}

/**
 * Handle URL validation challenge (required for new subscriptions)
 */
function handleUrlValidation(req, res, webhookSecret) {
  const hashForValidation = crypto
    .createHmac('sha256', webhookSecret)
    .update(req.body.payload.plainToken)
    .digest('hex');
  
  return res.json({
    plainToken: req.body.payload.plainToken,
    encryptedToken: hashForValidation
  });
}

// Webhook endpoint
app.post('/webhooks/zoom', async (req, res) => {
  const WEBHOOK_SECRET = process.env.ZOOM_WEBHOOK_SECRET;
  
  // 1. Handle URL validation challenge
  if (req.body.event === 'endpoint.url_validation') {
    return handleUrlValidation(req, res, WEBHOOK_SECRET);
  }
  
  // 2. Verify webhook signature
  if (!verifyWebhookSignature(req, WEBHOOK_SECRET)) {
    console.error('Invalid webhook signature');
    return res.status(401).send('Invalid signature');
  }
  
  // 3. Process meeting events
  const { event, payload } = req.body;
  const meetingId = String(payload.object.id);
  
  console.log(`Received event: ${event} for meeting ${meetingId}`);
  
  try {
    switch (event) {
      case 'meeting.started':
        await handleMeetingStarted(meetingId, payload);
        break;
      case 'meeting.ended':
        await handleMeetingEnded(meetingId, payload);
        break;
      case 'meeting.participant_joined':
        await handleParticipantJoined(meetingId, payload);
        break;
      case 'meeting.participant_left':
        await handleParticipantLeft(meetingId, payload);
        break;
      default:
        console.log(`Unhandled event: ${event}`);
    }
    
    res.status(200).send();
  } catch (error) {
    console.error(`Error handling ${event}:`, error);
    // Return 200 to prevent Zoom from retrying
    // Log error for investigation
    res.status(200).send();
  }
});

// Event handlers
async function handleMeetingStarted(meetingId, payload) {
  const { object } = payload;
  
  // Initialize meeting state
  meetingState.set(meetingId, {
    topic: object.topic,
    host_id: object.host_id,
    start_time: object.start_time,
    participants: [],
    status: 'in_progress'
  });
  
  console.log(`✅ Meeting started: ${object.topic} (ID: ${meetingId})`);
  
  // Optional: Fetch full meeting details for additional context
  // const fullDetails = await getMeetingDetails(meetingId, accessToken);
}

async function handleMeetingEnded(meetingId, payload) {
  const { object } = payload;
  const state = meetingState.get(meetingId);
  
  if (state) {
    state.status = 'ended';
    state.end_time = object.end_time;
    state.duration = object.duration;
    
    console.log(`🏁 Meeting ended: ${state.topic}`);
    console.log(`   Duration: ${state.duration} minutes`);
    console.log(`   Total participants: ${state.participants.length}`);
    
    // Trigger post-meeting processing
    await processMeetingRecords(meetingId, state);
  }
}

async function handleParticipantJoined(meetingId, payload) {
  const { object } = payload;
  const participant = object.participant;
  const state = meetingState.get(meetingId);
  
  if (state) {
    state.participants.push({
      user_id: participant.user_id,
      user_name: participant.user_name,
      email: participant.email,
      join_time: participant.join_time,
      status: 'in_meeting'
    });
    
    console.log(`👋 ${participant.user_name} joined meeting ${meetingId}`);
  }
}

async function handleParticipantLeft(meetingId, payload) {
  const { object } = payload;
  const participant = object.participant;
  const state = meetingState.get(meetingId);
  
  if (state) {
    const p = state.participants.find(p => p.user_id === participant.user_id);
    if (p) {
      p.leave_time = participant.leave_time;
      p.status = 'left';
    }
    
    console.log(`👋 ${participant.user_name} left meeting ${meetingId}`);
  }
}

async function processMeetingRecords(meetingId, state) {
  // Save to database, generate reports, notify stakeholders, etc.
  console.log('Processing meeting records...');
  
  // Example: Calculate attendance stats
  const attendanceReport = {
    meeting_id: meetingId,
    topic: state.topic,
    duration_minutes: state.duration,
    total_participants: state.participants.length,
    participants: state.participants.map(p => ({
      name: p.user_name,
      email: p.email,
      joined: p.join_time,
      left: p.leave_time || state.end_time
    }))
  };
  
  console.log(JSON.stringify(attendanceReport, null, 2));
  
  // Clean up in-memory state
  meetingState.delete(meetingId);
}

app.listen(3000, () => {
  console.log('Webhook server running on port 3000');
});
```

## Complete Integration Example

```javascript
/**
 * Complete example: Meeting Dashboard Integration
 * 
 * Skills used:
 * 1. zoom-rest-api - Get meeting details
 * 2. webhooks - Real-time event updates
 */

const express = require('express');
const axios = require('axios');
const crypto = require('crypto');

const app = express();
app.use(express.json());

// In-memory store (use Redis/database in production)
const meetings = new Map();

// ============================================
// AUTHENTICATION HELPER
// ============================================

async function getAccessToken() {
  const credentials = Buffer.from(
    `${process.env.ZOOM_CLIENT_ID}:${process.env.ZOOM_CLIENT_SECRET}`
  ).toString('base64');
  
  const response = await axios.post(
    `https://zoom.us/oauth/token?grant_type=account_credentials&account_id=${process.env.ZOOM_ACCOUNT_ID}`,
    null,
    { headers: { 'Authorization': `Basic ${credentials}` } }
  );
  
  return response.data.access_token;
}

// ============================================
// STEP 1: REST API - Get Meeting Details
// ============================================

async function getMeetingDetails(meetingId) {
  const token = await getAccessToken();
  
  const response = await axios.get(
    `https://api.zoom.us/v2/meetings/${meetingId}`,
    { headers: { 'Authorization': `Bearer ${token}` } }
  );
  
  return response.data;
}

// API endpoint to fetch and track a meeting
app.get('/api/meetings/:meetingId', async (req, res) => {
  try {
    const { meetingId } = req.params;
    
    // Get meeting details from Zoom API (zoom-rest-api skill)
    const details = await getMeetingDetails(meetingId);
    
    // Store for tracking (webhook events will update this)
    meetings.set(meetingId, {
      ...details,
      participants: [],
      events: [],
      tracking_status: 'active'
    });
    
    res.json({
      success: true,
      meeting: {
        id: details.id,
        topic: details.topic,
        start_time: details.start_time,
        join_url: details.join_url,
        host_email: details.host_email
      },
      message: 'Meeting tracked. Events will be received via webhook.'
    });
  } catch (error) {
    res.status(error.response?.status || 500).json({
      success: false,
      error: error.message
    });
  }
});

// ============================================
// STEP 2: WEBHOOKS - Receive Meeting Events
// ============================================

function verifyWebhook(req) {
  const signature = req.headers['x-zm-signature'];
  const timestamp = req.headers['x-zm-request-timestamp'];
  const payload = `v0:${timestamp}:${JSON.stringify(req.body)}`;
  const expected = `v0=${crypto
    .createHmac('sha256', process.env.ZOOM_WEBHOOK_SECRET)
    .update(payload)
    .digest('hex')}`;
  
  return signature === expected;
}

app.post('/webhooks/zoom', async (req, res) => {
  // URL validation challenge
  if (req.body.event === 'endpoint.url_validation') {
    const hash = crypto
      .createHmac('sha256', process.env.ZOOM_WEBHOOK_SECRET)
      .update(req.body.payload.plainToken)
      .digest('hex');
    return res.json({
      plainToken: req.body.payload.plainToken,
      encryptedToken: hash
    });
  }
  
  // Verify signature
  if (!verifyWebhook(req)) {
    return res.status(401).send('Invalid signature');
  }
  
  const { event, payload } = req.body;
  const meetingId = String(payload.object.id);
  
  // Get or create meeting record
  let meeting = meetings.get(meetingId);
  if (!meeting) {
    // Meeting wasn't pre-fetched, create minimal record
    meeting = {
      id: meetingId,
      topic: payload.object.topic,
      participants: [],
      events: [],
      tracking_status: 'webhook_only'
    };
    meetings.set(meetingId, meeting);
  }
  
  // Log event
  meeting.events.push({
    type: event,
    timestamp: new Date().toISOString(),
    data: payload
  });
  
  // Update meeting state based on event
  switch (event) {
    case 'meeting.started':
      meeting.status = 'in_progress';
      meeting.actual_start_time = payload.object.start_time;
      console.log(`✅ Meeting started: ${meeting.topic}`);
      break;
      
    case 'meeting.ended':
      meeting.status = 'ended';
      meeting.end_time = payload.object.end_time;
      meeting.actual_duration = payload.object.duration;
      console.log(`🏁 Meeting ended: ${meeting.topic} (${meeting.actual_duration} min)`);
      break;
      
    case 'meeting.participant_joined':
      meeting.participants.push({
        ...payload.object.participant,
        status: 'in_meeting'
      });
      console.log(`👋 ${payload.object.participant.user_name} joined`);
      break;
      
    case 'meeting.participant_left':
      const p = meeting.participants.find(
        p => p.user_id === payload.object.participant.user_id
      );
      if (p) {
        p.status = 'left';
        p.leave_time = payload.object.participant.leave_time;
      }
      console.log(`👋 ${payload.object.participant.user_name} left`);
      break;
  }
  
  res.status(200).send();
});

// ============================================
// STEP 3: Query Meeting Status
// ============================================

app.get('/api/meetings/:meetingId/status', (req, res) => {
  const meeting = meetings.get(req.params.meetingId);
  
  if (!meeting) {
    return res.status(404).json({ error: 'Meeting not tracked' });
  }
  
  res.json({
    id: meeting.id,
    topic: meeting.topic,
    status: meeting.status || 'scheduled',
    participants_in_meeting: meeting.participants.filter(p => p.status === 'in_meeting').length,
    total_participants: meeting.participants.length,
    events_count: meeting.events.length,
    last_event: meeting.events[meeting.events.length - 1]?.type
  });
});

// ============================================
// START SERVER
// ============================================

app.listen(3000, () => {
  console.log('Server running on port 3000');
  console.log('');
  console.log('Endpoints:');
  console.log('  GET  /api/meetings/:id        - Fetch & track meeting (zoom-rest-api)');
  console.log('  GET  /api/meetings/:id/status - Get meeting status');
  console.log('  POST /webhooks/zoom           - Webhook receiver (webhooks)');
});
```

## Meeting Event Types Reference

| Event | Trigger | Key Payload Fields |
|-------|---------|-------------------|
| `meeting.started` | Host starts meeting | `id`, `topic`, `host_id`, `start_time` |
| `meeting.ended` | Meeting ends | `id`, `end_time`, `duration` |
| `meeting.participant_joined` | User joins | `participant.user_id`, `participant.user_name`, `participant.join_time` |
| `meeting.participant_left` | User leaves | `participant.user_id`, `participant.leave_time` |
| `meeting.sharing_started` | Screen share begins | `participant`, `sharing_details` |
| `meeting.sharing_ended` | Screen share ends | `participant` |

## Error Handling

### Common Errors and Solutions

| Error | Cause | Solution |
|-------|-------|----------|
| 404 on GET /meetings | Invalid meeting ID | Verify meeting ID exists |
| 401 on API call | Expired token | Refresh access token |
| Invalid webhook signature | Wrong secret or modified payload | Verify WEBHOOK_SECRET matches app config |
| Missing events | Subscription not active | Check Event Subscriptions in Marketplace |

### Retry Logic for REST API

```javascript
async function getMeetingWithRetry(meetingId, maxRetries = 3) {
  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    try {
      return await getMeetingDetails(meetingId);
    } catch (error) {
      if (error.response?.status === 429) {
        // Rate limited - wait and retry
        const retryAfter = error.response.headers['retry-after'] || 1;
        await new Promise(r => setTimeout(r, retryAfter * 1000));
        continue;
      }
      if (error.response?.status === 401 && attempt < maxRetries) {
        // Token expired - refresh and retry
        await refreshAccessToken();
        continue;
      }
      throw error;
    }
  }
}
```

## Best Practices

1. **Fetch meeting details first** - Get context before events arrive
2. **Handle events idempotently** - Webhooks may be delivered multiple times
3. **Use meeting UUID for tracking** - More reliable than meeting ID for recurring meetings
4. **Store events for audit** - Log all events for debugging and compliance
5. **Implement retry logic** - REST API calls may fail transiently
6. **Return 200 for webhooks** - Even on processing errors, to prevent retries

## Related Use Cases

- **[Recording & Transcription](recording-transcription.md)** - Download recordings after meeting ends
- **[Meeting Automation](meeting-automation.md)** - Create and manage meetings programmatically
- **[Real-Time Media Streams](real-time-media-streams.md)** - Access live audio/video during meeting

## Resources

- **Meetings API**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#tag/Meetings
- **Webhook Events**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/events/
- **Event Subscriptions**: https://developers.zoom.us/docs/api/rest/webhook-reference/
````

</details>
