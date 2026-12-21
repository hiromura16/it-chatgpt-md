# ZoomアプリSDK - イベントの参照

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/references/events.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/references/events.md`

# ZoomアプリSDK - イベントの参照

ミーティング、ユーザー、アプリの状態の変更に対応するイベントを購読します。

**IMPORTANT** : イベントリスナーのAFTERを成功させる `zoomSdk.config()` 呼び出しを登録します。イベントは`capabilities`配列にリストする必要があります。

## イベントへのサブスクライブ

``````text
import zoomSdk from '@zoom/appssdk';

await zoomSdk.config({
  capabilities: ['onMeeting', 'onParticipantChange', 'onAuthorized', ...],
  version: '0.16'
});

zoomSdk.addEventListener('onMeeting', (event) => {
  console.log('Meeting event:', event);
});
``````

## 会議イベント

### onMeeting

ライフサイクルの推移(スタート、終了など)

``````text
zoomSdk.addEventListener('onMeeting', (event) => {
  // 'started' _ 'ended' _ 'ended' _ 'Started' _ 'Started' _ 'uned' _ 'nended' _ 'n's _ 'n's 'n' ' の 'n' ' が、'n'n' は、'n'n' は、'n'n'n'n'n' は、'n'n'n'n' は、'n
});
``````

### onParticipantChange

参加または退会

``````text
zoomSdk.addEventListener('onParticipantChange', (event) => {
  const { participants, action } = event;
  // アクション:'join' | 'leave'
  // 参加者: [{参加者ID, ScreenName, role]
});
``````

### onActiveSpeakerChange

アクティブスピーカーの変更。

``````text
zoomSdk.addEventListener('onActiveSpeakerChange', (event) => {
  const { participantId, screenName } = event;
});
``````

### onBreakoutRoomChange

ブレイクアウトルーム間でのユーザー移動

``````text
zoomSdk.addEventListener('onBreakoutRoomChange', (event) => {
  // 新規客室のUIDと状態をリフェッチする
});
``````

## ユーザイベント

### onMyUserContextChange

ユーザーのコンテキストの変更(ルール、名前、ミュート状態など)

``````text
zoomSdk.addEventListener('onMyUserContextChange', (event) => {
  const { role, screenName } = event;
});
``````

### onMyMediaChange

現在のユーザーの音声/ビデオの状態が変更されます。

``````text
zoomSdk.addEventListener('onMyMediaChange', (event) => {
  const { audio, video } = event;
  // 音声: { ミュート: true/false
  // 映像: { start: true/false
});
``````

## イベント情報

### onShareApp

アプリ共有ステータス変更

``````text
zoomSdk.addEventListener('onShareApp', (event) => {
  const { isShared } = event;
});
``````

### onAppPopout

アプリはウィンドウを分離したり、画面を別の状態にしたりするポップアップアウトします。

``````text
zoomSdk.addEventListener('onAppPopout', (event) => {
  const { isPopout } = event;
});
``````

### onRunningContextChange

コンテキストの変更を実行(例、メインクライアントのミーティングが始まります)。

``````text
zoomSdk.addEventListener('onRunningContextChange', (event) => {
  const { runningContext } = event;
});
``````

## 認定イベント

### onAuthorized

クライアント権限が完成しました。

``````text
zoomSdk.addEventListener('onAuthorized', (event) => {
  const { code, state } = event;
  // トークン交換のバックエンドにコードを送信
});
``````

## コミュニケーションイベント

### onConnect

別のアプリインスタンスが接続されています。

``````text
zoomSdk.addEventListener('onConnect', (event) => {
  console.log('Other instance connected');
});
``````

### onMessage

接続されたインスタンスから受信したメッセージ。

``````text
zoomSdk.addEventListener('onMessage', (event) => {
  const data = JSON.parse(event.payload);
});
``````

## コラボレーションイベント

### onCollaborateChange

モードの状態の変更をコラベートします。

``````text
zoomSdk.addEventListener('onCollaborateChange', (event) => {
  console.log('Collaborate state:', event);
});
``````

## レイヤーイベント

### onRenderedAppOpened

没入型/カメラレンダリングのコンテキストが開きます。

``````text
zoomSdk.addEventListener('onRenderedAppOpened', (event) => {
  console.log('Rendering context ready');
});
``````

## 反応イベント

### onReaction

参加者は反応を送信します。

``````text
zoomSdk.addEventListener('onReaction', (event) => {
  const { participantId, reaction } = event;
});
``````

## リスナーの削除

``````text
const handler = (event) => { ... };
zoomSdk.addEventListener('onMeeting', handler);

// 後で、それを削除します
zoomSdk.removeEventListener('onMeeting', handler);
``````

## 参考資料

- **イベントの参照**: https://appssdk.zoom.us/

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Apps SDK - Events Reference

Subscribe to events to respond to meeting, user, and app state changes.

**IMPORTANT**: Register event listeners AFTER successful `zoomSdk.config()` call. Events must be listed in the `capabilities` array.

## Subscribing to Events

```javascript
import zoomSdk from '@zoom/appssdk';

await zoomSdk.config({
  capabilities: ['onMeeting', 'onParticipantChange', 'onAuthorized', ...],
  version: '0.16'
});

zoomSdk.addEventListener('onMeeting', (event) => {
  console.log('Meeting event:', event);
});
```

## Meeting Events

### onMeeting

Meeting lifecycle changes (start, end, etc.).

```javascript
zoomSdk.addEventListener('onMeeting', (event) => {
  // event: { action: 'started' | 'ended' | ... }
});
```

### onParticipantChange

Participants join or leave.

```javascript
zoomSdk.addEventListener('onParticipantChange', (event) => {
  const { participants, action } = event;
  // action: 'join' | 'leave'
  // participants: [{ participantId, screenName, role }]
});
```

### onActiveSpeakerChange

Active speaker changes.

```javascript
zoomSdk.addEventListener('onActiveSpeakerChange', (event) => {
  const { participantId, screenName } = event;
});
```

### onBreakoutRoomChange

User moves between breakout rooms.

```javascript
zoomSdk.addEventListener('onBreakoutRoomChange', (event) => {
  // Re-fetch meeting UUID and state for new room
});
```

## User Events

### onMyUserContextChange

Current user's context changes (role, name, mute status, etc.).

```javascript
zoomSdk.addEventListener('onMyUserContextChange', (event) => {
  const { role, screenName } = event;
});
```

### onMyMediaChange

Current user's audio/video status changes.

```javascript
zoomSdk.addEventListener('onMyMediaChange', (event) => {
  const { audio, video } = event;
  // audio: { muted: true/false }
  // video: { started: true/false }
});
```

## App Events

### onShareApp

App sharing status changes.

```javascript
zoomSdk.addEventListener('onShareApp', (event) => {
  const { isShared } = event;
});
```

### onAppPopout

App popped out to separate window or back.

```javascript
zoomSdk.addEventListener('onAppPopout', (event) => {
  const { isPopout } = event;
});
```

### onRunningContextChange

Running context changes (e.g., meeting starts while in main client).

```javascript
zoomSdk.addEventListener('onRunningContextChange', (event) => {
  const { runningContext } = event;
});
```

## Authorization Events

### onAuthorized

In-Client OAuth authorization completed.

```javascript
zoomSdk.addEventListener('onAuthorized', (event) => {
  const { code, state } = event;
  // Send code to backend for token exchange
});
```

## Communication Events

### onConnect

Another app instance connected.

```javascript
zoomSdk.addEventListener('onConnect', (event) => {
  console.log('Other instance connected');
});
```

### onMessage

Message received from connected instance.

```javascript
zoomSdk.addEventListener('onMessage', (event) => {
  const data = JSON.parse(event.payload);
});
```

## Collaborate Events

### onCollaborateChange

Collaborate mode state changes.

```javascript
zoomSdk.addEventListener('onCollaborateChange', (event) => {
  console.log('Collaborate state:', event);
});
```

## Layers Events

### onRenderedAppOpened

Immersive/camera rendering context opened.

```javascript
zoomSdk.addEventListener('onRenderedAppOpened', (event) => {
  console.log('Rendering context ready');
});
```

## Reaction Events

### onReaction

Participant sends a reaction.

```javascript
zoomSdk.addEventListener('onReaction', (event) => {
  const { participantId, reaction } = event;
});
```

## Removing Listeners

```javascript
const handler = (event) => { ... };
zoomSdk.addEventListener('onMeeting', handler);

// Later, remove it
zoomSdk.removeEventListener('onMeeting', handler);
```

## Resources

- **Events reference**: https://appssdk.zoom.us/
````

</details>
