# ZoomビデオSDK API

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/video-sdk-api.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/video-sdk-api.md`

# ZoomビデオSDK API

Video SDK の正規エンドポイント在庫。このファイルは、この製品領域の 公式の Zoom API Hub OpenAPI ドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/video-sdk/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 38 |
| パステンプレート | 28 |
| 投稿ナビゲーション | 4 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| ビアスストレージ | 6 |
| クラウド録画 | 6 |
| セッション | 21 |
| ビデオSDKレポート | 5 |

## タグによるエンドポイント

### ビアスストレージ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| PATCH | `/videosdk/settings/storage` | 独自のストレージ設定をアップデート | `byosStorageSwitchPatch` |
| GET | `/videosdk/settings/storage/location` | リストの保存場所 | `byosStorageGet` |
| POST | `/videosdk/settings/storage/location` | 保存場所の追加 | `byosStoragePost` |
| DELETE | `/videosdk/settings/storage/location/{storageLocationId}` | 保存場所の詳細情報を削除します。 | `byosStorageDetailDelete` |
| GET | `/videosdk/settings/storage/location/{storageLocationId}` | 貯蔵の場所の細部 | `byosStorageDetailGet` |
| PATCH | `/videosdk/settings/storage/location/{storageLocationId}` | ストレージの場所の詳細情報を変更する | `byosStorageDetailPatch` |

### クラウド録画

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/videosdk/recordings` | 口座の記録を一覧表示 | `recordingsList` |
| DELETE | `/videosdk/sessions/{sessionId}/recordings` | セッションの録画を削除 | `recordingDelete` |
| GET | `/videosdk/sessions/{sessionId}/recordings` | リストセッションの録画 | `recordingGet` |
| PUT | `/videosdk/sessions/{sessionId}/recordings/status` | セッションの録画を回復する | `recordingStatusUpdate` |
| DELETE | `/videosdk/sessions/{sessionId}/recordings/{recordingId}` | セッションの録画ファイルを削除します。 | `recordingDeleteOne` |
| PUT | `/videosdk/sessions/{sessionId}/recordings/{recordingId}/status` | 単一の録音を回復する | `recordingStatusUpdateOne` |

### セッション

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/videosdk/sessions` | リストセッション | `sessions` |
| POST | `/videosdk/sessions` | セッションを作成する | `Createasession` |
| DELETE | `/videosdk/sessions/{sessionId}` | セッションを削除 | `sessionDelete` |
| GET | `/videosdk/sessions/{sessionId}` | セッションの詳細を取得する | `sessionDetail` |
| PATCH | `/videosdk/sessions/{sessionId}/events` | セッションイベントのコントロールを使用する | `inSessionEventsControl` |
| GET | `/videosdk/sessions/{sessionId}/livestream` | セッションライブストリームの詳細を取得する | `getLiveStreamDetails` |
| PATCH | `/videosdk/sessions/{sessionId}/livestream` | セッションライブストリームを更新する | `sessionLiveStreamUpdate` |
| PATCH | `/videosdk/sessions/{sessionId}/livestream/status` | セッションのライブストリームステータスを更新 | `sessionLiveStreamStatusUpdate` |
| PATCH | `/videosdk/sessions/{sessionId}/rtms_app/status` | リアルタイムメディアストリーム(RTMS)アプリのステータスを更新 | `updateSessionRtmsAppStatus` |
| POST | `/videosdk/sessions/{sessionId}/sip_dialing` | パスコードでセッションSIP URIを取得する | `GetASessionSIPURIWithPasscode` |
| PUT | `/videosdk/sessions/{sessionId}/status` | セッションステータスの更新 | `sessionStatus` |
| GET | `/videosdk/sessions/{sessionId}/stream_ingestions` | リストセッションのストリーミングの摂取 | `Listsessionstreamingingestions` |
| GET | `/videosdk/sessions/{sessionId}/users` | セッションユーザーをリストする | `sessionUsers` |
| GET | `/videosdk/sessions/{sessionId}/users/qos` | セッションユーザーをリストする QoS | `sessionUsersQOS` |
| GET | `/videosdk/sessions/{sessionId}/users/sharing` | 共有/録画の詳細を取得する | `sessionParticipantShare` |
| GET | `/videosdk/sessions/{sessionId}/users/{userId}/qos` | セッションユーザーQoSを取得する | `sessionUserQOS` |
| GET | `/videosdk/stream_ingestions` | リストストリームの摂取 | `Liststreamingestions` |
| POST | `/videosdk/stream_ingestions` | ストリームの摂取量を作成する | `Createastreamingestion` |
| DELETE | `/videosdk/stream_ingestions/{streamId}` | ストリームの摂取量を削除します。 | `Deleteastreamingestion` |
| GET | `/videosdk/stream_ingestions/{streamId}` | ストリームの摂取量を取得する | `Getastreamingestion` |
| PATCH | `/videosdk/stream_ingestions/{streamId}` | ストリームの摂取量を更新する | `Updateastreamingestion` |

### ビデオSDKレポート

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/videosdk/report/cloud_recording` | クラウド録画利用レポートを入手 | `vsdkReportCloudRecording` |
| GET | `/videosdk/report/daily` | 日常の使い方レポートを入手 | `vsdkReportDaily` |
| GET | `/videosdk/report/operationlogs` | 運用ログレポートを入手 | `vsdkReportOperationLogs` |
| GET | `/videosdk/report/telephone` | 電話レポートを入手 | `vsdkReportTelephone` |
| GET | `/videosdk/report/webhook_logs` | Webhook ログを取得する | `getWebhookLogs` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Video SDK API

Authoritative endpoint inventory for Video SDK. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/video-sdk/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 38 |
| Path templates | 28 |
| Tags | 4 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Byos Storage | 6 |
| Cloud Recording | 6 |
| Sessions | 21 |
| Video SDK Reports | 5 |

## Endpoints by Tag

### Byos Storage

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| PATCH | `/videosdk/settings/storage` | Update Bring Your Own Storage settings | `byosStorageSwitchPatch` |
| GET | `/videosdk/settings/storage/location` | List storage location | `byosStorageGet` |
| POST | `/videosdk/settings/storage/location` | Add storage location | `byosStoragePost` |
| DELETE | `/videosdk/settings/storage/location/{storageLocationId}` | Delete storage location detail | `byosStorageDetailDelete` |
| GET | `/videosdk/settings/storage/location/{storageLocationId}` | Storage location detail | `byosStorageDetailGet` |
| PATCH | `/videosdk/settings/storage/location/{storageLocationId}` | Change storage location detail | `byosStorageDetailPatch` |

### Cloud Recording

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/videosdk/recordings` | List recordings of an account | `recordingsList` |
| DELETE | `/videosdk/sessions/{sessionId}/recordings` | Delete session's recordings | `recordingDelete` |
| GET | `/videosdk/sessions/{sessionId}/recordings` | List session's recordings | `recordingGet` |
| PUT | `/videosdk/sessions/{sessionId}/recordings/status` | Recover session's recordings | `recordingStatusUpdate` |
| DELETE | `/videosdk/sessions/{sessionId}/recordings/{recordingId}` | Delete session's recording file | `recordingDeleteOne` |
| PUT | `/videosdk/sessions/{sessionId}/recordings/{recordingId}/status` | Recover a single recording | `recordingStatusUpdateOne` |

### Sessions

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/videosdk/sessions` | List sessions | `sessions` |
| POST | `/videosdk/sessions` | Create a session | `Createasession` |
| DELETE | `/videosdk/sessions/{sessionId}` | Delete a session | `sessionDelete` |
| GET | `/videosdk/sessions/{sessionId}` | Get session details | `sessionDetail` |
| PATCH | `/videosdk/sessions/{sessionId}/events` | Use in-session events controls | `inSessionEventsControl` |
| GET | `/videosdk/sessions/{sessionId}/livestream` | Get session live stream details | `getLiveStreamDetails` |
| PATCH | `/videosdk/sessions/{sessionId}/livestream` | Update a session live stream | `sessionLiveStreamUpdate` |
| PATCH | `/videosdk/sessions/{sessionId}/livestream/status` | Update session livestream status | `sessionLiveStreamStatusUpdate` |
| PATCH | `/videosdk/sessions/{sessionId}/rtms_app/status` | Update Realtime Media Streams (RTMS) app status | `updateSessionRtmsAppStatus` |
| POST | `/videosdk/sessions/{sessionId}/sip_dialing` | Get a session SIP URI with passcode | `GetASessionSIPURIWithPasscode` |
| PUT | `/videosdk/sessions/{sessionId}/status` | Update session status | `sessionStatus` |
| GET | `/videosdk/sessions/{sessionId}/stream_ingestions` | List session streaming ingestions | `Listsessionstreamingingestions` |
| GET | `/videosdk/sessions/{sessionId}/users` | List session users | `sessionUsers` |
| GET | `/videosdk/sessions/{sessionId}/users/qos` | List session users QoS | `sessionUsersQOS` |
| GET | `/videosdk/sessions/{sessionId}/users/sharing` | Get sharing/recording details | `sessionParticipantShare` |
| GET | `/videosdk/sessions/{sessionId}/users/{userId}/qos` | Get session user QoS | `sessionUserQOS` |
| GET | `/videosdk/stream_ingestions` | List stream ingestions | `Liststreamingestions` |
| POST | `/videosdk/stream_ingestions` | Create a stream ingestion | `Createastreamingestion` |
| DELETE | `/videosdk/stream_ingestions/{streamId}` | Delete a stream ingestion | `Deleteastreamingestion` |
| GET | `/videosdk/stream_ingestions/{streamId}` | Get a stream ingestion | `Getastreamingestion` |
| PATCH | `/videosdk/stream_ingestions/{streamId}` | Update a stream ingestion | `Updateastreamingestion` |

### Video SDK Reports

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/videosdk/report/cloud_recording` | Get cloud recording usage report | `vsdkReportCloudRecording` |
| GET | `/videosdk/report/daily` | Get daily usage report | `vsdkReportDaily` |
| GET | `/videosdk/report/operationlogs` | Get operation logs report | `vsdkReportOperationLogs` |
| GET | `/videosdk/report/telephone` | Get telephone report | `vsdkReportTelephone` |
| GET | `/videosdk/report/webhook_logs` | Get webhook logs | `getWebhookLogs` |
````

</details>
