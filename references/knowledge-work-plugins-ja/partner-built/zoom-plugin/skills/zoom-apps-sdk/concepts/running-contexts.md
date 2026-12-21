# コンテキストを実行

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/concepts/running-contexts.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/concepts/running-contexts.md`

# コンテキストを実行

## 概要

Zoomアプリは、Zoomクライアント内の複数の表面で実行できます。 `runningContext` プロパティが返された `config()` では、アプリが現在ロードされている場所を通知します。

``````text
const configResponse = await zoomSdk.config({
  capabilities: ['getMeetingContext', 'getUserContext', ...],
  version: '0.16'
});

console.log(configResponse.runningContext);
// 'inMeeting' | 'inMainClient' | 'inWebinar' | 'inImmersive' | 'inMist. 'inM' | 'inMist. 'inM' | 'inM' | 'inMé...
``````

## すべての実行コンテキスト

| 背景 | 表面を覆う | ミーティング API | ユーザー API | レイヤー API | 補足 |
|---------|---------|-------------|-----------|-------------|-------|
| `inMeeting` | 会議のサイドバー | はい | はい | はい | 最も一般的なコンテキスト |
| `inMainClient` | 主要な顧客パネル | いいえ | はい | いいえ | ホームタブ、会議の実行なし |
| `inWebinar` | ウェビナーサイドバー | はい | はい | はい | ホスト/ペインリストの初期 |
| `inImmersive` | 層フルスクリーン | 限定商品 | はい | はい | runRenderingContext の後 |
| `inCamera` | カメラモード | 限定商品 | はい | カメラのみ | バーチャルカメラオーバーレイ |
| `inCollaborate` | コラボレーションモード | はい | はい | いいえ | 共有状態のコンテキスト |
| `inPhone` | Zoom電話 | いいえ | はい | いいえ | 電話電話電話アプリの表面 |
| `inChat` | チームチャット | いいえ | はい | いいえ | チャットサイドバー |

## コンテキスト固有の行動

### ミーティング(最も多く)

第一次文脈。会議中にアプリがサイドバーパネルとして表示されます。

``````text
if (configResponse.runningContext === 'inMeeting') {
  const meeting = await zoomSdk.getMeetingContext();
  console.log('Meeting ID:', meeting.meetingID);
  console.log('Topic:', meeting.meetingTopic);

  const user = await zoomSdk.getUserContext();
  console.log('Name:', user.screenName);
  console.log('Role:', user.role); // 'host' | 'coHost' | 'attendee' _ 'at' ' ' ' ' ' 's ' 'ホスト'
}
``````

利用可能な:すべてのミーティングAPI、共有、招待状、ブレイクアウトルーム、録画。

### inMainClient

アプリはメインのZoomウィンドウ(ミーティング中にない)で実行されます。ダッシュボード、設定、事前ミーティングの設定に使用されます。

``````text
if (configResponse.runningContext === 'inMainClient') {
  // 利用可能なAPIをミーティングしなくても、getMeetingContext() は失敗します。
  const user = await zoomSdk.getUserContext();
  console.log('Name:', user.screenName);

  // ミーティングインスタンスと後で同期するために connect() を使用できます。
}
``````

**主限界:** 会議のコンテキスト、参加者なし、共有なし

### inWebinar

同様に、インメットだけでなく、ウェビナーにも。当初はホストやパネリストにのみ利用できます。

``````text
if (configResponse.runningContext === 'inWebinar') {
  const user = await zoomSdk.getUserContext();
  // 'host' | 'panelist' | 'attendee' _ 'at's _ "amelist' _ "amelist" の公式通販サイト
  if (user.role === 'attendee') {
    // 来場者限定機能
  }
}
``````

### 没入型 / インカメラ

レイヤー API コンテキスト。アプリはビデオレンダリングを上回っています。

- `inImmersive` : フルスクリーンのカスタムレイアウト(ギャラリービューを置き換える)
- `inCamera` : ユーザーのカメラフィードにオーバーレイ

詳しくは[レイヤー API リファレンス](../references/layers-api.md)を参照してください。

## 複数のインスタンス

Zoomアプリは、次の機能があります。 **2つのインスタンスが同時に実行される** :

1. **クライアントの主要インスタンス** ( `inMainClient` ) - 常に利用可能
2. **会議インスタンス** ( `inMeeting` ) - ユーザーがミーティングでアプリを開くときに作成

### インスタンスコミュニケーション

インスタンス間で同期するために`connect()`と`postMessage()`を使用します。

``````text
// 両方のインスタンスが connect() を呼び出す
await zoomSdk.connect();

// 接続を解除
zoomSdk.addEventListener('onConnect', (event) => {
  console.log('Connected to other instance');
});

// データを他のインスタンスに送信する
await zoomSdk.postMessage({ type: 'settings', data: mySettings });

// 他のインスタンスからデータを受信する
zoomSdk.addEventListener('onMessage', (event) => {
  const { type, data } = JSON.parse(event.payload);
  if (type === 'settings') {
    applySettings(data);
  }
});
``````

**パターン: 前加工の組み立て**

``````text
主要な顧客のインスタンス会議のインスタンス
─────────────────────             ─────────────────
ユーザは設定を構成します --> connect() + listen
状態に保存 --> onConnect 火災
                                  postMessage('getSettings') を投稿します。
のメッセージ('getSettings') -->
postMessage(設定) --> にメッセージ(設定)
                                  会議への設定を適用
``````

## 実行時にコンテキストを検出する

``````text
import zoomSdk from '@zoom/appssdk';

async function init() {
  const config = await zoomSdk.config({
    capabilities: [
      'getMeetingContext', 'getUserContext', 'getRunningContext',
      'connect', 'postMessage', 'onConnect', 'onMessage',
      'shareApp', 'runRenderingContext'
    ],
    version: '0.16'
  });

  switch (config.runningContext) {
    case 'inMeeting':
    case 'inWebinar':
      initMeetingUI();
      break;
    case 'inMainClient':
      initDashboardUI();
      break;
    case 'inImmersive':
    case 'inCamera':
      initLayersUI();
      break;
    default:
      initFallbackUI();
  }
}
``````

## API の可用性の確認

すべての API がすべてのコンテキストで利用できません。`getSupportedJsApis()` を使用して、次の情報を確認してください。

``````text
const { supportedApis } = await zoomSdk.getSupportedJsApis();

if (supportedApis.includes('authorize')) {
  // クライアント OAuth が使用可能
  showAuthButton();
}

if (supportedApis.includes('runRenderingContext')) {
  // レイヤー API が使用可能
  showLayersButton();
}
``````

チェックも `configResponse.unsupportedApis` アフター `config()` クライアントバージョンでは、リクエストされたが利用できなかった機能のため。

## 参考資料

- **コンテキストの実行 docs**: https://developers.zoom.us/docs/zoom-apps/guides/in-client-experience/
- **インスタンス通信**: https://developers.zoom.us/docs/zoom-apps/guides/collaborate-mode/

---

<details>
<summary>原文を開く</summary>

````text
# Running Contexts

## Overview

A Zoom App can run in multiple surfaces within the Zoom client. The `runningContext` property returned by `config()` tells you where your app is currently loaded.

```javascript
const configResponse = await zoomSdk.config({
  capabilities: ['getMeetingContext', 'getUserContext', ...],
  version: '0.16'
});

console.log(configResponse.runningContext);
// 'inMeeting' | 'inMainClient' | 'inWebinar' | 'inImmersive' | ...
```

## All Running Contexts

| Context | Surface | Meeting APIs | User APIs | Layers APIs | Notes |
|---------|---------|-------------|-----------|-------------|-------|
| `inMeeting` | Meeting sidebar | Yes | Yes | Yes | Most common context |
| `inMainClient` | Main client panel | No | Yes | No | Home tab, no meeting running |
| `inWebinar` | Webinar sidebar | Yes | Yes | Yes | Host/panelist initially |
| `inImmersive` | Layers full-screen | Limited | Yes | Yes | After runRenderingContext |
| `inCamera` | Camera mode | Limited | Yes | Camera only | Virtual camera overlay |
| `inCollaborate` | Collaborate mode | Yes | Yes | No | Shared state context |
| `inPhone` | Zoom Phone | No | Yes | No | Phone call app surface |
| `inChat` | Team Chat | No | Yes | No | Chat sidebar |

## Context-Specific Behavior

### inMeeting (Most Common)

The primary context. Your app appears as a sidebar panel during a meeting.

```javascript
if (configResponse.runningContext === 'inMeeting') {
  const meeting = await zoomSdk.getMeetingContext();
  console.log('Meeting ID:', meeting.meetingID);
  console.log('Topic:', meeting.meetingTopic);

  const user = await zoomSdk.getUserContext();
  console.log('Name:', user.screenName);
  console.log('Role:', user.role); // 'host' | 'coHost' | 'attendee'
}
```

Available: All meeting APIs, sharing, invitations, breakout rooms, recording.

### inMainClient

Your app runs in the main Zoom window (not during a meeting). Used for dashboards, settings, pre-meeting setup.

```javascript
if (configResponse.runningContext === 'inMainClient') {
  // NO meeting APIs available - getMeetingContext() will fail
  const user = await zoomSdk.getUserContext();
  console.log('Name:', user.screenName);

  // Can still use connect() to sync with meeting instance later
}
```

**Key limitation:** No meeting context, no participants, no sharing.

### inWebinar

Similar to inMeeting but for webinars. Initially only available to host and panelists.

```javascript
if (configResponse.runningContext === 'inWebinar') {
  const user = await zoomSdk.getUserContext();
  // role: 'host' | 'panelist' | 'attendee'
  if (user.role === 'attendee') {
    // Limited functionality for attendees
  }
}
```

### inImmersive / inCamera

Layers API contexts. Your app has taken over the video rendering.

- `inImmersive`: Full-screen custom layout (replaces gallery view)
- `inCamera`: Overlay on user's camera feed

See [Layers API Reference](../references/layers-api.md) for details.

## Multiple Instances

A Zoom App can have **two instances running simultaneously**:

1. **Main client instance** (`inMainClient`) - Always available
2. **Meeting instance** (`inMeeting`) - Created when user opens app in meeting

### Instance Communication

Use `connect()` and `postMessage()` to sync between instances:

```javascript
// Both instances call connect()
await zoomSdk.connect();

// Listen for connection
zoomSdk.addEventListener('onConnect', (event) => {
  console.log('Connected to other instance');
});

// Send data to other instance
await zoomSdk.postMessage({ type: 'settings', data: mySettings });

// Receive data from other instance
zoomSdk.addEventListener('onMessage', (event) => {
  const { type, data } = JSON.parse(event.payload);
  if (type === 'settings') {
    applySettings(data);
  }
});
```

**Pattern: Pre-Meeting Setup**

```
Main Client Instance              Meeting Instance
─────────────────────             ─────────────────
User configures settings    -->   connect() + listen
Store in state              -->   onConnect fires
                                  postMessage('getSettings')
onMessage('getSettings')    -->
postMessage(settings)       -->   onMessage(settings)
                                  Apply settings to meeting
```

## Detecting Context at Runtime

```javascript
import zoomSdk from '@zoom/appssdk';

async function init() {
  const config = await zoomSdk.config({
    capabilities: [
      'getMeetingContext', 'getUserContext', 'getRunningContext',
      'connect', 'postMessage', 'onConnect', 'onMessage',
      'shareApp', 'runRenderingContext'
    ],
    version: '0.16'
  });

  switch (config.runningContext) {
    case 'inMeeting':
    case 'inWebinar':
      initMeetingUI();
      break;
    case 'inMainClient':
      initDashboardUI();
      break;
    case 'inImmersive':
    case 'inCamera':
      initLayersUI();
      break;
    default:
      initFallbackUI();
  }
}
```

## Checking API Availability

Not all APIs are available in all contexts. Use `getSupportedJsApis()` to check:

```javascript
const { supportedApis } = await zoomSdk.getSupportedJsApis();

if (supportedApis.includes('authorize')) {
  // In-Client OAuth is available
  showAuthButton();
}

if (supportedApis.includes('runRenderingContext')) {
  // Layers API is available
  showLayersButton();
}
```

Also check `configResponse.unsupportedApis` after `config()` for capabilities that were requested but not available in the current client version.

## Resources

- **Running contexts docs**: https://developers.zoom.us/docs/zoom-apps/guides/in-client-experience/
- **Instance communication**: https://developers.zoom.us/docs/zoom-apps/guides/collaborate-mode/
````

</details>
