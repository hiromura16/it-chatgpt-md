# シングルトン・ヒエラルキー:ナビゲーションガイド

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/windows/concepts/singleton-hierarchy.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/windows/concepts/singleton-hierarchy.md`

# シングルトン・ヒエラルキー:ナビゲーションガイド

## 概要

Zoom Video SDK は、root SDK オブジェクトから特定の機能に移動するシングルトンのツリー **サービスロケータパターン** を使用します。オブジェクトをビルドしないので、それらに悪影響を及ぼします。

``````text
行きたい... ナビゲートする...
─────────────────────────────────────────────────────
カメラの IZoomVideoSDK → IZoomVideoSDKVideoHelper を起動します。
ユーザーIZoomVideoSDK → IZoomVideoSDKAudioHelperをミュート
ビデオ IZoomVideoSDKUser → IZoomVideoSDKCanvas を購読します
生YUVフレームIZoomVideoSDKUser → IZoomVideoSDKRAwDataPipeを入手
チャットメッセージを送信する IZoomVideoSDK → IZoomVideoSDKChatHelper
画面共有を開始する IZoomVideoSDK → IZoomVideoSDKShareHelper
リモート共有 IZoomVideoSDKShareAction →subscribeWithView()
``````

---

## 完全な階層(5レベル深い)

``````text
レベル0: グローバル工場機能
│
─── 宇宙映像SDK*
    │
    ─├ 壁紙レベル1:セッション&ライフサイクル
    │ ├── 初期化(パラメータ) → ZoomVideoSDKErrors
    │ ├── 参加セッション(コンテキスト) → IZoomVideoSDKSession*
    │ ├── はさみ(end) → ZoomVideoSDKErrors
    │ ├── ドレッサー(デリゲート) → void
    │ ├── GetSessionInfo() → IZoomVideoSDKSession*
    │ └── は、インセッション() → ボロ
    │
    ─├ レベル1:コアヘルパー(ストリームの制御)
    │ ├── GetVideoHelper() → IZoomVideoSDKVideoHelper*
    │ ├── スタート動画() / stopVideo()
    │ ├── スイッチカメラ(deviceId)
    │ ├── ゲッキカメラリスト() → IVideoSDKVector `<IZoomVideoSDKCameraDevice*>` *
    │ │ └─ 壁紙レベル4: IZoomVideoSDKCameraDevice
    │ │ ├── ゲデヴィス()
    │ │ ├── getDeviceName()
    │ │ └── は、選択デバイス()
    │ └── スタート動画CanvasPreview(hwnd, aspect, Resolution)
    │   │
    │ ├──ゲノムヘルパー() → IZoomVideoSDKAudioHelper*
    │ ├── スタートアウディオ() / stopAudio()
    │ ├── ミュートアウディオ(ユーザー)/ unmuteAudio(ユーザー)
    │ ├── getMicList() → IVideoSDKVector `<IZoomVideoSDKMicDevice*>` *
    │ │ └─ 壁紙レベル4: IZoomVideoSDKMicDevice
    │ ├── GetSpeakerList() → IVideoSDKVector `<IZoomVideoSDKSpeakerDevice*>` *
    │ │ └─ 壁紙レベル4: IZoomVideoSDKSpeakerDevice
    │ └── セレクトマイク() / selectSpeaker()
    │   │
    │ ├── GetShareHelper() → IZoomVideoSDKShareHelper*
    │ ├── スタートシェアスクリーン(モノイド)
    │ ├── スタートシェアビュー(hwnd)
    │ ├── スタートコンピューテルアウディオ()
    │ ├── スタートアップ・エクスターナルソース(source)
    │ ├──ストップシェア()
    │ ├── isOtherSharing() / isSharingOut()
    │ ├── ロックシェア(ロック) / isShareLocked()
    │ ├── 有効マルチシェア(enable)
    │ └── GetWhiteboardHelper() → IZoomVideoSDKWhiteboardHelper*
    │   │
    │ ├── ゲッチャヘルパー() → IZoomVideoSDKChatHelper*
    │ ├──チャットToAll(メッセージ)
    │ └──チャットToUser(ユーザー、メッセージ)
    │   │
    │ ├── GetUserHelper() → IZoomVideoSDKUserHelper*
    │ ├──削除ユーザ(user)
    │ ├── makeHost(ユーザー)
    │ ├── makeManager(ユーザー)
    │ └── 変更名(ユーザ名、名前)
    │   │
    │ ├── ゲレンデヘッパ() → IZoomVideoSDKRecordingHelper*
    │   │
    │ ├── GetCmdChannel() → IZoomVideoSDKCmdChannel*
    │ ├── 送信コマンド(ユーザ、cmd)
    │ └── 送信CommandToAll(cmd)
    │   │
    │ ├── getLiveStreamHelper() → IZoomVideoSDKLiveStreamHelper*
    │   │
    │ ├── ゲッテルヘルパー() → IZoomVideoSDKPhoneHelper*
    │   │
    │ └── ライブトランスクリプションヘルパー() → IZoomVideoSDKLiveTranscriptionHelper*
    │
    ─ ├ レベル1: 設定ヘルパー(デバイスと動作の設定)
    │ ├──ゲノオセッティングヘルパー() → IZoomVideoSDKAudioSettingHelper*
    │ ├──オートアジャストミック()
    │ ├──StereoAudio() を有効活用する
    │ └──セットエコーキャンセルレベル()
    │   │
    │ ├──GetAudioDeviceTestHelper() → IZoomVideoSDKTestAudioDeviceHelper*
    │ ├── スタートMicTest() / stopMicTest()
    │ ├── スタートスピーカーテスト() / stopSpeakerTest()
    │ └── プレイミクテスト()
    │   │
    │ ├── GetVideoSettingHelper() → IZoomVideoSDKVideoSettingHelper*
    │ ├──HDVideo(を有効に)
    │ ├── 有効MirrorEffect()
    │ └── setVideoQualityPreference()
    │   │
    │ └── GetShareSettingHelper() → IZoomVideoSDKShareSettingHelper*
    │ ├──グリーンボーダーの共有を有効にします()
    │ └── setShareScreenSetting()
    │
    ─├ 高度ヘルパー(特殊機能)
    │ ├── GetNetworkConnectionHelper() → IZoomVideoSDKNetworkConnectionHelper*
    │ └── GetNetworkType()
    │   │
    │ ├── ゲッケルパー() → IZoomVideoSDKCRCHelper*
    │ └──コールCRCDevice(アドレス、プロトコル)
    │   │
    │ ├── GetSubSessionHelper() → IZoomVideoSDKSubSessionHelper*
    │ ├── createSubSession(name) を生成
    │ ├── 参加申込(id)
    │ ├── 退去()
    │ └── ゲッシネリスト()
    │   │
    │ ├── ライブストリームヘラー()→ IZoomSDKIncomingLiveStreamHelper*
    │ ├──bindIncomingLiveStream(streamKeyId)の使い方
    │ ├── unbindIncomingLiveStream(streamKeyId) の使い方
    │ └── ライブストリーム(streamKeyId)
    │   │
    │ ├── ゲトブロードキャストストリーミングコントロールラー() → IZoomVideoSDKBroadcastStreamingController*
    │ ├── スタートブロードキャスト()
    │ └── ストップブロードキャスト()
    │   │
    │ ├──放送テレビ放送局()→ IZoomVideoSDKBroadcastStreamingViewer*
    │ └── 参加型放送(チャンネルID)
    │   │
    │ └── リアルタイムメディアストリームストレムスヘルパー() → IZoomVideoSDKRTMSHelper*(RTMS)
    │ ├── リアルタイムメディアストリーム()
    │ └──ストップリアルタイムメディアストリーム()
    │
    └ ─ 壁紙レベル1:セッションオブジェクト
        │
        └── GetSessionInfo() → IZoomVideoSDKSession*
            ├── GetSessionName() は、
            ├── GetSessionID() は、
            ├── GetSessionHost() → IZoomVideoSDKUser*
            ├── ・・・ 自分() → IZoomVideoSDKUser*
            │   │
            │ └─ レベル3: IZoomVideoSDKUser(LOCAL -self)
            │ ├── getUserID() / getUserName()
            │ ├── isHost() / isManager()
            │ ├── GetVideoStatus() → ZoomVideoSDKVideoStatus
            │ ├──ゲノディスタス() → ZoomビデオSDKAudioStatus
            │       │
            │ ├── GetVideoCanvas() → IZoomVideoSDKCanvas* [SDK RENDERING]
            │ └─ 壁紙画像4:キャンバスAPI
            │ ├──購読WithView(hwnd, aspect, Resolution)
            │ ├── 未登録WithView(hwnd)
            │ ├── setAspectMode(aspect)
            │ └── 定形(解像度)
            │       │
            │ ├── GetVideoPipe() → IZoomVideoSDKRAwDataPipe* [RAW DATA]
            │ └─ 圧力4: 原データパイプ
            │ ├──購読(解散・委任)
            │ ├── 退会(委任)
            │ ├── GetVideoStatus()
            │       │       │
            │ └─ 壁紙レベル5:IZoomVideoSDKRAWDataPipeDelegate(電話バック)
            │ ├── の RawDataFrameReceived(YUVRawDataI420*)
            │ └── の RawDataStatusChanged(status)
            │       │
            │ ├── シェアアクションリスト() → IVideoSDKVector `<IZoomVideoSDKShareAction*>` *
            │ └─ 壁紙レベル4: IZoomVideoSDKShareAction(シェアサブスクリプション用)
            │ ├── GetShareCanvas() → IZoomVideoSDKCanvas*
            │ ├── GetSharePipe() → IZoomVideoSDKRAwDataPipe*
            │ ├── シェアスタタス() → ZoomVideoSDKShareStatus
            │ ├── GetShareType() → ZoomVideoSDKShareType
            │ ├── GetShareSourceId() の使い方
            │ ├── は、アノテーション・ピリヘエンブル()
            │ └── リモートコントロールヘルパー() → IZoomVideoSDKRemoteControlHelper*(Win/Mac)
            │       │
            │ └── リモートカメラコントロールヘルパー() → IZoomVideoSDKRemoteCameraControlHelper*
            │
            └── RemoteUsers() → IVideoSDKVector `<IZoomVideoSDKUser*>` *
                │
                └ 壁紙レベル3:IZoomVideoSDKUser(REMOTE-他の参加者)
                    ├──【ローカルユーザとして同じメソッドを編集】
                    ├── GetVideoCanvas() → 自分の動画を購読する
                    └── GetVideoPipe() → 自分の生のフレームを手に入れよう

    ┌─────────────────────────────────────────────────────────────────────────┐
    │ バックパス(IZoomVideoSDKDelegateより) │
    │                                                                         │
    │ ✨ CRITICAL: シェアサブスクリプションでは、IZoomVideoSDKShareActionを │
    │コールバック、ユーザーなし->GetShareCanvas()! │
    │                                                                         │
    │ onUserShareStatusChanged(pShareHelper、pUser、pShareAction) │ │ │ ご利用者情報
    │      │                                                                  │
    │ └─ IZoomVideoSDKShareAction*(コールバックにて受付) │
    │ ├── GetShareCanvas() → IZoomVideoSDKCanvas* │
    │ └──購読WithView(hwnd, aspect) │
    │ └── 未登録WithView(hwnd) │
    │ ├── GetSharePipe() → IZoomVideoSDKRAwDataPipe* │
    │ └── 購読(解散・委任) │
    │ └── 退会(委任) │
    │ ├── シェアスタタス() → ZoomビデオSDKシェアスタタス │
    │ ├── GetShareType() → ZoomビデオSDKシェアタイプ │
    │ ├── GetShareSourceId() │
    │ ├── GetShareSourceContentSize() → ZoomVideoSDKViewSize │ │ │
    │ ├── はなめのPrivilegeEnabled() │
    │ └── リモートコントロールヘルパー() → IZoomVideoSDKリモートコントロールヘルパー│
    │                                                                         │
    │ パターン: オンユーザーシェア統計変更コールバック で共有する │
    │ 無効な onUserShareStatusChanged(...、IZoomVideoSDKShareAction*アクション) { │
    │ もし(action->getShareStatus() ==ZoomVideoSDKShareStatus_Start ) { │
    │ アクション->getShareCanvas()->subscribeWithView(hwnd, aspect); │
    │      }                                                                  │
    │  }                                                                      │
    └─────────────────────────────────────────────────────────────────────────┘
``````

---

## 会議SDKによる重要な違い

| ビジョン | 会議SDK | 映像SDK |
|--------|-------------|-----------|
| **ルートオブジェクト** | `IMeetingService` | `IZoomVideoSDK` |
| **機能アクセス** | コントローラ( `GetMeetingAudioController()` ) | ヘルパー (ヘルパー) `getAudioHelper()` ) |
| **ビデオサブスクリプション** | ユーザのレンダラー | ユーザ・キャンバス/パイプ |
| **株式の購読** | コールバックの `IZoomVideoSDKShareAction` | コールバックの `IZoomVideoSDKShareAction` |
| **奥行 奥行** | 4 レベル 最高 | 最高5レベル |

---

## 各レベルを使用するとき

| レベル | いつか | 例 |
|-------|------|---------|
| **レベル1** | SDK の初期化後、ストリームをコントロール | `sdk->getVideoHelper()->startVideo()` |
| **レベル2** | セッションに参加した後、セッション情報を入手 | `sdk->getSessionInfo()->getMyself()` |
| **レベル3** | ユーザオブジェクトを取得する | `session->getRemoteUsers()` |
| **レベル4** | ビデオを購読する/共有 | `user->GetVideoCanvas()->subscribeWithView()` |
| **レベル5** | 生フレームを受け取る | `pipe->subscribe(res, myDelegate)` |

---

## 二つのレンダリングパス

SDK は、ビデオレンダリングの **2つの異なるパス** を提供します。

### パスA:キャンバスAPI(SDKレンダリング)

``````text
IZoomVideoSDKUser
    └── GetVideoCanvas() の動画を撮る
        └──IZoomVideoSDKCanvas(イZoomビデオSDKCanvas)
            └──購読WithView(HWND、アスペクト、解像度)
                └──SDKは、直接ウィンドウにレンダリングします。
``````

**プロモーション** : 最高品質のCPUオーバーヘッドなし、自動スケーリング
**用途・用途** : 標準的なビデオ会議UI

### パスB:未加工データ管(自己レンダリングされる)

``````text
IZoomVideoSDKUser
    └── GetVideoPipe()
        └──IZoomVideoSDKRAwDataPipe(イZoom)
            └──購読(解散・解散)
                └──IZoomVideoSDKRAwDataPipeDelegateの使い方
                    └── onRawDataFrameReceived(YUVRawDataI420*)
                        └── YUV→RGBとレンダリングを変換
``````

**プロモーション** : フレームを完全に制御, 缶 process/filter/record
**用途・用途** : 習慣効果、AI処理、録音

---

## ユニバーサルパターン(3ステップ)

それぞれの機能が次のようになります。 **同じパターン** :

``````text
// ステップ1:ヘルパー(歌手)に移動
IZoomVideoSDKVideoHelper* videoHelper = sdk->getVideoHelper();

// ステップ2:それを使用する
videoHelper->startVideo();

// サブスクリプションの場合、まずユーザーを取得します。
IZoomVideoSDKUser* user = sdk->getSessionInfo()->getMyself();
IZoomVideoSDKCanvas* canvas = user->GetVideoCanvas();
canvas->subscribeWithView(hwnd, aspect, resolution);
``````

のために **イベント主導の機能** , 実行します。 `IZoomVideoSDKDelegate` :

``````text
// ステップ1:委任を実装する
class MyDelegate : public IZoomVideoSDKDelegate {
    void onUserVideoStatusChanged(...) override {
        // 映像の状態の変化に反応する
    }
    // ... 80以上のコールバック
};

// ステップ2:登録
sdk->addListener(new MyDelegate());

// ステップ3:イベントは自動的に到着します
``````

---

## 特集によるナビゲーション

| 機能 | 運行道 |
|---------|-----------------|
| **スタートカメラ** | `sdk->getVideoHelper()->startVideo()` |
| **カメラを止める** | `sdk->getVideoHelper()->stopVideo()` |
| **スイッチ カメラ** | `sdk->getVideoHelper()->switchCamera(deviceId)` |
| **カメラリスト** | `sdk->getVideoHelper()->getCameraList()` |
| **ミュートオーディオ** | `sdk->getAudioHelper()->muteAudio(user)` |
| **オーディオをミュート** | `sdk->getAudioHelper()->unmuteAudio(user)` |
| **オーディオの開始** | `sdk->getAudioHelper()->startAudio()` |
| **ミックリスト** | `sdk->getAudioHelper()->getMicList()` |
| **スピーカーリスト** | `sdk->getAudioHelper()->getSpeakerList()` |
| **試験マイク** | `sdk->GetAudioDeviceTestHelper()->startMicTest()` |
| **試験スピーカー** | `sdk->GetAudioDeviceTestHelper()->startSpeakerTest()` |
| **チャットを送信** | `sdk->getChatHelper()->sendChatToAll(msg)` |
| **シェア開始** | `sdk->getShareHelper()->startShareScreen(monitorId)` |
| **シェアをストップ** | `sdk->getShareHelper()->stopShare()` |
| **ビデオを購読する** | `user->GetVideoCanvas()->subscribeWithView(hwnd, ...)` |
| **生のフレームを入手** | `user->GetVideoPipe()->subscribe(res, delegate)` |
| **会員のシェア** | `shareAction->getShareCanvas()->subscribeWithView(hwnd, aspect)` ✨ コールバックから! |
| **生のシェアをゲット** | `shareAction->getSharePipe()->subscribe(res, delegate)` ✨ コールバックから! |
| **キックユーザー** | `sdk->getUserHelper()->removeUser(user)` |
| **ホストを作る** | `sdk->getUserHelper()->makeHost(user)` |
| **コマンドを送信** | `sdk->getCmdChannel()->sendCommandToAll(cmd)` |
| **自分を手に入れよう** | `sdk->getSessionInfo()->getMyself()` |
| **リモートユーザーの取得** | `sdk->getSessionInfo()->getRemoteUsers()` |
| **サブセッションに参加する** | `sdk->getSubSessionHelper()->joinSubSession(id)` |
| **放送開始** | `sdk->getBroadcastStreamingController()->startBroadcast()` |
| **トランスクリプション** | `sdk->getLiveTranscriptionHelper()->startLiveTranscription()` |

---

## 重要なタイミング規則

### 1. ヘルパーは、ストリームをのみ制御

``````text
// VideoHelperは、カメラを制御します。, 他の人ではなく
sdk->getVideoHelper()->startVideo();  // カメラの起動
sdk->getVideoHelper()->stopVideo();   // カメラを止める

// 他のユーザーのビデオを見るには、キャンバス/パイプを経由して購読します
IZoomVideoSDKUser* remoteUser = ...;
remoteUser->GetVideoCanvas()->subscribeWithView(hwnd, ...);
``````

### 2. オンユーザー登録VideoStatusChanged, なしonUserJoin

``````text
// WRONG - ユーザーのビデオはまだ準備が整っていない
void onUserJoin(..., userList) {
    user->GetVideoCanvas()->subscribeWithView(hwnd, ...);  // エラー2!
}

// CORRECT - ビデオステータス変更を待ちます
void onUserVideoStatusChanged(..., userList) {
    for (auto user : userList) {
        if (user->GetVideoPipe()->getVideoStatus().isOn) {
            user->GetVideoCanvas()->subscribeWithView(hwnd, ...);  // 作品紹介
        }
    }
}
``````

### 3. コールバックから来るShareAction (CRITICAL!)

⚠️ **シェアサブスクリプションは、ビデオサブスクリプションからDIFFERENTです!**

``````text
// WRONG - リモートシェア用のユーザー->GetShareCanvas()を使用しない!
user->GetShareCanvas()->subscribeWithView(hwnd, ...);  // うまくいかない!

// CORRECT - コールバックからIZoomVideoSDKShareActionを使用する
void onUserShareStatusChanged(IZoomVideoSDKShareHelper* pShareHelper,
                               IZoomVideoSDKUser* pUser,
                               IZoomVideoSDKShareAction* pShareAction) {
    if (!pShareAction) return;
    
    ZoomVideoSDKShareStatus status = pShareAction->getShareStatus();
    
    if (status == ZoomVideoSDKShareStatus_Start || 
        status == ZoomVideoSDKShareStatus_Resume) {
        // キャンバス API (SDKレンダリング)
        IZoomVideoSDKCanvas* shareCanvas = pShareAction->getShareCanvas();
        if (shareCanvas) {
            shareCanvas->subscribeWithView(shareHwnd, ZoomVideoSDKVideoAspect_Original);
        }
        
        // または未加工データ管(自己レンダリングされる)
        // IZoomVideoSDKRawDataPipe*共有パイプ = pShareAction->getSharePipe();
        // 共有パイプ->subscribe( ZoomVideoSDKResolution_720P、myDelegate);
    }
    else if (status == ZoomVideoSDKShareStatus_Stop) {
        // 共有停止時に退会
        IZoomVideoSDKCanvas* shareCanvas = pShareAction->getShareCanvas();
        if (shareCanvas) {
            shareCanvas->unSubscribeWithView(shareHwnd);
        }
    }
}
``````

**どうして?** `IZoomVideoSDKShareAction` は特定の共有ストリームを表し、コールバックコンテキスト内でのみ有効です。ユーザオブジェクトを介して操作することはできません。

### 4. 利用前に nullptr をチェックする

``````text
IZoomVideoSDKCanvas* canvas = user->GetVideoCanvas();
if (canvas) {
    canvas->subscribeWithView(hwnd, aspect, resolution);
}
``````

---

## 実践的なルール

### 1. 初期化後、ヘルパーを入手

``````text
// WRONG - SDK は初期化されません
IZoomVideoSDKVideoHelper* helper = sdk->getVideoHelper();  // ヌープター!
sdk->initialize(params);

// CORRECT
sdk->initialize(params);
IZoomVideoSDKVideoHelper* helper = sdk->getVideoHelper();  // 有効期間
``````

### 2. 参加後、セッション/ユーザーを獲得

``````text
// WRONG - まだセッションではない場合
IZoomVideoSDKSession* session = sdk->getSessionInfo();  // ヌープター!
sdk->joinSession(context);

// CORRECT - オンセッションの呼び出しバックを待ちます
void onSessionJoin() {
    IZoomVideoSDKSession* session = sdk->getSessionInfo();  // 有効期間
    IZoomVideoSDKUser* myself = session->getMyself();       // 有効期間
}
``````

### 3. ビデオ ストリームごとの1つのHWND

``````text
// 各ユーザーは自分のウィンドウを要求します
HWND selfWindow = CreateWindow(...);
HWND user1Window = CreateWindow(...);
HWND user2Window = CreateWindow(...);

myself->GetVideoCanvas()->subscribeWithView(selfWindow, ...);
user1->GetVideoCanvas()->subscribeWithView(user1Window, ...);
user2->GetVideoCanvas()->subscribeWithView(user2Window, ...);
``````

---

## 最深部のパス(最大深さ= 5)

| パス | ユースケース |
|------|----------|
| `IZoomVideoSDK` → `getVideoHelper()` → `getCameraList()` → `IZoomVideoSDKCameraDevice` → `getDeviceId()` | カメラを消費する |
| `IZoomVideoSDK` → `getSessionInfo()` → `getMyself()` → `GetVideoPipe()` → `subscribe(delegate)` | 未加工自己のビデオ |
| `IZoomVideoSDK` → `getSessionInfo()` → `getRemoteUsers()` → `user->GetVideoCanvas()` → `subscribeWithView()` | リモートビデオディスプレイ |

---

## 関連文書

- [API リファレンス](../references/windows-reference.md) - 完全な方法署名
- [SKILL.md](../SKILL.ja.md) - コード例による主なスキル概要
- [ビデオレンダリングガイド](../SKILL.ja.md) - キャンバスと生データ比較

---

**TL;DR** : スタート `IZoomVideoSDK` , ストリームのヘルパーに移動します。, ストリームのユーザーに移動します。. ビデオに購読します。 `onUserVideoStatusChanged` , ない `onUserJoin` .

---

<details>
<summary>原文を開く</summary>

````text
# Singleton Hierarchy: Navigation Guide

## Overview

The Zoom Video SDK uses a **service locator pattern** - a tree of singletons where you navigate from the root SDK object down to specific features. You don't construct objects; you traverse to them.

```
You want to...              You navigate to...
─────────────────────────────────────────────────────
Start your camera           IZoomVideoSDK → IZoomVideoSDKVideoHelper
Mute a user                 IZoomVideoSDK → IZoomVideoSDKAudioHelper
Subscribe to video          IZoomVideoSDKUser → IZoomVideoSDKCanvas
Get raw YUV frames          IZoomVideoSDKUser → IZoomVideoSDKRawDataPipe
Send chat message           IZoomVideoSDK → IZoomVideoSDKChatHelper
Start screen share          IZoomVideoSDK → IZoomVideoSDKShareHelper
Subscribe to remote share   IZoomVideoSDKShareAction → subscribeWithView()
```

---

## Complete Hierarchy (5 Levels Deep)

```
Level 0: Global Factory Function
│
└─► CreateZoomVideoSDKObj() ──────────────────────────────────► IZoomVideoSDK*
    │
    ├─► Level 1: Session & Lifecycle
    │   ├── initialize(params)           → ZoomVideoSDKErrors
    │   ├── joinSession(context)         → IZoomVideoSDKSession*
    │   ├── leaveSession(end)            → ZoomVideoSDKErrors
    │   ├── addListener(delegate)        → void
    │   ├── getSessionInfo()             → IZoomVideoSDKSession*
    │   └── isInSession()                → bool
    │
    ├─► Level 1: Core Helpers (Control YOUR streams)
    │   ├── getVideoHelper()             → IZoomVideoSDKVideoHelper*
    │   │   ├── startVideo() / stopVideo()
    │   │   ├── switchCamera(deviceId)
    │   │   ├── getCameraList()          → IVideoSDKVector<IZoomVideoSDKCameraDevice*>*
    │   │   │   └─► Level 4: IZoomVideoSDKCameraDevice
    │   │   │       ├── getDeviceId()
    │   │   │       ├── getDeviceName()
    │   │   │       └── isSelectedDevice()
    │   │   └── startVideoCanvasPreview(hwnd, aspect, resolution)
    │   │
    │   ├── getAudioHelper()             → IZoomVideoSDKAudioHelper*
    │   │   ├── startAudio() / stopAudio()
    │   │   ├── muteAudio(user) / unmuteAudio(user)
    │   │   ├── getMicList()             → IVideoSDKVector<IZoomVideoSDKMicDevice*>*
    │   │   │   └─► Level 4: IZoomVideoSDKMicDevice
    │   │   ├── getSpeakerList()         → IVideoSDKVector<IZoomVideoSDKSpeakerDevice*>*
    │   │   │   └─► Level 4: IZoomVideoSDKSpeakerDevice
    │   │   └── selectMic() / selectSpeaker()
    │   │
    │   ├── getShareHelper()             → IZoomVideoSDKShareHelper*
    │   │   ├── startShareScreen(monitorId)
    │   │   ├── startShareView(hwnd)
    │   │   ├── startShareComputerAudio()
    │   │   ├── startSharingExternalSource(source)
    │   │   ├── stopShare()
    │   │   ├── isOtherSharing() / isSharingOut()
    │   │   ├── lockShare(lock) / isShareLocked()
    │   │   ├── enableMultiShare(enable)
    │   │   └── getWhiteboardHelper()    → IZoomVideoSDKWhiteboardHelper*
    │   │
    │   ├── getChatHelper()              → IZoomVideoSDKChatHelper*
    │   │   ├── sendChatToAll(message)
    │   │   └── sendChatToUser(user, message)
    │   │
    │   ├── getUserHelper()              → IZoomVideoSDKUserHelper*
    │   │   ├── removeUser(user)
    │   │   ├── makeHost(user)
    │   │   ├── makeManager(user)
    │   │   └── changeName(user, name)
    │   │
    │   ├── getRecordingHelper()         → IZoomVideoSDKRecordingHelper*
    │   │
    │   ├── getCmdChannel()              → IZoomVideoSDKCmdChannel*
    │   │   ├── sendCommand(user, cmd)
    │   │   └── sendCommandToAll(cmd)
    │   │
    │   ├── getLiveStreamHelper()        → IZoomVideoSDKLiveStreamHelper*
    │   │
    │   ├── getPhoneHelper()             → IZoomVideoSDKPhoneHelper*
    │   │
    │   └── getLiveTranscriptionHelper() → IZoomVideoSDKLiveTranscriptionHelper*
    │
    ├─► Level 1: Settings Helpers (Configure devices & behavior)
    │   ├── getAudioSettingHelper()      → IZoomVideoSDKAudioSettingHelper*
    │   │   ├── enableAutoAdjustMicVolume()
    │   │   ├── enableStereoAudio()
    │   │   └── setEchoCancellationLevel()
    │   │
    │   ├── GetAudioDeviceTestHelper()   → IZoomVideoSDKTestAudioDeviceHelper*
    │   │   ├── startMicTest() / stopMicTest()
    │   │   ├── startSpeakerTest() / stopSpeakerTest()
    │   │   └── playMicTest()
    │   │
    │   ├── getVideoSettingHelper()      → IZoomVideoSDKVideoSettingHelper*
    │   │   ├── enableHDVideo()
    │   │   ├── enableMirrorEffect()
    │   │   └── setVideoQualityPreference()
    │   │
    │   └── getShareSettingHelper()      → IZoomVideoSDKShareSettingHelper*
    │       ├── enableGreenBorderWhenSharing()
    │       └── setShareScreenSetting()
    │
    ├─► Level 1: Advanced Helpers (Special features)
    │   ├── getNetworkConnectionHelper() → IZoomVideoSDKNetworkConnectionHelper*
    │   │   └── getNetworkType()
    │   │
    │   ├── getCRCHelper()               → IZoomVideoSDKCRCHelper*
    │   │   └── callCRCDevice(address, protocol)
    │   │
    │   ├── getSubSessionHelper()        → IZoomVideoSDKSubSessionHelper*
    │   │   ├── createSubSession(name)
    │   │   ├── joinSubSession(id)
    │   │   ├── leaveSubSession()
    │   │   └── getSubSessionList()
    │   │
    │   ├── getIncomingLiveStreamHelper()→ IZoomVideoSDKIncomingLiveStreamHelper*
    │   │   ├── bindIncomingLiveStream(streamKeyId)
    │   │   ├── unbindIncomingLiveStream(streamKeyId)
    │   │   └── startIncomingLiveStream(streamKeyId)
    │   │
    │   ├── getBroadcastStreamingController() → IZoomVideoSDKBroadcastStreamingController*
    │   │   ├── startBroadcast()
    │   │   └── stopBroadcast()
    │   │
    │   ├── getBroadcastStreamingViewer()→ IZoomVideoSDKBroadcastStreamingViewer*
    │   │   └── joinBroadcast(channelId)
    │   │
    │   └── getRealTimeMediaStreamsHelper() → IZoomVideoSDKRTMSHelper* (RTMS)
    │       ├── startRealTimeMediaStream()
    │       └── stopRealTimeMediaStream()
    │
    └─► Level 1: Session Object
        │
        └── getSessionInfo()             → IZoomVideoSDKSession*
            ├── getSessionName()
            ├── getSessionID()
            ├── getSessionHost()         → IZoomVideoSDKUser*
            ├── getMyself()              → IZoomVideoSDKUser*
            │   │
            │   └─► Level 3: IZoomVideoSDKUser (LOCAL - yourself)
            │       ├── getUserID() / getUserName()
            │       ├── isHost() / isManager()
            │       ├── getVideoStatus()     → ZoomVideoSDKVideoStatus
            │       ├── getAudioStatus()     → ZoomVideoSDKAudioStatus
            │       │
            │       ├── GetVideoCanvas()     → IZoomVideoSDKCanvas*           [SDK RENDERING]
            │       │   └─► Level 4: Canvas API
            │       │       ├── subscribeWithView(hwnd, aspect, resolution)
            │       │       ├── unSubscribeWithView(hwnd)
            │       │       ├── setAspectMode(aspect)
            │       │       └── setResolution(resolution)
            │       │
            │       ├── GetVideoPipe()       → IZoomVideoSDKRawDataPipe*      [RAW DATA]
            │       │   └─► Level 4: Raw Data Pipe
            │       │       ├── subscribe(resolution, delegate)
            │       │       ├── unSubscribe(delegate)
            │       │       ├── getVideoStatus()
            │       │       │
            │       │       └─► Level 5: IZoomVideoSDKRawDataPipeDelegate (your callback)
            │       │           ├── onRawDataFrameReceived(YUVRawDataI420*)
            │       │           └── onRawDataStatusChanged(status)
            │       │
            │       ├── getShareActionList() → IVideoSDKVector<IZoomVideoSDKShareAction*>*
            │       │   └─► Level 4: IZoomVideoSDKShareAction (for share subscription)
            │       │       ├── getShareCanvas()        → IZoomVideoSDKCanvas*
            │       │       ├── getSharePipe()          → IZoomVideoSDKRawDataPipe*
            │       │       ├── getShareStatus()        → ZoomVideoSDKShareStatus
            │       │       ├── getShareType()          → ZoomVideoSDKShareType
            │       │       ├── getShareSourceId()
            │       │       ├── isAnnotationPrivilegeEnabled()
            │       │       └── getRemoteControlHelper() → IZoomVideoSDKRemoteControlHelper* (Win/Mac)
            │       │
            │       └── getRemoteCameraControlHelper() → IZoomVideoSDKRemoteCameraControlHelper*
            │
            └── getRemoteUsers()         → IVideoSDKVector<IZoomVideoSDKUser*>*
                │
                └─► Level 3: IZoomVideoSDKUser (REMOTE - other participants)
                    ├── [Same methods as local user]
                    ├── GetVideoCanvas()     → Subscribe to their video
                    └── GetVideoPipe()       → Get their raw frames

    ┌─────────────────────────────────────────────────────────────────────────┐
    │  CALLBACK PATH (from IZoomVideoSDKDelegate)                             │
    │                                                                         │
    │  ⚠️ CRITICAL: Share subscription uses IZoomVideoSDKShareAction from     │
    │  callback, NOT user->GetShareCanvas()!                                  │
    │                                                                         │
    │  onUserShareStatusChanged(pShareHelper, pUser, pShareAction)            │
    │      │                                                                  │
    │      └─► IZoomVideoSDKShareAction* (received in callback)               │
    │          ├── getShareCanvas()      → IZoomVideoSDKCanvas*               │
    │          │   └── subscribeWithView(hwnd, aspect)                        │
    │          │   └── unSubscribeWithView(hwnd)                              │
    │          ├── getSharePipe()        → IZoomVideoSDKRawDataPipe*          │
    │          │   └── subscribe(resolution, delegate)                        │
    │          │   └── unSubscribe(delegate)                                  │
    │          ├── getShareStatus()      → ZoomVideoSDKShareStatus            │
    │          ├── getShareType()        → ZoomVideoSDKShareType              │
    │          ├── getShareSourceId()                                         │
    │          ├── getShareSourceContentSize() → ZoomVideoSDKViewSize         │
    │          ├── isAnnotationPrivilegeEnabled()                             │
    │          └── getRemoteControlHelper() → IZoomVideoSDKRemoteControlHelper│
    │                                                                         │
    │  Pattern: Subscribe to share in onUserShareStatusChanged callback       │
    │  void onUserShareStatusChanged(..., IZoomVideoSDKShareAction* action) { │
    │      if (action->getShareStatus() == ZoomVideoSDKShareStatus_Start) {   │
    │          action->getShareCanvas()->subscribeWithView(hwnd, aspect);     │
    │      }                                                                  │
    │  }                                                                      │
    └─────────────────────────────────────────────────────────────────────────┘
```

---

## Key Difference from Meeting SDK

| Aspect | Meeting SDK | Video SDK |
|--------|-------------|-----------|
| **Root Object** | `IMeetingService` | `IZoomVideoSDK` |
| **Feature Access** | Controllers (`GetMeetingAudioController()`) | Helpers (`getAudioHelper()`) |
| **Video Subscription** | Per-user renderers | Per-user Canvas/Pipe |
| **Share Subscription** | Via callback's `IZoomVideoSDKShareAction` | Via callback's `IZoomVideoSDKShareAction` |
| **Depth** | 4 levels max | 5 levels max |

---

## When to Use Each Level

| Level | When | Example |
|-------|------|---------|
| **Level 1** | After SDK init, control YOUR streams | `sdk->getVideoHelper()->startVideo()` |
| **Level 2** | After session join, get session info | `sdk->getSessionInfo()->getMyself()` |
| **Level 3** | Get user objects | `session->getRemoteUsers()` |
| **Level 4** | Subscribe to video/share | `user->GetVideoCanvas()->subscribeWithView()` |
| **Level 5** | Receive raw frames | `pipe->subscribe(res, myDelegate)` |

---

## Two Rendering Paths

The SDK provides **two distinct paths** for video rendering:

### Path A: Canvas API (SDK-Rendered)

```
IZoomVideoSDKUser
    └── GetVideoCanvas()
        └── IZoomVideoSDKCanvas
            └── subscribeWithView(HWND, aspect, resolution)
                └── SDK renders directly to your window
```

**Pros**: Best quality, no CPU overhead, automatic scaling
**Use for**: Standard video conferencing UI

### Path B: Raw Data Pipe (Self-Rendered)

```
IZoomVideoSDKUser
    └── GetVideoPipe()
        └── IZoomVideoSDKRawDataPipe
            └── subscribe(resolution, delegate)
                └── Your IZoomVideoSDKRawDataPipeDelegate
                    └── onRawDataFrameReceived(YUVRawDataI420*)
                        └── You convert YUV→RGB and render
```

**Pros**: Full control over frames, can process/filter/record
**Use for**: Custom effects, AI processing, recording

---

## Universal Pattern (3 Steps)

Every feature follows the **same pattern**:

```cpp
// Step 1: Navigate to the helper (singleton)
IZoomVideoSDKVideoHelper* videoHelper = sdk->getVideoHelper();

// Step 2: Use it
videoHelper->startVideo();

// For subscriptions, get user first:
IZoomVideoSDKUser* user = sdk->getSessionInfo()->getMyself();
IZoomVideoSDKCanvas* canvas = user->GetVideoCanvas();
canvas->subscribeWithView(hwnd, aspect, resolution);
```

For **event-driven features**, implement `IZoomVideoSDKDelegate`:

```cpp
// Step 1: Implement delegate
class MyDelegate : public IZoomVideoSDKDelegate {
    void onUserVideoStatusChanged(...) override {
        // React to video status changes
    }
    // ... all 80+ callbacks
};

// Step 2: Register
sdk->addListener(new MyDelegate());

// Step 3: Events arrive automatically
```

---

## Navigation by Feature

| Feature | Navigation Path |
|---------|-----------------|
| **Start camera** | `sdk->getVideoHelper()->startVideo()` |
| **Stop camera** | `sdk->getVideoHelper()->stopVideo()` |
| **Switch camera** | `sdk->getVideoHelper()->switchCamera(deviceId)` |
| **Camera list** | `sdk->getVideoHelper()->getCameraList()` |
| **Mute audio** | `sdk->getAudioHelper()->muteAudio(user)` |
| **Unmute audio** | `sdk->getAudioHelper()->unmuteAudio(user)` |
| **Start audio** | `sdk->getAudioHelper()->startAudio()` |
| **Mic list** | `sdk->getAudioHelper()->getMicList()` |
| **Speaker list** | `sdk->getAudioHelper()->getSpeakerList()` |
| **Test mic** | `sdk->GetAudioDeviceTestHelper()->startMicTest()` |
| **Test speaker** | `sdk->GetAudioDeviceTestHelper()->startSpeakerTest()` |
| **Send chat** | `sdk->getChatHelper()->sendChatToAll(msg)` |
| **Start share** | `sdk->getShareHelper()->startShareScreen(monitorId)` |
| **Stop share** | `sdk->getShareHelper()->stopShare()` |
| **Subscribe video** | `user->GetVideoCanvas()->subscribeWithView(hwnd, ...)` |
| **Get raw frames** | `user->GetVideoPipe()->subscribe(res, delegate)` |
| **Subscribe share** | `shareAction->getShareCanvas()->subscribeWithView(hwnd, aspect)` ⚠️ From callback! |
| **Get raw share** | `shareAction->getSharePipe()->subscribe(res, delegate)` ⚠️ From callback! |
| **Kick user** | `sdk->getUserHelper()->removeUser(user)` |
| **Make host** | `sdk->getUserHelper()->makeHost(user)` |
| **Send command** | `sdk->getCmdChannel()->sendCommandToAll(cmd)` |
| **Get myself** | `sdk->getSessionInfo()->getMyself()` |
| **Get remote users** | `sdk->getSessionInfo()->getRemoteUsers()` |
| **Join subsession** | `sdk->getSubSessionHelper()->joinSubSession(id)` |
| **Start broadcast** | `sdk->getBroadcastStreamingController()->startBroadcast()` |
| **Transcription** | `sdk->getLiveTranscriptionHelper()->startLiveTranscription()` |

---

## Critical Timing Rules

### 1. Helpers Control YOUR Streams Only

```cpp
// videoHelper controls YOUR camera, not others'
sdk->getVideoHelper()->startVideo();  // Starts YOUR camera
sdk->getVideoHelper()->stopVideo();   // Stops YOUR camera

// To SEE other users' video, subscribe via their Canvas/Pipe
IZoomVideoSDKUser* remoteUser = ...;
remoteUser->GetVideoCanvas()->subscribeWithView(hwnd, ...);
```

### 2. Subscribe in onUserVideoStatusChanged, NOT onUserJoin

```cpp
// WRONG - user's video may not be ready yet
void onUserJoin(..., userList) {
    user->GetVideoCanvas()->subscribeWithView(hwnd, ...);  // Error 2!
}

// CORRECT - wait for video status change
void onUserVideoStatusChanged(..., userList) {
    for (auto user : userList) {
        if (user->GetVideoPipe()->getVideoStatus().isOn) {
            user->GetVideoCanvas()->subscribeWithView(hwnd, ...);  // Works!
        }
    }
}
```

### 3. ShareAction Comes from Callback (CRITICAL!)

⚠️ **Share subscription is DIFFERENT from video subscription!**

```cpp
// WRONG - Don't use user->GetShareCanvas() for remote share!
user->GetShareCanvas()->subscribeWithView(hwnd, ...);  // Won't work!

// CORRECT - Use IZoomVideoSDKShareAction from the callback
void onUserShareStatusChanged(IZoomVideoSDKShareHelper* pShareHelper,
                               IZoomVideoSDKUser* pUser,
                               IZoomVideoSDKShareAction* pShareAction) {
    if (!pShareAction) return;
    
    ZoomVideoSDKShareStatus status = pShareAction->getShareStatus();
    
    if (status == ZoomVideoSDKShareStatus_Start || 
        status == ZoomVideoSDKShareStatus_Resume) {
        // Canvas API (SDK-rendered)
        IZoomVideoSDKCanvas* shareCanvas = pShareAction->getShareCanvas();
        if (shareCanvas) {
            shareCanvas->subscribeWithView(shareHwnd, ZoomVideoSDKVideoAspect_Original);
        }
        
        // OR Raw Data Pipe (self-rendered)
        // IZoomVideoSDKRawDataPipe* sharePipe = pShareAction->getSharePipe();
        // sharePipe->subscribe(ZoomVideoSDKResolution_720P, myDelegate);
    }
    else if (status == ZoomVideoSDKShareStatus_Stop) {
        // Unsubscribe when share stops
        IZoomVideoSDKCanvas* shareCanvas = pShareAction->getShareCanvas();
        if (shareCanvas) {
            shareCanvas->unSubscribeWithView(shareHwnd);
        }
    }
}
```

**Why?** The `IZoomVideoSDKShareAction` represents a specific share stream and is only valid within the callback context. You cannot navigate to it via user objects.

### 4. Check nullptr Before Use

```cpp
IZoomVideoSDKCanvas* canvas = user->GetVideoCanvas();
if (canvas) {
    canvas->subscribeWithView(hwnd, aspect, resolution);
}
```

---

## Practical Rules

### 1. Get Helpers After Initialize

```cpp
// WRONG - SDK not initialized
IZoomVideoSDKVideoHelper* helper = sdk->getVideoHelper();  // nullptr!
sdk->initialize(params);

// CORRECT
sdk->initialize(params);
IZoomVideoSDKVideoHelper* helper = sdk->getVideoHelper();  // Valid
```

### 2. Get Session/Users After Join

```cpp
// WRONG - not in session yet
IZoomVideoSDKSession* session = sdk->getSessionInfo();  // nullptr!
sdk->joinSession(context);

// CORRECT - wait for onSessionJoin callback
void onSessionJoin() {
    IZoomVideoSDKSession* session = sdk->getSessionInfo();  // Valid
    IZoomVideoSDKUser* myself = session->getMyself();       // Valid
}
```

### 3. One HWND Per Video Stream

```cpp
// Each user needs their own window
HWND selfWindow = CreateWindow(...);
HWND user1Window = CreateWindow(...);
HWND user2Window = CreateWindow(...);

myself->GetVideoCanvas()->subscribeWithView(selfWindow, ...);
user1->GetVideoCanvas()->subscribeWithView(user1Window, ...);
user2->GetVideoCanvas()->subscribeWithView(user2Window, ...);
```

---

## Deepest Paths (Maximum Depth = 5)

| Path | Use Case |
|------|----------|
| `IZoomVideoSDK` → `getVideoHelper()` → `getCameraList()` → `IZoomVideoSDKCameraDevice` → `getDeviceId()` | Enumerate cameras |
| `IZoomVideoSDK` → `getSessionInfo()` → `getMyself()` → `GetVideoPipe()` → `subscribe(delegate)` | Raw self video |
| `IZoomVideoSDK` → `getSessionInfo()` → `getRemoteUsers()` → `user->GetVideoCanvas()` → `subscribeWithView()` | Remote video display |

---

## Related Documentation

- [API Reference](../references/windows-reference.md) - Complete method signatures
- [SKILL.md](../SKILL.md) - Main skill overview with code examples
- [Video Rendering Guide](../SKILL.md#video-rendering---two-approaches) - Canvas vs Raw Data comparison

---

**TL;DR**: Start at `IZoomVideoSDK`, navigate to helpers for YOUR streams, navigate to users for THEIR streams. Subscribe to video in `onUserVideoStatusChanged`, not `onUserJoin`.
````

</details>
