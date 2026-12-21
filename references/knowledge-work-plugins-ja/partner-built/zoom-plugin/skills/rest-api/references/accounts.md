# Zoomアカウント API

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/accounts.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/accounts.md`

# Zoomアカウント API

アカウントの認証エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/accounts/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 59 |
| パステンプレート | 46 |
| 投稿ナビゲーション | 6 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| 口座名 | 11 |
| ダッシュボード | 26 |
| データリクエスト | 5 |
| 情報障壁 | 5 |
| 役割の | 8 |
| 調査管理 | 4 |

## タグによるエンドポイント

### 口座名

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/accounts/{accountId}/lock_settings` | ロックされた設定を入手 | `getAccountLockSettings` |
| PATCH | `/accounts/{accountId}/lock_settings` | ロックされた設定を更新する | `UpdateLockedSettings` |
| GET | `/accounts/{accountId}/managed_domains` | 管理されたドメインの取得 | `accountManagedDomain` |
| PUT | `/accounts/{accountId}/owner` | 口座所有者の更新 | `UpdateTheAccountOwner` |
| GET | `/accounts/{accountId}/settings` | アカウント設定の取得 | `accountSettings` |
| PATCH | `/accounts/{accountId}/settings` | アカウント設定の更新 | `accountSettingsUpdate` |
| GET | `/accounts/{accountId}/settings/registration` | 口座のウェビナー登録設定を取得する | `accountSettingsRegistration` |
| PATCH | `/accounts/{accountId}/settings/registration` | 口座のウェビナー登録設定を更新 | `accountSettingsRegistrationUpdate` |
| DELETE | `/accounts/{accountId}/settings/virtual_backgrounds` | 仮想背景ファイルを削除します。 | `delVB` |
| POST | `/accounts/{accountId}/settings/virtual_backgrounds` | 仮想背景ファイルをアップロードする | `uploadVB` |
| GET | `/accounts/{accountId}/trusted_domains` | 信頼できるドメインをゲット | `accountTrustedDomain` |

### ダッシュボード

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/metrics/chat` | チャットメトリックの取得 | `dashboardChat` |
| GET | `/metrics/client/feedback` | Zoom会議の顧客フィードバックをリスト | `dashboardClientFeedback` |
| GET | `/metrics/client/feedback/{feedbackId}` | Zoom会議のクライアントフィードバックを入手 | `dashboardClientFeedbackDetail` |
| GET | `/metrics/client/satisfaction` | 顧客会議の満足度をリストする | `listMeetingSatisfaction` |
| GET | `/metrics/client_versions` | クライアントのバージョンをリストする | `getClientVersions` |
| GET | `/metrics/crc` | CRCポートの使用方法を入手 | `dashboardCRC` |
| GET | `/metrics/issues/zoomrooms` | 問題のトップ25Zoomルームを入手 | `dashboardIssueZoomRoom` |
| GET | `/metrics/issues/zoomrooms/{zoomroomId}` | Zoomルームの課題を把握 | `dashboardIssueDetailZoomRoom` |
| GET | `/metrics/meetings` | リストミーティング | `dashboardMeetings` |
| GET | `/metrics/meetings/{meetingId}` | ミーティングの詳細を取得する | `dashboardMeetingDetail` |
| GET | `/metrics/meetings/{meetingId}/participants` | 参加者リスト | `dashboardMeetingParticipants` |
| GET | `/metrics/meetings/{meetingId}/participants/qos` | 参加者のQoSリスト | `dashboardMeetingParticipantsQOS` |
| GET | `/metrics/meetings/{meetingId}/participants/satisfaction` | ミーティングのフィードバックを投稿する | `participantFeedback` |
| GET | `/metrics/meetings/{meetingId}/participants/sharing` | ミーティング共有/録画の詳細を取得する | `dashboardMeetingParticipantShare` |
| GET | `/metrics/meetings/{meetingId}/participants/{participantId}/qos` | 参加者にQoSを打ち合わせ | `dashboardMeetingParticipantQOS` |
| GET | `/metrics/quality` | 会議の質スコアを取得する | `dashboardQuality` |
| GET | `/metrics/webinars` | リストウェビナー | `dashboardWebinars` |
| GET | `/metrics/webinars/{webinarId}` | ウェビナーの詳細を入手 | `dashboardWebinarDetail` |
| GET | `/metrics/webinars/{webinarId}/participants` | ウェビナー参加者の獲得 | `dashboardWebinarParticipants` |
| GET | `/metrics/webinars/{webinarId}/participants/qos` | リストウェビナー参加者 QoS | `dashboardWebinarParticipantsQOS` |
| GET | `/metrics/webinars/{webinarId}/participants/satisfaction` | 投稿ウェビナーフィードバック | `participantWebinarFeedback` |
| GET | `/metrics/webinars/{webinarId}/participants/sharing` | ウェビナー共有/録画の詳細を取得する | `dashboardWebinarParticipantShare` |
| GET | `/metrics/webinars/{webinarId}/participants/{participantId}/qos` | ウェビナー参加者のQoSを入手 | `dashboardWebinarParticipantQOS` |
| GET | `/metrics/zoomrooms` | リストZoomルーム | `dashboardZoomRooms` |
| GET | `/metrics/zoomrooms/issues` | Zoomルームの25の問題をトップに取得 | `dashboardZoomRoomIssue` |
| GET | `/metrics/zoomrooms/{zoomroomId}` | Zoomルームの詳細を入手 | `dashboardZoomRoom` |

### データリクエスト

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/data_requests/files/{fileId}/url` | データアクセスリクエストファイルのダウンロードリンク | `DownloadfilesfromDataRequest` |
| GET | `/data_requests/requests` | リストデータ履歴リクエスト | `GetDataRequestsHistory` |
| POST | `/data_requests/requests` | データの生成(エクスポート/削除)リクエスト | `CreateDataAccessRequest` |
| DELETE | `/data_requests/requests/{requestId}` | データの削除リクエストのキャンセル | `CancelDataRequest` |
| GET | `/data_requests/requests/{requestId}` | エクスポートリクエストのダウンロード可能なファイルをリスト | `GetDownloadableFilesforDataRequest` |

### 情報障壁

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/information_barriers/policies` | リスト情報 バリアポリシー | `InformationBarriersList` |
| POST | `/information_barriers/policies` | 情報バリアポリシーを作成する | `InformationBarriersCreate` |
| DELETE | `/information_barriers/policies/{policyId}` | 情報バリアポリシーを削除します。 | `InformationBarriersDelete` |
| GET | `/information_barriers/policies/{policyId}` | IDで情報バリアポリシーを入手 | `InformationBarriersGet` |
| PATCH | `/information_barriers/policies/{policyId}` | 情報バリアポリシーの更新 | `InformationBarriersUpdate` |

### 役割の

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/roles` | リストロール | `roles` |
| POST | `/roles` | ロールを作成する | `createRole` |
| DELETE | `/roles/{roleId}` | 役割の削除 | `deleteRole` |
| GET | `/roles/{roleId}` | 役割情報の取得 | `getRoleInformation` |
| PATCH | `/roles/{roleId}` | 役割情報の更新 | `updateRole` |
| GET | `/roles/{roleId}/members` | 役割の一覧メンバー | `roleMembers` |
| POST | `/roles/{roleId}/members` | 役割を割り当てる | `AddRoleMembers` |
| DELETE | `/roles/{roleId}/members/{memberId}` | 役割を割り当てる | `roleMemberDelete` |

### 調査管理

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/surveys` | アンケートをゲット | `getAccountSurveys` |
| GET | `/surveys/{surveyId}` | アンケート情報を入手 | `getSurveyInfo` |
| GET | `/surveys/{surveyId}/answers` | アンケート回答をゲット | `getSurveyAnswers` |
| GET | `/surveys/{surveyId}/instances` | アンケートインスタンスの取得 | `getSurveyInstancesInfo` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Accounts API

Authoritative endpoint inventory for Accounts. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/accounts/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 59 |
| Path templates | 46 |
| Tags | 6 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Accounts | 11 |
| Dashboards | 26 |
| Data Requests | 5 |
| Information Barriers | 5 |
| Roles | 8 |
| Survey Management | 4 |

## Endpoints by Tag

### Accounts

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/accounts/{accountId}/lock_settings` | Get locked settings | `getAccountLockSettings` |
| PATCH | `/accounts/{accountId}/lock_settings` | Update locked settings | `UpdateLockedSettings` |
| GET | `/accounts/{accountId}/managed_domains` | Get account's managed domains | `accountManagedDomain` |
| PUT | `/accounts/{accountId}/owner` | Update the account owner | `UpdateTheAccountOwner` |
| GET | `/accounts/{accountId}/settings` | Get account settings | `accountSettings` |
| PATCH | `/accounts/{accountId}/settings` | Update account settings | `accountSettingsUpdate` |
| GET | `/accounts/{accountId}/settings/registration` | Get an account's webinar registration settings | `accountSettingsRegistration` |
| PATCH | `/accounts/{accountId}/settings/registration` | Update an account's webinar registration settings | `accountSettingsRegistrationUpdate` |
| DELETE | `/accounts/{accountId}/settings/virtual_backgrounds` | Delete virtual background files | `delVB` |
| POST | `/accounts/{accountId}/settings/virtual_backgrounds` | Upload virtual background files | `uploadVB` |
| GET | `/accounts/{accountId}/trusted_domains` | Get account's trusted domains | `accountTrustedDomain` |

### Dashboards

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/metrics/chat` | Get chat metrics | `dashboardChat` |
| GET | `/metrics/client/feedback` | List Zoom meetings client feedback | `dashboardClientFeedback` |
| GET | `/metrics/client/feedback/{feedbackId}` | Get zoom meetings client feedback | `dashboardClientFeedbackDetail` |
| GET | `/metrics/client/satisfaction` | List client meeting satisfaction | `listMeetingSatisfaction` |
| GET | `/metrics/client_versions` | List the client versions | `getClientVersions` |
| GET | `/metrics/crc` | Get CRC port usage | `dashboardCRC` |
| GET | `/metrics/issues/zoomrooms` | Get top 25 Zoom Rooms with issues | `dashboardIssueZoomRoom` |
| GET | `/metrics/issues/zoomrooms/{zoomroomId}` | Get issues of Zoom Rooms | `dashboardIssueDetailZoomRoom` |
| GET | `/metrics/meetings` | List meetings | `dashboardMeetings` |
| GET | `/metrics/meetings/{meetingId}` | Get meeting details | `dashboardMeetingDetail` |
| GET | `/metrics/meetings/{meetingId}/participants` | List meeting participants | `dashboardMeetingParticipants` |
| GET | `/metrics/meetings/{meetingId}/participants/qos` | List meeting participants QoS | `dashboardMeetingParticipantsQOS` |
| GET | `/metrics/meetings/{meetingId}/participants/satisfaction` | Get post meeting feedback | `participantFeedback` |
| GET | `/metrics/meetings/{meetingId}/participants/sharing` | Get meeting sharing/recording details | `dashboardMeetingParticipantShare` |
| GET | `/metrics/meetings/{meetingId}/participants/{participantId}/qos` | Get meeting participant QoS | `dashboardMeetingParticipantQOS` |
| GET | `/metrics/quality` | Get meeting quality scores | `dashboardQuality` |
| GET | `/metrics/webinars` | List webinars | `dashboardWebinars` |
| GET | `/metrics/webinars/{webinarId}` | Get webinar details | `dashboardWebinarDetail` |
| GET | `/metrics/webinars/{webinarId}/participants` | Get webinar participants | `dashboardWebinarParticipants` |
| GET | `/metrics/webinars/{webinarId}/participants/qos` | List webinar participant QoS | `dashboardWebinarParticipantsQOS` |
| GET | `/metrics/webinars/{webinarId}/participants/satisfaction` | Get post webinar feedback | `participantWebinarFeedback` |
| GET | `/metrics/webinars/{webinarId}/participants/sharing` | Get webinar sharing/recording details | `dashboardWebinarParticipantShare` |
| GET | `/metrics/webinars/{webinarId}/participants/{participantId}/qos` | Get webinar participant QoS | `dashboardWebinarParticipantQOS` |
| GET | `/metrics/zoomrooms` | List Zoom Rooms | `dashboardZoomRooms` |
| GET | `/metrics/zoomrooms/issues` | Get top 25 issues of Zoom Rooms | `dashboardZoomRoomIssue` |
| GET | `/metrics/zoomrooms/{zoomroomId}` | Get Zoom Rooms details | `dashboardZoomRoom` |

### Data Requests

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/data_requests/files/{fileId}/url` | Get download link for data access request file | `DownloadfilesfromDataRequest` |
| GET | `/data_requests/requests` | List data request history | `GetDataRequestsHistory` |
| POST | `/data_requests/requests` | Create data  (export/deletion) request | `CreateDataAccessRequest` |
| DELETE | `/data_requests/requests/{requestId}` | Cancel data deletion request | `CancelDataRequest` |
| GET | `/data_requests/requests/{requestId}` | List downloadable files for export data request | `GetDownloadableFilesforDataRequest` |

### Information Barriers

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/information_barriers/policies` | List information Barrier policies | `InformationBarriersList` |
| POST | `/information_barriers/policies` | Create an Information Barrier policy | `InformationBarriersCreate` |
| DELETE | `/information_barriers/policies/{policyId}` | Remove an Information Barrier policy | `InformationBarriersDelete` |
| GET | `/information_barriers/policies/{policyId}` | Get an Information Barrier policy by ID | `InformationBarriersGet` |
| PATCH | `/information_barriers/policies/{policyId}` | Update an Information Barriers policy | `InformationBarriersUpdate` |

### Roles

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/roles` | List roles | `roles` |
| POST | `/roles` | Create a role | `createRole` |
| DELETE | `/roles/{roleId}` | Delete a role | `deleteRole` |
| GET | `/roles/{roleId}` | Get role information | `getRoleInformation` |
| PATCH | `/roles/{roleId}` | Update role information | `updateRole` |
| GET | `/roles/{roleId}/members` | List members in a role | `roleMembers` |
| POST | `/roles/{roleId}/members` | Assign a role | `AddRoleMembers` |
| DELETE | `/roles/{roleId}/members/{memberId}` | Unassign a role | `roleMemberDelete` |

### Survey Management

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/surveys` | Get surveys | `getAccountSurveys` |
| GET | `/surveys/{surveyId}` | Get survey info | `getSurveyInfo` |
| GET | `/surveys/{surveyId}/answers` | Get survey answers | `getSurveyAnswers` |
| GET | `/surveys/{surveyId}/instances` | Get survey instances | `getSurveyInstancesInfo` |
````

</details>
