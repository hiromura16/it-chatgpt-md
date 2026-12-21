# ZoomビデオSDK Web - APIリファレンス

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/web/references/web-reference.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/web/references/web-reference.md`

# ZoomビデオSDK Web - APIリファレンス

## 概要

このリファレンスは、Zoom Video SDK for Web の完全な API を提供します。SDK は階層パターンに従います。

``````text
Zoomビデオ(モジュール)
  └──VideoClient(シングルトン)
      ├──ストリーム(メディア操作)
      └── 機能クライアント(チャット、録音など)
``````

**公式 API リファレンス**: https://marketplacefront.zoom.us/sdk/custom/web/modules.html

---

## レベル0:Zoomビデオモジュール

### 静的方法

| メソッド | 返品について | 説明 |
|--------|---------|-------------|
| `createClient()` | `VideoClient` | シングルトンクライアントを作成/返します |
| `destroyClient()` | `Promise&lt;void>` | クライアントインスタンスを破壊する |
| `checkSystemRequirements()` | `MediaCompatibility` | ブラウザの互換性をチェックする |
| `checkFeatureRequirements()` | `SupportFeatures` | 機能サポートをチェック |
| `getDevices(skip?)` | `Promise&lt;MediaDeviceInfo[]>` | メディア機器の消費量 |
| `preloadDependentAssets(path?)` | `void` | SDKアセットのプリロード |
| `createLocalVideoTrack(id?)` | `LocalVideoTrack` | プレビューのためのローカルビデオトラックを作成 |
| `createLocalAudioTrack(id?)` | `LocalAudioTrack` | プレビューのためのローカルオーディオトラックを作成 |
| `VERSION` | `string` | SDKバージョン |

### メディア互換性インターフェイス

``````text
interface MediaCompatibility {
  audio: boolean;   // 音声サポート
  video: boolean;   // ビデオサポート
  screen: boolean;  // スクリーンシェアサポート
}
``````

### サポート機能インターフェイス

``````text
interface SupportFeatures {
  platform: string;           // ブラウザ/プラットフォーム情報
  supportFeatures: string[];  // 対応機能
  unSupportFeatures: string[]; // サポートされていない機能
}
``````

---

## レベル1: VideoClient

### セッションライフサイクル

| メソッド | パラメーター | 返品について | 説明 |
|--------|------------|---------|-------------|
| `init` | `(language, dependentAssets, options?)` | `ExecutedResult` | SDKの初期化 |
| `join` | `(topic, token, userName, password?, timeout?)` | `ExecutedResult` | セッションに参加する |
| `leave` | `(end?)` | `ExecutedResult` | 退会・終了セッション |
| `on` | `(event, callback)` | `void` | イベントを購読する |
| `off` | `(event, callback)` | `void` | イベントからの退会 |

### InitOptions インターフェイス

``````text
interface InitOptions {
  patchJsMedia?: boolean;      // パッチJSメディア(推奨:true)
  webrtc?: boolean;            // HD 用の WebRTC モードを有効にします。
  enforceMultipleVideos?: boolean; // 強制マルチビデオモード
  stayAwake?: boolean;         // 画面の睡眠を防止する
}
``````

### 参加方法

| メソッド | 返品について | 説明 |
|--------|---------|-------------|
| `getAllUser()` | `Participant[]` | 参加者全員にご参加ください |
| `getCurrentUserInfo()` | `Participant` | 現在のユーザーを取得する |
| `getUser(userId)` | `Participant \| undefined` | IDでユーザーを取得 |
| `getSessionHost()` | `Participant \| undefined` | セッションホストを取得する |
| `getSessionInfo()` | `SessionInfo` | セッション情報の取得 |
| `isHost()` | `boolean` | 現在のユーザホストは |
| `isManager()` | `boolean` | 現在のユーザマネージャー |
| `isOriginalHost()` | `boolean` | 現在のユーザの元のホストです |

### ホストコントロール

| メソッド | パラメーター | 返品について | 説明 |
|--------|------------|---------|-------------|
| `makeHost` | `(userId)` | `ExecutedResult` | ユーザホストを作る |
| `makeManager` | `(userId)` | `ExecutedResult` | ユーザマネージャーを作る |
| `revokeManager` | `(userId)` | `ExecutedResult` | 管理者の削除 |
| `removeUser` | `(userId)` | `ExecutedResult` | セッションからユーザーを削除します。 |
| `changeName` | `(name, userId?)` | `ExecutedResult` | ディスプレイ名の変更 |
| `reclaimHost` | `()` | `ExecutedResult` | ホストを返還(オリジナルホストのみ) |

### 特徴 クライアントゲッター

| メソッド | 返品について | 説明 |
|--------|---------|-------------|
| `getMediaStream()` | `Stream` | メディアストリームをゲット(AFTER参加!) |
| `getChatClient()` | `ChatClient` | チャットクライアント |
| `getCommandClient()` | `CommandChannel` | コマンドチャンネルの取得 |
| `getRecordingClient()` | `RecordingClient` | 録画クライアントの取得 |
| `getLiveTranscriptionClient()` | `LiveTranscriptionClient` | トランスクリプションクライアントの取得 |
| `getLiveStreamClient()` | `LiveStreamClient` | ライブストリームクライアントを入手 |
| `getSubsessionClient()` | `SubsessionClient` | サブセッションクライアントの取得 |
| `getWhiteboardClient()` | `WhiteboardClient` | ホワイトボードのクライアントを入手 |
| `getBroadcastStreamingClient()` | `BroadcastStreamingClient` | 放送クライアントを入手 |
| `getRealTimeMediaStreamsClient()` | `RealTimeMediaStreamsClient` | RTMS クライアントの取得 |
| `getLoggerClient(options?)` | `LoggerClient` | loggerクライアントを入手 |

### 参加者インターフェイス

``````text
interface Participant {
  userId: number;           // ユニークなユーザー ID
  displayName: string;      // ディスプレイ名
  bVideoOn: boolean;        // ビデオは
  muted: boolean;           // オーディオがミュートされる
  audio: '' | 'computer' | 'phone';  // 可聴周波タイプ
  sharerOn: boolean;        // 共有画面
  bShareAudioOn: boolean;   // オーディオを共有する
  isHost: boolean;          // ホストは
}
``````

---

## レベル2:ストリーム(メディアオペレーション)

### ビデオ方法

| メソッド | パラメーター | 返品について | 説明 |
|--------|------------|---------|-------------|
| `startVideo` | `(options?)` | `ExecutedResult` | スタートカメラ |
| `stopVideo` | `()` | `ExecutedResult` | カメラを止める |
| `attachVideo` | `(userId, quality, element?)` | `Promise&lt;VideoPlayer>` | DOM にビデオを添付 |
| `detachVideo` | `(userId, element?)` | `Promise&lt;VideoPlayer \| VideoPlayer[]>` | ディータッハビデオ |
| `switchCamera` | `(cameraId)` | `ExecutedResult` | スイッチ カメラ |
| `getCameraList` | `()` | `MediaDevice[]` | カメラをゲット |
| `getActiveCamera` | `()` | `string` | アクティブカメラIDを取得する |
| `mirrorVideo` | `(enable)` | `ExecutedResult` | ミラービデオ |
| `spotlightVideo` | `(userId)` | `ExecutedResult` | Spotlight ユーザー |
| `screenshotVideo` | `(userId?)` | `Promise&lt;Blob>` | スクリーンショットビデオ |

### ビデオ機能のメソッド

| メソッド | 返品について | 説明 |
|--------|---------|-------------|
| `isSupportHDVideo()` | `boolean` | HDビデオがサポートされています |
| `getVideoMaxQuality()` | `VideoQuality` | 最高のビデオ品質を入手 |
| `getMaxRenderableVideos()` | `number` | 最高のレンダリング可能なビデオ |
| `isSupportMultipleVideos()` | `boolean` | 複数のビデオサポート |
| `isSupportVirtualBackground()` | `boolean` | 仮想BGサポート |
| `isCapturingVideo()` | `boolean` | キャプチャビデオ |

### ビデオ品質列

``````text
enum VideoQuality {
  Video_90P = 0,
  Video_180P = 1,
  Video_360P = 2,
  Video_720P = 3,
  Video_1080P = 4
}
``````

### バーチャル背景法

| メソッド | パラメーター | 返品について | 説明 |
|--------|------------|---------|-------------|
| `updateVirtualBackgroundImage` | `(image)` | `ExecutedResult` | 仮想背景の設定 |
| `previewVirtualBackground` | `(canvas, image)` | `ExecutedResult` | バーチャルBGをプレビュー |
| `stopPreviewVirtualBackground` | `()` | `ExecutedResult` | プレビューを中止する |
| `getVirtualbackgroundStatus` | `()` | `VirtualBackgroundStatus` | VBステータスの取得 |

**バーチャル背景のオプション:**
- `'blur'` : 背景をブラー
- `'https://example.com/image.jpg'` : カスタマイズイメージURL
- `undefined` : 仮想背景を外す

### 音声メソッド

| メソッド | パラメーター | 返品について | 説明 |
|--------|------------|---------|-------------|
| `startAudio` | `(options?)` | `ExecutedResult` | オーディオの開始 |
| `stopAudio` | `()` | `ExecutedResult` | オーディオを停止する |
| `muteAudio` | `(userId?)` | `ExecutedResult` | ミュートオーディオ |
| `unmuteAudio` | `(userId?)` | `ExecutedResult` | オーディオをミュート |
| `muteAllAudio` | `()` | `ExecutedResult` | ミュート・オール(ホスト) |
| `unmuteAllAudio` | `()` | `ExecutedResult` | 全く無事(ホスト) |
| `switchMicrophone` | `(micId)` | `ExecutedResult` | スイッチマイク |
| `switchSpeaker` | `(speakerId)` | `ExecutedResult` | スイッチスピーカー |
| `getMicList` | `()` | `MediaDevice[]` | マイクをゲット |
| `getSpeakerList` | `()` | `MediaDevice[]` | スピーカーを入手 |
| `getActiveMicrophone` | `()` | `string` | アクティブマイクIDを取得する |
| `getActiveSpeaker` | `()` | `string` | アクティブスピーカーIDを取得する |
| `isAudioMuted` | `(userId?)` | `boolean` | オーディオがミュートされる |

### スクリーン共有方法

| メソッド | パラメーター | 返品について | 説明 |
|--------|------------|---------|-------------|
| `startShareScreen` | `(canvas, options?)` | `ExecutedResult` | 共有を開始 |
| `stopShareScreen` | `()` | `ExecutedResult` | 共有を中止する |
| `startShareView` | `(canvas, userId)` | `ExecutedResult` | シェアを見る |
| `stopShareView` | `()` | `ExecutedResult` | 見学の停止 |
| `attachShareView` | `(userId, element?)` | `Promise&lt;VideoPlayer>` | シェアビュー |
| `detachShareView` | `(userId, element?)` | `Promise&lt;VideoPlayer>` | シェアビューを解く |
| `pauseShareScreen` | `()` | `ExecutedResult` | ポーズシェア |
| `resumeShareScreen` | `()` | `ExecutedResult` | 履歴書の共有 |
| `getActiveShareUserId` | `()` | `number` | シェアユーザー ID の取得 |
| `getShareStatus` | `()` | `ShareStatus` | シェアステータスの取得 |
| `getShareUserList` | `()` | `Participant[]` | シェアラーをゲット |
| `lockShare` | `(isLocked)` | `ExecutedResult` | ロックシェア(ホスト) |
| `setSharePrivilege` | `(privilege)` | `ExecutedResult` | 共有権限の設定 |
| `isStartShareScreenWithVideoElement` | `()` | `boolean` | ビデオやキャンバスを使う |

### ScreenShareOptionインターフェイス

``````text
interface ScreenShareOption {
  requestReadReceipt?: boolean;  // リクエスト 読み取りレシート
  secondaryAudio?: boolean;      // オーディオと共有
  optimizedForVideo?: boolean;   // ビデオの最適化
}
``````

### シェアスタタス・エンナム

``````text
enum ShareStatus {
  Sharing = 'Sharing',
  Paused = 'Paused',
  End = 'End'
}
``````

### プロセッサ方法

| メソッド | パラメーター | 返品について | 説明 |
|--------|------------|---------|-------------|
| `createProcessor` | `(params)` | `Promise&lt;Processor>` | プロセッサーの作成 |
| `addProcessor` | `(processor)` | `Promise&lt;"">` | プロセッサーの追加 |
| `removeProcessor` | `(processor)` | `Promise&lt;"">` | プロセッサーを取除いて下さい |
| `isSupportVideoProcessor` | `()` | `boolean` | ビデオプロセッサのサポート |
| `isSupportAudioProcessor` | `()` | `boolean` | オーディオプロセッサのサポート |
| `isSupportShareProcessor` | `()` | `boolean` | シェアプロセッサのサポート |

---

## レベル2:特徴の顧客

### ChatClient

| メソッド | パラメーター | 返品について | 説明 |
|--------|------------|---------|-------------|
| `send` | `(message)` | `ExecutedResult` | 送信する |
| `sendToUser` | `(userId, message)` | `ExecutedResult` | ユーザへの送信 |
| `sendFile` | `(file, receiverId)` | `ExecutedResult` | 送信ファイル |
| `downloadFile` | `(fileUrl, options)` | `ExecutedResult` | ファイルのダウンロード |

### CommandChannel

| メソッド | パラメーター | 返品について | 説明 |
|--------|------------|---------|-------------|
| `send` | `(text)` | `ExecutedResult` | 送信する |
| `sendToUser` | `(userId, text)` | `ExecutedResult` | ユーザへの送信 |

### RecordingClient

| メソッド | 返品について | 説明 |
|--------|---------|-------------|
| `startCloudRecording()` | `ExecutedResult` | 録音開始(ホスト) |
| `stopCloudRecording()` | `ExecutedResult` | 録画を停止する |
| `pauseCloudRecording()` | `ExecutedResult` | ポーズの録音 |
| `resumeCloudRecording()` | `ExecutedResult` | 履歴書の記録 |

### LiveTranscriptionClient

| メソッド | パラメーター | 返品について | 説明 |
|--------|------------|---------|-------------|
| `startLiveTranscription` | `()` | `ExecutedResult` | 転写開始 |
| `stopLiveTranscription` | `()` | `ExecutedResult` | 転写を阻止する |
| `enableReceivingCaption` | `(enable)` | `ExecutedResult` | 有効/無効なキャプション |
| `setSpokenLanguage` | `(language)` | `ExecutedResult` | 会話言語をセットする |

### LiveStreamClient

| メソッド | パラメーター | 返品について | 説明 |
|--------|------------|---------|-------------|
| `startLiveStream` | `(url, key)` | `ExecutedResult` | ストリーミングを開始 |
| `stopLiveStream` | `()` | `ExecutedResult` | ストリーミングを停止する |

### SubsessionClient

| メソッド | パラメーター | 返品について | 説明 |
|--------|------------|---------|-------------|
| `createSubsessions` | `(names)` | `ExecutedResult` | サブセッションを作成する |
| `openSubsessions` | `(rooms)` | `ExecutedResult` | サブセッションを開く |
| `closeAllSubsessions` | `()` | `ExecutedResult` | 閉じる |
| `broadcast` | `(message)` | `ExecutedResult` | 放送メッセージ |
| `getSubsessionList` | `()` | `Subsession[]` | サブセッションの取得 |

---

## イベントの参照

### セッションイベント

| イベント情報 | ペイロード | 説明 |
|-------|---------|-------------|
| `connection-change` | `ConnectionChangePayload` | 接続状態が変更された |
| `user-added` | `ParticipantPropertiesPayload[]` | 参加参加者 |
| `user-removed` | `ParticipantPropertiesPayload[]` | 左の参加者 |
| `user-updated` | `ParticipantPropertiesPayload[]` | 参加申込者更新 |

### ビデオイベント

| イベント情報 | ペイロード | 説明 |
|-------|---------|-------------|
| `peer-video-state-change` | `{action: 'Start'\|'Stop', userId}` | ピアビデオオン/オフ |
| `video-active-change` | `{state: VideoActiveState, userId}` | ビデオストリームが変更されました |
| `video-capturing-change` | `{state: VideoCapturingState}` | キャプチャ状態が変更されました |
| `video-dimension-change` | `{width, height, type}` | ビデオ寸法変更 |

### オーディオイベント

| イベント情報 | ペイロード | 説明 |
|-------|---------|-------------|
| `current-audio-change` | `{action, source?, type?}` | 音声状態が変更されました |
| `active-speaker` | `ActiveSpeaker[]` | アクティブスピーカー |
| `host-ask-unmute-audio` | `{reason}` | ホストは、無事に尋ねる |
| `auto-play-audio-failed` | (なし) | 自動プレイブロック |

### 画面共有イベント

| イベント情報 | ペイロード | 説明 |
|-------|---------|-------------|
| `active-share-change` | `{state: 'Active'\|'Inactive', userId}` | アクティブ状態をシェアする |
| `peer-share-state-change` | `{action: 'Start'\|'Stop', userId}` | ピアシェア変更 |
| `passively-stop-share` | `PassiveStopShareReason` | 株式の停止を受動的に共有 |
| `share-content-dimension-change` | `{width, height, type}` | 株式サイズ変更 |

### チャットイベント

| イベント情報 | ペイロード | 説明 |
|-------|---------|-------------|
| `chat-on-message` | `ChatMessage` | 受信メッセージ |
| `chat-privilege-change` | `{chatPrivilege}` | プリビレッジが変更されました |

### コマンド・チャネル・イベント

| イベント情報 | ペイロード | 説明 |
|-------|---------|-------------|
| `command-channel-message` | `{senderId, senderName, text, timestamp}` | コマンド受信 |
| `command-channel-status` | `ConnectionState` | チャネルの状態 |

### 記録イベント

| イベント情報 | ペイロード | 説明 |
|-------|---------|-------------|
| `recording-change` | `{state: RecordingStatus}` | 記録状態が変更される |
| `individual-recording-change` | `{state, userId?}` | 個々の録音 |

### トランスクリプションイベント

| イベント情報 | ペイロード | 説明 |
|-------|---------|-------------|
| `caption-message` | `LiveTranscriptionMessage` | キャプションの受け取り |
| `caption-status` | `{autoCaption, lang?, ...}` | キャプションの状態 |
| `caption-enable` | `boolean` | 機能/無効化 |

### メディアイベント

| イベント情報 | ペイロード | 説明 |
|-------|---------|-------------|
| `device-change` | (なし) | デバイス追加/削除 |
| `device-permission-change` | `{name, state}` | パーミッション変更 |
| `network-quality-change` | `{level, type, userId}` | ネットワーク品質 |

---

## エラータイプ

``````text
type ErrorTypes = 
  | 'INVALID_OPERATION'      // 重複した操作
  | 'INTERNAL_ERROR'         // サービスの利用不可
  | 'OPERATION_TIMEOUT'      // タイムアウト
  | 'INSUFFICIENT_PRIVILEGES' // ホスト/マネージャーが必要
  | 'IMPROPER_MEETING_STATE' // 会議ではありません
  | 'INVALID_PARAMETERS'     // 間違ったパラメータ
  | 'OPERATION_LOCKED';      // プロパティロック
``````

---

## 関連文書

- [シングルトン・ヒエルアーキシー](../concepts/singleton-hierarchy.md) - ナビゲーションガイド
- [SDK 建築パターン](../concepts/sdk-architecture-pattern.md) - ユニバーサルパターン
- [SKILL.md](../SKILL.ja.md) - 主なスキル概要

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Video SDK Web - API Reference

## Overview

This reference provides the complete API for the Zoom Video SDK for Web. The SDK follows a hierarchical pattern:

```
ZoomVideo (module)
  └── VideoClient (singleton)
      ├── Stream (media operations)
      └── Feature Clients (chat, recording, etc.)
```

**Official API Reference**: https://marketplacefront.zoom.us/sdk/custom/web/modules.html

---

## Level 0: ZoomVideo Module

### Static Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `createClient()` | `VideoClient` | Creates/returns the singleton client |
| `destroyClient()` | `Promise<void>` | Destroys the client instance |
| `checkSystemRequirements()` | `MediaCompatibility` | Check browser compatibility |
| `checkFeatureRequirements()` | `SupportFeatures` | Check feature support |
| `getDevices(skip?)` | `Promise<MediaDeviceInfo[]>` | Enumerate media devices |
| `preloadDependentAssets(path?)` | `void` | Preload SDK assets |
| `createLocalVideoTrack(id?)` | `LocalVideoTrack` | Create local video track for preview |
| `createLocalAudioTrack(id?)` | `LocalAudioTrack` | Create local audio track for preview |
| `VERSION` | `string` | SDK version |

### MediaCompatibility Interface

```typescript
interface MediaCompatibility {
  audio: boolean;   // Audio support
  video: boolean;   // Video support
  screen: boolean;  // Screen share support
}
```

### SupportFeatures Interface

```typescript
interface SupportFeatures {
  platform: string;           // Browser/platform info
  supportFeatures: string[];  // Supported features
  unSupportFeatures: string[]; // Unsupported features
}
```

---

## Level 1: VideoClient

### Session Lifecycle

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `init` | `(language, dependentAssets, options?)` | `ExecutedResult` | Initialize SDK |
| `join` | `(topic, token, userName, password?, timeout?)` | `ExecutedResult` | Join session |
| `leave` | `(end?)` | `ExecutedResult` | Leave/end session |
| `on` | `(event, callback)` | `void` | Subscribe to events |
| `off` | `(event, callback)` | `void` | Unsubscribe from events |

### InitOptions Interface

```typescript
interface InitOptions {
  patchJsMedia?: boolean;      // Patch JS media (recommended: true)
  webrtc?: boolean;            // Enable WebRTC mode for HD
  enforceMultipleVideos?: boolean; // Force multi-video mode
  stayAwake?: boolean;         // Prevent screen sleep
}
```

### Participant Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `getAllUser()` | `Participant[]` | Get all participants |
| `getCurrentUserInfo()` | `Participant` | Get current user |
| `getUser(userId)` | `Participant \| undefined` | Get user by ID |
| `getSessionHost()` | `Participant \| undefined` | Get session host |
| `getSessionInfo()` | `SessionInfo` | Get session info |
| `isHost()` | `boolean` | Is current user host |
| `isManager()` | `boolean` | Is current user manager |
| `isOriginalHost()` | `boolean` | Is current user original host |

### Host Controls

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `makeHost` | `(userId)` | `ExecutedResult` | Make user host |
| `makeManager` | `(userId)` | `ExecutedResult` | Make user manager |
| `revokeManager` | `(userId)` | `ExecutedResult` | Remove manager |
| `removeUser` | `(userId)` | `ExecutedResult` | Remove user from session |
| `changeName` | `(name, userId?)` | `ExecutedResult` | Change display name |
| `reclaimHost` | `()` | `ExecutedResult` | Reclaim host (original host only) |

### Feature Client Getters

| Method | Returns | Description |
|--------|---------|-------------|
| `getMediaStream()` | `Stream` | Get media stream (AFTER join!) |
| `getChatClient()` | `ChatClient` | Get chat client |
| `getCommandClient()` | `CommandChannel` | Get command channel |
| `getRecordingClient()` | `RecordingClient` | Get recording client |
| `getLiveTranscriptionClient()` | `LiveTranscriptionClient` | Get transcription client |
| `getLiveStreamClient()` | `LiveStreamClient` | Get live stream client |
| `getSubsessionClient()` | `SubsessionClient` | Get subsession client |
| `getWhiteboardClient()` | `WhiteboardClient` | Get whiteboard client |
| `getBroadcastStreamingClient()` | `BroadcastStreamingClient` | Get broadcast client |
| `getRealTimeMediaStreamsClient()` | `RealTimeMediaStreamsClient` | Get RTMS client |
| `getLoggerClient(options?)` | `LoggerClient` | Get logger client |

### Participant Interface

```typescript
interface Participant {
  userId: number;           // Unique user ID
  displayName: string;      // Display name
  bVideoOn: boolean;        // Is video on
  muted: boolean;           // Is audio muted
  audio: '' | 'computer' | 'phone';  // Audio type
  sharerOn: boolean;        // Is sharing screen
  bShareAudioOn: boolean;   // Is sharing audio
  isHost: boolean;          // Is host
}
```

---

## Level 2: Stream (Media Operations)

### Video Methods

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `startVideo` | `(options?)` | `ExecutedResult` | Start camera |
| `stopVideo` | `()` | `ExecutedResult` | Stop camera |
| `attachVideo` | `(userId, quality, element?)` | `Promise<VideoPlayer>` | Attach video to DOM |
| `detachVideo` | `(userId, element?)` | `Promise<VideoPlayer \| VideoPlayer[]>` | Detach video |
| `switchCamera` | `(cameraId)` | `ExecutedResult` | Switch camera |
| `getCameraList` | `()` | `MediaDevice[]` | Get cameras |
| `getActiveCamera` | `()` | `string` | Get active camera ID |
| `mirrorVideo` | `(enable)` | `ExecutedResult` | Mirror video |
| `spotlightVideo` | `(userId)` | `ExecutedResult` | Spotlight user |
| `screenshotVideo` | `(userId?)` | `Promise<Blob>` | Screenshot video |

### Video Capability Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `isSupportHDVideo()` | `boolean` | Is HD video supported |
| `getVideoMaxQuality()` | `VideoQuality` | Get max video quality |
| `getMaxRenderableVideos()` | `number` | Max renderable videos |
| `isSupportMultipleVideos()` | `boolean` | Multiple videos support |
| `isSupportVirtualBackground()` | `boolean` | Virtual BG support |
| `isCapturingVideo()` | `boolean` | Is capturing video |

### VideoQuality Enum

```typescript
enum VideoQuality {
  Video_90P = 0,
  Video_180P = 1,
  Video_360P = 2,
  Video_720P = 3,
  Video_1080P = 4
}
```

### Virtual Background Methods

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `updateVirtualBackgroundImage` | `(image)` | `ExecutedResult` | Set virtual background |
| `previewVirtualBackground` | `(canvas, image)` | `ExecutedResult` | Preview virtual BG |
| `stopPreviewVirtualBackground` | `()` | `ExecutedResult` | Stop preview |
| `getVirtualbackgroundStatus` | `()` | `VirtualBackgroundStatus` | Get VB status |

**Virtual Background Options:**
- `'blur'`: Blur background
- `'https://example.com/image.jpg'`: Custom image URL
- `undefined`: Remove virtual background

### Audio Methods

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `startAudio` | `(options?)` | `ExecutedResult` | Start audio |
| `stopAudio` | `()` | `ExecutedResult` | Stop audio |
| `muteAudio` | `(userId?)` | `ExecutedResult` | Mute audio |
| `unmuteAudio` | `(userId?)` | `ExecutedResult` | Unmute audio |
| `muteAllAudio` | `()` | `ExecutedResult` | Mute all (host) |
| `unmuteAllAudio` | `()` | `ExecutedResult` | Unmute all (host) |
| `switchMicrophone` | `(micId)` | `ExecutedResult` | Switch microphone |
| `switchSpeaker` | `(speakerId)` | `ExecutedResult` | Switch speaker |
| `getMicList` | `()` | `MediaDevice[]` | Get microphones |
| `getSpeakerList` | `()` | `MediaDevice[]` | Get speakers |
| `getActiveMicrophone` | `()` | `string` | Get active mic ID |
| `getActiveSpeaker` | `()` | `string` | Get active speaker ID |
| `isAudioMuted` | `(userId?)` | `boolean` | Is audio muted |

### Screen Share Methods

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `startShareScreen` | `(canvas, options?)` | `ExecutedResult` | Start sharing |
| `stopShareScreen` | `()` | `ExecutedResult` | Stop sharing |
| `startShareView` | `(canvas, userId)` | `ExecutedResult` | View share |
| `stopShareView` | `()` | `ExecutedResult` | Stop viewing |
| `attachShareView` | `(userId, element?)` | `Promise<VideoPlayer>` | Attach share view |
| `detachShareView` | `(userId, element?)` | `Promise<VideoPlayer>` | Detach share view |
| `pauseShareScreen` | `()` | `ExecutedResult` | Pause share |
| `resumeShareScreen` | `()` | `ExecutedResult` | Resume share |
| `getActiveShareUserId` | `()` | `number` | Get sharer user ID |
| `getShareStatus` | `()` | `ShareStatus` | Get share status |
| `getShareUserList` | `()` | `Participant[]` | Get sharers |
| `lockShare` | `(isLocked)` | `ExecutedResult` | Lock share (host) |
| `setSharePrivilege` | `(privilege)` | `ExecutedResult` | Set share privilege |
| `isStartShareScreenWithVideoElement` | `()` | `boolean` | Use video or canvas |

### ScreenShareOption Interface

```typescript
interface ScreenShareOption {
  requestReadReceipt?: boolean;  // Request read receipt
  secondaryAudio?: boolean;      // Share with audio
  optimizedForVideo?: boolean;   // Optimize for video
}
```

### ShareStatus Enum

```typescript
enum ShareStatus {
  Sharing = 'Sharing',
  Paused = 'Paused',
  End = 'End'
}
```

### Processor Methods

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `createProcessor` | `(params)` | `Promise<Processor>` | Create processor |
| `addProcessor` | `(processor)` | `Promise<"">` | Add processor |
| `removeProcessor` | `(processor)` | `Promise<"">` | Remove processor |
| `isSupportVideoProcessor` | `()` | `boolean` | Video processor support |
| `isSupportAudioProcessor` | `()` | `boolean` | Audio processor support |
| `isSupportShareProcessor` | `()` | `boolean` | Share processor support |

---

## Level 2: Feature Clients

### ChatClient

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `send` | `(message)` | `ExecutedResult` | Send to all |
| `sendToUser` | `(userId, message)` | `ExecutedResult` | Send to user |
| `sendFile` | `(file, receiverId)` | `ExecutedResult` | Send file |
| `downloadFile` | `(fileUrl, options)` | `ExecutedResult` | Download file |

### CommandChannel

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `send` | `(text)` | `ExecutedResult` | Send to all |
| `sendToUser` | `(userId, text)` | `ExecutedResult` | Send to user |

### RecordingClient

| Method | Returns | Description |
|--------|---------|-------------|
| `startCloudRecording()` | `ExecutedResult` | Start recording (host) |
| `stopCloudRecording()` | `ExecutedResult` | Stop recording |
| `pauseCloudRecording()` | `ExecutedResult` | Pause recording |
| `resumeCloudRecording()` | `ExecutedResult` | Resume recording |

### LiveTranscriptionClient

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `startLiveTranscription` | `()` | `ExecutedResult` | Start transcription |
| `stopLiveTranscription` | `()` | `ExecutedResult` | Stop transcription |
| `enableReceivingCaption` | `(enable)` | `ExecutedResult` | Enable/disable captions |
| `setSpokenLanguage` | `(language)` | `ExecutedResult` | Set spoken language |

### LiveStreamClient

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `startLiveStream` | `(url, key)` | `ExecutedResult` | Start streaming |
| `stopLiveStream` | `()` | `ExecutedResult` | Stop streaming |

### SubsessionClient

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `createSubsessions` | `(names)` | `ExecutedResult` | Create subsessions |
| `openSubsessions` | `(rooms)` | `ExecutedResult` | Open subsessions |
| `closeAllSubsessions` | `()` | `ExecutedResult` | Close all |
| `broadcast` | `(message)` | `ExecutedResult` | Broadcast message |
| `getSubsessionList` | `()` | `Subsession[]` | Get subsessions |

---

## Events Reference

### Session Events

| Event | Payload | Description |
|-------|---------|-------------|
| `connection-change` | `ConnectionChangePayload` | Connection state changed |
| `user-added` | `ParticipantPropertiesPayload[]` | Participant joined |
| `user-removed` | `ParticipantPropertiesPayload[]` | Participant left |
| `user-updated` | `ParticipantPropertiesPayload[]` | Participant updated |

### Video Events

| Event | Payload | Description |
|-------|---------|-------------|
| `peer-video-state-change` | `{action: 'Start'\|'Stop', userId}` | Peer video on/off |
| `video-active-change` | `{state: VideoActiveState, userId}` | Video stream changed |
| `video-capturing-change` | `{state: VideoCapturingState}` | Capture state changed |
| `video-dimension-change` | `{width, height, type}` | Video dimensions changed |

### Audio Events

| Event | Payload | Description |
|-------|---------|-------------|
| `current-audio-change` | `{action, source?, type?}` | Audio state changed |
| `active-speaker` | `ActiveSpeaker[]` | Active speakers |
| `host-ask-unmute-audio` | `{reason}` | Host asks unmute |
| `auto-play-audio-failed` | (none) | Auto-play blocked |

### Screen Share Events

| Event | Payload | Description |
|-------|---------|-------------|
| `active-share-change` | `{state: 'Active'\|'Inactive', userId}` | Share active state |
| `peer-share-state-change` | `{action: 'Start'\|'Stop', userId}` | Peer share changed |
| `passively-stop-share` | `PassiveStopShareReason` | Share stopped passively |
| `share-content-dimension-change` | `{width, height, type}` | Share size changed |

### Chat Events

| Event | Payload | Description |
|-------|---------|-------------|
| `chat-on-message` | `ChatMessage` | Message received |
| `chat-privilege-change` | `{chatPrivilege}` | Privilege changed |

### Command Channel Events

| Event | Payload | Description |
|-------|---------|-------------|
| `command-channel-message` | `{senderId, senderName, text, timestamp}` | Command received |
| `command-channel-status` | `ConnectionState` | Channel status |

### Recording Events

| Event | Payload | Description |
|-------|---------|-------------|
| `recording-change` | `{state: RecordingStatus}` | Recording state changed |
| `individual-recording-change` | `{state, userId?}` | Individual recording |

### Transcription Events

| Event | Payload | Description |
|-------|---------|-------------|
| `caption-message` | `LiveTranscriptionMessage` | Caption received |
| `caption-status` | `{autoCaption, lang?, ...}` | Caption status |
| `caption-enable` | `boolean` | Caption enabled/disabled |

### Media Events

| Event | Payload | Description |
|-------|---------|-------------|
| `device-change` | (none) | Device added/removed |
| `device-permission-change` | `{name, state}` | Permission changed |
| `network-quality-change` | `{level, type, userId}` | Network quality |

---

## Error Types

```typescript
type ErrorTypes = 
  | 'INVALID_OPERATION'      // Duplicated operation
  | 'INTERNAL_ERROR'         // Service unavailable
  | 'OPERATION_TIMEOUT'      // Timed out
  | 'INSUFFICIENT_PRIVILEGES' // Need host/manager
  | 'IMPROPER_MEETING_STATE' // Not in meeting
  | 'INVALID_PARAMETERS'     // Wrong params
  | 'OPERATION_LOCKED';      // Property locked
```

---

## Related Documentation

- [Singleton Hierarchy](../concepts/singleton-hierarchy.md) - Navigation guide
- [SDK Architecture Pattern](../concepts/sdk-architecture-pattern.md) - Universal pattern
- [SKILL.md](../SKILL.md) - Main skill overview
````

</details>
