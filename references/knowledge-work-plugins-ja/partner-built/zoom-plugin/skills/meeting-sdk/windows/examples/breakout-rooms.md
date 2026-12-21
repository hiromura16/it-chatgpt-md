# ブレイクアウトルーム例

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/examples/breakout-rooms.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/examples/breakout-rooms.md`

# ブレイクアウトルーム例

## 概要

ZoomウィンドウズミーティングSDKのブレイクアウトルームの管理方法を案内します。ブレイクアウトルームの機能は**デフォルトUIとカスタムUIの両方**で動作します。

---

## ブレイクアウトルームの役割を理解する

ブレイクアウトルームの機能性は制御されます **5つの異なる役割** . 複数のロールを同時に持つことができます。

| 役割 | インターフェース | 能力の能力 |
|------|-----------|--------------|
| **コンテンツ** | `IBOData` | ブレイクアウトルーム情報、ユーザの割り当て、名前を読みます |
| **アドミン** | `IBOAdmin` | 実行中のBOを管理する, ヘルプリクエストを受信, ユーザーを割り当てる, 放送 |
| **クリエイター** | `IBOCreator` | BOの作成/変更、設定の設定、ユーザの事前割り当て |
| **アシスタント** | `IBOAssistant` | 割り当てなしで任意のBOに参加 (マイナーロール) |
| **参加資格** | `IBOAttendee` | 割り当てられたBOに加わって、管理者からの助けを要求して下さい |

**典型的なロールの組み合わせ**:
- **ホスト** : クリエイター+管理者+データ
- **共同ホスト** : 管理者+データ
- **定期参加者** : 出席者+データ

---

## ステップ1:ロールリスナーを設定する

まず、ロール割賦コールバックを受け取るために `IMeetingBOControllerEvent` を実行します。

**BOControllerEventListener.h**:
``````text
#pragma once
#include <windows.h>
#include <cstdint>
#include <meeting_service_components/meeting_breakout_rooms_interface_v2.h>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

class BOControllerEventListener : public IMeetingBOControllerEvent {
public:
    // 役割の代入コールバック - 受信したときにインターフェイスポインタを保存
    void onHasCreatorRightsNotification(IBOCreator* pCreatorObj) override {
        std::cout << "[BO] Received CREATOR role" << std::endl;
        m_boCreator = pCreatorObj;
    }
    
    void onHasAdminRightsNotification(IBOAdmin* pAdminObj) override {
        std::cout << "[BO] Received ADMIN role" << std::endl;
        m_boAdmin = pAdminObj;
    }
    
    void onHasAttendeeRightsNotification(IBOAttendee* pAttendeeObj) override {
        std::cout << "[BO] Received ATTENDEE role" << std::endl;
        m_boAttendee = pAttendeeObj;
    }
    
    void onHasDataHelperRightsNotification(IBOData* pDataHelperObj) override {
        std::cout << "[BO] Received DATA role" << std::endl;
        m_boData = pDataHelperObj;
    }
    
    void onHasAssistantRightsNotification(IBOAssistant* pAssistantObj) override {
        std::cout << "[BO] Received ASSISTANT role" << std::endl;
        m_boAssistant = pAssistantObj;
    }
    
    // 役割の取り外しコールバック - 明確なインターフェイス ポインタ
    void onLostCreatorRightsNotification() override {
        std::cout << "[BO] Lost CREATOR role" << std::endl;
        m_boCreator = nullptr;
    }
    
    void onLostAdminRightsNotification() override {
        std::cout << "[BO] Lost ADMIN role" << std::endl;
        m_boAdmin = nullptr;
    }
    
    void onLostAttendeeRightsNotification() override {
        std::cout << "[BO] Lost ATTENDEE role" << std::endl;
        m_boAttendee = nullptr;
    }
    
    void onLostDataHelperRightsNotification() override {
        std::cout << "[BO] Lost DATA role" << std::endl;
        m_boData = nullptr;
    }
    
    void onLostAssistantRightsNotification() override {
        std::cout << "[BO] Lost ASSISTANT role" << std::endl;
        m_boAssistant = nullptr;
    }
    
    // BOステータス変更
    void onNewBroadcastMessageReceived(const zchar_t* strMsg, unsigned int nSenderID) override {
        std::wcout << L"[BO] Broadcast message: " << strMsg << std::endl;
    }
    
    void onBOStopCountDown(unsigned int nSeconds) override {
        std::cout << "[BO] Rooms closing in " << nSeconds << " seconds" << std::endl;
    }
    
    void onHostInviteReturnToMainSession(const zchar_t* strName, IReturnToMainSessionHandler* pHandler) override {
        std::wcout << L"[BO] Host inviting back to main session from: " << strName << std::endl;
    }
    
    void onBOStatusChanged(BO_STATUS eStatus) override {
        std::cout << "[BO] Status changed: " << eStatus << std::endl;
    }
    
    // 保存されたインターフェイスのためのアクセサ
    IBOCreator* GetCreator() { return m_boCreator; }
    IBOAdmin* GetAdmin() { return m_boAdmin; }
    IBOAttendee* GetAttendee() { return m_boAttendee; }
    IBOData* GetData() { return m_boData; }
    IBOAssistant* GetAssistant() { return m_boAssistant; }

private:
    IBOCreator* m_boCreator = nullptr;
    IBOAdmin* m_boAdmin = nullptr;
    IBOAttendee* m_boAttendee = nullptr;
    IBOData* m_boData = nullptr;
    IBOAssistant* m_boAssistant = nullptr;
};
``````

**リスナーを登録する**:
``````text
void SetupBreakoutRoomListener() {
    IMeetingBOController* boController = meetingService->GetMeetingBOController();
    if (!boController) {
        std::cerr << "[BO] ERROR: Failed to get BO controller" << std::endl;
        return;
    }
    
    BOControllerEventListener* boListener = new BOControllerEventListener();
    boController->SetEvent(boListener);
    
    std::cout << "[BO] Breakout room listener registered" << std::endl;
}
``````

---

## ステップ2: クリエイターロール - ブレイクアウトルームの作成と構成

ホストがいる場合は、クリエイターの役割を受け、部屋を作成できます。

``````text
void CreateBreakoutRooms(IBOCreator* creator) {
    if (!creator) {
        std::cerr << "[BO] ERROR: No creator role" << std::endl;
        return;
    }
    
    // オプションA:シングルルームを作成する
    bool success = creator->CreateBO(L"Discussion Room 1");
    std::cout << "[BO] Create room 1: " << (success ? "OK" : "FAILED") << std::endl;
    
    success = creator->CreateBO(L"Discussion Room 2");
    std::cout << "[BO] Create room 2: " << (success ? "OK" : "FAILED") << std::endl;
    
    // オプションB: バッチは部屋を作成します
    IList<const zchar_t*>* roomNames = /* お名前 */ の一覧
    success = creator->CreateGroupBO(roomNames);
    std::cout << "[BO] Batch create: " << (success ? "OK" : "FAILED") << std::endl;
}
``````

**ブレイクアウトルームオプションの設定**:
``````text
void ConfigureBreakoutRooms(IBOCreator* creator) {
    if (!creator) return;
    
    BOOption option;
    
    // タイマーの設定
    option.IsBOTimerEnabled = true;
    option.timerDuration = 15;  // 徒歩約15分
    option.IsTimerAutoStopBOEnabled = true;  // タイマーの後の自動閉鎖
    
    // 閉鎖前のカウントダウン
    option.countdown = BOStopCountdown_Seconds_60;  // 60秒の警告
    
    // 参加許可
    option.IsParticipantCanChooseBO = true;      // 参加者は自選択室が利用できます
    option.IsParticipantCanReturnToMainSessionAtAnyTime = true;
    option.IsAutoMoveAllAssignedParticipantsEnabled = true;
    
    // ウェビナー
    option.IsPanelistCanChooseBO = true;
    option.IsAttendeeCanChooseBO = true;
    option.IsAttendeeContained = true;
    
    // ご利用者様は、お部屋1室につき制限
    option.IsUserConfigMaxRoomUserLimitsEnabled = true;
    option.nUserConfigMaxRoomUserLimits = 10;
    
    bool success = creator->SetBOOption(option);
    std::cout << "[BO] Configure options: " << (success ? "OK" : "FAILED") << std::endl;
}
``````

**ユーザを部屋に割り当てる** (客室開始前):
``````text
void PreassignUser(IBOCreator* creator, IBOData* data, const zchar_t* userName, const zchar_t* roomName) {
    if (!creator || !data) return;
    
    // ユーザIDの検索
    IList<const zchar_t*>* unassignedUsers = data->GetUnassignedUserList();
    const zchar_t* userId = nullptr;
    
    for (int i = 0; i < unassignedUsers->GetCount(); i++) {
        const zchar_t* uid = unassignedUsers->GetItem(i);
        if (wcscmp(data->GetBOUserName(uid), userName) == 0) {
            userId = uid;
            break;
        }
    }
    
    if (!userId) {
        std::wcerr << L"[BO] User not found: " << userName << std::endl;
        return;
    }
    
    // ルームIDを検索
    IList<const zchar_t*>* roomIds = data->GetBOMeetingIDList();
    const zchar_t* roomId = nullptr;
    
    for (int i = 0; i < roomIds->GetCount(); i++) {
        const zchar_t* rid = roomIds->GetItem(i);
        IBOMeeting* room = data->GetBOMeetingByID(rid);
        if (room && wcscmp(room->GetBOName(), roomName) == 0) {
            roomId = rid;
            break;
        }
    }
    
    if (!roomId) {
        std::wcerr << L"[BO] Room not found: " << roomName << std::endl;
        return;
    }
    
    // ユーザを部屋に割り当てる
    bool success = creator->AssignUserToBO(userId, roomId);
    std::wcout << L"[BO] Assign " << userName << L" to " << roomName << L": " 
               << (success ? L"OK" : L"FAILED") << std::endl;
}
``````

---

## ステップ3:管理者の役割 - 実行中のブレイクアウトルームの管理

ルームが作成されると、管理者の役割は管理されます。

``````text
void StartBreakoutRooms(IBOAdmin* admin) {
    if (!admin) {
        std::cerr << "[BO] ERROR: No admin role" << std::endl;
        return;
    }
    
    if (!admin->CanStartBO()) {
        std::cerr << "[BO] Cannot start BOs - check if rooms are created and users assigned" << std::endl;
        return;
    }
    
    bool success = admin->StartBO();
    std::cout << "[BO] Start rooms: " << (success ? "OK" : "FAILED") << std::endl;
}

void StopBreakoutRooms(IBOAdmin* admin) {
    if (!admin) return;
    
    bool success = admin->StopBO();
    std::cout << "[BO] Stop rooms: " << (success ? "OK" : "FAILED") << std::endl;
}
``````

**ユーザーがRUNNINGルームに割り当てる**:
``````text
void AssignUserToRunningRoom(IBOAdmin* admin, const zchar_t* userId, const zchar_t* roomId) {
    if (!admin) return;
    
    bool success = admin->AssignNewUserToRunningBO(userId, roomId);
    std::cout << "[BO] Assign to running room: " << (success ? "OK" : "FAILED") << std::endl;
}

void SwitchUserRoom(IBOAdmin* admin, const zchar_t* userId, const zchar_t* newRoomId) {
    if (!admin) return;
    
    bool success = admin->SwitchAssignedUserToRunningBO(userId, newRoomId);
    std::cout << "[BO] Switch user room: " << (success ? "OK" : "FAILED") << std::endl;
}
``````

**全室にブロードキャストメッセージ**:
``````text
void BroadcastMessage(IBOAdmin* admin, const wchar_t* message) {
    if (!admin) return;
    
    bool success = admin->BroadcastMessage(message);
    std::wcout << L"[BO] Broadcast: " << (success ? L"OK" : L"FAILED") << std::endl;
}
``````

**ハンドルヘルプリクエスト**:
``````text
class BOAdminEventListener : public IBOAdminEvent {
public:
    void onHelpRequestReceived(const zchar_t* strUserID) override {
        std::cout << "[BO] Help request from user: " << strUserID << std::endl;
        
        // オプション1: 自分の部屋に助けを借りて参加
        m_admin->JoinBOByUserRequest(strUserID);
        
        // オプション2:リクエストを無視する
        // m_admin ->IgnoreUserHelpRequest(strUserID) を無視します。
    }
    
    void onStartBOError(BOControllerError errCode) override {
        std::cerr << "[BO] Start error: " << errCode << std::endl;
    }
    
    void onBOEndTimerUpdated(int remaining, bool isTimesUpNotice) override {
        std::cout << "[BO] Timer: " << remaining << " seconds remaining" << std::endl;
    }
    
    void SetAdmin(IBOAdmin* admin) { m_admin = admin; }

private:
    IBOAdmin* m_admin = nullptr;
};
``````

---

## ステップ4:データロール - ブレイクアウトルーム情報を読む

データのロールは、BO情報を読み込むことができます。

``````text
void ListBreakoutRooms(IBOData* data) {
    if (!data) return;
    
    IList<const zchar_t*>* roomIds = data->GetBOMeetingIDList();
    if (!roomIds) {
        std::cout << "[BO] No breakout rooms" << std::endl;
        return;
    }
    
    std::cout << "[BO] Found " << roomIds->GetCount() << " breakout rooms:" << std::endl;
    
    for (int i = 0; i < roomIds->GetCount(); i++) {
        const zchar_t* roomId = roomIds->GetItem(i);
        IBOMeeting* room = data->GetBOMeetingByID(roomId);
        
        if (room) {
            std::wcout << L"  Room: " << room->GetBOName() << std::endl;
            
            // こちらのお部屋でユーザーをリスト
            IList<const zchar_t*>* users = room->GetBOUserList();
            if (users) {
                for (int j = 0; j < users->GetCount(); j++) {
                    const zchar_t* userId = users->GetItem(j);
                    BO_USER_STATUS status = room->GetBOUserStatus(userId);
                    std::wcout << L"    - " << data->GetBOUserName(userId) 
                               << L" (status: " << status << L")" << std::endl;
                }
            }
        }
    }
}

void ListUnassignedUsers(IBOData* data) {
    if (!data) return;
    
    IList<const zchar_t*>* unassigned = data->GetUnassignedUserList();
    if (!unassigned || unassigned->GetCount() == 0) {
        std::cout << "[BO] No unassigned users" << std::endl;
        return;
    }
    
    std::cout << "[BO] Unassigned users:" << std::endl;
    for (int i = 0; i < unassigned->GetCount(); i++) {
        const zchar_t* userId = unassigned->GetItem(i);
        std::wcout << L"  - " << data->GetBOUserName(userId);
        if (data->IsBOUserMyself(userId)) {
            std::wcout << L" (me)";
        }
        std::wcout << std::endl;
    }
}
``````

**データの更新を聴く**:
``````text
class BODataEventListener : public IBODataEvent {
public:
    void onBOInfoUpdated(const zchar_t* strBOID) override {
        std::cout << "[BO] Room info updated: " << strBOID << std::endl;
    }
    
    void OnBOListInfoUpdated() override {
        std::cout << "[BO] Room list updated" << std::endl;
    }
    
    void onUnAssignedUserUpdated() override {
        std::cout << "[BO] Unassigned user list updated" << std::endl;
    }
};

// 登録: data->SetEvent(新しいBODataEventListener());
``````

---

## ステップ5:出席ロール - 参加&退室ルーム

通常の参加者として:

``````text
void JoinMyBreakoutRoom(IBOAttendee* attendee) {
    if (!attendee) {
        std::cerr << "[BO] ERROR: No attendee role" << std::endl;
        return;
    }
    
    // 割り当てられた部屋名を取得する
    const zchar_t* roomName = attendee->GetBoName();
    std::wcout << L"[BO] Your assigned room: " << roomName << std::endl;
    
    // ルームに参加
    bool success = attendee->JoinBo();
    std::cout << "[BO] Join room: " << (success ? "OK" : "FAILED") << std::endl;
}

void LeaveBreakoutRoom(IBOAttendee* attendee) {
    if (!attendee) return;
    
    if (!attendee->IsCanReturnMainSession()) {
        std::cerr << "[BO] Cannot return to main session (disabled by host)" << std::endl;
        return;
    }
    
    bool success = attendee->LeaveBo();
    std::cout << "[BO] Leave room: " << (success ? "OK" : "FAILED") << std::endl;
}

void RequestHelpFromHost(IBOAttendee* attendee) {
    if (!attendee) return;
    
    // ホストが既にあなたの部屋にない場合だけ助け
    if (attendee->IsHostInThisBO()) {
        std::cout << "[BO] Host is already in this room" << std::endl;
        return;
    }
    
    bool success = attendee->RequestForHelp();
    std::cout << "[BO] Help request: " << (success ? "sent" : "FAILED") << std::endl;
}
``````

---

## ステップ6:アシスタントロール - 任意の部屋に参加する

共同ホストは、通常アシスタントの役割を取得します。

``````text
void JoinAnyRoom(IBOAssistant* assistant, const zchar_t* roomId) {
    if (!assistant) return;
    
    bool success = assistant->JoinBO(roomId);
    std::cout << "[BO] Join room: " << (success ? "OK" : "FAILED") << std::endl;
}

void LeaveCurrentRoom(IBOAssistant* assistant) {
    if (!assistant) return;
    
    bool success = assistant->LeaveBO();
    std::cout << "[BO] Leave room: " << (success ? "OK" : "FAILED") << std::endl;
}
``````

---

## エラーコード

| コード | 名称 | 説明 |
|------|------|-------------|
| 0 | `BOControllerError_NULL_POINTER` | BO コントローラーは null - SDK が初期化されていない |
| 1 | `BOControllerError_WRONG_CURRENT_STATUS` | 現在の状態が間違っている |
| 2 | `BOControllerError_TOKEN_NOT_READY` | トークンは準備が整っていない |
| 3 | `BOControllerError_NO_PRIVILEGE` | アクションを実行する権限はありません |
| 4 | `BOControllerError_BO_LIST_IS_UPLOADING` | BOリストをアップロード |
| 5 | `BOControllerError_UPLOAD_FAIL` | BOリストアップロード失敗 |
| 6 | `BOControllerError_NO_ONE_HAS_BEEN_ASSIGNED` | 起動できません - 割り当てられたユーザーなし |
| 100 | `BOControllerError_UNKNOWN` | 未知のエラー |

---

## ワークフローの完全化例

``````text
void OnInMeeting() {
    // 最初にリスナーをセットアップする
    SetupBreakoutRoomListener();
    
    // 役割コールバックの待ち時間...
}

void OnCreatorRoleReceived(IBOCreator* creator, IBOData* data) {
    // ステップ1:オプションの設定
    ConfigureBreakoutRooms(creator);
    
    // ステップ2:部屋を作成する
    creator->CreateBO(L"Team Alpha");
    creator->CreateBO(L"Team Beta");
    
    // ステップ3:onCreateBOResponseコールバックを待って...
}

void OnRoomsCreated(IBOCreator* creator, IBOData* data, IBOAdmin* admin) {
    // ステップ4: ユーザを割り当てる
    PreassignUser(creator, data, L"John", L"Team Alpha");
    PreassignUser(creator, data, L"Jane", L"Team Beta");
    
    // ステップ5: 開始部屋
    StartBreakoutRooms(admin);
}

void OnAttendeeRoleReceived(IBOAttendee* attendee) {
    // 参加者として、割り当てられた部屋に参加してください
    JoinMyBreakoutRoom(attendee);
}
``````

---

## 関連文書

- [よくある問題](../troubleshooting/common-issues.md) - エラーコード参照
- [インターフェイス方法](../references/interface-methods.md) - 完全なインターフェイス参照
- [カスタムUIアーキテクチャ](../concepts/custom-ui-architecture.md) - UIがブレイクアウトルームでどのように機能するか

---

**更新履歴** : Zoomウィンドウ会議SDK v6.7.2.26830に基づく

---

<details>
<summary>原文を開く</summary>

````text
# Breakout Rooms Example

## Overview

This guide shows how to manage breakout rooms in the Zoom Windows Meeting SDK. Breakout rooms functionality works with **both Default UI and Custom UI**.

---

## Understanding Breakout Room Roles

Breakout room functionality is controlled by **five distinct roles**. A user can have multiple roles simultaneously.

| Role | Interface | Capabilities |
|------|-----------|--------------|
| **Data** | `IBOData` | Read breakout room info, user assignments, names |
| **Admin** | `IBOAdmin` | Manage running BOs, receive help requests, assign users, broadcast |
| **Creator** | `IBOCreator` | Create/modify BOs, configure settings, preassign users |
| **Assistant** | `IBOAssistant` | Join any BO without assignment (minor role) |
| **Attendee** | `IBOAttendee` | Join assigned BO, request help from admin |

**Typical role combinations**:
- **Host**: Creator + Admin + Data
- **Co-host**: Admin + Data
- **Regular participant**: Attendee + Data

---

## Step 1: Set Up Role Listener

First, implement `IMeetingBOControllerEvent` to receive role assignment callbacks:

**BOControllerEventListener.h**:
```cpp
#pragma once
#include <windows.h>
#include <cstdint>
#include <meeting_service_components/meeting_breakout_rooms_interface_v2.h>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

class BOControllerEventListener : public IMeetingBOControllerEvent {
public:
    // Role assignment callbacks - store interface pointers when received
    void onHasCreatorRightsNotification(IBOCreator* pCreatorObj) override {
        std::cout << "[BO] Received CREATOR role" << std::endl;
        m_boCreator = pCreatorObj;
    }
    
    void onHasAdminRightsNotification(IBOAdmin* pAdminObj) override {
        std::cout << "[BO] Received ADMIN role" << std::endl;
        m_boAdmin = pAdminObj;
    }
    
    void onHasAttendeeRightsNotification(IBOAttendee* pAttendeeObj) override {
        std::cout << "[BO] Received ATTENDEE role" << std::endl;
        m_boAttendee = pAttendeeObj;
    }
    
    void onHasDataHelperRightsNotification(IBOData* pDataHelperObj) override {
        std::cout << "[BO] Received DATA role" << std::endl;
        m_boData = pDataHelperObj;
    }
    
    void onHasAssistantRightsNotification(IBOAssistant* pAssistantObj) override {
        std::cout << "[BO] Received ASSISTANT role" << std::endl;
        m_boAssistant = pAssistantObj;
    }
    
    // Role removal callbacks - clear interface pointers
    void onLostCreatorRightsNotification() override {
        std::cout << "[BO] Lost CREATOR role" << std::endl;
        m_boCreator = nullptr;
    }
    
    void onLostAdminRightsNotification() override {
        std::cout << "[BO] Lost ADMIN role" << std::endl;
        m_boAdmin = nullptr;
    }
    
    void onLostAttendeeRightsNotification() override {
        std::cout << "[BO] Lost ATTENDEE role" << std::endl;
        m_boAttendee = nullptr;
    }
    
    void onLostDataHelperRightsNotification() override {
        std::cout << "[BO] Lost DATA role" << std::endl;
        m_boData = nullptr;
    }
    
    void onLostAssistantRightsNotification() override {
        std::cout << "[BO] Lost ASSISTANT role" << std::endl;
        m_boAssistant = nullptr;
    }
    
    // BO status changes
    void onNewBroadcastMessageReceived(const zchar_t* strMsg, unsigned int nSenderID) override {
        std::wcout << L"[BO] Broadcast message: " << strMsg << std::endl;
    }
    
    void onBOStopCountDown(unsigned int nSeconds) override {
        std::cout << "[BO] Rooms closing in " << nSeconds << " seconds" << std::endl;
    }
    
    void onHostInviteReturnToMainSession(const zchar_t* strName, IReturnToMainSessionHandler* pHandler) override {
        std::wcout << L"[BO] Host inviting back to main session from: " << strName << std::endl;
    }
    
    void onBOStatusChanged(BO_STATUS eStatus) override {
        std::cout << "[BO] Status changed: " << eStatus << std::endl;
    }
    
    // Accessors for stored interfaces
    IBOCreator* GetCreator() { return m_boCreator; }
    IBOAdmin* GetAdmin() { return m_boAdmin; }
    IBOAttendee* GetAttendee() { return m_boAttendee; }
    IBOData* GetData() { return m_boData; }
    IBOAssistant* GetAssistant() { return m_boAssistant; }

private:
    IBOCreator* m_boCreator = nullptr;
    IBOAdmin* m_boAdmin = nullptr;
    IBOAttendee* m_boAttendee = nullptr;
    IBOData* m_boData = nullptr;
    IBOAssistant* m_boAssistant = nullptr;
};
```

**Register the listener**:
```cpp
void SetupBreakoutRoomListener() {
    IMeetingBOController* boController = meetingService->GetMeetingBOController();
    if (!boController) {
        std::cerr << "[BO] ERROR: Failed to get BO controller" << std::endl;
        return;
    }
    
    BOControllerEventListener* boListener = new BOControllerEventListener();
    boController->SetEvent(boListener);
    
    std::cout << "[BO] Breakout room listener registered" << std::endl;
}
```

---

## Step 2: Creator Role - Create & Configure Breakout Rooms

If you're the host, you'll receive the Creator role and can create rooms:

```cpp
void CreateBreakoutRooms(IBOCreator* creator) {
    if (!creator) {
        std::cerr << "[BO] ERROR: No creator role" << std::endl;
        return;
    }
    
    // Option A: Create single room
    bool success = creator->CreateBO(L"Discussion Room 1");
    std::cout << "[BO] Create room 1: " << (success ? "OK" : "FAILED") << std::endl;
    
    success = creator->CreateBO(L"Discussion Room 2");
    std::cout << "[BO] Create room 2: " << (success ? "OK" : "FAILED") << std::endl;
    
    // Option B: Batch create rooms
    IList<const zchar_t*>* roomNames = /* your list of names */;
    success = creator->CreateGroupBO(roomNames);
    std::cout << "[BO] Batch create: " << (success ? "OK" : "FAILED") << std::endl;
}
```

**Configure breakout room options**:
```cpp
void ConfigureBreakoutRooms(IBOCreator* creator) {
    if (!creator) return;
    
    BOOption option;
    
    // Timer settings
    option.IsBOTimerEnabled = true;
    option.timerDuration = 15;  // 15 minutes
    option.IsTimerAutoStopBOEnabled = true;  // Auto-close after timer
    
    // Countdown before closing
    option.countdown = BOStopCountdown_Seconds_60;  // 60 second warning
    
    // Participant permissions
    option.IsParticipantCanChooseBO = true;      // Participants can self-select room
    option.IsParticipantCanReturnToMainSessionAtAnyTime = true;
    option.IsAutoMoveAllAssignedParticipantsEnabled = true;
    
    // For webinars
    option.IsPanelistCanChooseBO = true;
    option.IsAttendeeCanChooseBO = true;
    option.IsAttendeeContained = true;
    
    // User limits per room
    option.IsUserConfigMaxRoomUserLimitsEnabled = true;
    option.nUserConfigMaxRoomUserLimits = 10;
    
    bool success = creator->SetBOOption(option);
    std::cout << "[BO] Configure options: " << (success ? "OK" : "FAILED") << std::endl;
}
```

**Preassign users to rooms** (before rooms start):
```cpp
void PreassignUser(IBOCreator* creator, IBOData* data, const zchar_t* userName, const zchar_t* roomName) {
    if (!creator || !data) return;
    
    // Find user ID
    IList<const zchar_t*>* unassignedUsers = data->GetUnassignedUserList();
    const zchar_t* userId = nullptr;
    
    for (int i = 0; i < unassignedUsers->GetCount(); i++) {
        const zchar_t* uid = unassignedUsers->GetItem(i);
        if (wcscmp(data->GetBOUserName(uid), userName) == 0) {
            userId = uid;
            break;
        }
    }
    
    if (!userId) {
        std::wcerr << L"[BO] User not found: " << userName << std::endl;
        return;
    }
    
    // Find room ID
    IList<const zchar_t*>* roomIds = data->GetBOMeetingIDList();
    const zchar_t* roomId = nullptr;
    
    for (int i = 0; i < roomIds->GetCount(); i++) {
        const zchar_t* rid = roomIds->GetItem(i);
        IBOMeeting* room = data->GetBOMeetingByID(rid);
        if (room && wcscmp(room->GetBOName(), roomName) == 0) {
            roomId = rid;
            break;
        }
    }
    
    if (!roomId) {
        std::wcerr << L"[BO] Room not found: " << roomName << std::endl;
        return;
    }
    
    // Assign user to room
    bool success = creator->AssignUserToBO(userId, roomId);
    std::wcout << L"[BO] Assign " << userName << L" to " << roomName << L": " 
               << (success ? L"OK" : L"FAILED") << std::endl;
}
```

---

## Step 3: Admin Role - Manage Running Breakout Rooms

Once rooms are created, the Admin role manages them:

```cpp
void StartBreakoutRooms(IBOAdmin* admin) {
    if (!admin) {
        std::cerr << "[BO] ERROR: No admin role" << std::endl;
        return;
    }
    
    if (!admin->CanStartBO()) {
        std::cerr << "[BO] Cannot start BOs - check if rooms are created and users assigned" << std::endl;
        return;
    }
    
    bool success = admin->StartBO();
    std::cout << "[BO] Start rooms: " << (success ? "OK" : "FAILED") << std::endl;
}

void StopBreakoutRooms(IBOAdmin* admin) {
    if (!admin) return;
    
    bool success = admin->StopBO();
    std::cout << "[BO] Stop rooms: " << (success ? "OK" : "FAILED") << std::endl;
}
```

**Assign users to RUNNING rooms**:
```cpp
void AssignUserToRunningRoom(IBOAdmin* admin, const zchar_t* userId, const zchar_t* roomId) {
    if (!admin) return;
    
    bool success = admin->AssignNewUserToRunningBO(userId, roomId);
    std::cout << "[BO] Assign to running room: " << (success ? "OK" : "FAILED") << std::endl;
}

void SwitchUserRoom(IBOAdmin* admin, const zchar_t* userId, const zchar_t* newRoomId) {
    if (!admin) return;
    
    bool success = admin->SwitchAssignedUserToRunningBO(userId, newRoomId);
    std::cout << "[BO] Switch user room: " << (success ? "OK" : "FAILED") << std::endl;
}
```

**Broadcast message to all rooms**:
```cpp
void BroadcastMessage(IBOAdmin* admin, const wchar_t* message) {
    if (!admin) return;
    
    bool success = admin->BroadcastMessage(message);
    std::wcout << L"[BO] Broadcast: " << (success ? L"OK" : L"FAILED") << std::endl;
}
```

**Handle help requests**:
```cpp
class BOAdminEventListener : public IBOAdminEvent {
public:
    void onHelpRequestReceived(const zchar_t* strUserID) override {
        std::cout << "[BO] Help request from user: " << strUserID << std::endl;
        
        // Option 1: Join their room to help
        m_admin->JoinBOByUserRequest(strUserID);
        
        // Option 2: Ignore the request
        // m_admin->IgnoreUserHelpRequest(strUserID);
    }
    
    void onStartBOError(BOControllerError errCode) override {
        std::cerr << "[BO] Start error: " << errCode << std::endl;
    }
    
    void onBOEndTimerUpdated(int remaining, bool isTimesUpNotice) override {
        std::cout << "[BO] Timer: " << remaining << " seconds remaining" << std::endl;
    }
    
    void SetAdmin(IBOAdmin* admin) { m_admin = admin; }

private:
    IBOAdmin* m_admin = nullptr;
};
```

---

## Step 4: Data Role - Read Breakout Room Information

The Data role lets you read BO information:

```cpp
void ListBreakoutRooms(IBOData* data) {
    if (!data) return;
    
    IList<const zchar_t*>* roomIds = data->GetBOMeetingIDList();
    if (!roomIds) {
        std::cout << "[BO] No breakout rooms" << std::endl;
        return;
    }
    
    std::cout << "[BO] Found " << roomIds->GetCount() << " breakout rooms:" << std::endl;
    
    for (int i = 0; i < roomIds->GetCount(); i++) {
        const zchar_t* roomId = roomIds->GetItem(i);
        IBOMeeting* room = data->GetBOMeetingByID(roomId);
        
        if (room) {
            std::wcout << L"  Room: " << room->GetBOName() << std::endl;
            
            // List users in this room
            IList<const zchar_t*>* users = room->GetBOUserList();
            if (users) {
                for (int j = 0; j < users->GetCount(); j++) {
                    const zchar_t* userId = users->GetItem(j);
                    BO_USER_STATUS status = room->GetBOUserStatus(userId);
                    std::wcout << L"    - " << data->GetBOUserName(userId) 
                               << L" (status: " << status << L")" << std::endl;
                }
            }
        }
    }
}

void ListUnassignedUsers(IBOData* data) {
    if (!data) return;
    
    IList<const zchar_t*>* unassigned = data->GetUnassignedUserList();
    if (!unassigned || unassigned->GetCount() == 0) {
        std::cout << "[BO] No unassigned users" << std::endl;
        return;
    }
    
    std::cout << "[BO] Unassigned users:" << std::endl;
    for (int i = 0; i < unassigned->GetCount(); i++) {
        const zchar_t* userId = unassigned->GetItem(i);
        std::wcout << L"  - " << data->GetBOUserName(userId);
        if (data->IsBOUserMyself(userId)) {
            std::wcout << L" (me)";
        }
        std::wcout << std::endl;
    }
}
```

**Listen for data updates**:
```cpp
class BODataEventListener : public IBODataEvent {
public:
    void onBOInfoUpdated(const zchar_t* strBOID) override {
        std::cout << "[BO] Room info updated: " << strBOID << std::endl;
    }
    
    void OnBOListInfoUpdated() override {
        std::cout << "[BO] Room list updated" << std::endl;
    }
    
    void onUnAssignedUserUpdated() override {
        std::cout << "[BO] Unassigned user list updated" << std::endl;
    }
};

// Register: data->SetEvent(new BODataEventListener());
```

---

## Step 5: Attendee Role - Join & Leave Breakout Rooms

As a regular participant:

```cpp
void JoinMyBreakoutRoom(IBOAttendee* attendee) {
    if (!attendee) {
        std::cerr << "[BO] ERROR: No attendee role" << std::endl;
        return;
    }
    
    // Get your assigned room name
    const zchar_t* roomName = attendee->GetBoName();
    std::wcout << L"[BO] Your assigned room: " << roomName << std::endl;
    
    // Join the room
    bool success = attendee->JoinBo();
    std::cout << "[BO] Join room: " << (success ? "OK" : "FAILED") << std::endl;
}

void LeaveBreakoutRoom(IBOAttendee* attendee) {
    if (!attendee) return;
    
    if (!attendee->IsCanReturnMainSession()) {
        std::cerr << "[BO] Cannot return to main session (disabled by host)" << std::endl;
        return;
    }
    
    bool success = attendee->LeaveBo();
    std::cout << "[BO] Leave room: " << (success ? "OK" : "FAILED") << std::endl;
}

void RequestHelpFromHost(IBOAttendee* attendee) {
    if (!attendee) return;
    
    // Only request help if host is NOT already in your room
    if (attendee->IsHostInThisBO()) {
        std::cout << "[BO] Host is already in this room" << std::endl;
        return;
    }
    
    bool success = attendee->RequestForHelp();
    std::cout << "[BO] Help request: " << (success ? "sent" : "FAILED") << std::endl;
}
```

---

## Step 6: Assistant Role - Join Any Room

Co-hosts typically get the Assistant role:

```cpp
void JoinAnyRoom(IBOAssistant* assistant, const zchar_t* roomId) {
    if (!assistant) return;
    
    bool success = assistant->JoinBO(roomId);
    std::cout << "[BO] Join room: " << (success ? "OK" : "FAILED") << std::endl;
}

void LeaveCurrentRoom(IBOAssistant* assistant) {
    if (!assistant) return;
    
    bool success = assistant->LeaveBO();
    std::cout << "[BO] Leave room: " << (success ? "OK" : "FAILED") << std::endl;
}
```

---

## Error Codes

| Code | Name | Description |
|------|------|-------------|
| 0 | `BOControllerError_NULL_POINTER` | BO controller is null - SDK not initialized |
| 1 | `BOControllerError_WRONG_CURRENT_STATUS` | Incorrect current status |
| 2 | `BOControllerError_TOKEN_NOT_READY` | Token is not ready |
| 3 | `BOControllerError_NO_PRIVILEGE` | No privilege to perform action |
| 4 | `BOControllerError_BO_LIST_IS_UPLOADING` | BO list is being uploaded |
| 5 | `BOControllerError_UPLOAD_FAIL` | BO list upload failed |
| 6 | `BOControllerError_NO_ONE_HAS_BEEN_ASSIGNED` | Cannot start - no users assigned |
| 100 | `BOControllerError_UNKNOWN` | Unknown error |

---

## Complete Workflow Example

```cpp
void OnInMeeting() {
    // Set up listener first
    SetupBreakoutRoomListener();
    
    // Wait for role callbacks...
}

void OnCreatorRoleReceived(IBOCreator* creator, IBOData* data) {
    // Step 1: Configure options
    ConfigureBreakoutRooms(creator);
    
    // Step 2: Create rooms
    creator->CreateBO(L"Team Alpha");
    creator->CreateBO(L"Team Beta");
    
    // Step 3: Wait for onCreateBOResponse callback...
}

void OnRoomsCreated(IBOCreator* creator, IBOData* data, IBOAdmin* admin) {
    // Step 4: Assign users
    PreassignUser(creator, data, L"John", L"Team Alpha");
    PreassignUser(creator, data, L"Jane", L"Team Beta");
    
    // Step 5: Start rooms
    StartBreakoutRooms(admin);
}

void OnAttendeeRoleReceived(IBOAttendee* attendee) {
    // As a participant, join your assigned room
    JoinMyBreakoutRoom(attendee);
}
```

---

## Related Documentation

- [Common Issues](../troubleshooting/common-issues.md) - Error code reference
- [Interface Methods](../references/interface-methods.md) - Complete interface reference
- [Custom UI Architecture](../concepts/custom-ui-architecture.md) - How UI works with breakout rooms

---

**Last Updated**: Based on Zoom Windows Meeting SDK v6.7.2.26830
````

</details>
