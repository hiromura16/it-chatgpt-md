# SDK の会議 - Windows リファレンス

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/references/windows-reference.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/references/windows-reference.md`

# SDK の会議 - Windows リファレンス

依存関係、ビジュアルスタジオのセットアップ、トラブルシューティングなど、Windows上でZoom会議SDKの完全な参照。

## システム要件

- **OS** : Windows 10以降、Windows Server 2016+
- **建築設計** : x86 (32ビット), x64 (64ビット)
- **IDE** : ビジュアルスタジオ2019、2022以降
- **C++標準** : C++11以降

## 依存関係

### 必要なツール

``````text
# vcpkg(C++用のパッケージマネージャ)をインストールします。
git clone https://github.com/Microsoft/vcpkg.git C:\vcpkg
cd C:\vcpkg
.\bootstrap-vcpkg.bat
.\vcpkg integrate install
``````

### 必須の図書館

``````text
# x64 用
.\vcpkg install jsoncpp:x64-windows
.\vcpkg install curl:x64-windows

# x86 の場合
.\vcpkg install jsoncpp:x86-windows
.\vcpkg install curl:x86-windows

# デフォルト三重セット(オプション)
$env:VCPKG_DEFAULT_TRIPLET = "x64-windows"
``````

### ビジュアルスタジオワーClaude

Visual Studioインストーラーの必要なワーClaude:
- C++でデスクトップ開発
- Windows 10/11 SDK のリリース
- C++ CMakeツール(CMakeプロジェクト用オプション)

## ビジュアルスタジオプロジェクト構成

### プロジェクトプロパティテンプレート

新しいC++コンソールアプリケーションを作成し、次の設定を行います。

#### C/C++ 設定

**概要 → 追加ディレクトリ:**
``````text
$(ソリューションDir)SDK\$(PlatformTarget)\h
$(ソリューションDir)SDK\$(プラットフォームTarget)\h\ meeting_service_components
$(ソリューションDir)SDK\$(PlatformTarget)\h\rawdata
C:\vcpkg\packages\jsoncpp_$(PlatformTarget)-windows\include
C:\vcpkg\packages\curl_$(PlatformTarget)-windows\include
``````

**プリプロセッサ → プリプロセッサ定義:**
``````text
WIN32
_DEBUG(デバッグコンフィグ用)
_CONSOLE
_UNICODE
UNICODE
%(前処理者定義)
``````

**コード生成 → ランタイムライブラリ:**
- デバッグ:マルチスレッドデブグDLL(/MDd)
- リリース:マルチスレッドDLL(/MD)

#### リンガー設定

**概要 → 追加ライブラリディレクトリ:**
``````text
$(ソリューションDir)SDK\$(PlatformTarget)\lib
C:\vcpkg\packages\jsoncpp_$(PlatformTarget)-windows\lib
C:\vcpkg\packages\curl_$(PlatformTarget)-windows\lib
``````

**入力 → 追加依存関係:**
``````text
sdk.lib
ws2_32.lib
%(追加依存関係)
``````

#### イベントのビルド

**ポストビルドイベント → コマンドライン:**
``````text
xcopy /Y /D "$(SolutionDir)SDK\$(PlatformTarget)\bin\*.*" "$(OutDir)"
xcopy /Y /D "$(ProjectDir)config.json" "$(OutDir)"
``````

出力ディレクトリにすべてのSDK DLLとconfig.jsonをコピーします。

### CMakeLists.txt テンプレート(代替)

``````text
cmake_minimum_required(VERSION 3.16)

project(ZoomMeetingSDK CXX)
set(CMAKE_CXX_STANDARD 11)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# 出力ディレクトリの設定
set(CMAKE_ARCHIVE_OUTPUT_DIRECTORY ${CMAKE_SOURCE_DIR}/lib)
set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_SOURCE_DIR}/lib)
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_SOURCE_DIR}/bin)

# vcpkgパッケージを探す
find_package(jsoncpp CONFIG REQUIRED)
find_package(CURL REQUIRED)

# ディレクトリーを含める
include_directories(
    ${CMAKE_SOURCE_DIR}/SDK/x64/h
    ${CMAKE_SOURCE_DIR}/SDK/x64/h/meeting_service_components
    ${CMAKE_SOURCE_DIR}/SDK/x64/h/rawdata
)

# リンクディレクトリ
link_directories(
    ${CMAKE_SOURCE_DIR}/SDK/x64/lib
    ${CMAKE_SOURCE_DIR}/SDK/x64/bin
)

# ソースファイル
add_executable(YourApp
    YourApp.cpp
    AuthServiceEventListener.cpp
    MeetingServiceEventListener.cpp
    NetworkConnectionHandler.cpp
    WebService.cpp
    # 必要に応じてソースファイルを追加
)

# リンクライブラリ
target_link_libraries(YourApp
    sdk.lib
    JsonCpp::JsonCpp
    CURL::libcurl
)

# DLL を出力ディレクトリにコピーする
add_custom_command(TARGET YourApp POST_BUILD
    COMMAND ${CMAKE_COMMAND} -E copy_directory
    "${CMAKE_SOURCE_DIR}/SDK/x64/bin"
    $<TARGET_FILE_DIR:YourApp>
)

# config.json をコピーする
configure_file(
    ${CMAKE_SOURCE_DIR}/config.json
    ${CMAKE_SOURCE_DIR}/bin/config.json
    COPYONLY
)
``````

## 設定ファイル

### config.json フォーマット

``````text
{
  "sdk_jwt": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "meeting_number": "1234567890",
  "passcode": "abc123",
  "video_source": "Big_Buck_Bunny_720_10s_1MB.mp4",
  "zak": ""
}
``````

### コードで設定を読み込む

``````text
#include <fstream>
#include <json/json.h>

void LoadConfig() {
    std::ifstream f("config.json");
    Json::Value config;
    
    if (f.is_open()) {
        try {
            f >> config;
            
            // 抽出値
            std::string jwt = config["sdk_jwt"].asString();
            std::string meetingNum = config["meeting_number"].asString();
            std::string passcode = config["passcode"].asString();
            
            // SDK の wstring に変換する
            sdk_jwt = std::wstring(jwt.begin(), jwt.end());
            meeting_number = std::stoull(meetingNum);
            // ...
        } catch (const std::exception& e) {
            std::cerr << "Error parsing config.json: " << e.what() << std::endl;
        }
    } else {
        std::cerr << "config.json not found" << std::endl;
    }
}
``````

## イベントリスナー

### 完全なイベントリスナーテンプレート

#### AuthServiceEventListener.cpp

``````text
#include "AuthServiceEventListener.h"
#include <iostream>

AuthServiceEventListener::AuthServiceEventListener(void (*onComplete)()) 
    : onAuthComplete(onComplete) {}

void AuthServiceEventListener::onAuthenticationReturn(AuthResult ret) {
    switch (ret) {
    case AUTHRET_SUCCESS:
        std::cout << "Authentication successful" << std::endl;
        if (onAuthComplete) onAuthComplete();
        break;
    case AUTHRET_KEYORSECRETEMPTY:
        std::cerr << "SDK Key or Secret is empty" << std::endl;
        break;
    case AUTHRET_JWTTOKENWRONG:
        std::cerr << "JWT token is invalid" << std::endl;
        break;
    case AUTHRET_OVERTIME:
        std::cerr << "Authentication timeout" << std::endl;
        break;
    default:
        std::cerr << "Authentication failed: " << ret << std::endl;
    }
}

void AuthServiceEventListener::onLoginReturnWithReason(
    LOGINSTATUS ret, 
    IAccountInfo* info, 
    LoginFailReason reason) {
    // ログイン状態を処理
}

void AuthServiceEventListener::onLogout() {
    std::cout << "Logged out" << std::endl;
}

void AuthServiceEventListener::onZoomIdentityExpired() {
    std::cout << "Zoom identity expired" << std::endl;
}

void AuthServiceEventListener::onZoomAuthIdentityExpired() {
    std::cout << "Zoom auth identity expired - need to re-authenticate" << std::endl;
}
``````

#### MeetingServiceEventListener.cpp

``````text
#include "MeetingServiceEventListener.h"
#include <iostream>

MeetingServiceEventListener::MeetingServiceEventListener(
    void (*onJoined)(),
    void (*onEnded)(), 
    void (*onInMeeting)()
) : onMeetingJoined(onJoined), 
    onMeetingEnded(onEnded),
    onInMeetingCallback(onInMeeting) {}

void MeetingServiceEventListener::onMeetingStatusChanged(
    MeetingStatus status, 
    int iResult) {
    
    switch (status) {
    case MEETING_STATUS_IDLE:
        std::cout << "Meeting status: IDLE" << std::endl;
        break;
    case MEETING_STATUS_CONNECTING:
        std::cout << "Meeting status: CONNECTING" << std::endl;
        if (onMeetingJoined) onMeetingJoined();
        break;
    case MEETING_STATUS_WAITINGFORHOST:
        std::cout << "Meeting status: WAITING FOR HOST" << std::endl;
        break;
    case MEETING_STATUS_INMEETING:
        std::cout << "Meeting status: IN MEETING" << std::endl;
        if (onInMeetingCallback) onInMeetingCallback();
        break;
    case MEETING_STATUS_DISCONNECTING:
        std::cout << "Meeting status: DISCONNECTING" << std::endl;
        break;
    case MEETING_STATUS_RECONNECTING:
        std::cout << "Meeting status: RECONNECTING" << std::endl;
        break;
    case MEETING_STATUS_FAILED:
        std::cerr << "Meeting status: FAILED (code: " << iResult << ")" << std::endl;
        if (onMeetingEnded) onMeetingEnded();
        break;
    case MEETING_STATUS_ENDED:
        std::cout << "Meeting status: ENDED" << std::endl;
        if (onMeetingEnded) onMeetingEnded();
        break;
    default:
        std::cout << "Meeting status: UNKNOWN (" << status << ")" << std::endl;
    }
}

void MeetingServiceEventListener::onMeetingStatisticsWarningNotification(
    StatisticsWarningType type) {
    std::cout << "Meeting statistics warning: " << type << std::endl;
}

void MeetingServiceEventListener::onMeetingParameterNotification(
    const MeetingParameter* param) {
    if (param) {
        std::cout << "Meeting parameter notification" << std::endl;
    }
}

void MeetingServiceEventListener::onSuspendParticipantsActivities() {
    std::cout << "Participants activities suspended" << std::endl;
}

void MeetingServiceEventListener::onAICompanionActiveChangeNotice(bool isActive) {
    std::cout << "AI Companion " << (isActive ? "activated" : "deactivated") << std::endl;
}
``````

#### MeetingRecordingCtrlEventListener.cpp

``````text
#include "MeetingRecordingCtrlEventListener.h"
#include <iostream>

void MeetingRecordingCtrlEventListener::onRecordingStatus(RecordingStatus status) {
    switch (status) {
    case Recording_Start:
        std::cout << "Recording started" << std::endl;
        break;
    case Recording_Stop:
        std::cout << "Recording stopped" << std::endl;
        break;
    case Recording_DiskFull:
        std::cerr << "Recording stopped - disk full" << std::endl;
        break;
    case Recording_Pause:
        std::cout << "Recording paused" << std::endl;
        break;
    case Recording_Connecting:
        std::cout << "Recording connecting" << std::endl;
        break;
    default:
        std::cout << "Recording status: " << status << std::endl;
    }
}

void MeetingRecordingCtrlEventListener::onRecordPrivilegeChanged(bool bCanRec) {
    std::cout << "Recording privilege: " << (bCanRec ? "granted" : "revoked") << std::endl;
}

void MeetingRecordingCtrlEventListener::onCloudRecordingStatus(RecordingStatus status) {
    std::cout << "Cloud recording status: " << status << std::endl;
}

void MeetingRecordingCtrlEventListener::onRecordingPrivilegeRequestStatus(
    RequestRecPrivilegeStatus status) {
    std::cout << "Recording privilege request status: " << status << std::endl;
}

void MeetingRecordingCtrlEventListener::onLocalRecordingPrivilegeRequestStatus(
    RequestLocalRecordingStatus status) {
    std::cout << "Local recording privilege request status: " << status << std::endl;
}

void MeetingRecordingCtrlEventListener::onLocalRecordingPrivilegeResponse(
    bool bAccept) {
    std::cout << "Local recording privilege " 
              << (bAccept ? "accepted" : "denied") << std::endl;
}

void MeetingRecordingCtrlEventListener::onCustomizedLocalRecordingSourceNotification(
    ICustomizedLocalRecordingLayoutHelper* layout_helper) {
    std::cout << "Customized local recording source notification" << std::endl;
}
``````

## 未加工データ条件

### 記録許可

生データアクセスには、以下のいずれかが必要です。
1. **ホスト** ステータス
2. **共同ホスト** ステータス 
3. **記録許可** ホストから
4. **トークンの記録** (app_privilege_token)

``````text
bool CheckAndStartRawRecording() {
    IMeetingRecordingController* recordCtrl = 
        meetingService->GetMeetingRecordingController();
    
    if (!recordCtrl) {
        std::cerr << "Failed to get recording controller" << std::endl;
        return false;
    }
    
    SDKError canStart = recordCtrl->CanStartRecording(false, 0);
    
    if (canStart == SDKERR_SUCCESS) {
        SDKError err = recordCtrl->StartRawRecording();
        if (err == SDKERR_SUCCESS) {
            std::cout << "Raw recording started" << std::endl;
            return true;
        } else {
            std::cerr << "StartRawRecording failed: " << err << std::endl;
            return false;
        }
    } else {
        std::cout << "Need host/cohost/recording permission" << std::endl;
        std::cout << "Requesting recording privilege..." << std::endl;
        recordCtrl->RequestLocalRecordingPrivilege();
        return false;
    }
}
``````

### ビデオの決断

``````text
// 利用可能な解像度
videoHelper->setRawDataResolution(ZoomSDKResolution_90P);    // 160x90
videoHelper->setRawDataResolution(ZoomSDKResolution_180P);   // 320x180
videoHelper->setRawDataResolution(ZoomSDKResolution_360P);   // 640x360
videoHelper->setRawDataResolution(ZoomSDKResolution_720P);   // 1280x720
videoHelper->setRawDataResolution(ZoomSDKResolution_1080P);  // 1920x1080
``````

### 可聴周波フォーマット

- **形式** : PCM(raw, uncompressed)
- **サンプル率** : 32000 Hz (典型的な)
- **チャンネル** : モノ (1) またはステレオ (2)
- **ビット深さ** : 16ビット
- **注文をバイト** : リトル・エンディアン

## API リファレンス

### InitParam 構造

``````text
struct tagInitParam {
    const wchar_t* strWebDomain;        // "https://zoom.us"
    const wchar_t* strSupportUrl;       // サポートURL
    SDK_LANGUAGE_ID emLanguageID;       // LANGUAGE_English など
    bool enableGenerateDump;            // クラッシュダンプを有効にする
    bool enableLogByDefault;            // ログインを有効にする
    unsigned int uiLogFileSize;         // ログファイルサイズ(MB、デフォルト:5)
    const wchar_t* strLogFileFolder;    // カスタムログフォルダパス
    RawDataOptions rawdataOpts;         // 生データオプション
    ConfigurableOptions obConfigOpts;   // Config オプション
};
``````

### IAuthService メソッド

| メソッド | 説明 | 返品について |
|--------|-------------|---------|
| `SetEvent(IAuthServiceEvent*)` | authコールバックを設定する | `SDKError` |
| `SDKAuth(AuthContext&)` | JWT で認証 | `SDKError` |
| `GetAuthResult()` | authステータスを取得する | `AuthResult` |
| `LogOut()` | ログアウト | `SDKError` |
| `GetAccountInfo()` | 口座情報の取得 | `IAccountInfo*` |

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
    const wchar_t* userName;            // ディスプレイ名
    const wchar_t* psw;                 // ミーティングパスワード
    const wchar_t* vanityID;            // 個人的なリンク名
    const wchar_t* customer_key;        // 顧客キー
    const wchar_t* webinarToken;        // Webinarトークン
    const wchar_t* userZAK;             // Zoomアクセスキー
    const wchar_t* app_privilege_token; // App 特権トークン(生データ)
    const wchar_t* onBehalfToken;       // 代用トークン
    bool isVideoOff;                    // ビデオオフで始める
    bool isAudioOff;                    // オーディオオフで始める
    bool isDirectShareDesktop;          // デスクトップを直接共有
    bool isAudioAutoConnect;            // 音声への自動接続
    bool isAutoRecording;               // 自動起動録画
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

**ビデオフォーマット:**
- YUV420(I420)平面フォーマット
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
| `SDKERR_WRONG_USAGE` | 間違った API の使用 |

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
| `MEETING_STATUS_DISCONNECTING` | 切断の接続 |

## 問題への対処

### 共通のビルドエラー

#### エラー: 'json/json.h' を含むファイルを開くことができません

**原因** : jsoncpp には、設定されていないパスが含まれます。

**修正方法**:
1. jsoncpp をインストールした vcpkg を確実にする: `.\vcpkg install jsoncpp:x64-windows`
2. に加算 **追加 ディレクトリを含む** :
``````text
   C:\vcpkg\packages\ jsoncpp_x64-windows \ 含まれる
``````
3. またはプロジェクトプロパティ → vcpkg → vcpkg マニフェストを使用する: はい

#### エラー:未解決の外部シンボル「InitSDK」

**原因** : sdk.lib がリンクされていない

**修正方法**:
1. に加算 **追加の図書館ディレクトリ** :
``````text
   $(ソリューションDir)SDK\$(PlatformTarget)\lib
``````
2. に加算 **追加の依存関係** :
``````text
   sdk.lib
``````

#### エラー: sdk.dll が実行時に見つかりませんでした

**原因** : DLL は出力ディレクトリにコピーしない

**修正方法** : ポストビルドイベントの追加:
``````text
xcopy /Y /D "$(SolutionDir)SDK\$(PlatformTarget)\bin\*.*" "$(OutDir)"
``````

### Runtime エラー

#### エラー: InitSDK が返されます SDKERR_INTERNAL_ERROR

**原因** : 無効なSDK初期化パラメータまたは欠落したDLL

**修正方法**:
1. すべてのSDK DLLが.exeと同じディレクトリにあることを確認してください
2. InitParam の値を有効化する
3. strWebDomain が " https://zoom.us" であることを確認してください

#### エラー: SDKAuth が返す AUTHRET_JWTTOKENWRONG

**原因** : 無効なJWTトークン

**修正方法**:
1. JWTトークンをSDKキーとシークレットで正しく生成します。
2. トークン有効期限(iatとexp)をチェック
3. 参加リクエストのミーティング番号にJWTマッチする会議番号を確保
4. おすすめ [authorization.md](../../references/authorization.md) JWT世代向け

#### エラー: リターンを結合します。 SDKERR_INVALID_PARAMETER

**原因** : 無効な参加パラメータ

**修正方法**:
1. 会議番号を正しいUINT64で確認する
2. ミーティングパスワードの確認が有効
3. userName が空でないことを確認してください
4. 文字列をwchar_tに変換します。 *正しく:
``````text
   std::wstring userName = L"Bot User";
   params.userName = userName.c_str();
``````

#### 生記録をスタートできません

**原因** : 録画権限なし

**修正方法**:
1. ホストが録画権限を付与するのを待ちます
2. 許可を要求するために `RequestLocalRecordingPrivilege()` を使用して下さい
3. または使用して下さい `app_privilege_token` で JoinParam:
``````text
   params.app_privilege_token = recording_token.c_str();
``````
4. ホストとして参加する `onBehalfToken`

### ビデオ/オーディオの問題

#### YUV動画ファイルが再生時に破損しています

**原因** : 混合された解像度または誤ったパラメータ

**修正方法**:
1. 解像度の変更のためのコンソール出力をチェックする
2. 解像度変更時に新しいファイルを作成する
3. ffmpegコマンドの検証は実際の解像度と一致します。
``````text
   ffmpeg -video_size 1280x720 -pixel_format yuv420p -f rawvideo -i output.yuv output.mp4
``````

#### 音声ファイルには音が鳴らない

**原因** : 音声の形式が間違っている

**修正方法**:
1. オーディオサンプルレートをチェック: `data->GetSampleRate()`
2. チャンネル数を検証する: `data->GetChannelNum()`
3. 正しいffmpegパラメーターを使用してください。
``````text
   ffplay -f s16le -ar 32000 -ac 1 audio.pcm
``````

#### ビデオサブスクリプションが失敗

**原因** : 会議や録音の許可がない

**修正方法**:
1. 会議で確認 ( `MEETING_STATUS_INMEETING`)
2. 最初に生の録音を始めて下さい: `StartRawRecording()`
3. 録画許可の確認: `CanStartRecording()`
4. 録音の開始後の購読

## クリーンアップ

``````text
void CleanSDK() {
    // 生データからの退会
    if (videoHelper) {
        videoHelper->unSubscribe();
        videoHelper = nullptr;
    }
    
    if (audioHelper) {
        audioHelper->unSubscribe();
        audioHelper = nullptr;
    }
    
    // 破壊サービス
    if (authService) {
        DestroyAuthService(authService);
        authService = nullptr;
    }
    
    if (meetingService) {
        DestroyMeetingService(meetingService);
        meetingService = nullptr;
    }
    
    // SDKのクリーンアップ
    CleanUPSDK();
}
``````

## ドッカーサポート(Windowsコンテナ)

### ドッカーファイル

``````text
# Windows Server Core を使う
FROM mcr.microsoft.com/windows/servercore:ltsc2022

# Visual C++の再配布テーブルをインストール
ADD https://aka.ms/vs/17/release/vc_redist.x64.exe C:\vcredist.exe
RUN C:\vcredist.exe /install /quiet /norestart

# アプリケーションをコピーする
WORKDIR C:\app
COPY SDK C:\app\SDK
COPY x64\Release\YourApp.exe C:\app\
COPY config.json C:\app\

CMD ["C:\\app\\YourApp.exe"]
``````

**注意:** : Windows コンテナは、Windows ベースの Docker ホストが必要です。GUI アプリケーションはサポートされますが、UI を表示しません。

## 認証要件 (2026 更新)

> **重要** : 開始 **2026年3月2日** 、アカウントの外部にミーティングに参加するアプリは承認されなければなりません。

選択:
- **App Privilegeトークン(OBF)** - ボット( `app_privilege_token`)に推奨
- **ZAKトークン** - Zoomアクセスキー ( `userZAK`)
- **Behalfトークン** - 特定のユースケース( `onBehalfToken`)の場合

詳しくは[ボット認証.md](../../references/bot-authentication.md)を参照してください。

## 参考資料

- **公式ドキュメント**: https://developers.zoom.us/docs/meeting-sdk/windows/
- **API リファレンス**: https://marketplacefront.zoom.us/sdk/meeting/windows/annotated.html
- **サンプルコード**: https://github.com/zoom/meetingsdk-windows-raw-recording-sample
- **開発者フォーラム**: https://devforum.zoom.us/

---

<details>
<summary>原文を開く</summary>

````text
# Meeting SDK - Windows Reference

Complete reference for Zoom Meeting SDK on Windows including dependencies, Visual Studio setup, and troubleshooting.

## System Requirements

- **OS**: Windows 10 or later, Windows Server 2016+
- **Architecture**: x86 (32-bit) and x64 (64-bit)
- **IDE**: Visual Studio 2019, 2022, or later
- **C++ Standard**: C++11 or later

## Dependencies

### Required Tools

```powershell
# Install vcpkg (package manager for C++)
git clone https://github.com/Microsoft/vcpkg.git C:\vcpkg
cd C:\vcpkg
.\bootstrap-vcpkg.bat
.\vcpkg integrate install
```

### Required Libraries

```powershell
# For x64
.\vcpkg install jsoncpp:x64-windows
.\vcpkg install curl:x64-windows

# For x86
.\vcpkg install jsoncpp:x86-windows
.\vcpkg install curl:x86-windows

# Set default triplet (optional)
$env:VCPKG_DEFAULT_TRIPLET = "x64-windows"
```

### Visual Studio Workloads

Required workloads in Visual Studio Installer:
- Desktop development with C++
- Windows 10/11 SDK
- C++ CMake tools (optional, for CMake projects)

## Visual Studio Project Configuration

### Project Properties Template

Create a new C++ Console Application, then configure:

#### C/C++ Settings

**General → Additional Include Directories:**
```
$(SolutionDir)SDK\$(PlatformTarget)\h
$(SolutionDir)SDK\$(PlatformTarget)\h\meeting_service_components
$(SolutionDir)SDK\$(PlatformTarget)\h\rawdata
C:\vcpkg\packages\jsoncpp_$(PlatformTarget)-windows\include
C:\vcpkg\packages\curl_$(PlatformTarget)-windows\include
```

**Preprocessor → Preprocessor Definitions:**
```
WIN32
_DEBUG (for Debug config)
_CONSOLE
_UNICODE
UNICODE
%(PreprocessorDefinitions)
```

**Code Generation → Runtime Library:**
- Debug: Multi-threaded Debug DLL (/MDd)
- Release: Multi-threaded DLL (/MD)

#### Linker Settings

**General → Additional Library Directories:**
```
$(SolutionDir)SDK\$(PlatformTarget)\lib
C:\vcpkg\packages\jsoncpp_$(PlatformTarget)-windows\lib
C:\vcpkg\packages\curl_$(PlatformTarget)-windows\lib
```

**Input → Additional Dependencies:**
```
sdk.lib
ws2_32.lib
%(AdditionalDependencies)
```

#### Build Events

**Post-Build Event → Command Line:**
```cmd
xcopy /Y /D "$(SolutionDir)SDK\$(PlatformTarget)\bin\*.*" "$(OutDir)"
xcopy /Y /D "$(ProjectDir)config.json" "$(OutDir)"
```

This copies all SDK DLLs and config.json to your output directory.

### CMakeLists.txt Template (Alternative)

```cmake
cmake_minimum_required(VERSION 3.16)

project(ZoomMeetingSDK CXX)
set(CMAKE_CXX_STANDARD 11)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Set output directories
set(CMAKE_ARCHIVE_OUTPUT_DIRECTORY ${CMAKE_SOURCE_DIR}/lib)
set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_SOURCE_DIR}/lib)
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_SOURCE_DIR}/bin)

# Find vcpkg packages
find_package(jsoncpp CONFIG REQUIRED)
find_package(CURL REQUIRED)

# Include directories
include_directories(
    ${CMAKE_SOURCE_DIR}/SDK/x64/h
    ${CMAKE_SOURCE_DIR}/SDK/x64/h/meeting_service_components
    ${CMAKE_SOURCE_DIR}/SDK/x64/h/rawdata
)

# Link directories
link_directories(
    ${CMAKE_SOURCE_DIR}/SDK/x64/lib
    ${CMAKE_SOURCE_DIR}/SDK/x64/bin
)

# Source files
add_executable(YourApp
    YourApp.cpp
    AuthServiceEventListener.cpp
    MeetingServiceEventListener.cpp
    NetworkConnectionHandler.cpp
    WebService.cpp
    # Add more source files as needed
)

# Link libraries
target_link_libraries(YourApp
    sdk.lib
    JsonCpp::JsonCpp
    CURL::libcurl
)

# Copy DLLs to output directory
add_custom_command(TARGET YourApp POST_BUILD
    COMMAND ${CMAKE_COMMAND} -E copy_directory
    "${CMAKE_SOURCE_DIR}/SDK/x64/bin"
    $<TARGET_FILE_DIR:YourApp>
)

# Copy config.json
configure_file(
    ${CMAKE_SOURCE_DIR}/config.json
    ${CMAKE_SOURCE_DIR}/bin/config.json
    COPYONLY
)
```

## Configuration File

### config.json Format

```json
{
  "sdk_jwt": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "meeting_number": "1234567890",
  "passcode": "abc123",
  "video_source": "Big_Buck_Bunny_720_10s_1MB.mp4",
  "zak": ""
}
```

### Reading Config in Code

```cpp
#include <fstream>
#include <json/json.h>

void LoadConfig() {
    std::ifstream f("config.json");
    Json::Value config;
    
    if (f.is_open()) {
        try {
            f >> config;
            
            // Extract values
            std::string jwt = config["sdk_jwt"].asString();
            std::string meetingNum = config["meeting_number"].asString();
            std::string passcode = config["passcode"].asString();
            
            // Convert to wstring for SDK
            sdk_jwt = std::wstring(jwt.begin(), jwt.end());
            meeting_number = std::stoull(meetingNum);
            // ...
        } catch (const std::exception& e) {
            std::cerr << "Error parsing config.json: " << e.what() << std::endl;
        }
    } else {
        std::cerr << "config.json not found" << std::endl;
    }
}
```

## Event Listeners

### Complete Event Listener Templates

#### AuthServiceEventListener.cpp

```cpp
#include "AuthServiceEventListener.h"
#include <iostream>

AuthServiceEventListener::AuthServiceEventListener(void (*onComplete)()) 
    : onAuthComplete(onComplete) {}

void AuthServiceEventListener::onAuthenticationReturn(AuthResult ret) {
    switch (ret) {
    case AUTHRET_SUCCESS:
        std::cout << "Authentication successful" << std::endl;
        if (onAuthComplete) onAuthComplete();
        break;
    case AUTHRET_KEYORSECRETEMPTY:
        std::cerr << "SDK Key or Secret is empty" << std::endl;
        break;
    case AUTHRET_JWTTOKENWRONG:
        std::cerr << "JWT token is invalid" << std::endl;
        break;
    case AUTHRET_OVERTIME:
        std::cerr << "Authentication timeout" << std::endl;
        break;
    default:
        std::cerr << "Authentication failed: " << ret << std::endl;
    }
}

void AuthServiceEventListener::onLoginReturnWithReason(
    LOGINSTATUS ret, 
    IAccountInfo* info, 
    LoginFailReason reason) {
    // Handle login status
}

void AuthServiceEventListener::onLogout() {
    std::cout << "Logged out" << std::endl;
}

void AuthServiceEventListener::onZoomIdentityExpired() {
    std::cout << "Zoom identity expired" << std::endl;
}

void AuthServiceEventListener::onZoomAuthIdentityExpired() {
    std::cout << "Zoom auth identity expired - need to re-authenticate" << std::endl;
}
```

#### MeetingServiceEventListener.cpp

```cpp
#include "MeetingServiceEventListener.h"
#include <iostream>

MeetingServiceEventListener::MeetingServiceEventListener(
    void (*onJoined)(),
    void (*onEnded)(), 
    void (*onInMeeting)()
) : onMeetingJoined(onJoined), 
    onMeetingEnded(onEnded),
    onInMeetingCallback(onInMeeting) {}

void MeetingServiceEventListener::onMeetingStatusChanged(
    MeetingStatus status, 
    int iResult) {
    
    switch (status) {
    case MEETING_STATUS_IDLE:
        std::cout << "Meeting status: IDLE" << std::endl;
        break;
    case MEETING_STATUS_CONNECTING:
        std::cout << "Meeting status: CONNECTING" << std::endl;
        if (onMeetingJoined) onMeetingJoined();
        break;
    case MEETING_STATUS_WAITINGFORHOST:
        std::cout << "Meeting status: WAITING FOR HOST" << std::endl;
        break;
    case MEETING_STATUS_INMEETING:
        std::cout << "Meeting status: IN MEETING" << std::endl;
        if (onInMeetingCallback) onInMeetingCallback();
        break;
    case MEETING_STATUS_DISCONNECTING:
        std::cout << "Meeting status: DISCONNECTING" << std::endl;
        break;
    case MEETING_STATUS_RECONNECTING:
        std::cout << "Meeting status: RECONNECTING" << std::endl;
        break;
    case MEETING_STATUS_FAILED:
        std::cerr << "Meeting status: FAILED (code: " << iResult << ")" << std::endl;
        if (onMeetingEnded) onMeetingEnded();
        break;
    case MEETING_STATUS_ENDED:
        std::cout << "Meeting status: ENDED" << std::endl;
        if (onMeetingEnded) onMeetingEnded();
        break;
    default:
        std::cout << "Meeting status: UNKNOWN (" << status << ")" << std::endl;
    }
}

void MeetingServiceEventListener::onMeetingStatisticsWarningNotification(
    StatisticsWarningType type) {
    std::cout << "Meeting statistics warning: " << type << std::endl;
}

void MeetingServiceEventListener::onMeetingParameterNotification(
    const MeetingParameter* param) {
    if (param) {
        std::cout << "Meeting parameter notification" << std::endl;
    }
}

void MeetingServiceEventListener::onSuspendParticipantsActivities() {
    std::cout << "Participants activities suspended" << std::endl;
}

void MeetingServiceEventListener::onAICompanionActiveChangeNotice(bool isActive) {
    std::cout << "AI Companion " << (isActive ? "activated" : "deactivated") << std::endl;
}
```

#### MeetingRecordingCtrlEventListener.cpp

```cpp
#include "MeetingRecordingCtrlEventListener.h"
#include <iostream>

void MeetingRecordingCtrlEventListener::onRecordingStatus(RecordingStatus status) {
    switch (status) {
    case Recording_Start:
        std::cout << "Recording started" << std::endl;
        break;
    case Recording_Stop:
        std::cout << "Recording stopped" << std::endl;
        break;
    case Recording_DiskFull:
        std::cerr << "Recording stopped - disk full" << std::endl;
        break;
    case Recording_Pause:
        std::cout << "Recording paused" << std::endl;
        break;
    case Recording_Connecting:
        std::cout << "Recording connecting" << std::endl;
        break;
    default:
        std::cout << "Recording status: " << status << std::endl;
    }
}

void MeetingRecordingCtrlEventListener::onRecordPrivilegeChanged(bool bCanRec) {
    std::cout << "Recording privilege: " << (bCanRec ? "granted" : "revoked") << std::endl;
}

void MeetingRecordingCtrlEventListener::onCloudRecordingStatus(RecordingStatus status) {
    std::cout << "Cloud recording status: " << status << std::endl;
}

void MeetingRecordingCtrlEventListener::onRecordingPrivilegeRequestStatus(
    RequestRecPrivilegeStatus status) {
    std::cout << "Recording privilege request status: " << status << std::endl;
}

void MeetingRecordingCtrlEventListener::onLocalRecordingPrivilegeRequestStatus(
    RequestLocalRecordingStatus status) {
    std::cout << "Local recording privilege request status: " << status << std::endl;
}

void MeetingRecordingCtrlEventListener::onLocalRecordingPrivilegeResponse(
    bool bAccept) {
    std::cout << "Local recording privilege " 
              << (bAccept ? "accepted" : "denied") << std::endl;
}

void MeetingRecordingCtrlEventListener::onCustomizedLocalRecordingSourceNotification(
    ICustomizedLocalRecordingLayoutHelper* layout_helper) {
    std::cout << "Customized local recording source notification" << std::endl;
}
```

## Raw Data Requirements

### Recording Permission

Raw data access requires one of:
1. **Host** status
2. **Co-host** status  
3. **Recording permission** from host
4. **Recording token** (app_privilege_token)

```cpp
bool CheckAndStartRawRecording() {
    IMeetingRecordingController* recordCtrl = 
        meetingService->GetMeetingRecordingController();
    
    if (!recordCtrl) {
        std::cerr << "Failed to get recording controller" << std::endl;
        return false;
    }
    
    SDKError canStart = recordCtrl->CanStartRecording(false, 0);
    
    if (canStart == SDKERR_SUCCESS) {
        SDKError err = recordCtrl->StartRawRecording();
        if (err == SDKERR_SUCCESS) {
            std::cout << "Raw recording started" << std::endl;
            return true;
        } else {
            std::cerr << "StartRawRecording failed: " << err << std::endl;
            return false;
        }
    } else {
        std::cout << "Need host/cohost/recording permission" << std::endl;
        std::cout << "Requesting recording privilege..." << std::endl;
        recordCtrl->RequestLocalRecordingPrivilege();
        return false;
    }
}
```

### Video Resolutions

```cpp
// Available resolutions
videoHelper->setRawDataResolution(ZoomSDKResolution_90P);    // 160x90
videoHelper->setRawDataResolution(ZoomSDKResolution_180P);   // 320x180
videoHelper->setRawDataResolution(ZoomSDKResolution_360P);   // 640x360
videoHelper->setRawDataResolution(ZoomSDKResolution_720P);   // 1280x720
videoHelper->setRawDataResolution(ZoomSDKResolution_1080P);  // 1920x1080
```

### Audio Format

- **Format**: PCM (raw, uncompressed)
- **Sample Rate**: 32000 Hz (typical)
- **Channels**: Mono (1) or Stereo (2)
- **Bit Depth**: 16-bit
- **Byte Order**: Little-endian

## API Reference

### InitParam Structure

```cpp
struct tagInitParam {
    const wchar_t* strWebDomain;        // "https://zoom.us"
    const wchar_t* strSupportUrl;       // Support URL
    SDK_LANGUAGE_ID emLanguageID;       // LANGUAGE_English, etc.
    bool enableGenerateDump;            // Enable crash dump
    bool enableLogByDefault;            // Enable logging
    unsigned int uiLogFileSize;         // Log file size (MB, default: 5)
    const wchar_t* strLogFileFolder;    // Custom log folder path
    RawDataOptions rawdataOpts;         // Raw data options
    ConfigurableOptions obConfigOpts;   // Config options
};
```

### IAuthService Methods

| Method | Description | Returns |
|--------|-------------|---------|
| `SetEvent(IAuthServiceEvent*)` | Set auth callback | `SDKError` |
| `SDKAuth(AuthContext&)` | Authenticate with JWT | `SDKError` |
| `GetAuthResult()` | Get auth status | `AuthResult` |
| `LogOut()` | Logout | `SDKError` |
| `GetAccountInfo()` | Get account info | `IAccountInfo*` |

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
    const wchar_t* userName;            // Display name
    const wchar_t* psw;                 // Meeting password
    const wchar_t* vanityID;            // Personal link name
    const wchar_t* customer_key;        // Customer key
    const wchar_t* webinarToken;        // Webinar token
    const wchar_t* userZAK;             // Zoom Access Key
    const wchar_t* app_privilege_token; // App privilege token (for raw data)
    const wchar_t* onBehalfToken;       // On behalf token
    bool isVideoOff;                    // Start with video off
    bool isAudioOff;                    // Start with audio off
    bool isDirectShareDesktop;          // Share desktop directly
    bool isAudioAutoConnect;            // Auto-connect to audio
    bool isAutoRecording;               // Auto-start recording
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

**Video Format:**
- YUV420 (I420) planar format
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
| `SDKERR_WRONG_USAGE` | Wrong API usage |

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
| `MEETING_STATUS_DISCONNECTING` | Disconnecting |

## Troubleshooting

### Common Build Errors

#### Error: Cannot open include file 'json/json.h'

**Cause**: jsoncpp include path not configured

**Fix**:
1. Ensure vcpkg installed jsoncpp: `.\vcpkg install jsoncpp:x64-windows`
2. Add to **Additional Include Directories**:
   ```
   C:\vcpkg\packages\jsoncpp_x64-windows\include
   ```
3. Or in Project Properties → vcpkg → Use vcpkg manifest: Yes

#### Error: unresolved external symbol "InitSDK"

**Cause**: sdk.lib not linked

**Fix**:
1. Add to **Additional Library Directories**:
   ```
   $(SolutionDir)SDK\$(PlatformTarget)\lib
   ```
2. Add to **Additional Dependencies**:
   ```
   sdk.lib
   ```

#### Error: sdk.dll not found when running

**Cause**: DLLs not copied to output directory

**Fix**: Add Post-Build Event:
```cmd
xcopy /Y /D "$(SolutionDir)SDK\$(PlatformTarget)\bin\*.*" "$(OutDir)"
```

### Runtime Errors

#### Error: InitSDK returns SDKERR_INTERNAL_ERROR

**Cause**: Invalid SDK initialization parameters or missing DLLs

**Fix**:
1. Ensure all SDK DLLs are in the same directory as .exe
2. Check InitParam values are valid
3. Ensure strWebDomain is "https://zoom.us"

#### Error: SDKAuth returns AUTHRET_JWTTOKENWRONG

**Cause**: Invalid JWT token

**Fix**:
1. Verify JWT token is correctly generated with SDK Key and Secret
2. Check token expiration time (iat and exp)
3. Ensure meeting number in JWT matches meeting number in join request
4. See [authorization.md](../../references/authorization.md) for JWT generation

#### Error: Join returns SDKERR_INVALID_PARAMETER

**Cause**: Invalid join parameters

**Fix**:
1. Verify meeting number is correct UINT64
2. Check meeting password is valid
3. Ensure userName is not empty
4. Convert strings to wchar_t* correctly:
   ```cpp
   std::wstring userName = L"Bot User";
   params.userName = userName.c_str();
   ```

#### Cannot start raw recording

**Cause**: No recording permission

**Fix**:
1. Wait for host to grant recording permission
2. Use `RequestLocalRecordingPrivilege()` to request permission
3. Or use `app_privilege_token` in JoinParam:
   ```cpp
   params.app_privilege_token = recording_token.c_str();
   ```
4. Or join as host using `onBehalfToken`

### Video/Audio Issues

#### YUV video file is corrupted when played

**Cause**: Mixed resolutions or incorrect parameters

**Fix**:
1. Check console output for resolution changes
2. Create new file when resolution changes
3. Verify ffmpeg command matches actual resolution:
   ```cmd
   ffmpeg -video_size 1280x720 -pixel_format yuv420p -f rawvideo -i output.yuv output.mp4
   ```

#### Audio file has no sound

**Cause**: Wrong audio format parameters

**Fix**:
1. Check audio sample rate: `data->GetSampleRate()`
2. Verify channel count: `data->GetChannelNum()`
3. Use correct ffmpeg parameters:
   ```cmd
   ffplay -f s16le -ar 32000 -ac 1 audio.pcm
   ```

#### Video subscription fails

**Cause**: Not in meeting or no recording permission

**Fix**:
1. Ensure you're in meeting (`MEETING_STATUS_INMEETING`)
2. Start raw recording first: `StartRawRecording()`
3. Check recording permission: `CanStartRecording()`
4. Subscribe after recording started

## Cleanup

```cpp
void CleanSDK() {
    // Unsubscribe from raw data
    if (videoHelper) {
        videoHelper->unSubscribe();
        videoHelper = nullptr;
    }
    
    if (audioHelper) {
        audioHelper->unSubscribe();
        audioHelper = nullptr;
    }
    
    // Destroy services
    if (authService) {
        DestroyAuthService(authService);
        authService = nullptr;
    }
    
    if (meetingService) {
        DestroyMeetingService(meetingService);
        meetingService = nullptr;
    }
    
    // Clean up SDK
    CleanUPSDK();
}
```

## Docker Support (Windows Containers)

### Dockerfile

```dockerfile
# Use Windows Server Core
FROM mcr.microsoft.com/windows/servercore:ltsc2022

# Install Visual C++ Redistributables
ADD https://aka.ms/vs/17/release/vc_redist.x64.exe C:\vcredist.exe
RUN C:\vcredist.exe /install /quiet /norestart

# Copy your application
WORKDIR C:\app
COPY SDK C:\app\SDK
COPY x64\Release\YourApp.exe C:\app\
COPY config.json C:\app\

CMD ["C:\\app\\YourApp.exe"]
```

**Note**: Windows containers require Windows-based Docker host. GUI applications are supported but won't display UI.

## Authentication Requirements (2026 Update)

> **Important**: Beginning **March 2, 2026**, apps joining meetings outside their account must be authorized.

Options:
- **App Privilege Token (OBF)** - Recommended for bots (`app_privilege_token`)
- **ZAK Token** - Zoom Access Key (`userZAK`)
- **On Behalf Token** - For specific use cases (`onBehalfToken`)

See [bot-authentication.md](../../references/bot-authentication.md) for details.

## Resources

- **Official docs**: https://developers.zoom.us/docs/meeting-sdk/windows/
- **API Reference**: https://marketplacefront.zoom.us/sdk/meeting/windows/annotated.html
- **Sample code**: https://github.com/zoom/meetingsdk-windows-raw-recording-sample
- **Developer forum**: https://devforum.zoom.us/
````

</details>
