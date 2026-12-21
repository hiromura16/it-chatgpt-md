# ZoomアプリSDK - APIリファレンス

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/references/apis.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/references/apis.md`

# ZoomアプリSDK - APIリファレンス

カテゴリ別に編成されたすべての@zoom/appsdkメソッドの完全な参照。

## 初期化

### config(options) の設定

**まずは、** SDK の初期化と、機能の宣言

``````text
const configResponse = await zoomSdk.config({
  capabilities: ['getMeetingContext', 'shareApp', ...],
  version: '0.16'
});
// 返し:{ runContext, clientVersion, unsupportedApis }
``````

### 支援JsApis()

現在のクライアントで利用可能な API をチェックします。

``````text
const { supportedApis } = await zoomSdk.getSupportedJsApis();
// 返答: 'getMeetingContext', 'shareApp', ...
``````

## コンテキスト API

### getMeetingContext() の処理

``````text
const context = await zoomSdk.getMeetingContext();
// 会議ID、会議トピック、会議統計
``````

### getUserContext() の

``````text
const user = await zoomSdk.getUserContext();
// 画面名、ロール、参加者ID、ステータス
// 'host' | 'coHost' | 'attendee' | 'panelist' _ 'panelist' _ 'coHost' _ 'atendee' _ "panelist' _ "panelist' _ "panelist" _ "amelist' _ " ' の公式ブログ
// ステータス:「承認」 | 「認証済み」 | 「認証なし」 | 「認証なし」
``````

### getRunningContext() の読み込み

``````text
const { context } = await zoomSdk.getRunningContext();
// 'inMeeting' | 'inMainClient' | 'inWebinar' | 'inImmersive' | 'inMist. 'inM' | 'inMist. 'inM' | 'inM' | 'inMé...
``````

### ゲッメットUID()

``````text
const { meetingUUID } = await zoomSdk.getMeetingUUID();
``````

### ゲメット・ジョイン・ウル()

``````text
const { joinUrl } = await zoomSdk.getMeetingJoinUrl();
``````

### 参加申し込み

``````text
const { participants } = await zoomSdk.getMeetingParticipants();
// 参加申込者ID、参加者UID、画面名、ロール
``````

### getRecordingContext() の検索結果

``````text
const recording = await zoomSdk.getRecordingContext();
// クラウド録画状況、ローカル録画状況
``````

## 認証 API

### authorize(options) ディレクティブ

トリガー入力 OAuth (ブラウザーリダイレクトなし)

``````text
await zoomSdk.authorize({ codeChallenge: '...', state: '...' });
// onAuthorized イベントは { コード、state } で消火します。
``````

### プロンプトAuthorize()

ユーザ/認証されたユーザを承認する

``````text
await zoomSdk.promptAuthorize();
``````

## ミーティングアクション API

### シェアアプリ()

``````text
await zoomSdk.shareApp();
``````

### sendApp招待(オプション)

``````text
await zoomSdk.sendAppInvitation({ participantUUIDs: ['uuid1'], action: 'open' });
``````

### sendApp招待参加者()

``````text
await zoomSdk.sendAppInvitationToAllParticipants();
``````

### sendApp招待ToMeetingOwner()

``````text
await zoomSdk.sendAppInvitationToMeetingOwner();
``````

### showApp招待ダイアログ()

``````text
await zoomSdk.showAppInvitationDialog();
``````

## UI API の

### 拡張アプリ(オプション)

``````text
await zoomSdk.expandApp({ action: 'expand' }); // または'collapse'
``````

### openUrl(オプション)

``````text
await zoomSdk.openUrl({ url: 'https://example.com' });
``````

### showNotification(オプション)

``````text
await zoomSdk.showNotification({ title: 'Alert', message: 'Something happened!', type: 'info' });
``````

## メディア API

### リストカメラ()

``````text
const { cameras } = await zoomSdk.listCameras();
``````

### setVirtualBackground(オプション)

``````text
await zoomSdk.setVirtualBackground({ imageData: 'base64-data' });
``````

### removeVirtualBackground() を削除します。

``````text
await zoomSdk.removeVirtualBackground();
``````

### setVideoMirrorEffect(オプション)

``````text
await zoomSdk.setVideoMirrorEffect({ mirrorMyVideo: true });
``````

### allowParticipantToRecord(オプション)

``````text
await zoomSdk.allowParticipantToRecord({ participantUUID: 'uuid', action: 'grant' });
``````

### クラウド録画(オプション)

``````text
await zoomSdk.cloudRecording({ action: 'start' }); // 'stop', 'pause', 'resume' は、
``````

## コミュニケーション API

### 接続()

他のアプリインスタンス(メインクライアント&lt;->ミーティング)に接続します。

``````text
await zoomSdk.connect();
``````

### postMessage(オプション)

``````text
await zoomSdk.postMessage({ payload: JSON.stringify({ type: 'update', data: {...} }) });
``````

## レイヤー API

### runRenderingContext(オプション)

``````text
await zoomSdk.runRenderingContext({ view: 'immersive' }); // または「camera」
``````

### closeRenderingContext() の処理

``````text
await zoomSdk.closeRenderingContext();
``````

### ドローパーティタン(オプション)

``````text
await zoomSdk.drawParticipant({ participantUUID: 'uuid', x: 0, y: 0, width: 640, height: 480, zIndex: 1 });
``````

### clearParticipant(オプション)

``````text
await zoomSdk.clearParticipant({ participantUUID: 'uuid' });
``````

### ドローイメージ(オプション)

``````text
await zoomSdk.drawImage({ imageData: canvas.toDataURL(), x: 0, y: 0, width: 1280, height: 720, zIndex: 0 });
``````

### clearImage(オプション)

``````text
await zoomSdk.clearImage({ imageId: 'id' });
``````

### ドローWebView(オプション)

``````text
await zoomSdk.drawWebView({ webviewId: 'my-view', x: 0, y: 0, width: 400, height: 300, zIndex: 2 });
``````

### clearWebView(オプション)

``````text
await zoomSdk.clearWebView({ webviewId: 'my-view' });
``````

## 連携API

### startCollaborate(オプション)

``````text
await zoomSdk.startCollaborate({ shareScreen: true });
``````

## イベントリスナー

``````text
zoomSdk.addEventListener('onMeeting', (event) => { ... });
zoomSdk.removeEventListener('onMeeting', handler);
``````

完全なイベント参照については、 [events.md](events.md) を参照してください。

## 参考資料

- **SDK リファレンス**: https://appssdk.zoom.us/
- **能力リスト**: https://developers.zoom.us/docs/zoom-apps/

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Apps SDK - API Reference

Complete reference for all @zoom/appssdk methods organized by category.

## Initialization

### config(options)

**Must be called first.** Initializes the SDK and declares capabilities.

```javascript
const configResponse = await zoomSdk.config({
  capabilities: ['getMeetingContext', 'shareApp', ...],
  version: '0.16'
});
// Returns: { runningContext, clientVersion, unsupportedApis }
```

### getSupportedJsApis()

Check which APIs are available in the current client.

```javascript
const { supportedApis } = await zoomSdk.getSupportedJsApis();
// Returns: { supportedApis: ['getMeetingContext', 'shareApp', ...] }
```

## Context APIs

### getMeetingContext()

```javascript
const context = await zoomSdk.getMeetingContext();
// { meetingID, meetingTopic, meetingStatus }
```

### getUserContext()

```javascript
const user = await zoomSdk.getUserContext();
// { screenName, role, participantId, status }
// role: 'host' | 'coHost' | 'attendee' | 'panelist'
// status: 'authorized' | 'authenticated' | 'unauthenticated'
```

### getRunningContext()

```javascript
const { context } = await zoomSdk.getRunningContext();
// 'inMeeting' | 'inMainClient' | 'inWebinar' | 'inImmersive' | ...
```

### getMeetingUUID()

```javascript
const { meetingUUID } = await zoomSdk.getMeetingUUID();
```

### getMeetingJoinUrl()

```javascript
const { joinUrl } = await zoomSdk.getMeetingJoinUrl();
```

### getMeetingParticipants()

```javascript
const { participants } = await zoomSdk.getMeetingParticipants();
// [{ participantId, participantUUID, screenName, role }]
```

### getRecordingContext()

```javascript
const recording = await zoomSdk.getRecordingContext();
// { cloudRecordingStatus, localRecordingStatus }
```

## Authorization APIs

### authorize(options)

Trigger In-Client OAuth (no browser redirect).

```javascript
await zoomSdk.authorize({ codeChallenge: '...', state: '...' });
// onAuthorized event fires with { code, state }
```

### promptAuthorize()

Prompt guest/authenticated users to authorize.

```javascript
await zoomSdk.promptAuthorize();
```

## Meeting Action APIs

### shareApp()

```javascript
await zoomSdk.shareApp();
```

### sendAppInvitation(options)

```javascript
await zoomSdk.sendAppInvitation({ participantUUIDs: ['uuid1'], action: 'open' });
```

### sendAppInvitationToAllParticipants()

```javascript
await zoomSdk.sendAppInvitationToAllParticipants();
```

### sendAppInvitationToMeetingOwner()

```javascript
await zoomSdk.sendAppInvitationToMeetingOwner();
```

### showAppInvitationDialog()

```javascript
await zoomSdk.showAppInvitationDialog();
```

## UI APIs

### expandApp(options)

```javascript
await zoomSdk.expandApp({ action: 'expand' }); // or 'collapse'
```

### openUrl(options)

```javascript
await zoomSdk.openUrl({ url: 'https://example.com' });
```

### showNotification(options)

```javascript
await zoomSdk.showNotification({ title: 'Alert', message: 'Something happened!', type: 'info' });
```

## Media APIs

### listCameras()

```javascript
const { cameras } = await zoomSdk.listCameras();
```

### setVirtualBackground(options)

```javascript
await zoomSdk.setVirtualBackground({ imageData: 'base64-data' });
```

### removeVirtualBackground()

```javascript
await zoomSdk.removeVirtualBackground();
```

### setVideoMirrorEffect(options)

```javascript
await zoomSdk.setVideoMirrorEffect({ mirrorMyVideo: true });
```

### allowParticipantToRecord(options)

```javascript
await zoomSdk.allowParticipantToRecord({ participantUUID: 'uuid', action: 'grant' });
```

### cloudRecording(options)

```javascript
await zoomSdk.cloudRecording({ action: 'start' }); // 'stop', 'pause', 'resume'
```

## Communication APIs

### connect()

Connect to other app instances (main client <-> meeting).

```javascript
await zoomSdk.connect();
```

### postMessage(options)

```javascript
await zoomSdk.postMessage({ payload: JSON.stringify({ type: 'update', data: {...} }) });
```

## Layers APIs

### runRenderingContext(options)

```javascript
await zoomSdk.runRenderingContext({ view: 'immersive' }); // or 'camera'
```

### closeRenderingContext()

```javascript
await zoomSdk.closeRenderingContext();
```

### drawParticipant(options)

```javascript
await zoomSdk.drawParticipant({ participantUUID: 'uuid', x: 0, y: 0, width: 640, height: 480, zIndex: 1 });
```

### clearParticipant(options)

```javascript
await zoomSdk.clearParticipant({ participantUUID: 'uuid' });
```

### drawImage(options)

```javascript
await zoomSdk.drawImage({ imageData: canvas.toDataURL(), x: 0, y: 0, width: 1280, height: 720, zIndex: 0 });
```

### clearImage(options)

```javascript
await zoomSdk.clearImage({ imageId: 'id' });
```

### drawWebView(options)

```javascript
await zoomSdk.drawWebView({ webviewId: 'my-view', x: 0, y: 0, width: 400, height: 300, zIndex: 2 });
```

### clearWebView(options)

```javascript
await zoomSdk.clearWebView({ webviewId: 'my-view' });
```

## Collaborate APIs

### startCollaborate(options)

```javascript
await zoomSdk.startCollaborate({ shareScreen: true });
```

## Event Listeners

```javascript
zoomSdk.addEventListener('onMeeting', (event) => { ... });
zoomSdk.removeEventListener('onMeeting', handler);
```

See **[events.md](events.md)** for complete event reference.

## Resources

- **SDK Reference**: https://appssdk.zoom.us/
- **Capabilities list**: https://developers.zoom.us/docs/zoom-apps/
````

</details>
