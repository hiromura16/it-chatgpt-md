# イベントの参照

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/web/references/events-reference.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/web/references/events-reference.md`

# イベントの参照

ZoomビデオSDKですべてのイベントの完全な参照。

## イベント情報

``````text
// 会員登録
client.on('event-name', (payload) => { /* 取扱方法

// 会員登録
client.off('event-name', handler);
``````

---

## セッションイベント

### connection-change

接続状態が変更されたときに火をつけます。

``````text
client.on('connection-change', (payload: {
  state: 'Connected' | 'Connecting' | 'Reconnecting' | 'Closed' | 'Fail';
  reason?: string;
}) => {});
``````

| ステート | 説明 |
|-------|-------------|
| `Connected` | セッションへの接続が成功 |
| `Connecting` | 接続しようとする |
| `Reconnecting` | 接続を紛失し、再接続しようとする |
| `Closed` | セッションから切断 |
| `Fail` | 接続が失敗しました |

---

## 参加イベント

### user-added

参加者がセッションに参加したときに発火します。

``````text
client.on('user-added', (payload: Participant[]) => {});

interface Participant {
  userId: number;
  displayName: string;
  avatar?: string;
  isHost: boolean;
  isManager: boolean;
  bVideoOn: boolean;
  muted: boolean;
  // ... より多くのプロパティ
}
``````

### user-removed

参加者がセッションを離れるときに火をつけます。

``````text
client.on('user-removed', (payload: Participant[]) => {});
``````

### user-updated

参加者のプロパティが変更(名前、ミュート、ビデオなど)したときに火をつけます。

``````text
client.on('user-updated', (payload: Participant[]) => {});
``````

---

## ビデオイベント

### peer-video-state-change

リモート参加者がビデオを開始または停止したときに、火災。

``````text
client.on('peer-video-state-change', (payload: {
  action: 'Start' | 'Stop';
  userId: number;
}) => {});
``````

**重要なポイント** : リモート動画をレンダリング/削除するためにこれを使用します。

### video-capturing-change

ローカルビデオキャプチャ状態が変更されたときに火をつけます。

``````text
client.on('video-capturing-change', (payload: {
  state: 'Started' | 'Stopped' | 'Failed';
}) => {});
``````

### video-active-change

映像がアクティブ/非アクティブになったときに火をつけます。

``````text
client.on('video-active-change', (payload: {
  state: VideoActiveState;
  userId: number;
}) => {});
``````

### video-dimension-change

映像寸法変更を受け取ったとき火をつけて下さい。

``````text
client.on('video-dimension-change', (payload: {
  width: number;
  height: number;
  type: 'received';
}) => {});
``````

### video-detailed-data-change

ビデオ品質の詳細が変更されたときに火をつけます。

``````text
client.on('video-detailed-data-change', (payload: {
  userId: number;
  width?: number;
  height?: number;
  fps?: number;
  quality?: VideoQuality;
}) => {});
``````

### video-spotlight-change

スポットライトリストが変更されたときに火をつけます。

``````text
client.on('video-spotlight-change', (payload: {
  spotlightList: { userId: number }[];
}) => {});
``````

---

## オーディオイベント

### current-audio-change

ローカルオーディオ状態が変更されたときに火をつけます。

``````text
client.on('current-audio-change', (payload: {
  action: 'join' | 'leave' | 'muted' | 'unmuted';
  type?: 'computer' | 'phone';
  source?: MutedSource | LeaveAudioSource;
}) => {});
``````

| 対応 | 説明 |
|--------|-------------|
| `join` | 音声(コンピュータまたは電話) |
| `leave` | 左のオーディオ |
| `muted` | 可聴周波突然変 |
| `unmuted` | 可聴周波無ミュート |

| 出典 | 説明 |
|--------|-------------|
| `active` | ユーザーアクション |
| `passive(mute all)` | ホストはすべてのミュート |
| `passive(mute one)` | ホストがあなたをミュート |
| `passive` | ホストがあなたをunmuted |

### host-ask-unmute-audio

ホストがあなたを無事に尋ねるときに火をつけます。

``````text
client.on('host-ask-unmute-audio', (payload: {
  reason: 'Unmute' | 'Spotlight' | 'Allow to talk';
}) => {});
``````

### active-speaker

アクティブスピーカーが変更されると、火をつけます。

``````text
client.on('active-speaker', (payload: {
  userId: number;
  displayName: string;
}[]) => {});
``````

配列はボリューム(最も最初に)でソートされます。

### auto-play-audio-failed

ブラウザがオーディオ自動再生をブロックすると、火災。

``````text
client.on('auto-play-audio-failed', () => {});
``````

### current-audio-level-change

ローカルオーディオレベルが変化すると、火災が発生します。

``````text
client.on('current-audio-level-change', (payload: {
  level: number;
}) => {});
``````

### speaking-while-muted

突然変異した時に発火する。

``````text
client.on('speaking-while-muted', () => {});
``````

---

## 画面共有イベント

### active-share-change

誰かが共有を開始/停止したときに火をつけます。

``````text
client.on('active-share-change', (payload: {
  state: 'Active' | 'Inactive';
  userId: number;
}) => {});
``````

### peer-share-state-change

ピアシェア状態が変化すると、火災が発生します。

``````text
client.on('peer-share-state-change', (payload: {
  action: 'Start' | 'Stop';
  userId: number;
}) => {});
``````

### passively-stop-share

共有を中止する余儀なくされたとき。

``````text
client.on('passively-stop-share', (payload: PassiveStopShareReason) => {});

// 理由:「PrivilegeChange」、 「AnotherShareStarted」など
``````

### share-content-change

共有者が窓/タブを切るとき火をつけて下さい。

``````text
client.on('share-content-change', (payload: {
  userId: number;
}) => {});
``````

### share-content-dimension-change

寸法変更時、火が降る。

``````text
client.on('share-content-dimension-change', (payload: {
  width: number;
  height: number;
  type: 'received' | 'sended';
}) => {});
``````

### share-privilege-change

特権変更をシェアするときに火をつけます。

``````text
client.on('share-privilege-change', (payload: {
  privilege: SharePrivilege;
}) => {});
``````

### share-audio-change

音声状態の変更を共有するときに消火します。

``````text
client.on('share-audio-change', (payload: {
  state: 'on' | 'off';
}) => {});
``````

---

## チャットイベント

### chat-on-message

チャットメッセージが受信されたときには、そのメッセージが受信されると、そのメッセージが受信されます。

``````text
client.on('chat-on-message', (payload: {
  id: string;
  message: string;
  sender: { userId: number; name: string; avatar?: string };
  receiver: { userId: number; name: string } | 'everyone';
  timestamp: number;
  isPrivate: boolean;
}) => {});
``````

### chat-privilege-change

チャット特典が変更されると、その場で火をつけます。

``````text
client.on('chat-privilege-change', (payload: {
  chatPrivilege: ChatPrivilege;
}) => {});
``````

### chat-file-upload-progress

ファイルのアップロード中に火がかかっています。

``````text
client.on('chat-file-upload-progress', (payload: {
  fileName: string;
  fileSize: number;
  progress: number;
  status: ChatFileUploadStatus;
  receiverId: number;
  retryToken?: string;
}) => {});
``````

### chat-file-download-progress

ファイルをダウンロードして消火。

``````text
client.on('chat-file-download-progress', (payload: {
  fileName: string;
  fileSize: number;
  progress: number;
  status: ChatFileDownloadStatus;
  fileUrl: string;
  fileBlob?: Blob;
  senderId: number;
}) => {});
``````

---

## 記録イベント

### recording-change

クラウド録画状態が変化すると、火が降ります。

``````text
client.on('recording-change', (payload: {
  state: RecordingStatus;
}) => {});
``````

| 状態 | 説明 |
|--------|-------------|
| `Recording` | 進行中の記録 |
| `Paused` | 記録のパユース |
| `Stopped` | 録画停止 |

### individual-recording-change

本人の記録同意を承諾した上で、火災

``````text
client.on('individual-recording-change', (payload: {
  state: RecordingStatus | 'Ask' | 'Accept' | 'Decline';
  userId?: number;
}) => {});
``````

---

## ライブトランスクリプションイベント

### caption-message

転写テキストが受信されたときに火をつけます。

``````text
client.on('caption-message', (payload: {
  msgId: string;
  text: string;
  userId: number;
  displayName: string;
  source: 'caption' | 'translation';
  language: string;
  done: boolean;  // true = 最終、false = 中間
  timestamp: number;
}) => {});
``````

### caption-status

キャプションの状態が変更されたときに火をつけます。

``````text
client.on('caption-status', (payload: {
  autoCaption: boolean;
  language?: string;
  lang?: number;
  sessionLanguage?: string;
  translationStarted?: boolean;
}) => {});
``````

### caption-enable

キャプションが有効/無効になったときに防火します。

``````text
client.on('caption-enable', (isEnabled: boolean) => {});
``````

### caption-language-lock

言語がロック解除/解除されると、

``````text
client.on('caption-language-lock', (isLocked: boolean) => {});
``````

### caption-host-disable

ホストがキャプションを無効にしたときに、燃焼します。

``````text
client.on('caption-host-disable', (isDisabled: boolean) => {});
``````

---

## デバイスイベント

### device-change

デバイスが追加/削除されると、火がつけられます。

``````text
client.on('device-change', () => {});
``````

### device-permission-change

デバイス権限が変更されたときに消火します。

``````text
client.on('device-permission-change', (payload: {
  name: 'microphone' | 'camera';
  state: 'granted' | 'denied' | 'prompt';
}) => {});
``````

---

## ネットワークと品質イベント

### network-quality-change

ネットワーク品質が変化する際の火災

``````text
client.on('network-quality-change', (payload: {
  userId: number;
  type: 'uplink' | 'downlink';
  level: number;  // 0-5 (0=不明、1 =悪い、5 = 急増)
}) => {});
``````

### video-statistic-data-change

ビデオ統計が変更されたときに火をつけます。

``````text
client.on('video-statistic-data-change', (payload: {
  type: 'VIDEO_QOS_DATA';
  data: {
    encoding: boolean;  // true=send、false=receive
    width: number;
    height: number;
    fps: number;
    bitrate: number;
    avg_loss: number;
    max_loss: number;
    jitter: number;
    rtt: number;
  };
}) => {});
``````

### audio-statistic-data-change

音声統計が変更されたときに火をつけます。

``````text
client.on('audio-statistic-data-change', (payload: {
  type: 'AUDIO_QOS_DATA';
  data: {
    encoding: boolean;
    bitrate: number;
    avg_loss: number;
    max_loss: number;
    jitter: number;
    rtt: number;
    sample_rate: number;
  };
}) => {});
``````

---

## コマンド・チャネル・イベント

### command-channel-status

コマンドチャンネルの状態が変更されたときに火をつけます。

``````text
client.on('command-channel-status', (payload: ConnectionState) => {});
``````

### command-channel-message

コマンド・チャネルメッセージが受信されたときには、

``````text
client.on('command-channel-message', (payload: {
  msgid: string;
  senderId: string;
  senderName: string;
  text: string;
  timestamp: number;
}) => {});
``````

---

## ライブストリームイベント

### live-stream-status

ライブストリームステータスが変更されたときに火をつけます。

``````text
client.on('live-stream-status', (status: LiveStreamStatus) => {});
``````

---

## ファーエンドカメラコントロールイベント

### far-end-camera-request-control

誰かがカメラ制御を要求する場合に火災。

``````text
client.on('far-end-camera-request-control', (payload: {
  userId: number;
  displayName: string;
  currentControllingUserId?: number;
  currentControllingDisplayName?: string;
}) => {});
``````

### far-end-camera-response-control

カメラ制御応答で消火。

``````text
client.on('far-end-camera-response-control', (payload: {
  userId: number;
  displayName: string;
  isApproved: boolean;
  reason?: FarEndCameraControlDeclinedReason;
}) => {});
``````

### far-end-camera-capability-change

カメラ機能が変化する際の火災

``````text
client.on('far-end-camera-capability-change', (payload: {
  userId: number;
  ptz: PTZCameraCapability;
}) => {});
``````

---

## セッションイベント

### subsession-invite-to-join

サブセッションに参加するよう招待されたとき、火をつけます。

``````text
client.on('subsession-invite-to-join', (payload: {
  subsessionId: string;
  subsessionName: string;
}) => {});
``````

### subsession-broadcast-message

放送メッセージが受信した時に火をつけます。

``````text
client.on('subsession-broadcast-message', (payload: {
  message: string;
}) => {});
``````

### subsession-state-change

減沈状態が変化する時に火をつけます。

``````text
client.on('subsession-state-change', (payload: {
  status: SubsessionStatus;
}) => {});
``````

---

## ホワイトボードイベント

### whiteboard-status-change

船内の状態が変化すると、火が降ります。

``````text
client.on('whiteboard-status-change', (status: WhiteboardStatus) => {});
``````

### peer-whiteboard-state-change

ピアホワイトボードの状態が変化すると、火災が発生します。

``````text
client.on('peer-whiteboard-state-change', (payload: {
  action: 'Start' | 'Stop';
  userId: number;
}) => {});
``````

---

## イベントカテゴリ クイックリファレンス

| 分類 | イベント情報 |
|----------|--------|
| **セッション** | `connection-change` |
| **参加人数** | `user-added`, `user-removed`, `user-updated` |
| **映像ビデオ** | `peer-video-state-change`, `video-capturing-change`, `video-dimension-change`, `video-active-change` |
| **オーディオ** | `current-audio-change`, `host-ask-unmute-audio`, `active-speaker`, `auto-play-audio-failed` |
| **シェア** | `active-share-change`, `passively-stop-share`, `share-privilege-change`, `share-content-change` |
| **チャット** | `chat-on-message`, `chat-privilege-change`, `chat-file-*-progress` |
| **録画** | `recording-change`, `individual-recording-change` |
| **トランスクリプション** | `caption-message`, `caption-status`, `caption-enable` |
| **デバイス** | `device-change`, `device-permission-change` |
| **通信ネットワーク** | `network-quality-change`, `*-statistic-data-change` |

---

## 関連文書

- [イベントの処理例](../examples/event-handling.md)
- [API リファレンス](web-reference.md)

---

<details>
<summary>原文を開く</summary>

````text
# Events Reference

Complete reference for all events in the Zoom Video SDK for Web.

## Event Registration

```javascript
// Register
client.on('event-name', (payload) => { /* handle */ });

// Unregister
client.off('event-name', handler);
```

---

## Session Events

### connection-change

Fired when connection state changes.

```typescript
client.on('connection-change', (payload: {
  state: 'Connected' | 'Connecting' | 'Reconnecting' | 'Closed' | 'Fail';
  reason?: string;
}) => {});
```

| State | Description |
|-------|-------------|
| `Connected` | Successfully connected to session |
| `Connecting` | Attempting to connect |
| `Reconnecting` | Lost connection, attempting reconnect |
| `Closed` | Disconnected from session |
| `Fail` | Connection failed |

---

## Participant Events

### user-added

Fired when participant(s) join the session.

```typescript
client.on('user-added', (payload: Participant[]) => {});

interface Participant {
  userId: number;
  displayName: string;
  avatar?: string;
  isHost: boolean;
  isManager: boolean;
  bVideoOn: boolean;
  muted: boolean;
  // ... more properties
}
```

### user-removed

Fired when participant(s) leave the session.

```typescript
client.on('user-removed', (payload: Participant[]) => {});
```

### user-updated

Fired when participant properties change (name, mute, video, etc.).

```typescript
client.on('user-updated', (payload: Participant[]) => {});
```

---

## Video Events

### peer-video-state-change

Fired when a remote participant starts or stops video.

```typescript
client.on('peer-video-state-change', (payload: {
  action: 'Start' | 'Stop';
  userId: number;
}) => {});
```

**Critical**: Use this to render/remove remote videos.

### video-capturing-change

Fired when local video capture state changes.

```typescript
client.on('video-capturing-change', (payload: {
  state: 'Started' | 'Stopped' | 'Failed';
}) => {});
```

### video-active-change

Fired when video becomes active/inactive.

```typescript
client.on('video-active-change', (payload: {
  state: VideoActiveState;
  userId: number;
}) => {});
```

### video-dimension-change

Fired when received video dimensions change.

```typescript
client.on('video-dimension-change', (payload: {
  width: number;
  height: number;
  type: 'received';
}) => {});
```

### video-detailed-data-change

Fired when video quality details change.

```typescript
client.on('video-detailed-data-change', (payload: {
  userId: number;
  width?: number;
  height?: number;
  fps?: number;
  quality?: VideoQuality;
}) => {});
```

### video-spotlight-change

Fired when spotlight list changes.

```typescript
client.on('video-spotlight-change', (payload: {
  spotlightList: { userId: number }[];
}) => {});
```

---

## Audio Events

### current-audio-change

Fired when local audio state changes.

```typescript
client.on('current-audio-change', (payload: {
  action: 'join' | 'leave' | 'muted' | 'unmuted';
  type?: 'computer' | 'phone';
  source?: MutedSource | LeaveAudioSource;
}) => {});
```

| Action | Description |
|--------|-------------|
| `join` | Joined audio (computer or phone) |
| `leave` | Left audio |
| `muted` | Audio muted |
| `unmuted` | Audio unmuted |

| Source | Description |
|--------|-------------|
| `active` | User action |
| `passive(mute all)` | Host muted all |
| `passive(mute one)` | Host muted you |
| `passive` | Host unmuted you |

### host-ask-unmute-audio

Fired when host asks you to unmute.

```typescript
client.on('host-ask-unmute-audio', (payload: {
  reason: 'Unmute' | 'Spotlight' | 'Allow to talk';
}) => {});
```

### active-speaker

Fired when active speakers change.

```typescript
client.on('active-speaker', (payload: {
  userId: number;
  displayName: string;
}[]) => {});
```

Array is sorted by volume (loudest first).

### auto-play-audio-failed

Fired when browser blocks audio autoplay.

```typescript
client.on('auto-play-audio-failed', () => {});
```

### current-audio-level-change

Fired when local audio level changes.

```typescript
client.on('current-audio-level-change', (payload: {
  level: number;
}) => {});
```

### speaking-while-muted

Fired when speaking while muted is detected.

```typescript
client.on('speaking-while-muted', () => {});
```

---

## Screen Share Events

### active-share-change

Fired when someone starts/stops sharing.

```typescript
client.on('active-share-change', (payload: {
  state: 'Active' | 'Inactive';
  userId: number;
}) => {});
```

### peer-share-state-change

Fired when peer share state changes.

```typescript
client.on('peer-share-state-change', (payload: {
  action: 'Start' | 'Stop';
  userId: number;
}) => {});
```

### passively-stop-share

Fired when you're forced to stop sharing.

```typescript
client.on('passively-stop-share', (payload: PassiveStopShareReason) => {});

// Reasons: 'PrivilegeChange', 'AnotherShareStarted', etc.
```

### share-content-change

Fired when sharer switches windows/tabs.

```typescript
client.on('share-content-change', (payload: {
  userId: number;
}) => {});
```

### share-content-dimension-change

Fired when share dimensions change.

```typescript
client.on('share-content-dimension-change', (payload: {
  width: number;
  height: number;
  type: 'received' | 'sended';
}) => {});
```

### share-privilege-change

Fired when share privilege changes.

```typescript
client.on('share-privilege-change', (payload: {
  privilege: SharePrivilege;
}) => {});
```

### share-audio-change

Fired when share audio state changes.

```typescript
client.on('share-audio-change', (payload: {
  state: 'on' | 'off';
}) => {});
```

---

## Chat Events

### chat-on-message

Fired when a chat message is received.

```typescript
client.on('chat-on-message', (payload: {
  id: string;
  message: string;
  sender: { userId: number; name: string; avatar?: string };
  receiver: { userId: number; name: string } | 'everyone';
  timestamp: number;
  isPrivate: boolean;
}) => {});
```

### chat-privilege-change

Fired when chat privilege changes.

```typescript
client.on('chat-privilege-change', (payload: {
  chatPrivilege: ChatPrivilege;
}) => {});
```

### chat-file-upload-progress

Fired during file upload.

```typescript
client.on('chat-file-upload-progress', (payload: {
  fileName: string;
  fileSize: number;
  progress: number;
  status: ChatFileUploadStatus;
  receiverId: number;
  retryToken?: string;
}) => {});
```

### chat-file-download-progress

Fired during file download.

```typescript
client.on('chat-file-download-progress', (payload: {
  fileName: string;
  fileSize: number;
  progress: number;
  status: ChatFileDownloadStatus;
  fileUrl: string;
  fileBlob?: Blob;
  senderId: number;
}) => {});
```

---

## Recording Events

### recording-change

Fired when cloud recording state changes.

```typescript
client.on('recording-change', (payload: {
  state: RecordingStatus;
}) => {});
```

| Status | Description |
|--------|-------------|
| `Recording` | Recording in progress |
| `Paused` | Recording paused |
| `Stopped` | Recording stopped |

### individual-recording-change

Fired for individual recording consent.

```typescript
client.on('individual-recording-change', (payload: {
  state: RecordingStatus | 'Ask' | 'Accept' | 'Decline';
  userId?: number;
}) => {});
```

---

## Live Transcription Events

### caption-message

Fired when transcription text is received.

```typescript
client.on('caption-message', (payload: {
  msgId: string;
  text: string;
  userId: number;
  displayName: string;
  source: 'caption' | 'translation';
  language: string;
  done: boolean;  // true = final, false = interim
  timestamp: number;
}) => {});
```

### caption-status

Fired when caption status changes.

```typescript
client.on('caption-status', (payload: {
  autoCaption: boolean;
  language?: string;
  lang?: number;
  sessionLanguage?: string;
  translationStarted?: boolean;
}) => {});
```

### caption-enable

Fired when captions are enabled/disabled.

```typescript
client.on('caption-enable', (isEnabled: boolean) => {});
```

### caption-language-lock

Fired when language is locked/unlocked.

```typescript
client.on('caption-language-lock', (isLocked: boolean) => {});
```

### caption-host-disable

Fired when host disables captions.

```typescript
client.on('caption-host-disable', (isDisabled: boolean) => {});
```

---

## Device Events

### device-change

Fired when devices are added/removed.

```typescript
client.on('device-change', () => {});
```

### device-permission-change

Fired when device permissions change.

```typescript
client.on('device-permission-change', (payload: {
  name: 'microphone' | 'camera';
  state: 'granted' | 'denied' | 'prompt';
}) => {});
```

---

## Network & Quality Events

### network-quality-change

Fired when network quality changes.

```typescript
client.on('network-quality-change', (payload: {
  userId: number;
  type: 'uplink' | 'downlink';
  level: number;  // 0-5 (0=unknown, 1=bad, 5=excellent)
}) => {});
```

### video-statistic-data-change

Fired when video statistics change.

```typescript
client.on('video-statistic-data-change', (payload: {
  type: 'VIDEO_QOS_DATA';
  data: {
    encoding: boolean;  // true=send, false=receive
    width: number;
    height: number;
    fps: number;
    bitrate: number;
    avg_loss: number;
    max_loss: number;
    jitter: number;
    rtt: number;
  };
}) => {});
```

### audio-statistic-data-change

Fired when audio statistics change.

```typescript
client.on('audio-statistic-data-change', (payload: {
  type: 'AUDIO_QOS_DATA';
  data: {
    encoding: boolean;
    bitrate: number;
    avg_loss: number;
    max_loss: number;
    jitter: number;
    rtt: number;
    sample_rate: number;
  };
}) => {});
```

---

## Command Channel Events

### command-channel-status

Fired when command channel status changes.

```typescript
client.on('command-channel-status', (payload: ConnectionState) => {});
```

### command-channel-message

Fired when command channel message is received.

```typescript
client.on('command-channel-message', (payload: {
  msgid: string;
  senderId: string;
  senderName: string;
  text: string;
  timestamp: number;
}) => {});
```

---

## Live Stream Events

### live-stream-status

Fired when live stream status changes.

```typescript
client.on('live-stream-status', (status: LiveStreamStatus) => {});
```

---

## Far End Camera Control Events

### far-end-camera-request-control

Fired when someone requests camera control.

```typescript
client.on('far-end-camera-request-control', (payload: {
  userId: number;
  displayName: string;
  currentControllingUserId?: number;
  currentControllingDisplayName?: string;
}) => {});
```

### far-end-camera-response-control

Fired with camera control response.

```typescript
client.on('far-end-camera-response-control', (payload: {
  userId: number;
  displayName: string;
  isApproved: boolean;
  reason?: FarEndCameraControlDeclinedReason;
}) => {});
```

### far-end-camera-capability-change

Fired when camera capabilities change.

```typescript
client.on('far-end-camera-capability-change', (payload: {
  userId: number;
  ptz: PTZCameraCapability;
}) => {});
```

---

## Subsession Events

### subsession-invite-to-join

Fired when invited to join subsession.

```typescript
client.on('subsession-invite-to-join', (payload: {
  subsessionId: string;
  subsessionName: string;
}) => {});
```

### subsession-broadcast-message

Fired when broadcast message received.

```typescript
client.on('subsession-broadcast-message', (payload: {
  message: string;
}) => {});
```

### subsession-state-change

Fired when subsession state changes.

```typescript
client.on('subsession-state-change', (payload: {
  status: SubsessionStatus;
}) => {});
```

---

## Whiteboard Events

### whiteboard-status-change

Fired when whiteboard status changes.

```typescript
client.on('whiteboard-status-change', (status: WhiteboardStatus) => {});
```

### peer-whiteboard-state-change

Fired when peer whiteboard state changes.

```typescript
client.on('peer-whiteboard-state-change', (payload: {
  action: 'Start' | 'Stop';
  userId: number;
}) => {});
```

---

## Event Categories Quick Reference

| Category | Events |
|----------|--------|
| **Session** | `connection-change` |
| **Participants** | `user-added`, `user-removed`, `user-updated` |
| **Video** | `peer-video-state-change`, `video-capturing-change`, `video-dimension-change`, `video-active-change` |
| **Audio** | `current-audio-change`, `host-ask-unmute-audio`, `active-speaker`, `auto-play-audio-failed` |
| **Share** | `active-share-change`, `passively-stop-share`, `share-privilege-change`, `share-content-change` |
| **Chat** | `chat-on-message`, `chat-privilege-change`, `chat-file-*-progress` |
| **Recording** | `recording-change`, `individual-recording-change` |
| **Transcription** | `caption-message`, `caption-status`, `caption-enable` |
| **Device** | `device-change`, `device-permission-change` |
| **Network** | `network-quality-change`, `*-statistic-data-change` |

---

## Related Documentation

- [Event Handling Examples](../examples/event-handling.md)
- [API Reference](web-reference.md)
````

</details>
