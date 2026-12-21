# シングルトン・ヒエラルキー:ナビゲーションガイド

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/web/concepts/singleton-hierarchy.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/web/concepts/singleton-hierarchy.md`

# シングルトン・ヒエラルキー:ナビゲーションガイド

## 概要

ZoomビデオSDKは、root `ZoomVideo`モジュールから特定の機能にナビゲートするオブジェクトの1つを**サービスロケータパターン** - 使用します。オブジェクトを構成しません。それらに悪影響を及ぼします。

``````text
行きたい... ナビゲートする...
─────────────────────────────────────────────────────
カメラクライアントを起動します。getMediaStream() → stream.startVideo()
ミュートオーディオクライアント.getMediaStream() → stream.muteAudio()
添付ビデオクライアント.getMediaStream() → stream.attachVideo(userId、品質)
チャット メッセージ client.getChatClient() → chatClient.send(message)
画面共有クライアントの開始。getMediaStream() → stream.startShareScreen(canvas)
録音クライアントの開始RecordingClient() → recordClient.startCloudRecording()
``````

---

## 完全な階層 (4 レベル深い)

``````text
レベル0:グローバルモジュール
│
───── ・・・
    │
    ─├ 静的方法(前回セッション)
    │ ├── CreateClient() → VideoClient(singleton)
    │ ├── 破壊クリエント() → 約束 `<void>`
    │ ├──チェックシステム導入() → メディア対応
    │ ├── 特集記事() → サポート機能
    │ ├── ゲッツ(スキップ?) → 約束 `<MediaDeviceInfo[]>`
    │ ├── プレロードデントアセット(パス) → void
    │ ├──ローカル動画Track(id?) → LocalVideoTrack
    │ ├──ローカルAudioTrack(id?) → LocalAudioTrack
    │ └── VERSION → 文字列
    │
    └ 壁紙レベル1:VideoClient(ルートシングルトン)
        │
        ─├ 壁紙セッションのライフサイクル
        │ ├── init(言語、アセット、オプション) → ExecutedResult
        │ ├── 参加(トピック、トークン、名前、パス) → 実行結果
        │ ├── 退去(終了) → 実行結果
        │ ├──(event, callback) → void
        │ └──オフ(イベント、コールバック) → 無効
        │
        ─├ 参加型情報
        │ ├── GetAllUser() → Participant[]
        │ ├── GetCurrentUserInfo() → 参加者
        │ ├── getUser(userId) → Participant | undefined
        │ ├── GetSessionHost() → Participant | undefined
        │ ├── GetSessionInfo() → セッション情報
        │ ├── isHost() → boolean
        │ ├── はManager() → boolean
        │ └── はOriginalHost() → boolean
        │
        ─├ ホスト制御
        │ ├── makeHost(userId) → 実行結果
        │ ├── makeManager(userId) → 実行結果
        │ ├── revokeManager(userId) → 実行結果
        │ ├── removeUser(userId) → 実行結果
        │ ├── 変更名(name, userId?) → 実行結果
        │ └── reclaimHost() → 実行結果
        │
        ─├ 壁紙レベル2:メディアストリーム(メインインターフェース)
        │   │
        │ └── GetMediaStream() → ストリーム
        │       │
        │ ├─ 映像機能
        │ ├── startVideo(options?) → 実行結果
        │ ├── stopVideo() → 実行結果
        │ ├──アタッチビデオ(userId、品質) → VideoPlayer
        │ ├── 分離ビデオ(userId, element?) → VideoPlayer | VideoPlayer[]
        │ ├── レンダリングビデオ(canvas, userId, ...) → 実行結果 [DEPRECATED]
        │ ├──ストップレンダー動画(canvas, userId) → 実行結果 [DEPRECATED]
        │ ├── SwitchCamera(cameraId) → 実行結果
        │ ├── ゲッキラリスト() → メディアデバイス[]
        │ ├── getActiveCamera() → string
        │ ├── isSupportHDVideo() → boolean
        │ ├── GetVideoMaxQuality() → VideoQuality(ビデオ品質)
        │ ├── GetMaxRenderableVideos() → 数値
        │ ├── isSupportMultipleVideos() → boolean
        │ ├── isSupportVirtualBackground() → boolean
        │ ├── 更新履歴バックグラウンドイメージ(img) → 実行結果
        │ ├── ミラービデオ(enable) → 実行結果
        │ ├── SpotlightVideo(userId) → 実行結果
        │ └──スクリーンショット動画(userId?) → Promise `<Blob>`
        │       │
        │ ├─ 音声機能
        │ ├── startAudio(options?) → ExecutedResult
        │ ├── stopAudio() → 実行結果
        │ ├── ミュートアウディオ(userId?) → 実行結果
        │ ├── unmuteAudio(userId?) → 実行結果
        │ ├── MueAllAudio() → 実行結果
        │ ├── unmuteAllAudio() → ExecutedResult
        │ ├── スイッチマイク(micId) → 実行結果
        │ ├── スイッチスピーカー(スピーカーID) → 実行結果
        │ ├── 取得MicList() → メディアデバイス[]
        │ ├── GetSpeakerList() → MediaDevice[]
        │ ├── getActiveMicrophone() → string
        │ ├── getActiveSpeaker() → string
        │ ├── は、AudioMuted(userId?) → boolean
        │ └── 有効バックグラウンド・ノーズ・サプライズ(enable) → 実行結果
        │       │
        │ ├─ 画面共有機能
        │ ├── スタートシェア画面(canvas, options?) → 実行結果
        │ ├──ストップシェアスクリーン() → 実行結果
        │ ├── スタートシェアビュー(canvas, userId) → 実行結果
        │ ├──ストップシェアビュー() → 実行結果
        │ ├── 添付ShareView(userId,el?) → VideoPlayer
        │ ├── 分離共有ビュー(userId,el?) → VideoPlayer
        │ ├── 休止ShareScreen() → 実行結果
        │ ├── 定例ShareScreen() → 実行結果
        │ ├──「StartShareScreenWithVideoElement(」) → ボオラン
        │ ├── GetActiveShareUserId() → 番号
        │ ├── シェアスタタス() → シェアスタタス
        │ ├── GetShareUserList() → Participant[]
        │ ├── ロックシェア(isLocked) → 実行結果
        │ └── setSharePrivilege(privilege) → 実行結果
        │       │
        │ ├─ 注釈機能
        │ ├── スタートアノテーション(...) → 実行結果
        │ ├── ストップアノテーション() → 実行結果
        │ ├── getAnnotationController() → AnnotationController
        │ └──canDoAnnotation() → boolean
        │       │
        │ ├─ センサー・デバイス(カスタムエフェクト)
        │ ├── プロセッサー(params) → プロセッサー
        │ ├── プロセッサー(プロセッサー) → Promise<>
        │ ├── 処理者(プロセッサー) → Promise<>
        │ ├── isSupportVideoProcessor() → boolean
        │ ├──サポートオーディオプロセクタ() → ボオラン
        │ └── isSupportShareProcessor() → boolean
        │       │
        │ ├─ カメラ制御(PTZ)
        │ ├──制御カメラ(オプション) → 実行結果
        │ ├ リクエスト──FarEndCameraControl(userId) → 実行結果
        │ ├── approveFarEndCameraControl(userId) → 実行結果
        │ └── の処理を中断するFarEndCameraControl(userId) → 実行結果
        │       │
        │ └─ スマホ機能
        │ ├──招待ByPhone(国・電話・名) → 実行結果
        │ ├──キャンセルInviteByPhone(...) → 実行結果
        │ ├── ハッシュアップ() → 実行結果
        │ └── isSupportPhoneFeature() → boolean
        │
        ─├ 壁紙レベル2:特徴のクライアント
        │   │
        │ ├── チャットクリエント() → ChatClient
        │ ├── 送信(メッセージ) → 実行結果
        │ ├── sendToUser(userId, message) → 実行結果
        │ ├── sendFile(file,受信機Id) → ExecutedResult
        │ └── ダウンロードファイル(fileUrl, ...) → 実行結果
        │   │
        │ ├── getCommandClient() → CommandChannel
        │ ├── send(text) → ExecutedResult
        │ └── sendToUser(userId, text) → 実行結果
        │   │
        │ ├── 取得記録クリエント() → レコーディングクリエント
        │ ├── スタートクラウドレコーディング() → 実行結果
        │ ├── ストップクラウド録画() → 実行結果
        │ ├── 休止クラウド録画() → 実行結果
        │ └── クラウド録画() → 実行結果
        │   │
        │ ├── getLiveTranscriptionClient() → LiveTranscriptionClient
        │ ├── スタートライブトランスクリプション() → 実行結果
        │ ├──ストップライブトランスクリプション() → 実行結果
        │ ├── 受信キャプションを有効にしてみる → 実行結果
        │ └── 設定SpokenLanguage(言語) → 実行結果
        │   │
        │ ├── getLiveStreamClient() → LiveStreamClient() → LiveStreamClient() →
        │ ├── スタートライブストリーム(url, key) → 実行結果
        │ └──ストップライブストリーム() → 実行結果
        │   │
        │ ├── 取得補助クリエント() → サブセッションクリアン
        │ ├── CreateSubsessions(name) → ExecutedResult
        │ ├── オープンセッション(部屋) → 実行結果
        │ ├── 閉じるすべてのサブセッション() → 実行結果
        │ ├──放送(メッセージ) → 実行結果
        │ └── ゲッシネリスト() → サブセッション[]
        │   │
        │ ├── GetWhiteboardClient() → WhiteboardClient() → WhiteboardClient() ・・・
        │ ├── スタートホワイトボード(オプション) → 実行結果
        │ └──ストップホワイトボード() → 実行結果
        │   │
        │ ├── 放送ストリーミングクリエント() → 放送ストリーミングクリエント
        │ ├── スタートブロードキャスト() → 実行結果
        │ └── ストップブロードキャスト() → 実行結果
        │   │
        │ ├── リアルタイムメディアストリームクリエント() → RealTimeMediaStreamsClient
        │ ├── リアルタイムメディアストリーム() → 実行結果
        │ └──ストップリアルタイムメディアストリーム() → 実行結果
        │   │
        │ └── ログログログオン(オプション?) → LoggerClient
        │ ├── log(...) → void
        │ └── 設定ログレベル(レベル) → void
        │
        └ 壁紙レベル3: 参加対象物
            │
            └── 参加型インターフェース
                ├── userId → 数値
                ├── displayName → string を表示
                ├── bVideoOn → ボオラン
                ├── 変異→ボオラン
                ├── 音声→ '' | 'コンピュータ' | '電話'
                ├── シェアン → ボオラン
                ├── bShareAudioOn → ボオラン
                └── isHost → boolean は、
``````

---

## Windows SDK のキーの違い

| ビジョン | Windows SDKの | Web SDK の |
|--------|-------------|---------|
| **ルートオブジェクト** | `IZoomVideoSDK` | `ZoomVideo.createClient()` → `VideoClient` |
| **機能アクセス** | ヘルパー (ヘルパー) `getVideoHelper()` ) | ストリーム + クライアント ( `getMediaStream()` , `getChatClient()` ) |
| **ビデオレンダリング** | キャンバス API/未加工データ管 | `attachVideo()` VideoPlayer を返します |
| **イベント情報** | コールバックのデリゲート | `client.on('event', handler)` |
| **奥行 奥行** | 最高5レベル | 4 レベル 最高 |

---

## 各レベルを使用するとき

| レベル | いつか | 例 |
|-------|------|---------|
| **レベル 0** | SDK の初期化前に、互換性をチェック | `ZoomVideo.checkSystemRequirements()` |
| **レベル1** | セッションのライフサイクル、顧客獲得 | `client.join(...)`, `client.getChatClient()` |
| **レベル2** | メディア業務(ストリーム) | `stream.startVideo()`, `stream.attachVideo()` |
| **レベル2** | 機能固有の操作(クライアント) | `chatClient.send(...)`, `recordingClient.start...()` |
| **レベル3** | 参加者情報 | `user.bVideoOn`, `user.displayName` |

---

## 特集によるナビゲーション

| 機能 | 運行道 |
|---------|-----------------|
| **スタートカメラ** | `client.getMediaStream().startVideo()` |
| **カメラを止める** | `client.getMediaStream().stopVideo()` |
| **添付ビデオ** | `client.getMediaStream().attachVideo(userId, quality)` |
| **ディータッハビデオ** | `client.getMediaStream().detachVideo(userId)` |
| **スイッチ カメラ** | `client.getMediaStream().switchCamera(deviceId)` |
| **オーディオの開始** | `client.getMediaStream().startAudio()` |
| **ミュートオーディオ** | `client.getMediaStream().muteAudio()` |
| **オーディオをミュート** | `client.getMediaStream().unmuteAudio()` |
| **シェア開始** | `client.getMediaStream().startShareScreen(canvas)` |
| **シェアをストップ** | `client.getMediaStream().stopShareScreen()` |
| **シェアを見る** | `client.getMediaStream().startShareView(canvas, userId)` |
| **チャットを送信** | `client.getChatClient().send(message)` |
| **録音開始** | `client.getRecordingClient().startCloudRecording()` |
| **転写開始** | `client.getLiveTranscriptionClient().startLiveTranscription()` |
| **コマンドを送信** | `client.getCommandClient().send(text)` |
| **参加者の獲得** | `client.getAllUser()` |
| **自分を手に入れよう** | `client.getCurrentUserInfo()` |
| **セッションを休止** | `client.leave()` |
| **終了セッション** | `client.leave(true)` |

---

## イベントのサブスクリプションパターン

参加するイベントは、 `client.on()` :

``````text
// セッションイベント
client.on('connection-change', (payload) => { ... });
client.on('user-added', (payload) => { ... });
client.on('user-removed', (payload) => { ... });
client.on('user-updated', (payload) => { ... });

// ビデオイベント
client.on('peer-video-state-change', (payload) => { ... });
client.on('video-active-change', (payload) => { ... });
client.on('video-capturing-change', (payload) => { ... });

// オーディオイベント
client.on('current-audio-change', (payload) => { ... });
client.on('active-speaker', (payload) => { ... });
client.on('host-ask-unmute-audio', (payload) => { ... });

// イベント情報
client.on('active-share-change', (payload) => { ... });
client.on('peer-share-state-change', (payload) => { ... });
client.on('passively-stop-share', (payload) => { ... });

// チャットイベント
client.on('chat-on-message', (payload) => { ... });

// 記録イベント
client.on('recording-change', (payload) => { ... });

// トランスクリプションイベント
client.on('caption-message', (payload) => { ... });
``````

---

## 重要なタイミング規則

### 1. ストリームは、参加後のみ利用可能

``````text
// WRONG - ストリームは未定義です
const stream = client.getMediaStream();
await client.join(...);

// CORRECT - 参加後にストリームを取得する
await client.join(...);
const stream = client.getMediaStream();
``````

### 2. イベント主導のビデオレンダリング

``````text
// ビデオの変更を聴く
client.on('peer-video-state-change', async (payload) => {
  const { action, userId } = payload;
  
  if (action === 'Start') {
    const element = await stream.attachVideo(userId, VideoQuality.Video_360P);
    container.appendChild(element);
  } else {
    await stream.detachVideo(userId);
  }
});
``````

### 3. 機能サポートを前に使用すること点検して下さい

``````text
// HDビデオ
if (stream.isSupportHDVideo()) {
  await stream.startVideo({ hd: true });
}

// バーチャルの背景
if (stream.isSupportVirtualBackground()) {
  await stream.updateVirtualBackgroundImage('blur');
}

// ビデオ プロセッサ
if (stream.isSupportVideoProcessor()) {
  const processor = await stream.createProcessor(params);
  await stream.addProcessor(processor);
}
``````

---

## 実践的なルール

### 1. 参加後、ストリームを取得

``````text
// WRONG
const stream = client.getMediaStream();  // 未定義!
await client.join(...);

// CORRECT
await client.join(...);
const stream = client.getMediaStream();  // 作品紹介
``````

### 2. 画面共有の要素タイプをチェックする

``````text
// どの要素が使用されるかチェック
if (stream.isStartShareScreenWithVideoElement()) {
  // HTMLVideoElement を使う
  await stream.startShareScreen(videoElement);
} else {
  // HTMLCanvasElement を使う
  await stream.startShareScreen(canvasElement);
}
``````

### 3. 中セッション参加者の入札者参加

``````text
// 参加後、既存の参加者をレンダリング
const users = client.getAllUser();
const currentUserId = client.getCurrentUserInfo().userId;

for (const user of users) {
  if (user.bVideoOn && user.userId !== currentUserId) {
    const element = await stream.attachVideo(user.userId, VideoQuality.Video_360P);
    container.appendChild(element);
  }
}
``````

---

## 関連文書

- [SDK 建築パターン](sdk-architecture-pattern.md) - ユニバーサル5段パターン
- [API リファレンス](../references/web-reference.md) - 完全な方法署名
- [SKILL.md](../SKILL.ja.md) - 主なスキル概要

---

**TL;DR** : スタート `ZoomVideo.createClient()` , AFTER の参加をストリーム取得, 使用 `stream.` メディア・メディア向け `client.getXXXClient()` 機能のため。 でき事はによる `client.on()` .

---

<details>
<summary>原文を開く</summary>

````text
# Singleton Hierarchy: Navigation Guide

## Overview

The Zoom Video SDK for Web uses a **service locator pattern** - a tree of objects where you navigate from the root `ZoomVideo` module to specific features. You don't construct objects; you traverse to them.

```
You want to...              You navigate to...
─────────────────────────────────────────────────────
Start your camera           client.getMediaStream() → stream.startVideo()
Mute audio                  client.getMediaStream() → stream.muteAudio()
Attach video                client.getMediaStream() → stream.attachVideo(userId, quality)
Send chat message           client.getChatClient() → chatClient.send(message)
Start screen share          client.getMediaStream() → stream.startShareScreen(canvas)
Start recording             client.getRecordingClient() → recordingClient.startCloudRecording()
```

---

## Complete Hierarchy (4 Levels Deep)

```
Level 0: Global Module
│
└─► ZoomVideo ──────────────────────────────────────────────────► Default Export
    │
    ├─► Static Methods (Before Session)
    │   ├── createClient()               → VideoClient (singleton)
    │   ├── destroyClient()              → Promise<void>
    │   ├── checkSystemRequirements()    → MediaCompatibility
    │   ├── checkFeatureRequirements()   → SupportFeatures
    │   ├── getDevices(skip?)            → Promise<MediaDeviceInfo[]>
    │   ├── preloadDependentAssets(path) → void
    │   ├── createLocalVideoTrack(id?)   → LocalVideoTrack
    │   ├── createLocalAudioTrack(id?)   → LocalAudioTrack
    │   └── VERSION                      → string
    │
    └─► Level 1: VideoClient (The Root Singleton)
        │
        ├─► Session Lifecycle
        │   ├── init(language, assets, options)   → ExecutedResult
        │   ├── join(topic, token, name, pass)    → ExecutedResult
        │   ├── leave(end?)                       → ExecutedResult
        │   ├── on(event, callback)               → void
        │   └── off(event, callback)              → void
        │
        ├─► Participant Info
        │   ├── getAllUser()              → Participant[]
        │   ├── getCurrentUserInfo()      → Participant
        │   ├── getUser(userId)           → Participant | undefined
        │   ├── getSessionHost()          → Participant | undefined
        │   ├── getSessionInfo()          → SessionInfo
        │   ├── isHost()                  → boolean
        │   ├── isManager()               → boolean
        │   └── isOriginalHost()          → boolean
        │
        ├─► Host Controls
        │   ├── makeHost(userId)          → ExecutedResult
        │   ├── makeManager(userId)       → ExecutedResult
        │   ├── revokeManager(userId)     → ExecutedResult
        │   ├── removeUser(userId)        → ExecutedResult
        │   ├── changeName(name, userId?) → ExecutedResult
        │   └── reclaimHost()             → ExecutedResult
        │
        ├─► Level 2: Media Stream (MAIN INTERFACE)
        │   │
        │   └── getMediaStream()          → Stream
        │       │
        │       ├─► Video Functions
        │       │   ├── startVideo(options?)            → ExecutedResult
        │       │   ├── stopVideo()                     → ExecutedResult
        │       │   ├── attachVideo(userId, quality)    → VideoPlayer
        │       │   ├── detachVideo(userId, element?)   → VideoPlayer | VideoPlayer[]
        │       │   ├── renderVideo(canvas, userId, ...) → ExecutedResult [DEPRECATED]
        │       │   ├── stopRenderVideo(canvas, userId) → ExecutedResult [DEPRECATED]
        │       │   ├── switchCamera(cameraId)          → ExecutedResult
        │       │   ├── getCameraList()                 → MediaDevice[]
        │       │   ├── getActiveCamera()               → string
        │       │   ├── isSupportHDVideo()              → boolean
        │       │   ├── getVideoMaxQuality()            → VideoQuality
        │       │   ├── getMaxRenderableVideos()        → number
        │       │   ├── isSupportMultipleVideos()       → boolean
        │       │   ├── isSupportVirtualBackground()    → boolean
        │       │   ├── updateVirtualBackgroundImage(img) → ExecutedResult
        │       │   ├── mirrorVideo(enable)             → ExecutedResult
        │       │   ├── spotlightVideo(userId)          → ExecutedResult
        │       │   └── screenshotVideo(userId?)        → Promise<Blob>
        │       │
        │       ├─► Audio Functions
        │       │   ├── startAudio(options?)            → ExecutedResult
        │       │   ├── stopAudio()                     → ExecutedResult
        │       │   ├── muteAudio(userId?)              → ExecutedResult
        │       │   ├── unmuteAudio(userId?)            → ExecutedResult
        │       │   ├── muteAllAudio()                  → ExecutedResult
        │       │   ├── unmuteAllAudio()                → ExecutedResult
        │       │   ├── switchMicrophone(micId)         → ExecutedResult
        │       │   ├── switchSpeaker(speakerId)        → ExecutedResult
        │       │   ├── getMicList()                    → MediaDevice[]
        │       │   ├── getSpeakerList()                → MediaDevice[]
        │       │   ├── getActiveMicrophone()           → string
        │       │   ├── getActiveSpeaker()              → string
        │       │   ├── isAudioMuted(userId?)           → boolean
        │       │   └── enableBackgroundNoiseSuppression(enable) → ExecutedResult
        │       │
        │       ├─► Screen Share Functions
        │       │   ├── startShareScreen(canvas, options?) → ExecutedResult
        │       │   ├── stopShareScreen()               → ExecutedResult
        │       │   ├── startShareView(canvas, userId)  → ExecutedResult
        │       │   ├── stopShareView()                 → ExecutedResult
        │       │   ├── attachShareView(userId, el?)    → VideoPlayer
        │       │   ├── detachShareView(userId, el?)    → VideoPlayer
        │       │   ├── pauseShareScreen()              → ExecutedResult
        │       │   ├── resumeShareScreen()             → ExecutedResult
        │       │   ├── isStartShareScreenWithVideoElement() → boolean
        │       │   ├── getActiveShareUserId()          → number
        │       │   ├── getShareStatus()                → ShareStatus
        │       │   ├── getShareUserList()              → Participant[]
        │       │   ├── lockShare(isLocked)             → ExecutedResult
        │       │   └── setSharePrivilege(privilege)    → ExecutedResult
        │       │
        │       ├─► Annotation Functions
        │       │   ├── startAnnotation(...)            → ExecutedResult
        │       │   ├── stopAnnotation()                → ExecutedResult
        │       │   ├── getAnnotationController()       → AnnotationController
        │       │   └── canDoAnnotation()               → boolean
        │       │
        │       ├─► Processor Functions (Custom Effects)
        │       │   ├── createProcessor(params)         → Processor
        │       │   ├── addProcessor(processor)         → Promise<"">
        │       │   ├── removeProcessor(processor)      → Promise<"">
        │       │   ├── isSupportVideoProcessor()       → boolean
        │       │   ├── isSupportAudioProcessor()       → boolean
        │       │   └── isSupportShareProcessor()       → boolean
        │       │
        │       ├─► Camera Control (PTZ)
        │       │   ├── controlCamera(option)           → ExecutedResult
        │       │   ├── requestFarEndCameraControl(userId) → ExecutedResult
        │       │   ├── approveFarEndCameraControl(userId) → ExecutedResult
        │       │   └── declineFarEndCameraControl(userId) → ExecutedResult
        │       │
        │       └─► Phone Functions
        │           ├── inviteByPhone(country, phone, name) → ExecutedResult
        │           ├── cancelInviteByPhone(...)        → ExecutedResult
        │           ├── hangup()                        → ExecutedResult
        │           └── isSupportPhoneFeature()         → boolean
        │
        ├─► Level 2: Feature Clients
        │   │
        │   ├── getChatClient()           → ChatClient
        │   │   ├── send(message)                 → ExecutedResult
        │   │   ├── sendToUser(userId, message)   → ExecutedResult
        │   │   ├── sendFile(file, receiverId)    → ExecutedResult
        │   │   └── downloadFile(fileUrl, ...)    → ExecutedResult
        │   │
        │   ├── getCommandClient()        → CommandChannel
        │   │   ├── send(text)                    → ExecutedResult
        │   │   └── sendToUser(userId, text)      → ExecutedResult
        │   │
        │   ├── getRecordingClient()      → RecordingClient
        │   │   ├── startCloudRecording()         → ExecutedResult
        │   │   ├── stopCloudRecording()          → ExecutedResult
        │   │   ├── pauseCloudRecording()         → ExecutedResult
        │   │   └── resumeCloudRecording()        → ExecutedResult
        │   │
        │   ├── getLiveTranscriptionClient() → LiveTranscriptionClient
        │   │   ├── startLiveTranscription()      → ExecutedResult
        │   │   ├── stopLiveTranscription()       → ExecutedResult
        │   │   ├── enableReceivingCaption(enable) → ExecutedResult
        │   │   └── setSpokenLanguage(language)   → ExecutedResult
        │   │
        │   ├── getLiveStreamClient()     → LiveStreamClient
        │   │   ├── startLiveStream(url, key)     → ExecutedResult
        │   │   └── stopLiveStream()              → ExecutedResult
        │   │
        │   ├── getSubsessionClient()     → SubsessionClient
        │   │   ├── createSubsessions(names)      → ExecutedResult
        │   │   ├── openSubsessions(rooms)        → ExecutedResult
        │   │   ├── closeAllSubsessions()         → ExecutedResult
        │   │   ├── broadcast(message)            → ExecutedResult
        │   │   └── getSubsessionList()           → Subsession[]
        │   │
        │   ├── getWhiteboardClient()     → WhiteboardClient
        │   │   ├── startWhiteboard(options?)     → ExecutedResult
        │   │   └── stopWhiteboard()              → ExecutedResult
        │   │
        │   ├── getBroadcastStreamingClient() → BroadcastStreamingClient
        │   │   ├── startBroadcast()              → ExecutedResult
        │   │   └── stopBroadcast()               → ExecutedResult
        │   │
        │   ├── getRealTimeMediaStreamsClient() → RealTimeMediaStreamsClient
        │   │   ├── startRealTimeMediaStream()    → ExecutedResult
        │   │   └── stopRealTimeMediaStream()     → ExecutedResult
        │   │
        │   └── getLoggerClient(options?) → LoggerClient
        │       ├── log(...)                      → void
        │       └── setLogLevel(level)            → void
        │
        └─► Level 3: Participant Object
            │
            └── Participant Interface
                ├── userId                    → number
                ├── displayName               → string
                ├── bVideoOn                  → boolean
                ├── muted                     → boolean
                ├── audio                     → '' | 'computer' | 'phone'
                ├── sharerOn                  → boolean
                ├── bShareAudioOn             → boolean
                └── isHost                    → boolean
```

---

## Key Difference from Windows SDK

| Aspect | Windows SDK | Web SDK |
|--------|-------------|---------|
| **Root Object** | `IZoomVideoSDK` | `ZoomVideo.createClient()` → `VideoClient` |
| **Feature Access** | Helpers (`getVideoHelper()`) | Stream + Clients (`getMediaStream()`, `getChatClient()`) |
| **Video Rendering** | Canvas API / Raw Data Pipe | `attachVideo()` returns VideoPlayer |
| **Events** | Delegate callbacks | `client.on('event', handler)` |
| **Depth** | 5 levels max | 4 levels max |

---

## When to Use Each Level

| Level | When | Example |
|-------|------|---------|
| **Level 0** | Before SDK init, check compatibility | `ZoomVideo.checkSystemRequirements()` |
| **Level 1** | Session lifecycle, get clients | `client.join(...)`, `client.getChatClient()` |
| **Level 2** | Media operations (Stream) | `stream.startVideo()`, `stream.attachVideo()` |
| **Level 2** | Feature-specific operations (Clients) | `chatClient.send(...)`, `recordingClient.start...()` |
| **Level 3** | Participant info | `user.bVideoOn`, `user.displayName` |

---

## Navigation by Feature

| Feature | Navigation Path |
|---------|-----------------|
| **Start camera** | `client.getMediaStream().startVideo()` |
| **Stop camera** | `client.getMediaStream().stopVideo()` |
| **Attach video** | `client.getMediaStream().attachVideo(userId, quality)` |
| **Detach video** | `client.getMediaStream().detachVideo(userId)` |
| **Switch camera** | `client.getMediaStream().switchCamera(deviceId)` |
| **Start audio** | `client.getMediaStream().startAudio()` |
| **Mute audio** | `client.getMediaStream().muteAudio()` |
| **Unmute audio** | `client.getMediaStream().unmuteAudio()` |
| **Start share** | `client.getMediaStream().startShareScreen(canvas)` |
| **Stop share** | `client.getMediaStream().stopShareScreen()` |
| **View share** | `client.getMediaStream().startShareView(canvas, userId)` |
| **Send chat** | `client.getChatClient().send(message)` |
| **Start recording** | `client.getRecordingClient().startCloudRecording()` |
| **Start transcription** | `client.getLiveTranscriptionClient().startLiveTranscription()` |
| **Send command** | `client.getCommandClient().send(text)` |
| **Get participants** | `client.getAllUser()` |
| **Get myself** | `client.getCurrentUserInfo()` |
| **Leave session** | `client.leave()` |
| **End session** | `client.leave(true)` |

---

## Event Subscription Pattern

All events are subscribed via `client.on()`:

```javascript
// Session events
client.on('connection-change', (payload) => { ... });
client.on('user-added', (payload) => { ... });
client.on('user-removed', (payload) => { ... });
client.on('user-updated', (payload) => { ... });

// Video events
client.on('peer-video-state-change', (payload) => { ... });
client.on('video-active-change', (payload) => { ... });
client.on('video-capturing-change', (payload) => { ... });

// Audio events
client.on('current-audio-change', (payload) => { ... });
client.on('active-speaker', (payload) => { ... });
client.on('host-ask-unmute-audio', (payload) => { ... });

// Share events
client.on('active-share-change', (payload) => { ... });
client.on('peer-share-state-change', (payload) => { ... });
client.on('passively-stop-share', (payload) => { ... });

// Chat events
client.on('chat-on-message', (payload) => { ... });

// Recording events
client.on('recording-change', (payload) => { ... });

// Transcription events
client.on('caption-message', (payload) => { ... });
```

---

## Critical Timing Rules

### 1. Stream is ONLY Available After Join

```javascript
// WRONG - stream is undefined
const stream = client.getMediaStream();
await client.join(...);

// CORRECT - get stream after join
await client.join(...);
const stream = client.getMediaStream();
```

### 2. Event-Driven Video Rendering

```javascript
// Listen for video changes
client.on('peer-video-state-change', async (payload) => {
  const { action, userId } = payload;
  
  if (action === 'Start') {
    const element = await stream.attachVideo(userId, VideoQuality.Video_360P);
    container.appendChild(element);
  } else {
    await stream.detachVideo(userId);
  }
});
```

### 3. Check Feature Support Before Using

```javascript
// HD Video
if (stream.isSupportHDVideo()) {
  await stream.startVideo({ hd: true });
}

// Virtual Background
if (stream.isSupportVirtualBackground()) {
  await stream.updateVirtualBackgroundImage('blur');
}

// Video Processor
if (stream.isSupportVideoProcessor()) {
  const processor = await stream.createProcessor(params);
  await stream.addProcessor(processor);
}
```

---

## Practical Rules

### 1. Get Stream After Join

```javascript
// WRONG
const stream = client.getMediaStream();  // undefined!
await client.join(...);

// CORRECT
await client.join(...);
const stream = client.getMediaStream();  // Works!
```

### 2. Check Element Type for Screen Share

```javascript
// Check which element to use
if (stream.isStartShareScreenWithVideoElement()) {
  // Use HTMLVideoElement
  await stream.startShareScreen(videoElement);
} else {
  // Use HTMLCanvasElement
  await stream.startShareScreen(canvasElement);
}
```

### 3. Render Existing Participants on Mid-Session Join

```javascript
// After joining, render existing participants
const users = client.getAllUser();
const currentUserId = client.getCurrentUserInfo().userId;

for (const user of users) {
  if (user.bVideoOn && user.userId !== currentUserId) {
    const element = await stream.attachVideo(user.userId, VideoQuality.Video_360P);
    container.appendChild(element);
  }
}
```

---

## Related Documentation

- [SDK Architecture Pattern](sdk-architecture-pattern.md) - Universal 5-step pattern
- [API Reference](../references/web-reference.md) - Complete method signatures
- [SKILL.md](../SKILL.md) - Main skill overview

---

**TL;DR**: Start at `ZoomVideo.createClient()`, get stream AFTER join, use `stream.` for media and `client.getXXXClient()` for features. Events via `client.on()`.
````

</details>
