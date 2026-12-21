# ブレイクアウトルーム

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/references/breakout-rooms.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/references/breakout-rooms.md`

# ブレイクアウトルーム

あらゆるプラットフォーム間でZoom会議でブレイクアウトルームをプログラム的に管理します。

## 概要

ブレイクアウトルームでは、ミーティング参加者を小規模なグループに分割することができます。このガイドでは、SDK API をカバーし、ブレイクアウトルームの作成、管理、および制御を行います。

## プラットフォームサポート

| プラットフォーム | サポートレベル | 補足 |
|----------|---------------|-------|
| **Web SDK の** | ふりがな | 完全な API |
| **iOS SDK の** | ふりがな | クリエイター+管理者のヘルプ |
| **アンドロイドSDK** | ふりがな | クリエイター+管理者のヘルプ |
| **Windows SDKの** | ふりがな | コントローラーインターフェイス |
| **macOS SDK のリリース** | ふりがな | コントローラーインターフェイス |
| **Linux SDK のリリース** | 限定商品 | 基本機能のみ |
| **映像SDK** | とりあえず | 「損害」を使う - ネイティブのブレイクアウトルームではない |

**重要:** ネイティブブレイクアウトルームはビデオSDKが使用していません。マニュアルセッション管理が必要な「セッション」のコンセプトを使用します。

## REST API: 事前割り当てされた客室

事前の退会室で会議を作成します。

``````text
POST /v2/users/{userId}/meetings
``````

``````text
{
  "topic": "Team Workshop",
  "type": 2,
  "settings": {
    "breakout_room": {
      "enable": true,
      "rooms": [
        {
          "name": "Team Alpha",
          "participants": ["user1@example.com", "user2@example.com"]
        },
        {
          "name": "Team Beta",
          "participants": ["user3@example.com", "user4@example.com"]
        }
      ]
    }
  }
}
``````

**制限:** 事前割り当てされた部屋は自動で開くことではありません。会議が始まるとき、ホストは手動でブレイクアウトルームを開く必要があります。 REST API が自動オープンルームにありません。

---

## Web SDK の実装

### ブレイクアウトルームを作成する

``````text
// 自発名称(部屋1、部屋2など)で5室をつくります。
ZoomMtg.BreakoutRoom.createBreakoutRoom({
  data: 5,
  success: (response) => console.log('Rooms created:', response),
  error: (error) => console.error('Error:', error)
});

// 名前付き客室を作成する
ZoomMtg.BreakoutRoom.createBreakoutRoom({
  data: [
    { name: 'Engineering' },
    { name: 'Design' },
    { name: 'Product' }
  ],
  success: (response) => console.log('Rooms created:', response),
  error: (error) => console.error('Error:', error)
});
``````

### ブレイクアウトルーム

``````text
ZoomMtg.BreakoutRoom.getBreakoutRooms({
  success: (response) => {
    const rooms = response.result.rooms;
    rooms.forEach(room => {
      console.log(`Room ID: ${room.boId}, Name: ${room.name}`);
    });
  },
  error: (error) => console.error('Error:', error)
});
``````

### 参加者の割り当て

``````text
// 参加者を最初に割り当てる
ZoomMtg.BreakoutRoom.getUnassignedAttendeeList({
  success: (response) => {
    const unassigned = response.result.unassignedAttendeeList;
    console.log('Unassigned:', unassigned);
  }
});

// ユーザを部屋に割り当てる
ZoomMtg.BreakoutRoom.assignUserToBreakoutRoom({
  targetRoomId: 'room-id-here',
  userId: 12345678,
  success: (response) => console.log('Assigned:', response),
  error: (error) => console.error('Error:', error)
});
``````

### 客室間の参加者の移動

``````text
ZoomMtg.BreakoutRoom.moveUserToBreakoutRoom({
  targetRoomId: 'destination-room-id',
  userId: 12345678,
  success: (response) => console.log('Moved:', response),
  error: (error) => console.error('Error:', error)
});
``````

### 開放的なブレイクアウトルーム

``````text
ZoomMtg.BreakoutRoom.openBreakoutRooms({
  options: {
    isAutoJoinRoom: false,              // 参加者の選定
    isBackToMainSessionEnabled: true,   // 主人公に返す
    isTimerEnabled: true,               // カウントダウンを有効にします
    timerDuration: 1800,                // 30分(秒)
    needCountDown: true,                // カウントダウンを表示
    waitSeconds: 60                     // オートジョイント前の待ち合わせ
  },
  success: (response) => console.log('Rooms opened:', response),
  error: (error) => console.error('Error:', error)
});
``````

### クローズ ブレイクアウト ルーム

``````text
ZoomMtg.BreakoutRoom.closeBreakoutRooms({
  success: (response) => console.log('Rooms closed:', response),
  error: (error) => console.error('Error:', error)
});
``````

### 放送メッセージ

``````text
ZoomMtg.BreakoutRoom.broadcast({
  message: 'Please return to the main room in 2 minutes',
  success: (response) => console.log('Broadcast sent:', response),
  error: (error) => console.error('Error:', error)
});
``````

### ユーザーステータスの確認

``````text
// 現在のユーザーのブレイクアウトルームを入手
ZoomMtg.BreakoutRoom.getCurrentBreakoutRoom({
  success: (response) => {
    const { roomId, name, attendeeStatus } = response.result;
    console.log(`Current room: ${name}, Status: ${attendeeStatus}`);
  }
});

// 出席者統計値:
// 1: 禁止 - どの部屋にも割り当てられません
// 2: ASSIGNED_NOT_JOIN - 割り当てられたが、まだ参加していない
// 3: IN_BO - 現在はブレイクアウトルーム
``````

---

## iOS SDK の実装

### ヘルパーをゲット

``````text
#import <MobileRTC/MobileRTC.h>

// ミーティングサービス
MobileRTCMeetingService *meetingService = [[MobileRTC sharedRTC] getMeetingService];

// ブレイクアウトルームクリエイターをゲット(お部屋作り)
MobileRTCBOCreator *boCreator = [meetingService getCreatorHelper];

// ブレイクアウトルーム管理者(部屋の管理)を取得する
MobileRTCBOAdmin *boAdmin = [meetingService getAdminHelper];
``````

### ルームの作成

``````text
// 3つのブレイクアウトルームを作成
[boCreator createBreakoutRoom:3 completion:^(NSError *error) {
    if (error) {
        NSLog(@"Error: %@", error.localizedDescription);
    } else {
        NSLog(@"Rooms created");
    }
}];

// 特定の名前で部屋を作成
[boCreator createBreakoutRoomWithName:@"Engineering" completion:^(NSError *error) {
    // ハンドルの結果
}];
``````

### ルームの管理

``````text
// 全室客室
[boAdmin openAllRoomsCompletion:^(NSError *error) {
    if (!error) {
        NSLog(@"Rooms opened");
    }
}];

// ユーザを部屋に割り当てる
[boAdmin assignUser:userId toRoom:roomId completion:^(NSError *error) {
    if (!error) {
        NSLog(@"User assigned");
    }
}];

// 全室に
[boAdmin closeAllRoomsCompletion:^(NSError *error) {
    if (!error) {
        NSLog(@"Rooms closed");
    }
}];
``````

### イベントの処理

``````text
@interface MyDelegate : NSObject <MobileRTCMeetingServiceDelegate>
@end

@implementation MyDelegate

- (void)onMeetingBreakoutRoomStatusChanged:(MobileRTCBreakoutRoomStatus)status {
    switch (status) {
        case MobileRTCBreakoutRoomStatusNotStarted:
            NSLog(@"Breakout rooms not started");
            break;
        case MobileRTCBreakoutRoomStatusStarted:
            NSLog(@"Breakout rooms started");
            break;
        case MobileRTCBreakoutRoomStatusClosed:
            NSLog(@"Breakout rooms closed");
            break;
    }
}

@end
``````

---

## Android SDK の実装

### ヘルパーをゲット

``````text
import us.zoom.sdk.ZoomSDK

val zoomSDK = ZoomSDK.getInstance()
val meetingService = zoomSDK.meetingService
val boController = meetingService?.inMeetingBreakoutRoomController

// クリエイターをゲット(お部屋作り)
val creator = boController?.getCreatorHelper()

// 管理者を取得(部屋の管理)
val admin = boController?.getAdminHelper()
``````

### ルームの作成

``````text
// ブレイクアウトルームを作成する
val error = creator?.createBreakoutRoom(5)  // 5部屋のお部屋
if (error == SDKError.SDKERR_SUCCESS) {
    Log.d("Breakout", "Rooms created")
}

// 名で部屋を作ろう
creator?.createBreakoutRoomWithName("Engineering")
``````

### ルームの管理

``````text
// 全室客室
admin?.openAllRooms()

// ユーザを部屋に割り当てる
admin?.assignUser(userId, roomId)

// ルーム間でユーザーを移動する
admin?.assignUser(userId, newRoomId)  // 旧客室から削除

// 放送メッセージ
admin?.broadcastToAll("Please return in 2 minutes")

// 全室に
admin?.closeAllRooms()
``````

---

## Windows/macOS SDK の実装

### Windows (C++)

``````text
#include "meeting_breakout_rooms_interface.h"

class MyBreakoutRoomsEvent : public IMeetingBreakoutRoomsEvent {
public:
    void OnBreakoutRoomsStartedNotification(const wchar_t* stBID) override {
        // ハンドルブレイクアウトルームが始まりました
        wprintf(L"Breakout rooms started: %s\n", stBID);
    }
};

// コントローラーを入手
IMeetingBreakoutRoomsController* pController = 
    pMeetingService->GetBreakoutRoomsController(nullptr);

// イベントハンドラを設定する
pController->SetEvent(new MyBreakoutRoomsEvent());

// 部屋のリストを取得する
IList<IBreakoutRoomsInfo*>* pRoomList = pController->GetBreakoutRoomsInfoList();
for (int i = 0; i < pRoomList->GetItemCount(); ++i) {
    IBreakoutRoomsInfo* pRoom = pRoomList->GetItem(i);
    wprintf(L"Room: %s (ID: %s)\n", 
            pRoom->GetBreakoutRoomName(), 
            pRoom->GetBID());
}

// 休憩室にご参加ください
pController->JoinBreakoutRoom(L"room-id");

// 休憩室
pController->LeaveBreakoutRoom();
``````

### macOS(Objective-C)

``````text
#import <ZoomSDK/ZoomSDK.h>

// コントローラーを入手
ZoomSDKBreakoutRoomsController *boController = 
    [[ZoomSDK sharedSDK] getMeetingService] getBreakoutRoomsController];

// ブレイクアウトルームに参加
[boController requestJoinBreakoutRoom:@"room-id"];

// 休憩室
[boController requestLeaveBreakoutRoom];

// 全室閉じる(ホストのみ)
[boController requestCloseAllBreakoutRooms];
``````

---

## 許可の制限

### ホスト・共同ホストの制限

| 対応 | ホスト | 共同ホスト | 参加資格 |
|--------|------|---------|-------------|
| ブレイクアウトルームを作成する | ✅ | ✅ | ❌ |
| 開放的なブレイクアウトルーム | ✅ | ✅ | ❌ |
| クローズ ブレイクアウト ルーム | ✅ | ✅ | ❌ |
| 参加者の割り当て | ✅ | ✅ | ❌ |
| 参加者の移動 | ✅ | ❌ | ❌ |
| 放送メッセージ | ✅ | ✅ | ❌ |
| どんな部屋にも参加 | ✅ | ✅* | ❌ |

※ホストが指定した部屋のみ参加可能

---

## 制限事項

### 容量制限

| 口座タイプ | マックスルーム | 定員 |
|--------------|-----------|------------------|
| スタンダード | 50 部屋 | 500 合計 |
| 大規模な会議アドオン | 100部屋 | 1,000 合計 |

### 記録制限

- **クラウド録画** : レコードのみ **メインセッション**
- **ローカル録画** : レコーダーが部屋だけに記録される
- **ホストは記録できません** ブレイクアウトルームは、その部屋にない

### オートオープン 事前割り当てられた部屋は使用できません

**重要な:** 事前割り当てられたブレイクアウトルームを自動開く API はありません。ミーティングが始まると、ホストは手動でオープンルームを強制します。

### セッションタイムアウト

ブレイクアウトルームのメインセッションに参加者が残らないと、メインセッションはタイムアウト後に閉じる場合があります。メインセッションで1人以上(ホストまたはボット)滞在することを確認してください。

---

## 推奨事項

### 1. 作成前のサポートをチェック

``````text
ZoomMtg.BreakoutRoom.getBreakoutRoomOptions({
  success: (response) => {
    if (response.result.isSupportBreakoutRoom) {
      // ルームを創り出す
    }
  }
});
``````

### 2. ユーザーのステータスを処理して下さい

``````text
// 割り当てる前にチェック
ZoomMtg.BreakoutRoom.getUserStatus({
  userId: userId,
  success: (response) => {
    const { attendeeStatus } = response.result;
    if (attendeeStatus === 3) {  // IN_BO
      // すでに部屋にユーザー - 代入ではなく移動
    }
  }
});
``````

### 3. エラー処理

``````text
function handleBreakoutError(error) {
  switch (error.method) {
    case 'createBreakoutRoom':
      if (error.errorMessage.includes('not support')) {
        alert('Breakout rooms not enabled for this meeting');
      }
      break;
    case 'assignUserToBreakoutRoom':
      if (error.errorMessage.includes('not host')) {
        alert('Only host/co-host can assign participants');
      }
      break;
  }
}
``````

---

## ビデオSDKノート

ビデオSDKは**NOT**にネイティブのブレイクアウトルームを持っています。代わりに「セッション」を使用します。

1. 別のビデオSDKセッションを作成する
2. セッション間で参加者をプログラム的に移動
3. 自分の部屋管理ロジックを実装

参照: https://developers.zoom.us/blog/build-breakout-rooms-for-video-sdk/

---

## 参考資料

- **Web SDK ドキュメント**: https://developers.zoom.us/docs/meeting-sdk/web/
- **iOS SDK ドキュメント**: https://developers.zoom.us/docs/meeting-sdk/ios/
- **Android SDK ドキュメント**: https://developers.zoom.us/docs/meeting-sdk/android/
- **REST API - ミーティング**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#tag/Meetings
- **開発者フォーラム**: https://devforum.zoom.us/

---

<details>
<summary>原文を開く</summary>

````text
# Breakout Rooms

Programmatically manage breakout rooms in Zoom meetings across all platforms.

## Overview

Breakout rooms allow hosts to split meeting participants into smaller groups. This guide covers SDK APIs for creating, managing, and controlling breakout rooms.

## Platform Support

| Platform | Support Level | Notes |
|----------|---------------|-------|
| **Web SDK** | Full | Complete API |
| **iOS SDK** | Full | Creator + Admin helpers |
| **Android SDK** | Full | Creator + Admin helpers |
| **Windows SDK** | Full | Controller interface |
| **macOS SDK** | Full | Controller interface |
| **Linux SDK** | Limited | Basic functionality only |
| **Video SDK** | Different | Uses "Subsessions" - not native breakout rooms |

**Important:** Video SDK does NOT have native breakout rooms. It uses a "Subsessions" concept requiring manual session management.

## REST API: Pre-assigned Rooms

Create meetings with pre-assigned breakout rooms:

```bash
POST /v2/users/{userId}/meetings
```

```json
{
  "topic": "Team Workshop",
  "type": 2,
  "settings": {
    "breakout_room": {
      "enable": true,
      "rooms": [
        {
          "name": "Team Alpha",
          "participants": ["user1@example.com", "user2@example.com"]
        },
        {
          "name": "Team Beta",
          "participants": ["user3@example.com", "user4@example.com"]
        }
      ]
    }
  }
}
```

**Limitation:** Pre-assigned rooms are NOT auto-opened. The host must manually open breakout rooms when the meeting starts. There is NO REST API to auto-open rooms.

---

## Web SDK Implementation

### Create Breakout Rooms

```javascript
// Create 5 rooms with auto-generated names (Room 1, Room 2, etc.)
ZoomMtg.BreakoutRoom.createBreakoutRoom({
  data: 5,
  success: (response) => console.log('Rooms created:', response),
  error: (error) => console.error('Error:', error)
});

// Create named rooms
ZoomMtg.BreakoutRoom.createBreakoutRoom({
  data: [
    { name: 'Engineering' },
    { name: 'Design' },
    { name: 'Product' }
  ],
  success: (response) => console.log('Rooms created:', response),
  error: (error) => console.error('Error:', error)
});
```

### Get Breakout Rooms

```javascript
ZoomMtg.BreakoutRoom.getBreakoutRooms({
  success: (response) => {
    const rooms = response.result.rooms;
    rooms.forEach(room => {
      console.log(`Room ID: ${room.boId}, Name: ${room.name}`);
    });
  },
  error: (error) => console.error('Error:', error)
});
```

### Assign Participants

```javascript
// Get unassigned attendees first
ZoomMtg.BreakoutRoom.getUnassignedAttendeeList({
  success: (response) => {
    const unassigned = response.result.unassignedAttendeeList;
    console.log('Unassigned:', unassigned);
  }
});

// Assign user to a room
ZoomMtg.BreakoutRoom.assignUserToBreakoutRoom({
  targetRoomId: 'room-id-here',
  userId: 12345678,
  success: (response) => console.log('Assigned:', response),
  error: (error) => console.error('Error:', error)
});
```

### Move Participants Between Rooms

```javascript
ZoomMtg.BreakoutRoom.moveUserToBreakoutRoom({
  targetRoomId: 'destination-room-id',
  userId: 12345678,
  success: (response) => console.log('Moved:', response),
  error: (error) => console.error('Error:', error)
});
```

### Open Breakout Rooms

```javascript
ZoomMtg.BreakoutRoom.openBreakoutRooms({
  options: {
    isAutoJoinRoom: false,              // Let participants choose
    isBackToMainSessionEnabled: true,   // Allow returning to main
    isTimerEnabled: true,               // Enable countdown
    timerDuration: 1800,                // 30 minutes (seconds)
    needCountDown: true,                // Show countdown
    waitSeconds: 60                     // Wait before auto-join
  },
  success: (response) => console.log('Rooms opened:', response),
  error: (error) => console.error('Error:', error)
});
```

### Close Breakout Rooms

```javascript
ZoomMtg.BreakoutRoom.closeBreakoutRooms({
  success: (response) => console.log('Rooms closed:', response),
  error: (error) => console.error('Error:', error)
});
```

### Broadcast Message

```javascript
ZoomMtg.BreakoutRoom.broadcast({
  message: 'Please return to the main room in 2 minutes',
  success: (response) => console.log('Broadcast sent:', response),
  error: (error) => console.error('Error:', error)
});
```

### Check User Status

```javascript
// Get current user's breakout room
ZoomMtg.BreakoutRoom.getCurrentBreakoutRoom({
  success: (response) => {
    const { roomId, name, attendeeStatus } = response.result;
    console.log(`Current room: ${name}, Status: ${attendeeStatus}`);
  }
});

// attendeeStatus values:
// 1: UNASSIGNED - Not assigned to any room
// 2: ASSIGNED_NOT_JOIN - Assigned but hasn't joined yet
// 3: IN_BO - Currently in breakout room
```

---

## iOS SDK Implementation

### Get Helpers

```objc
#import <MobileRTC/MobileRTC.h>

// Get meeting service
MobileRTCMeetingService *meetingService = [[MobileRTC sharedRTC] getMeetingService];

// Get breakout room creator (for creating rooms)
MobileRTCBOCreator *boCreator = [meetingService getCreatorHelper];

// Get breakout room admin (for managing rooms)
MobileRTCBOAdmin *boAdmin = [meetingService getAdminHelper];
```

### Create Rooms

```objc
// Create 3 breakout rooms
[boCreator createBreakoutRoom:3 completion:^(NSError *error) {
    if (error) {
        NSLog(@"Error: %@", error.localizedDescription);
    } else {
        NSLog(@"Rooms created");
    }
}];

// Create room with specific name
[boCreator createBreakoutRoomWithName:@"Engineering" completion:^(NSError *error) {
    // Handle result
}];
```

### Manage Rooms

```objc
// Open all rooms
[boAdmin openAllRoomsCompletion:^(NSError *error) {
    if (!error) {
        NSLog(@"Rooms opened");
    }
}];

// Assign user to room
[boAdmin assignUser:userId toRoom:roomId completion:^(NSError *error) {
    if (!error) {
        NSLog(@"User assigned");
    }
}];

// Close all rooms
[boAdmin closeAllRoomsCompletion:^(NSError *error) {
    if (!error) {
        NSLog(@"Rooms closed");
    }
}];
```

### Event Handling

```objc
@interface MyDelegate : NSObject <MobileRTCMeetingServiceDelegate>
@end

@implementation MyDelegate

- (void)onMeetingBreakoutRoomStatusChanged:(MobileRTCBreakoutRoomStatus)status {
    switch (status) {
        case MobileRTCBreakoutRoomStatusNotStarted:
            NSLog(@"Breakout rooms not started");
            break;
        case MobileRTCBreakoutRoomStatusStarted:
            NSLog(@"Breakout rooms started");
            break;
        case MobileRTCBreakoutRoomStatusClosed:
            NSLog(@"Breakout rooms closed");
            break;
    }
}

@end
```

---

## Android SDK Implementation

### Get Helpers

```kotlin
import us.zoom.sdk.ZoomSDK

val zoomSDK = ZoomSDK.getInstance()
val meetingService = zoomSDK.meetingService
val boController = meetingService?.inMeetingBreakoutRoomController

// Get creator (for creating rooms)
val creator = boController?.getCreatorHelper()

// Get admin (for managing rooms)
val admin = boController?.getAdminHelper()
```

### Create Rooms

```kotlin
// Create breakout rooms
val error = creator?.createBreakoutRoom(5)  // Create 5 rooms
if (error == SDKError.SDKERR_SUCCESS) {
    Log.d("Breakout", "Rooms created")
}

// Create room with name
creator?.createBreakoutRoomWithName("Engineering")
```

### Manage Rooms

```kotlin
// Open all rooms
admin?.openAllRooms()

// Assign user to room
admin?.assignUser(userId, roomId)

// Move user between rooms
admin?.assignUser(userId, newRoomId)  // Removes from old room

// Broadcast message
admin?.broadcastToAll("Please return in 2 minutes")

// Close all rooms
admin?.closeAllRooms()
```

---

## Windows/macOS SDK Implementation

### Windows (C++)

```cpp
#include "meeting_breakout_rooms_interface.h"

class MyBreakoutRoomsEvent : public IMeetingBreakoutRoomsEvent {
public:
    void OnBreakoutRoomsStartedNotification(const wchar_t* stBID) override {
        // Handle breakout rooms started
        wprintf(L"Breakout rooms started: %s\n", stBID);
    }
};

// Get controller
IMeetingBreakoutRoomsController* pController = 
    pMeetingService->GetBreakoutRoomsController(nullptr);

// Set event handler
pController->SetEvent(new MyBreakoutRoomsEvent());

// Get list of rooms
IList<IBreakoutRoomsInfo*>* pRoomList = pController->GetBreakoutRoomsInfoList();
for (int i = 0; i < pRoomList->GetItemCount(); ++i) {
    IBreakoutRoomsInfo* pRoom = pRoomList->GetItem(i);
    wprintf(L"Room: %s (ID: %s)\n", 
            pRoom->GetBreakoutRoomName(), 
            pRoom->GetBID());
}

// Join a breakout room
pController->JoinBreakoutRoom(L"room-id");

// Leave breakout room
pController->LeaveBreakoutRoom();
```

### macOS (Objective-C)

```objc
#import <ZoomSDK/ZoomSDK.h>

// Get controller
ZoomSDKBreakoutRoomsController *boController = 
    [[ZoomSDK sharedSDK] getMeetingService] getBreakoutRoomsController];

// Join breakout room
[boController requestJoinBreakoutRoom:@"room-id"];

// Leave breakout room
[boController requestLeaveBreakoutRoom];

// Close all rooms (host only)
[boController requestCloseAllBreakoutRooms];
```

---

## Permissions

### Host/Co-Host Restrictions

| Action | Host | Co-Host | Participant |
|--------|------|---------|-------------|
| Create breakout rooms | ✅ | ✅ | ❌ |
| Open breakout rooms | ✅ | ✅ | ❌ |
| Close breakout rooms | ✅ | ✅ | ❌ |
| Assign participants | ✅ | ✅ | ❌ |
| Move participants | ✅ | ❌ | ❌ |
| Broadcast messages | ✅ | ✅ | ❌ |
| Join any room | ✅ | ✅* | ❌ |

*Co-hosts can only join rooms assigned by host.

---

## Limitations

### Capacity Limits

| Account Type | Max Rooms | Max Participants |
|--------------|-----------|------------------|
| Standard | 50 rooms | 500 total |
| Large Meeting Add-on | 100 rooms | 1,000 total |

### Recording Limitations

- **Cloud Recording**: Only records the **main session**
- **Local Recording**: Records only the room the recorder is in
- **Host cannot record** breakout rooms they're not in

### Cannot Auto-Open Pre-Assigned Rooms

**Critical:** There is NO API to auto-open pre-assigned breakout rooms. The host MUST manually open rooms when the meeting starts.

### Session Timeout

If no participant remains in the main session during breakout rooms, the main session may close after timeout. Ensure at least one participant (host or bot) stays in main session.

---

## Best Practices

### 1. Check Support Before Creating

```javascript
ZoomMtg.BreakoutRoom.getBreakoutRoomOptions({
  success: (response) => {
    if (response.result.isSupportBreakoutRoom) {
      // Proceed to create rooms
    }
  }
});
```

### 2. Handle User Status

```javascript
// Check before assigning
ZoomMtg.BreakoutRoom.getUserStatus({
  userId: userId,
  success: (response) => {
    const { attendeeStatus } = response.result;
    if (attendeeStatus === 3) {  // IN_BO
      // User already in a room - move instead of assign
    }
  }
});
```

### 3. Error Handling

```javascript
function handleBreakoutError(error) {
  switch (error.method) {
    case 'createBreakoutRoom':
      if (error.errorMessage.includes('not support')) {
        alert('Breakout rooms not enabled for this meeting');
      }
      break;
    case 'assignUserToBreakoutRoom':
      if (error.errorMessage.includes('not host')) {
        alert('Only host/co-host can assign participants');
      }
      break;
  }
}
```

---

## Video SDK Note

Video SDK does **NOT** have native breakout rooms. Instead, use "Subsessions":

1. Create separate Video SDK sessions
2. Move participants between sessions programmatically
3. Implement your own room management logic

See: https://developers.zoom.us/blog/build-breakout-rooms-for-video-sdk/

---

## Resources

- **Web SDK Docs**: https://developers.zoom.us/docs/meeting-sdk/web/
- **iOS SDK Docs**: https://developers.zoom.us/docs/meeting-sdk/ios/
- **Android SDK Docs**: https://developers.zoom.us/docs/meeting-sdk/android/
- **REST API - Meetings**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#tag/Meetings
- **Developer Forum**: https://devforum.zoom.us/
````

</details>
