# Zoom会議SDK(Linux)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/linux/linux.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/linux/linux.md`

# Zoom会議SDK(Linux)

Zoom会議機能をLinuxアプリケーションに埋め込むことで、ヘッドレスミーティングボットとサーバーサイドの統合が可能になります。

## 前提条件

- ミーティングSDK認証情報(クライアントID&シークレット)でZoomアプリ
- Docker(推奨)またはLinux環境(Ubuntu 22+、CentOS 8/9)
- C++開発ツールチェーン(cmake, gcc, g++)
- GLib 2.0、libcurl、pthread の

> **認証のヘルプが必要ですか?** JWTトークン生成の [zoom-oauth](../../oauth/SKILL.ja.md) スキルを参照してください。

## 概要

Linux SDK は、以下に設計された **C++ネイティブSDK** です。
- **ヘッドレスミーティングボット** - UIなしで会議に参加
- **未加工媒体のアクセス** - オーディオ/ビデオストリームのキャプチャ/送信
- **サーバー側オートメーション** - Scalable ミーティングの統合

## 最初の手順

### 1. Linux SDKのダウンロード

からダウンロード [Zoomマーケットプレイス](https://marketplace.zoom.us/) :
- エキストラ `zoom-meeting-sdk-linux_x86_64-{version}.tar`

### 2. セットアッププロジェクト構造

``````text
your-project/
  demo/
    ヘッダーの読み込み/h/ # SDK ヘッダ
    lib/zoom_meeting_sdk/
      libmeetingsdk.so
      libmeetingsdk.so.1 # シンリンク
      qt_libs/
      json/translations.json
    meeting_sdk_demo.cpp
    CMakeLists.txt
    config.txt
``````

SDK ファイルのコピー:
``````text
cp -r h/* demo/include/h/
cp lib*.so demo/lib/zoom_meeting_sdk/
cp -r qt_libs demo/lib/zoom_meeting_sdk/
cp translation.json demo/lib/zoom_meeting_sdk/json/

# 必要なシンリンクを作成する
cd demo/lib/zoom_meeting_sdk/
ln -s libmeetingsdk.so libmeetingsdk.so.1
``````

### 3. 認証情報の設定

作成する `config.txt` :
``````text
meeting_number: "1234567890"
トークン: " YOUR_JWT_TOKEN"
meeting_password : "password123" の文字
recording_token: ""
GetVideoRawData: "true" の使い方
GetAudioRawData: "true" の使い方
SendVideoRawData: "false" をリクエストする
SendAudioRawData: "false" をリクエストする
``````

### 4. ビルド & 実行

``````text
cd demo
cmake -B build
cd build
make
cd ../bin
./meetingSDKDemo
``````

## コアワークフロー

``````text
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│ InitSDK │ ─ │ AuthSDK │ ─── │ │ 参加方法 │ ─ │ ─ ─ │ ─ │ │
│ │ │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
                         │                   │
                         ▼                   ▼
                   OnAuthComplete ディレクティブ
                     コールバックコールバック
``````

## コード例

### 1. SDKの初期化

``````text
#include "zoom_sdk.h"

USING_ZOOM_SDK_NAMESPACE

void InitMeetingSDK() {
    SDKError err(SDKERR_SUCCESS);
    InitParam initParam;

    initParam.strWebDomain = "https://zoom.us";
    initParam.strSupportUrl = "https://zoom.us";
    initParam.emLanguageID = LANGUAGE_English;
    initParam.enableLogByDefault = true;
    initParam.enableGenerateDump = true;

    err = InitSDK(initParam);
    if (err != SDKERR_SUCCESS) {
        std::cerr << "Init meetingSdk:error" << std::endl;
    }
}
``````

### 2. JWT で認証

``````text
#include "auth_service_interface.h"

IAuthService* m_pAuthService;

void OnAuthenticationComplete() {
    JoinMeeting();  // 成功のauthに呼ばれる
}

void AuthMeetingSDK() {
    CreateAuthService(&m_pAuthService);
    
    m_pAuthService->SetEvent(
        new AuthServiceEventListener(&OnAuthenticationComplete)
    );
    
    AuthContext param;
    param.jwt_token = token.c_str();  // JWTトークン
    m_pAuthService->SDKAuth(param);
}
``````

### 3. 会議に参加する

``````text
#include "meeting_service_interface.h"

IMeetingService* m_pMeetingService;
ISettingService* m_pSettingService;

void JoinMeeting() {
    CreateMeetingService(&m_pMeetingService);
    CreateSettingService(&m_pSettingService);
    
    // イベントリスナーの設定
    m_pMeetingService->SetEvent(
        new MeetingServiceEventListener(&onMeetingJoined, &onMeetingEnds, &onInMeeting)
    );
    
    // 参加パラメータの準備
    JoinParam joinParam;
    joinParam.userType = SDK_UT_WITHOUT_LOGIN;
    
    JoinParam4WithoutLogin& params = joinParam.param.withoutloginuserJoin;
    params.meetingNumber = std::stoull(meeting_number);
    params.userName = "BotUser";
    params.psw = meeting_password.c_str();
    params.isVideoOff = false;
    params.isAudioOff = false;
    
    m_pMeetingService->Join(joinParam);
}
``````

### 4. 未加工ビデオに加入

``````text
#include "rawdata/rawdata_renderer_interface.h"
#include "rawdata/zoom_rawdata_api.h"

class ZoomSDKRenderer : public IZoomSDKRendererDelegate {
public:
    void onRawDataFrameReceived(YUVRawDataI420* data) override {
        // YUV420(I420)フォーマット - 連続した平面データ(ストラディドなし)
        int width = data->GetStreamWidth();
        int height = data->GetStreamHeight();
        
        // Y平面:幅*高さバイト
        outputFile.write(data->GetYBuffer(), width * height);
        // U平面:(幅/2) * (高さ/2)バイト
        outputFile.write(data->GetUBuffer(), (width / 2) * (height / 2));
        // V平面:(幅/2) * (高さ/2)バイト
        outputFile.write(data->GetVBuffer(), (width / 2) * (height / 2));
    }
    
    void onRawDataStatusChanged(RawDataStatus status) override {}
    void onRendererBeDestroyed() override {}
};

// 入会後、登録
IZoomSDKRenderer* videoHelper;
ZoomSDKRenderer* videoSource = new ZoomSDKRenderer();

createRenderer(&videoHelper, videoSource);
videoHelper->setRawDataResolution(ZoomSDKResolution_720P);
videoHelper->subscribe(userID, RAW_DATA_TYPE_VIDEO);
``````

### 5. 生の音声を購読して下さい

``````text
#include "rawdata/rawdata_audio_helper_interface.h"

class ZoomSDKAudioRawData : public IZoomSDKAudioRawDataDelegate {
public:
    void onMixedAudioRawDataReceived(AudioRawData* data) override {
        // PCM の音声処理(参加者全員が混在)
        pcmFile.write((char*)data->GetBuffer(), data->GetBufferLen());
    }
    
    void onOneWayAudioRawDataReceived(AudioRawData* data, uint32_t node_id) override {
        // 特定の参加者から音声を処理する
    }
};

// 入会後、登録
IZoomSDKAudioRawDataHelper* audioHelper = GetAudioRawdataHelper();
audioHelper->subscribe(new ZoomSDKAudioRawData());
``````

### 6. GLibの本管

``````text
#include <glib.h>

GMainLoop* loop;

gboolean timeout_callback(gpointer data) {
    return TRUE;  // 稼働し続ける
}

int main(int argc, char* argv[]) {
    InitMeetingSDK();
    AuthMeetingSDK();
    
    loop = g_main_loop_new(NULL, FALSE);
    g_timeout_add(1000, timeout_callback, loop);
    g_main_loop_run(loop);
    
    return 0;
}
``````

## 利用可能な例

| 例 | 説明 |
|---------|-------------|
| **SkeletonExample** | 参加最小限ミーティング - ここから開始 |
| **GetRawVideoAndAudioExample** | 生のオーディオ/ビデオストリームを購読 |
| **GetRawVideoAndAudioAPIExample** | API ベースの生データアクセス |
| **SendRawVideoAndAudioExample** | バーチャルカメラ/マイクとしてカスタムビデオ/オーディオを送信 |
| **ChatExample** | チャット機能の浸透 |
| **BreakoutExample** | ブレイクアウトルーム管理 |
| **AllInOneExample** | すべての機能を備えた完全なデモ |
| **SendRawVideoAndAudioWithRTMSExample** | RTMS の統合を用いる未加工データ |

## 詳細な参照

### 高レベルガイド
- [concepts/high-level-scenarios.md](concepts/high-level-scenarios.md) - 生産ボットアーキテクチャ(翻訳、録音、AIアシスタント)
- [ミーティング・スドク・ボット.md](meeting-sdk-bot.md) - 再試行ロジックで弾力性のあるボットパターン

### プラットフォームガイド
- [references/linux-reference.md](references/linux-reference.md) - 依存関係、ドッカーのセットアップ、トラブルシューティング

### 認証
- [../references/authorization.md](../references/authorization.md) - SDK JWT 生成
- [../references/bot-authentication.md](../references/bot-authentication.md) - ボットトークンタイプ(ZAK、OBF、JWT)

### 仕様
- [../references/breakout-rooms.md](../references/breakout-rooms.md) - プログラマティックブレイクアウトルーム管理
- [../references/ai-companion.md](../references/ai-companion.md) - AIコンパニオン制御

## サンプルリポジトリ

| リポジトリ | 説明 |
|------------|-------------|
| [meetingsdk-headless-linux-sample](https://github.com/zoom/meetingsdk-headless-linux-sample) | Docker の公式ヘッドレスボット |
| [meetingsdk-linux-raw-recording-sample](https://github.com/zoom/meetingsdk-linux-raw-recording-sample) | 生のオーディオ/ビデオアクセス |

## 未加工ビデオ/オーディオファイル再生

未加工 YUV/PCM ファイルにはヘッダがないので、明示的にフォーマットを指定する必要があります。

### 未加工 YUV のビデオをすること
``````text
ffplay -video_size 640x360 -pixel_format yuv420p -f rawvideo video.yuv
``````

### YUVをMP4に変換する
``````text
ffmpeg -video_size 640x360 -pixel_format yuv420p -f rawvideo -i video.yuv -c:v libx264 output.mp4
``````

### 未加工PCMの可聴周波演劇
``````text
ffplay -f s16le -ar 32000 -ac 1 audio.pcm
``````

### PCMをWAVに変換する
``````text
ffmpeg -f s16le -ar 32000 -ac 1 -i audio.pcm output.wav
``````

### ビデオを結合して下さい+可聴周波
``````text
ffmpeg -video_size 640x360 -pixel_format yuv420p -f rawvideo -i video.yuv \
       -f s16le -ar 32000 -ac 1 -i audio.pcm \
       -c:v libx264 -c:a aac -shortest output.mp4
``````

**主旗:**
| フラッグシップ | 説明 |
|------|-------------|
| `-video_size WxH` | フレーム寸法(出力ファイル名をチェック) |
| `-pixel_format yuv420p` | I420/YUV420平面フォーマット |
| `-f rawvideo` | 未加工ビデオ入力(容器無し) |
| `-f s16le` | 署名 16ビットの小さなエンドウ豆PCM |
| `-ar 32000` | サンプルレート(Zoomは32kHz) |
| `-ac 1` | Mono (ステレオ用 `-ac 2` を使用) |

## コンパイルのヒント

> **注意:** : 一般的なパターンは、SDKバージョンにより特定のメソッド/タイプが異なる場合があります。

### イベントリスナーインターフェイス
SDK イベントリスナーインターフェイス( `IMeetingServiceEvent` , `IMeetingParticipantsCtrlEvent` など)は **多くの純粋なバーチャル メソッド** です。空のボディでも、全てを実装しなければなりません。また、「抽象的なクラスタイプの無効な新しい表現」エラーが発生します。リストのSDKヘッダーは必ずご確認ください。

### 注文の問題を含める
SDK ヘッダーには、独自の依存関係は含まれていません。未定義の型エラー(`AudioType`や`time_t`)に遭遇した場合は、次のようにしてください。
- 標準ライブラリの追加には、SDK ヘッダーの前の ( `&lt;ctime>` , `&lt;cstdint>` ) が含まれます。
- 関連するSDKヘッダーを含む依存性順
- ヘッダーが欠落したタイプを定義するチェック

### 方法 シグネチャー・ミスマッチ
参照サンプルはメソッド名を古いものとして指定できます。実際のSDKヘッダーファイルに対して常に検証します。それらは正規のソースです。

## 認証要件 (2026 更新)

> **重要** : 開始 **2026年3月2日** 、アカウントの外部にミーティングに参加するアプリは承認されなければなりません。

以下のいずれかを使用する:
- **App Privilegeトークン(OBF)** - ボット( `app_privilege_token` JoinParam で)推奨
- **ZAKトークン** - Zoomアクセスキー ( `userZAK` JoinParam で)
- **Behalfトークン** - 特定のユースケース( `onBehalfToken` JoinParam で)

## 参考資料

- **公式ドキュメント**: https://developers.zoom.us/docs/meeting-sdk/linux/
- **API リファレンス**: https://marketplacefront.zoom.us/sdk/meeting/linux/index.html
- **開発者フォーラム**: https://devforum.zoom.us/
- **SDKのダウンロード**: https://marketplace.zoom.us/

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Meeting SDK (Linux)

Embed Zoom meeting capabilities into Linux applications for headless meeting bots and server-side integrations.

## Prerequisites

- Zoom app with Meeting SDK credentials (Client ID & Secret)
- Docker (recommended) or Linux environment (Ubuntu 22+, CentOS 8/9)
- C++ development toolchain (cmake, gcc, g++)
- GLib 2.0, libcurl, pthread

> **Need help with authentication?** See the **[zoom-oauth](../../oauth/SKILL.md)** skill for JWT token generation.

## Overview

The Linux SDK is a **C++ native SDK** designed for:
- **Headless meeting bots** - Join meetings without UI
- **Raw media access** - Capture/send audio/video streams
- **Server-side automation** - Scalable meeting integrations

## Quick Start

### 1. Download Linux SDK

Download from [Zoom Marketplace](https://marketplace.zoom.us/):
- Extract `zoom-meeting-sdk-linux_x86_64-{version}.tar`

### 2. Setup Project Structure

```
your-project/
  demo/
    include/h/          # SDK headers
    lib/zoom_meeting_sdk/
      libmeetingsdk.so
      libmeetingsdk.so.1  # symlink
      qt_libs/
      json/translations.json
    meeting_sdk_demo.cpp
    CMakeLists.txt
    config.txt
```

Copy SDK files:
```bash
cp -r h/* demo/include/h/
cp lib*.so demo/lib/zoom_meeting_sdk/
cp -r qt_libs demo/lib/zoom_meeting_sdk/
cp translation.json demo/lib/zoom_meeting_sdk/json/

# Create required symlink
cd demo/lib/zoom_meeting_sdk/
ln -s libmeetingsdk.so libmeetingsdk.so.1
```

### 3. Configure Credentials

Create `config.txt`:
```
meeting_number: "1234567890"
token: "YOUR_JWT_TOKEN"
meeting_password: "password123"
recording_token: ""
GetVideoRawData: "true"
GetAudioRawData: "true"
SendVideoRawData: "false"
SendAudioRawData: "false"
```

### 4. Build & Run

```bash
cd demo
cmake -B build
cd build
make
cd ../bin
./meetingSDKDemo
```

## Core Workflow

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  InitSDK    │───►│  AuthSDK    │───►│ JoinMeeting │───►│ Raw Data    │
│             │    │  (JWT)      │    │             │    │ Subscribe   │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
                         │                   │
                         ▼                   ▼
                   OnAuthComplete      onInMeeting
                     callback           callback
```

## Code Examples

### 1. Initialize SDK

```cpp
#include "zoom_sdk.h"

USING_ZOOM_SDK_NAMESPACE

void InitMeetingSDK() {
    SDKError err(SDKERR_SUCCESS);
    InitParam initParam;

    initParam.strWebDomain = "https://zoom.us";
    initParam.strSupportUrl = "https://zoom.us";
    initParam.emLanguageID = LANGUAGE_English;
    initParam.enableLogByDefault = true;
    initParam.enableGenerateDump = true;

    err = InitSDK(initParam);
    if (err != SDKERR_SUCCESS) {
        std::cerr << "Init meetingSdk:error" << std::endl;
    }
}
```

### 2. Authenticate with JWT

```cpp
#include "auth_service_interface.h"

IAuthService* m_pAuthService;

void OnAuthenticationComplete() {
    JoinMeeting();  // Called on successful auth
}

void AuthMeetingSDK() {
    CreateAuthService(&m_pAuthService);
    
    m_pAuthService->SetEvent(
        new AuthServiceEventListener(&OnAuthenticationComplete)
    );
    
    AuthContext param;
    param.jwt_token = token.c_str();  // Your JWT token
    m_pAuthService->SDKAuth(param);
}
```

### 3. Join Meeting

```cpp
#include "meeting_service_interface.h"

IMeetingService* m_pMeetingService;
ISettingService* m_pSettingService;

void JoinMeeting() {
    CreateMeetingService(&m_pMeetingService);
    CreateSettingService(&m_pSettingService);
    
    // Set event listeners
    m_pMeetingService->SetEvent(
        new MeetingServiceEventListener(&onMeetingJoined, &onMeetingEnds, &onInMeeting)
    );
    
    // Prepare join parameters
    JoinParam joinParam;
    joinParam.userType = SDK_UT_WITHOUT_LOGIN;
    
    JoinParam4WithoutLogin& params = joinParam.param.withoutloginuserJoin;
    params.meetingNumber = std::stoull(meeting_number);
    params.userName = "BotUser";
    params.psw = meeting_password.c_str();
    params.isVideoOff = false;
    params.isAudioOff = false;
    
    m_pMeetingService->Join(joinParam);
}
```

### 4. Subscribe to Raw Video

```cpp
#include "rawdata/rawdata_renderer_interface.h"
#include "rawdata/zoom_rawdata_api.h"

class ZoomSDKRenderer : public IZoomSDKRendererDelegate {
public:
    void onRawDataFrameReceived(YUVRawDataI420* data) override {
        // YUV420 (I420) format - contiguous planar data (no strides)
        int width = data->GetStreamWidth();
        int height = data->GetStreamHeight();
        
        // Y plane: width * height bytes
        outputFile.write(data->GetYBuffer(), width * height);
        // U plane: (width/2) * (height/2) bytes
        outputFile.write(data->GetUBuffer(), (width / 2) * (height / 2));
        // V plane: (width/2) * (height/2) bytes
        outputFile.write(data->GetVBuffer(), (width / 2) * (height / 2));
    }
    
    void onRawDataStatusChanged(RawDataStatus status) override {}
    void onRendererBeDestroyed() override {}
};

// Subscribe after joining
IZoomSDKRenderer* videoHelper;
ZoomSDKRenderer* videoSource = new ZoomSDKRenderer();

createRenderer(&videoHelper, videoSource);
videoHelper->setRawDataResolution(ZoomSDKResolution_720P);
videoHelper->subscribe(userID, RAW_DATA_TYPE_VIDEO);
```

### 5. Subscribe to Raw Audio

```cpp
#include "rawdata/rawdata_audio_helper_interface.h"

class ZoomSDKAudioRawData : public IZoomSDKAudioRawDataDelegate {
public:
    void onMixedAudioRawDataReceived(AudioRawData* data) override {
        // Process PCM audio (mixed from all participants)
        pcmFile.write((char*)data->GetBuffer(), data->GetBufferLen());
    }
    
    void onOneWayAudioRawDataReceived(AudioRawData* data, uint32_t node_id) override {
        // Process audio from specific participant
    }
};

// Subscribe after joining
IZoomSDKAudioRawDataHelper* audioHelper = GetAudioRawdataHelper();
audioHelper->subscribe(new ZoomSDKAudioRawData());
```

### 6. GLib Main Loop

```cpp
#include <glib.h>

GMainLoop* loop;

gboolean timeout_callback(gpointer data) {
    return TRUE;  // Keep running
}

int main(int argc, char* argv[]) {
    InitMeetingSDK();
    AuthMeetingSDK();
    
    loop = g_main_loop_new(NULL, FALSE);
    g_timeout_add(1000, timeout_callback, loop);
    g_main_loop_run(loop);
    
    return 0;
}
```

## Available Examples

| Example | Description |
|---------|-------------|
| **SkeletonExample** | Minimal join meeting - start here |
| **GetRawVideoAndAudioExample** | Subscribe to raw audio/video streams |
| **GetRawVideoAndAudioAPIExample** | API-based raw data access |
| **SendRawVideoAndAudioExample** | Send custom video/audio as virtual camera/mic |
| **ChatExample** | In-meeting chat functionality |
| **BreakoutExample** | Breakout room management |
| **AllInOneExample** | Complete demo with all features |
| **SendRawVideoAndAudioWithRTMSExample** | Raw data with RTMS integration |

## Detailed References

### High-Level Guides
- **[concepts/high-level-scenarios.md](concepts/high-level-scenarios.md)** - Production bot architectures (transcription, recording, AI assistant)
- **[meeting-sdk-bot.md](meeting-sdk-bot.md)** - Resilient bot pattern with retry logic

### Platform Guide
- **[references/linux-reference.md](references/linux-reference.md)** - Dependencies, Docker setup, troubleshooting

### Authentication
- **[../references/authorization.md](../references/authorization.md)** - SDK JWT generation
- **[../references/bot-authentication.md](../references/bot-authentication.md)** - Bot token types (ZAK, OBF, JWT)

### Features
- **[../references/breakout-rooms.md](../references/breakout-rooms.md)** - Programmatic breakout room management
- **[../references/ai-companion.md](../references/ai-companion.md)** - AI Companion controls

## Sample Repositories

| Repository | Description |
|------------|-------------|
| [meetingsdk-headless-linux-sample](https://github.com/zoom/meetingsdk-headless-linux-sample) | Official headless bot with Docker |
| [meetingsdk-linux-raw-recording-sample](https://github.com/zoom/meetingsdk-linux-raw-recording-sample) | Raw audio/video access |

## Playing Raw Video/Audio Files

Raw YUV/PCM files have no headers - you must specify format explicitly.

### Play Raw YUV Video
```bash
ffplay -video_size 640x360 -pixel_format yuv420p -f rawvideo video.yuv
```

### Convert YUV to MP4
```bash
ffmpeg -video_size 640x360 -pixel_format yuv420p -f rawvideo -i video.yuv -c:v libx264 output.mp4
```

### Play Raw PCM Audio
```bash
ffplay -f s16le -ar 32000 -ac 1 audio.pcm
```

### Convert PCM to WAV
```bash
ffmpeg -f s16le -ar 32000 -ac 1 -i audio.pcm output.wav
```

### Combine Video + Audio
```bash
ffmpeg -video_size 640x360 -pixel_format yuv420p -f rawvideo -i video.yuv \
       -f s16le -ar 32000 -ac 1 -i audio.pcm \
       -c:v libx264 -c:a aac -shortest output.mp4
```

**Key flags:**
| Flag | Description |
|------|-------------|
| `-video_size WxH` | Frame dimensions (check output filename) |
| `-pixel_format yuv420p` | I420/YUV420 planar format |
| `-f rawvideo` | Raw video input (no container) |
| `-f s16le` | Signed 16-bit little-endian PCM |
| `-ar 32000` | Sample rate (Zoom uses 32kHz) |
| `-ac 1` | Mono (use `-ac 2` for stereo) |

## Compilation Tips

> **Note**: These are general patterns - specific methods/types may vary by SDK version.

### Event Listener Interfaces
SDK event listener interfaces (`IMeetingServiceEvent`, `IMeetingParticipantsCtrlEvent`, etc.) have **many pure virtual methods**. You must implement ALL of them, even with empty bodies, or you'll get "invalid new-expression of abstract class type" errors. Always check the SDK headers for the complete list.

### Include Order Issues
Some SDK headers don't include their own dependencies. If you encounter undefined type errors (like `AudioType` or `time_t`), try:
- Adding standard library includes (`<ctime>`, `<cstdint>`) before SDK headers
- Including related SDK headers in dependency order
- Checking which header defines the missing type

### Method Signature Mismatches
Reference samples may have outdated method names. Always verify against the actual SDK header files - they are the authoritative source.

## Authentication Requirements (2026 Update)

> **Important**: Beginning **March 2, 2026**, apps joining meetings outside their account must be authorized.

Use one of:
- **App Privilege Token (OBF)** - Recommended for bots (`app_privilege_token` in JoinParam)
- **ZAK Token** - Zoom Access Key (`userZAK` in JoinParam)
- **On Behalf Token** - For specific use cases (`onBehalfToken` in JoinParam)

## Resources

- **Official docs**: https://developers.zoom.us/docs/meeting-sdk/linux/
- **API Reference**: https://marketplacefront.zoom.us/sdk/meeting/linux/index.html
- **Developer forum**: https://devforum.zoom.us/
- **SDK download**: https://marketplace.zoom.us/
````

</details>
