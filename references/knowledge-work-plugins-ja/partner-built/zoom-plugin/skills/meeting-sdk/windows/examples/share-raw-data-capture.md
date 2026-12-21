# スクリーン共有の未加工データ キャプチャ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/examples/share-raw-data-capture.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/examples/share-raw-data-capture.md`

# スクリーン共有の未加工データ キャプチャ

## 概要

ミーティングSDKでは、参加者が画面を共有した状態で生の画面共有データ(YUV420フレーム)を受け取ることができます。この機能は同じ`IZoomSDKRenderer`と`IZoomSDKRendererDelegate`パターンをビデオキャプチャとして使用していますが、`RAW_DATA_TYPE_VIDEO`ではなく`RAW_DATA_TYPE_SHARE`にサブスクリプションを購読します。

## 建築設計

``````text
IMeetingService
    ├── GetMeetingShareController() → IMeetingShareController() の検索結果
    │ └── GetViewableSharingUserList()
    │
    └── GetMeetingRecordingController() → IMeetingRecordingController() の検索結果
                                               └── スタートラウレコーディング()

createRenderer() → IZoomSDKRenderer() → IZoomSDKRenderer() → IZoomSDKKRenderer()
                       ├──購読(userId, RAW_DATA_TYPE_SHARE)
                       └── 未登録()

IZoomSDKRendererDelegate(実装)
    └── onRawDataFrameReceived(YUVRawDataI420*)
``````

## 必須ヘッダー

``````text
#include <meeting_service_interface.h>
#include <meeting_service_components/meeting_sharing_interface.h>
#include <meeting_service_components/meeting_recording_interface.h>
#include <rawdata/zoom_rawdata_api.h>
#include <rawdata/rawdata_renderer_interface.h>
``````

## ステップ1: レンダリング・デリゲートの実装

``````text
// ZoomSDKShareRendererDelegate.h
#pragma once
#include <rawdata/rawdata_renderer_interface.h>
#include <fstream>
#include <string>

class ZoomSDKShareRendererDelegate : public ZOOMSDK::IZoomSDKRendererDelegate {
public:
    ZoomSDKShareRendererDelegate();
    virtual ~ZoomSDKShareRendererDelegate();

    // シェアフレームが受け取ったときに呼び出される
    virtual void onRawDataFrameReceived(ZOOMSDK::YUVRawDataI420* data) override;

    // レンダーステータスが変更されたときに呼び出される
    virtual void onRawDataStatusChanged(
        ZOOMSDK::RawDataStatus status
    ) override;

    // 解像度変更時に呼び出される
    virtual void onRendererBeDestroyed() override;

    // フレーム統計
    unsigned int getFrameCount() const { return m_frameCount; }
    void resetFrameCount() { m_frameCount = 0; }

    // 有効/無効なファイル出力
    void enableFileOutput(const std::string& filename);
    void disableFileOutput();

private:
    unsigned int m_frameCount;
    std::ofstream m_outputFile;
    bool m_writeToFile;
    int m_lastWidth;
    int m_lastHeight;
};
``````

``````text
// ZoomSDKShareRendererDelegate.cpp
#include "ZoomSDKShareRendererDelegate.h"
#include <iostream>

using namespace ZOOMSDK;

ZoomSDKShareRendererDelegate::ZoomSDKShareRendererDelegate()
    : m_frameCount(0)
    , m_writeToFile(false)
    , m_lastWidth(0)
    , m_lastHeight(0) {}

ZoomSDKShareRendererDelegate::~ZoomSDKShareRendererDelegate() {
    disableFileOutput();
}

void ZoomSDKShareRendererDelegate::onRawDataFrameReceived(YUVRawDataI420* data) {
    if (!data) return;

    m_frameCount++;

    // フレームの次元を得て下さい
    unsigned int width = data->GetStreamWidth();
    unsigned int height = data->GetStreamHeight();

    // 解像度変更の確認
    if (width != m_lastWidth || height != m_lastHeight) {
        std::cout << "[Share] Resolution changed: " 
                  << width << "x" << height << std::endl;
        m_lastWidth = width;
        m_lastHeight = height;
    }

    // 定期的にログを記録
    if (m_frameCount % 30 == 0) {
        std::cout << "[Share] Frame " << m_frameCount 
                  << " - " << width << "x" << height 
                  << std::endl;
    }

    // YUV420データアクセス
    char* yBuffer = data->GetYBuffer();
    char* uBuffer = data->GetUBuffer();
    char* vBuffer = data->GetVBuffer();

    // YUV420 のバッファサイズを計算する
    unsigned int ySize = width * height;
    unsigned int uvSize = (width / 2) * (height / 2);

    // 有効にされている場合は、ファイルへ書き込み
    if (m_writeToFile && m_outputFile.is_open()) {
        m_outputFile.write(yBuffer, ySize);
        m_outputFile.write(uBuffer, uvSize);
        m_outputFile.write(vBuffer, uvSize);
    }

    // フレームを処理する(例えば、表示、エンコード、分析)
    // データは YUV I420 形式です。
    // - Y平面:幅*高さバイト(内)
    // - U平面:(幅/2) * (高さ/2)バイト(クロムンス)
    // - V平面:(幅/2) * (高さ/2)バイト(クロムンス)
}

void ZoomSDKShareRendererDelegate::onRawDataStatusChanged(RawDataStatus status) {
    switch (status) {
        case RawData_On:
            std::cout << "[Share] Raw data: ON" << std::endl;
            break;
        case RawData_Off:
            std::cout << "[Share] Raw data: OFF" << std::endl;
            break;
        default:
            std::cout << "[Share] Raw data status: " << status << std::endl;
    }
}

void ZoomSDKShareRendererDelegate::onRendererBeDestroyed() {
    std::cout << "[Share] Renderer being destroyed" << std::endl;
    disableFileOutput();
}

void ZoomSDKShareRendererDelegate::enableFileOutput(const std::string& filename) {
    disableFileOutput();
    m_outputFile.open(filename, std::ios::binary);
    if (m_outputFile.is_open()) {
        m_writeToFile = true;
        std::cout << "[Share] Writing to: " << filename << std::endl;
    }
}

void ZoomSDKShareRendererDelegate::disableFileOutput() {
    if (m_outputFile.is_open()) {
        m_outputFile.close();
    }
    m_writeToFile = false;
}
``````

## ステップ2:共有キャプチャを初期化

``````text
// グローバル変数
ZoomSDKShareRendererDelegate* g_shareDelegate = nullptr;
IZoomSDKRenderer* g_shareRenderer = nullptr;
IMeetingShareController* g_shareController = nullptr;
IMeetingRecordingController* g_recordController = nullptr;

void initializeShareCapture(IMeetingService* meetingService) {
    // コントローラーを入手
    g_shareController = meetingService->GetMeetingShareController();
    g_recordController = meetingService->GetMeetingRecordingController();
    
    if (!g_shareController || !g_recordController) {
        std::cerr << "Failed to get controllers" << std::endl;
        return;
    }
    
    // デリゲートを作成する
    g_shareDelegate = new ZoomSDKShareRendererDelegate();
    
    std::cout << "Share capture initialized" << std::endl;
}
``````

## ステップ3:共有ユーザーを見つけて登録する

``````text
unsigned int getSharingUserId() {
    if (!g_shareController) return 0;
    
    // ユーザーの共有リストを取得する
    IList<unsigned int>* sharingUsers = g_shareController->GetViewableSharingUserList();
    
    if (!sharingUsers || sharingUsers->GetCount() == 0) {
        std::cout << "No one is sharing" << std::endl;
        return 0;
    }
    
    // 初めてのユーザー共有
    unsigned int userId = sharingUsers->GetItem(0);
    std::cout << "User " << userId << " is sharing" << std::endl;
    
    return userId;
}

void startShareCapture() {
    if (!g_shareDelegate) return;
    
    // 生記録を最初に開始(生データアクセスの必須)
    SDKError err = g_recordController->StartRawRecording();
    if (err != SDKERR_SUCCESS) {
        std::cerr << "Failed to start raw recording: " << err << std::endl;
        return;
    }
    
    // レンダリング者の作成
    err = createRenderer(&g_shareRenderer, g_shareDelegate);
    if (err != SDKERR_SUCCESS) {
        std::cerr << "Failed to create renderer: " << err << std::endl;
        return;
    }
    
    // 共有ユーザーの取得
    unsigned int userId = getSharingUserId();
    if (userId == 0) {
        std::cout << "No sharing user to subscribe to" << std::endl;
        return;
    }
    
    // 生データを共有する
    err = g_shareRenderer->subscribe(userId, RAW_DATA_TYPE_SHARE);
    if (err == SDKERR_SUCCESS) {
        std::cout << "Subscribed to share from user " << userId << std::endl;
        
        // 必要に応じてファイルに保存
        g_shareDelegate->enableFileOutput("share_capture.yuv");
    } else {
        std::cerr << "Failed to subscribe: " << err << std::endl;
    }
}

void stopShareCapture() {
    if (g_shareRenderer) {
        g_shareRenderer->unSubscribe();
        std::cout << "Unsubscribed from share" << std::endl;
    }
    
    if (g_shareDelegate) {
        g_shareDelegate->disableFileOutput();
    }
}
``````

## ステップ4: ハンドル共有イベント

共有の開始/停止時に知っておくには、共有コントローラーイベントリスナーを実行します。

``````text
// MeetingShareCtrlEventListener.h
#pragma once
#include <meeting_service_components/meeting_sharing_interface.h>

class MeetingShareCtrlEventListener : public ZOOMSDK::IMeetingShareCtrlEvent {
public:
    using ShareStartedCallback = std::function<void(unsigned int)>;
    using ShareStoppedCallback = std::function<void()>;
    
    MeetingShareCtrlEventListener(
        ShareStartedCallback onStarted = nullptr,
        ShareStoppedCallback onStopped = nullptr
    );

    // 共有ステータスが変更されました
    virtual void onSharingStatus(
        ZOOMSDK::SharingStatus status,
        unsigned int userId
    ) override;

    // 誰かが共有を開始
    virtual void onLockShareStatus(bool bLocked) override;
    
    // コンテンツの変更
    virtual void onShareContentNotification(
        ZOOMSDK::ShareInfo* shareInfo
    ) override;

    // 多シェア
    virtual void onMultiShareSwitchToSingleShareNeedConfirm(
        ZOOMSDK::IShareSwitchMultiToSingleConfirmHandler* handler
    ) override;

    virtual void onShareSettingTypeChangedNotification(
        ZOOMSDK::ShareSettingType type
    ) override;

    virtual void onSharedVideoEnded() override;

private:
    ShareStartedCallback m_onStarted;
    ShareStoppedCallback m_onStopped;
};
``````

``````text
// MeetingShareCtrlEventListener.cpp
#include "MeetingShareCtrlEventListener.h"
#include <iostream>

using namespace ZOOMSDK;

MeetingShareCtrlEventListener::MeetingShareCtrlEventListener(
    ShareStartedCallback onStarted,
    ShareStoppedCallback onStopped
) : m_onStarted(onStarted), m_onStopped(onStopped) {}

void MeetingShareCtrlEventListener::onSharingStatus(
    SharingStatus status,
    unsigned int userId
) {
    switch (status) {
        case Sharing_Self_Send_Begin:
            std::cout << "Started sharing (self)" << std::endl;
            break;
        case Sharing_Self_Send_End:
            std::cout << "Stopped sharing (self)" << std::endl;
            break;
        case Sharing_Other_Share_Begin:
            std::cout << "User " << userId << " started sharing" << std::endl;
            if (m_onStarted) m_onStarted(userId);
            break;
        case Sharing_Other_Share_End:
            std::cout << "User " << userId << " stopped sharing" << std::endl;
            if (m_onStopped) m_onStopped();
            break;
        case Sharing_View_Other_Sharing:
            std::cout << "Viewing share from user " << userId << std::endl;
            break;
        case Sharing_Pause:
            std::cout << "Sharing paused" << std::endl;
            break;
        case Sharing_Resume:
            std::cout << "Sharing resumed" << std::endl;
            break;
        default:
            std::cout << "Sharing status: " << status << std::endl;
    }
}

void MeetingShareCtrlEventListener::onLockShareStatus(bool bLocked) {
    std::cout << "Share lock: " << (bLocked ? "LOCKED" : "UNLOCKED") << std::endl;
}

void MeetingShareCtrlEventListener::onShareContentNotification(ShareInfo* shareInfo) {
    if (shareInfo) {
        std::cout << "Share content changed" << std::endl;
    }
}

void MeetingShareCtrlEventListener::onMultiShareSwitchToSingleShareNeedConfirm(
    IShareSwitchMultiToSingleConfirmHandler* handler
) {
    // シングルシェアスイッチにマルチシェアをハンドル
}

void MeetingShareCtrlEventListener::onShareSettingTypeChangedNotification(
    ShareSettingType type
) {
    std::cout << "Share setting changed" << std::endl;
}

void MeetingShareCtrlEventListener::onSharedVideoEnded() {
    std::cout << "Shared video ended" << std::endl;
}
``````

## 完全な統合の例

``````text
// グローバルシェアイベントリスナー
MeetingShareCtrlEventListener* g_shareEventListener = nullptr;

void onInMeeting(IMeetingService* meetingService) {
    // シェアキャプチャを初期化
    initializeShareCapture(meetingService);
    
    // シェアイベントリスナーの設定
    g_shareEventListener = new MeetingShareCtrlEventListener(
        // シェア開始
        [](unsigned int userId) {
            std::cout << "Starting capture for user " << userId << std::endl;
            startShareCapture();
        },
        // 株式の停止
        []() {
            std::cout << "Stopping capture" << std::endl;
            stopShareCapture();
        }
    );
    
    g_shareController->SetEvent(g_shareEventListener);
    
    // 既に誰かが共有しているかどうかチェック
    unsigned int sharingUser = getSharingUserId();
    if (sharingUser != 0) {
        startShareCapture();
    }
}

// クリーンアップ
void cleanup() {
    stopShareCapture();
    
    if (g_shareRenderer) {
        // 退会時にレンダーを破棄します
        g_shareRenderer = nullptr;
    }
    
    delete g_shareDelegate;
    g_shareDelegate = nullptr;
    
    delete g_shareEventListener;
    g_shareEventListener = nullptr;
}
``````

## ステータス値の共有

``````text
enum SharingStatus {
    Sharing_Self_Send_Begin,     // シェアを開始
    Sharing_Self_Send_End,       // 共有を中止
    Sharing_Other_Share_Begin,   // 他の人が共有を開始
    Sharing_Other_Share_End,     // 他の人が共有を中止する
    Sharing_View_Other_Sharing,  // 誰かのシェアを見る
    Sharing_Pause,               // 共有のパユース
    Sharing_Resume,              // 共有再開
    Sharing_ContentTypeChange,   // コンテンツタイプ変更
    Sharing_SelfStartAudioShare, // オーディオシェアの開始
    Sharing_SelfStopAudioShare   // オーディオシェアをストップ
};
``````

## 生データ型

``````text
enum RawDataType {
    RAW_DATA_TYPE_VIDEO = 0,  // ビデオフレーム
    RAW_DATA_TYPE_SHARE       // スクリーンの共有フレーム
};
``````

## 許可の要件

スクリーン共有の生データを受け取るためには、次のものが必要です:

1. **未加工録音のパーミッション** : サブスクライブ前のコール `StartRawRecording()`
2. **記録許可** : ホスト、ホスト、ホスト、または録音権限が付与されるか

``````text
bool checkPermission() {
    SDKError err = g_recordController->CanStartRecording(false, 0);
    if (err != SDKERR_SUCCESS) {
        std::cout << "Requesting recording permission..." << std::endl;
        g_recordController->RequestLocalRecordingPrivilege();
        return false;
    }
    return true;
}
``````

## YUVをRGB/Imageに変換する

生データは YUV420(I420) フォーマットで行います。RGB に変換したり、画像として保存したりするには:

``````text
// OpenCV の使用
#include <opencv2/opencv.hpp>

void saveFrameAsImage(YUVRawDataI420* data, const std::string& filename) {
    int width = data->GetStreamWidth();
    int height = data->GetStreamHeight();
    
    // YUVデータからマットを作成する
    cv::Mat yuvFrame(height + height/2, width, CV_8UC1);
    
    // コピーY平面
    memcpy(yuvFrame.data, data->GetYBuffer(), width * height);
    
    // UとV平面をコピー(I420でインターリード)
    memcpy(yuvFrame.data + width * height, 
           data->GetUBuffer(), (width/2) * (height/2));
    memcpy(yuvFrame.data + width * height + (width/2) * (height/2), 
           data->GetVBuffer(), (width/2) * (height/2));
    
    // BGRへの変換
    cv::Mat bgrFrame;
    cv::cvtColor(yuvFrame, bgrFrame, cv::COLOR_YUV2BGR_I420);
    
    // 保存する
    cv::imwrite(filename, bgrFrame);
}
``````

## 注意点

1. **シェアデータなし** : サブスクライブ前に実際に共有している人を確認してください
2. **生の録音** : コールをしなければなりません `StartRawRecording()` サブスクライブ前に共有
3. **許可の制限** : 生データアクセスの記録許可が必要です
4. **複数のシェア** : 利用する `GetViewableSharingUserList()` すべての共有ユーザを取得する
5. **解像度の変更** :画面共有解像度が動的に変化する(ウィンドウのサイズ変更)
6. **フレーム率** : 画面共有フレームレートは、通常、動画よりも低い(コンテンツによる異なる)
7. **購読のタイミング** : 共有開始後の登録は、前ではなく

## ビデオキャプチャの違い

| ビジョン | ビデオキャプチャ | 共有キャプチャ |
|--------|---------------|---------------|
| データ型 | `RAW_DATA_TYPE_VIDEO` | `RAW_DATA_TYPE_SHARE` |
| 出典 | ウェビカム | Screen/Window/App |
| ソリューション | 固定カメラの解像度 | ダイナミック(窓サイズ) |
| フレーム率 | 一貫した(30fps) | 変数(コンテンツに依存する) |
| ユーザリスト | 参加者のコントローラー | シェアコントローラー |

どちらでも同じ`IZoomSDKRenderer`と`IZoomSDKRendererDelegate`のインターフェースを使用します。

---

<details>
<summary>原文を開く</summary>

````text
# Screen Share Raw Data Capture

## Overview

The Meeting SDK allows you to receive raw screen share data (YUV420 frames) from participants sharing their screen. This uses the same `IZoomSDKRenderer` and `IZoomSDKRendererDelegate` pattern as video capture, but subscribes to `RAW_DATA_TYPE_SHARE` instead of `RAW_DATA_TYPE_VIDEO`.

## Architecture

```
IMeetingService
    ├── GetMeetingShareController() → IMeetingShareController
    │                                      └── GetViewableSharingUserList()
    │
    └── GetMeetingRecordingController() → IMeetingRecordingController
                                               └── StartRawRecording()

createRenderer() → IZoomSDKRenderer
                       ├── subscribe(userId, RAW_DATA_TYPE_SHARE)
                       └── unSubscribe()

IZoomSDKRendererDelegate (your implementation)
    └── onRawDataFrameReceived(YUVRawDataI420*)
```

## Required Headers

```cpp
#include <meeting_service_interface.h>
#include <meeting_service_components/meeting_sharing_interface.h>
#include <meeting_service_components/meeting_recording_interface.h>
#include <rawdata/zoom_rawdata_api.h>
#include <rawdata/rawdata_renderer_interface.h>
```

## Step 1: Implement the Renderer Delegate

```cpp
// ZoomSDKShareRendererDelegate.h
#pragma once
#include <rawdata/rawdata_renderer_interface.h>
#include <fstream>
#include <string>

class ZoomSDKShareRendererDelegate : public ZOOMSDK::IZoomSDKRendererDelegate {
public:
    ZoomSDKShareRendererDelegate();
    virtual ~ZoomSDKShareRendererDelegate();

    // Called when a share frame is received
    virtual void onRawDataFrameReceived(ZOOMSDK::YUVRawDataI420* data) override;

    // Called when renderer status changes
    virtual void onRawDataStatusChanged(
        ZOOMSDK::RawDataStatus status
    ) override;

    // Called when resolution changes
    virtual void onRendererBeDestroyed() override;

    // Frame statistics
    unsigned int getFrameCount() const { return m_frameCount; }
    void resetFrameCount() { m_frameCount = 0; }

    // Enable/disable file output
    void enableFileOutput(const std::string& filename);
    void disableFileOutput();

private:
    unsigned int m_frameCount;
    std::ofstream m_outputFile;
    bool m_writeToFile;
    int m_lastWidth;
    int m_lastHeight;
};
```

```cpp
// ZoomSDKShareRendererDelegate.cpp
#include "ZoomSDKShareRendererDelegate.h"
#include <iostream>

using namespace ZOOMSDK;

ZoomSDKShareRendererDelegate::ZoomSDKShareRendererDelegate()
    : m_frameCount(0)
    , m_writeToFile(false)
    , m_lastWidth(0)
    , m_lastHeight(0) {}

ZoomSDKShareRendererDelegate::~ZoomSDKShareRendererDelegate() {
    disableFileOutput();
}

void ZoomSDKShareRendererDelegate::onRawDataFrameReceived(YUVRawDataI420* data) {
    if (!data) return;

    m_frameCount++;

    // Get frame dimensions
    unsigned int width = data->GetStreamWidth();
    unsigned int height = data->GetStreamHeight();

    // Check for resolution change
    if (width != m_lastWidth || height != m_lastHeight) {
        std::cout << "[Share] Resolution changed: " 
                  << width << "x" << height << std::endl;
        m_lastWidth = width;
        m_lastHeight = height;
    }

    // Log periodically
    if (m_frameCount % 30 == 0) {
        std::cout << "[Share] Frame " << m_frameCount 
                  << " - " << width << "x" << height 
                  << std::endl;
    }

    // YUV420 data access
    char* yBuffer = data->GetYBuffer();
    char* uBuffer = data->GetUBuffer();
    char* vBuffer = data->GetVBuffer();

    // Calculate buffer sizes for YUV420
    unsigned int ySize = width * height;
    unsigned int uvSize = (width / 2) * (height / 2);

    // Write to file if enabled
    if (m_writeToFile && m_outputFile.is_open()) {
        m_outputFile.write(yBuffer, ySize);
        m_outputFile.write(uBuffer, uvSize);
        m_outputFile.write(vBuffer, uvSize);
    }

    // Process the frame (e.g., display, encode, analyze)
    // The data is in YUV I420 format:
    // - Y plane: width * height bytes (luminance)
    // - U plane: (width/2) * (height/2) bytes (chrominance)
    // - V plane: (width/2) * (height/2) bytes (chrominance)
}

void ZoomSDKShareRendererDelegate::onRawDataStatusChanged(RawDataStatus status) {
    switch (status) {
        case RawData_On:
            std::cout << "[Share] Raw data: ON" << std::endl;
            break;
        case RawData_Off:
            std::cout << "[Share] Raw data: OFF" << std::endl;
            break;
        default:
            std::cout << "[Share] Raw data status: " << status << std::endl;
    }
}

void ZoomSDKShareRendererDelegate::onRendererBeDestroyed() {
    std::cout << "[Share] Renderer being destroyed" << std::endl;
    disableFileOutput();
}

void ZoomSDKShareRendererDelegate::enableFileOutput(const std::string& filename) {
    disableFileOutput();
    m_outputFile.open(filename, std::ios::binary);
    if (m_outputFile.is_open()) {
        m_writeToFile = true;
        std::cout << "[Share] Writing to: " << filename << std::endl;
    }
}

void ZoomSDKShareRendererDelegate::disableFileOutput() {
    if (m_outputFile.is_open()) {
        m_outputFile.close();
    }
    m_writeToFile = false;
}
```

## Step 2: Initialize Share Capture

```cpp
// Global variables
ZoomSDKShareRendererDelegate* g_shareDelegate = nullptr;
IZoomSDKRenderer* g_shareRenderer = nullptr;
IMeetingShareController* g_shareController = nullptr;
IMeetingRecordingController* g_recordController = nullptr;

void initializeShareCapture(IMeetingService* meetingService) {
    // Get controllers
    g_shareController = meetingService->GetMeetingShareController();
    g_recordController = meetingService->GetMeetingRecordingController();
    
    if (!g_shareController || !g_recordController) {
        std::cerr << "Failed to get controllers" << std::endl;
        return;
    }
    
    // Create delegate
    g_shareDelegate = new ZoomSDKShareRendererDelegate();
    
    std::cout << "Share capture initialized" << std::endl;
}
```

## Step 3: Find Sharing User and Subscribe

```cpp
unsigned int getSharingUserId() {
    if (!g_shareController) return 0;
    
    // Get list of users currently sharing
    IList<unsigned int>* sharingUsers = g_shareController->GetViewableSharingUserList();
    
    if (!sharingUsers || sharingUsers->GetCount() == 0) {
        std::cout << "No one is sharing" << std::endl;
        return 0;
    }
    
    // Get first sharing user
    unsigned int userId = sharingUsers->GetItem(0);
    std::cout << "User " << userId << " is sharing" << std::endl;
    
    return userId;
}

void startShareCapture() {
    if (!g_shareDelegate) return;
    
    // Start raw recording first (required for raw data access)
    SDKError err = g_recordController->StartRawRecording();
    if (err != SDKERR_SUCCESS) {
        std::cerr << "Failed to start raw recording: " << err << std::endl;
        return;
    }
    
    // Create renderer
    err = createRenderer(&g_shareRenderer, g_shareDelegate);
    if (err != SDKERR_SUCCESS) {
        std::cerr << "Failed to create renderer: " << err << std::endl;
        return;
    }
    
    // Get sharing user
    unsigned int userId = getSharingUserId();
    if (userId == 0) {
        std::cout << "No sharing user to subscribe to" << std::endl;
        return;
    }
    
    // Subscribe to share raw data
    err = g_shareRenderer->subscribe(userId, RAW_DATA_TYPE_SHARE);
    if (err == SDKERR_SUCCESS) {
        std::cout << "Subscribed to share from user " << userId << std::endl;
        
        // Optionally save to file
        g_shareDelegate->enableFileOutput("share_capture.yuv");
    } else {
        std::cerr << "Failed to subscribe: " << err << std::endl;
    }
}

void stopShareCapture() {
    if (g_shareRenderer) {
        g_shareRenderer->unSubscribe();
        std::cout << "Unsubscribed from share" << std::endl;
    }
    
    if (g_shareDelegate) {
        g_shareDelegate->disableFileOutput();
    }
}
```

## Step 4: Handle Share Events

To know when sharing starts/stops, implement a share controller event listener:

```cpp
// MeetingShareCtrlEventListener.h
#pragma once
#include <meeting_service_components/meeting_sharing_interface.h>

class MeetingShareCtrlEventListener : public ZOOMSDK::IMeetingShareCtrlEvent {
public:
    using ShareStartedCallback = std::function<void(unsigned int)>;
    using ShareStoppedCallback = std::function<void()>;
    
    MeetingShareCtrlEventListener(
        ShareStartedCallback onStarted = nullptr,
        ShareStoppedCallback onStopped = nullptr
    );

    // Sharing status changed
    virtual void onSharingStatus(
        ZOOMSDK::SharingStatus status,
        unsigned int userId
    ) override;

    // Someone started sharing
    virtual void onLockShareStatus(bool bLocked) override;
    
    // Share content changed
    virtual void onShareContentNotification(
        ZOOMSDK::ShareInfo* shareInfo
    ) override;

    // Multi-share
    virtual void onMultiShareSwitchToSingleShareNeedConfirm(
        ZOOMSDK::IShareSwitchMultiToSingleConfirmHandler* handler
    ) override;

    virtual void onShareSettingTypeChangedNotification(
        ZOOMSDK::ShareSettingType type
    ) override;

    virtual void onSharedVideoEnded() override;

private:
    ShareStartedCallback m_onStarted;
    ShareStoppedCallback m_onStopped;
};
```

```cpp
// MeetingShareCtrlEventListener.cpp
#include "MeetingShareCtrlEventListener.h"
#include <iostream>

using namespace ZOOMSDK;

MeetingShareCtrlEventListener::MeetingShareCtrlEventListener(
    ShareStartedCallback onStarted,
    ShareStoppedCallback onStopped
) : m_onStarted(onStarted), m_onStopped(onStopped) {}

void MeetingShareCtrlEventListener::onSharingStatus(
    SharingStatus status,
    unsigned int userId
) {
    switch (status) {
        case Sharing_Self_Send_Begin:
            std::cout << "Started sharing (self)" << std::endl;
            break;
        case Sharing_Self_Send_End:
            std::cout << "Stopped sharing (self)" << std::endl;
            break;
        case Sharing_Other_Share_Begin:
            std::cout << "User " << userId << " started sharing" << std::endl;
            if (m_onStarted) m_onStarted(userId);
            break;
        case Sharing_Other_Share_End:
            std::cout << "User " << userId << " stopped sharing" << std::endl;
            if (m_onStopped) m_onStopped();
            break;
        case Sharing_View_Other_Sharing:
            std::cout << "Viewing share from user " << userId << std::endl;
            break;
        case Sharing_Pause:
            std::cout << "Sharing paused" << std::endl;
            break;
        case Sharing_Resume:
            std::cout << "Sharing resumed" << std::endl;
            break;
        default:
            std::cout << "Sharing status: " << status << std::endl;
    }
}

void MeetingShareCtrlEventListener::onLockShareStatus(bool bLocked) {
    std::cout << "Share lock: " << (bLocked ? "LOCKED" : "UNLOCKED") << std::endl;
}

void MeetingShareCtrlEventListener::onShareContentNotification(ShareInfo* shareInfo) {
    if (shareInfo) {
        std::cout << "Share content changed" << std::endl;
    }
}

void MeetingShareCtrlEventListener::onMultiShareSwitchToSingleShareNeedConfirm(
    IShareSwitchMultiToSingleConfirmHandler* handler
) {
    // Handle multi-share to single-share switch
}

void MeetingShareCtrlEventListener::onShareSettingTypeChangedNotification(
    ShareSettingType type
) {
    std::cout << "Share setting changed" << std::endl;
}

void MeetingShareCtrlEventListener::onSharedVideoEnded() {
    std::cout << "Shared video ended" << std::endl;
}
```

## Complete Integration Example

```cpp
// Global share event listener
MeetingShareCtrlEventListener* g_shareEventListener = nullptr;

void onInMeeting(IMeetingService* meetingService) {
    // Initialize share capture
    initializeShareCapture(meetingService);
    
    // Set up share event listener
    g_shareEventListener = new MeetingShareCtrlEventListener(
        // On share started
        [](unsigned int userId) {
            std::cout << "Starting capture for user " << userId << std::endl;
            startShareCapture();
        },
        // On share stopped
        []() {
            std::cout << "Stopping capture" << std::endl;
            stopShareCapture();
        }
    );
    
    g_shareController->SetEvent(g_shareEventListener);
    
    // Check if someone is already sharing
    unsigned int sharingUser = getSharingUserId();
    if (sharingUser != 0) {
        startShareCapture();
    }
}

// Cleanup
void cleanup() {
    stopShareCapture();
    
    if (g_shareRenderer) {
        // Renderer will be destroyed when unsubscribed
        g_shareRenderer = nullptr;
    }
    
    delete g_shareDelegate;
    g_shareDelegate = nullptr;
    
    delete g_shareEventListener;
    g_shareEventListener = nullptr;
}
```

## Sharing Status Values

```cpp
enum SharingStatus {
    Sharing_Self_Send_Begin,     // You started sharing
    Sharing_Self_Send_End,       // You stopped sharing
    Sharing_Other_Share_Begin,   // Someone else started sharing
    Sharing_Other_Share_End,     // Someone else stopped sharing
    Sharing_View_Other_Sharing,  // Viewing someone's share
    Sharing_Pause,               // Sharing paused
    Sharing_Resume,              // Sharing resumed
    Sharing_ContentTypeChange,   // Content type changed
    Sharing_SelfStartAudioShare, // Started audio share
    Sharing_SelfStopAudioShare   // Stopped audio share
};
```

## Raw Data Types

```cpp
enum RawDataType {
    RAW_DATA_TYPE_VIDEO = 0,  // Video frames
    RAW_DATA_TYPE_SHARE       // Screen share frames
};
```

## Permission Requirements

To receive screen share raw data, you need:

1. **Raw Recording Permission**: Call `StartRawRecording()` before subscribing
2. **Recording Permission**: Either be host, co-host, or have recording permission granted

```cpp
bool checkPermission() {
    SDKError err = g_recordController->CanStartRecording(false, 0);
    if (err != SDKERR_SUCCESS) {
        std::cout << "Requesting recording permission..." << std::endl;
        g_recordController->RequestLocalRecordingPrivilege();
        return false;
    }
    return true;
}
```

## Converting YUV to RGB/Image

The raw data is in YUV420 (I420) format. To convert to RGB or save as image:

```cpp
// Using OpenCV
#include <opencv2/opencv.hpp>

void saveFrameAsImage(YUVRawDataI420* data, const std::string& filename) {
    int width = data->GetStreamWidth();
    int height = data->GetStreamHeight();
    
    // Create Mat from YUV data
    cv::Mat yuvFrame(height + height/2, width, CV_8UC1);
    
    // Copy Y plane
    memcpy(yuvFrame.data, data->GetYBuffer(), width * height);
    
    // Copy U and V planes (interleaved in I420)
    memcpy(yuvFrame.data + width * height, 
           data->GetUBuffer(), (width/2) * (height/2));
    memcpy(yuvFrame.data + width * height + (width/2) * (height/2), 
           data->GetVBuffer(), (width/2) * (height/2));
    
    // Convert to BGR
    cv::Mat bgrFrame;
    cv::cvtColor(yuvFrame, bgrFrame, cv::COLOR_YUV2BGR_I420);
    
    // Save
    cv::imwrite(filename, bgrFrame);
}
```

## Common Pitfalls

1. **No share data**: Make sure someone is actually sharing before subscribing
2. **Raw recording**: Must call `StartRawRecording()` before subscribing to share
3. **Permission**: Recording permission is required for raw data access
4. **Multiple sharers**: Use `GetViewableSharingUserList()` to get all sharing users
5. **Resolution changes**: Screen share resolution can change dynamically (window resize)
6. **Frame rate**: Screen share frame rate is typically lower than video (varies by content)
7. **Subscribe timing**: Subscribe after sharing starts, not before

## Difference from Video Capture

| Aspect | Video Capture | Share Capture |
|--------|---------------|---------------|
| Data Type | `RAW_DATA_TYPE_VIDEO` | `RAW_DATA_TYPE_SHARE` |
| Source | Webcam | Screen/Window/App |
| Resolution | Fixed camera resolution | Dynamic (window size) |
| Frame Rate | Consistent (30fps) | Variable (content-dependent) |
| User List | Participants controller | Share controller |

Both use the same `IZoomSDKRenderer` and `IZoomSDKRendererDelegate` interfaces.
````

</details>
