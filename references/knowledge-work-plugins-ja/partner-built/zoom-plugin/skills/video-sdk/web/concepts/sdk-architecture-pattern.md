# SDK の建築パターン:普遍的な方式

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/web/concepts/sdk-architecture-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/web/concepts/sdk-architecture-pattern.md`

# SDK の建築パターン:普遍的な方式

## 概要

ZoomビデオSDKは、すべての機能に一貫性のあるパターンを追従します。このパターンを理解したら、ANYの機能を実行できます。

## ユニバーサル5ステップパターン

``````text
1. クライアント → クライアント = ZoomVideo.createClient()
2. SDK の初期化 → client.init(言語、依存Asset、オプション) を待ち受けます。
3. セッション → クライアントをお待ちしています。join(トピック、署名、ユーザー名、パスワード)
4. ストリーム → ストリーム = client.getMediaStream() ← AFTER JOINだけ!
5. 機能を使う → await stream.startVideo() + client.on('event', ハンドラ)
``````

## ステップバイステップの故障

### ステップ1:クライアント(シングルトン)を作成する

``````text
import ZoomVideo from '@zoom/videosdk';

// 単一トンクライアントを作成する - 複数の回呼ばれた場合と同じインスタンスを返します
const client = ZoomVideo.createClient();
``````

**主要ポイント:**
- クライアントは **シングルトン** - call `createClient()` の複数の回が同じインスタンスを返す
- SDK全体へのエントリーポイントです。

### ステップ2:SDKの初期化

``````text
await client.init('en-US', 'Global', { 
  patchJsMedia: true,
  // webrtc: true // オプション: HD 用の WebRTC モードを有効にします
});
``````

**パラメーター:**
- `language` : 言語コード(例:「en-US」、'zh-CN')
- `dependentAssets` : 資産のソース ('Global', 'CDN', 'CN', またはカスタムパス)
- `options` : オプション設定

**資産の源:**
- `'Global'` : `https://source.zoom.us/videosdk/{version}/lib/` (デフォルト)
- `'CDN'`: `https://dmogdx0jrul3u.cloudfront.net/videosdk/{version}/lib/`
- `'CN'`: `https://jssdk.zoomus.cn/videosdk/{version}/lib`
- カスタム: 自発的な資産へのフルパス

### ステップ3:セッションに参加する

``````text
await client.join(topic, signature, userName, password);
``````

**パラメーター:**
- `topic` : セッション名(JWT `tpc` 値の一致)
- `signature` : サーバーからのビデオSDK JWT
- `userName` : ユーザ名を表示
- `password` : オプションセッションパスワード

**重要なノート:**
- 初回の参加時にセッションが始まります。
- ホストはJWTで`role=1`のユーザです
- ホストによって設定されたら、すべてのユーザにパスワードが必要です

### ステップ4:ストリーム(CRITICAL TIMING!)を入手

``````text
// 参加後のみお電話にてお問い合わせください。
const stream = client.getMediaStream();
``````

**第一主義:**
``````text
// WRONG - ストリームは未定義です!
const stream = client.getMediaStream();
await client.join(...);

// CORRECT - 参加後にストリームを取得する
await client.join(...);
const stream = client.getMediaStream();
``````

### ステップ5: 機能を使用する + イベントを聴く

``````text
// スタートビデオ
await stream.startVideo();

// オーディオの開始
await stream.startAudio();

// DOM にビデオを添付
const videoElement = await stream.attachVideo(userId, VideoQuality.Video_360P);
container.appendChild(videoElement);

// クリティカル:イベントを聴く
client.on('peer-video-state-change', async (payload) => {
  if (payload.action === 'Start') {
    const element = await stream.attachVideo(payload.userId, VideoQuality.Video_360P);
    container.appendChild(element);
  } else {
    await stream.detachVideo(payload.userId);
  }
});
``````

## 完全な働く例

``````text
import ZoomVideo, { VideoQuality } from '@zoom/videosdk';

// 状態を初期化
let client = null;
let stream = null;

async function initializeSDK() {
  // ステップ1:クライアントを作成する
  client = ZoomVideo.createClient();
  
  // ステップ2:初期化
  await client.init('en-US', 'Global', { patchJsMedia: true });
  
  console.log('SDK initialized');
}

async function joinSession(topic, signature, userName) {
  // ステップ3:セッションに参加する
  await client.join(topic, signature, userName);
  
  // ステップ4:ストリームをゲット(AFTER参加!)
  stream = client.getMediaStream();
  
  // ステップ5:イベントリスナーの設定
  setupEventListeners();
  
  // 自社メディアの立ち上げ
  await stream.startVideo();
  await stream.startAudio();
  
  // レンダリング独自のビデオ
  const currentUser = client.getCurrentUserInfo();
  const myVideoElement = await stream.attachVideo(
    currentUser.userId, 
    VideoQuality.Video_360P
  );
  document.getElementById('my-video').appendChild(myVideoElement);
  
  // 既存の参加者をレンダリングする
  await renderExistingParticipants();
}

function setupEventListeners() {
  // 参加ビデオの変更
  client.on('peer-video-state-change', async (payload) => {
    const { action, userId } = payload;
    if (action === 'Start') {
      const element = await stream.attachVideo(userId, VideoQuality.Video_360P);
      document.getElementById(`video-${userId}`).appendChild(element);
    } else {
      await stream.detachVideo(userId);
    }
  });
  
  // 新規参加者募集
  client.on('user-added', (payload) => {
    console.log('User joined:', payload);
    // 新規ユーザー用のUIコンテナを作成する
  });
  
  // 左の参加者
  client.on('user-removed', (payload) => {
    console.log('User left:', payload);
    // ユーザがUIをクリーンアップ
    stream.detachVideo(payload[0].userId);
  });
  
  // 接続状態
  client.on('connection-change', (payload) => {
    console.log('Connection state:', payload.state);
  });
}

async function renderExistingParticipants() {
  // 参加者全員が読み込まれることを確認するための小さな遅延
  await new Promise(resolve => setTimeout(resolve, 500));
  
  const users = client.getAllUser();
  const currentUserId = client.getCurrentUserInfo().userId;
  
  for (const user of users) {
    if (user.bVideoOn && user.userId !== currentUserId) {
      const element = await stream.attachVideo(user.userId, VideoQuality.Video_360P);
      document.getElementById(`video-${user.userId}`).appendChild(element);
    }
  }
}

async function leaveSession() {
  await client.leave();
  console.log('Left session');
}

// 使い方
initializeSDK().then(() => {
  joinSession('my-session', 'JWT_TOKEN', 'User Name');
});
``````

## 特徴指定パターン

### 映像ビデオ

``````text
// スタート/ストップカメラ
await stream.startVideo();
await stream.stopVideo();

// 添付/ビデオの取り外し
const element = await stream.attachVideo(userId, VideoQuality.Video_360P);
await stream.detachVideo(userId);

// スイッチ カメラ
await stream.switchCamera(deviceId);
``````

### オーディオ

``````text
// オーディオの開始/停止
await stream.startAudio();
await stream.stopAudio();

// Mute/unmute
await stream.muteAudio();
await stream.unmuteAudio();

// スイッチマイク/スピーカー
await stream.switchMicrophone(micId);
await stream.switchSpeaker(speakerId);
``````

### スクリーンシェア

``````text
// 共有を開始
await stream.startShareScreen(canvas);

// 共有を中止する
await stream.stopShareScreen();

// 受取人(event-driven)
client.on('active-share-change', async (payload) => {
  if (payload.state === 'Active') {
    await stream.startShareView(canvas, payload.userId);
  } else {
    await stream.stopShareView();
  }
});
``````

### 機能クライアント

``````text
// チャット
const chatClient = client.getChatClient();
await chatClient.send('Hello!');

// 録画
const recordingClient = client.getRecordingClient();
await recordingClient.startCloudRecording();

// トランスクリプション
const transcriptionClient = client.getLiveTranscriptionClient();
await transcriptionClient.startLiveTranscription();

// コマンド・チャネル
const commandClient = client.getCommandClient();
await commandClient.send(JSON.stringify({ type: 'reaction', emoji: '👍' }));
``````

## エラー処理パターン

``````text
try {
  await client.join(topic, signature, userName, password);
} catch (error) {
  switch (error.type) {
    case 'INVALID_PARAMETERS':
      console.error('Invalid join parameters:', error.reason);
      break;
    case 'INVALID_OPERATION':
      console.error('Duplicate operation:', error.reason);
      break;
    case 'INTERNAL_ERROR':
      console.error('Service unavailable:', error.reason);
      break;
    default:
      console.error('Join failed:', error);
  }
}
``````

## 主要インサイト

1. **ライフサイクルは厳格な** : 作成 → 起動 → 参加 → ストリームの取得
2. **参加後、ストリーム** : なしの呼び出し `getMediaStream()` 前 `join()` 完了
3. **イベント駆動** : 参加者の動画をレンダリングするイベントを聴く
4. **単トンパターン** : クライアントはシングルトンで、ストリームはクライアントから取得されます
5. **すべてを同期** : すべてのSDK操作は非同期で、待機している

## 関連文書

- [シングルトン・ヒエルアーキシー](singleton-hierarchy.md) - 4レベルのナビゲーションガイド
- [ビデオレンダリング](../examples/video-rendering.md) - 添付動画() パターン
- [イベントの処理](../examples/event-handling.md) - 必須イベント

---

**TL;DR** : クライアント → Init → 参加 → ストリーム → 利用 + イベントへのリスニング. ストリームは、参加後にのみ利用できます() 完了.

---

<details>
<summary>原文を開く</summary>

````text
# SDK Architecture Pattern: Universal Formula

## Overview

The Zoom Video SDK for Web follows a consistent pattern for all features. Once you understand this pattern, you can implement ANY feature.

## The Universal 5-Step Pattern

```
1. Create Client    →  client = ZoomVideo.createClient()
2. Initialize SDK   →  await client.init(language, dependentAssets, options)
3. Join Session     →  await client.join(topic, signature, userName, password)
4. Get Stream       →  stream = client.getMediaStream()  ← ONLY AFTER JOIN!
5. Use Features     →  await stream.startVideo() + client.on('event', handler)
```

## Step-by-Step Breakdown

### Step 1: Create Client (Singleton)

```javascript
import ZoomVideo from '@zoom/videosdk';

// Creates a singleton client - returns same instance if called multiple times
const client = ZoomVideo.createClient();
```

**Key Points:**
- The client is a **singleton** - calling `createClient()` multiple times returns the same instance
- This is the entry point for the entire SDK

### Step 2: Initialize SDK

```javascript
await client.init('en-US', 'Global', { 
  patchJsMedia: true,
  // webrtc: true  // Optional: Enable WebRTC mode for HD
});
```

**Parameters:**
- `language`: Language code (e.g., 'en-US', 'zh-CN')
- `dependentAssets`: Asset source ('Global', 'CDN', 'CN', or custom path)
- `options`: Optional settings

**Asset Sources:**
- `'Global'`: `https://source.zoom.us/videosdk/{version}/lib/` (default)
- `'CDN'`: `https://dmogdx0jrul3u.cloudfront.net/videosdk/{version}/lib/`
- `'CN'`: `https://jssdk.zoomus.cn/videosdk/{version}/lib`
- Custom: Full path to self-hosted assets

### Step 3: Join Session

```javascript
await client.join(topic, signature, userName, password);
```

**Parameters:**
- `topic`: Session name (must match JWT `tpc` value)
- `signature`: Video SDK JWT from server
- `userName`: Display name for the user
- `password`: Optional session password

**Important Notes:**
- Session begins when first user joins
- Host is user with `role=1` in JWT
- Password is required for all users if set by host

### Step 4: Get Stream (CRITICAL TIMING!)

```javascript
// ONLY call after join() completes!
const stream = client.getMediaStream();
```

**THE #1 MISTAKE:**
```javascript
// WRONG - stream will be undefined!
const stream = client.getMediaStream();
await client.join(...);

// CORRECT - get stream after join
await client.join(...);
const stream = client.getMediaStream();
```

### Step 5: Use Features + Listen to Events

```javascript
// Start video
await stream.startVideo();

// Start audio
await stream.startAudio();

// Attach video to DOM
const videoElement = await stream.attachVideo(userId, VideoQuality.Video_360P);
container.appendChild(videoElement);

// CRITICAL: Listen for events
client.on('peer-video-state-change', async (payload) => {
  if (payload.action === 'Start') {
    const element = await stream.attachVideo(payload.userId, VideoQuality.Video_360P);
    container.appendChild(element);
  } else {
    await stream.detachVideo(payload.userId);
  }
});
```

## Complete Working Example

```javascript
import ZoomVideo, { VideoQuality } from '@zoom/videosdk';

// Initialize state
let client = null;
let stream = null;

async function initializeSDK() {
  // Step 1: Create client
  client = ZoomVideo.createClient();
  
  // Step 2: Initialize
  await client.init('en-US', 'Global', { patchJsMedia: true });
  
  console.log('SDK initialized');
}

async function joinSession(topic, signature, userName) {
  // Step 3: Join session
  await client.join(topic, signature, userName);
  
  // Step 4: Get stream (AFTER join!)
  stream = client.getMediaStream();
  
  // Step 5: Set up event listeners
  setupEventListeners();
  
  // Start own media
  await stream.startVideo();
  await stream.startAudio();
  
  // Render own video
  const currentUser = client.getCurrentUserInfo();
  const myVideoElement = await stream.attachVideo(
    currentUser.userId, 
    VideoQuality.Video_360P
  );
  document.getElementById('my-video').appendChild(myVideoElement);
  
  // Render existing participants
  await renderExistingParticipants();
}

function setupEventListeners() {
  // Participant video changes
  client.on('peer-video-state-change', async (payload) => {
    const { action, userId } = payload;
    if (action === 'Start') {
      const element = await stream.attachVideo(userId, VideoQuality.Video_360P);
      document.getElementById(`video-${userId}`).appendChild(element);
    } else {
      await stream.detachVideo(userId);
    }
  });
  
  // New participant joined
  client.on('user-added', (payload) => {
    console.log('User joined:', payload);
    // Create UI container for new user
  });
  
  // Participant left
  client.on('user-removed', (payload) => {
    console.log('User left:', payload);
    // Clean up UI for user
    stream.detachVideo(payload[0].userId);
  });
  
  // Connection state
  client.on('connection-change', (payload) => {
    console.log('Connection state:', payload.state);
  });
}

async function renderExistingParticipants() {
  // Small delay to ensure all participants are loaded
  await new Promise(resolve => setTimeout(resolve, 500));
  
  const users = client.getAllUser();
  const currentUserId = client.getCurrentUserInfo().userId;
  
  for (const user of users) {
    if (user.bVideoOn && user.userId !== currentUserId) {
      const element = await stream.attachVideo(user.userId, VideoQuality.Video_360P);
      document.getElementById(`video-${user.userId}`).appendChild(element);
    }
  }
}

async function leaveSession() {
  await client.leave();
  console.log('Left session');
}

// Usage
initializeSDK().then(() => {
  joinSession('my-session', 'JWT_TOKEN', 'User Name');
});
```

## Feature-Specific Patterns

### Video

```javascript
// Start/stop own camera
await stream.startVideo();
await stream.stopVideo();

// Attach/detach video
const element = await stream.attachVideo(userId, VideoQuality.Video_360P);
await stream.detachVideo(userId);

// Switch camera
await stream.switchCamera(deviceId);
```

### Audio

```javascript
// Start/stop audio
await stream.startAudio();
await stream.stopAudio();

// Mute/unmute
await stream.muteAudio();
await stream.unmuteAudio();

// Switch microphone/speaker
await stream.switchMicrophone(micId);
await stream.switchSpeaker(speakerId);
```

### Screen Share

```javascript
// Start sharing
await stream.startShareScreen(canvas);

// Stop sharing
await stream.stopShareScreen();

// Receive share (event-driven)
client.on('active-share-change', async (payload) => {
  if (payload.state === 'Active') {
    await stream.startShareView(canvas, payload.userId);
  } else {
    await stream.stopShareView();
  }
});
```

### Feature Clients

```javascript
// Chat
const chatClient = client.getChatClient();
await chatClient.send('Hello!');

// Recording
const recordingClient = client.getRecordingClient();
await recordingClient.startCloudRecording();

// Transcription
const transcriptionClient = client.getLiveTranscriptionClient();
await transcriptionClient.startLiveTranscription();

// Command channel
const commandClient = client.getCommandClient();
await commandClient.send(JSON.stringify({ type: 'reaction', emoji: '👍' }));
```

## Error Handling Pattern

```javascript
try {
  await client.join(topic, signature, userName, password);
} catch (error) {
  switch (error.type) {
    case 'INVALID_PARAMETERS':
      console.error('Invalid join parameters:', error.reason);
      break;
    case 'INVALID_OPERATION':
      console.error('Duplicate operation:', error.reason);
      break;
    case 'INTERNAL_ERROR':
      console.error('Service unavailable:', error.reason);
      break;
    default:
      console.error('Join failed:', error);
  }
}
```

## Key Insights

1. **Lifecycle is Strict**: Create → Init → Join → Get Stream
2. **Stream After Join**: NEVER call `getMediaStream()` before `join()` completes
3. **Event-Driven**: Listen for events to render participant videos
4. **Singleton Pattern**: Client is a singleton, Stream is obtained from client
5. **Async Everything**: All SDK operations are async, use await

## Related Documentation

- [Singleton Hierarchy](singleton-hierarchy.md) - 4-level navigation guide
- [Video Rendering](../examples/video-rendering.md) - attachVideo() patterns
- [Event Handling](../examples/event-handling.md) - Required events

---

**TL;DR**: Create client → Init → Join → Get stream → Use + listen to events. The stream is ONLY available after join() completes.
````

</details>
