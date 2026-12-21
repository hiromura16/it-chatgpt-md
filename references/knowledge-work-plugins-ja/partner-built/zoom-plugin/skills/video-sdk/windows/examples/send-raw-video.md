# 生のビデオを送って下さい

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/windows/examples/send-raw-video.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/windows/examples/send-raw-video.md`

# 生のビデオを送って下さい

仮想カメラとしてカスタムビデオを送信するための完全な作業コード。

**公式サンプル** : `VSDK_sendRawVideo` で [videosdk-windows-rawdata-sample](https://github.com/zoom/videosdk-windows-rawdata-sample)

---

## 概要

カスタムビデオフレームをセッションに注入します。 ケースを使用してください。
- バーチャルカメラでカスタムコンテンツ
- ビデオフィルタ/効果
- 録画済みのビデオ再生
- コンピュータ生成グラフィックス

``````text
┌─────────────────────────────────────────────────────────────────┐
│ ビデオ・インジェクション・フロー │
├─────────────────────────────────────────────────────────────────┤
│ 動画配信(ファイル、カメラ、生成) │
│       ↓                                                         │
│ YUV420(I420)への変換 │
│       ↓                                                         │
│ IZoomVideoSDKVideoSource::onInitialize() │ │ │
│       ↓                                                         │
│ IZoomVideoSDKVideoSender::sendVideoFrame() │
│       ↓                                                         │
│ 参加者は、カスタムビデオを見る │
└─────────────────────────────────────────────────────────────────┘
``````

---

## ビデオフォーマットの要件

| プロパティ | バリュー |
|----------|-------|
| 形式 | YUV420(I420)平面 |
| 色空間 | YUV(RGBなし) |
| 対応する解像度 | 90p, 180p, 360p, 720p, 1080p |
| フレーム率 | 最大30fps |

---

## 完全な働くコード

### VideoSource.h

``````text
#pragma once
#include <windows.h>
#include <thread>
#include <atomic>
#include "zoom_video_sdk_interface.h"

USING_ZOOM_VIDEO_SDK_NAMESPACE

class VideoSource : public IZoomVideoSDKVideoSource {
public:
    VideoSource();
    ~VideoSource();
    
    // IZoomVideoSDKVideoSource インターフェイス
    void onInitialize(IZoomVideoSDKVideoSender* sender,
                      IVideoSDKVector<VideoSourceCapability>* support_cap_list,
                      VideoSourceCapability& suggest_cap) override;
    void onPropertyChange(IVideoSDKVector<VideoSourceCapability>* support_cap_list,
                          VideoSourceCapability suggest_cap) override;
    void onStartSend() override;
    void onStopSend() override;
    void onUninitialized() override;
    
private:
    void SendLoop();
    void GenerateTestFrame(char* yBuffer, char* uBuffer, char* vBuffer,
                           int width, int height, int frameNum);
    
    IZoomVideoSDKVideoSender* m_sender;
    std::thread m_sendThread;
    std::atomic<bool> m_sending;
    int m_width;
    int m_height;
    int m_fps;
};
``````

### VideoSource.cpp

``````text
#include "VideoSource.h"
#include <iostream>
#include <chrono>

VideoSource::VideoSource()
    : m_sender(nullptr)
    , m_sending(false)
    , m_width(1280)
    , m_height(720)
    , m_fps(30) {
}

VideoSource::~VideoSource() {
    m_sending = false;
    if (m_sendThread.joinable()) {
        m_sendThread.join();
    }
}

void VideoSource::onInitialize(IZoomVideoSDKVideoSender* sender,
                                IVideoSDKVector<VideoSourceCapability>* support_cap_list,
                                VideoSourceCapability& suggest_cap) {
    std::cout << "VideoSource initialized" << std::endl;
    m_sender = sender;
    
    // 提案された機能を使用して下さい
    m_width = suggest_cap.width;
    m_height = suggest_cap.height;
    m_fps = suggest_cap.frame;
    
    std::cout << "Resolution: " << m_width << "x" << m_height 
              << " @ " << m_fps << " fps" << std::endl;
}

void VideoSource::onPropertyChange(IVideoSDKVector<VideoSourceCapability>* support_cap_list,
                                    VideoSourceCapability suggest_cap) {
    std::cout << "Property changed: " << suggest_cap.width << "x" 
              << suggest_cap.height << std::endl;
    m_width = suggest_cap.width;
    m_height = suggest_cap.height;
    m_fps = suggest_cap.frame;
}

void VideoSource::onStartSend() {
    std::cout << "Start sending video" << std::endl;
    m_sending = true;
    m_sendThread = std::thread(&VideoSource::SendLoop, this);
}

void VideoSource::onStopSend() {
    std::cout << "Stop sending video" << std::endl;
    m_sending = false;
    if (m_sendThread.joinable()) {
        m_sendThread.join();
    }
}

void VideoSource::onUninitialized() {
    std::cout << "VideoSource uninitialized" << std::endl;
    m_sender = nullptr;
}

void VideoSource::SendLoop() {
    int frameNum = 0;
    auto frameInterval = std::chrono::milliseconds(1000 / m_fps);
    
    // YUV バッファを割り当てる
    size_t ySize = m_width * m_height;
    size_t uvSize = ySize / 4;
    
    char* yBuffer = new char[ySize];
    char* uBuffer = new char[uvSize];
    char* vBuffer = new char[uvSize];
    
    while (m_sending && m_sender) {
        auto startTime = std::chrono::steady_clock::now();
        
        // フレームを発生またはロードする
        GenerateTestFrame(yBuffer, uBuffer, vBuffer, m_width, m_height, frameNum);
        
        // フレームを送信します
        ZoomVideoSDKErrors err = m_sender->sendVideoFrame(
            yBuffer,
            uBuffer,
            vBuffer,
            m_width,
            m_height,
            ySize,
            0  // 回転速度
        );
        
        if (err != ZoomVideoSDKErrors_Success) {
            std::cout << "sendVideoFrame error: " << err << std::endl;
        }
        
        frameNum++;
        
        // フレーム率を維持
        auto elapsed = std::chrono::steady_clock::now() - startTime;
        auto sleepTime = frameInterval - elapsed;
        if (sleepTime.count() > 0) {
            std::this_thread::sleep_for(sleepTime);
        }
    }
    
    delete[] yBuffer;
    delete[] uBuffer;
    delete[] vBuffer;
    
    std::cout << "Sent " << frameNum << " frames" << std::endl;
}

void VideoSource::GenerateTestFrame(char* yBuffer, char* uBuffer, char* vBuffer,
                                     int width, int height, int frameNum) {
    // 時間の経過とともに変化するシンプルなカラーグラデーションを生成
    int colorShift = frameNum % 256;
    
    // Y平面(明るさ)
    for (int y = 0; y < height; y++) {
        for (int x = 0; x < width; x++) {
            // 勾配パターン
            int brightness = ((x + colorShift) % 256);
            yBuffer[y * width + x] = (char)brightness;
        }
    }
    
    // UとV平面(色)
    int uvWidth = width / 2;
    int uvHeight = height / 2;
    
    for (int y = 0; y < uvHeight; y++) {
        for (int x = 0; x < uvWidth; x++) {
            int index = y * uvWidth + x;
            uBuffer[index] = (char)(128 + (colorShift / 2));  // 青の色合い
            vBuffer[index] = (char)(128 - (colorShift / 2));  // レッドティント
        }
    }
}
``````

### ビデオソースを登録する

``````text
void StartVirtualCamera() {
    IZoomVideoSDKVideoHelper* videoHelper = sdk->getVideoHelper();
    if (!videoHelper) return;
    
    // ビデオソースの作成と設定
    VideoSource* videoSource = new VideoSource();
    
    ZoomVideoSDKErrors err = videoHelper->setExternalVideoSource(videoSource);
    if (err != ZoomVideoSDKErrors_Success) {
        std::cout << "setExternalVideoSource failed: " << err << std::endl;
        return;
    }
    
    // ビデオを開始する(このトリガーはonStartSend)
    videoHelper->startVideo();
}

void StopVirtualCamera() {
    IZoomVideoSDKVideoHelper* videoHelper = sdk->getVideoHelper();
    if (videoHelper) {
        videoHelper->stopVideo();
    }
}
``````

---

## ファイルからビデオを読み込む

### YUVファイルを読む

``````text
bool LoadYUVFrame(const std::string& filename, int frameIndex,
                  char* yBuffer, char* uBuffer, char* vBuffer,
                  int width, int height) {
    std::ifstream file(filename, std::ios::binary);
    if (!file.is_open()) return false;
    
    size_t ySize = width * height;
    size_t uvSize = ySize / 4;
    size_t frameSize = ySize + uvSize * 2;
    
    // フレームへの参照
    file.seekg(frameIndex * frameSize);
    
    // YUV 平面を読んで下さい
    file.read(yBuffer, ySize);
    file.read(uBuffer, uvSize);
    file.read(vBuffer, uvSize);
    
    return file.good();
}
``````

### RGBをYUVに変換する

``````text
void RGBToYUV420(unsigned char* rgb, char* yBuffer, char* uBuffer, char* vBuffer,
                  int width, int height) {
    for (int y = 0; y < height; y++) {
        for (int x = 0; x < width; x++) {
            int rgbIndex = (y * width + x) * 3;
            int R = rgb[rgbIndex + 2];  // BGRオーダー
            int G = rgb[rgbIndex + 1];
            int B = rgb[rgbIndex + 0];
            
            // RGB～YUV変換(BT.601)
            int Y = ((66 * R + 129 * G + 25 * B + 128) >> 8) + 16;
            
            yBuffer[y * width + x] = (char)Y;
            
            // 四半期の解像度でUとV
            if (y % 2 == 0 && x % 2 == 0) {
                int uvIndex = (y / 2) * (width / 2) + (x / 2);
                int U = ((-38 * R - 74 * G + 112 * B + 128) >> 8) + 128;
                int V = ((112 * R - 94 * G - 18 * B + 128) >> 8) + 128;
                
                uBuffer[uvIndex] = (char)U;
                vBuffer[uvIndex] = (char)V;
            }
        }
    }
}
``````

---

## sendVideoFrame パラメータ

``````text
ZoomVideoSDKErrors sendVideoFrame(
    char* frameBuffer,     // Y平面かフル フレーム
    char* uBuffer,         // U平面(NV12用nullptr)
    char* vBuffer,         // V平面(NV12用nullptr)
    int width,             // フレームの幅
    int height,            // フレームの高さ
    int frameLength,       // Y平面サイズ(幅*高さ)
    int rotation           // 0, 90, 180, 270
);
``````

---

## よくある問題

### ビデオ 見ていない

**原因** : 呼び出しない `startVideo()` ソースの設定後

**修正方法**:
``````text
videoHelper->setExternalVideoSource(source);
videoHelper->startVideo();  // 必須!
``````

### フレーム率 トーロー

**原因** : フレームレートよりもフレーム生成が遅くなります

**修正方法** : フレーム生成を最適化したり、解像度を削減したり

### 色は間違った見ます

**原因** : RGB/BGR の注文ミスマッチまたは誤った YUV 変換

**修正方法** : カラースペース変換式を検証

---

## 関連文書

- [未加工ビデオ捕獲](raw-video-capture.md) - ビデオをキャプチャする
- [生の音声を送信します](send-raw-audio.md) - 音声注射
- [キャンバスと生データ](../concepts/canvas-vs-raw-data.md) - レンダリングのアプローチ
- [API リファレンス](../references/windows-reference.md) - メソッドの署名

---

<details>
<summary>原文を開く</summary>

````text
# Send Raw Video

Complete working code for sending custom video as a virtual camera.

**Official Sample**: `VSDK_sendRawVideo` in [videosdk-windows-rawdata-sample](https://github.com/zoom/videosdk-windows-rawdata-sample)

---

## Overview

Inject custom video frames into your session. Use cases:
- Virtual camera with custom content
- Video filters/effects
- Pre-recorded video playback
- Computer-generated graphics

```
┌─────────────────────────────────────────────────────────────────┐
│                    VIDEO INJECTION FLOW                         │
├─────────────────────────────────────────────────────────────────┤
│  Your Video Source (file, camera, generated)                    │
│       ↓                                                         │
│  Convert to YUV420 (I420)                                       │
│       ↓                                                         │
│  IZoomVideoSDKVideoSource::onInitialize()                       │
│       ↓                                                         │
│  IZoomVideoSDKVideoSender::sendVideoFrame()                     │
│       ↓                                                         │
│  Participants see your custom video                             │
└─────────────────────────────────────────────────────────────────┘
```

---

## Video Format Requirements

| Property | Value |
|----------|-------|
| Format | YUV420 (I420) planar |
| Color Space | YUV (not RGB) |
| Supported Resolutions | 90p, 180p, 360p, 720p, 1080p |
| Frame Rate | Up to 30 fps |

---

## Complete Working Code

### VideoSource.h

```cpp
#pragma once
#include <windows.h>
#include <thread>
#include <atomic>
#include "zoom_video_sdk_interface.h"

USING_ZOOM_VIDEO_SDK_NAMESPACE

class VideoSource : public IZoomVideoSDKVideoSource {
public:
    VideoSource();
    ~VideoSource();
    
    // IZoomVideoSDKVideoSource interface
    void onInitialize(IZoomVideoSDKVideoSender* sender,
                      IVideoSDKVector<VideoSourceCapability>* support_cap_list,
                      VideoSourceCapability& suggest_cap) override;
    void onPropertyChange(IVideoSDKVector<VideoSourceCapability>* support_cap_list,
                          VideoSourceCapability suggest_cap) override;
    void onStartSend() override;
    void onStopSend() override;
    void onUninitialized() override;
    
private:
    void SendLoop();
    void GenerateTestFrame(char* yBuffer, char* uBuffer, char* vBuffer,
                           int width, int height, int frameNum);
    
    IZoomVideoSDKVideoSender* m_sender;
    std::thread m_sendThread;
    std::atomic<bool> m_sending;
    int m_width;
    int m_height;
    int m_fps;
};
```

### VideoSource.cpp

```cpp
#include "VideoSource.h"
#include <iostream>
#include <chrono>

VideoSource::VideoSource()
    : m_sender(nullptr)
    , m_sending(false)
    , m_width(1280)
    , m_height(720)
    , m_fps(30) {
}

VideoSource::~VideoSource() {
    m_sending = false;
    if (m_sendThread.joinable()) {
        m_sendThread.join();
    }
}

void VideoSource::onInitialize(IZoomVideoSDKVideoSender* sender,
                                IVideoSDKVector<VideoSourceCapability>* support_cap_list,
                                VideoSourceCapability& suggest_cap) {
    std::cout << "VideoSource initialized" << std::endl;
    m_sender = sender;
    
    // Use suggested capability
    m_width = suggest_cap.width;
    m_height = suggest_cap.height;
    m_fps = suggest_cap.frame;
    
    std::cout << "Resolution: " << m_width << "x" << m_height 
              << " @ " << m_fps << " fps" << std::endl;
}

void VideoSource::onPropertyChange(IVideoSDKVector<VideoSourceCapability>* support_cap_list,
                                    VideoSourceCapability suggest_cap) {
    std::cout << "Property changed: " << suggest_cap.width << "x" 
              << suggest_cap.height << std::endl;
    m_width = suggest_cap.width;
    m_height = suggest_cap.height;
    m_fps = suggest_cap.frame;
}

void VideoSource::onStartSend() {
    std::cout << "Start sending video" << std::endl;
    m_sending = true;
    m_sendThread = std::thread(&VideoSource::SendLoop, this);
}

void VideoSource::onStopSend() {
    std::cout << "Stop sending video" << std::endl;
    m_sending = false;
    if (m_sendThread.joinable()) {
        m_sendThread.join();
    }
}

void VideoSource::onUninitialized() {
    std::cout << "VideoSource uninitialized" << std::endl;
    m_sender = nullptr;
}

void VideoSource::SendLoop() {
    int frameNum = 0;
    auto frameInterval = std::chrono::milliseconds(1000 / m_fps);
    
    // Allocate YUV buffers
    size_t ySize = m_width * m_height;
    size_t uvSize = ySize / 4;
    
    char* yBuffer = new char[ySize];
    char* uBuffer = new char[uvSize];
    char* vBuffer = new char[uvSize];
    
    while (m_sending && m_sender) {
        auto startTime = std::chrono::steady_clock::now();
        
        // Generate or load frame
        GenerateTestFrame(yBuffer, uBuffer, vBuffer, m_width, m_height, frameNum);
        
        // Send frame
        ZoomVideoSDKErrors err = m_sender->sendVideoFrame(
            yBuffer,
            uBuffer,
            vBuffer,
            m_width,
            m_height,
            ySize,
            0  // rotation
        );
        
        if (err != ZoomVideoSDKErrors_Success) {
            std::cout << "sendVideoFrame error: " << err << std::endl;
        }
        
        frameNum++;
        
        // Maintain frame rate
        auto elapsed = std::chrono::steady_clock::now() - startTime;
        auto sleepTime = frameInterval - elapsed;
        if (sleepTime.count() > 0) {
            std::this_thread::sleep_for(sleepTime);
        }
    }
    
    delete[] yBuffer;
    delete[] uBuffer;
    delete[] vBuffer;
    
    std::cout << "Sent " << frameNum << " frames" << std::endl;
}

void VideoSource::GenerateTestFrame(char* yBuffer, char* uBuffer, char* vBuffer,
                                     int width, int height, int frameNum) {
    // Generate a simple color gradient that changes over time
    int colorShift = frameNum % 256;
    
    // Y plane (brightness)
    for (int y = 0; y < height; y++) {
        for (int x = 0; x < width; x++) {
            // Gradient pattern
            int brightness = ((x + colorShift) % 256);
            yBuffer[y * width + x] = (char)brightness;
        }
    }
    
    // U and V planes (color)
    int uvWidth = width / 2;
    int uvHeight = height / 2;
    
    for (int y = 0; y < uvHeight; y++) {
        for (int x = 0; x < uvWidth; x++) {
            int index = y * uvWidth + x;
            uBuffer[index] = (char)(128 + (colorShift / 2));  // Blue tint
            vBuffer[index] = (char)(128 - (colorShift / 2));  // Red tint
        }
    }
}
```

### Registering the Video Source

```cpp
void StartVirtualCamera() {
    IZoomVideoSDKVideoHelper* videoHelper = sdk->getVideoHelper();
    if (!videoHelper) return;
    
    // Create and set video source
    VideoSource* videoSource = new VideoSource();
    
    ZoomVideoSDKErrors err = videoHelper->setExternalVideoSource(videoSource);
    if (err != ZoomVideoSDKErrors_Success) {
        std::cout << "setExternalVideoSource failed: " << err << std::endl;
        return;
    }
    
    // Start video (this triggers onStartSend)
    videoHelper->startVideo();
}

void StopVirtualCamera() {
    IZoomVideoSDKVideoHelper* videoHelper = sdk->getVideoHelper();
    if (videoHelper) {
        videoHelper->stopVideo();
    }
}
```

---

## Loading Video from File

### Read YUV File

```cpp
bool LoadYUVFrame(const std::string& filename, int frameIndex,
                  char* yBuffer, char* uBuffer, char* vBuffer,
                  int width, int height) {
    std::ifstream file(filename, std::ios::binary);
    if (!file.is_open()) return false;
    
    size_t ySize = width * height;
    size_t uvSize = ySize / 4;
    size_t frameSize = ySize + uvSize * 2;
    
    // Seek to frame
    file.seekg(frameIndex * frameSize);
    
    // Read YUV planes
    file.read(yBuffer, ySize);
    file.read(uBuffer, uvSize);
    file.read(vBuffer, uvSize);
    
    return file.good();
}
```

### Convert RGB to YUV

```cpp
void RGBToYUV420(unsigned char* rgb, char* yBuffer, char* uBuffer, char* vBuffer,
                  int width, int height) {
    for (int y = 0; y < height; y++) {
        for (int x = 0; x < width; x++) {
            int rgbIndex = (y * width + x) * 3;
            int R = rgb[rgbIndex + 2];  // BGR order
            int G = rgb[rgbIndex + 1];
            int B = rgb[rgbIndex + 0];
            
            // RGB to YUV conversion (BT.601)
            int Y = ((66 * R + 129 * G + 25 * B + 128) >> 8) + 16;
            
            yBuffer[y * width + x] = (char)Y;
            
            // U and V at quarter resolution
            if (y % 2 == 0 && x % 2 == 0) {
                int uvIndex = (y / 2) * (width / 2) + (x / 2);
                int U = ((-38 * R - 74 * G + 112 * B + 128) >> 8) + 128;
                int V = ((112 * R - 94 * G - 18 * B + 128) >> 8) + 128;
                
                uBuffer[uvIndex] = (char)U;
                vBuffer[uvIndex] = (char)V;
            }
        }
    }
}
```

---

## sendVideoFrame Parameters

```cpp
ZoomVideoSDKErrors sendVideoFrame(
    char* frameBuffer,     // Y plane or full frame
    char* uBuffer,         // U plane (can be nullptr for NV12)
    char* vBuffer,         // V plane (can be nullptr for NV12)
    int width,             // Frame width
    int height,            // Frame height
    int frameLength,       // Y plane size (width * height)
    int rotation           // 0, 90, 180, 270
);
```

---

## Common Issues

### Video Not Showing

**Cause**: Not calling `startVideo()` after setting source

**Fix**:
```cpp
videoHelper->setExternalVideoSource(source);
videoHelper->startVideo();  // Required!
```

### Frame Rate Too Low

**Cause**: Frame generation slower than frame rate

**Fix**: Optimize frame generation or reduce resolution

### Color Looks Wrong

**Cause**: RGB/BGR order mismatch or wrong YUV conversion

**Fix**: Verify color space conversion formula

---

## Related Documentation

- [Raw Video Capture](raw-video-capture.md) - Capture video
- [Send Raw Audio](send-raw-audio.md) - Audio injection
- [Canvas vs Raw Data](../concepts/canvas-vs-raw-data.md) - Rendering approaches
- [API Reference](../references/windows-reference.md) - Method signatures
````

</details>
