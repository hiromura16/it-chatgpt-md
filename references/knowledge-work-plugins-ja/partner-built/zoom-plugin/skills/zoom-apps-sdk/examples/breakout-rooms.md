# ブレイクアウトルームの統合

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/examples/breakout-rooms.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/examples/breakout-rooms.md`

# ブレイクアウトルームの統合

部屋の外れや部屋の変化を追跡し、部屋全体に状態を同期させる。

## 概要

ミーティングがブレイクアウトルームを使用するとき、各部屋はUUIDのミーティングを受けます。アプリはルーム遷移を処理し、客室間のオプションで同期状態を処理します。

## 基本概念

| プロパティ | 説明 |
|----------|-------------|
| `meetingUUID` | シングルルーム(部屋ごとに異なる) |
| `parentUUID` | オリジナルミーティングUUID(ブレイクアウトルームにて承ります) |
| `onBreakoutRoomChange` | ユーザーが部屋間で移動したときに発生したイベント |

## ルーム変更の検出

``````text
import zoomSdk from '@zoom/appssdk';

await zoomSdk.config({
  capabilities: [
    'getMeetingUUID', 'getMeetingContext',
    'onBreakoutRoomChange'
  ],
  version: '0.16'
});

// ルーム情報の取得
const { meetingUUID } = await zoomSdk.getMeetingUUID();
console.log('Current room UUID:', meetingUUID);

// ルームの変更を聴く
zoomSdk.addEventListener('onBreakoutRoomChange', async (event) => {
  console.log('Room changed:', event);

  // 新規客室 UUID
  const { meetingUUID: newUUID } = await zoomSdk.getMeetingUUID();
  console.log('Now in room:', newUUID);

  // ルーム固有の状態をリニシャライズする
  await loadRoomState(newUUID);
});
``````

## クロスルーム状態の同期

バックエンドを使用して、部屋の向こうに状態を同期させます。 `parentUUID` は、すべてのブレイクアウトルームをメインミーティングにリンクします。

``````text
// フロントエンド: ルームエントリのバックエンドに登録
async function registerRoom() {
  const { meetingUUID } = await zoomSdk.getMeetingUUID();
  const context = await zoomSdk.getMeetingContext();

  await fetch('/api/room/register', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      roomUUID: meetingUUID,
      parentUUID: context.parentUUID || meetingUUID,
      // 中央部屋に括って、部屋を壊す
    })
  });
}

// バックエンド:すべての部屋に州を集計
app.get('/api/meeting/:parentUUID/state', async (req, res) => {
  const rooms = await db.find({ parentUUID: req.params.parentUUID });
  const aggregated = rooms.reduce((acc, room) => {
    // 全客室からの状態をマージ
    return { ...acc, ...room.state };
  }, {});
  res.json(aggregated);
});
``````

## REST API によるブレイクアウトルームの管理

Zoom REST API を使用して、バックエンドからブレイクアウトルームを作成および管理します。

``````text
// ブレイクアウトルームを作成する(send:writeスコープが必要)
const response = await axios.post(
  `https://api.zoom.us/v2/meetings/${meetingId}/batch_registrants`,
  {
    rooms: [
      { name: 'Room 1', participants: ['user1@example.com'] },
      { name: 'Room 2', participants: ['user2@example.com'] }
    ]
  },
  { headers: { 'Authorization': `Bearer ${accessToken}` } }
);
``````

## パターン: ルームスペクフィック対グローバル状態

``````text
const { meetingUUID } = await zoomSdk.getMeetingUUID();
const context = await zoomSdk.getMeetingContext();
const parentUUID = context.parentUUID || meetingUUID;

// ルーム固有の状態(例えば、部屋のディスカッションノート)
const roomState = await loadState(`room:${meetingUUID}`);

// グローバル状態(例えば、すべての部屋で見られる議題を満たす)
const globalState = await loadState(`meeting:${parentUUID}`);
``````

## 参考資料

- **ブレイクアウトルーム docs**: https://developers.zoom.us/docs/zoom-apps/guides/breakout-rooms/

---

<details>
<summary>原文を開く</summary>

````text
# Breakout Room Integration

Detect breakout rooms, track room changes, and sync state across rooms.

## Overview

When a meeting uses breakout rooms, each room gets its own meeting UUID. Your app needs to handle room transitions and optionally sync state between rooms.

## Key Concepts

| Property | Description |
|----------|-------------|
| `meetingUUID` | Unique per room (changes when moving to breakout) |
| `parentUUID` | Original meeting UUID (available in breakout rooms) |
| `onBreakoutRoomChange` | Event fired when user moves between rooms |

## Detecting Room Changes

```javascript
import zoomSdk from '@zoom/appssdk';

await zoomSdk.config({
  capabilities: [
    'getMeetingUUID', 'getMeetingContext',
    'onBreakoutRoomChange'
  ],
  version: '0.16'
});

// Get current room info
const { meetingUUID } = await zoomSdk.getMeetingUUID();
console.log('Current room UUID:', meetingUUID);

// Listen for room changes
zoomSdk.addEventListener('onBreakoutRoomChange', async (event) => {
  console.log('Room changed:', event);

  // Get new room UUID
  const { meetingUUID: newUUID } = await zoomSdk.getMeetingUUID();
  console.log('Now in room:', newUUID);

  // Re-initialize room-specific state
  await loadRoomState(newUUID);
});
```

## Cross-Room State Sync

Use your backend to sync state across rooms. The `parentUUID` links all breakout rooms to the main meeting.

```javascript
// Frontend: Register with backend on room entry
async function registerRoom() {
  const { meetingUUID } = await zoomSdk.getMeetingUUID();
  const context = await zoomSdk.getMeetingContext();

  await fetch('/api/room/register', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      roomUUID: meetingUUID,
      parentUUID: context.parentUUID || meetingUUID,
      // parentUUID is null in main room, set in breakout rooms
    })
  });
}

// Backend: Aggregate state across all rooms
app.get('/api/meeting/:parentUUID/state', async (req, res) => {
  const rooms = await db.find({ parentUUID: req.params.parentUUID });
  const aggregated = rooms.reduce((acc, room) => {
    // Merge state from all rooms
    return { ...acc, ...room.state };
  }, {});
  res.json(aggregated);
});
```

## Managing Breakout Rooms via REST API

Create and manage breakout rooms from your backend using the Zoom REST API:

```javascript
// Create breakout rooms (requires meeting:write scope)
const response = await axios.post(
  `https://api.zoom.us/v2/meetings/${meetingId}/batch_registrants`,
  {
    rooms: [
      { name: 'Room 1', participants: ['user1@example.com'] },
      { name: 'Room 2', participants: ['user2@example.com'] }
    ]
  },
  { headers: { 'Authorization': `Bearer ${accessToken}` } }
);
```

## Pattern: Room-Specific vs Global State

```javascript
const { meetingUUID } = await zoomSdk.getMeetingUUID();
const context = await zoomSdk.getMeetingContext();
const parentUUID = context.parentUUID || meetingUUID;

// Room-specific state (e.g., room discussion notes)
const roomState = await loadState(`room:${meetingUUID}`);

// Global state (e.g., meeting agenda visible in all rooms)
const globalState = await loadState(`meeting:${parentUUID}`);
```

## Resources

- **Breakout rooms docs**: https://developers.zoom.us/docs/zoom-apps/guides/breakout-rooms/
````

</details>
