# アプリのインスタンスコミュニケーション

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/examples/app-communication.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/examples/app-communication.md`

# アプリのインスタンスコミュニケーション

主要なクライアントとミーティングインスタンス間でデータを同期する(Connect() + postMessage() を使用します。

## 概要

Zoom App は 2 つのインスタンスを同時に実行できます。
- **クライアントの主要インスタンス** ( `inMainClient` ) - 設定、ダッシュボード
- **会議インスタンス** ( `inMeeting` ) - ミーティング機能の

利用条件 `connect()` とりあえず `postMessage()` データを渡すために。

## 基本セットアップ

``````text
import zoomSdk from '@zoom/appssdk';

await zoomSdk.config({
  capabilities: ['connect', 'postMessage', 'onConnect', 'onMessage'],
  version: '0.16'
});

// どちらのインスタンスも connect() を呼び出す必要があります。
await zoomSdk.connect();

// 他のインスタンスが接続したときに知る
zoomSdk.addEventListener('onConnect', (event) => {
  console.log('Other instance connected');
});

// メッセージを送信する
await zoomSdk.postMessage({
  payload: JSON.stringify({ type: 'greeting', data: 'Hello from this instance!' })
});

// メッセージを受け取る
zoomSdk.addEventListener('onMessage', (event) => {
  const message = JSON.parse(event.payload);
  console.log('Received:', message.type, message.data);
});
``````

## パターン: 前会議の設定

メインクライアントの設定、ミーティング中に使用してください。

### 主要な顧客のインスタンス

``````text
// inMainClient コンテキストで実行
const config = await zoomSdk.config({
  capabilities: ['connect', 'postMessage', 'onConnect', 'onMessage', 'getRunningContext'],
  version: '0.16'
});

if (config.runningContext === 'inMainClient') {
  await zoomSdk.connect();

  // ユーザは設定を構成します
  const settings = {
    theme: 'dark',
    language: 'en',
    notifications: true
  };

  // ミーティングインスタンスが設定を要求する場合、それらを送信
  zoomSdk.addEventListener('onMessage', async (event) => {
    const msg = JSON.parse(event.payload);
    if (msg.type === 'request-settings') {
      await zoomSdk.postMessage({
        payload: JSON.stringify({ type: 'settings', data: settings })
      });
    }
  });
}
``````

### 会議のインスタンス

``````text
// inMeeting コンテキストで実行
if (config.runningContext === 'inMeeting') {
  await zoomSdk.connect();

  let settings = null;

  zoomSdk.addEventListener('onMessage', (event) => {
    const msg = JSON.parse(event.payload);
    if (msg.type === 'settings') {
      settings = msg.data;
      applySettings(settings);
    }
  });

  // クライアントのメインインスタンスから設定をリクエストする
  zoomSdk.addEventListener('onConnect', async () => {
    await zoomSdk.postMessage({
      payload: JSON.stringify({ type: 'request-settings' })
    });
  });
}
``````

## メッセージプロトコル

一貫性のあるメッセージ形式を定義します。

``````text
// メッセージの種類
const MessageType = {
  REQUEST_SETTINGS: 'request-settings',
  SETTINGS: 'settings',
  STATE_UPDATE: 'state-update',
  ACTION: 'action'
};

// ヘルパーを送る
async function send(type, data = {}) {
  await zoomSdk.postMessage({
    payload: JSON.stringify({ type, data, timestamp: Date.now() })
  });
}

// 受信ハンドラ
zoomSdk.addEventListener('onMessage', (event) => {
  const { type, data } = JSON.parse(event.payload);

  switch (type) {
    case MessageType.REQUEST_SETTINGS:
      send(MessageType.SETTINGS, currentSettings);
      break;
    case MessageType.STATE_UPDATE:
      applyState(data);
      break;
    case MessageType.ACTION:
      handleAction(data);
      break;
  }
});
``````

## 注意事項

- メッセージは JSON 文字列 (文字列を確定/パーセする)
- どちらのインスタンスも呼び出しなければならない `connect()` 独立行政法人
- `onConnect` 他のインスタンスが接続したときに火を発します
- メッセージを1対1にまとめて(参加者全員に放送しない)
- インスタンスが実行されていない場合、メッセージは失われます(キューなし)

## 参考資料

- **クライアント体験**: https://developers.zoom.us/docs/zoom-apps/guides/in-client-experience/

---

<details>
<summary>原文を開く</summary>

````text
# App Instance Communication

Sync data between main client and meeting instances using connect() + postMessage().

## Overview

A Zoom App can run two instances simultaneously:
- **Main client instance** (`inMainClient`) - for settings, dashboards
- **Meeting instance** (`inMeeting`) - for in-meeting features

Use `connect()` and `postMessage()` to pass data between them.

## Basic Setup

```javascript
import zoomSdk from '@zoom/appssdk';

await zoomSdk.config({
  capabilities: ['connect', 'postMessage', 'onConnect', 'onMessage'],
  version: '0.16'
});

// Both instances must call connect()
await zoomSdk.connect();

// Know when the other instance connects
zoomSdk.addEventListener('onConnect', (event) => {
  console.log('Other instance connected');
});

// Send a message
await zoomSdk.postMessage({
  payload: JSON.stringify({ type: 'greeting', data: 'Hello from this instance!' })
});

// Receive messages
zoomSdk.addEventListener('onMessage', (event) => {
  const message = JSON.parse(event.payload);
  console.log('Received:', message.type, message.data);
});
```

## Pattern: Pre-Meeting Settings

Configure settings in the main client, use them during the meeting.

### Main Client Instance

```javascript
// Running in inMainClient context
const config = await zoomSdk.config({
  capabilities: ['connect', 'postMessage', 'onConnect', 'onMessage', 'getRunningContext'],
  version: '0.16'
});

if (config.runningContext === 'inMainClient') {
  await zoomSdk.connect();

  // User configures settings
  const settings = {
    theme: 'dark',
    language: 'en',
    notifications: true
  };

  // When meeting instance asks for settings, send them
  zoomSdk.addEventListener('onMessage', async (event) => {
    const msg = JSON.parse(event.payload);
    if (msg.type === 'request-settings') {
      await zoomSdk.postMessage({
        payload: JSON.stringify({ type: 'settings', data: settings })
      });
    }
  });
}
```

### Meeting Instance

```javascript
// Running in inMeeting context
if (config.runningContext === 'inMeeting') {
  await zoomSdk.connect();

  let settings = null;

  zoomSdk.addEventListener('onMessage', (event) => {
    const msg = JSON.parse(event.payload);
    if (msg.type === 'settings') {
      settings = msg.data;
      applySettings(settings);
    }
  });

  // Request settings from main client instance
  zoomSdk.addEventListener('onConnect', async () => {
    await zoomSdk.postMessage({
      payload: JSON.stringify({ type: 'request-settings' })
    });
  });
}
```

## Message Protocol

Define a consistent message format:

```javascript
// Message types
const MessageType = {
  REQUEST_SETTINGS: 'request-settings',
  SETTINGS: 'settings',
  STATE_UPDATE: 'state-update',
  ACTION: 'action'
};

// Send helper
async function send(type, data = {}) {
  await zoomSdk.postMessage({
    payload: JSON.stringify({ type, data, timestamp: Date.now() })
  });
}

// Receive handler
zoomSdk.addEventListener('onMessage', (event) => {
  const { type, data } = JSON.parse(event.payload);

  switch (type) {
    case MessageType.REQUEST_SETTINGS:
      send(MessageType.SETTINGS, currentSettings);
      break;
    case MessageType.STATE_UPDATE:
      applyState(data);
      break;
    case MessageType.ACTION:
      handleAction(data);
      break;
  }
});
```

## Important Notes

- Messages are JSON strings (must stringify/parse)
- Both instances must call `connect()` independently
- `onConnect` fires when the other instance connects
- Messages are one-to-one (not broadcast to all participants)
- If one instance isn't running, messages are lost (no queue)

## Resources

- **In-client experience**: https://developers.zoom.us/docs/zoom-apps/guides/in-client-experience/
````

</details>
