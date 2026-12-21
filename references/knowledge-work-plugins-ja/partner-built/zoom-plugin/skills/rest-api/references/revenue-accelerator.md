# ZoomレベニューアクセラレータAPI

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/revenue-accelerator.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/revenue-accelerator.md`

# ZoomレベニューアクセラレータAPI

Revenue Accelerator の正規エンドポイント在庫。このファイルは、この製品領域の 公式のZoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/iq/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 75 |
| パステンプレート | 51 |
| 投稿ナビゲーション | 6 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| 口座名 | 2 |
| 会話 | 34 |
| CRM | 12 |
| お得な情報 | 8 |
| ScheduleMeetings | 1 |
| チーム | 18 |

## タグによるエンドポイント

### 口座名

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/iq/settings/indicators` | インジケータ設定を取得します。 [非推奨] | `accountSettingsIndicatorsDeprecated` |
| GET | `/zra/settings/indicators` | インジケータの設定を取得します。 | `accountIndicatorsSettings` |

### 会話

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/iq/conversations` | リストの会話 [非推奨] | `listConversationsDeprecated` |
| POST | `/iq/conversations` | idファイルで会話を追加したり、urlをダウンロードしたりします。 [非推奨] | `AddConversationByFileIdOrDownloadUrlDeprecated` |
| DELETE | `/iq/conversations/{conversationId}` | 会話IDで会話を削除 [非推奨] | `deleteConversationDeprecated` |
| GET | `/iq/conversations/{conversationId}` | 会話情報の取得 [非推奨] | `getConversationInfoDeprecated` |
| GET | `/iq/conversations/{conversationId}/comments` | 会話コメントをゲット [非推奨] | `getConversationCommentsDeprecated` |
| POST | `/iq/conversations/{conversationId}/comments` | 会話に新しいコメントを追加 [非推奨] | `addConversationCommentDeprecated` |
| DELETE | `/iq/conversations/{conversationId}/comments/{commentId}` | 会話のコメントを削除 [非推奨] | `deleteConversationCommentDeprecated` |
| PATCH | `/iq/conversations/{conversationId}/comments/{commentId}` | 会話コメントの編集 [非推奨] | `editConversationCommentDeprecated` |
| GET | `/iq/conversations/{conversationId}/content_analysis` | 会話コンテンツ分析をゲット [非推奨] | `getConversationContentAnalysisDeprecated` |
| GET | `/iq/conversations/{conversationId}/interactions` | 会話のやり取りを[非推奨]に取得 | `getConversationInteractionsDeprecated` |
| GET | `/iq/conversations/{conversationId}/scorecards` | 会話スコアカードをゲット [非推奨] | `getConversationScorecardsDeprecated` |
| PATCH | `/iq/conversations/{conversationId}/update_host` | 会話ホスト ID を新しいホスト ID に更新する id [非推奨] | `UpdateconversationhostidtonewhostidbyconversationidDeprecated` |
| POST | `/iq/files` | IQファイルをアップロード [非推奨] | `UploadIQFileDeprecated` |
| POST | `/iq/files/multipart` | iqのマルチパートファイルをアップロードします。 [非推奨] | `UploadIqMultipartFileDeprecated` |
| POST | `/iq/files/multipart/upload_events` | 複数パートのアップロードを初期化して完了します。 [非推奨] | `InitiateAndCompleteAMultipartUpload. [Deprecated]` |
| POST | `/iq/users/{userId}/conversations` | 会議レコードのurlやUUIDとミーティングすることで会話を追加。 [非推奨] | `addConversationDeprecated` |
| GET | `/iq/users/{userId}/conversations/playlists` | ユーザーのプレイリストを取得する [非推奨] | `getUserPlaylistDeprecated` |
| GET | `/zra/conversations` | 会話をリストする | `listAllConversations` |
| POST | `/zra/conversations` | idファイルで会話を追加したり、urlをダウンロードしたりできます。 | `AddConversationByFileIdOrDownloadUrl` |
| DELETE | `/zra/conversations/{conversationId}` | 会話IDで会話を削除 | `deleteConversationById` |
| GET | `/zra/conversations/{conversationId}` | 会話情報を入手 | `getConversationDetail` |
| GET | `/zra/conversations/{conversationId}/comments` | 会話のコメントを得る | `getConversationCommentsById` |
| POST | `/zra/conversations/{conversationId}/comments` | 会話に新しいコメントを追加する | `addConversationComments` |
| DELETE | `/zra/conversations/{conversationId}/comments/{commentId}` | 会話のコメントを削除します。 | `deleteConversationCommentById` |
| PATCH | `/zra/conversations/{conversationId}/comments/{commentId}` | 会話のコメントを編集する | `editConversationCommentById` |
| GET | `/zra/conversations/{conversationId}/content_analysis` | 会話コンテンツ分析 | `getConversationContentAnalysisById` |
| GET | `/zra/conversations/{conversationId}/interactions` | 会話のやり取りを | `getConversationInteraction` |
| GET | `/zra/conversations/{conversationId}/scorecards` | 会話スコアカードを入手 | `getConversationScorecardsById` |
| PATCH | `/zra/conversations/{conversationId}/update_host` | チャットホスト ID を更新する | `UpdateConversationhostid2NewHostidByConversationId` |
| POST | `/zra/files` | IQファイルをアップロードする | `UploadZraFile` |
| POST | `/zra/files/multipart` | iqのマルチパートファイルをアップロードします。 | `UploadZraMultipartFile.` |
| POST | `/zra/files/multipart/upload_events` | 複数パートのアップロードを初期化して完了します。 | `InitiateAndCompleteAMultipartUpload` |
| POST | `/zra/users/{userId}/conversations` | 会議レコードのurlやUUIDに会うことによって会話を追加. | `addConversationByRecord` |
| GET | `/zra/users/{userId}/conversations/playlists` | ユーザーのプレイリストを取得する | `getUserPlaylists` |

### CRM

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zra/crm/accounts` | CRMアカウントを取得する | `getCrmAccounts` |
| POST | `/zra/crm/accounts` | バルク輸入CRMアカウント | `bulkImportAccounts` |
| GET | `/zra/crm/contacts` | CRMの連絡先を取得する | `getCrmContacts` |
| POST | `/zra/crm/contacts` | バルク輸入CRM連絡先 | `bulkImportContacts` |
| GET | `/zra/crm/deals` | CRMの取引 | `getCrmDeals` |
| POST | `/zra/crm/deals` | バルク輸入CRMの取引 | `bulkImportDeals` |
| GET | `/zra/crm/leads` | CRMのリードを取得します | `getCrmLeads` |
| POST | `/zra/crm/leads` | バルク輸入CRMリード | `bulkImportLeads` |
| DELETE | `/zra/crm/settings` | 未登録のCRM API接続 | `unregisterCrm` |
| GET | `/zra/crm/settings` | 現在のCRM API登録を取得する | `getCrmRegistration` |
| POST | `/zra/crm/settings` | CRM API 接続を登録する | `registerCrm` |
| GET | `/zra/crm/tasks/{taskId}` | タスク結果を非同期させる | `getAsyncTask` |

### お得な情報

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/iq/deals` | リストの取引 [非推奨] | `listDealsDeprecated` |
| GET | `/iq/deals/{dealId}` | 取引情報の取得 [非推奨] | `getDealInfoDeprecated` |
| DELETE | `/iq/deals/{dealId}/activities` | 取引からアクティビティを削除する [非推奨] | `DeleteActivityFromTheDealDeprecated` |
| GET | `/iq/deals/{dealId}/activities` | 取引活動の取得(非推奨) | `getDealActivitiesDeprecated` |
| GET | `/zra/deals` | リストの取引 | `listAllDeals` |
| GET | `/zra/deals/{dealId}` | 取引情報の取得 | `getDealDetail` |
| DELETE | `/zra/deals/{dealId}/activities` | 取引からアクティビティを削除 | `DeleteActivityFromDeal` |
| GET | `/zra/deals/{dealId}/activities` | 取引活動の取得 | `geAllActivitiesFromDeal` |

### ScheduleMeetings

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/zra/scheduled` | スケジュールされたミーティングをリスト | `Listallscheduledmeetings` |

### チーム

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/iq/teams` | リストアカウントチーム [非推奨] | `ListAccountTeamsDeprecated` |
| POST | `/zra/team` | チームの作成 | `CreateTeam` |
| GET | `/zra/team/unassigned_team_users` | チームユーザーを割り当てるリスト | `ListUnassignedTeamUsers` |
| DELETE | `/zra/team/{teamId}` | チーム削除 | `DeleteTeam` |
| GET | `/zra/team/{teamId}` | チームの詳細を取得 | `GetTeamDetail` |
| PATCH | `/zra/team/{teamId}` | チーム名の更新 | `UpdateTeam` |
| DELETE | `/zra/team/{teamId}/access/granted-from` | 現在のチームからの追加アクセスを削除 | `DeleteSharedFromTeams` |
| POST | `/zra/team/{teamId}/access/granted-from` | チームへの追加アクセスを付与 | `AddSharedFromTeams` |
| DELETE | `/zra/team/{teamId}/access/granted-to` | ターゲットチームからの追加アクセスを削除 | `DeleteSharedToTeams` |
| POST | `/zra/team/{teamId}/access/granted-to` | ターゲットチームへの追加アクセスを付与 | `AddSharedToTeams` |
| PATCH | `/zra/team/{teamId}/parent_team` | チームを新しい親に移動する | `MoveTeam` |
| DELETE | `/zra/team/{teamId}/team_managers` | チームマネージャーをUnassign | `UnassignTeamManagers` |
| GET | `/zra/team/{teamId}/team_managers` | チームマネージャーをリスト | `ListTeamManagers` |
| POST | `/zra/team/{teamId}/team_managers` | チームマネージャーを割り当てる | `AssignTeamManagers` |
| DELETE | `/zra/team/{teamId}/team_members` | チームメンバーを解任 | `UnassignTeamMembers` |
| GET | `/zra/team/{teamId}/team_members` | チームメンバー一覧 | `ListTeamMembers` |
| POST | `/zra/team/{teamId}/team_members` | チームメンバーの割り当て | `AssignTeamMembers` |
| GET | `/zra/teams` | リストアカウントチーム | `ListTeams` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Revenue Accelerator API

Authoritative endpoint inventory for Revenue Accelerator. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/iq/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 75 |
| Path templates | 51 |
| Tags | 6 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Accounts | 2 |
| Conversations | 34 |
| CRM | 12 |
| Deals | 8 |
| ScheduleMeetings | 1 |
| Teams | 18 |

## Endpoints by Tag

### Accounts

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/iq/settings/indicators` | Get indicators settings [Deprecated] | `accountSettingsIndicatorsDeprecated` |
| GET | `/zra/settings/indicators` | Get indicators settings | `accountIndicatorsSettings` |

### Conversations

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/iq/conversations` | List conversations [Deprecated] | `listConversationsDeprecated` |
| POST | `/iq/conversations` | Add conversation by file id or download url. [Deprecated] | `AddConversationByFileIdOrDownloadUrlDeprecated` |
| DELETE | `/iq/conversations/{conversationId}` | Delete conversation by conversation ID [Deprecated] | `deleteConversationDeprecated` |
| GET | `/iq/conversations/{conversationId}` | Get conversation information [Deprecated] | `getConversationInfoDeprecated` |
| GET | `/iq/conversations/{conversationId}/comments` | Get conversation comments [Deprecated] | `getConversationCommentsDeprecated` |
| POST | `/iq/conversations/{conversationId}/comments` | Add new comments to the conversation [Deprecated] | `addConversationCommentDeprecated` |
| DELETE | `/iq/conversations/{conversationId}/comments/{commentId}` | Delete conversation's comment [Deprecated] | `deleteConversationCommentDeprecated` |
| PATCH | `/iq/conversations/{conversationId}/comments/{commentId}` | Edit conversation comment [Deprecated] | `editConversationCommentDeprecated` |
| GET | `/iq/conversations/{conversationId}/content_analysis` | Get conversation content analysis [Deprecated] | `getConversationContentAnalysisDeprecated` |
| GET | `/iq/conversations/{conversationId}/interactions` | Get conversation interactions [Deprecated] | `getConversationInteractionsDeprecated` |
| GET | `/iq/conversations/{conversationId}/scorecards` | Get conversation scorecards [Deprecated] | `getConversationScorecardsDeprecated` |
| PATCH | `/iq/conversations/{conversationId}/update_host` | Update conversation host id to new host id by conversation id [Deprecated] | `UpdateconversationhostidtonewhostidbyconversationidDeprecated` |
| POST | `/iq/files` | Upload IQ file [Deprecated] | `UploadIQFileDeprecated` |
| POST | `/iq/files/multipart` | Upload iq multipart file. [Deprecated] | `UploadIqMultipartFileDeprecated` |
| POST | `/iq/files/multipart/upload_events` | Initiate and complete a multipart upload. [Deprecated] | `InitiateAndCompleteAMultipartUpload. [Deprecated]` |
| POST | `/iq/users/{userId}/conversations` | Add conversation by meeting record url or meeting UUID. [Deprecated] | `addConversationDeprecated` |
| GET | `/iq/users/{userId}/conversations/playlists` | Get a user's playlist [Deprecated] | `getUserPlaylistDeprecated` |
| GET | `/zra/conversations` | List conversations | `listAllConversations` |
| POST | `/zra/conversations` | Add conversation by file id or download url. | `AddConversationByFileIdOrDownloadUrl` |
| DELETE | `/zra/conversations/{conversationId}` | Delete conversation by conversation ID | `deleteConversationById` |
| GET | `/zra/conversations/{conversationId}` | Get conversation information | `getConversationDetail` |
| GET | `/zra/conversations/{conversationId}/comments` | Get conversation comments | `getConversationCommentsById` |
| POST | `/zra/conversations/{conversationId}/comments` | Add new comments to the conversation | `addConversationComments` |
| DELETE | `/zra/conversations/{conversationId}/comments/{commentId}` | Delete conversation's comment | `deleteConversationCommentById` |
| PATCH | `/zra/conversations/{conversationId}/comments/{commentId}` | Edit conversation comment | `editConversationCommentById` |
| GET | `/zra/conversations/{conversationId}/content_analysis` | Get conversation content analysis | `getConversationContentAnalysisById` |
| GET | `/zra/conversations/{conversationId}/interactions` | Get conversation interactions | `getConversationInteraction` |
| GET | `/zra/conversations/{conversationId}/scorecards` | Get conversation scorecards | `getConversationScorecardsById` |
| PATCH | `/zra/conversations/{conversationId}/update_host` | Update conversation host id | `UpdateConversationhostid2NewHostidByConversationId` |
| POST | `/zra/files` | Upload IQ file | `UploadZraFile` |
| POST | `/zra/files/multipart` | Upload iq multipart file. | `UploadZraMultipartFile.` |
| POST | `/zra/files/multipart/upload_events` | Initiate and complete a multipart upload. | `InitiateAndCompleteAMultipartUpload` |
| POST | `/zra/users/{userId}/conversations` | Add conversation by meeting record url or meeting UUID. | `addConversationByRecord` |
| GET | `/zra/users/{userId}/conversations/playlists` | Get a user's playlist | `getUserPlaylists` |

### CRM

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zra/crm/accounts` | Get CRM accounts | `getCrmAccounts` |
| POST | `/zra/crm/accounts` | Bulk import CRM accounts | `bulkImportAccounts` |
| GET | `/zra/crm/contacts` | Get CRM contacts | `getCrmContacts` |
| POST | `/zra/crm/contacts` | Bulk import CRM contacts | `bulkImportContacts` |
| GET | `/zra/crm/deals` | Get CRM deals | `getCrmDeals` |
| POST | `/zra/crm/deals` | Bulk import CRM deals | `bulkImportDeals` |
| GET | `/zra/crm/leads` | Get CRM leads | `getCrmLeads` |
| POST | `/zra/crm/leads` | Bulk import CRM leads | `bulkImportLeads` |
| DELETE | `/zra/crm/settings` | Unregister CRM API connection | `unregisterCrm` |
| GET | `/zra/crm/settings` | Get current CRM API registration | `getCrmRegistration` |
| POST | `/zra/crm/settings` | Register CRM API connection | `registerCrm` |
| GET | `/zra/crm/tasks/{taskId}` | Poll async task result | `getAsyncTask` |

### Deals

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/iq/deals` | List deals [Deprecated] | `listDealsDeprecated` |
| GET | `/iq/deals/{dealId}` | Get deal information [Deprecated] | `getDealInfoDeprecated` |
| DELETE | `/iq/deals/{dealId}/activities` | Delete activity from the deal [Deprecated] | `DeleteActivityFromTheDealDeprecated` |
| GET | `/iq/deals/{dealId}/activities` | Get deal activities [Deprecated] | `getDealActivitiesDeprecated` |
| GET | `/zra/deals` | List deals | `listAllDeals` |
| GET | `/zra/deals/{dealId}` | Get deal information | `getDealDetail` |
| DELETE | `/zra/deals/{dealId}/activities` | Delete activity from the deal | `DeleteActivityFromDeal` |
| GET | `/zra/deals/{dealId}/activities` | Get deal activities | `geAllActivitiesFromDeal` |

### ScheduleMeetings

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/zra/scheduled` | List scheduled meetings | `Listallscheduledmeetings` |

### Teams

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/iq/teams` | List Account Teams [Deprecated] | `ListAccountTeamsDeprecated` |
| POST | `/zra/team` | Create Team | `CreateTeam` |
| GET | `/zra/team/unassigned_team_users` | List Unassigned Team Users | `ListUnassignedTeamUsers` |
| DELETE | `/zra/team/{teamId}` | Delete Team | `DeleteTeam` |
| GET | `/zra/team/{teamId}` | Get Team Detail | `GetTeamDetail` |
| PATCH | `/zra/team/{teamId}` | Update Team name | `UpdateTeam` |
| DELETE | `/zra/team/{teamId}/access/granted-from` | Remove additional access from current team | `DeleteSharedFromTeams` |
| POST | `/zra/team/{teamId}/access/granted-from` | Grant additional access to current team | `AddSharedFromTeams` |
| DELETE | `/zra/team/{teamId}/access/granted-to` | Remove additional access from target teams | `DeleteSharedToTeams` |
| POST | `/zra/team/{teamId}/access/granted-to` | Grant additional access to target teams | `AddSharedToTeams` |
| PATCH | `/zra/team/{teamId}/parent_team` | Move team to new parent | `MoveTeam` |
| DELETE | `/zra/team/{teamId}/team_managers` | Unassign Team Managers | `UnassignTeamManagers` |
| GET | `/zra/team/{teamId}/team_managers` | List Team Managers | `ListTeamManagers` |
| POST | `/zra/team/{teamId}/team_managers` | Assign Team Managers | `AssignTeamManagers` |
| DELETE | `/zra/team/{teamId}/team_members` | Unassign Team Members | `UnassignTeamMembers` |
| GET | `/zra/team/{teamId}/team_members` | List Team Members | `ListTeamMembers` |
| POST | `/zra/team/{teamId}/team_members` | Assign Team Members | `AssignTeamMembers` |
| GET | `/zra/teams` | List Account Teams | `ListTeams` |
````

</details>
