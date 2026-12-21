# REST API - Webinars(ウェブナイザー)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/webinars.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/webinars.md`

# REST API - Webinars(ウェブナイザー)

ウェビナー管理エンドポイント。

## 概要

Zoomウェビナーをプログラム的に作成し、管理します。

## エンドポイント

### Webinar の作成

``````text
POST /users/{userId}/webinars
``````

``````text
{
  "topic": "My Webinar",
  "type": 5,
  "start_time": "2024-01-15T10:00:00Z",
  "duration": 60,
  "settings": {
    "host_video": true,
    "panelists_video": true,
    "registration_type": 1
  }
}
``````

### Webinar を入手

``````text
GET /webinars/{webinarId}
``````

### Webinarの更新

``````text
PATCH /webinars/{webinarId}
``````

### Webinar を削除

``````text
DELETE /webinars/{webinarId}
``````

### リスト ウェビナー登録者

``````text
GET /webinars/{webinarId}/registrants
``````

### Registrantを追加

``````text
POST /webinars/{webinarId}/registrants
``````

## ウェビナータイプ

| 種類 | バリュー | 説明 |
|------|-------|-------------|
| ウェビナー | 5 | シングルウェビナー |
| 再発(固定時間なし) | 6 | 再発、予定なし |
| 再帰(固定時間) | 9 | スケジュールで再発 |

## 必要なスコープ

- `webinar:read` - ウェビナーを見る
- `webinar:write` - Create/update/delete ウェビナー

## 参考資料

- **API リファレンス**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#tag/Webinars

---

<details>
<summary>原文を開く</summary>

````text
# REST API - Webinars

Webinar management endpoints.

## Overview

Create and manage Zoom webinars programmatically.

## Endpoints

### Create Webinar

```bash
POST /users/{userId}/webinars
```

```json
{
  "topic": "My Webinar",
  "type": 5,
  "start_time": "2024-01-15T10:00:00Z",
  "duration": 60,
  "settings": {
    "host_video": true,
    "panelists_video": true,
    "registration_type": 1
  }
}
```

### Get Webinar

```bash
GET /webinars/{webinarId}
```

### Update Webinar

```bash
PATCH /webinars/{webinarId}
```

### Delete Webinar

```bash
DELETE /webinars/{webinarId}
```

### List Webinar Registrants

```bash
GET /webinars/{webinarId}/registrants
```

### Add Registrant

```bash
POST /webinars/{webinarId}/registrants
```

## Webinar Types

| Type | Value | Description |
|------|-------|-------------|
| Webinar | 5 | Single webinar |
| Recurring (no fixed time) | 6 | Recurring, no schedule |
| Recurring (fixed time) | 9 | Recurring with schedule |

## Required Scopes

- `webinar:read` - View webinars
- `webinar:write` - Create/update/delete webinars

## Resources

- **API Reference**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#tag/Webinars
````

</details>
