# クラウド録画

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/windows/examples/cloud-recording.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/windows/examples/cloud-recording.md`

# クラウド録画

セッションでクラウド録画を制御するための完全な作業コード。

**公式サンプル** : `VSDK_CloudRecording` で [videosdk-windows-rawdata-sample](https://github.com/zoom/videosdk-windows-rawdata-sample)

---

## 概要

クラウド録画はセッション録画をZoomのクラウドストレージに保存します。特徴:
- プログラマティックに録音の開始/停止
- 記録的な同意処理
- ステータス通知の記録

``````text
┌─────────────────────────────────────────────────────────────────┐
│ クラウド・レコーディング・フロー │
├─────────────────────────────────────────────────────────────────┤
│ 1. チェック缶スタート録画() │
│ 2. 録画開始 → startCloudRecording() │
│ 3. ハンドル同意 → onCloudRecordingStatus()コールバック │
│ 4. 録画を停止 → 停止クラウド録画() │
└─────────────────────────────────────────────────────────────────┘
``````

---

## 前提条件

- セッションはクラウド録画を有効にする必要があります
- ユーザーは、録画権限(ホストまたは許可)を持っている必要があります。
- クラウド録画クォータによる有効なZoomアカウント

---

## 完全な働くコード

### RecordingManager.h

``````text
#pragma once
#include <windows.h>
#include "zoom_video_sdk_interface.h"

USING_ZOOM_VIDEO_SDK_NAMESPACE

class RecordingManager {
public:
    RecordingManager(IZoomVideoSDK* sdk);
    
    // 記録制御
    bool StartRecording();
    bool StopRecording();
    bool PauseRecording();
    bool ResumeRecording();
    
    // 状態
    bool CanStartRecording();
    bool IsRecording() const { return m_isRecording; }
    
    // 委任状から呼び出される
    void OnRecordingStatus(RecordingStatus status,
                           IZoomVideoSDKRecordingConsentHandler* handler);
    
private:
    IZoomVideoSDK* m_sdk;
    IZoomVideoSDKRecordingHelper* m_recordingHelper;
    bool m_isRecording;
};
``````

### RecordingManager.cpp

``````text
#include "RecordingManager.h"
#include <iostream>

RecordingManager::RecordingManager(IZoomVideoSDK* sdk)
    : m_sdk(sdk)
    , m_recordingHelper(nullptr)
    , m_isRecording(false) {
}

bool RecordingManager::CanStartRecording() {
    m_recordingHelper = m_sdk->getRecordingHelper();
    if (!m_recordingHelper) {
        std::cout << "Recording helper not available" << std::endl;
        return false;
    }
    
    ZoomVideoSDKErrors err = m_recordingHelper->canStartRecording();
    if (err == ZoomVideoSDKErrors_Success) {
        return true;
    }
    
    std::cout << "Cannot start recording: " << err << std::endl;
    return false;
}

bool RecordingManager::StartRecording() {
    if (!CanStartRecording()) {
        return false;
    }
    
    ZoomVideoSDKErrors err = m_recordingHelper->startCloudRecording();
    if (err == ZoomVideoSDKErrors_Success) {
        std::cout << "Cloud recording started" << std::endl;
        return true;
    }
    
    std::cout << "Start recording failed: " << err << std::endl;
    return false;
}

bool RecordingManager::StopRecording() {
    if (!m_recordingHelper) {
        m_recordingHelper = m_sdk->getRecordingHelper();
    }
    
    if (!m_recordingHelper) {
        return false;
    }
    
    ZoomVideoSDKErrors err = m_recordingHelper->stopCloudRecording();
    if (err == ZoomVideoSDKErrors_Success) {
        std::cout << "Cloud recording stopped" << std::endl;
        m_isRecording = false;
        return true;
    }
    
    std::cout << "Stop recording failed: " << err << std::endl;
    return false;
}

bool RecordingManager::PauseRecording() {
    if (!m_recordingHelper) return false;
    
    ZoomVideoSDKErrors err = m_recordingHelper->pauseCloudRecording();
    if (err == ZoomVideoSDKErrors_Success) {
        std::cout << "Recording paused" << std::endl;
        return true;
    }
    return false;
}

bool RecordingManager::ResumeRecording() {
    if (!m_recordingHelper) return false;
    
    ZoomVideoSDKErrors err = m_recordingHelper->resumeCloudRecording();
    if (err == ZoomVideoSDKErrors_Success) {
        std::cout << "Recording resumed" << std::endl;
        return true;
    }
    return false;
}

void RecordingManager::OnRecordingStatus(RecordingStatus status,
                                          IZoomVideoSDKRecordingConsentHandler* handler) {
    switch (status) {
        case RecordingStatus_Start:
            std::cout << "Recording started" << std::endl;
            m_isRecording = true;
            break;
            
        case RecordingStatus_Stop:
            std::cout << "Recording stopped" << std::endl;
            m_isRecording = false;
            break;
            
        case RecordingStatus_Pause:
            std::cout << "Recording paused" << std::endl;
            break;
            
        case RecordingStatus_Connecting:
            std::cout << "Recording connecting..." << std::endl;
            break;
            
        case RecordingStatus_DiskFull:
            std::cout << "Recording stopped - disk full!" << std::endl;
            m_isRecording = false;
            break;
            
        default:
            std::cout << "Recording status: " << status << std::endl;
    }
    
    // 必要な場合のハンドルの同意
    if (handler) {
        // 記録の同意を自動的に受け入れて下さい
        // 生産では、ユーザーにプロンプトを要求する場合があります
        handler->accept();
        std::cout << "Recording consent accepted" << std::endl;
    }
}
``````

### Delegate での使用

``````text
class MyDelegate : public IZoomVideoSDKDelegate {
private:
    RecordingManager* m_recordingManager;
    
public:
    MyDelegate(IZoomVideoSDK* sdk) {
        m_recordingManager = new RecordingManager(sdk);
    }
    
    void onSessionJoin() override {
        // セッションが始まるときに録画を開始
        if (m_recordingManager->CanStartRecording()) {
            m_recordingManager->StartRecording();
        }
    }
    
    void onSessionLeave() override {
        // 残っている前に録画を停止する
        if (m_recordingManager->IsRecording()) {
            m_recordingManager->StopRecording();
        }
    }
    
    void onCloudRecordingStatus(RecordingStatus status,
                                IZoomVideoSDKRecordingConsentHandler* handler) override {
        m_recordingManager->OnRecordingStatus(status, handler);
    }
    
    void onUserRecordingConsent(IZoomVideoSDKUser* user) override {
        std::wcout << L"User gave recording consent: " 
                   << user->getUserName() << std::endl;
    }
    
    // ... 他のコールバック
};
``````

---

## 記録状態値

| 状態 | 説明 |
|--------|-------------|
| `RecordingStatus_Start` | レコーディング開始 |
| `RecordingStatus_Stop` | 録画を停止しました |
| `RecordingStatus_Pause` | 記録はパユース |
| `RecordingStatus_Connecting` | 録画サービスに接続する |
| `RecordingStatus_DiskFull` | 貯蔵の十分にによる録音停止 |

---

## 記録的な一貫性

録音が始まると、参加者は同意する必要があります。

``````text
void onCloudRecordingStatus(RecordingStatus status,
                            IZoomVideoSDKRecordingConsentHandler* handler) override {
    if (handler) {
        // 選択:
        handler->accept();   // 録音の受け入れ
        handler->decline();  // 締め切り(退会)
    }
}
``````

---

## IZoomVideoSDKRecordingHelperメソッド

| メソッド | 返品について | 説明 |
|--------|---------|-------------|
| `canStartRecording()` | `ZoomVideoSDKErrors` | スタートできるかどうかチェック |
| `startCloudRecording()` | `ZoomVideoSDKErrors` | 録音開始 |
| `stopCloudRecording()` | `ZoomVideoSDKErrors` | 録画を停止する |
| `pauseCloudRecording()` | `ZoomVideoSDKErrors` | ポーズの録音 |
| `resumeCloudRecording()` | `ZoomVideoSDKErrors` | 履歴書の記録 |
| `getCloudRecordingStatus()` | `RecordingStatus` | 現在のステータスを取得する |

---

## よくある問題

### canStartRecording() エラーを返す

**原因**:
- ホスト権限や録音権限がない
- クラウド録画がアカウントに有効化されていない
- すでに録音

**修正方法** : 許可とアカウント設定の確認

### 録音は起動しません

**原因** セッションが完全に参加しない

**修正方法** : 待ち合わせ `onSessionJoin` 開始前に:
``````text
void onSessionJoin() override {
    // 録画を開始するための安全
    recordingManager->StartRecording();
}
``````

### 一貫性のあるハンドラはNULLです

**原因** : セッションのコンテントは不要

**修正方法** : 正式に、全てのセッションが同意を必要としない

---

## 関連文書

- [セッション参加パターン](session-join-pattern.md) - セッションのセットアップ
- [委任方法](../references/delegate-methods.md) - 録音コールバック
- [API リファレンス](../references/windows-reference.md) - メソッドの署名

---

<details>
<summary>原文を開く</summary>

````text
# Cloud Recording

Complete working code for controlling cloud recording in sessions.

**Official Sample**: `VSDK_CloudRecording` in [videosdk-windows-rawdata-sample](https://github.com/zoom/videosdk-windows-rawdata-sample)

---

## Overview

Cloud recording saves session recordings to Zoom's cloud storage. Features:
- Start/stop recording programmatically
- Recording consent handling
- Recording status notifications

```
┌─────────────────────────────────────────────────────────────────┐
│                    CLOUD RECORDING FLOW                         │
├─────────────────────────────────────────────────────────────────┤
│  1. Check canStartRecording()                                   │
│  2. Start recording → startCloudRecording()                     │
│  3. Handle consent → onCloudRecordingStatus() callback          │
│  4. Stop recording → stopCloudRecording()                       │
└─────────────────────────────────────────────────────────────────┘
```

---

## Prerequisites

- Session must have cloud recording enabled
- User must have recording privileges (host or granted permission)
- Valid Zoom account with cloud recording quota

---

## Complete Working Code

### RecordingManager.h

```cpp
#pragma once
#include <windows.h>
#include "zoom_video_sdk_interface.h"

USING_ZOOM_VIDEO_SDK_NAMESPACE

class RecordingManager {
public:
    RecordingManager(IZoomVideoSDK* sdk);
    
    // Recording control
    bool StartRecording();
    bool StopRecording();
    bool PauseRecording();
    bool ResumeRecording();
    
    // Status
    bool CanStartRecording();
    bool IsRecording() const { return m_isRecording; }
    
    // Called from delegate
    void OnRecordingStatus(RecordingStatus status,
                           IZoomVideoSDKRecordingConsentHandler* handler);
    
private:
    IZoomVideoSDK* m_sdk;
    IZoomVideoSDKRecordingHelper* m_recordingHelper;
    bool m_isRecording;
};
```

### RecordingManager.cpp

```cpp
#include "RecordingManager.h"
#include <iostream>

RecordingManager::RecordingManager(IZoomVideoSDK* sdk)
    : m_sdk(sdk)
    , m_recordingHelper(nullptr)
    , m_isRecording(false) {
}

bool RecordingManager::CanStartRecording() {
    m_recordingHelper = m_sdk->getRecordingHelper();
    if (!m_recordingHelper) {
        std::cout << "Recording helper not available" << std::endl;
        return false;
    }
    
    ZoomVideoSDKErrors err = m_recordingHelper->canStartRecording();
    if (err == ZoomVideoSDKErrors_Success) {
        return true;
    }
    
    std::cout << "Cannot start recording: " << err << std::endl;
    return false;
}

bool RecordingManager::StartRecording() {
    if (!CanStartRecording()) {
        return false;
    }
    
    ZoomVideoSDKErrors err = m_recordingHelper->startCloudRecording();
    if (err == ZoomVideoSDKErrors_Success) {
        std::cout << "Cloud recording started" << std::endl;
        return true;
    }
    
    std::cout << "Start recording failed: " << err << std::endl;
    return false;
}

bool RecordingManager::StopRecording() {
    if (!m_recordingHelper) {
        m_recordingHelper = m_sdk->getRecordingHelper();
    }
    
    if (!m_recordingHelper) {
        return false;
    }
    
    ZoomVideoSDKErrors err = m_recordingHelper->stopCloudRecording();
    if (err == ZoomVideoSDKErrors_Success) {
        std::cout << "Cloud recording stopped" << std::endl;
        m_isRecording = false;
        return true;
    }
    
    std::cout << "Stop recording failed: " << err << std::endl;
    return false;
}

bool RecordingManager::PauseRecording() {
    if (!m_recordingHelper) return false;
    
    ZoomVideoSDKErrors err = m_recordingHelper->pauseCloudRecording();
    if (err == ZoomVideoSDKErrors_Success) {
        std::cout << "Recording paused" << std::endl;
        return true;
    }
    return false;
}

bool RecordingManager::ResumeRecording() {
    if (!m_recordingHelper) return false;
    
    ZoomVideoSDKErrors err = m_recordingHelper->resumeCloudRecording();
    if (err == ZoomVideoSDKErrors_Success) {
        std::cout << "Recording resumed" << std::endl;
        return true;
    }
    return false;
}

void RecordingManager::OnRecordingStatus(RecordingStatus status,
                                          IZoomVideoSDKRecordingConsentHandler* handler) {
    switch (status) {
        case RecordingStatus_Start:
            std::cout << "Recording started" << std::endl;
            m_isRecording = true;
            break;
            
        case RecordingStatus_Stop:
            std::cout << "Recording stopped" << std::endl;
            m_isRecording = false;
            break;
            
        case RecordingStatus_Pause:
            std::cout << "Recording paused" << std::endl;
            break;
            
        case RecordingStatus_Connecting:
            std::cout << "Recording connecting..." << std::endl;
            break;
            
        case RecordingStatus_DiskFull:
            std::cout << "Recording stopped - disk full!" << std::endl;
            m_isRecording = false;
            break;
            
        default:
            std::cout << "Recording status: " << status << std::endl;
    }
    
    // Handle consent if required
    if (handler) {
        // Automatically accept recording consent
        // In production, you may want to prompt the user
        handler->accept();
        std::cout << "Recording consent accepted" << std::endl;
    }
}
```

### Using in Delegate

```cpp
class MyDelegate : public IZoomVideoSDKDelegate {
private:
    RecordingManager* m_recordingManager;
    
public:
    MyDelegate(IZoomVideoSDK* sdk) {
        m_recordingManager = new RecordingManager(sdk);
    }
    
    void onSessionJoin() override {
        // Start recording when session begins
        if (m_recordingManager->CanStartRecording()) {
            m_recordingManager->StartRecording();
        }
    }
    
    void onSessionLeave() override {
        // Stop recording before leaving
        if (m_recordingManager->IsRecording()) {
            m_recordingManager->StopRecording();
        }
    }
    
    void onCloudRecordingStatus(RecordingStatus status,
                                IZoomVideoSDKRecordingConsentHandler* handler) override {
        m_recordingManager->OnRecordingStatus(status, handler);
    }
    
    void onUserRecordingConsent(IZoomVideoSDKUser* user) override {
        std::wcout << L"User gave recording consent: " 
                   << user->getUserName() << std::endl;
    }
    
    // ... other callbacks
};
```

---

## Recording Status Values

| Status | Description |
|--------|-------------|
| `RecordingStatus_Start` | Recording has started |
| `RecordingStatus_Stop` | Recording has stopped |
| `RecordingStatus_Pause` | Recording is paused |
| `RecordingStatus_Connecting` | Connecting to recording service |
| `RecordingStatus_DiskFull` | Recording stopped due to storage full |

---

## Recording Consent

When recording starts, participants may need to consent:

```cpp
void onCloudRecordingStatus(RecordingStatus status,
                            IZoomVideoSDKRecordingConsentHandler* handler) override {
    if (handler) {
        // Options:
        handler->accept();   // Accept recording
        handler->decline();  // Decline (will leave session)
    }
}
```

---

## IZoomVideoSDKRecordingHelper Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `canStartRecording()` | `ZoomVideoSDKErrors` | Check if can start |
| `startCloudRecording()` | `ZoomVideoSDKErrors` | Start recording |
| `stopCloudRecording()` | `ZoomVideoSDKErrors` | Stop recording |
| `pauseCloudRecording()` | `ZoomVideoSDKErrors` | Pause recording |
| `resumeCloudRecording()` | `ZoomVideoSDKErrors` | Resume recording |
| `getCloudRecordingStatus()` | `RecordingStatus` | Get current status |

---

## Common Issues

### canStartRecording() Returns Error

**Causes**:
- Not host or no recording permission
- Cloud recording not enabled for account
- Already recording

**Fix**: Check permissions and account settings

### Recording Doesn't Start

**Cause**: Session not fully joined

**Fix**: Wait for `onSessionJoin` before starting:
```cpp
void onSessionJoin() override {
    // Safe to start recording now
    recordingManager->StartRecording();
}
```

### Consent Handler is NULL

**Cause**: Consent not required for this session

**Fix**: This is normal - not all sessions require consent

---

## Related Documentation

- [Session Join Pattern](session-join-pattern.md) - Session setup
- [Delegate Methods](../references/delegate-methods.md) - Recording callbacks
- [API Reference](../references/windows-reference.md) - Method signatures
````

</details>
