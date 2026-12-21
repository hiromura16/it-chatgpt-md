# 会議SDK（Windows）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/SKILL.md`

## 定義情報

- 登録名　`zoom-meeting-sdk-windows`
用途
  Windows用のZoom会議SDK - ネイティブC++ SDK for WindowsデスクトップにZoom会議を埋め込む
  アプリケーション。 未加工ビデオ/オーディオデータ、ヘッドレス ボットおよび深いの注文のUIの建築を支えて下さい
  会議機能と統合。SDKアーキテクチャパターンとWindowsメッセージループ処理が含まれています。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「暗闇の窓」
  - 「窓会議sdk」
  - 「窓会議ボット」
  - 「c++会議SDKウィンドウ」
  - 「カスタムui会議窓」


# Zoom会議SDK(Windows)

ネイティブC++の統合とヘッドレスボット用のWindowsデスクトップアプリケーションにZoom会議機能を埋め込む。

## ZoomSDKに新規参入

**SDK をマスターする最速の方法:**

1. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - ユニバーサルパターンを35以上の機能で学習
2. [認証パターン](examples/authentication-pattern.md) - ワーキングボットのミーティングを準備する
3. [Windowsメッセージループ](troubleshooting/windows-message-loop.md) - 火災が起きない1つの理由のコールバックを修正

**カスタムUIの構築**
- [カスタムUIアーキテクチャ](concepts/custom-ui-architecture.md) - 実際に動作するSDKのレンダリング方法(子供HWND、D3Dなど)
- [カスタムUIビデオレンダリング例](examples/custom-ui-video-rendering.md) - 完全な作業コード
- [SDK レンダリング対セルフレンダリング](concepts/custom-ui-vs-raw-data.md) - 正しいアプローチを選択する
- [カスタムUIインターフェイスメソッド](references/interface-methods.md) - 全部 13 個の必須仮想メソッド

**問題がありますか?**
- エラーをビルドする → [エラーガイドを作成する](troubleshooting/build-errors.md)
- コールバックが発砲しない → [Windowsメッセージループ](troubleshooting/windows-message-loop.md)
- クイック診断 → [よくある問題](troubleshooting/common-issues.md)
- 性能・サービス品質 → [サービス品質.md](examples/service-quality.md)
- 導入ノート → [deployment.md](references/deployment.md)
- git bashからMSBuild → [エラーガイドを作成する](troubleshooting/build-errors.md)
- 完全な運行 → [SKILL.md](SKILL.ja.md)

## 前提条件

- ミーティングSDK認証情報(クライアントID&シークレット)でZoomアプリ
- ビジュアルスタジオ 2019/2022以降
- Windows 10以降
- C++開発環境
- 依存関係管理のためのvcpkg

> **認証のヘルプが必要ですか?** JWTトークン生成の [zoom-oauth](../../oauth/SKILL.ja.md) スキルを参照してください。

## プロジェクト環境と学習

> **IMPORTANT** : これらは、実際のプロジェクト経験から、ハード・ウォンの好みです。新しいプロジェクトを作成するときに、これらに従ってください。

### CMakeを使用しないでください。 ネイティブビジュアルスタジオを使用する `.vcxproj`

**常に、ネイティブビジュアルスタジオ`.sln` + `.vcxproj`プロジェクトを作成します。** , CMake プロジェクトではなく. 理由:
- Windows C++開発者向けより規格的で親しみやすい
- 開発者は`.sln`をダブルクリックして、Visual Studioですぐに開くことができます。
- プロジェクトの設定(ダイバー、libダイバー、プリプロセッサーを定義する)は、VSプロパティページUIで表示および編集が容易です。
- 追加のCMakeツーリングや設定のステップは必要ありません
- 開発者が理解し、維持することができるように、友人や簡単に

### `config.json` ソリューションエクスプローラーで表示する必要があります

`config.json` ファイル (`sdk_jwt`、`meeting_number`、 `passcode`) は、次のファイルでなければなりません。
1. **.vcxproj` に含まれている** として `&lt;None>` アイテムと `&lt;CopyToOutputDirectory>PreserveNewest&lt;/CopyToOutputDirectory>`
2. **設定フィルタに置かれる** で、 `.vcxproj.filters` なので、ソリューションエクスプローラーの「Config」フォルダの下に表示されます。
3. **簡単に編集可能** 開発者が直接ソリューションエクスプローラーから — 決してファイルエクスプローラーでそれを捜す必要はありません

例 `.vcxproj` エントリー:
``````text
<ItemGroup>
  <None Include="config.json">
    <CopyToOutputDirectory>PreserveNewest</CopyToOutputDirectory>
  </None>
</ItemGroup>
``````

例 `.vcxproj.filters` エントリー:
``````text
<ItemGroup>
  <Filter Include="Config">
    <UniqueIdentifier>{GUID-HERE}</UniqueIdentifier>
  </Filter>
</ItemGroup>
<ItemGroup>
  <None Include="config.json">
    <Filter>Config</Filter>
  </None>
</ItemGroup>
``````

## 概要

Windows SDKは、以下のために設計された**C++ネイティブSDK**です。
- **デスクトップアプリケーション** - 完全なUI制御を備えたネイティブWindowsアプリ
- **ヘッドレスボット** - UIなしで会議に参加
- **未加工媒体のアクセス** - オーディオ/ビデオストリームのキャプチャ/送信
- **ローカル録画** - ローカルまたはクラウドへの記録会議

### 主要建築情報

SDK は、すべての機能に対して **ユニバーサル3段パターン** を追記します。
1. **コントローラーを入手** (歌手): `meetingService->Get[Feature]Controller()`
2. **イベントリスナーの実装**: `class MyListener : public I[Feature]Event { ... }`
3. **会員登録・利用** : `controller->SetEvent(listener)` メソッドを呼び出します

**あらゆる機能に対応** : 音声、ビデオ、チャット、録音、参加者、画面共有、ブレイクアウトルーム、ウェビナー、Q&A、ポーリング、ホワイトボード、および20以上の機能!

詳しく見る: [SDK 建築パターンガイド](concepts/sdk-architecture-pattern.md)

## 最初の手順

### 1. Windows SDKのダウンロード

からダウンロード [Zoomマーケットプレイス](https://marketplace.zoom.us/) :
- エキストラ `zoom-meeting-sdk-windows_x86_64-{version}.zip`

### 2. セットアッププロジェクト構造

``````text
your-project/
  YourApp/
    SDK/
      x64/
        bin/ # DLL ファイルと依存関係
        h/ # ヘッダーファイル
        lib/ # sdk.lib の一覧
      x86/
        bin/
        h/
        lib/
    YourApp.cpp
    YourApp.vcxproj
    config.json
``````

SDK ファイルのコピー:
``````text
xcopy /E /I sdk-package\x64 your-project\YourApp\SDK\x64\
xcopy /E /I sdk-package\x86 your-project\YourApp\SDK\x86\
``````

### 3. 依存関係(vcpkg)を取付けて下さい

``````text
# vcpkg をインストール
git clone https://github.com/Microsoft/vcpkg.git C:\vcpkg
cd C:\vcpkg
.\bootstrap-vcpkg.bat
.\vcpkg integrate install

# 依存関係のインストール
.\vcpkg install jsoncpp:x64-windows
.\vcpkg install curl:x64-windows
``````

### 4. ビジュアルスタジオプロジェクトの設定

**プロジェクトプロパティ → C/C++ → 一般 → 追加のディレクトリーを含む:**
``````text
$(ソリューションDir)SDK\$(PlatformTarget)\h
C:\vcpkg\packages\ jsoncpp_x64-windows \ 含まれる
C:\vcpkg\packages\ curl_x64-windows \ 含まれる
``````

**プロジェクトプロパティ → リンガー → 一般 → 追加ライブラリディレクトリ:**
``````text
$(ソリューションDir)SDK\$(PlatformTarget)\lib
``````

**プロジェクトプロパティ → リンカ → 入力 → 追加依存関係:**
``````text
sdk.lib
``````

**ポストビルイベント** (出力するコピーDLL):
``````text
xcopy /Y /D "$(SolutionDir)SDK\$(PlatformTarget)\bin\*.*" "$(OutDir)"
``````

### 5. 認証情報の設定

作成する `config.json` :
``````text
{
  "sdk_jwt": "YOUR_JWT_TOKEN",
  "meeting_number": "1234567890",
  "passcode": "password123",
  "zak": ""
}
``````

### 6. ビルド & 実行

- Visual Studio のオープンソリューション
- x64 または x86 の設定を選択
- F5を押してビルドして実行します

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

**✨ ️** : Windows メッセージループやコールバックを追加しても、火がつかない!
``````text
while (!done) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
``````
参照: [Windowsメッセージループガイド](troubleshooting/windows-message-loop.md)

## コード例

> **REST Pro ヒント** : これらは最小限の例です。 完全なテストコードについては、以下を参照してください。
> - [認証パターン](examples/authentication-pattern.md) - 完全なauthワークフロー
> - [未加工ビデオ捕獲](examples/raw-video-capture.md) - 完全なビデオキャプチャ
> - [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - 任意の機能を実行

### 重要:順序を含んで下さい

**CRITICAL** : この順序でヘッダを含んだり、ビルドエラーが発生したりします。

``````text
#include <windows.h>      // まずは
#include <cstdint>         // 秒間(SDKヘッダー使用) uint32_t )
// ...他の標準ヘッダー...
#include <zoom_sdk.h>
#include <meeting_service_components/meeting_audio_interface.h>  // 参加者募集中!
#include <meeting_service_components/meeting_participants_ctrl_interface.h>
``````

参照: [エラーガイドを作成する](troubleshooting/build-errors.md) すべての依存性修正用。

### 1. SDKの初期化

``````text
#include <windows.h>
#include <cstdint>
#include <zoom_sdk.h>

using namespace ZOOM_SDK_NAMESPACE;

bool InitMeetingSDK() {
    InitParam initParam;
    initParam.strWebDomain = L"https://zoom.us";
    initParam.strSupportUrl = L"https://zoom.us";
    initParam.emLanguageID = LANGUAGE_English;
    initParam.enableLogByDefault = true;
    initParam.enableGenerateDump = true;
    
    SDKError err = InitSDK(initParam);
    if (err != SDKERR_SUCCESS) {
        std::wcout << L"InitSDK failed: " << err << std::endl;
        return false;
    }
    return true;
}
``````

### 2. JWT で認証

``````text
#include <windows.h>
#include <cstdint>
#include <auth_service_interface.h>
#include "AuthServiceEventListener.h"

IAuthService* authService = nullptr;

void OnAuthenticationComplete() {
    std::cout << "Authentication successful!" << std::endl;
    JoinMeeting();  // 会議に参加してもらう
}

bool AuthenticateSDK(const std::wstring& jwtToken) {
    CreateAuthService(&authService);
    if (!authService) return false;
    
    // イベントリスナー BEFORE が SDKAuth を呼び出した設定
    authService->SetEvent(new AuthServiceEventListener(&OnAuthenticationComplete));
    
    // JWT で認証
    AuthContext authContext;
    authContext.jwt_token = jwtToken.c_str();
    
    SDKError err = authService->SDKAuth(authContext);
    if (err != SDKERR_SUCCESS) {
        std::wcout << L"SDKAuth failed: " << err << std::endl;
        return false;
    }
    
    // クリスティック:メッセージループやコールバックを追加しても火がつかない!
    // 完全な例を参照してください。:例/認証パターン.md
    
    return true;
}
``````

**AuthServiceEventListener.h: リリース**
``````text
#include <windows.h>
#include <cstdint>
#include <auth_service_interface.h>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

class AuthServiceEventListener : public IAuthServiceEvent {
public:
    AuthServiceEventListener(void (*onComplete)()) 
        : onAuthComplete(onComplete) {}
    
    void onAuthenticationReturn(AuthResult ret) override {
        if (ret == AUTHRET_SUCCESS && onAuthComplete) {
            onAuthComplete();
        } else {
            std::cout << "Auth failed: " << ret << std::endl;
        }
    }
    
    // 純粋な仮想メソッド(合計6件)をすべて実装する必要があります。
    void onLoginReturnWithReason(LOGINSTATUS ret, IAccountInfo* info, LoginFailReason reason) override {}
    void onLogout() override {}
    void onZoomIdentityExpired() override {}
    void onZoomAuthIdentityExpired() override {}
#if defined(WIN32)
    void onNotificationServiceStatus(SDKNotificationServiceStatus status, SDKNotificationServiceError error) override {}
#endif

private:
    void (*onAuthComplete)();
};
``````

**完全な作業コードを見る**: [認証パターンガイド](examples/authentication-pattern.md)

### 3. 会議に参加する

``````text
#include <meeting_service_interface.h>
#include "MeetingServiceEventListener.h"

IMeetingService* meetingService = nullptr;

void OnMeetingJoined() {
    std::cout << "Joining meeting..." << std::endl;
}

void OnInMeeting() {
    std::cout << "In meeting now!" << std::endl;
    // 生データキャプチャをここから開始
}

void OnMeetingEnds() {
    std::cout << "Meeting ended" << std::endl;
}

bool JoinMeeting(UINT64 meetingNumber, const std::wstring& password) {
    CreateMeetingService(&meetingService);
    if (!meetingService) return false;
    
    // イベントリスナーの設定
    meetingService->SetEvent(
        new MeetingServiceEventListener(&OnMeetingJoined, &OnMeetingEnds, &OnInMeeting)
    );
    
    // 参加パラメータの準備
    JoinParam joinParam;
    joinParam.userType = SDK_UT_WITHOUT_LOGIN;
    
    JoinParam4WithoutLogin& params = joinParam.param.withoutloginuserJoin;
    params.meetingNumber = meetingNumber;
    params.userName = L"Bot User";
    params.psw = password.c_str();
    params.isVideoOff = false;
    params.isAudioOff = false;
    
    SDKError err = meetingService->Join(joinParam);
    if (err != SDKERR_SUCCESS) {
        std::wcout << L"Join failed: " << err << std::endl;
        return false;
    }
    return true;
}
``````

**ミーティングサービスイベントリスナー.h:**
``````text
#include <windows.h>
#include <cstdint>
#include <meeting_service_interface.h>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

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
    
    // 純粋な仮想メソッド(合計9件)をすべて実装する必要があります。
    void onMeetingStatisticsWarningNotification(StatisticsWarningType type) override {}
    void onMeetingParameterNotification(const MeetingParameter* param) override {}
    void onSuspendParticipantsActivities() override {}
    void onAICompanionActiveChangeNotice(bool isActive) override {}
    void onMeetingTopicChanged(const zchar_t* sTopic) override {}
    void onMeetingFullToWatchLiveStream(const zchar_t* sLiveStreamUrl) override {}
    void onUserNetworkStatusChanged(MeetingComponentType type, ConnectionQuality level, unsigned int userId, bool uplink) override {}
#if defined(WIN32)
    void onAppSignalPanelUpdated(IMeetingAppSignalHandler* pHandler) override {}
#endif

private:
    void (*onMeetingJoined)();
    void (*onMeetingEnded)();
    void (*onInMeetingCallback)();
};
``````

**必要な方法をすべて見る**: [インターフェース方法ガイド](references/interface-methods.md)

### 4. 未加工ビデオに加入

``````text
#include <windows.h>
#include <cstdint>
#include <rawdata/zoom_rawdata_api.h>
#include <rawdata/rawdata_renderer_interface.h>
#include <zoom_sdk_raw_data_def.h>  // YUVRawDataI420 のお問い合わせ
#include "ZoomSDKRendererDelegate.h"

IZoomSDKRenderer* videoHelper = nullptr;
ZoomSDKRendererDelegate* videoSource = new ZoomSDKRendererDelegate();

bool StartVideoCapture(uint32_t userId) {
    // STEP1: 生演奏開始(必須)
    IMeetingRecordingController* recordCtrl = 
        meetingService->GetMeetingRecordingController();
    
    SDKError canStart = recordCtrl->CanStartRawRecording();
    if (canStart != SDKERR_SUCCESS) {
        std::cout << "Cannot start recording: " << canStart << std::endl;
        return false;
    }
    
    recordCtrl->StartRawRecording();
    
    // 録音を初期化するのを待ってください
    std::this_thread::sleep_for(std::chrono::milliseconds(500));
    
    // STEP 2: レンダーの作成
    SDKError err = createRenderer(&videoHelper, videoSource);
    if (err != SDKERR_SUCCESS || !videoHelper) {
        std::cout << "createRenderer failed: " << err << std::endl;
        return false;
    }
    
    // STEP3: 解像度の設定とサブスクリプション
    videoHelper->setRawDataResolution(ZoomSDKResolution_720P);
    err = videoHelper->subscribe(userId, RAW_DATA_TYPE_VIDEO);
    if (err != SDKERR_SUCCESS) {
        std::cout << "Subscribe failed: " << err << std::endl;
        return false;
    }
    
    std::cout << "Video capture started! Frames arrive in onRawDataFrameReceived()" << std::endl;
    return true;
}
``````

**ZoomSDKRendererDelegate.h: リリース**
``````text
#include <windows.h>
#include <cstdint>
#include <rawdata/rawdata_renderer_interface.h>
#include <zoom_sdk_raw_data_def.h>
#include <fstream>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

class ZoomSDKRendererDelegate : public IZoomSDKRendererDelegate {
public:
    void onRawDataFrameReceived(YUVRawDataI420* data) override {
        if (!data) return;
        
        // YUV420(I420)フォーマット:Y平面+U平面+V平面
        int width = data->GetStreamWidth();
        int height = data->GetStreamHeight();
        
        // バッファサイズを計算する
        // Y =フル解像度、U / V =四半期ごとの解像度
        size_t ySize = width * height;
        size_t uvSize = ySize / 4;  // (幅/2) * (高さ/2)
        
        // 寸法:幅 * 高さ * 1.5 バイト
        
        // 保存ファイル (再生: ffplay -f rawvideo -pixel_format yuv420p -video_size 1280x720 output.yuv)
        std::ofstream outputFile("output.yuv", std::ios::binary | std::ios::app);
        outputFile.write(data->GetYBuffer(), ySize);    // 明るさ
        outputFile.write(data->GetUBuffer(), uvSize);   // 青色差分
        outputFile.write(data->GetVBuffer(), uvSize);   // 赤い拡散
        outputFile.close();
    }
    
    void onRawDataStatusChanged(RawDataStatus status) override {
        std::cout << "Raw data status: " << status << std::endl;
    }
    
    void onRendererBeDestroyed() override {
        std::cout << "Renderer destroyed" << std::endl;
    }
};
``````

**完全なビデオキャプチャガイド**: [未加工ビデオ キャプチャガイド](examples/raw-video-capture.md)

### 5. 生の音声を購読して下さい

``````text
#include <rawdata/rawdata_audio_helper_interface.h>

class ZoomSDKAudioRawDataDelegate : public IZoomSDKAudioRawDataDelegate {
public:
    void onMixedAudioRawDataReceived(AudioRawData* data) override {
        // PCM の音声処理(参加者全員が混在)
        std::ofstream pcmFile("audio.pcm", std::ios::binary | std::ios::app);
        pcmFile.write((char*)data->GetBuffer(), data->GetBufferLen());
        pcmFile.close();
    }
    
    void onOneWayAudioRawDataReceived(AudioRawData* data, uint32_t node_id) override {
        // 特定の参加者から音声を処理する
    }
};

// 音声を購読する
IZoomSDKAudioRawDataHelper* audioHelper = GetAudioRawdataHelper();
audioHelper->subscribe(new ZoomSDKAudioRawDataDelegate());
``````

### 6. 主メッセージループ(CRITICAL!)

**✨このうちに、お返事が無事に!**

``````text
#include <windows.h>
#include <thread>
#include <chrono>

int main() {
    // 初期化COM
    CoInitialize(NULL);
    
    // 設定をロードし、初期化
    LoadConfig();
    InitMeetingSDK();
    AuthenticateSDK(sdk_jwt);
    
    // CRITICAL:SDKコールバック用のWindowsメッセージループ
    // SDK は Windows メッセージ ポンプを使用してコールバックをディスパッチします
    // 何もなければ、コールバックはキューに入れられますが、火を燃やさない!
    MSG msg;
    while (!g_exit) {
        // Windowsメッセージの送信をすべて処理する
        while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
            if (msg.message == WM_QUIT) {
                g_exit = true;
                break;
            }
            TranslateMessage(&msg);
            DispatchMessage(&msg);
        }
        
        // 忙しい待ち時間を避けるために小さな睡眠
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
    
    // クリーンアップ
    CleanSDK();
    CoUninitialize();
    
    return 0;
}
``````

**メッセージループが重要な理由** : SDK は、Windows COM/messaging を非同期コールバックに使用します。 `PeekMessage()` なし、SDK キューメッセージが返されますが、取得/ディスパッチされることはありませんので、コールバックは実行しません。

**メッセージループのない症状**:
- 認証タイムアウト(有効なJWTと併用しても)
- 会議の参加タイムアウト
- コールバックイベントの火災はありません
- ネットワーク/ユースの問題のような問題だが、メッセージループの問題

**詳しい説明を見る**: [Windowsメッセージループガイド](troubleshooting/windows-message-loop.md)

## 一般的な問題とソリューション

| 問題 | 解決方法 |
|-------|----------|
| **コールバックは火をつけません/Authタイムアウト** | Windows メッセージ ループを追加 → [ガイド](troubleshooting/windows-message-loop.md) |
| **`uint32_t`/`AudioType` エラー** | 修正は、注文→[ガイド](troubleshooting/build-errors.md)を含みます |
| **クラスのエラーを抽象化** | すべての仮想メソッドを実装する → [ガイド](references/interface-methods.md) |
| **[feature] の実装方法** | ユニバーサルパターンをフォローする → [ガイド](concepts/sdk-architecture-pattern.md) |
| **認証が失敗する** | JWTトークンとエラーコードをチェック → [ガイド](troubleshooting/common-issues.md) |
| **受け取られるビデオ フレーム無し** | コールスタートレイレコーディング() 最初 → [ガイド](examples/raw-video-capture.md) |

**トラブルシューティングを完了**: [共通課題ガイド](troubleshooting/common-issues.md)

## どんな機能も実装する方法

SDK は **35以上の機能コントローラー** (オーディオ、ビデオ、チャット、録音、参加者、画面共有、ブレイクアウトルーム、ウェビナー、Q&A、ポーリング、ホワイトボード、キャプション、AIコンパニオンなど)

**すべての機能に使用できるユニバーサルパターン:**

1. **コントローラーを入手** (シングルトン):
``````text
   IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();
   IMeetingChatController* chatCtrl = meetingService->GetMeetingChatController();
   // ... 33 コントローラーが利用可能
``````

2. **イベントリスナーの実装**(observer パターン):
``````text
   class MyAudioListener : public IMeetingAudioCtrlEvent {
       void onUserAudioStatusChange(IList<IUserAudioStatus*>* lst) override {
           // オーディオイベントへの反応
       }
       // ... 必要なすべてのメソッドを実装する
   };
``````

3. **会員登録・利用**:
``````text
   audioCtrl->SetEvent(new MyAudioListener());
   audioCtrl->MuteAudio(userId, true);  // 機能の使用
``````

**完全なガイドの例**: [SDK 建築パターン](concepts/sdk-architecture-pattern.md)

## 利用可能な例

| 例 | 説明 |
|---------|-------------|
| **SkeletonDemo** | 参加最小限ミーティング - ここから開始 |
| **GetVideoRawData** | 生のビデオストリームを購読 |
| **GetAudioRawData** | 生のオーディオストリームを購読 |
| **SendVideoRawData** | バーチャルカメラとしてカスタムビデオを送信する |
| **SendAudioRawData** | 仮想マイクとしてカスタムオーディオを送信する |
| **GetShareRawData** | キャプチャ画面共有コンテンツ |
| **LocalRecording** | ローカルMP4録画 |
| **ChatDemo** | チャット機能の浸透 |
| **CaptionDemo** | クローズドキャプション/ライブトランスクリプション |
| **BreakoutDemo** | ブレイクアウトルーム管理 |

## 詳細な参照

### ビジョン・コンセプト(START HERE!)
- [concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md) - **ANY機能の実装のためのユニバーサルパターン** - このロック解除をSDK全体で理解!

### 完全な例
- [examples/authentication-pattern.md](examples/authentication-pattern.md) - JWTトークンを使用した完全な作業認証
- [examples/raw-video-capture.md](examples/raw-video-capture.md) - YUV420 ビデオキャプチャー(詳細なフォーマット説明付き)

### ☑ トラブルシューティングガイド
- [troubleshooting/windows-message-loop.md](troubleshooting/windows-message-loop.md) - **なぜコールバックが火をつけないのか** (MOST CRITICAL!)
- [troubleshooting/build-errors.md](troubleshooting/build-errors.md) - SDK ヘッダー依存関係の問題と修正
- [troubleshooting/common-issues.md](troubleshooting/common-issues.md) - 迅速な診断ワークフローとエラーコードテーブル

### ⊙ リファレンス
- [references/interface-methods.md](references/interface-methods.md) - 必要なすべての仮想メソッドを実装する方法
- [references/windows-reference.md](references/windows-reference.md) - 依存関係、ビジュアルスタジオのセットアップ
- [../references/authorization.md](../references/authorization.md) - SDK JWT 生成
- [../references/bot-authentication.md](../references/bot-authentication.md) - ボットトークンタイプ(ZAK、OBF、JWT)

### ガイドの目的
- [../references/breakout-rooms.md](../references/breakout-rooms.md) - プログラマティックブレイクアウトルーム管理
- [../references/ai-companion.md](../references/ai-companion.md) - AIコンパニオン制御

## サンプルリポジトリ

| リポジトリ | 説明 |
|------------|-------------|
| [meetingsdk-windows-raw-recording-sample](https://github.com/zoom/meetingsdk-windows-raw-recording-sample) | 公式の生データキャプチャサンプル |
| [meetingsdk-windows-local-recording-sample](https://github.com/zoom/meetingsdk-windows-local-recording-container-sample) | Docker でローカル録画 |

## 未加工ビデオ/オーディオファイル再生

未加工 YUV/PCM ファイルにはヘッダがないので、明示的にフォーマットを指定する必要があります。

### 未加工 YUV のビデオをすること
``````text
ffplay -video_size 1280x720 -pixel_format yuv420p -f rawvideo output.yuv
``````

### YUVをMP4に変換する
``````text
ffmpeg -video_size 1280x720 -pixel_format yuv420p -f rawvideo -i output.yuv -c:v libx264 output.mp4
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
ffmpeg -video_size 1280x720 -pixel_format yuv420p -f rawvideo -i output.yuv ^
       -f s16le -ar 32000 -ac 1 -i audio.pcm ^
       -c:v libx264 -c:a aac -shortest output.mp4
``````

**主旗:**
| フラッグシップ | 説明 |
|------|-------------|
| `-video_size WxH` | フレーム次元(例えば、1280x720) |
| `-pixel_format yuv420p` | I420/YUV420平面フォーマット |
| `-f rawvideo` | 未加工ビデオ入力(容器無し) |
| `-f s16le` | 署名 16ビットの小さなエンドウ豆PCM |
| `-ar 32000` | サンプルレート(Zoomは32kHz) |
| `-ac 1` | Mono (ステレオ用 `-ac 2` を使用) |

## 認証要件 (2026 更新)

> **重要** : 開始 **2026年3月2日** 、アカウントの外部にミーティングに参加するアプリは承認されなければなりません。

以下のいずれかを使用する:
- **App Privilegeトークン(OBF)** - ボット( `app_privilege_token` JoinParam で)推奨
- **ZAKトークン** - Zoomアクセスキー ( `userZAK` JoinParam で)
- **Behalfトークン** - 特定のユースケース( `onBehalfToken` JoinParam で)

## ⊙ 完全なドキュメントライブラリ

このスキルは、現実世界デバッグから作成された包括的なガイドを含みます。

### ここからスタート
- [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - マスター文書:ANY機能のユニバーサルパターン
- [SKILL.md](SKILL.ja.md) - 完全なナビゲーションガイド

### 会員資格

**コアコンセプト:**
- [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - どの機能が動作するか(シングルトン+オブザーバーパターン)

**完全な例:**
- [認証パターン](examples/authentication-pattern.md) - すべてのコードでJWTのauthを操作する
- [未加工ビデオ捕獲](examples/raw-video-capture.md) - YUV420 ビデオキャプチャの説明

**トラブルシューティング:**
- [Windowsメッセージループ](troubleshooting/windows-message-loop.md) - **CRITICAL** : コールバックが火をしない理由
- [エラーのビルド](troubleshooting/build-errors.md) - SDK ヘッダー依存性修正
- [よくある問題](troubleshooting/common-issues.md) - クイック診断とエラーコード

**参照:**
- [インターフェイス方法](references/interface-methods.md) - 必要なすべての仮想メソッド(6auth + 9ミーティング)
- [Windows の参照](references/windows-reference.md) - プラットフォームの設定
- [認可](../references/authorization.md) - JWT 生成
- [ボット認証](../references/bot-authentication.md) - ボットトークンタイプ
- [ブレイクアウトルーム](../references/breakout-rooms.md) - ブレイクアウトルームAPI
- [AIコンパニオン](../references/ai-companion.md) - AI機能

### ほとんどの重要な問題(実際のデバッグから)

1. **コールバックが発砲しない** → Windows メッセージループを欠損(問題の99%)
   - 参照: [Windowsメッセージループガイド](troubleshooting/windows-message-loop.md)

2. **エラーの生成** → SDK ヘッダー依存関係 ( `uint32_t` , `AudioType` など)
   - 参照: [エラーガイドを作成する](troubleshooting/build-errors.md)

3. **クラスエラーの抽象化** → 仮想メソッドの実装を欠く
   - 参照: [インターフェース方法ガイド](references/interface-methods.md)

### ▷ キーインサイト

**3ステップパターンを学習したら、35以上の機能のいずれかを実行できます。**
1. コントローラー → 2. イベントリスナー → 3. レジスタと使用を実装

参照: [SDK 建築パターン](concepts/sdk-architecture-pattern.md)

## オフィシャル・リソース

- **公式ドキュメント**: https://developers.zoom.us/docs/meeting-sdk/windows/
- **API リファレンス**: https://marketplacefront.zoom.us/sdk/meeting/windows/annotated.html
- **開発者フォーラム**: https://devforum.zoom.us/
- **SDKのダウンロード**: https://marketplace.zoom.us/

---

**ドキュメントバージョン** : Zoomウィンドウ会議SDK v6.7.2.26830に基づく

**助けを必要として下さいか。** ナビゲーションを完全完了するために、 [SKILL.md](SKILL.ja.md) から開始します。


## から合併 meeting-sdk/windows/SKILL.md

# Windows会議SDK - 完全なドキュメントインデックス

## ◀ クイックスタートパス

**SDK に新しい場合は、次の手順に従ってください。**

1. **建築パターンを読む** → [concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md)
   - これは、すべての機能に適用される普遍的な式を教えます
   - これを理解したら、`.h`ファイルを読み込んで、任意の機能を実装できます。

2. **Fix エラービルド** → [troubleshooting/build-errors.md](troubleshooting/build-errors.md)
   - SDK ヘッダーの依存関係の問題
   - 必須 注文を含む

3. **認証の実装** → [examples/authentication-pattern.md](examples/authentication-pattern.md)
   - 完全な働くJWTの認証コード

4. **コールバックの問題の修正** → [troubleshooting/windows-message-loop.md](troubleshooting/windows-message-loop.md)
   - **CRITICAL** : Windows メッセージループなしでコールバックが消火しない理由
   - 診断する一番難しい問題でした!

5. **仮想メソッドの実装** → [references/interface-methods.md](references/interface-methods.md)
   - 必要なすべてのメソッドの完全なリスト
   - 抽象的なクラスのエラーを回避する方法

6. **キャプチャビデオ(オプション)** → [examples/raw-video-capture.md](examples/raw-video-capture.md)
   - YUV420フォーマット説明
   - 生データキャプチャワークフローの完全化

7. **問題のトラブルシューティング** → [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
   - 速い診断チェックリスト
   - エラーコードテーブル
   - 「Xを見たらY」参照

---

## ドキュメント構造の合理化

``````text
meeting-sdk/windows/
├──SKILL.md # 主力の概要
├──SKILL.md # このファイル - ナビゲーションガイド
│
├──コンセプト/ # 建築のコアパターン
│ ├── sdk-architecture-pattern.md # ファースト・インポテント・ド・
│ │ # ユニバーサル・フォー・アニーの機能
│ ├── シングルトン・ヒアーキシー.md # SDKサービス用ナビゲーションガイド
│ │ # 4 レベルの深層サービスツリー、時/how
│ ├── カスタムUI-アーキテクチュア.md # カスタムUIレンダリングの仕組み
│ # こどもHWND, D3D, レイアウト, イベント
│ └── カスタムui-vs-raw-data.md # SDK-rendered と自動レンダリング
│ # カスタムUIアプローチの決定ガイド
│
├──例/ # 完全な作業コード
│ ├──認証・パターン・md #JWT auth とコードをフルで
│ ├── 生ビデオキャプチャー YUV420 詳細
│ # 録画対ストリーミング、許可
│ ├── カスタムui-video-rendering.md # 動画コンテナでカスタムUI
│ │ # アクティブスピーカー+ギャラリーレイアウト
│ ├── ブレイクアウトルーム。md # 完全ブレイクアウトルームガイド
│ │ # 5 役割, create/manage/join
│ ├── chat.md # チャットメッセージの送信/受信
│ # リッチテキスト、スレッド、ファイル転送
│ ├── カプション・トランスクリプション.md # ライブトランスクリプション&クローズドキャプション
│ 多言語翻訳
│ ├──ローカルレコーディング。md #ローカルMP4録画
│ │ # パーミッションフロー、エンコーダーモニタリング
│ ├── シェアローデータキャプチャー # スクリーン共有の生データキャプチャ
│ # YUV420 フレーム から 共有コンテンツ
│ └── 送信-raw-data.md # Virtual camera/mic/share
│ # カスタム送信 video/audio/share
│
├──トラブルシューティング/ #問題解決ガイド
│ ├── Windows-message-loop.md # CRITICAL - なぜコールバックが失敗するのか
│ ├──ビルド・エラーズ・md # ヘッダー依存関係修正+ MSBuild
│ └── 共通点.md # クイック診断ワークフロー
│
└──参考文献/ # リファレンスドキュメント
    ├── インターフェイスメソッド -methods.md # 必須の仮想メソッド
    │ # Auth(6) + 会議(9) + カスタムUI(13)
    ├── Windows-reference.md # プラットフォームの設定
    ├──認可・md # JWT 生成
    ├── ボット・認証.md # ボットトークンの種類
    ├── ブレイクアウトルーム。md # ブレイクアウトルームの特徴
    └──AIコンパニオン特集
``````

---

## ケース使用による

### ミーティングボットをビルドしたい
1. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - パターンを理解する
2. [認証パターン](examples/authentication-pattern.md) - 会議に参加する
3. [Windowsメッセージループ](troubleshooting/windows-message-loop.md) - コールバックの問題の修正
4. [インターフェイス方法](references/interface-methods.md) - コールバックの実装

### ビルドエラーが発生している
1. [エラーガイドを作成する](troubleshooting/build-errors.md) - SDK ヘッダーの依存関係
2. [インターフェイス方法](references/interface-methods.md) - クラスエラーの抽象化
3. [よくある問題](troubleshooting/common-issues.md) - リンカエラー

### 実行時のエラーが発生します
1. [Windowsメッセージループ](troubleshooting/windows-message-loop.md) - コールバックが発砲しない
2. [認証パターン](examples/authentication-pattern.md) - Auth タイムアウト
3. [よくある問題](troubleshooting/common-issues.md) - エラーコード表

### カスタムUIミーティングアプリをビルドしたい
1. [カスタムUIアーキテクチャ](concepts/custom-ui-architecture.md) - SDK のレンダリングの仕組み
2. [SDK レンダリング対セルフレンダリング](concepts/custom-ui-vs-raw-data.md) - あなたのアプローチを選択する
3. [カスタムUIビデオレンダリング](examples/custom-ui-video-rendering.md) - 完全な作業コード
4. [インターフェイス方法](references/interface-methods.md) - 13 カスタムUI仮想メソッド
5. [エラーガイドを作成する](troubleshooting/build-errors.md) - git bashからMSBuild

### ビデオ/オーディオをキャプチャしたい
1. [未加工ビデオ捕獲](examples/raw-video-capture.md) - 完全なビデオワークフロー
   - 記録対ストリーミングアプローチ
   - 許可要件(ホスト、OAuthトークン)
   - オーディオPCMキャプチャ
2. [生データキャプチャの共有](examples/share-raw-data-capture.md) - スクリーン共有キャプチャ
   - 購読する RAW_DATA_TYPE_SHARE
   - 動的決断をハンドル
3. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - コントローラパターン
4. [よくある問題](troubleshooting/common-issues.md) - 受信したフレームなし

### ブレイクアウトルームを使いたい
1. [ブレイクアウトルームガイド](examples/breakout-rooms.md) - 完全なブレイクアウトルームのワークフロー
   - 5つの役割:クリエイター、管理者、データ、アシスタント、出席者
   - 作成、構成、管理、参加/リーブルーム
2. [よくある問題](troubleshooting/common-issues.md) - ブレイクアウトルームエラーコード

### チャットを実装したい
1. [チャットガイド](examples/chat.md) - 送信/受信メッセージ
   - 豊富なテキストフォーマット(太字、斜面、リンク)
   - プライベートメッセージとスレッド
   - ファイル転送イベント

### ライブトランスクリプションを使いたい
1. [キャプション&トランスクリプションガイド](examples/captions-transcription.md) - ライブトランスクリプション
   - 自動音声テキスト
   - 多言語翻訳
   - マニュアルクローズドキャプション(ホスト機能)

### 会議を録画したい
1. [ローカル録画ガイド](examples/local-recording.md) - ローカルMP4録画
   - 許可ワークフローリクエスト
   - zTscoder.exeエンコーダー監視
   - 画廊の見方とアクティブスピーカー

### 特定の機能を実装したい
1. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - **詳しくはこちら**
2. コントローラを探す `SDK/x64/h/meeting_service_interface.h`
3. ヘッダーの検索 `SDK/x64/h/meeting_service_components/`
4. ユニバーサルパターンに従う: コントローラーをゲット → リスナーを実装 → メソッドを使用する

### SDKアーキテクチャを理解したい
1. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - 完全なアーキテクチャの概要
2. [シングルトン・ヒエルアーキシー](concepts/singleton-hierarchy.md) - サービスツリーのナビゲート (4 レベル)
3. [インターフェイス方法](references/interface-methods.md) - イベントリスナーパターン
4. [認証パターン](examples/authentication-pattern.md) - サービスパターン

---

## ◀ ほとんどの重要な文書

### 1.SDKアーキテクチャパターン(マスタードキュメンテーション)
[concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md)

これは最も重要な文書です。 普遍的な3ステップパターンを教えます:
1. コントローラー(シングルトンパターン)を取得する
2. イベントリスナー(observer パターン)の実装
3. 会員登録・利用

このパターンを理解したら、SDK ヘッダーを読んで、 **35以上の機能のいずれか** を実行できます。

**重要な情報** : ZoomSDKは、完全に一貫したアーキテクチャに従います。すべての機能は同じように動作します。

---

### 2. Windowsメッセージループ(必須)
[troubleshooting/windows-message-loop.md](troubleshooting/windows-message-loop.md)

「メッセージが発砲しない」問題の99%は、Windowsメッセージループを欠落させることによって引き起こされます。 この文書は以下を説明しています:
- SDKが必要とする理由 `PeekMessage()` ループ
- 正しく実装する方法
- コールバックの問題の診断方法

**開発中に見つけにくいバグでした**(〜2時間)

---

### 3. エラーガイドを作成する
[troubleshooting/build-errors.md](troubleshooting/build-errors.md)

SDK ヘッダーはビルドエラーを引き起こす依存のバグがあります。このドキュメントでは、
- 必須 注文を含む
- ミス `&lt;cstdint>` 修正
- ミス `AudioType` 修正
- ミス `YUVRawDataI420` 修正

---

## ドキュメントタイプで

### コンセプト(なぜ、どのように)
- [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - ユニバーサル実装パターン
- [シングルトン・ヒエルアーキシー](concepts/singleton-hierarchy.md) - SDKサービス(4レベル深)のナビゲーションガイド

### 例(完全作業コード)
- [認証パターン](examples/authentication-pattern.md) - JWT認証
- [未加工ビデオ捕獲](examples/raw-video-capture.md) - YUV420でビデオキャプチャ、録画とストリーミング
- [カスタムUIビデオレンダリング](examples/custom-ui-video-rendering.md) - SDK レンダリングされたビデオコンテナ
- [ブレイクアウトルーム](examples/breakout-rooms.md) - 作成、管理、ブレイクアウトルームに参加する
- [チャット](examples/chat.md) - 豊富なフォーマットでメッセージの送受信
- [こだわりとこだわり](examples/captions-transcription.md) - ライブトランスクリプションとクローズドキャプション
- [ローカル録画](examples/local-recording.md) - 許可フローでローカルMP4録画
- [生データキャプチャの共有](examples/share-raw-data-capture.md) - スクリーン共有の生データキャプチャ
- [生データを送信する](examples/send-raw-data.md) - 仮想カメラ、マイク、共有

### トラブルシューティング(プロブレムソルビング)
- [Windowsメッセージループ](troubleshooting/windows-message-loop.md) - コールバックの問題
- [エラーのビルド](troubleshooting/build-errors.md) - 編集の問題
- [よくある問題](troubleshooting/common-issues.md) - クイック診断

### 参照(検索情報)
- [インターフェイス方法](references/interface-methods.md) - 必要な仮想メソッド
- [Windows の参照](references/windows-reference.md) - プラットフォームの設定
- [認可](../references/authorization.md) - JWT 生成
- [ボット認証](../references/bot-authentication.md) - ボットトークン
- [ブレイクアウトルーム](../references/breakout-rooms.md) - ブレイクアウトルームAPI
- [AIコンパニオン](../references/ai-companion.md) - AI機能

---

## ▷ リアル・デバッギングによるキー学習

これらの文書は、非機能Zoom SDKサンプルの実際のデバッグから作成されました。 以下は、主要なインサイトです。

### 重要な発見:

1. **Windowsメッセージループは、MANDATORYです** (オプションではありません)
   - SDK は、コールバック用の Windows メッセージ ポンプを使用します。
   - 何もなければ、コールバックはキューに入れられますが、決して火をつけません
   - 有効なJWTと「認証タイムアウト」としてマニフェスト
   - 参照: [Windowsメッセージループガイド](troubleshooting/windows-message-loop.md)

2. **SDK ヘッダーは依存バグを抱えています**
   - SDK ヘッダーで `#include &lt;cstdint>` を欠損する
   - `meeting_participants_ctrl_interface.h` 含まれていません。 `meeting_audio_interface.h`
   - `rawdata_renderer_interface.h` フォワード宣言のみ `YUVRawDataI420`
   - 参照: [エラーガイドを作成する](troubleshooting/build-errors.md)

3. **注文はCRITICALを含んでいます**
   - `&lt;windows.h>` は、次のものでなければなりません
   - `&lt;cstdint>` 必ずSECOND
   - それからSDKのヘッダーは特定の順序で
   - 参照: [エラーガイドを作成する](troubleshooting/build-errors.md)

4. **仮想メソッドは、実装しなければならない**
   - WIN32条件付きメソッドを含む
   - SDK v6.7.2 では 6 つの方法 + 9 のミーティング方法が必要です
   - 異なるバージョンには異なる要件があります
   - 参照: [インターフェース方法ガイド](references/interface-methods.md)

5. **建築は、美しく一貫した**
   - それぞれの特徴は同じ3ステップパターンに従います。
   - コントローラーは単トンです
   - イベントリスナーは、観察パターンを使用する
   - パターンを学習したら、どんな機能も実装できます。
   - 参照: [SDK 建築パターン](concepts/sdk-architecture-pattern.md)

---

## スキルレベルによる学習パス

### 初心者(Zoom SDKを使用中)
1. 読む [SDK 建築パターン](concepts/sdk-architecture-pattern.md) 全体的な設計を理解する
2. フォロー [認証パターン](examples/authentication-pattern.md) 初めての会議に参加
3. 参照 [よくある問題](troubleshooting/common-issues.md) 問題に遭ったとき

### 中級(SDKの基本によるファミリー)
1. ディープダイブ [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - 複数の機能を実行
2. 媒体処理のための [未加工ビデオ捕獲](examples/raw-video-capture.md) を学びます
3. 参照として [インターフェイス方法](references/interface-methods.md) を使う

### 高度な(製造ボットの構築)
1. 勉強 [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - ANY機能の実装を学ぶ
2. Master [Windowsメッセージループ](troubleshooting/windows-message-loop.md) - 非同期コールバックフローを理解します
3. ユニバーサルパターンを使用して直接参照SDKヘッダー

---

## 必要なものを見つける方法

### 「コードがコンパイルされない」
→ [エラーガイドを作成する](troubleshooting/build-errors.md)

### 「認証時間アウト」
→ [Windowsメッセージループ](troubleshooting/windows-message-loop.md)

### 「コールバックは火をつけない」
→ [Windowsメッセージループ](troubleshooting/windows-message-loop.md)

### 「クラスエラーを抽象化」
→ [インターフェイス方法](references/interface-methods.md)

### 「【成熟】を実装する方法」
→ [SDK 建築パターン](concepts/sdk-architecture-pattern.md)

### 「会議に参加するにはどうすればよいですか?
→ [認証パターン](examples/authentication-pattern.md)

### 「動画をキャプチャする方法」
→ [未加工ビデオ捕獲](examples/raw-video-capture.md)

### 「エラーコードとは何か」
→ [よくある問題](troubleshooting/common-issues.md) - 包括的なエラーコード表(SDKERR、AUTHRET、ログイン、BO、電話、OBF)

### 「ブレイクアウトルームの使い方」
→ [ブレイクアウトルームガイド](examples/breakout-rooms.md)

### 「SDKの仕組みは?」
→ [SDK 建築パターン](concepts/sdk-architecture-pattern.md)

### 「特定のコントローラー/フィードに移動するにはどうすればよいですか?
→ [シングルトン・ヒエルアーキシー](concepts/singleton-hierarchy.md)

### 「チャットメッセージの送信・受信方法は?」
→ [チャットガイド](examples/chat.md)

### 「ライブ転写の使い方」
→ [キャプション&トランスクリプションガイド](examples/captions-transcription.md)

### 「現地で記録する方法」
→ [ローカル録画ガイド](examples/local-recording.md)

### 「画面共有をキャプチャする方法」
→ [生データキャプチャの共有](examples/share-raw-data-capture.md)

---

## ドキュメント版

文書はすべて、 **ZoomWindows会議SDK v6.7.2.26830** .

SDKのバージョンが異なる場合:
- 異なるコールバックメソッド
- 異なるエラーコード
- 異なる API の動作

異なるバージョンを使用する場合は、必要なメソッドを検証するために`grep "= 0" SDK/x64/h/*.h`を使用します。

---

覚えておいてください:[SDK 建築パターン](concepts/sdk-architecture-pattern.md)は、Windows Meeting SDKがどのように収まるかを理解する最速の方法です。 カスタムUIやイベントフローの問題をデバッグしている場合は、まずお読みください。

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-meeting-sdk-windows
description: |
  Zoom Meeting SDK for Windows - Native C++ SDK for embedding Zoom meetings into Windows desktop
  applications. Supports custom UI architecture with raw video/audio data, headless bots, and deep
  integration with meeting features. Includes SDK architecture patterns and Windows message loop handling.
user-invocable: false
triggers:
  - "meeting sdk windows"
  - "windows meeting sdk"
  - "windows meeting bot"
  - "c++ meeting sdk windows"
  - "custom ui meeting windows"
---

# Zoom Meeting SDK (Windows)

Embed Zoom meeting capabilities into Windows desktop applications for native C++ integrations and headless bots.

## New to Zoom SDK? Start Here!

**The fastest way to master the SDK:**

1. **[SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)** - Learn the universal pattern that works for ALL 35+ features
2. **[Authentication Pattern](examples/authentication-pattern.md)** - Get a working bot joining meetings
3. **[Windows Message Loop](troubleshooting/windows-message-loop.md)** - Fix the #1 reason callbacks don't fire

**Building a Custom UI?**
- [Custom UI Architecture](concepts/custom-ui-architecture.md) - How SDK rendering actually works (child HWNDs, D3D, etc.)
- [Custom UI Video Rendering Example](examples/custom-ui-video-rendering.md) - Complete working code
- [SDK-Rendered vs Self-Rendered](concepts/custom-ui-vs-raw-data.md) - Choose the right approach
- [Custom UI Interface Methods](references/interface-methods.md) - All 13 required virtual methods

**Having issues?**
- Build errors → [Build Errors Guide](troubleshooting/build-errors.md)
- Callbacks not firing → [Windows Message Loop](troubleshooting/windows-message-loop.md)
- Quick diagnostics → [Common Issues](troubleshooting/common-issues.md)
- Performance / service quality → [service-quality.md](examples/service-quality.md)
- Deployment notes → [deployment.md](references/deployment.md)
- MSBuild from git bash → [Build Errors Guide](troubleshooting/build-errors.md#msbuild-command-pattern)
- Complete navigation → [SKILL.md](SKILL.md)

## Prerequisites

- Zoom app with Meeting SDK credentials (Client ID & Secret)
- Visual Studio 2019/2022 or later
- Windows 10 or later
- C++ development environment
- vcpkg for dependency management

> **Need help with authentication?** See the **[zoom-oauth](../../oauth/SKILL.md)** skill for JWT token generation.

## Project Preferences & Learnings

> **IMPORTANT**: These are hard-won preferences from real project experience. Follow these when creating new projects.

### Do NOT use CMake — Use native Visual Studio `.vcxproj`

**Always create a native Visual Studio `.sln` + `.vcxproj` project**, not a CMake project. Reasons:
- More standard and familiar for Windows C++ developers
- Developers can double-click the `.sln` to open in Visual Studio immediately
- Project settings (include dirs, lib dirs, preprocessor defines) are easier to see and edit in the VS Property Pages UI
- No extra CMake tooling or configuration step required
- Friendlier and easier for developers to understand and maintain

### `config.json` must be visible in Solution Explorer

The `config.json` file (containing `sdk_jwt`, `meeting_number`, `passcode`) must be:
1. **Included in the `.vcxproj`** as a `<None>` item with `<CopyToOutputDirectory>PreserveNewest</CopyToOutputDirectory>`
2. **Placed in a "Config" filter** in the `.vcxproj.filters` file so it appears under a "Config" folder in Solution Explorer
3. **Easily editable** by developers directly from Solution Explorer — they should never have to hunt for it in File Explorer

Example `.vcxproj` entry:
```xml
<ItemGroup>
  <None Include="config.json">
    <CopyToOutputDirectory>PreserveNewest</CopyToOutputDirectory>
  </None>
</ItemGroup>
```

Example `.vcxproj.filters` entry:
```xml
<ItemGroup>
  <Filter Include="Config">
    <UniqueIdentifier>{GUID-HERE}</UniqueIdentifier>
  </Filter>
</ItemGroup>
<ItemGroup>
  <None Include="config.json">
    <Filter>Config</Filter>
  </None>
</ItemGroup>
```

## Overview

The Windows SDK is a **C++ native SDK** designed for:
- **Desktop applications** - Native Windows apps with full UI control
- **Headless bots** - Join meetings without UI
- **Raw media access** - Capture/send audio/video streams
- **Local recording** - Record meetings locally or to cloud

### Key Architectural Insight

The SDK follows a **universal 3-step pattern** for every feature:
1. **Get controller** (singleton): `meetingService->Get[Feature]Controller()`
2. **Implement event listener**: `class MyListener : public I[Feature]Event { ... }`
3. **Register and use**: `controller->SetEvent(listener)` then call methods

**This works for ALL features**: audio, video, chat, recording, participants, screen sharing, breakout rooms, webinars, Q&A, polling, whiteboard, and 20+ more!

Learn more: **[SDK Architecture Pattern Guide](concepts/sdk-architecture-pattern.md)**

## Quick Start

### 1. Download Windows SDK

Download from [Zoom Marketplace](https://marketplace.zoom.us/):
- Extract `zoom-meeting-sdk-windows_x86_64-{version}.zip`

### 2. Setup Project Structure

```
your-project/
  YourApp/
    SDK/
      x64/
        bin/          # DLL files and dependencies
        h/            # Header files
        lib/          # sdk.lib
      x86/
        bin/
        h/
        lib/
    YourApp.cpp
    YourApp.vcxproj
    config.json
```

Copy SDK files:
```cmd
xcopy /E /I sdk-package\x64 your-project\YourApp\SDK\x64\
xcopy /E /I sdk-package\x86 your-project\YourApp\SDK\x86\
```

### 3. Install Dependencies (vcpkg)

```powershell
# Install vcpkg
git clone https://github.com/Microsoft/vcpkg.git C:\vcpkg
cd C:\vcpkg
.\bootstrap-vcpkg.bat
.\vcpkg integrate install

# Install dependencies
.\vcpkg install jsoncpp:x64-windows
.\vcpkg install curl:x64-windows
```

### 4. Configure Visual Studio Project

**Project Properties → C/C++ → General → Additional Include Directories:**
```
$(SolutionDir)SDK\$(PlatformTarget)\h
C:\vcpkg\packages\jsoncpp_x64-windows\include
C:\vcpkg\packages\curl_x64-windows\include
```

**Project Properties → Linker → General → Additional Library Directories:**
```
$(SolutionDir)SDK\$(PlatformTarget)\lib
```

**Project Properties → Linker → Input → Additional Dependencies:**
```
sdk.lib
```

**Post-Build Event** (Copy DLLs to output):
```cmd
xcopy /Y /D "$(SolutionDir)SDK\$(PlatformTarget)\bin\*.*" "$(OutDir)"
```

### 5. Configure Credentials

Create `config.json`:
```json
{
  "sdk_jwt": "YOUR_JWT_TOKEN",
  "meeting_number": "1234567890",
  "passcode": "password123",
  "zak": ""
}
```

### 6. Build & Run

- Open solution in Visual Studio
- Select x64 or x86 configuration
- Press F5 to build and run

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

**⚠️ CRITICAL**: Add Windows message loop or callbacks won't fire!
```cpp
while (!done) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
```
See: [Windows Message Loop Guide](troubleshooting/windows-message-loop.md)

## Code Examples

> **💡 Pro Tip**: These are minimal examples. For complete, tested code see:
> - [Authentication Pattern](examples/authentication-pattern.md) - Full auth workflow
> - [Raw Video Capture](examples/raw-video-capture.md) - Complete video capture
> - [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - Implement any feature

### Important: Include Order

**CRITICAL**: Include headers in this exact order or you'll get build errors:

```cpp
#include <windows.h>      // MUST be first
#include <cstdint>         // MUST be second (SDK headers use uint32_t)
// ... other standard headers ...
#include <zoom_sdk.h>
#include <meeting_service_components/meeting_audio_interface.h>  // BEFORE participants!
#include <meeting_service_components/meeting_participants_ctrl_interface.h>
```

See: [Build Errors Guide](troubleshooting/build-errors.md) for all dependency fixes.

### 1. Initialize SDK

```cpp
#include <windows.h>
#include <cstdint>
#include <zoom_sdk.h>

using namespace ZOOM_SDK_NAMESPACE;

bool InitMeetingSDK() {
    InitParam initParam;
    initParam.strWebDomain = L"https://zoom.us";
    initParam.strSupportUrl = L"https://zoom.us";
    initParam.emLanguageID = LANGUAGE_English;
    initParam.enableLogByDefault = true;
    initParam.enableGenerateDump = true;
    
    SDKError err = InitSDK(initParam);
    if (err != SDKERR_SUCCESS) {
        std::wcout << L"InitSDK failed: " << err << std::endl;
        return false;
    }
    return true;
}
```

### 2. Authenticate with JWT

```cpp
#include <windows.h>
#include <cstdint>
#include <auth_service_interface.h>
#include "AuthServiceEventListener.h"

IAuthService* authService = nullptr;

void OnAuthenticationComplete() {
    std::cout << "Authentication successful!" << std::endl;
    JoinMeeting();  // Proceed to join meeting
}

bool AuthenticateSDK(const std::wstring& jwtToken) {
    CreateAuthService(&authService);
    if (!authService) return false;
    
    // Set event listener BEFORE calling SDKAuth
    authService->SetEvent(new AuthServiceEventListener(&OnAuthenticationComplete));
    
    // Authenticate with JWT
    AuthContext authContext;
    authContext.jwt_token = jwtToken.c_str();
    
    SDKError err = authService->SDKAuth(authContext);
    if (err != SDKERR_SUCCESS) {
        std::wcout << L"SDKAuth failed: " << err << std::endl;
        return false;
    }
    
    // CRITICAL: Add message loop or callback won't fire!
    // See complete example: examples/authentication-pattern.md
    
    return true;
}
```

**AuthServiceEventListener.h:**
```cpp
#include <windows.h>
#include <cstdint>
#include <auth_service_interface.h>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

class AuthServiceEventListener : public IAuthServiceEvent {
public:
    AuthServiceEventListener(void (*onComplete)()) 
        : onAuthComplete(onComplete) {}
    
    void onAuthenticationReturn(AuthResult ret) override {
        if (ret == AUTHRET_SUCCESS && onAuthComplete) {
            onAuthComplete();
        } else {
            std::cout << "Auth failed: " << ret << std::endl;
        }
    }
    
    // Must implement ALL pure virtual methods (6 total)
    void onLoginReturnWithReason(LOGINSTATUS ret, IAccountInfo* info, LoginFailReason reason) override {}
    void onLogout() override {}
    void onZoomIdentityExpired() override {}
    void onZoomAuthIdentityExpired() override {}
#if defined(WIN32)
    void onNotificationServiceStatus(SDKNotificationServiceStatus status, SDKNotificationServiceError error) override {}
#endif

private:
    void (*onAuthComplete)();
};
```

**See complete working code**: [Authentication Pattern Guide](examples/authentication-pattern.md)

### 3. Join Meeting

```cpp
#include <meeting_service_interface.h>
#include "MeetingServiceEventListener.h"

IMeetingService* meetingService = nullptr;

void OnMeetingJoined() {
    std::cout << "Joining meeting..." << std::endl;
}

void OnInMeeting() {
    std::cout << "In meeting now!" << std::endl;
    // Start raw data capture here
}

void OnMeetingEnds() {
    std::cout << "Meeting ended" << std::endl;
}

bool JoinMeeting(UINT64 meetingNumber, const std::wstring& password) {
    CreateMeetingService(&meetingService);
    if (!meetingService) return false;
    
    // Set event listener
    meetingService->SetEvent(
        new MeetingServiceEventListener(&OnMeetingJoined, &OnMeetingEnds, &OnInMeeting)
    );
    
    // Prepare join parameters
    JoinParam joinParam;
    joinParam.userType = SDK_UT_WITHOUT_LOGIN;
    
    JoinParam4WithoutLogin& params = joinParam.param.withoutloginuserJoin;
    params.meetingNumber = meetingNumber;
    params.userName = L"Bot User";
    params.psw = password.c_str();
    params.isVideoOff = false;
    params.isAudioOff = false;
    
    SDKError err = meetingService->Join(joinParam);
    if (err != SDKERR_SUCCESS) {
        std::wcout << L"Join failed: " << err << std::endl;
        return false;
    }
    return true;
}
```

**MeetingServiceEventListener.h:**
```cpp
#include <windows.h>
#include <cstdint>
#include <meeting_service_interface.h>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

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
    
    // Must implement ALL pure virtual methods (9 total)
    void onMeetingStatisticsWarningNotification(StatisticsWarningType type) override {}
    void onMeetingParameterNotification(const MeetingParameter* param) override {}
    void onSuspendParticipantsActivities() override {}
    void onAICompanionActiveChangeNotice(bool isActive) override {}
    void onMeetingTopicChanged(const zchar_t* sTopic) override {}
    void onMeetingFullToWatchLiveStream(const zchar_t* sLiveStreamUrl) override {}
    void onUserNetworkStatusChanged(MeetingComponentType type, ConnectionQuality level, unsigned int userId, bool uplink) override {}
#if defined(WIN32)
    void onAppSignalPanelUpdated(IMeetingAppSignalHandler* pHandler) override {}
#endif

private:
    void (*onMeetingJoined)();
    void (*onMeetingEnded)();
    void (*onInMeetingCallback)();
};
```

**See all required methods**: [Interface Methods Guide](references/interface-methods.md)

### 4. Subscribe to Raw Video

```cpp
#include <windows.h>
#include <cstdint>
#include <rawdata/zoom_rawdata_api.h>
#include <rawdata/rawdata_renderer_interface.h>
#include <zoom_sdk_raw_data_def.h>  // REQUIRED for YUVRawDataI420
#include "ZoomSDKRendererDelegate.h"

IZoomSDKRenderer* videoHelper = nullptr;
ZoomSDKRendererDelegate* videoSource = new ZoomSDKRendererDelegate();

bool StartVideoCapture(uint32_t userId) {
    // STEP 1: Start raw recording FIRST (required!)
    IMeetingRecordingController* recordCtrl = 
        meetingService->GetMeetingRecordingController();
    
    SDKError canStart = recordCtrl->CanStartRawRecording();
    if (canStart != SDKERR_SUCCESS) {
        std::cout << "Cannot start recording: " << canStart << std::endl;
        return false;
    }
    
    recordCtrl->StartRawRecording();
    
    // Wait for recording to initialize
    std::this_thread::sleep_for(std::chrono::milliseconds(500));
    
    // STEP 2: Create renderer
    SDKError err = createRenderer(&videoHelper, videoSource);
    if (err != SDKERR_SUCCESS || !videoHelper) {
        std::cout << "createRenderer failed: " << err << std::endl;
        return false;
    }
    
    // STEP 3: Set resolution and subscribe
    videoHelper->setRawDataResolution(ZoomSDKResolution_720P);
    err = videoHelper->subscribe(userId, RAW_DATA_TYPE_VIDEO);
    if (err != SDKERR_SUCCESS) {
        std::cout << "Subscribe failed: " << err << std::endl;
        return false;
    }
    
    std::cout << "Video capture started! Frames arrive in onRawDataFrameReceived()" << std::endl;
    return true;
}
```

**ZoomSDKRendererDelegate.h:**
```cpp
#include <windows.h>
#include <cstdint>
#include <rawdata/rawdata_renderer_interface.h>
#include <zoom_sdk_raw_data_def.h>
#include <fstream>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

class ZoomSDKRendererDelegate : public IZoomSDKRendererDelegate {
public:
    void onRawDataFrameReceived(YUVRawDataI420* data) override {
        if (!data) return;
        
        // YUV420 (I420) format: Y plane + U plane + V plane
        int width = data->GetStreamWidth();
        int height = data->GetStreamHeight();
        
        // Calculate buffer sizes
        // Y = full resolution, U/V = quarter resolution each
        size_t ySize = width * height;
        size_t uvSize = ySize / 4;  // (width/2) * (height/2)
        
        // Total size: width * height * 1.5 bytes
        
        // Save to file (playback: ffplay -f rawvideo -pixel_format yuv420p -video_size 1280x720 output.yuv)
        std::ofstream outputFile("output.yuv", std::ios::binary | std::ios::app);
        outputFile.write(data->GetYBuffer(), ySize);    // Brightness
        outputFile.write(data->GetUBuffer(), uvSize);   // Blue-difference
        outputFile.write(data->GetVBuffer(), uvSize);   // Red-difference
        outputFile.close();
    }
    
    void onRawDataStatusChanged(RawDataStatus status) override {
        std::cout << "Raw data status: " << status << std::endl;
    }
    
    void onRendererBeDestroyed() override {
        std::cout << "Renderer destroyed" << std::endl;
    }
};
```

**Complete video capture guide**: [Raw Video Capture Guide](examples/raw-video-capture.md)

### 5. Subscribe to Raw Audio

```cpp
#include <rawdata/rawdata_audio_helper_interface.h>

class ZoomSDKAudioRawDataDelegate : public IZoomSDKAudioRawDataDelegate {
public:
    void onMixedAudioRawDataReceived(AudioRawData* data) override {
        // Process PCM audio (mixed from all participants)
        std::ofstream pcmFile("audio.pcm", std::ios::binary | std::ios::app);
        pcmFile.write((char*)data->GetBuffer(), data->GetBufferLen());
        pcmFile.close();
    }
    
    void onOneWayAudioRawDataReceived(AudioRawData* data, uint32_t node_id) override {
        // Process audio from specific participant
    }
};

// Subscribe to audio
IZoomSDKAudioRawDataHelper* audioHelper = GetAudioRawdataHelper();
audioHelper->subscribe(new ZoomSDKAudioRawDataDelegate());
```

### 6. Main Message Loop (CRITICAL!)

**⚠️ WITHOUT THIS, CALLBACKS WON'T FIRE!**

```cpp
#include <windows.h>
#include <thread>
#include <chrono>

int main() {
    // Initialize COM
    CoInitialize(NULL);
    
    // Load config and initialize
    LoadConfig();
    InitMeetingSDK();
    AuthenticateSDK(sdk_jwt);
    
    // CRITICAL: Windows message loop for SDK callbacks
    // SDK uses Windows message pump to dispatch callbacks
    // Without this, callbacks are queued but NEVER fire!
    MSG msg;
    while (!g_exit) {
        // Process all pending Windows messages
        while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
            if (msg.message == WM_QUIT) {
                g_exit = true;
                break;
            }
            TranslateMessage(&msg);
            DispatchMessage(&msg);
        }
        
        // Small sleep to avoid busy-waiting
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
    
    // Cleanup
    CleanSDK();
    CoUninitialize();
    
    return 0;
}
```

**Why message loop is critical**: The SDK uses Windows COM/messaging for async callbacks. Without `PeekMessage()`, the SDK queues messages but they're never retrieved/dispatched, so callbacks never execute.

**Symptoms without message loop**:
- Authentication timeout (even with valid JWT)
- Meeting join timeout
- No callback events fire
- Appears like network/auth issue but it's a message loop issue

**See detailed explanation**: [Windows Message Loop Guide](troubleshooting/windows-message-loop.md)

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| **Callbacks don't fire / Auth timeout** | Add Windows message loop → [Guide](troubleshooting/windows-message-loop.md) |
| **`uint32_t` / `AudioType` errors** | Fix include order → [Guide](troubleshooting/build-errors.md) |
| **Abstract class error** | Implement all virtual methods → [Guide](references/interface-methods.md) |
| **How to implement [feature]?** | Follow universal pattern → [Guide](concepts/sdk-architecture-pattern.md) |
| **Authentication fails** | Check JWT token & error codes → [Guide](troubleshooting/common-issues.md) |
| **No video frames received** | Call StartRawRecording() first → [Guide](examples/raw-video-capture.md) |

**Complete troubleshooting**: [Common Issues Guide](troubleshooting/common-issues.md)

## How to Implement Any Feature

The SDK has **35+ feature controllers** (audio, video, chat, recording, participants, screen sharing, breakout rooms, webinars, Q&A, polling, whiteboard, captions, AI companion, etc.).

**Universal pattern that works for ALL features:**

1. **Get the controller** (singleton):
   ```cpp
   IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();
   IMeetingChatController* chatCtrl = meetingService->GetMeetingChatController();
   // ... 33 more controllers available
   ```

2. **Implement event listener** (observer pattern):
   ```cpp
   class MyAudioListener : public IMeetingAudioCtrlEvent {
       void onUserAudioStatusChange(IList<IUserAudioStatus*>* lst) override {
           // React to audio events
       }
       // ... implement all required methods
   };
   ```

3. **Register and use**:
   ```cpp
   audioCtrl->SetEvent(new MyAudioListener());
   audioCtrl->MuteAudio(userId, true);  // Use feature
   ```

**Complete guide with examples**: [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)

## Available Examples

| Example | Description |
|---------|-------------|
| **SkeletonDemo** | Minimal join meeting - start here |
| **GetVideoRawData** | Subscribe to raw video streams |
| **GetAudioRawData** | Subscribe to raw audio streams |
| **SendVideoRawData** | Send custom video as virtual camera |
| **SendAudioRawData** | Send custom audio as virtual mic |
| **GetShareRawData** | Capture screen share content |
| **LocalRecording** | Local MP4 recording |
| **ChatDemo** | In-meeting chat functionality |
| **CaptionDemo** | Closed caption/live transcription |
| **BreakoutDemo** | Breakout room management |

## Detailed References

### 🎯 Core Concepts (START HERE!)
- **[concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md)** - **Universal pattern for implementing ANY feature** - Understanding this unlocks the entire SDK!

### 📚 Complete Examples
- **[examples/authentication-pattern.md](examples/authentication-pattern.md)** - Complete working authentication with JWT tokens
- **[examples/raw-video-capture.md](examples/raw-video-capture.md)** - YUV420 video capture with detailed format explanation

### 🔧 Troubleshooting Guides
- **[troubleshooting/windows-message-loop.md](troubleshooting/windows-message-loop.md)** - **Why callbacks don't fire** (MOST CRITICAL!)
- **[troubleshooting/build-errors.md](troubleshooting/build-errors.md)** - SDK header dependency issues and fixes
- **[troubleshooting/common-issues.md](troubleshooting/common-issues.md)** - Quick diagnostic workflow and error code tables

### 📖 References
- **[references/interface-methods.md](references/interface-methods.md)** - How to implement ALL required virtual methods
- **[references/windows-reference.md](references/windows-reference.md)** - Dependencies, Visual Studio setup
- **[../references/authorization.md](../references/authorization.md)** - SDK JWT generation
- **[../references/bot-authentication.md](../references/bot-authentication.md)** - Bot token types (ZAK, OBF, JWT)

### 🎨 Feature-Specific Guides
- **[../references/breakout-rooms.md](../references/breakout-rooms.md)** - Programmatic breakout room management
- **[../references/ai-companion.md](../references/ai-companion.md)** - AI Companion controls

## Sample Repositories

| Repository | Description |
|------------|-------------|
| [meetingsdk-windows-raw-recording-sample](https://github.com/zoom/meetingsdk-windows-raw-recording-sample) | Official raw data capture samples |
| [meetingsdk-windows-local-recording-sample](https://github.com/zoom/meetingsdk-windows-local-recording-container-sample) | Local recording with Docker |

## Playing Raw Video/Audio Files

Raw YUV/PCM files have no headers - you must specify format explicitly.

### Play Raw YUV Video
```cmd
ffplay -video_size 1280x720 -pixel_format yuv420p -f rawvideo output.yuv
```

### Convert YUV to MP4
```cmd
ffmpeg -video_size 1280x720 -pixel_format yuv420p -f rawvideo -i output.yuv -c:v libx264 output.mp4
```

### Play Raw PCM Audio
```cmd
ffplay -f s16le -ar 32000 -ac 1 audio.pcm
```

### Convert PCM to WAV
```cmd
ffmpeg -f s16le -ar 32000 -ac 1 -i audio.pcm output.wav
```

### Combine Video + Audio
```cmd
ffmpeg -video_size 1280x720 -pixel_format yuv420p -f rawvideo -i output.yuv ^
       -f s16le -ar 32000 -ac 1 -i audio.pcm ^
       -c:v libx264 -c:a aac -shortest output.mp4
```

**Key flags:**
| Flag | Description |
|------|-------------|
| `-video_size WxH` | Frame dimensions (e.g., 1280x720) |
| `-pixel_format yuv420p` | I420/YUV420 planar format |
| `-f rawvideo` | Raw video input (no container) |
| `-f s16le` | Signed 16-bit little-endian PCM |
| `-ar 32000` | Sample rate (Zoom uses 32kHz) |
| `-ac 1` | Mono (use `-ac 2` for stereo) |

## Authentication Requirements (2026 Update)

> **Important**: Beginning **March 2, 2026**, apps joining meetings outside their account must be authorized.

Use one of:
- **App Privilege Token (OBF)** - Recommended for bots (`app_privilege_token` in JoinParam)
- **ZAK Token** - Zoom Access Key (`userZAK` in JoinParam)
- **On Behalf Token** - For specific use cases (`onBehalfToken` in JoinParam)

## 📖 Complete Documentation Library

This skill includes comprehensive guides created from real-world debugging:

### 🎯 Start Here
- **[SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)** - Master document: Universal pattern for ANY feature
- **[SKILL.md](SKILL.md)** - Complete navigation guide

### 📚 By Category

**Core Concepts:**
- [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - How every feature works (singleton + observer pattern)

**Complete Examples:**
- [Authentication Pattern](examples/authentication-pattern.md) - Working JWT auth with all code
- [Raw Video Capture](examples/raw-video-capture.md) - YUV420 video capture explained

**Troubleshooting:**
- [Windows Message Loop](troubleshooting/windows-message-loop.md) - **CRITICAL**: Why callbacks don't fire
- [Build Errors](troubleshooting/build-errors.md) - SDK header dependency fixes
- [Common Issues](troubleshooting/common-issues.md) - Quick diagnostics & error codes

**References:**
- [Interface Methods](references/interface-methods.md) - All required virtual methods (6 auth + 9 meeting)
- [Windows Reference](references/windows-reference.md) - Platform setup
- [Authorization](../references/authorization.md) - JWT generation
- [Bot Authentication](../references/bot-authentication.md) - Bot token types
- [Breakout Rooms](../references/breakout-rooms.md) - Breakout room API
- [AI Companion](../references/ai-companion.md) - AI features

### 🚨 Most Critical Issues (From Real Debugging)

1. **Callbacks not firing** → Missing Windows message loop (99% of issues)
   - See: [Windows Message Loop Guide](troubleshooting/windows-message-loop.md)

2. **Build errors** → SDK header dependencies (`uint32_t`, `AudioType`, etc.)
   - See: [Build Errors Guide](troubleshooting/build-errors.md)

3. **Abstract class errors** → Missing virtual method implementations
   - See: [Interface Methods Guide](references/interface-methods.md)

### 💡 Key Insight

**Once you learn the 3-step pattern, you can implement ANY of the 35+ features:**
1. Get controller → 2. Implement event listener → 3. Register and use

See: [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)

## Official Resources

- **Official docs**: https://developers.zoom.us/docs/meeting-sdk/windows/
- **API Reference**: https://marketplacefront.zoom.us/sdk/meeting/windows/annotated.html
- **Developer forum**: https://devforum.zoom.us/
- **SDK download**: https://marketplace.zoom.us/

---

**Documentation Version**: Based on Zoom Windows Meeting SDK v6.7.2.26830

**Need help?** Start with [SKILL.md](SKILL.md) for complete navigation.


## Merged from meeting-sdk/windows/SKILL.md

# Zoom Windows Meeting SDK - Complete Documentation Index

## 🚀 Quick Start Path

**If you're new to the SDK, follow this order:**

1. **Read the architecture pattern** → [concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md)
   - This teaches you the universal formula that applies to ALL features
   - Once you understand this, you can implement any feature by reading the `.h` files

2. **Fix build errors** → [troubleshooting/build-errors.md](troubleshooting/build-errors.md)
   - SDK header dependencies issues
   - Required include order

3. **Implement authentication** → [examples/authentication-pattern.md](examples/authentication-pattern.md)
   - Complete working JWT authentication code

4. **Fix callback issues** → [troubleshooting/windows-message-loop.md](troubleshooting/windows-message-loop.md)
   - **CRITICAL**: Why callbacks don't fire without Windows message loop
   - This was the hardest issue to diagnose!

5. **Implement virtual methods** → [references/interface-methods.md](references/interface-methods.md)
   - Complete lists of all required methods
   - How to avoid abstract class errors

6. **Capture video (optional)** → [examples/raw-video-capture.md](examples/raw-video-capture.md)
   - YUV420 format explained
   - Complete raw data capture workflow

7. **Troubleshoot any issues** → [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
   - Quick diagnostic checklist
   - Error code tables
   - "If you see X, do Y" reference

---

## 📂 Documentation Structure

```
meeting-sdk/windows/
├── SKILL.md                           # Main skill overview
├── SKILL.md                           # This file - navigation guide
│
├── concepts/                          # Core architectural patterns
│   ├── sdk-architecture-pattern.md   # THE MOST IMPORTANT DOC
│   │                                  # Universal formula for ANY feature
│   ├── singleton-hierarchy.md        # Navigation guide for SDK services
│   │                                  # 4-level deep service tree, when/how
│   ├── custom-ui-architecture.md     # How Custom UI rendering works
│   │                                  # Child HWNDs, D3D, layout, events
│   └── custom-ui-vs-raw-data.md      # SDK-rendered vs self-rendered
│                                      # Decision guide for Custom UI approach
│
├── examples/                          # Complete working code
│   ├── authentication-pattern.md     # JWT auth with full code
│   ├── raw-video-capture.md          # Video capture with YUV420 details
│   │                                  # Recording vs Streaming, permissions
│   ├── custom-ui-video-rendering.md  # Custom UI with video container
│   │                                  # Active speaker + gallery layout
│   ├── breakout-rooms.md             # Complete breakout room guide
│   │                                  # 5 roles, create/manage/join
│   ├── chat.md                       # Send/receive chat messages
│   │                                  # Rich text, threading, file transfer
│   ├── captions-transcription.md     # Live transcription & closed captions
│   │                                  # Multi-language translation
│   ├── local-recording.md            # Local MP4 recording
│   │                                  # Permission flow, encoder monitoring
│   ├── share-raw-data-capture.md     # Screen share raw data capture
│   │                                  # YUV420 frames from shared content
│   └── send-raw-data.md              # Virtual camera/mic/share
│                                      # Send custom video/audio/share
│
├── troubleshooting/                   # Problem solving guides
│   ├── windows-message-loop.md       # CRITICAL - Why callbacks fail
│   ├── build-errors.md               # Header dependency fixes + MSBuild
│   └── common-issues.md              # Quick diagnostic workflow
│
└── references/                        # Reference documentation
    ├── interface-methods.md           # Required virtual methods
    │                                  # Auth(6) + Meeting(9) + CustomUI(13)
    ├── windows-reference.md           # Platform setup
    ├── authorization.md               # JWT generation
    ├── bot-authentication.md          # Bot token types
    ├── breakout-rooms.md              # Breakout room features
    └── ai-companion.md                # AI Companion features
```

---

## 🎯 By Use Case

### I want to build a meeting bot
1. [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - Understand the pattern
2. [Authentication Pattern](examples/authentication-pattern.md) - Join meetings
3. [Windows Message Loop](troubleshooting/windows-message-loop.md) - Fix callback issues
4. [Interface Methods](references/interface-methods.md) - Implement callbacks

### I'm getting build errors
1. [Build Errors Guide](troubleshooting/build-errors.md) - SDK header dependencies
2. [Interface Methods](references/interface-methods.md) - Abstract class errors
3. [Common Issues](troubleshooting/common-issues.md) - Linker errors

### I'm getting runtime errors
1. [Windows Message Loop](troubleshooting/windows-message-loop.md) - Callbacks not firing
2. [Authentication Pattern](examples/authentication-pattern.md) - Auth timeout
3. [Common Issues](troubleshooting/common-issues.md) - Error code tables

### I want to build a Custom UI meeting app
1. [Custom UI Architecture](concepts/custom-ui-architecture.md) - How SDK rendering works
2. [SDK-Rendered vs Self-Rendered](concepts/custom-ui-vs-raw-data.md) - Choose your approach
3. [Custom UI Video Rendering](examples/custom-ui-video-rendering.md) - Complete working code
4. [Interface Methods](references/interface-methods.md) - 13 Custom UI virtual methods
5. [Build Errors Guide](troubleshooting/build-errors.md) - MSBuild from git bash

### I want to capture video/audio
1. [Raw Video Capture](examples/raw-video-capture.md) - Complete video workflow
   - Recording vs Streaming approaches
   - Permission requirements (host, OAuth tokens)
   - Audio PCM capture
2. [Share Raw Data Capture](examples/share-raw-data-capture.md) - Screen share capture
   - Subscribe to RAW_DATA_TYPE_SHARE
   - Handle dynamic resolution
3. [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - Controller pattern
4. [Common Issues](troubleshooting/common-issues.md) - No frames received

### I want to use breakout rooms
1. [Breakout Rooms Guide](examples/breakout-rooms.md) - Complete breakout room workflow
   - 5 roles: Creator, Admin, Data, Assistant, Attendee
   - Create, configure, manage, join/leave rooms
2. [Common Issues](troubleshooting/common-issues.md) - Breakout room error codes

### I want to implement chat
1. [Chat Guide](examples/chat.md) - Send/receive messages
   - Rich text formatting (bold, italic, links)
   - Private messages and threading
   - File transfer events

### I want to use live transcription
1. [Captions & Transcription Guide](examples/captions-transcription.md) - Live transcription
   - Automatic speech-to-text
   - Multi-language translation
   - Manual closed captions (host feature)

### I want to record meetings
1. [Local Recording Guide](examples/local-recording.md) - Local MP4 recording
   - Permission request workflow
   - zTscoder.exe encoder monitoring
   - Gallery view vs active speaker

### I want to implement a specific feature
1. [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - **START HERE!**
2. Find the controller in `SDK/x64/h/meeting_service_interface.h`
3. Find the header in `SDK/x64/h/meeting_service_components/`
4. Follow the universal pattern: Get controller → Implement listener → Use methods

### I want to understand the SDK architecture
1. [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - Complete architecture overview
2. [Singleton Hierarchy](concepts/singleton-hierarchy.md) - Navigate the service tree (4 levels)
3. [Interface Methods](references/interface-methods.md) - Event listener pattern
4. [Authentication Pattern](examples/authentication-pattern.md) - Service pattern

---

## 🔥 Most Critical Documents

### 1. SDK Architecture Pattern (⭐ MASTER DOCUMENT)
**[concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md)**

This is THE most important document. It teaches the universal 3-step pattern:
1. Get controller (singleton pattern)
2. Implement event listener (observer pattern)
3. Register and use

Once you understand this pattern, you can implement **any of the 35+ features** by just reading the SDK headers.

**Key insight**: The Zoom SDK follows a perfectly consistent architecture. Every feature works the same way.

---

### 2. Windows Message Loop (⚠️ MOST COMMON ISSUE)
**[troubleshooting/windows-message-loop.md](troubleshooting/windows-message-loop.md)**

99% of "callbacks not firing" issues are caused by missing Windows message loop. This document explains:
- Why SDK requires `PeekMessage()` loop
- How to implement it correctly
- How to diagnose callback issues

**This was the hardest bug to find during development** (took ~2 hours).

---

### 3. Build Errors Guide
**[troubleshooting/build-errors.md](troubleshooting/build-errors.md)**

SDK headers have dependency bugs that cause build errors. This document provides:
- Required include order
- Missing `<cstdint>` fix
- Missing `AudioType` fix
- Missing `YUVRawDataI420` fix

---

## 📊 By Document Type

### Concepts (Why and How)
- [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - Universal implementation pattern
- [Singleton Hierarchy](concepts/singleton-hierarchy.md) - Navigation guide for SDK services (4 levels deep)

### Examples (Complete Working Code)
- [Authentication Pattern](examples/authentication-pattern.md) - JWT authentication
- [Raw Video Capture](examples/raw-video-capture.md) - Video capture with YUV420, recording vs streaming
- [Custom UI Video Rendering](examples/custom-ui-video-rendering.md) - SDK-rendered video containers
- [Breakout Rooms](examples/breakout-rooms.md) - Create, manage, join breakout rooms
- [Chat](examples/chat.md) - Send/receive messages with rich formatting
- [Captions & Transcription](examples/captions-transcription.md) - Live transcription and closed captions
- [Local Recording](examples/local-recording.md) - Local MP4 recording with permission flow
- [Share Raw Data Capture](examples/share-raw-data-capture.md) - Screen share raw data capture
- [Send Raw Data](examples/send-raw-data.md) - Virtual camera, microphone, and share

### Troubleshooting (Problem Solving)
- [Windows Message Loop](troubleshooting/windows-message-loop.md) - Callback issues
- [Build Errors](troubleshooting/build-errors.md) - Compilation issues
- [Common Issues](troubleshooting/common-issues.md) - Quick diagnostics

### References (Lookup Information)
- [Interface Methods](references/interface-methods.md) - Required virtual methods
- [Windows Reference](references/windows-reference.md) - Platform setup
- [Authorization](../references/authorization.md) - JWT generation
- [Bot Authentication](../references/bot-authentication.md) - Bot tokens
- [Breakout Rooms](../references/breakout-rooms.md) - Breakout room API
- [AI Companion](../references/ai-companion.md) - AI features

---

## 💡 Key Learnings from Real Debugging

These documents were created from actual debugging of a non-functional Zoom SDK sample. Here are the key insights:

### Critical Discoveries:

1. **Windows Message Loop is MANDATORY** (not optional)
   - SDK uses Windows message pump for callbacks
   - Without it, callbacks are queued but never fire
   - Manifests as "authentication timeout" even with valid JWT
   - See: [Windows Message Loop Guide](troubleshooting/windows-message-loop.md)

2. **SDK Headers Have Dependency Bugs**
   - Missing `#include <cstdint>` in SDK headers
   - `meeting_participants_ctrl_interface.h` doesn't include `meeting_audio_interface.h`
   - `rawdata_renderer_interface.h` only forward-declares `YUVRawDataI420`
   - See: [Build Errors Guide](troubleshooting/build-errors.md)

3. **Include Order is CRITICAL**
   - `<windows.h>` must be FIRST
   - `<cstdint>` must be SECOND
   - Then SDK headers in specific order
   - See: [Build Errors Guide](troubleshooting/build-errors.md)

4. **ALL Virtual Methods Must Be Implemented**
   - Including WIN32-conditional methods
   - SDK v6.7.2 requires 6 auth methods + 9 meeting methods
   - Different versions have different requirements
   - See: [Interface Methods Guide](references/interface-methods.md)

5. **The Architecture is Beautifully Consistent**
   - Every feature follows the same 3-step pattern
   - Controllers are singletons
   - Event listeners use observer pattern
   - Once you learn the pattern, you can implement any feature
   - See: [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)

---

## 🎓 Learning Path by Skill Level

### Beginner (Never used Zoom SDK)
1. Read [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) to understand the overall design
2. Follow [Authentication Pattern](examples/authentication-pattern.md) to join your first meeting
3. Reference [Common Issues](troubleshooting/common-issues.md) when you hit problems

### Intermediate (Familiar with SDK basics)
1. Deep dive into [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - implement multiple features
2. Learn [Raw Video Capture](examples/raw-video-capture.md) for media processing
3. Use [Interface Methods](references/interface-methods.md) as reference

### Advanced (Building production bots)
1. Study [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - learn to implement ANY feature
2. Master [Windows Message Loop](troubleshooting/windows-message-loop.md) - understand async callback flow
3. Reference SDK headers directly using the universal pattern

---

## 🔍 How to Find What You Need

### "My code won't compile"
→ [Build Errors Guide](troubleshooting/build-errors.md)

### "Authentication times out"
→ [Windows Message Loop](troubleshooting/windows-message-loop.md)

### "Callbacks never fire"
→ [Windows Message Loop](troubleshooting/windows-message-loop.md)

### "Abstract class error"
→ [Interface Methods](references/interface-methods.md)

### "How do I implement [feature]?"
→ [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)

### "How do I join a meeting?"
→ [Authentication Pattern](examples/authentication-pattern.md)

### "How do I capture video?"
→ [Raw Video Capture](examples/raw-video-capture.md)

### "What error code means what?"
→ [Common Issues](troubleshooting/common-issues.md) - Comprehensive error code tables (SDKERR, AUTHRET, Login, BO, Phone, OBF)

### "How do I use breakout rooms?"
→ [Breakout Rooms Guide](examples/breakout-rooms.md)

### "How does the SDK work?"
→ [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)

### "How do I navigate to a specific controller/feature?"
→ [Singleton Hierarchy](concepts/singleton-hierarchy.md)

### "How do I send/receive chat messages?"
→ [Chat Guide](examples/chat.md)

### "How do I use live transcription?"
→ [Captions & Transcription Guide](examples/captions-transcription.md)

### "How do I record locally?"
→ [Local Recording Guide](examples/local-recording.md)

### "How do I capture screen share?"
→ [Share Raw Data Capture](examples/share-raw-data-capture.md)

---

## 📝 Document Version

All documents are based on **Zoom Windows Meeting SDK v6.7.2.26830**.

Different SDK versions may have:
- Different required callback methods
- Different error codes
- Different API behavior

If using a different version, use `grep "= 0" SDK/x64/h/*.h` to verify required methods.

---

Remember: The [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) is the fastest way to understand how the Windows Meeting SDK fits together. Read it first if you are debugging custom UI or event flow issues.

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
