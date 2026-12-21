# コラボレーションモード

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/examples/collaborate-mode.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/examples/collaborate-mode.md`

# コラボレーションモード

ミーティング参加者全員にリアルタイム共有アプリの状態を把握

## 概要

連携モードにより、Zoom Apps 用の Google Docs のように、参加者がアプリ体験を同時に共有できます。1 人のユーザーが変更を行った場合、参加者全員がリアルタイムで確認します。

## 協調モードの開始

``````text
import zoomSdk from '@zoom/appssdk';

await zoomSdk.config({
  capabilities: [
    'startCollaborate', 'onCollaborateChange',
    'connect', 'postMessage', 'onConnect', 'onMessage',
    'getMeetingUUID'
  ],
  version: '0.16'
});

// ホストはコラボレーションモードを開始します
await zoomSdk.startCollaborate({
  shareScreen: true  // また、アプリ画面を共有する
});

// コラボレーション状態の変更を聴く
zoomSdk.addEventListener('onCollaborateChange', (event) => {
  console.log('Collaborate state changed:', event);
});
``````

## 状態の同期パターン

### パターン1:サーバーリレー(Socket.io)

バックエンドを持つアプリに最適です。サーバーは真実のソースです。

``````text
// フロントエンド
const socket = io('https://your-server.com');
const meetingUUID = await zoomSdk.getMeetingUUID();

socket.emit('join-room', { roomId: meetingUUID.meetingUUID });

// ステート変更の送信
function updateState(key, value) {
  socket.emit('state-update', { key, value });
}

// 状態の変化を受け取ります
socket.on('state-update', ({ key, value }) => {
  applyStateChange(key, value);
});
``````

### パターン2:SDKメッセージの渡る

サーバ不要。直接ピアメッセージング `connect()` + `postMessage()` .

``````text
// 参加者全員がつながる
await zoomSdk.connect();

zoomSdk.addEventListener('onConnect', () => {
  console.log('Connected to other instances');
});

// 接続されたすべてのインスタンスにステートを送信します
async function broadcastState(state) {
  await zoomSdk.postMessage({
    payload: JSON.stringify({ type: 'state-sync', data: state })
  });
}

// 他のインスタンスからステートを受け取る
zoomSdk.addEventListener('onMessage', (event) => {
  const message = JSON.parse(event.payload);
  if (message.type === 'state-sync') {
    applyState(message.data);
  }
});
``````

### パターン3:CRDT(Y.js)

共同編集(テキスト、ホワイトボード)に最適。 無料の解像度。

``````text
import * as Y from 'yjs';
import { WebrtcProvider } from 'y-webrtc';

// UUID会議室名でミーティングを
const meetingUUID = await zoomSdk.getMeetingUUID();

const ydoc = new Y.Doc();
const provider = new WebrtcProvider(meetingUUID.meetingUUID, ydoc, {
  signaling: ['wss://your-signaling-server.com']
});

// 共有状態はCRDTによって自動的に同期します
const sharedMap = ydoc.getMap('app-state');

// 更新状態(すべてのピアに自動的に同期)
sharedMap.set('counter', (sharedMap.get('counter') || 0) + 1);

// 変更を観察する
sharedMap.observe((event) => {
  event.keysChanged.forEach((key) => {
    console.log(`${key} changed to:`, sharedMap.get(key));
  });
});
``````

**注意:** テキストエディタのサンプルアプリは、公開Y.jsのシグナル伝達サーバーを使用します。制作のために、独自のシグナル伝達サーバーをホストします。

## 例: 共有カウンター

``````text
import zoomSdk from '@zoom/appssdk';

let count = 0;

async function init() {
  await zoomSdk.config({
    capabilities: ['connect', 'postMessage', 'onConnect', 'onMessage'],
    version: '0.16'
  });

  await zoomSdk.connect();

  zoomSdk.addEventListener('onMessage', (event) => {
    const msg = JSON.parse(event.payload);
    if (msg.type === 'count-update') {
      count = msg.count;
      render();
    }
  });

  render();
}

async function increment() {
  count++;
  render();
  await zoomSdk.postMessage({
    payload: JSON.stringify({ type: 'count-update', count })
  });
}

function render() {
  document.getElementById('counter').textContent = count;
}
``````

## ルーム識別子としてUUID会議

ステート同期のためのユニークなルームIDを取得するには、 `getMeetingUUID()` を使用します。

``````text
const { meetingUUID } = await zoomSdk.getMeetingUUID();
// ソケット.io ルーム、Y.js の文書名、Redis キー等として使用して下さい。
``````

UUIDは、会議インスタンスごとにユニークで、参加者全員に一貫性があります。

## 参考資料

- **ドキュメントの連携**: https://developers.zoom.us/docs/zoom-apps/guides/collaborate-mode/
- **サンプルアプリ**: https://github.com/zoom/zoomapps-texteditor-vuejs

---

<details>
<summary>原文を開く</summary>

````text
# Collaborate Mode

Real-time shared app state across all meeting participants.

## Overview

Collaborate mode lets participants share an app experience simultaneously - like Google Docs for Zoom Apps. When one user makes a change, all participants see it in real time.

## Starting Collaborate Mode

```javascript
import zoomSdk from '@zoom/appssdk';

await zoomSdk.config({
  capabilities: [
    'startCollaborate', 'onCollaborateChange',
    'connect', 'postMessage', 'onConnect', 'onMessage',
    'getMeetingUUID'
  ],
  version: '0.16'
});

// Host starts collaborate mode
await zoomSdk.startCollaborate({
  shareScreen: true  // Also share the app screen
});

// Listen for collaborate state changes
zoomSdk.addEventListener('onCollaborateChange', (event) => {
  console.log('Collaborate state changed:', event);
});
```

## State Synchronization Patterns

### Pattern 1: Server Relay (Socket.io)

Best for apps with a backend. Server is the source of truth.

```javascript
// Frontend
const socket = io('https://your-server.com');
const meetingUUID = await zoomSdk.getMeetingUUID();

socket.emit('join-room', { roomId: meetingUUID.meetingUUID });

// Send state changes
function updateState(key, value) {
  socket.emit('state-update', { key, value });
}

// Receive state changes
socket.on('state-update', ({ key, value }) => {
  applyStateChange(key, value);
});
```

### Pattern 2: SDK Message Passing

No server needed. Direct peer messaging via `connect()` + `postMessage()`.

```javascript
// All participants connect
await zoomSdk.connect();

zoomSdk.addEventListener('onConnect', () => {
  console.log('Connected to other instances');
});

// Send state to all connected instances
async function broadcastState(state) {
  await zoomSdk.postMessage({
    payload: JSON.stringify({ type: 'state-sync', data: state })
  });
}

// Receive state from other instances
zoomSdk.addEventListener('onMessage', (event) => {
  const message = JSON.parse(event.payload);
  if (message.type === 'state-sync') {
    applyState(message.data);
  }
});
```

### Pattern 3: CRDT (Y.js)

Best for collaborative editing (text, whiteboards). Conflict-free resolution.

```javascript
import * as Y from 'yjs';
import { WebrtcProvider } from 'y-webrtc';

// Use meeting UUID as room name
const meetingUUID = await zoomSdk.getMeetingUUID();

const ydoc = new Y.Doc();
const provider = new WebrtcProvider(meetingUUID.meetingUUID, ydoc, {
  signaling: ['wss://your-signaling-server.com']
});

// Shared state automatically syncs via CRDT
const sharedMap = ydoc.getMap('app-state');

// Update state (syncs to all peers automatically)
sharedMap.set('counter', (sharedMap.get('counter') || 0) + 1);

// Observe changes
sharedMap.observe((event) => {
  event.keysChanged.forEach((key) => {
    console.log(`${key} changed to:`, sharedMap.get(key));
  });
});
```

**Note:** The texteditor sample app uses public Y.js signaling servers. For production, host your own signaling server.

## Example: Shared Counter

```javascript
import zoomSdk from '@zoom/appssdk';

let count = 0;

async function init() {
  await zoomSdk.config({
    capabilities: ['connect', 'postMessage', 'onConnect', 'onMessage'],
    version: '0.16'
  });

  await zoomSdk.connect();

  zoomSdk.addEventListener('onMessage', (event) => {
    const msg = JSON.parse(event.payload);
    if (msg.type === 'count-update') {
      count = msg.count;
      render();
    }
  });

  render();
}

async function increment() {
  count++;
  render();
  await zoomSdk.postMessage({
    payload: JSON.stringify({ type: 'count-update', count })
  });
}

function render() {
  document.getElementById('counter').textContent = count;
}
```

## Meeting UUID as Room Identifier

Use `getMeetingUUID()` to get a unique room ID for state synchronization:

```javascript
const { meetingUUID } = await zoomSdk.getMeetingUUID();
// Use as Socket.io room, Y.js document name, Redis key, etc.
```

This UUID is unique per meeting instance and consistent across all participants.

## Resources

- **Collaborate docs**: https://developers.zoom.us/docs/zoom-apps/guides/collaborate-mode/
- **Sample app**: https://github.com/zoom/zoomapps-texteditor-vuejs
````

</details>
