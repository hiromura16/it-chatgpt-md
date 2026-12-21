# バーチャルメソッド実装ガイド

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/references/interface-methods.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/references/interface-methods.md`

# バーチャルメソッド実装ガイド

## 概要

Zoom SDK は、プラットフォーム固有のものであっても、インターフェイスクラスからすべての純粋な仮想メソッドを実装する必要があります。コンパイル時に抽象的なクラスのエラーで 1 つの方法でも結果が 1 つだけに欠けています。

必要な方法を見つけて正しく実装する方法を説明します。

---

## 重要なルール

1. **純粋な仮想メソッドをすべて実装** - 例外なし
2. **WIN32条件付きメソッドを含める** - 彼らは `#if defined(WIN32)` ブロックにいるにもかかわらず、彼らは必要です
3. **SDKバージョンの重要事項** - 異なるバージョンには異なる方法が必要
4. **正確な署名を使用する** - パラメータ名は異なるが、タイプと注文は正確に一致しなければなりません

---

## 必要な方法を見つける方法

### 方法1:SDKヘッダーをグリースを弾く

``````text
# 純粋な仮想メソッドをすべて見つけます(= 0で終わる)
grep "= 0" SDK/x64/h/*.h

# 特定のインターフェイスでメソッドを見つける
grep "= 0" SDK/x64/h/auth_service_interface.h
grep "= 0" SDK/x64/h/meeting_service_interface.h
``````

### 方法2: Compiler Errorsの読み込み

メソッドを実装することを忘れた場合、コンパイラは次のように伝えます。

``````text
error C2259: 'AuthServiceEventListener': 抽象クラスをインスタンス化できません。
Note: 'AuthServiceEventListener' の宣言を参照してください。
注意: 以下のメンバーによる
「IAuthServiceEvent::onNotificationServiceStatus(SDKNotificationServiceStatus、SDKNotificationServiceError) を無効に」: 
  で抽象的です。 auth_service_interface.h (256)
``````

以下はあなたに伝えます。
- **方法名**: `onNotificationServiceStatus`
- **パラメーター**: `SDKNotificationServiceStatus status, SDKNotificationServiceError error`
- **所在地:東京都** : ライン256 in `auth_service_interface.h`

### 方法3:ヘッダファイルを手動で読みます

インターフェイスヘッダーを開き、 `= 0` でマークされたメソッドを探します。

``````text
class IAuthServiceEvent {
public:
    virtual ~IAuthServiceEvent() {}
    virtual void onAuthenticationReturn(AuthResult ret) = 0;  // <-- 必須 (= 0)
    virtual void onLogout() = 0;  // <-- 必須 (= 0)
};
``````

---

## 完全な方法リスト

### IAuthServiceEvent(6メソッド)

**ファイル** : `SDK/x64/h/auth_service_interface.h` (行 217-258)

``````text
class AuthServiceEventListener : public IAuthServiceEvent {
public:
    // 方法1:認証結果(JWTトークン検証)
    void onAuthenticationReturn(AuthResult ret) override;
    
    // 方法2:失敗の理由でログイン結果(JWTではなく、ユーザログインのために)
    void onLoginReturnWithReason(LOGINSTATUS ret, IAccountInfo* pAccountInfo, LoginFailReason reason) override;
    
    // 方法3:ログアウト通知
    void onLogout() override;
    
    // 方法4:Zoomアイデンティティが期限切れ(トークンを再生するために必要)
    void onZoomIdentityExpired() override;
    
    // 方法5:Zoomアウスアイデンティティがすぐにexpiring(10分警告)
    void onZoomAuthIdentityExpired() override;
    
    // 方法6:WIN32のみ - 通知サービスステータス
#if defined(WIN32)
    void onNotificationServiceStatus(SDKNotificationServiceStatus status, SDKNotificationServiceError error) override;
#endif
};
``````

**重要なメモ**:
- 方法1-5は交差プラットホームです
- 方法6はWindows専用ですが、**MUST**はWindows上で実装されています
- JWT auth の場合、 `onAuthenticationReturn` だけ火を発火します。ユーザログインの対象となります。

---

### IMeetingServiceEvent(9メソッドが必要)

**ファイル** : `SDK/x64/h/meeting_service_interface.h` (行 830-897)

``````text
class MeetingServiceEventListener : public IMeetingServiceEvent {
public:
    // 方法1:会議状況が変更(ジョイント、終了、失敗など)
    void onMeetingStatusChanged(MeetingStatus status, int iResult) override;
    
    // 方法2:統計警告(ネットワークの問題など)を会議
    void onMeetingStatisticsWarningNotification(StatisticsWarningType type) override;
    
    // 方法3:会議の開始直前の会議パラメータ(直立)
    void onMeetingParameterNotification(const MeetingParameter* meeting_param) override;
    
    // 方法4:参加者の活動が中断された
    void onSuspendParticipantsActivities() override;
    
    // 方法5:AIのコンパニオン状態が変更される
    void onAICompanionActiveChangeNotice(bool bActive) override;
    
    // 方法6:会議トピックが変更された
    void onMeetingTopicChanged(const zchar_t* sTopic) override;
    
    // 方法7:容量の会合は、ライブストリームURLを提供します
    void onMeetingFullToWatchLiveStream(const zchar_t* sLiveStreamUrl) override;
    
    // 方法8:ユーザネットワークの品質が変更される
    void onUserNetworkStatusChanged(MeetingComponentType type, ConnectionQuality level, unsigned int userId, bool uplink) override;
    
    // 方法9:WIN32だけ-App信号のパネルは更新しました
#if defined(WIN32)
    void onAppSignalPanelUpdated(IMeetingAppSignalHandler* pHandler) override;
#endif
};
``````

**重要なメモ**:
- 方法1-8は交差プラットホームです
- 方法9はWindows専用ですが、**MUST**はWindows上で実装されています
- ほとんどのアプリはメソッド1のみを扱います( `onMeetingStatusChanged` )

---

## 実装パターン

### 最小限の実装(空のスタブ)

メソッドの機能性を必要としないなら、空のスタブとして実装してください。

``````text
void AuthServiceEventListener::onLogout() {
    // ユーザログインは使用していませんので、このことは決して火をつけません。
    // 空の実装がうまくいく
}

void MeetingServiceEventListener::onAICompanionActiveChangeNotice(bool bActive) {
    // AI Companion のステータスを気にせず
    // 空の実装がうまくいく
}
``````

### ログ作成の実装(デバッグにおすすめ)

コールバックが火を浴びるときに参照するために基本的なロギングを追加します。

``````text
void AuthServiceEventListener::onZoomIdentityExpired() {
    std::cout << "[AUTH] Zoom identity expired! Need to regenerate JWT token." << std::endl;
}

void MeetingServiceEventListener::onMeetingStatisticsWarningNotification(StatisticsWarningType type) {
    std::cout << "[MEETING] Statistics warning: " << static_cast<int>(type) << std::endl;
}
``````

### 完全な実装(重要なコールバックの場合)

``````text
void MeetingServiceEventListener::onMeetingStatusChanged(MeetingStatus status, int iResult) {
    switch (status) {
        case MEETING_STATUS_IDLE:
            std::cout << "[MEETING] Status: IDLE" << std::endl;
            break;
        case MEETING_STATUS_CONNECTING:
            std::cout << "[MEETING] Status: CONNECTING" << std::endl;
            break;
        case MEETING_STATUS_INMEETING:
            std::cout << "[MEETING] Status: IN MEETING" << std::endl;
            if (onInMeetingCallback) {
                onInMeetingCallback();  // トリガーカスタムロジック
            }
            break;
        case MEETING_STATUS_ENDED:
            std::cout << "[MEETING] Status: ENDED (Reason: " << iResult << ")" << std::endl;
            if (onMeetingEnded) {
                onMeetingEnded();  // トリガーカスタムロジック
            }
            break;
        case MEETING_STATUS_FAILED:
            std::cout << "[MEETING] Status: FAILED (Error: " << iResult << ")" << std::endl;
            break;
        default:
            std::cout << "[MEETING] Status: UNKNOWN (" << status << ")" << std::endl;
            break;
    }
}
``````

---

## 完全なヘッダー/ソース ファイルテンプレート

### Header File (AuthServiceEventListener.h) のファイル

``````text
#pragma once
#include <windows.h>
#include <cstdint>
#include <auth_service_interface.h>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

class AuthServiceEventListener : public IAuthServiceEvent {
public:
    // コールバックでコンストラクタ
    AuthServiceEventListener(void (*onComplete)());
    
    // 6つの必須メソッド
    void onAuthenticationReturn(AuthResult ret) override;
    void onLoginReturnWithReason(LOGINSTATUS ret, IAccountInfo* info, LoginFailReason reason) override;
    void onLogout() override;
    void onZoomIdentityExpired() override;
    void onZoomAuthIdentityExpired() override;
#if defined(WIN32)
    void onNotificationServiceStatus(SDKNotificationServiceStatus status, SDKNotificationServiceError error) override;
#endif

private:
    void (*onAuthComplete)();
};
``````

### ソースファイル (AuthServiceEventListener.cpp)

``````text
#include "AuthServiceEventListener.h"

AuthServiceEventListener::AuthServiceEventListener(void (*onComplete)())
    : onAuthComplete(onComplete) {}

void AuthServiceEventListener::onAuthenticationReturn(AuthResult ret) {
    if (ret == AUTHRET_SUCCESS) {
        std::cout << "[AUTH] Authentication successful!" << std::endl;
        if (onAuthComplete) {
            onAuthComplete();
        }
    } else {
        std::cout << "[AUTH] Authentication failed: " << ret << std::endl;
    }
}

void AuthServiceEventListener::onLoginReturnWithReason(LOGINSTATUS ret, IAccountInfo* info, LoginFailReason reason) {
    std::cout << "[AUTH] Login return (not used for JWT): " << ret << std::endl;
}

void AuthServiceEventListener::onLogout() {
    std::cout << "[AUTH] Logout" << std::endl;
}

void AuthServiceEventListener::onZoomIdentityExpired() {
    std::cout << "[AUTH] Zoom identity expired!" << std::endl;
}

void AuthServiceEventListener::onZoomAuthIdentityExpired() {
    std::cout << "[AUTH] Zoom auth identity expiring soon!" << std::endl;
}

#if defined(WIN32)
void AuthServiceEventListener::onNotificationServiceStatus(SDKNotificationServiceStatus status, SDKNotificationServiceError error) {
    std::cout << "[AUTH] Notification service status: " << status << ", error: " << error << std::endl;
}
#endif
``````

---

## 問題への対処

### エラー: 「抽象クラスをインスタンス化できません」

**原因** : 複数の純粋な仮想メソッドの実装が欠落しています。

**解決方法**:
1. コンパイラのエラーを慎重に読みます - それは欠落したメソッドをリストします
2. SDK ヘッダーファイルでメソッドのシグネチャを調べる
3. .h と .cpp ファイルの両方にメソッドを追加する
4. 署名の不一致をキャッチするために `override`キーワードを使用して下さい

**エラー例**:
``````text
error C2259: 'AuthServiceEventListener': 抽象クラスをインスタンス化できません。
注意: 以下のメンバーによる
'void IAuthServiceEvent::onNotificationServiceStatus(...)': 抽象的
``````

**修正方法** : 行方不明メソッドを追加します。
``````text
// .h ファイル
#if defined(WIN32)
void onNotificationServiceStatus(SDKNotificationServiceStatus status, SDKNotificationServiceError error) override;
#endif

// .cpp ファイル
#if defined(WIN32)
void AuthServiceEventListener::onNotificationServiceStatus(SDKNotificationServiceStatus status, SDKNotificationServiceError error) {
    // 必要ない場合は、空の実装が問題ありません
}
#endif
``````

### エラー: "適切なユーザー定義変換なし"

**原因** : メソッドのシグネチャは正確に一致しません(間違ったパラメータタイプ、欠落したコンジットなど)。

**解決方法** : 署名EXACTLYをSDKヘッダーファイルからコピーします。
- `const` 修飾子
- ポインター対参照( `*` vs `&`)
- 変数順序
- リターンタイプ

### WIN32 メソッドはコンパイルしない

**原因** : 忘れて `#if defined(WIN32)` ラッパー.

**解決方法** : WIN32 のみのメソッドを .h と .cpp ファイルの両方でラップします。
``````text
#if defined(WIN32)
void onNotificationServiceStatus(...) override;
#endif
``````

---

---

## カスタムUIインターフェイス

カスタムUIモード( `ENABLE_CUSTOMIZED_UI_FLAG` )を使用する場合は、これらのインターフェイスが必要です。

### ICustomizedUIMgrEvent (3 メソッドが必要)

**ファイル**: `SDK/x64/h/customized_ui/customized_ui_mgr.h`

``````text
class CustomUIMgrEventListener : public ICustomizedUIMgrEvent {
public:
    // 方法1:SDKで破壊されたビデオコンテナ(例、会議終了)
    void onVideoContainerDestroyed(ICustomizedVideoContainer* pContainer) override;
    
    // 方法2:SDKで破壊されたレコードを共有する
    void onShareRenderDestroyed(ICustomizedShareRender* pRender) override;
    
    // 方法3:SDKによって破壊される液浸容器
    void onImmersiveContainerDestroyed() override;
};
``````

**重要なメモ**:
- SDKがコンテナを自分で破壊する際のこれらの火災(例、会議終了)
- これらのコールバックで、ピントのポインタを無効化して、参照をダンシングしないようにする必要があります。
- 3つが常に必要です

---

### ICustomizedVideoContainerEvent(6メソッドが必要)

**ファイル**: `SDK/x64/h/customized_ui/customized_video_container.h`

``````text
class VideoContainerEventListener : public ICustomizedVideoContainerEvent {
public:
    // 方法1:ユーザーがビデオレンダー要素のために変更しました
    void onRenderUserChanged(IVideoRenderElement* pElement, unsigned int userid) override;
    
    // 方法2:データ型変更(ビデオ、アバター、画面名)
    void onRenderDataTypeChanged(IVideoRenderElement* pElement, VideoRenderDataType dataType) override;
    
    // 方法3:レイアウト通知 —コンテナのサイズ変更、要素位置の返送
    void onLayoutNotification(RECT wnd_client_rect) override;
    
    // 方法4:ビデオレンダー要素が破壊された
    void onVideoRenderElementDestroyed(IVideoRenderElement* pElement) override;
    
    // 方法5:SDKの子供のHWNDからの窓メッセージ(マウス、キーボード)
    void onWindowMsgNotification(UINT uMsg, WPARAM wParam, LPARAM lParam) override;
    
    // 方法6:要素のためにビデオサブスクリプションが失敗しました
    void onSubscribeUserFail(ZoomSDKVideoSubscribeFailReason fail_reason, IVideoRenderElement* pElement) override;
};
``````

**重要なメモ**:
- `onLayoutNotification` コンテナのサイズ変更後、ビデオ要素を再レイアウトする場所
- `onWindowMsgNotification` SDKの子HWNDから入力を転送する([カスタムUIアーキテクチャ](../concepts/custom-ui-architecture.md)参照)
- `VideoRenderDataType` 値: `VideoRenderData_Video` , `VideoRenderData_Avatar` , `VideoRenderData_ScreenName`
- `ZoomSDKVideoSubscribeFailReason` 値: `ViewOnly` , `NotInMeeting` , `HasSubscribe1080POr720` , `HasSubscribeTwo720P` , `HasSubscribeExceededLimit` , `TooFrequentCall`

---

### ICustomizedShareRenderEvent(必要な3メソッド)

**ファイル**: `SDK/x64/h/customized_ui/customized_share_render.h`

``````text
class ShareRenderEventListener : public ICustomizedShareRenderEvent {
public:
    // 方法1:共有コンテンツの受信を開始
    void onSharingContentStartReceiving() override;
    
    // 方法2:ソースの共有変更や共有のクローズ
    void onSharingSourceNotification(unsigned int nShareSourceID) override;
    
    // 方法3:共有レンダーの子供からのウィンドウメッセージ HWND
    void onWindowMsgNotification(UINT uMsg, WPARAM wParam, LPARAM lParam) override;
};
``````

**重要なメモ**:
- `onSharingSourceNotification` 新規 ID で火を発火させる場合は、`SetShareSourceID(nShareSourceID)` と `Show()` を呼び出します。
- 共有停止時、 `nShareSourceID` は 0 になります。 `Hide()` は呼び出します。

---

### クイックリファレンス: カスタムUIメソッドカウント

| インターフェース | メソッド | ファイル |
|-----------|---------|------|
| `ICustomizedUIMgrEvent` | 3 | `customized_ui/customized_ui_mgr.h` |
| `ICustomizedVideoContainerEvent` | 6 | `customized_ui/customized_video_container.h` |
| `ICustomizedShareRenderEvent` | 3 | `customized_ui/customized_share_render.h` |
| `ICustomizedImmersiveContainerEvent` | 1 | `customized_ui/customized_immersive_container.h` |
| **トータルカスタムUIメソッド** | **13** | |

---

## SDKバージョンの違い

SDKのバージョンが異なる場合、このガイドは**対応機種:SDK V6.7.2.26830**です。

異なるバージョンを使用している場合:
1. Run `grep "= 0" SDK/x64/h/auth_service_interface.h` でバージョンのメソッドが表示される
2. 実行する `grep "= 0" SDK/x64/h/meeting_service_interface.h` 
3. 新規または削除された方法を特定するためにこのガイドと比較します

---

## クイックリファレンスコマンド

``````text
# SDK のすべての純粋な仮想メソッドをリストする
grep "= 0" SDK/x64/h/*.h

# インターフェイスごとの方法のカウント
grep -c "= 0" SDK/x64/h/auth_service_interface.h      # すべき 6
grep -c "= 0" SDK/x64/h/meeting_service_interface.h   # すべきは9

# メソッドのシグネチャを見つける
grep -A 5 "onAuthenticationReturn" SDK/x64/h/auth_service_interface.h

# 実装にすべてのメソッドが含まれていることを確認してください
grep "override" src/AuthServiceEventListener.h        # SDK カウントにマッチするべき
``````

---

## 関連文書

- [エラーガイドを作成する](../troubleshooting/build-errors.md) - ヘッダー依存問題
- [認証パターン](../examples/authentication-pattern.md) - IAuthServiceEvent の使用
- [Windows の参照](windows-reference.md) - 一般的なSDK設定

---

**更新履歴** : Zoomウィンドウ会議SDK v6.7.2.26830に基づく

---

<details>
<summary>原文を開く</summary>

````text
# Virtual Method Implementation Guide

## Overview

The Zoom SDK requires implementing ALL pure virtual methods from interface classes, even platform-specific ones. Missing even a single method results in abstract class errors at compile time.

This guide shows how to find required methods and implement them correctly.

---

## Critical Rules

1. **Implement ALL pure virtual methods** - No exceptions
2. **Include WIN32-conditional methods** - They're required even though they're in `#if defined(WIN32)` blocks
3. **SDK version matters** - Different versions have different required methods
4. **Use exact signatures** - Parameter names can differ, but types and order must match exactly

---

## How to Find Required Methods

### Method 1: Grep the SDK Headers

```bash
# Find all pure virtual methods (ending with = 0)
grep "= 0" SDK/x64/h/*.h

# Find methods in specific interface
grep "= 0" SDK/x64/h/auth_service_interface.h
grep "= 0" SDK/x64/h/meeting_service_interface.h
```

### Method 2: Read Compiler Errors

When you forget to implement a method, the compiler tells you:

```
error C2259: 'AuthServiceEventListener': cannot instantiate abstract class
note: see declaration of 'AuthServiceEventListener'
note: due to following members:
'void IAuthServiceEvent::onNotificationServiceStatus(SDKNotificationServiceStatus,SDKNotificationServiceError)': 
  is abstract at auth_service_interface.h(256)
```

This tells you:
- **Method name**: `onNotificationServiceStatus`
- **Parameters**: `SDKNotificationServiceStatus status, SDKNotificationServiceError error`
- **Location**: Line 256 in `auth_service_interface.h`

### Method 3: Read the Header Files Manually

Open the interface header and look for methods marked with `= 0`:

```cpp
class IAuthServiceEvent {
public:
    virtual ~IAuthServiceEvent() {}
    virtual void onAuthenticationReturn(AuthResult ret) = 0;  // <-- REQUIRED (= 0)
    virtual void onLogout() = 0;  // <-- REQUIRED (= 0)
};
```

---

## Complete Method Lists

### IAuthServiceEvent (6 methods required)

**File**: `SDK/x64/h/auth_service_interface.h` (lines 217-258)

```cpp
class AuthServiceEventListener : public IAuthServiceEvent {
public:
    // Method 1: Authentication result (JWT token validation)
    void onAuthenticationReturn(AuthResult ret) override;
    
    // Method 2: Login result with fail reason (for user login, not JWT)
    void onLoginReturnWithReason(LOGINSTATUS ret, IAccountInfo* pAccountInfo, LoginFailReason reason) override;
    
    // Method 3: Logout notification
    void onLogout() override;
    
    // Method 4: Zoom identity expired (need to regenerate token)
    void onZoomIdentityExpired() override;
    
    // Method 5: Zoom auth identity expiring soon (10 minutes warning)
    void onZoomAuthIdentityExpired() override;
    
    // Method 6: WIN32 ONLY - Notification service status
#if defined(WIN32)
    void onNotificationServiceStatus(SDKNotificationServiceStatus status, SDKNotificationServiceError error) override;
#endif
};
```

**Important notes**:
- Methods 1-5 are cross-platform
- Method 6 is Windows-only but **MUST** be implemented on Windows
- For JWT auth, only `onAuthenticationReturn` fires; others are for user login

---

### IMeetingServiceEvent (9 methods required)

**File**: `SDK/x64/h/meeting_service_interface.h` (lines 830-897)

```cpp
class MeetingServiceEventListener : public IMeetingServiceEvent {
public:
    // Method 1: Meeting status changed (joined, ended, failed, etc.)
    void onMeetingStatusChanged(MeetingStatus status, int iResult) override;
    
    // Method 2: Meeting statistics warning (network issues, etc.)
    void onMeetingStatisticsWarningNotification(StatisticsWarningType type) override;
    
    // Method 3: Meeting parameters (right before meeting starts)
    void onMeetingParameterNotification(const MeetingParameter* meeting_param) override;
    
    // Method 4: Participants activities suspended
    void onSuspendParticipantsActivities() override;
    
    // Method 5: AI Companion status changed
    void onAICompanionActiveChangeNotice(bool bActive) override;
    
    // Method 6: Meeting topic changed
    void onMeetingTopicChanged(const zchar_t* sTopic) override;
    
    // Method 7: Meeting at capacity, provides livestream URL
    void onMeetingFullToWatchLiveStream(const zchar_t* sLiveStreamUrl) override;
    
    // Method 8: User network quality changed
    void onUserNetworkStatusChanged(MeetingComponentType type, ConnectionQuality level, unsigned int userId, bool uplink) override;
    
    // Method 9: WIN32 ONLY - App signal panel updated
#if defined(WIN32)
    void onAppSignalPanelUpdated(IMeetingAppSignalHandler* pHandler) override;
#endif
};
```

**Important notes**:
- Methods 1-8 are cross-platform
- Method 9 is Windows-only but **MUST** be implemented on Windows
- Most apps only care about method 1 (`onMeetingStatusChanged`)

---

## Implementation Patterns

### Minimal Implementation (Empty Stubs)

If you don't need a method's functionality, implement it as an empty stub:

```cpp
void AuthServiceEventListener::onLogout() {
    // We're not using user login, so this never fires
    // Empty implementation is fine
}

void MeetingServiceEventListener::onAICompanionActiveChangeNotice(bool bActive) {
    // We don't care about AI Companion status
    // Empty implementation is fine
}
```

### Logging Implementation (Recommended for Debugging)

Add basic logging to see when callbacks fire:

```cpp
void AuthServiceEventListener::onZoomIdentityExpired() {
    std::cout << "[AUTH] Zoom identity expired! Need to regenerate JWT token." << std::endl;
}

void MeetingServiceEventListener::onMeetingStatisticsWarningNotification(StatisticsWarningType type) {
    std::cout << "[MEETING] Statistics warning: " << static_cast<int>(type) << std::endl;
}
```

### Full Implementation (For Important Callbacks)

```cpp
void MeetingServiceEventListener::onMeetingStatusChanged(MeetingStatus status, int iResult) {
    switch (status) {
        case MEETING_STATUS_IDLE:
            std::cout << "[MEETING] Status: IDLE" << std::endl;
            break;
        case MEETING_STATUS_CONNECTING:
            std::cout << "[MEETING] Status: CONNECTING" << std::endl;
            break;
        case MEETING_STATUS_INMEETING:
            std::cout << "[MEETING] Status: IN MEETING" << std::endl;
            if (onInMeetingCallback) {
                onInMeetingCallback();  // Trigger custom logic
            }
            break;
        case MEETING_STATUS_ENDED:
            std::cout << "[MEETING] Status: ENDED (Reason: " << iResult << ")" << std::endl;
            if (onMeetingEnded) {
                onMeetingEnded();  // Trigger custom logic
            }
            break;
        case MEETING_STATUS_FAILED:
            std::cout << "[MEETING] Status: FAILED (Error: " << iResult << ")" << std::endl;
            break;
        default:
            std::cout << "[MEETING] Status: UNKNOWN (" << status << ")" << std::endl;
            break;
    }
}
```

---

## Complete Header/Source File Template

### Header File (AuthServiceEventListener.h)

```cpp
#pragma once
#include <windows.h>
#include <cstdint>
#include <auth_service_interface.h>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

class AuthServiceEventListener : public IAuthServiceEvent {
public:
    // Constructor with callback
    AuthServiceEventListener(void (*onComplete)());
    
    // All 6 required methods
    void onAuthenticationReturn(AuthResult ret) override;
    void onLoginReturnWithReason(LOGINSTATUS ret, IAccountInfo* info, LoginFailReason reason) override;
    void onLogout() override;
    void onZoomIdentityExpired() override;
    void onZoomAuthIdentityExpired() override;
#if defined(WIN32)
    void onNotificationServiceStatus(SDKNotificationServiceStatus status, SDKNotificationServiceError error) override;
#endif

private:
    void (*onAuthComplete)();
};
```

### Source File (AuthServiceEventListener.cpp)

```cpp
#include "AuthServiceEventListener.h"

AuthServiceEventListener::AuthServiceEventListener(void (*onComplete)())
    : onAuthComplete(onComplete) {}

void AuthServiceEventListener::onAuthenticationReturn(AuthResult ret) {
    if (ret == AUTHRET_SUCCESS) {
        std::cout << "[AUTH] Authentication successful!" << std::endl;
        if (onAuthComplete) {
            onAuthComplete();
        }
    } else {
        std::cout << "[AUTH] Authentication failed: " << ret << std::endl;
    }
}

void AuthServiceEventListener::onLoginReturnWithReason(LOGINSTATUS ret, IAccountInfo* info, LoginFailReason reason) {
    std::cout << "[AUTH] Login return (not used for JWT): " << ret << std::endl;
}

void AuthServiceEventListener::onLogout() {
    std::cout << "[AUTH] Logout" << std::endl;
}

void AuthServiceEventListener::onZoomIdentityExpired() {
    std::cout << "[AUTH] Zoom identity expired!" << std::endl;
}

void AuthServiceEventListener::onZoomAuthIdentityExpired() {
    std::cout << "[AUTH] Zoom auth identity expiring soon!" << std::endl;
}

#if defined(WIN32)
void AuthServiceEventListener::onNotificationServiceStatus(SDKNotificationServiceStatus status, SDKNotificationServiceError error) {
    std::cout << "[AUTH] Notification service status: " << status << ", error: " << error << std::endl;
}
#endif
```

---

## Troubleshooting

### Error: "Cannot instantiate abstract class"

**Cause**: You're missing one or more pure virtual method implementations.

**Solution**:
1. Read the compiler error carefully - it lists the missing methods
2. Look up the method signature in the SDK header file
3. Add the method to both your .h and .cpp files
4. Use `override` keyword to catch signature mismatches

**Example error**:
```
error C2259: 'AuthServiceEventListener': cannot instantiate abstract class
note: due to following members:
'void IAuthServiceEvent::onNotificationServiceStatus(...)': is abstract
```

**Fix**: Add the missing method:
```cpp
// In .h file
#if defined(WIN32)
void onNotificationServiceStatus(SDKNotificationServiceStatus status, SDKNotificationServiceError error) override;
#endif

// In .cpp file
#if defined(WIN32)
void AuthServiceEventListener::onNotificationServiceStatus(SDKNotificationServiceStatus status, SDKNotificationServiceError error) {
    // Empty implementation is fine if you don't need this
}
#endif
```

### Error: "No suitable user-defined conversion"

**Cause**: Method signature doesn't match exactly (wrong parameter types, missing const, etc.).

**Solution**: Copy the signature EXACTLY from the SDK header file, including:
- `const` qualifiers
- Pointer vs reference (`*` vs `&`)
- Parameter order
- Return type

### WIN32 Methods Not Compiling

**Cause**: Forgot `#if defined(WIN32)` wrapper.

**Solution**: Wrap WIN32-only methods in both .h and .cpp files:
```cpp
#if defined(WIN32)
void onNotificationServiceStatus(...) override;
#endif
```

---

---

## Custom UI Interfaces

These interfaces are required when using Custom UI mode (`ENABLE_CUSTOMIZED_UI_FLAG`).

### ICustomizedUIMgrEvent (3 methods required)

**File**: `SDK/x64/h/customized_ui/customized_ui_mgr.h`

```cpp
class CustomUIMgrEventListener : public ICustomizedUIMgrEvent {
public:
    // Method 1: Video container destroyed by SDK (e.g., meeting ended)
    void onVideoContainerDestroyed(ICustomizedVideoContainer* pContainer) override;
    
    // Method 2: Share render destroyed by SDK
    void onShareRenderDestroyed(ICustomizedShareRender* pRender) override;
    
    // Method 3: Immersive container destroyed by SDK
    void onImmersiveContainerDestroyed() override;
};
```

**Important notes**:
- These fire when the SDK destroys containers on its own (e.g., meeting ends)
- You MUST null out your pointers in these callbacks to avoid dangling references
- All 3 are always required

---

### ICustomizedVideoContainerEvent (6 methods required)

**File**: `SDK/x64/h/customized_ui/customized_video_container.h`

```cpp
class VideoContainerEventListener : public ICustomizedVideoContainerEvent {
public:
    // Method 1: User changed for a video render element
    void onRenderUserChanged(IVideoRenderElement* pElement, unsigned int userid) override;
    
    // Method 2: Data type changed (video, avatar, screen name)
    void onRenderDataTypeChanged(IVideoRenderElement* pElement, VideoRenderDataType dataType) override;
    
    // Method 3: Layout notification — container resized, recompute element positions
    void onLayoutNotification(RECT wnd_client_rect) override;
    
    // Method 4: A video render element was destroyed
    void onVideoRenderElementDestroyed(IVideoRenderElement* pElement) override;
    
    // Method 5: Window messages from SDK child HWND (mouse, keyboard)
    void onWindowMsgNotification(UINT uMsg, WPARAM wParam, LPARAM lParam) override;
    
    // Method 6: Video subscription failed for an element
    void onSubscribeUserFail(ZoomSDKVideoSubscribeFailReason fail_reason, IVideoRenderElement* pElement) override;
};
```

**Important notes**:
- `onLayoutNotification` is where you re-layout video elements after container resize
- `onWindowMsgNotification` forwards input from SDK's child HWND (see [Custom UI Architecture](../concepts/custom-ui-architecture.md))
- `VideoRenderDataType` values: `VideoRenderData_Video`, `VideoRenderData_Avatar`, `VideoRenderData_ScreenName`
- `ZoomSDKVideoSubscribeFailReason` values: `ViewOnly`, `NotInMeeting`, `HasSubscribe1080POr720`, `HasSubscribeTwo720P`, `HasSubscribeExceededLimit`, `TooFrequentCall`

---

### ICustomizedShareRenderEvent (3 methods required)

**File**: `SDK/x64/h/customized_ui/customized_share_render.h`

```cpp
class ShareRenderEventListener : public ICustomizedShareRenderEvent {
public:
    // Method 1: Started receiving shared content
    void onSharingContentStartReceiving() override;
    
    // Method 2: Share source changed or sharing closed
    void onSharingSourceNotification(unsigned int nShareSourceID) override;
    
    // Method 3: Window messages from share render's child HWND
    void onWindowMsgNotification(UINT uMsg, WPARAM wParam, LPARAM lParam) override;
};
```

**Important notes**:
- When `onSharingSourceNotification` fires with a new ID, call `SetShareSourceID(nShareSourceID)` and `Show()`
- When sharing stops, `nShareSourceID` will be 0 — call `Hide()`

---

### Quick Reference: Custom UI Method Counts

| Interface | Methods | File |
|-----------|---------|------|
| `ICustomizedUIMgrEvent` | 3 | `customized_ui/customized_ui_mgr.h` |
| `ICustomizedVideoContainerEvent` | 6 | `customized_ui/customized_video_container.h` |
| `ICustomizedShareRenderEvent` | 3 | `customized_ui/customized_share_render.h` |
| `ICustomizedImmersiveContainerEvent` | 1 | `customized_ui/customized_immersive_container.h` |
| **Total Custom UI methods** | **13** | |

---

## SDK Version Differences

Different SDK versions may have different required methods. This guide is for **SDK v6.7.2.26830**.

If you're using a different version:
1. Run `grep "= 0" SDK/x64/h/auth_service_interface.h` to see your version's methods
2. Run `grep "= 0" SDK/x64/h/meeting_service_interface.h` 
3. Compare against this guide to identify new or removed methods

---

## Quick Reference Commands

```bash
# List all pure virtual methods in SDK
grep "= 0" SDK/x64/h/*.h

# Count methods per interface
grep -c "= 0" SDK/x64/h/auth_service_interface.h      # Should be 6
grep -c "= 0" SDK/x64/h/meeting_service_interface.h   # Should be 9

# Find method signature
grep -A 5 "onAuthenticationReturn" SDK/x64/h/auth_service_interface.h

# Verify your implementation has all methods
grep "override" src/AuthServiceEventListener.h        # Should match SDK count
```

---

## Related Documentation

- [Build Errors Guide](../troubleshooting/build-errors.md) - Header dependency issues
- [Authentication Pattern](../examples/authentication-pattern.md) - Using IAuthServiceEvent
- [Windows Reference](windows-reference.md) - General SDK setup

---

**Last Updated**: Based on Zoom Windows Meeting SDK v6.7.2.26830
````

</details>
