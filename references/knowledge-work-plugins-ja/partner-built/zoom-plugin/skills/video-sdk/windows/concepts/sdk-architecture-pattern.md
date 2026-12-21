# SDK 建築パターン

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/windows/concepts/sdk-architecture-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/windows/concepts/sdk-architecture-pattern.md`

# SDK 建築パターン

## ユニバーサルフォーミュラ

Zoom Video SDK は **完全に一貫したアーキテクチャ** 以降です。全ての機能が同じように動作します。

``````text
┌─────────────────────────────────────────────────────────────────┐
│ ユニバーサル3ステップ・パターン │
├─────────────────────────────────────────────────────────────────┤
│ 1. GET SINGLETON → SDK、ヘルパー、セッション、ユーザー │
│ 2. 必要なディレクトリ → イベントコールバック (IZoomVideoSDKDelegate) │
│ 3. SUBSCRIBE & USE → コールメソッド、イベントを受け取る │
└─────────────────────────────────────────────────────────────────┘
``````

**このパターンを理解したら、ANY の機能を実行できます。**

---

## ステップ1:シングルトンを入手

SDKはシングルトンオブジェクトのツリーです。必要なものをナビゲートします。

``````text
// ルートシングルトン
IZoomVideoSDK* sdk = CreateZoomVideoSDKObj();

// レベル1:ヘルパー(ストリームをコントロール)
IZoomVideoSDKVideoHelper* videoHelper = sdk->getVideoHelper();
IZoomVideoSDKAudioHelper* audioHelper = sdk->getAudioHelper();
IZoomVideoSDKShareHelper* shareHelper = sdk->getShareHelper();
IZoomVideoSDKChatHelper* chatHelper = sdk->getChatHelper();

// レベル2:セッション
IZoomVideoSDKSession* session = sdk->getSessionInfo();

// レベル3:ユーザー
IZoomVideoSDKUser* myself = session->getMyself();
IVideoSDKVector<IZoomVideoSDKUser*>* remoteUsers = session->getRemoteUsers();

// レベル4:キャンバス/パイプ(ユーザーごと)
IZoomVideoSDKCanvas* canvas = user->GetVideoCanvas();
IZoomVideoSDKRawDataPipe* pipe = user->GetVideoPipe();
``````

**重要な情報** : これらのオブジェクトを構成しない。それらに移動します。

---

## ステップ2:デリゲートの実装

SDK はイベントの **観察パターン** を使用します。 `IZoomVideoSDKDelegate` を実行します。

``````text
class MyDelegate : public IZoomVideoSDKDelegate {
public:
    // セッションライフサイクル
    void onSessionJoin() override {
        std::cout << "Joined session!" << std::endl;
        // 安全な動画、ユーザー登録など
    }
    
    void onSessionLeave() override {
        std::cout << "Left session" << std::endl;
    }
    
    // ユーザイベント
    void onUserJoin(IZoomVideoSDKUserHelper* helper,
                    IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // 新規登録者数 - ですが、まだ動画を購読しません!
    }
    
    void onUserVideoStatusChanged(IZoomVideoSDKVideoHelper* helper,
                                  IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // NOWはビデオに購読します - それは準備ができています
        for (int i = 0; i < userList->GetCount(); i++) {
            IZoomVideoSDKUser* user = userList->GetItem(i);
            if (user->GetVideoPipe()->getVideoStatus().isOn) {
                user->GetVideoCanvas()->subscribeWithView(hwnd, aspect, resolution);
            }
        }
    }
    
    // チャットイベント
    void onChatNewMessageNotify(IZoomVideoSDKChatHelper* helper,
                                IZoomVideoSDKChatMessage* msg) override {
        std::wcout << L"Chat: " << msg->getContent() << std::endl;
    }
    
    // イベント情報
    void onUserShareStatusChanged(IZoomVideoSDKShareHelper* helper,
                                  IZoomVideoSDKUser* user,
                                  IZoomVideoSDKShareAction* shareAction) override {
        // リモートユーザーの画面共有を購読
        shareAction->subscribeWithView(shareHwnd, ZoomVideoSDKVideoAspect_Original);
    }
    
    // ... 80以上のコールバック(必要でない場合は空のように)
    void onError(ZoomVideoSDKErrors errorCode, int detailErrorCode) override {}
    void onUserLeave(IZoomVideoSDKUserHelper*, IVideoSDKVector<IZoomVideoSDKUser*>*) override {}
    // など。
};
``````

**重要な情報** : 80以上のメソッドは、全て実装しなければなりません(空の場合でも)。

---

## ステップ3: 購読&使用

委任状を登録し、メソッドを呼び出します。

``````text
// 参加するBEFOREの登録
sdk->addListener(new MyDelegate());

// 初期化
ZoomVideoSDKInitParams initParams;
initParams.domain = L"https://zoom.us";
initParams.videoRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
sdk->initialize(initParams);

// セッションに参加する
ZoomVideoSDKSessionContext context;
context.sessionName = L"my-session";
context.userName = L"Bot";
context.token = L"your-jwt-token";
context.audioOption.connect = false;  // 音声を onSessionJoin に接続
sdk->joinSession(context);

// onSessionJoin コールバック:
void onSessionJoin() override {
    // オーディオの開始
    sdk->getAudioHelper()->startAudio();
    
    // スタートビデオ
    sdk->getVideoHelper()->startVideo();
    
    // セルフビデオの購読
    IZoomVideoSDKUser* myself = sdk->getSessionInfo()->getMyself();
    myself->GetVideoCanvas()->subscribeWithView(selfHwnd, aspect, resolution);
}
``````

---

## パターンはあらゆる特徴に適用される

### オーディオ

``````text
// シングルトンをゲット
IZoomVideoSDKAudioHelper* audioHelper = sdk->getAudioHelper();

// 利用条件
audioHelper->startAudio();
audioHelper->muteAudio(user);
audioHelper->unmuteAudio(user);

// イベントは、デリゲートに到着します
void onUserAudioStatusChanged(...) override { }
``````

### 映像ビデオ

``````text
// シングルトンをゲット
IZoomVideoSDKVideoHelper* videoHelper = sdk->getVideoHelper();

// 利用条件
videoHelper->startVideo();
videoHelper->stopVideo();
videoHelper->switchCamera(deviceId);

// ユーザーの動画を購読する
user->GetVideoCanvas()->subscribeWithView(hwnd, aspect, resolution);

// イベントは、デリゲートに到着します
void onUserVideoStatusChanged(...) override { }
``````

### チャット

``````text
// シングルトンをゲット
IZoomVideoSDKChatHelper* chatHelper = sdk->getChatHelper();

// 利用条件
chatHelper->sendChatToAll(L"Hello everyone!");
chatHelper->sendChatToUser(user, L"Private message");

// イベントは、デリゲートに到着します
void onChatNewMessageNotify(...) override { }
``````

### スクリーンシェア

``````text
// シングルトンをゲット
IZoomVideoSDKShareHelper* shareHelper = sdk->getShareHelper();

// 利用(共有の開始)
shareHelper->startShareScreen(monitorId);
shareHelper->stopShare();

// REMOTE シェアを購読する(コールバック)
void onUserShareStatusChanged(..., IZoomVideoSDKShareAction* shareAction) override {
    shareAction->subscribeWithView(hwnd, aspect);
}
``````

### コマンド・チャネル

``````text
// シングルトンをゲット
IZoomVideoSDKCmdChannel* cmdChannel = sdk->getCmdChannel();

// 利用条件
cmdChannel->sendCommandToAll(L"custom-data");
cmdChannel->sendCommand(user, L"private-data");

// イベントは、デリゲートに到着します
void onCommandReceived(IZoomVideoSDKUser* sender, const zchar_t* cmd) override { }
``````

---

## なぜこのパターンが機能するのか

| ビジョン | デザインの選択 | メリット |
|--------|---------------|---------|
| **シングルトン** | 機能ごとの1つのインスタンス | オブジェクトのライフサイクル管理なし |
| **オブザーバー** | コールバックのデリゲート | デコレーション、イベント主導のコード |
| **ナビゲーション** | ツリー構造 | 予測可能なアクセスパターン |
| **コンサルティング** | どこでも同じパターン | 一度学び、どこでも適用して下さい |

---

## よくある間違い

### 間違い1: 初期トオをサブスクライブ

``````text
// WRONG - ビデオは準備が整っていない
void onUserJoin(...) {
    user->GetVideoCanvas()->subscribeWithView(hwnd, ...);  // エラー!
}

// CORRECT - ビデオステータスを待ちます
void onUserVideoStatusChanged(...) {
    if (user->GetVideoPipe()->getVideoStatus().isOn) {
        user->GetVideoCanvas()->subscribeWithView(hwnd, ...);
    }
}
``````

### 間違い2:メッセージループを欠く

``````text
// WRONG - コールバックは決して火を消さない
sdk->joinSession(context);
while (true) { Sleep(100); }  // メッセージを送らないポンプ!

// CORRECT - Windowsメッセージの処理
while (!done) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    Sleep(10);
}
``````

### 間違い3:リモートユーザーのためのヘルパーの使用

``````text
// WRONG - ヘルパーは、ストリームをのみ制御
sdk->getVideoHelper()->startVideo();  // カメラの起動
sdk->getVideoHelper()->stopVideo();   // カメラを止める

// CORRECT - キャンバスを介してリモートユーザーを購読
remoteUser->GetVideoCanvas()->subscribeWithView(hwnd, ...);
``````

---

## 関連文書

- [シングルトン・ヒエルアーキシー](singleton-hierarchy.md) - 完全なナビゲーションツリー
- [キャンバスと生データ](canvas-vs-raw-data.md) - レンダリングのアプローチの選択
- [委任方法](../references/delegate-methods.md) - すべての80 +コールバック
- [セッション参加パターン](../examples/session-join-pattern.md) - 作業コード

---

**TL;DR** : シングルトン → デリゲート → サブスクリプション & 使用を実行します。この機能は、すべての機能に使用されます。

---

<details>
<summary>原文を開く</summary>

````text
# SDK Architecture Pattern

## The Universal Formula

The Zoom Video SDK follows a **perfectly consistent architecture**. Every feature works the same way:

```
┌─────────────────────────────────────────────────────────────────┐
│                    UNIVERSAL 3-STEP PATTERN                     │
├─────────────────────────────────────────────────────────────────┤
│  1. GET SINGLETON    →  SDK, helpers, session, users            │
│  2. IMPLEMENT DELEGATE →  Event callbacks (IZoomVideoSDKDelegate)│
│  3. SUBSCRIBE & USE   →  Call methods, receive events           │
└─────────────────────────────────────────────────────────────────┘
```

**Once you understand this pattern, you can implement ANY feature.**

---

## Step 1: Get Singleton

The SDK is a tree of singleton objects. You navigate to what you need:

```cpp
// Root singleton
IZoomVideoSDK* sdk = CreateZoomVideoSDKObj();

// Level 1: Helpers (control YOUR streams)
IZoomVideoSDKVideoHelper* videoHelper = sdk->getVideoHelper();
IZoomVideoSDKAudioHelper* audioHelper = sdk->getAudioHelper();
IZoomVideoSDKShareHelper* shareHelper = sdk->getShareHelper();
IZoomVideoSDKChatHelper* chatHelper = sdk->getChatHelper();

// Level 2: Session
IZoomVideoSDKSession* session = sdk->getSessionInfo();

// Level 3: Users
IZoomVideoSDKUser* myself = session->getMyself();
IVideoSDKVector<IZoomVideoSDKUser*>* remoteUsers = session->getRemoteUsers();

// Level 4: Canvas/Pipe (per user)
IZoomVideoSDKCanvas* canvas = user->GetVideoCanvas();
IZoomVideoSDKRawDataPipe* pipe = user->GetVideoPipe();
```

**Key insight**: You don't construct these objects. You navigate to them.

---

## Step 2: Implement Delegate

The SDK uses **observer pattern** for events. Implement `IZoomVideoSDKDelegate`:

```cpp
class MyDelegate : public IZoomVideoSDKDelegate {
public:
    // Session lifecycle
    void onSessionJoin() override {
        std::cout << "Joined session!" << std::endl;
        // Safe to start video, subscribe to users, etc.
    }
    
    void onSessionLeave() override {
        std::cout << "Left session" << std::endl;
    }
    
    // User events
    void onUserJoin(IZoomVideoSDKUserHelper* helper,
                    IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // New users joined - but don't subscribe to video yet!
    }
    
    void onUserVideoStatusChanged(IZoomVideoSDKVideoHelper* helper,
                                  IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // NOW subscribe to video - it's ready
        for (int i = 0; i < userList->GetCount(); i++) {
            IZoomVideoSDKUser* user = userList->GetItem(i);
            if (user->GetVideoPipe()->getVideoStatus().isOn) {
                user->GetVideoCanvas()->subscribeWithView(hwnd, aspect, resolution);
            }
        }
    }
    
    // Chat events
    void onChatNewMessageNotify(IZoomVideoSDKChatHelper* helper,
                                IZoomVideoSDKChatMessage* msg) override {
        std::wcout << L"Chat: " << msg->getContent() << std::endl;
    }
    
    // Share events
    void onUserShareStatusChanged(IZoomVideoSDKShareHelper* helper,
                                  IZoomVideoSDKUser* user,
                                  IZoomVideoSDKShareAction* shareAction) override {
        // Subscribe to remote user's screen share
        shareAction->subscribeWithView(shareHwnd, ZoomVideoSDKVideoAspect_Original);
    }
    
    // ... 80+ more callbacks (implement as empty if not needed)
    void onError(ZoomVideoSDKErrors errorCode, int detailErrorCode) override {}
    void onUserLeave(IZoomVideoSDKUserHelper*, IVideoSDKVector<IZoomVideoSDKUser*>*) override {}
    // etc.
};
```

**Key insight**: All 80+ methods must be implemented (even if empty).

---

## Step 3: Subscribe & Use

Register your delegate and call methods:

```cpp
// Register delegate BEFORE joining
sdk->addListener(new MyDelegate());

// Initialize
ZoomVideoSDKInitParams initParams;
initParams.domain = L"https://zoom.us";
initParams.videoRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
sdk->initialize(initParams);

// Join session
ZoomVideoSDKSessionContext context;
context.sessionName = L"my-session";
context.userName = L"Bot";
context.token = L"your-jwt-token";
context.audioOption.connect = false;  // Connect audio in onSessionJoin
sdk->joinSession(context);

// In onSessionJoin callback:
void onSessionJoin() override {
    // Start audio
    sdk->getAudioHelper()->startAudio();
    
    // Start video
    sdk->getVideoHelper()->startVideo();
    
    // Subscribe to self video
    IZoomVideoSDKUser* myself = sdk->getSessionInfo()->getMyself();
    myself->GetVideoCanvas()->subscribeWithView(selfHwnd, aspect, resolution);
}
```

---

## Pattern Applied to Every Feature

### Audio

```cpp
// Get singleton
IZoomVideoSDKAudioHelper* audioHelper = sdk->getAudioHelper();

// Use
audioHelper->startAudio();
audioHelper->muteAudio(user);
audioHelper->unmuteAudio(user);

// Events arrive in delegate
void onUserAudioStatusChanged(...) override { }
```

### Video

```cpp
// Get singleton
IZoomVideoSDKVideoHelper* videoHelper = sdk->getVideoHelper();

// Use
videoHelper->startVideo();
videoHelper->stopVideo();
videoHelper->switchCamera(deviceId);

// Subscribe to user's video
user->GetVideoCanvas()->subscribeWithView(hwnd, aspect, resolution);

// Events arrive in delegate
void onUserVideoStatusChanged(...) override { }
```

### Chat

```cpp
// Get singleton
IZoomVideoSDKChatHelper* chatHelper = sdk->getChatHelper();

// Use
chatHelper->sendChatToAll(L"Hello everyone!");
chatHelper->sendChatToUser(user, L"Private message");

// Events arrive in delegate
void onChatNewMessageNotify(...) override { }
```

### Screen Share

```cpp
// Get singleton
IZoomVideoSDKShareHelper* shareHelper = sdk->getShareHelper();

// Use (start YOUR share)
shareHelper->startShareScreen(monitorId);
shareHelper->stopShare();

// Subscribe to REMOTE share (in callback)
void onUserShareStatusChanged(..., IZoomVideoSDKShareAction* shareAction) override {
    shareAction->subscribeWithView(hwnd, aspect);
}
```

### Command Channel

```cpp
// Get singleton
IZoomVideoSDKCmdChannel* cmdChannel = sdk->getCmdChannel();

// Use
cmdChannel->sendCommandToAll(L"custom-data");
cmdChannel->sendCommand(user, L"private-data");

// Events arrive in delegate
void onCommandReceived(IZoomVideoSDKUser* sender, const zchar_t* cmd) override { }
```

---

## Why This Pattern Works

| Aspect | Design Choice | Benefit |
|--------|---------------|---------|
| **Singletons** | One instance per feature | No object lifecycle management |
| **Observer** | Delegate callbacks | Decoupled, event-driven code |
| **Navigation** | Tree structure | Predictable access patterns |
| **Consistency** | Same pattern everywhere | Learn once, apply everywhere |

---

## Common Mistakes

### Mistake 1: Subscribing Too Early

```cpp
// WRONG - video not ready
void onUserJoin(...) {
    user->GetVideoCanvas()->subscribeWithView(hwnd, ...);  // Error!
}

// CORRECT - wait for video status
void onUserVideoStatusChanged(...) {
    if (user->GetVideoPipe()->getVideoStatus().isOn) {
        user->GetVideoCanvas()->subscribeWithView(hwnd, ...);
    }
}
```

### Mistake 2: Missing Message Loop

```cpp
// WRONG - callbacks never fire
sdk->joinSession(context);
while (true) { Sleep(100); }  // No message pump!

// CORRECT - process Windows messages
while (!done) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    Sleep(10);
}
```

### Mistake 3: Using Helpers for Remote Users

```cpp
// WRONG - helpers control YOUR streams only
sdk->getVideoHelper()->startVideo();  // Starts YOUR camera
sdk->getVideoHelper()->stopVideo();   // Stops YOUR camera

// CORRECT - subscribe to remote users via their Canvas
remoteUser->GetVideoCanvas()->subscribeWithView(hwnd, ...);
```

---

## Related Documentation

- [Singleton Hierarchy](singleton-hierarchy.md) - Complete navigation tree
- [Canvas vs Raw Data](canvas-vs-raw-data.md) - Choose rendering approach
- [Delegate Methods](../references/delegate-methods.md) - All 80+ callbacks
- [Session Join Pattern](../examples/session-join-pattern.md) - Working code

---

**TL;DR**: Get singleton → Implement delegate → Subscribe & use. This works for every feature.
````

</details>
