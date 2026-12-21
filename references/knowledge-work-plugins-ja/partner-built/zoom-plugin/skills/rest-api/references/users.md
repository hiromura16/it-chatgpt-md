# Zoomユーザー API

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/users.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/users.md`

# Zoomユーザー API

ユーザの認証エンドポイントの在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/users/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 71 |
| パステンプレート | 41 |
| 投稿ナビゲーション | 4 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| コンタクトグループ | 8 |
| 担当部署 | 7 |
| グループ | 21 |
| ユーザー | 35 |

## タグによるエンドポイント

### コンタクトグループ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contacts/groups` | コンタクトグループをリストする | `contactGroups` |
| POST | `/contacts/groups` | コンタクトグループを作成する | `contactGroupCreate` |
| DELETE | `/contacts/groups/{groupId}` | コンタクトグループを削除します。 | `contactGroupDelete` |
| GET | `/contacts/groups/{groupId}` | コンタクトグループを取得する | `contactGroup` |
| PATCH | `/contacts/groups/{groupId}` | コンタクトグループの更新 | `contactGroupUpdate` |
| DELETE | `/contacts/groups/{groupId}/members` | コンタクトグループでメンバーを削除 | `contactGroupMemberRemove` |
| GET | `/contacts/groups/{groupId}/members` | コンタクトグループのメンバーをリスト | `contactGroupMembers` |
| POST | `/contacts/groups/{groupId}/members` | コンタクトグループメンバーの追加 | `contactGroupMemberAdd` |

### 担当部署

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/divisions` | リスト部門 | `listDivisions` |
| POST | `/divisions` | 分裂を作成する | `Createadivision` |
| DELETE | `/divisions/{divisionId}` | 分割削除 | `Deletedivision` |
| GET | `/divisions/{divisionId}` | 分裂を得られる | `Getdivision` |
| PATCH | `/divisions/{divisionId}` | 分割更新 | `Updateadivision` |
| GET | `/divisions/{divisionId}/users` | リスト部門メンバー | `listDivisionMembers` |
| POST | `/divisions/{divisionId}/users` | 分割を割り当てる | `assigndivisionMember` |

### グループ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/groups` | リストグループ | `groups` |
| POST | `/groups` | グループを作成する | `groupCreate` |
| DELETE | `/groups/{groupId}` | グループを削除します。 | `groupDelete` |
| GET | `/groups/{groupId}` | グループをゲット | `group` |
| PATCH | `/groups/{groupId}` | グループを更新する | `groupUpdate` |
| GET | `/groups/{groupId}/admins` | リストグループ管理者 | `groupAdmins` |
| POST | `/groups/{groupId}/admins` | グループ管理者の追加 | `groupAdminsCreate` |
| DELETE | `/groups/{groupId}/admins/{userId}` | グループ管理者を削除します。 | `groupAdminsDelete` |
| GET | `/groups/{groupId}/channels` | リストグループチャンネル | `groupChannels` |
| GET | `/groups/{groupId}/lock_settings` | ロックされた設定を入手 | `getGroupLockSettings` |
| PATCH | `/groups/{groupId}/lock_settings` | ロックされた設定を更新する | `groupLockedSettings` |
| GET | `/groups/{groupId}/members` | リストグループメンバー | `groupMembers` |
| POST | `/groups/{groupId}/members` | グループメンバーの追加 | `groupMembersCreate` |
| DELETE | `/groups/{groupId}/members/{memberId}` | グループメンバーを削除 | `groupMembersDelete` |
| PATCH | `/groups/{groupId}/members/{memberId}` | グループメンバーの更新 | `updateAGroupMember` |
| GET | `/groups/{groupId}/settings` | グループの設定を取得する | `getGroupSettings` |
| PATCH | `/groups/{groupId}/settings` | グループの設定を更新する | `updateGroupSettings` |
| GET | `/groups/{groupId}/settings/registration` | グループ登録設定を解除 | `groupSettingsRegistration` |
| PATCH | `/groups/{groupId}/settings/registration` | グループ登録設定の更新 | `groupSettingsRegistrationUpdate` |
| DELETE | `/groups/{groupId}/settings/virtual_backgrounds` | 仮想背景ファイルを削除します。 | `delGroupVB` |
| POST | `/groups/{groupId}/settings/virtual_backgrounds` | 仮想背景ファイルをアップロードする | `uploadGroupVB` |

### ユーザー

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/users` | ユーザリスト | `users` |
| POST | `/users` | ユーザを生成 | `userCreate` |
| GET | `/users/email` | ユーザメールをチェックする | `userEmail` |
| POST | `/users/features` | ユーザーのバルク更新機能 | `bulkUpdateFeature` |
| GET | `/users/me/zak` | ユーザーのZAKを取得する | `userZak` |
| GET | `/users/summary` | ユーザの要約をゲット | `userSummary` |
| GET | `/users/vanity_name` | ユーザーのPM室をチェック | `userVanityName` |
| DELETE | `/users/{userId}` | ユーザを削除 | `userDelete` |
| GET | `/users/{userId}` | ユーザを取得する | `user` |
| PATCH | `/users/{userId}` | ユーザの更新 | `userUpdate` |
| DELETE | `/users/{userId}/assistants` | ユーザアシスタントの削除 | `userAssistantsDelete` |
| GET | `/users/{userId}/assistants` | ユーザアシスタントをリストする | `userAssistants` |
| POST | `/users/{userId}/assistants` | アシスタントの追加 | `userAssistantCreate` |
| DELETE | `/users/{userId}/assistants/{assistantId}` | ユーザアシスタントを削除 | `userAssistantDelete` |
| GET | `/users/{userId}/collaboration_devices` | ユーザーのコラボレーションデバイスを一覧表示 | `listCollaborationDevices` |
| GET | `/users/{userId}/collaboration_devices/{collaborationDeviceId}` | コラボレーションデバイスの詳細を入手 | `getCollaborationDevice` |
| PUT | `/users/{userId}/email` | ユーザーのメールを更新する | `userEmailUpdate` |
| GET | `/users/{userId}/meeting_summary_templates` | 会議要約テンプレートを入手 | `Getmeetingsummarytemplates` |
| GET | `/users/{userId}/meeting_templates/{meetingTemplateId}` | ミーティングテンプレートの詳細を入手 | `getUserMeetingTemplates` |
| PUT | `/users/{userId}/password` | ユーザーのパスワードを更新する | `userPassword` |
| GET | `/users/{userId}/permissions` | ユーザー権限の取得 | `userPermission` |
| DELETE | `/users/{userId}/picture` | ユーザーのプロファイル画像の削除 | `userPictureDelete` |
| POST | `/users/{userId}/picture` | ユーザーのプロファイル画像のアップロード | `userPicture` |
| GET | `/users/{userId}/presence_status` | ユーザの存在状況を把握 | `getUserPresenceStatus` |
| PUT | `/users/{userId}/presence_status` | ユーザーのプレゼンスステータスを更新する | `updatePresenceStatus` |
| DELETE | `/users/{userId}/schedulers` | ユーザースケジューラを削除 | `userSchedulersDelete` |
| GET | `/users/{userId}/schedulers` | ユーザスケジュールをリストする | `userSchedulers` |
| DELETE | `/users/{userId}/schedulers/{schedulerId}` | スケジューラを削除 | `userSchedulerDelete` |
| GET | `/users/{userId}/settings` | ユーザー設定の取得 | `userSettings` |
| PATCH | `/users/{userId}/settings` | ユーザー設定の更新 | `userSettingsUpdate` |
| DELETE | `/users/{userId}/settings/virtual_backgrounds` | 仮想背景ファイルを削除します。 | `delUserVB` |
| POST | `/users/{userId}/settings/virtual_backgrounds` | 仮想背景ファイルをアップロードする | `uploadVBuser` |
| PUT | `/users/{userId}/status` | ユーザステータスの更新 | `userStatus` |
| DELETE | `/users/{userId}/token` | ユーザーのSSOトークンを再発行 | `userSSOTokenDelete` |
| GET | `/users/{userId}/token` | ユーザーのトークンを取得する | `userToken` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Users API

Authoritative endpoint inventory for Users. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/users/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 71 |
| Path templates | 41 |
| Tags | 4 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Contact Groups | 8 |
| Divisions | 7 |
| Groups | 21 |
| Users | 35 |

## Endpoints by Tag

### Contact Groups

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contacts/groups` | List contact groups | `contactGroups` |
| POST | `/contacts/groups` | Create a contact group | `contactGroupCreate` |
| DELETE | `/contacts/groups/{groupId}` | Delete a contact group | `contactGroupDelete` |
| GET | `/contacts/groups/{groupId}` | Get a contact group | `contactGroup` |
| PATCH | `/contacts/groups/{groupId}` | Update a contact group | `contactGroupUpdate` |
| DELETE | `/contacts/groups/{groupId}/members` | Remove members in a contact group | `contactGroupMemberRemove` |
| GET | `/contacts/groups/{groupId}/members` | List contact group members | `contactGroupMembers` |
| POST | `/contacts/groups/{groupId}/members` | Add contact group members | `contactGroupMemberAdd` |

### Divisions

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/divisions` | List divisions | `listDivisions` |
| POST | `/divisions` | Create a division | `Createadivision` |
| DELETE | `/divisions/{divisionId}` | Delete a division | `Deletedivision` |
| GET | `/divisions/{divisionId}` | Get a division | `Getdivision` |
| PATCH | `/divisions/{divisionId}` | Update a division | `Updateadivision` |
| GET | `/divisions/{divisionId}/users` | List division members | `listDivisionMembers` |
| POST | `/divisions/{divisionId}/users` | Assign a division | `assigndivisionMember` |

### Groups

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/groups` | List groups | `groups` |
| POST | `/groups` | Create a group | `groupCreate` |
| DELETE | `/groups/{groupId}` | Delete a group | `groupDelete` |
| GET | `/groups/{groupId}` | Get a group | `group` |
| PATCH | `/groups/{groupId}` | Update a group | `groupUpdate` |
| GET | `/groups/{groupId}/admins` | List group admins | `groupAdmins` |
| POST | `/groups/{groupId}/admins` | Add group admins | `groupAdminsCreate` |
| DELETE | `/groups/{groupId}/admins/{userId}` | Delete a group admin | `groupAdminsDelete` |
| GET | `/groups/{groupId}/channels` | List group channels | `groupChannels` |
| GET | `/groups/{groupId}/lock_settings` | Get locked settings | `getGroupLockSettings` |
| PATCH | `/groups/{groupId}/lock_settings` | Update locked settings | `groupLockedSettings` |
| GET | `/groups/{groupId}/members` | List group members | `groupMembers` |
| POST | `/groups/{groupId}/members` | Add group members | `groupMembersCreate` |
| DELETE | `/groups/{groupId}/members/{memberId}` | Delete a group member | `groupMembersDelete` |
| PATCH | `/groups/{groupId}/members/{memberId}` | Update a group member | `updateAGroupMember` |
| GET | `/groups/{groupId}/settings` | Get a group's settings | `getGroupSettings` |
| PATCH | `/groups/{groupId}/settings` | Update a group's settings | `updateGroupSettings` |
| GET | `/groups/{groupId}/settings/registration` | Get a group's webinar registration settings | `groupSettingsRegistration` |
| PATCH | `/groups/{groupId}/settings/registration` | Update a group's webinar registration settings | `groupSettingsRegistrationUpdate` |
| DELETE | `/groups/{groupId}/settings/virtual_backgrounds` | Delete Virtual Background files | `delGroupVB` |
| POST | `/groups/{groupId}/settings/virtual_backgrounds` | Upload Virtual Background files | `uploadGroupVB` |

### Users

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/users` | List users | `users` |
| POST | `/users` | Create users | `userCreate` |
| GET | `/users/email` | Check a user email | `userEmail` |
| POST | `/users/features` | Bulk update features for users | `bulkUpdateFeature` |
| GET | `/users/me/zak` | Get the user's ZAK | `userZak` |
| GET | `/users/summary` | Get user summary | `userSummary` |
| GET | `/users/vanity_name` | Check a user's PM room | `userVanityName` |
| DELETE | `/users/{userId}` | Delete a user | `userDelete` |
| GET | `/users/{userId}` | Get a user | `user` |
| PATCH | `/users/{userId}` | Update a user | `userUpdate` |
| DELETE | `/users/{userId}/assistants` | Delete user assistants | `userAssistantsDelete` |
| GET | `/users/{userId}/assistants` | List user assistants | `userAssistants` |
| POST | `/users/{userId}/assistants` | Add assistants | `userAssistantCreate` |
| DELETE | `/users/{userId}/assistants/{assistantId}` | Delete a user assistant | `userAssistantDelete` |
| GET | `/users/{userId}/collaboration_devices` | List a user's collaboration devices | `listCollaborationDevices` |
| GET | `/users/{userId}/collaboration_devices/{collaborationDeviceId}` | Get collaboration device detail | `getCollaborationDevice` |
| PUT | `/users/{userId}/email` | Update a user's email | `userEmailUpdate` |
| GET | `/users/{userId}/meeting_summary_templates` | Get meeting summary templates | `Getmeetingsummarytemplates` |
| GET | `/users/{userId}/meeting_templates/{meetingTemplateId}` | Get meeting template detail | `getUserMeetingTemplates` |
| PUT | `/users/{userId}/password` | Update a user's password | `userPassword` |
| GET | `/users/{userId}/permissions` | Get user permissions | `userPermission` |
| DELETE | `/users/{userId}/picture` | Delete a user's profile picture | `userPictureDelete` |
| POST | `/users/{userId}/picture` | Upload a user's profile picture | `userPicture` |
| GET | `/users/{userId}/presence_status` | Get a user presence status | `getUserPresenceStatus` |
| PUT | `/users/{userId}/presence_status` | Update a user's presence status | `updatePresenceStatus` |
| DELETE | `/users/{userId}/schedulers` | Delete user schedulers | `userSchedulersDelete` |
| GET | `/users/{userId}/schedulers` | List user schedulers | `userSchedulers` |
| DELETE | `/users/{userId}/schedulers/{schedulerId}` | Delete a scheduler | `userSchedulerDelete` |
| GET | `/users/{userId}/settings` | Get user settings | `userSettings` |
| PATCH | `/users/{userId}/settings` | Update user settings | `userSettingsUpdate` |
| DELETE | `/users/{userId}/settings/virtual_backgrounds` | Delete Virtual Background files | `delUserVB` |
| POST | `/users/{userId}/settings/virtual_backgrounds` | Upload Virtual Background files | `uploadVBuser` |
| PUT | `/users/{userId}/status` | Update user status | `userStatus` |
| DELETE | `/users/{userId}/token` | Revoke a user's SSO token | `userSSOTokenDelete` |
| GET | `/users/{userId}/token` | Get a user's token | `userToken` |
````

</details>
