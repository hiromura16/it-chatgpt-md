# 未加工録音

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/raw-recording.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/raw-recording.md`

# 未加工録音

Zoom会議やセッションから、生の音声とビデオデータにアクセスしてカスタム処理を行います。

## 概要

録音では、SDKから直接処理されていない音声とビデオフレームをキャプチャし、カスタム録画ソリューション、AI処理、メディアパイプラインを有効にできます。

## プラットフォームサポート

| プラットフォーム | サポートレベル | SDK |
|----------|---------------|-----|
| **リリース** | プライマー | SDK、ビデオSDKの会議 |
| **ウィンドウズ** | プライマー | SDK、ビデオSDKの会議 |
| **macOS** | プライマー | SDK、ビデオSDKの会議 |
| **iOS** | 照明 | SDK、ビデオSDKの会議 |
| **アンドロイド** | 照明 | SDK、ビデオSDKの会議 |
| **コンテンツ** | ネイティブサポートなし | サードパーティのブラウザ録画を使用する。 コンプライアンス通知のために録音APIを呼び出す必要があります |

## デスクトッププラットフォーム(プライマリ)

### リリース

``````text
// 生のオーディオを購読する
class AudioRawDataDelegate : public IZoomSDKAudioRawDataDelegate {
public:
    void onMixedAudioRawDataReceived(AudioRawData *data) override {
        // フォーマット: 16ビット PCM、16kHzまたは32kHzのモノラル
        std::ofstream file("meeting.pcm", std::ios::binary | std::ios::app);
        file.write(data->GetBuffer(), data->GetBufferLen());
    }
};

// 生のビデオを購読する
class VideoRawDataDelegate : public IZoomSDKRendererDelegate {
public:
    void onRawDataFrameReceived(YUVRawDataI420 *data) override {
        // フォーマット: I420 (YUV 4:2:0) - 連続した平面データ
        int width = data->GetStreamWidth();
        int height = data->GetStreamHeight();
        
        // 生YUVをファイルに書き込む(後でffmpegと変換することができます)
        yuvFile.write(data->GetYBuffer(), width * height);
        yuvFile.write(data->GetUBuffer(), (width/2) * (height/2));
        yuvFile.write(data->GetVBuffer(), (width/2) * (height/2));
    }
};

// 生の録音を有効にします
auto recCtl = m_meetingService->GetMeetingRecordingController();
recCtl->StartRawRecording();

// 会員規約
GetAudioRawdataHelper()->subscribe(new AudioRawDataDelegate());
GetRawdataRendererHelper()->subscribe(userId, RAW_DATA_TYPE_VIDEO, new VideoRawDataDelegate());
``````

**未加工ファイルを再生/変換:**
``````text
# 未加工 YUV のビデオを(出力に一致させる調節可能な次元)して下さい
ffplay -video_size 640x360 -pixel_format yuv420p -f rawvideo video.yuv

# YUVをMP4に変換する
ffmpeg -video_size 640x360 -pixel_format yuv420p -f rawvideo -i video.yuv -c:v libx264 output.mp4

# 生のPCMオーディオを再生
ffplay -f s16le -ar 32000 -ac 1 audio.pcm

# ビデオ+オーディオを結合する
ffmpeg -video_size 640x360 -pixel_format yuv420p -f rawvideo -i video.yuv \
       -f s16le -ar 32000 -ac 1 -i audio.pcm \
       -c:v libx264 -c:a aac -shortest output.mp4
``````

### ウィンドウズ

``````text
// Linux と同じ API
// ミーティングに参加した後に、生データを登録する
auto* pRawDataHelper = GetAudioRawdataHelper();
pRawDataHelper->subscribe(new AudioRawDataDelegate());

auto* pVideoHelper = GetRawdataRendererHelper();
pVideoHelper->setRawDataResolution(ZoomSDKResolution_720P);
pVideoHelper->subscribe(userId, RAW_DATA_TYPE_VIDEO, new VideoRawDataDelegate());
``````

### macOS

``````text
// 生データコントローラーを入手
let rawDataCtrl = ZoomSDK.shared().getRawDataController()

// 音声を購読する
rawDataCtrl?.subscribeAudioRawData { audioData in
    // PCM の音声を処理する
    let buffer = audioData.getBuffer()
    let length = audioData.getBufferLen()
}

// ビデオを購読する
rawDataCtrl?.subscribeVideoRawData(forUser: userId) { videoData in
    // YUVフレームの処理
    let width = videoData.getStreamWidth()
    let height = videoData.getStreamHeight()
}
``````

## モバイルプラットフォーム(ライト)

### iOS

iOS の未加工データアクセスはデスクトップよりも制限されています。

``````text
// ビデオの生データ による ZoomVideoSDKVideoCanvas
let canvas = ZoomVideoSDKVideoCanvas()
canvas.delegate = self

// デリゲートの実装
func onRawDataFrameReceived(_ pixelBuffer: CVPixelBuffer) {
    // プロセスビデオフレーム
    // 注意:モバイルでのパフォーマンス・インテンシブ
}
``````

**制限事項:**
- バッテリー消費量を高騰
- アプリのパフォーマンスに影響を与える可能性があります
- 長時間録画にはお勧めしません

### アンドロイド

``````text
// ビデオの生データ による ZoomVideoSDKVideoCanvas
val canvas = ZoomVideoSDKVideoCanvas(context)
canvas.setDelegate(object : ZoomVideoSDKRawDataPipeDelegate {
    override fun onRawDataFrameReceived(rawData: ZoomVideoSDKVideoRawData) {
        // YUVフレームの処理
        // 注意:モバイルでのパフォーマンス・インテンシブ
    }
})
``````

**制限事項:**
- iOSと同じ - バッテリーとパフォーマンスの問題
- モバイルアプリではなくクラウド録画を検討

## Webプラットフォーム

ネイティブSDKはWeb上での録音をサポートしていません。ブラウザベースの録画の場合:

1. サードパーティのブラウザ録画ソリューションを使用する
2. **重要** : 録画APIを呼び出して「この会議が記録されている」という通知を強制的にトリガーします

## 一般的な使用事例

- 転写のための会議ボット
- カスタム録画パイプライン
- AI/ML処理(センティメント解析、要約)
- メディアアーカイブソリューション

## プラットフォームガイド

- [ビデオSDK Linuxガイド](../../video-sdk/linux/linux.md) - ヘッドレスボット用のC++の実装を完了
- [SDK の Linux ガイド](../../meeting-sdk/linux/linux.md) - SDK の生データキャプチャーを会議する

## 参考資料

- **SDK の会議ドキュメント**: https://developers.zoom.us/docs/meeting-sdk/
- **ビデオSDK のドキュメント**: https://developers.zoom.us/docs/video-sdk/

---

<details>
<summary>原文を開く</summary>

````text
# Raw Recording

Access raw audio and video data from Zoom meetings and sessions for custom processing.

## Overview

Raw recording allows you to capture unprocessed audio and video frames directly from the SDK, enabling custom recording solutions, AI processing, and media pipelines.

## Platform Support

| Platform | Support Level | SDK |
|----------|---------------|-----|
| **Linux** | Primary | Meeting SDK, Video SDK |
| **Windows** | Primary | Meeting SDK, Video SDK |
| **macOS** | Primary | Meeting SDK, Video SDK |
| **iOS** | Light | Meeting SDK, Video SDK |
| **Android** | Light | Meeting SDK, Video SDK |
| **Web** | No native support | Use 3rd party browser recording; must call recording API for compliance notification |

## Desktop Platforms (Primary)

### Linux

```cpp
// Subscribe to raw audio
class AudioRawDataDelegate : public IZoomSDKAudioRawDataDelegate {
public:
    void onMixedAudioRawDataReceived(AudioRawData *data) override {
        // Format: 16-bit PCM, 16kHz or 32kHz, mono
        std::ofstream file("meeting.pcm", std::ios::binary | std::ios::app);
        file.write(data->GetBuffer(), data->GetBufferLen());
    }
};

// Subscribe to raw video
class VideoRawDataDelegate : public IZoomSDKRendererDelegate {
public:
    void onRawDataFrameReceived(YUVRawDataI420 *data) override {
        // Format: I420 (YUV 4:2:0) - contiguous planar data
        int width = data->GetStreamWidth();
        int height = data->GetStreamHeight();
        
        // Write raw YUV to file (can convert with ffmpeg later)
        yuvFile.write(data->GetYBuffer(), width * height);
        yuvFile.write(data->GetUBuffer(), (width/2) * (height/2));
        yuvFile.write(data->GetVBuffer(), (width/2) * (height/2));
    }
};

// Enable raw recording
auto recCtl = m_meetingService->GetMeetingRecordingController();
recCtl->StartRawRecording();

// Subscribe
GetAudioRawdataHelper()->subscribe(new AudioRawDataDelegate());
GetRawdataRendererHelper()->subscribe(userId, RAW_DATA_TYPE_VIDEO, new VideoRawDataDelegate());
```

**Playing/Converting Raw Files:**
```bash
# Play raw YUV video (adjust dimensions to match output)
ffplay -video_size 640x360 -pixel_format yuv420p -f rawvideo video.yuv

# Convert YUV to MP4
ffmpeg -video_size 640x360 -pixel_format yuv420p -f rawvideo -i video.yuv -c:v libx264 output.mp4

# Play raw PCM audio
ffplay -f s16le -ar 32000 -ac 1 audio.pcm

# Combine video + audio
ffmpeg -video_size 640x360 -pixel_format yuv420p -f rawvideo -i video.yuv \
       -f s16le -ar 32000 -ac 1 -i audio.pcm \
       -c:v libx264 -c:a aac -shortest output.mp4
```

### Windows

```cpp
// Same API as Linux
// Subscribe to raw data after joining meeting
auto* pRawDataHelper = GetAudioRawdataHelper();
pRawDataHelper->subscribe(new AudioRawDataDelegate());

auto* pVideoHelper = GetRawdataRendererHelper();
pVideoHelper->setRawDataResolution(ZoomSDKResolution_720P);
pVideoHelper->subscribe(userId, RAW_DATA_TYPE_VIDEO, new VideoRawDataDelegate());
```

### macOS

```swift
// Get raw data controller
let rawDataCtrl = ZoomSDK.shared().getRawDataController()

// Subscribe to audio
rawDataCtrl?.subscribeAudioRawData { audioData in
    // Process PCM audio
    let buffer = audioData.getBuffer()
    let length = audioData.getBufferLen()
}

// Subscribe to video
rawDataCtrl?.subscribeVideoRawData(forUser: userId) { videoData in
    // Process YUV frames
    let width = videoData.getStreamWidth()
    let height = videoData.getStreamHeight()
}
```

## Mobile Platforms (Light)

### iOS

Raw data access on iOS is more limited than desktop:

```swift
// Video raw data via ZoomVideoSDKVideoCanvas
let canvas = ZoomVideoSDKVideoCanvas()
canvas.delegate = self

// Implement delegate
func onRawDataFrameReceived(_ pixelBuffer: CVPixelBuffer) {
    // Process video frame
    // Note: Performance-intensive on mobile
}
```

**Limitations:**
- Higher battery consumption
- May impact app performance
- Not recommended for long recordings

### Android

```kotlin
// Video raw data via ZoomVideoSDKVideoCanvas
val canvas = ZoomVideoSDKVideoCanvas(context)
canvas.setDelegate(object : ZoomVideoSDKRawDataPipeDelegate {
    override fun onRawDataFrameReceived(rawData: ZoomVideoSDKVideoRawData) {
        // Process YUV frame
        // Note: Performance-intensive on mobile
    }
})
```

**Limitations:**
- Same as iOS - battery and performance concerns
- Consider cloud recording instead for mobile apps

## Web Platform

There is no native SDK support for raw recording on Web. For browser-based recording:

1. Use 3rd party browser recording solutions
2. **Important**: Call the recording API to trigger the "This meeting is being recorded" notification for compliance

## Common Use Cases

- Meeting bots for transcription
- Custom recording pipelines
- AI/ML processing (sentiment analysis, summarization)
- Media archival solutions

## Detailed Platform Guides

- **[Video SDK Linux Guide](../../video-sdk/linux/linux.md)** - Complete C++ implementation for headless bots
- **[Meeting SDK Linux Guide](../../meeting-sdk/linux/linux.md)** - Meeting SDK raw data capture

## Resources

- **Meeting SDK docs**: https://developers.zoom.us/docs/meeting-sdk/
- **Video SDK docs**: https://developers.zoom.us/docs/video-sdk/
````

</details>
