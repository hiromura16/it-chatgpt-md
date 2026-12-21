# REST API - レポート

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/reports.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/reports.md`

# REST API - レポート

利用レポートと分析エンドポイント。

## 概要

会議の統計情報、利用レポート、分析データへのアクセス

## エンドポイント

### 日刊新聞

``````text
GET /report/daily
``````

クエリパラメータ:
- `year` - 年(必須)
- `month` - 月 (必須)

### 会議参加者レポート

``````text
GET /report/meetings/{meetingId}/participants
``````

### 会議詳細レポート

``````text
GET /report/meetings/{meetingId}
``````

### ウェビナー参加者レポート

``````text
GET /report/webinars/{webinarId}/participants
``````

### アクティブ/非アクティブホストレポート

``````text
GET /report/users
``````

## 応答データ

### 毎日の使用法

``````text
{
  "dates": [
    {
      "date": "2024-01-15",
      "new_users": 5,
      "meetings": 25,
      "participants": 150,
      "meeting_minutes": 3600
    }
  ]
}
``````

### 会議参加者

``````text
{
  "participants": [
    {
      "id": "user_id",
      "name": "User Name",
      "user_email": "user@example.com",
      "join_time": "2024-01-15T10:00:00Z",
      "leave_time": "2024-01-15T11:00:00Z",
      "duration": 3600
    }
  ]
}
``````

## 必要なスコープ

- `report:read` - レポートを見る

## 参考資料

- **API リファレンス**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#tag/Reports

---

<details>
<summary>原文を開く</summary>

````text
# REST API - Reports

Usage reports and analytics endpoints.

## Overview

Access meeting statistics, usage reports, and analytics data.

## Endpoints

### Daily Usage Report

```bash
GET /report/daily
```

Query parameters:
- `year` - Year (required)
- `month` - Month (required)

### Meeting Participants Report

```bash
GET /report/meetings/{meetingId}/participants
```

### Meeting Details Report

```bash
GET /report/meetings/{meetingId}
```

### Webinar Participants Report

```bash
GET /report/webinars/{webinarId}/participants
```

### Active/Inactive Host Report

```bash
GET /report/users
```

## Response Data

### Daily Usage

```json
{
  "dates": [
    {
      "date": "2024-01-15",
      "new_users": 5,
      "meetings": 25,
      "participants": 150,
      "meeting_minutes": 3600
    }
  ]
}
```

### Meeting Participants

```json
{
  "participants": [
    {
      "id": "user_id",
      "name": "User Name",
      "user_email": "user@example.com",
      "join_time": "2024-01-15T10:00:00Z",
      "leave_time": "2024-01-15T11:00:00Z",
      "duration": 3600
    }
  ]
}
```

## Required Scopes

- `report:read` - View reports

## Resources

- **API Reference**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#tag/Reports
````

</details>
