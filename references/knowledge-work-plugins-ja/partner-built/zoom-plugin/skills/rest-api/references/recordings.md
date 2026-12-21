# REST API - 録画

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/recordings.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/recordings.md`

# REST API - 録画

クラウド録画管理エンドポイント。

## 概要

Zoomクラウド録画へのアクセスと管理

## エンドポイント

### リスト ユーザー録画

``````text
GET /users/{userId}/recordings
``````

クエリパラメータ:
- `from` - 開始日(YYY-MM-DD)
- `to` - 終了日(YYY-MM-DD)

### ミーティング録画を取得する

``````text
GET /meetings/{meetingId}/recordings
``````

### 記録削除

``````text
DELETE /meetings/{meetingId}/recordings
``````

### シングル録画ファイルを削除します。

``````text
DELETE /meetings/{meetingId}/recordings/{recordingId}
``````

## 記録ファイル

レスポンスには複数のファイルタイプが含まれます。

| 種類 | 説明 |
|------|-------------|
| `shared_screen_with_speaker_view` | スクリーンシェア+スピーカー |
| `shared_screen_with_gallery_view` | 画面共有+ギャラリー |
| `active_speaker` | スピーカービューのみ |
| `gallery_view` | 画廊のみ |
| `audio_only` | 音声ファイル(M4A) |
| `chat_file` | チャットのトランスクリプト |
| `timeline` | 会議のタイムライン |
| `audio_transcript` | VTT トランスクリプト |

## 録画をダウンロード

``````text
# 録画ファイルからURLをダウンロード
GET {download_url}?access_token={token}
``````

**注意:** URL のダウンロードには認証が必要です。

## 必要なスコープ

- `recording:read` - 録画の表示/ダウンロード
- `recording:write` - 録音の削除

## 参考資料

- **API リファレンス**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#tag/Cloud-Recording

---

<details>
<summary>原文を開く</summary>

````text
# REST API - Recordings

Cloud recording management endpoints.

## Overview

Access and manage Zoom cloud recordings.

## Endpoints

### List User Recordings

```bash
GET /users/{userId}/recordings
```

Query parameters:
- `from` - Start date (YYYY-MM-DD)
- `to` - End date (YYYY-MM-DD)

### Get Meeting Recordings

```bash
GET /meetings/{meetingId}/recordings
```

### Delete Recordings

```bash
DELETE /meetings/{meetingId}/recordings
```

### Delete Single Recording File

```bash
DELETE /meetings/{meetingId}/recordings/{recordingId}
```

## Recording Files

Response includes multiple file types:

| Type | Description |
|------|-------------|
| `shared_screen_with_speaker_view` | Screen share + speaker |
| `shared_screen_with_gallery_view` | Screen share + gallery |
| `active_speaker` | Speaker view only |
| `gallery_view` | Gallery view only |
| `audio_only` | Audio file (M4A) |
| `chat_file` | Chat transcript |
| `timeline` | Meeting timeline |
| `audio_transcript` | VTT transcript |

## Download Recordings

```bash
# Get download URL from recording files
GET {download_url}?access_token={token}
```

**Note:** Download URLs require authentication.

## Required Scopes

- `recording:read` - View/download recordings
- `recording:write` - Delete recordings

## Resources

- **API Reference**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#tag/Cloud-Recording
````

</details>
