# ライブトランスクリプション

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/windows/examples/transcription.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/windows/examples/transcription.md`

# ライブトランスクリプション

リアルタイムの音声テキスト変換のための完全な作業コード。

**公式サンプル** : `VSDK_TranscriptionAndTranslation` で [videosdk-windows-rawdata-sample](https://github.com/zoom/videosdk-windows-rawdata-sample)

---

## 概要

ライブトランスクリプションは、リアルタイムのスピーチをします。
- 自動音声認識
- 多言語対応のサポート
- スピーカーの同一証明
- 翻訳(オプション)

``````text
┌─────────────────────────────────────────────────────────────────┐
│ 交通の流れ │
├─────────────────────────────────────────────────────────────────┤
│ 1. 転写を有効に → startLiveTranscription() │
│ 2. 受信キャプション → ライブトランスクリプションMsgInfoReceived() │
│ 3. 表示/処理テキスト │
└─────────────────────────────────────────────────────────────────┘
``````

---

## 前提条件

- セッションのライブトランスクリプションを有効にする必要があります
- 有効なZoomアカウントは、転写機能付き

---

## 完全な働くコード

### TranscriptionManager.h

``````text
#pragma once
#include <windows.h>
#include <string>
#include <vector>
#include <functional>
#include "zoom_video_sdk_interface.h"

USING_ZOOM_VIDEO_SDK_NAMESPACE

struct TranscriptionMessage {
    std::wstring speakerName;
    std::wstring text;
    bool isFinal;
    unsigned long long timestamp;
};

class TranscriptionManager {
public:
    TranscriptionManager(IZoomVideoSDK* sdk);
    
    // コントロール
    bool StartTranscription();
    bool StopTranscription();
    bool IsTranscribing() const { return m_isTranscribing; }
    
    // 言語設定
    bool SetSpokenLanguage(ILiveTranscriptionLanguage* language);
    bool SetTranslationLanguage(ILiveTranscriptionLanguage* language);
    std::vector<ILiveTranscriptionLanguage*> GetAvailableLanguages();
    
    // デリゲートからのコールバック
    void OnStatusChanged(ZoomVideoSDKLiveTranscriptionStatus status);
    void OnMessageReceived(ILiveTranscriptionMessageInfo* info);
    void OnOriginalLanguageReceived(ILiveTranscriptionMessageInfo* info);
    void OnError(ILiveTranscriptionLanguage* spoken, 
                 ILiveTranscriptionLanguage* transcript);
    
    // メッセージハンドラを設定する
    using MessageCallback = std::function<void(const TranscriptionMessage&)>;
    void SetMessageHandler(MessageCallback callback) { m_callback = callback; }
    
private:
    IZoomVideoSDK* m_sdk;
    IZoomVideoSDKLiveTranscriptionHelper* m_helper;
    bool m_isTranscribing;
    MessageCallback m_callback;
};
``````

### TranscriptionManager.cpp

``````text
#include "TranscriptionManager.h"
#include <iostream>

TranscriptionManager::TranscriptionManager(IZoomVideoSDK* sdk)
    : m_sdk(sdk)
    , m_helper(nullptr)
    , m_isTranscribing(false) {
}

bool TranscriptionManager::StartTranscription() {
    m_helper = m_sdk->getLiveTranscriptionHelper();
    if (!m_helper) {
        std::cout << "Transcription helper not available" << std::endl;
        return false;
    }
    
    // 転写が利用可能なかどうかチェック
    if (!m_helper->canStartLiveTranscription()) {
        std::cout << "Cannot start transcription" << std::endl;
        return false;
    }
    
    ZoomVideoSDKErrors err = m_helper->startLiveTranscription();
    if (err == ZoomVideoSDKErrors_Success) {
        std::cout << "Transcription started" << std::endl;
        return true;
    }
    
    std::cout << "Start transcription failed: " << err << std::endl;
    return false;
}

bool TranscriptionManager::StopTranscription() {
    if (!m_helper) return false;
    
    ZoomVideoSDKErrors err = m_helper->stopLiveTranscription();
    if (err == ZoomVideoSDKErrors_Success) {
        std::cout << "Transcription stopped" << std::endl;
        m_isTranscribing = false;
        return true;
    }
    
    return false;
}

std::vector<ILiveTranscriptionLanguage*> TranscriptionManager::GetAvailableLanguages() {
    std::vector<ILiveTranscriptionLanguage*> languages;
    
    if (!m_helper) {
        m_helper = m_sdk->getLiveTranscriptionHelper();
    }
    
    if (m_helper) {
        IVideoSDKVector<ILiveTranscriptionLanguage*>* langList = 
            m_helper->getAvailableSpokenLanguages();
        
        if (langList) {
            for (int i = 0; i < langList->GetCount(); i++) {
                languages.push_back(langList->GetItem(i));
            }
        }
    }
    
    return languages;
}

bool TranscriptionManager::SetSpokenLanguage(ILiveTranscriptionLanguage* language) {
    if (!m_helper || !language) return false;
    
    ZoomVideoSDKErrors err = m_helper->setSpokenLanguage(language);
    if (err == ZoomVideoSDKErrors_Success) {
        std::wcout << L"Spoken language set to: " 
                   << language->getLTTLanguageName() << std::endl;
        return true;
    }
    return false;
}

bool TranscriptionManager::SetTranslationLanguage(ILiveTranscriptionLanguage* language) {
    if (!m_helper || !language) return false;
    
    ZoomVideoSDKErrors err = m_helper->setTranslationLanguage(language);
    if (err == ZoomVideoSDKErrors_Success) {
        std::wcout << L"Translation language set to: " 
                   << language->getLTTLanguageName() << std::endl;
        return true;
    }
    return false;
}

void TranscriptionManager::OnStatusChanged(ZoomVideoSDKLiveTranscriptionStatus status) {
    switch (status) {
        case ZoomVideoSDKLiveTranscription_Status_Start:
            std::cout << "Transcription started" << std::endl;
            m_isTranscribing = true;
            break;
            
        case ZoomVideoSDKLiveTranscription_Status_Stop:
            std::cout << "Transcription stopped" << std::endl;
            m_isTranscribing = false;
            break;
            
        case ZoomVideoSDKLiveTranscription_Status_Connecting:
            std::cout << "Transcription connecting..." << std::endl;
            break;
            
        default:
            std::cout << "Transcription status: " << status << std::endl;
    }
}

void TranscriptionManager::OnMessageReceived(ILiveTranscriptionMessageInfo* info) {
    if (!info) return;
    
    TranscriptionMessage msg;
    
    // スピーカーを入手
    IZoomVideoSDKUser* speaker = info->getSpeaker();
    if (speaker) {
        msg.speakerName = speaker->getUserName();
    }
    
    // テキストを入手
    const zchar_t* text = info->getMessageContent();
    if (text) {
        msg.text = text;
    }
    
    // メタデータの取得
    msg.isFinal = (info->getMessageType() == 
                   ZoomVideoSDKLiveTranscriptionOperationType_Complete);
    msg.timestamp = info->getTimeStamp();
    
    // ディスプレイ
    std::wcout << L"[" << msg.speakerName << L"] " << msg.text;
    if (msg.isFinal) {
        std::wcout << L" (final)";
    }
    std::wcout << std::endl;
    
    // ユーザハンドラを呼び出します
    if (m_callback) {
        m_callback(msg);
    }
}

void TranscriptionManager::OnOriginalLanguageReceived(ILiveTranscriptionMessageInfo* info) {
    // 原文メッセージ(翻訳前)
    if (!info) return;
    
    const zchar_t* text = info->getMessageContent();
    if (text) {
        std::wcout << L"[Original] " << text << std::endl;
    }
}

void TranscriptionManager::OnError(ILiveTranscriptionLanguage* spoken,
                                    ILiveTranscriptionLanguage* transcript) {
    std::cout << "Transcription error" << std::endl;
    if (spoken) {
        std::wcout << L"Spoken language: " << spoken->getLTTLanguageName() << std::endl;
    }
    if (transcript) {
        std::wcout << L"Transcript language: " << transcript->getLTTLanguageName() << std::endl;
    }
}
``````

### Delegate での使用

``````text
class MyDelegate : public IZoomVideoSDKDelegate {
private:
    TranscriptionManager* m_transcription;
    
public:
    MyDelegate(IZoomVideoSDK* sdk) {
        m_transcription = new TranscriptionManager(sdk);
        
        // メッセージハンドラを設定する
        m_transcription->SetMessageHandler([](const TranscriptionMessage& msg) {
            // プロセスの転写(例えば、ファイルに保存、解析)
            if (msg.isFinal) {
                SaveTranscript(msg.speakerName, msg.text);
            }
        });
    }
    
    void onSessionJoin() override {
        // 転写開始
        m_transcription->StartTranscription();
    }
    
    void onLiveTranscriptionStatus(ZoomVideoSDKLiveTranscriptionStatus status) override {
        m_transcription->OnStatusChanged(status);
    }
    
    void onLiveTranscriptionMsgInfoReceived(ILiveTranscriptionMessageInfo* info) override {
        m_transcription->OnMessageReceived(info);
    }
    
    void onOriginalLanguageMsgReceived(ILiveTranscriptionMessageInfo* info) override {
        m_transcription->OnOriginalLanguageReceived(info);
    }
    
    void onLiveTranscriptionMsgError(ILiveTranscriptionLanguage* spoken,
                                      ILiveTranscriptionLanguage* transcript) override {
        m_transcription->OnError(spoken, transcript);
    }
    
    // ... 他のコールバック
};
``````

---

## メッセージの種類

| 種類 | 説明 |
|------|-------------|
| `ZoomVideoSDKLiveTranscriptionOperationType_N` | 中間結果(メジャーチェンジ) |
| `ZoomVideoSDKLiveTranscriptionOperationType_Complete` | 最終結果 |
| `ZoomVideoSDKLiveTranscriptionOperationType_Update` | 前の結果を更新 |

**注意:** : 暫定結果によりリアルタイム表示が可能だが、変更される場合があります。

---

## ILiveTranscriptionMessageInfo メソッド

| メソッド | 返品について | 説明 |
|--------|---------|-------------|
| `getMessageContent()` | `const zchar_t*` | テキストを記述する |
| `getSpeaker()` | `IZoomVideoSDKUser*` | スピーカーユーザーオブジェクト |
| `getTimeStamp()` | `unsigned long long` | メッセージタイムスタンプ |
| `getMessageType()` | `ZoomVideoSDKLiveTranscriptionOperationType` | Interim/final |
| `getMessageID()` | `const zchar_t*` | 独自のメッセージID |

---

## 語学サポート

### 利用可能な言語をリスト

``````text
auto languages = transcriptionManager->GetAvailableLanguages();
for (auto lang : languages) {
    std::wcout << lang->getLTTLanguageID() << L": " 
               << lang->getLTTLanguageName() << std::endl;
}
``````

### 共通言語コード

| コード | 中国語(簡体) |
|------|----------|
| `en` | 中国語(簡体) |
| `es` | スペイン語 |
| `fr` | フレンチ |
| `de` | ドイツ語 |
| `zh` | 中国語(簡体) |
| `ja` | 日系料理 |

---

## よくある問題

### トランスクリプション 利用不可

**原因** : セッションが有効でない機能

**修正方法** : チェック `canStartLiveTranscription()` 最初に:
``````text
if (helper->canStartLiveTranscription()) {
    helper->startLiveTranscription();
}
``````

### 受け取られたメッセージ無し

**原因** : 誰も話していないか、音声が接続されていない

**修正方法** : 音声が接続されていることを確認します。
``````text
void onSessionJoin() override {
    sdk->getAudioHelper()->startAudio();  // 音声を最初に接続する
    transcription->StartTranscription();
}
``````

### 間違った言語

**原因** : 正しく設定されていないスポーケン言語

**修正方法** : 会話言語の設定:
``````text
auto languages = manager->GetAvailableLanguages();
for (auto lang : languages) {
    if (wcscmp(lang->getLTTLanguageID(), L"en") == 0) {
        manager->SetSpokenLanguage(lang);
        break;
    }
}
``````

---

## 関連文書

- [生のオーディオキャプチャ](raw-audio-capture.md) - 代替オーディオ処理
- [セッション参加パターン](session-join-pattern.md) - セッションのセットアップ
- [委任方法](../references/delegate-methods.md) - トランスクリプションコールバック
- [API リファレンス](../references/windows-reference.md) - メソッドの署名

---

<details>
<summary>原文を開く</summary>

````text
# Live Transcription

Complete working code for real-time speech-to-text transcription.

**Official Sample**: `VSDK_TranscriptionAndTranslation` in [videosdk-windows-rawdata-sample](https://github.com/zoom/videosdk-windows-rawdata-sample)

---

## Overview

Live transcription provides real-time captions of speech. Features:
- Automatic speech recognition
- Multiple language support
- Speaker identification
- Translation (optional)

```
┌─────────────────────────────────────────────────────────────────┐
│                    TRANSCRIPTION FLOW                           │
├─────────────────────────────────────────────────────────────────┤
│  1. Enable transcription → startLiveTranscription()             │
│  2. Receive captions → onLiveTranscriptionMsgInfoReceived()     │
│  3. Display/process text                                        │
└─────────────────────────────────────────────────────────────────┘
```

---

## Prerequisites

- Live transcription must be enabled for the session
- Valid Zoom account with transcription feature

---

## Complete Working Code

### TranscriptionManager.h

```cpp
#pragma once
#include <windows.h>
#include <string>
#include <vector>
#include <functional>
#include "zoom_video_sdk_interface.h"

USING_ZOOM_VIDEO_SDK_NAMESPACE

struct TranscriptionMessage {
    std::wstring speakerName;
    std::wstring text;
    bool isFinal;
    unsigned long long timestamp;
};

class TranscriptionManager {
public:
    TranscriptionManager(IZoomVideoSDK* sdk);
    
    // Control
    bool StartTranscription();
    bool StopTranscription();
    bool IsTranscribing() const { return m_isTranscribing; }
    
    // Language settings
    bool SetSpokenLanguage(ILiveTranscriptionLanguage* language);
    bool SetTranslationLanguage(ILiveTranscriptionLanguage* language);
    std::vector<ILiveTranscriptionLanguage*> GetAvailableLanguages();
    
    // Callbacks from delegate
    void OnStatusChanged(ZoomVideoSDKLiveTranscriptionStatus status);
    void OnMessageReceived(ILiveTranscriptionMessageInfo* info);
    void OnOriginalLanguageReceived(ILiveTranscriptionMessageInfo* info);
    void OnError(ILiveTranscriptionLanguage* spoken, 
                 ILiveTranscriptionLanguage* transcript);
    
    // Set message handler
    using MessageCallback = std::function<void(const TranscriptionMessage&)>;
    void SetMessageHandler(MessageCallback callback) { m_callback = callback; }
    
private:
    IZoomVideoSDK* m_sdk;
    IZoomVideoSDKLiveTranscriptionHelper* m_helper;
    bool m_isTranscribing;
    MessageCallback m_callback;
};
```

### TranscriptionManager.cpp

```cpp
#include "TranscriptionManager.h"
#include <iostream>

TranscriptionManager::TranscriptionManager(IZoomVideoSDK* sdk)
    : m_sdk(sdk)
    , m_helper(nullptr)
    , m_isTranscribing(false) {
}

bool TranscriptionManager::StartTranscription() {
    m_helper = m_sdk->getLiveTranscriptionHelper();
    if (!m_helper) {
        std::cout << "Transcription helper not available" << std::endl;
        return false;
    }
    
    // Check if transcription is available
    if (!m_helper->canStartLiveTranscription()) {
        std::cout << "Cannot start transcription" << std::endl;
        return false;
    }
    
    ZoomVideoSDKErrors err = m_helper->startLiveTranscription();
    if (err == ZoomVideoSDKErrors_Success) {
        std::cout << "Transcription started" << std::endl;
        return true;
    }
    
    std::cout << "Start transcription failed: " << err << std::endl;
    return false;
}

bool TranscriptionManager::StopTranscription() {
    if (!m_helper) return false;
    
    ZoomVideoSDKErrors err = m_helper->stopLiveTranscription();
    if (err == ZoomVideoSDKErrors_Success) {
        std::cout << "Transcription stopped" << std::endl;
        m_isTranscribing = false;
        return true;
    }
    
    return false;
}

std::vector<ILiveTranscriptionLanguage*> TranscriptionManager::GetAvailableLanguages() {
    std::vector<ILiveTranscriptionLanguage*> languages;
    
    if (!m_helper) {
        m_helper = m_sdk->getLiveTranscriptionHelper();
    }
    
    if (m_helper) {
        IVideoSDKVector<ILiveTranscriptionLanguage*>* langList = 
            m_helper->getAvailableSpokenLanguages();
        
        if (langList) {
            for (int i = 0; i < langList->GetCount(); i++) {
                languages.push_back(langList->GetItem(i));
            }
        }
    }
    
    return languages;
}

bool TranscriptionManager::SetSpokenLanguage(ILiveTranscriptionLanguage* language) {
    if (!m_helper || !language) return false;
    
    ZoomVideoSDKErrors err = m_helper->setSpokenLanguage(language);
    if (err == ZoomVideoSDKErrors_Success) {
        std::wcout << L"Spoken language set to: " 
                   << language->getLTTLanguageName() << std::endl;
        return true;
    }
    return false;
}

bool TranscriptionManager::SetTranslationLanguage(ILiveTranscriptionLanguage* language) {
    if (!m_helper || !language) return false;
    
    ZoomVideoSDKErrors err = m_helper->setTranslationLanguage(language);
    if (err == ZoomVideoSDKErrors_Success) {
        std::wcout << L"Translation language set to: " 
                   << language->getLTTLanguageName() << std::endl;
        return true;
    }
    return false;
}

void TranscriptionManager::OnStatusChanged(ZoomVideoSDKLiveTranscriptionStatus status) {
    switch (status) {
        case ZoomVideoSDKLiveTranscription_Status_Start:
            std::cout << "Transcription started" << std::endl;
            m_isTranscribing = true;
            break;
            
        case ZoomVideoSDKLiveTranscription_Status_Stop:
            std::cout << "Transcription stopped" << std::endl;
            m_isTranscribing = false;
            break;
            
        case ZoomVideoSDKLiveTranscription_Status_Connecting:
            std::cout << "Transcription connecting..." << std::endl;
            break;
            
        default:
            std::cout << "Transcription status: " << status << std::endl;
    }
}

void TranscriptionManager::OnMessageReceived(ILiveTranscriptionMessageInfo* info) {
    if (!info) return;
    
    TranscriptionMessage msg;
    
    // Get speaker
    IZoomVideoSDKUser* speaker = info->getSpeaker();
    if (speaker) {
        msg.speakerName = speaker->getUserName();
    }
    
    // Get text
    const zchar_t* text = info->getMessageContent();
    if (text) {
        msg.text = text;
    }
    
    // Get metadata
    msg.isFinal = (info->getMessageType() == 
                   ZoomVideoSDKLiveTranscriptionOperationType_Complete);
    msg.timestamp = info->getTimeStamp();
    
    // Display
    std::wcout << L"[" << msg.speakerName << L"] " << msg.text;
    if (msg.isFinal) {
        std::wcout << L" (final)";
    }
    std::wcout << std::endl;
    
    // Call user handler
    if (m_callback) {
        m_callback(msg);
    }
}

void TranscriptionManager::OnOriginalLanguageReceived(ILiveTranscriptionMessageInfo* info) {
    // Original language message (before translation)
    if (!info) return;
    
    const zchar_t* text = info->getMessageContent();
    if (text) {
        std::wcout << L"[Original] " << text << std::endl;
    }
}

void TranscriptionManager::OnError(ILiveTranscriptionLanguage* spoken,
                                    ILiveTranscriptionLanguage* transcript) {
    std::cout << "Transcription error" << std::endl;
    if (spoken) {
        std::wcout << L"Spoken language: " << spoken->getLTTLanguageName() << std::endl;
    }
    if (transcript) {
        std::wcout << L"Transcript language: " << transcript->getLTTLanguageName() << std::endl;
    }
}
```

### Using in Delegate

```cpp
class MyDelegate : public IZoomVideoSDKDelegate {
private:
    TranscriptionManager* m_transcription;
    
public:
    MyDelegate(IZoomVideoSDK* sdk) {
        m_transcription = new TranscriptionManager(sdk);
        
        // Set message handler
        m_transcription->SetMessageHandler([](const TranscriptionMessage& msg) {
            // Process transcription (e.g., save to file, analyze)
            if (msg.isFinal) {
                SaveTranscript(msg.speakerName, msg.text);
            }
        });
    }
    
    void onSessionJoin() override {
        // Start transcription
        m_transcription->StartTranscription();
    }
    
    void onLiveTranscriptionStatus(ZoomVideoSDKLiveTranscriptionStatus status) override {
        m_transcription->OnStatusChanged(status);
    }
    
    void onLiveTranscriptionMsgInfoReceived(ILiveTranscriptionMessageInfo* info) override {
        m_transcription->OnMessageReceived(info);
    }
    
    void onOriginalLanguageMsgReceived(ILiveTranscriptionMessageInfo* info) override {
        m_transcription->OnOriginalLanguageReceived(info);
    }
    
    void onLiveTranscriptionMsgError(ILiveTranscriptionLanguage* spoken,
                                      ILiveTranscriptionLanguage* transcript) override {
        m_transcription->OnError(spoken, transcript);
    }
    
    // ... other callbacks
};
```

---

## Message Types

| Type | Description |
|------|-------------|
| `ZoomVideoSDKLiveTranscriptionOperationType_N` | Interim result (may change) |
| `ZoomVideoSDKLiveTranscriptionOperationType_Complete` | Final result |
| `ZoomVideoSDKLiveTranscriptionOperationType_Update` | Updated previous result |

**Note**: Interim results allow real-time display but may be revised.

---

## ILiveTranscriptionMessageInfo Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `getMessageContent()` | `const zchar_t*` | Transcribed text |
| `getSpeaker()` | `IZoomVideoSDKUser*` | Speaker user object |
| `getTimeStamp()` | `unsigned long long` | Message timestamp |
| `getMessageType()` | `ZoomVideoSDKLiveTranscriptionOperationType` | Interim/final |
| `getMessageID()` | `const zchar_t*` | Unique message ID |

---

## Language Support

### List Available Languages

```cpp
auto languages = transcriptionManager->GetAvailableLanguages();
for (auto lang : languages) {
    std::wcout << lang->getLTTLanguageID() << L": " 
               << lang->getLTTLanguageName() << std::endl;
}
```

### Common Language Codes

| Code | Language |
|------|----------|
| `en` | English |
| `es` | Spanish |
| `fr` | French |
| `de` | German |
| `zh` | Chinese |
| `ja` | Japanese |

---

## Common Issues

### Transcription Not Available

**Cause**: Feature not enabled for session

**Fix**: Check `canStartLiveTranscription()` first:
```cpp
if (helper->canStartLiveTranscription()) {
    helper->startLiveTranscription();
}
```

### No Messages Received

**Cause**: No one is speaking or audio not connected

**Fix**: Ensure audio is connected:
```cpp
void onSessionJoin() override {
    sdk->getAudioHelper()->startAudio();  // Connect audio first
    transcription->StartTranscription();
}
```

### Wrong Language

**Cause**: Spoken language not set correctly

**Fix**: Set spoken language:
```cpp
auto languages = manager->GetAvailableLanguages();
for (auto lang : languages) {
    if (wcscmp(lang->getLTTLanguageID(), L"en") == 0) {
        manager->SetSpokenLanguage(lang);
        break;
    }
}
```

---

## Related Documentation

- [Raw Audio Capture](raw-audio-capture.md) - Alternative audio processing
- [Session Join Pattern](session-join-pattern.md) - Session setup
- [Delegate Methods](../references/delegate-methods.md) - Transcription callbacks
- [API Reference](../references/windows-reference.md) - Method signatures
````

</details>
