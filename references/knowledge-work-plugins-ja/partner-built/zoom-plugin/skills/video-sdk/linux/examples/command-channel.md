# コマンド・チャネル

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/linux/examples/command-channel.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/linux/examples/command-channel.md`

# コマンド・チャネル

Linux の参加者間のカスタムコマンドメッセージングのための完全な作業コード。

**公式サンプル**: [videosdk-linux-raw-recording-sample](https://github.com/zoom/videosdk-linux-raw-recording-sample)

---

## 概要

コマンド・チャネルは、同じセッション内で参加者間でカスタムデータ交換を可能にします。例:
- アプリケーション固有のシグナル伝達
- セッション転送/待合室コーディネート
- リアルタイムコラボレーションデータ
- カスタム制御メッセージ

``````text
+-------------------------------------------------------------------+
|                    コマンド・シャネル・フロー(Linux) |
+-------------------------------------------------------------------+
|  送信者: |
|    getCmdChannel() -> sendCommand(nullptr, msg) [broadcast] |
|    getCmdChannel() -> sendCommand(user,msg) [targeted] |
|                                                                   |
|  受信機: |
|    onCommandReceived(sender, command) コールバック |
|                                                                   |
|  重要:コマンド・チャネルはSESSION-SCOPEDです。 |
|  異なるセッションでは、スパンしません。 |
+-------------------------------------------------------------------+
``````

**Windowsのキーの違い** : Linux では、文字列は `const char*` (UTF-8) で、 `const wchar_t*` (全文字列) ではありません。比較については、[ [Windowsのコマンド チャネル](../../windows/examples/command-channel.md)] を参照してください。

---

## 制限事項

| 制限なし | バリュー |
|-------|-------|
| 最高のメッセージ率 | 60 メッセージ/秒 |
| 最高のメッセージ サイズ | ～1KB おすすめ |
| 信頼性 | 最善の努力(保証なし) |
| 範囲 | 同じセッションのみ |

**注意:** : コマンドは、永続化されていない - 以前のコマンドを受信しない

---

## ねじ込み条件

すべてのSDK呼び出し — を含む `getCmdChannel()` と `sendCommand()` — は、GLibのメインスレッドから作られなければなりません。SDKメソッドを`std::thread`または任意のバックグラウンドスレッドが返す`ZoomVideoSDKErrors_Internal_Error`(エラーコード2)から呼びます。

背景スレッドからSDKの呼び出しをスケジュールするためには、 `g_idle_add()` を使用します。詳細は、[よくある問題](../troubleshooting/common-issues.md) を参照してください。

---

## 完全な働くコード

### CommandHandler.h

``````text
#ifndef COMMAND_HANDLER_H
#define COMMAND_HANDLER_H

#include "zoom_video_sdk_api.h"
#include "zoom_video_sdk_interface.h"
#include <glib.h>
#include <string>
#include <functional>

USING_ZOOM_VIDEO_SDK_NAMESPACE

class CommandHandler {
public:
    CommandHandler(IZoomVideoSDK* sdk);

    // コマンドを送信します(GLibのメインスレッドから呼び出される必要があります)
    bool SendToAll(const std::string& command);
    bool SendToUser(IZoomVideoSDKUser* user, const std::string& command);

    // 背景スレッドから送信するスケジュール(スレッドセーフ)
    void SendToAllFromBackground(const std::string& command);

    // 接続状況
    bool IsConnected() const { return m_connected; }

    // デリゲートからのコールバック
    void OnCommandReceived(IZoomVideoSDKUser* sender, const char* command);
    void OnConnectResult(bool success);

    // メッセージハンドラを設定する
    using MessageCallback = std::function<void(IZoomVideoSDKUser*, const std::string&)>;
    void SetMessageHandler(MessageCallback callback) { m_callback = callback; }

private:
    IZoomVideoSDK* m_sdk;
    IZoomVideoSDKCmdChannel* m_cmdChannel;
    bool m_connected;
    MessageCallback m_callback;
};

#endif // COMMAND_HANDLER_H
``````

### CommandHandler.cpp

``````text
#include "CommandHandler.h"
#include <cstdio>

// コンテキスト struct for g_idle_add () — バックグラウンドスレッドからSDK 呼び出しをスケジュールするために使用される
struct SendCmdContext {
    IZoomVideoSDK* sdk;
    std::string cmd;
};

// GLibメインスレッドで実行 —SDKメソッドを呼び出して安全
static gboolean sendCommandOnMainThread(gpointer data) {
    auto* ctx = static_cast<SendCmdContext*>(data);
    IZoomVideoSDKCmdChannel* ch = ctx->sdk->getCmdChannel();
    if (ch) {
        ZoomVideoSDKErrors err = ch->sendCommand(nullptr, ctx->cmd.c_str());
        if (err != ZoomVideoSDKErrors_Success) {
            printf("[CMD] Send failed: %d\n", err);
        }
    }
    delete ctx;
    return G_SOURCE_REMOVE;  // ワンショット — 繰り返さない
}

CommandHandler::CommandHandler(IZoomVideoSDK* sdk)
    : m_sdk(sdk)
    , m_cmdChannel(nullptr)
    , m_connected(false) {
}

bool CommandHandler::SendToAll(const std::string& command) {
    if (!m_cmdChannel) {
        m_cmdChannel = m_sdk->getCmdChannel();
    }

    if (!m_cmdChannel) {
        printf("[CMD] Command channel not available\n");
        return false;
    }

    ZoomVideoSDKErrors err = m_cmdChannel->sendCommand(nullptr, command.c_str());
    if (err == ZoomVideoSDKErrors_Success) {
        printf("[CMD] Sent to all: %s\n", command.c_str());
        return true;
    }

    printf("[CMD] Send failed: %d\n", err);
    return false;
}

bool CommandHandler::SendToUser(IZoomVideoSDKUser* user, const std::string& command) {
    if (!user) return false;

    if (!m_cmdChannel) {
        m_cmdChannel = m_sdk->getCmdChannel();
    }

    if (!m_cmdChannel) {
        return false;
    }

    ZoomVideoSDKErrors err = m_cmdChannel->sendCommand(user, command.c_str());
    if (err == ZoomVideoSDKErrors_Success) {
        printf("[CMD] Sent to %s: %s\n", user->getUserName(), command.c_str());
        return true;
    }

    printf("[CMD] Send failed: %d\n", err);
    return false;
}

void CommandHandler::SendToAllFromBackground(const std::string& command) {
    // スレッドセーフ: g_idle_add キューは、GLib メイン ループに動作します
    auto* ctx = new SendCmdContext{m_sdk, command};
    g_idle_add(sendCommandOnMainThread, ctx);
}

void CommandHandler::OnCommandReceived(IZoomVideoSDKUser* sender, const char* command) {
    if (!sender || !command) return;

    std::string cmdStr(command);
    printf("[CMD] From %s: %s\n", sender->getUserName(), cmdStr.c_str());

    if (m_callback) {
        m_callback(sender, cmdStr);
    }
}

void CommandHandler::OnConnectResult(bool success) {
    m_connected = success;
    printf("[CMD] Command channel %s\n", success ? "connected" : "failed");
}
``````

### Delegate での使用

``````text
class BotDelegate : public IZoomVideoSDKDelegate {
private:
    CommandHandler* m_cmdHandler;

public:
    BotDelegate(IZoomVideoSDK* sdk) {
        m_cmdHandler = new CommandHandler(sdk);

        m_cmdHandler->SetMessageHandler([this](IZoomVideoSDKUser* sender,
                                                const std::string& cmd) {
            HandleCommand(sender, cmd);
        });
    }

    void onCommandChannelConnectResult(bool isSuccess) override {
        m_cmdHandler->OnConnectResult(isSuccess);
        if (isSuccess) {
            // チャンネルの準備 — コマンドを今すぐ送信する安全な
            m_cmdHandler->SendToAll("{\"type\":\"hello\"}");
        }
    }

    void onCommandReceived(IZoomVideoSDKUser* sender, const zchar_t* strCmd) override {
        m_cmdHandler->OnCommandReceived(sender, strCmd);
    }

    // ... 他の委任方法...

private:
    void HandleCommand(IZoomVideoSDKUser* sender, const std::string& cmd) {
        // JSON コマンドをパースする
        if (cmd.find("\"type\":\"ping\"") != std::string::npos) {
            m_cmdHandler->SendToUser(sender, "{\"type\":\"pong\"}");
        }
    }
};
``````

---

## 背景糸から送信する

ポーリングスレッド、HTTPハンドラ、または非メインスレッドからコマンドをトリガーする必要がある場合は、使用してください。 `SendToAllFromBackground()` 社内で利用する `g_idle_add()` :

``````text
// 背景のポーリングスレッドから:
void pollingThread(CommandHandler* cmdHandler) {
    while (running) {
        std::string data = fetchDataFromServer();
        if (!data.empty()) {
            // スレッドセーフ — GLib のメインスレッドのスケジュール
            cmdHandler->SendToAllFromBackground(data);
        }
        std::this_thread::sleep_for(std::chrono::seconds(3));
    }
}
``````

**背景スレッドから直接 `sendCommand()` を呼び出すことはありません。** — エラーコード2 ( `Internal_Error` ) を返します。

---

## コマンドチャネルのライフサイクル

1. `joinSession()` 呼び出し — コマンド・チャネルが自動的に接続します
2. `onCommandChannelConnectResult(true)` 準備が整ったときに火を発火
3. コマンドを`sendCommand(nullptr, msg)`(ブロードキャスト)または`sendCommand(user, msg)`(ターゲット)で送信する
4. `onCommandReceived(sender, command)`コールバックでコマンドを受け取る
5. セッションを離れるときにチャネルの切断

**セッションスコープ** : コマンド・チャネルは、同じセッションで参加者間でのみ動作します。異なるセッションでは動作しません。

---

## よくある問題

### コマンドが受信されない

**原因** : チャネルがまだ接続されていない

**修正方法** : 待ち合わせ `onCommandChannelConnectResult(true)` 送信前に:
``````text
void onCommandChannelConnectResult(bool isSuccess) override {
    if (isSuccess) {
        // コマンドを送信するために安全
    }
}
``````

### sendCommand のエラー2 ( Internal_Error)

**原因** : 背景スレッドからSDKを呼び出す

**修正方法** : ご使用の `g_idle_add()` は、GLib のメインスレッドでスケジュールします (上記 SendToAllFromBackground を参照してください)。

### ターゲットにされた送信失敗

**原因** : ユーザが切断した場合、ユーザのポインタはストール値になる

**修正方法** : より信頼性が高い放送( `sendCommand(nullptr, msg)`)を使用してください。
``````text
// より信頼性が高い — 放送されるすべてのもの
cmdChannel->sendCommand(nullptr, msg.c_str());

// リスク — ユーザーポインタは、
cmdChannel->sendCommand(userPtr, msg.c_str());
``````

---

## 関連文書

- [セッション参加パターン](session-join-pattern.md) - セッション設定とGLibメインループ
- [よくある問題](../troubleshooting/common-issues.md) - ネジとGLibの要件
- [Windowsのコマンド チャネル](../../windows/examples/command-channel.md) - Windows 等価 (使用 wchar_t )
- [Webコマンドチャネル](../../web/examples/command-channel.md) - Web SDK 等価
- [認可](../../references/authorization.md) - JWT のホスト/ホストのためのロールタイプ

---

<details>
<summary>原文を開く</summary>

````text
# Command Channel

Complete working code for custom command messaging between participants on Linux.

**Official Sample**: [videosdk-linux-raw-recording-sample](https://github.com/zoom/videosdk-linux-raw-recording-sample)

---

## Overview

The command channel enables custom data exchange between participants within the same session. Use cases:
- Application-specific signaling
- Session transfer / waiting room coordination
- Real-time collaboration data
- Custom control messages

```
+-------------------------------------------------------------------+
|                    COMMAND CHANNEL FLOW (Linux)                    |
+-------------------------------------------------------------------+
|  Sender:                                                          |
|    getCmdChannel() -> sendCommand(nullptr, msg) [broadcast]       |
|    getCmdChannel() -> sendCommand(user, msg)    [targeted]        |
|                                                                   |
|  Receiver:                                                        |
|    onCommandReceived(sender, command) callback                    |
|                                                                   |
|  IMPORTANT: Command channel is SESSION-SCOPED.                    |
|  It does NOT span across different sessions.                      |
+-------------------------------------------------------------------+
```

**Key differences from Windows**: On Linux, strings are `const char*` (UTF-8), not `const wchar_t*` (wide strings). See [Windows Command Channel](../../windows/examples/command-channel.md) for comparison.

---

## Limitations

| Limit | Value |
|-------|-------|
| Max message rate | 60 messages/second |
| Max message size | ~1KB recommended |
| Reliability | Best effort (not guaranteed) |
| Scope | Same session only |

**Note**: Commands are not persisted - late joiners won't receive previous commands.

---

## Threading Requirement

ALL SDK calls — including `getCmdChannel()` and `sendCommand()` — must be made from the GLib main thread. Calling SDK methods from a `std::thread` or any background thread returns `ZoomVideoSDKErrors_Internal_Error` (error code 2).

Use `g_idle_add()` to schedule SDK calls from background threads. See [Common Issues](../troubleshooting/common-issues.md) for details.

---

## Complete Working Code

### CommandHandler.h

```cpp
#ifndef COMMAND_HANDLER_H
#define COMMAND_HANDLER_H

#include "zoom_video_sdk_api.h"
#include "zoom_video_sdk_interface.h"
#include <glib.h>
#include <string>
#include <functional>

USING_ZOOM_VIDEO_SDK_NAMESPACE

class CommandHandler {
public:
    CommandHandler(IZoomVideoSDK* sdk);

    // Send commands (MUST be called from GLib main thread)
    bool SendToAll(const std::string& command);
    bool SendToUser(IZoomVideoSDKUser* user, const std::string& command);

    // Schedule send from a background thread (thread-safe)
    void SendToAllFromBackground(const std::string& command);

    // Connection status
    bool IsConnected() const { return m_connected; }

    // Callbacks from delegate
    void OnCommandReceived(IZoomVideoSDKUser* sender, const char* command);
    void OnConnectResult(bool success);

    // Set message handler
    using MessageCallback = std::function<void(IZoomVideoSDKUser*, const std::string&)>;
    void SetMessageHandler(MessageCallback callback) { m_callback = callback; }

private:
    IZoomVideoSDK* m_sdk;
    IZoomVideoSDKCmdChannel* m_cmdChannel;
    bool m_connected;
    MessageCallback m_callback;
};

#endif // COMMAND_HANDLER_H
```

### CommandHandler.cpp

```cpp
#include "CommandHandler.h"
#include <cstdio>

// Context struct for g_idle_add() — used to schedule SDK calls from background threads
struct SendCmdContext {
    IZoomVideoSDK* sdk;
    std::string cmd;
};

// Runs on the GLib main thread — safe to call SDK methods here
static gboolean sendCommandOnMainThread(gpointer data) {
    auto* ctx = static_cast<SendCmdContext*>(data);
    IZoomVideoSDKCmdChannel* ch = ctx->sdk->getCmdChannel();
    if (ch) {
        ZoomVideoSDKErrors err = ch->sendCommand(nullptr, ctx->cmd.c_str());
        if (err != ZoomVideoSDKErrors_Success) {
            printf("[CMD] Send failed: %d\n", err);
        }
    }
    delete ctx;
    return G_SOURCE_REMOVE;  // One-shot — do not repeat
}

CommandHandler::CommandHandler(IZoomVideoSDK* sdk)
    : m_sdk(sdk)
    , m_cmdChannel(nullptr)
    , m_connected(false) {
}

bool CommandHandler::SendToAll(const std::string& command) {
    if (!m_cmdChannel) {
        m_cmdChannel = m_sdk->getCmdChannel();
    }

    if (!m_cmdChannel) {
        printf("[CMD] Command channel not available\n");
        return false;
    }

    ZoomVideoSDKErrors err = m_cmdChannel->sendCommand(nullptr, command.c_str());
    if (err == ZoomVideoSDKErrors_Success) {
        printf("[CMD] Sent to all: %s\n", command.c_str());
        return true;
    }

    printf("[CMD] Send failed: %d\n", err);
    return false;
}

bool CommandHandler::SendToUser(IZoomVideoSDKUser* user, const std::string& command) {
    if (!user) return false;

    if (!m_cmdChannel) {
        m_cmdChannel = m_sdk->getCmdChannel();
    }

    if (!m_cmdChannel) {
        return false;
    }

    ZoomVideoSDKErrors err = m_cmdChannel->sendCommand(user, command.c_str());
    if (err == ZoomVideoSDKErrors_Success) {
        printf("[CMD] Sent to %s: %s\n", user->getUserName(), command.c_str());
        return true;
    }

    printf("[CMD] Send failed: %d\n", err);
    return false;
}

void CommandHandler::SendToAllFromBackground(const std::string& command) {
    // Thread-safe: g_idle_add queues work onto the GLib main loop
    auto* ctx = new SendCmdContext{m_sdk, command};
    g_idle_add(sendCommandOnMainThread, ctx);
}

void CommandHandler::OnCommandReceived(IZoomVideoSDKUser* sender, const char* command) {
    if (!sender || !command) return;

    std::string cmdStr(command);
    printf("[CMD] From %s: %s\n", sender->getUserName(), cmdStr.c_str());

    if (m_callback) {
        m_callback(sender, cmdStr);
    }
}

void CommandHandler::OnConnectResult(bool success) {
    m_connected = success;
    printf("[CMD] Command channel %s\n", success ? "connected" : "failed");
}
```

### Using in Delegate

```cpp
class BotDelegate : public IZoomVideoSDKDelegate {
private:
    CommandHandler* m_cmdHandler;

public:
    BotDelegate(IZoomVideoSDK* sdk) {
        m_cmdHandler = new CommandHandler(sdk);

        m_cmdHandler->SetMessageHandler([this](IZoomVideoSDKUser* sender,
                                                const std::string& cmd) {
            HandleCommand(sender, cmd);
        });
    }

    void onCommandChannelConnectResult(bool isSuccess) override {
        m_cmdHandler->OnConnectResult(isSuccess);
        if (isSuccess) {
            // Channel ready — safe to send commands now
            m_cmdHandler->SendToAll("{\"type\":\"hello\"}");
        }
    }

    void onCommandReceived(IZoomVideoSDKUser* sender, const zchar_t* strCmd) override {
        m_cmdHandler->OnCommandReceived(sender, strCmd);
    }

    // ... other delegate methods ...

private:
    void HandleCommand(IZoomVideoSDKUser* sender, const std::string& cmd) {
        // Parse JSON commands
        if (cmd.find("\"type\":\"ping\"") != std::string::npos) {
            m_cmdHandler->SendToUser(sender, "{\"type\":\"pong\"}");
        }
    }
};
```

---

## Sending from a Background Thread

If you need to trigger a command from a polling thread, HTTP handler, or any non-main thread, use `SendToAllFromBackground()` which internally uses `g_idle_add()`:

```cpp
// From a background polling thread:
void pollingThread(CommandHandler* cmdHandler) {
    while (running) {
        std::string data = fetchDataFromServer();
        if (!data.empty()) {
            // Thread-safe — schedules on GLib main thread
            cmdHandler->SendToAllFromBackground(data);
        }
        std::this_thread::sleep_for(std::chrono::seconds(3));
    }
}
```

**Do NOT call `sendCommand()` directly from background threads** — it returns error code 2 (`Internal_Error`).

---

## Command Channel Lifecycle

1. Call `joinSession()` — the command channel connects automatically
2. `onCommandChannelConnectResult(true)` fires when ready
3. Send commands with `sendCommand(nullptr, msg)` (broadcast) or `sendCommand(user, msg)` (targeted)
4. Receive commands via `onCommandReceived(sender, command)` callback
5. Channel disconnects when you leave the session

**Session-scoped**: The command channel only works between participants in the same session. It does NOT span across different sessions.

---

## Common Issues

### Commands Not Received

**Cause**: Channel not connected yet

**Fix**: Wait for `onCommandChannelConnectResult(true)` before sending:
```cpp
void onCommandChannelConnectResult(bool isSuccess) override {
    if (isSuccess) {
        // NOW safe to send commands
    }
}
```

### Error 2 (Internal_Error) on sendCommand

**Cause**: Calling SDK from a background thread

**Fix**: Use `g_idle_add()` to schedule on the GLib main thread (see SendToAllFromBackground above).

### Targeted Send Fails

**Cause**: User pointer may be stale if user disconnected

**Fix**: Use broadcast (`sendCommand(nullptr, msg)`) which is more reliable:
```cpp
// More reliable — broadcast to all
cmdChannel->sendCommand(nullptr, msg.c_str());

// Risky — user pointer may be stale
cmdChannel->sendCommand(userPtr, msg.c_str());
```

---

## Related Documentation

- [Session Join Pattern](session-join-pattern.md) - Session setup with GLib main loop
- [Common Issues](../troubleshooting/common-issues.md) - Threading and GLib requirements
- [Windows Command Channel](../../windows/examples/command-channel.md) - Windows equivalent (uses wchar_t)
- [Web Command Channel](../../web/examples/command-channel.md) - Web SDK equivalent
- [Authorization](../../references/authorization.md) - JWT roleType for host/co-host
````

</details>
