# RTMS 接続アーキテクチャ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rtms/concepts/connection-architecture.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rtms/concepts/connection-architecture.md`

# RTMS 接続アーキテクチャ

RTMS は、データ平面から制御面を分離するために **対相WebSocketの設計** を使用します。

## 概要

> **多製品注記** : ここに説明する2相WebSocket設計は、すべてのRTMS製品(ミーティング、ウェビナー、ビデオSDKセッション)の **スタンダード**です。唯一の違いは、初期のwebhookイベント名とペイロードIDフィールドです。接続したら、シグナル伝達とメディアプロトコルが同じです。

``````text
┌─────────────────────────────────────────────────────────────┐
│ Zoom会議 │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│ ZoomRTMSバックエンド │
│  ┌─────────────────────┐    ┌─────────────────────────────┐ │
│ │ シグナル伝達サーバー │ │ メディアサーバ │ │ │
│ │ │ │ │ │ (データプラン ) │ │
│  └──────────┬──────────┘    └──────────────┬──────────────┘ │
└─────────────┼───────────────────────────────┼───────────────┘
              │                               │
              ▼                               ▼
┌─────────────────────────────────────────────────────────────┐
│ サーバー │
│  ┌─────────────────────┐    ┌─────────────────────────────┐ │
│ │ シグナル伝達ソケット │ │ メディアソケット │ │
│ - ハンドシェイク │ │ - 音声データ │ │
│ - スタート/ストップ │ - 動画データ │
│ - ハートビート │ │ - トランスクリプト │
│  └─────────────────────┘    └─────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
``````

## 二つのフェーズデザイン

### フェーズ1:WebSocket(コントロールプレー)のシグナル伝達

**目的** : 認証、セッション制御、ハートビート

| 責任の責任 | 説明 |
|----------------|-------------|
| 認証 | 署名を検証し、セッションの確立 |
| メディアサーバーのディスカバリー | ハンドシェイク応答でメディアサーバーURLを返す |
| ストリームコントロール | ストリーミングコマンドの開始/停止 |
| ハートビート | 接続を生き続ける ( msg_type 12/13) |
| イベント通知 | 参加/リーブ、共有開始/停止 |

**URL ソース** : から `server_urls` webhookペイロード

**メッセージフロー**:
``````text
クライアントシグナル伝達サーバー
  │                                    │
  │── ハンドシェイク・リクエスト (1) ──────────
  │<───Handshake response (2) ────────│ <- 含んだもの media_server.server_urls
  │                                    │
  │── クライアント・レディ(7) ──── ― ‐ アフター・メディア・ハンスレイクが完成
  │                                    │
  │<─── これからも、生き続ける要求を続けよう(^^ ) ─────
  │── これからも、常に生き続ける応答(13) ─────」
  │                                    │
``````

### フェーズ2:メディアWebSocket(データプレー)

**目的** : 実際の音声、ビデオ、トランスクリプト、チャット、画面共有データ

| 責任の責任 | 説明 |
|----------------|-------------|
| メディア構成 | オーディオ/ビデオパラメータ(コーデック、解像度、fps)を設定します。 |
| メディアストリーミング | バイナリメディアデータを受け取る |
| ハートビート | 接続を生き続ける ( msg_type 12/13) |

**URL ソース** : ハンドシェイク応答のシグナル伝達から ( `media_server.server_urls.all` )

**メッセージフロー**:
``````text
クライアントメディアサーバー
  │                                    │
  │──メディアハンドシェイクリクエスト(3) ──│ <-with media_params
  │<───メディアハンドシェイクの反応(4) ──
  │                                    │
  │<─── 音声データ (14) ────
  │<───映像データ(15) ────
  │<─── スクリーンシェアデータ(16) ────────
  │<─── トランスクリプトデータ (17) ──────────
  │<───チャットデータ(19) ─────
  │                                    │
  │<─── これからも、生き続ける要求を続けよう(^^ ) ─────
  │── これからも、常に生き続ける応答(13) ─────」
  │                                    │
``````

## なぜ2つの接続?

| メリット | エクスポーラ |
|---------|-------------|
| **懸念の分離** | 制御ロジックはメディアストリーミングに干渉しません |
| **独立型スケーリング** | シグナル伝達とメディアサーバーの規模が異なる |
| **故障分離** | メディアの接続は再オースを必要としません |
| **分裂モード サポート** | 各メディアタイプは、独自の接続を持たせます |

## 接続モード

### 分割モード(推奨)

各メディアタイプは、独自の専用のWebSocket接続を取得します。

``````text
WS をシグナル伝達する ─────────――オーディオWS
                  ─├──>ビデオWS
                  ─├──> トランスクリプトWS
                  └──> スクリーンシェアWS
``````

**利点**:
- 媒体のタイプごとの独立した再接続
- よりよい信頼性
- 故障分離

### 統一モード

すべてのメディアタイプのための1つのメディアWebSocket:

``````text
WSをシグナル伝達する ─────> メディアWS(全種類)
``````

**使用する場面**:
- リアルタイムの音声+ビデオのミューシングで、同期が重要
- 小規模プロジェクト向けシンプルな実装

## 署名生成

シグナル伝達とメディアハンドシェイクの両方がHMAC-SHA256署名を必要とします。

``````text
// 会議やウェビナー:使用 meeting_uuid
const message = `${clientId},${meetingUuid},${streamId}`;
// ビデオSDKの場合:使用 session_id
const message = `${clientId},${sessionId},${streamId}`;

// 汎用アプローチ: ID が存在するどの位の ID を使用する
const idValue = payload.meeting_uuid || payload.session_id;
const message = `${clientId},${idValue},${streamId}`;
const signature = crypto.createHmac('sha256', clientSecret)
  .update(message)
  .digest('hex');
``````

> **重要** : ウェビナーは利用する `meeting_uuid` (`webinar_uuid`ではなく)。ビデオSDKは`session_id`を使用します。

**コンポーネント**:
- `clientId` : OAuth クライアント ID (一般アプリ)、SDK キー(ビデオSDKアプリ)
- `meetingUuid` / `sessionId` : webhookペイロード( `meeting_uuid`ミーティング/ウェビナー、ビデオSDK用 `session_id`)から
- `streamId` : webhookペイロードから ( `rtms_stream_id` )
- `clientSecret` : OAuthクライアントシークレット(一般アプリ)、SDKシークレット(ビデオSDKアプリ)

## ハートビートプロトコル

**CRITICAL** : 両接続は、ハートビート応答を必要とします。

受取の際には `msg_type: 12` (急上昇の要求):

``````text
// すぐに応答します msg_type : 13
ws.send(JSON.stringify({
  msg_type: 13,
  timestamp: receivedMessage.timestamp
}));
``````

**タイムアウト**:
- 信号: 心拍の応答なしで~60秒
- メディア: 心拍応答なしで〜65秒

**対応失敗=接続が閉じられる!**

## 再接続

RTMS は **NOT** 自動再接続を行います。次の機能を実行する必要があります:

``````text
ws.on('close', (code, reason) => {
  console.log(`Connection closed: ${code} ${reason}`);
  
  // 指数関数のバックオフを実装
  setTimeout(() => {
    reconnect();
  }, retryDelay);
  
  retryDelay = Math.min(retryDelay * 2, 30000);
});
``````

**タイムアウト**:
| 接続方法 | 接続窓 |
|------------|---------------------|
| シグナル伝達 | 60秒 |
| 媒体: | 65秒 |

## サーバー URL ジオ・ルーティング

サーバー URL には、地域コードが含まれています。

| コード | 所在地:東京都 |
|------|----------|
| `sjc` | サンノゼ, カリフォルニア |
| `iad` | ワシントンDC |
| `sin` | シンガポール |
| `fra` | フランクフルト, ドイツ |
| `syd` | シドニー、オーストラリア |

**例**: `wss://rtms-sjc1.zoom.us/...`

生産のため、下レイテンシのZoomサーバーと同じ領域で労働者へのルート。

## 次の手順

- [ライフサイクルフロー](lifecycle-flow.md) - 完全な webhook-to-streaming のシーケンス
- [SDK クイックスタート](../examples/sdk-quickstart.md) - SDK は、これに対してすべて処理します。
- [マニュアルWebSocket](../examples/manual-websocket.md) - フルプロトコルの実装

---

<details>
<summary>原文を開く</summary>

````text
# RTMS Connection Architecture

RTMS uses a **two-phase WebSocket design** to separate control plane from data plane.

## Overview

> **Multi-Product Note**: The two-phase WebSocket design described here is **identical** for all RTMS products (meetings, webinars, and Video SDK sessions). The only difference is the initial webhook event name and payload ID field. Once connected, the signaling and media protocols are the same.

```
┌─────────────────────────────────────────────────────────────┐
│                    Zoom Meeting                              │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    Zoom RTMS Backend                         │
│  ┌─────────────────────┐    ┌─────────────────────────────┐ │
│  │  Signaling Server   │    │     Media Server            │ │
│  │  (Control Plane)    │    │     (Data Plane)            │ │
│  └──────────┬──────────┘    └──────────────┬──────────────┘ │
└─────────────┼───────────────────────────────┼───────────────┘
              │                               │
              ▼                               ▼
┌─────────────────────────────────────────────────────────────┐
│                      Your Server                             │
│  ┌─────────────────────┐    ┌─────────────────────────────┐ │
│  │  Signaling Socket   │    │     Media Socket            │ │
│  │  - Handshake        │    │     - Audio data            │ │
│  │  - Start/Stop       │    │     - Video data            │ │
│  │  - Heartbeat        │    │     - Transcript            │ │
│  └─────────────────────┘    └─────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

## Two-Phase Design

### Phase 1: Signaling WebSocket (Control Plane)

**Purpose**: Authentication, session control, heartbeats

| Responsibility | Description |
|----------------|-------------|
| Authentication | Validate signature, establish session |
| Media Server Discovery | Returns media server URL in handshake response |
| Stream Control | Start/stop streaming commands |
| Heartbeat | Keep connection alive (msg_type 12/13) |
| Event Notifications | Participant join/leave, sharing start/stop |

**URL Source**: From `server_urls` in webhook payload

**Message Flow**:
```
Client                          Signaling Server
  │                                    │
  │──── Handshake Request (1) ────────>│
  │<─── Handshake Response (2) ────────│  <- Contains media_server.server_urls
  │                                    │
  │──── Client Ready (7) ─────────────>│  <- After media handshake complete
  │                                    │
  │<─── Keep Alive Request (12) ───────│
  │──── Keep Alive Response (13) ─────>│
  │                                    │
```

### Phase 2: Media WebSocket (Data Plane)

**Purpose**: Actual audio, video, transcript, chat, screen share data

| Responsibility | Description |
|----------------|-------------|
| Media Configuration | Set audio/video parameters (codec, resolution, fps) |
| Media Streaming | Receive binary media data |
| Heartbeat | Keep connection alive (msg_type 12/13) |

**URL Source**: From signaling handshake response (`media_server.server_urls.all`)

**Message Flow**:
```
Client                          Media Server
  │                                    │
  │──── Media Handshake Request (3) ──>│  <- With media_params
  │<─── Media Handshake Response (4) ──│
  │                                    │
  │<─── Audio Data (14) ───────────────│
  │<─── Video Data (15) ───────────────│
  │<─── Screen Share Data (16) ────────│
  │<─── Transcript Data (17) ──────────│
  │<─── Chat Data (18) ────────────────│
  │                                    │
  │<─── Keep Alive Request (12) ───────│
  │──── Keep Alive Response (13) ─────>│
  │                                    │
```

## Why Two Connections?

| Benefit | Explanation |
|---------|-------------|
| **Separation of Concerns** | Control logic doesn't interfere with media streaming |
| **Independent Scaling** | Signaling and media servers scale differently |
| **Fault Isolation** | Media reconnection doesn't require re-auth |
| **Split Mode Support** | Each media type can have its own connection |

## Connection Modes

### Split Mode (Recommended)

Each media type gets its own dedicated WebSocket connection:

```
Signaling WS ─────┬───> Audio WS
                  ├───> Video WS
                  ├───> Transcript WS
                  └───> Screen Share WS
```

**Advantages**:
- Independent reconnection per media type
- Better reliability
- Fault isolation

### Unified Mode

One media WebSocket for all media types:

```
Signaling WS ─────> Media WS (all types)
```

**When to use**:
- Real-time audio+video muxing where sync matters
- Simpler implementation for small projects

## Signature Generation

Both signaling and media handshakes require HMAC-SHA256 signature:

```javascript
// For meetings and webinars: use meeting_uuid
const message = `${clientId},${meetingUuid},${streamId}`;
// For Video SDK: use session_id
const message = `${clientId},${sessionId},${streamId}`;

// Generic approach: use whichever ID is present
const idValue = payload.meeting_uuid || payload.session_id;
const message = `${clientId},${idValue},${streamId}`;
const signature = crypto.createHmac('sha256', clientSecret)
  .update(message)
  .digest('hex');
```

> **Important**: Webinars use `meeting_uuid` (not `webinar_uuid`). Video SDK uses `session_id`.

**Components**:
- `clientId`: OAuth Client ID (General App) or SDK Key (Video SDK App)
- `meetingUuid` / `sessionId`: From webhook payload (`meeting_uuid` for meetings/webinars, `session_id` for Video SDK)
- `streamId`: From webhook payload (`rtms_stream_id`)
- `clientSecret`: OAuth Client Secret (General App) or SDK Secret (Video SDK App)

## Heartbeat Protocol

**CRITICAL**: Both connections require heartbeat responses.

When you receive `msg_type: 12` (Keep Alive Request):

```javascript
// Immediately respond with msg_type: 13
ws.send(JSON.stringify({
  msg_type: 13,
  timestamp: receivedMessage.timestamp
}));
```

**Timeout**:
- Signaling: ~60 seconds without heartbeat response
- Media: ~65 seconds without heartbeat response

**Failure to respond = connection closed!**

## Reconnection

RTMS does **NOT** auto-reconnect. You must implement:

```javascript
ws.on('close', (code, reason) => {
  console.log(`Connection closed: ${code} ${reason}`);
  
  // Implement exponential backoff
  setTimeout(() => {
    reconnect();
  }, retryDelay);
  
  retryDelay = Math.min(retryDelay * 2, 30000);
});
```

**Timeouts**:
| Connection | Reconnection Window |
|------------|---------------------|
| Signaling | 60 seconds |
| Media | 65 seconds |

## Server URL Geo-Routing

Server URLs contain region codes:

| Code | Location |
|------|----------|
| `sjc` | San Jose, California |
| `iad` | Washington DC |
| `sin` | Singapore |
| `fra` | Frankfurt, Germany |
| `syd` | Sydney, Australia |

**Example**: `wss://rtms-sjc1.zoom.us/...`

For production, route to workers in the same region as the Zoom server for lower latency.

## Next Steps

- **[Lifecycle Flow](lifecycle-flow.md)** - Complete webhook-to-streaming sequence
- **[SDK Quickstart](../examples/sdk-quickstart.md)** - SDK handles all this for you
- **[Manual WebSocket](../examples/manual-websocket.md)** - Full protocol implementation
````

</details>
