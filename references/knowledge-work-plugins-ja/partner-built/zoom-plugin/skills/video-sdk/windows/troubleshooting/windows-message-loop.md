# Windowsメッセージループ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/windows/troubleshooting/windows-message-loop.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/windows/troubleshooting/windows-message-loop.md`

# Windowsメッセージループ

## 「コールバックは火をつけない」の第1原因

SDK コールバックが発動していない場合(onSessionJoin、onUserJoinなど)、Windows メッセージループがほとんど欠落している。

``````text
┌─────────────────────────────────────────────────────────────────┐
│ シンプトム │ カルス │
├─────────────────────────────────────────────────────────────────┤
│ 参加セッション() は成功を返します │ │
│ しかし、onSessionJoin() 決して │ Windows メッセージのループを欠く │
│ 火事 │ │
└─────────────────────────────────────────────────────────────────┘
``````

---

## なぜ必要か

Zoom Video SDK は、コールバックをディスパッチするために **Windowsのメッセージング** を使用します。イベントが発生したとき(ユーザー参加時、ビデオの開始など)、SDK はスレッドのメッセージキューにメッセージを投稿します。これらのメッセージを処理することがない場合、コールバックは決して火をかからないでください。

``````text
SDKイベントの発生
      ↓
SDK は、スレッドのキューにメッセージを投稿します
      ↓
メッセージループは、PeekMessage/GetMessageを呼び出します
      ↓
送信メッセージ
      ↓
コールバックの火災
``````

**メッセージループがなければ、ステップ3は決して起こりません。**

---

## 修正の

### コンソールアプリケーション(GUIなし)

``````text
int main() {
    // SDKの初期化
    IZoomVideoSDK* sdk = CreateZoomVideoSDKObj();
    sdk->initialize(params);
    sdk->addListener(new MyDelegate());
    sdk->joinSession(context);
    
    // ═══════════════════════════════════════════════════════════════
    // CRITICAL: Windows メッセージ ループ
    // ═══════════════════════════════════════════════════════════════
    bool running = true;
    while (running) {
        MSG msg;
        while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
            if (msg.message == WM_QUIT) {
                running = false;
                break;
            }
            TranslateMessage(&msg);
            DispatchMessage(&msg);
        }
        
        // 100% CPUを避けるための小さな睡眠
        Sleep(10);
    }
    
    // クリーンアップ
    sdk->leaveSession(false);
    sdk->cleanup();
    
    return 0;
}
``````

### GUIアプリケーション(WinMain)

GUI アプリケーションは、標準 WinMain では既にメッセージ ループを持っていますが、実行されていることを確認してください。

``````text
int WINAPI WinMain(HINSTANCE hInstance, HINSTANCE hPrevInstance, 
                   LPSTR lpCmdLine, int nCmdShow) {
    // ウィンドウの作成、SDKの初期化など
    
    // 標準メッセージループ
    MSG msg;
    while (GetMessage(&msg, NULL, 0, 0)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    
    return (int)msg.wParam;
}
``````

---

## よくある間違い

### 間違い1:メッセージループがすべてありません

``````text
// WRONG - コールバックは決して火をしません
int main() {
    sdk->joinSession(context);
    
    // 永遠に待っていますが、コールバックは決して火を消さない
    while (!g_joined) {
        Sleep(100);  // メッセージを処理しないように!
    }
}
``````

### 間違い2:間違った糸のメッセージループ

``````text
// WRONG - SDKコールバックはjoinSessionと呼ばれるスレッドに紐付けられます
void WorkerThread() {
    sdk->joinSession(context);  // このスレッドに結び付けられたコールバック
}

int main() {
    std::thread worker(WorkerThread);
    
    // 主スレッドのメッセージループはワーカースレッドのコールバックをサポートしません
    MSG msg;
    while (GetMessage(&msg, NULL, 0, 0)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
}
``````

**修正方法** : SDKメソッドを呼び出したスレッドでメッセージループを実行します。

### 間違い3:メッセージループのブロック

``````text
// WRONG - ブロック呼び出しは、メッセージ処理を防止します
void onSessionJoin() override {
    // メッセージをブロック!
    std::this_thread::sleep_for(std::chrono::seconds(10));
    
    // またはこれ:
    while (waiting) { }  // 無限ループブロックは、すべてをブロックします
}
``````

**修正方法** : コールバックを高速に保ちます。長い操作のために非同期/スレッドを使用します。

---

## 診断チェックリスト

コールバックが発動していない場合:

1. **メッセージループはありますか?**
   - コードの`PeekMessage`または`GetMessage`を探します
   - 同じスレッドでなければいけません `joinSession()`

2. **メッセージループは実行されますか?**
   - ログを追加: `std::cout &lt;&lt; "Processing messages..." &lt;&lt; std::endl;`
   - 連続印刷されるべき

3. **委任登録は?**
   - `sdk->addListener(delegate)` BEFORE と呼ばれるもの `joinSession()`

4. **メソッドは、すべてのデリゲートが実装されていますか?**
   - 純粋な仮想メソッドを欠く = コンパイルエラー
   - 間違ったシグネチャ = コールバックが呼び出されない

5. **SDK は初期化されますか?**
   - 戻り値のチェックをします。 `initialize()`

---

## 最小限の作業例

``````text
#include <windows.h>
#include <iostream>
#include "zoom_video_sdk_api.h"
#include "zoom_video_sdk_interface.h"
#include "zoom_video_sdk_delegate_interface.h"

USING_ZOOM_VIDEO_SDK_NAMESPACE

bool g_joined = false;

class TestDelegate : public IZoomVideoSDKDelegate {
public:
    void onSessionJoin() override {
        std::cout << "*** onSessionJoin fired! ***" << std::endl;
        g_joined = true;
    }
    
    void onError(ZoomVideoSDKErrors err, int detail) override {
        std::cout << "*** onError: " << err << " ***" << std::endl;
    }
    
    // ... 空の他のメソッドをすべて実装する
};

int main() {
    IZoomVideoSDK* sdk = CreateZoomVideoSDKObj();
    
    ZoomVideoSDKInitParams params;
    params.domain = L"https://zoom.us";
    sdk->initialize(params);
    
    sdk->addListener(new TestDelegate());
    
    ZoomVideoSDKSessionContext ctx;
    ctx.sessionName = L"test";
    ctx.userName = L"Bot";
    ctx.token = L"your-jwt";
    ctx.audioOption.connect = false;
    
    sdk->joinSession(ctx);
    
    std::cout << "Starting message loop..." << std::endl;
    
    // 刑事部品
    while (!g_joined) {
        MSG msg;
        while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
            TranslateMessage(&msg);
            DispatchMessage(&msg);
        }
        Sleep(10);
    }
    
    std::cout << "Joined! Exiting..." << std::endl;
    
    sdk->leaveSession(false);
    sdk->cleanup();
    
    return 0;
}
``````

---

## 関連文書

- [セッション参加パターン](../examples/session-join-pattern.md) - 完全な作業コード
- [よくある問題](common-issues.md) - その他のトラブルシューティング
- [SDK 建築パターン](../concepts/sdk-architecture-pattern.md) - イベント主導のデザイン

---

**TL;DR** : 加えて下さい `PeekMessage` / `TranslateMessage` / `DispatchMessage` 同じスレッドでループして、呼び出し `joinSession()` . これは任意ではないです。

---

<details>
<summary>原文を開く</summary>

````text
# Windows Message Loop

## The #1 Cause of "Callbacks Don't Fire"

If your SDK callbacks aren't firing (onSessionJoin, onUserJoin, etc.), you're almost certainly missing the Windows message loop.

```
┌─────────────────────────────────────────────────────────────────┐
│  SYMPTOM                        │  CAUSE                        │
├─────────────────────────────────────────────────────────────────┤
│  joinSession() returns success  │                               │
│  but onSessionJoin() never      │  Missing Windows message loop │
│  fires                          │                               │
└─────────────────────────────────────────────────────────────────┘
```

---

## Why It's Required

The Zoom Video SDK uses **Windows messaging** to dispatch callbacks. When an event occurs (user joins, video starts, etc.), the SDK posts a message to your thread's message queue. If you never process those messages, the callbacks never fire.

```
SDK Event Occurs
      ↓
SDK posts message to your thread's queue
      ↓
Your message loop calls PeekMessage/GetMessage
      ↓
Message is dispatched
      ↓
Your callback fires
```

**Without the message loop, step 3 never happens.**

---

## The Fix

### Console Application (No GUI)

```cpp
int main() {
    // Initialize SDK
    IZoomVideoSDK* sdk = CreateZoomVideoSDKObj();
    sdk->initialize(params);
    sdk->addListener(new MyDelegate());
    sdk->joinSession(context);
    
    // ═══════════════════════════════════════════════════════════════
    // CRITICAL: Windows message loop
    // ═══════════════════════════════════════════════════════════════
    bool running = true;
    while (running) {
        MSG msg;
        while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
            if (msg.message == WM_QUIT) {
                running = false;
                break;
            }
            TranslateMessage(&msg);
            DispatchMessage(&msg);
        }
        
        // Small sleep to avoid 100% CPU
        Sleep(10);
    }
    
    // Cleanup
    sdk->leaveSession(false);
    sdk->cleanup();
    
    return 0;
}
```

### GUI Application (WinMain)

GUI applications using standard WinMain already have a message loop, but make sure it's running:

```cpp
int WINAPI WinMain(HINSTANCE hInstance, HINSTANCE hPrevInstance, 
                   LPSTR lpCmdLine, int nCmdShow) {
    // Create window, initialize SDK, etc.
    
    // Standard message loop
    MSG msg;
    while (GetMessage(&msg, NULL, 0, 0)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    
    return (int)msg.wParam;
}
```

---

## Common Mistakes

### Mistake 1: No Message Loop At All

```cpp
// WRONG - callbacks will never fire
int main() {
    sdk->joinSession(context);
    
    // Waiting forever, but callbacks never fire
    while (!g_joined) {
        Sleep(100);  // No message processing!
    }
}
```

### Mistake 2: Message Loop in Wrong Thread

```cpp
// WRONG - SDK callbacks are tied to the thread that called joinSession
void WorkerThread() {
    sdk->joinSession(context);  // Callbacks tied to this thread
}

int main() {
    std::thread worker(WorkerThread);
    
    // Message loop on main thread won't help worker thread's callbacks
    MSG msg;
    while (GetMessage(&msg, NULL, 0, 0)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
}
```

**Fix**: Run message loop on the same thread that calls SDK methods.

### Mistake 3: Blocking the Message Loop

```cpp
// WRONG - blocking call prevents message processing
void onSessionJoin() override {
    // This blocks the message loop!
    std::this_thread::sleep_for(std::chrono::seconds(10));
    
    // Or this:
    while (waiting) { }  // Infinite loop blocks everything
}
```

**Fix**: Keep callbacks fast. Use async/threading for long operations.

---

## Diagnostic Checklist

If callbacks aren't firing:

1. **Is there a message loop?**
   - Look for `PeekMessage` or `GetMessage` in your code
   - Must be on the same thread that calls `joinSession()`

2. **Is the message loop running?**
   - Add logging: `std::cout << "Processing messages..." << std::endl;`
   - Should print continuously

3. **Is the delegate registered?**
   - `sdk->addListener(delegate)` must be called BEFORE `joinSession()`

4. **Are all delegate methods implemented?**
   - Missing pure virtual methods = compile error
   - Wrong signature = callback not called

5. **Is the SDK initialized?**
   - Check return value of `initialize()`

---

## Minimal Working Example

```cpp
#include <windows.h>
#include <iostream>
#include "zoom_video_sdk_api.h"
#include "zoom_video_sdk_interface.h"
#include "zoom_video_sdk_delegate_interface.h"

USING_ZOOM_VIDEO_SDK_NAMESPACE

bool g_joined = false;

class TestDelegate : public IZoomVideoSDKDelegate {
public:
    void onSessionJoin() override {
        std::cout << "*** onSessionJoin fired! ***" << std::endl;
        g_joined = true;
    }
    
    void onError(ZoomVideoSDKErrors err, int detail) override {
        std::cout << "*** onError: " << err << " ***" << std::endl;
    }
    
    // ... implement all other methods as empty
};

int main() {
    IZoomVideoSDK* sdk = CreateZoomVideoSDKObj();
    
    ZoomVideoSDKInitParams params;
    params.domain = L"https://zoom.us";
    sdk->initialize(params);
    
    sdk->addListener(new TestDelegate());
    
    ZoomVideoSDKSessionContext ctx;
    ctx.sessionName = L"test";
    ctx.userName = L"Bot";
    ctx.token = L"your-jwt";
    ctx.audioOption.connect = false;
    
    sdk->joinSession(ctx);
    
    std::cout << "Starting message loop..." << std::endl;
    
    // THE CRITICAL PART
    while (!g_joined) {
        MSG msg;
        while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
            TranslateMessage(&msg);
            DispatchMessage(&msg);
        }
        Sleep(10);
    }
    
    std::cout << "Joined! Exiting..." << std::endl;
    
    sdk->leaveSession(false);
    sdk->cleanup();
    
    return 0;
}
```

---

## Related Documentation

- [Session Join Pattern](../examples/session-join-pattern.md) - Complete working code
- [Common Issues](common-issues.md) - Other troubleshooting
- [SDK Architecture Pattern](../concepts/sdk-architecture-pattern.md) - Event-driven design

---

**TL;DR**: Add `PeekMessage`/`TranslateMessage`/`DispatchMessage` loop on the same thread that calls `joinSession()`. This is NOT optional.
````

</details>
