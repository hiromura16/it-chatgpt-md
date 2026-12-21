# シングルトン・ヒアラルキー - SDK のナビゲーションマップを完成

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/linux/concepts/singleton-hierarchy.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/linux/concepts/singleton-hierarchy.md`

# シングルトン・ヒアラルキー - SDK のナビゲーションマップを完成

## 5レベルSDKの運行

Linux 用のZoomビデオ SDK は階層のシングルトンパターンに従います。この階層を理解することは、SDK全体をナビゲートする鍵です。

``````text
レベル1:SDKシングルトン
    └─ IZoomVideoSDK(CreateZoomVideoSDKObj)
        │
        ─├ レベル2:セッション情報
        │ └─ IZoomVideoSDKSession(getSessionInfo経由)
        │ └─ レベル3: ユーザ
        │ └─ IZoomVideoSDKUser[] (getMyself, getAllUsers, getRemoteUsers 経由)
        │ └─ レベル4: ユーザーパイプ
        │ ├─ IZoomVideoSDKRAwDataPipe(GetVideoPipe経由)
        │ └─ IZoomVideoSDKRAwDataPipe(GetSharePipe経由)
        │
        └─レベル2:特徴のヘルパー
            ─├ IZoomVideoSDKAudioHelper(getAudioHelper)
            ─├ IZoomVideoSDKVideoHelper(getVideoHelper)
            ─├ IZoomVideoSDKShareHelper(ゲッツシェアヘルパー)
            ─├ IZoomVideoSDKChatHelper(getChatHelper)
            ─├ IZoomVideoSDKRecordingHelper(getRecordingHelper) のリコーディング
            ─├ IZoomVideoSDKLiveStreamHelper(getLiveStreamHelper)
            ─├ IZoomVideoSDKライブトランスクリプションヘルパー(getLiveTranscriptionHelper)
            ─├ IZoomVideoSDKCmdChannel(getCmdChannel)
            ─├ IZoomVideoSDKPhoneHelper(getPhoneHelper)
            ─├ IZoomVideoSDKCRCHelper(getCRCHelper)
            ─├ IZoomVideoSDKホワイトボードヘルパー(getWhiteboardHelper)
            ─├ IZoomVideoSDKサブセッションヘルパー(getSubSessionHelper)
            └ 設定ヘルパー
                ─├ IZoomVideoSDKAudioSettingHelper(getAudioSettingHelper)の動画を視聴
                ─├ IZoomVideoSDKVideoSettingHelper(getVideoSettingHelper) の動画設定ヘルパー
                └─ IZoomVideoSDKShareSettingHelper(getShareSettingHelper)の動画をシェアする
``````

---

## レベル1:SDKシングルトン

**エントリーポイント** : すべてが始まる場所

``````text
// SDKオブジェクトの作成
IZoomVideoSDK* video_sdk_obj = CreateZoomVideoSDKObj();

// 初期化
ZoomVideoSDKInitParams init_params;
init_params.domain = "https://zoom.us";
init_params.enableLog = true;
init_params.logFilePrefix = "bot";
init_params.videoRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.shareRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.audioRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;

video_sdk_obj->initialize(init_params);

// セッションに参加する
ZoomVideoSDKSessionContext ctx;
ctx.sessionName = "my-session";
ctx.userName = "Bot";
ctx.token = "jwt-token";

IZoomVideoSDKSession* session = video_sdk_obj->joinSession(ctx);

// クリーンアップ
video_sdk_obj->leaveSession(false);
video_sdk_obj->cleanup();
DestroyZoomVideoSDKObj();
``````

**キーメソッド**:
- `initialize()` - 他のSDK操作の前に呼び出される必要があります
- `joinSession()` - セッションに参加するか、または作成する
- `leaveSession(bool endSession)` - 退会(ホストは全員で終わることができます)
- `cleanup()` - SDK リソースのリリース
- `addListener()` / `removeListener()` - イベントコールバックを登録する
- `isInSession()` - セッション中のかどうか確認
- `getSessionInfo()` - アクセスレベル2:セッション
- `get*Helper()` - アクセスレベル2:機能ヘルパー

---

## レベル2A:セッション情報

**目的** : セッションレベルの情報とユーザーにアクセスします。

``````text
IZoomVideoSDKSession* session = video_sdk_obj->getSessionInfo();
``````

**キーメソッド**:
``````text
// 現在のユーザ
IZoomVideoSDKUser* myself = session->getMyself();

// 利用者(自己を含む)
IVideoSDKVector<IZoomVideoSDKUser*>* all = session->getAllUsers();

// リモートユーザーのみ(自己を除く)
IVideoSDKVector<IZoomVideoSDKUser*>* remote = session->getRemoteUsers();

// セッション情報
const char* sessionName = session->getSessionName();
const char* sessionID = session->getSessionID();
const char* sessionPassword = session->getSessionPassword();
const char* sessionHost = session->getSessionHost();
``````

---

## レベル2B:特徴のヘルパー

機能ヘルパーは、ストリームとアクションを制御します。 他のユーザーのストリームをコントロールしません。

### オーディオヘルパー

**目的** : 音声(マイク、スピーカー、ミュート)の制御

``````text
IZoomVideoSDKAudioHelper* audio = video_sdk_obj->getAudioHelper();

// オーディオの起動/停止
audio->startAudio();
audio->stopAudio();

// 自分でミュート/アンミュート
audio->muteAudio(true);
audio->unmuteAudio();

// 生のオーディオコールバックを購読
audio->subscribe();
audio->unSubscribe();

// デバイス管理
IVideoSDKVector<IZoomVideoSDKMicDevice*>* mics = audio->getMicList();
IVideoSDKVector<IZoomVideoSDKSpeakerDevice*>* speakers = audio->getSpeakerList();
audio->selectMic(deviceID);
audio->selectSpeaker(deviceID);
``````

**主要インサイト** : 他人の音声を受信するには、`subscribe()` で購読し、 `IZoomVideoSDKDelegate` で音声コールバックを実行します。

### ビデオヘルパー

**目的** : ビデオをコントロール(カメラ)

``````text
IZoomVideoSDKVideoHelper* video = video_sdk_obj->getVideoHelper();

// スタート/停止ビデオ
video->startVideo();
video->stopVideo();

// カメラ管理
IVideoSDKVector<IZoomVideoSDKCameraDevice*>* cameras = video->getCameraList();
video->selectCamera(deviceID);

// ビデオ設定
video->rotateMyVideo(90);  // 0, 90, 180, 270
``````

**主要インサイト** : 他人の動画を受信するには、その `GetVideoPipe()` を購読します。

### シェアヘルパー

**目的** : 画面共有の制御

``````text
IZoomVideoSDKShareHelper* share = video_sdk_obj->getShareHelper();

// スタート/ストップ画面共有
share->startShare();
share->stopShare();

// カスタムシェアソース
IZoomVideoSDKShareSource* source = new MyShareSource();
share->startSharingExternalSource(source);

// シェアステータス
bool isSharing = share->isSharingOut();
bool canShare = share->isSharingOut() == false;
``````

**主要インサイト** : 他人のシェアを受け取るため、購読する `GetSharePipe()` .

### チャットヘルパー

**目的** : チャットメッセージの送信/受信

``````text
IZoomVideoSDKChatHelper* chat = video_sdk_obj->getChatHelper();

// メッセージの送信
chat->sendChatToAll("Hello everyone!");
chat->sendChatToUser(user, "Private message");

// メッセージの削除(ホストのみ)
chat->deleteChatMessage(messageID);

// 特典をチェック
ZoomVideoSDKChatPrivilegeType priv = chat->getChatPrivilege();
``````

**インフォメーション** : 退役軍人で `onChatNewMessageNotify()` を実行します。

### 記録ヘルパー

**目的** : クラウド録画制御

``````text
IZoomVideoSDKRecordingHelper* rec = video_sdk_obj->getRecordingHelper();

// 許可をチェックする
ZoomVideoSDKErrors canRecord = rec->canStartRecording();

if (canRecord == ZoomVideoSDKErrors_Success) {
    // 録音開始
    rec->startCloudRecording();
}

// 録画を停止する
rec->stopCloudRecording();

// Pause/resume
rec->pauseCloudRecording();
rec->resumeCloudRecording();

// ステータスの確認
bool isRecording = rec->isCloudRecording();
``````

**受入状況** : 退役軍人で `onCloudRecordingStatus()` を実行します。

### ライブストリームヘルパー

**目的** : RTMPライブストリーミング

``````text
IZoomVideoSDKLiveStreamHelper* stream = video_sdk_obj->getLiveStreamHelper();

// 許可をチェックする
ZoomVideoSDKErrors canStream = stream->canStartLiveStream();

if (canStream == ZoomVideoSDKErrors_Success) {
    // ライブストリームを開始する
    stream->startLiveStream("rtmp://...", "stream-key", "broadcast-url");
}

// ストリームをストップ
stream->stopLiveStream();

// ステータスの確認
bool isStreaming = stream->isInLiveStreamingMode();
``````

**受入状況** : 退役軍人で `onLiveStreamStatusChanged()` を実行します。

### ライブトランスクリプションヘルパー

**目的** : リアルタイムの音声をテキストに変換します。

``````text
IZoomVideoSDKLiveTranscriptionHelper* trans = video_sdk_obj->getLiveTranscriptionHelper();

// 許可をチェックする
bool canStart = trans->canStartLiveTranscription();

if (canStart) {
    // 転写開始
    trans->startLiveTranscription();
}

// 転写を阻止する
trans->stopLiveTranscription();

// 設定言語
IVideoSDKVector<ILiveTranscriptionLanguage*>* langs = trans->getAvailableSpokenLanguages();
trans->setSpokenLanguage(langs->GetItem(0)->getLTTLanguageID());
``````

**メッセージを受け取る** : 退役軍人で `onLiveTranscriptionMsgInfoReceived()` を実行します。

### コマンド・チャネル

**目的** : 参加者間のカスタムコマンドメッセージング。

``````text
IZoomVideoSDKCmdChannel* cmd = video_sdk_obj->getCmdChannel();

// ユーザにコマンドを送信
cmd->sendCommand(user, "custom-command-data");
``````

**インフォメーション** : 退役軍人で `onCommandReceived()` を実行します。

### 電話でのヘルプ

**目的** : PSTNダイヤルアウト

``````text
IZoomVideoSDKPhoneHelper* phone = video_sdk_obj->getPhoneHelper();

// 支援国をゲット
IVideoSDKVector<IZoomVideoSDKPhoneSupportCountryInfo*>* countries = phone->getSupportCountryInfo();

// お電話でのお問い合わせ
phone->inviteByPhone(countryCode, phoneNumber, displayName);

// 招待状をキャンセル
phone->cancelInviteByPhone(success_callback, fail_callback);
``````

### 設定ヘルパー

**目的** : 設定 audio/video/share 設定.

``````text
// オーディオ設定
IZoomVideoSDKAudioSettingHelper* audioSettings = video_sdk_obj->getAudioSettingHelper();
audioSettings->setMicVolume(volume);
audioSettings->setSpeakerVolume(volume);

// ビデオ設定
IZoomVideoSDKVideoSettingHelper* videoSettings = video_sdk_obj->getVideoSettingHelper();
videoSettings->setOriginalSizeMode(true);

// 共有設定
IZoomVideoSDKShareSettingHelper* shareSettings = video_sdk_obj->getShareSettingHelper();
``````

---

## レベル3:ユーザー

**目的** : 個々のユーザーオブジェクトにアクセスします。

``````text
// 現在のユーザーを取得する
IZoomVideoSDKUser* myself = video_sdk_obj->getSessionInfo()->getMyself();

// すべてのユーザーをゲット
IVideoSDKVector<IZoomVideoSDKUser*>* users = video_sdk_obj->getSessionInfo()->getAllUsers();

// ユーザーの反復
for (int i = 0; i < users->GetCount(); i++) {
    IZoomVideoSDKUser* user = users->GetItem(i);
    
    const char* name = user->getUserName();
    bool isHost = user->isHost();
    bool isManager = user->isManager();
}
``````

**ユーザーメソッド**:
``````text
// ユーザー情報
const char* getUserName();
const char* getUserGuid();
bool isHost();
bool isManager();

// ビデオステータス
IZoomVideoSDKRawDataPipe* GetVideoPipe();  // レベル4

// 音声ステータス 
IZoomVideoSDKAudioStatus* getAudioStatus();

// シェアステータス
IZoomVideoSDKRawDataPipe* GetSharePipe();  // レベル4
``````

---

## レベル4: ユーザーパイプ

**目的** : 特定のユーザーから生のビデオ/共有データを購読します。

### ビデオパイプ

``````text
IZoomVideoSDKUser* user = /* セッションから取得 */;
IZoomVideoSDKRawDataPipe* videoPipe = user->GetVideoPipe();

// ユーザーの動画を購読する
class VideoDelegate : public IZoomVideoSDKRawDataPipeDelegate {
    void onRawDataFrameReceived(YUVRawDataI420* data) override {
        // YUV420フレーム
    }
    
    void onRawDataStatusChanged(RawDataStatus status) override {
        // ビデオオン/オフ
    }
};

videoPipe->subscribe(ZoomVideoSDKResolution_720P, new VideoDelegate());

// 購読解除
videoPipe->unSubscribe();
``````

### シェアパイプ

``````text
IZoomVideoSDKUser* user = /* セッションから取得 */;
IZoomVideoSDKRawDataPipe* sharePipe = user->GetSharePipe();

// ユーザーの共有(動画として同じパターン)を購読
sharePipe->subscribe(ZoomVideoSDKResolution_1080P, new ShareDelegate());
``````

---

## ナビゲーションパターン

### パターン:特徴→ヘルパー

**「Xをやりたい」** → Xを制御するヘルパーを見つけます。

| 募集職種 | ナビゲートへ... |
|-----------|---------------|
| オーディオの開始 | `getAudioHelper()->startAudio()` |
| ビデオを始める | `getVideoHelper()->startVideo()` |
| 画面を共有する | `getShareHelper()->startShare()` |
| チャットを送信 | `getChatHelper()->sendChatToAll()` |
| 録音開始 | `getRecordingHelper()->startCloudRecording()` |
| ライブストリームを開始する | `getLiveStreamHelper()->startLiveStream()` |
| 転写開始 | `getLiveTranscriptionHelper()->startLiveTranscription()` |

### パターン: 受信データ → パイプ

**「他人からXを受信したい」** → ユーザパイプの登録、または、デリゲートコールバックを実行します。

| 受けたい... | ナビゲートへ... |
|-------------------|---------------|
| その他'動画(raw) | `user->GetVideoPipe()->subscribe()` |
| その他シェア(raw) | `user->GetSharePipe()->subscribe()` |
| ミックスオーディオ(raw) | `getAudioHelper()->subscribe()` + `onMixedAudioRawDataReceived()` |
| ユーザオーディオ(raw) | `getAudioHelper()->subscribe()` + `onOneWayAudioRawDataReceived()` |
| チャットメッセージ | 導入事例 `onChatNewMessageNotify()` |
| コマンド | 導入事例 `onCommandReceived()` |

### パターン:仮想デバイス → セッションコンテキスト

**「カスタムデータを注入したい」** → セッションコンテキストで仮想デバイスを設定 BEFORE が結合します。

| 注射したい... | ナビゲートへ... |
|------------------|---------------|
| カスタムオーディオ(マイク) | `session_context.virtualAudioMic = new MyMic()` |
| カスタムビデオ | `session_context.externalVideoSource = new MyVideo()` |
| バーチャルスピーカー(ヘッドレス) | `session_context.virtualAudioSpeaker = new MySpeaker()` |
| カスタムシェア | `getShareHelper()->startSharingExternalSource(source)` |

---

## 早見表

### SDK オブジェクトの取得
``````text
IZoomVideoSDK* sdk = CreateZoomVideoSDKObj();
``````

### セッションをゲット
``````text
IZoomVideoSDKSession* session = sdk->getSessionInfo();
``````

### ユーザ登録
``````text
IZoomVideoSDKUser* myself = session->getMyself();
IVideoSDKVector<IZoomVideoSDKUser*>* all = session->getAllUsers();
IVideoSDKVector<IZoomVideoSDKUser*>* remote = session->getRemoteUsers();
``````

### ヘルパーをゲット
``````text
IZoomVideoSDKAudioHelper* audio = sdk->getAudioHelper();
IZoomVideoSDKVideoHelper* video = sdk->getVideoHelper();
IZoomVideoSDKShareHelper* share = sdk->getShareHelper();
IZoomVideoSDKChatHelper* chat = sdk->getChatHelper();
IZoomVideoSDKRecordingHelper* rec = sdk->getRecordingHelper();
IZoomVideoSDKLiveStreamHelper* stream = sdk->getLiveStreamHelper();
IZoomVideoSDKLiveTranscriptionHelper* trans = sdk->getLiveTranscriptionHelper();
IZoomVideoSDKCmdChannel* cmd = sdk->getCmdChannel();
``````

### パイプを取得する
``````text
IZoomVideoSDKRawDataPipe* videoPipe = user->GetVideoPipe();
IZoomVideoSDKRawDataPipe* sharePipe = user->GetSharePipe();
``````

---

## 完全な運行例

``````text
// レベル1:SDKシングルトン
IZoomVideoSDK* sdk = CreateZoomVideoSDKObj();
sdk->initialize(init_params);
sdk->joinSession(session_context);

// レベル2A:セッション情報
IZoomVideoSDKSession* session = sdk->getSessionInfo();

// レベル3:ユーザー
IZoomVideoSDKUser* myself = session->getMyself();
IVideoSDKVector<IZoomVideoSDKUser*>* remote = session->getRemoteUsers();

// レベル4:リモートユーザーのビデオに購読する
IZoomVideoSDKUser* remoteUser = remote->GetItem(0);
IZoomVideoSDKRawDataPipe* videoPipe = remoteUser->GetVideoPipe();
videoPipe->subscribe(ZoomVideoSDKResolution_720P, videoDelegate);

// レベル2B:オーディオをコントロール
IZoomVideoSDKAudioHelper* audio = sdk->getAudioHelper();
audio->startAudio();
audio->subscribe();  // 生のオーディオコールバック用

// レベル2B:ビデオの制御
IZoomVideoSDKVideoHelper* video = sdk->getVideoHelper();
video->startVideo();

// Level 2B:チャットを送信
IZoomVideoSDKChatHelper* chat = sdk->getChatHelper();
chat->sendChatToAll("Hello!");

// レベル2B:録音開始
IZoomVideoSDKRecordingHelper* rec = sdk->getRecordingHelper();
if (rec->canStartRecording() == ZoomVideoSDKErrors_Success) {
    rec->startCloudRecording();
}
``````

---

## 関連資料

- [SDK 建築パターン](sdk-architecture-pattern.md) - ユニバーサル3段パターン
- [API リファレンス](../references/linux-reference.md) - API のドキュメントを完成
- [セッション参加パターン](../examples/session-join-pattern.md) - ワーキングセッションのコード

---

<details>
<summary>原文を開く</summary>

````text
# Singleton Hierarchy - Complete SDK Navigation Map

## 5-Level SDK Navigation

The Zoom Video SDK for Linux follows a hierarchical singleton pattern. Understanding this hierarchy is the key to navigating the entire SDK.

```
Level 1: SDK Singleton
    └─ IZoomVideoSDK (CreateZoomVideoSDKObj)
        │
        ├─ Level 2: Session Info
        │   └─ IZoomVideoSDKSession (via getSessionInfo)
        │       └─ Level 3: Users
        │           └─ IZoomVideoSDKUser[] (via getMyself, getAllUsers, getRemoteUsers)
        │               └─ Level 4: User Pipes
        │                   ├─ IZoomVideoSDKRawDataPipe (via GetVideoPipe)
        │                   └─ IZoomVideoSDKRawDataPipe (via GetSharePipe)
        │
        └─ Level 2: Feature Helpers
            ├─ IZoomVideoSDKAudioHelper (getAudioHelper)
            ├─ IZoomVideoSDKVideoHelper (getVideoHelper)
            ├─ IZoomVideoSDKShareHelper (getShareHelper)
            ├─ IZoomVideoSDKChatHelper (getChatHelper)
            ├─ IZoomVideoSDKRecordingHelper (getRecordingHelper)
            ├─ IZoomVideoSDKLiveStreamHelper (getLiveStreamHelper)
            ├─ IZoomVideoSDKLiveTranscriptionHelper (getLiveTranscriptionHelper)
            ├─ IZoomVideoSDKCmdChannel (getCmdChannel)
            ├─ IZoomVideoSDKPhoneHelper (getPhoneHelper)
            ├─ IZoomVideoSDKCRCHelper (getCRCHelper)
            ├─ IZoomVideoSDKWhiteboardHelper (getWhiteboardHelper)
            ├─ IZoomVideoSDKSubSessionHelper (getSubSessionHelper)
            └─ Settings Helpers
                ├─ IZoomVideoSDKAudioSettingHelper (getAudioSettingHelper)
                ├─ IZoomVideoSDKVideoSettingHelper (getVideoSettingHelper)
                └─ IZoomVideoSDKShareSettingHelper (getShareSettingHelper)
```

---

## Level 1: SDK Singleton

**Entry Point**: This is where everything starts.

```cpp
// Create SDK object
IZoomVideoSDK* video_sdk_obj = CreateZoomVideoSDKObj();

// Initialize
ZoomVideoSDKInitParams init_params;
init_params.domain = "https://zoom.us";
init_params.enableLog = true;
init_params.logFilePrefix = "bot";
init_params.videoRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.shareRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.audioRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;

video_sdk_obj->initialize(init_params);

// Join session
ZoomVideoSDKSessionContext ctx;
ctx.sessionName = "my-session";
ctx.userName = "Bot";
ctx.token = "jwt-token";

IZoomVideoSDKSession* session = video_sdk_obj->joinSession(ctx);

// Cleanup
video_sdk_obj->leaveSession(false);
video_sdk_obj->cleanup();
DestroyZoomVideoSDKObj();
```

**Key Methods**:
- `initialize()` - Must be called before any other SDK operations
- `joinSession()` - Join or create a session
- `leaveSession(bool endSession)` - Leave session (host can end for all)
- `cleanup()` - Release SDK resources
- `addListener()` / `removeListener()` - Register event callbacks
- `isInSession()` - Check if currently in a session
- `getSessionInfo()` - Access Level 2: Session
- `get*Helper()` - Access Level 2: Feature Helpers

---

## Level 2A: Session Info

**Purpose**: Access session-level information and users.

```cpp
IZoomVideoSDKSession* session = video_sdk_obj->getSessionInfo();
```

**Key Methods**:
```cpp
// Current user
IZoomVideoSDKUser* myself = session->getMyself();

// All users (including self)
IVideoSDKVector<IZoomVideoSDKUser*>* all = session->getAllUsers();

// Remote users only (excluding self)
IVideoSDKVector<IZoomVideoSDKUser*>* remote = session->getRemoteUsers();

// Session info
const char* sessionName = session->getSessionName();
const char* sessionID = session->getSessionID();
const char* sessionPassword = session->getSessionPassword();
const char* sessionHost = session->getSessionHost();
```

---

## Level 2B: Feature Helpers

Feature helpers control YOUR streams and actions. They do NOT control other users' streams.

### Audio Helper

**Purpose**: Control YOUR audio (mic, speaker, mute).

```cpp
IZoomVideoSDKAudioHelper* audio = video_sdk_obj->getAudioHelper();

// Start/stop your audio
audio->startAudio();
audio->stopAudio();

// Mute/unmute yourself
audio->muteAudio(true);
audio->unmuteAudio();

// Subscribe to raw audio callbacks
audio->subscribe();
audio->unSubscribe();

// Device management
IVideoSDKVector<IZoomVideoSDKMicDevice*>* mics = audio->getMicList();
IVideoSDKVector<IZoomVideoSDKSpeakerDevice*>* speakers = audio->getSpeakerList();
audio->selectMic(deviceID);
audio->selectSpeaker(deviceID);
```

**Key Insight**: To receive others' audio, subscribe via `subscribe()` and implement audio callbacks in `IZoomVideoSDKDelegate`.

### Video Helper

**Purpose**: Control YOUR video (camera).

```cpp
IZoomVideoSDKVideoHelper* video = video_sdk_obj->getVideoHelper();

// Start/stop your video
video->startVideo();
video->stopVideo();

// Camera management
IVideoSDKVector<IZoomVideoSDKCameraDevice*>* cameras = video->getCameraList();
video->selectCamera(deviceID);

// Video settings
video->rotateMyVideo(90);  // 0, 90, 180, 270
```

**Key Insight**: To receive others' video, subscribe to their `GetVideoPipe()`.

### Share Helper

**Purpose**: Control YOUR screen share.

```cpp
IZoomVideoSDKShareHelper* share = video_sdk_obj->getShareHelper();

// Start/stop screen share
share->startShare();
share->stopShare();

// Custom share source
IZoomVideoSDKShareSource* source = new MyShareSource();
share->startSharingExternalSource(source);

// Share status
bool isSharing = share->isSharingOut();
bool canShare = share->isSharingOut() == false;
```

**Key Insight**: To receive others' share, subscribe to their `GetSharePipe()`.

### Chat Helper

**Purpose**: Send/receive chat messages.

```cpp
IZoomVideoSDKChatHelper* chat = video_sdk_obj->getChatHelper();

// Send messages
chat->sendChatToAll("Hello everyone!");
chat->sendChatToUser(user, "Private message");

// Delete messages (host only)
chat->deleteChatMessage(messageID);

// Check privileges
ZoomVideoSDKChatPrivilegeType priv = chat->getChatPrivilege();
```

**Receive**: Implement `onChatNewMessageNotify()` in delegate.

### Recording Helper

**Purpose**: Cloud recording control.

```cpp
IZoomVideoSDKRecordingHelper* rec = video_sdk_obj->getRecordingHelper();

// Check permissions
ZoomVideoSDKErrors canRecord = rec->canStartRecording();

if (canRecord == ZoomVideoSDKErrors_Success) {
    // Start recording
    rec->startCloudRecording();
}

// Stop recording
rec->stopCloudRecording();

// Pause/resume
rec->pauseCloudRecording();
rec->resumeCloudRecording();

// Check status
bool isRecording = rec->isCloudRecording();
```

**Receive status**: Implement `onCloudRecordingStatus()` in delegate.

### Live Stream Helper

**Purpose**: RTMP live streaming.

```cpp
IZoomVideoSDKLiveStreamHelper* stream = video_sdk_obj->getLiveStreamHelper();

// Check permissions
ZoomVideoSDKErrors canStream = stream->canStartLiveStream();

if (canStream == ZoomVideoSDKErrors_Success) {
    // Start live stream
    stream->startLiveStream("rtmp://...", "stream-key", "broadcast-url");
}

// Stop stream
stream->stopLiveStream();

// Check status
bool isStreaming = stream->isInLiveStreamingMode();
```

**Receive status**: Implement `onLiveStreamStatusChanged()` in delegate.

### Live Transcription Helper

**Purpose**: Real-time speech-to-text.

```cpp
IZoomVideoSDKLiveTranscriptionHelper* trans = video_sdk_obj->getLiveTranscriptionHelper();

// Check permissions
bool canStart = trans->canStartLiveTranscription();

if (canStart) {
    // Start transcription
    trans->startLiveTranscription();
}

// Stop transcription
trans->stopLiveTranscription();

// Set language
IVideoSDKVector<ILiveTranscriptionLanguage*>* langs = trans->getAvailableSpokenLanguages();
trans->setSpokenLanguage(langs->GetItem(0)->getLTTLanguageID());
```

**Receive messages**: Implement `onLiveTranscriptionMsgInfoReceived()` in delegate.

### Command Channel

**Purpose**: Custom command messaging between participants.

```cpp
IZoomVideoSDKCmdChannel* cmd = video_sdk_obj->getCmdChannel();

// Send command to user
cmd->sendCommand(user, "custom-command-data");
```

**Receive**: Implement `onCommandReceived()` in delegate.

### Phone Helper

**Purpose**: PSTN dial-out.

```cpp
IZoomVideoSDKPhoneHelper* phone = video_sdk_obj->getPhoneHelper();

// Get supported countries
IVideoSDKVector<IZoomVideoSDKPhoneSupportCountryInfo*>* countries = phone->getSupportCountryInfo();

// Invite by phone
phone->inviteByPhone(countryCode, phoneNumber, displayName);

// Cancel invitation
phone->cancelInviteByPhone(success_callback, fail_callback);
```

### Settings Helpers

**Purpose**: Configure audio/video/share settings.

```cpp
// Audio settings
IZoomVideoSDKAudioSettingHelper* audioSettings = video_sdk_obj->getAudioSettingHelper();
audioSettings->setMicVolume(volume);
audioSettings->setSpeakerVolume(volume);

// Video settings
IZoomVideoSDKVideoSettingHelper* videoSettings = video_sdk_obj->getVideoSettingHelper();
videoSettings->setOriginalSizeMode(true);

// Share settings
IZoomVideoSDKShareSettingHelper* shareSettings = video_sdk_obj->getShareSettingHelper();
```

---

## Level 3: Users

**Purpose**: Access individual user objects.

```cpp
// Get current user
IZoomVideoSDKUser* myself = video_sdk_obj->getSessionInfo()->getMyself();

// Get all users
IVideoSDKVector<IZoomVideoSDKUser*>* users = video_sdk_obj->getSessionInfo()->getAllUsers();

// Iterate users
for (int i = 0; i < users->GetCount(); i++) {
    IZoomVideoSDKUser* user = users->GetItem(i);
    
    const char* name = user->getUserName();
    bool isHost = user->isHost();
    bool isManager = user->isManager();
}
```

**User Methods**:
```cpp
// User info
const char* getUserName();
const char* getUserGuid();
bool isHost();
bool isManager();

// Video status
IZoomVideoSDKRawDataPipe* GetVideoPipe();  // Level 4

// Audio status  
IZoomVideoSDKAudioStatus* getAudioStatus();

// Share status
IZoomVideoSDKRawDataPipe* GetSharePipe();  // Level 4
```

---

## Level 4: User Pipes

**Purpose**: Subscribe to raw video/share data from specific users.

### Video Pipe

```cpp
IZoomVideoSDKUser* user = /* get from session */;
IZoomVideoSDKRawDataPipe* videoPipe = user->GetVideoPipe();

// Subscribe to user's video
class VideoDelegate : public IZoomVideoSDKRawDataPipeDelegate {
    void onRawDataFrameReceived(YUVRawDataI420* data) override {
        // Process YUV420 frame
    }
    
    void onRawDataStatusChanged(RawDataStatus status) override {
        // Video on/off
    }
};

videoPipe->subscribe(ZoomVideoSDKResolution_720P, new VideoDelegate());

// Unsubscribe
videoPipe->unSubscribe();
```

### Share Pipe

```cpp
IZoomVideoSDKUser* user = /* get from session */;
IZoomVideoSDKRawDataPipe* sharePipe = user->GetSharePipe();

// Subscribe to user's share (same pattern as video)
sharePipe->subscribe(ZoomVideoSDKResolution_1080P, new ShareDelegate());
```

---

## Navigation Patterns

### Pattern: Feature → Helper

**"I want to do X"** → Find the helper that controls X.

| Want to... | Navigate to... |
|-----------|---------------|
| Start my audio | `getAudioHelper()->startAudio()` |
| Start my video | `getVideoHelper()->startVideo()` |
| Share my screen | `getShareHelper()->startShare()` |
| Send chat | `getChatHelper()->sendChatToAll()` |
| Start recording | `getRecordingHelper()->startCloudRecording()` |
| Start live stream | `getLiveStreamHelper()->startLiveStream()` |
| Start transcription | `getLiveTranscriptionHelper()->startLiveTranscription()` |

### Pattern: Receive Data → Pipes

**"I want to receive X from others"** → Subscribe to user pipes or implement delegate callbacks.

| Want to receive... | Navigate to... |
|-------------------|---------------|
| Others' video (raw) | `user->GetVideoPipe()->subscribe()` |
| Others' share (raw) | `user->GetSharePipe()->subscribe()` |
| Mixed audio (raw) | `getAudioHelper()->subscribe()` + `onMixedAudioRawDataReceived()` |
| Per-user audio (raw) | `getAudioHelper()->subscribe()` + `onOneWayAudioRawDataReceived()` |
| Chat messages | Implement `onChatNewMessageNotify()` |
| Commands | Implement `onCommandReceived()` |

### Pattern: Virtual Devices → Session Context

**"I want to inject custom data"** → Set virtual devices in session context BEFORE joining.

| Want to inject... | Navigate to... |
|------------------|---------------|
| Custom audio (mic) | `session_context.virtualAudioMic = new MyMic()` |
| Custom video | `session_context.externalVideoSource = new MyVideo()` |
| Virtual speaker (headless) | `session_context.virtualAudioSpeaker = new MySpeaker()` |
| Custom share | `getShareHelper()->startSharingExternalSource(source)` |

---

## Quick Reference

### Get SDK Object
```cpp
IZoomVideoSDK* sdk = CreateZoomVideoSDKObj();
```

### Get Session
```cpp
IZoomVideoSDKSession* session = sdk->getSessionInfo();
```

### Get Users
```cpp
IZoomVideoSDKUser* myself = session->getMyself();
IVideoSDKVector<IZoomVideoSDKUser*>* all = session->getAllUsers();
IVideoSDKVector<IZoomVideoSDKUser*>* remote = session->getRemoteUsers();
```

### Get Helpers
```cpp
IZoomVideoSDKAudioHelper* audio = sdk->getAudioHelper();
IZoomVideoSDKVideoHelper* video = sdk->getVideoHelper();
IZoomVideoSDKShareHelper* share = sdk->getShareHelper();
IZoomVideoSDKChatHelper* chat = sdk->getChatHelper();
IZoomVideoSDKRecordingHelper* rec = sdk->getRecordingHelper();
IZoomVideoSDKLiveStreamHelper* stream = sdk->getLiveStreamHelper();
IZoomVideoSDKLiveTranscriptionHelper* trans = sdk->getLiveTranscriptionHelper();
IZoomVideoSDKCmdChannel* cmd = sdk->getCmdChannel();
```

### Get Pipes
```cpp
IZoomVideoSDKRawDataPipe* videoPipe = user->GetVideoPipe();
IZoomVideoSDKRawDataPipe* sharePipe = user->GetSharePipe();
```

---

## Complete Navigation Example

```cpp
// Level 1: SDK Singleton
IZoomVideoSDK* sdk = CreateZoomVideoSDKObj();
sdk->initialize(init_params);
sdk->joinSession(session_context);

// Level 2A: Session Info
IZoomVideoSDKSession* session = sdk->getSessionInfo();

// Level 3: Users
IZoomVideoSDKUser* myself = session->getMyself();
IVideoSDKVector<IZoomVideoSDKUser*>* remote = session->getRemoteUsers();

// Level 4: Subscribe to remote user's video
IZoomVideoSDKUser* remoteUser = remote->GetItem(0);
IZoomVideoSDKRawDataPipe* videoPipe = remoteUser->GetVideoPipe();
videoPipe->subscribe(ZoomVideoSDKResolution_720P, videoDelegate);

// Level 2B: Control my audio
IZoomVideoSDKAudioHelper* audio = sdk->getAudioHelper();
audio->startAudio();
audio->subscribe();  // For raw audio callbacks

// Level 2B: Control my video
IZoomVideoSDKVideoHelper* video = sdk->getVideoHelper();
video->startVideo();

// Level 2B: Send chat
IZoomVideoSDKChatHelper* chat = sdk->getChatHelper();
chat->sendChatToAll("Hello!");

// Level 2B: Start recording
IZoomVideoSDKRecordingHelper* rec = sdk->getRecordingHelper();
if (rec->canStartRecording() == ZoomVideoSDKErrors_Success) {
    rec->startCloudRecording();
}
```

---

## See Also

- **[SDK Architecture Pattern](sdk-architecture-pattern.md)** - Universal 3-step pattern
- **[API Reference](../references/linux-reference.md)** - Complete API documentation
- **[Session Join Pattern](../examples/session-join-pattern.md)** - Working session join code
````

</details>
