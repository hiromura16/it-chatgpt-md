# 生のオーディオキャプチャ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/windows/examples/raw-audio-capture.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/windows/examples/raw-audio-capture.md`

# 生のオーディオキャプチャ

セッションから生のPCMオーディオをキャプチャするための完全な作業コード。

**公式サンプル** : `VSDK_getRawAudio` で [videosdk-windows-rawdata-sample](https://github.com/zoom/videosdk-windows-rawdata-sample)

---

## 概要

SDK は 2 つのオーディオキャプチャモードを提供します。
- **混合された可聴周波**:参加者全員が単一のストリームに組み込まれる
- **ユーザごとの可聴周波** : 各参加者の個別ストリーム

``````text
┌─────────────────────────────────────────────────────────────────┐
│ オーディオキャップフロー │
├─────────────────────────────────────────────────────────────────┤
│ IZoomVideoSDKDelegate │ │ │
│ ├── onMixedAudioRawDataReceived(AudioRawData*) [Combined] │
│ └──オンワンウェイアウディオラフデータ受信(AudioRawData*、ユーザー) [ユーザー] │
└─────────────────────────────────────────────────────────────────┘
``````

---

## 可聴周波フォーマット

| プロパティ | バリュー |
|----------|-------|
| 形式 | PCM(非圧縮) |
| サンプル率 | 32000のHz |
| ビット深さ | 16ビット署名 |
| チャンネル | モノ (1) またはステレオ (2) |
| 注文をバイト | リトル・エンドアン |

**コールバックごとのバッファサイズ** : 品種、典型的に640-1280バイト(20〜40msのオーディオ)

---

## 完全な働くコード

### AudioCapture.h

``````text
#pragma once
#include <windows.h>
#include <fstream>
#include <mutex>
#include "zoom_video_sdk_delegate_interface.h"

USING_ZOOM_VIDEO_SDK_NAMESPACE

class AudioCapture {
public:
    AudioCapture(const std::string& outputPath);
    ~AudioCapture();
    
    // 委任状から呼び出される
    void OnMixedAudio(AudioRawData* data);
    void OnUserAudio(AudioRawData* data, IZoomVideoSDKUser* user);
    
    // 統計データ
    int GetSampleCount() const { return m_sampleCount; }
    
private:
    std::ofstream m_outputFile;
    std::mutex m_mutex;
    int m_sampleCount;
    int m_sampleRate;
    int m_channels;
};
``````

### AudioCapture.cpp

``````text
#include "AudioCapture.h"
#include <iostream>

AudioCapture::AudioCapture(const std::string& outputPath)
    : m_sampleCount(0)
    , m_sampleRate(0)
    , m_channels(0) {
    
    m_outputFile.open(outputPath, std::ios::binary);
    if (!m_outputFile.is_open()) {
        std::cerr << "Failed to open: " << outputPath << std::endl;
    }
}

AudioCapture::~AudioCapture() {
    std::lock_guard<std::mutex> lock(m_mutex);
    if (m_outputFile.is_open()) {
        m_outputFile.close();
    }
    std::cout << "Captured " << m_sampleCount << " audio samples" << std::endl;
    std::cout << "Sample rate: " << m_sampleRate << " Hz" << std::endl;
    std::cout << "Channels: " << m_channels << std::endl;
}

void AudioCapture::OnMixedAudio(AudioRawData* data) {
    if (!data) return;
    
    std::lock_guard<std::mutex> lock(m_mutex);
    
    // オーディオプロパティーを入手
    char* buffer = data->GetBuffer();
    unsigned int length = data->GetBufferLen();
    unsigned int sampleRate = data->GetSampleRate();
    unsigned int channels = data->GetChannelNum();
    
    // コールバックの最初のログ形式
    if (m_sampleCount == 0) {
        std::cout << "Audio format: " << sampleRate << " Hz, " 
                  << channels << " channel(s)" << std::endl;
        m_sampleRate = sampleRate;
        m_channels = channels;
    }
    
    // PCMデータを書く
    if (m_outputFile.is_open() && buffer && length > 0) {
        m_outputFile.write(buffer, length);
    }
    
    m_sampleCount++;
    
    // ログの進捗
    if (m_sampleCount % 500 == 0) {
        std::cout << "Audio samples: " << m_sampleCount << std::endl;
    }
}

void AudioCapture::OnUserAudio(AudioRawData* data, IZoomVideoSDKUser* user) {
    if (!data || !user) return;
    
    // ユーザごとの音声処理
    // ユーザごとにファイルを分ける
    std::wcout << L"Audio from: " << user->getUserName() << std::endl;
}
``````

### Delegate での使用

``````text
class MyDelegate : public IZoomVideoSDKDelegate {
private:
    AudioCapture* m_audioCapture;
    
public:
    MyDelegate() {
        m_audioCapture = new AudioCapture("audio.pcm");
    }
    
    ~MyDelegate() {
        delete m_audioCapture;
    }
    
    // 参加者全員に混在するオーディオ
    void onMixedAudioRawDataReceived(AudioRawData* data) override {
        m_audioCapture->OnMixedAudio(data);
    }
    
    // 特定のユーザーからの音声
    void onOneWayAudioRawDataReceived(AudioRawData* data,
                                       IZoomVideoSDKUser* user) override {
        m_audioCapture->OnUserAudio(data, user);
    }
    
    // 共有音声(画面共有からオーディオ)
    void onSharedAudioRawDataReceived(AudioRawData* data) override {
        // 必要に応じて共有オーディオを個別に処理
    }
    
    // ... 他のコールバック
};
``````

---

## 再生の未加工PCMの可聴周波

### FFplay

``````text
ffplay -f s16le -ar 32000 -ac 1 audio.pcm
``````

### WAVへの変換

``````text
ffmpeg -f s16le -ar 32000 -ac 1 -i audio.pcm output.wav
``````

### FFmpeg フラグ

| フラッグシップ | 説明 |
|------|-------------|
| `-f s16le` | 署名 16ビットの小さなエンドウ豆PCM |
| `-ar 32000` | サンプルレート 32000のHz |
| `-ac 1` | Mono (ステレオ用 `-ac 2` を使用) |

---

## AudioRawData メソッド

| メソッド | 返品について | 説明 |
|--------|---------|-------------|
| `GetBuffer()` | `char*` | PCMのサンプルバッファ |
| `GetBufferLen()` | `unsigned int` | バイトのバッファサイズ |
| `GetSampleRate()` | `unsigned int` | サンプルレート(通常32000) |
| `GetChannelNum()` | `unsigned int` | 1 = モノ、2 = ステレオ |

---

## 音声コールバックタイプ

### onMixedAudioRawDataReceived

参加者全員に音声を組み合わせる:

``````text
void onMixedAudioRawDataReceived(AudioRawData* data) override {
    // 参加者全員が一緒に混合
    // セッション全体を記録するためのベスト
}
``````

### onOneWayAudioRawDataReceived

ユーザの音声(特別な設定が必要です):

``````text
void onOneWayAudioRawDataReceived(AudioRawData* data,
                                   IZoomVideoSDKUser* user) override {
    // 特定のユーザーからの音声
    // スピーカーごとの転写に最適
}
``````

### onSharedAudioRawDataReceived

スクリーンの共有からの可聴周波:

``````text
void onSharedAudioRawDataReceived(AudioRawData* data) override {
    // 共有コンテンツからの音声
    // 参加者のオーディオから分離
}
``````

---

## よくある問題

### 音声コールバックなし

**原因** : 音声が接続されていない

**修正方法** : 音声をコネクトする `onSessionJoin` :
``````text
void onSessionJoin() override {
    sdk->getAudioHelper()->startAudio();
}
``````

### FFmpegの間違ったサンプルレート

**原因** : 32000Hzの代わりに44100 Hzを想定

**修正方法** : 正しいレートを使用する:
``````text
ffplay -ar 32000 ...  # なし 44100!
``````

### 音声は無声です

**原因** : 誰も話しているか、すべてのミュートされていない

**修正方法** : ミュート状態のチェック `onUserAudioStatusChanged`

---

## 関連文書

- [未加工ビデオ捕獲](raw-video-capture.md) - ビデオフレームキャプチャ
- [生の音声を送信します](send-raw-audio.md) - 音声注射
- [委任方法](../references/delegate-methods.md) - すべてのコールバック
- [API リファレンス](../references/windows-reference.md) - AudioRawData メソッド

---

<details>
<summary>原文を開く</summary>

````text
# Raw Audio Capture

Complete working code for capturing raw PCM audio from sessions.

**Official Sample**: `VSDK_getRawAudio` in [videosdk-windows-rawdata-sample](https://github.com/zoom/videosdk-windows-rawdata-sample)

---

## Overview

The SDK provides two audio capture modes:
- **Mixed Audio**: All participants combined into single stream
- **Per-User Audio**: Separate stream for each participant

```
┌─────────────────────────────────────────────────────────────────┐
│                    AUDIO CAPTURE FLOW                           │
├─────────────────────────────────────────────────────────────────┤
│  IZoomVideoSDKDelegate                                          │
│  ├── onMixedAudioRawDataReceived(AudioRawData*)     [Combined]  │
│  └── onOneWayAudioRawDataReceived(AudioRawData*, user) [Per-user]│
└─────────────────────────────────────────────────────────────────┘
```

---

## Audio Format

| Property | Value |
|----------|-------|
| Format | PCM (uncompressed) |
| Sample Rate | 32000 Hz |
| Bit Depth | 16-bit signed |
| Channels | Mono (1) or Stereo (2) |
| Byte Order | Little-endian |

**Buffer size per callback**: Varies, typically 640-1280 bytes (20-40ms of audio)

---

## Complete Working Code

### AudioCapture.h

```cpp
#pragma once
#include <windows.h>
#include <fstream>
#include <mutex>
#include "zoom_video_sdk_delegate_interface.h"

USING_ZOOM_VIDEO_SDK_NAMESPACE

class AudioCapture {
public:
    AudioCapture(const std::string& outputPath);
    ~AudioCapture();
    
    // Called from delegate
    void OnMixedAudio(AudioRawData* data);
    void OnUserAudio(AudioRawData* data, IZoomVideoSDKUser* user);
    
    // Statistics
    int GetSampleCount() const { return m_sampleCount; }
    
private:
    std::ofstream m_outputFile;
    std::mutex m_mutex;
    int m_sampleCount;
    int m_sampleRate;
    int m_channels;
};
```

### AudioCapture.cpp

```cpp
#include "AudioCapture.h"
#include <iostream>

AudioCapture::AudioCapture(const std::string& outputPath)
    : m_sampleCount(0)
    , m_sampleRate(0)
    , m_channels(0) {
    
    m_outputFile.open(outputPath, std::ios::binary);
    if (!m_outputFile.is_open()) {
        std::cerr << "Failed to open: " << outputPath << std::endl;
    }
}

AudioCapture::~AudioCapture() {
    std::lock_guard<std::mutex> lock(m_mutex);
    if (m_outputFile.is_open()) {
        m_outputFile.close();
    }
    std::cout << "Captured " << m_sampleCount << " audio samples" << std::endl;
    std::cout << "Sample rate: " << m_sampleRate << " Hz" << std::endl;
    std::cout << "Channels: " << m_channels << std::endl;
}

void AudioCapture::OnMixedAudio(AudioRawData* data) {
    if (!data) return;
    
    std::lock_guard<std::mutex> lock(m_mutex);
    
    // Get audio properties
    char* buffer = data->GetBuffer();
    unsigned int length = data->GetBufferLen();
    unsigned int sampleRate = data->GetSampleRate();
    unsigned int channels = data->GetChannelNum();
    
    // Log format on first callback
    if (m_sampleCount == 0) {
        std::cout << "Audio format: " << sampleRate << " Hz, " 
                  << channels << " channel(s)" << std::endl;
        m_sampleRate = sampleRate;
        m_channels = channels;
    }
    
    // Write PCM data
    if (m_outputFile.is_open() && buffer && length > 0) {
        m_outputFile.write(buffer, length);
    }
    
    m_sampleCount++;
    
    // Log progress
    if (m_sampleCount % 500 == 0) {
        std::cout << "Audio samples: " << m_sampleCount << std::endl;
    }
}

void AudioCapture::OnUserAudio(AudioRawData* data, IZoomVideoSDKUser* user) {
    if (!data || !user) return;
    
    // Process per-user audio
    // Could write to separate files per user
    std::wcout << L"Audio from: " << user->getUserName() << std::endl;
}
```

### Using in Delegate

```cpp
class MyDelegate : public IZoomVideoSDKDelegate {
private:
    AudioCapture* m_audioCapture;
    
public:
    MyDelegate() {
        m_audioCapture = new AudioCapture("audio.pcm");
    }
    
    ~MyDelegate() {
        delete m_audioCapture;
    }
    
    // Mixed audio from all participants
    void onMixedAudioRawDataReceived(AudioRawData* data) override {
        m_audioCapture->OnMixedAudio(data);
    }
    
    // Audio from specific user
    void onOneWayAudioRawDataReceived(AudioRawData* data,
                                       IZoomVideoSDKUser* user) override {
        m_audioCapture->OnUserAudio(data, user);
    }
    
    // Shared audio (from screen share with audio)
    void onSharedAudioRawDataReceived(AudioRawData* data) override {
        // Handle shared audio separately if needed
    }
    
    // ... other callbacks
};
```

---

## Playing Raw PCM Audio

### FFplay

```cmd
ffplay -f s16le -ar 32000 -ac 1 audio.pcm
```

### Convert to WAV

```cmd
ffmpeg -f s16le -ar 32000 -ac 1 -i audio.pcm output.wav
```

### FFmpeg Flags

| Flag | Description |
|------|-------------|
| `-f s16le` | Signed 16-bit little-endian PCM |
| `-ar 32000` | Sample rate 32000 Hz |
| `-ac 1` | Mono (use `-ac 2` for stereo) |

---

## AudioRawData Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `GetBuffer()` | `char*` | PCM sample buffer |
| `GetBufferLen()` | `unsigned int` | Buffer size in bytes |
| `GetSampleRate()` | `unsigned int` | Sample rate (usually 32000) |
| `GetChannelNum()` | `unsigned int` | 1 = mono, 2 = stereo |

---

## Audio Callback Types

### onMixedAudioRawDataReceived

Combined audio from all participants:

```cpp
void onMixedAudioRawDataReceived(AudioRawData* data) override {
    // All participants mixed together
    // Best for recording entire session
}
```

### onOneWayAudioRawDataReceived

Per-user audio (requires special setup):

```cpp
void onOneWayAudioRawDataReceived(AudioRawData* data,
                                   IZoomVideoSDKUser* user) override {
    // Audio from specific user
    // Best for transcription per speaker
}
```

### onSharedAudioRawDataReceived

Audio from screen share:

```cpp
void onSharedAudioRawDataReceived(AudioRawData* data) override {
    // Audio from shared content
    // Separate from participant audio
}
```

---

## Common Issues

### No Audio Callbacks

**Cause**: Audio not connected

**Fix**: Connect audio in `onSessionJoin`:
```cpp
void onSessionJoin() override {
    sdk->getAudioHelper()->startAudio();
}
```

### Wrong Sample Rate in FFmpeg

**Cause**: Assuming 44100 Hz instead of 32000 Hz

**Fix**: Use correct rate:
```cmd
ffplay -ar 32000 ...  # Not 44100!
```

### Audio is Silent

**Cause**: No one is speaking or all muted

**Fix**: Check `onUserAudioStatusChanged` for mute status

---

## Related Documentation

- [Raw Video Capture](raw-video-capture.md) - Video frame capture
- [Send Raw Audio](send-raw-audio.md) - Audio injection
- [Delegate Methods](../references/delegate-methods.md) - All callbacks
- [API Reference](../references/windows-reference.md) - AudioRawData methods
````

</details>
