# Windowsメッセージ ループ条件

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/troubleshooting/windows-message-loop.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/troubleshooting/windows-message-loop.md`

# Windowsメッセージ ループ条件

## 重要な問題:SDKコールバックは、フィリングしません

### 問題点

**シンプトム** : 認証時間アウト、コールバックは実行しません
``````text
[AUTH] SDKAuth の呼び出し
[AUTH] コールバック待ち...
[30秒後に待機する階段...]
ERROR:認証タイムアウト
``````

**根本原因** : ZoomウィンドウズSDKは**Windowsメッセージポンプ**を使用してコールバックをディスパッチします。 Windowsメッセージの処理がなければ、コールバックはキューされますが、配信されません。

---

## なぜこのハッペン

SDK は、同期操作のために COM/Windows メッセージングを使用します。

1. **SDK の糸** : Zoomサーバからの応答を受信
2. **Windowsメッセージ投稿** : アプリケーションのメッセージキューへ 
3. **申請書はプロセスをしなければならない** : ビア `GetMessage()` または `PeekMessage()`
4. **メッセージの送信** : コールバック関数は最後に呼び出される

**メッセージ処理なし** : メッセージのキューアップ → 決してディスパッチ → コールバックは火を発さない → タイムアウト

---

## ソリューション

### パターン1:PeekMessage()で非ブロック解除(推奨)

条件をチェックしたり、タイムアウトを実装する必要がある場合に使用します。

``````text
bool WaitForAuthentication() {
    auto startTime = std::chrono::steady_clock::now();
    
    while (!g_authenticated && !g_exit) {
        // CRITICAL:SDKコールバックのWindowsメッセージ処理!
        MSG msg;
        while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
            TranslateMessage(&msg);
            DispatchMessage(&msg);
        }
        
        // タイムアウトのチェック
        auto elapsed = std::chrono::duration_cast<std::chrono::seconds>(
            std::chrono::steady_clock::now() - startTime).count();
        if (elapsed >= 30) {
            return false; // タイムアウト
        }
        
        // CPUの回転を避ける小さい睡眠
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
    
    return g_authenticated;
}
``````

### パターン2: GetMessage()でブロックする

主要な適用ループのために使用して下さい:

``````text
int main() {
    // ... SDKの初期化、認証、ミーティング参加...
    
    // メインメッセージループ
    MSG msg;
    while (GetMessage(&msg, nullptr, 0, 0)) {
        if (msg.message == WM_QUIT) {
            break;
        }
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    
    // クリーンアップ
    CleanUPSDK();
    return 0;
}
``````

### パターン3:ハイブリッドアプローチ(当社のソリューション)

カスタム出口条件でメッセージ処理をブロックしないメッセージを結合します。

``````text
// 認証待ち時間
while (!g_authenticated && !g_exit) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}

// 主な用途ループ
while (!g_exit) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        if (msg.message == WM_QUIT) {
            g_exit = true;
            break;
        }
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    
    // ほかの作業はここまで行ってください。
    ProcessVideoFrames();
    
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
``````

---

## よくある間違い

### ・・・ 間違った: 眠るだけ

``````text
// 決して仕事しません。コールバックはディスパッチされません!
while (!g_authenticated) {
    std::this_thread::sleep_for(std::chrono::seconds(1));
}
``````

### 〇 間違った:std を使用して: condition_variable メッセージなし

``````text
// コールバックは火をつけません。メッセージ処理は行いません!
std::unique_lock<std::mutex> lock(mutex);
cv.wait(lock, []{ return g_authenticated; });
``````

### ✅ 正しい:条件のチェックが付いているメッセージ ループ

``````text
while (!g_authenticated) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
``````

---

## メッセージ処理が必要な場所

これらのシナリオでWindowsメッセージを処理する必要があります。

### 1. 認証
``````text
authService->SDKAuth(authContext);

// 待ち時間にメッセージを処理する必要
while (!authenticated) {
    ProcessMessages();
}
``````

### 2. 会議に参加する
``````text
meetingService->Join(joinParam);

// 待ち時間にメッセージを処理する必要
while (meetingStatus != IN_MEETING) {
    ProcessMessages();
}
``````

### 3. 主要な適用ループ
``````text
// 継続的にメッセージを処理する必要
while (!exit) {
    ProcessMessages();
}
``````

### 4. 任意のSDKコールバックの待機
待ち時間:
- `onAuthenticationReturn()`
- `onMeetingStatusChanged()`
- `onRawDataFrameReceived()`
- 他のSDKコールバック

Windowsメッセージ処理をする必要があります!

---

## デバッグのヒント

### メッセージループが見逃しているかどうかを通知する方法

**症状**:
- コールバックは決して火を消さない
- 10-30秒後のタイムアウト
- SDKからエラーメッセージがない場合
- デバッグ出力は「待って...」が、何も起こらない

**クイックテスト**:
コールバックにログを追加:
``````text
void onAuthenticationReturn(AuthResult ret) {
    std::cout << "CALLBACK FIRED!" << std::endl;  // プリントは今までですか?
}
``````

「CALLBACK FIRED!」が見つからない場合は、メッセージ処理は行いません。

### デバッグヘルパー機能

``````text
void ProcessMessagesWithDebug() {
    MSG msg;
    int messageCount = 0;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        messageCount++;
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    if (messageCount > 0) {
        std::cout << "Processed " << messageCount << " messages" << std::endl;
    }
}
``````

---

## PeekMessageとGetMessage

| 機能 | PeekMessage | GetMessage |
|---------|-------------|------------|
| **ブロック** | いいえ | はい |
| **メッセージがない場合の返送** | すぐに | ウエート |
| **よいのための** | タイムアウト、条件 | メインメッセージループ |
| **CPU の使用** | スピンできる(睡眠を追加) | 効率性を向上 |
| **柔軟性** | グレード | 低いです |

### それぞれの用途に

**PeekMessage**: 
- SDKコールバックをタイムアウトで待ち合わせる
- 他の条件を点検する必要がある場合
- 他社との併用の場合

**GetMessage**:
- 主要な適用メッセージ ループ
- CPUの効率的な使用量を望むとき
- 標準的なWindowsの塗布パターン

---

## 完全な例

``````text
#include <windows.h>
#include <zoom_sdk.h>
#include <auth_service_interface.h>
#include <iostream>
#include <chrono>
#include <thread>

using namespace ZOOM_SDK_NAMESPACE;

bool g_authenticated = false;
bool g_exit = false;

class MyAuthListener : public IAuthServiceEvent {
public:
    void onAuthenticationReturn(AuthResult ret) override {
        std::cout << "Auth callback received!" << std::endl;
        if (ret == AUTHRET_SUCCESS) {
            g_authenticated = true;
        }
    }
    // ・・・その他必要方法...
};

bool AuthenticateWithMessageLoop(IAuthService* authService, const wchar_t* jwt) {
    authService->SetEvent(new MyAuthListener());
    
    AuthContext context;
    context.jwt_token = jwt;
    
    if (authService->SDKAuth(context) != SDKERR_SUCCESS) {
        return false;
    }
    
    // メッセージ処理でコールバックを待ちます
    auto startTime = std::chrono::steady_clock::now();
    while (!g_authenticated && !g_exit) {
        // Windows メッセージの処理 - 臨床!
        MSG msg;
        while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
            TranslateMessage(&msg);
            DispatchMessage(&msg);
        }
        
        // タイムアウト(30秒)
        auto elapsed = std::chrono::duration_cast<std::chrono::seconds>(
            std::chrono::steady_clock::now() - startTime).count();
        if (elapsed >= 30) {
            std::cerr << "Authentication timeout" << std::endl;
            return false;
        }
        
        // CPUの回転を避ける小さい睡眠
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
    
    return g_authenticated;
}

int main() {
    // SDKの初期化
    InitParam initParam;
    initParam.strWebDomain = L"https://zoom.us";
    InitSDK(initParam);
    
    // authサービスを作成する
    IAuthService* authService = nullptr;
    CreateAuthService(&authService);
    
    // メッセージループで認証
    if (!AuthenticateWithMessageLoop(authService, L"your-jwt-token")) {
        std::cerr << "Authentication failed" << std::endl;
        return 1;
    }
    
    std::cout << "Authenticated successfully!" << std::endl;
    
    // メッセージを処理する主要な適用ループ
    while (!g_exit) {
        MSG msg;
        while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
            if (msg.message == WM_QUIT) {
                g_exit = true;
                break;
            }
            TranslateMessage(&msg);
            DispatchMessage(&msg);
        }
        
        // ほかの作業をします。
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
    
    // クリーンアップ
    CleanUPSDK();
    return 0;
}
``````

---

## なぜSDKドキュメントがメンションされていないのか

1. **想定される知識** : Windows 開発者は、メッセージ ポンプについて知ることが期待されています
2. **サンプルコードはそれを使用します** : 明らかにできないようなパターンが異なっている
3. **明示的に要求されない**: メッセージループが既にある場合は正常に動作します
4. **プラットフォーム固有の** : Windows SDK にのみ影響します。

---

## 主要テイクアウト

1. **Windowsメッセージの処理** SDKコールバックを待ち受けた場合
2. **PeekMessage() を使う** タイムアウトでブロック解除しない
3. **GetMessage() を使う** 主用途ループ用
4. **睡眠を追加** PeekMessage()でCPUの回転を回避する
5. **コールバックをテストする** メッセージループが動作していることを確認する
6. **任意ではありません** - SDKは動作しません

---

## 関連課題

- **認証タイムアウト** : 通常、メッセージのループが不足している
- **会議の参加タイムアウト** : 同じ問題
- **ビデオフレームなし** : メインアプリケーションループでメッセージループをチェック
- **コールバックの遅延** : メッセージ処理が十分に頻繁であることを確認します

---

## 関連資料

- [認証フローパターン](../examples/authentication-pattern.md)
- [共通のビルドエラー](build-errors.md)
- [SDK の初期化](../SKILL.ja.md)

---

<details>
<summary>原文を開く</summary>

````text
# Windows Message Loop Requirement

## Critical Issue: SDK Callbacks Not Firing

### The Problem

**Symptom**: Authentication times out, callbacks never execute
```
[AUTH] Calling SDKAuth...
[AUTH] Waiting for callback...
[Still waiting after 30 seconds...]
ERROR: Authentication timeout
```

**Root Cause**: The Zoom Windows SDK uses the **Windows message pump** to dispatch callbacks. Without processing Windows messages, callbacks are queued but never delivered.

---

## Why This Happens

The SDK uses COM/Windows messaging for asynchronous operations:

1. **SDK Thread**: Receives response from Zoom servers
2. **Posts Windows Message**: To application's message queue  
3. **Application Must Process**: Via `GetMessage()` or `PeekMessage()`
4. **Message Dispatched**: Callback function finally invoked

**Without message processing**: Messages queue up → Never dispatched → Callbacks never fire → Timeout

---

## The Solution

### Pattern 1: Non-Blocking with PeekMessage() (Recommended)

Use when you need to check conditions or implement timeouts:

```cpp
bool WaitForAuthentication() {
    auto startTime = std::chrono::steady_clock::now();
    
    while (!g_authenticated && !g_exit) {
        // CRITICAL: Process Windows messages for SDK callbacks!
        MSG msg;
        while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
            TranslateMessage(&msg);
            DispatchMessage(&msg);
        }
        
        // Check timeout
        auto elapsed = std::chrono::duration_cast<std::chrono::seconds>(
            std::chrono::steady_clock::now() - startTime).count();
        if (elapsed >= 30) {
            return false; // Timeout
        }
        
        // Small sleep to avoid CPU spinning
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
    
    return g_authenticated;
}
```

### Pattern 2: Blocking with GetMessage()

Use for main application loop:

```cpp
int main() {
    // ... initialize SDK, authenticate, join meeting ...
    
    // Main message loop
    MSG msg;
    while (GetMessage(&msg, nullptr, 0, 0)) {
        if (msg.message == WM_QUIT) {
            break;
        }
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    
    // Cleanup
    CleanUPSDK();
    return 0;
}
```

### Pattern 3: Hybrid Approach (Our Solution)

Combines non-blocking message processing with custom exit conditions:

```cpp
// During authentication wait
while (!g_authenticated && !g_exit) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}

// Main application loop
while (!g_exit) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        if (msg.message == WM_QUIT) {
            g_exit = true;
            break;
        }
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    
    // Do other work here
    ProcessVideoFrames();
    
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
```

---

## Common Mistakes

### ❌ Wrong: Just Sleeping

```cpp
// This will NEVER work - callbacks never dispatched!
while (!g_authenticated) {
    std::this_thread::sleep_for(std::chrono::seconds(1));
}
```

### ❌ Wrong: Using std::condition_variable Without Messages

```cpp
// Callbacks won't fire - no message processing!
std::unique_lock<std::mutex> lock(mutex);
cv.wait(lock, []{ return g_authenticated; });
```

### ✅ Correct: Message Loop with Condition Check

```cpp
while (!g_authenticated) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
```

---

## Where Message Processing is Required

You MUST process Windows messages in these scenarios:

### 1. Authentication
```cpp
authService->SDKAuth(authContext);

// MUST process messages while waiting
while (!authenticated) {
    ProcessMessages();
}
```

### 2. Joining Meeting
```cpp
meetingService->Join(joinParam);

// MUST process messages while waiting
while (meetingStatus != IN_MEETING) {
    ProcessMessages();
}
```

### 3. Main Application Loop
```cpp
// MUST continuously process messages
while (!exit) {
    ProcessMessages();
}
```

### 4. Waiting for Any SDK Callback
Any time you're waiting for:
- `onAuthenticationReturn()`
- `onMeetingStatusChanged()`
- `onRawDataFrameReceived()`
- Any other SDK callback

You MUST be processing Windows messages!

---

## Debugging Tips

### How to Tell if Message Loop is Missing

**Symptoms**:
- Callbacks never fire
- Timeouts after 10-30 seconds
- No error messages from SDK
- Debug output shows "waiting..." but nothing happens

**Quick Test**:
Add logging in your callback:
```cpp
void onAuthenticationReturn(AuthResult ret) {
    std::cout << "CALLBACK FIRED!" << std::endl;  // Does this ever print?
}
```

If you never see "CALLBACK FIRED!", you're not processing messages.

### Debug Helper Function

```cpp
void ProcessMessagesWithDebug() {
    MSG msg;
    int messageCount = 0;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        messageCount++;
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    if (messageCount > 0) {
        std::cout << "Processed " << messageCount << " messages" << std::endl;
    }
}
```

---

## PeekMessage vs GetMessage

| Feature | PeekMessage | GetMessage |
|---------|-------------|------------|
| **Blocking** | No | Yes |
| **Returns if no messages** | Immediately | Waits |
| **Good for** | Timeouts, conditions | Main message loop |
| **CPU Usage** | Can spin (add sleep) | Efficient |
| **Flexibility** | High | Low |

### When to Use Each

**PeekMessage**: 
- When waiting for SDK callbacks with timeout
- When you need to check other conditions
- When combining with other work

**GetMessage**:
- Main application message loop
- When you want efficient CPU usage
- Standard Windows application pattern

---

## Complete Example

```cpp
#include <windows.h>
#include <zoom_sdk.h>
#include <auth_service_interface.h>
#include <iostream>
#include <chrono>
#include <thread>

using namespace ZOOM_SDK_NAMESPACE;

bool g_authenticated = false;
bool g_exit = false;

class MyAuthListener : public IAuthServiceEvent {
public:
    void onAuthenticationReturn(AuthResult ret) override {
        std::cout << "Auth callback received!" << std::endl;
        if (ret == AUTHRET_SUCCESS) {
            g_authenticated = true;
        }
    }
    // ... other required methods ...
};

bool AuthenticateWithMessageLoop(IAuthService* authService, const wchar_t* jwt) {
    authService->SetEvent(new MyAuthListener());
    
    AuthContext context;
    context.jwt_token = jwt;
    
    if (authService->SDKAuth(context) != SDKERR_SUCCESS) {
        return false;
    }
    
    // Wait for callback with message processing
    auto startTime = std::chrono::steady_clock::now();
    while (!g_authenticated && !g_exit) {
        // Process Windows messages - CRITICAL!
        MSG msg;
        while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
            TranslateMessage(&msg);
            DispatchMessage(&msg);
        }
        
        // Check timeout (30 seconds)
        auto elapsed = std::chrono::duration_cast<std::chrono::seconds>(
            std::chrono::steady_clock::now() - startTime).count();
        if (elapsed >= 30) {
            std::cerr << "Authentication timeout" << std::endl;
            return false;
        }
        
        // Small sleep to avoid CPU spinning
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
    
    return g_authenticated;
}

int main() {
    // Initialize SDK
    InitParam initParam;
    initParam.strWebDomain = L"https://zoom.us";
    InitSDK(initParam);
    
    // Create auth service
    IAuthService* authService = nullptr;
    CreateAuthService(&authService);
    
    // Authenticate with message loop
    if (!AuthenticateWithMessageLoop(authService, L"your-jwt-token")) {
        std::cerr << "Authentication failed" << std::endl;
        return 1;
    }
    
    std::cout << "Authenticated successfully!" << std::endl;
    
    // Main application loop with message processing
    while (!g_exit) {
        MSG msg;
        while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
            if (msg.message == WM_QUIT) {
                g_exit = true;
                break;
            }
            TranslateMessage(&msg);
            DispatchMessage(&msg);
        }
        
        // Do other work
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
    
    // Cleanup
    CleanUPSDK();
    return 0;
}
```

---

## Why SDK Documentation Doesn't Mention This

1. **Assumed knowledge**: Windows developers are expected to know about message pumps
2. **Sample code uses it**: But in different patterns that might not be obvious
3. **Not explicitly required**: Works fine if you already have a message loop
4. **Platform-specific**: Only affects Windows SDK

---

## Key Takeaways

1. **Always process Windows messages** when waiting for SDK callbacks
2. **Use PeekMessage()** for non-blocking with timeout
3. **Use GetMessage()** for main application loop
4. **Add sleep** to avoid CPU spinning with PeekMessage()
5. **Test callbacks** to verify message loop is working
6. **This is not optional** - SDK will not work without it

---

## Related Issues

- **Authentication timeout**: Usually caused by missing message loop
- **Meeting join timeout**: Same issue
- **No video frames**: Check message loop in main application loop
- **Callbacks delayed**: Ensure message processing is frequent enough

---

## See Also

- [Authentication Flow Pattern](../examples/authentication-pattern.md)
- [Common Build Errors](build-errors.md)
- [SDK Initialization](../SKILL.md#initialization)
````

</details>
