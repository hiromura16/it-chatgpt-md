# WebSocket通信

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/websockets/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/websockets/SKILL.md`

## 定義情報

- 登録名　`setup-zoom-websockets`
- 用途　ZoomWebSocketsのリファレンススキル。永続的な接続、イベントの迅速な配信、セキュリティ制約によりWebSocketがWebhookに好ましい場合、低レイテンシーイベントワークフローにルーティングした後に使用します。
呼び出しの例
  - 「Zoomウェブソケット」
  - 「websocketイベントサブスクリプション」
  - 「永続Zoomイベント」
  - 「レイテンシZoomイベント」
  - 「Zoomウェブソケット接続」


# /setup-zoom-websockets

永続的なZoomイベントストリームのバックグラウンドリファレンス。最初にワークフローを優先し、WebSocketsがwebhookよりも大幅に優れているときにこのファイルを使用します。

## WebSocketsとWebhooks

| ビジョン | WebSockets | ウェビオック |
|--------|------------|----------|
| **接続方法** | 永続的、双方向 | ワンタイムHTTP POST |
| **レイテンシー** | より低い(HTTPの頭上無し) | ハイアール(イベントごとの新規接続) |
| **セキュリティ** | 直接接続、露出したエンドポイントなし | エンドポイント検証、IPホワイトリストが必要 |
| **仕様** | プル(Zoomに接続) | プッシュ(Zoomが接続) |
| **ステート** | ステートフル(接続の維持) | ステートレス(イベント独立) |
| **設定** | より複雑な(アクセストークン、接続) | シンプル(エンドポイントURLを省略) |

**いつWebSocketを選ぶか:**
- リアルタイムで低レイテンシのアップデートが重要
- セキュリティは、パラマウント(銀行、ヘルスケア、金融)です。
- パブリックエンドポイントを調べたくない
- 双方向通信が必要

**いつWebhooksを選ぶか:**
- シンプルセットアップが優先されます
- イベント情報
- HTTPインフラの既存

## 前提条件

- Server-to-Server OAuth アプリ [Zoomマーケットプレイス](https://marketplace.zoom.us/)
- 口座ID、クライアントID、クライアントシークレット
- イベントが有効になったWebSocketサブスクリプション

> **S2S OAuth のヘルプが必要ですか?** 認証フローの完全化は、 [zoom-oauth](../oauth/SKILL.ja.md) スキルを参照してください。

> **トラブルシューティングを高速に開始:** ディープデバッグの前に [5分ランブック](RUNBOOK.md) を使用します。

## 最初の手順

### 1. サーバー・ツー・サーバー OAuth アプリを作成する

1. 行き方 [Zoomマーケットプレイス](https://marketplace.zoom.us/develop/create)
2. 1 を作成します。 **サーバー・ツー・サーバー OAuth** アプリ
3. コピーアカウントID、クライアントID、クライアントシークレット

### 2. WebSocketサブスクリプションを有効にする

1. アプリで、**機能** → **イベントのサブスクリプション** に移動します。
2. イベントサブスクリプションの追加
3. 方法タイプとして**WebSockets**を選択します。
4. 購読するイベントを選択してください(例: `meeting.created` , `meeting.started` )
5. 保存 - エンドポイント URL が生成される

### 3. WebSocket 経由で接続する

``````text
const WebSocket = require('ws');
const axios = require('axios');

// ステップ1:アクセストークンを入手
async function getAccessToken() {
  const credentials = Buffer.from(`${CLIENT_ID}:${CLIENT_SECRET}`).toString('base64');
  
  const response = await axios.post(
    'https://zoom.us/oauth/token',
    new URLSearchParams({
      grant_type: 'account_credentials',
      account_id: ACCOUNT_ID
    }),
    {
      headers: {
        'Authorization': `Basic ${credentials}`,
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    }
  );
  
  return response.data.access_token;
}

// ステップ2:WebSocketに接続
async function connectWebSocket() {
  const accessToken = await getAccessToken();
  
  // サブスクリプション設定からWebSocket URL
  const wsUrl = `wss://ws.zoom.us/ws?subscriptionId=${SUBSCRIPTION_ID}&access_token=${accessToken}`;
  
  const ws = new WebSocket(wsUrl);
  
  ws.on('open', () => {
    console.log('WebSocket connection established');
  });
  
  ws.on('message', (data) => {
    const event = JSON.parse(data);
    console.log('Event received:', event.event);
    
    // 異なるイベントタイプを扱います
    switch (event.event) {
      case 'meeting.started':
        console.log(`Meeting started: ${event.payload.object.topic}`);
        break;
      case 'meeting.ended':
        console.log(`Meeting ended: ${event.payload.object.uuid}`);
        break;
      case 'meeting.participant_joined':
        console.log(`Participant joined: ${event.payload.object.participant.user_name}`);
        break;
    }
  });
  
  ws.on('close', (code, reason) => {
    console.log(`Connection closed: ${code} - ${reason}`);
    // 再接続ロジックの実装
  });
  
  ws.on('error', (error) => {
    console.error('WebSocket error:', error);
  });
  
  return ws;
}

connectWebSocket();
``````

## イベント形式

WebSocket で受けたイベントは、webhook イベントと同じ形式です。

``````text
{
  "event": "meeting.started",
  "event_ts": 1706123456789,
  "payload": {
    "account_id": "abcD3ojkdbjfg",
    "object": {
      "id": 1234567890,
      "uuid": "abcdefgh-1234-5678-abcd-1234567890ab",
      "host_id": "xyz789",
      "topic": "Team Standup",
      "type": 2,
      "start_time": "2024-01-25T10:00:00Z",
      "timezone": "America/Los_Angeles"
    }
  }
}
``````

## 共通イベント

| イベント情報 | 説明 |
|-------|-------------|
| `meeting.created` | 会議スケジュール |
| `meeting.updated` | 会議の設定変更 |
| `meeting.deleted` | 会議削除 |
| `meeting.started` | 会議が始まります |
| `meeting.ended` | 会議終了 |
| `meeting.participant_joined` | 参加参加者が会議に参加 |
| `meeting.participant_left` | 参加する葉会議 |
| `recording.completed` | クラウド録画の準備 |
| `user.created` | 新規ユーザー追加 |
| `user.updated` | ユーザの詳細情報が変更されました |

## 接続管理

### 安心・安心

WebSocket接続には定期的なハートビートが必要です。Zoomはアイドル接続を閉じます。

``````text
// pingを30秒毎に送ります
setInterval(() => {
  if (ws.readyState === WebSocket.OPEN) {
    ws.ping();
  }
}, 30000);
``````

### 再接続

信頼性のための自動再接続を実装:

``````text
function connectWithReconnect() {
  const ws = connectWebSocket();
  
  ws.on('close', () => {
    console.log('Connection lost. Reconnecting in 5 seconds...');
    setTimeout(connectWithReconnect, 5000);
  });
  
  return ws;
}
``````

### シングル接続制限

**重要:** ワンWebSocket接続のみを一度にサブスクリプションごとに開くことができます。新しい接続を開くと、既存のものが閉じられます。

## 詳細な参照

- [references/connection.md](references/connection.md) - 接続のライフサイクル、認証、エラー処理
- [references/events.md](references/events.md) - イベントの種別を完全参照

## 問題への対処

- [troubleshooting/common-issues.md](troubleshooting/common-issues.md) - サブスクリプション URL の混乱、接続解除、デバッグなし

## サンプルリポジトリ

### オフィシャル・コミュニティ

| 種類 | リポジトリ | 説明 |
|------|------------|-------------|
| Node.js | [just-zoomit/zoom-websockets](https://github.com/just-zoomit/zoom-websockets) | S2S OAuth を使用した WebSocket サンプル |

## WebSocketsとRTMS

RTMS で WebSocket を混同しないでください(リアルタイム メディアストリーム):

| 機能 | WebSockets | RTMS |
|---------|------------|------|
| **目的** | イベント通知 | メディアストリーム |
| **コンテンツ** | ミーティングイベント、ユーザーイベント | Audio, video, transcripts |
| **ユースケース** | Zoomイベントへの反応 | AI/ML ライブトランスクリプション |
| **スキル** | スキルアップ | **トムス** |

リアルタイムaudio/video/transcriptデータの場合、代わりに**トムス**のスキルを使用します。

## 参考資料

- **WebSockets ドキュメント**: https://developers.zoom.us/docs/api/websockets/
- **Webhooks の比較**: https://www.zoom.com/en/blog/a-guide-to-webhooks-and-websockets/
- **開発者フォーラム**: https://devforum.zoom.us/

## 環境変数

- おすすめ [references/environment-variables.md](references/environment-variables.md) 標準化のため `.env` キーと各値のどこから検索するか

---

<details>
<summary>原文を開く</summary>

````text
---
name: setup-zoom-websockets
description: Reference skill for Zoom WebSockets. Use after routing to a low-latency event workflow when persistent connections, faster event delivery, or security constraints make WebSockets preferable to webhooks.
triggers:
  - "zoom websockets"
  - "websocket event subscription"
  - "persistent zoom events"
  - "low latency zoom events"
  - "zoom websocket connection"
---

# /setup-zoom-websockets

Background reference for persistent Zoom event streams. Prefer workflow routing first, then use this file when WebSockets are plausibly better than webhooks.

## WebSockets vs Webhooks

| Aspect | WebSockets | Webhooks |
|--------|------------|----------|
| **Connection** | Persistent, bidirectional | One-time HTTP POST |
| **Latency** | Lower (no HTTP overhead) | Higher (new connection per event) |
| **Security** | Direct connection, no exposed endpoint | Requires endpoint validation, IP whitelisting |
| **Model** | Pull (you connect to Zoom) | Push (Zoom connects to you) |
| **State** | Stateful (maintains connection) | Stateless (each event independent) |
| **Setup** | More complex (access token, connection) | Simpler (just endpoint URL) |

**Choose WebSockets when:**
- Real-time, low-latency updates are critical
- Security is paramount (banking, healthcare, finance)
- You don't want to expose a public endpoint
- You need bidirectional communication

**Choose Webhooks when:**
- Simpler setup is preferred
- Small number of event notifications
- Existing HTTP infrastructure

## Prerequisites

- Server-to-Server OAuth app in [Zoom Marketplace](https://marketplace.zoom.us/)
- Account ID, Client ID, and Client Secret
- WebSocket subscription with events enabled

> **Need help with S2S OAuth?** See the **[zoom-oauth](../oauth/SKILL.md)** skill for complete authentication flows.

> **Start troubleshooting fast:** Use the **[5-Minute Runbook](RUNBOOK.md)** before deep debugging.

## Quick Start

### 1. Create Server-to-Server OAuth App

1. Go to [Zoom Marketplace](https://marketplace.zoom.us/develop/create)
2. Create a **Server-to-Server OAuth** app
3. Copy Account ID, Client ID, Client Secret

### 2. Enable WebSocket Subscription

1. In your app, go to **Feature** → **Event Subscriptions**
2. Add an Event Subscription
3. Select **WebSockets** as the method type
4. Select events to subscribe to (e.g., `meeting.created`, `meeting.started`)
5. Save - an endpoint URL will be generated

### 3. Connect via WebSocket

```javascript
const WebSocket = require('ws');
const axios = require('axios');

// Step 1: Get access token
async function getAccessToken() {
  const credentials = Buffer.from(`${CLIENT_ID}:${CLIENT_SECRET}`).toString('base64');
  
  const response = await axios.post(
    'https://zoom.us/oauth/token',
    new URLSearchParams({
      grant_type: 'account_credentials',
      account_id: ACCOUNT_ID
    }),
    {
      headers: {
        'Authorization': `Basic ${credentials}`,
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    }
  );
  
  return response.data.access_token;
}

// Step 2: Connect to WebSocket
async function connectWebSocket() {
  const accessToken = await getAccessToken();
  
  // WebSocket URL from your subscription settings
  const wsUrl = `wss://ws.zoom.us/ws?subscriptionId=${SUBSCRIPTION_ID}&access_token=${accessToken}`;
  
  const ws = new WebSocket(wsUrl);
  
  ws.on('open', () => {
    console.log('WebSocket connection established');
  });
  
  ws.on('message', (data) => {
    const event = JSON.parse(data);
    console.log('Event received:', event.event);
    
    // Handle different event types
    switch (event.event) {
      case 'meeting.started':
        console.log(`Meeting started: ${event.payload.object.topic}`);
        break;
      case 'meeting.ended':
        console.log(`Meeting ended: ${event.payload.object.uuid}`);
        break;
      case 'meeting.participant_joined':
        console.log(`Participant joined: ${event.payload.object.participant.user_name}`);
        break;
    }
  });
  
  ws.on('close', (code, reason) => {
    console.log(`Connection closed: ${code} - ${reason}`);
    // Implement reconnection logic
  });
  
  ws.on('error', (error) => {
    console.error('WebSocket error:', error);
  });
  
  return ws;
}

connectWebSocket();
```

## Event Format

Events received via WebSocket have the same format as webhook events:

```json
{
  "event": "meeting.started",
  "event_ts": 1706123456789,
  "payload": {
    "account_id": "abcD3ojkdbjfg",
    "object": {
      "id": 1234567890,
      "uuid": "abcdefgh-1234-5678-abcd-1234567890ab",
      "host_id": "xyz789",
      "topic": "Team Standup",
      "type": 2,
      "start_time": "2024-01-25T10:00:00Z",
      "timezone": "America/Los_Angeles"
    }
  }
}
```

## Common Events

| Event | Description |
|-------|-------------|
| `meeting.created` | Meeting scheduled |
| `meeting.updated` | Meeting settings changed |
| `meeting.deleted` | Meeting deleted |
| `meeting.started` | Meeting begins |
| `meeting.ended` | Meeting ends |
| `meeting.participant_joined` | Participant joins meeting |
| `meeting.participant_left` | Participant leaves meeting |
| `recording.completed` | Cloud recording ready |
| `user.created` | New user added |
| `user.updated` | User details changed |

## Connection Management

### Keep-Alive

WebSocket connections require periodic heartbeats. Zoom will close idle connections.

```javascript
// Send ping every 30 seconds
setInterval(() => {
  if (ws.readyState === WebSocket.OPEN) {
    ws.ping();
  }
}, 30000);
```

### Reconnection

Implement automatic reconnection for reliability:

```javascript
function connectWithReconnect() {
  const ws = connectWebSocket();
  
  ws.on('close', () => {
    console.log('Connection lost. Reconnecting in 5 seconds...');
    setTimeout(connectWithReconnect, 5000);
  });
  
  return ws;
}
```

### Single Connection Limit

**Important:** Only ONE WebSocket connection can be open per subscription at a time. Opening a new connection will close the existing one.

## Detailed References

- **[references/connection.md](references/connection.md)** - Connection lifecycle, authentication, error handling
- **[references/events.md](references/events.md)** - Complete event types reference

## Troubleshooting

- **[troubleshooting/common-issues.md](troubleshooting/common-issues.md)** - Subscription URL confusion, disconnects, no-events debugging

## Sample Repositories

### Official / Community

| Type | Repository | Description |
|------|------------|-------------|
| Node.js | [just-zoomit/zoom-websockets](https://github.com/just-zoomit/zoom-websockets) | WebSocket sample with S2S OAuth |

## WebSockets vs RTMS

Don't confuse WebSockets with RTMS (Realtime Media Streams):

| Feature | WebSockets | RTMS |
|---------|------------|------|
| **Purpose** | Event notifications | Media streams |
| **Data** | Meeting events, user events | Audio, video, transcripts |
| **Use case** | React to Zoom events | AI/ML, live transcription |
| **Skill** | This skill | **rtms** |

For real-time audio/video/transcript data, use the **rtms** skill instead.

## Resources

- **WebSockets docs**: https://developers.zoom.us/docs/api/websockets/
- **Webhooks comparison**: https://www.zoom.com/en/blog/a-guide-to-webhooks-and-websockets/
- **Developer forum**: https://devforum.zoom.us/

## Environment Variables

- See [references/environment-variables.md](references/environment-variables.md) for standardized `.env` keys and where to find each value.
````

</details>
