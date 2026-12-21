# 公式サンプルアプリケーション

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/windows/references/samples.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/windows/references/samples.md`

# 公式サンプルアプリケーション

ZoomビデオSDK Windowsのサンプル塗布のための参照ガイド。

**オフィシャルリポジトリ**: https://github.com/zoom/videosdk-windows-rawdata-sample

---

## サンプル概要

| 仕様 | 説明 | 主な機能 |
|--------|-------------|--------------|
| **VSDK_SkeletonDemo** | 最小限のセッションに参加 | 簡単な出発点 |
| **VSDK_getRawVideo** | 生のビデオをキャプチャ | YUV420フレーム抽出 |
| **VSDK_getRawAudio** | 生のオーディオをキャプチャ | PCMオーディオ抽出 |
| **VSDK_getRawShare** | キャプチャ画面共有 | コンテンツキャプチャを共有する |
| **VSDK_sendRawVideo** | カスタムビデオを送信 | バーチャル カメラの注入 |
| **VSDK_sendRawAudio** | カスタムオーディオを送信 | バーチャルマイクの注入 |
| **VSDK_sendRawShare** | カスタムシェアを送る | カスタムスクリーン共有ソース |
| **VSDK_CloudRecording** | クラウド録画 | クラウド録画の開始/停止 |
| **VSDK_CommandChannel** | カスタムメッセージング | 送信/受信カスタムコマンド |
| **VSDK_CallIn** | PSTNダイヤルイン | 電話ダイヤルインサポート |
| **VSDK_Callout** | PSTNダイヤルアウト | 電話ダイヤルアウトサポート |
| **VSDK_ServiceQuality** | ネットワーク統計 | 品質管理の監視 |
| **VSDK_TranscriptionAndTranslation** | ライブトランスクリプション | リアルタイムキャプション |
| **VSDK_MultiStreamVideo** | 複数のビデオストリーム | マルチカメラ対応 |
| **VSDK_PreviewCameraAndMicrophone** | デバイスプレビュー | プレジョイントデバイステスト |
| **VSDK_Share2ndCameraAsMultiCam** | 二次カメラ | マルチカメラ共有 |
| **VSDK_Share2ndCameraAsShareScreenDemo** | シェアカメラ | カメラコンテンツ共有 |
| **VSDK_ShareScreenPreprocessorDemo** | プレプロセスの共有 | カスタムシェア処理 |
| **VSDK_RTMSDemo** | リアルタイムメッセージング | RTMS の統合 |
| **VSDK_DuilibDemo2** | UI のフルデモ | GUIアプリケーションを完全完了 |

---

## おすすめ学習パス

### 1. ここから開始: VSDK_SkeletonDemo

セッションに参加する最小限のコード。 デモ:
- SDKの初期化
- JWT認証
- セッション参加/リーブ
- Windows メッセージ ループ
- 基本的な委任の実装

**学習する主なパターン:**
``````text
// 1. SDKの作成
IZoomVideoSDK* sdk = CreateZoomVideoSDKObj();

// 2. 初期化
ZoomVideoSDKInitParams params;
params.domain = L"https://zoom.us";
sdk->initialize(params);

// 3. デリゲートを追加
sdk->addListener(myDelegate);

// 4. セッションに参加する
ZoomVideoSDKSessionContext ctx;
ctx.sessionName = L"session";
ctx.token = L"jwt";
ctx.audioOption.connect = false;
sdk->joinSession(ctx);

// 5. メッセージループ(CRITICAL)
while (running) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    Sleep(10);
}
``````

### 2. ビデオキャプチャ: VSDK_getRawVideo

生YUV420ビデオフレームをキャプチャします。 デモ:
- `IZoomVideoSDKRawDataPipeDelegate` 導入事例
- `onRawDataFrameReceived()`コールバック
- YUV バッファ抽出(Y、U、V 平面)
- 決断および回転処理

**主パターン:**
``````text
class VideoCapture : public IZoomVideoSDKRawDataPipeDelegate {
    void onRawDataFrameReceived(YUVRawDataI420* data) override {
        int width = data->GetStreamWidth();
        int height = data->GetStreamHeight();
        char* yBuffer = data->GetYBuffer();
        char* uBuffer = data->GetUBuffer();
        char* vBuffer = data->GetVBuffer();
        // プロセスフレーム...
    }
};

// 会員規約
IZoomVideoSDKRawDataPipe* pipe = user->GetVideoPipe();
pipe->subscribe(ZoomVideoSDKResolution_720P, videoCapture);
``````

### 3. オーディオキャプチャ: VSDK_getRawAudio

生のPCMオーディオをキャプチャします。 デモストレート:
- 混合オーディオ(参加者全員)
- ユーザの音声分離
- 音声形式(サンプルレート、チャンネル)

**主パターン:**
``````text
void onMixedAudioRawDataReceived(AudioRawData* data) override {
    char* buffer = data->GetBuffer();
    int length = data->GetBufferLen();
    int sampleRate = data->GetSampleRate();  // 32000のHz
    int channels = data->GetChannelNum();     // 1 または 2
    // PCM の音声処理
}
``````

### 4. ビデオ注入: VSDK_sendRawVideo

バーチャルカメラとしてカスタムビデオを送信してください。 デモストレート:
- `IZoomVideoSDKVideoSource` 導入事例
- フレームの送信と `sendVideoFrame()`
- YUVフレーム作成
- フレーム率制御

### 5. 可聴周波注入: VSDK_sendRawAudio

仮想マイクとしてカスタムオーディオを送信します。 デモ:
- `IZoomVideoSDKVirtualAudioMic` 導入事例
- PCM の可聴周波送信
- サンプルレートマッチング

---

## サンプルカテゴリー

### 生データキャプチャ

| 仕様 | 入力 | 出力 |
|--------|-------|--------|
| VSDK_getRawVideo | リモートビデオ | YUV420フレーム |
| VSDK_getRawAudio | セッションオーディオ | PCMサンプル |
| VSDK_getRawShare | スクリーンシェア | YUV420フレーム |

### 未加工データ注入

| 仕様 | 入力 | 出力 |
|--------|-------|--------|
| VSDK_sendRawVideo | YUV420フレーム | バーチャルカメラ |
| VSDK_sendRawAudio | PCMサンプル | バーチャルマイク |
| VSDK_sendRawShare | YUV420フレーム | スクリーンシェア |

### コミュニケーション

| 仕様 | 機能 |
|--------|---------|
| VSDK_CommandChannel | カスタムコマンドメッセージング(60msgs/sec) |
| VSDK_CallIn | PSTN電話ダイヤルイン |
| VSDK_Callout | PSTN電話ダイヤルアウト |

### レコーディング&ストリーミング

| 仕様 | 機能 |
|--------|---------|
| VSDK_CloudRecording | Zoomクラウド録画 |
| VSDK_RTMSDemo | リアルタイムメッセージングサービス |

### 高度な機能

| 仕様 | 機能 |
|--------|---------|
| VSDK_ServiceQuality | ネットワーク品質統計 |
| VSDK_TranscriptionAndTranslation | ライブキャプション |
| VSDK_MultiStreamVideo | 複数のビデオストリーム |
| VSDK_PreviewCameraAndMicrophone | 参加前のデバイスプレビュー |
| VSDK_ShareScreenPreprocessorDemo | カスタムシェア処理 |

---

## 共通パターンサンプルを渡る

### 1. 初期化パターン

すべてのサンプルはこのパターンに従う:
``````text
// SDKの初期化
IZoomVideoSDK* sdk = CreateZoomVideoSDKObj();
ZoomVideoSDKInitParams params;
params.domain = L"https://zoom.us";
params.videoRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
sdk->initialize(params);
``````

### 2. 委任登録

参加前に必ず登録してください。
``````text
sdk->addListener(new MyDelegate());
sdk->joinSession(context);
``````

### 3. 可聴周波関係

参加時に音声をコールバックに接続します。
``````text
context.audioOption.connect = false;  // 設定に参加する

void onSessionJoin() override {
    sdk->getAudioHelper()->startAudio();  // 詳細はこちら
}
``````

### 4. メッセージループ

すべてのサンプルはメッセージ ループを含んでいます:
``````text
while (!g_exit) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    Sleep(10);
}
``````

---

## 建築サンプル

### 前提条件

1. ビジュアルスタジオ 2019年または2022年
2. Windows SDK 10.0.19041.0+
3. ZoomビデオSDK(マーケットプレイスからのダウンロード)

### ビルドステップ

1. ソリューションファイルを開く ( `.sln` )
2. x64 にプラットフォームを設定する
3. 設定を解放する
4. ビルドソリューション(Ctrl+Shift+B)
5. SDK DLL を出力ディレクトリにコピーする

### 設定

各サンプルは使用します `config.json` :
``````text
{
  "jwt": "your-jwt-token",
  "session_name": "test-session",
  "password": "",
  "user_name": "Bot"
}
``````

---

## 関連文書

- [SDK 建築パターン](../concepts/sdk-architecture-pattern.md) - ユニバーサルパターン
- [セッション参加パターン](../examples/session-join-pattern.md) - 参加コードの完全化
- [未加工ビデオ捕獲](../examples/raw-video-capture.md) - YUV キャプチャの詳細
- [API リファレンス](windows-reference.md) - メソッドの署名
- [委任方法](delegate-methods.md) - すべてのコールバック

---

## 外部リソース

- **GitHubリポジトリ**: https://github.com/zoom/videosdk-windows-rawdata-sample
- **公式ドキュメント**: https://developers.zoom.us/docs/video-sdk/windows/
- **API リファレンス**: https://marketplacefront.zoom.us/sdk/custom/windows/
- **開発者フォーラム**: https://devforum.zoom.us/

---

**おすすめ商品** : まずは `VSDK_SkeletonDemo` 基本的な流れを理解するために、それから移動します `VSDK_getRawVideo` または `VSDK_getRawAudio` お客様のニーズにお応えします。

---

<details>
<summary>原文を開く</summary>

````text
# Official Sample Applications

Reference guide for Zoom Video SDK Windows sample applications.

**Official Repository**: https://github.com/zoom/videosdk-windows-rawdata-sample

---

## Sample Overview

| Sample | Description | Key Features |
|--------|-------------|--------------|
| **VSDK_SkeletonDemo** | Minimal session join | Simplest starting point |
| **VSDK_getRawVideo** | Capture raw video | YUV420 frame extraction |
| **VSDK_getRawAudio** | Capture raw audio | PCM audio extraction |
| **VSDK_getRawShare** | Capture screen share | Share content capture |
| **VSDK_sendRawVideo** | Send custom video | Virtual camera injection |
| **VSDK_sendRawAudio** | Send custom audio | Virtual microphone injection |
| **VSDK_sendRawShare** | Send custom share | Custom screen share source |
| **VSDK_CloudRecording** | Cloud recording | Start/stop cloud recording |
| **VSDK_CommandChannel** | Custom messaging | Send/receive custom commands |
| **VSDK_CallIn** | PSTN dial-in | Phone dial-in support |
| **VSDK_Callout** | PSTN dial-out | Phone dial-out support |
| **VSDK_ServiceQuality** | Network statistics | Quality monitoring |
| **VSDK_TranscriptionAndTranslation** | Live transcription | Real-time captions |
| **VSDK_MultiStreamVideo** | Multiple video streams | Multi-camera support |
| **VSDK_PreviewCameraAndMicrophone** | Device preview | Pre-join device testing |
| **VSDK_Share2ndCameraAsMultiCam** | Secondary camera | Multi-camera sharing |
| **VSDK_Share2ndCameraAsShareScreenDemo** | Camera as share | Camera content sharing |
| **VSDK_ShareScreenPreprocessorDemo** | Share preprocessing | Custom share processing |
| **VSDK_RTMSDemo** | Real-time messaging | RTMS integration |
| **VSDK_DuilibDemo2** | Full UI demo | Complete GUI application |

---

## Recommended Learning Path

### 1. Start Here: VSDK_SkeletonDemo

Minimal code to join a session. Demonstrates:
- SDK initialization
- JWT authentication
- Session join/leave
- Windows message loop
- Basic delegate implementation

**Key patterns to learn:**
```cpp
// 1. Create SDK
IZoomVideoSDK* sdk = CreateZoomVideoSDKObj();

// 2. Initialize
ZoomVideoSDKInitParams params;
params.domain = L"https://zoom.us";
sdk->initialize(params);

// 3. Add delegate
sdk->addListener(myDelegate);

// 4. Join session
ZoomVideoSDKSessionContext ctx;
ctx.sessionName = L"session";
ctx.token = L"jwt";
ctx.audioOption.connect = false;
sdk->joinSession(ctx);

// 5. Message loop (CRITICAL)
while (running) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    Sleep(10);
}
```

### 2. Video Capture: VSDK_getRawVideo

Capture raw YUV420 video frames. Demonstrates:
- `IZoomVideoSDKRawDataPipeDelegate` implementation
- `onRawDataFrameReceived()` callback
- YUV buffer extraction (Y, U, V planes)
- Resolution and rotation handling

**Key patterns:**
```cpp
class VideoCapture : public IZoomVideoSDKRawDataPipeDelegate {
    void onRawDataFrameReceived(YUVRawDataI420* data) override {
        int width = data->GetStreamWidth();
        int height = data->GetStreamHeight();
        char* yBuffer = data->GetYBuffer();
        char* uBuffer = data->GetUBuffer();
        char* vBuffer = data->GetVBuffer();
        // Process frames...
    }
};

// Subscribe
IZoomVideoSDKRawDataPipe* pipe = user->GetVideoPipe();
pipe->subscribe(ZoomVideoSDKResolution_720P, videoCapture);
```

### 3. Audio Capture: VSDK_getRawAudio

Capture raw PCM audio. Demonstrates:
- Mixed audio (all participants)
- Per-user audio separation
- Audio format (sample rate, channels)

**Key patterns:**
```cpp
void onMixedAudioRawDataReceived(AudioRawData* data) override {
    char* buffer = data->GetBuffer();
    int length = data->GetBufferLen();
    int sampleRate = data->GetSampleRate();  // 32000 Hz
    int channels = data->GetChannelNum();     // 1 or 2
    // Process PCM audio...
}
```

### 4. Video Injection: VSDK_sendRawVideo

Send custom video as virtual camera. Demonstrates:
- `IZoomVideoSDKVideoSource` implementation
- Frame sending with `sendVideoFrame()`
- YUV frame creation
- Frame rate control

### 5. Audio Injection: VSDK_sendRawAudio

Send custom audio as virtual microphone. Demonstrates:
- `IZoomVideoSDKVirtualAudioMic` implementation
- PCM audio sending
- Sample rate matching

---

## Sample Categories

### Raw Data Capture

| Sample | Input | Output |
|--------|-------|--------|
| VSDK_getRawVideo | Remote video | YUV420 frames |
| VSDK_getRawAudio | Session audio | PCM samples |
| VSDK_getRawShare | Screen share | YUV420 frames |

### Raw Data Injection

| Sample | Input | Output |
|--------|-------|--------|
| VSDK_sendRawVideo | YUV420 frames | Virtual camera |
| VSDK_sendRawAudio | PCM samples | Virtual mic |
| VSDK_sendRawShare | YUV420 frames | Screen share |

### Communication

| Sample | Feature |
|--------|---------|
| VSDK_CommandChannel | Custom command messaging (60 msgs/sec) |
| VSDK_CallIn | PSTN phone dial-in |
| VSDK_Callout | PSTN phone dial-out |

### Recording & Streaming

| Sample | Feature |
|--------|---------|
| VSDK_CloudRecording | Zoom cloud recording |
| VSDK_RTMSDemo | Real-time messaging service |

### Advanced Features

| Sample | Feature |
|--------|---------|
| VSDK_ServiceQuality | Network quality statistics |
| VSDK_TranscriptionAndTranslation | Live captions |
| VSDK_MultiStreamVideo | Multiple video streams |
| VSDK_PreviewCameraAndMicrophone | Device preview before join |
| VSDK_ShareScreenPreprocessorDemo | Custom share processing |

---

## Common Patterns Across Samples

### 1. Initialization Pattern

All samples follow this pattern:
```cpp
// Initialize SDK
IZoomVideoSDK* sdk = CreateZoomVideoSDKObj();
ZoomVideoSDKInitParams params;
params.domain = L"https://zoom.us";
params.videoRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
sdk->initialize(params);
```

### 2. Delegate Registration

Always register before joining:
```cpp
sdk->addListener(new MyDelegate());
sdk->joinSession(context);
```

### 3. Audio Connection

Connect audio in callback, not during join:
```cpp
context.audioOption.connect = false;  // Join config

void onSessionJoin() override {
    sdk->getAudioHelper()->startAudio();  // Connect here
}
```

### 4. Message Loop

All samples include message loop:
```cpp
while (!g_exit) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    Sleep(10);
}
```

---

## Building Samples

### Prerequisites

1. Visual Studio 2019 or 2022
2. Windows SDK 10.0.19041.0+
3. Zoom Video SDK (download from Marketplace)

### Build Steps

1. Open solution file (`.sln`)
2. Set platform to x64
3. Set configuration to Release
4. Build solution (Ctrl+Shift+B)
5. Copy SDK DLLs to output directory

### Configuration

Each sample uses `config.json`:
```json
{
  "jwt": "your-jwt-token",
  "session_name": "test-session",
  "password": "",
  "user_name": "Bot"
}
```

---

## Related Documentation

- [SDK Architecture Pattern](../concepts/sdk-architecture-pattern.md) - Universal patterns
- [Session Join Pattern](../examples/session-join-pattern.md) - Complete join code
- [Raw Video Capture](../examples/raw-video-capture.md) - YUV capture details
- [API Reference](windows-reference.md) - Method signatures
- [Delegate Methods](delegate-methods.md) - All callbacks

---

## External Resources

- **GitHub Repository**: https://github.com/zoom/videosdk-windows-rawdata-sample
- **Official Documentation**: https://developers.zoom.us/docs/video-sdk/windows/
- **API Reference**: https://marketplacefront.zoom.us/sdk/custom/windows/
- **Developer Forum**: https://devforum.zoom.us/

---

**Recommendation**: Start with `VSDK_SkeletonDemo` to understand the basic flow, then move to `VSDK_getRawVideo` or `VSDK_getRawAudio` based on your needs.
````

</details>
