# 会議SDK - Linuxリファレンス

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/linux/references/linux-reference.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/linux/references/linux-reference.md`

# 会議SDK - Linuxリファレンス

依存関係、ドッカーのセットアップ、トラブルシューティングを含むLinux上でZoom会議SDKの完全な参照。

## システム要件

- **OS** : Ubuntu 22+, CentOS 8/9, Oracle Linux 8
- **建築設計**: x86_64
- **ツールの構築** : 摂氏 3.16+, gcc/g++ と C++11 サポート

## 依存関係

### Ubuntu 22/23 の

``````text
# 必須要素をビルドする
apt-get update
apt-get install -y build-essential cmake

# X11/XCB ライブラリ(SDK で必須)
apt-get install -y --no-install-recommends --no-install-suggests \
    libx11-xcb1 \
    libxcb-xfixes0 \
    libxcb-shape0 \
    libxcb-shm0 \
    libxcb-randr0 \
    libxcb-image0 \
    libxcb-keysyms1 \
    libxcb-xtest0

# オプションが推奨
apt-get install -y --no-install-recommends --no-install-suggests \
    libdbus-1-3 \
    libglib2.0-0 \
    libgbm1 \
    libxfixes3 \
    libgl1 \
    libdrm2 \
    libgssapi-krb5-2

# カールベースJWTのフェッチ用
apt-get install -y \
    libcurl4-openssl-dev \
    openssl \
    ca-certificates \
    pkg-config

# 音声サポート(PulseAudio)
apt-get install -y \
    libasound2 \
    libasound2-plugins \
    alsa \
    alsa-utils \
    alsa-oss \
    pulseaudio \
    pulseaudio-utils

# 任意:ビデオ処理のためのFFmpeg
apt-get install -y libavformat-dev libavfilter-dev libavdevice-dev ffmpeg

# SDL2 エラーが発生した場合
apt-get install -y libegl-mesa0 libsdl2-dev g++-multilib
``````

### セントス 8/9

``````text
# 必須要素をビルドする
sudo yum install cmake gcc gcc-c++

# 必要なリポジトリを有効にします(CentOS 9)
sudo dnf config-manager --set-enabled crb
sudo dnf install epel-release epel-next-release

# XCBライブラリ
sudo yum install \
    libxcb-devel \
    xcb-util-devel \
    xcb-util-image \
    xcb-util-keysyms

# OpenGL/Mesa(ランタイム用)
sudo yum install \
    mesa-libGL \
    mesa-libGL-devel \
    mesa-dri-drivers

# Curlサポート
sudo yum install -y openssl-devel libcurl-devel

# PulseAudio
sudo yum install -y pulseaudio pulseaudio-utils

# オプション: FFmpeg
sudo yum install -y libavformat-dev libavfilter-dev libavdevice-dev ffmpeg

# SDL2 エラーが発生した場合
sudo yum install -y SDL2-devel
``````

## CMakeLists.txt テンプレート

``````text
cmake_minimum_required(VERSION 3.16)

project(meetingSDKDemo CXX)
set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -std=c++11 -g -O0")
add_definitions(-std=c++11)
set(CMAKE_BUILD_TYPE Debug)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

set(CMAKE_ARCHIVE_OUTPUT_DIRECTORY ${CMAKE_SOURCE_DIR}/lib)
set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_SOURCE_DIR}/lib)
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_SOURCE_DIR}/bin)

find_package(PkgConfig REQUIRED)
find_package(ZLIB REQUIRED)

# GLib(メインループの必須)
pkg_check_modules(GLIB REQUIRED glib-2.0)
pkg_check_modules(GIO REQUIRED gio-2.0)

# ディレクトリーを含める
include_directories(${CMAKE_SOURCE_DIR}/include)
include_directories(${CMAKE_SOURCE_DIR}/include/h)
include_directories(${GLIB_INCLUDE_DIRS} ${GIO_INCLUDE_DIRS})

# 一般的なGLibパス
include_directories(/usr/include/glib-2.0/)
include_directories(/usr/include/glib-2.0/glib)
include_directories(/usr/lib/x86_64-linux-gnu/glib-2.0/include/)
include_directories(/usr/lib64/glib-2.0/include/)

# リンクディレクトリ
link_directories(${GLIB_LIBRARY_DIRS} ${GIO_LIBRARY_DIRS})
link_directories(${CMAKE_SOURCE_DIR}/lib/zoom_meeting_sdk)
link_directories(${CMAKE_SOURCE_DIR}/lib/zoom_meeting_sdk/qt_libs)
link_directories(${CMAKE_SOURCE_DIR}/lib/zoom_meeting_sdk/qt_libs/Qt/lib)

add_definitions(${GLIB_CFLAGS_OTHER} ${GIO_CFLAGS_OTHER})

# ソースファイル
add_executable(meetingSDKDemo 
    ${CMAKE_SOURCE_DIR}/meeting_sdk_demo.cpp
    ${CMAKE_SOURCE_DIR}/AuthServiceEventListener.cpp
    ${CMAKE_SOURCE_DIR}/MeetingServiceEventListener.cpp
    ${CMAKE_SOURCE_DIR}/MeetingReminderEventListener.cpp
    ${CMAKE_SOURCE_DIR}/MeetingParticipantsCtrlEventListener.cpp
    ${CMAKE_SOURCE_DIR}/MeetingRecordingCtrlEventListener.cpp
    # 生データハンドラ(必要に応じて)
    ${CMAKE_SOURCE_DIR}/ZoomSDKRenderer.cpp
    ${CMAKE_SOURCE_DIR}/ZoomSDKAudioRawData.cpp
    ${CMAKE_SOURCE_DIR}/ZoomSDKVideoSource.cpp
    ${CMAKE_SOURCE_DIR}/ZoomSDKVirtualAudioMicEvent.cpp
)

# リンクライブラリ
target_link_libraries(meetingSDKDemo ${GLIB_LIBRARIES} ${GIO_LIBRARIES})
target_link_libraries(meetingSDKDemo gcc_s gcc)
target_link_libraries(meetingSDKDemo meetingsdk)
target_link_libraries(meetingSDKDemo glib-2.0)
target_link_libraries(meetingSDKDemo curl)
target_link_libraries(meetingSDKDemo pthread)

# SDK のsymlinkを作成する
execute_process(COMMAND ln -sf libmeetingsdk.so libmeetingsdk.so.1
    WORKING_DIRECTORY ${CMAKE_SOURCE_DIR}/lib/zoom_meeting_sdk
)

# config を bin にコピーする
configure_file(${CMAKE_SOURCE_DIR}/config.txt ${CMAKE_SOURCE_DIR}/bin/config.txt COPYONLY)

# SDKファイルをbinにコピーする
file(COPY ${CMAKE_SOURCE_DIR}/lib/zoom_meeting_sdk/ DESTINATION ${CMAKE_SOURCE_DIR}/bin)
``````

## 設定ファイル

### config.txt フォーマット

``````text
meeting_number: "1234567890"
トークン: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
meeting_password : "abc123" の検索結果
recording_token: ""
onBehalfOf_Token: ""
GetVideoRawData: "true" の使い方
GetAudioRawData: "true" の使い方
SendVideoRawData: "false" をリクエストする
SendAudioRawData: "false" をリクエストする
``````

### config.json フォーマット(代替)

``````text
{
  "meeting_number": "1234567890",
  "token": "YOUR_JWT_TOKEN",
  "meeting_password": "abc123",
  "recording_token": "",
  "remote_url": "https://your-auth-endpoint.com",
  "useJWTTokenFromWebService": "false",
  "useRecordingTokenFromWebService": "false"
}
``````

## ドッカーセットアップ

### Dockerfile (Ubuntu) のファイル

``````text
FROM ubuntu:22.04

# 対話的なプロンプトを防止
ENV DEBIAN_FRONTEND=noninteractive

# 依存関係のインストール
RUN apt-get update && apt-get install -y \
    build-essential cmake \
    libx11-xcb1 libxcb-xfixes0 libxcb-shape0 libxcb-shm0 \
    libxcb-randr0 libxcb-image0 libxcb-keysyms1 libxcb-xtest0 \
    libdbus-1-3 libglib2.0-0 libgbm1 libxfixes3 libgl1 libdrm2 \
    libcurl4-openssl-dev openssl ca-certificates pkg-config \
    pulseaudio pulseaudio-utils \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# プロジェクトファイルをコピーする
COPY . .

# ビルド
RUN cd demo && cmake -B build && cd build && make

# セットアップオーディオの設定
RUN mkdir -p ~/.config && \
    echo "[General]" > ~/.config/zoomus.conf && \
    echo "system.audio.type=default" >> ~/.config/zoomus.conf

CMD ["./demo/bin/meetingSDKDemo"]
``````

### パルスアウディオセットアップ(Headless)

作成する `setup-pulseaudio.sh` :

``````text
#!/bin/bash

# スタートパルスアウディオデーモン
pulseaudio --start --exit-idle-time=-1

# 仮想スピーカーを作成する
pactl load-module module-null-sink sink_name=virtual_speaker sink_properties=device.description="Virtual_Speaker"

# 仮想マイクを作成する
pactl load-module module-null-sink sink_name=virtual_mic sink_properties=device.description="Virtual_Microphone"

# zoomus.conf を作成する
mkdir -p ~/.config
cat > ~/.config/zoomus.conf << EOF
[General]
system.audio.type=default
EOF

echo "PulseAudio configured for headless operation"
``````

### Docker Compose の使い方

``````text
version: '3.8'
services:
  meeting-bot:
    build: .
    environment:
      - PULSE_SERVER=unix:/run/user/1000/pulse/native
    volumes:
      - ./config.txt:/app/demo/bin/config.txt
      - /run/user/1000/pulse:/run/user/1000/pulse
    network_mode: host
``````

## イベントリスナー

### AuthServiceEventListener

``````text
// AuthServiceEventListener.h
#include "auth_service_interface.h"

class AuthServiceEventListener : public IAuthServiceEvent {
public:
    AuthServiceEventListener(void (*onComplete)()) 
        : onAuthComplete(onComplete) {}
    
    void onAuthenticationReturn(AuthResult ret) override {
        if (ret == AUTHRET_SUCCESS && onAuthComplete) {
            onAuthComplete();
        }
    }
    
    void onLoginReturnWithReason(LOGINSTATUS ret, IAccountInfo* info, LoginFailReason reason) override {}
    void onLogout() override {}
    void onZoomIdentityExpired() override {}
    void onZoomAuthIdentityExpired() override {}

private:
    void (*onAuthComplete)();
};
``````

### MeetingServiceEventListener

``````text
// MeetingServiceEventListener.h
#include "meeting_service_interface.h"

class MeetingServiceEventListener : public IMeetingServiceEvent {
public:
    MeetingServiceEventListener(
        void (*onJoined)(),
        void (*onEnded)(), 
        void (*onInMeeting)()
    ) : onMeetingJoined(onJoined), 
        onMeetingEnded(onEnded),
        onInMeetingCallback(onInMeeting) {}
    
    void onMeetingStatusChanged(MeetingStatus status, int iResult) override {
        if (status == MEETING_STATUS_CONNECTING) {
            if (onMeetingJoined) onMeetingJoined();
        }
        else if (status == MEETING_STATUS_INMEETING) {
            if (onInMeetingCallback) onInMeetingCallback();
        }
        else if (status == MEETING_STATUS_ENDED) {
            if (onMeetingEnded) onMeetingEnded();
        }
    }
    
    void onMeetingStatisticsWarningNotification(StatisticsWarningType type) override {}
    void onMeetingParameterNotification(const MeetingParameter* param) override {}
    void onSuspendParticipantsActivities() override {}
    void onAICompanionActiveChangeNotice(bool isActive) override {}

private:
    void (*onMeetingJoined)();
    void (*onMeetingEnded)();
    void (*onInMeetingCallback)();
};
``````

### MeetingParticipantsCtrlEventListener

``````text
// MeetingParticipantsCtrlEventListener.h
#include "meeting_service_components/meeting_participants_ctrl_interface.h"

class MeetingParticipantsCtrlEventListener : public IMeetingParticipantsCtrlEvent {
public:
    MeetingParticipantsCtrlEventListener(
        void (*onHost)(),
        void (*onCoHost)()
    ) : onIsHost(onHost), onIsCoHost(onCoHost) {}
    
    void onUserJoin(IList<unsigned int>* lstUserID, const zchar_t* strUserList) override {}
    void onUserLeft(IList<unsigned int>* lstUserID, const zchar_t* strUserList) override {}
    void onHostChangeNotification(unsigned int userId) override {
        if (onIsHost) onIsHost();
    }
    void onCoHostChangeNotification(unsigned int userId, bool isCoHost) override {
        if (isCoHost && onIsCoHost) onIsCoHost();
    }
    void onLowOrRaiseHandStatusChanged(bool bLow, unsigned int userid) override {}

private:
    void (*onIsHost)();
    void (*onIsCoHost)();
};
``````

## 未加工データ条件

### 記録許可

生データアクセスには、以下のいずれかが必要です。
1. **ホスト** ステータス
2. **共同ホスト** ステータス 
3. **記録許可** ホストから
4. **トークンの記録** (app_privilege_token)

``````text
// 生の録音の確認と開始
void CheckAndStartRawRecording() {
    IMeetingRecordingController* recordCtrl = 
        m_pMeetingService->GetMeetingRecordingController();
    
    SDKError canStart = recordCtrl->CanStartRawRecording();
    
    if (canStart == SDKERR_SUCCESS) {
        recordCtrl->StartRawRecording();
        // 生データ登録
    } else {
        std::cout << "Need host/cohost/recording permission" << std::endl;
    }
}
``````

### ビデオの決断

``````text
videoHelper->setRawDataResolution(ZoomSDKResolution_90P);
videoHelper->setRawDataResolution(ZoomSDKResolution_180P);
videoHelper->setRawDataResolution(ZoomSDKResolution_360P);
videoHelper->setRawDataResolution(ZoomSDKResolution_720P);
videoHelper->setRawDataResolution(ZoomSDKResolution_1080P);
``````

### 可聴周波フォーマット

- **形式** : PCM(raw)
- **サンプル率** : 32000 Hzの
- **チャンネル** : モノ・ステレオ
- **ビット深さ** : 16ビット

## コンパイルのヒント

> **注意:** : SDKバージョンにより特定のメソッド/タイプが異なります。SDKヘッダーは必ずご確認ください。

### イベントリスナーインターフェイス
SDK イベントリスナーインターフェイスには、多くの純粋な仮想メソッドがあります。 **それらをすべて実装**(空のボディとさえ)、または「抽象クラスタイプの無効な新しい圧縮」エラーが表示されます。SDKヘッダーは、完全なインタフェース定義を確認してください。

### 注文の問題を含める
SDK ヘッダーには依存関係は含まれていません。未定義型のエラーが発生した場合:
- SDK ヘッダーの前に標準(`&lt;ctime>`、`&lt;cstdint>`)を追加
- 関連するSDKヘッダーを依存順に含める(例: `meeting_audio_interface.h` 前のページへ `meeting_participants_ctrl_interface.h` )

### 方法署名
参照サンプルはメソッド名をoutdatedしているかもしれません。SDKヘッダーファイルはauthoritative sourceです。そこで常にメソッドのシグネチャを検証します。

## 問題への対処

### AuthSDK の分岐障害

**原因** : OpenSSL 版の互換性 (1.1.x が必要です)

**修正方法** (文庫):
``````text
cd /tmp
wget http://security.ubuntu.com/ubuntu/pool/main/o/openssl/libssl1.1_1.1.1f-1ubuntu2.20_amd64.deb
sudo dpkg -i libssl1.1_1.1.1f-1ubuntu2.20_amd64.deb
``````

### libGLエラー(メサ)

``````text
libGL エラー: MESA-LOADER: svarst を開くことができません
``````

**修正方法**:
``````text
# ユーチューブ
apt-get install mesa-libGL mesa-dri-drivers

# CentOS
yum install mesa-libGL mesa-libGL-devel mesa-dri-drivers
``````

### XCB 図書館 ミス

``````text
libxcb-image.so.0が見つかりません
libxcb-keysyms.so.1が見つかりません
``````

**修正方法**:
``````text
# ユーチューブ
apt-get install libxcb-image0 libxcb-keysyms1

# CentOS
yum install xcb-util-image xcb-util-keysyms
``````

### Docker で音声が表示されない

**修正方法** : 実行前にzoomus.confを作成します。
``````text
mkdir -p ~/.config
echo -e "[General]\nsystem.audio.type=default" > ~/.config/zoomus.conf
``````

### 未加工録音を始めることができません

**原因** : 録画権限なし

**修正方法** : いずれか:
1. ホストが録画権限を付与するのを待ちます
2. 利用条件 `recording_token` 設定で (から取得します) [トークンAPIの記録](https://developers.zoom.us/docs/meeting-sdk/apis/#operation/meetingLocalRecordingJoinToken) )
3. ホストとして参加する `onBehalfOf_Token`

## クリーンアップ

``````text
void CleanSDK() {
    if (videoHelper) videoHelper->unSubscribe();
    if (audioHelper) audioHelper->unSubscribe();
    
    if (m_pAuthService) {
        DestroyAuthService(m_pAuthService);
        m_pAuthService = NULL;
    }
    if (m_pSettingService) {
        DestroySettingService(m_pSettingService);
        m_pSettingService = NULL;
    }
    if (m_pMeetingService) {
        DestroyMeetingService(m_pMeetingService);
        m_pMeetingService = NULL;
    }
    
    CleanUPSDK();
}
``````

## API リファレンス

### InitParam 構造

``````text
struct tagInitParam {
    const zchar_t* strWebDomain;        // "https://zoom.us"
    const zchar_t* strBrandingName;     // カスタムブランディング名
    const zchar_t* strSupportUrl;       // サポートURL
    SDK_LANGUAGE_ID emLanguageID;       // LANGUAGE_English など
    bool enableGenerateDump;            // クラッシュダンプを有効にする
    bool enableLogByDefault;            // ログインを有効にする
    unsigned int uiLogFileSize;         // ログファイルサイズ(MB、デフォルト:5)
    RawDataOptions rawdataOpts;         // 生データオプション
    ConfigurableOptions obConfigOpts;   // Config オプション
    int wrapperType;                    // SDK のラッパーのタイプ
};
``````

### IAuthService メソッド

| メソッド | 説明 | 返品について |
|--------|-------------|---------|
| `SetEvent(IAuthServiceEvent*)` | authコールバックを設定する | `SDKError` |
| `SDKAuth(AuthContext&)` | JWT で認証 | `SDKError` |
| `GetAuthResult()` | authステータスを取得する | `AuthResult` |
| `GetSDKIdentity()` | SDK IDの取得 | `const zchar_t*` |
| `LogOut()` | ログアウト | `SDKError` |
| `GetAccountInfo()` | 口座情報の取得 | `IAccountInfo*` |
| `GetLoginStatus()` | ログインステータスの取得 | `LOGINSTATUS` |

### IMeetingService メソッド

| メソッド | 説明 | 返品について |
|--------|-------------|---------|
| `SetEvent(IMeetingServiceEvent*)` | ミーティングコールバックの設定 | `SDKError` |
| `Join(JoinParam&)` | ミーティングに参加する | `SDKError` |
| `Start(StartParam&)` | 会議の開始 | `SDKError` |
| `Leave(LeaveMeetingCmd)` | 会議を休止する | `SDKError` |
| `GetMeetingStatus()` | ステータスの取得 | `MeetingStatus` |
| `GetMeetingInfo()` | ミーティング情報を入手 | `IMeetingInfo*` |
| `GetMeetingVideoController()` | ビデオ制御 | `IMeetingVideoController*` |
| `GetMeetingAudioController()` | オーディオ制御 | `IMeetingAudioController*` |
| `GetMeetingRecordingController()` | 記録制御 | `IMeetingRecordingController*` |
| `GetMeetingParticipantsController()` | 参加人数 | `IMeetingParticipantsController*` |
| `GetMeetingChatController()` | チャットコントロール | `IMeetingChatController*` |

### JoinParam4WithoutLogin 構造

``````text
struct JoinParam4WithoutLogin {
    UINT64 meetingNumber;               // 会議番号
    const zchar_t* userName;            // ディスプレイ名
    const zchar_t* psw;                 // ミーティングパスワード
    const zchar_t* vanityID;            // 個人的なリンク名
    const zchar_t* customer_key;        // 顧客キー
    const zchar_t* webinarToken;        // Webinarトークン
    const zchar_t* userZAK;             // Zoomアクセスキー
    const zchar_t* app_privilege_token; // App 特権トークン(生データ)
    const zchar_t* onBehalfToken;       // 代用トークン
    bool isVideoOff;                    // ビデオオフで始める
    bool isAudioOff;                    // オーディオオフで始める
};
``````

### IZoomSDKRenderer メソッド

| メソッド | 説明 | 返品について |
|--------|-------------|---------|
| `setRawDataResolution(ZoomSDKResolution)` | 解像度の設定 | `SDKError` |
| `subscribe(uint32_t userId, ZoomSDKRawDataType)` | ビデオを購読する | `SDKError` |
| `unSubscribe()` | 購読解除 | `SDKError` |
| `getResolution()` | 解像度を入手 | `ZoomSDKResolution` |
| `getSubscribeId()` | ユーザ ID の取得 | `uint32_t` |

**ZoomSDKResolution 値:** `ZoomSDKResolution_90P`, `_180P`, `_360P`, `_720P`, `_1080P`

### YUVRawDataI420 メソッド

| メソッド | 説明 | 返品について |
|--------|-------------|---------|
| `GetStreamWidth()` | ビデオ幅 | `uint32_t` |
| `GetStreamHeight()` | ビデオ高さ | `uint32_t` |
| `GetYBuffer()` | Y平面バッファ | `char*` |
| `GetUBuffer()` | U 平面バッファ | `char*` |
| `GetVBuffer()` | V 平面バッファ | `char*` |
| `GetBufferLen()` | バッファの総長さ | `uint32_t` |
| `GetRotation()` | 回転角度 | `int` |
| `GetAlphaBuffer()` | アルファチャンネル | `char*` |

**ビデオフォーマット:**
- YUV420(I420) 連続平面形式(ストライドなし)
- Y平面: `width * height` バイト
- U平面: `(width/2) * (height/2)`バイト
- V平面: `(width/2) * (height/2)` バイト
- 総合サイズ: `width * height * 1.5`バイト

### AudioRawData メソッド

| メソッド | 説明 | 返品について |
|--------|-------------|---------|
| `GetBuffer()` | オーディオバッファ | `char*` |
| `GetBufferLen()` | バッファの長さ(バイト) | `uint32_t` |
| `GetSampleRate()` | サンプルレート(Hz) | `uint32_t` |
| `GetChannelNum()` | チャンネル数 | `uint32_t` |

**可聴周波フォーマット:**
- PCM(非圧縮)、16ビット、リトルエンド
- サンプルレート: 32000 Hz (典型的な)
- チャンネル: 1 (モノ) または 2 (ステレオ)

### FFmpegで未加工ファイルを再生する

生のファイルにはヘッダがないので、明示的にフォーマットを指定してください。

``````text
# YUVビデオ(出力に合わせて寸法を調整)
ffplay -video_size 640x360 -pixel_format yuv420p -f rawvideo video.yuv

# YUVをMP4に変換する
ffmpeg -video_size 640x360 -pixel_format yuv420p -f rawvideo -i video.yuv -c:v libx264 output.mp4

# PCMオーディオを再生する
ffplay -f s16le -ar 32000 -ac 1 audio.pcm

# PCMをWAVに変換する
ffmpeg -f s16le -ar 32000 -ac 1 -i audio.pcm output.wav

# ビデオ+オーディオをMP4に結合
ffmpeg -video_size 640x360 -pixel_format yuv420p -f rawvideo -i video.yuv \
       -f s16le -ar 32000 -ac 1 -i audio.pcm \
       -c:v libx264 -c:a aac -shortest output.mp4
``````

### エラーコード(SDKError)

| コード | 説明 |
|------|-------------|
| `SDKERR_SUCCESS` | 成功事例 |
| `SDKERR_INVALID_PARAMETER` | Invalid パラメータ |
| `SDKERR_UNINITIALIZE` | SDK は初期化されません |
| `SDKERR_UNAUTHENTICATION` | 認証されていない |
| `SDKERR_NO_PERMISSION` | 許可なし |
| `SDKERR_NO_AUDIODEVICE_ISFOUND` | オーディオデバイスなし |
| `SDKERR_NO_VIDEODEVICE_ISFOUND` | ビデオデバイスなし |
| `SDKERR_INTERNAL_ERROR` | 内部エラー |
| `SDKERR_SERVICE_FAILED` | サービスが失敗しました |
| `SDKERR_MEMORY_FAILED` | メモリ割り当てが失敗しました |
| `SDKERR_TOO_FREQUENT_CALL` | あまりにも頻繁に呼び出される API |

### 認証結果(AuthResult)

| 結果 | 説明 |
|--------|-------------|
| `AUTHRET_SUCCESS` | 認証の成功 |
| `AUTHRET_KEYORSECRETEMPTY` | キーまたは秘密の空 |
| `AUTHRET_JWTTOKENWRONG` | JWTトークン無効 |
| `AUTHRET_OVERTIME` | 操作はタイムアウトしました |

### 会議状況(会議状況)

| 状態 | 説明 |
|--------|-------------|
| `MEETING_STATUS_IDLE` | 会議なし |
| `MEETING_STATUS_CONNECTING` | 接続のコネクティング |
| `MEETING_STATUS_INMEETING` | 会議で |
| `MEETING_STATUS_RECONNECTING` | 再接続 |
| `MEETING_STATUS_FAILED` | 失敗した |
| `MEETING_STATUS_ENDED` | 会議終了 |
| `MEETING_STATUS_WAITINGFORHOST` | ホスト待ち |

## 認証要件 (2026 更新)

> **重要** : 開始 **2026年3月2日** 、アカウントの外部にミーティングに参加するアプリは承認されなければなりません。

選択:
- **App Privilegeトークン(OBF)** - ボットに推奨
- **ZAKトークン** - Zoomアクセスキー
- **Behalfトークン** - 特定のユースケースの場合

## 参考資料

- **公式ドキュメント**: https://developers.zoom.us/docs/meeting-sdk/linux/
- **API リファレンス**: https://marketplacefront.zoom.us/sdk/meeting/linux/index.html
- **ヘッドレスサンプル**: https://github.com/zoom/meetingsdk-headless-linux-sample
- **未加工録音のサンプル**: https://github.com/zoom/meetingsdk-linux-raw-recording-sample
- **Authエンドポイント**: https://github.com/zoom/meetingsdk-auth-endpoint-sample

---

<details>
<summary>原文を開く</summary>

````text
# Meeting SDK - Linux Reference

Complete reference for Zoom Meeting SDK on Linux including dependencies, Docker setup, and troubleshooting.

## System Requirements

- **OS**: Ubuntu 22+, CentOS 8/9, Oracle Linux 8
- **Architecture**: x86_64
- **Build Tools**: cmake 3.16+, gcc/g++ with C++11 support

## Dependencies

### Ubuntu 22/23

```bash
# Build essentials
apt-get update
apt-get install -y build-essential cmake

# X11/XCB libraries (required by SDK)
apt-get install -y --no-install-recommends --no-install-suggests \
    libx11-xcb1 \
    libxcb-xfixes0 \
    libxcb-shape0 \
    libxcb-shm0 \
    libxcb-randr0 \
    libxcb-image0 \
    libxcb-keysyms1 \
    libxcb-xtest0

# Optional but recommended
apt-get install -y --no-install-recommends --no-install-suggests \
    libdbus-1-3 \
    libglib2.0-0 \
    libgbm1 \
    libxfixes3 \
    libgl1 \
    libdrm2 \
    libgssapi-krb5-2

# For curl-based JWT fetching
apt-get install -y \
    libcurl4-openssl-dev \
    openssl \
    ca-certificates \
    pkg-config

# Audio support (PulseAudio)
apt-get install -y \
    libasound2 \
    libasound2-plugins \
    alsa \
    alsa-utils \
    alsa-oss \
    pulseaudio \
    pulseaudio-utils

# Optional: FFmpeg for video processing
apt-get install -y libavformat-dev libavfilter-dev libavdevice-dev ffmpeg

# If SDL2 errors occur
apt-get install -y libegl-mesa0 libsdl2-dev g++-multilib
```

### CentOS 8/9

```bash
# Build essentials
sudo yum install cmake gcc gcc-c++

# Enable required repos (CentOS 9)
sudo dnf config-manager --set-enabled crb
sudo dnf install epel-release epel-next-release

# XCB libraries
sudo yum install \
    libxcb-devel \
    xcb-util-devel \
    xcb-util-image \
    xcb-util-keysyms

# OpenGL/Mesa (for runtime)
sudo yum install \
    mesa-libGL \
    mesa-libGL-devel \
    mesa-dri-drivers

# Curl support
sudo yum install -y openssl-devel libcurl-devel

# PulseAudio
sudo yum install -y pulseaudio pulseaudio-utils

# Optional: FFmpeg
sudo yum install -y libavformat-dev libavfilter-dev libavdevice-dev ffmpeg

# If SDL2 errors occur
sudo yum install -y SDL2-devel
```

## CMakeLists.txt Template

```cmake
cmake_minimum_required(VERSION 3.16)

project(meetingSDKDemo CXX)
set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -std=c++11 -g -O0")
add_definitions(-std=c++11)
set(CMAKE_BUILD_TYPE Debug)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

set(CMAKE_ARCHIVE_OUTPUT_DIRECTORY ${CMAKE_SOURCE_DIR}/lib)
set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_SOURCE_DIR}/lib)
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_SOURCE_DIR}/bin)

find_package(PkgConfig REQUIRED)
find_package(ZLIB REQUIRED)

# GLib (required for main loop)
pkg_check_modules(GLIB REQUIRED glib-2.0)
pkg_check_modules(GIO REQUIRED gio-2.0)

# Include directories
include_directories(${CMAKE_SOURCE_DIR}/include)
include_directories(${CMAKE_SOURCE_DIR}/include/h)
include_directories(${GLIB_INCLUDE_DIRS} ${GIO_INCLUDE_DIRS})

# Common GLib paths
include_directories(/usr/include/glib-2.0/)
include_directories(/usr/include/glib-2.0/glib)
include_directories(/usr/lib/x86_64-linux-gnu/glib-2.0/include/)
include_directories(/usr/lib64/glib-2.0/include/)

# Link directories
link_directories(${GLIB_LIBRARY_DIRS} ${GIO_LIBRARY_DIRS})
link_directories(${CMAKE_SOURCE_DIR}/lib/zoom_meeting_sdk)
link_directories(${CMAKE_SOURCE_DIR}/lib/zoom_meeting_sdk/qt_libs)
link_directories(${CMAKE_SOURCE_DIR}/lib/zoom_meeting_sdk/qt_libs/Qt/lib)

add_definitions(${GLIB_CFLAGS_OTHER} ${GIO_CFLAGS_OTHER})

# Source files
add_executable(meetingSDKDemo 
    ${CMAKE_SOURCE_DIR}/meeting_sdk_demo.cpp
    ${CMAKE_SOURCE_DIR}/AuthServiceEventListener.cpp
    ${CMAKE_SOURCE_DIR}/MeetingServiceEventListener.cpp
    ${CMAKE_SOURCE_DIR}/MeetingReminderEventListener.cpp
    ${CMAKE_SOURCE_DIR}/MeetingParticipantsCtrlEventListener.cpp
    ${CMAKE_SOURCE_DIR}/MeetingRecordingCtrlEventListener.cpp
    # Raw data handlers (if needed)
    ${CMAKE_SOURCE_DIR}/ZoomSDKRenderer.cpp
    ${CMAKE_SOURCE_DIR}/ZoomSDKAudioRawData.cpp
    ${CMAKE_SOURCE_DIR}/ZoomSDKVideoSource.cpp
    ${CMAKE_SOURCE_DIR}/ZoomSDKVirtualAudioMicEvent.cpp
)

# Link libraries
target_link_libraries(meetingSDKDemo ${GLIB_LIBRARIES} ${GIO_LIBRARIES})
target_link_libraries(meetingSDKDemo gcc_s gcc)
target_link_libraries(meetingSDKDemo meetingsdk)
target_link_libraries(meetingSDKDemo glib-2.0)
target_link_libraries(meetingSDKDemo curl)
target_link_libraries(meetingSDKDemo pthread)

# Create symlink for SDK
execute_process(COMMAND ln -sf libmeetingsdk.so libmeetingsdk.so.1
    WORKING_DIRECTORY ${CMAKE_SOURCE_DIR}/lib/zoom_meeting_sdk
)

# Copy config to bin
configure_file(${CMAKE_SOURCE_DIR}/config.txt ${CMAKE_SOURCE_DIR}/bin/config.txt COPYONLY)

# Copy SDK files to bin
file(COPY ${CMAKE_SOURCE_DIR}/lib/zoom_meeting_sdk/ DESTINATION ${CMAKE_SOURCE_DIR}/bin)
```

## Configuration File

### config.txt Format

```
meeting_number: "1234567890"
token: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
meeting_password: "abc123"
recording_token: ""
onBehalfOf_Token: ""
GetVideoRawData: "true"
GetAudioRawData: "true"
SendVideoRawData: "false"
SendAudioRawData: "false"
```

### config.json Format (Alternative)

```json
{
  "meeting_number": "1234567890",
  "token": "YOUR_JWT_TOKEN",
  "meeting_password": "abc123",
  "recording_token": "",
  "remote_url": "https://your-auth-endpoint.com",
  "useJWTTokenFromWebService": "false",
  "useRecordingTokenFromWebService": "false"
}
```

## Docker Setup

### Dockerfile (Ubuntu)

```dockerfile
FROM ubuntu:22.04

# Prevent interactive prompts
ENV DEBIAN_FRONTEND=noninteractive

# Install dependencies
RUN apt-get update && apt-get install -y \
    build-essential cmake \
    libx11-xcb1 libxcb-xfixes0 libxcb-shape0 libxcb-shm0 \
    libxcb-randr0 libxcb-image0 libxcb-keysyms1 libxcb-xtest0 \
    libdbus-1-3 libglib2.0-0 libgbm1 libxfixes3 libgl1 libdrm2 \
    libcurl4-openssl-dev openssl ca-certificates pkg-config \
    pulseaudio pulseaudio-utils \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy project files
COPY . .

# Build
RUN cd demo && cmake -B build && cd build && make

# Setup audio config
RUN mkdir -p ~/.config && \
    echo "[General]" > ~/.config/zoomus.conf && \
    echo "system.audio.type=default" >> ~/.config/zoomus.conf

CMD ["./demo/bin/meetingSDKDemo"]
```

### PulseAudio Setup (Headless)

Create `setup-pulseaudio.sh`:

```bash
#!/bin/bash

# Start PulseAudio daemon
pulseaudio --start --exit-idle-time=-1

# Create virtual speaker
pactl load-module module-null-sink sink_name=virtual_speaker sink_properties=device.description="Virtual_Speaker"

# Create virtual microphone
pactl load-module module-null-sink sink_name=virtual_mic sink_properties=device.description="Virtual_Microphone"

# Create zoomus.conf
mkdir -p ~/.config
cat > ~/.config/zoomus.conf << EOF
[General]
system.audio.type=default
EOF

echo "PulseAudio configured for headless operation"
```

### Docker Compose

```yaml
version: '3.8'
services:
  meeting-bot:
    build: .
    environment:
      - PULSE_SERVER=unix:/run/user/1000/pulse/native
    volumes:
      - ./config.txt:/app/demo/bin/config.txt
      - /run/user/1000/pulse:/run/user/1000/pulse
    network_mode: host
```

## Event Listeners

### AuthServiceEventListener

```cpp
// AuthServiceEventListener.h
#include "auth_service_interface.h"

class AuthServiceEventListener : public IAuthServiceEvent {
public:
    AuthServiceEventListener(void (*onComplete)()) 
        : onAuthComplete(onComplete) {}
    
    void onAuthenticationReturn(AuthResult ret) override {
        if (ret == AUTHRET_SUCCESS && onAuthComplete) {
            onAuthComplete();
        }
    }
    
    void onLoginReturnWithReason(LOGINSTATUS ret, IAccountInfo* info, LoginFailReason reason) override {}
    void onLogout() override {}
    void onZoomIdentityExpired() override {}
    void onZoomAuthIdentityExpired() override {}

private:
    void (*onAuthComplete)();
};
```

### MeetingServiceEventListener

```cpp
// MeetingServiceEventListener.h
#include "meeting_service_interface.h"

class MeetingServiceEventListener : public IMeetingServiceEvent {
public:
    MeetingServiceEventListener(
        void (*onJoined)(),
        void (*onEnded)(), 
        void (*onInMeeting)()
    ) : onMeetingJoined(onJoined), 
        onMeetingEnded(onEnded),
        onInMeetingCallback(onInMeeting) {}
    
    void onMeetingStatusChanged(MeetingStatus status, int iResult) override {
        if (status == MEETING_STATUS_CONNECTING) {
            if (onMeetingJoined) onMeetingJoined();
        }
        else if (status == MEETING_STATUS_INMEETING) {
            if (onInMeetingCallback) onInMeetingCallback();
        }
        else if (status == MEETING_STATUS_ENDED) {
            if (onMeetingEnded) onMeetingEnded();
        }
    }
    
    void onMeetingStatisticsWarningNotification(StatisticsWarningType type) override {}
    void onMeetingParameterNotification(const MeetingParameter* param) override {}
    void onSuspendParticipantsActivities() override {}
    void onAICompanionActiveChangeNotice(bool isActive) override {}

private:
    void (*onMeetingJoined)();
    void (*onMeetingEnded)();
    void (*onInMeetingCallback)();
};
```

### MeetingParticipantsCtrlEventListener

```cpp
// MeetingParticipantsCtrlEventListener.h
#include "meeting_service_components/meeting_participants_ctrl_interface.h"

class MeetingParticipantsCtrlEventListener : public IMeetingParticipantsCtrlEvent {
public:
    MeetingParticipantsCtrlEventListener(
        void (*onHost)(),
        void (*onCoHost)()
    ) : onIsHost(onHost), onIsCoHost(onCoHost) {}
    
    void onUserJoin(IList<unsigned int>* lstUserID, const zchar_t* strUserList) override {}
    void onUserLeft(IList<unsigned int>* lstUserID, const zchar_t* strUserList) override {}
    void onHostChangeNotification(unsigned int userId) override {
        if (onIsHost) onIsHost();
    }
    void onCoHostChangeNotification(unsigned int userId, bool isCoHost) override {
        if (isCoHost && onIsCoHost) onIsCoHost();
    }
    void onLowOrRaiseHandStatusChanged(bool bLow, unsigned int userid) override {}

private:
    void (*onIsHost)();
    void (*onIsCoHost)();
};
```

## Raw Data Requirements

### Recording Permission

Raw data access requires one of:
1. **Host** status
2. **Co-host** status  
3. **Recording permission** from host
4. **Recording token** (app_privilege_token)

```cpp
// Check and start raw recording
void CheckAndStartRawRecording() {
    IMeetingRecordingController* recordCtrl = 
        m_pMeetingService->GetMeetingRecordingController();
    
    SDKError canStart = recordCtrl->CanStartRawRecording();
    
    if (canStart == SDKERR_SUCCESS) {
        recordCtrl->StartRawRecording();
        // Now subscribe to raw data
    } else {
        std::cout << "Need host/cohost/recording permission" << std::endl;
    }
}
```

### Video Resolutions

```cpp
videoHelper->setRawDataResolution(ZoomSDKResolution_90P);
videoHelper->setRawDataResolution(ZoomSDKResolution_180P);
videoHelper->setRawDataResolution(ZoomSDKResolution_360P);
videoHelper->setRawDataResolution(ZoomSDKResolution_720P);
videoHelper->setRawDataResolution(ZoomSDKResolution_1080P);
```

### Audio Format

- **Format**: PCM (raw)
- **Sample Rate**: 32000 Hz
- **Channels**: Mono or Stereo
- **Bit Depth**: 16-bit

## Compilation Tips

> **Note**: Specific methods/types may vary by SDK version. Always check SDK headers.

### Event Listener Interfaces
SDK event listener interfaces have many pure virtual methods. **Implement ALL of them** (even with empty bodies) or you'll get "invalid new-expression of abstract class type" errors. Check the SDK header for the complete interface definition.

### Include Order Issues
Some SDK headers don't include their dependencies. If you get undefined type errors:
- Add standard includes (`<ctime>`, `<cstdint>`) before SDK headers
- Include related SDK headers in dependency order (e.g., `meeting_audio_interface.h` before `meeting_participants_ctrl_interface.h`)

### Method Signatures
Reference samples may have outdated method names. The SDK header files are the authoritative source - always verify method signatures there.

## Troubleshooting

### Segmentation Fault on AuthSDK

**Cause**: OpenSSL version incompatibility (needs 1.1.x)

**Fix** (Ubuntu):
```bash
cd /tmp
wget http://security.ubuntu.com/ubuntu/pool/main/o/openssl/libssl1.1_1.1.1f-1ubuntu2.20_amd64.deb
sudo dpkg -i libssl1.1_1.1.1f-1ubuntu2.20_amd64.deb
```

### libGL Error (Mesa)

```
libGL error: MESA-LOADER: failed to open swrast
```

**Fix**:
```bash
# Ubuntu
apt-get install mesa-libGL mesa-dri-drivers

# CentOS
yum install mesa-libGL mesa-libGL-devel mesa-dri-drivers
```

### XCB Libraries Missing

```
libxcb-image.so.0 not found
libxcb-keysyms.so.1 not found
```

**Fix**:
```bash
# Ubuntu
apt-get install libxcb-image0 libxcb-keysyms1

# CentOS
yum install xcb-util-image xcb-util-keysyms
```

### No Audio in Docker

**Fix**: Create zoomus.conf before running:
```bash
mkdir -p ~/.config
echo -e "[General]\nsystem.audio.type=default" > ~/.config/zoomus.conf
```

### Cannot Start Raw Recording

**Cause**: No recording permission

**Fix**: Either:
1. Wait for host to grant recording permission
2. Use `recording_token` in config (get from [Recording Token API](https://developers.zoom.us/docs/meeting-sdk/apis/#operation/meetingLocalRecordingJoinToken))
3. Join as host using `onBehalfOf_Token`

## Cleanup

```cpp
void CleanSDK() {
    if (videoHelper) videoHelper->unSubscribe();
    if (audioHelper) audioHelper->unSubscribe();
    
    if (m_pAuthService) {
        DestroyAuthService(m_pAuthService);
        m_pAuthService = NULL;
    }
    if (m_pSettingService) {
        DestroySettingService(m_pSettingService);
        m_pSettingService = NULL;
    }
    if (m_pMeetingService) {
        DestroyMeetingService(m_pMeetingService);
        m_pMeetingService = NULL;
    }
    
    CleanUPSDK();
}
```

## API Reference

### InitParam Structure

```cpp
struct tagInitParam {
    const zchar_t* strWebDomain;        // "https://zoom.us"
    const zchar_t* strBrandingName;     // Custom branding name
    const zchar_t* strSupportUrl;       // Support URL
    SDK_LANGUAGE_ID emLanguageID;       // LANGUAGE_English, etc.
    bool enableGenerateDump;            // Enable crash dump
    bool enableLogByDefault;            // Enable logging
    unsigned int uiLogFileSize;         // Log file size (MB, default: 5)
    RawDataOptions rawdataOpts;         // Raw data options
    ConfigurableOptions obConfigOpts;   // Config options
    int wrapperType;                    // SDK wrapper type
};
```

### IAuthService Methods

| Method | Description | Returns |
|--------|-------------|---------|
| `SetEvent(IAuthServiceEvent*)` | Set auth callback | `SDKError` |
| `SDKAuth(AuthContext&)` | Authenticate with JWT | `SDKError` |
| `GetAuthResult()` | Get auth status | `AuthResult` |
| `GetSDKIdentity()` | Get SDK identity | `const zchar_t*` |
| `LogOut()` | Logout | `SDKError` |
| `GetAccountInfo()` | Get account info | `IAccountInfo*` |
| `GetLoginStatus()` | Get login status | `LOGINSTATUS` |

### IMeetingService Methods

| Method | Description | Returns |
|--------|-------------|---------|
| `SetEvent(IMeetingServiceEvent*)` | Set meeting callback | `SDKError` |
| `Join(JoinParam&)` | Join meeting | `SDKError` |
| `Start(StartParam&)` | Start meeting | `SDKError` |
| `Leave(LeaveMeetingCmd)` | Leave meeting | `SDKError` |
| `GetMeetingStatus()` | Get status | `MeetingStatus` |
| `GetMeetingInfo()` | Get meeting info | `IMeetingInfo*` |
| `GetMeetingVideoController()` | Video control | `IMeetingVideoController*` |
| `GetMeetingAudioController()` | Audio control | `IMeetingAudioController*` |
| `GetMeetingRecordingController()` | Recording control | `IMeetingRecordingController*` |
| `GetMeetingParticipantsController()` | Participants | `IMeetingParticipantsController*` |
| `GetMeetingChatController()` | Chat control | `IMeetingChatController*` |

### JoinParam4WithoutLogin Structure

```cpp
struct JoinParam4WithoutLogin {
    UINT64 meetingNumber;               // Meeting number
    const zchar_t* userName;            // Display name
    const zchar_t* psw;                 // Meeting password
    const zchar_t* vanityID;            // Personal link name
    const zchar_t* customer_key;        // Customer key
    const zchar_t* webinarToken;        // Webinar token
    const zchar_t* userZAK;             // Zoom Access Key
    const zchar_t* app_privilege_token; // App privilege token (for raw data)
    const zchar_t* onBehalfToken;       // On behalf token
    bool isVideoOff;                    // Start with video off
    bool isAudioOff;                    // Start with audio off
};
```

### IZoomSDKRenderer Methods

| Method | Description | Returns |
|--------|-------------|---------|
| `setRawDataResolution(ZoomSDKResolution)` | Set resolution | `SDKError` |
| `subscribe(uint32_t userId, ZoomSDKRawDataType)` | Subscribe to video | `SDKError` |
| `unSubscribe()` | Unsubscribe | `SDKError` |
| `getResolution()` | Get resolution | `ZoomSDKResolution` |
| `getSubscribeId()` | Get user ID | `uint32_t` |

**ZoomSDKResolution values:** `ZoomSDKResolution_90P`, `_180P`, `_360P`, `_720P`, `_1080P`

### YUVRawDataI420 Methods

| Method | Description | Returns |
|--------|-------------|---------|
| `GetStreamWidth()` | Video width | `uint32_t` |
| `GetStreamHeight()` | Video height | `uint32_t` |
| `GetYBuffer()` | Y plane buffer | `char*` |
| `GetUBuffer()` | U plane buffer | `char*` |
| `GetVBuffer()` | V plane buffer | `char*` |
| `GetBufferLen()` | Total buffer length | `uint32_t` |
| `GetRotation()` | Rotation angle | `int` |
| `GetAlphaBuffer()` | Alpha channel | `char*` |

**Video Format:**
- YUV420 (I420) contiguous planar format (no strides)
- Y plane: `width * height` bytes
- U plane: `(width/2) * (height/2)` bytes
- V plane: `(width/2) * (height/2)` bytes
- Total size: `width * height * 1.5` bytes

### AudioRawData Methods

| Method | Description | Returns |
|--------|-------------|---------|
| `GetBuffer()` | Audio buffer | `char*` |
| `GetBufferLen()` | Buffer length (bytes) | `uint32_t` |
| `GetSampleRate()` | Sample rate (Hz) | `uint32_t` |
| `GetChannelNum()` | Number of channels | `uint32_t` |

**Audio Format:**
- PCM (uncompressed), 16-bit, little-endian
- Sample rate: 32000 Hz (typical)
- Channels: 1 (mono) or 2 (stereo)

### Playing Raw Files with FFmpeg

Raw files have no headers - specify format explicitly:

```bash
# Play YUV video (adjust dimensions to match your output)
ffplay -video_size 640x360 -pixel_format yuv420p -f rawvideo video.yuv

# Convert YUV to MP4
ffmpeg -video_size 640x360 -pixel_format yuv420p -f rawvideo -i video.yuv -c:v libx264 output.mp4

# Play PCM audio
ffplay -f s16le -ar 32000 -ac 1 audio.pcm

# Convert PCM to WAV
ffmpeg -f s16le -ar 32000 -ac 1 -i audio.pcm output.wav

# Combine video + audio into MP4
ffmpeg -video_size 640x360 -pixel_format yuv420p -f rawvideo -i video.yuv \
       -f s16le -ar 32000 -ac 1 -i audio.pcm \
       -c:v libx264 -c:a aac -shortest output.mp4
```

### Error Codes (SDKError)

| Code | Description |
|------|-------------|
| `SDKERR_SUCCESS` | Success |
| `SDKERR_INVALID_PARAMETER` | Invalid parameter |
| `SDKERR_UNINITIALIZE` | SDK not initialized |
| `SDKERR_UNAUTHENTICATION` | Not authenticated |
| `SDKERR_NO_PERMISSION` | No permission |
| `SDKERR_NO_AUDIODEVICE_ISFOUND` | No audio device |
| `SDKERR_NO_VIDEODEVICE_ISFOUND` | No video device |
| `SDKERR_INTERNAL_ERROR` | Internal error |
| `SDKERR_SERVICE_FAILED` | Service failed |
| `SDKERR_MEMORY_FAILED` | Memory allocation failed |
| `SDKERR_TOO_FREQUENT_CALL` | API called too frequently |

### Authentication Results (AuthResult)

| Result | Description |
|--------|-------------|
| `AUTHRET_SUCCESS` | Authentication successful |
| `AUTHRET_KEYORSECRETEMPTY` | Key or secret empty |
| `AUTHRET_JWTTOKENWRONG` | JWT token invalid |
| `AUTHRET_OVERTIME` | Operation timed out |

### Meeting Status (MeetingStatus)

| Status | Description |
|--------|-------------|
| `MEETING_STATUS_IDLE` | No meeting |
| `MEETING_STATUS_CONNECTING` | Connecting |
| `MEETING_STATUS_INMEETING` | In meeting |
| `MEETING_STATUS_RECONNECTING` | Reconnecting |
| `MEETING_STATUS_FAILED` | Failed |
| `MEETING_STATUS_ENDED` | Meeting ended |
| `MEETING_STATUS_WAITINGFORHOST` | Waiting for host |

## Authentication Requirements (2026 Update)

> **Important**: Beginning **March 2, 2026**, apps joining meetings outside their account must be authorized.

Options:
- **App Privilege Token (OBF)** - Recommended for bots
- **ZAK Token** - Zoom Access Key
- **On Behalf Token** - For specific use cases

## Resources

- **Official docs**: https://developers.zoom.us/docs/meeting-sdk/linux/
- **API Reference**: https://marketplacefront.zoom.us/sdk/meeting/linux/index.html
- **Headless sample**: https://github.com/zoom/meetingsdk-headless-linux-sample
- **Raw recording sample**: https://github.com/zoom/meetingsdk-linux-raw-recording-sample
- **Auth endpoint**: https://github.com/zoom/meetingsdk-auth-endpoint-sample
````

</details>
