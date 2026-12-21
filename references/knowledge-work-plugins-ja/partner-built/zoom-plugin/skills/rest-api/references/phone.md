# Zoom電話API

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/phone.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/phone.md`

# Zoom電話API

電話用の正規エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/phone/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 354 |
| パステンプレート | 213 |
| 投稿ナビゲーション | 47 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| 口座名 | 4 |
| アラート | 5 |
| オーディオライブラリ | 6 |
| オート・アクセラレージスト | 13 |
| 請求アカウント | 2 |
| ブロックリスト | 5 |
| コール・オペレーション | 4 |
| コールログ | 15 |
| コールキュー | 17 |
| キャリアリセラー | 4 |
| 共通区域 | 17 |
| ダッシュボード | 11 |
| デバイスラインキー | 2 |
| 名前のディレクトリによるダイヤル | 6 |
| 緊急アドレス | 5 |
| 緊急サービス拠点 | 6 |
| 外部の連絡先 | 5 |
| スタッフ | 8 |
| ファームウェアアップデート規則 | 6 |
| グループコールピックアップ | 8 |
| グループ | 3 |
| インバウンドブロックリスト | 10 |
| IVR | 2 |
| ラインキー | 3 |
| モニタリンググループ | 9 |
| アウトバウンドコール | 24 |
| 携帯電話機器 | 11 |
| 電話番号 | 8 |
| 電話プラン | 2 |
| 電話の役割 | 11 |
| プライベートディレクトリ | 4 |
| プロバイダー交換 | 5 |
| テンプレートのプロビジョニング | 5 |
| レコーディング | 8 |
| レポート | 4 |
| ルールのルール | 5 |
| テンプレートの設定 | 4 |
| 設定 | 8 |
| 共有ライン外観 | 1 |
| シェアライングループ | 16 |
| コンテンツ | 12 |
| SMS | 7 |
| SMSキャンペーン | 7 |
| SMS の一貫した | 1 |
| ユーザー | 18 |
| ボイスメール | 7 |
| Zoomルーム | 10 |

## タグによるエンドポイント

### 口座名

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/account_settings` | 口座のZoom電話の設定をリスト | `listZoomPhoneAccountSettings` |
| DELETE | `/phone/outbound_caller_id/customized_numbers` | 口座のカスタマイズアウトバウンドコール ID の電話番号を削除します。 | `deleteOutboundCallerNumbers` |
| GET | `/phone/outbound_caller_id/customized_numbers` | 口座のカスタマイズアウトバウンドコールアID電話番号をリスト | `listCustomizeOutboundCallerNumbers` |
| POST | `/phone/outbound_caller_id/customized_numbers` | 口座のカスタマイズアウトバウンドコール ID に電話番号を追加 | `addOutboundCallerNumbers` |

### アラート

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/alert_settings` | アラート設定を paging クエリでリストする | `ListAlertSettingsWithPagingQuery` |
| POST | `/phone/alert_settings` | アラート設定を追加 | `AddAnAlertSetting` |
| DELETE | `/phone/alert_settings/{alertSettingId}` | アラート設定の削除 | `DeleteAnAlertSetting` |
| GET | `/phone/alert_settings/{alertSettingId}` | アラート設定の詳細を取得する | `GetAlertSettingDetails` |
| PATCH | `/phone/alert_settings/{alertSettingId}` | アラート設定を更新 | `UpdateAnAlertSetting` |

### オーディオライブラリ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/phone/audios/{audioId}` | オーディオ項目の削除 | `DeleteAudioItem` |
| GET | `/phone/audios/{audioId}` | オーディオアイテムを入手 | `GetAudioItem` |
| PATCH | `/phone/audios/{audioId}` | オーディオアイテムを更新する | `UpdateAudioItem` |
| GET | `/phone/users/{userId}/audios` | オーディオ項目をリストする | `ListAudioItems` |
| POST | `/phone/users/{userId}/audios` | テキストツースピーチ変換用のオーディオ項目を追加します。 | `AddAnAudio` |
| POST | `/phone/users/{userId}/audios/batch` | オーディオアイテムの追加 | `AddAudioItem` |

### オート・アクセラレージスト

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/auto_receptionists` | リスト自動受付 | `listAutoReceptionists` |
| POST | `/phone/auto_receptionists` | 自動受付を自動追加 | `addAutoReceptionist` |
| DELETE | `/phone/auto_receptionists/{autoReceptionistId}` | 外部のオート受付を解除 | `deleteAutoReceptionist` |
| GET | `/phone/auto_receptionists/{autoReceptionistId}` | オート受付を自動で受け取る | `getAutoReceptionistDetail` |
| PATCH | `/phone/auto_receptionists/{autoReceptionistId}` | 自動受付をアップデート | `updateAutoReceptionist` |
| DELETE | `/phone/auto_receptionists/{autoReceptionistId}/phone_numbers` | すべての電話番号を割り当てる | `unassignAllPhoneNumsAutoReceptionist` |
| POST | `/phone/auto_receptionists/{autoReceptionistId}/phone_numbers` | 電話番号を割り当てる | `assignPhoneNumbersAutoReceptionist` |
| DELETE | `/phone/auto_receptionists/{autoReceptionistId}/phone_numbers/{phoneNumberId}` | 電話番号を割り当てる | `unassignAPhoneNumAutoReceptionist` |
| GET | `/phone/auto_receptionists/{autoReceptionistId}/policies` | オート受付ポリシーを自動取得 | `getAutoReceptionistsPolicy` |
| PATCH | `/phone/auto_receptionists/{autoReceptionistId}/policies` | 自動受付方針を更新 | `updateAutoReceptionistPolicy` |
| DELETE | `/phone/auto_receptionists/{autoReceptionistId}/policies/{policyType}` | ポリシーのサブセットを削除 | `DeletePolicy` |
| PATCH | `/phone/auto_receptionists/{autoReceptionistId}/policies/{policyType}` | ポリシーのサブセットを更新する | `updatePolicy` |
| POST | `/phone/auto_receptionists/{autoReceptionistId}/policies/{policyType}` | ポリシーのサブセットを追加 | `AddPolicy` |

### 請求アカウント

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/billing_accounts` | 請求アカウントの一覧 | `listBillingAccount` |
| GET | `/phone/billing_accounts/{billingAccountId}` | 請求アカウントの詳細を取得する | `GetABillingAccount` |

### ブロックリスト

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/blocked_list` | リストブロックされたリスト | `listBlockedList` |
| POST | `/phone/blocked_list` | ブロックされたリストを作成する | `addAnumberToBlockedList` |
| DELETE | `/phone/blocked_list/{blockedListId}` | ブロックされたリストを削除します。 | `deleteABlockedList` |
| GET | `/phone/blocked_list/{blockedListId}` | ブロックされたリストの詳細を取得する | `getABlockedList` |
| PATCH | `/phone/blocked_list/{blockedListId}` | ブロックされたリストを更新する | `updateBlockedList` |

### コール・オペレーション

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/extension/{extensionId}/call_handling/settings` | コール処理の設定を取得する | `getCallHandling` |
| DELETE | `/phone/extension/{extensionId}/call_handling/settings/{settingType}` | コール処理の設定を削除します。 | `deleteCallHandling` |
| PATCH | `/phone/extension/{extensionId}/call_handling/settings/{settingType}` | コールハンドリングの設定を更新する | `updateCallHandling` |
| POST | `/phone/extension/{extensionId}/call_handling/settings/{settingType}` | コール処理の設定を追加する | `addCallHandling` |

### コールログ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/call_element/{callElementId}` | コール要素の取得 | `getCallElement` |
| GET | `/phone/call_history` | 口座のコール履歴を取得する | `accountCallHistory` |
| GET | `/phone/call_history/{callHistoryUuid}` | コール履歴の取得 | `getCallPath` |
| PATCH | `/phone/call_history/{callLogId}/client_code` | クライアントコードをコール履歴に追加する | `addClientCodeToCallHistory` |
| GET | `/phone/call_history_detail/{callHistoryId}` | 通話履歴の詳細を取得する | `getCallHistoryDetail` |
| GET | `/phone/call_logs` | アカウントのコールログを取得する | `accountCallLogs` |
| GET | `/phone/call_logs/{callLogId}` | コールログの詳細を取得する | `getCallLogDetails` |
| PUT | `/phone/call_logs/{callLogId}/client_code` | クライアントコードをコールログに追加する | `addClientCodeToCallLog` |
| GET | `/phone/user/{userId}/ai_call_summary/{aiCallSummaryId}` | ユーザAIコールの概要詳細を取得する | `getUserAICallSummary` |
| GET | `/phone/users/{userId}/call_history` | ユーザーの通話履歴を取得する | `phoneUserCallHistory` |
| GET | `/phone/users/{userId}/call_history/sync` | ユーザーの通話履歴を同期 | `syncUserCallHistory` |
| DELETE | `/phone/users/{userId}/call_history/{callLogId}` | ユーザーの通話履歴を削除します。 | `deleteUserCallHistory` |
| GET | `/phone/users/{userId}/call_logs` | ユーザーのコールログを取得する | `phoneUserCallLogs` |
| GET | `/phone/users/{userId}/call_logs/sync` | ユーザーのコールログを同期 | `syncUserCallLogs` |
| DELETE | `/phone/users/{userId}/call_logs/{callLogId}` | ユーザーの呼び出しログを削除します。 | `deleteCallLog` |

### コールキュー

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/call_queue_analytics` | コールキュー分析をリストする | `callqueueanalytics` |
| GET | `/phone/call_queues` | リストの呼び出しキュー | `listCallQueues` |
| POST | `/phone/call_queues` | コールキューを作成する | `createCallQueue` |
| DELETE | `/phone/call_queues/{callQueueId}` | コールキューを削除 | `deleteACallQueue` |
| GET | `/phone/call_queues/{callQueueId}` | コールキューの詳細を取得する | `getACallQueue` |
| PATCH | `/phone/call_queues/{callQueueId}` | コールキューの詳細は更新 | `updateCallQueue` |
| DELETE | `/phone/call_queues/{callQueueId}/members` | 会員全員を退会 | `unassignAllMembers` |
| GET | `/phone/call_queues/{callQueueId}/members` | コールキューメンバーをリストする | `listCallQueueMembers` |
| POST | `/phone/call_queues/{callQueueId}/members` | 呼び出しキューにメンバーを追加 | `addMembersToCallQueue` |
| DELETE | `/phone/call_queues/{callQueueId}/members/{memberId}` | 会員を退会 | `unassignMemberFromCallQueue` |
| DELETE | `/phone/call_queues/{callQueueId}/phone_numbers` | すべての電話番号を割り当てる | `unassignAPhoneNumCallQueue` |
| POST | `/phone/call_queues/{callQueueId}/phone_numbers` | 呼び出しキューに番号を割り当てる | `assignPhoneToCallQueue` |
| DELETE | `/phone/call_queues/{callQueueId}/phone_numbers/{phoneNumberId}` | 電話番号を割り当てる | `unAssignPhoneNumCallQueue` |
| DELETE | `/phone/call_queues/{callQueueId}/policies/{policyType}` | CQポリシーの設定を削除します | `removeCQPolicySubSetting` |
| PATCH | `/phone/call_queues/{callQueueId}/policies/{policyType}` | コールキューのポリシーサブセットを更新する | `updateCQPolicySubSetting` |
| POST | `/phone/call_queues/{callQueueId}/policies/{policyType}` | コールキューにポリシーサブセットを追加 | `addCQPolicySubSetting` |
| GET | `/phone/call_queues/{callQueueId}/recordings` | コールキューの録音を取得する | `getCallQueueRecordings` |

### キャリアリセラー

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/carrier_reseller/numbers` | リストの電話番号 | `listCRPhoneNumbers` |
| PATCH | `/phone/carrier_reseller/numbers` | 電話番号をアクティブに | `activeCRPhoneNumbers` |
| POST | `/phone/carrier_reseller/numbers` | 電話番号を作成する | `createCRPhoneNumbers` |
| DELETE | `/phone/carrier_reseller/numbers/{number}` | 電話番号の削除 | `deleteCRPhoneNumber` |

### 共通区域

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/common_areas` | 共通エリアをリスト | `listCommonAreas` |
| POST | `/phone/common_areas` | 共通領域を追加する | `addCommonArea` |
| POST | `/phone/common_areas/activation_code` | 共通領域の活性化コードを生成 | `Generateactivationcodesforcommonareas` |
| GET | `/phone/common_areas/activation_codes` | リストの活発化コード | `listActivationCodes` |
| POST | `/phone/common_areas/template_id/{templateId}` | テンプレートを共通領域に適用 | `ApplyTemplatetoCommonAreas` |
| DELETE | `/phone/common_areas/{commonAreaId}` | 一般的な領域を削除します。 | `deleteCommonArea` |
| GET | `/phone/common_areas/{commonAreaId}` | 一般的なエリアの詳細を取得する | `getACommonArea` |
| PATCH | `/phone/common_areas/{commonAreaId}` | 共通エリアの更新 | `updateCommonArea` |
| POST | `/phone/common_areas/{commonAreaId}/calling_plans` | コールプランを共通のエリアに割り当てる | `assignCallingPlansToCommonArea` |
| DELETE | `/phone/common_areas/{commonAreaId}/calling_plans/{type}` | 一般的なエリアからコールプランを割り当てる | `unassignCallingPlansFromCommonArea` |
| POST | `/phone/common_areas/{commonAreaId}/phone_numbers` | 一般的なエリアに電話番号を割り当てる | `assignPhoneNumbersToCommonArea` |
| DELETE | `/phone/common_areas/{commonAreaId}/phone_numbers/{phoneNumberId}` | 共通領域からの電話番号を割り当てる | `unassignPhoneNumbersFromCommonArea` |
| PATCH | `/phone/common_areas/{commonAreaId}/pin_code` | 一般的な領域ピンコードの更新 | `UpdateCommonAreaPinCode` |
| GET | `/phone/common_areas/{commonAreaId}/settings` | 一般的なエリア設定を入手 | `getCommonAreaSettings` |
| DELETE | `/phone/common_areas/{commonAreaId}/settings/{settingType}` | 一般的なエリアの設定を削除します。 | `deleteCommonAreaSetting` |
| PATCH | `/phone/common_areas/{commonAreaId}/settings/{settingType}` | 共通エリアの設定を更新 | `UpdateCommonAreaSetting` |
| POST | `/phone/common_areas/{commonAreaId}/settings/{settingType}` | 共通エリアの設定を追加 | `AddCommonAreaSetting` |

### ダッシュボード

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/metrics/call_logs` | リストコールログ | `listCallLogsMetrics` |
| GET | `/phone/metrics/call_logs/{callId}/qos` | QoS を呼び出しる | `getCallQoS` |
| GET | `/phone/metrics/call_logs/{call_id}` | コールログからコールの詳細を取得 | `getCallLogMetricsDetails` |
| GET | `/phone/metrics/emergency_services/default_emergency_address/users` | リストのデフォルト緊急アドレス ユーザー | `listUserDefaultEmergencyAddress` |
| GET | `/phone/metrics/emergency_services/detectable_personal_location/users` | リスト検出可能な個人の位置のユーザー | `listUserDetectablePersonalLocation` |
| GET | `/phone/metrics/emergency_services/location_sharing_permission/users` | 位置共有のユーザー権限をリスト | `listUserLocationSharingPermission` |
| GET | `/phone/metrics/emergency_services/nomadic_emergency_services/users` | 名産緊急サービス利用者リスト | `listUserNomadicEmergencyServices` |
| GET | `/phone/metrics/emergency_services/realtime_location/devices` | IP電話のリアルタイムの場所を一覧表示 | `listPhoneRealtimelocation` |
| GET | `/phone/metrics/emergency_services/realtime_location/users` | ユーザーのリアルタイムの場所を一覧表示 | `listUserRealtimeLocation` |
| GET | `/phone/metrics/location_tracking` | 追跡された場所のリスト | `listTrackedLocations` |
| GET | `/phone/metrics/past_calls` | 過去のコールメトリックをリスト | `listPastCallMetrics` |

### デバイスラインキー

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/devices/{deviceId}/line_keys` | デバイスラインキー情報を取得する | `listDeviceLineKeySetting` |
| PATCH | `/phone/devices/{deviceId}/line_keys` | バッチ更新装置ライン キーの位置 | `batchUpdateDeviceLineKeySetting` |

### 名前のディレクトリによるダイヤル

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/phone/dial_by_name_directory/extensions` | ディレクトリからユーザーを削除します。 | `DeleteUsersFromDirectory` |
| GET | `/phone/dial_by_name_directory/extensions` | ディレクトリにユーザーをリストする | `ListUsersFromDirectory` |
| POST | `/phone/dial_by_name_directory/extensions` | ユーザをディレクトリに追加する | `AddUsersToDirectory` |
| DELETE | `/phone/sites/{siteId}/dial_by_name_directory/extensions` | サイトのディレクトリからユーザーを削除します。 | `DeleteUsersFromDirectoryBySite` |
| GET | `/phone/sites/{siteId}/dial_by_name_directory/extensions` | ディレクトリにサイトからユーザーをリストする | `ListUsersFromDirectoryBySite` |
| POST | `/phone/sites/{siteId}/dial_by_name_directory/extensions` | サイトのディレクトリにユーザーを追加 | `AddUsersToDirectoryBySite` |

### 緊急アドレス

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/emergency_addresses` | 緊急アドレスをリスト | `listEmergencyAddresses` |
| POST | `/phone/emergency_addresses` | 緊急アドレスを追加する | `addEmergencyAddress` |
| DELETE | `/phone/emergency_addresses/{emergencyAddressId}` | 緊急アドレスの削除 | `deleteEmergencyAddress` |
| GET | `/phone/emergency_addresses/{emergencyAddressId}` | 緊急アドレスの詳細を取得する | `getEmergencyAddress` |
| PATCH | `/phone/emergency_addresses/{emergencyAddressId}` | 緊急アドレスの更新 | `updateEmergencyAddress` |

### 緊急サービス拠点

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/phone/batch_locations` | バッチは緊急サービスの場所を加えます | `batchAddLocations` |
| GET | `/phone/locations` | 緊急サービスの場所をリスト | `listLocations` |
| POST | `/phone/locations` | 緊急サービスの場所を追加 | `addLocation` |
| DELETE | `/phone/locations/{locationId}` | 緊急の場所の削除 | `deleteLocation` |
| GET | `/phone/locations/{locationId}` | 緊急サービスの場所の細部を得て下さい | `getLocation` |
| PATCH | `/phone/locations/{locationId}` | 緊急サービスの場所の更新 | `updateLocation` |

### 外部の連絡先

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/external_contacts` | 外部連絡先を一覧表示 | `listExternalContacts` |
| POST | `/phone/external_contacts` | 外部の連絡先を追加する | `addExternalContact` |
| DELETE | `/phone/external_contacts/{externalContactId}` | 外部の連絡先を削除します。 | `deleteAExternalContact` |
| GET | `/phone/external_contacts/{externalContactId}` | 外部連絡先の詳細を取得する | `getAExternalContact` |
| PATCH | `/phone/external_contacts/{externalContactId}` | 外部の連絡先の更新 | `updateExternalContact` |

### スタッフ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/fax/files` | ファクシファイバファイルアップロード | `UploadFaxFiles` |
| GET | `/phone/extension/{extensionId}/fax/logs` | エクステンションのFAXログを取得する | `Getuser'sfaxlogs` |
| POST | `/phone/fax/documents` | 郵送・FAX | `SendEFax` |
| GET | `/phone/fax/logs` | 口座のFAXログを取得する | `GetAccount'sFaxLogs` |
| DELETE | `/phone/fax/logs/{faxLogId}` | FAXログの削除 | `DeleteFaxLog` |
| GET | `/phone/fax/logs/{faxLogId}` | 郵便番号の詳細は | `GetFaxLogDetails` |
| PATCH | `/phone/fax/logs/{faxLogId}` | 更新FAXログ読み取りステータス | `UpdateFaxLogReadStatus` |
| GET | `/phone/fax/logs/{faxLogId}/file/{fileId}` | ファクシミリファイルのダウンロード | `Downloadfaxfile` |

### ファームウェアアップデート規則

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/firmware_update_rules` | ファームウェア更新ルールをリストする | `ListFirmwareRules` |
| POST | `/phone/firmware_update_rules` | ファームウェアアップデートルールを追加する | `AddFirmwareRule` |
| DELETE | `/phone/firmware_update_rules/{ruleId}` | ファームウェア更新ルールを削除します。 | `DeleteFirmwareUpdateRule` |
| GET | `/phone/firmware_update_rules/{ruleId}` | ファームウェア更新ルール情報を入手 | `GetFirmwareRuleDetail` |
| PATCH | `/phone/firmware_update_rules/{ruleId}` | ファームウェア更新ルール | `UpdateFirmwareRule` |
| GET | `/phone/firmwares` | リストアップ可能なファームウェア | `ListFirmwares` |

### グループコールピックアップ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/group_call_pickup` | リストグループコールピックアップオブジェクト | `listGCP` |
| POST | `/phone/group_call_pickup` | グループコールピックアップオブジェクトを追加する | `addGCP` |
| DELETE | `/phone/group_call_pickup/{groupId}` | グループコールピックアップオブジェクトを削除します。 | `deleteGCP` |
| GET | `/phone/group_call_pickup/{groupId}` | IDでコールピックアップグループを取得 | `GetGCP` |
| PATCH | `/phone/group_call_pickup/{groupId}` | グループコールピックアップ情報を更新 | `updateGCP` |
| GET | `/phone/group_call_pickup/{groupId}/members` | リストコールピックアップグループメンバー | `listGCPMembers` |
| POST | `/phone/group_call_pickup/{groupId}/members` | コールピックアップグループにメンバーを追加 | `addGCPMembers` |
| DELETE | `/phone/group_call_pickup/{groupId}/members/{extensionId}` | コールピックアップグループからメンバーを削除 | `removeGCPMembers` |

### グループ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/groups/{groupId}/policies/{policyType}` | グループポリシーの詳細を取得する | `GetGroupPolicyDetails` |
| PATCH | `/phone/groups/{groupId}/policies/{policyType}` | グループポリシーの更新 | `updateGroupPolicy` |
| GET | `/phone/groups/{groupId}/settings` | グループ電話の設定 | `getGroupPhoneSettings` |

### インバウンドブロックリスト

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/phone/extension/{extensionId}/inbound_blocked/rules` | 拡張のインバウンドブロックルールを削除します。 | `DeleteExtensiontLevelInboundBlockRules` |
| GET | `/phone/extension/{extensionId}/inbound_blocked/rules` | 拡張のインバウンドブロックルールをリストする | `ListExtensionLevelInboundBlockRules` |
| POST | `/phone/extension/{extensionId}/inbound_blocked/rules` | 拡張のインバウンドブロックルールを追加します。 | `AddExtensiontLevelInboundBlockRules` |
| DELETE | `/phone/inbound_blocked/extension_rules/statistics` | アカウントのインバウンドブロックされた統計を削除します。 | `DeleteAccountLevelInboundBlockedStatistics` |
| GET | `/phone/inbound_blocked/extension_rules/statistics` | アカウントのインバウンドブロックされた統計情報のリスト | `ListAccountLevelInboundBlockedStatistics` |
| PATCH | `/phone/inbound_blocked/extension_rules/statistics/blocked_for_all` | すべての拡張子をブロックするように電話番号をマークする | `MarkPhoneNumberAsBlockedForAllExtensions` |
| DELETE | `/phone/inbound_blocked/rules` | アカウントのインバウンドブロックルールを削除します。 | `DeleteAccountLevelInboundBlockRules` |
| GET | `/phone/inbound_blocked/rules` | アカウントのインバウンドブロックルールをリストする | `ListAccountLevelInboundBlockRules` |
| POST | `/phone/inbound_blocked/rules` | アカウントのインバウンドブロックルールを追加します。 | `AddAccountLevelInboundBlockRules` |
| PATCH | `/phone/inbound_blocked/rules/{blockedRuleId}` | アカウントのインバウンドブロックルールを更新する | `UpdateAccountLevelInboundBlockRule` |

### IVR

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/auto_receptionists/{autoReceptionistId}/ivr` | オート受付担当者 IVR | `getAutoReceptionistIVR` |
| PATCH | `/phone/auto_receptionists/{autoReceptionistId}/ivr` | 更新の自動受信者 IVR | `updateAutoReceptionistIVR` |

### ラインキー

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/extension/{extensionId}/line_keys` | ラインキーの位置と設定情報の取得 | `listLineKeySetting` |
| PATCH | `/phone/extension/{extensionId}/line_keys` | バッチ更新ラインのキー位置と設定情報 | `BatchUpdateLineKeySetting` |
| DELETE | `/phone/extension/{extensionId}/line_keys/{lineKeyId}` | ラインキーの設定を削除します。 | `DeleteLineKey` |

### モニタリンググループ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/monitoring_groups` | 監視グループをアカウントにリストする | `listMonitoringGroup` |
| POST | `/phone/monitoring_groups` | モニタリンググループを作成する | `createMonitoringGroup` |
| DELETE | `/phone/monitoring_groups/{monitoringGroupId}` | 監視グループを削除します。 | `deleteMonitoringGroup` |
| GET | `/phone/monitoring_groups/{monitoringGroupId}` | IDで監視グループを取得 | `getMonitoringGroupById` |
| PATCH | `/phone/monitoring_groups/{monitoringGroupId}` | モニタリンググループの更新 | `updateMonitoringGroup` |
| DELETE | `/phone/monitoring_groups/{monitoringGroupId}/monitor_members` | 監視グループからすべてのモニターまたは監視されたメンバーを削除します。 | `removeMembers` |
| GET | `/phone/monitoring_groups/{monitoringGroupId}/monitor_members` | モニタリンググループのメンバーをゲット | `listMembers` |
| POST | `/phone/monitoring_groups/{monitoringGroupId}/monitor_members` | モニタリンググループにメンバーを追加 | `addMembers` |
| DELETE | `/phone/monitoring_groups/{monitoringGroupId}/monitor_members/{memberExtensionId}` | 監視グループからメンバーを削除 | `removeMember` |

### アウトバウンドコール

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/common_areas/{commonAreaId}/outbound_calling/countries_regions` | 一般的なエリアレベルアウトバウンドの国や地域を把握 | `GetCommonAreaOutboundCallingCountriesAndRegions` |
| PATCH | `/phone/common_areas/{commonAreaId}/outbound_calling/countries_regions` | 一般的なエリアレベルの発信国や地域を更新 | `UpdateCommonAreaOutboundCallingCountriesOrRegions` |
| GET | `/phone/common_areas/{commonAreaId}/outbound_calling/exception_rules` | 共通エリアレベルアウトバウンド呼び出し例外ルールをリストする | `listCommonAreaOutboundCallingExceptionRule` |
| POST | `/phone/common_areas/{commonAreaId}/outbound_calling/exception_rules` | 一般的な領域レベルアウトバウンド呼び出し例外ルールを追加する | `AddCommonAreaOutboundCallingExceptionRule` |
| DELETE | `/phone/common_areas/{commonAreaId}/outbound_calling/exception_rules/{exceptionRuleId}` | 一般的なエリアレベルのアウトバウンド呼び出し例外ルールを削除します。 | `deleteCommonAreaOutboundCallingExceptionRule` |
| PATCH | `/phone/common_areas/{commonAreaId}/outbound_calling/exception_rules/{exceptionRuleId}` | 一般的なエリアレベルアウトバウンドコール例外ルールを更新する | `UpdateCommonAreaOutboundCallingExceptionRule` |
| GET | `/phone/outbound_calling/countries_regions` | 口座レベルのアウトバウンドの国や地域を把握 | `GetAccountOutboundCallingCountriesAndRegions` |
| PATCH | `/phone/outbound_calling/countries_regions` | 口座レベルのアウトバウンドの国や地域を更新 | `UpdateAccountOutboundCallingCountriesOrRegions` |
| GET | `/phone/outbound_calling/exception_rules` | リストアカウントレベルアウトバウンドコール例外ルール | `listAccountOutboundCallingExceptionRule` |
| POST | `/phone/outbound_calling/exception_rules` | アカウントレベルアウトバウンドコール例外ルールを追加する | `AddAccountOutboundCallingExceptionRule` |
| DELETE | `/phone/outbound_calling/exception_rules/{exceptionRuleId}` | アカウントレベルのアウトバウンドコール例外ルールを削除します。 | `deleteAccountOutboundCallingExceptionRule` |
| PATCH | `/phone/outbound_calling/exception_rules/{exceptionRuleId}` | 更新アカウントレベルアウトバウンドコール例外ルール | `UpdateAccountOutboundCallingExceptionRule` |
| GET | `/phone/sites/{siteId}/outbound_calling/countries_regions` | 地域と地域を発信するサイトレベルのアウトバウンド | `GetSiteOutboundCallingCountriesAndRegions` |
| PATCH | `/phone/sites/{siteId}/outbound_calling/countries_regions` | 地域別発信国や地域をアップデート | `UpdateSiteOutboundCallingCountriesOrRegions` |
| GET | `/phone/sites/{siteId}/outbound_calling/exception_rules` | リストサイトレベルのアウトバウンド呼び出し例外ルール | `listSiteOutboundCallingExceptionRule` |
| POST | `/phone/sites/{siteId}/outbound_calling/exception_rules` | サイトレベルのアウトバウンドコール例外ルールを追加する | `AddSiteOutboundCallingExceptionRule` |
| DELETE | `/phone/sites/{siteId}/outbound_calling/exception_rules/{exceptionRuleId}` | サイトレベルのアウトバウンドコール例外ルールを削除します。 | `deleteSiteOutboundCallingExceptionRule` |
| PATCH | `/phone/sites/{siteId}/outbound_calling/exception_rules/{exceptionRuleId}` | 更新サイトレベルアウトバウンドコール例外ルール | `UpdateSiteOutboundCallingExceptionRule` |
| GET | `/phone/users/{userId}/outbound_calling/countries_regions` | ユーザレベルのアウトバウンドの呼び出し国と地域を取得する | `GetUserOutboundCallingCountriesAndRegions` |
| PATCH | `/phone/users/{userId}/outbound_calling/countries_regions` | ユーザーのレベルアウトバウンドコール国や地域を更新 | `UpdateUserOutboundCallingCountriesOrRegions` |
| GET | `/phone/users/{userId}/outbound_calling/exception_rules` | ユーザレベルのアウトバウンド呼び出し例外ルールをリストする | `listUserOutboundCallingExceptionRule` |
| POST | `/phone/users/{userId}/outbound_calling/exception_rules` | ユーザーレベルアウトバウンドコール例外ルールを追加する | `AddUserOutboundCallingExceptionRule` |
| DELETE | `/phone/users/{userId}/outbound_calling/exception_rules/{exceptionRuleId}` | ユーザレベルのアウトバウンド呼び出し例外ルールを削除します。 | `deleteUserOutboundCallingExceptionRule` |
| PATCH | `/phone/users/{userId}/outbound_calling/exception_rules/{exceptionRuleId}` | ユーザレベルのアウトバウンドコール例外ルールを更新する | `UpdateUserOutboundCallingExceptionRule` |

### 携帯電話機器

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/devices` | リストデバイス | `listPhoneDevices` |
| POST | `/phone/devices` | デバイスを追加 | `addPhoneDevice` |
| POST | `/phone/devices/sync` | デスクホンを同期 | `syncPhoneDevice` |
| DELETE | `/phone/devices/{deviceId}` | デバイスを削除します。 | `deleteADevice` |
| GET | `/phone/devices/{deviceId}` | デバイスの詳細を取得する | `getADevice` |
| PATCH | `/phone/devices/{deviceId}` | デバイスを更新する | `updateADevice` |
| POST | `/phone/devices/{deviceId}/extensions` | 実体をデバイスに割り当てる | `addExtensionsToADevice` |
| DELETE | `/phone/devices/{deviceId}/extensions/{extensionId}` | デバイスからエンティティティティを割り当てる | `deleteExtensionFromADevice` |
| PUT | `/phone/devices/{deviceId}/provision_templates` | デバイスのプロビジョニングテンプレートを更新 | `updateProvisionTemplateToDevice` |
| POST | `/phone/devices/{deviceId}/reboot` | デスク電話を再起動 | `rebootPhoneDevice` |
| GET | `/phone/smartphones` | スマートフォンリスト | `ListSmartphones` |

### 電話番号

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/phone/byoc_numbers` | BYOCの電話番号を追加 | `addBYOCNumber` |
| DELETE | `/phone/numbers` | 不割り当ての電話番号を削除します。 | `deleteUnassignedPhoneNumbers` |
| GET | `/phone/numbers` | リストの電話番号 | `listAccountPhoneNumbers` |
| PATCH | `/phone/numbers/sites/{siteId}` | サイトの不割り当ての電話番号を更新する | `updateSiteForUnassignedPhoneNumbers` |
| GET | `/phone/numbers/{phoneNumberId}` | 電話番号を取得する | `getPhoneNumberDetails` |
| PATCH | `/phone/numbers/{phoneNumberId}` | 電話番号の更新 | `updatePhoneNumberDetails` |
| POST | `/phone/users/{userId}/phone_numbers` | ユーザに電話番号を割り当てる | `assignPhoneNumber` |
| DELETE | `/phone/users/{userId}/phone_numbers/{phoneNumberId}` | 電話番号を割り当てる | `UnassignPhoneNumber` |

### 電話プラン

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/calling_plans` | リストコールプラン | `listCallingPlans` |
| GET | `/phone/plans` | プラン情報 | `listPhonePlans` |

### 電話の役割

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/roles` | 携帯電話のロールをリスト | `ListPhoneRoles` |
| POST | `/phone/roles` | 電話の役割を重複 | `DuplicatePhoneRole` |
| DELETE | `/phone/roles/{roleId}` | 電話ロールを削除 | `DeletePhoneRole` |
| GET | `/phone/roles/{roleId}` | 役割情報の取得 | `getRoleInformation` |
| PATCH | `/phone/roles/{roleId}` | 電話の役割を更新する | `UpdatePhoneRole` |
| DELETE | `/phone/roles/{roleId}/members` | 役割のメンバーを削除 | `DelRoleMembers` |
| GET | `/phone/roles/{roleId}/members` | 役割の一覧メンバー | `ListRoleMembers` |
| POST | `/phone/roles/{roleId}/members` | 役割にメンバーを追加 | `AddRoleMembers` |
| DELETE | `/phone/roles/{roleId}/targets` | 電話ロールターゲットを削除 | `DeletePhoneRoleTargets` |
| GET | `/phone/roles/{roleId}/targets` | 携帯電話のロールターゲットをリスト | `ListPhoneRoleTargets` |
| POST | `/phone/roles/{roleId}/targets` | 電話ロールターゲットを追加する | `AddPhoneRoleTargets` |

### プライベートディレクトリ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/private_directory/members` | プライベートディレクトリの登録 | `listPrivateDirectoryMembers` |
| POST | `/phone/private_directory/members` | 会員をプライベートディレクトリに追加する | `addMembersToAPrivateDirectory` |
| DELETE | `/phone/private_directory/members/{extensionId}` | プライベートディレクトリからメンバーを削除 | `removeAMemberFromAPrivateDirectory` |
| PATCH | `/phone/private_directory/members/{extensionId}` | プライベートディレクトリメンバーを更新 | `updateAPrivateDirectoryMember` |

### プロバイダー交換

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/carrier_peering/numbers` | リストキャリアのピアリング電話番号。 | `listCarrierPeeringPhoneNumbers` |
| DELETE | `/phone/peering/numbers` | ピアリングの電話番号を削除します。 | `deletePeeringPhoneNumbers` |
| GET | `/phone/peering/numbers` | ピアリングの電話番号をリストする | `listPeeringPhoneNumbers` |
| PATCH | `/phone/peering/numbers` | ピアリングの電話番号を更新する | `updatePeeringPhoneNumbers` |
| POST | `/phone/peering/numbers` | ピアリングの電話番号を追加する | `addPeeringPhoneNumbers` |

### テンプレートのプロビジョニング

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/provision_templates` | リストのプロビネーションテンプレート | `listAccountProvisionTemplate` |
| POST | `/phone/provision_templates` | 暫定テンプレートを追加する | `addProvisionTemplate` |
| DELETE | `/phone/provision_templates/{templateId}` | 暫定テンプレートの削除 | `deleteProvisionTemplate` |
| GET | `/phone/provision_templates/{templateId}` | 暫定テンプレートを入手 | `GetProvisionTemplate` |
| PATCH | `/phone/provision_templates/{templateId}` | 暫定テンプレートを更新する | `updateProvisionTemplate` |

### レコーディング

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/call_logs/{id}/recordings` | 通話IDで録音 | `getPhoneRecordingsByCallIdOrCallLogId` |
| GET | `/phone/recording/download/{fileId}` | 電話録音をダウンロード | `phoneDownloadRecordingFile` |
| GET | `/phone/recording_transcript/download/{recordingId}` | 電話録音の成績証明書をダウンロード | `phoneDownloadRecordingTranscript` |
| GET | `/phone/recordings` | 通話録音を取得する | `getPhoneRecordings` |
| DELETE | `/phone/recordings/{recordingId}` | コール録音を削除 | `deleteCallRecording` |
| PATCH | `/phone/recordings/{recordingId}` | 自動削除フィールドの更新 | `UpdateAutoDeleteField` |
| PUT | `/phone/recordings/{recordingId}/status` | 記録ステータスの更新 | `UpdateRecordingStatus` |
| GET | `/phone/users/{userId}/recordings` | ユーザーの録画を取得します。 | `phoneUserRecordings` |

### レポート

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/reports/call_charges` | コールチャージ利用レポートを入手 | `GetCallChargesUsageReport` |
| GET | `/phone/reports/fax_charges` | FAX利用料金のレポートを入手 | `Getfaxchargesusagereport` |
| GET | `/phone/reports/operationlogs` | 運用ログレポートを入手 | `getPSOperationLogs` |
| GET | `/phone/reports/sms_charges` | SMS/MMS の料金使用レポートを入手 | `GetSMSChargesUsageReport` |

### ルールのルール

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/routing_rules` | リストディレクトリバックアップルーティングルール | `listRoutingRule` |
| POST | `/phone/routing_rules` | ディレクトリバックアップルーティングルールの追加 | `addRoutingRule` |
| DELETE | `/phone/routing_rules/{routingRuleId}` | ディレクトリバックアップルーティングルールを削除します。 | `deleteRoutingRule` |
| GET | `/phone/routing_rules/{routingRuleId}` | ディレクトリバックアップルーティングルールを取得する | `getRoutingRule` |
| PATCH | `/phone/routing_rules/{routingRuleId}` | ディレクトリバックアップルーティングルールの更新 | `updateRoutingRule` |

### テンプレートの設定

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/setting_templates` | テンプレートの設定 | `listSettingTemplates` |
| POST | `/phone/setting_templates` | 設定テンプレートを追加する | `addSettingTemplate` |
| GET | `/phone/setting_templates/{templateId}` | テンプレートの詳細の設定 | `getSettingTemplate` |
| PATCH | `/phone/setting_templates/{templateId}` | 設定テンプレートを更新する | `updateSettingTemplate` |

### 設定

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/policies/{policyType}` | 口座ポリシーの詳細を取得する | `GetAccountPolicyDetails` |
| PATCH | `/phone/policies/{policyType}` | 口座開設方針 | `updateAccountPolicy` |
| GET | `/phone/ported_numbers/orders` | ポート番号のリスト | `listPortedNumbers` |
| GET | `/phone/ported_numbers/orders/{orderId}` | ポート番号の詳細情報を入手 | `getPortedNumbersDetails` |
| GET | `/phone/settings` | 電話アカウント設定を取得する | `phoneSetting` |
| PATCH | `/phone/settings` | 電話アカウントの設定を更新する | `updatePhoneSettings` |
| GET | `/phone/sip_groups` | リストSIPグループ | `listSipGroups` |
| GET | `/phone/sip_trunk/trunks` | BYOC SIPトランク | `listBYOCSIPTrunk` |

### 共有ライン外観

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/shared_line_appearances` | リスト共有ライン外観 | `listSharedLineAppearances` |

### シェアライングループ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/shared_line_groups` | 共有行グループをリストする | `listSharedLineGroups` |
| POST | `/phone/shared_line_groups` | 共有行グループを作成する | `createASharedLineGroup` |
| GET | `/phone/shared_line_groups/{sharedLineGroupId}` | 共有行グループを取得する | `getASharedLineGroup` |
| GET | `/phone/shared_line_groups/{sharedLineGroupId}/policies` | 共有行グループポリシーを取得する | `getSharedLineGroupPolicy` |
| PATCH | `/phone/shared_line_groups/{sharedLineGroupId}/policies` | 共有行グループポリシーを更新する | `updateSharedLineGroupPolicy` |
| DELETE | `/phone/shared_line_groups/{slgId}` | 共有行グループを削除します。 | `deleteASharedLineGroup` |
| PATCH | `/phone/shared_line_groups/{slgId}` | 共有行グループを更新する | `updateASharedLineGroup` |
| DELETE | `/phone/shared_line_groups/{slgId}/members` | 共有行グループからメンバーを割り当てる | `deleteMembersOfSLG` |
| POST | `/phone/shared_line_groups/{slgId}/members` | 共有行グループにメンバーを追加 | `addMembersToSharedLineGroup` |
| DELETE | `/phone/shared_line_groups/{slgId}/members/{memberId}` | 共有行グループからメンバーを割り当てる | `deleteAMemberSLG` |
| DELETE | `/phone/shared_line_groups/{slgId}/phone_numbers` | すべての電話番号を割り当てる | `deletePhoneNumbersSLG` |
| POST | `/phone/shared_line_groups/{slgId}/phone_numbers` | 電話番号を割り当てる | `assignPhoneNumbersSLG` |
| DELETE | `/phone/shared_line_groups/{slgId}/phone_numbers/{phoneNumberId}` | 電話番号を割り当てる | `deleteAPhoneNumberSLG` |
| DELETE | `/phone/shared_line_groups/{slgId}/policies/{policyType}` | SLG ポリシーの設定を削除します。 | `removeSLGPolicySubSetting` |
| PATCH | `/phone/shared_line_groups/{slgId}/policies/{policyType}` | SLGポリシーの設定を更新 | `updateSLGPolicySubSetting` |
| POST | `/phone/shared_line_groups/{slgId}/policies/{policyType}` | 共有行グループにポリシー設定を追加 | `addSLGPolicySubSetting` |

### コンテンツ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/sites` | 携帯電話のサイトをリスト | `listPhoneSites` |
| POST | `/phone/sites` | 電話サイトを作成する | `createPhoneSite` |
| DELETE | `/phone/sites/{siteId}` | 携帯電話のサイトを削除します。 | `deletePhoneSite` |
| GET | `/phone/sites/{siteId}` | 電話サイトの詳細を取得する | `getASite` |
| PATCH | `/phone/sites/{siteId}` | 携帯電話のサイトの詳細を更新する | `updateSiteDetails` |
| DELETE | `/phone/sites/{siteId}/outbound_caller_id/customized_numbers` | カスタマイズされたアウトバウンドの発信者 ID の電話番号を削除します。 | `deleteSiteOutboundCallerNumbers` |
| GET | `/phone/sites/{siteId}/outbound_caller_id/customized_numbers` | リスト カスタマイズされたアウトバウンドの呼び出し者 ID の電話番号 | `listSiteCustomizeOutboundCallerNumbers` |
| POST | `/phone/sites/{siteId}/outbound_caller_id/customized_numbers` | カスタマイズされたアウトバウンド コール  ID の電話番号を追加します。 | `addSiteOutboundCallerNumbers` |
| DELETE | `/phone/sites/{siteId}/settings/{settingType}` | サイトの設定を削除します。 | `deleteSiteSetting` |
| GET | `/phone/sites/{siteId}/settings/{settingType}` | 電話サイトの設定を取得する | `getSiteSettingForType` |
| PATCH | `/phone/sites/{siteId}/settings/{settingType}` | サイトの設定を更新する | `updateSiteSetting` |
| POST | `/phone/sites/{siteId}/settings/{settingType}` | サイト設定を追加する | `addSiteSetting` |

### SMS

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/phone/sms/messages` | SMSメッセージの投稿 | `postSmsMessage` |
| GET | `/phone/sms/sessions` | 口座のSMSセッションを入手 | `accountSmsSession` |
| GET | `/phone/sms/sessions/{sessionId}` | SMSセッションの詳細を入手 | `smsSessionDetails` |
| GET | `/phone/sms/sessions/{sessionId}/messages/{messageId}` | メッセージを ID で SMS をゲット | `smsByMessageId` |
| GET | `/phone/sms/sessions/{sessionId}/sync` | セッションIDでSMSを同期 | `smsSessionSync` |
| GET | `/phone/users/{userId}/sms/sessions` | ユーザーのSMSセッションを入手 | `userSmsSession` |
| GET | `/phone/users/{userId}/sms/sessions/sync` | 注文を降下するユーザーのSMSセッションをリスト | `GetSmsSessions` |

### SMSキャンペーン

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/sms_campaigns` | SMSキャンペーンをリスト | `listAccountSMSCampaigns` |
| GET | `/phone/sms_campaigns/{smsCampaignId}` | SMSキャンペーンを入手 | `GetSMSCampaign` |
| POST | `/phone/sms_campaigns/{smsCampaignId}/phone_numbers` | SMSキャンペーンに電話番号を割り当てる | `assignCampaignPhoneNumbers` |
| GET | `/phone/sms_campaigns/{smsCampaignId}/phone_numbers/opt_status` | SMSキャンペーンに割り当てられた電話番号の一覧表示 | `getNumberCampaignOptStatus` |
| PATCH | `/phone/sms_campaigns/{smsCampaignId}/phone_numbers/opt_status` | SMSキャンペーンに割り当てられた電話番号のオプトステータスを更新する | `updateNumberCampaignOptStatus` |
| DELETE | `/phone/sms_campaigns/{smsCampaignId}/phone_numbers/{phoneNumberId}` | 電話番号を割り当てる | `unassignCampaignPhoneNumber` |
| GET | `/phone/user/{userId}/sms_campaigns/phone_numbers/opt_status` | ユーザーの電話番号のオプトステータスをリスト | `getUserNumberCampaignOptStatus` |

### SMS の一貫した

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/sms_consent/{consentId}/phone_numbers/opt_status` | SMS の承諾に割り当てられた電話番号の可否をリストアップ | `getNumberConsentOptStatus` |

### ユーザー

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/users` | 携帯電話のユーザーをリスト | `listPhoneUsers` |
| POST | `/phone/users/batch` | バッチはユーザーを追加 | `batchAddUsers` |
| PUT | `/phone/users/batch` | 複数のユーザーのプロパティを一括で更新 | `updateUsersPropertiesInBatch` |
| GET | `/phone/users/{userId}` | ユーザーのプロファイルを取得する | `phoneUser` |
| PATCH | `/phone/users/{userId}` | ユーザーのプロファイルを更新する | `updateUserProfile` |
| POST | `/phone/users/{userId}/calling_plans` | 呼び出しプランをユーザに割り当てる | `assignCallingPlan` |
| PUT | `/phone/users/{userId}/calling_plans` | ユーザーの呼び出しプランを更新する | `updateCallingPlan` |
| DELETE | `/phone/users/{userId}/calling_plans/{planType}` | ユーザの呼び出し計画をUnassign | `unassignCallingPlan` |
| DELETE | `/phone/users/{userId}/outbound_caller_id/customized_numbers` | ユーザーのカスタマイズされたアウトバウンドの発信者 ID の電話番号を削除します。 | `deleteUserOutboundCallerNumbers` |
| GET | `/phone/users/{userId}/outbound_caller_id/customized_numbers` | カスタマイズしたアウトバウンドコール ID のユーザー番号をリスト | `listUserCustomizeOutboundCallerNumbers` |
| POST | `/phone/users/{userId}/outbound_caller_id/customized_numbers` | ユーザーのカスタマイズされたアウトバウンドコール ID のための電話番号を追加します。 | `addUserOutboundCallerNumbers` |
| GET | `/phone/users/{userId}/policies/{policyType}` | ユーザーポリシーの詳細を取得する | `GetUserPolicyDetails` |
| PATCH | `/phone/users/{userId}/policies/{policyType}` | ユーザーのポリシーを更新する | `updateUserPolicy` |
| GET | `/phone/users/{userId}/settings` | ユーザーのプロファイル設定を取得する | `phoneUserSettings` |
| PATCH | `/phone/users/{userId}/settings` | ユーザーのプロファイル設定を更新する | `updateUserSettings` |
| DELETE | `/phone/users/{userId}/settings/{settingType}` | ユーザーの共有アクセス設定を削除します。 | `deleteUserSetting` |
| PATCH | `/phone/users/{userId}/settings/{settingType}` | ユーザーの共有アクセス設定を更新する | `updateUserSetting` |
| POST | `/phone/users/{userId}/settings/{settingType}` | ユーザーの共有アクセス設定を追加します。 | `addUserSetting` |

### ボイスメール

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/users/{userId}/call_logs/{id}/voice_mail` | コールログからユーザボイスメールの詳細を取得する | `getVoicemailDetailsByCallIdOrCallLogId` |
| GET | `/phone/users/{userId}/voice_mails` | ユーザーのボイスメールを入手 | `phoneUserVoiceMails` |
| GET | `/phone/voice_mails` | ボイスメールをアカウントで取得 | `accountVoiceMails` |
| GET | `/phone/voice_mails/download/{fileId}` | 携帯電話のボイスメールをダウンロード | `phoneDownloadVoicemailFile` |
| DELETE | `/phone/voice_mails/{voicemailId}` | ボイスメールの削除 | `deleteVoicemail` |
| GET | `/phone/voice_mails/{voicemailId}` | ボイスメールの詳細を取得する | `getVoicemailDetails` |
| PATCH | `/phone/voice_mails/{voicemailId}` | ボイスメールの読み取りステータスを更新 | `updateVoicemailReadStatus` |

### Zoomルーム

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/phone/rooms` | ZoomルームのZoomルームをZoom電話ライセンスで表示 | `listZoomRooms` |
| POST | `/phone/rooms` | ZoomルームをZoom電話に追加 | `addZoomRoom` |
| GET | `/phone/rooms/unassigned` | ZoomルームをZoomなしの客室をリスト | `listUnassignedZoomRooms` |
| DELETE | `/phone/rooms/{roomId}` | ZPアカウントからZoomルームを削除します | `RemoveZoomRoom` |
| GET | `/phone/rooms/{roomId}` | ZoomルームをZoom電話ライセンスで取得 | `getZoomRoom` |
| PATCH | `/phone/rooms/{roomId}` | ZoomルームをZoom Phoneライセンスで更新 | `updateZoomRoom` |
| POST | `/phone/rooms/{roomId}/calling_plans` | Zoomルームにコールプランを割り当てる | `assignCallingPlanToRoom` |
| DELETE | `/phone/rooms/{roomId}/calling_plans/{type}` | Zoomルームからコールプランを削除します | `unassignCallingPlanFromRoom` |
| POST | `/phone/rooms/{roomId}/phone_numbers` | Zoomルームに電話番号を割り当てる | `assignPhoneNumberToZoomRoom` |
| DELETE | `/phone/rooms/{roomId}/phone_numbers/{phoneNumberId}` | Zoomルームから電話番号を削除します。 | `UnassignPhoneNumberFromZoomRoom` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Phone API

Authoritative endpoint inventory for Phone. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/phone/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 354 |
| Path templates | 213 |
| Tags | 47 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Accounts | 4 |
| Alerts | 5 |
| Audio Library | 6 |
| Auto Receptionists | 13 |
| Billing Account | 2 |
| Blocked List | 5 |
| Call Handling | 4 |
| Call Logs | 15 |
| Call Queues | 17 |
| Carrier Reseller | 4 |
| Common Areas | 17 |
| Dashboard | 11 |
| Device Line Keys | 2 |
| Dial by Name Directory | 6 |
| Emergency Addresses | 5 |
| Emergency Service Locations | 6 |
| External Contacts | 5 |
| Fax | 8 |
| Firmware Update Rules | 6 |
| Group Call Pickup | 8 |
| Groups | 3 |
| Inbound Blocked List | 10 |
| IVR | 2 |
| Line Keys | 3 |
| Monitoring Groups | 9 |
| Outbound Calling | 24 |
| Phone Devices | 11 |
| Phone Numbers | 8 |
| Phone Plans | 2 |
| Phone Roles | 11 |
| Private Directory | 4 |
| Provider Exchange | 5 |
| Provision Templates | 5 |
| Recordings | 8 |
| Reports | 4 |
| Routing Rules | 5 |
| Setting Templates | 4 |
| Settings | 8 |
| Shared Line Appearance | 1 |
| Shared Line Group | 16 |
| Sites | 12 |
| SMS | 7 |
| SMS Campaign | 7 |
| SMS Consent | 1 |
| Users | 18 |
| Voicemails | 7 |
| Zoom Rooms | 10 |

## Endpoints by Tag

### Accounts

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/account_settings` | List an account's Zoom Phone settings | `listZoomPhoneAccountSettings` |
| DELETE | `/phone/outbound_caller_id/customized_numbers` | Delete phone numbers for an account's customized outbound caller ID | `deleteOutboundCallerNumbers` |
| GET | `/phone/outbound_caller_id/customized_numbers` | List an account's customized outbound caller ID phone numbers | `listCustomizeOutboundCallerNumbers` |
| POST | `/phone/outbound_caller_id/customized_numbers` | Add phone numbers for an account's customized outbound caller ID | `addOutboundCallerNumbers` |

### Alerts

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/alert_settings` | List alert settings with paging query | `ListAlertSettingsWithPagingQuery` |
| POST | `/phone/alert_settings` | Add an alert setting | `AddAnAlertSetting` |
| DELETE | `/phone/alert_settings/{alertSettingId}` | Delete an alert setting | `DeleteAnAlertSetting` |
| GET | `/phone/alert_settings/{alertSettingId}` | Get alert setting details | `GetAlertSettingDetails` |
| PATCH | `/phone/alert_settings/{alertSettingId}` | Update an alert setting | `UpdateAnAlertSetting` |

### Audio Library

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/phone/audios/{audioId}` | Delete an audio item | `DeleteAudioItem` |
| GET | `/phone/audios/{audioId}` | Get an audio item | `GetAudioItem` |
| PATCH | `/phone/audios/{audioId}` | Update an audio item | `UpdateAudioItem` |
| GET | `/phone/users/{userId}/audios` | List audio items | `ListAudioItems` |
| POST | `/phone/users/{userId}/audios` | Add an audio item for text-to-speech conversion | `AddAnAudio` |
| POST | `/phone/users/{userId}/audios/batch` | Add audio items | `AddAudioItem` |

### Auto Receptionists

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/auto_receptionists` | List auto receptionists | `listAutoReceptionists` |
| POST | `/phone/auto_receptionists` | Add an auto receptionist | `addAutoReceptionist` |
| DELETE | `/phone/auto_receptionists/{autoReceptionistId}` | Delete a non-primary auto receptionist | `deleteAutoReceptionist` |
| GET | `/phone/auto_receptionists/{autoReceptionistId}` | Get an auto receptionist | `getAutoReceptionistDetail` |
| PATCH | `/phone/auto_receptionists/{autoReceptionistId}` | Update an auto receptionist | `updateAutoReceptionist` |
| DELETE | `/phone/auto_receptionists/{autoReceptionistId}/phone_numbers` | Unassign all phone numbers | `unassignAllPhoneNumsAutoReceptionist` |
| POST | `/phone/auto_receptionists/{autoReceptionistId}/phone_numbers` | Assign phone numbers | `assignPhoneNumbersAutoReceptionist` |
| DELETE | `/phone/auto_receptionists/{autoReceptionistId}/phone_numbers/{phoneNumberId}` | Unassign a phone number | `unassignAPhoneNumAutoReceptionist` |
| GET | `/phone/auto_receptionists/{autoReceptionistId}/policies` | Get an auto receptionist policy | `getAutoReceptionistsPolicy` |
| PATCH | `/phone/auto_receptionists/{autoReceptionistId}/policies` | Update an auto receptionist policy | `updateAutoReceptionistPolicy` |
| DELETE | `/phone/auto_receptionists/{autoReceptionistId}/policies/{policyType}` | Delete a policy subsetting | `DeletePolicy` |
| PATCH | `/phone/auto_receptionists/{autoReceptionistId}/policies/{policyType}` | Update a policy subsetting | `updatePolicy` |
| POST | `/phone/auto_receptionists/{autoReceptionistId}/policies/{policyType}` | Add a policy subsetting | `AddPolicy` |

### Billing Account

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/billing_accounts` | List billing accounts | `listBillingAccount` |
| GET | `/phone/billing_accounts/{billingAccountId}` | Get billing account details | `GetABillingAccount` |

### Blocked List

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/blocked_list` | List blocked lists | `listBlockedList` |
| POST | `/phone/blocked_list` | Create a blocked list | `addAnumberToBlockedList` |
| DELETE | `/phone/blocked_list/{blockedListId}` | Delete a blocked list | `deleteABlockedList` |
| GET | `/phone/blocked_list/{blockedListId}` | Get blocked list details | `getABlockedList` |
| PATCH | `/phone/blocked_list/{blockedListId}` | Update a blocked list | `updateBlockedList` |

### Call Handling

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/extension/{extensionId}/call_handling/settings` | Get call handling settings | `getCallHandling` |
| DELETE | `/phone/extension/{extensionId}/call_handling/settings/{settingType}` | Delete a call handling setting | `deleteCallHandling` |
| PATCH | `/phone/extension/{extensionId}/call_handling/settings/{settingType}` | Update a call handling setting | `updateCallHandling` |
| POST | `/phone/extension/{extensionId}/call_handling/settings/{settingType}` | Add a call handling setting | `addCallHandling` |

### Call Logs

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/call_element/{callElementId}` | Get call element | `getCallElement` |
| GET | `/phone/call_history` | Get account's call history | `accountCallHistory` |
| GET | `/phone/call_history/{callHistoryUuid}` | Get call history | `getCallPath` |
| PATCH | `/phone/call_history/{callLogId}/client_code` | Add a client code to a call history | `addClientCodeToCallHistory` |
| GET | `/phone/call_history_detail/{callHistoryId}` | Get call history detail | `getCallHistoryDetail` |
| GET | `/phone/call_logs` | Get account's call logs | `accountCallLogs` |
| GET | `/phone/call_logs/{callLogId}` | Get call log details | `getCallLogDetails` |
| PUT | `/phone/call_logs/{callLogId}/client_code` | Add a client code to a call log | `addClientCodeToCallLog` |
| GET | `/phone/user/{userId}/ai_call_summary/{aiCallSummaryId}` | Get User AI Call Summary Detail | `getUserAICallSummary` |
| GET | `/phone/users/{userId}/call_history` | Get user's call history | `phoneUserCallHistory` |
| GET | `/phone/users/{userId}/call_history/sync` | Sync user's call history | `syncUserCallHistory` |
| DELETE | `/phone/users/{userId}/call_history/{callLogId}` | Delete a user's call history | `deleteUserCallHistory` |
| GET | `/phone/users/{userId}/call_logs` | Get user's call logs | `phoneUserCallLogs` |
| GET | `/phone/users/{userId}/call_logs/sync` | Sync user's call logs | `syncUserCallLogs` |
| DELETE | `/phone/users/{userId}/call_logs/{callLogId}` | Delete a user's call log | `deleteCallLog` |

### Call Queues

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/call_queue_analytics` | List call queue analytics | `callqueueanalytics` |
| GET | `/phone/call_queues` | List call queues | `listCallQueues` |
| POST | `/phone/call_queues` | Create a call queue | `createCallQueue` |
| DELETE | `/phone/call_queues/{callQueueId}` | Delete a call queue | `deleteACallQueue` |
| GET | `/phone/call_queues/{callQueueId}` | Get call queue details | `getACallQueue` |
| PATCH | `/phone/call_queues/{callQueueId}` | Update call queue details | `updateCallQueue` |
| DELETE | `/phone/call_queues/{callQueueId}/members` | Unassign all members | `unassignAllMembers` |
| GET | `/phone/call_queues/{callQueueId}/members` | List call queue members | `listCallQueueMembers` |
| POST | `/phone/call_queues/{callQueueId}/members` | Add members to a call queue | `addMembersToCallQueue` |
| DELETE | `/phone/call_queues/{callQueueId}/members/{memberId}` | Unassign a member | `unassignMemberFromCallQueue` |
| DELETE | `/phone/call_queues/{callQueueId}/phone_numbers` | Unassign all phone numbers | `unassignAPhoneNumCallQueue` |
| POST | `/phone/call_queues/{callQueueId}/phone_numbers` | Assign numbers to a call queue | `assignPhoneToCallQueue` |
| DELETE | `/phone/call_queues/{callQueueId}/phone_numbers/{phoneNumberId}` | Unassign a phone number | `unAssignPhoneNumCallQueue` |
| DELETE | `/phone/call_queues/{callQueueId}/policies/{policyType}` | Delete a CQ policy setting | `removeCQPolicySubSetting` |
| PATCH | `/phone/call_queues/{callQueueId}/policies/{policyType}` | Update a call queue's policy subsetting | `updateCQPolicySubSetting` |
| POST | `/phone/call_queues/{callQueueId}/policies/{policyType}` | Add a policy subsetting to a call queue | `addCQPolicySubSetting` |
| GET | `/phone/call_queues/{callQueueId}/recordings` | Get call queue recordings | `getCallQueueRecordings` |

### Carrier Reseller

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/carrier_reseller/numbers` | List phone numbers | `listCRPhoneNumbers` |
| PATCH | `/phone/carrier_reseller/numbers` | Activate phone numbers | `activeCRPhoneNumbers` |
| POST | `/phone/carrier_reseller/numbers` | Create phone numbers | `createCRPhoneNumbers` |
| DELETE | `/phone/carrier_reseller/numbers/{number}` | Delete a phone number | `deleteCRPhoneNumber` |

### Common Areas

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/common_areas` | List common areas | `listCommonAreas` |
| POST | `/phone/common_areas` | Add a common area | `addCommonArea` |
| POST | `/phone/common_areas/activation_code` | Generate activation codes for common areas | `Generateactivationcodesforcommonareas` |
| GET | `/phone/common_areas/activation_codes` | List activation codes | `listActivationCodes` |
| POST | `/phone/common_areas/template_id/{templateId}` | Apply template to common areas | `ApplyTemplatetoCommonAreas` |
| DELETE | `/phone/common_areas/{commonAreaId}` | Delete a common area | `deleteCommonArea` |
| GET | `/phone/common_areas/{commonAreaId}` | Get common area details | `getACommonArea` |
| PATCH | `/phone/common_areas/{commonAreaId}` | Update common area | `updateCommonArea` |
| POST | `/phone/common_areas/{commonAreaId}/calling_plans` | Assign calling plans to a common area | `assignCallingPlansToCommonArea` |
| DELETE | `/phone/common_areas/{commonAreaId}/calling_plans/{type}` | Unassign a calling plan from the common area | `unassignCallingPlansFromCommonArea` |
| POST | `/phone/common_areas/{commonAreaId}/phone_numbers` | Assign phone numbers to a common area | `assignPhoneNumbersToCommonArea` |
| DELETE | `/phone/common_areas/{commonAreaId}/phone_numbers/{phoneNumberId}` | Unassign phone numbers from common area | `unassignPhoneNumbersFromCommonArea` |
| PATCH | `/phone/common_areas/{commonAreaId}/pin_code` | Update common area pin code | `UpdateCommonAreaPinCode` |
| GET | `/phone/common_areas/{commonAreaId}/settings` | Get common area settings | `getCommonAreaSettings` |
| DELETE | `/phone/common_areas/{commonAreaId}/settings/{settingType}` | Delete common area setting | `deleteCommonAreaSetting` |
| PATCH | `/phone/common_areas/{commonAreaId}/settings/{settingType}` | Update common area setting | `UpdateCommonAreaSetting` |
| POST | `/phone/common_areas/{commonAreaId}/settings/{settingType}` | Add common area setting | `AddCommonAreaSetting` |

### Dashboard

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/metrics/call_logs` | List call logs | `listCallLogsMetrics` |
| GET | `/phone/metrics/call_logs/{callId}/qos` | Get call QoS | `getCallQoS` |
| GET | `/phone/metrics/call_logs/{call_id}` | Get call details from call log | `getCallLogMetricsDetails` |
| GET | `/phone/metrics/emergency_services/default_emergency_address/users` | List default emergency address users | `listUserDefaultEmergencyAddress` |
| GET | `/phone/metrics/emergency_services/detectable_personal_location/users` | List detectable personal location users | `listUserDetectablePersonalLocation` |
| GET | `/phone/metrics/emergency_services/location_sharing_permission/users` | List users permission for location sharing | `listUserLocationSharingPermission` |
| GET | `/phone/metrics/emergency_services/nomadic_emergency_services/users` | List nomadic emergency services users | `listUserNomadicEmergencyServices` |
| GET | `/phone/metrics/emergency_services/realtime_location/devices` | List real time location for IP phones | `listPhoneRealtimelocation` |
| GET | `/phone/metrics/emergency_services/realtime_location/users` | List real time location for users | `listUserRealtimeLocation` |
| GET | `/phone/metrics/location_tracking` | List tracked locations | `listTrackedLocations` |
| GET | `/phone/metrics/past_calls` | List past call metrics | `listPastCallMetrics` |

### Device Line Keys

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/devices/{deviceId}/line_keys` | Get device line keys information | `listDeviceLineKeySetting` |
| PATCH | `/phone/devices/{deviceId}/line_keys` | Batch update device line key position | `batchUpdateDeviceLineKeySetting` |

### Dial by Name Directory

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/phone/dial_by_name_directory/extensions` | Delete users from a directory | `DeleteUsersFromDirectory` |
| GET | `/phone/dial_by_name_directory/extensions` | List users in directory | `ListUsersFromDirectory` |
| POST | `/phone/dial_by_name_directory/extensions` | Add users to a directory | `AddUsersToDirectory` |
| DELETE | `/phone/sites/{siteId}/dial_by_name_directory/extensions` | Delete users from a directory of a site | `DeleteUsersFromDirectoryBySite` |
| GET | `/phone/sites/{siteId}/dial_by_name_directory/extensions` | List users in a directory by site | `ListUsersFromDirectoryBySite` |
| POST | `/phone/sites/{siteId}/dial_by_name_directory/extensions` | Add users to a directory of a site | `AddUsersToDirectoryBySite` |

### Emergency Addresses

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/emergency_addresses` | List emergency addresses | `listEmergencyAddresses` |
| POST | `/phone/emergency_addresses` | Add an emergency address | `addEmergencyAddress` |
| DELETE | `/phone/emergency_addresses/{emergencyAddressId}` | Delete an emergency address | `deleteEmergencyAddress` |
| GET | `/phone/emergency_addresses/{emergencyAddressId}` | Get emergency address details | `getEmergencyAddress` |
| PATCH | `/phone/emergency_addresses/{emergencyAddressId}` | Update an emergency address | `updateEmergencyAddress` |

### Emergency Service Locations

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/phone/batch_locations` | Batch add emergency service locations | `batchAddLocations` |
| GET | `/phone/locations` | List emergency service locations | `listLocations` |
| POST | `/phone/locations` | Add an emergency service location | `addLocation` |
| DELETE | `/phone/locations/{locationId}` | Delete an emergency location | `deleteLocation` |
| GET | `/phone/locations/{locationId}` | Get emergency service location details | `getLocation` |
| PATCH | `/phone/locations/{locationId}` | Update emergency service location | `updateLocation` |

### External Contacts

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/external_contacts` | List external contacts | `listExternalContacts` |
| POST | `/phone/external_contacts` | Add an external contact | `addExternalContact` |
| DELETE | `/phone/external_contacts/{externalContactId}` | Delete an external contact | `deleteAExternalContact` |
| GET | `/phone/external_contacts/{externalContactId}` | Get external contact details | `getAExternalContact` |
| PATCH | `/phone/external_contacts/{externalContactId}` | Update external contact | `updateExternalContact` |

### Fax

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/fax/files` | Upload fax file | `UploadFaxFiles` |
| GET | `/phone/extension/{extensionId}/fax/logs` | Get extension's fax logs | `Getuser'sfaxlogs` |
| POST | `/phone/fax/documents` | Send fax | `SendEFax` |
| GET | `/phone/fax/logs` | Get account's fax logs | `GetAccount'sFaxLogs` |
| DELETE | `/phone/fax/logs/{faxLogId}` | Delete fax log | `DeleteFaxLog` |
| GET | `/phone/fax/logs/{faxLogId}` | Get fax log details | `GetFaxLogDetails` |
| PATCH | `/phone/fax/logs/{faxLogId}` | Update fax log read status | `UpdateFaxLogReadStatus` |
| GET | `/phone/fax/logs/{faxLogId}/file/{fileId}` | Download fax file | `Downloadfaxfile` |

### Firmware Update Rules

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/firmware_update_rules` | List firmware update rules | `ListFirmwareRules` |
| POST | `/phone/firmware_update_rules` | Add a firmware update rule | `AddFirmwareRule` |
| DELETE | `/phone/firmware_update_rules/{ruleId}` | Delete firmware update rule | `DeleteFirmwareUpdateRule` |
| GET | `/phone/firmware_update_rules/{ruleId}` | Get firmware update rule information | `GetFirmwareRuleDetail` |
| PATCH | `/phone/firmware_update_rules/{ruleId}` | Update firmware update rule | `UpdateFirmwareRule` |
| GET | `/phone/firmwares` | List updatable firmwares | `ListFirmwares` |

### Group Call Pickup

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/group_call_pickup` | List group call pickup objects | `listGCP` |
| POST | `/phone/group_call_pickup` | Add a group call pickup object | `addGCP` |
| DELETE | `/phone/group_call_pickup/{groupId}` | Delete group call pickup objects | `deleteGCP` |
| GET | `/phone/group_call_pickup/{groupId}` | Get call pickup group by ID | `GetGCP` |
| PATCH | `/phone/group_call_pickup/{groupId}` | Update the group call pickup information | `updateGCP` |
| GET | `/phone/group_call_pickup/{groupId}/members` | List call pickup group members | `listGCPMembers` |
| POST | `/phone/group_call_pickup/{groupId}/members` | Add members to a call pickup group | `addGCPMembers` |
| DELETE | `/phone/group_call_pickup/{groupId}/members/{extensionId}` | Remove members from call pickup group | `removeGCPMembers` |

### Groups

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/groups/{groupId}/policies/{policyType}` | Get group policy details | `GetGroupPolicyDetails` |
| PATCH | `/phone/groups/{groupId}/policies/{policyType}` | Update group policy | `updateGroupPolicy` |
| GET | `/phone/groups/{groupId}/settings` | Get group phone settings | `getGroupPhoneSettings` |

### Inbound Blocked List

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/phone/extension/{extensionId}/inbound_blocked/rules` | Delete an extension's inbound block rule | `DeleteExtensiontLevelInboundBlockRules` |
| GET | `/phone/extension/{extensionId}/inbound_blocked/rules` | List an extension's inbound block rules | `ListExtensionLevelInboundBlockRules` |
| POST | `/phone/extension/{extensionId}/inbound_blocked/rules` | Add an extension's inbound block rule | `AddExtensiontLevelInboundBlockRules` |
| DELETE | `/phone/inbound_blocked/extension_rules/statistics` | Delete an account's inbound blocked statistics | `DeleteAccountLevelInboundBlockedStatistics` |
| GET | `/phone/inbound_blocked/extension_rules/statistics` | List an account's inbound blocked statistics | `ListAccountLevelInboundBlockedStatistics` |
| PATCH | `/phone/inbound_blocked/extension_rules/statistics/blocked_for_all` | Mark a phone number as blocked for all extensions | `MarkPhoneNumberAsBlockedForAllExtensions` |
| DELETE | `/phone/inbound_blocked/rules` | Delete an account's inbound block rule | `DeleteAccountLevelInboundBlockRules` |
| GET | `/phone/inbound_blocked/rules` | List an account's inbound block rules | `ListAccountLevelInboundBlockRules` |
| POST | `/phone/inbound_blocked/rules` | Add an account's inbound block rule | `AddAccountLevelInboundBlockRules` |
| PATCH | `/phone/inbound_blocked/rules/{blockedRuleId}` | Update an account's inbound block rule | `UpdateAccountLevelInboundBlockRule` |

### IVR

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/auto_receptionists/{autoReceptionistId}/ivr` | Get auto receptionist IVR | `getAutoReceptionistIVR` |
| PATCH | `/phone/auto_receptionists/{autoReceptionistId}/ivr` | Update auto receptionist IVR | `updateAutoReceptionistIVR` |

### Line Keys

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/extension/{extensionId}/line_keys` | Get line key position and settings information | `listLineKeySetting` |
| PATCH | `/phone/extension/{extensionId}/line_keys` | Batch update line key position and settings information | `BatchUpdateLineKeySetting` |
| DELETE | `/phone/extension/{extensionId}/line_keys/{lineKeyId}` | Delete a line key setting. | `DeleteLineKey` |

### Monitoring Groups

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/monitoring_groups` | Get a list of monitoring groups on an account | `listMonitoringGroup` |
| POST | `/phone/monitoring_groups` | Create a monitoring group | `createMonitoringGroup` |
| DELETE | `/phone/monitoring_groups/{monitoringGroupId}` | Delete a monitoring group | `deleteMonitoringGroup` |
| GET | `/phone/monitoring_groups/{monitoringGroupId}` | Get monitoring group by ID | `getMonitoringGroupById` |
| PATCH | `/phone/monitoring_groups/{monitoringGroupId}` | Update a monitoring group | `updateMonitoringGroup` |
| DELETE | `/phone/monitoring_groups/{monitoringGroupId}/monitor_members` | Remove all monitors or monitored members from a monitoring group | `removeMembers` |
| GET | `/phone/monitoring_groups/{monitoringGroupId}/monitor_members` | Get members of a monitoring group | `listMembers` |
| POST | `/phone/monitoring_groups/{monitoringGroupId}/monitor_members` | Add members to a monitoring group | `addMembers` |
| DELETE | `/phone/monitoring_groups/{monitoringGroupId}/monitor_members/{memberExtensionId}` | Remove a member from a monitoring group | `removeMember` |

### Outbound Calling

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/common_areas/{commonAreaId}/outbound_calling/countries_regions` | Get common area level outbound calling countries and regions | `GetCommonAreaOutboundCallingCountriesAndRegions` |
| PATCH | `/phone/common_areas/{commonAreaId}/outbound_calling/countries_regions` | Update common area level outbound calling countries or regions | `UpdateCommonAreaOutboundCallingCountriesOrRegions` |
| GET | `/phone/common_areas/{commonAreaId}/outbound_calling/exception_rules` | List common area level outbound calling exception rules | `listCommonAreaOutboundCallingExceptionRule` |
| POST | `/phone/common_areas/{commonAreaId}/outbound_calling/exception_rules` | Add common area level outbound calling exception rule | `AddCommonAreaOutboundCallingExceptionRule` |
| DELETE | `/phone/common_areas/{commonAreaId}/outbound_calling/exception_rules/{exceptionRuleId}` | Delete common area level outbound calling exception rule | `deleteCommonAreaOutboundCallingExceptionRule` |
| PATCH | `/phone/common_areas/{commonAreaId}/outbound_calling/exception_rules/{exceptionRuleId}` | Update common area level outbound calling exception rule | `UpdateCommonAreaOutboundCallingExceptionRule` |
| GET | `/phone/outbound_calling/countries_regions` | Get account level outbound calling countries and regions | `GetAccountOutboundCallingCountriesAndRegions` |
| PATCH | `/phone/outbound_calling/countries_regions` | Update account level outbound calling countries or regions | `UpdateAccountOutboundCallingCountriesOrRegions` |
| GET | `/phone/outbound_calling/exception_rules` | List account level outbound calling exception rules | `listAccountOutboundCallingExceptionRule` |
| POST | `/phone/outbound_calling/exception_rules` | Add account level outbound calling exception rule | `AddAccountOutboundCallingExceptionRule` |
| DELETE | `/phone/outbound_calling/exception_rules/{exceptionRuleId}` | Delete account level outbound calling exception rule | `deleteAccountOutboundCallingExceptionRule` |
| PATCH | `/phone/outbound_calling/exception_rules/{exceptionRuleId}` | Update account level outbound calling exception rule | `UpdateAccountOutboundCallingExceptionRule` |
| GET | `/phone/sites/{siteId}/outbound_calling/countries_regions` | Get site level outbound calling countries and regions | `GetSiteOutboundCallingCountriesAndRegions` |
| PATCH | `/phone/sites/{siteId}/outbound_calling/countries_regions` | Update site level outbound calling countries or regions | `UpdateSiteOutboundCallingCountriesOrRegions` |
| GET | `/phone/sites/{siteId}/outbound_calling/exception_rules` | List site level outbound calling exception rules | `listSiteOutboundCallingExceptionRule` |
| POST | `/phone/sites/{siteId}/outbound_calling/exception_rules` | Add site level outbound calling exception rule | `AddSiteOutboundCallingExceptionRule` |
| DELETE | `/phone/sites/{siteId}/outbound_calling/exception_rules/{exceptionRuleId}` | Delete site level outbound calling exception rule | `deleteSiteOutboundCallingExceptionRule` |
| PATCH | `/phone/sites/{siteId}/outbound_calling/exception_rules/{exceptionRuleId}` | Update site level outbound calling exception rule | `UpdateSiteOutboundCallingExceptionRule` |
| GET | `/phone/users/{userId}/outbound_calling/countries_regions` | Get user level outbound calling countries and regions | `GetUserOutboundCallingCountriesAndRegions` |
| PATCH | `/phone/users/{userId}/outbound_calling/countries_regions` | Update user level outbound calling countries or regions | `UpdateUserOutboundCallingCountriesOrRegions` |
| GET | `/phone/users/{userId}/outbound_calling/exception_rules` | List user level outbound calling exception rules | `listUserOutboundCallingExceptionRule` |
| POST | `/phone/users/{userId}/outbound_calling/exception_rules` | Add user level outbound calling exception rule | `AddUserOutboundCallingExceptionRule` |
| DELETE | `/phone/users/{userId}/outbound_calling/exception_rules/{exceptionRuleId}` | Delete user level outbound calling exception rule | `deleteUserOutboundCallingExceptionRule` |
| PATCH | `/phone/users/{userId}/outbound_calling/exception_rules/{exceptionRuleId}` | Update user level outbound calling exception rule | `UpdateUserOutboundCallingExceptionRule` |

### Phone Devices

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/devices` | List devices | `listPhoneDevices` |
| POST | `/phone/devices` | Add a device | `addPhoneDevice` |
| POST | `/phone/devices/sync` | Sync deskphones | `syncPhoneDevice` |
| DELETE | `/phone/devices/{deviceId}` | Delete a device | `deleteADevice` |
| GET | `/phone/devices/{deviceId}` | Get device details | `getADevice` |
| PATCH | `/phone/devices/{deviceId}` | Update a device | `updateADevice` |
| POST | `/phone/devices/{deviceId}/extensions` | Assign an entity to a device | `addExtensionsToADevice` |
| DELETE | `/phone/devices/{deviceId}/extensions/{extensionId}` | Unassign an entity from the device | `deleteExtensionFromADevice` |
| PUT | `/phone/devices/{deviceId}/provision_templates` | Update provision template of a device | `updateProvisionTemplateToDevice` |
| POST | `/phone/devices/{deviceId}/reboot` | Reboot a desk phone | `rebootPhoneDevice` |
| GET | `/phone/smartphones` | List Smartphones | `ListSmartphones` |

### Phone Numbers

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/phone/byoc_numbers` | Add BYOC phone numbers | `addBYOCNumber` |
| DELETE | `/phone/numbers` | Delete unassigned phone numbers | `deleteUnassignedPhoneNumbers` |
| GET | `/phone/numbers` | List phone numbers | `listAccountPhoneNumbers` |
| PATCH | `/phone/numbers/sites/{siteId}` | Update a site's unassigned phone numbers | `updateSiteForUnassignedPhoneNumbers` |
| GET | `/phone/numbers/{phoneNumberId}` | Get a phone number | `getPhoneNumberDetails` |
| PATCH | `/phone/numbers/{phoneNumberId}` | Update a phone number | `updatePhoneNumberDetails` |
| POST | `/phone/users/{userId}/phone_numbers` | Assign a phone number to a user | `assignPhoneNumber` |
| DELETE | `/phone/users/{userId}/phone_numbers/{phoneNumberId}` | Unassign a phone number | `UnassignPhoneNumber` |

### Phone Plans

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/calling_plans` | List calling plans | `listCallingPlans` |
| GET | `/phone/plans` | List plan information | `listPhonePlans` |

### Phone Roles

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/roles` | List phone roles | `ListPhoneRoles` |
| POST | `/phone/roles` | Duplicate a phone role | `DuplicatePhoneRole` |
| DELETE | `/phone/roles/{roleId}` | Delete a phone role | `DeletePhoneRole` |
| GET | `/phone/roles/{roleId}` | Get role information | `getRoleInformation` |
| PATCH | `/phone/roles/{roleId}` | Update a phone role | `UpdatePhoneRole` |
| DELETE | `/phone/roles/{roleId}/members` | Delete members in a role | `DelRoleMembers` |
| GET | `/phone/roles/{roleId}/members` | List members in a role | `ListRoleMembers` |
| POST | `/phone/roles/{roleId}/members` | Add members to roles | `AddRoleMembers` |
| DELETE | `/phone/roles/{roleId}/targets` | Delete phone role targets | `DeletePhoneRoleTargets` |
| GET | `/phone/roles/{roleId}/targets` | List phone role targets | `ListPhoneRoleTargets` |
| POST | `/phone/roles/{roleId}/targets` | Add phone role targets | `AddPhoneRoleTargets` |

### Private Directory

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/private_directory/members` | List private directory members | `listPrivateDirectoryMembers` |
| POST | `/phone/private_directory/members` | Add members to a private directory | `addMembersToAPrivateDirectory` |
| DELETE | `/phone/private_directory/members/{extensionId}` | Remove a member from a private directory | `removeAMemberFromAPrivateDirectory` |
| PATCH | `/phone/private_directory/members/{extensionId}` | Update a private directory member | `updateAPrivateDirectoryMember` |

### Provider Exchange

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/carrier_peering/numbers` | List carrier peering phone numbers. | `listCarrierPeeringPhoneNumbers` |
| DELETE | `/phone/peering/numbers` | Remove peering phone numbers | `deletePeeringPhoneNumbers` |
| GET | `/phone/peering/numbers` | List peering phone numbers | `listPeeringPhoneNumbers` |
| PATCH | `/phone/peering/numbers` | Update peering phone numbers | `updatePeeringPhoneNumbers` |
| POST | `/phone/peering/numbers` | Add peering phone numbers | `addPeeringPhoneNumbers` |

### Provision Templates

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/provision_templates` | List provision templates | `listAccountProvisionTemplate` |
| POST | `/phone/provision_templates` | Add a provision template | `addProvisionTemplate` |
| DELETE | `/phone/provision_templates/{templateId}` | Delete a provision template | `deleteProvisionTemplate` |
| GET | `/phone/provision_templates/{templateId}` | Get a provision template | `GetProvisionTemplate` |
| PATCH | `/phone/provision_templates/{templateId}` | Update a provision template | `updateProvisionTemplate` |

### Recordings

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/call_logs/{id}/recordings` | Get recording by call ID | `getPhoneRecordingsByCallIdOrCallLogId` |
| GET | `/phone/recording/download/{fileId}` | Download a phone recording | `phoneDownloadRecordingFile` |
| GET | `/phone/recording_transcript/download/{recordingId}` | Download a phone recording transcript | `phoneDownloadRecordingTranscript` |
| GET | `/phone/recordings` | Get call recordings | `getPhoneRecordings` |
| DELETE | `/phone/recordings/{recordingId}` | Delete a call recording | `deleteCallRecording` |
| PATCH | `/phone/recordings/{recordingId}` | Update auto delete field | `UpdateAutoDeleteField` |
| PUT | `/phone/recordings/{recordingId}/status` | Update Recording Status | `UpdateRecordingStatus` |
| GET | `/phone/users/{userId}/recordings` | Get user's recordings | `phoneUserRecordings` |

### Reports

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/reports/call_charges` | Get call charges usage report | `GetCallChargesUsageReport` |
| GET | `/phone/reports/fax_charges` | Get fax charges usage report | `Getfaxchargesusagereport` |
| GET | `/phone/reports/operationlogs` | Get operation logs report | `getPSOperationLogs` |
| GET | `/phone/reports/sms_charges` | Get SMS/MMS charges usage report | `GetSMSChargesUsageReport` |

### Routing Rules

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/routing_rules` | List directory backup routing rules | `listRoutingRule` |
| POST | `/phone/routing_rules` | Add directory backup routing rule | `addRoutingRule` |
| DELETE | `/phone/routing_rules/{routingRuleId}` | Delete directory backup routing rule | `deleteRoutingRule` |
| GET | `/phone/routing_rules/{routingRuleId}` | Get directory backup routing rule | `getRoutingRule` |
| PATCH | `/phone/routing_rules/{routingRuleId}` | Update directory backup routing rule | `updateRoutingRule` |

### Setting Templates

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/setting_templates` | List setting templates | `listSettingTemplates` |
| POST | `/phone/setting_templates` | Add a setting template | `addSettingTemplate` |
| GET | `/phone/setting_templates/{templateId}` | Get setting template details | `getSettingTemplate` |
| PATCH | `/phone/setting_templates/{templateId}` | Update a setting template | `updateSettingTemplate` |

### Settings

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/policies/{policyType}` | Get account policy details | `GetAccountPolicyDetails` |
| PATCH | `/phone/policies/{policyType}` | Update account policy | `updateAccountPolicy` |
| GET | `/phone/ported_numbers/orders` | List ported numbers | `listPortedNumbers` |
| GET | `/phone/ported_numbers/orders/{orderId}` | Get ported numbers details | `getPortedNumbersDetails` |
| GET | `/phone/settings` | Get phone account settings | `phoneSetting` |
| PATCH | `/phone/settings` | Update phone account settings | `updatePhoneSettings` |
| GET | `/phone/sip_groups` | List SIP groups | `listSipGroups` |
| GET | `/phone/sip_trunk/trunks` | List BYOC SIP trunks | `listBYOCSIPTrunk` |

### Shared Line Appearance

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/shared_line_appearances` | List shared line appearances | `listSharedLineAppearances` |

### Shared Line Group

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/shared_line_groups` | List shared line groups | `listSharedLineGroups` |
| POST | `/phone/shared_line_groups` | Create a shared line group | `createASharedLineGroup` |
| GET | `/phone/shared_line_groups/{sharedLineGroupId}` | Get a shared line group | `getASharedLineGroup` |
| GET | `/phone/shared_line_groups/{sharedLineGroupId}/policies` | Get a shared line group policy | `getSharedLineGroupPolicy` |
| PATCH | `/phone/shared_line_groups/{sharedLineGroupId}/policies` | Update a shared line group policy | `updateSharedLineGroupPolicy` |
| DELETE | `/phone/shared_line_groups/{slgId}` | Delete a shared line group | `deleteASharedLineGroup` |
| PATCH | `/phone/shared_line_groups/{slgId}` | Update a shared line group | `updateASharedLineGroup` |
| DELETE | `/phone/shared_line_groups/{slgId}/members` | Unassign members from a shared line group | `deleteMembersOfSLG` |
| POST | `/phone/shared_line_groups/{slgId}/members` | Add members to a shared line group | `addMembersToSharedLineGroup` |
| DELETE | `/phone/shared_line_groups/{slgId}/members/{memberId}` | Unassign a member from a shared line group | `deleteAMemberSLG` |
| DELETE | `/phone/shared_line_groups/{slgId}/phone_numbers` | Unassign all phone numbers | `deletePhoneNumbersSLG` |
| POST | `/phone/shared_line_groups/{slgId}/phone_numbers` | Assign phone numbers | `assignPhoneNumbersSLG` |
| DELETE | `/phone/shared_line_groups/{slgId}/phone_numbers/{phoneNumberId}` | Unassign a phone number | `deleteAPhoneNumberSLG` |
| DELETE | `/phone/shared_line_groups/{slgId}/policies/{policyType}` | Delete an SLG policy setting | `removeSLGPolicySubSetting` |
| PATCH | `/phone/shared_line_groups/{slgId}/policies/{policyType}` | Update an SLG policy setting | `updateSLGPolicySubSetting` |
| POST | `/phone/shared_line_groups/{slgId}/policies/{policyType}` | Add a policy setting to a shared line group | `addSLGPolicySubSetting` |

### Sites

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/sites` | List phone sites | `listPhoneSites` |
| POST | `/phone/sites` | Create a phone site | `createPhoneSite` |
| DELETE | `/phone/sites/{siteId}` | Delete a phone site | `deletePhoneSite` |
| GET | `/phone/sites/{siteId}` | Get phone site details | `getASite` |
| PATCH | `/phone/sites/{siteId}` | Update phone site details | `updateSiteDetails` |
| DELETE | `/phone/sites/{siteId}/outbound_caller_id/customized_numbers` | Remove customized outbound caller ID phone numbers | `deleteSiteOutboundCallerNumbers` |
| GET | `/phone/sites/{siteId}/outbound_caller_id/customized_numbers` | List customized outbound caller ID phone numbers | `listSiteCustomizeOutboundCallerNumbers` |
| POST | `/phone/sites/{siteId}/outbound_caller_id/customized_numbers` | Add customized outbound caller ID phone numbers | `addSiteOutboundCallerNumbers` |
| DELETE | `/phone/sites/{siteId}/settings/{settingType}` | Delete a site setting | `deleteSiteSetting` |
| GET | `/phone/sites/{siteId}/settings/{settingType}` | Get a phone site setting | `getSiteSettingForType` |
| PATCH | `/phone/sites/{siteId}/settings/{settingType}` | Update the site setting | `updateSiteSetting` |
| POST | `/phone/sites/{siteId}/settings/{settingType}` | Add a site setting | `addSiteSetting` |

### SMS

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/phone/sms/messages` | Post SMS message | `postSmsMessage` |
| GET | `/phone/sms/sessions` | Get account's SMS sessions | `accountSmsSession` |
| GET | `/phone/sms/sessions/{sessionId}` | Get SMS session details | `smsSessionDetails` |
| GET | `/phone/sms/sessions/{sessionId}/messages/{messageId}` | Get SMS by message ID | `smsByMessageId` |
| GET | `/phone/sms/sessions/{sessionId}/sync` | Sync SMS by session ID | `smsSessionSync` |
| GET | `/phone/users/{userId}/sms/sessions` | Get user's SMS sessions | `userSmsSession` |
| GET | `/phone/users/{userId}/sms/sessions/sync` | List user's SMS sessions in descending order | `GetSmsSessions` |

### SMS Campaign

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/sms_campaigns` | List SMS campaigns | `listAccountSMSCampaigns` |
| GET | `/phone/sms_campaigns/{smsCampaignId}` | Get an SMS campaign | `GetSMSCampaign` |
| POST | `/phone/sms_campaigns/{smsCampaignId}/phone_numbers` | Assign a phone number to SMS campaign | `assignCampaignPhoneNumbers` |
| GET | `/phone/sms_campaigns/{smsCampaignId}/phone_numbers/opt_status` | List opt statuses of phone numbers assigned to SMS campaign | `getNumberCampaignOptStatus` |
| PATCH | `/phone/sms_campaigns/{smsCampaignId}/phone_numbers/opt_status` | Update opt statuses of phone numbers assigned to SMS campaign | `updateNumberCampaignOptStatus` |
| DELETE | `/phone/sms_campaigns/{smsCampaignId}/phone_numbers/{phoneNumberId}` | Unassign a phone number | `unassignCampaignPhoneNumber` |
| GET | `/phone/user/{userId}/sms_campaigns/phone_numbers/opt_status` | List user's opt statuses of phone numbers | `getUserNumberCampaignOptStatus` |

### SMS Consent

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/sms_consent/{consentId}/phone_numbers/opt_status` | List opt statuses of phone numbers assigned to SMS consent | `getNumberConsentOptStatus` |

### Users

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/users` | List phone users | `listPhoneUsers` |
| POST | `/phone/users/batch` | Batch add users | `batchAddUsers` |
| PUT | `/phone/users/batch` | Update multiple users' properties in batch | `updateUsersPropertiesInBatch` |
| GET | `/phone/users/{userId}` | Get a user's profile | `phoneUser` |
| PATCH | `/phone/users/{userId}` | Update a user's profile | `updateUserProfile` |
| POST | `/phone/users/{userId}/calling_plans` | Assign calling plan to a user | `assignCallingPlan` |
| PUT | `/phone/users/{userId}/calling_plans` | Update user's calling plan | `updateCallingPlan` |
| DELETE | `/phone/users/{userId}/calling_plans/{planType}` | Unassign user's calling plan | `unassignCallingPlan` |
| DELETE | `/phone/users/{userId}/outbound_caller_id/customized_numbers` | Remove users' customized outbound caller ID phone numbers | `deleteUserOutboundCallerNumbers` |
| GET | `/phone/users/{userId}/outbound_caller_id/customized_numbers` | List users' phone numbers for a customized outbound caller ID | `listUserCustomizeOutboundCallerNumbers` |
| POST | `/phone/users/{userId}/outbound_caller_id/customized_numbers` | Add phone numbers for users' customized outbound caller ID | `addUserOutboundCallerNumbers` |
| GET | `/phone/users/{userId}/policies/{policyType}` | Get user policy details | `GetUserPolicyDetails` |
| PATCH | `/phone/users/{userId}/policies/{policyType}` | Update user policy | `updateUserPolicy` |
| GET | `/phone/users/{userId}/settings` | Get a user's profile settings | `phoneUserSettings` |
| PATCH | `/phone/users/{userId}/settings` | Update a user's profile settings | `updateUserSettings` |
| DELETE | `/phone/users/{userId}/settings/{settingType}` | Delete a user's shared access setting | `deleteUserSetting` |
| PATCH | `/phone/users/{userId}/settings/{settingType}` | Update a user's shared access setting | `updateUserSetting` |
| POST | `/phone/users/{userId}/settings/{settingType}` | Add a user's shared access setting | `addUserSetting` |

### Voicemails

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/users/{userId}/call_logs/{id}/voice_mail` | Get user voicemail details from a call log | `getVoicemailDetailsByCallIdOrCallLogId` |
| GET | `/phone/users/{userId}/voice_mails` | Get user's voicemails | `phoneUserVoiceMails` |
| GET | `/phone/voice_mails` | Get account voicemails | `accountVoiceMails` |
| GET | `/phone/voice_mails/download/{fileId}` | Download a phone voicemail | `phoneDownloadVoicemailFile` |
| DELETE | `/phone/voice_mails/{voicemailId}` | Delete a voicemail | `deleteVoicemail` |
| GET | `/phone/voice_mails/{voicemailId}` | Get voicemail details | `getVoicemailDetails` |
| PATCH | `/phone/voice_mails/{voicemailId}` | Update Voicemail Read Status | `updateVoicemailReadStatus` |

### Zoom Rooms

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/phone/rooms` | List Zoom Rooms under Zoom Phone license | `listZoomRooms` |
| POST | `/phone/rooms` | Add a Zoom Room to a Zoom Phone | `addZoomRoom` |
| GET | `/phone/rooms/unassigned` | List Zoom Rooms without Zoom Phone assignment | `listUnassignedZoomRooms` |
| DELETE | `/phone/rooms/{roomId}` | Remove a Zoom Room from a ZP account | `RemoveZoomRoom` |
| GET | `/phone/rooms/{roomId}` | Get a Zoom Room under Zoom Phone license | `getZoomRoom` |
| PATCH | `/phone/rooms/{roomId}` | Update a Zoom Room under Zoom Phone license | `updateZoomRoom` |
| POST | `/phone/rooms/{roomId}/calling_plans` | Assign calling plans to a Zoom Room | `assignCallingPlanToRoom` |
| DELETE | `/phone/rooms/{roomId}/calling_plans/{type}` | Remove a calling plan from a Zoom Room | `unassignCallingPlanFromRoom` |
| POST | `/phone/rooms/{roomId}/phone_numbers` | Assign phone numbers to a Zoom Room | `assignPhoneNumberToZoomRoom` |
| DELETE | `/phone/rooms/{roomId}/phone_numbers/{phoneNumberId}` | Remove a phone number from a Zoom Room | `UnassignPhoneNumberFromZoomRoom` |
````

</details>
