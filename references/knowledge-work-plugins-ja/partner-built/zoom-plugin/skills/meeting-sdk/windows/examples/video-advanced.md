# ビデオ高度な機能:レベル3ヘルパー

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/examples/video-advanced.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/examples/video-advanced.md`

# ビデオ高度な機能:レベル3ヘルパー

## 概要

`IMeetingVideoController` は、高度なビデオ操作のための 3 つのレベル 3 補助者を提供します。

| ヘルパー | ゲッター | プラットフォーム | 目的 |
|--------|--------|----------|---------|
| `IMeetingCameraHelper` | `GetMeetingCameraHelper(userid)` | クロスプラットフォーム | リモートPTZのカメラ制御 |
| `ISetVideoOrderHelper` | `GetSetVideoOrderHelper()` | Windows専用 | バッチセットの動画注文ギャラリー |
| `ICameraController` | `GetMyCameraController()` | Windows専用 | ローカルカメラデバイスを制御 |

---

## 運行道

``````text
IMeetingService
  └ ↑ ↑ ↑ ↓ ↑ ↑
        ─├ リモートカメラPTZ制御
        ─├ 壁紙ダウンロード GetSetVideoOrderHelper() // ギャラリービデオ注文(Windows)
        └ ↑ GetMyCameraController() // ローカルカメラデバイス (Windows)
``````

---

## 1. リモートカメラ制御(IMeetingCameraHelper)

許可を付与したリモート参加者のPTZ(Pan-Tilt-Zoom)カメラを制御する。

### ヘルパーを入手

``````text
// ビデオコントローラーを最初に入手して下さい
IMeetingVideoController* videoCtrl = meetingService->GetMeetingVideoController();
if (!videoCtrl) return;

// 特定のユーザーのためのカメラヘルパーを入手
unsigned int targetUserId = 12345;
IMeetingCameraHelper* cameraHelper = videoCtrl->GetMeetingCameraHelper(targetUserId);
if (!cameraHelper) {
    // ユーザは、制御可能なカメラが存在しないか、またはない
    return;
}
``````

### 制御性をチェックする

``````text
// ユーザのカメラをコントロールできるかどうか確認
if (!cameraHelper->CanControlCamera()) {
    // まずは、制御リクエストを要求する必要があります
    SDKError err = cameraHelper->RequestControlRemoteCamera();
    if (err != SDKERR_SUCCESS) {
        // リクエストが失敗 - ユーザーはPTZカメラを持っていない
    }
    // 許可が付与されることを確認するためのコールバックを待ってください
    return;
}
``````

### カメラの移動操作

``````text
// すべての動作方法が範囲10-100を受け入れます(デフォルト:50)
// より高い = より速く/大きい動き

// パン左/右
cameraHelper->TurnLeft(50);   // 左鍋
cameraHelper->TurnRight(50);  // パン右

// 傾き/ダウン
cameraHelper->TurnUp(50);     // 傾きを上げる
cameraHelper->TurnDown(50);   // 傾きダウン

// Zoomイン/アウト
cameraHelper->ZoomIn(50);     // Zoomイン
cameraHelper->ZoomOut(50);    // Zoomアウト
``````

### リリース制御

``````text
// 制御をしたとき
cameraHelper->GiveUpControlRemoteCamera();
``````

### ハンドルカメラ制御リクエスト(コールバック)

``````text
class MyCameraEventHandler : public IMeetingVideoCtrlEvent {
public:
    void onCameraControlRequestReceived(
        unsigned int userId,
        CameraControlRequestType requestType,
        ICameraControlRequestHandler* pHandler) override 
    {
        if (requestType == CameraControlRequestType_RequestControl) {
            // 誰かがカメラをコントロールしたい
            // 承認または低下
            pHandler->Approve();  // または pHandler->Decline(); ;
        } else if (requestType == CameraControlRequestType_GiveUpControl) {
            // ユーザがカメラの制御を解除
        }
    }
    
    void onCameraControlRequestResult(
        unsigned int userId,
        CameraControlRequestResult result) override 
    {
        switch (result) {
            case CameraControlRequestResult_Approve:
                // 弊社の承認依頼が承認されました。カメラをコントロールできるようになりました
                break;
            case CameraControlRequestResult_Decline:
                // 弊社が要求を下回りました
                break;
            case CameraControlRequestResult_Revoke:
                // コントロールが再発されました
                break;
        }
    }
    
    // ... 他のコールバックの実装
};
``````

---

## 2. ビデオオーダーコントロール(ISetVideoOrderHelper) - Windowsのみ

バッチセットの動画をギャラリービューで表示します。特定のレイアウトで参加者のビデオを配置するのに便利です。

### ヘルパーを入手

``````text
#if defined(WIN32)
IMeetingVideoController* videoCtrl = meetingService->GetMeetingVideoController();
if (!videoCtrl) return;

ISetVideoOrderHelper* orderHelper = videoCtrl->GetSetVideoOrderHelper();
if (!orderHelper) return;
#endif
``````

### 設定ビデオ注文(トランザクションパターン)

``````text
#if defined(WIN32)
// ステップ1:トランザクションを開始(準備完了した注文をクリア)
SDKError err = orderHelper->SetVideoOrderTransactionBegin();
if (err != SDKERR_SUCCESS) return;

// ステップ2: ユーザをポジションに追加(0ベース、最大49ポジション)
// 位置 0 = ギャラリーの最初のスロット
orderHelper->AddVideoToOrder(hostUserId, 0);      // 位置 0 のホスト
orderHelper->AddVideoToOrder(presenter1Id, 1);    // プレゼンター1
orderHelper->AddVideoToOrder(presenter2Id, 2);    // 別のプレゼンター 位置 2
// ... 必要に応じて追加

// ステップ3:トランザクションをコミットする
err = orderHelper->SetVideoOrderTransactionCommit();
if (err != SDKERR_SUCCESS) {
    // コミット失敗
}
#endif
``````

### 注意事項

- 最大49名までお申し付けできます。
- 複数のユーザーに割り当てられた同じポジションの場合、最後の1つのみが適用されます。
- 必須の呼び出し `SetVideoOrderTransactionBegin()` ユーザを追加する前に
- ホスト/ホストのみで、すべての参加者にビデオ注文を設定できます
- 参加者がホストの注文に従うようにするために`EnableFollowHostVideoOrder()`を使用します

### ホストビデオ注文に従ってください

``````text
// 機能がサポートされているかどうかチェック
if (videoCtrl->IsSupportFollowHostVideoOrder()) {
    // ホストのビデオ注文を有効にします。
    videoCtrl->EnableFollowHostVideoOrder(true);
    
    // 現在次の場合をチェックしてください。
    bool isFollowing = videoCtrl->IsFollowHostVideoOrderOn();
}

// 現在のビデオ注文リストを入手
IList<unsigned int>* orderList = videoCtrl->GetVideoOrderList();
if (orderList) {
    for (int i = 0; i < orderList->GetCount(); i++) {
        unsigned int userId = orderList->GetItem(i);
        // 注文したユーザー ID を処理する
    }
}
``````

---

## 3. ローカルカメラ制御(ICameraController) - Windowsのみ

ローカルユーザーのカメラデバイスの設定を制御します。

### ヘルパーを入手

``````text
#if defined(WIN32)
IMeetingVideoController* videoCtrl = meetingService->GetMeetingVideoController();
if (!videoCtrl) return;

ICameraController* cameraCtrl = videoCtrl->GetMyCameraController();
if (!cameraCtrl) return;

// ICameraControllerは、デバイスレベルのカメラ制御を提供します
// (インターフェイスの詳細はSDKバージョンに依存 - ヘッダーをチェック)
#endif
``````

---

## ビデオオーダーコールバック

``````text
class MyVideoEventHandler : public IMeetingVideoCtrlEvent {
public:
    void onHostVideoOrderUpdated(IList<unsigned int>* orderList) override {
        // ホストはビデオ注文を変更しました
        // UIを更新して新しい注文を反映
        if (orderList) {
            for (int i = 0; i < orderList->GetCount(); i++) {
                unsigned int userId = orderList->GetItem(i);
                // 従ってビデオ タイルを並べ替えて下さい
            }
        }
    }
    
    void onLocalVideoOrderUpdated(IList<unsigned int>* localOrderList) override {
        // ローカルビデオ注文が変更されました(ユーザーの個人的なアレンジ)
    }
    
    void onFollowHostVideoOrderChanged(bool bFollow) override {
        // ホストビデオ注文設定の変更後
        if (bFollow) {
            // ホストの注文を以下に
        } else {
            // ローカル注文の使用
        }
    }
    
    // ... 他のコールバックの実装
};
``````

---

## 完全な例:カメラ制御の流れ

``````text
class CameraControlManager : public IMeetingVideoCtrlEvent {
private:
    IMeetingVideoController* m_videoCtrl = nullptr;
    IMeetingCameraHelper* m_currentCameraHelper = nullptr;
    
public:
    void Initialize(IMeetingService* meetingService) {
        m_videoCtrl = meetingService->GetMeetingVideoController();
        if (m_videoCtrl) {
            m_videoCtrl->SetEvent(this);
        }
    }
    
    void RequestCameraControl(unsigned int targetUserId) {
        if (!m_videoCtrl) return;
        
        m_currentCameraHelper = m_videoCtrl->GetMeetingCameraHelper(targetUserId);
        if (!m_currentCameraHelper) {
            // ユーザーが見つけられないか、制御可能なカメラ
            return;
        }
        
        if (m_currentCameraHelper->CanControlCamera()) {
            // 既に制御があります
            OnCameraControlGranted();
        } else {
            // リクエスト制御
            m_currentCameraHelper->RequestControlRemoteCamera();
        }
    }
    
    void OnCameraControlGranted() {
        // カメラを制御できるようになりました
        // 例:カメラのセンター
        m_currentCameraHelper->TurnLeft(30);
        m_currentCameraHelper->TurnUp(20);
    }
    
    void ReleaseCameraControl() {
        if (m_currentCameraHelper) {
            m_currentCameraHelper->GiveUpControlRemoteCamera();
            m_currentCameraHelper = nullptr;
        }
    }
    
    // IMeetingVideoCtrlイベントの実装
    void onCameraControlRequestResult(unsigned int userId, 
                                      CameraControlRequestResult result) override {
        if (result == CameraControlRequestResult_Approve) {
            OnCameraControlGranted();
        } else {
            m_currentCameraHelper = nullptr;
        }
    }
    
    void onCameraControlRequestReceived(unsigned int userId,
                                        CameraControlRequestType requestType,
                                        ICameraControlRequestHandler* pHandler) override {
        // 自動承認カメラ制御リクエスト
        if (requestType == CameraControlRequestType_RequestControl) {
            pHandler->Approve();
        }
    }
    
    // ... 必要なコールバックを実装する
    void onUserVideoStatusChange(unsigned int userId, VideoStatus status) override {}
    void onSpotlightedUserListChangeNotification(IList<unsigned int>* lst) override {}
    void onHostRequestStartVideo(IRequestStartVideoHandler* handler) override {}
    void onActiveSpeakerVideoUserChanged(unsigned int userid) override {}
    void onActiveVideoUserChanged(unsigned int userid) override {}
    void onHostVideoOrderUpdated(IList<unsigned int>* orderList) override {}
    void onLocalVideoOrderUpdated(IList<unsigned int>* localOrderList) override {}
    void onFollowHostVideoOrderChanged(bool bFollow) override {}
    void onUserVideoQualityChanged(VideoConnectionQuality quality, unsigned int userid) override {}
    void onVideoAlphaChannelStatusChanged(bool isAlphaModeOn) override {}
};
``````

---

## 関連文書

- [シングルトン・ヒエルアーキシー](../concepts/singleton-hierarchy.md) - ナビゲーションマップの完全化
- [SDK 建築パターン](../concepts/sdk-architecture-pattern.md) - ユニバーサル3段パターン

---

<details>
<summary>原文を開く</summary>

````text
# Video Advanced Features: Level 3 Helpers

## Overview

The `IMeetingVideoController` provides three Level 3 sub-helpers for advanced video operations:

| Helper | Getter | Platform | Purpose |
|--------|--------|----------|---------|
| `IMeetingCameraHelper` | `GetMeetingCameraHelper(userid)` | Cross-platform | Remote PTZ camera control |
| `ISetVideoOrderHelper` | `GetSetVideoOrderHelper()` | Windows-only | Batch set video order in gallery |
| `ICameraController` | `GetMyCameraController()` | Windows-only | Control local camera device |

---

## Navigation Path

```
IMeetingService
  └─► GetMeetingVideoController()
        ├─► GetMeetingCameraHelper(userid)    // Remote camera PTZ control
        ├─► GetSetVideoOrderHelper()          // Gallery video order (Windows)
        └─► GetMyCameraController()           // Local camera device (Windows)
```

---

## 1. Remote Camera Control (IMeetingCameraHelper)

Control PTZ (Pan-Tilt-Zoom) cameras of remote participants who have granted permission.

### Get the Helper

```cpp
// Get video controller first
IMeetingVideoController* videoCtrl = meetingService->GetMeetingVideoController();
if (!videoCtrl) return;

// Get camera helper for specific user
unsigned int targetUserId = 12345;
IMeetingCameraHelper* cameraHelper = videoCtrl->GetMeetingCameraHelper(targetUserId);
if (!cameraHelper) {
    // User doesn't exist or doesn't have controllable camera
    return;
}
```

### Check Controllability

```cpp
// Check if we can control this user's camera
if (!cameraHelper->CanControlCamera()) {
    // Need to request control first
    SDKError err = cameraHelper->RequestControlRemoteCamera();
    if (err != SDKERR_SUCCESS) {
        // Request failed - user may not have PTZ camera
    }
    // Wait for callback to confirm permission granted
    return;
}
```

### Camera Movement Operations

```cpp
// All movement methods accept range 10-100 (default: 50)
// Higher = faster/larger movement

// Pan left/right
cameraHelper->TurnLeft(50);   // Pan left
cameraHelper->TurnRight(50);  // Pan right

// Tilt up/down
cameraHelper->TurnUp(50);     // Tilt up
cameraHelper->TurnDown(50);   // Tilt down

// Zoom in/out
cameraHelper->ZoomIn(50);     // Zoom in
cameraHelper->ZoomOut(50);    // Zoom out
```

### Release Control

```cpp
// When done controlling
cameraHelper->GiveUpControlRemoteCamera();
```

### Handle Camera Control Requests (Callback)

```cpp
class MyCameraEventHandler : public IMeetingVideoCtrlEvent {
public:
    void onCameraControlRequestReceived(
        unsigned int userId,
        CameraControlRequestType requestType,
        ICameraControlRequestHandler* pHandler) override 
    {
        if (requestType == CameraControlRequestType_RequestControl) {
            // Someone wants to control our camera
            // Approve or decline
            pHandler->Approve();  // or pHandler->Decline();
        } else if (requestType == CameraControlRequestType_GiveUpControl) {
            // User released control of our camera
        }
    }
    
    void onCameraControlRequestResult(
        unsigned int userId,
        CameraControlRequestResult result) override 
    {
        switch (result) {
            case CameraControlRequestResult_Approve:
                // Our request was approved - can now control camera
                break;
            case CameraControlRequestResult_Decline:
                // Our request was declined
                break;
            case CameraControlRequestResult_Revoke:
                // Our control was revoked
                break;
        }
    }
    
    // ... other callback implementations
};
```

---

## 2. Video Order Control (ISetVideoOrderHelper) - Windows Only

Batch-set the video order in gallery view. Useful for arranging participant videos in a specific layout.

### Get the Helper

```cpp
#if defined(WIN32)
IMeetingVideoController* videoCtrl = meetingService->GetMeetingVideoController();
if (!videoCtrl) return;

ISetVideoOrderHelper* orderHelper = videoCtrl->GetSetVideoOrderHelper();
if (!orderHelper) return;
#endif
```

### Set Video Order (Transaction Pattern)

```cpp
#if defined(WIN32)
// Step 1: Begin transaction (clears any previous prepared order)
SDKError err = orderHelper->SetVideoOrderTransactionBegin();
if (err != SDKERR_SUCCESS) return;

// Step 2: Add users to positions (0-based, max 49 positions)
// Position 0 = first slot in gallery
orderHelper->AddVideoToOrder(hostUserId, 0);      // Host at position 0
orderHelper->AddVideoToOrder(presenter1Id, 1);    // Presenter at position 1
orderHelper->AddVideoToOrder(presenter2Id, 2);    // Another presenter at position 2
// ... add more as needed

// Step 3: Commit the transaction
err = orderHelper->SetVideoOrderTransactionCommit();
if (err != SDKERR_SUCCESS) {
    // Commit failed
}
#endif
```

### Important Notes

- Maximum 49 users can be ordered
- If same position assigned to multiple users, only last one applies
- Must call `SetVideoOrderTransactionBegin()` before adding users
- Only host/co-host can set video order for all participants
- Use `EnableFollowHostVideoOrder()` to make participants follow host's order

### Follow Host Video Order

```cpp
// Check if feature is supported
if (videoCtrl->IsSupportFollowHostVideoOrder()) {
    // Enable following host's video order
    videoCtrl->EnableFollowHostVideoOrder(true);
    
    // Check if currently following
    bool isFollowing = videoCtrl->IsFollowHostVideoOrderOn();
}

// Get current video order list
IList<unsigned int>* orderList = videoCtrl->GetVideoOrderList();
if (orderList) {
    for (int i = 0; i < orderList->GetCount(); i++) {
        unsigned int userId = orderList->GetItem(i);
        // Process ordered user IDs
    }
}
```

---

## 3. Local Camera Control (ICameraController) - Windows Only

Control the local user's camera device settings.

### Get the Helper

```cpp
#if defined(WIN32)
IMeetingVideoController* videoCtrl = meetingService->GetMeetingVideoController();
if (!videoCtrl) return;

ICameraController* cameraCtrl = videoCtrl->GetMyCameraController();
if (!cameraCtrl) return;

// ICameraController provides device-level camera control
// (Interface details depend on SDK version - check headers)
#endif
```

---

## Video Order Callbacks

```cpp
class MyVideoEventHandler : public IMeetingVideoCtrlEvent {
public:
    void onHostVideoOrderUpdated(IList<unsigned int>* orderList) override {
        // Host changed the video order
        // Update UI to reflect new order
        if (orderList) {
            for (int i = 0; i < orderList->GetCount(); i++) {
                unsigned int userId = orderList->GetItem(i);
                // Reorder video tiles accordingly
            }
        }
    }
    
    void onLocalVideoOrderUpdated(IList<unsigned int>* localOrderList) override {
        // Local video order changed (user's personal arrangement)
    }
    
    void onFollowHostVideoOrderChanged(bool bFollow) override {
        // Following host video order setting changed
        if (bFollow) {
            // Now following host's order
        } else {
            // Using local order
        }
    }
    
    // ... other callback implementations
};
```

---

## Complete Example: Camera Control Flow

```cpp
class CameraControlManager : public IMeetingVideoCtrlEvent {
private:
    IMeetingVideoController* m_videoCtrl = nullptr;
    IMeetingCameraHelper* m_currentCameraHelper = nullptr;
    
public:
    void Initialize(IMeetingService* meetingService) {
        m_videoCtrl = meetingService->GetMeetingVideoController();
        if (m_videoCtrl) {
            m_videoCtrl->SetEvent(this);
        }
    }
    
    void RequestCameraControl(unsigned int targetUserId) {
        if (!m_videoCtrl) return;
        
        m_currentCameraHelper = m_videoCtrl->GetMeetingCameraHelper(targetUserId);
        if (!m_currentCameraHelper) {
            // User not found or no controllable camera
            return;
        }
        
        if (m_currentCameraHelper->CanControlCamera()) {
            // Already have control
            OnCameraControlGranted();
        } else {
            // Request control
            m_currentCameraHelper->RequestControlRemoteCamera();
        }
    }
    
    void OnCameraControlGranted() {
        // Now can control camera
        // Example: Center the camera
        m_currentCameraHelper->TurnLeft(30);
        m_currentCameraHelper->TurnUp(20);
    }
    
    void ReleaseCameraControl() {
        if (m_currentCameraHelper) {
            m_currentCameraHelper->GiveUpControlRemoteCamera();
            m_currentCameraHelper = nullptr;
        }
    }
    
    // IMeetingVideoCtrlEvent implementations
    void onCameraControlRequestResult(unsigned int userId, 
                                      CameraControlRequestResult result) override {
        if (result == CameraControlRequestResult_Approve) {
            OnCameraControlGranted();
        } else {
            m_currentCameraHelper = nullptr;
        }
    }
    
    void onCameraControlRequestReceived(unsigned int userId,
                                        CameraControlRequestType requestType,
                                        ICameraControlRequestHandler* pHandler) override {
        // Auto-approve camera control requests
        if (requestType == CameraControlRequestType_RequestControl) {
            pHandler->Approve();
        }
    }
    
    // ... implement other required callbacks
    void onUserVideoStatusChange(unsigned int userId, VideoStatus status) override {}
    void onSpotlightedUserListChangeNotification(IList<unsigned int>* lst) override {}
    void onHostRequestStartVideo(IRequestStartVideoHandler* handler) override {}
    void onActiveSpeakerVideoUserChanged(unsigned int userid) override {}
    void onActiveVideoUserChanged(unsigned int userid) override {}
    void onHostVideoOrderUpdated(IList<unsigned int>* orderList) override {}
    void onLocalVideoOrderUpdated(IList<unsigned int>* localOrderList) override {}
    void onFollowHostVideoOrderChanged(bool bFollow) override {}
    void onUserVideoQualityChanged(VideoConnectionQuality quality, unsigned int userid) override {}
    void onVideoAlphaChannelStatusChanged(bool isAlphaModeOn) override {}
};
```

---

## Related Documentation

- [Singleton Hierarchy](../concepts/singleton-hierarchy.md) - Complete navigation map
- [SDK Architecture Pattern](../concepts/sdk-architecture-pattern.md) - Universal 3-step pattern
````

</details>
