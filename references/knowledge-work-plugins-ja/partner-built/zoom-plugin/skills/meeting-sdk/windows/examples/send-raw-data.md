# 生データ(仮想カメラ&マイク)を送信します

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/examples/send-raw-data.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/examples/send-raw-data.md`

# 生データ(仮想カメラ&マイク)を送信します

バーチャルカメラやマイクとしてZoom会議にカスタムビデオとオーディオを送信できます。これにより、次のことができます。
- 録画したビデオファイルをストリーミングする
- AI 生成ビデオ/オーディオ
- カスタムビデオ効果
- スクリーンの捕獲の注入
- 会議への音声再生

---

## 概要

SDK は 3 つの「送信」インターフェイスを提供します。
1. **IZoomSDKVideoSource** - バーチャルカメラ(ビデオを送信します)
2. **IZoomSDKVirtualAudioMicEvent** - 仮想マイク(オーディオを送信します)
3. **IZoomSDKShareSource** - バーチャルシェアソース(画面共有を送信します)

同じパターンに従う:
1. インターフェイスを実装する
2. ミーティングの参加/スタート時に渡して下さい
3. SDK は、送信の準備ができたらコールバックを呼び出します。

---

## 映像を送って下さい(バーチャル カメラ)

### インターフェイス: IZoomSDKVideoSource

``````text
#include <rawdata/rawdata_video_source_helper_interface.h>

class ZoomSDKVideoSource : public IZoomSDKVideoSource {
private:
    IZoomSDKVideoSender* video_sender_ = nullptr;
    string video_source_;
    
public:
    ZoomSDKVideoSource(string video_source) : video_source_(video_source) {}
    
    void onInitialize(IZoomSDKVideoSender* sender, 
                      IList<VideoSourceCapability>* support_cap_list, 
                      VideoSourceCapability& suggest_cap) override {
        // 送信者を保存 - これをフレームを送信するために使用します
        video_sender_ = sender;
        std::cout << "Video source initialized" << std::endl;
    }
    
    void onPropertyChange(IList<VideoSourceCapability>* support_cap_list,
                          VideoSourceCapability suggest_cap) override {
        // SDK はネットワークに基づく解像度/フレームレートを提案
        std::cout << "Suggested: " << suggest_cap.width << "x" 
                  << suggest_cap.height << " @ " << suggest_cap.frame << "fps" << std::endl;
    }
    
    void onStartSend() override {
        // SDKの準備ができ、別々のスレッドでフレームを送ろう
        std::thread([this]() { PlayVideo(); }).detach();
    }
    
    void onStopSend() override {
        // フレームの送信を停止して下さい
        running_ = false;
    }
    
    void onUninitialized() override {
        video_sender_ = nullptr;
    }
    
private:
    bool running_ = false;
    
    void PlayVideo() {
        running_ = true;
        
        // OpenCV でビデオファイルを開きます
        cv::VideoCapture cap(video_source_);
        if (!cap.isOpened()) {
            std::cerr << "Failed to open video: " << video_source_ << std::endl;
            return;
        }
        
        while (running_ && video_sender_) {
            cv::Mat frame;
            if (!cap.read(frame)) {
                cap.set(cv::CAP_PROP_POS_FRAMES, 0);  // ループビデオ
                continue;
            }
            
            // BGRをYUV420(I420)に変換する
            cv::Mat yuv;
            cv::cvtColor(frame, yuv, cv::COLOR_BGR2YUV_I420);
            
            // フレームを送信します
            char* buffer = (char*)yuv.data;
            int width = frame.cols;
            int height = frame.rows;
            int frameLen = yuv.total() * yuv.elemSize();
            
            SDKError err = video_sender_->sendVideoFrame(buffer, width, height, frameLen, 0);
            if (err != SDKERR_SUCCESS) {
                std::cerr << "sendVideoFrame failed: " << err << std::endl;
            }
            
            // 制御フレームレート(例えば、30fps = フレームごとの33ms)
            std::this_thread::sleep_for(std::chrono::milliseconds(33));
        }
    }
};
``````

### バーチャルカメラを登録する

``````text
// ビデオソースを作成する
ZoomSDKVideoSource* videoSource = new ZoomSDKVideoSource("my_video.mp4");

// 生データヘルパーを入手
IZoomSDKVideoSourceHelper* videoSourceHelper = GetRawdataVideoSourceHelper();

// 外部ビデオソースとして設定
videoSourceHelper->setExternalVideoSource(videoSource);

// ミーティングに参加 - あなたのビデオは「カメラ」になります
meetingService->Join(joinParam);
``````

### フレームのフォーマット: YUV420 (I420)

``````text
YUV420レイアウト(1920x1080例):
┌────────────────────────┐
│ Y平面 │ 1920 x 1080 = 2,073,600バイト
│ (内) │
├────────────────────────┤
│ U平面(Cb) │ 960 x 540 = 518,400バイト
├────────────────────────┤
│ V平面(Cr) │ 960 x 540 = 518,400バイト
└────────────────────────┘
計幅 * 高さ * 1.5 = 3,110,400バイト
``````

---

## 音声送信(仮想マイク)

### インターフェイス: IZoomSDKVirtualAudioMicEvent

``````text
#include <rawdata/rawdata_audio_helper_interface.h>

class ZoomSDKVirtualAudioMic : public IZoomSDKVirtualAudioMicEvent {
private:
    IZoomSDKAudioRawDataSender* audio_sender_ = nullptr;
    string audio_source_;
    bool running_ = false;
    
public:
    ZoomSDKVirtualAudioMic(string audio_source) : audio_source_(audio_source) {}
    
    void onMicInitialize(IZoomSDKAudioRawDataSender* pSender) override {
        audio_sender_ = pSender;
        std::cout << "Virtual mic initialized" << std::endl;
    }
    
    void onMicStartSend() override {
        // SDKの準備ができ、音声送信を開始
        std::thread([this]() { PlayAudio(); }).detach();
    }
    
    void onMicStopSend() override {
        running_ = false;
    }
    
    void onMicUninitialized() override {
        audio_sender_ = nullptr;
    }
    
private:
    void PlayAudio() {
        running_ = true;
        
        // WAVファイルを開きます
        std::ifstream file(audio_source_, std::ios::binary);
        if (!file.is_open()) {
            std::cerr << "Failed to open audio: " << audio_source_ << std::endl;
            return;
        }
        
        // WAVヘッダーをスキップ(標準WAVの44バイト)
        file.seekg(44, std::ios::beg);
        
        // 音声パラメータ(WAVファイルと一致しない)
        const int sampleRate = 48000;  // 48kHzの
        const size_t chunkSize = 640;  // 640バイトのチャンクで送信
        
        std::vector<char> buffer(chunkSize);
        
        while (running_ && audio_sender_ && file.good()) {
            file.read(buffer.data(), chunkSize);
            std::streamsize bytesRead = file.gcount();
            
            if (bytesRead > 0) {
                // 音声チャンクを送信する
                SDKError err = audio_sender_->send(
                    buffer.data(), 
                    bytesRead, 
                    sampleRate,
                    ZoomSDKAudioChannel_Mono  // または ZoomSDKAudioChannel_Stereo
                );
                
                if (err != SDKERR_SUCCESS) {
                    std::cerr << "send audio failed: " << err << std::endl;
                }
            }
            
            // サンプルレートとチャンクサイズに基づいてタイミングを制御
            // 640バイト/ 2 (16ビット)/48000 Hz = ~6.67ms
            std::this_thread::sleep_for(std::chrono::microseconds(6667));
        }
        
        file.close();
    }
};
``````

### 仮想マイクを登録する

``````text
// オーディオソースを作成する
ZoomSDKVirtualAudioMic* virtualMic = new ZoomSDKVirtualAudioMic("my_audio.wav");

// オーディオヘルパーを入手
IZoomSDKAudioRawDataHelper* audioHelper = GetAudioRawdataHelper();

// 仮想マイクとして設定
audioHelper->setExternalAudioSource(virtualMic);

// ミーティングに参加 - あなたのオーディオは「マイク」になります
meetingService->Join(joinParam);
``````

### 可聴周波フォーマット: PCM 16ビット

``````text
必須フォーマット:
- 符号化:PCM(署名16ビットの小さなエンドアン)
- サンプルレート: 8000、16000、32000、44100、か48000のHz
- チャンネル:モノ (1) またはステレオ (2)

WAVファイル構造:
┌──────────────────┐
│ RIFF Header │ 44バイト(スキップ)
├──────────────────┤
│ 音声データ │ PCMサンプル
│ (16ビット署名) │
└──────────────────┘
``````

---

## 共有画面(仮想共有)を送信します

### インターフェイス: IZoomSDKShareSource

``````text
#include <rawdata/rawdata_share_source_helper_interface.h>

class ZoomSDKShareSource : public IZoomSDKShareSource {
private:
    IZoomSDKShareSender* share_sender_ = nullptr;
    
public:
    void onShareSendStarted(IZoomSDKShareSender* pSender) override {
        share_sender_ = pSender;
        std::thread([this]() { SendShareFrames(); }).detach();
    }
    
    void onShareSendStopped() override {
        share_sender_ = nullptr;
    }
    
private:
    void SendShareFrames() {
        while (share_sender_) {
            // 共有コンテンツのキャプチャまたは生成
            cv::Mat frame = CaptureMyContent();
            
            // YUV420 への変換
            cv::Mat yuv;
            cv::cvtColor(frame, yuv, cv::COLOR_BGR2YUV_I420);
            
            char* buffer = (char*)yuv.data;
            int width = frame.cols;
            int height = frame.rows;
            int frameLen = yuv.total() * yuv.elemSize();
            
            share_sender_->sendShareFrame(buffer, width, height, frameLen);
            
            std::this_thread::sleep_for(std::chrono::milliseconds(33));
        }
    }
};
``````

### バーチャルシェアを開始

``````text
// シェアヘルパーを入手
IMeetingShareController* shareCtrl = meetingService->GetMeetingShareController();

// 共有ソースを作成する
ZoomSDKShareSource* shareSource = new ZoomSDKShareSource();

// ソースとの共有を開始
shareCtrl->StartShareWithPreviewEnabled(shareSource);
``````

---

## 完全な例: ビデオボット

``````text
#include <windows.h>
#include <zoom_sdk.h>
#include <meeting_service_interface.h>
#include <rawdata/rawdata_video_source_helper_interface.h>
#include <opencv2/opencv.hpp>
#include <thread>

using namespace ZOOMSDK;

// グローバル基準
IMeetingService* meetingService = nullptr;
IAuthService* authService = nullptr;
ZoomSDKVideoSource* videoSource = nullptr;

void onInMeeting() {
    std::cout << "In meeting - video source active!" << std::endl;
}

void JoinMeeting() {
    CreateMeetingService(&meetingService);
    
    // 参加するビデオソースBEFOREを作成する
    videoSource = new ZoomSDKVideoSource("Big_Buck_Bunny.mp4");
    IZoomSDKVideoSourceHelper* helper = GetRawdataVideoSourceHelper();
    helper->setExternalVideoSource(videoSource);
    
    // 参加パラメータの設定
    JoinParam joinParam;
    joinParam.userType = SDK_UT_WITHOUT_LOGIN;
    
    JoinParam4WithoutLogin& params = joinParam.param.withoutloginuserJoin;
    params.meetingNumber = 1234567890;
    params.psw = L"password";
    params.userName = L"Video Bot";
    params.isVideoOff = false;  // 仮想カメラを使用するビデオ ON
    params.isAudioOff = true;
    
    meetingService->SetEvent(new MeetingServiceEventListener(&onInMeeting));
    meetingService->Join(joinParam);
}

void SDKAuth() {
    CreateAuthService(&authService);
    authService->SetEvent(new AuthServiceEventListener(&JoinMeeting));
    
    AuthContext ctx;
    ctx.jwt_token = L"your_jwt_token";
    authService->SDKAuth(ctx);
}

int main() {
    // 初期化
    InitParam initParam;
    initParam.strWebDomain = L"https://zoom.us";
    InitSDK(initParam);
    
    // authフローの開始
    SDKAuth();
    
    // メッセージループ
    MSG msg;
    while (GetMessage(&msg, nullptr, 0, 0)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    
    // クリーンアップ
    CleanUPSDK();
    return 0;
}
``````

---

## 主要パターン

### 1. 通しは必須です

コールバックのフレームを送信します。SDKはブロックされます。別のスレッドを使用します。

``````text
void onStartSend() override {
    std::thread([this]() { SendFrames(); }).detach();
}
``````

### 2.ネットワークへのマッチ フレーム率

SDK は、解像度/フレームレートを `onPropertyChange` . これらの提案を尊重して下さい:

``````text
void onPropertyChange(IList<VideoSourceCapability>* caps, VideoSourceCapability suggest) override {
    target_width_ = suggest.width;
    target_height_ = suggest.height;
    target_fps_ = suggest.frame;
}
``````

### 3. ハンドル停止/再開 優雅に

``````text
void onStopSend() override {
    running_ = false;  // 停止する信号の糸
}

void onStartSend() override {
    running_ = true;   // 開始する信号の糸
    std::thread([this]() { SendLoop(); }).detach();
}
``````

### 4. YUV420変換

OpenCV の使用:
``````text
cv::Mat yuv;
cv::cvtColor(bgrFrame, yuv, cv::COLOR_BGR2YUV_I420);
``````

手動転換:
``````text
// Y = 0.299*R + 0.587*G + 0.114*B
// U = -0.169*R - 0.331*G + 0.500*B + 128
// V = 0.500*R - 0.419*G - 0.081*B + 128
``````

---

## よくある問題

| 問題 | 原因 | 解決方法 |
|-------|-------|----------|
| ビデオの提示無し | `isVideoOff = true` 参加のパラメータ | セット `isVideoOff = false` |
| 送信しないフレーム | コールバックでブロックする | 別スレッドを使用する |
| 間違った色 | YUVの代わりにBGR | YUV420 への変換 |
| チョッピー動画 | 間違ったタイミング | マッチはFPSを提案しました |
| オーディオグリッチ | 間違ったサンプル率 | 48000 Hzの使用 |
| 可聴周波無声 | 間違ったチャンクのサイズ | 640バイトのチャンクを使用する |

---

## 関連文書

- [未加工ビデオ捕獲](raw-video-capture.md) - 受信ビデオ(opposite方向)
- [SDK 建築パターン](../concepts/sdk-architecture-pattern.md) - ユニバーサル3段パターン
- [認証パターン](authentication-pattern.md) - 完全なauthワークフロー

---

## サンプルプロジェクト

これらのコンセプトを実証するローカルサンプル:
- `C:\tempsdk\zoom_meetingsdk_windows_rawdatademos\SendVideoRawData\`
- `C:\tempsdk\zoom_meetingsdk_windows_rawdatademos\SendAudioRawData\`
- `C:\tempsdk\zoom_meetingsdk_windows_rawdatademos\SendShareScreenRawData\`

---

<details>
<summary>原文を開く</summary>

````text
# Send Raw Data (Virtual Camera & Microphone)

Send custom video and audio into a Zoom meeting as a virtual camera or microphone. This enables:
- Streaming pre-recorded video files
- AI-generated video/audio
- Custom video effects
- Screen capture injection
- Audio playback into meetings

---

## Overview

The SDK provides three "send" interfaces:
1. **IZoomSDKVideoSource** - Virtual camera (send video)
2. **IZoomSDKVirtualAudioMicEvent** - Virtual microphone (send audio)
3. **IZoomSDKShareSource** - Virtual share source (send screen share)

All follow the same pattern:
1. Implement the interface
2. Pass it during meeting join/start
3. SDK calls your callbacks when ready to send

---

## Send Video (Virtual Camera)

### Interface: IZoomSDKVideoSource

```cpp
#include <rawdata/rawdata_video_source_helper_interface.h>

class ZoomSDKVideoSource : public IZoomSDKVideoSource {
private:
    IZoomSDKVideoSender* video_sender_ = nullptr;
    string video_source_;
    
public:
    ZoomSDKVideoSource(string video_source) : video_source_(video_source) {}
    
    void onInitialize(IZoomSDKVideoSender* sender, 
                      IList<VideoSourceCapability>* support_cap_list, 
                      VideoSourceCapability& suggest_cap) override {
        // Store the sender - you'll use this to send frames
        video_sender_ = sender;
        std::cout << "Video source initialized" << std::endl;
    }
    
    void onPropertyChange(IList<VideoSourceCapability>* support_cap_list,
                          VideoSourceCapability suggest_cap) override {
        // SDK suggests resolution/framerate based on network
        std::cout << "Suggested: " << suggest_cap.width << "x" 
                  << suggest_cap.height << " @ " << suggest_cap.frame << "fps" << std::endl;
    }
    
    void onStartSend() override {
        // SDK is ready - start sending frames in a separate thread
        std::thread([this]() { PlayVideo(); }).detach();
    }
    
    void onStopSend() override {
        // Stop sending frames
        running_ = false;
    }
    
    void onUninitialized() override {
        video_sender_ = nullptr;
    }
    
private:
    bool running_ = false;
    
    void PlayVideo() {
        running_ = true;
        
        // Open video file with OpenCV
        cv::VideoCapture cap(video_source_);
        if (!cap.isOpened()) {
            std::cerr << "Failed to open video: " << video_source_ << std::endl;
            return;
        }
        
        while (running_ && video_sender_) {
            cv::Mat frame;
            if (!cap.read(frame)) {
                cap.set(cv::CAP_PROP_POS_FRAMES, 0);  // Loop video
                continue;
            }
            
            // Convert BGR to YUV420 (I420)
            cv::Mat yuv;
            cv::cvtColor(frame, yuv, cv::COLOR_BGR2YUV_I420);
            
            // Send frame
            char* buffer = (char*)yuv.data;
            int width = frame.cols;
            int height = frame.rows;
            int frameLen = yuv.total() * yuv.elemSize();
            
            SDKError err = video_sender_->sendVideoFrame(buffer, width, height, frameLen, 0);
            if (err != SDKERR_SUCCESS) {
                std::cerr << "sendVideoFrame failed: " << err << std::endl;
            }
            
            // Control framerate (e.g., 30fps = 33ms per frame)
            std::this_thread::sleep_for(std::chrono::milliseconds(33));
        }
    }
};
```

### Register Virtual Camera

```cpp
// Create your video source
ZoomSDKVideoSource* videoSource = new ZoomSDKVideoSource("my_video.mp4");

// Get the raw data helper
IZoomSDKVideoSourceHelper* videoSourceHelper = GetRawdataVideoSourceHelper();

// Set as external video source
videoSourceHelper->setExternalVideoSource(videoSource);

// Join meeting - your video will be the "camera"
meetingService->Join(joinParam);
```

### Frame Format: YUV420 (I420)

```
YUV420 Layout (1920x1080 example):
┌────────────────────────┐
│         Y plane        │  1920 x 1080 = 2,073,600 bytes
│      (luminance)       │
├────────────────────────┤
│    U plane (Cb)        │  960 x 540 = 518,400 bytes
├────────────────────────┤
│    V plane (Cr)        │  960 x 540 = 518,400 bytes
└────────────────────────┘
Total: width * height * 1.5 = 3,110,400 bytes
```

---

## Send Audio (Virtual Microphone)

### Interface: IZoomSDKVirtualAudioMicEvent

```cpp
#include <rawdata/rawdata_audio_helper_interface.h>

class ZoomSDKVirtualAudioMic : public IZoomSDKVirtualAudioMicEvent {
private:
    IZoomSDKAudioRawDataSender* audio_sender_ = nullptr;
    string audio_source_;
    bool running_ = false;
    
public:
    ZoomSDKVirtualAudioMic(string audio_source) : audio_source_(audio_source) {}
    
    void onMicInitialize(IZoomSDKAudioRawDataSender* pSender) override {
        audio_sender_ = pSender;
        std::cout << "Virtual mic initialized" << std::endl;
    }
    
    void onMicStartSend() override {
        // SDK is ready - start sending audio
        std::thread([this]() { PlayAudio(); }).detach();
    }
    
    void onMicStopSend() override {
        running_ = false;
    }
    
    void onMicUninitialized() override {
        audio_sender_ = nullptr;
    }
    
private:
    void PlayAudio() {
        running_ = true;
        
        // Open WAV file
        std::ifstream file(audio_source_, std::ios::binary);
        if (!file.is_open()) {
            std::cerr << "Failed to open audio: " << audio_source_ << std::endl;
            return;
        }
        
        // Skip WAV header (44 bytes for standard WAV)
        file.seekg(44, std::ios::beg);
        
        // Audio parameters (must match your WAV file!)
        const int sampleRate = 48000;  // 48kHz
        const size_t chunkSize = 640;  // Send in 640-byte chunks
        
        std::vector<char> buffer(chunkSize);
        
        while (running_ && audio_sender_ && file.good()) {
            file.read(buffer.data(), chunkSize);
            std::streamsize bytesRead = file.gcount();
            
            if (bytesRead > 0) {
                // Send audio chunk
                SDKError err = audio_sender_->send(
                    buffer.data(), 
                    bytesRead, 
                    sampleRate,
                    ZoomSDKAudioChannel_Mono  // or ZoomSDKAudioChannel_Stereo
                );
                
                if (err != SDKERR_SUCCESS) {
                    std::cerr << "send audio failed: " << err << std::endl;
                }
            }
            
            // Control timing based on sample rate and chunk size
            // 640 bytes / 2 (16-bit) / 48000 Hz = ~6.67ms
            std::this_thread::sleep_for(std::chrono::microseconds(6667));
        }
        
        file.close();
    }
};
```

### Register Virtual Microphone

```cpp
// Create your audio source
ZoomSDKVirtualAudioMic* virtualMic = new ZoomSDKVirtualAudioMic("my_audio.wav");

// Get audio helper
IZoomSDKAudioRawDataHelper* audioHelper = GetAudioRawdataHelper();

// Set as virtual mic
audioHelper->setExternalAudioSource(virtualMic);

// Join meeting - your audio will be the "microphone"
meetingService->Join(joinParam);
```

### Audio Format: PCM 16-bit

```
Required format:
- Encoding: PCM (signed 16-bit little-endian)
- Sample rates: 8000, 16000, 32000, 44100, or 48000 Hz
- Channels: Mono (1) or Stereo (2)

WAV File Structure:
┌──────────────────┐
│  RIFF Header     │  44 bytes (skip this)
├──────────────────┤
│  Audio Data      │  PCM samples
│  (16-bit signed) │
└──────────────────┘
```

---

## Send Share Screen (Virtual Share)

### Interface: IZoomSDKShareSource

```cpp
#include <rawdata/rawdata_share_source_helper_interface.h>

class ZoomSDKShareSource : public IZoomSDKShareSource {
private:
    IZoomSDKShareSender* share_sender_ = nullptr;
    
public:
    void onShareSendStarted(IZoomSDKShareSender* pSender) override {
        share_sender_ = pSender;
        std::thread([this]() { SendShareFrames(); }).detach();
    }
    
    void onShareSendStopped() override {
        share_sender_ = nullptr;
    }
    
private:
    void SendShareFrames() {
        while (share_sender_) {
            // Capture or generate your share content
            cv::Mat frame = CaptureMyContent();
            
            // Convert to YUV420
            cv::Mat yuv;
            cv::cvtColor(frame, yuv, cv::COLOR_BGR2YUV_I420);
            
            char* buffer = (char*)yuv.data;
            int width = frame.cols;
            int height = frame.rows;
            int frameLen = yuv.total() * yuv.elemSize();
            
            share_sender_->sendShareFrame(buffer, width, height, frameLen);
            
            std::this_thread::sleep_for(std::chrono::milliseconds(33));
        }
    }
};
```

### Start Virtual Share

```cpp
// Get share helper
IMeetingShareController* shareCtrl = meetingService->GetMeetingShareController();

// Create share source
ZoomSDKShareSource* shareSource = new ZoomSDKShareSource();

// Start sharing with your source
shareCtrl->StartShareWithPreviewEnabled(shareSource);
```

---

## Complete Example: Video Bot

```cpp
#include <windows.h>
#include <zoom_sdk.h>
#include <meeting_service_interface.h>
#include <rawdata/rawdata_video_source_helper_interface.h>
#include <opencv2/opencv.hpp>
#include <thread>

using namespace ZOOMSDK;

// Global references
IMeetingService* meetingService = nullptr;
IAuthService* authService = nullptr;
ZoomSDKVideoSource* videoSource = nullptr;

void onInMeeting() {
    std::cout << "In meeting - video source active!" << std::endl;
}

void JoinMeeting() {
    CreateMeetingService(&meetingService);
    
    // Create video source BEFORE joining
    videoSource = new ZoomSDKVideoSource("Big_Buck_Bunny.mp4");
    IZoomSDKVideoSourceHelper* helper = GetRawdataVideoSourceHelper();
    helper->setExternalVideoSource(videoSource);
    
    // Configure join parameters
    JoinParam joinParam;
    joinParam.userType = SDK_UT_WITHOUT_LOGIN;
    
    JoinParam4WithoutLogin& params = joinParam.param.withoutloginuserJoin;
    params.meetingNumber = 1234567890;
    params.psw = L"password";
    params.userName = L"Video Bot";
    params.isVideoOff = false;  // Video ON to use virtual camera
    params.isAudioOff = true;
    
    meetingService->SetEvent(new MeetingServiceEventListener(&onInMeeting));
    meetingService->Join(joinParam);
}

void SDKAuth() {
    CreateAuthService(&authService);
    authService->SetEvent(new AuthServiceEventListener(&JoinMeeting));
    
    AuthContext ctx;
    ctx.jwt_token = L"your_jwt_token";
    authService->SDKAuth(ctx);
}

int main() {
    // Initialize
    InitParam initParam;
    initParam.strWebDomain = L"https://zoom.us";
    InitSDK(initParam);
    
    // Start auth flow
    SDKAuth();
    
    // Message loop
    MSG msg;
    while (GetMessage(&msg, nullptr, 0, 0)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    
    // Cleanup
    CleanUPSDK();
    return 0;
}
```

---

## Key Patterns

### 1. Threading is Required

Sending frames in callbacks will block the SDK. Always use a separate thread:

```cpp
void onStartSend() override {
    std::thread([this]() { SendFrames(); }).detach();
}
```

### 2. Match Frame Rate to Network

The SDK suggests resolution/framerate in `onPropertyChange`. Respect these suggestions:

```cpp
void onPropertyChange(IList<VideoSourceCapability>* caps, VideoSourceCapability suggest) override {
    target_width_ = suggest.width;
    target_height_ = suggest.height;
    target_fps_ = suggest.frame;
}
```

### 3. Handle Stop/Restart Gracefully

```cpp
void onStopSend() override {
    running_ = false;  // Signal thread to stop
}

void onStartSend() override {
    running_ = true;   // Signal thread to start
    std::thread([this]() { SendLoop(); }).detach();
}
```

### 4. YUV420 Conversion

Using OpenCV:
```cpp
cv::Mat yuv;
cv::cvtColor(bgrFrame, yuv, cv::COLOR_BGR2YUV_I420);
```

Manual conversion:
```cpp
// Y = 0.299*R + 0.587*G + 0.114*B
// U = -0.169*R - 0.331*G + 0.500*B + 128
// V = 0.500*R - 0.419*G - 0.081*B + 128
```

---

## Common Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| No video showing | `isVideoOff = true` in join params | Set `isVideoOff = false` |
| Frames not sending | Blocking in callback | Use separate thread |
| Wrong colors | BGR instead of YUV | Convert to YUV420 |
| Choppy video | Wrong timing | Match suggested FPS |
| Audio glitches | Wrong sample rate | Use 48000 Hz |
| Audio silent | Wrong chunk size | Use 640 byte chunks |

---

## Related Documentation

- [Raw Video Capture](raw-video-capture.md) - Receiving video (opposite direction)
- [SDK Architecture Pattern](../concepts/sdk-architecture-pattern.md) - Universal 3-step pattern
- [Authentication Pattern](authentication-pattern.md) - Complete auth workflow

---

## Sample Projects

Local samples demonstrating these concepts:
- `C:\tempsdk\zoom_meetingsdk_windows_rawdatademos\SendVideoRawData\`
- `C:\tempsdk\zoom_meetingsdk_windows_rawdatademos\SendAudioRawData\`
- `C:\tempsdk\zoom_meetingsdk_windows_rawdatademos\SendShareScreenRawData\`
````

</details>
