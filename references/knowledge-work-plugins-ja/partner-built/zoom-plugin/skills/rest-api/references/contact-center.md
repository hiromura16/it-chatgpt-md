# ZoomコンタクトセンターAPI

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/contact-center.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/contact-center.md`

# ZoomコンタクトセンターAPI

コンタクトセンターの認証エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/contact-center/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 278 |
| パステンプレート | 157 |
| 投稿ナビゲーション | 25 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| アドレス帳 | 21 |
| エージェントステータス | 5 |
| 資産運用会社 | 12 |
| コールコントロール | 3 |
| キャンペーン | 21 |
| 処分 | 10 |
| 参加条件 | 8 |
| フロー | 11 |
| 受信トレイ | 18 |
| ログアウト | 5 |
| メーリング | 1 |
| 補足 | 4 |
| 営業期間 | 14 |
| キュー | 35 |
| レコーディング | 4 |
| 地域別 | 7 |
| V2(CX Analytics)のレポート | 11 |
| レポート(レガシーレポート) | 7 |
| 役割の | 10 |
| ルーティングプロファイル | 10 |
| スキル | 11 |
| SMS | 1 |
| チーム | 14 |
| ユーザー | 22 |
| 変数 | 13 |

## タグによるエンドポイント

### アドレス帳

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/address_books` | リストアドレス帳 | `listAddressBooks` |
| POST | `/contact_center/address_books` | アドレス帳を作成する | `createAddressBook` |
| GET | `/contact_center/address_books/contacts/{contactId}/custom_fields` | コンタクトのカスタムフィールドをリスト | `ListContactCustomFields` |
| GET | `/contact_center/address_books/custom_fields` | アドレス帳のカスタムフィールドをリストする | `Listaddressbookcustomfields` |
| POST | `/contact_center/address_books/custom_fields` | アドレス帳カスタムフィールドを作成する | `Createacustomfield` |
| DELETE | `/contact_center/address_books/custom_fields/{customFieldId}` | アドレス帳カスタムフィールドを削除します | `Deleteancustomfield` |
| GET | `/contact_center/address_books/custom_fields/{customFieldId}` | アドレス帳のカスタムフィールドを取得する | `Getaaddressbookcustomfield` |
| PATCH | `/contact_center/address_books/custom_fields/{customFieldId}` | アドレス帳カスタムフィールドの更新 | `Updateacustomfield` |
| GET | `/contact_center/address_books/units` | リストアドレス帳ユニット | `listUnits` |
| POST | `/contact_center/address_books/units` | アドレス帳ユニットを作成する | `createUnit` |
| DELETE | `/contact_center/address_books/units/{unitId}` | アドレス帳ユニットの削除 | `deleteUnit` |
| GET | `/contact_center/address_books/units/{unitId}` | アドレス帳ユニットを入手 | `getUnit` |
| PATCH | `/contact_center/address_books/units/{unitId}` | アドレス帳ユニットの更新 | `updateUnit` |
| DELETE | `/contact_center/address_books/{addressBookId}` | アドレス帳を削除します。 | `deleteAddressBook` |
| GET | `/contact_center/address_books/{addressBookId}` | アドレス帳を取得する | `getAddressBook` |
| PATCH | `/contact_center/address_books/{addressBookId}` | アドレス帳の更新 | `updateAddressBook` |
| GET | `/contact_center/address_books/{addressBookId}/contacts` | リストアドレス帳連絡先 | `listContacts` |
| POST | `/contact_center/address_books/{addressBookId}/contacts` | アドレス帳の連絡先を作成する | `createContact` |
| DELETE | `/contact_center/address_books/{addressBookId}/contacts/{contactId}` | アドレス帳の連絡先を削除します。 | `contactDelete` |
| GET | `/contact_center/address_books/{addressBookId}/contacts/{contactId}` | アドレス帳の連絡先を取得する | `getContact` |
| PATCH | `/contact_center/address_books/{addressBookId}/contacts/{contactId}` | アドレス帳の連絡先を更新する | `updateContact` |

### エージェントステータス

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/system_statuses` | リストシステムの状態 | `listSystemStatus` |
| POST | `/contact_center/system_statuses` | システムステータスを作成する | `createSystemStatus` |
| DELETE | `/contact_center/system_statuses/{statusId}` | システムステータスの削除 | `deleteSystemStatus` |
| GET | `/contact_center/system_statuses/{statusId}` | システムステータスの取得 | `getAStatus` |
| PATCH | `/contact_center/system_statuses/{statusId}` | システムステータスの更新 | `updateSystemStatus` |

### 資産運用会社

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/asset_library/assets` | リストアセット | `listAssets` |
| POST | `/contact_center/asset_library/assets` | アセットを作成する | `createAnAsset` |
| DELETE | `/contact_center/asset_library/assets/{assetId}` | アセットを削除する | `deleteAnAsset` |
| GET | `/contact_center/asset_library/assets/{assetId}` | アセットを取得する | `getAnAsset` |
| PATCH | `/contact_center/asset_library/assets/{assetId}` | アセットを更新する | `updateAnAsset` |
| POST | `/contact_center/asset_library/assets/{assetId}/duplicate` | 資産を複製する | `duplicateAnAsset` |
| DELETE | `/contact_center/asset_library/assets/{assetId}/items` | アセットアイテムの削除 | `Deleteassetitems` |
| GET | `/contact_center/asset_library/categories` | 資産のカテゴリー | `listAssetCategories` |
| POST | `/contact_center/asset_library/categories` | アセットカテゴリを作成する | `createAnAssetCategory` |
| DELETE | `/contact_center/asset_library/categories/{categoryId}` | アセットカテゴリの削除 | `deleteAnAssetCategory` |
| GET | `/contact_center/asset_library/categories/{categoryId}` | アセットカテゴリを取得する | `getAnAssetCategory` |
| PATCH | `/contact_center/asset_library/categories/{categoryId}` | アセットカテゴリの更新 | `updateAnAssetCategory` |

### コールコントロール

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| PUT | `/contact_center/engagements/{engagementId}/recording/{command}` | エンゲージメントの記録をコントロール | `engagementRecordingControl` |
| POST | `/contact_center/users/{userId}/commands` | ユーザのコマンド制御 | `userControl` |
| GET | `/contact_center/users/{userId}/devices` | ユーザーのデバイスをリストする | `Listuserdevices` |

### キャンペーン

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/outbound_campaign/campaigns` | リストアウトバウンドキャンペーン | `listOutboundCampaigns` |
| POST | `/contact_center/outbound_campaign/campaigns` | アウトバウンドキャンペーンの作成 | `createOutboundCampaign` |
| DELETE | `/contact_center/outbound_campaign/campaigns/{campaignId}` | アウトバウンドキャンペーンの削除 | `deleteOutboundCampaign` |
| GET | `/contact_center/outbound_campaign/campaigns/{campaignId}` | アウトバウンドキャンペーンをゲット | `getOutboundCampaign` |
| PATCH | `/contact_center/outbound_campaign/campaigns/{campaignId}` | アウトバウンドキャンペーンの更新 | `updateOutboundCampaign` |
| PATCH | `/contact_center/outbound_campaign/campaigns/{campaignId}/status` | アウトバウンドキャンペーンステータスを更新 | `Updateanoutboundcampaignstatus` |
| GET | `/contact_center/outbound_campaign/contact_lists` | キャンペーン連絡先リスト | `listCampaignContactLists` |
| PATCH | `/contact_center/outbound_campaign/contact_lists` | バッチ更新キャンペーンの連絡先リスト | `Batchupdatecampaigncontactlists` |
| POST | `/contact_center/outbound_campaign/contact_lists` | キャンペーン連絡先リストを作成する | `createCampaignContactList` |
| DELETE | `/contact_center/outbound_campaign/contact_lists/{contactListId}` | キャンペーンの連絡先リストを削除します。 | `deleteCampaignContactList` |
| GET | `/contact_center/outbound_campaign/contact_lists/{contactListId}` | キャンペーンの連絡先リストを入手する | `getCampaignContactList` |
| PATCH | `/contact_center/outbound_campaign/contact_lists/{contactListId}` | キャンペーン連絡先リストを更新する | `updateCampaignContactList` |
| GET | `/contact_center/outbound_campaign/contact_lists/{contactListId}/contacts` | キャンペーン連絡先リストの連絡先を一覧表示する | `listCampaignContactListContacts` |
| PATCH | `/contact_center/outbound_campaign/contact_lists/{contactListId}/contacts` | キャンペーン連絡先リストに連絡先のバッチを更新する | `Updateabatchofcontactsonacampaigncontactlist` |
| POST | `/contact_center/outbound_campaign/contact_lists/{contactListId}/contacts` | キャンペーン連絡先リストの連絡先を作成する | `createCampaignContactListContact` |
| DELETE | `/contact_center/outbound_campaign/contact_lists/{contactListId}/contacts/{contactId}` | キャンペーン連絡先リストの連絡先を削除します | `deleteCampaigncontactListContact` |
| GET | `/contact_center/outbound_campaign/contact_lists/{contactListId}/contacts/{contactId}` | キャンペーン連絡先リストの連絡先を取得する | `getCampaignContactListContact` |
| PATCH | `/contact_center/outbound_campaign/contact_lists/{contactListId}/contacts/{contactId}` | キャンペーン連絡先リストに連絡先を更新する | `updateCampaignContactListContact` |
| DELETE | `/contact_center/outbound_campaign/dnc_lists/{dncListId}/phones` | キャンペーンDNCリストの電話を削除 | `batchDeleteCampaignDncListPhone` |
| GET | `/contact_center/outbound_campaign/dnc_lists/{dncListId}/phones` | キャンペーンDNCの電話番号をリストする | `listCampaignDncListPhones` |
| POST | `/contact_center/outbound_campaign/dnc_lists/{dncListId}/phones` | バッチはキャンペーンDNCリストの携帯電話を作成します | `batchCreateCampaignDncListPhones` |

### 処分

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/dispositions` | リストの処分 | `listDispositions` |
| POST | `/contact_center/dispositions` | 処分を作成する | `createDisposition` |
| GET | `/contact_center/dispositions/sets` | リストの処分セット | `listSets` |
| POST | `/contact_center/dispositions/sets` | ディスポジションセットを作成する | `createSet` |
| DELETE | `/contact_center/dispositions/sets/{dispositionSetId}` | 処分セットを削除します | `deleteSet` |
| GET | `/contact_center/dispositions/sets/{dispositionSetId}` | 処分セットを入手する | `getSet` |
| PATCH | `/contact_center/dispositions/sets/{dispositionSetId}` | 処分セットを更新する | `updateSet` |
| DELETE | `/contact_center/dispositions/{dispositionId}` | 処分を削除する | `deleteDisposition` |
| GET | `/contact_center/dispositions/{dispositionId}` | 処分を得る | `getDisposition` |
| PATCH | `/contact_center/dispositions/{dispositionId}` | 処分の更新 | `updateDisposition` |

### 参加条件

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/contact_center/engagement` | エンゲージメントの開始 | `Startworkitemengagement` |
| GET | `/contact_center/engagements` | リストのエンゲージメント | `listEngagements` |
| GET | `/contact_center/engagements/{engagementId}` | エンゲージメントを得る | `getEngagement` |
| PATCH | `/contact_center/engagements/{engagementId}` | エンゲージメントの更新 | `updateEngagement` |
| GET | `/contact_center/engagements/{engagementId}/attachments` | エンゲージメントの添付ファイルを入手 | `ListAttachments` |
| GET | `/contact_center/engagements/{engagementId}/events` | エンゲージメントイベントをゲット | `getEngagementEvents` |
| GET | `/contact_center/engagements/{engagementId}/recordings/status` | エンゲージメント記録のステータスを把握 | `EngagementRecordingStatus` |
| GET | `/contact_center/engagements/{engagementId}/survey` | エンゲージメントのアンケートをゲット | `getEngagementSurvey` |

### フロー

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/flows` | リストフロー | `listFlows` |
| POST | `/contact_center/flows` | フローをインポートする | `ImportFlow` |
| DELETE | `/contact_center/flows/{flowId}` | フローを削除 | `DeleteFlow` |
| GET | `/contact_center/flows/{flowId}` | 流れを得られる | `getAFlow` |
| PATCH | `/contact_center/flows/{flowId}` | フローを編集する | `EditFlow` |
| DELETE | `/contact_center/flows/{flowId}/entry_points` | フローエントリポイントを削除します。 | `RemoveFlowEntryPoints` |
| GET | `/contact_center/flows/{flowId}/entry_points` | リストフローのエントリーポイント | `ListFlowEntryPoints` |
| POST | `/contact_center/flows/{flowId}/entry_points` | フローエントリ ポイントを追加 | `AddFlowEntryPoints` |
| GET | `/contact_center/flows/{flowId}/export` | フローをエクスポートする | `ExportFlow` |
| PUT | `/contact_center/flows/{flowId}/publish` | フローを公開する | `PublishFlow` |
| GET | `/contact_center/flows_entry_points` | エントリーポイントをリストする | `ListentryPoints` |

### 受信トレイ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/contact_center/inboxes` | 受信トレイを削除 | `inboxesDelete` |
| GET | `/contact_center/inboxes` | リスト受信トレイ | `listInbox` |
| POST | `/contact_center/inboxes` | 受信トレイを作成する | `inboxCreate` |
| DELETE | `/contact_center/inboxes/messages` | 受信トレイメッセージの削除 | `inboxesMessagesDelete` |
| GET | `/contact_center/inboxes/messages` | アカウントの受信トレイメッセージのリスト | `listInboxesMessages` |
| GET | `/contact_center/inboxes/{inboxId}` | 受信トレイを入手 | `getInbox` |
| PATCH | `/contact_center/inboxes/{inboxId}` | 受信トレイを更新する | `inboxUpdate` |
| PATCH | `/contact_center/inboxes/{inboxId}/email_notification` | 受信トレイのメール通知を更新する | `Updateaninboxemailnotification` |
| GET | `/contact_center/inboxes/{inboxId}/email_notifications` | 受信トレイメール通知リストを入手 | `Getinboxemailnotificationlist` |
| DELETE | `/contact_center/inboxes/{inboxId}/messages` | 受信トレイのメッセージを削除します。 | `inboxMessagesDelete` |
| GET | `/contact_center/inboxes/{inboxId}/messages` | 受信トレイのメッセージのリスト | `listInboxMessages` |
| DELETE | `/contact_center/inboxes/{inboxId}/messages/{messageId}` | 受信トレイメッセージの削除 | `inboxMessageDelete` |
| DELETE | `/contact_center/inboxes/{inboxId}/queues` | 受信トレイのアクセスキューを削除します。 | `unassignInboxQueues` |
| GET | `/contact_center/inboxes/{inboxId}/queues` | 受信トレイのアクセスキューを取得する | `listInboxQueues` |
| POST | `/contact_center/inboxes/{inboxId}/queues` | 受信トレイのアクセスキューを割り当てる | `assignInboxQueues` |
| DELETE | `/contact_center/inboxes/{inboxId}/users` | 受信トレイのアクセスを解除する | `unassignInboxUsers` |
| GET | `/contact_center/inboxes/{inboxId}/users` | 受信トレイのユーザーを取得する | `listInboxUsers` |
| POST | `/contact_center/inboxes/{inboxId}/users` | 受信トレイのアクセスユーザを割り当てる | `assignInboxUsers` |

### ログアウト

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/email/messages` | 電子メールメッセージ履歴を一覧表示する | `getEmailMessageHistory` |
| GET | `/contact_center/messaging/messages` | リストメッセージ履歴 | `getMessageHistory` |
| GET | `/contact_center/sms` | SMS ログをリスト | `listSMS` |
| GET | `/contact_center/voice_calls` | 音声通話ログを一覧表示 | `listVoiceCall` |
| GET | `/contact_center/work_item/messages` | 作品のメッセージ履歴をリストする | `getWorkItemMessageHistory` |

### メーリング

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/contact_center/messages` | メッセージを送信する | `SendaMessage` |

### 補足

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/engagements/notes` | リストノート | `notes` |
| GET | `/contact_center/engagements/{engagementId}/notes` | リストのエンゲージメントノート | `engagementNotes` |
| GET | `/contact_center/engagements/{engagementId}/notes/{noteId}` | メモを入手 | `getNote` |
| PATCH | `/contact_center/engagements/{engagementId}/notes/{noteId}` | ノートを更新する | `noteUpdate` |

### 営業期間

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/business_hours` | 営業時間一覧 | `listBusinessHours` |
| POST | `/contact_center/business_hours` | 業務時間の作成 | `businessHourCreate` |
| DELETE | `/contact_center/business_hours/{businessHourId}` | 業務時間削除 | `businessHourDelete` |
| GET | `/contact_center/business_hours/{businessHourId}` | 業務時間を取得する | `getABusinessHour` |
| PATCH | `/contact_center/business_hours/{businessHourId}` | 営業時間の更新 | `businessHourUpdate` |
| GET | `/contact_center/business_hours/{businessHourId}/flows` | 業務時間の流れを一覧表示 | `listBusinessHourFlows` |
| GET | `/contact_center/business_hours/{businessHourId}/queues` | 業務時間列の一覧 | `listBusinessHourQueues` |
| GET | `/contact_center/closures` | リスト閉鎖 | `listClosures` |
| POST | `/contact_center/closures` | クロージャセットを作成する | `closuresSetCreate` |
| DELETE | `/contact_center/closures/{closureSetId}` | クロージャセットを削除します。 | `closureSetDelete` |
| GET | `/contact_center/closures/{closureSetId}` | クロージャセットを入手 | `getAClosureSet` |
| PATCH | `/contact_center/closures/{closureSetId}` | クロージャセットの更新 | `closureSetUpdate` |
| GET | `/contact_center/closures/{closureSetId}/flows` | クロージャのフローをリスト | `listClosureSetFlows` |
| GET | `/contact_center/closures/{closureSetId}/queues` | クロージャのキューをリストする | `listClosureSetQueues` |

### キュー

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/queue_templates` | キューテンプレートの一覧 | `Listqueuetemplates` |
| GET | `/contact_center/queue_templates/{queueTemplateId}` | キューテンプレートを入手 | `getQueueTemplate` |
| GET | `/contact_center/queues` | リストキュー | `listQueues` |
| POST | `/contact_center/queues` | キューを作成する | `queueCreate` |
| DELETE | `/contact_center/queues/batch` | バッチ削除キュー | `Batchdeletequeues` |
| POST | `/contact_center/queues/batch` | バッチはテンプレートでキューを作成します | `Batchcreatequeueswithatemplate` |
| DELETE | `/contact_center/queues/{queueId}` | キューを削除 | `queueDelete` |
| GET | `/contact_center/queues/{queueId}` | キューを取得する | `getAQueue` |
| PATCH | `/contact_center/queues/{queueId}` | キューを更新する | `queueUpdate` |
| GET | `/contact_center/queues/{queueId}/agents` | キューエージェントをリストする | `getQueueAgents` |
| POST | `/contact_center/queues/{queueId}/agents` | キューエージェントを割り当てる | `assignQueueAgents` |
| DELETE | `/contact_center/queues/{queueId}/agents/{userId}` | キューエージェントを割り当てる | `deleteQueueAgent` |
| PATCH | `/contact_center/queues/{queueId}/agents/{userId}` | キューエージェントを更新する | `updateQueueAgent` |
| GET | `/contact_center/queues/{queueId}/dispositions` | リストキューの処分 | `getQueueDispositions` |
| POST | `/contact_center/queues/{queueId}/dispositions` | キューの異議を割り当てる | `assignQueueDispositions` |
| GET | `/contact_center/queues/{queueId}/dispositions/sets` | リストキューの異議セット | `getQueueDispositionSets` |
| POST | `/contact_center/queues/{queueId}/dispositions/sets` | キューの異議を割り当てるセット | `assignQueueDispositionSets` |
| DELETE | `/contact_center/queues/{queueId}/dispositions/sets/{dispositionSetId}` | キューの異議を解除するセット | `deleteQueueDispositionSet` |
| DELETE | `/contact_center/queues/{queueId}/dispositions/{dispositionId}` | キューの異議を解除 | `deleteQueueDisposition` |
| PATCH | `/contact_center/queues/{queueId}/interrupt` | キューの割込み設定を更新する | `updateQueueInterrupts` |
| DELETE | `/contact_center/queues/{queueId}/interrupt_menu` | キューの割込みメニューの設定を削除します | `deleteQueueInterruptMenu` |
| POST | `/contact_center/queues/{queueId}/interrupt_menu` | キューメニューを割込み、割込み | `assignQueueMenuBasedInterrupt` |
| GET | `/contact_center/queues/{queueId}/operating_hours` | キューの稼働時間を取得する | `getAQueueOperatingHours` |
| PATCH | `/contact_center/queues/{queueId}/operating_hours` | キューの稼働時間を更新する | `QueueOperatingHoursUpdate` |
| DELETE | `/contact_center/queues/{queueId}/recordings` | キューの記録を削除 | `deleteQueueRecordings` |
| GET | `/contact_center/queues/{queueId}/recordings` | リストキューの録画 | `listQueueRecordings` |
| DELETE | `/contact_center/queues/{queueId}/scheduled_callbacks/attendees/{attendeeId}` | スケジュールされたコールバックイベントから参加者を削除 | `Deleteascheduledcallbackforanattendee` |
| POST | `/contact_center/queues/{queueId}/scheduled_callbacks/events` | キューにコールバックをスケジュールする | `Scheduleacallbackonaqueue` |
| GET | `/contact_center/queues/{queueId}/scheduled_callbacks/supportive_slots` | キューのスケジュールされたコールバックの可用性をリストする | `Listqueuescheduledcallbacksavailability` |
| GET | `/contact_center/queues/{queueId}/supervisors` | リストキューのスーパーバイザー | `getQueueSupervisors` |
| POST | `/contact_center/queues/{queueId}/supervisors` | キューのスーパーバイザーを割り当てる | `assignQueueSupervisors` |
| DELETE | `/contact_center/queues/{queueId}/supervisors/{userId}` | キューのスーパーバイザーを割り当てる | `deleteQueueSupervisor` |
| DELETE | `/contact_center/queues/{queueId}/teams` | 複数のチームをキューに入れない | `batchDeleteQueueTeams` |
| POST | `/contact_center/queues/{queueId}/teams` | キューチームを割り当てる | `assignQueueTeams` |
| DELETE | `/contact_center/queues/{queueId}/teams/{teamId}` | キューチームを割り当てる | `deleteQueueTeam` |

### レコーディング

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/contact_center/engagements/{engagementId}/recordings` | エンゲージメントの記録を削除 | `deleteEngagementRecordings` |
| GET | `/contact_center/engagements/{engagementId}/recordings` | リストのエンゲージメント録音 | `listEngagementRecordings` |
| GET | `/contact_center/recordings` | リスト録画 | `listRecordings` |
| DELETE | `/contact_center/recordings/{recordingId}` | 録画を削除 | `deleteRecording` |

### 地域別

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/regions` | リスト地域 | `ListRegions` |
| POST | `/contact_center/regions` | 地域を作る | `CreateARegion` |
| DELETE | `/contact_center/regions/{regionId}` | 地域を削除 | `DeleteARegion` |
| GET | `/contact_center/regions/{regionId}` | 地域を手に入れよう | `GetARegion` |
| PATCH | `/contact_center/regions/{regionId}` | 地域をアップデートする | `UpdateARegion` |
| GET | `/contact_center/regions/{regionId}/users` | 地域のユーザーをリスト | `ListRegion'sUsers` |
| POST | `/contact_center/regions/{regionId}/users` | ユーザを地域に割り当てる | `AssignUsersToARegion` |

### V2(CX Analytics)のレポート

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/analytics/dataset/historical/agent_performance` | 過去のエージェントのパフォーマンスデータセットデータをリスト | `Listhistoricalagentperformancedatasetdata` |
| GET | `/contact_center/analytics/dataset/historical/agent_timecard` | 過去のエージェントタイムカードのデータセットデータのリスト | `Listhistoricalagenttimecarddatasetdata` |
| GET | `/contact_center/analytics/dataset/historical/disposition` | 履歴的な処分データセットデータをリストする | `Listhistoricaldispositiondatasetdata` |
| GET | `/contact_center/analytics/dataset/historical/engagement` | 履歴エンゲージメントデータセットのデータのリスト | `Listengagementdatasetdata` |
| GET | `/contact_center/analytics/dataset/historical/expert_assist` | 履歴エキスパートがデータセットデータをサポート | `Listexpertassistdatasetdata` |
| GET | `/contact_center/analytics/dataset/historical/flow_performance` | 履歴フローのパフォーマンスデータセットデータをリスト | `Listhistoricalflowperformancedatasetdata` |
| GET | `/contact_center/analytics/dataset/historical/outbound_dialer_performance` | 過去のアウトバウンドダイアラーパフォーマンスデータセットデータをリスト | `Listhistoricaloutbounddialerperformancedatasetdata` |
| GET | `/contact_center/analytics/dataset/historical/queue_performance` | 履歴キューのパフォーマンスデータセットデータをリスト | `Listhistoricalqueueperformancedatasetdata` |
| GET | `/contact_center/analytics/log/historical/engagement` | 履歴エンゲージメントログデータのリスト | `Listhistoricalengagementlogs` |
| GET | `/contact_center/analytics/log/historical/journey` | 歴史あるZoomの電話をコンタクトセンターコールの旅データにリスト | `ListhistoricalZoomphonetozcccalljourneydata` |
| GET | `/contact_center/reports/operation_logs` | リスト操作ログ | `listOperationLogs` |

### レポート(レガシーレポート)

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/analytics/agents/leg_metrics` | リストエージェントのレッグレポート | `listAgentLegMetric` |
| GET | `/contact_center/analytics/agents/status_history` | リストエージェントのステータス履歴レポート | `listAgentStatusHistory` |
| GET | `/contact_center/analytics/agents/time_sheets` | リストエージェントのタイムシートレポート | `listAgentTimeSheet` |
| GET | `/contact_center/analytics/historical/details/metrics` | 過去の詳細なレポートをリスト | `listHistoricalDetailMetric` |
| GET | `/contact_center/analytics/historical/queues/agents/metrics` | キューによる履歴エージェントのレポートを一覧表示 | `listQueueAgentsMetrics` |
| GET | `/contact_center/analytics/historical/queues/metrics` | 履歴キューレポートをリストする | `listHistoricalQueueMetric` |
| GET | `/contact_center/analytics/historical/queues/{queueId}/agents/metrics` | 履歴キューのエージェントレポートをリスト | `listQueueAgentMetric` |

### 役割の

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/roles` | リストロール | `listRoles` |
| POST | `/contact_center/roles` | ロールを作成する | `createRole` |
| POST | `/contact_center/roles/duplicate` | 役割を重複する | `Duplicatearole` |
| DELETE | `/contact_center/roles/{roleId}` | 役割の削除 | `deleteRole` |
| GET | `/contact_center/roles/{roleId}` | 役割を身につける | `getRole` |
| PATCH | `/contact_center/roles/{roleId}` | 役割を更新する | `updateRole` |
| DELETE | `/contact_center/roles/{roleId}/privileges` | ロール権限の削除 | `Deleteroleprivileges` |
| GET | `/contact_center/roles/{roleId}/users` | 役割のユーザーをリストする | `getRoleUsers` |
| POST | `/contact_center/roles/{roleId}/users` | 役割を割り当てる | `assignRoleUsers` |
| DELETE | `/contact_center/roles/{roleId}/users/{userId}` | 役割を割り当てる | `deleteRoleUser` |

### ルーティングプロファイル

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/agent_routing_profiles` | リストエージェントルーティングプロファイル | `Listagentroutingprofiles` |
| POST | `/contact_center/agent_routing_profiles` | エージェントルーティングプロファイルを作成する | `Createanagentroutingprofile` |
| DELETE | `/contact_center/agent_routing_profiles/{agentRoutingProfileId}` | エージェントのルーティングプロファイルを削除します。 | `Deleteanagentroutingprofile` |
| GET | `/contact_center/agent_routing_profiles/{agentRoutingProfileId}` | エージェントルーティングプロファイルを取得する | `getAgentRoutingProfile` |
| PATCH | `/contact_center/agent_routing_profiles/{agentRoutingProfileId}` | エージェントルーティングプロファイルの詳細を更新する | `Updateanagentroutingprofile'sdetails` |
| GET | `/contact_center/consumer_routing_profiles` | 消費者ルーティングプロファイルをリスト | `Listconsumerroutingprofiles` |
| POST | `/contact_center/consumer_routing_profiles` | 消費者ルーティングプロファイルを作成する | `Createaconsumerroutingprofile` |
| DELETE | `/contact_center/consumer_routing_profiles/{consumerRoutingProfileId}` | 消費者ルーティングプロファイルを削除します | `Deleteaconsumerroutingprofile` |
| GET | `/contact_center/consumer_routing_profiles/{consumerRoutingProfileId}` | 消費者ルーティングプロファイルを入手 | `Getaconsumerroutingprofile` |
| PATCH | `/contact_center/consumer_routing_profiles/{consumerRoutingProfileId}` | 消費者ルーティングプロファイルの詳細を更新 | `Updateaconsumerroutingprofile'sdetails` |

### スキル

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/skills` | リストスキル | `listSkills` |
| POST | `/contact_center/skills` | スキルを習得する | `skillCreate` |
| GET | `/contact_center/skills/categories` | スキルカテゴリーの一覧 | `listSkillCategory` |
| POST | `/contact_center/skills/categories` | スキルカテゴリを作成する | `SkillCategoryCreate` |
| DELETE | `/contact_center/skills/categories/{skillCategoryId}` | スキルカテゴリの削除 | `SkillCategoryDelete` |
| GET | `/contact_center/skills/categories/{skillCategoryId}` | スキルカテゴリを取得する | `getSkillCategory` |
| PATCH | `/contact_center/skills/categories/{skillCategoryId}` | スキルカテゴリの更新 | `SkillCategoryUpdate` |
| DELETE | `/contact_center/skills/{skillId}` | スキルの削除 | `skillDelete` |
| GET | `/contact_center/skills/{skillId}` | スキルを身につける | `getSkill` |
| PATCH | `/contact_center/skills/{skillId}` | スキルアップ | `skillNameUpdate` |
| GET | `/contact_center/skills/{skillId}/users` | スキルのユーザーをリストする | `listSkillUsers` |

### SMS

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/contact_center/sms` | SMS 送信 | `contactCenterSMS` |

### チーム

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/teams` | チームをリスト | `listTeams` |
| POST | `/contact_center/teams` | チームを作成する | `CreateTeam` |
| DELETE | `/contact_center/teams/{teamId}` | チームを削除 | `deleteTeam` |
| GET | `/contact_center/teams/{teamId}` | チームをゲット | `getTeamDetail` |
| PATCH | `/contact_center/teams/{teamId}` | チームをアップデート | `Updateateam` |
| DELETE | `/contact_center/teams/{teamId}/agents` | チームエージェントを割り当てる | `unassignTeamAgents` |
| GET | `/contact_center/teams/{teamId}/agents` | チームエージェントの一覧 | `listTeamAgents` |
| POST | `/contact_center/teams/{teamId}/agents` | チームエージェントの割り当て | `assignTeamAgents` |
| GET | `/contact_center/teams/{teamId}/children` | チームのメンバーの子チームをリストする | `getTeamChildTeams` |
| PATCH | `/contact_center/teams/{teamId}/move` | チームを移動 | `moveTeam` |
| GET | `/contact_center/teams/{teamId}/parents` | チーム内の親チームの一覧 | `getTeamParentTeams` |
| DELETE | `/contact_center/teams/{teamId}/supervisors` | チーム管理者をUnassign | `unassignTeamSupervisors` |
| GET | `/contact_center/teams/{teamId}/supervisors` | チーム・バイザーをリスト | `listTeamSupervisors` |
| POST | `/contact_center/teams/{teamId}/supervisors` | チームスーパーバイザーの割り当て | `assignTeamSupervisors` |

### ユーザー

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/contact_center/users` | バッチ削除ユーザープロファイル | `batchDeleteUsers` |
| GET | `/contact_center/users` | ユーザーのプロファイルをリスト | `users` |
| PATCH | `/contact_center/users` | バッチ更新ユーザープロファイル | `BatchUpdateUsers` |
| POST | `/contact_center/users` | ユーザーのプロファイルを作成する | `createUser` |
| POST | `/contact_center/users/batch` | バッチはユーザープロファイルを作成します | `BatchCreateUsers` |
| PATCH | `/contact_center/users/status` | バッチ更新ユーザの状態 | `Batchupdateuserstatus` |
| GET | `/contact_center/users/templates` | ユーザテンプレートをリストする | `ListUserTemplates` |
| POST | `/contact_center/users/templates` | ユーザーテンプレートを作成する | `createAUserTemplate` |
| DELETE | `/contact_center/users/templates/{templateId}` | ユーザテンプレートの削除 | `deleteAUserTemplate` |
| GET | `/contact_center/users/templates/{templateId}` | ユーザーテンプレートを入手 | `Getanusertemplate` |
| PATCH | `/contact_center/users/templates/{templateId}` | ユーザーテンプレートの更新 | `updateAUserTemplate` |
| DELETE | `/contact_center/users/{userId}` | ユーザーのプロファイルを削除します。 | `userDelete` |
| GET | `/contact_center/users/{userId}` | ユーザーのプロファイルを取得する | `userGet` |
| PATCH | `/contact_center/users/{userId}` | ユーザーのプロファイルを更新する | `userUpdate` |
| PATCH | `/contact_center/users/{userId}/opt_in_out_queues` | バッチはユーザーのキューをオプトアウトまたはオプトアウトします | `BatchOptInOrOutUserQueues` |
| GET | `/contact_center/users/{userId}/queues` | ユーザーのキューをリストする | `listUserQueues` |
| DELETE | `/contact_center/users/{userId}/recordings` | ユーザーの録画を削除 | `deleteUserRecordings` |
| GET | `/contact_center/users/{userId}/recordings` | ユーザーの録画をリストする | `listUserRecordings` |
| GET | `/contact_center/users/{userId}/skills` | ユーザーのスキルをリストする | `ListAUserSkills` |
| POST | `/contact_center/users/{userId}/skills` | ユーザーのスキルを割り当てる | `assignSkills` |
| DELETE | `/contact_center/users/{userId}/skills/{skillId}` | ユーザーのスキルを割り当てる | `deleteASkill` |
| PATCH | `/contact_center/users/{userId}/status` | ユーザーのステータスを更新する | `Updateauser'sstatus` |

### 変数

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/variable_logs` | 変数ログを一覧表示 | `listVariableLogs` |
| DELETE | `/contact_center/variable_logs/{variableLogId}` | 変数ログを削除します。 | `deleteVariableLog` |
| GET | `/contact_center/variable_logs/{variableLogId}` | 変数のログを取得する | `getVariableLog` |
| GET | `/contact_center/variables` | 変数をリスト | `variables` |
| POST | `/contact_center/variables` | 変数を作成する | `createVariable` |
| GET | `/contact_center/variables/groups` | 変数グループをリストする | `listVariableGroups` |
| POST | `/contact_center/variables/groups` | 変数グループを作成する | `createVariableGroup` |
| DELETE | `/contact_center/variables/groups/{variableGroupId}` | 変数グループを削除します。 | `DeleteGroup` |
| GET | `/contact_center/variables/groups/{variableGroupId}` | 変数グループを取得する | `getAVariableGroup` |
| PATCH | `/contact_center/variables/groups/{variableGroupId}` | 変数グループを更新する | `updateVariableGroup` |
| DELETE | `/contact_center/variables/{variableId}` | 変数を削除 | `variableDelete` |
| GET | `/contact_center/variables/{variableId}` | 変数を取得する | `variableGet` |
| PATCH | `/contact_center/variables/{variableId}` | 変数を更新する | `variableUpdate` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Contact Center API

Authoritative endpoint inventory for Contact Center. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/contact-center/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 278 |
| Path templates | 157 |
| Tags | 25 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Address Books | 21 |
| Agent Statuses | 5 |
| Asset Library | 12 |
| Call Control | 3 |
| Campaigns | 21 |
| Dispositions | 10 |
| Engagements | 8 |
| Flows | 11 |
| Inboxes | 18 |
| Logs | 5 |
| Messaging | 1 |
| Notes | 4 |
| Operating Hours | 14 |
| Queues | 35 |
| Recordings | 4 |
| Regions | 7 |
| Reports V2(CX Analytics) | 11 |
| Reports(Legacy Reports) | 7 |
| Roles | 10 |
| Routing Profiles | 10 |
| Skills | 11 |
| SMS | 1 |
| Teams | 14 |
| Users | 22 |
| Variables | 13 |

## Endpoints by Tag

### Address Books

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/address_books` | List address books | `listAddressBooks` |
| POST | `/contact_center/address_books` | Create an address book | `createAddressBook` |
| GET | `/contact_center/address_books/contacts/{contactId}/custom_fields` | List a contact's custom fields | `ListContactCustomFields` |
| GET | `/contact_center/address_books/custom_fields` | List an address book's custom fields | `Listaddressbookcustomfields` |
| POST | `/contact_center/address_books/custom_fields` | Create an address book custom field | `Createacustomfield` |
| DELETE | `/contact_center/address_books/custom_fields/{customFieldId}` | Delete an address book custom field | `Deleteancustomfield` |
| GET | `/contact_center/address_books/custom_fields/{customFieldId}` | Get an address book's custom field | `Getaaddressbookcustomfield` |
| PATCH | `/contact_center/address_books/custom_fields/{customFieldId}` | Update an address book custom field | `Updateacustomfield` |
| GET | `/contact_center/address_books/units` | List address book units | `listUnits` |
| POST | `/contact_center/address_books/units` | Create an address book unit | `createUnit` |
| DELETE | `/contact_center/address_books/units/{unitId}` | Delete an address book unit | `deleteUnit` |
| GET | `/contact_center/address_books/units/{unitId}` | Get an address book unit | `getUnit` |
| PATCH | `/contact_center/address_books/units/{unitId}` | Update an address book unit | `updateUnit` |
| DELETE | `/contact_center/address_books/{addressBookId}` | Delete an address book | `deleteAddressBook` |
| GET | `/contact_center/address_books/{addressBookId}` | Get an address book | `getAddressBook` |
| PATCH | `/contact_center/address_books/{addressBookId}` | Update an address book | `updateAddressBook` |
| GET | `/contact_center/address_books/{addressBookId}/contacts` | List address book contacts | `listContacts` |
| POST | `/contact_center/address_books/{addressBookId}/contacts` | Create an address book contact | `createContact` |
| DELETE | `/contact_center/address_books/{addressBookId}/contacts/{contactId}` | Delete an address book contact | `contactDelete` |
| GET | `/contact_center/address_books/{addressBookId}/contacts/{contactId}` | Get an address book contact | `getContact` |
| PATCH | `/contact_center/address_books/{addressBookId}/contacts/{contactId}` | Update an address book contact | `updateContact` |

### Agent Statuses

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/system_statuses` | List system statuses | `listSystemStatus` |
| POST | `/contact_center/system_statuses` | Create a system status | `createSystemStatus` |
| DELETE | `/contact_center/system_statuses/{statusId}` | Delete a system status | `deleteSystemStatus` |
| GET | `/contact_center/system_statuses/{statusId}` | Get a system status | `getAStatus` |
| PATCH | `/contact_center/system_statuses/{statusId}` | Update a system status | `updateSystemStatus` |

### Asset Library

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/asset_library/assets` | List assets | `listAssets` |
| POST | `/contact_center/asset_library/assets` | Create an asset | `createAnAsset` |
| DELETE | `/contact_center/asset_library/assets/{assetId}` | Delete an asset | `deleteAnAsset` |
| GET | `/contact_center/asset_library/assets/{assetId}` | Get an asset | `getAnAsset` |
| PATCH | `/contact_center/asset_library/assets/{assetId}` | Update an asset | `updateAnAsset` |
| POST | `/contact_center/asset_library/assets/{assetId}/duplicate` | Duplicate an asset | `duplicateAnAsset` |
| DELETE | `/contact_center/asset_library/assets/{assetId}/items` | Delete asset items | `Deleteassetitems` |
| GET | `/contact_center/asset_library/categories` | List asset categories | `listAssetCategories` |
| POST | `/contact_center/asset_library/categories` | Create an asset category | `createAnAssetCategory` |
| DELETE | `/contact_center/asset_library/categories/{categoryId}` | Delete an asset category | `deleteAnAssetCategory` |
| GET | `/contact_center/asset_library/categories/{categoryId}` | Get an asset category | `getAnAssetCategory` |
| PATCH | `/contact_center/asset_library/categories/{categoryId}` | Update an asset category | `updateAnAssetCategory` |

### Call Control

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| PUT | `/contact_center/engagements/{engagementId}/recording/{command}` | Control an engagement's recording | `engagementRecordingControl` |
| POST | `/contact_center/users/{userId}/commands` | Command control of a user | `userControl` |
| GET | `/contact_center/users/{userId}/devices` | List user's devices | `Listuserdevices` |

### Campaigns

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/outbound_campaign/campaigns` | List outbound campaigns | `listOutboundCampaigns` |
| POST | `/contact_center/outbound_campaign/campaigns` | Create an outbound campaign | `createOutboundCampaign` |
| DELETE | `/contact_center/outbound_campaign/campaigns/{campaignId}` | Delete an outbound campaign | `deleteOutboundCampaign` |
| GET | `/contact_center/outbound_campaign/campaigns/{campaignId}` | Get an outbound campaign | `getOutboundCampaign` |
| PATCH | `/contact_center/outbound_campaign/campaigns/{campaignId}` | Update an outbound campaign | `updateOutboundCampaign` |
| PATCH | `/contact_center/outbound_campaign/campaigns/{campaignId}/status` | Update an outbound campaign status | `Updateanoutboundcampaignstatus` |
| GET | `/contact_center/outbound_campaign/contact_lists` | List campaign contact lists | `listCampaignContactLists` |
| PATCH | `/contact_center/outbound_campaign/contact_lists` | Batch update campaign contact lists | `Batchupdatecampaigncontactlists` |
| POST | `/contact_center/outbound_campaign/contact_lists` | Create a campaign contact list | `createCampaignContactList` |
| DELETE | `/contact_center/outbound_campaign/contact_lists/{contactListId}` | Remove a campaign contact list | `deleteCampaignContactList` |
| GET | `/contact_center/outbound_campaign/contact_lists/{contactListId}` | Get a campaign contact list | `getCampaignContactList` |
| PATCH | `/contact_center/outbound_campaign/contact_lists/{contactListId}` | Update a campaign contact list | `updateCampaignContactList` |
| GET | `/contact_center/outbound_campaign/contact_lists/{contactListId}/contacts` | List a campaign contact list's contacts | `listCampaignContactListContacts` |
| PATCH | `/contact_center/outbound_campaign/contact_lists/{contactListId}/contacts` | Update a batch of contacts on a campaign contact list | `Updateabatchofcontactsonacampaigncontactlist` |
| POST | `/contact_center/outbound_campaign/contact_lists/{contactListId}/contacts` | Create a campaign contact list's contact | `createCampaignContactListContact` |
| DELETE | `/contact_center/outbound_campaign/contact_lists/{contactListId}/contacts/{contactId}` | Remove campaign contact list's contact | `deleteCampaigncontactListContact` |
| GET | `/contact_center/outbound_campaign/contact_lists/{contactListId}/contacts/{contactId}` | Get a campaign contact list's contact | `getCampaignContactListContact` |
| PATCH | `/contact_center/outbound_campaign/contact_lists/{contactListId}/contacts/{contactId}` | Update contact on a campaign contact list | `updateCampaignContactListContact` |
| DELETE | `/contact_center/outbound_campaign/dnc_lists/{dncListId}/phones` | Batch delete a campaign DNC list's phones | `batchDeleteCampaignDncListPhone` |
| GET | `/contact_center/outbound_campaign/dnc_lists/{dncListId}/phones` | List campaign DNC phone numbers | `listCampaignDncListPhones` |
| POST | `/contact_center/outbound_campaign/dnc_lists/{dncListId}/phones` | Batch create a campaign DNC list's phones | `batchCreateCampaignDncListPhones` |

### Dispositions

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/dispositions` | List dispositions | `listDispositions` |
| POST | `/contact_center/dispositions` | Create a disposition | `createDisposition` |
| GET | `/contact_center/dispositions/sets` | List disposition sets | `listSets` |
| POST | `/contact_center/dispositions/sets` | Create a disposition set | `createSet` |
| DELETE | `/contact_center/dispositions/sets/{dispositionSetId}` | Delete a disposition set | `deleteSet` |
| GET | `/contact_center/dispositions/sets/{dispositionSetId}` | Get a disposition set | `getSet` |
| PATCH | `/contact_center/dispositions/sets/{dispositionSetId}` | Update a disposition set | `updateSet` |
| DELETE | `/contact_center/dispositions/{dispositionId}` | Delete a disposition | `deleteDisposition` |
| GET | `/contact_center/dispositions/{dispositionId}` | Get a disposition | `getDisposition` |
| PATCH | `/contact_center/dispositions/{dispositionId}` | Update a disposition | `updateDisposition` |

### Engagements

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/contact_center/engagement` | Start an engagement | `Startworkitemengagement` |
| GET | `/contact_center/engagements` | List engagements | `listEngagements` |
| GET | `/contact_center/engagements/{engagementId}` | Get an engagement | `getEngagement` |
| PATCH | `/contact_center/engagements/{engagementId}` | Update an engagement | `updateEngagement` |
| GET | `/contact_center/engagements/{engagementId}/attachments` | Get an engagement's attachments | `ListAttachments` |
| GET | `/contact_center/engagements/{engagementId}/events` | Get an engagement's events | `getEngagementEvents` |
| GET | `/contact_center/engagements/{engagementId}/recordings/status` | Poll an engagement recording's status | `EngagementRecordingStatus` |
| GET | `/contact_center/engagements/{engagementId}/survey` | Get an engagement's survey | `getEngagementSurvey` |

### Flows

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/flows` | List flows | `listFlows` |
| POST | `/contact_center/flows` | Import a flow | `ImportFlow` |
| DELETE | `/contact_center/flows/{flowId}` | Delete a flow | `DeleteFlow` |
| GET | `/contact_center/flows/{flowId}` | Get a flow | `getAFlow` |
| PATCH | `/contact_center/flows/{flowId}` | Edit a flow | `EditFlow` |
| DELETE | `/contact_center/flows/{flowId}/entry_points` | Remove flow entry points | `RemoveFlowEntryPoints` |
| GET | `/contact_center/flows/{flowId}/entry_points` | List flow's entry points | `ListFlowEntryPoints` |
| POST | `/contact_center/flows/{flowId}/entry_points` | Add flow entry points | `AddFlowEntryPoints` |
| GET | `/contact_center/flows/{flowId}/export` | Export a flow | `ExportFlow` |
| PUT | `/contact_center/flows/{flowId}/publish` | Publish a flow | `PublishFlow` |
| GET | `/contact_center/flows_entry_points` | List entry points | `ListentryPoints` |

### Inboxes

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/contact_center/inboxes` | Delete inboxes | `inboxesDelete` |
| GET | `/contact_center/inboxes` | List inboxes | `listInbox` |
| POST | `/contact_center/inboxes` | Create an inbox | `inboxCreate` |
| DELETE | `/contact_center/inboxes/messages` | Delete inbox messages | `inboxesMessagesDelete` |
| GET | `/contact_center/inboxes/messages` | List an account's inbox messages | `listInboxesMessages` |
| GET | `/contact_center/inboxes/{inboxId}` | Get an inbox | `getInbox` |
| PATCH | `/contact_center/inboxes/{inboxId}` | Update an inbox | `inboxUpdate` |
| PATCH | `/contact_center/inboxes/{inboxId}/email_notification` | Update an inbox email notification | `Updateaninboxemailnotification` |
| GET | `/contact_center/inboxes/{inboxId}/email_notifications` | Get inbox email notification list | `Getinboxemailnotificationlist` |
| DELETE | `/contact_center/inboxes/{inboxId}/messages` | Delete an inbox's messages | `inboxMessagesDelete` |
| GET | `/contact_center/inboxes/{inboxId}/messages` | List an inbox's messages | `listInboxMessages` |
| DELETE | `/contact_center/inboxes/{inboxId}/messages/{messageId}` | Delete an inbox message | `inboxMessageDelete` |
| DELETE | `/contact_center/inboxes/{inboxId}/queues` | Remove inbox access queues | `unassignInboxQueues` |
| GET | `/contact_center/inboxes/{inboxId}/queues` | Get inbox access queues | `listInboxQueues` |
| POST | `/contact_center/inboxes/{inboxId}/queues` | Assign inbox access queues | `assignInboxQueues` |
| DELETE | `/contact_center/inboxes/{inboxId}/users` | Unassign inbox access users | `unassignInboxUsers` |
| GET | `/contact_center/inboxes/{inboxId}/users` | Get an inbox's users | `listInboxUsers` |
| POST | `/contact_center/inboxes/{inboxId}/users` | Assign inbox access users | `assignInboxUsers` |

### Logs

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/email/messages` | List email message history | `getEmailMessageHistory` |
| GET | `/contact_center/messaging/messages` | List message history | `getMessageHistory` |
| GET | `/contact_center/sms` | List SMS logs | `listSMS` |
| GET | `/contact_center/voice_calls` | List voice call logs | `listVoiceCall` |
| GET | `/contact_center/work_item/messages` | List work item message history | `getWorkItemMessageHistory` |

### Messaging

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/contact_center/messages` | Send a message | `SendaMessage` |

### Notes

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/engagements/notes` | List notes | `notes` |
| GET | `/contact_center/engagements/{engagementId}/notes` | List engagement notes | `engagementNotes` |
| GET | `/contact_center/engagements/{engagementId}/notes/{noteId}` | Get a note | `getNote` |
| PATCH | `/contact_center/engagements/{engagementId}/notes/{noteId}` | Update a note | `noteUpdate` |

### Operating Hours

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/business_hours` | List business hours | `listBusinessHours` |
| POST | `/contact_center/business_hours` | Create business hours | `businessHourCreate` |
| DELETE | `/contact_center/business_hours/{businessHourId}` | Delete business hours | `businessHourDelete` |
| GET | `/contact_center/business_hours/{businessHourId}` | Get business hours | `getABusinessHour` |
| PATCH | `/contact_center/business_hours/{businessHourId}` | Update business hours | `businessHourUpdate` |
| GET | `/contact_center/business_hours/{businessHourId}/flows` | List the business hours' flows | `listBusinessHourFlows` |
| GET | `/contact_center/business_hours/{businessHourId}/queues` | List the business hours' queues | `listBusinessHourQueues` |
| GET | `/contact_center/closures` | List closures | `listClosures` |
| POST | `/contact_center/closures` | Create a closure set | `closuresSetCreate` |
| DELETE | `/contact_center/closures/{closureSetId}` | Delete a closure set | `closureSetDelete` |
| GET | `/contact_center/closures/{closureSetId}` | Get a closure set | `getAClosureSet` |
| PATCH | `/contact_center/closures/{closureSetId}` | Update a closure set | `closureSetUpdate` |
| GET | `/contact_center/closures/{closureSetId}/flows` | List the closures' flows | `listClosureSetFlows` |
| GET | `/contact_center/closures/{closureSetId}/queues` | List the closures' queues | `listClosureSetQueues` |

### Queues

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/queue_templates` | List queue templates | `Listqueuetemplates` |
| GET | `/contact_center/queue_templates/{queueTemplateId}` | Get a queue template | `getQueueTemplate` |
| GET | `/contact_center/queues` | List queues | `listQueues` |
| POST | `/contact_center/queues` | Create a queue | `queueCreate` |
| DELETE | `/contact_center/queues/batch` | Batch delete queues | `Batchdeletequeues` |
| POST | `/contact_center/queues/batch` | Batch create queues with a template | `Batchcreatequeueswithatemplate` |
| DELETE | `/contact_center/queues/{queueId}` | Delete a queue | `queueDelete` |
| GET | `/contact_center/queues/{queueId}` | Get a queue | `getAQueue` |
| PATCH | `/contact_center/queues/{queueId}` | Update a queue | `queueUpdate` |
| GET | `/contact_center/queues/{queueId}/agents` | List queue agents | `getQueueAgents` |
| POST | `/contact_center/queues/{queueId}/agents` | Assign queue agents | `assignQueueAgents` |
| DELETE | `/contact_center/queues/{queueId}/agents/{userId}` | Unassign a queue agent | `deleteQueueAgent` |
| PATCH | `/contact_center/queues/{queueId}/agents/{userId}` | Update a queue agent | `updateQueueAgent` |
| GET | `/contact_center/queues/{queueId}/dispositions` | List queue dispositions | `getQueueDispositions` |
| POST | `/contact_center/queues/{queueId}/dispositions` | Assign queue dispositions | `assignQueueDispositions` |
| GET | `/contact_center/queues/{queueId}/dispositions/sets` | List queue disposition sets | `getQueueDispositionSets` |
| POST | `/contact_center/queues/{queueId}/dispositions/sets` | Assign queue disposition sets | `assignQueueDispositionSets` |
| DELETE | `/contact_center/queues/{queueId}/dispositions/sets/{dispositionSetId}` | Unassign a queue disposition set | `deleteQueueDispositionSet` |
| DELETE | `/contact_center/queues/{queueId}/dispositions/{dispositionId}` | Unassign a queue disposition | `deleteQueueDisposition` |
| PATCH | `/contact_center/queues/{queueId}/interrupt` | Update a queue's interrupt settings | `updateQueueInterrupts` |
| DELETE | `/contact_center/queues/{queueId}/interrupt_menu` | Delete a queue's interrupt menu configuration | `deleteQueueInterruptMenu` |
| POST | `/contact_center/queues/{queueId}/interrupt_menu` | Assign a queue menu based interrupt | `assignQueueMenuBasedInterrupt` |
| GET | `/contact_center/queues/{queueId}/operating_hours` | Get a queue's operating hours | `getAQueueOperatingHours` |
| PATCH | `/contact_center/queues/{queueId}/operating_hours` | Update a queue's operating hours | `QueueOperatingHoursUpdate` |
| DELETE | `/contact_center/queues/{queueId}/recordings` | Delete queue recordings | `deleteQueueRecordings` |
| GET | `/contact_center/queues/{queueId}/recordings` | List queue recordings | `listQueueRecordings` |
| DELETE | `/contact_center/queues/{queueId}/scheduled_callbacks/attendees/{attendeeId}` | Delete an attendee from a scheduled callback event | `Deleteascheduledcallbackforanattendee` |
| POST | `/contact_center/queues/{queueId}/scheduled_callbacks/events` | Schedule a callback on a queue | `Scheduleacallbackonaqueue` |
| GET | `/contact_center/queues/{queueId}/scheduled_callbacks/supportive_slots` | List a queue's scheduled callbacks availability | `Listqueuescheduledcallbacksavailability` |
| GET | `/contact_center/queues/{queueId}/supervisors` | List queue supervisors | `getQueueSupervisors` |
| POST | `/contact_center/queues/{queueId}/supervisors` | Assign queue supervisors | `assignQueueSupervisors` |
| DELETE | `/contact_center/queues/{queueId}/supervisors/{userId}` | Unassign a queue supervisor | `deleteQueueSupervisor` |
| DELETE | `/contact_center/queues/{queueId}/teams` | Unassign multiple teams in a queue | `batchDeleteQueueTeams` |
| POST | `/contact_center/queues/{queueId}/teams` | Assign queue teams | `assignQueueTeams` |
| DELETE | `/contact_center/queues/{queueId}/teams/{teamId}` | Unassign a queue team | `deleteQueueTeam` |

### Recordings

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/contact_center/engagements/{engagementId}/recordings` | Delete engagement recordings | `deleteEngagementRecordings` |
| GET | `/contact_center/engagements/{engagementId}/recordings` | List engagement recordings | `listEngagementRecordings` |
| GET | `/contact_center/recordings` | List recordings | `listRecordings` |
| DELETE | `/contact_center/recordings/{recordingId}` | Delete a recording | `deleteRecording` |

### Regions

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/regions` | List regions | `ListRegions` |
| POST | `/contact_center/regions` | Create a region | `CreateARegion` |
| DELETE | `/contact_center/regions/{regionId}` | Delete a region | `DeleteARegion` |
| GET | `/contact_center/regions/{regionId}` | Get a region | `GetARegion` |
| PATCH | `/contact_center/regions/{regionId}` | Update a region | `UpdateARegion` |
| GET | `/contact_center/regions/{regionId}/users` | List a region's users | `ListRegion'sUsers` |
| POST | `/contact_center/regions/{regionId}/users` | Assign users to a region | `AssignUsersToARegion` |

### Reports V2(CX Analytics)

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/analytics/dataset/historical/agent_performance` | List historical agent performance dataset data | `Listhistoricalagentperformancedatasetdata` |
| GET | `/contact_center/analytics/dataset/historical/agent_timecard` | List historical agent timecard dataset data | `Listhistoricalagenttimecarddatasetdata` |
| GET | `/contact_center/analytics/dataset/historical/disposition` | List historical disposition dataset data | `Listhistoricaldispositiondatasetdata` |
| GET | `/contact_center/analytics/dataset/historical/engagement` | List historical engagement dataset data | `Listengagementdatasetdata` |
| GET | `/contact_center/analytics/dataset/historical/expert_assist` | List historical expert assist dataset data | `Listexpertassistdatasetdata` |
| GET | `/contact_center/analytics/dataset/historical/flow_performance` | List historical flow performance dataset data | `Listhistoricalflowperformancedatasetdata` |
| GET | `/contact_center/analytics/dataset/historical/outbound_dialer_performance` | List historical outbound dialer performance dataset data | `Listhistoricaloutbounddialerperformancedatasetdata` |
| GET | `/contact_center/analytics/dataset/historical/queue_performance` | List historical queue performance dataset data | `Listhistoricalqueueperformancedatasetdata` |
| GET | `/contact_center/analytics/log/historical/engagement` | List historical engagement log data | `Listhistoricalengagementlogs` |
| GET | `/contact_center/analytics/log/historical/journey` | List historical Zoom Phone to Contact Center call journey data | `ListhistoricalZoomphonetozcccalljourneydata` |
| GET | `/contact_center/reports/operation_logs` | List operation logs | `listOperationLogs` |

### Reports(Legacy Reports)

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/analytics/agents/leg_metrics` | List agent leg reports | `listAgentLegMetric` |
| GET | `/contact_center/analytics/agents/status_history` | List agent's status history reports | `listAgentStatusHistory` |
| GET | `/contact_center/analytics/agents/time_sheets` | List agent's time sheet reports | `listAgentTimeSheet` |
| GET | `/contact_center/analytics/historical/details/metrics` | List historical detail reports | `listHistoricalDetailMetric` |
| GET | `/contact_center/analytics/historical/queues/agents/metrics` | List historical agent reports by queue | `listQueueAgentsMetrics` |
| GET | `/contact_center/analytics/historical/queues/metrics` | List historical queue reports | `listHistoricalQueueMetric` |
| GET | `/contact_center/analytics/historical/queues/{queueId}/agents/metrics` | List historical queue's agents reports | `listQueueAgentMetric` |

### Roles

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/roles` | List roles | `listRoles` |
| POST | `/contact_center/roles` | Create a role | `createRole` |
| POST | `/contact_center/roles/duplicate` | Duplicate a role | `Duplicatearole` |
| DELETE | `/contact_center/roles/{roleId}` | Delete a role | `deleteRole` |
| GET | `/contact_center/roles/{roleId}` | Get a role | `getRole` |
| PATCH | `/contact_center/roles/{roleId}` | Update a role | `updateRole` |
| DELETE | `/contact_center/roles/{roleId}/privileges` | Delete role privileges | `Deleteroleprivileges` |
| GET | `/contact_center/roles/{roleId}/users` | List users of a role | `getRoleUsers` |
| POST | `/contact_center/roles/{roleId}/users` | Assign a role | `assignRoleUsers` |
| DELETE | `/contact_center/roles/{roleId}/users/{userId}` | Unassign a role | `deleteRoleUser` |

### Routing Profiles

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/agent_routing_profiles` | List agent routing profiles | `Listagentroutingprofiles` |
| POST | `/contact_center/agent_routing_profiles` | Create an agent routing profile | `Createanagentroutingprofile` |
| DELETE | `/contact_center/agent_routing_profiles/{agentRoutingProfileId}` | Delete an agent routing profile | `Deleteanagentroutingprofile` |
| GET | `/contact_center/agent_routing_profiles/{agentRoutingProfileId}` | Get an agent routing profile | `getAgentRoutingProfile` |
| PATCH | `/contact_center/agent_routing_profiles/{agentRoutingProfileId}` | Update an agent routing profile's details | `Updateanagentroutingprofile'sdetails` |
| GET | `/contact_center/consumer_routing_profiles` | List consumer routing profiles | `Listconsumerroutingprofiles` |
| POST | `/contact_center/consumer_routing_profiles` | Create a consumer routing profile | `Createaconsumerroutingprofile` |
| DELETE | `/contact_center/consumer_routing_profiles/{consumerRoutingProfileId}` | Delete a consumer routing profile | `Deleteaconsumerroutingprofile` |
| GET | `/contact_center/consumer_routing_profiles/{consumerRoutingProfileId}` | Get a consumer routing profile | `Getaconsumerroutingprofile` |
| PATCH | `/contact_center/consumer_routing_profiles/{consumerRoutingProfileId}` | Update a consumer routing profile's details | `Updateaconsumerroutingprofile'sdetails` |

### Skills

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/skills` | List skills | `listSkills` |
| POST | `/contact_center/skills` | Create a skill | `skillCreate` |
| GET | `/contact_center/skills/categories` | List skill categories | `listSkillCategory` |
| POST | `/contact_center/skills/categories` | Create a skill category | `SkillCategoryCreate` |
| DELETE | `/contact_center/skills/categories/{skillCategoryId}` | Delete a skill category | `SkillCategoryDelete` |
| GET | `/contact_center/skills/categories/{skillCategoryId}` | Get a skill category | `getSkillCategory` |
| PATCH | `/contact_center/skills/categories/{skillCategoryId}` | Update a skill category | `SkillCategoryUpdate` |
| DELETE | `/contact_center/skills/{skillId}` | Delete a skill | `skillDelete` |
| GET | `/contact_center/skills/{skillId}` | Get a skill | `getSkill` |
| PATCH | `/contact_center/skills/{skillId}` | Update a skill | `skillNameUpdate` |
| GET | `/contact_center/skills/{skillId}/users` | List users of a skill | `listSkillUsers` |

### SMS

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/contact_center/sms` | Send an SMS | `contactCenterSMS` |

### Teams

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/teams` | List teams | `listTeams` |
| POST | `/contact_center/teams` | Create a team | `CreateTeam` |
| DELETE | `/contact_center/teams/{teamId}` | Delete a team | `deleteTeam` |
| GET | `/contact_center/teams/{teamId}` | Get a team | `getTeamDetail` |
| PATCH | `/contact_center/teams/{teamId}` | Update a team | `Updateateam` |
| DELETE | `/contact_center/teams/{teamId}/agents` | Unassign team agents | `unassignTeamAgents` |
| GET | `/contact_center/teams/{teamId}/agents` | List team agents | `listTeamAgents` |
| POST | `/contact_center/teams/{teamId}/agents` | Assign team agents | `assignTeamAgents` |
| GET | `/contact_center/teams/{teamId}/children` | List a team's child teams | `getTeamChildTeams` |
| PATCH | `/contact_center/teams/{teamId}/move` | Move a team | `moveTeam` |
| GET | `/contact_center/teams/{teamId}/parents` | List team's parent teams | `getTeamParentTeams` |
| DELETE | `/contact_center/teams/{teamId}/supervisors` | Unassign team supervisors | `unassignTeamSupervisors` |
| GET | `/contact_center/teams/{teamId}/supervisors` | List team supervisors | `listTeamSupervisors` |
| POST | `/contact_center/teams/{teamId}/supervisors` | Assign team supervisors | `assignTeamSupervisors` |

### Users

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/contact_center/users` | Batch delete user profiles | `batchDeleteUsers` |
| GET | `/contact_center/users` | List users' profiles | `users` |
| PATCH | `/contact_center/users` | Batch update user profiles | `BatchUpdateUsers` |
| POST | `/contact_center/users` | Create a user's profile | `createUser` |
| POST | `/contact_center/users/batch` | Batch create user profiles | `BatchCreateUsers` |
| PATCH | `/contact_center/users/status` | Batch update user status | `Batchupdateuserstatus` |
| GET | `/contact_center/users/templates` | List user templates | `ListUserTemplates` |
| POST | `/contact_center/users/templates` | Create a user template | `createAUserTemplate` |
| DELETE | `/contact_center/users/templates/{templateId}` | Delete a user template | `deleteAUserTemplate` |
| GET | `/contact_center/users/templates/{templateId}` | Get a user template | `Getanusertemplate` |
| PATCH | `/contact_center/users/templates/{templateId}` | Update a user template | `updateAUserTemplate` |
| DELETE | `/contact_center/users/{userId}` | Delete a user's profile | `userDelete` |
| GET | `/contact_center/users/{userId}` | Get a user's profile | `userGet` |
| PATCH | `/contact_center/users/{userId}` | Update a user's profile | `userUpdate` |
| PATCH | `/contact_center/users/{userId}/opt_in_out_queues` | Batch opt in or opt out a user's queues | `BatchOptInOrOutUserQueues` |
| GET | `/contact_center/users/{userId}/queues` | List user's queues | `listUserQueues` |
| DELETE | `/contact_center/users/{userId}/recordings` | Delete a user's recordings | `deleteUserRecordings` |
| GET | `/contact_center/users/{userId}/recordings` | List a user's recordings | `listUserRecordings` |
| GET | `/contact_center/users/{userId}/skills` | List user's skills | `ListAUserSkills` |
| POST | `/contact_center/users/{userId}/skills` | Assign user's skills | `assignSkills` |
| DELETE | `/contact_center/users/{userId}/skills/{skillId}` | Unassign user's skill | `deleteASkill` |
| PATCH | `/contact_center/users/{userId}/status` | Update a user's status | `Updateauser'sstatus` |

### Variables

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/contact_center/variable_logs` | List variable logs | `listVariableLogs` |
| DELETE | `/contact_center/variable_logs/{variableLogId}` | Delete a variable log | `deleteVariableLog` |
| GET | `/contact_center/variable_logs/{variableLogId}` | Get a variable log | `getVariableLog` |
| GET | `/contact_center/variables` | List variables | `variables` |
| POST | `/contact_center/variables` | Create a variable | `createVariable` |
| GET | `/contact_center/variables/groups` | List variable groups | `listVariableGroups` |
| POST | `/contact_center/variables/groups` | Create a variable group | `createVariableGroup` |
| DELETE | `/contact_center/variables/groups/{variableGroupId}` | Delete a variable group | `DeleteGroup` |
| GET | `/contact_center/variables/groups/{variableGroupId}` | Get a variable group | `getAVariableGroup` |
| PATCH | `/contact_center/variables/groups/{variableGroupId}` | Update a variable group | `updateVariableGroup` |
| DELETE | `/contact_center/variables/{variableId}` | Delete a variable | `variableDelete` |
| GET | `/contact_center/variables/{variableId}` | Get a variable | `variableGet` |
| PATCH | `/contact_center/variables/{variableId}` | Update a variable | `variableUpdate` |
````

</details>
