# ZoomチームチャットAPI

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/team-chat.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/team-chat.md`

# ZoomチームチャットAPI

Teamチャットの正規エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/team-chat/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 107 |
| パステンプレート | 69 |
| 投稿ナビゲーション | 16 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| チャットチャネルメンショングループ | 7 |
| チャットチャネル | 16 |
| チャットチャネル(アカウントレベル) | 16 |
| チャット エモジ | 3 |
| チャットファイル | 4 |
| チャットメッセージ | 15 |
| チャットの移行 | 7 |
| チャットレマインダー | 3 |
| チャットセッション | 2 |
| コンタクト | 3 |
| チャット | 1 |
| IMグループ | 8 |
| 招待状 | 1 |
| 法的ホールド | 6 |
| レポート | 2 |
| 共有スペース | 13 |

## タグによるエンドポイント

### チャットチャネルメンショングループ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/chat/channels/{channelId}/mention_group` | チャンネルの言及グループをリスト | `getChannelMentionGroup` |
| POST | `/chat/channels/{channelId}/mention_group` | チャンネルの言及グループを作成する | `createChannelMentionGroup` |
| DELETE | `/chat/channels/{channelId}/mention_group/{mentionGroupId}` | チャンネルの言及グループを削除します。 | `deleteAChannelMentionGroup` |
| PATCH | `/chat/channels/{channelId}/mention_group/{mentionGroupId}` | チャンネルの言及グループ情報を更新する | `updateChannelMentionGroup` |
| DELETE | `/chat/channels/{channelId}/mention_group/{mentionGroupId}/members` | チャンネルの言及グループメンバーを削除します | `removeChannelMentionGroupMembers` |
| GET | `/chat/channels/{channelId}/mention_group/{mentionGroupId}/members` | メンショングループのメンバーを一覧表示 | `listTheMembersOfMentionGroup` |
| POST | `/chat/channels/{channelId}/mention_group/{mentionGroupId}/members` | チャンネルメンバーをメンショングループに追加 | `addAChannelMembersToMentionGroup` |

### チャットチャネル

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/chat/activities/channels` | チャンネルアクティビティログを一覧表示 | `listAllChannelActivityLogs` |
| PATCH | `/chat/channels/events` | チャネルで操作を実行する | `PerformOperationsOnChannels` |
| DELETE | `/chat/channels/{channelId}` | チャネルを削除します。 | `deleteUserLevelChannel` |
| GET | `/chat/channels/{channelId}` | チャンネルをゲット | `getUserLevelChannel` |
| PATCH | `/chat/channels/{channelId}` | チャンネルを更新 | `updateUserLevelChannel` |
| DELETE | `/chat/channels/{channelId}/members` | バッチはチャネルからメンバーを削除 | `batchRemoveChannelMembers` |
| GET | `/chat/channels/{channelId}/members` | チャンネルメンバーリスト | `listUserLevelChannelMembers` |
| POST | `/chat/channels/{channelId}/members` | チャネルメンバーを招待する | `InviteUserLevelChannelMembers` |
| GET | `/chat/channels/{channelId}/members/groups` | チャンネル会員一覧(グループ) | `listChannelMembersGroups` |
| POST | `/chat/channels/{channelId}/members/groups` | 招待チャンネル会員(グループ) | `inviteChannelMembersGroups` |
| DELETE | `/chat/channels/{channelId}/members/groups/{groupId}` | 会員(グループ)を削除します。 | `removeAMemberGroup` |
| DELETE | `/chat/channels/{channelId}/members/me` | チャンネルを残す | `leaveChannel` |
| POST | `/chat/channels/{channelId}/members/me` | チャンネルに参加する | `joinChannel` |
| DELETE | `/chat/channels/{channelId}/members/{identifier}` | 会員を退会する | `removeAUserLevelChannelMember` |
| GET | `/chat/users/{userId}/channels` | ユーザーのチャンネルを一覧表示 | `getChannels` |
| POST | `/chat/users/{userId}/channels` | チャネルを作成する | `createChannel` |

### チャットチャネル(アカウントレベル)

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/chat/channels` | 上場アカウントの公開チャネル | `getAccountChannels` |
| POST | `/chat/channels/search` | ユーザーのチャンネルやアカウントのチャンネルを検索 | `searchChannels` |
| GET | `/chat/channels/{channelId}/activities` | チャンネルアクティビティログを一覧表示 | `listChannelActivityLogs` |
| GET | `/chat/channels/{channelId}/retention` | チャネルの保持ポリシーを取得する | `getChannelRetention` |
| PATCH | `/chat/channels/{channelId}/retention` | チャネルの保持ポリシーを更新する | `updateChannelRetention` |
| DELETE | `/chat/users/{userId}/channels` | バッチ削除チャネル | `batchDeleteChannelsAccountLevel` |
| DELETE | `/chat/users/{userId}/channels/{channelId}` | チャネルを削除します。 | `deleteChannel` |
| GET | `/chat/users/{userId}/channels/{channelId}` | チャンネルをゲット | `getChannel` |
| PATCH | `/chat/users/{userId}/channels/{channelId}` | チャンネルを更新 | `updateChannel` |
| DELETE | `/chat/users/{userId}/channels/{channelId}/admins` | バッチリモートチャネル管理者 | `batchDemoteChannelAdministrators` |
| GET | `/chat/users/{userId}/channels/{channelId}/admins` | チャンネル管理者をリストする | `listChannelAdministrators` |
| POST | `/chat/users/{userId}/channels/{channelId}/admins` | 管理者にチャネルメンバーをプロモート | `promoteChannelMembersAsAdmin` |
| DELETE | `/chat/users/{userId}/channels/{channelId}/members` | バッチは、ユーザーのチャネルからメンバーを削除 | `batchRemoveUserChannelMembers` |
| GET | `/chat/users/{userId}/channels/{channelId}/members` | チャンネルメンバーリスト | `listChannelMembers` |
| POST | `/chat/users/{userId}/channels/{channelId}/members` | チャネルメンバーを招待する | `inviteChannelMembers` |
| DELETE | `/chat/users/{userId}/channels/{channelId}/members/{identifier}` | 会員を退会する | `removeAChannelMember` |

### チャット エモジ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/chat/emoji` | カスタム emoji をリストする | `listCustomEmojis` |
| POST | `/chat/emoji/files` | カスタム emoji を追加 | `addACustomEmoji` |
| DELETE | `/chat/emoji/{fileId}` | カスタム emoji を削除します。 | `DeleteCustomEmoji` |

### チャットファイル

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/chat/files/{fileId}` | チャットファイルを削除します。 | `deleteChatFile` |
| GET | `/chat/files/{fileId}` | ファイル情報の取得 | `getFileInfo` |
| POST | `/chat/users/{userId}/files` | チャットファイルをアップロードする | `uploadAChatFile` |
| POST | `/chat/users/{userId}/messages/files` | チャットファイルを送信する | `sendChatFile` |

### チャットメッセージ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| PATCH | `/chat/channel/message/events` | チャンネルのメッセージで操作を実行 | `PerformMessageOfChannel` |
| GET | `/chat/channels/{channelId}/pinned` | チャンネルのピエロ履歴メッセージ | `listChannelPinnedMessages` |
| GET | `/chat/forwarded_message/{forwardId}` | 転送されたメッセージを入手する | `getForwardedMessage` |
| GET | `/chat/messages/bookmarks` | 書籍の一覧 | `fetchBookmarks` |
| PATCH | `/chat/messages/bookmarks` | ブックマークの追加または削除 | `addOrRemoveABookmark` |
| GET | `/chat/messages/schedule` | スケジュールされたメッセージのリスト | `listScheduledMessages` |
| DELETE | `/chat/messages/schedule/{draftId}` | スケジュールされたメッセージを削除します。 | `deleteScheduleMessage` |
| GET | `/chat/users/{userId}/messages` | ユーザーのチャットメッセージのリスト | `getChatMessages` |
| POST | `/chat/users/{userId}/messages` | チャットメッセージを送信する | `sendaChatMessage` |
| DELETE | `/chat/users/{userId}/messages/{messageId}` | メッセージの削除 | `deleteChatMessage` |
| GET | `/chat/users/{userId}/messages/{messageId}` | メッセージを送信 | `getChatMessage` |
| PUT | `/chat/users/{userId}/messages/{messageId}` | メッセージを更新する | `editMessage` |
| PATCH | `/chat/users/{userId}/messages/{messageId}/emoji_reactions` | チャットメッセージに反応する | `reactMessage` |
| PATCH | `/chat/users/{userId}/messages/{messageId}/status` | マークメッセージの読み込みまたは未読 | `markMessage` |
| GET | `/chat/users/{userId}/messages/{messageId}/thread` | スレッドの取得 | `retrieveThread` |

### チャットの移行

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/chat/migration/channels/{channelId}/members` | チャネルメンバーの移行 | `MigrateChannelMembers` |
| POST | `/chat/migration/emoji_reactions` | チャットメッセージの反応を緩和する | `MigrateChatMessageReactions` |
| GET | `/chat/migration/mappings/channels` | 移行したZoomチャンネルIDを取得する | `getMigrationChannelsMapping` |
| GET | `/chat/migration/mappings/users` | 移行したZoomユーザーIDを取得する | `getMigrationUsersMapping` |
| POST | `/chat/migration/messages` | チャットメッセージの移行 | `MigrateChatMessages` |
| POST | `/chat/migration/users/{identifier}/channels` | チャットチャネルを移行する | `MigrateAChatChannel` |
| POST | `/chat/migration/users/{identifier}/events` | 1:1会話またはチャンネル操作を移行する | `Migrate1:1ConversationOrChannelOperations` |

### チャットレマインダー

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/chat/messages/{messageId}/reminder` | メッセージのリマインダーを削除 | `deleteReminderForMessage` |
| POST | `/chat/messages/{messageId}/reminder` | 思い出に残るメッセージを作成する | `createReminderForMessage` |
| GET | `/chat/reminder` | リストリマインダー | `listReminders` |

### チャットセッション

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| PATCH | `/chat/users/{userId}/events` | チャンネルまたは連絡先ユーザーをスターまたは非スター | `starUnstarChannelContact` |
| GET | `/chat/users/{userId}/sessions` | ユーザーのチャットセッションを一覧表示 | `getChatSessions` |

### コンタクト

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/chat/users/me/contacts` | ユーザーの連絡先を一覧表示 | `getUserContacts` |
| GET | `/chat/users/me/contacts/{identifier}` | ユーザーの連絡先の詳細を取得する | `getUserContact` |
| GET | `/contacts` | 会社の連絡先を検索 | `searchCompanyContacts` |

### チャット

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/im/users/me/chat/messages` | IMメッセージを送信する | `sendimmessages` |

### IMグループ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/im/groups` | リスト IMディレクトリグループ | `imGroups` |
| POST | `/im/groups` | IMディレクトリグループを作成する | `imGroupCreate` |
| DELETE | `/im/groups/{groupId}` | IMディレクトリグループを削除します。 | `imGroupDelete` |
| GET | `/im/groups/{groupId}` | IMディレクトリグループを取得する | `imGroup` |
| PATCH | `/im/groups/{groupId}` | IMディレクトリグループを更新 | `imGroupUpdate` |
| GET | `/im/groups/{groupId}/members` | リスト IMディレクトリ グループのメンバー | `imGroupMembers` |
| POST | `/im/groups/{groupId}/members` | IMディレクトリグループメンバーの追加 | `imGroupMembersCreate` |
| DELETE | `/im/groups/{groupId}/members/{memberId}` | IMディレクトリグループメンバーを削除します。 | `imGroupMembersDelete` |

### 招待状

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/chat/users/{userId}/invitations` | 新規連絡先の招待状を送付 | `sendNewContactInvitation` |

### 法的ホールド

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/chat/legalhold/matters` | 上場法定保有事項 | `listLegalHoldMatters` |
| POST | `/chat/legalhold/matters` | 法的保有事項を追加する | `addLegalHoldMatter` |
| DELETE | `/chat/legalhold/matters/{matterId}` | 法的保有事項の削除 | `deleteLegalHoldMatters` |
| PATCH | `/chat/legalhold/matters/{matterId}` | 法的保有事項の更新 | `updateLegalHoldMatter` |
| GET | `/chat/legalhold/matters/{matterId}/files` | 特定の問題によって法的保持ファイルをリスト | `listLegalHoldFiles` |
| GET | `/chat/legalhold/matters/{matterId}/files/download` | 特定の問題のための法的保持ファイルのダウンロード | `downloadLegalHoldFiles` |

### レポート

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/report/chat/sessions` | チャットセッションレポートを入手 | `reportChatSessions` |
| GET | `/report/chat/sessions/{sessionId}` | チャットメッセージレポートを入手 | `reportChatMessages` |

### 共有スペース

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/chat/spaces` | 共有スペースをリストする | `listSharedSpaces` |
| POST | `/chat/spaces` | 共有スペースを作成する | `createSpace` |
| DELETE | `/chat/spaces/{spaceId}` | 共有スペースを削除します。 | `deleteSpace` |
| GET | `/chat/spaces/{spaceId}` | 共有スペースを入手 | `getASharedSpace` |
| PATCH | `/chat/spaces/{spaceId}` | 共有スペースの設定を更新する | `updateSharedSpaceSettings` |
| DELETE | `/chat/spaces/{spaceId}/admins` | 共有スペース管理者をメンバーにデモ | `demoteSpaceAdmins` |
| POST | `/chat/spaces/{spaceId}/admins` | 共有スペースメンバーを管理者に宣伝 | `promoteSpaceMembers` |
| GET | `/chat/spaces/{spaceId}/channels` | 共有スペースチャンネルをリストする | `listSharedSpaceChannels` |
| PATCH | `/chat/spaces/{spaceId}/channels` | 共有スペースチャンネルの移動 | `updateSharedSpaceChannels` |
| DELETE | `/chat/spaces/{spaceId}/members` | 共有スペースからメンバーを削除 | `deleteSpaceMembers` |
| GET | `/chat/spaces/{spaceId}/members` | 共有スペースメンバーをリストする | `listSharedSpaceMembers` |
| POST | `/chat/spaces/{spaceId}/members` | 共有スペースにメンバーを追加 | `addSpaceMembers` |
| PATCH | `/chat/spaces/{spaceId}/owner` | 共有スペースの所有権を転送する | `transferSpaceOwner` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Team Chat API

Authoritative endpoint inventory for Team Chat. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/team-chat/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 107 |
| Path templates | 69 |
| Tags | 16 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Chat Channel Mention Group | 7 |
| Chat Channels | 16 |
| Chat Channels (Account-level) | 16 |
| Chat Emoji | 3 |
| Chat Files | 4 |
| Chat Messages | 15 |
| Chat Migration | 7 |
| Chat Reminder | 3 |
| Chat Sessions | 2 |
| Contacts | 3 |
| IM Chat | 1 |
| IM Groups | 8 |
| Invitations | 1 |
| Legal Hold | 6 |
| Reports | 2 |
| Shared Spaces | 13 |

## Endpoints by Tag

### Chat Channel Mention Group

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/chat/channels/{channelId}/mention_group` | List channel mention groups | `getChannelMentionGroup` |
| POST | `/chat/channels/{channelId}/mention_group` | Create a channel mention group | `createChannelMentionGroup` |
| DELETE | `/chat/channels/{channelId}/mention_group/{mentionGroupId}` | Delete a channel mention group | `deleteAChannelMentionGroup` |
| PATCH | `/chat/channels/{channelId}/mention_group/{mentionGroupId}` | Update a channel mention group information | `updateChannelMentionGroup` |
| DELETE | `/chat/channels/{channelId}/mention_group/{mentionGroupId}/members` | Remove channel mention group members | `removeChannelMentionGroupMembers` |
| GET | `/chat/channels/{channelId}/mention_group/{mentionGroupId}/members` | List the members of a mention group | `listTheMembersOfMentionGroup` |
| POST | `/chat/channels/{channelId}/mention_group/{mentionGroupId}/members` | Add channel members to a mention group | `addAChannelMembersToMentionGroup` |

### Chat Channels

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/chat/activities/channels` | List channel activity logs | `listAllChannelActivityLogs` |
| PATCH | `/chat/channels/events` | Perform operations on channels | `PerformOperationsOnChannels` |
| DELETE | `/chat/channels/{channelId}` | Delete a channel | `deleteUserLevelChannel` |
| GET | `/chat/channels/{channelId}` | Get a channel | `getUserLevelChannel` |
| PATCH | `/chat/channels/{channelId}` | Update a channel | `updateUserLevelChannel` |
| DELETE | `/chat/channels/{channelId}/members` | Batch remove members from a channel | `batchRemoveChannelMembers` |
| GET | `/chat/channels/{channelId}/members` | List channel members | `listUserLevelChannelMembers` |
| POST | `/chat/channels/{channelId}/members` | Invite channel members | `InviteUserLevelChannelMembers` |
| GET | `/chat/channels/{channelId}/members/groups` | List channel members (Groups) | `listChannelMembersGroups` |
| POST | `/chat/channels/{channelId}/members/groups` | Invite channel members (Groups) | `inviteChannelMembersGroups` |
| DELETE | `/chat/channels/{channelId}/members/groups/{groupId}` | Remove a member (group) | `removeAMemberGroup` |
| DELETE | `/chat/channels/{channelId}/members/me` | Leave a channel | `leaveChannel` |
| POST | `/chat/channels/{channelId}/members/me` | Join a channel | `joinChannel` |
| DELETE | `/chat/channels/{channelId}/members/{identifier}` | Remove a member | `removeAUserLevelChannelMember` |
| GET | `/chat/users/{userId}/channels` | List user's channels | `getChannels` |
| POST | `/chat/users/{userId}/channels` | Create a channel | `createChannel` |

### Chat Channels (Account-level)

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/chat/channels` | List account's public channels | `getAccountChannels` |
| POST | `/chat/channels/search` | Search user's or account's channels | `searchChannels` |
| GET | `/chat/channels/{channelId}/activities` | List channel activity logs | `listChannelActivityLogs` |
| GET | `/chat/channels/{channelId}/retention` | Get retention policy of a channel | `getChannelRetention` |
| PATCH | `/chat/channels/{channelId}/retention` | Update retention policy of a channel | `updateChannelRetention` |
| DELETE | `/chat/users/{userId}/channels` | Batch delete channels | `batchDeleteChannelsAccountLevel` |
| DELETE | `/chat/users/{userId}/channels/{channelId}` | Delete a channel | `deleteChannel` |
| GET | `/chat/users/{userId}/channels/{channelId}` | Get a channel | `getChannel` |
| PATCH | `/chat/users/{userId}/channels/{channelId}` | Update a channel | `updateChannel` |
| DELETE | `/chat/users/{userId}/channels/{channelId}/admins` | Batch demote channel administrators | `batchDemoteChannelAdministrators` |
| GET | `/chat/users/{userId}/channels/{channelId}/admins` | List channel administrators | `listChannelAdministrators` |
| POST | `/chat/users/{userId}/channels/{channelId}/admins` | Promote channel members to administrators | `promoteChannelMembersAsAdmin` |
| DELETE | `/chat/users/{userId}/channels/{channelId}/members` | Batch remove members from a user's channel | `batchRemoveUserChannelMembers` |
| GET | `/chat/users/{userId}/channels/{channelId}/members` | List channel members | `listChannelMembers` |
| POST | `/chat/users/{userId}/channels/{channelId}/members` | Invite channel members | `inviteChannelMembers` |
| DELETE | `/chat/users/{userId}/channels/{channelId}/members/{identifier}` | Remove a member | `removeAChannelMember` |

### Chat Emoji

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/chat/emoji` | List custom emojis | `listCustomEmojis` |
| POST | `/chat/emoji/files` | Add a custom emoji | `addACustomEmoji` |
| DELETE | `/chat/emoji/{fileId}` | Delete a custom emoji | `DeleteCustomEmoji` |

### Chat Files

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/chat/files/{fileId}` | Delete a chat file | `deleteChatFile` |
| GET | `/chat/files/{fileId}` | Get file info | `getFileInfo` |
| POST | `/chat/users/{userId}/files` | Upload a chat file | `uploadAChatFile` |
| POST | `/chat/users/{userId}/messages/files` | Send a chat file | `sendChatFile` |

### Chat Messages

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| PATCH | `/chat/channel/message/events` | Perform operations on the message of channel | `PerformMessageOfChannel` |
| GET | `/chat/channels/{channelId}/pinned` | List pinned history messages of channel | `listChannelPinnedMessages` |
| GET | `/chat/forwarded_message/{forwardId}` | Get a forwarded message | `getForwardedMessage` |
| GET | `/chat/messages/bookmarks` | List bookmarks | `fetchBookmarks` |
| PATCH | `/chat/messages/bookmarks` | Add or remove a bookmark | `addOrRemoveABookmark` |
| GET | `/chat/messages/schedule` | List scheduled messages | `listScheduledMessages` |
| DELETE | `/chat/messages/schedule/{draftId}` | Delete a scheduled message | `deleteScheduleMessage` |
| GET | `/chat/users/{userId}/messages` | List user's chat messages | `getChatMessages` |
| POST | `/chat/users/{userId}/messages` | Send a chat message | `sendaChatMessage` |
| DELETE | `/chat/users/{userId}/messages/{messageId}` | Delete a message | `deleteChatMessage` |
| GET | `/chat/users/{userId}/messages/{messageId}` | Get a message | `getChatMessage` |
| PUT | `/chat/users/{userId}/messages/{messageId}` | Update a message | `editMessage` |
| PATCH | `/chat/users/{userId}/messages/{messageId}/emoji_reactions` | React to a chat message | `reactMessage` |
| PATCH | `/chat/users/{userId}/messages/{messageId}/status` | Mark message read or unread | `markMessage` |
| GET | `/chat/users/{userId}/messages/{messageId}/thread` | Retrieve a thread | `retrieveThread` |

### Chat Migration

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/chat/migration/channels/{channelId}/members` | Migrate channel members | `MigrateChannelMembers` |
| POST | `/chat/migration/emoji_reactions` | Migrate chat message reactions | `MigrateChatMessageReactions` |
| GET | `/chat/migration/mappings/channels` | Get migrated Zoom channel IDs | `getMigrationChannelsMapping` |
| GET | `/chat/migration/mappings/users` | Get migrated Zoom user IDs | `getMigrationUsersMapping` |
| POST | `/chat/migration/messages` | Migrate chat messages | `MigrateChatMessages` |
| POST | `/chat/migration/users/{identifier}/channels` | Migrate a chat channel | `MigrateAChatChannel` |
| POST | `/chat/migration/users/{identifier}/events` | Migrate 1:1 conversation or channel operations | `Migrate1:1ConversationOrChannelOperations` |

### Chat Reminder

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/chat/messages/{messageId}/reminder` | Delete a reminder for a message | `deleteReminderForMessage` |
| POST | `/chat/messages/{messageId}/reminder` | Create a reminder message | `createReminderForMessage` |
| GET | `/chat/reminder` | List reminders | `listReminders` |

### Chat Sessions

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| PATCH | `/chat/users/{userId}/events` | Star or unstar a channel or contact user | `starUnstarChannelContact` |
| GET | `/chat/users/{userId}/sessions` | List a user's chat sessions | `getChatSessions` |

### Contacts

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/chat/users/me/contacts` | List user's contacts | `getUserContacts` |
| GET | `/chat/users/me/contacts/{identifier}` | Get user's contact details | `getUserContact` |
| GET | `/contacts` | Search company contacts | `searchCompanyContacts` |

### IM Chat

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/im/users/me/chat/messages` | Send IM messages | `sendimmessages` |

### IM Groups

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/im/groups` | List IM directory groups | `imGroups` |
| POST | `/im/groups` | Create an IM directory group | `imGroupCreate` |
| DELETE | `/im/groups/{groupId}` | Delete an IM directory group | `imGroupDelete` |
| GET | `/im/groups/{groupId}` | Retrieve an IM directory group | `imGroup` |
| PATCH | `/im/groups/{groupId}` | Update an IM directory group | `imGroupUpdate` |
| GET | `/im/groups/{groupId}/members` | List IM directory group members | `imGroupMembers` |
| POST | `/im/groups/{groupId}/members` | Add IM directory group members | `imGroupMembersCreate` |
| DELETE | `/im/groups/{groupId}/members/{memberId}` | Delete IM directory group member | `imGroupMembersDelete` |

### Invitations

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/chat/users/{userId}/invitations` | Send new contact invitation | `sendNewContactInvitation` |

### Legal Hold

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/chat/legalhold/matters` | List legal hold matters | `listLegalHoldMatters` |
| POST | `/chat/legalhold/matters` | Add a legal hold matter | `addLegalHoldMatter` |
| DELETE | `/chat/legalhold/matters/{matterId}` | Delete legal hold matters | `deleteLegalHoldMatters` |
| PATCH | `/chat/legalhold/matters/{matterId}` | Update legal hold matter | `updateLegalHoldMatter` |
| GET | `/chat/legalhold/matters/{matterId}/files` | List legal hold files by given matter | `listLegalHoldFiles` |
| GET | `/chat/legalhold/matters/{matterId}/files/download` | Download legal hold files for given matter | `downloadLegalHoldFiles` |

### Reports

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/report/chat/sessions` | Get chat sessions reports | `reportChatSessions` |
| GET | `/report/chat/sessions/{sessionId}` | Get chat message reports | `reportChatMessages` |

### Shared Spaces

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/chat/spaces` | List shared spaces | `listSharedSpaces` |
| POST | `/chat/spaces` | Create a shared space | `createSpace` |
| DELETE | `/chat/spaces/{spaceId}` | Delete a shared space | `deleteSpace` |
| GET | `/chat/spaces/{spaceId}` | Get a shared space | `getASharedSpace` |
| PATCH | `/chat/spaces/{spaceId}` | Update shared space settings | `updateSharedSpaceSettings` |
| DELETE | `/chat/spaces/{spaceId}/admins` | Demote shared space administrators to members | `demoteSpaceAdmins` |
| POST | `/chat/spaces/{spaceId}/admins` | Promote shared space members to administrators | `promoteSpaceMembers` |
| GET | `/chat/spaces/{spaceId}/channels` | List shared space channels | `listSharedSpaceChannels` |
| PATCH | `/chat/spaces/{spaceId}/channels` | Move shared space channels | `updateSharedSpaceChannels` |
| DELETE | `/chat/spaces/{spaceId}/members` | Remove members from a shared space | `deleteSpaceMembers` |
| GET | `/chat/spaces/{spaceId}/members` | List shared space members | `listSharedSpaceMembers` |
| POST | `/chat/spaces/{spaceId}/members` | Add members to a shared space | `addSpaceMembers` |
| PATCH | `/chat/spaces/{spaceId}/owner` | Transfer shared space ownership | `transferSpaceOwner` |
````

</details>
