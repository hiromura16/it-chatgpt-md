# Zoom会議API

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/meetings.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/meetings.md`

# Zoom会議API

ミーティングの正規エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/meetings/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 183 |
| パステンプレート | 128 |
| 投稿ナビゲーション | 19 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| アーチメイト | 6 |
| クラウド録画 | 17 |
| デバイス | 13 |
| H323 装置 | 4 |
| ミーティングアプリ | 2 |
| 商談会 | 5 |
| 招待状・登録 | 10 |
| ライブストリーミング | 4 |
| 会議 | 13 |
| PAC | 1 |
| ポリス | 7 |
| レポート | 23 |
| SIPの電話 | 4 |
| スケジュール | 3 |
| 調査結果 | 3 |
| テンプレート | 2 |
| 追跡フィールド | 5 |
| TSP | 8 |
| ウェビナー | 53 |

## タグによるエンドポイント

### アーチメイト

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/archive_files` | 保存したファイルのリスト | `listArchivedFiles` |
| GET | `/archive_files/statistics` | アーカイブされたファイル統計情報を入手 | `getArchivedFileStatistics` |
| PATCH | `/archive_files/{fileId}` | アーカイブされたファイルの自動削除ステータスを更新 | `updateArchivedFile` |
| GET | `/meetings/{meetingId}/jointoken/local_archiving` | 地域のアーカイブトークンを収集 | `meetingLocalArchivingArchiveToken` |
| DELETE | `/past_meetings/{meetingUUID}/archive_files` | ミーティングのアーカイブされたファイルを削除します。 | `deleteArchivedFiles` |
| GET | `/past_meetings/{meetingUUID}/archive_files` | 会議のアーカイブされたファイルを入手する | `getArchivedFiles` |

### クラウド録画

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/meetings/{meetingId}/recordings` | ミーティングやウェビナー録画の削除 | `recordingDelete` |
| GET | `/meetings/{meetingId}/recordings` | ミーティング録画を入手 | `recordingGet` |
| GET | `/meetings/{meetingId}/recordings/analytics_details` | ミーティングやウェビナー録画の分析の詳細を入手 | `analytics_details` |
| GET | `/meetings/{meetingId}/recordings/analytics_summary` | ミーティングやウェビナー録画の分析要約を入手 | `analytics_summary` |
| GET | `/meetings/{meetingId}/recordings/registrants` | リスト録画登録者 | `meetingRecordingRegistrants` |
| POST | `/meetings/{meetingId}/recordings/registrants` | 録音登録者を作成する | `meetingRecordingRegistrantCreate` |
| GET | `/meetings/{meetingId}/recordings/registrants/questions` | 会員登録の質問 | `recordingRegistrantsQuestionsGet` |
| PATCH | `/meetings/{meetingId}/recordings/registrants/questions` | 会員登録に関する質問 | `recordingRegistrantQuestionUpdate` |
| PUT | `/meetings/{meetingId}/recordings/registrants/status` | 参加登録者ステータスを更新 | `meetingRecordingRegistrantStatus` |
| GET | `/meetings/{meetingId}/recordings/settings` | 録画設定を会議に取得 | `recordingSettingUpdate` |
| PATCH | `/meetings/{meetingId}/recordings/settings` | ミーティング録画設定の更新 | `recordingSettingsUpdate` |
| DELETE | `/meetings/{meetingId}/recordings/{recordingId}` | ミーティングやウェビナー用の録画ファイルを削除します。 | `recordingDeleteOne` |
| PUT | `/meetings/{meetingId}/recordings/{recordingId}/status` | 単一の録音を回復する | `recordingStatusUpdateOne` |
| DELETE | `/meetings/{meetingId}/transcript` | 会議やウェビナーのトランスクリプトを削除します。 | `DeleteMeetingTranscript` |
| GET | `/meetings/{meetingId}/transcript` | 会議の成績証明書を入手する | `GetMeetingTranscript` |
| PUT | `/meetings/{meetingUUID}/recordings/status` | 会議の録画を回復する | `recordingStatusUpdate` |
| GET | `/users/{userId}/recordings` | すべての録音をリスト | `recordingsList` |

### デバイス

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/devices` | リストデバイス | `listDevices` |
| POST | `/devices` | 新規デバイスを追加 | `addDevice` |
| GET | `/devices/groups` | ZDMグループ情報を入手 | `Getzdmgroupinfo` |
| POST | `/devices/zpa/assignment` | デバイスをユーザやコモンアレアに割り当てる | `Assigndevicetoauser/commonarea` |
| GET | `/devices/zpa/settings` | ユーザ ID でZoom電話アプライアンス設定を取得 | `GetZpaDeviceListProfileSettingOfaUser` |
| POST | `/devices/zpa/upgrade` | ZPAファームウェアまたはアプリのアップグレード | `UpgradeZpas/app` |
| DELETE | `/devices/zpa/vendors/{vendor}/mac_addresses/{macAddress}` | ベンダーとマックアドレスでZPAデバイスを削除します。 | `DeleteZpaDeviceByVendorAndMacAddress` |
| GET | `/devices/zpa/zdm_groups/{zdmGroupId}/versions` | ZPAバージョン情報を入手 | `GetZpaVersioninfo` |
| DELETE | `/devices/{deviceId}` | デバイスを削除します。 | `deleteDevice` |
| GET | `/devices/{deviceId}` | デバイスの詳細を取得 | `getDevice` |
| PATCH | `/devices/{deviceId}` | デバイスの変更 | `updateDevice` |
| PATCH | `/devices/{deviceId}/assign_group` | デバイスをグループに割り当てる | `assginGroup` |
| PATCH | `/devices/{deviceId}/assignment` | デバイス協会の変更 | `changeDeviceAssociation` |

### H323 装置

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/h323/devices` | H.323/SIP デバイスをリスト | `deviceList` |
| POST | `/h323/devices` | H.323/SIP デバイスを作成する | `deviceCreate` |
| DELETE | `/h323/devices/{deviceId}` | H.323/SIP デバイスを削除します。 | `deviceDelete` |
| PATCH | `/h323/devices/{deviceId}` | H.323/SIP デバイスを更新 | `deviceUpdate` |

### ミーティングアプリ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/meetings/{meetingId}/open_apps` | ミーティングアプリの削除 | `meetingAppDelete` |
| POST | `/meetings/{meetingId}/open_apps` | ミーティングアプリを追加する | `meetingAppAdd` |

### 商談会

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/live_meetings/{meetingId}/chat/messages/{messageId}` | ライブミーティングメッセージの削除 | `deleteMeetingChatMessageById` |
| PATCH | `/live_meetings/{meetingId}/chat/messages/{messageId}` | ライブミーティングメッセージを更新する | `updateMeetingChatMessageById` |
| PATCH | `/live_meetings/{meetingId}/events` | 入出力制御 | `inMeetingControl` |
| GET | `/meetings/{meetingId}/jointoken/local_recording` | ローカル録画のためのミーティングの参加トークンを入手 | `meetingLocalRecordingJoinToken` |
| GET | `/meetings/{meetingId}/token` | ミーティングのトークンを入手 | `meetingToken` |

### 招待状・登録

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/meetings/{meetingId}/batch_registrants` | バッチ登録の実行 | `addBatchRegistrants` |
| GET | `/meetings/{meetingId}/invitation` | ミーティング招待状を入手 | `meetingInvitation` |
| POST | `/meetings/{meetingId}/invite_links` | ミーティングの招待状リンクを作成する | `meetingInviteLinksCreate` |
| GET | `/meetings/{meetingId}/registrants` | リスト会議の登録者 | `meetingRegistrants` |
| POST | `/meetings/{meetingId}/registrants` | 会議登録者を追加 | `meetingRegistrantCreate` |
| GET | `/meetings/{meetingId}/registrants/questions` | リスト登録質問 | `meetingRegistrantsQuestionsGet` |
| PATCH | `/meetings/{meetingId}/registrants/questions` | 会員登録に関する質問 | `meetingRegistrantQuestionUpdate` |
| PUT | `/meetings/{meetingId}/registrants/status` | Registrantのステータスを更新する | `meetingRegistrantStatus` |
| DELETE | `/meetings/{meetingId}/registrants/{registrantId}` | 会議登録者を削除します。 | `meetingregistrantdelete` |
| GET | `/meetings/{meetingId}/registrants/{registrantId}` | 会議登録者を獲得 | `meetingRegistrantGet` |

### ライブストリーミング

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/meetings/{meetingId}/jointoken/live_streaming` | ライブストリーミングのためのミーティングの参加トークンを入手 | `meetingLiveStreamingJoinToken` |
| GET | `/meetings/{meetingId}/livestream` | ライブストリームの詳細を取得する | `getMeetingLiveStreamDetails` |
| PATCH | `/meetings/{meetingId}/livestream` | ライブストリームを更新する | `meetingLiveStreamUpdate` |
| PATCH | `/meetings/{meetingId}/livestream/status` | ライブストリームステータスの更新 | `meetingLiveStreamStatusUpdate` |

### 会議

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| PATCH | `/live_meetings/{meetingId}/rtms_app/status` | 参加者のリアルタイムメディアストリーム(RTMS)アプリステータスを更新 | `meetingRTMSStatusUpdate` |
| DELETE | `/meetings/{meetingId}` | ミーティングを削除 | `meetingDelete` |
| GET | `/meetings/{meetingId}` | 会議をゲット | `meeting` |
| PATCH | `/meetings/{meetingId}` | ミーティングを更新する | `meetingUpdate` |
| POST | `/meetings/{meetingId}/sip_dialing` | パスコードでSIP URIに会う | `getSipDialingWithPasscode` |
| PUT | `/meetings/{meetingId}/status` | ミーティングのステータスを更新する | `meetingStatus` |
| GET | `/past_meetings/{meetingId}` | 過去のミーティングの詳細を入手 | `pastMeetingDetails` |
| GET | `/past_meetings/{meetingId}/instances` | 過去のミーティングインスタンスをリストする | `pastMeetings` |
| GET | `/past_meetings/{meetingId}/participants` | 過去のミーティング参加者をゲット | `pastMeetingParticipants` |
| GET | `/past_meetings/{meetingId}/qa` | 過去のミーティングのQ&A一覧 | `listPastMeetingQA` |
| GET | `/users/{userId}/meetings` | リストミーティング | `meetings` |
| POST | `/users/{userId}/meetings` | 会議の作成 | `meetingCreate` |
| GET | `/users/{userId}/upcoming_meetings` | 今後の会議をリストする | `listUpcomingMeeting` |

### PAC

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/users/{userId}/pac` | ユーザーの PAC アカウントを一覧表示 | `userPACs` |

### ポリス

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/meetings/{meetingId}/batch_polls` | バッチの投票作成を実行 | `createBatchPolls` |
| GET | `/meetings/{meetingId}/polls` | リストミーティングの投票 | `meetingPolls` |
| POST | `/meetings/{meetingId}/polls` | 会議の投票を作成する | `meetingPollCreate` |
| DELETE | `/meetings/{meetingId}/polls/{pollId}` | ミーティングの投票を削除します | `meetingPollDelete` |
| GET | `/meetings/{meetingId}/polls/{pollId}` | ミーティングの投票をゲット | `meetingPollGet` |
| PUT | `/meetings/{meetingId}/polls/{pollId}` | ミーティングの投票を更新する | `meetingPollUpdate` |
| GET | `/past_meetings/{meetingId}/polls` | 過去のミーティングの投票結果のリスト | `listPastMeetingPolls` |

### レポート

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/report/activities` | サインイン/アクティビティレポートの署名 | `reportSignInSignOutActivities` |
| GET | `/report/billing` | 請求レポートを入手 | `getBillingReport` |
| GET | `/report/billing/invoices` | 請求書のレポートを入手 | `getBillingInvoicesReports` |
| GET | `/report/cloud_recording` | クラウド録画利用レポートを入手 | `reportCloudRecording` |
| GET | `/report/daily` | 日常の使い方レポートを入手 | `reportDaily` |
| GET | `/report/history_meetings` | 歴史会議やウェビナーリストを入手 | `Gethistorymeetingandwebinarlist` |
| GET | `/report/meeting_activities` | ミーティング活動レポートを入手 | `reportMeetingactivitylogs` |
| GET | `/report/meetings/{meetingId}` | 会議の詳細レポートを入手 | `reportMeetingDetails` |
| GET | `/report/meetings/{meetingId}/participants` | 参加者レポートのミーティング | `reportMeetingParticipants` |
| GET | `/report/meetings/{meetingId}/polls` | 会議の投票レポートを入手 | `reportMeetingPolls` |
| GET | `/report/meetings/{meetingId}/qa` | Q&Aの会議レポートを入手 | `reportMeetingQA` |
| GET | `/report/meetings/{meetingId}/survey` | 会議調査レポートを入手 | `reportMeetingSurvey` |
| GET | `/report/operationlogs` | 運用ログレポートを入手 | `reportOperationLogs` |
| GET | `/report/remote_support` | リモートサポートレポートを入手 | `Getremotesupportreport` |
| GET | `/report/telephone` | 電話レポートを入手 | `reportTelephone` |
| GET | `/report/upcoming_events` | 今後のイベントレポートを入手 | `reportUpcomingEvents` |
| GET | `/report/users` | アクティブまたは非アクティブなホストレポートを入手 | `reportUsers` |
| GET | `/report/users/{userId}/meetings` | 会議レポートを入手 | `reportMeetings` |
| GET | `/report/webinars/{webinarId}` | ウェビナーの詳細レポートを入手 | `reportWebinarDetails` |
| GET | `/report/webinars/{webinarId}/participants` | 参加者レポートをWebinarに登録する | `reportWebinarParticipants` |
| GET | `/report/webinars/{webinarId}/polls` | ウェビナーの投票レポートを入手 | `reportWebinarPolls` |
| GET | `/report/webinars/{webinarId}/qa` | ウェビナーQ&Aレポートを入手 | `reportWebinarQA` |
| GET | `/report/webinars/{webinarId}/survey` | ウェビナーアンケートレポートを入手 | `reportWebinarSurvey` |

### SIPの電話

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/sip_phones/phones` | リストSIPの電話 | `ListSIPPhonePhones` |
| POST | `/sip_phones/phones` | SIP電話を有効にする | `EnableSIPPhonePhones` |
| DELETE | `/sip_phones/phones/{phoneId}` | SIP電話を削除 | `deleteSIPPhonePhones` |
| PATCH | `/sip_phones/phones/{phoneId}` | SIP電話の更新 | `UpdateSIPPhonePhones` |

### スケジュール

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/meetings/meeting_summaries` | 口座の会議やウェビナーの要約をリスト | `Listmeetingsummaries` |
| DELETE | `/meetings/{meetingId}/meeting_summary` | ミーティングやウェビナーの要約を削除します。 | `Deletemeetingorwebinarsummary` |
| GET | `/meetings/{meetingId}/meeting_summary` | ミーティングやウェビナーの要約を取得する | `Getameetingsummary` |

### 調査結果

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/meetings/{meetingId}/survey` | 会議アンケートの削除 | `meetingSurveyDelete` |
| GET | `/meetings/{meetingId}/survey` | 会議アンケートをゲット | `meetingSurveyGet` |
| PATCH | `/meetings/{meetingId}/survey` | 会議アンケートの更新 | `meetingSurveyUpdate` |

### テンプレート

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/users/{userId}/meeting_templates` | リストミーティングテンプレート | `listMeetingTemplates` |
| POST | `/users/{userId}/meeting_templates` | 既存のミーティングからミーティングテンプレートを作成する | `meetingTemplateCreate` |

### 追跡フィールド

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/tracking_fields` | リスト追跡フィールド | `trackingfieldList` |
| POST | `/tracking_fields` | トラッキングフィールドを作成する | `trackingfieldCreate` |
| DELETE | `/tracking_fields/{fieldId}` | トラッキングフィールドを削除します。 | `trackingfieldDelete` |
| GET | `/tracking_fields/{fieldId}` | トラッキングフィールドを取得する | `trackingfieldGet` |
| PATCH | `/tracking_fields/{fieldId}` | トラッキングフィールドの更新 | `trackingfieldUpdate` |

### TSP

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/tsp` | 口座のTSP情報を入手 | `tsp` |
| PATCH | `/tsp` | 口座のTSP情報を更新 | `tspUpdate` |
| GET | `/users/{userId}/tsp` | ユーザーのTSPアカウントを一覧表示 | `userTSPs` |
| POST | `/users/{userId}/tsp` | ユーザーのTSPアカウントを追加 | `userTSPCreate` |
| PATCH | `/users/{userId}/tsp/settings` | TSP ユーザのグローバルダイヤルイン URL を設定する | `tspUrlUpdate` |
| DELETE | `/users/{userId}/tsp/{tspId}` | ユーザーのTSPアカウントを削除 | `userTSPDelete` |
| GET | `/users/{userId}/tsp/{tspId}` | ユーザーのTSPアカウントを取得する | `userTSP` |
| PATCH | `/users/{userId}/tsp/{tspId}` | TSPアカウントの更新 | `userTSPUpdate` |

### ウェビナー

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/live_webinars/{webinarId}/chat/messages/{messageId}` | ライブウェビナーメッセージの削除 | `deleteWebinarChatMessageById` |
| GET | `/past_webinars/{webinarId}/absentees` | ウェビナーの出席者をゲット | `webinarAbsentees` |
| GET | `/past_webinars/{webinarId}/instances` | 過去のウェビナーインスタンスをリストする | `pastWebinars` |
| GET | `/past_webinars/{webinarId}/participants` | 参加者リスト | `listWebinarParticipants` |
| GET | `/past_webinars/{webinarId}/polls` | 過去のウェビナー投票結果のリスト | `listPastWebinarPollResults` |
| GET | `/past_webinars/{webinarId}/qa` | 過去のウェビナーのQ&A一覧 | `listPastWebinarQA` |
| GET | `/users/{userId}/webinar_templates` | リストウェビナーテンプレート | `listWebinarTemplates` |
| POST | `/users/{userId}/webinar_templates` | webinarテンプレートを作成する | `webinarTemplateCreate` |
| GET | `/users/{userId}/webinars` | リストウェビナー | `webinars` |
| POST | `/users/{userId}/webinars` | webinar を作成する | `webinarCreate` |
| DELETE | `/webinars/{webinarId}` | webinar を削除 | `webinarDelete` |
| GET | `/webinars/{webinarId}` | ウェビナーを入手 | `webinar` |
| PATCH | `/webinars/{webinarId}` | ウェビナーの更新 | `webinarUpdate` |
| POST | `/webinars/{webinarId}/batch_registrants` | バッチ登録の実行 | `addBatchWebinarRegistrants` |
| GET | `/webinars/{webinarId}/branding` | ウェビナーのセッションブランディングをゲット | `getWebinarBranding` |
| DELETE | `/webinars/{webinarId}/branding/name_tags` | webinar のブランディング名タグを削除します。 | `deleteWebinarBrandingNameTag` |
| POST | `/webinars/{webinarId}/branding/name_tags` | webinar のブランド名タグを作成する | `createWebinarBrandingNameTag` |
| PATCH | `/webinars/{webinarId}/branding/name_tags/{nameTagId}` | webinarのブランディングネームタグを更新 | `updateWebinarBrandingNameTag` |
| DELETE | `/webinars/{webinarId}/branding/virtual_backgrounds` | バーチャル背景をブランディングするWebinarの削除 | `deleteWebinarBrandingVB` |
| PATCH | `/webinars/{webinarId}/branding/virtual_backgrounds` | バーチャル背景をブランディングするWebinarのデフォルト設定 | `setWebinarBrandingVB` |
| POST | `/webinars/{webinarId}/branding/virtual_backgrounds` | バーチャル背景をブランディングするWebinarのブランディングをアップロード | `uploadWebinarBrandingVB` |
| DELETE | `/webinars/{webinarId}/branding/wallpaper` | ウェビナーのブランディング壁紙を削除します。 | `deleteWebinarBrandingWallpaper` |
| POST | `/webinars/{webinarId}/branding/wallpaper` | ウェビナーのブランディング壁紙をアップロード | `uploadWebinarBrandingWallpaper` |
| POST | `/webinars/{webinarId}/invite_links` | webinarの招待リンクを作成する | `webinarInviteLinksCreate` |
| GET | `/webinars/{webinarId}/jointoken/live_streaming` | ライブストリーミング用のウェビナーの参加トークンを入手 | `webinarLiveStreamingJoinToken` |
| GET | `/webinars/{webinarId}/jointoken/local_archiving` | ローカルアーカイブのためのウェビナーのアーカイブトークンを入手 | `webinarLocalArchivingArchiveToken` |
| GET | `/webinars/{webinarId}/jointoken/local_recording` | ローカル録画用のウェビナーの参加トークンを入手 | `webinarLocalRecordingJoinToken` |
| GET | `/webinars/{webinarId}/livestream` | ライブストリームの詳細を取得する | `getWebinarLiveStreamDetails` |
| PATCH | `/webinars/{webinarId}/livestream` | ライブストリームを更新する | `webinarLiveStreamUpdate` |
| PATCH | `/webinars/{webinarId}/livestream/status` | ライブストリームステータスの更新 | `webinarLiveStreamStatusUpdate` |
| DELETE | `/webinars/{webinarId}/panelists` | すべてのペパーニストを削除します | `webinarPanelistsDelete` |
| GET | `/webinars/{webinarId}/panelists` | リストパネリスト | `webinarPanelists` |
| POST | `/webinars/{webinarId}/panelists` | パネリストの追加 | `webinarPanelistCreate` |
| DELETE | `/webinars/{webinarId}/panelists/{panelistId}` | パーパニストを削除します。 | `webinarPanelistDelete` |
| GET | `/webinars/{webinarId}/polls` | ウェビナーの投票をリストする | `webinarPolls` |
| POST | `/webinars/{webinarId}/polls` | webinarの投票を作成する | `webinarPollCreate` |
| DELETE | `/webinars/{webinarId}/polls/{pollId}` | webinar 投票を削除する | `webinarPollDelete` |
| GET | `/webinars/{webinarId}/polls/{pollId}` | ウェビナーの投票をゲット | `webinarPollGet` |
| PUT | `/webinars/{webinarId}/polls/{pollId}` | ウェビナーの投票を更新する | `webinarPollUpdate` |
| GET | `/webinars/{webinarId}/registrants` | リスト webinar の登録者 | `webinarRegistrants` |
| POST | `/webinars/{webinarId}/registrants` | ウェビナー登録者を追加 | `webinarRegistrantCreate` |
| GET | `/webinars/{webinarId}/registrants/questions` | リスト登録質問 | `webinarRegistrantsQuestionsGet` |
| PATCH | `/webinars/{webinarId}/registrants/questions` | 会員登録に関する質問 | `webinarRegistrantQuestionUpdate` |
| PUT | `/webinars/{webinarId}/registrants/status` | Registrantのステータスを更新する | `webinarRegistrantStatus` |
| DELETE | `/webinars/{webinarId}/registrants/{registrantId}` | ウェビナー登録者を削除します。 | `deleteWebinarRegistrant` |
| GET | `/webinars/{webinarId}/registrants/{registrantId}` | ウェビナー登録者をゲット | `webinarRegistrantGet` |
| POST | `/webinars/{webinarId}/sip_dialing` | パスコードでWebinar SIP URIを入手 | `getWebinarSipDialingWithPasscode` |
| PUT | `/webinars/{webinarId}/status` | ウェビナーステータスの更新 | `webinarStatus` |
| DELETE | `/webinars/{webinarId}/survey` | ウェビナーアンケートの削除 | `webinarSurveyDelete` |
| GET | `/webinars/{webinarId}/survey` | ウェビナーアンケートをゲット | `webinarSurveyGet` |
| PATCH | `/webinars/{webinarId}/survey` | ウェビナーアンケートの更新 | `webinarSurveyUpdate` |
| GET | `/webinars/{webinarId}/token` | webinar のトークンを取得する | `webinarToken` |
| GET | `/webinars/{webinarId}/tracking_sources` | ウェビナー追跡ソースを入手 | `getTrackingSources` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Meetings API

Authoritative endpoint inventory for Meetings. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/meetings/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 183 |
| Path templates | 128 |
| Tags | 19 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Archiving | 6 |
| Cloud Recording | 17 |
| Devices | 13 |
| H323 Devices | 4 |
| In-Meeting Apps | 2 |
| In-Meeting Features | 5 |
| Invitation & Registration | 10 |
| Live streaming | 4 |
| Meetings | 13 |
| PAC | 1 |
| Polls | 7 |
| Reports | 23 |
| SIP Phone | 4 |
| Summaries | 3 |
| Surveys | 3 |
| Templates | 2 |
| Tracking Field | 5 |
| TSP | 8 |
| Webinars | 53 |

## Endpoints by Tag

### Archiving

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/archive_files` | List archived files | `listArchivedFiles` |
| GET | `/archive_files/statistics` | Get archived file statistics | `getArchivedFileStatistics` |
| PATCH | `/archive_files/{fileId}` | Update an archived file's auto-delete status | `updateArchivedFile` |
| GET | `/meetings/{meetingId}/jointoken/local_archiving` | Get a meeting's archive token for local archiving | `meetingLocalArchivingArchiveToken` |
| DELETE | `/past_meetings/{meetingUUID}/archive_files` | Delete a meeting's archived files | `deleteArchivedFiles` |
| GET | `/past_meetings/{meetingUUID}/archive_files` | Get a meeting's archived files | `getArchivedFiles` |

### Cloud Recording

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/meetings/{meetingId}/recordings` | Delete meeting or webinar recordings | `recordingDelete` |
| GET | `/meetings/{meetingId}/recordings` | Get meeting recordings | `recordingGet` |
| GET | `/meetings/{meetingId}/recordings/analytics_details` | Get a meeting or webinar recording's analytics details | `analytics_details` |
| GET | `/meetings/{meetingId}/recordings/analytics_summary` | Get a meeting or webinar recording's analytics summary | `analytics_summary` |
| GET | `/meetings/{meetingId}/recordings/registrants` | List recording registrants | `meetingRecordingRegistrants` |
| POST | `/meetings/{meetingId}/recordings/registrants` | Create a recording registrant | `meetingRecordingRegistrantCreate` |
| GET | `/meetings/{meetingId}/recordings/registrants/questions` | Get registration questions | `recordingRegistrantsQuestionsGet` |
| PATCH | `/meetings/{meetingId}/recordings/registrants/questions` | Update registration questions | `recordingRegistrantQuestionUpdate` |
| PUT | `/meetings/{meetingId}/recordings/registrants/status` | Update a registrant's status | `meetingRecordingRegistrantStatus` |
| GET | `/meetings/{meetingId}/recordings/settings` | Get meeting recording settings | `recordingSettingUpdate` |
| PATCH | `/meetings/{meetingId}/recordings/settings` | Update meeting recording settings | `recordingSettingsUpdate` |
| DELETE | `/meetings/{meetingId}/recordings/{recordingId}` | Delete a recording file for a meeting or webinar | `recordingDeleteOne` |
| PUT | `/meetings/{meetingId}/recordings/{recordingId}/status` | Recover a single recording | `recordingStatusUpdateOne` |
| DELETE | `/meetings/{meetingId}/transcript` | Delete a meeting or webinar transcript | `DeleteMeetingTranscript` |
| GET | `/meetings/{meetingId}/transcript` | Get a meeting transcript | `GetMeetingTranscript` |
| PUT | `/meetings/{meetingUUID}/recordings/status` | Recover meeting recordings | `recordingStatusUpdate` |
| GET | `/users/{userId}/recordings` | List all recordings | `recordingsList` |

### Devices

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/devices` | List devices | `listDevices` |
| POST | `/devices` | Add a new device | `addDevice` |
| GET | `/devices/groups` | Get ZDM group info | `Getzdmgroupinfo` |
| POST | `/devices/zpa/assignment` | Assign a device to a user or commonarea | `Assigndevicetoauser/commonarea` |
| GET | `/devices/zpa/settings` | Get Zoom Phone Appliance settings by user ID | `GetZpaDeviceListProfileSettingOfaUser` |
| POST | `/devices/zpa/upgrade` | Upgrade ZPA firmware or app | `UpgradeZpas/app` |
| DELETE | `/devices/zpa/vendors/{vendor}/mac_addresses/{macAddress}` | Delete ZPA device by vendor and mac address | `DeleteZpaDeviceByVendorAndMacAddress` |
| GET | `/devices/zpa/zdm_groups/{zdmGroupId}/versions` | Get ZPA version info | `GetZpaVersioninfo` |
| DELETE | `/devices/{deviceId}` | Delete device | `deleteDevice` |
| GET | `/devices/{deviceId}` | Get device detail | `getDevice` |
| PATCH | `/devices/{deviceId}` | Change device | `updateDevice` |
| PATCH | `/devices/{deviceId}/assign_group` | Assign a device to a group | `assginGroup` |
| PATCH | `/devices/{deviceId}/assignment` | Change device association | `changeDeviceAssociation` |

### H323 Devices

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/h323/devices` | List H.323/SIP devices | `deviceList` |
| POST | `/h323/devices` | Create a H.323/SIP device | `deviceCreate` |
| DELETE | `/h323/devices/{deviceId}` | Delete a H.323/SIP device | `deviceDelete` |
| PATCH | `/h323/devices/{deviceId}` | Update a H.323/SIP device | `deviceUpdate` |

### In-Meeting Apps

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/meetings/{meetingId}/open_apps` | Delete a meeting app | `meetingAppDelete` |
| POST | `/meetings/{meetingId}/open_apps` | Add a meeting app | `meetingAppAdd` |

### In-Meeting Features

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/live_meetings/{meetingId}/chat/messages/{messageId}` | Delete a live meeting message | `deleteMeetingChatMessageById` |
| PATCH | `/live_meetings/{meetingId}/chat/messages/{messageId}` | Update a live meeting message | `updateMeetingChatMessageById` |
| PATCH | `/live_meetings/{meetingId}/events` | In-meeting controls | `inMeetingControl` |
| GET | `/meetings/{meetingId}/jointoken/local_recording` | Get a meeting's join token for local recording | `meetingLocalRecordingJoinToken` |
| GET | `/meetings/{meetingId}/token` | Get meeting's token | `meetingToken` |

### Invitation & Registration

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/meetings/{meetingId}/batch_registrants` | Perform batch registration | `addBatchRegistrants` |
| GET | `/meetings/{meetingId}/invitation` | Get meeting invitation | `meetingInvitation` |
| POST | `/meetings/{meetingId}/invite_links` | Create a meeting's invite links | `meetingInviteLinksCreate` |
| GET | `/meetings/{meetingId}/registrants` | List meeting registrants | `meetingRegistrants` |
| POST | `/meetings/{meetingId}/registrants` | Add a meeting registrant | `meetingRegistrantCreate` |
| GET | `/meetings/{meetingId}/registrants/questions` | List registration questions | `meetingRegistrantsQuestionsGet` |
| PATCH | `/meetings/{meetingId}/registrants/questions` | Update registration questions | `meetingRegistrantQuestionUpdate` |
| PUT | `/meetings/{meetingId}/registrants/status` | Update registrant's status | `meetingRegistrantStatus` |
| DELETE | `/meetings/{meetingId}/registrants/{registrantId}` | Delete a meeting registrant | `meetingregistrantdelete` |
| GET | `/meetings/{meetingId}/registrants/{registrantId}` | Get a meeting registrant | `meetingRegistrantGet` |

### Live streaming

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/meetings/{meetingId}/jointoken/live_streaming` | Get a meeting's join token for live streaming | `meetingLiveStreamingJoinToken` |
| GET | `/meetings/{meetingId}/livestream` | Get livestream details | `getMeetingLiveStreamDetails` |
| PATCH | `/meetings/{meetingId}/livestream` | Update a livestream | `meetingLiveStreamUpdate` |
| PATCH | `/meetings/{meetingId}/livestream/status` | Update livestream status | `meetingLiveStreamStatusUpdate` |

### Meetings

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| PATCH | `/live_meetings/{meetingId}/rtms_app/status` | Update participant Real-Time Media Streams (RTMS) app status | `meetingRTMSStatusUpdate` |
| DELETE | `/meetings/{meetingId}` | Delete a meeting | `meetingDelete` |
| GET | `/meetings/{meetingId}` | Get a meeting | `meeting` |
| PATCH | `/meetings/{meetingId}` | Update a meeting | `meetingUpdate` |
| POST | `/meetings/{meetingId}/sip_dialing` | Get a meeting SIP URI with passcode | `getSipDialingWithPasscode` |
| PUT | `/meetings/{meetingId}/status` | Update meeting status | `meetingStatus` |
| GET | `/past_meetings/{meetingId}` | Get past meeting details | `pastMeetingDetails` |
| GET | `/past_meetings/{meetingId}/instances` | List past meeting instances | `pastMeetings` |
| GET | `/past_meetings/{meetingId}/participants` | Get past meeting participants | `pastMeetingParticipants` |
| GET | `/past_meetings/{meetingId}/qa` | List past meetings' Q&A | `listPastMeetingQA` |
| GET | `/users/{userId}/meetings` | List meetings | `meetings` |
| POST | `/users/{userId}/meetings` | Create a meeting | `meetingCreate` |
| GET | `/users/{userId}/upcoming_meetings` | List upcoming meetings | `listUpcomingMeeting` |

### PAC

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/users/{userId}/pac` | List a user's PAC accounts | `userPACs` |

### Polls

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/meetings/{meetingId}/batch_polls` | Perform batch poll creation | `createBatchPolls` |
| GET | `/meetings/{meetingId}/polls` | List meeting polls | `meetingPolls` |
| POST | `/meetings/{meetingId}/polls` | Create a meeting poll | `meetingPollCreate` |
| DELETE | `/meetings/{meetingId}/polls/{pollId}` | Delete a meeting poll | `meetingPollDelete` |
| GET | `/meetings/{meetingId}/polls/{pollId}` | Get a meeting poll | `meetingPollGet` |
| PUT | `/meetings/{meetingId}/polls/{pollId}` | Update a meeting poll | `meetingPollUpdate` |
| GET | `/past_meetings/{meetingId}/polls` | List past meeting's poll results | `listPastMeetingPolls` |

### Reports

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/report/activities` | Get sign In / sign out activity report | `reportSignInSignOutActivities` |
| GET | `/report/billing` | Get billing reports | `getBillingReport` |
| GET | `/report/billing/invoices` | Get billing invoice reports | `getBillingInvoicesReports` |
| GET | `/report/cloud_recording` | Get cloud recording usage report | `reportCloudRecording` |
| GET | `/report/daily` | Get daily usage report | `reportDaily` |
| GET | `/report/history_meetings` | Get history meeting and webinar list | `Gethistorymeetingandwebinarlist` |
| GET | `/report/meeting_activities` | Get a meeting activities report | `reportMeetingactivitylogs` |
| GET | `/report/meetings/{meetingId}` | Get meeting detail reports | `reportMeetingDetails` |
| GET | `/report/meetings/{meetingId}/participants` | Get meeting participant reports | `reportMeetingParticipants` |
| GET | `/report/meetings/{meetingId}/polls` | Get meeting poll reports | `reportMeetingPolls` |
| GET | `/report/meetings/{meetingId}/qa` | Get meeting Q&A report | `reportMeetingQA` |
| GET | `/report/meetings/{meetingId}/survey` | Get meeting survey report | `reportMeetingSurvey` |
| GET | `/report/operationlogs` | Get operation logs report | `reportOperationLogs` |
| GET | `/report/remote_support` | Get remote support report | `Getremotesupportreport` |
| GET | `/report/telephone` | Get telephone reports | `reportTelephone` |
| GET | `/report/upcoming_events` | Get upcoming events report | `reportUpcomingEvents` |
| GET | `/report/users` | Get active or inactive host reports | `reportUsers` |
| GET | `/report/users/{userId}/meetings` | Get meeting reports | `reportMeetings` |
| GET | `/report/webinars/{webinarId}` | Get webinar detail reports | `reportWebinarDetails` |
| GET | `/report/webinars/{webinarId}/participants` | Get webinar participant reports | `reportWebinarParticipants` |
| GET | `/report/webinars/{webinarId}/polls` | Get webinar poll reports | `reportWebinarPolls` |
| GET | `/report/webinars/{webinarId}/qa` | Get webinar Q&A report | `reportWebinarQA` |
| GET | `/report/webinars/{webinarId}/survey` | Get webinar survey report | `reportWebinarSurvey` |

### SIP Phone

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/sip_phones/phones` | List SIP phones | `ListSIPPhonePhones` |
| POST | `/sip_phones/phones` | Enable SIP phone | `EnableSIPPhonePhones` |
| DELETE | `/sip_phones/phones/{phoneId}` | Delete SIP phone | `deleteSIPPhonePhones` |
| PATCH | `/sip_phones/phones/{phoneId}` | Update SIP phone | `UpdateSIPPhonePhones` |

### Summaries

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/meetings/meeting_summaries` | List an account's meeting or webinar summaries | `Listmeetingsummaries` |
| DELETE | `/meetings/{meetingId}/meeting_summary` | Delete a meeting or webinar summary | `Deletemeetingorwebinarsummary` |
| GET | `/meetings/{meetingId}/meeting_summary` | Get a meeting or webinar summary | `Getameetingsummary` |

### Surveys

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/meetings/{meetingId}/survey` | Delete a meeting survey | `meetingSurveyDelete` |
| GET | `/meetings/{meetingId}/survey` | Get a meeting survey | `meetingSurveyGet` |
| PATCH | `/meetings/{meetingId}/survey` | Update a meeting survey | `meetingSurveyUpdate` |

### Templates

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/users/{userId}/meeting_templates` | List meeting templates | `listMeetingTemplates` |
| POST | `/users/{userId}/meeting_templates` | Create a meeting template from an existing meeting | `meetingTemplateCreate` |

### Tracking Field

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/tracking_fields` | List tracking fields | `trackingfieldList` |
| POST | `/tracking_fields` | Create a tracking field | `trackingfieldCreate` |
| DELETE | `/tracking_fields/{fieldId}` | Delete a tracking field | `trackingfieldDelete` |
| GET | `/tracking_fields/{fieldId}` | Get a tracking field | `trackingfieldGet` |
| PATCH | `/tracking_fields/{fieldId}` | Update a tracking field | `trackingfieldUpdate` |

### TSP

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/tsp` | Get account's TSP information | `tsp` |
| PATCH | `/tsp` | Update an account's TSP information | `tspUpdate` |
| GET | `/users/{userId}/tsp` | List user's TSP accounts | `userTSPs` |
| POST | `/users/{userId}/tsp` | Add a user's TSP account | `userTSPCreate` |
| PATCH | `/users/{userId}/tsp/settings` | Set global dial-in URL for a TSP user | `tspUrlUpdate` |
| DELETE | `/users/{userId}/tsp/{tspId}` | Delete a user's TSP account | `userTSPDelete` |
| GET | `/users/{userId}/tsp/{tspId}` | Get a user's TSP account | `userTSP` |
| PATCH | `/users/{userId}/tsp/{tspId}` | Update a TSP account | `userTSPUpdate` |

### Webinars

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/live_webinars/{webinarId}/chat/messages/{messageId}` | Delete a live webinar message | `deleteWebinarChatMessageById` |
| GET | `/past_webinars/{webinarId}/absentees` | Get webinar absentees | `webinarAbsentees` |
| GET | `/past_webinars/{webinarId}/instances` | List past webinar instances | `pastWebinars` |
| GET | `/past_webinars/{webinarId}/participants` | List webinar participants | `listWebinarParticipants` |
| GET | `/past_webinars/{webinarId}/polls` | List past webinar poll results | `listPastWebinarPollResults` |
| GET | `/past_webinars/{webinarId}/qa` | List Q&As of a past webinar | `listPastWebinarQA` |
| GET | `/users/{userId}/webinar_templates` | List webinar templates | `listWebinarTemplates` |
| POST | `/users/{userId}/webinar_templates` | Create a webinar template | `webinarTemplateCreate` |
| GET | `/users/{userId}/webinars` | List webinars | `webinars` |
| POST | `/users/{userId}/webinars` | Create a webinar | `webinarCreate` |
| DELETE | `/webinars/{webinarId}` | Delete a webinar | `webinarDelete` |
| GET | `/webinars/{webinarId}` | Get a webinar | `webinar` |
| PATCH | `/webinars/{webinarId}` | Update a webinar | `webinarUpdate` |
| POST | `/webinars/{webinarId}/batch_registrants` | Perform batch registration | `addBatchWebinarRegistrants` |
| GET | `/webinars/{webinarId}/branding` | Get webinar's session branding | `getWebinarBranding` |
| DELETE | `/webinars/{webinarId}/branding/name_tags` | Delete a webinar's branding name tag | `deleteWebinarBrandingNameTag` |
| POST | `/webinars/{webinarId}/branding/name_tags` | Create a webinar's branding name tag | `createWebinarBrandingNameTag` |
| PATCH | `/webinars/{webinarId}/branding/name_tags/{nameTagId}` | Update a webinar's branding name tag | `updateWebinarBrandingNameTag` |
| DELETE | `/webinars/{webinarId}/branding/virtual_backgrounds` | Delete a webinar's branding virtual backgrounds | `deleteWebinarBrandingVB` |
| PATCH | `/webinars/{webinarId}/branding/virtual_backgrounds` | Set webinar's default branding virtual background | `setWebinarBrandingVB` |
| POST | `/webinars/{webinarId}/branding/virtual_backgrounds` | Upload a webinar's branding virtual background | `uploadWebinarBrandingVB` |
| DELETE | `/webinars/{webinarId}/branding/wallpaper` | Delete a webinar's branding wallpaper | `deleteWebinarBrandingWallpaper` |
| POST | `/webinars/{webinarId}/branding/wallpaper` | Upload a webinar's branding wallpaper | `uploadWebinarBrandingWallpaper` |
| POST | `/webinars/{webinarId}/invite_links` | Create webinar's invite links | `webinarInviteLinksCreate` |
| GET | `/webinars/{webinarId}/jointoken/live_streaming` | Get a webinar's join token for live streaming | `webinarLiveStreamingJoinToken` |
| GET | `/webinars/{webinarId}/jointoken/local_archiving` | Get a webinar's archive token for local archiving | `webinarLocalArchivingArchiveToken` |
| GET | `/webinars/{webinarId}/jointoken/local_recording` | Get a webinar's join token for local recording | `webinarLocalRecordingJoinToken` |
| GET | `/webinars/{webinarId}/livestream` | Get live stream details | `getWebinarLiveStreamDetails` |
| PATCH | `/webinars/{webinarId}/livestream` | Update a live stream | `webinarLiveStreamUpdate` |
| PATCH | `/webinars/{webinarId}/livestream/status` | Update live stream status | `webinarLiveStreamStatusUpdate` |
| DELETE | `/webinars/{webinarId}/panelists` | Remove all panelists | `webinarPanelistsDelete` |
| GET | `/webinars/{webinarId}/panelists` | List panelists | `webinarPanelists` |
| POST | `/webinars/{webinarId}/panelists` | Add panelists | `webinarPanelistCreate` |
| DELETE | `/webinars/{webinarId}/panelists/{panelistId}` | Remove a panelist | `webinarPanelistDelete` |
| GET | `/webinars/{webinarId}/polls` | List a webinar's polls | `webinarPolls` |
| POST | `/webinars/{webinarId}/polls` | Create a webinar's poll | `webinarPollCreate` |
| DELETE | `/webinars/{webinarId}/polls/{pollId}` | Delete a webinar poll | `webinarPollDelete` |
| GET | `/webinars/{webinarId}/polls/{pollId}` | Get a webinar poll | `webinarPollGet` |
| PUT | `/webinars/{webinarId}/polls/{pollId}` | Update a webinar poll | `webinarPollUpdate` |
| GET | `/webinars/{webinarId}/registrants` | List webinar registrants | `webinarRegistrants` |
| POST | `/webinars/{webinarId}/registrants` | Add a webinar registrant | `webinarRegistrantCreate` |
| GET | `/webinars/{webinarId}/registrants/questions` | List registration questions | `webinarRegistrantsQuestionsGet` |
| PATCH | `/webinars/{webinarId}/registrants/questions` | Update registration questions | `webinarRegistrantQuestionUpdate` |
| PUT | `/webinars/{webinarId}/registrants/status` | Update registrant's status | `webinarRegistrantStatus` |
| DELETE | `/webinars/{webinarId}/registrants/{registrantId}` | Delete a webinar registrant | `deleteWebinarRegistrant` |
| GET | `/webinars/{webinarId}/registrants/{registrantId}` | Get a webinar registrant | `webinarRegistrantGet` |
| POST | `/webinars/{webinarId}/sip_dialing` | Get a webinar SIP URI with passcode | `getWebinarSipDialingWithPasscode` |
| PUT | `/webinars/{webinarId}/status` | Update webinar status | `webinarStatus` |
| DELETE | `/webinars/{webinarId}/survey` | Delete a webinar survey | `webinarSurveyDelete` |
| GET | `/webinars/{webinarId}/survey` | Get a webinar survey | `webinarSurveyGet` |
| PATCH | `/webinars/{webinarId}/survey` | Update a webinar survey | `webinarSurveyUpdate` |
| GET | `/webinars/{webinarId}/token` | Get webinar's token | `webinarToken` |
| GET | `/webinars/{webinarId}/tracking_sources` | Get webinar tracking sources | `getTrackingSources` |
````

</details>
