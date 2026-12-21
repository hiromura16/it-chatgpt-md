# コラボレーションアプリ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/collaborative-apps.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/collaborative-apps.md`

# コラボレーションアプリ

ミーティング参加者の共有体験をリアルタイムに構築します。

## 概要

連携Zoomアプリは、複数の参加者が同じ共有状態と同時にやり取りすることができます。Google Docs for Zoom会議。例:共有ホワイトボード、投票、テキストエディタ、ダッシュボード。

## 必要なスキル

- **zoom-apps-sdk** (コラボレーションモード、アプリ通信) - 第一次
- **oauth(オウス)** - 認証

## 同期パターン

| パターン | テクノロジー | 最もよいのための | 複雑さ |
|---------|-----------|----------|------------|
| **SDK のメッセージング** | 接続() + 投稿メッセージ() | シンプルな状態(カウンター、トグル) | 低いです |
| **サーバー リレー** | ソケット・オオオ/WebSocket | Polls, games, dashboards | メディス |
| **CRDT 同期** | Y.js + WebRTC の使い方 | テキストエディタ、ホワイトボード | グレード |

### パターン1:SDKのメッセージング(最も簡単な)

ステート同期に必要なサーバーは不要:

``````text
await zoomSdk.connect();

// ステート変更を送信します
await zoomSdk.postMessage({
  payload: JSON.stringify({ type: 'vote', option: 'A' })
});

// 状態の変化を受け取ります
zoomSdk.addEventListener('onMessage', (event) => {
  const data = JSON.parse(event.payload);
  applyChange(data);
});
``````

### パターン2:サーバーのリレー

あなたのバックエンドは真実のソースです:

``````text
const socket = io('https://your-server.com');
const { meetingUUID } = await zoomSdk.getMeetingUUID();
socket.emit('join', { room: meetingUUID });

socket.on('state-update', (state) => renderApp(state));
socket.emit('action', { type: 'vote', option: 'A' });
``````

### パターン3:CRDT(コンフリクトフリー)

同時編集(テキスト、図面)に最適

``````text
import * as Y from 'yjs';
import { WebrtcProvider } from 'y-webrtc';

const { meetingUUID } = await zoomSdk.getMeetingUUID();
const ydoc = new Y.Doc();
const provider = new WebrtcProvider(meetingUUID, ydoc);
// CRDT 経由で自動的に同期を変更
``````

## 会議室IDとしてUUIDを会議

状態の同期のための部屋識別子として `getMeetingUUID()` を使用します。

``````text
const { meetingUUID } = await zoomSdk.getMeetingUUID();
// 同じUIDは、同じミーティング/ルームのすべての参加者に
// 異なるUIDのブレイクアウトルーム
``````

## ガイド

- [モード例のコラベート](../../zoom-apps-sdk/examples/collaborate-mode.md) - 完全な実装
- [アプリ通信](../../zoom-apps-sdk/examples/app-communication.md) - インスタンスメッセージング
- [ブレイクアウトルーム](../../zoom-apps-sdk/examples/breakout-rooms.md) - クロスルーム状態の同期
- **サンプルアプリ**: https://github.com/zoom/zoomapps-texteditor-vuejs

## スキルチェーン

``````text
zoom-apps-sdk (コラボレーション+コミュニケーション) --> oauth(認可)
``````

---

<details>
<summary>原文を開く</summary>

````text
# Collaborative Apps

Build real-time shared experiences across meeting participants.

## Overview

Collaborative Zoom Apps let multiple participants interact with the same shared state simultaneously - like Google Docs for Zoom meetings. Examples: shared whiteboards, polls, text editors, dashboards.

## Skills Needed

- **zoom-apps-sdk** (Collaborate Mode, App Communication) - Primary
- **oauth** - Authentication

## Synchronization Patterns

| Pattern | Technology | Best For | Complexity |
|---------|-----------|----------|------------|
| **SDK messaging** | connect() + postMessage() | Simple state (counters, toggles) | Low |
| **Server relay** | Socket.io / WebSocket | Polls, games, dashboards | Medium |
| **CRDT sync** | Y.js + WebRTC | Text editors, whiteboards | High |

### Pattern 1: SDK Messaging (Simplest)

No server needed for state sync:

```javascript
await zoomSdk.connect();

// Send state change
await zoomSdk.postMessage({
  payload: JSON.stringify({ type: 'vote', option: 'A' })
});

// Receive state changes
zoomSdk.addEventListener('onMessage', (event) => {
  const data = JSON.parse(event.payload);
  applyChange(data);
});
```

### Pattern 2: Server Relay

Your backend is the source of truth:

```javascript
const socket = io('https://your-server.com');
const { meetingUUID } = await zoomSdk.getMeetingUUID();
socket.emit('join', { room: meetingUUID });

socket.on('state-update', (state) => renderApp(state));
socket.emit('action', { type: 'vote', option: 'A' });
```

### Pattern 3: CRDT (Conflict-Free)

Best for concurrent editing (text, drawings):

```javascript
import * as Y from 'yjs';
import { WebrtcProvider } from 'y-webrtc';

const { meetingUUID } = await zoomSdk.getMeetingUUID();
const ydoc = new Y.Doc();
const provider = new WebrtcProvider(meetingUUID, ydoc);
// Changes sync automatically via CRDT
```

## Meeting UUID as Room ID

Use `getMeetingUUID()` as the room identifier for state synchronization:

```javascript
const { meetingUUID } = await zoomSdk.getMeetingUUID();
// Same UUID for all participants in the same meeting/room
// Different UUID in breakout rooms
```

## Detailed Guides

- **[Collaborate Mode Example](../../zoom-apps-sdk/examples/collaborate-mode.md)** - Complete implementation
- **[App Communication](../../zoom-apps-sdk/examples/app-communication.md)** - Instance messaging
- **[Breakout Rooms](../../zoom-apps-sdk/examples/breakout-rooms.md)** - Cross-room state sync
- **Sample app**: https://github.com/zoom/zoomapps-texteditor-vuejs

## Skill Chain

```
zoom-apps-sdk (Collaborate + Communication)  -->  oauth (authorization)
```
````

</details>
