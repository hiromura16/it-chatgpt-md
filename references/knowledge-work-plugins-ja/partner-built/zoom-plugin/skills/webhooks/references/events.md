# Webhooks - イベント

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/webhooks/references/events.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/webhooks/references/events.md`

# Webhooks - イベント

Zoomイン・ウェブホークイベントの完全参照

## 概要

Zoomは、会議、ユーザー、録画など、さまざまなアクションでWebhookイベントを送信します。

## 会議イベント

| イベント情報 | 説明 |
|-------|-------------|
| `meeting.created` | 会議作成 |
| `meeting.updated` | 会議更新 |
| `meeting.deleted` | 会議削除 |
| `meeting.started` | 会議開始 |
| `meeting.ended` | 会議終了 |
| `meeting.participant_joined` | 参加参加者 |
| `meeting.participant_left` | 左の参加者 |
| `meeting.sharing_started` | 画面共有開始 |
| `meeting.sharing_ended` | 画面共有終了 |

## 記録イベント

| イベント情報 | 説明 |
|-------|-------------|
| `recording.started` | 録音開始 |
| `recording.stopped` | 録画停止 |
| `recording.paused` | 記録のパユース |
| `recording.resumed` | 記録再開 |
| `recording.completed` | ダウンロードの準備 |
| `recording.trashed` | ゴミ箱に記録が移動 |
| `recording.deleted` | 永久に削除された記録 |

## ユーザイベント

| イベント情報 | 説明 |
|-------|-------------|
| `user.created` | ユーザが作成した |
| `user.updated` | 更新されたユーザー |
| `user.deleted` | 削除されたユーザー |
| `user.activated` | アクティブにされるユーザー |
| `user.deactivated` | ユーザが非アクティブ化 |

## ウェビナーイベント

| イベント情報 | 説明 |
|-------|-------------|
| `webinar.created` | Webinar が作成されました |
| `webinar.updated` | Webinar 更新 |
| `webinar.deleted` | ウェビナー削除 |
| `webinar.started` | ウェビナーがスタート |
| `webinar.ended` | ウェビナー終了 |

## イベントペイロード構造

``````text
{
  "event": "meeting.started",
  "event_ts": 1234567890,
  "payload": {
    "account_id": "account_id",
    "object": {
      "id": "meeting_id",
      "topic": "Meeting Topic",
      "host_id": "host_user_id",
      "start_time": "2024-01-15T10:00:00Z"
    }
  }
}
``````

## 参考資料

- **イベントの参照**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/events/

---

<details>
<summary>原文を開く</summary>

````text
# Webhooks - Events

Complete reference of Zoom webhook events.

## Overview

Zoom sends webhook events for various actions across meetings, users, recordings, and more.

## Meeting Events

| Event | Description |
|-------|-------------|
| `meeting.created` | Meeting created |
| `meeting.updated` | Meeting updated |
| `meeting.deleted` | Meeting deleted |
| `meeting.started` | Meeting started |
| `meeting.ended` | Meeting ended |
| `meeting.participant_joined` | Participant joined |
| `meeting.participant_left` | Participant left |
| `meeting.sharing_started` | Screen share started |
| `meeting.sharing_ended` | Screen share ended |

## Recording Events

| Event | Description |
|-------|-------------|
| `recording.started` | Recording started |
| `recording.stopped` | Recording stopped |
| `recording.paused` | Recording paused |
| `recording.resumed` | Recording resumed |
| `recording.completed` | Recording ready for download |
| `recording.trashed` | Recording moved to trash |
| `recording.deleted` | Recording permanently deleted |

## User Events

| Event | Description |
|-------|-------------|
| `user.created` | User created |
| `user.updated` | User updated |
| `user.deleted` | User deleted |
| `user.activated` | User activated |
| `user.deactivated` | User deactivated |

## Webinar Events

| Event | Description |
|-------|-------------|
| `webinar.created` | Webinar created |
| `webinar.updated` | Webinar updated |
| `webinar.deleted` | Webinar deleted |
| `webinar.started` | Webinar started |
| `webinar.ended` | Webinar ended |

## Event Payload Structure

```json
{
  "event": "meeting.started",
  "event_ts": 1234567890,
  "payload": {
    "account_id": "account_id",
    "object": {
      "id": "meeting_id",
      "topic": "Meeting Topic",
      "host_id": "host_user_id",
      "start_time": "2024-01-15T10:00:00Z"
    }
  }
}
```

## Resources

- **Events reference**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/events/
````

</details>
