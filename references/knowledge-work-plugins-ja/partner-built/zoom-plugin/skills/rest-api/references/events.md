# Zoomイベント API

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/events.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/events.md`

# Zoomイベント API

イベントの正規エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/events/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 90 |
| パステンプレート | 52 |
| 投稿ナビゲーション | 17 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| 参加者の行動 | 4 |
| 共同編集者 | 2 |
| 電子メール | 2 |
| イベントアクセス | 5 |
| イベント情報 | 6 |
| 出展者 | 6 |
| ファイルのファイル | 3 |
| ハブ | 5 |
| 参加登録者 | 2 |
| レポート | 7 |
| セッション | 15 |
| スピーカー | 5 |
| チケットの種類 | 8 |
| チケット | 5 |
| ビデオオンデマンド | 9 |
| ビデオオンデマンド登録 | 4 |
| 映像 | 2 |

## タグによるエンドポイント

### 参加者の行動

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/attendee_action` | リストイベント参加者アクション | `ListEventAttendeeActions` |
| PATCH | `/zoom_events/events/{eventId}/attendee_action` | イベント参加者のアクションを更新する | `UpdateEventAttendeeActions` |
| GET | `/zoom_events/events/{eventId}/sessions/{sessionId}/attendee_action` | セッションの参加者アクションをリスト | `ListSessionAttendeeActions` |
| PATCH | `/zoom_events/events/{eventId}/sessions/{sessionId}/attendee_action` | セッション参加者のアクションを更新する | `UpdateSessionAttendeeActions` |

### 共同編集者

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/coeditors` | リスト編集者 | `getCoEditors` |
| PATCH | `/zoom_events/events/{eventId}/coeditors` | イベントの共同編集者の追加または削除 | `coeditoractions` |

### 電子メール

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/email_types` | イベントメールの種類をリストする | `listEmailTypes` |
| GET | `/zoom_events/events/{eventId}/email_types/{emailTypeId}/send_status` | リスト イベントのメール送信ステータス | `listEmailSentStatuses` |

### イベントアクセス

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/access_links` | イベントアクセスリンク一覧 | `getEventAccessLinks` |
| POST | `/zoom_events/events/{eventId}/access_links` | イベントアクセスリンクを作成する | `createEventAccessLink` |
| DELETE | `/zoom_events/events/{eventId}/access_links/{accessLinkId}` | イベントアクセスリンクの削除 | `deleteEventAccessLink` |
| GET | `/zoom_events/events/{eventId}/access_links/{accessLinkId}` | イベントアクセスリンク | `GetEventAccessLink` |
| PATCH | `/zoom_events/events/{eventId}/access_links/{accessLinkId}` | イベントアクセスの更新 | `updateEventAccess` |

### イベント情報

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events` | リストイベント | `getEvents` |
| POST | `/zoom_events/events` | イベントの作成 | `createEvent` |
| DELETE | `/zoom_events/events/{eventId}` | イベントの削除 | `deleteEvent` |
| GET | `/zoom_events/events/{eventId}` | イベントをゲット | `getEventInfo` |
| PATCH | `/zoom_events/events/{eventId}` | イベントの更新 | `updateEvent` |
| POST | `/zoom_events/events/{eventId}/event_actions` | イベントのアクション | `EventActions` |

### 出展者

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/exhibitors` | 出展者リスト | `getExhibitors` |
| POST | `/zoom_events/events/{eventId}/exhibitors` | 出展者の作成 | `createExhibitor` |
| DELETE | `/zoom_events/events/{eventId}/exhibitors/{exhibitorId}` | 出展者削除 | `deleteExhibitor` |
| GET | `/zoom_events/events/{eventId}/exhibitors/{exhibitorId}` | 出展者をゲット | `getExhibitorInfo` |
| PATCH | `/zoom_events/events/{eventId}/exhibitors/{exhibitorId}` | イベント出展者情報 | `updateExhibitor` |
| GET | `/zoom_events/events/{eventId}/sponsor_tiers` | スポンサーの入札 | `ListSponsorTiers` |

### ファイルのファイル

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/zoom_events/files` | イベントファイルをアップロードする | `uploadEventFile` |
| POST | `/zoom_events/files/multipart` | イベントのマルチパートファイルをアップロードする | `uploadMultipartEventFile` |
| POST | `/zoom_events/files/multipart/upload` | 複数パートのファイルのアップロードを初期化し、完了 | `initiateAndCompleteAEventMultipartUpload.` |

### ハブ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/hubs` | リストハブ | `getHubList` |
| GET | `/zoom_events/hubs/{hubId}/hosts` | リストハブホスト | `gethubhostList` |
| POST | `/zoom_events/hubs/{hubId}/hosts` | ハブホストを新規作成 | `createHubHost` |
| DELETE | `/zoom_events/hubs/{hubId}/hosts/{hostUserId}` | ハブホストを削除します | `deleteHubHost` |
| GET | `/zoom_events/hubs/{hubId}/videos` | ハブ動画をリスト | `ListHubVideos` |

### 参加登録者

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/registrants` | リスト登録者 | `getRegistrants` |
| GET | `/zoom_events/events/{eventId}/sessions/{sessionId}/attendees` | セッション参加者リスト | `getSessionAttendeeList` |

### レポート

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/reports/chat_transcripts` | チャットのトランスクリプトレポートを入手する | `ChatTranscriptsReport` |
| GET | `/zoom_events/events/{eventId}/reports/custom_reports/{customReportId}` | カスタムレポートを入手 | `getCustomEventReport` |
| GET | `/zoom_events/events/{eventId}/reports/event_attendance` | イベント出席(ライブまたはロビー)レポートを入手 | `EventAttendanceReport` |
| GET | `/zoom_events/events/{eventId}/reports/sessions/{sessionId}/attendance` | セッション出席レポートを入手 | `SessionAttendanceReport` |
| GET | `/zoom_events/events/{eventId}/reports/survey` | イベント調査レポートを入手 | `EventSurveyReportApi` |
| GET | `/zoom_events/events/{eventId}/reports/ticket_registration` | イベント登録レポートを入手 | `EventRegistrationsReport` |
| GET | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/reports/registrations` | VODチャンネル登録レポートを入手 | `VodChannelReigistration` |

### セッション

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/sessions` | リストセッション | `getEventSessionList` |
| POST | `/zoom_events/events/{eventId}/sessions` | セッションを作成する | `createEventSession` |
| DELETE | `/zoom_events/events/{eventId}/sessions/{sessionId}` | セッションを削除 | `deleteEventSession` |
| GET | `/zoom_events/events/{eventId}/sessions/{sessionId}` | セッション情報の取得 | `getEventSessionInfo` |
| PATCH | `/zoom_events/events/{eventId}/sessions/{sessionId}` | セッションを更新する | `updateEventSession` |
| GET | `/zoom_events/events/{eventId}/sessions/{sessionId}/interpreters` | セッション通訳者リスト | `getSessionInterpreterList` |
| PUT | `/zoom_events/events/{eventId}/sessions/{sessionId}/interpreters` | セッション通訳者を作成または更新する | `updateSessionInterpreters` |
| GET | `/zoom_events/events/{eventId}/sessions/{sessionId}/join_token` | イベントIDとセッションIDでチケットセッションに参加 | `getSessionJoinToken` |
| GET | `/zoom_events/events/{eventId}/sessions/{sessionId}/livestream` | セッションのライブストリーム構成を取得する | `getSessionLivestreamConfiguration` |
| PATCH | `/zoom_events/events/{eventId}/sessions/{sessionId}/livestream` | セッションのライブストリーム構成を更新する | `UpdateSessionLivestreamConfiguration` |
| GET | `/zoom_events/events/{eventId}/sessions/{sessionId}/polls` | リストセッションの投票 | `getSessionPolls` |
| PUT | `/zoom_events/events/{eventId}/sessions/{sessionId}/polls` | セッションの投票を作成または更新する | `updateSessionPolls` |
| DELETE | `/zoom_events/events/{eventId}/sessions/{sessionId}/reservations` | セッション予約の削除 | `DeleteSessionReservations` |
| GET | `/zoom_events/events/{eventId}/sessions/{sessionId}/reservations` | リストセッション予約 | `ListSessionReservations` |
| POST | `/zoom_events/events/{eventId}/sessions/{sessionId}/reservations` | セッション予約の追加 | `AddSessionReservations` |

### スピーカー

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/speakers` | リストスピーカー | `getSpeakers` |
| POST | `/zoom_events/events/{eventId}/speakers` | スピーカーを作成する | `createSpeaker` |
| DELETE | `/zoom_events/events/{eventId}/speakers/{speakerId}` | スピーカーの削除 | `deleteSpeaker` |
| GET | `/zoom_events/events/{eventId}/speakers/{speakerId}` | スピーカーを入手 | `getSpeaker` |
| PATCH | `/zoom_events/events/{eventId}/speakers/{speakerId}` | スピーカーの更新 | `updateSpeaker` |

### チケットの種類

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/questions` | イベントの登録質問をリスト | `getRegistrationQuestionsForEvent` |
| PUT | `/zoom_events/events/{eventId}/questions` | イベントの登録質問の更新 | `updateRegistrationQuestionsForEvent` |
| GET | `/zoom_events/events/{eventId}/ticket_types` | チケットの種類 | `getEventTicketTypes` |
| POST | `/zoom_events/events/{eventId}/ticket_types` | イベントチケットタイプを作成する | `createTicketType` |
| DELETE | `/zoom_events/events/{eventId}/ticket_types/{ticketTypeId}` | チケットタイプを削除します。 | `deleteEventTicketType` |
| PATCH | `/zoom_events/events/{eventId}/ticket_types/{ticketTypeId}` | イベントのチケットタイプを更新 | `updateTicketType` |
| GET | `/zoom_events/events/{eventId}/ticket_types/{ticketTypeId}/questions` | チケットタイプにご登録いただく際の質問 | `getRegistrationQuestionsForTicketType` |
| PUT | `/zoom_events/events/{eventId}/ticket_types/{ticketTypeId}/questions` | チケットタイプ登録質問の更新 | `updateRegistrationQuestionsForTicketType` |

### チケット

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/tickets` | チケット一覧 | `getTickets` |
| POST | `/zoom_events/events/{eventId}/tickets` | チケットの作成 | `createTickets` |
| DELETE | `/zoom_events/events/{eventId}/tickets/{ticketId}` | チケットの削除 | `deleteTicket` |
| GET | `/zoom_events/events/{eventId}/tickets/{ticketId}` | チケットをゲット | `getTicketDetails` |
| PATCH | `/zoom_events/events/{eventId}/tickets/{ticketId}` | チケットの更新 | `Updateticket` |

### ビデオオンデマンド

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/hubs/{hubId}/vod_channels` | チャンネルリスト | `getVODChannels` |
| POST | `/zoom_events/hubs/{hubId}/vod_channels` | VODチャンネルを作成する | `createVodChannel` |
| DELETE | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}` | VODチャンネルを削除します。 | `DeleteVODChannel` |
| GET | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}` | VODチャンネルで、VODチャンネルを視聴 | `getVODChannelDetail` |
| PATCH | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}` | 更新 VOD チャンネル | `UpdateVideoChannel` |
| POST | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/actions` | VOD チャンネルアクション | `vodChannelActions` |
| GET | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/videos` | チャンネル動画一覧 VOD | `ListVODChannelVideos` |
| POST | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/videos` | VODチャンネル動画を追加 | `AddVODChannelVideos` |
| DELETE | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/videos/{videoId}` | VODチャンネル動画を削除します。 | `DeleteVODChannelVideo` |

### ビデオオンデマンド登録

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/registration_questions` | VOD登録の質問をゲット | `getRegistrationQuestionsForVODChannel` |
| PUT | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/registration_questions` | 更新 VOD チャンネル登録質問 | `updateRegistrationQuestionsForVODchannel` |
| GET | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/registrations` | リストVOD登録 | `ListVODRegistration` |
| POST | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/registrations` | VODチャンネル登録 | `VODTicketRegistration` |

### 映像

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/videos/{videoId}/metadata` | 特定のビデオのメタデータを取得する | `getVideoMetadata` |
| PATCH | `/zoom_events/videos/{videoId}/metadata` | 特定のビデオのメタデータを更新します。 | `updateVideoMetadata` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Events API

Authoritative endpoint inventory for Events. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/events/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 90 |
| Path templates | 52 |
| Tags | 17 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Attendee Actions | 4 |
| Co Editors | 2 |
| Emails | 2 |
| Event Access | 5 |
| Events | 6 |
| Exhibitors | 6 |
| Files | 3 |
| Hubs | 5 |
| Registrants | 2 |
| Reports | 7 |
| Sessions | 15 |
| Speakers | 5 |
| Ticket Types | 8 |
| Tickets | 5 |
| Video On-Demand | 9 |
| Video On-Demand Registrations | 4 |
| Videos | 2 |

## Endpoints by Tag

### Attendee Actions

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/attendee_action` | List event attendee actions | `ListEventAttendeeActions` |
| PATCH | `/zoom_events/events/{eventId}/attendee_action` | Update event attendee actions | `UpdateEventAttendeeActions` |
| GET | `/zoom_events/events/{eventId}/sessions/{sessionId}/attendee_action` | List session attendee actions | `ListSessionAttendeeActions` |
| PATCH | `/zoom_events/events/{eventId}/sessions/{sessionId}/attendee_action` | Update session attendee actions | `UpdateSessionAttendeeActions` |

### Co Editors

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/coeditors` | List coeditors | `getCoEditors` |
| PATCH | `/zoom_events/events/{eventId}/coeditors` | Add or remove event co-editors | `coeditoractions` |

### Emails

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/email_types` | List event email types | `listEmailTypes` |
| GET | `/zoom_events/events/{eventId}/email_types/{emailTypeId}/send_status` | List event emails sent status | `listEmailSentStatuses` |

### Event Access

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/access_links` | List event access links | `getEventAccessLinks` |
| POST | `/zoom_events/events/{eventId}/access_links` | Create event access link | `createEventAccessLink` |
| DELETE | `/zoom_events/events/{eventId}/access_links/{accessLinkId}` | Delete event access link | `deleteEventAccessLink` |
| GET | `/zoom_events/events/{eventId}/access_links/{accessLinkId}` | Get event access link | `GetEventAccessLink` |
| PATCH | `/zoom_events/events/{eventId}/access_links/{accessLinkId}` | Update event access | `updateEventAccess` |

### Events

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events` | List events | `getEvents` |
| POST | `/zoom_events/events` | Create an event | `createEvent` |
| DELETE | `/zoom_events/events/{eventId}` | Delete an event | `deleteEvent` |
| GET | `/zoom_events/events/{eventId}` | Get an event | `getEventInfo` |
| PATCH | `/zoom_events/events/{eventId}` | Update an event | `updateEvent` |
| POST | `/zoom_events/events/{eventId}/event_actions` | Event actions | `EventActions` |

### Exhibitors

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/exhibitors` | List exhibitors | `getExhibitors` |
| POST | `/zoom_events/events/{eventId}/exhibitors` | Create an exhibitor | `createExhibitor` |
| DELETE | `/zoom_events/events/{eventId}/exhibitors/{exhibitorId}` | Delete an exhibitor | `deleteExhibitor` |
| GET | `/zoom_events/events/{eventId}/exhibitors/{exhibitorId}` | Get an exhibitor | `getExhibitorInfo` |
| PATCH | `/zoom_events/events/{eventId}/exhibitors/{exhibitorId}` | Update exhibitor for an event | `updateExhibitor` |
| GET | `/zoom_events/events/{eventId}/sponsor_tiers` | List sponsor tiers | `ListSponsorTiers` |

### Files

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/zoom_events/files` | Upload events file | `uploadEventFile` |
| POST | `/zoom_events/files/multipart` | Upload events multipart files | `uploadMultipartEventFile` |
| POST | `/zoom_events/files/multipart/upload` | Initiate and complete the multipart file upload | `initiateAndCompleteAEventMultipartUpload.` |

### Hubs

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/hubs` | List hubs | `getHubList` |
| GET | `/zoom_events/hubs/{hubId}/hosts` | List hub Hosts | `gethubhostList` |
| POST | `/zoom_events/hubs/{hubId}/hosts` | Creates a new hub host | `createHubHost` |
| DELETE | `/zoom_events/hubs/{hubId}/hosts/{hostUserId}` | Remove hub host | `deleteHubHost` |
| GET | `/zoom_events/hubs/{hubId}/videos` | List hub videos | `ListHubVideos` |

### Registrants

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/registrants` | List registrants | `getRegistrants` |
| GET | `/zoom_events/events/{eventId}/sessions/{sessionId}/attendees` | List session attendees | `getSessionAttendeeList` |

### Reports

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/reports/chat_transcripts` | Get chat transcripts report | `ChatTranscriptsReport` |
| GET | `/zoom_events/events/{eventId}/reports/custom_reports/{customReportId}` | Get custom report | `getCustomEventReport` |
| GET | `/zoom_events/events/{eventId}/reports/event_attendance` | Get event attendance (Live or Lobby) report | `EventAttendanceReport` |
| GET | `/zoom_events/events/{eventId}/reports/sessions/{sessionId}/attendance` | Get session attendance report | `SessionAttendanceReport` |
| GET | `/zoom_events/events/{eventId}/reports/survey` | Get event survey report | `EventSurveyReportApi` |
| GET | `/zoom_events/events/{eventId}/reports/ticket_registration` | Get event registrations report | `EventRegistrationsReport` |
| GET | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/reports/registrations` | Get VOD channel registration report | `VodChannelReigistration` |

### Sessions

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/sessions` | List sessions | `getEventSessionList` |
| POST | `/zoom_events/events/{eventId}/sessions` | Create a session | `createEventSession` |
| DELETE | `/zoom_events/events/{eventId}/sessions/{sessionId}` | Delete a session | `deleteEventSession` |
| GET | `/zoom_events/events/{eventId}/sessions/{sessionId}` | Get the session information | `getEventSessionInfo` |
| PATCH | `/zoom_events/events/{eventId}/sessions/{sessionId}` | Update a session | `updateEventSession` |
| GET | `/zoom_events/events/{eventId}/sessions/{sessionId}/interpreters` | List session interpreters | `getSessionInterpreterList` |
| PUT | `/zoom_events/events/{eventId}/sessions/{sessionId}/interpreters` | Create or update session interpreters | `updateSessionInterpreters` |
| GET | `/zoom_events/events/{eventId}/sessions/{sessionId}/join_token` | Get ticket session join token by Event ID and Session ID | `getSessionJoinToken` |
| GET | `/zoom_events/events/{eventId}/sessions/{sessionId}/livestream` | Get session livestream configuration | `getSessionLivestreamConfiguration` |
| PATCH | `/zoom_events/events/{eventId}/sessions/{sessionId}/livestream` | Update session livestream configuration | `UpdateSessionLivestreamConfiguration` |
| GET | `/zoom_events/events/{eventId}/sessions/{sessionId}/polls` | List session polls | `getSessionPolls` |
| PUT | `/zoom_events/events/{eventId}/sessions/{sessionId}/polls` | Create or update session polls | `updateSessionPolls` |
| DELETE | `/zoom_events/events/{eventId}/sessions/{sessionId}/reservations` | Delete session reservations | `DeleteSessionReservations` |
| GET | `/zoom_events/events/{eventId}/sessions/{sessionId}/reservations` | List session reservations | `ListSessionReservations` |
| POST | `/zoom_events/events/{eventId}/sessions/{sessionId}/reservations` | Add session reservations | `AddSessionReservations` |

### Speakers

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/speakers` | List speakers | `getSpeakers` |
| POST | `/zoom_events/events/{eventId}/speakers` | Create a speaker | `createSpeaker` |
| DELETE | `/zoom_events/events/{eventId}/speakers/{speakerId}` | Delete a speaker | `deleteSpeaker` |
| GET | `/zoom_events/events/{eventId}/speakers/{speakerId}` | Get a speaker | `getSpeaker` |
| PATCH | `/zoom_events/events/{eventId}/speakers/{speakerId}` | Update a speaker | `updateSpeaker` |

### Ticket Types

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/questions` | List registration questions for an event | `getRegistrationQuestionsForEvent` |
| PUT | `/zoom_events/events/{eventId}/questions` | Update registration questions for an event | `updateRegistrationQuestionsForEvent` |
| GET | `/zoom_events/events/{eventId}/ticket_types` | List ticket types | `getEventTicketTypes` |
| POST | `/zoom_events/events/{eventId}/ticket_types` | Create an event ticket type | `createTicketType` |
| DELETE | `/zoom_events/events/{eventId}/ticket_types/{ticketTypeId}` | Delete a ticket type | `deleteEventTicketType` |
| PATCH | `/zoom_events/events/{eventId}/ticket_types/{ticketTypeId}` | Update ticket type for an event | `updateTicketType` |
| GET | `/zoom_events/events/{eventId}/ticket_types/{ticketTypeId}/questions` | List registration questions for ticket type | `getRegistrationQuestionsForTicketType` |
| PUT | `/zoom_events/events/{eventId}/ticket_types/{ticketTypeId}/questions` | Update registration questions for ticket type | `updateRegistrationQuestionsForTicketType` |

### Tickets

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/events/{eventId}/tickets` | List tickets | `getTickets` |
| POST | `/zoom_events/events/{eventId}/tickets` | Create tickets | `createTickets` |
| DELETE | `/zoom_events/events/{eventId}/tickets/{ticketId}` | Delete a ticket | `deleteTicket` |
| GET | `/zoom_events/events/{eventId}/tickets/{ticketId}` | Get a ticket | `getTicketDetails` |
| PATCH | `/zoom_events/events/{eventId}/tickets/{ticketId}` | Update ticket | `Updateticket` |

### Video On-Demand

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/hubs/{hubId}/vod_channels` | List channels | `getVODChannels` |
| POST | `/zoom_events/hubs/{hubId}/vod_channels` | Create VOD channel | `createVodChannel` |
| DELETE | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}` | Delete VOD Channel | `DeleteVODChannel` |
| GET | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}` | Get VOD channel details | `getVODChannelDetail` |
| PATCH | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}` | Update VOD channel | `UpdateVideoChannel` |
| POST | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/actions` | VOD channel actions | `vodChannelActions` |
| GET | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/videos` | List VOD channel videos | `ListVODChannelVideos` |
| POST | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/videos` | Add VOD channel videos | `AddVODChannelVideos` |
| DELETE | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/videos/{videoId}` | Delete VOD channel video | `DeleteVODChannelVideo` |

### Video On-Demand Registrations

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/registration_questions` | Get VOD Registration Questions | `getRegistrationQuestionsForVODChannel` |
| PUT | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/registration_questions` | update VOD channel registration questions | `updateRegistrationQuestionsForVODchannel` |
| GET | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/registrations` | List VOD Registration | `ListVODRegistration` |
| POST | `/zoom_events/hubs/{hubId}/vod_channels/{channelId}/registrations` | VOD channel registration | `VODTicketRegistration` |

### Videos

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zoom_events/videos/{videoId}/metadata` | Get metadata for a specific video | `getVideoMetadata` |
| PATCH | `/zoom_events/videos/{videoId}/metadata` | Update metadata for a specific video. | `updateVideoMetadata` |
````

</details>
