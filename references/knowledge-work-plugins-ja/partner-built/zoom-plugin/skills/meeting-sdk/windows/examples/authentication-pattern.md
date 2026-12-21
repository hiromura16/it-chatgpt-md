# 認証フローパターン

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/examples/authentication-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/examples/authentication-pattern.md`

# 認証フローパターン

JWTトークンを使用してZoom Windows SDKで認証するための完全なガイド。

---

## 概要

ミーティングに参加する前に、認証は必要なステップです。SDKでは、JWT(JSON Web Token)認証を、SDKアプリに使用しています。

### フローシーケンス

``````text
1. SDK(InitSDK)の初期化
2. [OPTIONAL] プロキシ検出のためのネットワーク接続ハンドラを登録
   2a. オンプロキシRenaveComplete()コールバック待ち
3. Auth サービスの作成(CreateAuthService)
4. イベントリスナー(SetEvent)
5. JWTトークンでSDKAuthを呼び出す
6. Windowsメッセージの処理(CRITICAL!)
7. onAuthenticationReturnコールバックを待ちます
8. ミーティングサービス(CreateMeetingService)の作成
9. 参加・開始ミーティング
10. 待ち時間 MEETING_STATUS_INMEETINGコールバック
11. コントローラー(GetMeetingAudioControllerなど)を安全に使用
``````

### 状態機械

``````text
───
│ ユニニティエイド │ ─── ─ │ │ 出展社一覧 │ │ │
└──────────────┘                 └───────┬──────┘
                                         │
                                         │ CreateAuthService() + SDKAuth() の作成
                                         ▼
────
│ 会議 │ │ │ │ ─ │ │ │ │ AUTHENTICATING │
│ READY │ ( AUTHRET_SUCCESS ) └─────
└───────┬──────┘
        │
        │ 参加() or Start()
        ▼
─────
│ 業務内容 業務内容 │ 業務内容 業務内容 │ 業務内容 業務内容 │ 業務内容 │ 業務内容
│ (Controllers OK)│(MEETING_STATUS_ └───
──── いっしょに
``````

---

## 完全な働く例

``````text
#include <windows.h>
#include <cstdint>
#include <zoom_sdk.h>
#include <auth_service_interface.h>
#include <iostream>
#include <chrono>
#include <thread>

using namespace ZOOM_SDK_NAMESPACE;

// グローバル状態
bool g_authenticated = false;
bool g_exit = false;
IAuthService* g_authService = nullptr;

// ステップ1:イベントリスナーを作成する
class MyAuthListener : public IAuthServiceEvent {
public:
    void onAuthenticationReturn(AuthResult ret) override {
        std::cout << "[AUTH] Callback received! Result: " << ret << std::endl;
        
        switch (ret) {
        case AUTHRET_SUCCESS:
            std::cout << "[AUTH] Authentication successful!" << std::endl;
            g_authenticated = true;
            break;
        case AUTHRET_KEYORSECRETEMPTY:
            std::cerr << "[AUTH] ERROR: SDK Key or Secret is empty" << std::endl;
            break;
        case AUTHRET_JWTTOKENWRONG:
            std::cerr << "[AUTH] ERROR: JWT token is invalid" << std::endl;
            break;
        case AUTHRET_OVERTIME:
            std::cerr << "[AUTH] ERROR: Authentication timeout" << std::endl;
            break;
        case AUTHRET_NETWORKISSUE:
            std::cerr << "[AUTH] ERROR: Network connection issue" << std::endl;
            break;
        default:
            std::cerr << "[AUTH] ERROR: Unknown error: " << ret << std::endl;
        }
    }
    
    void onLoginReturnWithReason(LOGINSTATUS ret, IAccountInfo* info, LoginFailReason reason) override {
        // JWT auth に使用されない
    }
    
    void onLogout() override {
        std::cout << "[AUTH] Logged out" << std::endl;
    }
    
    void onZoomIdentityExpired() override {
        std::cout << "[AUTH] Zoom identity expired" << std::endl;
    }
    
    void onZoomAuthIdentityExpired() override {
        std::cout << "[AUTH] Zoom auth identity expired" << std::endl;
    }
    
    #if defined(WIN32)
    void onNotificationServiceStatus(SDKNotificationServiceStatus status, 
                                     SDKNotificationServiceError error) override {
        std::cout << "[AUTH] Notification service status: " << status << std::endl;
    }
    #endif
};

// ステップ2:SDKの初期化
bool InitializeSDK() {
    std::cout << "[1/3] Initializing SDK..." << std::endl;
    
    InitParam initParam;
    initParam.strWebDomain = L"https://zoom.us";
    initParam.strSupportUrl = L"https://zoom.us";
    initParam.emLanguageID = LANGUAGE_English;
    initParam.enableLogByDefault = true;
    initParam.enableGenerateDump = true;
    
    SDKError err = InitSDK(initParam);
    if (err != SDKERR_SUCCESS) {
        std::cerr << "ERROR: InitSDK failed: " << err << std::endl;
        return false;
    }
    
    std::cout << "SDK initialized successfully" << std::endl;
    return true;
}

// ステップ3:認証
bool AuthenticateSDK(const std::wstring& jwt_token) {
    std::cout << "[2/3] Authenticating..." << std::endl;
    
    // authサービスを作成する
    SDKError err = CreateAuthService(&g_authService);
    if (err != SDKERR_SUCCESS || !g_authService) {
        std::cerr << "ERROR: CreateAuthService failed: " << err << std::endl;
        return false;
    }
    std::cout << "Auth service created" << std::endl;
    
    // イベントリスナーの設定
    err = g_authService->SetEvent(new MyAuthListener());
    if (err != SDKERR_SUCCESS) {
        std::cerr << "ERROR: SetEvent failed: " << err << std::endl;
        return false;
    }
    std::cout << "Event listener set" << std::endl;
    
    // JWTトークンの有効化
    if (jwt_token.empty()) {
        std::cerr << "ERROR: JWT token is empty!" << std::endl;
        return false;
    }
    std::cout << "JWT token length: " << jwt_token.length() << " characters" << std::endl;
    
    // auth コンテキストを作成する
    AuthContext authContext;
    authContext.jwt_token = jwt_token.c_str();
    
    // SDKAuth の呼び出し
    err = g_authService->SDKAuth(authContext);
    if (err != SDKERR_SUCCESS) {
        std::cerr << "ERROR: SDKAuth failed: " << err << std::endl;
        return false;
    }
    
    std::cout << "SDKAuth called successfully, waiting for callback..." << std::endl;
    return true;
}

// ステップ4:認証待ち(WITH MESSAGE LOOP!)
bool WaitForAuthentication(int timeoutSeconds = 30) {
    std::cout << "[3/3] Waiting for authentication..." << std::endl;
    
    auto startTime = std::chrono::steady_clock::now();
    
    while (!g_authenticated && !g_exit) {
        // CRITICAL:SDKコールバックのWindowsメッセージ処理!
        MSG msg;
        while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
            TranslateMessage(&msg);
            DispatchMessage(&msg);
        }
        
        // タイムアウトのチェック
        auto elapsed = std::chrono::duration_cast<std::chrono::seconds>(
            std::chrono::steady_clock::now() - startTime).count();
        
        if (elapsed >= timeoutSeconds) {
            std::cerr << "ERROR: Authentication timeout after " << timeoutSeconds << " seconds" << std::endl;
            return false;
        }
        
        // CPUの回転を避ける小さい睡眠
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
    
    return g_authenticated;
}

// 主な機能
int main() {
    // JWTトークンはこちら
    std::wstring jwt_token = L"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...";
    
    // ステップ1:SDKの初期化
    if (!InitializeSDK()) {
        return 1;
    }
    
    // ステップ2:認証
    if (!AuthenticateSDK(jwt_token)) {
        return 1;
    }
    
    // ステップ3:コールバック待ち
    if (!WaitForAuthentication()) {
        return 1;
    }
    
    std::cout << "\n✓ Authentication complete! Ready to join meeting." << std::endl;
    
    // ミーティングに参加できるようになった...
    
    // クリーンアップ
    if (g_authService) {
        DestroyAuthService(g_authService);
    }
    CleanUPSDK();
    
    return 0;
}
``````

---

## オプション:ネットワーク/プロキシ検出

企業がプロキシの背後にあるアプリケーションが機能する必要がある場合は、ネットワーク接続ハンドラを登録します。 **InitSDK の後** とはいえ、 **認証前** :

``````text
#include <network_connection_handler_interface.h>

class MyNetworkHandler : public INetworkConnectionHandler {
public:
    void onProxyDetectComplete() override {
        std::cout << "[NETWORK] Proxy detection complete" << std::endl;
        // 認証を続行するNOW安全
        g_proxyDetected = true;
    }
    
    void onProxySettingNotification(IProxySettingHandler* handler) override {
        // 必要に応じてプロキシ設定を処理します
        std::cout << "[NETWORK] Proxy settings notification" << std::endl;
    }
    
    void onSSLCertVerifyNotification(ISSLCertVerificationHandler* handler) override {
        // 必要に応じてSSL証明書の検証を処理します
        std::cout << "[NETWORK] SSL cert verification" << std::endl;
    }
};

bool WaitForProxyDetection() {
    // ネットワークヘルパーを作成する
    INetworkConnectionHelper* networkHelper = nullptr;
    CreateNetworkConnectionHelper(&networkHelper);
    
    if (networkHelper) {
        networkHelper->RegisterNetworkConnectionHandler(new MyNetworkHandler());
        
        // プロキシの呼び出しを待ちます。
        while (!g_proxyDetected) {
            MSG msg;
            while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
                TranslateMessage(&msg);
                DispatchMessage(&msg);
            }
            std::this_thread::sleep_for(std::chrono::milliseconds(100));
        }
        
        return true;
    }
    return false;
}
``````

> **使用する場面** : 企業プロキシの背後にあるか、SSL証明書の処理が必要な場合のみ必要です。ほとんどのアプリはこの手順をスキップできます。

---

## JWTトークンセットアップ

### JWTトークンの生成

1. **Zoomマーケットプレイスへ**: https://marketplace.zoom.us/
2. **アプリの作成/選択** : 「開発」→「ビルドアプリ」→「ミーティングSDK」に移動
3. **資格情報の取得** : 「アプリ認証」タブの検索
   - SDKキー(クライアントID)
   - SDKシークレット(クライアントシークレット)
4. **JWT を生成** : 内蔵JWTジェネレーターを使用して、または手動で作成します

### JWTトークンフォーマット

有効なJWTトークン:
- **長谷 正** : 200-500文字
- **スタート**: `eyJ`
- **コンテンツ** : 2つの期間( `.` ) 3つの部分を分離
- **例**: `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhcHBLZXk...`

### 設定ファイルから読み込み

``````text
#include <json/json.h>
#include <fstream>

bool LoadJWTFromConfig(std::wstring& jwt_token) {
    std::ifstream f("config.json");
    if (!f.is_open()) {
        std::cerr << "ERROR: config.json not found" << std::endl;
        return false;
    }
    
    Json::Value config;
    try {
        f >> config;
    } catch (const std::exception& e) {
        std::cerr << "ERROR: Failed to parse config.json: " << e.what() << std::endl;
        return false;
    }
    
    if (config["sdk_jwt"].empty()) {
        std::cerr << "ERROR: sdk_jwt not found in config.json" << std::endl;
        return false;
    }
    
    std::string jwt_str = config["sdk_jwt"].asString();
    jwt_token = std::wstring(jwt_str.begin(), jwt_str.end());
    
    return true;
}
``````

**config.json**:
``````text
{
  "sdk_jwt": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "meeting_number": "1234567890",
  "passcode": "meeting_password"
}
``````

---

## 一般的な認証エラー

### AuthResult エラーコード

| コード | コンテンツ | 意味する | 解決方法 |
|------|------|---------|----------|
| 0 | `AUTHRET_SUCCESS` | ✓ 成功 | 会議に参加し続けよう |
| 1 | `AUTHRET_KEYORSECRETEMPTY` | SDK キー/シークレット 空 | JWTトークンをチェック |
| 3 | `AUTHRET_JWTTOKENWRONG` | 無効なJWT | トークンを再生する |
| 4 | `AUTHRET_OVERTIME` | リクエストタイムアウト | ネットワークをチェック |
| 5 | `AUTHRET_NETWORKISSUE` | ネットワーク問題 | ファイアウォール/インターネットをチェック |
| 7 | `AUTHRET_CLIENT_INCOMPATIBLE` | SDKバージョンの不正マッチ | SDKの更新 |
| 10 | `AUTHRET_JWTTOKENEXPIRED` | 期限切れのJWT | トークンを生成 |

### タイムアウト(コールバックなし)

**シンプトム** : 永遠に待ってから、コールバックが受け取れない

**原因**:
1. **Windows メッセージループを欠損** (最もよくある!)
2. ネットワーク/ファイアウォールブロック
3. 無効なJWT形式

**デリバリー**:
``````text
void onAuthenticationReturn(AuthResult ret) override {
    std::cout << "CALLBACK FIRED! Result: " << ret << std::endl;  // プリントは?
}
``````

「CALLBACK FIRED!」が見つからない場合は、Windowsメッセージ処理は行いません!

### 無効なJWTトークン

**シンプトム** : `AUTHRET_JWTTOKENWRONG` (コード3)

**原因**:
1. トークン有効期限が切れる(典型的に24-48時間)
2. トークンを生成するために使用したSDKキー/シークレットが間違っている
3. 異なるアプリで生成されたトークン
4. 変形トークン

**解決方法**:
- Zoomマーケットプレイスから新しいJWTトークンを生成
- SDK の認証情報マッチの確認
- トークンフォーマットをチェック(「eyJ」で起動)、ドットが2つあります。

### ネットワーク課題

**シンプトム** : `AUTHRET_NETWORKISSUE` (コード 5) またはタイムアウト

**ソリューション**:
- インターネット接続をチェック
- Verifyはブラウザからzoom.usにアクセスすることができます
- Windowsファイアウォールの設定をチェック
- 企業のプロキシの背後にある場合、プロキシ設定が必要な場合
- アンチウィルスを一時的に無効化してテスト

---

## 推奨事項

### 1. 使用する前にJWTを検証する

``````text
bool ValidateJWT(const std::wstring& jwt_token) {
    // チェックの長さ
    if (jwt_token.length() < 100) {
        std::cerr << "JWT token too short: " << jwt_token.length() << std::endl;
        return false;
    }
    
    // "eyJ" で始まるチェック
    if (jwt_token.substr(0, 3) != L"eyJ") {
        std::cerr << "JWT token doesn't start with 'eyJ'" << std::endl;
        return false;
    }
    
    // チェックには2つの点(3つ)があります。
    int dotCount = 0;
    for (wchar_t c : jwt_token) {
        if (c == L'.') dotCount++;
    }
    if (dotCount != 2) {
        std::cerr << "JWT token should have 2 dots, found: " << dotCount << std::endl;
        return false;
    }
    
    return true;
}
``````

### 2. 進捗更新でタイムアウトを追加

``````text
bool WaitForAuthenticationWithProgress(int timeoutSeconds = 30) {
    auto startTime = std::chrono::steady_clock::now();
    int lastProgressSeconds = 0;
    
    while (!g_authenticated && !g_exit) {
        // プロセスメッセージ
        MSG msg;
        while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
            TranslateMessage(&msg);
            DispatchMessage(&msg);
        }
        
        // 進捗状況を5秒ごとに表示
        auto elapsed = std::chrono::duration_cast<std::chrono::seconds>(
            std::chrono::steady_clock::now() - startTime).count();
        
        if (elapsed > lastProgressSeconds && elapsed % 5 == 0) {
            std::cout << "Still waiting... (" << elapsed << "s)" << std::endl;
            lastProgressSeconds = elapsed;
        }
        
        if (elapsed >= timeoutSeconds) {
            return false;
        }
        
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
    
    return g_authenticated;
}
``````

### 3. 故障のクリーンアップ

``````text
void Cleanup() {
    if (g_authService) {
        DestroyAuthService(g_authService);
        g_authService = nullptr;
    }
    CleanUPSDK();
}

int main() {
    if (!InitializeSDK()) {
        return 1;
    }
    
    if (!AuthenticateSDK(jwt_token)) {
        Cleanup();  // 常に故障の清掃
        return 1;
    }
    
    if (!WaitForAuthentication()) {
        Cleanup();
        return 1;
    }
    
    // ・・・SDKを使用する...
    
    Cleanup();  // 成功へのクリーンアップ
    return 0;
}
``````

---

## 認証後: 参加/開始ミーティング

認証後、ミーティングサービスを作成し、参加してください。

``````text
#include <meeting_service_interface.h>

IMeetingService* g_meetingService = nullptr;
bool g_inMeeting = false;

class MyMeetingListener : public IMeetingServiceEvent {
public:
    void onMeetingStatusChanged(MeetingStatus status, int iResult) override {
        std::cout << "[MEETING] Status changed: " << status << std::endl;
        
        switch (status) {
        case MEETING_STATUS_IDLE:
            std::cout << "[MEETING] Idle" << std::endl;
            break;
        case MEETING_STATUS_CONNECTING:
            std::cout << "[MEETING] Connecting..." << std::endl;
            break;
        case MEETING_STATUS_WAITINGFORHOST:
            std::cout << "[MEETING] Waiting for host..." << std::endl;
            break;
        case MEETING_STATUS_INMEETING:
            std::cout << "[MEETING] IN MEETING - Controllers now available!" << std::endl;
            g_inMeeting = true;
            SetupControllers();  // コントローラーを手に入れるNOWの金庫
            break;
        case MEETING_STATUS_DISCONNECTING:
            std::cout << "[MEETING] Disconnecting..." << std::endl;
            break;
        case MEETING_STATUS_ENDED:
            std::cout << "[MEETING] Ended" << std::endl;
            g_inMeeting = false;
            break;
        case MEETING_STATUS_FAILED:
            std::cerr << "[MEETING] FAILED - Error: " << iResult << std::endl;
            break;
        }
    }
    
    void onMeetingStatisticsWarningNotification(StatisticsWarningType type) override {}
    void onMeetingParameterNotification(const MeetingParameter* param) override {}
    void onSuspendParticipantsActivities() override {}
    void onAICompanionActiveChangeNotice(bool active) override {}
    void onMeetingTopicChanged(const zchar_t* topic) override {}
    void onMeetingFullToWatchLiveStream(const zchar_t* url) override {}
    void onUserNetworkStatusChanged(MeetingComponentType type, ConnectionQuality quality, 
                                     unsigned int userId, bool uplink) override {}
#if defined(WIN32)
    void onAppSignalPanelUpdated(IMeetingAppSignalHandler* handler) override {}
#endif
};

bool CreateAndJoinMeeting(UINT64 meetingNumber, const wchar_t* passcode, const wchar_t* userName) {
    // ステップ1:会議サービスを作成する
    SDKError err = CreateMeetingService(&g_meetingService);
    if (err != SDKERR_SUCCESS || !g_meetingService) {
        std::cerr << "ERROR: CreateMeetingService failed: " << err << std::endl;
        return false;
    }
    
    // ステップ2:イベントリスナーを設定する
    g_meetingService->SetEvent(new MyMeetingListener());
    
    // ステップ3:参加パラメータの準備
    JoinParam joinParam;
    joinParam.userType = SDK_UT_WITHOUT_LOGIN;
    
    JoinParam4WithoutLogin& param = joinParam.param.withoutloginuserJoin;
    param.meetingNumber = meetingNumber;
    param.userName = userName;
    param.psw = passcode;
    param.isVideoOff = true;   // Bot は、通常ビデオオフに参加します
    param.isAudioOff = false;  // しかし、音声は聞こえる
    
    // ステップ4:参加!
    err = g_meetingService->Join(joinParam);
    if (err != SDKERR_SUCCESS) {
        std::cerr << "ERROR: Join failed: " << err << std::endl;
        return false;
    }
    
    std::cout << "Join() called, waiting for MEETING_STATUS_INMEETING..." << std::endl;
    return true;
}

// お電話でのご予約はこちら MEETING_STATUS_INMEETING
void SetupControllers() {
    // オーディオ
    IMeetingAudioController* audioCtrl = g_meetingService->GetMeetingAudioController();
    if (audioCtrl) {
        audioCtrl->JoinVoip();
        audioCtrl->MuteAudio(0, true);  // ミュートセルフ
    }
    
    // 映像ビデオ
    IMeetingVideoController* videoCtrl = g_meetingService->GetMeetingVideoController();
    // ...
    
    // チャット
    IMeetingChatController* chatCtrl = g_meetingService->GetMeetingChatController();
    // ...
}
``````

### CRITICAL: コントローラーの可用性

| いつか | コントローラーは利用できますか。 |
|------|----------------------|
| 前の `MEETING_STATUS_INMEETING` | **NO** - 返品 `nullptr` |
| 後 `MEETING_STATUS_INMEETING` | **YES** - 安全にご使用ください。 |
| 後 `MEETING_STATUS_ENDED` | **NO** - ポインタ無効 |

**共通の間違い** : 参加前のコントローラーを受け取ります。 ALWAYSは待ちます `MEETING_STATUS_INMEETING` コールバック!

---

## トラブルシューティング手順

### ステップ1:JWTトークンをチェックする

``````text
std::cout << "JWT length: " << jwt_token.length() << std::endl;
std::cout << "JWT preview: " << jwt_token.substr(0, 30) << "..." << std::endl;
``````

期待される出力:
``````text
JWTの長さ: 358
JWTプレビュー: eyJhbGciOiJIUzI1NiIsInR5cCI ...
``````

### ステップ2:SDKAuthのリターンの確認

``````text
SDKError err = g_authService->SDKAuth(authContext);
std::cout << "SDKAuth returned: " << err << std::endl;
``````

- `0` ( SDKERR_SUCCESS) ) よい, callback の待ち合わせ
- 非ゼロ: 即時エラー、JWT形式をチェック

### ステップ3:コールバック火災の確認

ログインを追加 `onAuthenticationReturn` :
``````text
void onAuthenticationReturn(AuthResult ret) override {
    std::cout << "*** CALLBACK RECEIVED ***" << std::endl;  // まずは、
    // ・・・コードの残り...
}
``````

「CALLBACK RECEIVED」が見つからない場合は、メッセージループが必要です!

### ステップ4:テストネットワーク

``````text
// SDKAuth の前の
std::cout << "Testing network..." << std::endl;
// zoom.usにアクセスするか、インターネット接続をチェックしてください
``````

---

## 関連資料

- [Windowsメッセージループ](../troubleshooting/windows-message-loop.md) - なぜコールバックが火をしないのか
- [エラーのビルド](../troubleshooting/build-errors.md) - 編集の問題
- [JWTトークン生成](../../../oauth/SKILL.ja.md) - JWTトークンの作成
- [会議に参加する](../SKILL.ja.md) - 認証後次の手順

---

<details>
<summary>原文を開く</summary>

````text
# Authentication Flow Pattern

Complete guide to authenticating with the Zoom Windows SDK using JWT tokens.

---

## Overview

Authentication is the first required step before joining meetings. The SDK uses JWT (JSON Web Token) authentication for Meeting SDK apps.

### Flow Sequence

```
1. Initialize SDK (InitSDK)
2. [OPTIONAL] Register Network Connection Handler for proxy detection
   2a. Wait for onProxyDetectComplete() callback
3. Create Auth Service (CreateAuthService)
4. Set Event Listener (SetEvent)
5. Call SDKAuth with JWT token
6. Process Windows messages (CRITICAL!)
7. Wait for onAuthenticationReturn callback
8. Create Meeting Service (CreateMeetingService)
9. Join/Start meeting
10. Wait for MEETING_STATUS_INMEETING callback
11. NOW safe to use controllers (GetMeetingAudioController, etc.)
```

### State Machine

```
┌──────────────┐    InitSDK()     ┌──────────────┐
│   UNINITIALIZED  │ ─────────────► │  INITIALIZED   │
└──────────────┘                 └───────┬──────┘
                                         │
                                         │ CreateAuthService() + SDKAuth()
                                         ▼
┌──────────────┐  onAuthenticationReturn ┌──────────────┐
│    MEETING      │ ◄─────────────────── │ AUTHENTICATING │
│    READY        │   (AUTHRET_SUCCESS)  └──────────────┘
└───────┬──────┘
        │
        │ Join() or Start()
        ▼
┌──────────────┐  onMeetingStatusChanged ┌──────────────┐
│   IN MEETING    │ ◄─────────────────── │   JOINING     │
│ (Controllers OK)│ (MEETING_STATUS_     └──────────────┘
└──────────────┘   INMEETING)
```

---

## Complete Working Example

```cpp
#include <windows.h>
#include <cstdint>
#include <zoom_sdk.h>
#include <auth_service_interface.h>
#include <iostream>
#include <chrono>
#include <thread>

using namespace ZOOM_SDK_NAMESPACE;

// Global state
bool g_authenticated = false;
bool g_exit = false;
IAuthService* g_authService = nullptr;

// Step 1: Create Event Listener
class MyAuthListener : public IAuthServiceEvent {
public:
    void onAuthenticationReturn(AuthResult ret) override {
        std::cout << "[AUTH] Callback received! Result: " << ret << std::endl;
        
        switch (ret) {
        case AUTHRET_SUCCESS:
            std::cout << "[AUTH] Authentication successful!" << std::endl;
            g_authenticated = true;
            break;
        case AUTHRET_KEYORSECRETEMPTY:
            std::cerr << "[AUTH] ERROR: SDK Key or Secret is empty" << std::endl;
            break;
        case AUTHRET_JWTTOKENWRONG:
            std::cerr << "[AUTH] ERROR: JWT token is invalid" << std::endl;
            break;
        case AUTHRET_OVERTIME:
            std::cerr << "[AUTH] ERROR: Authentication timeout" << std::endl;
            break;
        case AUTHRET_NETWORKISSUE:
            std::cerr << "[AUTH] ERROR: Network connection issue" << std::endl;
            break;
        default:
            std::cerr << "[AUTH] ERROR: Unknown error: " << ret << std::endl;
        }
    }
    
    void onLoginReturnWithReason(LOGINSTATUS ret, IAccountInfo* info, LoginFailReason reason) override {
        // Not used for JWT auth
    }
    
    void onLogout() override {
        std::cout << "[AUTH] Logged out" << std::endl;
    }
    
    void onZoomIdentityExpired() override {
        std::cout << "[AUTH] Zoom identity expired" << std::endl;
    }
    
    void onZoomAuthIdentityExpired() override {
        std::cout << "[AUTH] Zoom auth identity expired" << std::endl;
    }
    
    #if defined(WIN32)
    void onNotificationServiceStatus(SDKNotificationServiceStatus status, 
                                     SDKNotificationServiceError error) override {
        std::cout << "[AUTH] Notification service status: " << status << std::endl;
    }
    #endif
};

// Step 2: Initialize SDK
bool InitializeSDK() {
    std::cout << "[1/3] Initializing SDK..." << std::endl;
    
    InitParam initParam;
    initParam.strWebDomain = L"https://zoom.us";
    initParam.strSupportUrl = L"https://zoom.us";
    initParam.emLanguageID = LANGUAGE_English;
    initParam.enableLogByDefault = true;
    initParam.enableGenerateDump = true;
    
    SDKError err = InitSDK(initParam);
    if (err != SDKERR_SUCCESS) {
        std::cerr << "ERROR: InitSDK failed: " << err << std::endl;
        return false;
    }
    
    std::cout << "SDK initialized successfully" << std::endl;
    return true;
}

// Step 3: Authenticate
bool AuthenticateSDK(const std::wstring& jwt_token) {
    std::cout << "[2/3] Authenticating..." << std::endl;
    
    // Create auth service
    SDKError err = CreateAuthService(&g_authService);
    if (err != SDKERR_SUCCESS || !g_authService) {
        std::cerr << "ERROR: CreateAuthService failed: " << err << std::endl;
        return false;
    }
    std::cout << "Auth service created" << std::endl;
    
    // Set event listener
    err = g_authService->SetEvent(new MyAuthListener());
    if (err != SDKERR_SUCCESS) {
        std::cerr << "ERROR: SetEvent failed: " << err << std::endl;
        return false;
    }
    std::cout << "Event listener set" << std::endl;
    
    // Validate JWT token
    if (jwt_token.empty()) {
        std::cerr << "ERROR: JWT token is empty!" << std::endl;
        return false;
    }
    std::cout << "JWT token length: " << jwt_token.length() << " characters" << std::endl;
    
    // Create auth context
    AuthContext authContext;
    authContext.jwt_token = jwt_token.c_str();
    
    // Call SDKAuth
    err = g_authService->SDKAuth(authContext);
    if (err != SDKERR_SUCCESS) {
        std::cerr << "ERROR: SDKAuth failed: " << err << std::endl;
        return false;
    }
    
    std::cout << "SDKAuth called successfully, waiting for callback..." << std::endl;
    return true;
}

// Step 4: Wait for Authentication (WITH MESSAGE LOOP!)
bool WaitForAuthentication(int timeoutSeconds = 30) {
    std::cout << "[3/3] Waiting for authentication..." << std::endl;
    
    auto startTime = std::chrono::steady_clock::now();
    
    while (!g_authenticated && !g_exit) {
        // CRITICAL: Process Windows messages for SDK callbacks!
        MSG msg;
        while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
            TranslateMessage(&msg);
            DispatchMessage(&msg);
        }
        
        // Check timeout
        auto elapsed = std::chrono::duration_cast<std::chrono::seconds>(
            std::chrono::steady_clock::now() - startTime).count();
        
        if (elapsed >= timeoutSeconds) {
            std::cerr << "ERROR: Authentication timeout after " << timeoutSeconds << " seconds" << std::endl;
            return false;
        }
        
        // Small sleep to avoid CPU spinning
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
    
    return g_authenticated;
}

// Main function
int main() {
    // Your JWT token here
    std::wstring jwt_token = L"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...";
    
    // Step 1: Initialize SDK
    if (!InitializeSDK()) {
        return 1;
    }
    
    // Step 2: Authenticate
    if (!AuthenticateSDK(jwt_token)) {
        return 1;
    }
    
    // Step 3: Wait for callback
    if (!WaitForAuthentication()) {
        return 1;
    }
    
    std::cout << "\n✓ Authentication complete! Ready to join meeting." << std::endl;
    
    // Now you can join meetings...
    
    // Cleanup
    if (g_authService) {
        DestroyAuthService(g_authService);
    }
    CleanUPSDK();
    
    return 0;
}
```

---

## Optional: Network/Proxy Detection

If your app needs to work behind corporate proxies, register the network connection handler **after InitSDK** but **before authentication**:

```cpp
#include <network_connection_handler_interface.h>

class MyNetworkHandler : public INetworkConnectionHandler {
public:
    void onProxyDetectComplete() override {
        std::cout << "[NETWORK] Proxy detection complete" << std::endl;
        // NOW safe to proceed with authentication
        g_proxyDetected = true;
    }
    
    void onProxySettingNotification(IProxySettingHandler* handler) override {
        // Handle proxy settings if needed
        std::cout << "[NETWORK] Proxy settings notification" << std::endl;
    }
    
    void onSSLCertVerifyNotification(ISSLCertVerificationHandler* handler) override {
        // Handle SSL cert verification if needed
        std::cout << "[NETWORK] SSL cert verification" << std::endl;
    }
};

bool WaitForProxyDetection() {
    // Create network helper
    INetworkConnectionHelper* networkHelper = nullptr;
    CreateNetworkConnectionHelper(&networkHelper);
    
    if (networkHelper) {
        networkHelper->RegisterNetworkConnectionHandler(new MyNetworkHandler());
        
        // Wait for onProxyDetectComplete callback
        while (!g_proxyDetected) {
            MSG msg;
            while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
                TranslateMessage(&msg);
                DispatchMessage(&msg);
            }
            std::this_thread::sleep_for(std::chrono::milliseconds(100));
        }
        
        return true;
    }
    return false;
}
```

> **When to use**: Only needed if you're behind a corporate proxy or need SSL certificate handling. Most apps can skip this step.

---

## JWT Token Setup

### Generating JWT Token

1. **Go to Zoom Marketplace**: https://marketplace.zoom.us/
2. **Create/Select App**: Go to "Develop" → "Build App" → "Meeting SDK"
3. **Get Credentials**: Find "App Credentials" tab
   - SDK Key (Client ID)
   - SDK Secret (Client Secret)
4. **Generate JWT**: Use the built-in JWT generator or create manually

### JWT Token Format

Valid JWT token:
- **Length**: 200-500 characters
- **Starts with**: `eyJ`
- **Contains**: Two periods (`.`) separating three parts
- **Example**: `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhcHBLZXk...`

### Loading from Configuration File

```cpp
#include <json/json.h>
#include <fstream>

bool LoadJWTFromConfig(std::wstring& jwt_token) {
    std::ifstream f("config.json");
    if (!f.is_open()) {
        std::cerr << "ERROR: config.json not found" << std::endl;
        return false;
    }
    
    Json::Value config;
    try {
        f >> config;
    } catch (const std::exception& e) {
        std::cerr << "ERROR: Failed to parse config.json: " << e.what() << std::endl;
        return false;
    }
    
    if (config["sdk_jwt"].empty()) {
        std::cerr << "ERROR: sdk_jwt not found in config.json" << std::endl;
        return false;
    }
    
    std::string jwt_str = config["sdk_jwt"].asString();
    jwt_token = std::wstring(jwt_str.begin(), jwt_str.end());
    
    return true;
}
```

**config.json**:
```json
{
  "sdk_jwt": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "meeting_number": "1234567890",
  "passcode": "meeting_password"
}
```

---

## Common Authentication Errors

### AuthResult Error Codes

| Code | Enum | Meaning | Solution |
|------|------|---------|----------|
| 0 | `AUTHRET_SUCCESS` | ✓ Success | Continue to join meeting |
| 1 | `AUTHRET_KEYORSECRETEMPTY` | SDK Key/Secret empty | Check JWT token |
| 3 | `AUTHRET_JWTTOKENWRONG` | Invalid JWT | Regenerate token |
| 4 | `AUTHRET_OVERTIME` | Request timeout | Check network |
| 5 | `AUTHRET_NETWORKISSUE` | Network problem | Check firewall/internet |
| 7 | `AUTHRET_CLIENT_INCOMPATIBLE` | SDK version mismatch | Update SDK |
| 10 | `AUTHRET_JWTTOKENEXPIRED` | JWT expired | Generate fresh token |

### Timeout (No Callback)

**Symptom**: Waiting forever, no callback received

**Causes**:
1. **Missing Windows message loop** (most common!)
2. Network/firewall blocking
3. Invalid JWT format

**Debug**:
```cpp
void onAuthenticationReturn(AuthResult ret) override {
    std::cout << "CALLBACK FIRED! Result: " << ret << std::endl;  // Does this print?
}
```

If you never see "CALLBACK FIRED!", you're not processing Windows messages!

### Invalid JWT Token

**Symptom**: `AUTHRET_JWTTOKENWRONG` (code 3)

**Causes**:
1. Token expired (typically 24-48 hours)
2. Wrong SDK Key/Secret used to generate token
3. Token generated for different app
4. Malformed token

**Solution**:
- Generate fresh JWT token from Zoom Marketplace
- Verify SDK credentials match
- Check token format (starts with "eyJ", has two dots)

### Network Issues

**Symptom**: `AUTHRET_NETWORKISSUE` (code 5) or timeout

**Solutions**:
- Check internet connection
- Verify can access zoom.us from browser
- Check Windows Firewall settings
- If behind corporate proxy, may need proxy configuration
- Temporarily disable antivirus to test

---

## Best Practices

### 1. Validate JWT Before Using

```cpp
bool ValidateJWT(const std::wstring& jwt_token) {
    // Check length
    if (jwt_token.length() < 100) {
        std::cerr << "JWT token too short: " << jwt_token.length() << std::endl;
        return false;
    }
    
    // Check starts with "eyJ"
    if (jwt_token.substr(0, 3) != L"eyJ") {
        std::cerr << "JWT token doesn't start with 'eyJ'" << std::endl;
        return false;
    }
    
    // Check has two dots (three parts)
    int dotCount = 0;
    for (wchar_t c : jwt_token) {
        if (c == L'.') dotCount++;
    }
    if (dotCount != 2) {
        std::cerr << "JWT token should have 2 dots, found: " << dotCount << std::endl;
        return false;
    }
    
    return true;
}
```

### 2. Add Timeout with Progress Updates

```cpp
bool WaitForAuthenticationWithProgress(int timeoutSeconds = 30) {
    auto startTime = std::chrono::steady_clock::now();
    int lastProgressSeconds = 0;
    
    while (!g_authenticated && !g_exit) {
        // Process messages
        MSG msg;
        while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
            TranslateMessage(&msg);
            DispatchMessage(&msg);
        }
        
        // Show progress every 5 seconds
        auto elapsed = std::chrono::duration_cast<std::chrono::seconds>(
            std::chrono::steady_clock::now() - startTime).count();
        
        if (elapsed > lastProgressSeconds && elapsed % 5 == 0) {
            std::cout << "Still waiting... (" << elapsed << "s)" << std::endl;
            lastProgressSeconds = elapsed;
        }
        
        if (elapsed >= timeoutSeconds) {
            return false;
        }
        
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
    
    return g_authenticated;
}
```

### 3. Cleanup on Failure

```cpp
void Cleanup() {
    if (g_authService) {
        DestroyAuthService(g_authService);
        g_authService = nullptr;
    }
    CleanUPSDK();
}

int main() {
    if (!InitializeSDK()) {
        return 1;
    }
    
    if (!AuthenticateSDK(jwt_token)) {
        Cleanup();  // Always cleanup on failure
        return 1;
    }
    
    if (!WaitForAuthentication()) {
        Cleanup();
        return 1;
    }
    
    // ... use SDK ...
    
    Cleanup();  // Cleanup on success too
    return 0;
}
```

---

## After Authentication: Join/Start Meeting

Once authenticated, create the meeting service and join:

```cpp
#include <meeting_service_interface.h>

IMeetingService* g_meetingService = nullptr;
bool g_inMeeting = false;

class MyMeetingListener : public IMeetingServiceEvent {
public:
    void onMeetingStatusChanged(MeetingStatus status, int iResult) override {
        std::cout << "[MEETING] Status changed: " << status << std::endl;
        
        switch (status) {
        case MEETING_STATUS_IDLE:
            std::cout << "[MEETING] Idle" << std::endl;
            break;
        case MEETING_STATUS_CONNECTING:
            std::cout << "[MEETING] Connecting..." << std::endl;
            break;
        case MEETING_STATUS_WAITINGFORHOST:
            std::cout << "[MEETING] Waiting for host..." << std::endl;
            break;
        case MEETING_STATUS_INMEETING:
            std::cout << "[MEETING] IN MEETING - Controllers now available!" << std::endl;
            g_inMeeting = true;
            SetupControllers();  // NOW safe to get controllers
            break;
        case MEETING_STATUS_DISCONNECTING:
            std::cout << "[MEETING] Disconnecting..." << std::endl;
            break;
        case MEETING_STATUS_ENDED:
            std::cout << "[MEETING] Ended" << std::endl;
            g_inMeeting = false;
            break;
        case MEETING_STATUS_FAILED:
            std::cerr << "[MEETING] FAILED - Error: " << iResult << std::endl;
            break;
        }
    }
    
    void onMeetingStatisticsWarningNotification(StatisticsWarningType type) override {}
    void onMeetingParameterNotification(const MeetingParameter* param) override {}
    void onSuspendParticipantsActivities() override {}
    void onAICompanionActiveChangeNotice(bool active) override {}
    void onMeetingTopicChanged(const zchar_t* topic) override {}
    void onMeetingFullToWatchLiveStream(const zchar_t* url) override {}
    void onUserNetworkStatusChanged(MeetingComponentType type, ConnectionQuality quality, 
                                     unsigned int userId, bool uplink) override {}
#if defined(WIN32)
    void onAppSignalPanelUpdated(IMeetingAppSignalHandler* handler) override {}
#endif
};

bool CreateAndJoinMeeting(UINT64 meetingNumber, const wchar_t* passcode, const wchar_t* userName) {
    // Step 1: Create meeting service
    SDKError err = CreateMeetingService(&g_meetingService);
    if (err != SDKERR_SUCCESS || !g_meetingService) {
        std::cerr << "ERROR: CreateMeetingService failed: " << err << std::endl;
        return false;
    }
    
    // Step 2: Set event listener
    g_meetingService->SetEvent(new MyMeetingListener());
    
    // Step 3: Prepare join parameters
    JoinParam joinParam;
    joinParam.userType = SDK_UT_WITHOUT_LOGIN;
    
    JoinParam4WithoutLogin& param = joinParam.param.withoutloginuserJoin;
    param.meetingNumber = meetingNumber;
    param.userName = userName;
    param.psw = passcode;
    param.isVideoOff = true;   // Bot typically joins with video off
    param.isAudioOff = false;  // But audio on to hear
    
    // Step 4: Join!
    err = g_meetingService->Join(joinParam);
    if (err != SDKERR_SUCCESS) {
        std::cerr << "ERROR: Join failed: " << err << std::endl;
        return false;
    }
    
    std::cout << "Join() called, waiting for MEETING_STATUS_INMEETING..." << std::endl;
    return true;
}

// Call this ONLY after MEETING_STATUS_INMEETING
void SetupControllers() {
    // Audio
    IMeetingAudioController* audioCtrl = g_meetingService->GetMeetingAudioController();
    if (audioCtrl) {
        audioCtrl->JoinVoip();
        audioCtrl->MuteAudio(0, true);  // Mute self
    }
    
    // Video
    IMeetingVideoController* videoCtrl = g_meetingService->GetMeetingVideoController();
    // ...
    
    // Chat
    IMeetingChatController* chatCtrl = g_meetingService->GetMeetingChatController();
    // ...
}
```

### CRITICAL: Controller Availability

| When | Controllers Available? |
|------|----------------------|
| Before `MEETING_STATUS_INMEETING` | **NO** - Returns `nullptr` |
| After `MEETING_STATUS_INMEETING` | **YES** - Safe to use |
| After `MEETING_STATUS_ENDED` | **NO** - Pointers invalid |

**Common mistake**: Getting controllers before joining. ALWAYS wait for the `MEETING_STATUS_INMEETING` callback!

---

## Troubleshooting Steps

### Step 1: Check JWT Token

```cpp
std::cout << "JWT length: " << jwt_token.length() << std::endl;
std::cout << "JWT preview: " << jwt_token.substr(0, 30) << "..." << std::endl;
```

Expected output:
```
JWT length: 358
JWT preview: eyJhbGciOiJIUzI1NiIsInR5cCI...
```

### Step 2: Verify SDKAuth Return

```cpp
SDKError err = g_authService->SDKAuth(authContext);
std::cout << "SDKAuth returned: " << err << std::endl;
```

- `0` (SDKERR_SUCCESS): Good, wait for callback
- Non-zero: Immediate error, check JWT format

### Step 3: Confirm Callback Fires

Add logging in `onAuthenticationReturn`:
```cpp
void onAuthenticationReturn(AuthResult ret) override {
    std::cout << "*** CALLBACK RECEIVED ***" << std::endl;  // First line!
    // ... rest of code ...
}
```

If you never see "CALLBACK RECEIVED", you need a message loop!

### Step 4: Test Network

```cpp
// Before SDKAuth
std::cout << "Testing network..." << std::endl;
// Try to access zoom.us or check internet connection
```

---

## See Also

- [Windows Message Loop](../troubleshooting/windows-message-loop.md) - Why callbacks don't fire
- [Build Errors](../troubleshooting/build-errors.md) - Compilation issues
- [JWT Token Generation](../../../oauth/SKILL.md) - Creating JWT tokens
- [Joining Meetings](../SKILL.md) - Next steps after authentication
````

</details>
