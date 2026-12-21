# OAuthの従来のスコープ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/oauth/references/classic-scopes.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/oauth/references/classic-scopes.md`

# OAuthの従来のスコープ

> 出典 https://developers.zoom.us/docs/integrations/oauth-scopes/

## アカウント

### 口座:マスター

サブアカウントの表示と管理

**関連するAPI**

- [口座所有者の更新](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/UpdateTheAccountOwner)
- [サブアカウントの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/GetSubAccountDetails)
- [管理されたドメインの取得](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/accountManagedDomain)
- [更新されたアカウントをリストする](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/Getupcomingrenewalaccounts)
- [仮想背景ファイルを削除します。](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/delVB)
- [サブアカウントを作成する](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/accountCreate)
- [更新オプション](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/UpdateOptions)
- [プランの利用方法](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/GetPlanUsage)
- [信頼できるドメインをゲット](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/accountTrustedDomain)
- [サブアカウントをリストする](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/accounts)
- [サブアカウントを損なう](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/DisassociateASubAccount)
- [仮想背景ファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/uploadVB)

### 口座:read:admin

口座情報を見る

**関連するAPI**

- [ロックされた設定を入手](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/getAccountLockSettings)
- [インジケータの設定を取得します。](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/accountIndicatorsSettings)
- [口座のウェビナー登録設定を取得する](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/accountSettingsRegistration)
- [アカウント設定の取得](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/accountSettings)
- [管理されたドメインの取得](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/accountManagedDomain)
- [信頼できるドメインをゲット](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/accountTrustedDomain)
- [インジケータの設定を取得します。（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/accountSettingsIndicatorsDeprecated)

### 口座名:write:admin

口座情報の表示と管理

**関連するAPI**

- [ロックされた設定を更新する](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/UpdateLockedSettings)
- [ロックされた設定を入手](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/getAccountLockSettings)
- [インジケータの設定を取得します。](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/accountIndicatorsSettings)
- [口座所有者の更新](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/UpdateTheAccountOwner)
- [仮想背景ファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/uploadVB)
- [アカウント設定の更新](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/accountSettingsUpdate)
- [インジケータの設定を取得します。（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/accountSettingsIndicatorsDeprecated)
- [口座のウェビナー登録設定を取得する](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/accountSettingsRegistration)
- [仮想背景ファイルを削除します。](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/delVB)
- [口座のウェビナー登録設定を更新](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/accountSettingsRegistrationUpdate)
- [アカウント設定の取得](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/accountSettings)

## 請求する

### 請求:マスター

サブアカウントの課金情報の表示と管理

**関連するAPI**

- [プランにアカウントを購読する](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/SubscribeAccountToAPlan)
- [請求書の詳細を入手](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/GetInvoiceDetails)
- [追加プランをキャンセル](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/CancelAdditionalPlans)
- [口座プラン情報の取得](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/GetAccountPlanInformation)
- [サブアカウントの請求請求書レポートを生成する](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/generateSubInvoiceReport)
- [請求情報の取得](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/GetBillingInformation)
- [サブアカウントの請求請求書のレポートを削除します。](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/deleteBillingInvoiceReport)
- [サブアカウントを追加のプランに購読する](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/SubscribeAccountToAnAdditionalPlan)
- [口座の追加プランの更新](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/UpdateAnAccount'sAdditionalPlan)
- [請求書ファイルをダウンロード](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/downloadInvoicePDF)
- [ベースプランの更新](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/UpdateABasePlan)
- [更新されたアカウントをリストする](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/Getupcomingrenewalaccounts)
- [請求請求書をリスト](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/ListBillingInvoices)
- [サブアカウントの請求書請求書のレポートをリスト](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/listSubInvoiceReport)
- [サブアカウントの請求書請求書のレポートをダウンロード](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/downloadBillingInvoiceReport)
- [請求書ファイルをダウンロード (v2)](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/downloadInvoicePDFFile)
- [ベースプランのキャンセル](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/CancelABasePlan)
- [請求情報の更新](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/UpdateBillingInformation)
- [プランの利用方法](https://developers.zoom.us/docs/api/rest/reference/billing/ma/#operation/GetPlanUsage)

## カレンダー

### カレンダー:読み

カレンダーを見る

**関連するAPI**

- [認証されたユーザーの指定したユーザーカレンダー設定を取得します。](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Getsetting)
- [カレンダーやイベントのカラー定義を入手](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Getcolor)
- [カレンダーのセットのためのフリーバス情報を取り込む](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Queryfreebusy)
- [指定したカレンダーの ACL ルールを一覧表示](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Listacl)
- [認証されたユーザーのすべてのユーザーカレンダー設定をリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Listsettings)
- [ユーザーのカレンダーから指定したカレンダーをゲットする](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/GetcalendarList)
- [指定されたカレンダーで指定したイベントをゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Getevent)
- [指定されたカレンダーにイベントをリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Listevent)
- [ユーザーのカレンダーを一覧表示する カレンダーリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/ListcalendarList)
- [指定されたカレンダーを入手する](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Getcalendar)
- [指定された再発イベントのすべてのインスタンスをリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Instanceevent)
- [指定された ACL ルールを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Getacl)

### カレンダー:読み取り:admin

カレンダーを見る

**関連するAPI**

- [指定されたカレンダーを入手する](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Getcalendar)
- [指定されたカレンダーで指定したイベントをゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Getevent)
- [カレンダーのセットのためのフリーバス情報を取り込む](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Queryfreebusy)
- [指定したカレンダーの ACL ルールを一覧表示](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Listacl)
- [認証されたユーザーの指定したユーザーカレンダー設定を取得します。](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Getsetting)
- [認証されたユーザーのすべてのユーザーカレンダー設定をリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Listsettings)
- [指定された再発イベントのすべてのインスタンスをリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Instanceevent)
- [カレンダーやイベントのカラー定義を入手](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Getcolor)
- [指定された ACL ルールを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Getacl)
- [指定されたカレンダーにイベントをリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Listevent)
- [ユーザーのカレンダーから指定したカレンダーをゲットする](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/GetcalendarList)
- [ユーザーのカレンダーを一覧表示する カレンダーリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/ListcalendarList)

### カレンダー:ライト

カレンダーの管理

**関連するAPI**

- [ユーザーのカレンダーに既存のカレンダーを入力リスト](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/InsertcalendarList)
- [指定したカレンダーに新しいイベントをインサートする](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Insertevent)
- [指定したカレンダーにイベントをすばやく追加](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Quickaddevent)
- [ユーザーが保有するカレンダーを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Deletecalendar)
- [カレンダーから指定したイベントを別の指定されたカレンダーに移動します](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Moveevent)
- [指定したカレンダーを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Patchcalendar)
- [指定されたカレンダーにイベントをインポートする](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Importevent)
- [新規二次カレンダーを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Insertcalendar)
- [ACLルールを新規作成](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Insertacl)
- [既存の ACL ルールを削除](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Deleteacl)
- [ユーザーのカレンダーから既存のカレンダーを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/DeletecalendarList)
- [指定したカレンダーに指定されたイベントを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Patchevent)
- [指定された ACL ルールを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Patchacl)
- [ユーザーのカレンダーに既存のカレンダーを更新するリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/PatchcalendarList)
- [認証されたユーザーの指定したユーザーカレンダー設定をパッチ表示](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Patchsetting)
- [指定したカレンダーから既存のイベントを削除します](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Deleteevent)

### カレンダー:write:admin

カレンダーの管理

**関連するAPI**

- [既存の ACL ルールを削除](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Deleteacl)
- [ACLルールを新規作成](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Insertacl)
- [指定したカレンダーから既存のイベントを削除します](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Deleteevent)
- [指定したカレンダーにイベントをすばやく追加](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Quickaddevent)
- [ユーザーのカレンダーから既存のカレンダーを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/DeletecalendarList)
- [指定したカレンダーに指定されたイベントを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Patchevent)
- [ユーザーのカレンダーに既存のカレンダーを入力リスト](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/InsertcalendarList)
- [指定したカレンダーに新しいイベントをインサートする](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Insertevent)
- [新規二次カレンダーを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Insertcalendar)
- [ユーザーのカレンダーに既存のカレンダーを更新するリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/PatchcalendarList)
- [認証されたユーザーの指定したユーザーカレンダー設定をパッチ表示](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Patchsetting)
- [指定されたカレンダーにイベントをインポートする](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Importevent)
- [指定された ACL ルールを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Patchacl)
- [指定したカレンダーを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Patchcalendar)
- [ユーザーが保有するカレンダーを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Deletecalendar)
- [カレンダーから指定したイベントを別の指定されたカレンダーに移動します](https://developers.zoom.us/docs/api/rest/reference/zoom-calendar/methods/#operation/Moveevent)

## チャット

### チャット:read

チャットメッセージ情報を見る

**関連するAPI**

- [共有スペースメンバーをリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listSharedSpaceMembers)
- [共有スペースをリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listSharedSpaces)
- [カスタム emoji をリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listCustomEmojis)
- [ファイル情報の取得](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getFileInfo)
- [チャンネルのピエロ履歴メッセージ](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listChannelPinnedMessages)
- [共有スペースを入手](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getASharedSpace)
- [共有スペースチャンネルをリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listSharedSpaceChannels)

### チャット:read:admin

チャットメッセージ情報を見る

**関連するAPI**

- [カスタム emoji をリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listCustomEmojis)
- [共有スペースチャンネルをリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listSharedSpaceChannels)
- [共有スペースを入手](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getASharedSpace)
- [共有スペースメンバーをリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listSharedSpaceMembers)
- [チャンネルのピエロ履歴メッセージ](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listChannelPinnedMessages)
- [共有スペースをリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listSharedSpaces)

### チャット:write

チャットメッセージ情報の管理

**関連するAPI**

- [共有スペースを削除します。](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/deleteSpace)
- [共有スペースを作成する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/createSpace)
- [共有スペースメンバーをリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listSharedSpaceMembers)
- [カスタム emoji を追加](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/addACustomEmoji)
- [共有スペース管理者をメンバーにデモ](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/demoteSpaceAdmins)
- [カスタム emoji をリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listCustomEmojis)
- [共有スペースメンバーを管理者に宣伝](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/promoteSpaceMembers)
- [共有スペースからメンバーを削除](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/deleteSpaceMembers)
- [チャットファイルを削除します。](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/deleteChatFile)
- [共有スペースの設定を更新する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/updateSharedSpaceSettings)
- [共有スペースの所有権を転送する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/transferSpaceOwner)
- [共有スペースチャンネルの移動](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/updateSharedSpaceChannels)
- [チャンネルのピエロ履歴メッセージ](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listChannelPinnedMessages)
- [カスタム emoji を削除します。](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/DeleteCustomEmoji)
- [共有スペースを入手](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getASharedSpace)
- [共有スペースチャンネルをリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listSharedSpaceChannels)
- [チャンネルのメッセージで操作を実行](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/PerformMessageOfChannel)
- [共有スペースにメンバーを追加](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/addSpaceMembers)
- [共有スペースをリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listSharedSpaces)

### チャット:write:admin

チャットメッセージ情報の管理

**関連するAPI**

- [カスタム emoji をリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listCustomEmojis)
- [共有スペースを作成する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/createSpace)
- [共有スペース管理者をメンバーにデモ](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/demoteSpaceAdmins)
- [カスタム emoji を追加](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/addACustomEmoji)
- [共有スペースをリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listSharedSpaces)
- [共有スペースメンバーを管理者に宣伝](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/promoteSpaceMembers)
- [共有スペースの設定を更新する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/updateSharedSpaceSettings)
- [共有スペースからメンバーを削除](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/deleteSpaceMembers)
- [カスタム emoji を削除します。](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/DeleteCustomEmoji)
- [共有スペースにメンバーを追加](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/addSpaceMembers)
- [共有スペースを入手](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getASharedSpace)
- [共有スペースチャンネルをリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listSharedSpaceChannels)
- [共有スペースを削除します。](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/deleteSpace)
- [共有スペースメンバーをリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listSharedSpaceMembers)
- [共有スペースの所有権を転送する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/transferSpaceOwner)

### chat_channel :read(未読)

現在のユーザーのチームチャットチャネルを見る

**関連するAPI**

- [チャンネルをゲット](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getUserLevelChannel)
- [チャンネルメンバーリスト](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listChannelMembers)
- [チャンネル管理者をリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listChannelAdministrators)
- [メンショングループのメンバーを一覧表示](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listTheMembersOfMentionGroup)
- [ユーザーのチャンネルやアカウントのチャンネルを検索](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/searchChannels)
- [チャンネルの言及グループをリスト](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChannelMentionGroup)
- [ユーザーのチャンネルを一覧表示](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChannels)

### chat_channel :read:admin(未読)

すべてのユーザーのチームチャットチャネルを表示

**関連するAPI**

- [チャンネルアクティビティログを一覧表示](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listChannelActivityLogs)
- [ユーザーのチャンネルを一覧表示](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChannels)
- [チャンネル会員一覧(グループ)](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listChannelMembersGroups)
- [チャンネルをゲット](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getUserLevelChannel)
- [チャンネルの言及グループをリスト](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChannelMentionGroup)
- [チャンネルメンバーリスト](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listChannelMembers)
- [チャンネル管理者をリストする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listChannelAdministrators)
- [上場アカウントの公開チャネル](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getAccountChannels)
- [ユーザーのチャンネルやアカウントのチャンネルを検索](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/searchChannels)
- [チャネルの保持ポリシーを取得する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChannelRetention)

### chat_channel :read:member(未読)

チームチャットチャネルをメンバーとして表示

**関連するAPI**

- [メンショングループのメンバーを一覧表示](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listTheMembersOfMentionGroup)

### chat_channel :write(ライト)

現在のユーザーのチームチャットチャネルの表示と管理

**関連するAPI**

- [ユーザーのチャンネルを一覧表示](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChannels)
- [バッチリモートチャネル管理者](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/batchDemoteChannelAdministrators)
- [チャンネルを残す](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/leaveChannel)
- [チャネルで操作を実行する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/PerformOperationsOnChannels)
- [チャンネルに参加する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/joinChannel)
- [ユーザーのチャンネルやアカウントのチャンネルを検索](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/searchChannels)
- [チャンネルメンバーをメンショングループに追加](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/addAChannelMembersToMentionGroup)
- [チャンネルを更新](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/updateUserLevelChannel)
- [チャンネルの言及グループを削除します。](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/deleteAChannelMentionGroup)
- [チャンネルメンバーリスト](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listChannelMembers)
- [チャネルメンバーを招待する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/InviteUserLevelChannelMembers)
- [バッチ削除チャネル](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/batchDeleteChannelsAccountLevel)
- [チャンネルの言及グループ情報を更新する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/updateChannelMentionGroup)
- [チャンネルの言及グループを作成する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/createChannelMentionGroup)
- [管理者にチャネルメンバーをプロモート](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/promoteChannelMembersAsAdmin)
- [バッチは、ユーザーのチャネルからメンバーを削除](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/batchRemoveUserChannelMembers)
- [チャンネルをゲット](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getUserLevelChannel)
- [チャネルを削除します。](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/deleteChannel)
- [バッチはチャネルからメンバーを削除](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/batchRemoveChannelMembers)
- [会員を退会する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/removeAUserLevelChannelMember)
- [チャネルを作成する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/createChannel)
- [チャンネルの言及グループメンバーを削除します](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/removeChannelMentionGroupMembers)

### chat_channel :write:admin の

すべてのユーザーのチームチャットチャネルを表示および管理

**関連するAPI**

- [チャンネルをゲット](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChannel)
- [チャンネルを更新](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/updateChannel)
- [バッチはチャネルからメンバーを削除](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/batchRemoveChannelMembers)
- [チャネルを削除します。](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/deleteChannel)
- [チャンネルメンバーリスト](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listUserLevelChannelMembers)
- [チャネルの保持ポリシーを取得する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChannelRetention)
- [会員を退会する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/removeAChannelMember)
- [メンショングループのメンバーを一覧表示](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listTheMembersOfMentionGroup)
- [チャネルの保持ポリシーを更新する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/updateChannelRetention)
- [チャネルを作成する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/createChannel)
- [チャンネルに参加する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/joinChannel)
- [チャンネルの言及グループメンバーを削除します](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/removeChannelMentionGroupMembers)
- [ユーザーのチャンネルやアカウントのチャンネルを検索](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/searchChannels)
- [招待チャンネル会員(グループ)](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/inviteChannelMembersGroups)
- [チャネルメンバーを招待する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/InviteUserLevelChannelMembers)
- [バッチリモートチャネル管理者](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/batchDemoteChannelAdministrators)
- [チャンネル会員一覧(グループ)](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listChannelMembersGroups)
- [チャンネルを残す](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/leaveChannel)
- [会員(グループ)を削除します。](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/removeAMemberGroup)
- [チャネルで操作を実行する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/PerformOperationsOnChannels)
- [チャンネルメンバーをメンショングループに追加](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/addAChannelMembersToMentionGroup)
- [ユーザーのチャンネルを一覧表示](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChannels)
- [チャンネルの言及グループを削除します。](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/deleteAChannelMentionGroup)
- [上場アカウントの公開チャネル](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getAccountChannels)
- [バッチ削除チャネル](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/batchDeleteChannelsAccountLevel)
- [チャンネルの言及グループ情報を更新する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/updateChannelMentionGroup)
- [管理者にチャネルメンバーをプロモート](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/promoteChannelMembersAsAdmin)
- [チャンネルの言及グループを作成する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/createChannelMentionGroup)
- [バッチは、ユーザーのチャネルからメンバーを削除](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/batchRemoveUserChannelMembers)

### chat_contact :read(未読)

現在のユーザーのチームチャット連絡先情報を表示します

**関連するAPI**

- [ユーザーの連絡先の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getUserContact)
- [ユーザーの連絡先を一覧表示](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getUserContacts)

### chat_contact :write(ライト)

連絡の招待状を送って下さい

**関連するAPI**

- [新規連絡先の招待状を送付](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/sendNewContactInvitation)

### chat_contact :write:admin の

連絡の招待状を送付

**関連するAPI**

- [新規連絡先の招待状を送付](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/sendNewContactInvitation)

### chat_event :write(ライト)

チャットイベント情報を管理する

**関連するAPI**

- [チャンネルまたは連絡先ユーザーをスターまたは非スター](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/starUnstarChannelContact)

### chat_event :write:admin の

チャットイベント情報の管理

**関連するAPI**

- [チャンネルまたは連絡先ユーザーをスターまたは非スター](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/starUnstarChannelContact)

### chat_history_legal_hold :read:admin(未読)

チャット履歴の法的情報を見る

**関連するAPI**

- [特定の問題によって法的保持ファイルをリスト](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listLegalHoldFiles)
- [特定の問題のための法的保持ファイルのダウンロード](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/downloadLegalHoldFiles)
- [上場法定保有事項](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listLegalHoldMatters)

### chat_history_legal_hold :write:admin の

チャット履歴の法的保持情報を管理する

**関連するAPI**

- [法的保有事項の更新](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/updateLegalHoldMatter)
- [特定の問題によって法的保持ファイルをリスト](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listLegalHoldFiles)
- [特定の問題のための法的保持ファイルのダウンロード](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/downloadLegalHoldFiles)
- [上場法定保有事項](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listLegalHoldMatters)
- [法的保有事項の削除](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/deleteLegalHoldMatters)
- [法的保有事項を追加する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/addLegalHoldMatter)

### chat_message :read(未読)

現在のユーザーのチームチャットメッセージを表示

**関連するAPI**

- [転送されたメッセージを入手する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getForwardedMessage)
- [スレッドの取得](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/retrieveThread)
- [メッセージを送信](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChatMessage)
- [リストリマインダー](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listReminders)
- [書籍の一覧](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/fetchBookmarks)
- [ユーザーのチャットセッションを一覧表示](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChatSessions)
- [スケジュールされたメッセージのリスト](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listScheduledMessages)
- [ユーザーのチャットメッセージのリスト](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChatMessages)

### chat_message :read:admin(未読)

すべてのユーザーのチームチャットメッセージを表示

**関連するAPI**

- [メッセージを送信](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChatMessage)
- [スレッドの取得](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/retrieveThread)
- [ユーザーのチャットメッセージのリスト](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChatMessages)
- [転送されたメッセージを入手する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getForwardedMessage)
- [ユーザーのチャットセッションを一覧表示](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChatSessions)

### chat_message :write(ライト)

現在のユーザーのチームチャットメッセージを表示および管理

**関連するAPI**

- [マークメッセージの読み込みまたは未読](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/markMessage)
- [思い出に残るメッセージを作成する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/createReminderForMessage)
- [チャットファイルを送信する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/sendChatFile)
- [チャットメッセージを送信する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/sendaChatMessage)
- [チャットメッセージに反応する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/reactMessage)
- [メッセージを送信](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChatMessage)
- [書籍の一覧](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/fetchBookmarks)
- [ブックマークの追加または削除](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/addOrRemoveABookmark)
- [メッセージを更新する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/editMessage)
- [メッセージのリマインダーを削除](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/deleteReminderForMessage)
- [スケジュールされたメッセージを削除します。](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/deleteScheduleMessage)
- [メッセージの削除](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/deleteChatMessage)
- [チャットファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/uploadAChatFile)
- [スケジュールされたメッセージのリスト](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/listScheduledMessages)
- [ユーザーのチャットメッセージのリスト](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChatMessages)
- [転送されたメッセージを入手する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getForwardedMessage)

### chat_message :write:admin の

すべてのユーザーのチームチャットメッセージを表示および管理

**関連するAPI**

- [転送されたメッセージを入手する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getForwardedMessage)
- [マークメッセージの読み込みまたは未読](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/markMessage)
- [チャットメッセージに反応する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/reactMessage)
- [メッセージの削除](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/deleteChatMessage)
- [チャットメッセージを送信する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/sendaChatMessage)
- [メッセージを更新する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/editMessage)
- [メッセージを送信](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChatMessage)
- [チャットファイルを送信する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/sendChatFile)
- [ユーザーのチャットメッセージのリスト](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getChatMessages)
- [チャットファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/uploadAChatFile)

### chat_migration :read:admin(未読)

チャット履歴の移行に関する情報を表示

**関連するAPI**

- [移行したZoomユーザーIDを取得する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getMigrationUsersMapping)
- [移行したZoomチャンネルIDを取得する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/getMigrationChannelsMapping)

### chat_migration :write:admin の

別のベンダーからのチャット履歴の移行

**関連するAPI**

- [チャネルメンバーの移行](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/MigrateChannelMembers)
- [1:1会話またはチャンネル操作を移行する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/Migrate1:1ConversationOrChannelOperations)
- [チャットチャネルを移行する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/MigrateAChatChannel)
- [チャットメッセージの反応を緩和する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/MigrateChatMessageReactions)
- [チャットメッセージの移行](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/MigrateChatMessages)

### チャット:ボット

Zoomチームチャットクライアント内でチャットボットを有効にする

**関連するAPI**

- [チャットボットメッセージの削除](https://developers.zoom.us/docs/api/rest/reference/chatbot/methods/#operation/deleteAChatbotMessage)
- [チャットボットメッセージを送信する](https://developers.zoom.us/docs/api/rest/reference/chatbot/methods/#operation/sendChatbot)
- [リンク ウンフルル](https://developers.zoom.us/docs/api/rest/reference/chatbot/methods/#operation/unfurlingLink)
- [Chatbot メッセージを編集する](https://developers.zoom.us/docs/api/rest/reference/chatbot/methods/#operation/editChatbotMessage)

### チャット:: 読み込み: 管理者

すべてのユーザー履歴とチャネルを表示

**関連するAPI**

- [チャットメッセージレポートを入手](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/reportChatMessages)
- [チャットセッションレポートを入手](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/reportChatSessions)

### 電子メール:write

チームチャットメッセージをZoom Teamチャットユーザーまたはチャネルに送信する

**関連するAPI**

- [IMメッセージを送信する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/sendimmessages)

## クリップ

### クリップ:read

クリップ情報を見る

**関連するAPI**

- [クリップコメントをリストする](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/Listclipcomments)
- [クリップのコラボレーターを入手](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/GetClipCollaborators)
- [クリップをダウンロード](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/downloadClip)
- [クリップをゲット](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/GetClipById)
- [すべてのクリップをリスト](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/GetUserClips)

### クリップ:read:admin

クリップ情報を見る

**関連するAPI**

- [クリップコメントをリストする](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/Listclipcomments)
- [クリップのコラボレーターを入手](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/GetClipCollaborators)
- [クリップをダウンロード](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/downloadClip)
- [タスクステータスのチェックを転送する](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/Transfertaskstatuscheck)
- [クリップをゲット](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/GetClipById)
- [すべてのクリップをリスト](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/GetUserClips)

### クリップ:write

クリップ情報を管理する

**関連するAPI**

- [クリップを削除(ソフト削除)](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/DeleteClip)
- [クリップからコラビエーターを削除します。](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/DeleteCollaborator)
- [クリップ用のマルチパートファイルアップロードを初期化して完了](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/InitiateAndCompleteAClipMultipartUpload.)
- [クリップのマルチパートファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/UploadIqMultipartClipFile)
- [コメントを削除](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/Deleteacomment)
- [クリップファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/UploadClipFile)

### クリップ:write:admin

クリップ情報を管理する

**関連するAPI**

- [クリップの所有者を転送する](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/Transferclipsowner)
- [クリップからコラビエーターを削除します。](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/DeleteCollaborator)
- [クリップ用のマルチパートファイルアップロードを初期化して完了](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/InitiateAndCompleteAClipMultipartUpload.)
- [クリップファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/UploadClipFile)
- [クリップを削除(ソフト削除)](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/DeleteClip)
- [コメントを削除](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/Deleteacomment)
- [クリップのマルチパートファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/clips/methods/#operation/UploadIqMultipartClipFile)

## 会議室コネクター（CRC）

### apiconnector:マスター

このスコープでは、アプリがサブアカウントのAPIコネクタ情報を表示および管理できます。

**関連するAPI**

- [API コネクタをリスト](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/GetListAPIConnectors)
- [API コネクタを入手](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/GetAPIConnector)
- [API コネクタの更新](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/UpdateAPIConnector)
- [API コネクタを作成する](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/CreateAPIConnector)
- [API コネクタのプライベートキーを更新](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/UpdateAPIConnectorPrivateKey)
- [API コネクタのプライベートキーを取得する](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/GetanAPIConnector'sprivatekey)
- [API コネクタの削除](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/DeleteAPIConnector)

### apiconnector:read:admin の読み込み

このスコープでは、すべての API コネクタ情報を表示できます。

**関連するAPI**

- [API コネクタを入手](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/GetAPIConnector)
- [API コネクタをリスト](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/GetListAPIConnectors)
- [API コネクタのプライベートキーを取得する](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/GetanAPIConnector'sprivatekey)

### apiconnector:write:admin の一覧

このスコープでは、すべての API コネクタ情報を表示および管理できます。

**関連するAPI**

- [API コネクタの更新](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/UpdateAPIConnector)
- [API コネクタの削除](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/DeleteAPIConnector)
- [API コネクタのプライベートキーを更新](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/UpdateAPIConnectorPrivateKey)
- [API コネクタを作成する](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/CreateAPIConnector)

### 氏:マスター

サブアカウントのCRC設定を表示および管理

**関連するAPI**

- [参加者識別コードの取得](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/get_participant_identifier_code)

### crc:read:admin の

CRCの設定を表示および管理

**関連するAPI**

- [参加者識別コードの取得](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/get_participant_identifier_code)

### crc_account :マスター

すべてのサブアカウントのCisco/Polycomルームアカウントの設定を表示および管理

**関連するAPI**

- [Cisco/Polycom ルームアカウント設定](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/getCiscoPolycomRoomAccountSetting)
- [Cisco/Polycom ルームアカウント設定を更新](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/UpdateCiscoPolycomRoomAccountSetting)

### crc_account :read:admin(未読)

Cisco/Polycom の客室のアカウント設定を見る

**関連するAPI**

- [Cisco/Polycom ルームアカウント設定](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/getCiscoPolycomRoomAccountSetting)

### crc_account :write:admin の

Cisco/Polycom の客室アカウント設定を表示および管理

**関連するAPI**

- [Cisco/Polycom ルームアカウント設定を更新](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/UpdateCiscoPolycomRoomAccountSetting)

### crc_rooms :マスター

サブアカウントの管理されたCiscoとPolycomの客室情報を表示および管理

**関連するAPI**

- [ルームテンプレートの削除](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/Deletearoomtemplate)
- [管理された部屋を更新する](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/UpdateaManagedRoom)
- [ルームテンプレートの更新](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/UpdateaRoomTemplate)
- [管理された部屋を作成する](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/CreateaManagedRoom)
- [管理された部屋を入手する](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/GetaManagedRoom)
- [ルームテンプレートを入手](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/GetaRoomTemplate)
- [リストルームテンプレート](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/ListRoomTemplates)
- [管理された部屋を削除](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/Deleteamanagedroom)
- [リスト管理された部屋](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/ListManagedRooms)
- [ルームテンプレートを作成する](https://developers.zoom.us/docs/api/rest/reference/crc/ma/#operation/CreateaRoomTemplate)

### crc_rooms :read:admin(未読)

管理されたすべての Cisco および Polycom の客室情報を見る

**関連するAPI**

- [ルームテンプレートを入手](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/GetaRoomTemplate)
- [リスト管理された部屋](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/ListManagedRooms)
- [リストルームテンプレート](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/ListRoomTemplates)
- [管理された部屋を入手する](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/GetaManagedRoom)

### crc_rooms :write:admin の

管理されたすべての Cisco および Polycom の客室情報を表示および管理

**関連するAPI**

- [ルームテンプレートの削除](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/Deletearoomtemplate)
- [ルームテンプレートの更新](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/UpdateaRoomTemplate)
- [ルームテンプレートを作成する](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/CreateaRoomTemplate)
- [管理された部屋を作成する](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/CreateaManagedRoom)
- [管理された部屋を削除](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/Deleteamanagedroom)
- [管理された部屋を更新する](https://developers.zoom.us/docs/api/rest/reference/crc/methods/#operation/UpdateaManagedRoom)

## コンタクトセンター

### contact_center_attachment :read:admin(未読)

コンタクトセンターの添付情報を見る

**関連するAPI**

- [エンゲージメントの添付ファイルを入手](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/ListAttachments)

### contact_center_flow :write:admin の

フロー書き込み

**関連するAPI**

- [フローを削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/DeleteFlow)
- [フローを編集する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/EditFlow)
- [フローを公開する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/PublishFlow)
- [フローエントリポイントを削除します。](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/RemoveFlowEntryPoints)
- [フローをインポートする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/ImportFlow)
- [フローエントリ ポイントを追加](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/AddFlowEntryPoints)

### contact_center_messaging :read:admin(未読)

メッセージを投稿する

**関連するAPI**

- [作品のメッセージ履歴をリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getWorkItemMessageHistory)
- [電子メールメッセージ履歴を一覧表示する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getEmailMessageHistory)
- [リストメッセージ履歴](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getMessageHistory)

### contact_center_messaging :write:admin の

送信メッセージ

**関連するAPI**

- [メッセージを送信する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/SendaMessage)

### contact_center_routing_profile :write:admin の

エージェントのルーティングプロファイルを編集します。

**関連するAPI**

- [消費者ルーティングプロファイルの詳細を更新](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Updateaconsumerroutingprofile'sdetails)
- [エージェントのルーティングプロファイルを削除します。](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Deleteanagentroutingprofile)
- [エージェントルーティングプロファイルを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Createanagentroutingprofile)
- [エージェントルーティングプロファイルの詳細を更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Updateanagentroutingprofile'sdetails)
- [消費者ルーティングプロファイルを削除します](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Deleteaconsumerroutingprofile)
- [消費者ルーティングプロファイルを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Createaconsumerroutingprofile)

### contact_center_team :read:admin(未読)

コンタクトセンターチーム情報を見る

**関連するAPI**

- [チームをリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listTeams)
- [チーム内の親チームの一覧](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getTeamParentTeams)
- [チームをゲット](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getTeamDetail)
- [チーム・バイザーをリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listTeamSupervisors)
- [チームのメンバーの子チームをリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getTeamChildTeams)
- [チームエージェントの一覧](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listTeamAgents)

### contact_center_team :write:admin の

コンタクトセンターチーム情報を管理する

**関連するAPI**

- [チームを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/CreateTeam)
- [チームスーパーバイザーの割り当て](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/assignTeamSupervisors)
- [チームエージェントの割り当て](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/assignTeamAgents)
- [チームを削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteTeam)
- [チームエージェントを割り当てる](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/unassignTeamAgents)
- [チームをアップデート](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Updateateam)
- [チームを移動](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/moveTeam)
- [チーム管理者をUnassign](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/unassignTeamSupervisors)

### contact_center_user_template :read:admin(未読)

コンタクトセンターのユーザーテンプレートの詳細をすべて表示します。

**関連するAPI**

- [ユーザーテンプレートを入手](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Getanusertemplate)

### contact_center_user_template :write:admin の

コンタクトセンターのユーザーテンプレートの詳細を全て表示および管理します。

**関連するAPI**

- [ユーザーテンプレートの更新](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/updateAUserTemplate)
- [ユーザーテンプレートを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/createAUserTemplate)
- [ユーザテンプレートの削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteAUserTemplate)

## ContactCenter

### contact_center_asset_library :read:admin(未読)

コンタクトセンターアセットライブラリ情報を見る

**関連するAPI**

- [リストアセット](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listAssets)
- [資産のカテゴリー](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listAssetCategories)
- [アセットを取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getAnAsset)
- [アセットカテゴリを取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getAnAssetCategory)

### contact_center_asset_library :write:admin の

コンタクトセンターアセットライブラリ情報を管理する

**関連するAPI**

- [アセットを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/createAnAsset)
- [アセットを削除する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteAnAsset)
- [アセットを更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/updateAnAsset)
- [アセットカテゴリの削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteAnAssetCategory)
- [アセットカテゴリを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/createAnAssetCategory)
- [アセットカテゴリの更新](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/updateAnAssetCategory)
- [アセットアイテムの削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Deleteassetitems)
- [資産を複製する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/duplicateAnAsset)

### contact_center_contact :read:admin(未読)

アドレス帳情報を見る

**関連するAPI**

- [リストアドレス帳](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listAddressBooks)
- [アドレス帳ユニットを入手](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getUnit)
- [リストアドレス帳ユニット](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listUnits)
- [コンタクトのカスタムフィールドをリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/ListContactCustomFields)
- [アドレス帳のカスタムフィールドをリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Listaddressbookcustomfields)
- [アドレス帳を取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getAddressBook)
- [アドレス帳の連絡先を取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getContact)
- [リストアドレス帳連絡先](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listContacts)
- [アドレス帳のカスタムフィールドを取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Getaaddressbookcustomfield)

### contact_center_contact :write:admin の

アドレス帳情報の更新

**関連するAPI**

- [アドレス帳ユニットの更新](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/updateUnit)
- [アドレス帳の連絡先を更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/updateContact)
- [アドレス帳カスタムフィールドの更新](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Updateacustomfield)
- [アドレス帳の連絡先を作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/createContact)
- [アドレス帳ユニットを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/createUnit)
- [アドレス帳カスタムフィールドを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Createacustomfield)
- [アドレス帳の連絡先を削除します。](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/contactDelete)
- [アドレス帳カスタムフィールドを削除します](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Deleteancustomfield)
- [アドレス帳ユニットの削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteUnit)
- [アドレス帳を削除します。](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteAddressBook)
- [アドレス帳を作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/createAddressBook)
- [アドレス帳の更新](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/updateAddressBook)

### contact_center_disposition :read:admin(未読)

コンタクトセンターの異議情報を見る

**関連するAPI**

- [処分セットを入手する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getSet)
- [リストの処分セット](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listSets)
- [処分を得る](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getDisposition)
- [リストの処分](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listDispositions)

### contact_center_disposition :write:admin の

コンタクトセンターの処分情報を管理する

**関連するAPI**

- [ディスポジションセットを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/createSet)
- [処分を削除する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteDisposition)
- [処分の更新](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/updateDisposition)
- [処分セットを削除します](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteSet)
- [処分セットを更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/updateSet)
- [処分を作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/createDisposition)

### contact_center_engagement :read:admin(未読)

すべてのコンタクトセンターのエンゲージメント情報を見る

**関連するAPI**

- [エンゲージメント記録のステータスを把握](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/EngagementRecordingStatus)
- [エンゲージメントのアンケートをゲット](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getEngagementSurvey)

### contact_center_engagement :write:admin の

すべてのコンタクトセンターのエンゲージメント情報を管理する

**関連するAPI**

- [エンゲージメントの記録をコントロール](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/engagementRecordingControl)
- [エンゲージメントの更新](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/updateEngagement)
- [エンゲージメントの開始](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Startworkitemengagement)

### contact_center_flow :read:admin(未読)

コンタクトセンターフロー情報をすべて見る

**関連するAPI**

- [クロージャのフローをリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listClosureSetFlows)
- [リストフロー](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listFlows)
- [フローをエクスポートする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/ExportFlow)
- [エントリーポイントをリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/ListentryPoints)
- [リストフローのエントリーポイント](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/ListFlowEntryPoints)
- [流れを得られる](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getAFlow)
- [業務時間の流れを一覧表示](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listBusinessHourFlows)

### contact_center_inbox :read:admin(未読)

コンタクトセンターの受信トレイ情報をすべて表示

**関連するAPI**

- [受信トレイのメッセージのリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listInboxMessages)
- [受信トレイを入手](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getInbox)
- [リスト受信トレイ](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listInbox)
- [受信トレイメール通知リストを入手](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Getinboxemailnotificationlist)
- [アカウントの受信トレイメッセージのリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listInboxesMessages)

### contact_center_inbox :write:admin の

すべてのコンタクトセンターの受信トレイ情報を管理する

**関連するAPI**

- [受信トレイを更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/inboxUpdate)
- [受信トレイのメッセージを削除します。](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/inboxMessagesDelete)
- [受信トレイを削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/inboxesDelete)
- [受信トレイのメール通知を更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Updateaninboxemailnotification)
- [受信トレイを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/inboxCreate)
- [受信トレイメッセージの削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/inboxesMessagesDelete)
- [受信トレイメッセージの削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/inboxMessageDelete)

### contact_center_note :read:admin(未読)

コンタクトセンターのノート情報をすべて表示

**関連するAPI**

- [リストノート](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/notes)
- [メモを入手](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getNote)
- [リストのエンゲージメントノート](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/engagementNotes)

### contact_center_note :write(ライト)

すべてのコンタクトセンターのノート情報を管理する

**関連するAPI**

- [ノートを更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/noteUpdate)

### contact_center_operating_hours :read:admin(未読)

コンタクトセンターの全営業時間情報を見る

**関連するAPI**

- [営業時間一覧](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listBusinessHours)
- [クロージャセットを入手](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getAClosureSet)
- [リスト閉鎖](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listClosures)
- [業務時間を取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getABusinessHour)

### contact_center_operating_hours :write:admin の

すべてのコンタクトセンターの営業時間情報を管理する

**関連するAPI**

- [業務時間の作成](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/businessHourCreate)
- [業務時間削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/businessHourDelete)
- [営業時間の更新](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/businessHourUpdate)
- [クロージャセットを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/closuresSetCreate)
- [クロージャセットを削除します。](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/closureSetDelete)
- [クロージャセットの更新](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/closureSetUpdate)

### contact_center_operation_logs :read:admin(未読)

オペレーションログの許可を読んでください

**関連するAPI**

- [リスト操作ログ](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listOperationLogs)

### contact_center_outbound_campaign :delete:admin(管理者)

アウトバウンドキャンペーンを削除します。

**関連するAPI**

- [アウトバウンドキャンペーンの削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteOutboundCampaign)

### contact_center_outbound_campaign :read:admin(未読)

アウトバウンドキャンペーンを見る

**関連するAPI**

- [リストアウトバウンドキャンペーン](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listOutboundCampaigns)
- [アウトバウンドキャンペーンをゲット](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getOutboundCampaign)

### contact_center_outbound_campaign :更新:admin

アウトバウンドキャンペーンの更新

**関連するAPI**

- [アウトバウンドキャンペーンの更新](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/updateOutboundCampaign)

### contact_center_outbound_campaign :write:admin の

アウトバウンドキャンペーンの作成

**関連するAPI**

- [アウトバウンドキャンペーンステータスを更新](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Updateanoutboundcampaignstatus)
- [アウトバウンドキャンペーンの作成](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/createOutboundCampaign)

### contact_center_outbound_campaign_contactlist :read:admin(未読)

キャンペーンの連絡先リストを入手

**関連するAPI**

- [キャンペーンの連絡先リストを入手する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getCampaignContactList)
- [キャンペーン連絡先リスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listCampaignContactLists)

### contact_center_outbound_campaign_contactlist :write:admin の

キャンペーンの連絡先リストを作成する

**関連するAPI**

- [キャンペーン連絡先リストを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/createCampaignContactList)
- [キャンペーン連絡先リストを更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/updateCampaignContactList)
- [キャンペーンの連絡先リストを削除します。](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteCampaignContactList)

### contact_center_outbound_campaign_contacts :read:admin(未読)

キャンペーンの連絡先リストを取得する

**関連するAPI**

- [キャンペーン連絡先リストの連絡先を取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getCampaignContactListContact)
- [キャンペーンの連絡先リスト連絡先](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listCampaignContactListContacts)

### contact_center_outbound_campaign_contacts :write:admin の

キャンペーンの連絡先リストを作成する

**関連するAPI**

- [キャンペーン連絡先リストの連絡先を作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/createCampaignContactListContact)
- [キャンペーン連絡先リストに連絡先を更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/updateCampaignContactListContact)
- [キャンペーン連絡先リストの連絡先を削除します](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteCampaigncontactListContact)

### contact_center_preference :read:admin(未読)

コンタクトセンターの好み情報を見る

**関連するAPI**

- [リストシステムの状態](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listSystemStatus)
- [システムステータスの取得](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getAStatus)

### contact_center_preference :write:admin の

コンタクトセンターの好み情報を管理する

**関連するAPI**

- [システムステータスの更新](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/updateSystemStatus)
- [システムステータスを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/createSystemStatus)
- [システムステータスの削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteSystemStatus)

### contact_center_queue :read:admin(未読)

コンタクトセンターのキュー情報を見る

**関連するAPI**

- [キューのスケジュールされたコールバックの可用性をリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Listqueuescheduledcallbacksavailability)
- [キューテンプレートの一覧](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Listqueuetemplates)
- [リストキューの異議セット](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getQueueDispositionSets)
- [クロージャセットを入手](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getAClosureSet)
- [リストキューのスーパーバイザー](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getQueueSupervisors)
- [リスト閉鎖](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listClosures)
- [リストキューの処分](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getQueueDispositions)
- [営業時間一覧](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listBusinessHours)
- [キューエージェントをリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getQueueAgents)
- [受信トレイのアクセスキューを取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listInboxQueues)
- [業務時間列の一覧](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listBusinessHourQueues)
- [キューを取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getAQueue)
- [クロージャのキューをリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listClosureSetQueues)
- [キューの稼働時間を取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getAQueueOperatingHours)
- [業務時間を取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getABusinessHour)
- [リストキュー](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listQueues)

### contact_center_queue :write:admin の

コンタクトセンターのキュー情報を管理する

**関連するAPI**

- [キューチームを割り当てる](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteQueueTeam)
- [キューの割込みメニューの設定を削除します](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteQueueInterruptMenu)
- [複数のチームをキューに入れない](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/batchDeleteQueueTeams)
- [キューの異議を割り当てる](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/assignQueueDispositions)
- [バッチはテンプレートでキューを作成します](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Batchcreatequeueswithatemplate)
- [キューエージェントを割り当てる](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteQueueAgent)
- [キューを更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/queueUpdate)
- [キューの稼働時間を更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/QueueOperatingHoursUpdate)
- [業務時間の作成](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/businessHourCreate)
- [キューのスーパーバイザーを割り当てる](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteQueueSupervisor)
- [バッチ削除キュー](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Batchdeletequeues)
- [キューチームを割り当てる](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/assignQueueTeams)
- [キューの異議を解除するセット](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteQueueDispositionSet)
- [受信トレイのアクセスキューを削除します。](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/unassignInboxQueues)
- [キューの割込み設定を更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/updateQueueInterrupts)
- [受信トレイのアクセスキューを割り当てる](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/assignInboxQueues)
- [スケジュールされたコールバックイベントから参加者を削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Deleteascheduledcallbackforanattendee)
- [キューにコールバックをスケジュールする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Scheduleacallbackonaqueue)
- [キューの異議を解除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteQueueDisposition)
- [キューエージェントを更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/updateQueueAgent)
- [キューを削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/queueDelete)
- [クロージャセットを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/closuresSetCreate)
- [キューを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/queueCreate)
- [キューの異議を割り当てるセット](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/assignQueueDispositionSets)
- [キューエージェントを割り当てる](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/assignQueueAgents)
- [キューメニューを割込み、割込み](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/assignQueueMenuBasedInterrupt)
- [キューのスーパーバイザーを割り当てる](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/assignQueueSupervisors)

### contact_center_recording :read(未読)

コンタクトセンターの録画情報を表示します。

**関連するAPI**

- [リストキューの録画](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listQueueRecordings)
- [ユーザーの録画をリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listUserRecordings)

### contact_center_recording :read:admin(未読)

コンタクトセンターの録画情報をすべて表示

**関連するAPI**

- [リスト録画](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listRecordings)
- [ユーザーの録画をリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listUserRecordings)
- [リストキューの録画](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listQueueRecordings)
- [リストのエンゲージメント録音](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listEngagementRecordings)

### contact_center_recording :write:admin の

コンタクトセンターの録画情報をすべて管理

**関連するAPI**

- [録画を削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteRecording)
- [エンゲージメントの記録を削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteEngagementRecordings)
- [キューの記録を削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteQueueRecordings)
- [ユーザーの録画を削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteUserRecordings)

### contact_center_region :read:admin(未読)

コンタクトセンターの地域情報をすべて見る

**関連するAPI**

- [地域を手に入れよう](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/GetARegion)
- [リスト地域](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/ListRegions)
- [地域のユーザーをリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/ListRegion'sUsers)

### contact_center_region :write:admin の

すべてのコンタクトセンター地域情報を管理する

**関連するAPI**

- [地域を削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/DeleteARegion)
- [地域をアップデートする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/UpdateARegion)
- [地域を作る](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/CreateARegion)
- [ユーザを地域に割り当てる](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/AssignUsersToARegion)

### contact_center_report :read:admin(未読)

コンタクトセンターのレポート情報をすべて表示

**関連するAPI**

- [履歴キューのエージェントレポートをリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listQueueAgentMetric)
- [リストエージェントのステータス履歴レポート](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listAgentStatusHistory)
- [エンゲージメントイベントをゲット](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getEngagementEvents)
- [過去のアウトバウンドダイアラーパフォーマンスデータセットデータをリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Listhistoricaloutbounddialerperformancedatasetdata)
- [履歴的な処分データセットデータをリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Listhistoricaldispositiondatasetdata)
- [エンゲージメントを得る](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getEngagement)
- [履歴キューレポートをリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listHistoricalQueueMetric)
- [履歴エンゲージメントデータセットのデータのリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Listengagementdatasetdata)
- [過去の詳細なレポートをリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listHistoricalDetailMetric)
- [履歴キューのパフォーマンスデータセットデータをリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Listhistoricalqueueperformancedatasetdata)
- [履歴フローのパフォーマンスデータセットデータをリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Listhistoricalflowperformancedatasetdata)
- [過去のエージェントタイムカードのデータセットデータのリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Listhistoricalagenttimecarddatasetdata)
- [リストエージェントのレッグレポート](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listAgentLegMetric)
- [リストエージェントのタイムシートレポート](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listAgentTimeSheet)
- [キューによる履歴エージェントのレポートを一覧表示](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listQueueAgentsMetrics)
- [リストのエンゲージメント](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listEngagements)
- [歴史あるZoomの電話をコンタクトセンターコールの旅データにリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/ListhistoricalZoomphonetozcccalljourneydata)
- [履歴エンゲージメントログデータのリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Listhistoricalengagementlogs)
- [過去のエージェントのパフォーマンスデータセットデータをリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Listhistoricalagentperformancedatasetdata)

### contact_center_role :read:admin(未読)

コンタクトセンターの役割情報を見る

**関連するAPI**

- [役割を身につける](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getRole)
- [役割のユーザーをリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getRoleUsers)
- [リストロール](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listRoles)

### contact_center_role :write:admin の

コンタクトセンターの役割情報を管理する

**関連するAPI**

- [役割の削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteRole)
- [役割を割り当てる](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/assignRoleUsers)
- [ロール権限の削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Deleteroleprivileges)
- [役割を更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/updateRole)
- [ロールを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/createRole)
- [役割を割り当てる](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteRoleUser)
- [役割を重複する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Duplicatearole)

### contact_center_routing_profile :read:admin(未読)

ルーティングプロファイル情報を表示します。

**関連するAPI**

- [消費者ルーティングプロファイルを入手](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Getaconsumerroutingprofile)
- [リストエージェントルーティングプロファイル](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Listagentroutingprofiles)
- [エージェントルーティングプロファイルを取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getAgentRoutingProfile)
- [消費者ルーティングプロファイルをリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Listconsumerroutingprofiles)

### contact_center_skill :read:admin(未読)

コンタクトセンターのスキル情報をすべて見る

**関連するAPI**

- [ユーザーのスキルをリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/ListAUserSkills)
- [スキルを身につける](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getSkill)
- [スキルカテゴリを取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getSkillCategory)
- [リストスキル](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listSkills)
- [スキルカテゴリーの一覧](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listSkillCategory)

### contact_center_skill :write:admin の

コンタクトセンターのスキル情報をすべて管理

**関連するAPI**

- [スキルカテゴリの更新](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/SkillCategoryUpdate)
- [スキルカテゴリを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/SkillCategoryCreate)
- [スキルカテゴリの削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/SkillCategoryDelete)
- [スキルアップ](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/skillNameUpdate)
- [ユーザーのスキルを割り当てる](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/assignSkills)
- [スキルを習得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/skillCreate)
- [スキルの削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/skillDelete)
- [ユーザーのスキルを割り当てる](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteASkill)

### contact_center_sms :マスター

サブアカウントのSMSログ情報を見る

**関連するAPI**

- [SMS ログをリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/ma/#operation/listSMS)

### contact_center_sms :read:admin(未読)

すべてのコンタクトセンターSMSログ情報を見る

**関連するAPI**

- [SMS ログをリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listSMS)

### contact_center_user :read:admin(未読)

コンタクトセンターのユーザー情報をすべて表示

**関連するAPI**

- [スキルのユーザーをリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listSkillUsers)
- [ユーザーのデバイスをリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Listuserdevices)
- [ユーザーのプロファイルをリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/users)
- [ユーザーのプロファイルを取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/userGet)
- [ユーザーのキューをリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listUserQueues)
- [ユーザテンプレートをリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/ListUserTemplates)
- [受信トレイのユーザーを取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listInboxUsers)

### contact_center_user :write:admin の

コンタクトセンターのユーザー情報をすべて表示および管理

**関連するAPI**

- [ユーザーのプロファイルを更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/userUpdate)
- [受信トレイのアクセスユーザを割り当てる](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/assignInboxUsers)
- [バッチ更新ユーザの状態](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Batchupdateuserstatus)
- [受信トレイのアクセスを解除する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/unassignInboxUsers)
- [バッチ削除ユーザープロファイル](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/batchDeleteUsers)
- [ユーザーのプロファイルを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/createUser)
- [バッチはユーザープロファイルを作成します](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/BatchCreateUsers)
- [バッチ更新ユーザープロファイル](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/BatchUpdateUsers)
- [ユーザーのステータスを更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/Updateauser'sstatus)
- [ユーザーのプロファイルを削除します。](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/userDelete)
- [ユーザのコマンド制御](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/userControl)

### contact_center_variable :read:admin(未読)

すべてのコンタクトセンターの変数情報を表示

**関連するAPI**

- [変数を取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/variableGet)
- [変数グループを取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getAVariableGroup)
- [変数グループをリストする](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listVariableGroups)
- [変数をリスト](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/variables)

### contact_center_variable :write:admin の

すべてのコンタクトセンターの変数情報を管理する

**関連するAPI**

- [変数を作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/createVariable)
- [変数グループを作成する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/createVariableGroup)
- [変数を更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/variableUpdate)
- [変数グループを更新する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/updateVariableGroup)
- [変数を削除](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/variableDelete)
- [変数グループを削除します。](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/DeleteGroup)

### contact_center_variable_log :read:admin(未読)

変数ログ情報を見る

**関連するAPI**

- [変数ログを一覧表示](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listVariableLogs)
- [変数のログを取得する](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/getVariableLog)

### contact_center_variable_log :write:admin の

変数ログ情報を管理する

**関連するAPI**

- [変数ログを削除します。](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/deleteVariableLog)

### contact_center_voice_call :マスター

サブアカウントの音声通話情報を見る

**関連するAPI**

- [音声通話ログを一覧表示](https://developers.zoom.us/docs/api/rest/reference/contact-center/ma/#operation/listVoiceCall)

### contact_center_voice_call :read:admin(未読)

音声通話情報を見る

**関連するAPI**

- [音声通話ログを一覧表示](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/listVoiceCall)

## コンタクト

### 連絡:read

現在のユーザーの連絡先を表示

**関連するAPI**

- [会社の連絡先を検索](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/searchCompanyContacts)

### 連絡: のり:admin

ユーザーの連絡先をすべて表示

**関連するAPI**

- [会社の連絡先を検索](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/searchCompanyContacts)

## ダッシュボード

### ダッシュボード:マスター

サブアカウントのダッシュボードデータを見る

**関連するAPI**

- [Zoomルームの課題を把握](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardIssueDetailZoomRoom)
- [リストウェビナー](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardWebinars)
- [ミーティング共有/録画の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardMeetingParticipantShare)
- [会議の質スコアを取得する](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardQuality)
- [顧客会議の満足度をリストする](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/listMeetingSatisfaction)
- [CRCポートの使用方法を入手](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardCRC)
- [参加者リスト](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardMeetingParticipants)
- [ミーティングのフィードバックを投稿する](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/participantFeedback)
- [参加者のQoSサマリーをリストする](https://developers.zoom.us/docs/api/rest/reference/qss/ma/#operation/dashboardMeetingParticipantsQOSSummary)
- [チャットメトリックの取得](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardChat)
- [ウェビナー参加者のQoSを入手](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardWebinarParticipantQOS)
- [Zoomルームの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardZoomRoom)
- [ウェビナー共有/録画の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardWebinarParticipantShare)
- [Zoom会議のクライアントフィードバックを入手](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardClientFeedbackDetail)
- [クライアントのバージョンをリストする](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/getClientVersions)
- [ウェビナーの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardWebinarDetail)
- [ウェビナー参加者の獲得](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardWebinarParticipants)
- [リストウェビナー参加者 QoS](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardWebinarParticipantsQOS)
- [Zoom会議の顧客フィードバックをリスト](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardClientFeedback)
- [参加者リスト チーム紹介](https://developers.zoom.us/docs/api/rest/reference/qss/ma/#operation/dashboardWebinarParticipantsQOSSummary)
- [リストZoomルーム](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardZoomRooms)
- [参加者にQoSを打ち合わせ](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardMeetingParticipantQOS)
- [ミーティングの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardMeetingDetail)
- [投稿ウェビナーフィードバック](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/participantWebinarFeedback)
- [Zoomルームの25の問題をトップに取得](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardZoomRoomIssue)
- [参加者のQoSリスト](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardMeetingParticipantsQOS)
- [問題のトップ25Zoomルームを入手](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/dashboardIssueZoomRoom)

### ダッシュボード:read:admin

ダッシュボードのデータを見る

**関連するAPI**

- [Zoomルームの課題を把握](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardIssueDetailZoomRoom)
- [リストウェビナー](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardWebinars)
- [ミーティング共有/録画の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardMeetingParticipantShare)
- [会議の質スコアを取得する](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardQuality)
- [ウェビナー参加者のQoSを入手](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardWebinarParticipantQOS)
- [チャットメトリックの取得](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardChat)
- [Zoomルームの25の問題をトップに取得](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardZoomRoomIssue)
- [参加者にQoSを打ち合わせ](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardMeetingParticipantQOS)
- [リストZoomルーム](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardZoomRooms)
- [参加者のQoSサマリーをリストする](https://developers.zoom.us/docs/api/rest/reference/qss/methods/#operation/dashboardMeetingParticipantsQOSSummary)
- [参加者リスト](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardMeetingParticipants)
- [CRCポートの使用方法を入手](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardCRC)
- [リストウェビナー参加者 QoS](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardWebinarParticipantsQOS)
- [Zoom会議の顧客フィードバックをリスト](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardClientFeedback)
- [参加者リスト チーム紹介](https://developers.zoom.us/docs/api/rest/reference/qss/methods/#operation/dashboardWebinarParticipantsQOSSummary)
- [クライアントのバージョンをリストする](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/getClientVersions)
- [ウェビナーの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardWebinarDetail)
- [ウェビナー参加者の獲得](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardWebinarParticipants)
- [リストミーティング](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardMeetings)
- [投稿ウェビナーフィードバック](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/participantWebinarFeedback)
- [ミーティングの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardMeetingDetail)
- [Zoomルームの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardZoomRoom)
- [ウェビナー共有/録画の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardWebinarParticipantShare)
- [Zoom会議のクライアントフィードバックを入手](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardClientFeedbackDetail)
- [参加者のQoSリスト](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardMeetingParticipantsQOS)
- [問題のトップ25Zoomルームを入手](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardIssueZoomRoom)
- [ミーティングのフィードバックを投稿する](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/participantFeedback)
- [顧客会議の満足度をリストする](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/listMeetingSatisfaction)

### dashboard_crc :read:admin(未読)

すべてのユーザーのCRCの利用状況に関する統計情報を表示

**関連するAPI**

- [CRCポートの使用方法を入手](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardCRC)

### dashboard_home :read:admin(未読)

会議およびZoomルームの利用状況に関する統計の概要を見る

**関連するAPI**

- [Zoomルームの課題を把握](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardIssueDetailZoomRoom)
- [問題のトップ25Zoomルームを入手](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardIssueZoomRoom)
- [顧客会議の満足度をリストする](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/listMeetingSatisfaction)
- [Zoom会議の顧客フィードバックをリスト](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardClientFeedback)
- [Zoom会議のクライアントフィードバックを入手](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardClientFeedbackDetail)
- [会議の質スコアを取得する](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardQuality)
- [クライアントのバージョンをリストする](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/getClientVersions)

### dashboard_im :read:admin(未読)

チームチャットメッセージとメッセージタイプのすべてのユーザーの使用状況の統計情報を表示

**関連するAPI**

- [チャットメトリックの取得](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardChat)

### dashboard_meetings :read:admin(未読)

Dashboard のすべてのユーザーのミーティング情報を表示

**関連するAPI**

- [参加者のQoSサマリーをリストする](https://developers.zoom.us/docs/api/rest/reference/qss/methods/#operation/dashboardMeetingParticipantsQOSSummary)
- [参加者のQoSリスト](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardMeetingParticipantsQOS)
- [参加者リスト](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardMeetingParticipants)
- [ミーティングのフィードバックを投稿する](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/participantFeedback)
- [ミーティング共有/録画の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardMeetingParticipantShare)
- [リストミーティング](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardMeetings)
- [ミーティングの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardMeetingDetail)
- [参加者にQoSを打ち合わせ](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardMeetingParticipantQOS)

### dashboard_webinars :read:admin(未読)

Dashboard のすべてのユーザーの Webinar 情報を表示

**関連するAPI**

- [ウェビナー参加者の獲得](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardWebinarParticipants)
- [ウェビナー共有/録画の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardWebinarParticipantShare)
- [リストウェビナー](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardWebinars)
- [リストウェビナー参加者 QoS](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardWebinarParticipantsQOS)
- [ウェビナー参加者のQoSを入手](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardWebinarParticipantQOS)
- [投稿ウェビナーフィードバック](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/participantWebinarFeedback)
- [参加者リスト チーム紹介](https://developers.zoom.us/docs/api/rest/reference/qss/methods/#operation/dashboardWebinarParticipantsQOSSummary)
- [ウェビナーの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardWebinarDetail)

### dashboard_zr :read:admin(未読)

すべてのユーザーのZoom ルーム利用統計と情報を表示

**関連するAPI**

- [Zoomルームの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardZoomRoom)
- [リストZoomルーム](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardZoomRooms)
- [Zoomルームの25の問題をトップに取得](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/dashboardZoomRoomIssue)

## デバイス

### デバイス:read:admin

デバイスを管理する

**関連するAPI**

- [ユーザ ID でZoom電話アプライアンス設定を取得](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/GetZpaDeviceListProfileSettingOfaUser)
- [デバイスの詳細を取得](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getDevice)
- [ZPAバージョン情報を入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/GetZpaVersioninfo)
- [ZDMグループ情報を入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/Getzdmgroupinfo)
- [リストデバイス](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listDevices)

### デバイス:write:admin

デバイスの表示と管理

**関連するAPI**

- [デバイスの詳細を取得](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getDevice)
- [デバイスをユーザやコモンアレアに割り当てる](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/Assigndevicetoauser/commonarea)
- [リストデバイス](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listDevices)
- [デバイスを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deleteDevice)
- [新規デバイスの追加](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/addDevice)
- [デバイスをグループに割り当てる](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/assginGroup)
- [デバイスの変更](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/updateDevice)
- [ZPAファームウェアまたはアプリのアップグレード](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/UpgradeZpas/app)
- [ベンダーとマックアドレスでZPAデバイスを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/DeleteZpaDeviceByVendorAndMacAddress)
- [デバイス協会の変更](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/changeDeviceAssociation)

## デバイス (H323)

### h323:マスター

サブアカウントのH.323デバイスの表示と管理

**関連するAPI**

- [H.323/SIP デバイスを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/deviceDelete)
- [H.323/SIP デバイスを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/deviceUpdate)
- [すべてのH.323/SIPデバイスをリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/deviceList)
- [H.323/SIP デバイスを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/deviceCreate)

### h323:read:admin

すべてのユーザーの H.323 デバイスを表示

**関連するAPI**

- [すべてのH.323/SIPデバイスをリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deviceList)

### h323:write:admin の

すべてのユーザーのH.323デバイスを表示および管理

**関連するAPI**

- [H.323/SIP デバイスを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deviceUpdate)
- [H.323/SIP デバイスを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deviceDelete)
- [H.323/SIP デバイスを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deviceCreate)

## ドキュメント

### ドキュメント:delete

ファイルの削除

**関連するAPI**

- [ファイルの削除](https://developers.zoom.us/docs/api/rest/reference/Docs/methods/#operation/DeleteFile)

### docs:delete:adminの

ファイルの削除

**関連するAPI**

- [ファイルの削除](https://developers.zoom.us/docs/api/rest/reference/Docs/methods/#operation/DeleteFile)

### ドキュメント:read:admin

ファイルの基本情報を入手

**関連するAPI**

- [ファイルのすべての子供をリストする](https://developers.zoom.us/docs/api/rest/reference/Docs/methods/#operation/ListAllChildren)
- [ファイルのメタデータを取得する](https://developers.zoom.us/docs/api/rest/reference/Docs/methods/#operation/QueryFileMetadata)

### docs:write:admin のドキュメント

ファイルの基本的な情報編集

**関連するAPI**

- [新規ファイルを作成する](https://developers.zoom.us/docs/api/rest/reference/Docs/methods/#operation/CreateDoc)
- [ファイルのメタデータを変更する](https://developers.zoom.us/docs/api/rest/reference/Docs/methods/#operation/ModifyMetadata)

### docs_file_uploads :write(ライト)

ファイルのアップロードを作成する

**関連するAPI**

- [ドキュメントのインポートや添付ファイル用のファイルアップロードを作成する](https://developers.zoom.us/docs/api/rest/reference/Docs/methods/#operation/Uploadfilefordocsimportorattachments)

### docs_file_uploads :write:admin の

ファイルのアップロードを作成する

**関連するAPI**

- [ドキュメントのインポートや添付ファイル用のファイルアップロードを作成する](https://developers.zoom.us/docs/api/rest/reference/Docs/methods/#operation/Uploadfilefordocsimportorattachments)

### docs_import :read(未読)

タスクステータスをインポートする

**関連するAPI**

- [ファイルのインポートステータスを取得する](https://developers.zoom.us/docs/api/rest/reference/Docs/methods/#operation/Getdocsfileimportstatus)

### docs_import :read:admin(未読)

タスクステータスをインポートする

**関連するAPI**

- [ファイルのインポートステータスを取得する](https://developers.zoom.us/docs/api/rest/reference/Docs/methods/#operation/Getdocsfileimportstatus)

### docs_import :write(ライト)

インポートで新しいファイルを作成する

**関連するAPI**

- [インポートで新しいファイルを作成する](https://developers.zoom.us/docs/api/rest/reference/Docs/methods/#operation/Createanewfilebyimport)

### docs_import :write:admin の

インポートで新しいファイルを作成する

**関連するAPI**

- [インポートで新しいファイルを作成する](https://developers.zoom.us/docs/api/rest/reference/Docs/methods/#operation/Createanewfilebyimport)

## グループ会社

### グループ:マスター

サブアカウントのグループを表示および管理

**関連するAPI**

- [ロックされた設定を入手](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/getGroupLockSettings)
- [グループ登録設定を解除](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/groupSettingsRegistration)
- [グループ登録設定の更新](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/groupSettingsRegistrationUpdate)
- [ロックされた設定を更新する](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/groupLockedSettings)
- [リストグループメンバー](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/groupMembers)
- [仮想背景ファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/uploadGroupVB)
- [グループ管理者を削除します。](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/groupAdminsDelete)
- [グループをゲット](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/group)
- [グループの設定を取得する](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/getGroupSettings)
- [リストグループチャンネル](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/groupChannels)
- [グループメンバーの更新](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/updateAGroupMember)
- [リストグループ](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/groups)
- [グループを作成する](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/groupCreate)
- [リストグループ管理者](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/groupAdmins)
- [グループの設定を更新する](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/updateGroupSettings)
- [グループメンバーの追加](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/groupMembersCreate)
- [仮想背景ファイルを削除します。](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/delGroupVB)
- [グループ管理者の追加](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/groupAdminsCreate)
- [グループメンバーを削除](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/groupMembersDelete)
- [グループを削除します。](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/groupDelete)
- [グループを更新する](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/groupUpdate)

### グループ:read:admin

グループを見る

**関連するAPI**

- [リストグループメンバー](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groupMembers)
- [リストグループ](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groups)
- [リストグループ管理者](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groupAdmins)
- [グループ登録設定を解除](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groupSettingsRegistration)
- [リストグループチャンネル](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groupChannels)
- [ロックされた設定を入手](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/getGroupLockSettings)
- [グループの設定を取得する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/getGroupSettings)
- [グループをゲット](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/group)

### グループ:write:admin

グループを表示および管理

**関連するAPI**

- [グループをゲット](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/group)
- [グループを更新する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groupUpdate)
- [リストグループメンバー](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groupMembers)
- [グループ登録設定の更新](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groupSettingsRegistrationUpdate)
- [グループメンバーの追加](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groupMembersCreate)
- [グループ管理者を削除します。](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groupAdminsDelete)
- [ロックされた設定を入手](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/getGroupLockSettings)
- [リストグループ管理者](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groupAdmins)
- [グループを作成する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groupCreate)
- [グループの設定を更新する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/updateGroupSettings)
- [リストグループ](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groups)
- [グループの設定を取得する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/getGroupSettings)
- [グループを削除します。](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groupDelete)
- [仮想背景ファイルを削除します。](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/delGroupVB)
- [グループ管理者の追加](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groupAdminsCreate)
- [仮想背景ファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/uploadGroupVB)
- [グループ登録設定を解除](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groupSettingsRegistration)
- [グループメンバーを削除](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groupMembersDelete)
- [リストグループチャンネル](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groupChannels)
- [グループメンバーの更新](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/updateAGroupMember)
- [ロックされた設定を更新する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/groupLockedSettings)

## IMグループ

### contact_group :read:admin(未読)

すべての連絡先グループ情報を表示

**関連するAPI**

- [コンタクトグループをリストする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/contactGroups)
- [コンタクトグループのメンバーをリスト](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/contactGroupMembers)

### contact_group :write:admin の

すべてのコンタクトグループ情報を管理する

**関連するAPI**

- [コンタクトグループメンバーの追加](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/contactGroupMemberAdd)
- [コンタクトグループでメンバーを削除](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/contactGroupMemberRemove)
- [コンタクトグループを取得する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/contactGroup)
- [コンタクトグループの更新](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/contactGroupUpdate)
- [コンタクトグループを削除します。](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/contactGroupDelete)
- [コンタクトグループを作成する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/contactGroupCreate)

### 所属:マスター

サブアカウントのZoomチームチャットグループを表示および管理

**関連するAPI**

- [IMディレクトリグループを取得する](https://developers.zoom.us/docs/api/rest/reference/chat/ma/#operation/imGroup)
- [リスト IMディレクトリグループ](https://developers.zoom.us/docs/api/rest/reference/chat/ma/#operation/imGroups)
- [IMディレクトリグループメンバーの追加](https://developers.zoom.us/docs/api/rest/reference/chat/ma/#operation/imGroupMembersCreate)
- [IMディレクトリグループを削除します。](https://developers.zoom.us/docs/api/rest/reference/chat/ma/#operation/imGroupDelete)
- [IMディレクトリグループを更新](https://developers.zoom.us/docs/api/rest/reference/chat/ma/#operation/imGroupUpdate)
- [IMディレクトリグループメンバーを削除します。](https://developers.zoom.us/docs/api/rest/reference/chat/ma/#operation/imGroupMembersDelete)
- [リスト IMディレクトリ グループのメンバー](https://developers.zoom.us/docs/api/rest/reference/chat/ma/#operation/imGroupMembers)
- [IMディレクトリグループを作成する](https://developers.zoom.us/docs/api/rest/reference/chat/ma/#operation/imGroupCreate)

### フォロー:admin

Zoomチームチャットグループ情報を見る

**関連するAPI**

- [リスト IMディレクトリ グループのメンバー](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/imGroupMembers)
- [リスト IMディレクトリグループ](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/imGroups)
- [IMディレクトリグループを取得する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/imGroup)

### コマンド:write:admin

Zoomチームチャットグループの表示と管理

**関連するAPI**

- [IMディレクトリグループを削除します。](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/imGroupDelete)
- [IMディレクトリグループを作成する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/imGroupCreate)
- [IMディレクトリグループを更新](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/imGroupUpdate)
- [リスト IMディレクトリ グループのメンバー](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/imGroupMembers)
- [リスト IMディレクトリグループ](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/imGroups)
- [IMディレクトリグループを取得する](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/imGroup)
- [IMディレクトリグループメンバーの追加](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/imGroupMembersCreate)
- [IMディレクトリグループメンバーを削除します。](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/imGroupMembersDelete)

## 統合ヘルスケア

### clinical_note :read:admin(未読)

臨床ノートを読む

### clinical_note :更新:admin

臨床ノートの更新

## 電子メール

### メール:read

ユーザーのメールボックスのコンテンツを読みます。

**関連するAPI**

- [指定した添付ファイルをメールに取得](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_email_attachment)
- [メールボックスにラベルをリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/list_labels_in_mailbox)
- [指定したメールスレッドを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_email_thread)
- [メールボックスプロファイルを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_mailbox_profile)
- [メールボックスからメールスレッドを一覧表示](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/list_email_threads)
- [指定されたドラフトメールを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_draft_email)
- [メールボックスに委任リスト](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/list_mailbox_delegates)
- [指定したメールを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_email)
- [メールボックスのイベント情報一覧](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/list_mailbox_history)
- [電子メールフィルタをリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/list_email_filters)
- [指定されたメールフィルタを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_email_filter)
- [メールボックスに指定されたデリゲートを取得します](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_mailbox_delegate)
- [メールボックスの休暇の応答設定を取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_mail_vacation_response_setting)
- [ドラフトフォルダからメールをリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/list_draft_emails)
- [メールボックスに指定されたラベルを取得します](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_label_in_mailbox)
- [メールボックスからメールを一覧表示](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/list_emails)

### メール:read:admin

口座のメールボックスのコンテンツ、アカウントレベルの設定をすべてお読みください。

**関連するAPI**

- [メールボックスプロファイルを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_mailbox_profile)
- [指定した添付ファイルをメールに取得](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_email_attachment)
- [指定されたメールフィルタを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_email_filter)
- [指定したメールを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_email)
- [指定されたドラフトメールを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_draft_email)
- [メールボックスの休暇の応答設定を取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_mail_vacation_response_setting)
- [メールボックスに指定されたラベルを取得します](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_label_in_mailbox)
- [ドラフトフォルダからメールをリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/list_draft_emails)
- [メールボックスに指定されたデリゲートを取得します](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_mailbox_delegate)
- [メールボックスからメールを一覧表示](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/list_emails)
- [メールボックスにラベルをリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/list_labels_in_mailbox)
- [指定したメールスレッドを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/get_email_thread)
- [メールボックスのイベント情報一覧](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/list_mailbox_history)
- [電子メールフィルタをリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/list_email_filters)
- [メールボックスからメールスレッドを一覧表示](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/list_email_threads)
- [メールボックスに委任リスト](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/list_mailbox_delegates)

### メール:write

ユーザーのメールボックスのコンテンツを読み込み、書きます。

**関連するAPI**

- [既存のメールスレッドを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/delete_email_thread)
- [新規作成メールの作成](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/create_draft_email)
- [新規メールを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/create_email)
- [mailbox から既存のラベルを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/delete_label_from_mailbox)
- [メールボックスに新しいアクセス権限を付与](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/grant_mailbox_delegate)
- [ドラフトメールをお送り](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/send_draft_email)
- [メールボックスの休暇の応答設定を更新](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/update_mailbox_vacation_response_setting)
- [バッチは指定されたメールを修正しました](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/batch_modify_emails)
- [既存のドラフトメールを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/delete_draft_email)
- [メールボックスから既存のデリゲートアクセスを呼び出す](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/revoke_mailbox_delegate)
- [指定されたドラフトメールを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/update_draft_email)
- [メールボックスに新しいラベルを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/create_label_in_mailbox)
- [メールボックスに指定されたラベルをパッチ](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/patch_label_in_mailbox)
- [メールでのお問い合わせ](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/send_email)
- [TRASHフォルダから指定したスレッドを移動](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/untrash_email_thread)
- [既存のメールを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/delete_email)
- [指定したスレッドを TRASH フォルダに移動](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/trash_email_thread)
- [メールボックスに指定されたラベルを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/update_label_in_mailbox)
- [指定したメールを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/update_email)
- [指定したスレッドを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/update_email_thread)
- [バッチは指定されたメールを削除します](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/batch_delete_emails)
- [指定したメールを TRASH フォルダに移動](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/trash_email)
- [TRASHフォルダから指定したメールを移動](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/untrash_email)
- [メールフィルタを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/create_email_filter)
- [指定されたメールフィルタを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/delete_email_filter)

### メール:write:admin

アカウントを作成して、すべてのメールボックスのコンテンツを読み書きし、アカウントレベルの設定を記述します。

**関連するAPI**

- [メールボックスの休暇の応答設定を更新](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/update_mailbox_vacation_response_setting)
- [mailbox から既存のラベルを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/delete_label_from_mailbox)
- [指定したスレッドを TRASH フォルダに移動](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/trash_email_thread)
- [指定したスレッドを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/update_email_thread)
- [メールボックスから既存のデリゲートアクセスを呼び出す](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/revoke_mailbox_delegate)
- [TRASHフォルダから指定したメールを移動](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/untrash_email)
- [既存のメールスレッドを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/delete_email_thread)
- [バッチは指定されたメールを修正しました](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/batch_modify_emails)
- [新規作成メールの作成](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/create_draft_email)
- [指定されたドラフトメールを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/update_draft_email)
- [メールボックスに指定されたラベルをパッチ](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/patch_label_in_mailbox)
- [指定したメールを TRASH フォルダに移動](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/trash_email)
- [メールボックスに指定されたラベルを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/update_label_in_mailbox)
- [既存のドラフトメールを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/delete_draft_email)
- [ドラフトメールをお送り](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/send_draft_email)
- [指定したメールを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/update_email)
- [メールでのお問い合わせ](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/send_email)
- [新規メールを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/create_email)
- [メールフィルタを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/create_email_filter)
- [TRASHフォルダから指定したスレッドを移動](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/untrash_email_thread)
- [既存のメールを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/delete_email)
- [指定されたメールフィルタを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/delete_email_filter)
- [メールボックスに新しいラベルを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/create_label_in_mailbox)
- [メールボックスに新しいアクセス権限を付与](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/grant_mailbox_delegate)
- [バッチは指定されたメールを削除します](https://developers.zoom.us/docs/api/rest/reference/zoom-mail/methods/#operation/batch_delete_emails)

## マーケットプレイス

### marketplace_app :マスター

サブアカウントのマーケットプレイスアプリ情報の表示と管理

**関連するAPI**

- [アプリの作成](https://developers.zoom.us/docs/api/rest/reference/marketplace/ma/#operation/CreateApps)

### marketplace_app :read(未読)

マーケットプレイスアプリ情報を見る

**関連するAPI**

- [アプリに関する情報を入手](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/getAppInfo)
- [ユーザーのアプリリクエストを取得する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/getUserAppRequests)
- [アプリマニフェストを検証する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/validatingManifest)
- [既存のアプリからアプリマニフェストをエクスポートする](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/getAppManifest)
- [Webhook ログを取得する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/getWebhookLogs)

### marketplace_app :read:admin(未読)

口座のマーケットプレイスアプリ情報を見る

**関連するAPI**

- [既存のアプリからアプリマニフェストをエクスポートする](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/getAppManifest)
- [ユーザーのアプリリクエストを取得する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/getUserAppRequests)
- [アプリのユーザーリクエストを取得する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/getAppUserRequests)
- [Webhook ログを取得する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/getWebhookLogs)
- [アプリマニフェストを検証する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/validatingManifest)
- [アプリに関する情報を入手](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/getAppInfo)
- [リストアプリ](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/ListApps)

### marketplace_app :write(ライト)

マーケットプレースアプリの編集

**関連するAPI**

- [アプリを削除](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/deleteApp)
- [アプリの作成](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/CreateApps)
- [manifest でアプリを更新する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/updateAppByManifest)

### marketplace_app :write:admin の

市場アプリ情報をアカウントで表示および管理

**関連するAPI**

- [ユーザーのアプリサブスクリプションを有効にまたは無効化](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/Enable/Disableuserappsubscription)
- [アプリ事前承認設定の更新](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/Updateapppreapprovalsetting)
- [アプリを追加することで、ユーザのリクエストが許可されます](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/AddAppAllowRequestsForUsers)
- [Zoomアプリのディープリンクを生成](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/GenerateZoomAppDeeplink)
- [manifest でアプリを更新する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/updateAppByManifest)
- [アプリの作成](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/CreateApps)
- [アプリのリクエストステータスを更新する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/updateAppRequestStatus)
- [アプリを削除](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/deleteApp)

### marketplace_custom_fields :read(未読)

カスタムフィールドの値を読み込む

**関連するAPI**

- [ユーザーのカスタムフィールドの値を取得する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/getCustomFieldValues)

### marketplace_custom_fields :read:admin(未読)

カスタムフィールドの値を読み込む

**関連するAPI**

- [ユーザーのカスタムフィールドの値を取得する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/getCustomFieldValues)

### marketplace_entitlement :read(未読)

タイトルを見る

**関連するAPI**

- [アプリのユーザー資格を取得する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/getAppUserEntitlementRequests)
- [ユーザーの資格を取得する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/getUserEntitlementRequests)

### marketplace_entitlement :read:admin(未読)

タイトルを見る

**関連するAPI**

- [アプリのユーザー資格を取得する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/getAppUserEntitlementRequests)
- [ユーザーの資格を取得する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/getUserEntitlementRequests)

## 会議

### information_barriers :read:admin(未読)

情報障壁を見る

**関連するAPI**

- [リスト情報 バリアポリシー](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/InformationBarriersList)
- [IDで情報バリアポリシーを入手](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/InformationBarriersGet)

### information_barriers :read:master(マスター)

情報障壁を見る

**関連するAPI**

- [IDで情報バリアポリシーを入手](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/InformationBarriersGet)
- [リスト情報 バリアポリシー](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/InformationBarriersList)

### information_barriers :write:admin の

情報障壁の表示と管理

**関連するAPI**

- [情報バリアポリシーを削除します。](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/InformationBarriersDelete)
- [情報バリアポリシーを作成する](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/InformationBarriersCreate)
- [情報バリアポリシーの更新](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/InformationBarriersUpdate)

### information_barriers :write:master の

情報障壁の表示と管理

**関連するAPI**

- [情報バリアポリシーを削除します。](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/InformationBarriersDelete)
- [情報バリアポリシーを作成する](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/InformationBarriersCreate)
- [情報バリアポリシーの更新](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/InformationBarriersUpdate)

### 会議:マスター

サブアカウントのユーザーミーティングの表示と管理

**関連するAPI**

- [リスト会議の登録者](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingRegistrants)
- [リストミーティングテンプレート](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/listMeetingTemplates)
- [ライブストリームステータスの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingLiveStreamStatusUpdate)
- [リスト登録質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingRegistrantsQuestionsGet)
- [会議登録者を追加](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingRegistrantCreate)
- [既存のミーティングからミーティングテンプレートを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingTemplateCreate)
- [過去のミーティングインスタンスをリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/pastMeetings)
- [リストミーティング](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetings)
- [入出力制御を使用する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/inMeetingControl)
- [会議の作成](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingCreate)
- [会議アンケートをゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingSurveyGet)
- [ミーティングを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingUpdate)
- [会議アンケートの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingSurveyUpdate)
- [会議登録者を削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingregistrantdelete)
- [リストミーティングの投票](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingPolls)
- [ミーティングの招待状リンクを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingInviteLinksCreate)
- [ライブストリームの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/getMeetingLiveStreamDetails)
- [会員登録に関する質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingRegistrantQuestionUpdate)
- [会議登録者を獲得](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingRegistrantGet)
- [Registrantのステータスを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingRegistrantStatus)
- [ミーティング招待状を入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingInvitation)
- [バッチ登録の実行](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/addBatchRegistrants)
- [ミーティングの投票を更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingPollUpdate)
- [会議をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meeting)
- [ミーティングの投票をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingPollGet)
- [会議アンケートの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingSurveyDelete)
- [ミーティングの投票を削除します](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingPollDelete)
- [ミーティングを削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingDelete)
- [ミーティングのステータスを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingStatus)
- [ライブストリームを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingLiveStreamUpdate)
- [ミーティングのトークンを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingToken)
- [会議の投票を作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingPollCreate)
- [バッチの投票作成を実行](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/createBatchPolls)

### 会議:read

会議を見る

**関連するAPI**

- [ライブストリームの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getMeetingLiveStreamDetails)
- [過去のミーティングインスタンスをリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/pastMeetings)
- [会議アンケートをゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingSurveyGet)
- [会議登録者を獲得](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantGet)
- [リストミーティング](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetings)
- [会議をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meeting)
- [過去のミーティングの投票結果のリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listPastMeetingPolls)
- [過去のミーティングの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/pastMeetingDetails)
- [過去のミーティングのQ&A一覧](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listPastMeetingQA)
- [リストミーティングテンプレート](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listMeetingTemplates)
- [過去のミーティング参加者をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/pastMeetingParticipants)
- [リスト登録質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantsQuestionsGet)
- [ミーティング招待状を入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingInvitation)
- [リスト会議の登録者](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrants)
- [ミーティングの投票をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingPollGet)
- [リストミーティングの投票](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingPolls)
- [今後の会議をリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listUpcomingMeeting)
- [ミーティングのトークンを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingToken)

### 会議:read:admin

すべてのユーザーミーティングを表示

**関連するAPI**

- [ライブストリームの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getMeetingLiveStreamDetails)
- [過去のミーティングの投票結果のリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listPastMeetingPolls)
- [リストミーティングの投票](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingPolls)
- [会議アンケートをゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingSurveyGet)
- [過去のミーティングのQ&A一覧](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listPastMeetingQA)
- [過去のミーティングインスタンスをリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/pastMeetings)
- [過去のミーティング参加者をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/pastMeetingParticipants)
- [リストミーティング](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetings)
- [会議をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meeting)
- [過去のミーティングの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/pastMeetingDetails)
- [リストミーティングテンプレート](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listMeetingTemplates)
- [リスト会議の登録者](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrants)
- [今後の会議をリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listUpcomingMeeting)
- [リスト登録質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantsQuestionsGet)
- [ミーティングのトークンを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingToken)
- [ミーティング招待状を入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingInvitation)
- [会議登録者を獲得](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantGet)
- [ミーティングの投票をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingPollGet)

### 会議:書き込み

会議の閲覧と管理

**関連するAPI**

- [Registrantのステータスを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantStatus)
- [ミーティングアプリを追加する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingAppAdd)
- [ライブストリームステータスの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingLiveStreamStatusUpdate)
- [会議登録者を追加](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantCreate)
- [ミーティングの投票を削除します](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingPollDelete)
- [ミーティングの投票を更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingPollUpdate)
- [会議アンケートの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingSurveyDelete)
- [会議登録者を削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingregistrantdelete)
- [ライブミーティングメッセージの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deleteMeetingChatMessageById)
- [会員登録に関する質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantQuestionUpdate)
- [会議の投票を作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingPollCreate)
- [バッチの投票作成を実行](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/createBatchPolls)
- [バッチ登録の実行](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/addBatchRegistrants)
- [会議の作成](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingCreate)
- [ミーティングアプリの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingAppDelete)
- [ミーティングを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingUpdate)
- [ミーティングの招待状リンクを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingInviteLinksCreate)
- [ライブストリームを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingLiveStreamUpdate)
- [会議アンケートの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingSurveyUpdate)
- [ミーティングのステータスを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingStatus)
- [ミーティングを削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingDelete)
- [既存のミーティングからミーティングテンプレートを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingTemplateCreate)
- [入出力制御を使用する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/inMeetingControl)
- [参加者のリアルタイムメディアストリーム(RTMS)アプリステータスを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRTMSStatusUpdate)
- [ライブミーティングメッセージを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/updateMeetingChatMessageById)

### 会議:write:admin

すべてのユーザーミーティングを表示および管理

**関連するAPI**

- [ライブストリームを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingLiveStreamUpdate)
- [バッチ登録の実行](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/addBatchRegistrants)
- [既存のミーティングからミーティングテンプレートを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingTemplateCreate)
- [ミーティングアプリの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingAppDelete)
- [ミーティングの招待状リンクを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingInviteLinksCreate)
- [会議アンケートの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingSurveyUpdate)
- [ミーティングのステータスを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingStatus)
- [ライブミーティングメッセージの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deleteMeetingChatMessageById)
- [ライブミーティングメッセージを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/updateMeetingChatMessageById)
- [入出力制御を使用する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/inMeetingControl)
- [参加者のリアルタイムメディアストリーム(RTMS)アプリステータスを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRTMSStatusUpdate)
- [ミーティングを削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingDelete)
- [会議の投票を作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingPollCreate)
- [会議アンケートの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingSurveyDelete)
- [ミーティングアプリを追加する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingAppAdd)
- [ライブストリームステータスの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingLiveStreamStatusUpdate)
- [会議登録者を追加](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantCreate)
- [会議登録者を削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingregistrantdelete)
- [ミーティングの投票を削除します](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingPollDelete)
- [バッチの投票作成を実行](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/createBatchPolls)
- [会議の作成](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingCreate)
- [ミーティングを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingUpdate)
- [Registrantのステータスを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantStatus)
- [ミーティングの投票を更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingPollUpdate)
- [会員登録に関する質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantQuestionUpdate)

### 会議:write:admin: sip_dialing

パスコードでCRCダイヤル文字列を取得する

**関連するAPI**

- [パスコードでSIP URIに会う](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getSipDialingWithPasscode)

### 会議:書き込み: sip_dialing

パスコードでCRCダイヤル文字列を取得する

**関連するAPI**

- [パスコードでSIP URIに会う](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getSipDialingWithPasscode)

### meeting_summary :マスター

サブアカウントのユーザーミーティングの要約を表示および管理

**関連するAPI**

- [ミーティングやウェビナーの要約を取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/Getameetingsummary)
- [口座の会議やウェビナーの要約をリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/Listmeetingsummaries)
- [ミーティングやウェビナーの要約を削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/Deletemeetingorwebinarsummary)

### meeting_summary :read(未読)

ミーティングの要約を表示

**関連するAPI**

- [ミーティングやウェビナーの要約を取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/Getameetingsummary)

### meeting_summary :read:admin(未読)

すべてのユーザーミーティングの要約を表示

**関連するAPI**

- [口座の会議やウェビナーの要約をリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/Listmeetingsummaries)
- [ミーティングやウェビナーの要約を取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/Getameetingsummary)

### meeting_token :read:admin: live_streaming

ライブストリーミングミーティングトークン情報を見る

**関連するAPI**

- [ライブストリーミングのためのミーティングの参加トークンを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingLiveStreamingJoinToken)

### meeting_token :read:admin: local_archiving

ローカルアーカイブミーティングトークン情報を見る

**関連するAPI**

- [地域のアーカイブトークンを収集](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingLocalArchivingArchiveToken)

### meeting_token :read:admin: local_recording

このスコープは、アプリがアカウントのユーザーのローカル録画ミーティングトークン情報を表示できるようにします。

**関連するAPI**

- [ローカル録画のためのミーティングの参加トークンを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingLocalRecordingJoinToken)

### meeting_token :read: live_streaming

ライブストリーミングミーティングトークン情報を見る

**関連するAPI**

- [ライブストリーミングのためのミーティングの参加トークンを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingLiveStreamingJoinToken)

### meeting_token :read: local_recording

このスコープは、アプリがユーザーのローカル録画ミーティングトークン情報を表示できるようにします。

**関連するAPI**

- [ローカル録画のためのミーティングの参加トークンを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingLocalRecordingJoinToken)

## NumberManagement

### number_management_numbers :read:admin(未読)

「ナンバーマネジメント」の全ての電話番号の詳細をご覧いただけます。

### number_management_numbers :read:master(マスター)

「数値管理」でサブアカウントの電話番号の詳細を表示および管理します。

### number_management_numbers :write:admin の

「ナンバーマネジメント」で電話番号の詳細情報を管理する。

### number_management_numbers :write:master の

サブアカウントの電話番号を「番号管理」で管理します。

## PAC

### pac:マスター

**関連するAPI**

- [ユーザーの PAC アカウントを一覧表示](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/userPACs)

### pac:read の

音声会議情報を見る

**関連するAPI**

- [ユーザーの PAC アカウントを一覧表示](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/userPACs)

### pac:read:adminの

すべてのユーザーのオーディオ会議情報を表示

**関連するAPI**

- [ユーザーの PAC アカウントを一覧表示](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/userPACs)

## 電話

### 電話:マスター

すべてのサブアカウントのZoom電話情報を表示および管理

**関連するAPI**

- [拡張のインバウンドブロックルールを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/DeleteExtensiontLevelInboundBlockRules)
- [ディレクトリからユーザーを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/DeleteUsersFromDirectory)
- [デバイスの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getADevice)
- [監視グループをアカウントにリストする](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listMonitoringGroup)
- [ファクシファイバファイルアップロード](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UploadFaxFiles)
- [ユーザーのプロファイルを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateUserProfile)
- [会員を退会](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/unassignMemberFromCallQueue)
- [オーディオアイテムの追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/AddAudioItem)
- [ユーザーのポリシーを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateUserPolicy)
- [ZoomルームをZoom電話に追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addZoomRoom)
- [ユーザレベルのアウトバウンドコール例外ルールを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UpdateUserOutboundCallingExceptionRule)
- [緊急アドレスの更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateEmergencyAddress)
- [コールログの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getCallLogDetails)
- [SLGポリシーの設定を更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateSLGPolicySubSetting)
- [リストコールログ](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listCallLogsMetrics)
- [オート受付を自動で受け取る](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getAutoReceptionistDetail)
- [ブロックされたリストを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteABlockedList)
- [リスト自動受付](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listAutoReceptionists)
- [ユーザに電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/assignPhoneNumber)
- [電話録音の成績証明書をダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/phoneDownloadRecordingTranscript)
- [コールキューにポリシーサブセットを追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addCQPolicySubSetting)
- [口座レベルのアウトバウンドの国や地域を更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UpdateAccountOutboundCallingCountriesOrRegions)
- [クライアントコードをコール履歴に追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addClientCodeToCallHistory)
- [一般的なエリアに電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/assignPhoneNumbersToCommonArea)
- [一般的なエリアからコールプランを割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/unassignCallingPlansFromCommonArea)
- [ブロックされたリストの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getABlockedList)
- [プライベートディレクトリからメンバーを削除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/removeAMemberFromAPrivateDirectory)
- [ユーザーのカスタマイズされたアウトバウンドコール ID のための電話番号を追加します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addUserOutboundCallerNumbers)
- [コールキューを削除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteACallQueue)
- [IP電話のリアルタイムの場所を一覧表示](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listPhoneRealtimelocation)
- [共有行グループを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteASharedLineGroup)
- [コールキューを作成する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/createCallQueue)
- [SMSキャンペーンに割り当てられた電話番号の一覧表示](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getNumberCampaignOptStatus)
- [グループコールピックアップ情報を更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateGCP)
- [役割にメンバーを追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/AddRoleMembers)
- [一般的なエリア設定を入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getCommonAreaSettings)
- [ユーザーの通話履歴を同期](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/syncUserCallHistory)
- [テンプレートの設定](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listSettingTemplates)
- [QoS を呼び出しる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getCallQoS)
- [リスト カスタマイズされたアウトバウンドの呼び出し者 ID の電話番号](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listSiteCustomizeOutboundCallerNumbers)
- [カスタマイズしたアウトバウンドコール ID のユーザー番号をリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listUserCustomizeOutboundCallerNumbers)
- [コールログからユーザボイスメールの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getVoicemailDetailsByCallIdOrCallLogId)
- [グループポリシーの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetGroupPolicyDetails)
- [オーディオ項目の削除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/DeleteAudioItem)
- [ユーザレベルのアウトバウンドの呼び出し国と地域を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetUserOutboundCallingCountriesAndRegions)
- [アラート設定を更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UpdateAnAlertSetting)
- [デバイスを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteADevice)
- [ブロックされたリストを作成する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addAnumberToBlockedList)
- [実体をデバイスに割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addExtensionsToADevice)
- [記録ステータスの更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UpdateRecordingStatus)
- [ユーザーの共有アクセス設定を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateUserSetting)
- [ZPアカウントからZoomルームを削除します](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/RemoveZoomRoom)
- [アカウントのコールログを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/accountCallLogs)
- [アカウントのインバウンドブロックされた統計を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/DeleteAccountLevelInboundBlockedStatistics)
- [FAX利用料金のレポートを入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/Getfaxchargesusagereport)
- [携帯電話のユーザーをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listPhoneUsers)
- [ボイスメールの読み取りステータスを更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateVoicemailReadStatus)
- [共有行グループポリシーを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateSharedLineGroupPolicy)
- [暫定テンプレートを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateProvisionTemplate)
- [一般的なエリアレベルのアウトバウンド呼び出し例外ルールを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteCommonAreaOutboundCallingExceptionRule)
- [ディレクトリバックアップルーティングルールを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteRoutingRule)
- [呼び出しキューに番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/assignPhoneToCallQueue)
- [リストの呼び出しキュー](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listCallQueues)
- [サイト設定を追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addSiteSetting)
- [設定テンプレートを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addSettingTemplate)
- [緊急アドレスの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getEmergencyAddress)
- [オーディオ項目をリストする](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/ListAudioItems)
- [オーディオアイテムを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UpdateAudioItem)
- [コールキューの録音を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getCallQueueRecordings)
- [ZoomルームをZoomなしの客室をリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listUnassignedZoomRooms)
- [ピアリングの電話番号を追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addPeeringPhoneNumbers)
- [テンプレートを共通領域に適用](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/ApplyTemplatetoCommonAreas)
- [電話アカウントの設定を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updatePhoneSettings)
- [共通領域の活性化コードを生成](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/Generateactivationcodesforcommonareas)
- [共有行グループを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateASharedLineGroup)
- [緊急の場所の削除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteLocation)
- [拡張のインバウンドブロックルールをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/ListExtensionLevelInboundBlockRules)
- [Zoomルームからコールプランを削除します](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/unassignCallingPlanFromRoom)
- [電話アカウント設定を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/phoneSetting)
- [プラン情報](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listPhonePlans)
- [コールピックアップグループからメンバーを削除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/removeGCPMembers)
- [一般的なエリアレベルアウトバウンドコール例外ルールを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UpdateCommonAreaOutboundCallingExceptionRule)
- [電話番号を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getPhoneNumberDetails)
- [BYOCの電話番号を追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addBYOCNumber)
- [口座開設方針](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateAccountPolicy)
- [フィールドの自動削除を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UpdateAutoDeleteField)
- [名産緊急サービス利用者リスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listUserNomadicEmergencyServices)
- [アラート設定の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetAlertSettingDetails)
- [モニタリンググループにメンバーを追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addMembers)
- [外部の連絡先を追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addExternalContact)
- [ユーザーの呼び出しログを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteCallLog)
- [すべての電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/unassignAllPhoneNumsAutoReceptionist)
- [ZoomルームをZoom電話ライセンスで取得](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getZoomRoom)
- [サイトレベルのアウトバウンドコール例外ルールを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteSiteOutboundCallingExceptionRule)
- [共有行グループのリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listSharedLineGroups)
- [緊急アドレスの削除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteEmergencyAddress)
- [リストの活発化コード](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listActivationCodes)
- [バッチは緊急サービスの場所を加えます](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/batchAddLocations)
- [リストの電話番号](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listCRPhoneNumbers)
- [郵送・FAX](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/SendEFax)
- [緊急アドレスをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listEmergencyAddresses)
- [ファームウェア更新ルールをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/ListFirmwareRules)
- [通話録音を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getPhoneRecordings)
- [電話番号の更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updatePhoneNumberDetails)
- [ユーザーのレベルアウトバウンドコール国や地域を更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UpdateUserOutboundCallingCountriesOrRegions)
- [デバイスを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateADevice)
- [共有行グループからメンバーを割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteAMemberSLG)
- [自動受付方針を更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateAutoReceptionistPolicy)
- [ユーザーのコールログを同期](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/syncUserCallLogs)
- [緊急アドレスを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addEmergencyAddress)
- [共有行グループにポリシー設定を追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addSLGPolicySubSetting)
- [口座ポリシーの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetAccountPolicyDetails)
- [共通エリアをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listCommonAreas)
- [外部の連絡先を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteAExternalContact)
- [ポート番号のリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listPortedNumbers)
- [共有行グループからメンバーを割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteMembersOfSLG)
- [暫定テンプレートを入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetProvisionTemplate)
- [ユーザーの録画を取得します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/phoneUserRecordings)
- [監視グループを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteMonitoringGroup)
- [電話の役割を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UpdatePhoneRole)
- [一般的な領域を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteCommonArea)
- [セッションIDでSMSを同期](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/smsSessionSync)
- [一般的な領域レベルアウトバウンド呼び出し例外ルールを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/AddCommonAreaOutboundCallingExceptionRule)
- [モニタリンググループのメンバーをゲット](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listMembers)
- [コールログからコールの詳細を取得](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getCallLogMetricsDetails)
- [呼び出しキューにメンバーを追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addMembersToCallQueue)
- [リストブロックされたリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listBlockedList)
- [追跡された場所のリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listTrackedLocations)
- [一般的な領域ピンコードの更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UpdateCommonAreaPinCode)
- [電話サイトの設定を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getSiteSettingForType)
- [口座のカスタマイズアウトバウンドコール ID に電話番号を追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addOutboundCallerNumbers)
- [BYOC SIPトランク](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listBYOCSIPTrunk)
- [SMSセッションの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/smsSessionDetails)
- [コールキューの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getACallQueue)
- [ディレクトリにユーザーをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/ListUsersFromDirectory)
- [デスク電話を再起動](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/rebootPhoneDevice)
- [SMSキャンペーンに割り当てられた電話番号のオプトステータスを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateNumberCampaignOptStatus)
- [IDで監視グループを取得](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getMonitoringGroupById)
- [ユーザーのSMSセッションを入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/userSmsSession)
- [SMS/MMS の料金使用レポートを入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetSMSChargesUsageReport)
- [バッチ更新装置ライン キーの位置](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/batchUpdateDeviceLineKeySetting)
- [ユーザーの共有アクセス設定を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteUserSetting)
- [デバイスからエンティティティティを割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteExtensionFromADevice)
- [電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/assignPhoneNumbersAutoReceptionist)
- [緊急サービスの場所の更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateLocation)
- [SMSキャンペーンに電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/assignCampaignPhoneNumbers)
- [アカウントのインバウンドブロックされた統計情報のリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/ListAccountLevelInboundBlockedStatistics)
- [共通エリアの更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateCommonArea)
- [携帯電話のボイスメールをダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/phoneDownloadVoicemailFile)
- [ファームウェア更新ルールを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/DeleteFirmwareUpdateRule)
- [口座のSMSセッションを入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/accountSmsSession)
- [ファクシミリファイルのダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/Downloadfaxfile)
- [ディレクトリバックアップルーティングルールの追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addRoutingRule)
- [ユーザーのプロファイル設定を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/phoneUserSettings)
- [ポート番号の詳細情報を入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getPortedNumbersDetails)
- [電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/unAssignPhoneNumCallQueue)
- [コール録音を削除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteCallRecording)
- [ボイスメールをアカウントで取得](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/accountVoiceMails)
- [デバイスを追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addPhoneDevice)
- [ユーザーのリアルタイムの場所を一覧表示](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listUserRealtimeLocation)
- [テキストツースピーチ変換用のオーディオ項目を追加します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/AddAnAudio)
- [電話番号をアクティブに](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/activeCRPhoneNumbers)
- [ユーザーの共有アクセス設定を追加します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addUserSetting)
- [ピアリングの電話番号を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updatePeeringPhoneNumbers)
- [共有行グループにメンバーを追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addMembersToSharedLineGroup)
- [エクステンションのFAXログを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/Getuser'sfaxlogs)
- [グループポリシーの更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateGroupPolicy)
- [運用ログレポートを入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getPSOperationLogs)
- [携帯電話のサイトをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listPhoneSites)
- [共通領域からの電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/unassignPhoneNumbersFromCommonArea)
- [クライアントコードをコールログに追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addClientCodeToCallLog)
- [ディレクトリバックアップルーティングルールを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getRoutingRule)
- [コール処理の設定を追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addCallHandling)
- [携帯電話のロールをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/ListPhoneRoles)
- [請求アカウントの一覧](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listBillingAccount)
- [口座レベルのアウトバウンドの国や地域を把握](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetAccountOutboundCallingCountriesAndRegions)
- [アカウントレベルのアウトバウンドコール例外ルールを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteAccountOutboundCallingExceptionRule)
- [口座のカスタマイズアウトバウンドコール ID の電話番号を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteOutboundCallerNumbers)
- [電話ロールを削除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/DeletePhoneRole)
- [SMSメッセージの投稿](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/postSmsMessage)
- [ボイスメールの削除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteVoicemail)
- [バッチはユーザーを追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/batchAddUsers)
- [ラインキーの位置と設定情報の取得](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listLineKeySetting)
- [デスクホンを同期](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/syncPhoneDevice)
- [自動受付をアップデート](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateAutoReceptionist)
- [ユーザーの呼び出しプランを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateCallingPlan)
- [リストアカウントレベルアウトバウンドコール例外ルール](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listAccountOutboundCallingExceptionRule)
- [役割情報の取得](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getRoleInformation)
- [携帯電話のサイトの詳細を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateSiteDetails)
- [緊急サービスの場所をリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listLocations)
- [口座のカスタマイズアウトバウンドコールアID電話番号をリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listCustomizeOutboundCallerNumbers)
- [グループコールピックアップオブジェクトを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteGCP)
- [ボイスメールの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getVoicemailDetails)
- [緊急サービスの場所の細部を得て下さい](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getLocation)
- [緊急サービスの場所を追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addLocation)
- [更新の自動受信者 IVR](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateAutoReceptionistIVR)
- [ユーザーのプロファイル設定を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateUserSettings)
- [オート受付担当者 IVR](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getAutoReceptionistIVR)
- [リストサイトレベルのアウトバウンド呼び出し例外ルール](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listSiteOutboundCallingExceptionRule)
- [設定テンプレートを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateSettingTemplate)
- [グループ電話の設定](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getGroupPhoneSettings)
- [会員をプライベートディレクトリに追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addMembersToAPrivateDirectory)
- [リストアップ可能なファームウェア](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/ListFirmwares)
- [グループコールピックアップオブジェクトを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addGCP)
- [電話録音をダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/phoneDownloadRecordingFile)
- [地域と地域を発信するサイトレベルのアウトバウンド](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetSiteOutboundCallingCountriesAndRegions)
- [すべての拡張子をブロックするように電話番号をマークする](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/MarkPhoneNumberAsBlockedForAllExtensions)
- [コール処理の設定を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteCallHandling)
- [共通エリアレベルアウトバウンド呼び出し例外ルールをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listCommonAreaOutboundCallingExceptionRule)
- [ラインキーの設定を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/DeleteLineKey)
- [SMS の承諾に割り当てられた電話番号の可否をリストアップ](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getNumberConsentOptStatus)
- [モニタリンググループを作成する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/createMonitoringGroup)
- [監視グループからすべてのモニターまたは監視されたメンバーを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/removeMembers)
- [テンプレートの詳細の設定](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getSettingTemplate)
- [外部のオート受付を解除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteAutoReceptionist)
- [コールハンドリングの設定を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateCallHandling)
- [電話サイトを作成する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/createPhoneSite)
- [一般的なエリアレベルの発信国や地域を更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UpdateCommonAreaOutboundCallingCountriesOrRegions)
- [ユーザAIコールの概要詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getUserAICallSummary)
- [一般的なエリアの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getACommonArea)
- [リストディレクトリバックアップルーティングルール](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listRoutingRule)
- [サイトの設定を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateSiteSetting)
- [サイトの設定を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteSiteSetting)
- [不割り当ての電話番号を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteUnassignedPhoneNumbers)
- [携帯電話のサイトを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deletePhoneSite)
- [口座のZoom電話の設定をリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listZoomPhoneAccountSettings)
- [郵便番号の詳細は](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetFaxLogDetails)
- [共有行グループポリシーを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getSharedLineGroupPolicy)
- [カスタマイズされたアウトバウンド コール  ID の電話番号を追加します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addSiteOutboundCallerNumbers)
- [ユーザーのプロファイルを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/phoneUser)
- [IDでコールピックアップグループを取得](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetGCP)
- [コールキューメンバーをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listCallQueueMembers)
- [リストコールピックアップグループメンバー](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listGCPMembers)
- [電話の役割を重複](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/DuplicatePhoneRole)
- [ブロックされたリストを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateBlockedList)
- [役割の一覧メンバー](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/ListRoleMembers)
- [リストグループコールピックアップオブジェクト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listGCP)
- [暫定テンプレートを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addProvisionTemplate)
- [ポリシーのサブセットを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updatePolicy)
- [リストキャリアのピアリング電話番号。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listCarrierPeeringPhoneNumbers)
- [呼び出しプランをユーザに割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/assignCallingPlan)
- [ユーザーのカスタマイズされたアウトバウンドの発信者 ID の電話番号を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteUserOutboundCallerNumbers)
- [ユーザーの通話履歴を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteUserCallHistory)
- [SMSキャンペーンをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listAccountSMSCampaigns)
- [一般的なエリアの設定を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteCommonAreaSetting)
- [コールピックアップグループにメンバーを追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addGCPMembers)
- [リストデバイス](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listPhoneDevices)
- [モニタリンググループの更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateMonitoringGroup)
- [プライベートディレクトリの登録](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listPrivateDirectoryMembers)
- [注文を降下するユーザーのSMSセッションをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetSmsSessions)
- [Zoomルームから電話番号を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UnassignPhoneNumberFromZoomRoom)
- [リスト共有ライン外観](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listSharedLineAppearances)
- [ユーザをディレクトリに追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/AddUsersToDirectory)
- [カスタマイズされたアウトバウンドの発信者 ID の電話番号を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteSiteOutboundCallerNumbers)
- [電話番号の削除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteCRPhoneNumber)
- [アカウントのインバウンドブロックルールを追加します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/AddAccountLevelInboundBlockRules)
- [共通エリアの設定を追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/AddCommonAreaSetting)
- [監視グループからメンバーを削除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/removeMember)
- [アカウントのインバウンドブロックルールを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/DeleteAccountLevelInboundBlockRules)
- [アラート設定を paging クエリでリストする](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/ListAlertSettingsWithPagingQuery)
- [外部連絡先の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getAExternalContact)
- [アカウントのインバウンドブロックルールを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UpdateAccountLevelInboundBlockRule)
- [Zoomルームに電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/assignPhoneNumberToZoomRoom)
- [過去のコールメトリックをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listPastCallMetrics)
- [スマートフォンリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/ListSmartphones)
- [外部の連絡先の更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateExternalContact)
- [共通領域を追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addCommonArea)
- [共有行グループを作成する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/createASharedLineGroup)
- [オーディオアイテムを入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetAudioItem)
- [アカウントのインバウンドブロックルールをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/ListAccountLevelInboundBlockRules)
- [アラート設定を追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/AddAnAlertSetting)
- [ユーザレベルのアウトバウンド呼び出し例外ルールを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteUserOutboundCallingExceptionRule)
- [更新サイトレベルアウトバウンドコール例外ルール](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UpdateSiteOutboundCallingExceptionRule)
- [ピアリングの電話番号を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deletePeeringPhoneNumbers)
- [アカウントレベルアウトバウンドコール例外ルールを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/AddAccountOutboundCallingExceptionRule)
- [役割のメンバーを削除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/DelRoleMembers)
- [コールキューのポリシーサブセットを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateCQPolicySubSetting)
- [共通エリアの設定を更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UpdateCommonAreaSetting)
- [ユーザーの電話番号のオプトステータスをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getUserNumberCampaignOptStatus)
- [ZoomルームをZoom Phoneライセンスで更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateZoomRoom)
- [複数のユーザーのプロパティを一括で更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateUsersPropertiesInBatch)
- [プライベートディレクトリメンバーを更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateAPrivateDirectoryMember)
- [サイトのディレクトリにユーザーを追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/AddUsersToDirectoryBySite)
- [電話番号を作成する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/createCRPhoneNumbers)
- [ディレクトリバックアップルーティングルールの更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateRoutingRule)
- [リストSIPグループ](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listSipGroups)
- [位置共有のユーザー権限をリスト](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listUserLocationSharingPermission)
- [デバイスラインキー情報を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listDeviceLineKeySetting)
- [更新アカウントレベルアウトバウンドコール例外ルール](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UpdateAccountOutboundCallingExceptionRule)
- [サイトの不割り当ての電話番号を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateSiteForUnassignedPhoneNumbers)
- [ピアリングの電話番号をリストする](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listPeeringPhoneNumbers)
- [コールチャージ利用レポートを入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetCallChargesUsageReport)
- [ファームウェアアップデートルールを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/AddFirmwareRule)
- [地域別発信国や地域をアップデート](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UpdateSiteOutboundCallingCountriesOrRegions)
- [ユーザーポリシーの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetUserPolicyDetails)
- [リストコールプラン](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listCallingPlans)
- [拡張のインバウンドブロックルールを追加します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/AddExtensiontLevelInboundBlockRules)
- [ファームウェア更新ルール情報を入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetFirmwareRuleDetail)
- [バッチ更新ラインのキー位置と設定情報](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/BatchUpdateLineKeySetting)
- [会員全員を退会](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/unassignAllMembers)
- [ユーザーのコールログを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/phoneUserCallLogs)
- [デバイスのプロビジョニングテンプレートを更新](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updateProvisionTemplateToDevice)
- [口座のFAXログを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetAccount'sFaxLogs)
- [アラート設定の削除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/DeleteAnAlertSetting)
- [ユーザの呼び出し計画をUnassign](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/unassignCallingPlan)
- [メッセージを ID で SMS をゲット](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/smsByMessageId)
- [ポリシーのサブセットを削除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/DeletePolicy)
- [通話IDで録音](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getPhoneRecordingsByCallIdOrCallLogId)
- [リスト検出可能な個人の位置のユーザー](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listUserDetectablePersonalLocation)
- [ZoomルームのZoomルームをZoom電話ライセンスで表示](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listZoomRooms)
- [コールプランを共通のエリアに割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/assignCallingPlansToCommonArea)
- [一般的なエリアレベルアウトバウンドの国や地域を把握](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetCommonAreaOutboundCallingCountriesAndRegions)
- [リストのデフォルト緊急アドレス ユーザー](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listUserDefaultEmergencyAddress)
- [リストのプロビネーションテンプレート](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listAccountProvisionTemplate)
- [外部連絡先を一覧表示](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listExternalContacts)
- [SMSキャンペーンを入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetSMSCampaign)
- [SLG ポリシーの設定を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/removeSLGPolicySubSetting)
- [自動受付を自動追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addAutoReceptionist)
- [ディレクトリにサイトからユーザーをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/ListUsersFromDirectoryBySite)
- [共有行グループを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getASharedLineGroup)
- [電話サイトの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getASite)
- [CQポリシーの設定を削除します](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/removeCQPolicySubSetting)
- [Zoomルームにコールプランを割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/assignCallingPlanToRoom)
- [コール処理の設定を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getCallHandling)
- [ポリシーのサブセットを追加](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/AddPolicy)
- [請求アカウントの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/GetABillingAccount)
- [サイトのディレクトリからユーザーを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/DeleteUsersFromDirectoryBySite)
- [ユーザレベルのアウトバウンド呼び出し例外ルールをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listUserOutboundCallingExceptionRule)
- [サイトレベルのアウトバウンドコール例外ルールを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/AddSiteOutboundCallingExceptionRule)
- [ユーザーのボイスメールを入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/phoneUserVoiceMails)
- [ファームウェア更新ルール](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/UpdateFirmwareRule)
- [暫定テンプレートの削除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteProvisionTemplate)
- [オート受付ポリシーを自動取得](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getAutoReceptionistsPolicy)
- [ユーザーレベルアウトバウンドコール例外ルールを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/AddUserOutboundCallingExceptionRule)

### 電話: 読みます

お使いの携帯電話情報を見る

**関連するAPI**

- [ユーザーの電話番号のオプトステータスをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getUserNumberCampaignOptStatus)
- [ファクシミリファイルのダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/Downloadfaxfile)
- [電話録音の成績証明書をダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneDownloadRecordingTranscript)
- [コール要素の取得](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getCallElement)
- [ユーザーのプロファイル設定を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneUserSettings)
- [ユーザーのコールログを同期](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/syncUserCallLogs)
- [注文を降下するユーザーのSMSセッションをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetSmsSessions)
- [拡張のインバウンドブロックルールをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/ListExtensionLevelInboundBlockRules)
- [電話録音をダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneDownloadRecordingFile)
- [ユーザーの録画を取得します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneUserRecordings)
- [デバイスラインキー情報を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listDeviceLineKeySetting)
- [ユーザーの通話履歴を同期](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/syncUserCallHistory)
- [ユーザーのボイスメールを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneUserVoiceMails)
- [ユーザAIコールの概要詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getUserAICallSummary)
- [エクステンションのFAXログを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/Getuser'sfaxlogs)
- [通話履歴の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getCallHistoryDetail)
- [カスタマイズしたアウトバウンドコール ID のユーザー番号をリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listUserCustomizeOutboundCallerNumbers)
- [コールログからユーザボイスメールの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getVoicemailDetailsByCallIdOrCallLogId)
- [オーディオ項目をリストする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/ListAudioItems)
- [ユーザーのコールログを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneUserCallLogs)
- [セッションIDでSMSを同期](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/smsSessionSync)
- [SMSセッションの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/smsSessionDetails)
- [ボイスメールの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getVoicemailDetails)
- [ユーザーのプロファイルを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneUser)
- [コールログの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getCallLogDetails)
- [ラインキーの位置と設定情報の取得](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listLineKeySetting)
- [オーディオアイテムを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetAudioItem)
- [ユーザーのSMSセッションを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/userSmsSession)
- [メッセージを ID で SMS をゲット](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/smsByMessageId)
- [携帯電話のボイスメールをダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneDownloadVoicemailFile)

### 電話: 読みます: admin

ユーザーの電話情報をすべて表示

**関連するAPI**

- [ディレクトリバックアップルーティングルールを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getRoutingRule)
- [緊急アドレスをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listEmergencyAddresses)
- [通話履歴の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getCallHistoryDetail)
- [電話番号を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getPhoneNumberDetails)
- [暫定テンプレートを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetProvisionTemplate)
- [コールチャージ利用レポートを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetCallChargesUsageReport)
- [注文を降下するユーザーのSMSセッションをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetSmsSessions)
- [オーディオアイテムを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetAudioItem)
- [アラート設定を paging クエリでリストする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/ListAlertSettingsWithPagingQuery)
- [リストの電話番号](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listCRPhoneNumbers)
- [アカウントのインバウンドブロックルールをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/ListAccountLevelInboundBlockRules)
- [携帯電話のロールターゲットをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/ListPhoneRoleTargets)
- [ポート番号のリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listPortedNumbers)
- [外部連絡先の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getAExternalContact)
- [ファームウェア更新ルールをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/ListFirmwareRules)
- [リストのデフォルト緊急アドレス ユーザー](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listUserDefaultEmergencyAddress)
- [デバイスラインキー情報を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listDeviceLineKeySetting)
- [メッセージを ID で SMS をゲット](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/smsByMessageId)
- [共通エリアをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listCommonAreas)
- [ユーザーのSMSセッションを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/userSmsSession)
- [緊急アドレスの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getEmergencyAddress)
- [BYOC SIPトランク](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listBYOCSIPTrunk)
- [通話録音を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getPhoneRecordings)
- [位置共有のユーザー権限をリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listUserLocationSharingPermission)
- [過去のコールメトリックをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listPastCallMetrics)
- [口座ポリシーの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetAccountPolicyDetails)
- [共有行グループポリシーを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getSharedLineGroupPolicy)
- [ユーザーのコールログを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneUserCallLogs)
- [ZoomルームをZoom電話ライセンスで取得](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getZoomRoom)
- [共有行グループのリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listSharedLineGroups)
- [ユーザーの電話番号のオプトステータスをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getUserNumberCampaignOptStatus)
- [ユーザーのコールログを同期](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/syncUserCallLogs)
- [リストコールプラン](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listCallingPlans)
- [リストブロックされたリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listBlockedList)
- [コールログからコールの詳細を取得](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getCallLogMetricsDetails)
- [ファームウェア更新ルール情報を入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetFirmwareRuleDetail)
- [モニタリンググループのメンバーをゲット](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listMembers)
- [ディレクトリにユーザーをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/ListUsersFromDirectory)
- [ピアリングの電話番号をリストする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listPeeringPhoneNumbers)
- [SMS/MMS の料金使用レポートを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetSMSChargesUsageReport)
- [ユーザーの録画を取得します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneUserRecordings)
- [リスト検出可能な個人の位置のユーザー](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listUserDetectablePersonalLocation)
- [口座のFAXログを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetAccount'sFaxLogs)
- [ポート番号の詳細情報を入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getPortedNumbersDetails)
- [一般的なエリア設定を入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getCommonAreaSettings)
- [リストSIPグループ](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listSipGroups)
- [通話IDで録音](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getPhoneRecordingsByCallIdOrCallLogId)
- [SMSセッションの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/smsSessionDetails)
- [コールキューの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getACallQueue)
- [電話録音の成績証明書をダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneDownloadRecordingTranscript)
- [SMSキャンペーンを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetSMSCampaign)
- [追跡された場所のリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listTrackedLocations)
- [リストのプロビネーションテンプレート](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listAccountProvisionTemplate)
- [一般的なエリアレベルアウトバウンドの国や地域を把握](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetCommonAreaOutboundCallingCountriesAndRegions)
- [ZoomルームのZoomルームをZoom電話ライセンスで表示](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listZoomRooms)
- [アカウントのインバウンドブロックされた統計情報のリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/ListAccountLevelInboundBlockedStatistics)
- [外部連絡先を一覧表示](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listExternalContacts)
- [ユーザーのボイスメールを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneUserVoiceMails)
- [コール履歴の取得](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getCallPath)
- [携帯電話のボイスメールをダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneDownloadVoicemailFile)
- [口座のカスタマイズアウトバウンドコールアID電話番号をリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listCustomizeOutboundCallerNumbers)
- [ボイスメールをアカウントで取得](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/accountVoiceMails)
- [コール処理の設定を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getCallHandling)
- [ユーザーのリアルタイムの場所を一覧表示](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listUserRealtimeLocation)
- [IDで監視グループを取得](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getMonitoringGroupById)
- [口座のSMSセッションを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/accountSmsSession)
- [ユーザレベルのアウトバウンド呼び出し例外ルールをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listUserOutboundCallingExceptionRule)
- [オート受付ポリシーを自動取得](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getAutoReceptionistsPolicy)
- [請求アカウントの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetABillingAccount)
- [ファクシミリファイルのダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/Downloadfaxfile)
- [携帯電話のサイトをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listPhoneSites)
- [ディレクトリにサイトからユーザーをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/ListUsersFromDirectoryBySite)
- [共有行グループを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getASharedLineGroup)
- [ユーザーのプロファイル設定を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneUserSettings)
- [電話サイトの設定を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getSiteSettingForType)
- [運用ログレポートを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getPSOperationLogs)
- [エクステンションのFAXログを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/Getuser'sfaxlogs)
- [役割情報の取得](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getRoleInformation)
- [ボイスメールの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getVoicemailDetails)
- [テンプレートの設定](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listSettingTemplates)
- [オート受付を自動で受け取る](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getAutoReceptionistDetail)
- [QoS を呼び出しる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getCallQoS)
- [SMSキャンペーンに割り当てられた電話番号の一覧表示](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getNumberCampaignOptStatus)
- [緊急サービスの場所をリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listLocations)
- [ラインキーの位置と設定情報の取得](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listLineKeySetting)
- [リストアップ可能なファームウェア](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/ListFirmwares)
- [コールログの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getCallLogDetails)
- [リストアカウントレベルアウトバウンドコール例外ルール](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listAccountOutboundCallingExceptionRule)
- [IP電話のリアルタイムの場所を一覧表示](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listPhoneRealtimelocation)
- [ブロックされたリストの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getABlockedList)
- [リストコールログ](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listCallLogsMetrics)
- [コール要素の取得](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getCallElement)
- [グループ電話の設定](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getGroupPhoneSettings)
- [リスト自動受付](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listAutoReceptionists)
- [電話サイトの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getASite)
- [拡張のインバウンドブロックルールをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/ListExtensionLevelInboundBlockRules)
- [監視グループをアカウントにリストする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listMonitoringGroup)
- [携帯電話のロールをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/ListPhoneRoles)
- [グループポリシーの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetGroupPolicyDetails)
- [リストコールピックアップグループメンバー](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listGCPMembers)
- [共通エリアレベルアウトバウンド呼び出し例外ルールをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listCommonAreaOutboundCallingExceptionRule)
- [一般的なエリアの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getACommonArea)
- [電話録音をダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneDownloadRecordingFile)
- [地域と地域を発信するサイトレベルのアウトバウンド](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetSiteOutboundCallingCountriesAndRegions)
- [ユーザAIコールの概要詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getUserAICallSummary)
- [オート受付担当者 IVR](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getAutoReceptionistIVR)
- [口座レベルのアウトバウンドの国や地域を把握](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetAccountOutboundCallingCountriesAndRegions)
- [請求アカウントの一覧](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listBillingAccount)
- [口座のコール履歴を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/accountCallHistory)
- [リストサイトレベルのアウトバウンド呼び出し例外ルール](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listSiteOutboundCallingExceptionRule)
- [郵便番号の詳細は](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetFaxLogDetails)
- [カスタマイズしたアウトバウンドコール ID のユーザー番号をリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listUserCustomizeOutboundCallerNumbers)
- [テンプレートの詳細の設定](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getSettingTemplate)
- [デバイスの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getADevice)
- [リスト カスタマイズされたアウトバウンドの呼び出し者 ID の電話番号](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listSiteCustomizeOutboundCallerNumbers)
- [ユーザレベルのアウトバウンドの呼び出し国と地域を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetUserOutboundCallingCountriesAndRegions)
- [コールログからユーザボイスメールの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getVoicemailDetailsByCallIdOrCallLogId)
- [SMS の承諾に割り当てられた電話番号の可否をリストアップ](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getNumberConsentOptStatus)
- [リストディレクトリバックアップルーティングルール](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listRoutingRule)
- [ユーザーポリシーの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetUserPolicyDetails)
- [リストキャリアのピアリング電話番号。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listCarrierPeeringPhoneNumbers)
- [セッションIDでSMSを同期](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/smsSessionSync)
- [役割の一覧メンバー](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/ListRoleMembers)
- [ユーザーの通話履歴を同期](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/syncUserCallHistory)
- [ユーザーの通話履歴を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneUserCallHistory)
- [FAX利用料金のレポートを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/Getfaxchargesusagereport)
- [コールキューメンバーをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listCallQueueMembers)
- [ユーザーのプロファイルを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneUser)
- [プライベートディレクトリの登録](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listPrivateDirectoryMembers)
- [口座のZoom電話の設定をリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listZoomPhoneAccountSettings)
- [オーディオ項目をリストする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/ListAudioItems)
- [コールキュー分析をリストする](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/callqueueanalytics)
- [リストの呼び出しキュー](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listCallQueues)
- [リストグループコールピックアップオブジェクト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listGCP)
- [リスト共有ライン外観](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listSharedLineAppearances)
- [緊急サービスの場所の細部を得て下さい](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getLocation)
- [IDでコールピックアップグループを取得](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetGCP)
- [リストの活発化コード](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listActivationCodes)
- [携帯電話のユーザーをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listPhoneUsers)
- [コールキューの録音を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getCallQueueRecordings)
- [ZoomルームをZoomなしの客室をリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listUnassignedZoomRooms)
- [スマートフォンリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/ListSmartphones)
- [名産緊急サービス利用者リスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listUserNomadicEmergencyServices)
- [電話アカウント設定を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneSetting)
- [リストデバイス](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listPhoneDevices)
- [SMSキャンペーンをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listAccountSMSCampaigns)
- [アカウントのコールログを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/accountCallLogs)
- [プラン情報](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listPhonePlans)
- [アラート設定の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetAlertSettingDetails)

### 電話:書き込み

お使いの携帯電話情報を表示および管理

**関連するAPI**

- [テキストツースピーチ変換用のオーディオ項目を追加します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddAnAudio)
- [ユーザーの呼び出しプランを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateCallingPlan)
- [ユーザの呼び出し計画をUnassign](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/unassignCallingPlan)
- [ラインキーの設定を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/DeleteLineKey)
- [バッチ更新装置ライン キーの位置](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/batchUpdateDeviceLineKeySetting)
- [ボイスメールの読み取りステータスを更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateVoicemailReadStatus)
- [ユーザーの共有アクセス設定を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteUserSetting)
- [オーディオアイテムの追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddAudioItem)
- [ユーザーのカスタマイズされたアウトバウンドコール ID のための電話番号を追加します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addUserOutboundCallerNumbers)
- [ユーザーのカスタマイズされたアウトバウンドの発信者 ID の電話番号を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteUserOutboundCallerNumbers)
- [ユーザーの通話履歴を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteUserCallHistory)
- [記録ステータスの更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateRecordingStatus)
- [ユーザーの呼び出しログを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteCallLog)
- [フィールドの自動削除を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateAutoDeleteField)
- [オーディオ項目の削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/DeleteAudioItem)
- [拡張のインバウンドブロックルールを追加します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddExtensiontLevelInboundBlockRules)
- [郵送・FAX](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/SendEFax)
- [ユーザーの共有アクセス設定を追加します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addUserSetting)
- [SMSメッセージの投稿](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/postSmsMessage)
- [電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UnassignPhoneNumber)
- [コール録音を削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteCallRecording)
- [ユーザーの共有アクセス設定を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateUserSetting)
- [ボイスメールの削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteVoicemail)
- [ユーザーのプロファイル設定を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateUserSettings)
- [ファクシファイバファイルアップロード](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UploadFaxFiles)
- [拡張のインバウンドブロックルールを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/DeleteExtensiontLevelInboundBlockRules)
- [バッチ更新ラインのキー位置と設定情報](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/BatchUpdateLineKeySetting)
- [オーディオアイテムを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateAudioItem)
- [ユーザーのプロファイルを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateUserProfile)
- [呼び出しプランをユーザに割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/assignCallingPlan)
- [ユーザに電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/assignPhoneNumber)

### 電話:write:admin を

すべてのユーザーの電話情報を表示および管理

**関連するAPI**

- [電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UnassignPhoneNumber)
- [共有行グループを作成する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/createASharedLineGroup)
- [郵送・FAX](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/SendEFax)
- [更新サイトレベルアウトバウンドコール例外ルール](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateSiteOutboundCallingExceptionRule)
- [緊急アドレスの削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteEmergencyAddress)
- [バッチは緊急サービスの場所を加えます](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/batchAddLocations)
- [地域別発信国や地域をアップデート](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateSiteOutboundCallingCountriesOrRegions)
- [電話番号の削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteCRPhoneNumber)
- [フィールドの自動削除を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateAutoDeleteField)
- [ユーザーのカスタマイズされたアウトバウンドの発信者 ID の電話番号を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteUserOutboundCallerNumbers)
- [ZoomルームをZoom Phoneライセンスで更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateZoomRoom)
- [監視グループを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteMonitoringGroup)
- [一般的なエリアの設定を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteCommonAreaSetting)
- [共通領域の活性化コードを生成](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/Generateactivationcodesforcommonareas)
- [バッチ更新装置ライン キーの位置](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/batchUpdateDeviceLineKeySetting)
- [アカウントのインバウンドブロックルールを追加します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddAccountLevelInboundBlockRules)
- [デバイスからエンティティティティを割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteExtensionFromADevice)
- [ピアリングの電話番号を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deletePeeringPhoneNumbers)
- [設定テンプレートを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addSettingTemplate)
- [役割のメンバーを削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/DelRoleMembers)
- [ユーザーの共有アクセス設定を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteUserSetting)
- [Zoomルームにコールプランを割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/assignCallingPlanToRoom)
- [バッチ更新ラインのキー位置と設定情報](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/BatchUpdateLineKeySetting)
- [暫定テンプレートを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addProvisionTemplate)
- [デバイスを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteADevice)
- [カスタマイズされたアウトバウンドの発信者 ID の電話番号を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteSiteOutboundCallerNumbers)
- [アラート設定を更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateAnAlertSetting)
- [ポリシーのサブセットを削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/DeletePolicy)
- [電話ロールターゲットを削除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/DeletePhoneRoleTargets)
- [SMSキャンペーンに割り当てられた電話番号のオプトステータスを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateNumberCampaignOptStatus)
- [暫定テンプレートを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateProvisionTemplate)
- [BYOCの電話番号を追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addBYOCNumber)
- [サイトの設定を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateSiteSetting)
- [モニタリンググループにメンバーを追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addMembers)
- [一般的な領域レベルアウトバウンド呼び出し例外ルールを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddCommonAreaOutboundCallingExceptionRule)
- [一般的なエリアレベルの発信国や地域を更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateCommonAreaOutboundCallingCountriesOrRegions)
- [記録ステータスの更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateRecordingStatus)
- [電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/assignPhoneNumbersSLG)
- [コールピックアップグループにメンバーを追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addGCPMembers)
- [監視グループからメンバーを削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/removeMember)
- [オーディオ項目の削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/DeleteAudioItem)
- [呼び出しキューにメンバーを追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addMembersToCallQueue)
- [緊急の場所の削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteLocation)
- [設定テンプレートを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateSettingTemplate)
- [ピアリングの電話番号を追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addPeeringPhoneNumbers)
- [一般的なエリアレベルアウトバウンドコール例外ルールを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateCommonAreaOutboundCallingExceptionRule)
- [外部の連絡先を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteAExternalContact)
- [Zoomルームから電話番号を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UnassignPhoneNumberFromZoomRoom)
- [ユーザーのレベルアウトバウンドコール国や地域を更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateUserOutboundCallingCountriesOrRegions)
- [ボイスメールの読み取りステータスを更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateVoicemailReadStatus)
- [コールキューを作成する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/createCallQueue)
- [会員を退会](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/unassignMemberFromCallQueue)
- [ユーザレベルのアウトバウンドコール例外ルールを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateUserOutboundCallingExceptionRule)
- [ユーザーのプロファイルを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateUserProfile)
- [モニタリンググループを作成する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/createMonitoringGroup)
- [ユーザーの共有アクセス設定を追加します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addUserSetting)
- [ディレクトリからユーザーを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/DeleteUsersFromDirectory)
- [共有行グループにメンバーを追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addMembersToSharedLineGroup)
- [コール処理の設定を追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addCallHandling)
- [ボイスメールの削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteVoicemail)
- [ユーザーのポリシーを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateUserPolicy)
- [一般的なエリアからコールプランを割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/unassignCallingPlansFromCommonArea)
- [すべての拡張子をブロックするように電話番号をマークする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/MarkPhoneNumberAsBlockedForAllExtensions)
- [グループコールピックアップ情報を更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateGCP)
- [テキストツースピーチ変換用のオーディオ項目を追加します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddAnAudio)
- [サイトの設定を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteSiteSetting)
- [共有行グループを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateASharedLineGroup)
- [電話アカウントの設定を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updatePhoneSettings)
- [口座レベルのアウトバウンドの国や地域を更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateAccountOutboundCallingCountriesOrRegions)
- [携帯電話のサイトの詳細を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateSiteDetails)
- [ピアリングの電話番号を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updatePeeringPhoneNumbers)
- [共有行グループを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteASharedLineGroup)
- [ブロックされたリストを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateBlockedList)
- [バッチはユーザーを追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/batchAddUsers)
- [コールキューにポリシーサブセットを追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addCQPolicySubSetting)
- [ポリシーのサブセットを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updatePolicy)
- [ファームウェア更新ルールを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/DeleteFirmwareUpdateRule)
- [オーディオアイテムを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateAudioItem)
- [デスク電話を再起動](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/rebootPhoneDevice)
- [口座のカスタマイズアウトバウンドコール ID に電話番号を追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addOutboundCallerNumbers)
- [コール録音を削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteCallRecording)
- [ZPアカウントからZoomルームを削除します](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/RemoveZoomRoom)
- [電話番号をアクティブに](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/activeCRPhoneNumbers)
- [役割にメンバーを追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddRoleMembers)
- [一般的な領域を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteCommonArea)
- [電話ロールターゲットを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddPhoneRoleTargets)
- [クライアントコードをコールログに追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addClientCodeToCallLog)
- [共通領域からの電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/unassignPhoneNumbersFromCommonArea)
- [グループポリシーの更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateGroupPolicy)
- [共有行グループからメンバーを割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteAMemberSLG)
- [電話番号の更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updatePhoneNumberDetails)
- [デバイスを追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addPhoneDevice)
- [共有行グループからメンバーを割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteMembersOfSLG)
- [オーディオアイテムの追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddAudioItem)
- [プライベートディレクトリからメンバーを削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/removeAMemberFromAPrivateDirectory)
- [口座のカスタマイズアウトバウンドコール ID の電話番号を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteOutboundCallerNumbers)
- [SMSキャンペーンに電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/assignCampaignPhoneNumbers)
- [緊急アドレスを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addEmergencyAddress)
- [ディレクトリバックアップルーティングルールの追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addRoutingRule)
- [すべての電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/unassignAPhoneNumCallQueue)
- [共通エリアの更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateCommonArea)
- [更新アカウントレベルアウトバウンドコール例外ルール](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateAccountOutboundCallingExceptionRule)
- [サイトレベルのアウトバウンドコール例外ルールを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteSiteOutboundCallingExceptionRule)
- [サイトの不割り当ての電話番号を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateSiteForUnassignedPhoneNumbers)
- [アカウントのインバウンドブロックルールを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateAccountLevelInboundBlockRule)
- [ユーザーの呼び出しログを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteCallLog)
- [暫定テンプレートの削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteProvisionTemplate)
- [ディレクトリバックアップルーティングルールの更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateRoutingRule)
- [アカウントレベルアウトバウンドコール例外ルールを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddAccountOutboundCallingExceptionRule)
- [外部の連絡先を追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addExternalContact)
- [自動受付方針を更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateAutoReceptionistPolicy)
- [電話番号を作成する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/createCRPhoneNumbers)
- [呼び出しキューに番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/assignPhoneToCallQueue)
- [共有行グループポリシーを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateSharedLineGroupPolicy)
- [共有行グループにポリシー設定を追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addSLGPolicySubSetting)
- [緊急サービスの場所の更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateLocation)
- [共通領域を追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addCommonArea)
- [ユーザの呼び出し計画をUnassign](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/unassignCallingPlan)
- [呼び出しプランをユーザに割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/assignCallingPlan)
- [ユーザーの共有アクセス設定を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateUserSetting)
- [アカウントのインバウンドブロックされた統計を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/DeleteAccountLevelInboundBlockedStatistics)
- [実体をデバイスに割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addExtensionsToADevice)
- [ブロックされたリストを作成する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addAnumberToBlockedList)
- [電話の役割を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdatePhoneRole)
- [携帯電話のサイトを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deletePhoneSite)
- [アラート設定の削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/DeleteAnAlertSetting)
- [カスタマイズされたアウトバウンド コール  ID の電話番号を追加します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addSiteOutboundCallerNumbers)
- [アカウントのインバウンドブロックルールを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/DeleteAccountLevelInboundBlockRules)
- [コールハンドリングの設定を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateCallHandling)
- [電話サイトを作成する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/createPhoneSite)
- [監視グループからすべてのモニターまたは監視されたメンバーを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/removeMembers)
- [コールピックアップグループからメンバーを削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/removeGCPMembers)
- [デバイスを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateADevice)
- [クライアントコードをコール履歴に追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addClientCodeToCallHistory)
- [一般的な領域ピンコードの更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateCommonAreaPinCode)
- [拡張のインバウンドブロックルールを追加します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddExtensiontLevelInboundBlockRules)
- [共通エリアの設定を追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddCommonAreaSetting)
- [サイト設定を追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addSiteSetting)
- [ユーザをディレクトリに追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddUsersToDirectory)
- [Zoomルームからコールプランを削除します](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/unassignCallingPlanFromRoom)
- [複数のユーザーのプロパティを一括で更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateUsersPropertiesInBatch)
- [モニタリンググループの更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateMonitoringGroup)
- [ブロックされたリストを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteABlockedList)
- [アラート設定を追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddAnAlertSetting)
- [Zoomルームに電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/assignPhoneNumberToZoomRoom)
- [不割り当ての電話番号を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteUnassignedPhoneNumbers)
- [プライベートディレクトリメンバーを更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateAPrivateDirectoryMember)
- [ディレクトリバックアップルーティングルールを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteRoutingRule)
- [ユーザに電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/assignPhoneNumber)
- [電話ロールを削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/DeletePhoneRole)
- [SMSメッセージの投稿](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/postSmsMessage)
- [拡張のインバウンドブロックルールを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/DeleteExtensiontLevelInboundBlockRules)
- [外部のオート受付を解除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteAutoReceptionist)
- [デスクホンを同期](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/syncPhoneDevice)
- [緊急アドレスの更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateEmergencyAddress)
- [自動受付をアップデート](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateAutoReceptionist)
- [SLGポリシーの設定を更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateSLGPolicySubSetting)
- [口座開設方針](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateAccountPolicy)
- [ポリシーのサブセットを追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddPolicy)
- [ラインキーの設定を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/DeleteLineKey)
- [アカウントレベルのアウトバウンドコール例外ルールを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteAccountOutboundCallingExceptionRule)
- [サイトレベルのアウトバウンドコール例外ルールを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddSiteOutboundCallingExceptionRule)
- [ユーザーの通話履歴を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteUserCallHistory)
- [テンプレートを共通領域に適用](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/ApplyTemplatetoCommonAreas)
- [グループコールピックアップオブジェクトを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteGCP)
- [自動受付を自動追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addAutoReceptionist)
- [電話の役割を重複](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/DuplicatePhoneRole)
- [ユーザーのカスタマイズされたアウトバウンドコール ID のための電話番号を追加します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addUserOutboundCallerNumbers)
- [コール処理の設定を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteCallHandling)
- [ファクシファイバファイルアップロード](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UploadFaxFiles)
- [デバイスのプロビジョニングテンプレートを更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateProvisionTemplateToDevice)
- [一般的なエリアレベルのアウトバウンド呼び出し例外ルールを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteCommonAreaOutboundCallingExceptionRule)
- [コールプランを共通のエリアに割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/assignCallingPlansToCommonArea)
- [サイトのディレクトリからユーザーを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/DeleteUsersFromDirectoryBySite)
- [グループコールピックアップオブジェクトを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addGCP)
- [会員をプライベートディレクトリに追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addMembersToAPrivateDirectory)
- [会員全員を退会](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/unassignAllMembers)
- [サイトのディレクトリにユーザーを追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddUsersToDirectoryBySite)
- [ファームウェア更新ルール](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateFirmwareRule)
- [ユーザーレベルアウトバウンドコール例外ルールを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddUserOutboundCallingExceptionRule)
- [ユーザレベルのアウトバウンド呼び出し例外ルールを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteUserOutboundCallingExceptionRule)
- [一般的なエリアに電話番号を割り当てる](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/assignPhoneNumbersToCommonArea)
- [ファームウェアアップデートルールを追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/AddFirmwareRule)
- [共通エリアの設定を更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateCommonAreaSetting)
- [コールキューの詳細は更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateCallQueue)
- [ZoomルームをZoom電話に追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addZoomRoom)
- [外部の連絡先の更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateExternalContact)
- [緊急サービスの場所を追加](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addLocation)
- [コールキューを削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteACallQueue)
- [CQポリシーの設定を削除します](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/removeCQPolicySubSetting)
- [ユーザーの呼び出しプランを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateCallingPlan)
- [ユーザーのプロファイル設定を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateUserSettings)
- [更新の自動受信者 IVR](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateAutoReceptionistIVR)
- [SLG ポリシーの設定を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/removeSLGPolicySubSetting)
- [コールキューのポリシーサブセットを更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateCQPolicySubSetting)

### phone_call_log :マスター

すべてのサブアカウントのコールログを表示および管理

**関連するAPI**

- [ユーザーのコールログを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/phoneUserCallLogs)
- [アカウントのコールログを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/accountCallLogs)
- [コールログの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getCallLogDetails)
- [ユーザーの呼び出しログを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteCallLog)
- [ユーザーの通話履歴を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteUserCallHistory)

### phone_call_log :read(未読)

通話履歴情報を見る

**関連するAPI**

- [ユーザーの通話履歴を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/phoneUserCallHistory)
- [ユーザーのコールログを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneUserCallLogs)
- [コール要素の取得](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getCallElement)
- [通話履歴の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getCallHistoryDetail)
- [コールログの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getCallLogDetails)

### phone_call_log :read:admin(未読)

すべてのユーザーの通話履歴情報を表示

**関連するAPI**

- [口座のコール履歴を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/accountCallHistory)
- [コールログの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getCallLogDetails)
- [通話履歴の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getCallHistoryDetail)
- [ユーザーのコールログを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneUserCallLogs)
- [コール要素の取得](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getCallElement)
- [アカウントのコールログを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/accountCallLogs)
- [コール履歴の取得](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getCallPath)

### phone_call_log :write(ライト)

コールログ情報の表示と管理

**関連するAPI**

- [ユーザーの呼び出しログを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteCallLog)
- [ユーザーの通話履歴を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteUserCallHistory)

### phone_call_log :write:admin の

すべてのユーザーの通話ログ情報を表示および管理

**関連するAPI**

- [ユーザーの呼び出しログを削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteCallLog)
- [ユーザーの通話履歴を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteUserCallHistory)

### phone_peering :マスター

ピアリング API 経由で送信されたサブアカウントの E164 番号を表示および管理

**関連するAPI**

- [ピアリングの電話番号をリストする](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listPeeringPhoneNumbers)
- [ピアリングの電話番号を追加する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/addPeeringPhoneNumbers)
- [ピアリングの電話番号を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deletePeeringPhoneNumbers)
- [ピアリングの電話番号を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/updatePeeringPhoneNumbers)
- [リストキャリアのピアリング電話番号。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/listCarrierPeeringPhoneNumbers)

### phone_peering :read:admin(未読)

ピアリング API 経由で送信された E164 の番号を表示

**関連するAPI**

- [ポート番号のリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listPortedNumbers)
- [ポート番号の詳細情報を入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getPortedNumbersDetails)
- [ピアリングの電話番号をリストする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listPeeringPhoneNumbers)
- [リストキャリアのピアリング電話番号。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/listCarrierPeeringPhoneNumbers)

### phone_peering :write:admin の

ピアリング API 経由で送信された E164 の数値を表示および管理

**関連するAPI**

- [ピアリングの電話番号を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updatePeeringPhoneNumbers)
- [ピアリングの電話番号を削除します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deletePeeringPhoneNumbers)
- [ピアリングの電話番号を追加する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/addPeeringPhoneNumbers)

### phone_recording :マスター

サブアカウントの通話記録情報の表示と管理

**関連するAPI**

- [ユーザーの録画を取得します。](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/phoneUserRecordings)
- [電話録音の成績証明書をダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/phoneDownloadRecordingTranscript)
- [通話録音を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getPhoneRecordings)
- [通話IDで録音](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getPhoneRecordingsByCallIdOrCallLogId)
- [電話録音をダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/phoneDownloadRecordingFile)

### phone_recording :read(未読)

通話記録情報を見る

**関連するAPI**

- [ユーザーの録画を取得します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneUserRecordings)
- [電話録音をダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneDownloadRecordingFile)
- [通話IDで録音](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getPhoneRecordingsByCallIdOrCallLogId)
- [電話録音の成績証明書をダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneDownloadRecordingTranscript)

### phone_recording :read:admin(未読)

ユーザーの記録情報をすべて表示

**関連するAPI**

- [電話録音の成績証明書をダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneDownloadRecordingTranscript)
- [通話録音を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getPhoneRecordings)
- [ミーティング録画を入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingGet)
- [電話録音をダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneDownloadRecordingFile)
- [通話IDで録音](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getPhoneRecordingsByCallIdOrCallLogId)
- [ユーザーの録画を取得します。](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneUserRecordings)

### phone_recording :write(ライト)

通話記録情報の表示と管理

**関連するAPI**

- [コール録音を削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteCallRecording)
- [フィールドの自動削除を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateAutoDeleteField)
- [記録ステータスの更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateRecordingStatus)

### phone_recording :write:admin の

ユーザーの通話記録情報を表示および管理

**関連するAPI**

- [フィールドの自動削除を更新する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateAutoDeleteField)
- [コール録音を削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteCallRecording)
- [記録ステータスの更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/UpdateRecordingStatus)

### phone_sms :マスター

すべてのサブアカウントのZoom電話SMS情報を表示および管理

**関連するAPI**

- [ユーザーのSMSセッションを入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/userSmsSession)
- [口座のSMSセッションを入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/accountSmsSession)
- [メッセージを ID で SMS をゲット](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/smsByMessageId)
- [SMSセッションの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/smsSessionDetails)

### phone_sms :read(未読)

あなたのZoomレンズの電話SMS情報を見る

**関連するAPI**

- [メッセージを ID で SMS をゲット](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/smsByMessageId)
- [ユーザーのSMSセッションを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/userSmsSession)
- [注文を降下するユーザーのSMSセッションをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetSmsSessions)
- [セッションIDでSMSを同期](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/smsSessionSync)
- [口座のSMSセッションを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/accountSmsSession)
- [SMSセッションの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/smsSessionDetails)

### phone_sms :read:admin(未読)

すべてのユーザーのZoom電話SMS情報を見る

**関連するAPI**

- [ユーザーのSMSセッションを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/userSmsSession)
- [口座のSMSセッションを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/accountSmsSession)
- [SMSセッションの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/smsSessionDetails)
- [メッセージを ID で SMS をゲット](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/smsByMessageId)
- [注文を降下するユーザーのSMSセッションをリスト](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/GetSmsSessions)
- [セッションIDでSMSを同期](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/smsSessionSync)

### phone_sms :write(ライト)

あなたのZoom電話SMS情報を閲覧し、管理

**関連するAPI**

- [SMSメッセージの投稿](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/postSmsMessage)

### phone_sms :write:admin の

すべてのユーザーのZoom電話SMS情報を表示および管理

**関連するAPI**

- [SMSメッセージの投稿](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/postSmsMessage)

### phone_voicemail :マスター

サブアカウントのコールボイスメールの表示と管理

**関連するAPI**

- [携帯電話のボイスメールをダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/phoneDownloadVoicemailFile)
- [ボイスメールの削除](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/deleteVoicemail)
- [コールログからユーザボイスメールの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getVoicemailDetailsByCallIdOrCallLogId)
- [ボイスメールの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/getVoicemailDetails)
- [ボイスメールをアカウントで取得](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/accountVoiceMails)
- [ユーザーのボイスメールを入手](https://developers.zoom.us/docs/api/rest/reference/phone/ma/#operation/phoneUserVoiceMails)

### phone_voicemail :read(未読)

コールボイスメール情報を見る

**関連するAPI**

- [ボイスメールの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getVoicemailDetails)
- [コールログからユーザボイスメールの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getVoicemailDetailsByCallIdOrCallLogId)
- [ユーザーのボイスメールを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneUserVoiceMails)
- [携帯電話のボイスメールをダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneDownloadVoicemailFile)

### phone_voicemail :read:admin(未読)

ユーザーのすべての電話ボイスメール情報を表示

**関連するAPI**

- [ボイスメールをアカウントで取得](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/accountVoiceMails)
- [携帯電話のボイスメールをダウンロード](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneDownloadVoicemailFile)
- [ボイスメールの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getVoicemailDetails)
- [ユーザーのボイスメールを入手](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/phoneUserVoiceMails)
- [コールログからユーザボイスメールの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/getVoicemailDetailsByCallIdOrCallLogId)

### phone_voicemail :write(ライト)

コールボイスメール情報の表示と管理

**関連するAPI**

- [ボイスメールの削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteVoicemail)
- [ボイスメールの読み取りステータスを更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateVoicemailReadStatus)

### phone_voicemail :write:admin の

ユーザーのすべての電話のボイスメール情報を表示および管理

**関連するAPI**

- [ボイスメールの削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/deleteVoicemail)
- [ボイスメールの読み取りステータスを更新](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/updateVoicemailReadStatus)

## QualityManagement

### qm_evaluations :read(未読)

読書評価

### qm_evaluations :read:admin(未読)

読書評価

### qm_interactions :read(未読)

対話を表示

### qm_interactions :read:admin(未読)

対話を表示

## 録画

### 録音:マスター

サブアカウントのユーザー録画の表示と管理

**関連するAPI**

- [すべての録音をリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/recordingsList)
- [保存したファイルのリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/listArchivedFiles)
- [記録の一覧](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/ListRecordingsOfAnAccount)
- [ミーティングやウェビナー用の録画ファイルを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/recordingDeleteOne)
- [会議の録画を回復する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/recordingStatusUpdate)
- [会員登録に関する質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/recordingRegistrantQuestionUpdate)
- [録音登録者を作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingRecordingRegistrantCreate)
- [単一の録音を回復する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/recordingStatusUpdateOne)
- [録画設定を会議に取得](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/recordingSettingUpdate)
- [ミーティングやウェビナー録画の削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/recordingDelete)
- [参加登録者ステータスを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingRecordingRegistrantStatus)
- [ミーティング録画設定の更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/recordingSettingsUpdate)
- [ミーティング録画を入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/recordingGet)
- [リスト録画登録者](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/meetingRecordingRegistrants)
- [会員登録の質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/recordingRegistrantsQuestionsGet)

### 録音:read

録画を見る

**関連するAPI**

- [会議の成績証明書を入手する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/GetMeetingTranscript)
- [ミーティング録画を入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingGet)
- [会員登録の質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingRegistrantsQuestionsGet)
- [リスト録画登録者](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRecordingRegistrants)
- [すべての録音をリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingsList)
- [会議のアーカイブされたファイルを入手する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getArchivedFiles)
- [録画設定を会議に取得](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingSettingUpdate)

### 録音:読み取り:admin

すべてのユーザー録画を表示

**関連するAPI**

- [会議の成績証明書を入手する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/GetMeetingTranscript)
- [リスト録画登録者](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRecordingRegistrants)
- [録画設定を会議に取得](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingSettingUpdate)
- [すべての録音をリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingsList)
- [保存したファイルのリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listArchivedFiles)
- [会員登録の質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingRegistrantsQuestionsGet)
- [アーカイブされたファイル統計情報を入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getArchivedFileStatistics)

### 録音:ライト

録画の表示と管理

**関連するAPI**

- [録音登録者を作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRecordingRegistrantCreate)
- [参加登録者ステータスを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRecordingRegistrantStatus)
- [ミーティングやウェビナー用の録画ファイルを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingDeleteOne)
- [アーカイブされたファイルの自動削除ステータスを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/updateArchivedFile)
- [会議の録画を回復する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingStatusUpdate)
- [ミーティング録画設定の更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingSettingsUpdate)
- [会議やウェビナーのトランスクリプトを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/DeleteMeetingTranscript)
- [単一の録音を回復する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingStatusUpdateOne)
- [会議の成績証明書を入手する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/GetMeetingTranscript)
- [ミーティングやウェビナー録画の削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingDelete)
- [会員登録に関する質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingRegistrantQuestionUpdate)

### 録音:write:admin

すべてのユーザー録画を表示および管理

**関連するAPI**

- [単一の録音を回復する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingStatusUpdateOne)
- [ミーティングやウェビナー録画の削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingDelete)
- [アーカイブされたファイルの自動削除ステータスを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/updateArchivedFile)
- [会員登録に関する質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingRegistrantQuestionUpdate)
- [録音登録者を作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRecordingRegistrantCreate)
- [ミーティング録画設定の更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingSettingsUpdate)
- [ミーティングのアーカイブされたファイルを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deleteArchivedFiles)
- [参加登録者ステータスを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingRecordingRegistrantStatus)
- [ミーティングやウェビナー用の録画ファイルを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingDeleteOne)
- [会議の録画を回復する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/recordingStatusUpdate)
- [会議の成績証明書を入手する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/GetMeetingTranscript)
- [会議やウェビナーのトランスクリプトを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/DeleteMeetingTranscript)

## レポート

### 報告:マスター

サブアカウントのレポートデータを見る

**関連するAPI**

- [参加者レポートをWebinarに登録する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportWebinarParticipants)
- [会議レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportMeetings)
- [ウェビナーQ&Aレポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportWebinarQA)
- [電話レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportTelephone)
- [運用ログレポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportOperationLogs)
- [リモートサポートレポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/Getremotesupportreport)
- [サインイン/アクティビティレポートの署名](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportSignInSignOutActivities)
- [ウェビナーの投票レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportWebinarPolls)
- [今後のイベントレポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportUpcomingEvents)
- [ミーティング活動レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportMeetingactivitylogs)
- [クラウド録画利用レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportCloudRecording)
- [Q&Aの会議レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportMeetingQA)
- [日常の使い方レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportDaily)
- [ウェビナーの詳細レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportWebinarDetails)
- [請求書のレポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/getBillingInvoicesReports)
- [会議の投票レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportMeetingPolls)
- [参加者レポートのミーティング](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportMeetingParticipants)
- [歴史会議やウェビナーリストを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/Gethistorymeetingandwebinarlist)
- [請求レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/getBillingReport)
- [会議調査レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportMeetingSurvey)
- [会議の詳細レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportMeetingDetails)
- [アクティブまたは非アクティブなホストレポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/reportUsers)

### レポート:read:admin

レポートデータを見る

**関連するAPI**

- [今後のイベントレポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportUpcomingEvents)
- [会議の詳細レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportMeetingDetails)
- [サインイン/アクティビティレポートの署名](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportSignInSignOutActivities)
- [リモートサポートレポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/Getremotesupportreport)
- [請求レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getBillingReport)
- [会議調査レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportMeetingSurvey)
- [日常の使い方レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportDaily)
- [請求書のレポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getBillingInvoicesReports)
- [ウェビナーQ&Aレポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportWebinarQA)
- [アクティブまたは非アクティブなホストレポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportUsers)
- [参加者レポートのミーティング](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportMeetingParticipants)
- [会議の投票レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportMeetingPolls)
- [ウェビナーアンケートレポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportWebinarSurvey)
- [ウェビナーの詳細レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportWebinarDetails)
- [電話レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportTelephone)
- [歴史会議やウェビナーリストを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/Gethistorymeetingandwebinarlist)
- [Q&Aの会議レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportMeetingQA)
- [参加者レポートをWebinarに登録する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportWebinarParticipants)
- [クラウド録画利用レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportCloudRecording)
- [会議レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportMeetings)
- [ウェビナーの投票レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportWebinarPolls)
- [ミーティング活動レポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportMeetingactivitylogs)
- [運用ログレポートを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/reportOperationLogs)

### report_chat :read:admin(未読)

チームチャット履歴レポートを見る

**関連するAPI**

- [チャットメッセージレポートを入手](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/reportChatMessages)
- [チャットセッションレポートを入手](https://developers.zoom.us/docs/api/rest/reference/chat/methods/#operation/reportChatSessions)

### zva_report :read:admin(未読)

zva エンゲージメントを見る

**関連するAPI**

- [ZVAのトランスクリプトを入手する](https://developers.zoom.us/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVATranscripts)
- [ZVA変数の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVAengagementvariabledetails)
- [ZVA クエリの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVAQueryDetails)
- [ZVA調査を入手](https://developers.zoom.us/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVASurveys)
- [ZVA エンゲージメントを得る](https://developers.zoom.us/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVAEngagements)

## 役割

### 役割:マスター

サブアカウントのユーザーロールを表示および管理

**関連するAPI**

- [役割を割り当てる](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/AddRoleMembers)
- [役割情報の取得](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/getRoleInformation)
- [ロールを作成する](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/createRole)
- [役割情報の更新](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/updateRole)
- [役割の一覧メンバー](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/roleMembers)
- [リストロール](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/roles)
- [役割を割り当てる](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/roleMemberDelete)
- [役割の削除](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/deleteRole)

### ロール: 読み込み:admin

すべてのユーザーの役割を表示

**関連するAPI**

- [役割の一覧メンバー](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/roleMembers)
- [リストロール](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/roles)
- [役割情報の取得](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/getRoleInformation)

### 役割:write:admin

すべてのユーザーロールを表示および管理

**関連するAPI**

- [リストロール](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/roles)
- [役割情報の更新](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/updateRole)
- [役割の削除](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/deleteRole)
- [役割を割り当てる](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/roleMemberDelete)
- [役割を割り当てる](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/AddRoleMembers)
- [役割情報の取得](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/getRoleInformation)
- [ロールを作成する](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/createRole)
- [役割の一覧メンバー](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/roleMembers)

## ルーム

### ルーム:マスター

サブアカウントのZoomルーム情報の表示と管理

**関連するAPI**

- [デジタルサイネージコンテンツフォルダーを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/Getdigitalsignagecontentfolderdetails)
- [デバイス情報の取得](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/getRoomDevices)
- [Zoomルームの場所を変更](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/changeZRLocation)
- [リスト デジタルサイネージライブラリプレイリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/ListDigitalSignagelibraryplaylists)
- [デバイスプロファイルを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/createRoomDeviceProfile)
- [デジタルサイネージライブラリプレイリストコンテンツアイテムを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/GetDigitalSignagelibraryplaylistcontentitems)
- [デジタルサイネージライブラリプレイリストを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/GetDigitalSignagelibraryplaylist)
- [Zoomルームの場所のプロフィールを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/getZRLocationProfile)
- [Zoomルームの位置のプロフィールを更新して下さい](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/updateZRLocationProfile)
- [Zoomルームアカウントプロファイルを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/getZRAccountProfile)
- [位置を削除](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/deleteAZRLocation)
- [デジタルサイネージコンテンツアイテムを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/Getdigitalsignagecontentitem)
- [Zoomルームの設定](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/getZRSettings)
- [デバイスプロファイルの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/deleteRoomProfile)
- [デジタルサイネージコンテンツの一覧](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/listDigitalSignageContent)
- [Zoomルーム仮想コントローラーURLを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/getWebzrcUrl)
- [デジタルサイネージURLを追加](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/AddadigitalsignageURL)
- [位置設定を取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/getZRLocationSettings)
- [リストZoomルーム](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/listZoomRooms)
- [リスト デジタル表記のコンテンツ項目](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/GETListdigitalsignagecontentitems)
- [Zoomルームアカウントプロファイルの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/updateZRAccProfile)
- [Zoomルームコントロールを使用する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/ZoomRoomsControls)
- [デバイスプロファイルをリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/getRoomProfiles)
- [Zoomルームアカウントの設定を更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/updateZoomRoomAccSettings)
- [デジタルサイネージライブラリプレイリストコンテンツアイテムを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/UpdateDigitalSignagelibraryplaylistcontentitems)
- [Zoomルームの場所構造を取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/getZRLocationStructure)
- [位置設定の更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/updateZRLocationSettings)
- [Zoomルームアプリバージョンの変更](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/changeZoomRoomsAppVersion)
- [デジタルサイネージコンテンツフォルダを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/Deleteadigitalsignagecontentfolder)
- [指定した親の位置を変更する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/changeParentLocation)
- [位置を追加する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/addAZRLocation)
- [デジタルサイネージコンテンツフォルダーを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/Updateadigitalsignagecontentfolder)
- [E911デジタルサイネージの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/manageE911signage)
- [デジタルサイネージコンテンツフォルダーを追加する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/Addadigitalsignagecontentfolder)
- [Zoomルームを追加](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/addARoom)
- [デジタルサイネージライブラリプレイリストの追加](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/AddaDigitalSignagelibraryplaylist)
- [Zoomルームコントローラーアプリの設定](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/ConfigZoomRoomControllerApps)
- [デジタルサイネージライブラリプレイリストの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/DeleteDigitalSignagelibraryplaylist)
- [デジタルサイネージコンテンツ項目の削除](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/Deleteadigitalsignagecontentitem)
- [Zoomルームを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/deleteAZoomRoom)
- [Zoomルームの設定を更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/updateZRSettings)
- [Zoomルームのロケーション構造を更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/updateZoomRoomsLocationStructure)
- [Zoomルームの場所をリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/listZRLocations)
- [Zoomルームアカウントの設定](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/getZRAccountSettings)
- [デバイスプロファイルの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/updateDeviceProfile)
- [デジタルサイネージコンテンツ項目属性を更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/Updateadigitalsignagecontentitemattributes)
- [デバイスプロファイルを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/getRoomProfile)
- [デジタルサイネージライブラリプレイリストを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/UpdateaDigitalSignagelibraryplaylist)
- [Zoomルームデバイスをリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/listZRDevices)

### 部屋:読み取り:admin

すべてのユーザーのZoomルーム情報を表示

**関連するAPI**

- [デジタルサイネージコンテンツフォルダーを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Getdigitalsignagecontentfolderdetails)
- [デバイス情報の取得](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getRoomDevices)
- [タイムアウトによるワークスペースの公開リスト](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getWorksapceReservationReleaseInof)
- [Zoomルーム仮想コントローラーURLを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getWebzrcUrl)
- [デジタルサイネージコンテンツの一覧](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/listDigitalSignageContent)
- [デジタルサイネージライブラリプレイリストを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/GetDigitalSignagelibraryplaylist)
- [リスト デジタルサイネージライブラリプレイリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/ListDigitalSignagelibraryplaylists)
- [Zoomルームアカウントプロファイルを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getZRAccountProfile)
- [デジタルサイネージコンテンツアイテムを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Getdigitalsignagecontentitem)
- [リスト Zoomルームの背景画像ライブラリの内容](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/ListZoomRoomsbackgroundimagelibrarycontents)
- [Zoomルームの設定](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getZRSettings)
- [デジタルサイネージライブラリプレイリストコンテンツアイテムを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/GetDigitalSignagelibraryplaylistcontentitems)
- [Zoomルームデバイスをリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/listZRDevices)
- [Zoomルームアカウントの設定](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getZRAccountSettings)
- [Zoomルームセンサーデータの取得](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getZRSensorData)
- [Zoomルームの背景画像ライブラリコンテンツを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/GetZoomRoomsBackgroundImageLibraryContent)
- [デバイスプロファイルを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getRoomProfile)
- [IDでカレンダーリソースを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getCalendarResourceById)
- [リスト デジタルサイネージライブラリプレイリスト公開部屋](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/ListDigitalSignagelibraryplaylistpublishedrooms)
- [Zoomルームタグをすべて表示](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/listZoomRoomTags)
- [デバイスプロファイルをリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getRoomProfiles)
- [リストのデフォルトZoomルームの背景画像ライブラリの内容](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/ListDefaultZoomRoomsBackgroundImageLibrarycontents)
- [Zoomルームプロファイルを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getZRProfile)
- [Zoomルームの場所をリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/listZRLocations)
- [カレンダーサービス](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getCalendarServices)
- [Zoomルームの背景画像ライブラリフォルダを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/GetZoomRoomsBackgroundLibraryFolder)
- [リストZoomルームの背景画像ライブラリフォルダ](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/ListZoomRoomsBackgroundLibraryFolders)
- [リストZoomルーム](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/listZoomRooms)
- [リスト デジタル表記のコンテンツ項目](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/GETListdigitalsignagecontentitems)
- [カレンダーサービスによるカレンダーリソースの一覧](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getCalendarResourcesByServiceId)
- [Zoomルームの場所構造を取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getZRLocationStructure)
- [Zoomルームの場所のプロフィールを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getZRLocationProfile)
- [位置設定を取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getZRLocationSettings)

### room:write:admin の編集

すべてのユーザーのZoomルーム情報を表示および管理

**関連するAPI**

- [デジタルサイネージコンテンツ項目の削除](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Deleteadigitalsignagecontentitem)
- [Zoomルームを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteAZoomRoom)
- [Zoomルームアカウントプロファイルの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/updateZRAccProfile)
- [カレンダーサービスを削除します](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteACalendarService)
- [位置設定の更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/updateZRLocationSettings)
- [Zoomルームアプリバージョンの変更](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/changeZoomRoomsAppVersion)
- [Zoomルームプロファイルを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/updateRoomProfile)
- [カレンダーサービスにカレンダーリソースを追加します。](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/addACalendarResourceToCalendarService)
- [更新 デジタルサイネージライブラリプレイリスト公開ルーム](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/UpdateDigitalSignagelibraryplaylistpublishedrooms)
- [デジタルサイネージコンテンツフォルダーを追加する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Addadigitalsignagecontentfolder)
- [デジタルサイネージライブラリプレイリストの追加](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/AddaDigitalSignagelibraryplaylist)
- [Zoomルームのバックグラウンド画像ライブラリコンテンツを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/DeleteZoomRoomsBackgroundImageLibraryContent)
- [Zoomルームからタグを割り当てる](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/unassignZoomRoomTag)
- [Zoomルームコントローラーアプリの設定](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/ConfigZoomRoomControllerApps)
- [デジタルサイネージライブラリプレイリストの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/DeleteDigitalSignagelibraryplaylist)
- [デジタルサイネージURLを追加](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/AddadigitalsignageURL)
- [Zoomルームの設定を更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/updateZRSettings)
- [Zoomルームのロケーション構造を更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/updateZoomRoomsLocationStructure)
- [デジタルサイネージライブラリプレイリストコンテンツアイテムを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/UpdateDigitalSignagelibraryplaylistcontentitems)
- [カレンダーサービス同期プロセスを開始](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/syncACalendarService)
- [新しいZoomルームタグを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/createZoomRoomTag)
- [デバイスプロファイルを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/createRoomDeviceProfile)
- [Zoomルームのバックグラウンドイメージライブラリフォルダを削除します](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/DeleteZoomRoomsBackgroundLibraryFolder)
- [デジタルサイネージコンテンツフォルダを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Deleteadigitalsignagecontentfolder)
- [Zoomルームの場所を変更](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/changeZRLocation)
- [Zoomルームアカウントの設定を更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/updateZoomRoomAccSettings)
- [カレンダーリソースを削除します](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteACalendarResource)
- [デジタルサイネージ画像やビデオファイルを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Updateadigitalsignageimageorvideofile)
- [Zoomルームを追加](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/addARoom)
- [デジタルサイネージ画像やビデオを追加](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Adddigitalsignageimageorvideo)
- [Zoomルームコントロールを使用する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/ZoomRoomsControls)
- [デジタルサイネージコンテンツフォルダーを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Updateadigitalsignagecontentfolder)
- [デジタルサイネージコンテンツ項目属性を更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Updateadigitalsignagecontentitemattributes)
- [位置を追加する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/addAZRLocation)
- [E911デジタルサイネージの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/manageE911signage)
- [Zoomルームのユーザーデバイスを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteDevice)
- [位置IDでZoomルームにタグを割り当てる](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/AssignTagsToZoomRoomsByLocationID)
- [デバイスプロファイルの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteRoomProfile)
- [位置を削除](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteAZRLocation)
- [タグの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteZoomRoomTag)
- [デバイスプロファイルの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/updateDeviceProfile)
- [デバイスプロファイルを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getRoomProfile)
- [Zoomルームの背景画像ライブラリコンテンツを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/UpdateZoomRoomsBackgroundImageLibraryContent)
- [デジタルサイネージライブラリプレイリストを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/UpdateaDigitalSignagelibraryplaylist)
- [編集タグ](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/editZoomRoomTag)
- [Zoomルームの位置のプロフィールを更新して下さい](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/updateZRLocationProfile)
- [Zoomルームのバックグラウンドイメージライブラリフォルダを追加する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/AddZoomRoomsBackgroundLibraryFolder)
- [指定した親の位置を変更する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/changeParentLocation)
- [Zoomルームにタグを割り当てる](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/AssignTagsToAZoomRoom)
- [Zoomルームのバックグラウンドイメージライブラリフォルダを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/UpdateaZoomRoomsBackgroundLibraryFolderName)
- [Zoomルームの背景画像ライブラリコンテンツの追加](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/AddZoomRoomsBackgroundImageLibraryContent)

## ルームウェブ

### 部屋:読み取り:マスター

サブアカウントのZoomルーム情報を見る

**関連するAPI**

- [リスト デジタルサイネージライブラリプレイリスト公開部屋](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/ListDigitalSignagelibraryplaylistpublishedrooms)

### room:write:master を編集する

サブアカウントのZoomルーム情報を管理する

**関連するAPI**

- [更新 デジタルサイネージライブラリプレイリスト公開ルーム](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/UpdateDigitalSignagelibraryplaylistpublishedrooms)
- [デジタルサイネージ画像やビデオを追加](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/Adddigitalsignageimageorvideo)
- [デジタルサイネージコンテンツ項目の削除](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Deleteadigitalsignagecontentitem)
- [デジタルサイネージ画像やビデオファイルを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/ma/#operation/Updateadigitalsignageimageorvideofile)

## SCIM2

### スクイム2

ZoomSCIM2 API

**関連するAPI**

- [ユーザを取得する](https://developers.zoom.us/docs/api/rest/reference/scim-api/methods/#operation/userSCIM2Get)
- [ユーザリスト](https://developers.zoom.us/docs/api/rest/reference/scim-api/methods/#operation/userSCIM2List)
- [リストグループ](https://developers.zoom.us/docs/api/rest/reference/scim-api/methods/#operation/groupSCIM2List)
- [グループを削除します。](https://developers.zoom.us/docs/api/rest/reference/scim-api/methods/#operation/groupSCIM2Delete)
- [グループを作成する](https://developers.zoom.us/docs/api/rest/reference/scim-api/methods/#operation/groupScim2Create)
- [グループを更新する](https://developers.zoom.us/docs/api/rest/reference/scim-api/methods/#operation/groupSCIM2Update)
- [ユーザを無効化](https://developers.zoom.us/docs/api/rest/reference/scim-api/methods/#operation/userADSCIM2Deactivate)
- [グループをゲット](https://developers.zoom.us/docs/api/rest/reference/scim-api/methods/#operation/groupSCIM2Get)
- [ユーザの更新](https://developers.zoom.us/docs/api/rest/reference/scim-api/methods/#operation/userSCIM2Update)
- [ユーザを作成する](https://developers.zoom.us/docs/api/rest/reference/scim-api/methods/#operation/userScim2Create)
- [ユーザを削除](https://developers.zoom.us/docs/api/rest/reference/scim-api/methods/#operation/userSCIM2Delete)

## SIP

### sip_phone :マスター

サブアカウントのSIP電話情報の表示と管理

**関連するAPI**

- [SIP電話を削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/deleteSIPPhonePhones)
- [SIP電話を有効にする](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/EnableSIPPhonePhones)
- [SIP電話の更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/UpdateSIPPhonePhones)
- [リストSIPの電話](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/ListSIPPhonePhones)

### sip_phone :read:admin(未読)

すべてのユーザーのSIP電話情報を見る

**関連するAPI**

- [リストSIPの電話](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/ListSIPPhonePhones)

### sip_phone :write:admin の

すべてのユーザーのSIP電話情報を表示および管理

**関連するAPI**

- [SIP電話を削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deleteSIPPhonePhones)
- [SIP電話の更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/UpdateSIPPhonePhones)
- [SIP電話を有効にする](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/EnableSIPPhonePhones)

### sip_trunk :マスター

サブアカウントのSIPトランク情報の表示と管理

**関連するAPI**

- [SIP トランクを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/DeleteASIPTrunk)
- [すべての番号を削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/DeleteAllNumbers)
- [内部番号を更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/UpdateAnInternalNumber)
- [SIPトランクの設定を割り当てる](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/AssignSIPTrunkConfiguration)
- [SIPトランクの設定](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/GetSIPTrunkConfiguration)
- [数字を割り当てる](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/AssignNumbers)
- [社内のコールアウト国を削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/DeleteInternalCall-outCountry)
- [内数字を追加する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/AddInternalNumbers)
- [内部番号の削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/DeleteAnInternalNumber)
- [リストSIPトランク](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/ListSIPTrunks)
- [社内のコールアウト国を追加](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/AddInternalCall-outCountries)
- [SIPトランクを割り当てる](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/AssignSIPTrunks)
- [リストSIPトランク番号](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/listSipTrunkNumbers)
- [内部番号をリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/ListInternalNumbers)
- [社内通話国をリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/ListInternalCall-outCountries)

## SMS

### contact_center_sms :write:admin の

sms を送信します

**関連するAPI**

- [SMS 送信](https://developers.zoom.us/docs/api/rest/reference/contact-center/methods/#operation/contactCenterSMS)

## スケジュール

### スケジュール:read

スケジュールを見る

**関連するAPI**

- [スケジュール一覧](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/list_schedules)
- [スケジュールされたイベントをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/list_scheduled_events)
- [ルーティング応答を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/Getroutingresponse)
- [在庫状況を一覧表示](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/list_availability)
- [スケジュールされたイベントの出席者をゲット](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/get_scheduled_event_attendee)
- [レポート分析](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/report_analytics)
- [チーム一覧](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/Listteam)
- [ユーザ登録](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/get_user)
- [空室状況を見る](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/get_availability)
- [スケジュールを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/get_schedule)
- [スケジュールされたイベントをゲット](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/get_scheduled_events)

### スケジュール:read:admin

スケジュールを見る

**関連するAPI**

- [空室状況を見る](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/get_availability)
- [スケジュールされたイベントの出席者をゲット](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/get_scheduled_event_attendee)
- [チーム一覧](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/Listteam)
- [スケジュールを取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/get_schedule)
- [ユーザ登録](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/get_user)
- [スケジュールされたイベントをゲット](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/get_scheduled_events)
- [スケジュール一覧](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/list_schedules)
- [スケジュールされたイベントをリストする](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/list_scheduled_events)
- [レポート分析](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/report_analytics)
- [ルーティング応答を取得する](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/Getroutingresponse)
- [在庫状況を一覧表示](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/list_availability)

### スケジュール:write

スケジュール管理

**関連するAPI**

- [株式の創出](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/create_shares)
- [スケジュールされたイベントの削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/delete_scheduled_events)
- [パッチスケジュール](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/patch_schedule)
- [インサートスケジュール](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/insert_schedule)
- [パッチスケジュールイベント](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/patch_scheduled_events)
- [パッチの可用性](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/patch_availability)
- [不在な可用性](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/insert_availability)
- [スケジュールの削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/delete_schedules)
- [可用性の削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/delete_availability)
- [シングルユースリンク](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/single_use_link)

### スケジュール:write:admin

スケジュール管理

**関連するAPI**

- [不在な可用性](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/insert_availability)
- [パッチの可用性](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/patch_availability)
- [可用性の削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/delete_availability)
- [スケジュールされたイベントの削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/delete_scheduled_events)
- [シングルユースリンク](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/single_use_link)
- [スケジュールの削除](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/delete_schedules)
- [株式の創出](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/create_shares)
- [インサートスケジュール](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/insert_schedule)
- [パッチスケジュールイベント](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/patch_scheduled_events)
- [パッチスケジュール](https://developers.zoom.us/docs/api/rest/reference/phone/methods/#operation/patch_schedule)

## スペシャル

### app:deeplink:write の使い方

アプリのディープリンクを生成する

**関連するAPI**

- [アプリのディープリンクを生成する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/generateAppDeeplink)

### app:deeplink:write:admin の使い方

アプリのディープリンクを生成する

**関連するAPI**

- [アプリのディープリンクを生成する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/generateAppDeeplink)

## スペシャル&チャットボット

### app:notification:read の

チャットアプリ通知を表示する

**関連するAPI**

- [アプリ通知を送信する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/Sendappnotifications)

### app:notification:write の表記

チャットアプリ通知の表示と管理

**関連するAPI**

- [アプリ通知を送信する](https://developers.zoom.us/docs/api/rest/reference/marketplace/methods/#operation/Sendappnotifications)

## 調査管理

### 調査:マスター

アンケート情報を見る

**関連するAPI**

- [アンケート情報を入手](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/getSurveyInfo)
- [アンケート回答をゲット](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/getSurveyAnswers)
- [アンケートインスタンスの取得](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/getSurveyInstancesInfo)
- [アンケートをゲット](https://developers.zoom.us/docs/api/rest/reference/account/ma/#operation/getAccountSurveys)

### 調査:read:admin

アンケート情報を見る

**関連するAPI**

- [アンケート回答をゲット](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/getSurveyAnswers)
- [アンケート情報を入手](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/getSurveyInfo)
- [アンケートインスタンスの取得](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/getSurveyInstancesInfo)
- [アンケートをゲット](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/getAccountSurveys)

## TSP

### tsp:マスター

サブアカウントのTSPアカウント情報の表示と管理

**関連するAPI**

- [TSP ユーザのグローバルダイヤルイン URL を設定する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/tspUrlUpdate)
- [TSPアカウントの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/userTSPUpdate)
- [ユーザーのTSPアカウントを削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/userTSPDelete)
- [口座のTSP情報を入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/tsp)
- [ユーザーのTSPアカウントを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/userTSP)
- [ユーザーのTSPアカウントを一覧表示](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/userTSPs)
- [口座のTSP情報を更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/tspUpdate)
- [ユーザーのTSPアカウントを追加](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/userTSPCreate)

### tsp:read の

TSPアカウント情報を見る

**関連するAPI**

- [ユーザーのTSPアカウントを一覧表示](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/userTSPs)
- [ユーザーのTSPアカウントを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/userTSP)

### tsp:read:admin の

TSP情報を見る

**関連するAPI**

- [ユーザーのTSPアカウントを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/userTSP)
- [ユーザーのTSPアカウントを一覧表示](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/userTSPs)
- [口座のTSP情報を入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/tsp)

### tsp:write の

TSPアカウント情報の表示と管理

**関連するAPI**

- [ユーザーのTSPアカウントを削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/userTSPDelete)
- [TSPアカウントの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/userTSPUpdate)
- [ユーザーのTSPアカウントを追加](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/userTSPCreate)
- [TSP ユーザのグローバルダイヤルイン URL を設定する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/tspUrlUpdate)

### tsp:write:admin を記述します。

TSP情報の表示と管理

**関連するAPI**

- [TSP ユーザのグローバルダイヤルイン URL を設定する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/tspUrlUpdate)
- [口座のTSP情報を更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/tspUpdate)
- [ユーザーのTSPアカウントを削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/userTSPDelete)
- [ユーザーのTSPアカウントを追加](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/userTSPCreate)
- [TSPアカウントの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/userTSPUpdate)

## タスク

### タスク:削除

ユーザーのタスクを削除します。

**関連するAPI**

- [タスクの削除](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/deleteTask)

### タスク:delete:admin

アカウントのタスクを削除します。

**関連するAPI**

- [タスクの削除](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/deleteTask)

### タスク:read

ユーザーのタスクを取得します。

**関連するAPI**

- [タスクの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/getTaskDetail)
- [タスクをリストする](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/getMyTasks)

### タスク:read:admin

口座のタスクをゲット(s)

**関連するAPI**

- [タスクをリストする](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/getMyTasks)
- [タスクの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/getTaskDetail)

### タスク:write

タスクの更新やゴミの処理

**関連するAPI**

- [新規タスクを作成する](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/createTask)
- [タスクフィールドの更新](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/updateTask)

### タスク:write:admin

アカウントのタスクの管理

**関連するAPI**

- [タスクフィールドの更新](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/updateTask)

### tasks_assignee :read(未読)

タスクの割り当てをビュー

**関連するAPI**

- [タスクの割り当てを取得する](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/GetAssigneesOfATask)

### tasks_assignee :read:admin(未読)

アカウントのタスク割り当てを閲覧

**関連するAPI**

- [タスクの割り当てを取得する](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/GetAssigneesOfATask)

### tasks_assignee :write(ライト)

タスクの割り当ての追加または削除

**関連するAPI**

- [タスクに割り当てる](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/addTasksAssignees)
- [タスクからAssigneeを削除](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/removeTaskAssignee)

### tasks_assignee :write:admin の

タスクの割り当ての追加または更新

**関連するAPI**

- [タスクからAssigneeを削除](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/removeTaskAssignee)
- [タスクに割り当てる](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/addTasksAssignees)

### tasks_collaborator :read(未読)

ユーザーのタスクのコラベータ情報を見る

**関連するAPI**

- [タスクの協力者を取得する](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/Getcollaboratorsofatask)

### tasks_collaborator :read:admin(未読)

アカウントのタスクのコラボレーション者を見る

**関連するAPI**

- [タスクの協力者を取得する](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/Getcollaboratorsofatask)

### tasks_collaborator :write(ライト)

タスクのコラベータを追加または更新する

**関連するAPI**

- [タスクからコラビエーターを削除](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/removeTaskCollaborator)
- [作業に協力者を追加](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/addTasksCollaborators)

### tasks_collaborator :write:admin の

アカウントのタスク・コラベータ情報の表示と更新

**関連するAPI**

- [タスクからコラビエーターを削除](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/removeTaskCollaborator)
- [作業に協力者を追加](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/addTasksCollaborators)

### tasks_comment :read(未読)

ユーザーのタスクコメントを読む

**関連するAPI**

- [タスクのコメントをゲット](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/GetAV1TasksComment)

### tasks_comment :read:admin(未読)

アカウントのタスクコメントを見る

**関連するAPI**

- [タスクのコメントをゲット](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/GetAV1TasksComment)

### tasks_comment :write(ライト)

ユーザーのタスクコメントの管理と表示

**関連するAPI**

- [タスクにコメントを追加する](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/addComment)
- [タスクのコメントを削除します](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/DeleteTaskComment)

### tasks_comment :write:admin の

アカウントのタスクコメントを表示および管理します。

**関連するAPI**

- [タスクのコメントを削除します](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/DeleteTaskComment)
- [タスクにコメントを追加する](https://developers.zoom.us/docs/api/rest/reference/Tasks/methods/#operation/addComment)

## TrackingField

### tracking_fields :マスター

サブアカウントのユーザー追跡フィールドを表示および管理

**関連するAPI**

- [トラッキングフィールドの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/trackingfieldUpdate)
- [トラッキングフィールドを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/trackingfieldGet)
- [トラッキングフィールドを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/trackingfieldCreate)
- [リスト追跡フィールド](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/trackingfieldList)
- [トラッキングフィールドを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/trackingfieldDelete)

### tracking_fields :read:admin(未読)

すべてのユーザーの追跡フィールドを表示

**関連するAPI**

- [リスト追跡フィールド](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/trackingfieldList)
- [トラッキングフィールドを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/trackingfieldGet)

### tracking_fields :write:admin の

すべてのユーザーの追跡フィールドを表示および管理

**関連するAPI**

- [トラッキングフィールドを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/trackingfieldCreate)
- [トラッキングフィールドの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/trackingfieldUpdate)
- [トラッキングフィールドを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/trackingfieldDelete)

## ユーザー

### ユーザ:マスター

サブアカウントのユーザー情報の表示と管理

**関連するAPI**

- [ユーザー設定の更新](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userSettingsUpdate)
- [ユーザアシスタントの削除](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userAssistantsDelete)
- [ユーザー権限の取得](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userPermission)
- [ユーザの更新](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userUpdate)
- [ユーザを取得する](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/user)
- [ユーザーのSSOトークンを再発行](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userSSOTokenDelete)
- [ユーザアシスタントを削除](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userAssistantDelete)
- [ユーザの要約をゲット](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userSummary)
- [ユーザリスト](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/users)
- [ユーザーのメールを更新する](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userEmailUpdate)
- [ユーザを削除](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userDelete)
- [ユーザーのプロファイル画像の削除](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userPictureDelete)
- [ユーザスケジュールをリストする](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userSchedulers)
- [ユーザー設定の取得](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userSettings)
- [スケジューラを削除](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userSchedulerDelete)
- [仮想背景ファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/uploadVBuser)
- [アシスタントの追加](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userAssistantCreate)
- [ユーザーのバルク更新機能](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/bulkUpdateFeature)
- [ユーザーのプロファイル画像のアップロード](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userPicture)
- [ユーザースケジューラを削除](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userSchedulersDelete)
- [ユーザーのトークンを取得する](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userToken)
- [ユーザステータスの更新](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userStatus)
- [仮想背景ファイルを削除します。](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/delUserVB)
- [ユーザを生成](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userCreate)
- [ユーザーのパスワードを更新する](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userPassword)
- [ユーザアシスタントをリストする](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/userAssistants)
- [ユーザーのアカウントを切り替える](https://developers.zoom.us/docs/api/rest/reference/user/ma/#operation/SwitchAUser'sAccount)

### ユーザ:read

ユーザーの情報を見る

**関連するAPI**

- [ユーザーのPM室をチェック](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userVanityName)
- [ユーザの要約をゲット](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSummary)
- [ユーザリスト](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/users)
- [ユーザの存在状況を把握](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/getUserPresenceStatus)
- [ユーザスケジュールをリストする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSchedulers)
- [ユーザーのコラボレーションデバイスを一覧表示](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/listCollaborationDevices)
- [会議要約テンプレートを入手](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/Getmeetingsummarytemplates)
- [ユーザを取得する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/user)
- [ユーザメールをチェックする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userEmail)
- [ユーザー権限の取得](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userPermission)
- [ユーザー設定の取得](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSettings)
- [コラボレーションデバイスの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/getCollaborationDevice)
- [ミーティングテンプレートの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/getUserMeetingTemplates)
- [ユーザアシスタントをリストする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userAssistants)
- [ユーザーのトークンを取得する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userToken)

### ユーザ:read:admin

すべてのユーザー情報を表示

**関連するAPI**

- [ユーザーのトークンを取得する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userToken)
- [ユーザの存在状況を把握](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/getUserPresenceStatus)
- [ユーザリスト](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/users)
- [ユーザー設定の取得](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSettings)
- [コラボレーションデバイスの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/getCollaborationDevice)
- [ユーザを取得する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/user)
- [ユーザーのコラボレーションデバイスを一覧表示](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/listCollaborationDevices)
- [ユーザアシスタントをリストする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userAssistants)
- [ユーザスケジュールをリストする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSchedulers)
- [ユーザの要約をゲット](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSummary)
- [ユーザー権限の取得](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userPermission)
- [ミーティングテンプレートの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/getUserMeetingTemplates)
- [ユーザーのPM室をチェック](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userVanityName)
- [会議要約テンプレートを入手](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/Getmeetingsummarytemplates)
- [ユーザメールをチェックする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userEmail)

### user:write の

ユーザーの情報を表示および管理

**関連するAPI**

- [ユーザーのプレゼンスステータスを更新する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/updatePresenceStatus)
- [ユーザアシスタントをリストする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userAssistants)
- [アシスタントの追加](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userAssistantCreate)
- [コラボレーションデバイスの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/getCollaborationDevice)
- [ユーザアシスタントを削除](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userAssistantDelete)
- [ユーザを取得する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/user)
- [ユーザアシスタントの削除](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userAssistantsDelete)
- [ユーザーのパスワードを更新する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userPassword)
- [ユーザーのPM室をチェック](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userVanityName)
- [ユーザを生成](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userCreate)
- [ユーザーのトークンを取得する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userToken)
- [ユーザーのバルク更新機能](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/bulkUpdateFeature)
- [仮想背景ファイルを削除します。](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/delUserVB)
- [ユーザースケジューラを削除](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSchedulersDelete)
- [ユーザリスト](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/users)
- [ユーザの要約をゲット](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSummary)
- [ユーザステータスの更新](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userStatus)
- [ユーザーのコラボレーションデバイスを一覧表示](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/listCollaborationDevices)
- [ユーザーのプロファイル画像のアップロード](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userPicture)
- [ユーザー権限の取得](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userPermission)
- [ユーザスケジュールをリストする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSchedulers)
- [ユーザー設定の更新](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSettingsUpdate)
- [ユーザーのプロファイル画像の削除](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userPictureDelete)
- [ユーザメールをチェックする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userEmail)
- [仮想背景ファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/uploadVBuser)
- [ユーザを削除](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userDelete)
- [スケジューラを削除](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSchedulerDelete)
- [ユーザー設定の取得](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSettings)
- [ユーザの更新](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userUpdate)
- [ユーザーのSSOトークンを再発行](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSSOTokenDelete)
- [ユーザーのメールを更新する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userEmailUpdate)

### user:write:admin のユーザ名

ユーザーの情報を表示し、ユーザーを管理する

**関連するAPI**

- [ユーザアシスタントをリストする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userAssistants)
- [ユーザーのプレゼンスステータスを更新する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/updatePresenceStatus)
- [ユーザーのプロファイル画像の削除](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userPictureDelete)
- [ユーザメールをチェックする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userEmail)
- [ユーザを生成](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userCreate)
- [仮想背景ファイルを削除します。](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/delUserVB)
- [ユーザーのトークンを取得する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userToken)
- [ユーザを削除](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userDelete)
- [ユーザアシスタントを削除](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userAssistantDelete)
- [ユーザーのPM室をチェック](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userVanityName)
- [ユーザー設定の取得](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSettings)
- [ユーザースケジューラを削除](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSchedulersDelete)
- [ユーザの要約をゲット](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSummary)
- [ユーザステータスの更新](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userStatus)
- [ユーザーのメールを更新する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userEmailUpdate)
- [ユーザーのパスワードを更新する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userPassword)
- [ユーザーのバルク更新機能](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/bulkUpdateFeature)
- [ユーザーのSSOトークンを再発行](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSSOTokenDelete)
- [仮想背景ファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/uploadVBuser)
- [ユーザー権限の取得](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userPermission)
- [ユーザの更新](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userUpdate)
- [コラボレーションデバイスの詳細を入手](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/getCollaborationDevice)
- [ユーザー設定の更新](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSettingsUpdate)
- [スケジューラを削除](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSchedulerDelete)
- [ユーザアシスタントの削除](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userAssistantsDelete)
- [アシスタントの追加](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userAssistantCreate)
- [ユーザーのコラボレーションデバイスを一覧表示](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/listCollaborationDevices)
- [ユーザを取得する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/user)
- [ユーザリスト](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/users)
- [ユーザスケジュールをリストする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSchedulers)
- [ユーザーのプロファイル画像のアップロード](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userPicture)

### user_info :read(未読)

ユーザ情報を見る

**関連するAPI**

- [ユーザを取得する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/user)

### user_profile

プロフィール情報を見る

**関連するAPI**

- [ユーザーのトークンを取得する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userToken)
- [ユーザスケジュールをリストする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userSchedulers)
- [ユーザー権限の取得](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userPermission)
- [ユーザを取得する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/user)
- [ユーザアシスタントをリストする](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userAssistants)

### user_zak :read(未読)

ユーザーのzakトークンを表示

**関連するAPI**

- [ユーザーのZAKを取得する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/userZak)

## ビジターマネジメント

### visitor_management :read(未読)

訪問者管理情報を見る

**関連するAPI**

- [訪問者の一覧をロケーションで取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/invitationList)
- [招待状IDによる招待状](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getInvitation)

### visitor_management :write(ライト)

訪問者管理情報の更新

**関連するAPI**

- [招待状削除](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteInvitation)
- [招待状の更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/updateInvitation)
- [訪問者をチェックする](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/checkinVisitor)

### visitor_management :write:admin の

訪問者管理情報の更新

**関連するAPI**

- [招待状を送付](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/createInvitation)

## ウェビナー

### webinar:マスター

サブアカウントのユーザーWebinarsを表示および管理

**関連するAPI**

- [ウェビナー追跡ソースを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/getTrackingSources)
- [ウェビナーアンケートの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarSurveyDelete)
- [過去のウェビナーインスタンスをリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/pastWebinars)
- [すべてのペパーニストを削除します](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarPanelistsDelete)
- [ウェビナーの投票をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarPollGet)
- [webinarのブランディングネームタグを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/updateWebinarBrandingNameTag)
- [ウェビナーのブランディング壁紙を削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/deleteWebinarBrandingWallpaper)
- [バーチャル背景をブランディングするWebinarのデフォルト設定](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/setWebinarBrandingVB)
- [ウェビナー登録者を削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/deleteWebinarRegistrant)
- [ウェビナーを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinar)
- [リストウェビナーテンプレート](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/listWebinarTemplates)
- [ウェビナーの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarUpdate)
- [webinar 投票を削除する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarPollDelete)
- [ウェビナーのセッションブランディングをゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/getWebinarBranding)
- [ウェビナーのブランディング壁紙をアップロード](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/uploadWebinarBrandingWallpaper)
- [webinar を削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarDelete)
- [webinar のトークンを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarToken)
- [ウェビナーアンケートの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarSurveyUpdate)
- [リストウェビナー](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinars)
- [ウェビナー登録者を追加](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarRegistrantCreate)
- [Registrantのステータスを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarRegistrantStatus)
- [ライブストリームを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarLiveStreamUpdate)
- [ウェビナーの投票をリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarPolls)
- [webinar のブランディング名タグを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/deleteWebinarBrandingNameTag)
- [ウェビナーアンケートをゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarSurveyGet)
- [webinar を作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarCreate)
- [リスト webinar の登録者](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarRegistrants)
- [バーチャル背景をブランディングするWebinarのブランディングをアップロード](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/uploadWebinarBrandingVB)
- [会員登録に関する質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarRegistrantQuestionUpdate)
- [バッチ登録の実行](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/addBatchWebinarRegistrants)
- [ウェビナー登録者をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarRegistrantGet)
- [パネリストの追加](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarPanelistCreate)
- [パーパニストを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarPanelistDelete)
- [ウェビナーの投票を更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarPollUpdate)
- [webinarテンプレートを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarTemplateCreate)
- [リスト登録質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarRegistrantsQuestionsGet)
- [webinar のブランド名タグを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/createWebinarBrandingNameTag)
- [webinarの招待リンクを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarInviteLinksCreate)
- [ライブストリームステータスの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarLiveStreamStatusUpdate)
- [ウェビナーの出席者をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarAbsentees)
- [リストパネリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarPanelists)
- [webinarの投票を作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarPollCreate)
- [バーチャル背景をブランディングするWebinarの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/deleteWebinarBrandingVB)
- [ライブストリームの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/getWebinarLiveStreamDetails)
- [ウェビナーステータスの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/ma/#operation/webinarStatus)

### webinar: 読み込み

ウェビナーを見る

**関連するAPI**

- [webinar のトークンを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarToken)
- [ウェビナー登録者をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantGet)
- [リストウェビナー](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinars)
- [ウェビナーの投票をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPollGet)
- [ウェビナーを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinar)
- [ウェビナーのセッションブランディングをゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getWebinarBranding)
- [ウェビナーアンケートをゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarSurveyGet)
- [ウェビナー追跡ソースを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getTrackingSources)
- [ライブストリームの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getWebinarLiveStreamDetails)
- [リスト webinar の登録者](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrants)
- [ウェビナーの投票をリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPolls)
- [リストウェビナーテンプレート](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listWebinarTemplates)
- [リスト登録質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantsQuestionsGet)
- [過去のウェビナー投票結果のリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listPastWebinarPollResults)
- [参加者リスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listWebinarParticipants)
- [過去のウェビナーインスタンスをリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/pastWebinars)
- [リストパネリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPanelists)
- [ウェビナーの出席者をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarAbsentees)
- [過去のウェビナーのQ&A一覧](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listPastWebinarQA)

### webinar:read:admin の

すべてのユーザを表示 Webinars

**関連するAPI**

- [ウェビナーのセッションブランディングをゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getWebinarBranding)
- [リストパネリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPanelists)
- [過去のウェビナーのQ&A一覧](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listPastWebinarQA)
- [ウェビナーの出席者をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarAbsentees)
- [参加者リスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listWebinarParticipants)
- [リスト登録質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantsQuestionsGet)
- [リストウェビナーテンプレート](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listWebinarTemplates)
- [過去のウェビナーインスタンスをリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/pastWebinars)
- [ウェビナーの投票をリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPolls)
- [ウェビナーアンケートをゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarSurveyGet)
- [リスト webinar の登録者](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrants)
- [ウェビナーの投票をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPollGet)
- [ウェビナー登録者をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantGet)
- [ウェビナーを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinar)
- [ウェビナー追跡ソースを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getTrackingSources)
- [リストウェビナー](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinars)
- [過去のウェビナー投票結果のリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/listPastWebinarPollResults)
- [ライブストリームの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getWebinarLiveStreamDetails)
- [webinar のトークンを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarToken)

### webinar:write の使い方

ウェビナーの閲覧と管理

**関連するAPI**

- [ウェビナーのブランディング壁紙を削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarBrandingWallpaper)
- [webinarのブランディングネームタグを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/updateWebinarBrandingNameTag)
- [バーチャル背景をブランディングするWebinarのデフォルト設定](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/setWebinarBrandingVB)
- [ウェビナーの投票を更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPollUpdate)
- [webinar のブランド名タグを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/createWebinarBrandingNameTag)
- [ウェビナー登録者を追加](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantCreate)
- [バーチャル背景をブランディングするWebinarのブランディングをアップロード](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/uploadWebinarBrandingVB)
- [すべてのペパーニストを削除します](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPanelistsDelete)
- [webinar のブランディング名タグを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarBrandingNameTag)
- [webinarの招待リンクを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarInviteLinksCreate)
- [ウェビナーの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarUpdate)
- [webinar 投票を削除する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPollDelete)
- [ウェビナーアンケートの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarSurveyDelete)
- [パネリストの追加](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPanelistCreate)
- [会員登録に関する質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantQuestionUpdate)
- [webinar を削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarDelete)
- [ウェビナーアンケートの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarSurveyUpdate)
- [ライブストリームを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarLiveStreamUpdate)
- [パーパニストを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPanelistDelete)
- [webinarテンプレートを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarTemplateCreate)
- [webinarの投票を作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPollCreate)
- [webinar を作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarCreate)
- [Registrantのステータスを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantStatus)
- [ウェビナーのブランディング壁紙をアップロード](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/uploadWebinarBrandingWallpaper)
- [ウェビナーステータスの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarStatus)
- [バーチャル背景をブランディングするWebinarの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarBrandingVB)
- [ライブウェビナーメッセージの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarChatMessageById)
- [ウェビナー登録者を削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarRegistrant)
- [ライブストリームステータスの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarLiveStreamStatusUpdate)
- [バッチ登録の実行](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/addBatchWebinarRegistrants)

### webinar:write:admin の編集

すべてのユーザのWebinarsを表示および管理

**関連するAPI**

- [すべてのペパーニストを削除します](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPanelistsDelete)
- [ウェビナー登録者を削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarRegistrant)
- [webinar 投票を削除する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPollDelete)
- [ウェビナーのブランディング壁紙を削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarBrandingWallpaper)
- [バーチャル背景をブランディングするWebinarのデフォルト設定](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/setWebinarBrandingVB)
- [ライブストリームステータスの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarLiveStreamStatusUpdate)
- [ウェビナーアンケートの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarSurveyDelete)
- [ウェビナーの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarUpdate)
- [バーチャル背景をブランディングするWebinarの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarBrandingVB)
- [webinarの投票を作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPollCreate)
- [ウェビナーステータスの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarStatus)
- [Registrantのステータスを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantStatus)
- [バーチャル背景をブランディングするWebinarのブランディングをアップロード](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/uploadWebinarBrandingVB)
- [webinar のブランディング名タグを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarBrandingNameTag)
- [webinar を作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarCreate)
- [webinar のブランド名タグを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/createWebinarBrandingNameTag)
- [ライブウェビナーメッセージの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarChatMessageById)
- [webinarの招待リンクを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarInviteLinksCreate)
- [会員登録に関する質問](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantQuestionUpdate)
- [バッチ登録の実行](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/addBatchWebinarRegistrants)
- [パネリストの追加](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPanelistCreate)
- [ウェビナーの投票を更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPollUpdate)
- [パーパニストを削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarPanelistDelete)
- [webinar を削除](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarDelete)
- [ウェビナーアンケートの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarSurveyUpdate)
- [ウェビナーのブランディング壁紙をアップロード](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/uploadWebinarBrandingWallpaper)
- [webinarテンプレートを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarTemplateCreate)
- [ウェビナー登録者を追加](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantCreate)
- [webinarのブランディングネームタグを更新](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/updateWebinarBrandingNameTag)
- [ライブストリームを更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarLiveStreamUpdate)

### webinar:write:admin:sip_dialing

パスコードでCRCダイヤル文字列を取得する

**関連するAPI**

- [パスコードでWebinar SIP URIを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getWebinarSipDialingWithPasscode)

### webinar:write:sip_dialing を編集します。

パスコードでCRCダイヤル文字列を取得する

**関連するAPI**

- [パスコードでWebinar SIP URIを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/getWebinarSipDialingWithPasscode)

### webinar_token :read:admin: live_streaming

ライブストリーミングウェビナートークン情報を見る

**関連するAPI**

- [ライブストリーミング用のウェビナーの参加トークンを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarLiveStreamingJoinToken)

### webinar_token :read:admin: local_archiving

ローカルアーカイブウェビナートークン情報を見る

**関連するAPI**

- [ローカルアーカイブのためのウェビナーのアーカイブトークンを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarLocalArchivingArchiveToken)

### webinar_token :read:admin: local_recording

このスコープは、アプリがアカウントのユーザーのローカル録画ウェビナートークン情報を表示できるようにします。

**関連するAPI**

- [ローカル録画用のウェビナーの参加トークンを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarLocalRecordingJoinToken)

### webinar_token :read: live_streaming

ライブストリーミングウェビナートークン情報を見る

**関連するAPI**

- [ライブストリーミング用のウェビナーの参加トークンを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarLiveStreamingJoinToken)

### webinar_token :read: local_recording

このスコープは、アプリがユーザーのローカル録画ウェビナートークン情報を表示できるようにします。

**関連するAPI**

- [ローカル録画用のウェビナーの参加トークンを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/webinarLocalRecordingJoinToken)

## ホワイトボード

### ホワイトボード:読み取り

自分のホワイトボードを入手する

**関連するAPI**

- [すべてのホワイトボードをリスト](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/ListWhiteboards)
- [ホワイトボードを入手](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/GetAWhiteboard)

### ホワイトボード:読み取り:admin

アカウントのホワイトボードを取得する

**関連するAPI**

- [すべてのホワイトボードをリスト](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/ListWhiteboards)
- [ホワイトボードを入手](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/GetAWhiteboard)

### ホワイトボード:ライト

更新またはゴミ箱をゴミ箱に

**関連するAPI**

- [ホワイトボードを削除します。](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/DeleteAWhiteboard)
- [新しいホワイトボードを作成する](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/newWhiteboardCreate)

### 外部リンク:write:admin

更新またはゴミ箱をゴミ箱に

**関連するAPI**

- [ホワイトボードの基本的な情報を更新する](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/UpdateAWhiteboardMetadata)
- [ホワイトボードを削除します。](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/DeleteAWhiteboard)

### whiteboard_collaborator :read:admin(未読)

アカウントのホワイトボードのコラボレーション情報を見る

**関連するAPI**

- [ホワイトボードのコラボレーターを入手](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/GetAWhiteboardCollaborator)

### whiteboard_collaborator :write:admin の

アカウントのホワイトボードのコラボレーション情報の表示と管理

**関連するAPI**

- [ホワイトボードのコラボレーション者を更新](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/UpdateAWhiteboardCollaborator)
- [ホワイトボードを新規ユーザーやチームチャットチャネルに共有します。](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/AddAWhiteboardCollaborator)
- [ホワイトボードからコラビエーターを削除します。](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/DeleteAWhiteboardCollaborator)

### whiteboard_content :read(未読)

見、輸出ホワイトボードのコンテンツ

**関連するAPI**

- [Whiteboardsアクティビティファイルをダウンロード](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Downloadwhiteboardsactivityfile)
- [ホワイトボードのエクスポート生成ステータスを取得する](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Getwhiteboardexportdatagenerationstatus)
- [ホワイトボードのセッションをリスト](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Createwhiteboardsarchivefiles)
- [ホワイトボードのエクスポートをダウンロード](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Downloadwhiteboardexport)
- [ホワイトボードのセッションアクティビティをリスト](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Listwhiteboardsessionsarchivedfiles)

### whiteboard_content :read:admin(未読)

アカウントのホワイトボード(s) コンテンツの表示とエクスポート

**関連するAPI**

- [ホワイトボードのセッションをリスト](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Createwhiteboardsarchivefiles)
- [Whiteboardsアクティビティファイルをダウンロード](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Downloadwhiteboardsactivityfile)
- [ホワイトボードのエクスポートをダウンロード](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Downloadwhiteboardexport)
- [ホワイトボードのセッションアクティビティをリスト](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Listwhiteboardsessionsarchivedfiles)
- [ホワイトボードのエクスポート生成ステータスを取得する](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Getwhiteboardexportdatagenerationstatus)

### whiteboard_export :write(ライト)

ホワイトボードのエクスポートデータを作成する

**関連するAPI**

- [ホワイトボードのエクスポートを作成する](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Createwhiteboardsexport)

### whiteboard_export :write:admin の

アカウントのホワイトボードエクスポートデータを作成する

**関連するAPI**

- [ホワイトボードのエクスポートを作成する](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Createwhiteboardsexport)

### whiteboard_file :read(未読)

ホワイトボードファイル情報を見る

**関連するAPI**

- [インポートされたホワイトボードファイルのダウンロード](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Downloadembeddedwhiteboardfile)

### whiteboard_file :read:admin(未読)

ホワイトボードファイル情報を見る

**関連するAPI**

- [インポートされたホワイトボードファイルのダウンロード](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Downloadembeddedwhiteboardfile)

### whiteboard_file :write(ライト)

ホワイトボードファイルに関する情報の表示と管理

**関連するAPI**

- [アップロードファイル ホワイトボードのインポート](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Uploadfileforwhiteboardimport)

### whiteboard_file :write:admin の

アカウントのホワイトボードファイル情報の表示と管理

**関連するAPI**

- [アップロードファイル ホワイトボードのインポート](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Uploadfileforwhiteboardimport)

### whiteboard_import :read(未読)

ユーザーのホワイトボードのインポート情報を見る

**関連するAPI**

- [ホワイトボードのインポートステータスを取得する](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/GetWhiteboardimportstatus)

### whiteboard_import :read:admin(未読)

アカウントのホワイトボードのインポート情報を見る

**関連するAPI**

- [ホワイトボードのインポートステータスを取得する](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/GetWhiteboardimportstatus)

### whiteboard_import :write(ライト)

ユーザーのホワイトボードのインポート情報の表示と管理

**関連するAPI**

- [インポートで新しいホワイトボードを作成する](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/CreateWhiteboardImport)

### whiteboard_import :write:admin の

アカウントのホワイトボードのインポート情報の表示と管理

**関連するAPI**

- [インポートで新しいホワイトボードを作成する](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/CreateWhiteboardImport)

### whiteboard_project :read(未読)

ユーザーのプロジェクト情報を見る

**関連するAPI**

- [プロジェクトをゲット](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Getaproject)
- [すべてのプロジェクトをリスト](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Listallprojects)

### whiteboard_project :read:admin(未読)

プロジェクトの情報を見る

**関連するAPI**

- [すべてのプロジェクトをリスト](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Listallprojects)
- [プロジェクトをゲット](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Getaproject)

### whiteboard_project :write(ライト)

ユーザーのプロジェクト情報の表示と管理

**関連するAPI**

- [プロジェクト基本情報の更新](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Updateproject)
- [ホワイトボードをプロジェクトに移動](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Movewhiteboardstoproject)
- [新規プロジェクトの作成](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Createproject)
- [プロジェクトからホワイトボードを削除](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Removewhiteboardsfromaproject)
- [プロジェクトを削除](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Deleteproject)

### whiteboard_project :write:admin の

プロジェクトの情報を表示および管理

**関連するAPI**

- [プロジェクト基本情報の更新](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Updateproject)
- [プロジェクトからホワイトボードを削除](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Removewhiteboardsfromaproject)
- [プロジェクトを削除](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Deleteproject)
- [新規プロジェクトの作成](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Createproject)
- [ホワイトボードをプロジェクトに移動](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Movewhiteboardstoproject)

### whiteboard_project_collaborator :read(未読)

ユーザーのプロジェクトコラボレーション情報を見る

**関連するAPI**

- [プロジェクトを共同作業員に取得](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Getcollaboratorsofaproject)

### whiteboard_project_collaborator :read:admin(未読)

プロジェクトの共同作業者情報を見る

**関連するAPI**

- [プロジェクトを共同作業員に取得](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Getcollaboratorsofaproject)

### whiteboard_project_collaborator :write(ライト)

ユーザーのプロジェクト・コラベータ情報の表示と更新

**関連するAPI**

- [プロジェクトを新規ユーザーに共有する](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Shareaprojecttonewusers)
- [プロジェクト連携者を更新](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Updateprojectcollaborators)
- [プロジェクトからコラビエーターを削除します。](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Removethecollaboratorfromaproject)

### whiteboard_project_collaborator :write:admin の

アカウントのプロジェクト・コラベータ情報の表示と更新

**関連するAPI**

- [プロジェクトを新規ユーザーに共有する](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Shareaprojecttonewusers)
- [プロジェクトからコラビエーターを削除します。](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Removethecollaboratorfromaproject)
- [プロジェクト連携者を更新](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/Updateprojectcollaborators)

### whiteboard_share_setting :write(ライト)

ホワイトボード共有の設定を表示および管理

**関連するAPI**

- [ホワイトボード共有の設定を更新](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/UpdateAWhiteboardShareSetting)

### whiteboard_share_setting :write:admin の

アカウントのホワイトボード共有設定を表示および管理

**関連するAPI**

- [ホワイトボード共有の設定を更新](https://developers.zoom.us/docs/api/rest/reference/Whiteboard/methods/#operation/UpdateAWhiteboardShareSetting)

## ワークスペース

### ワークスペース:read

ワークスペース予約情報を見る

**関連するAPI**

- [ワークスペースの場所のフロアマップを入手](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Getlocationfloormap)
- [位置のホットデスクの使用状況を取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getHotDeskUsage)
- [予約でワークスペース予約をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/GETGetaworkspacereservationbyreservationID)
- [ワークスペースの追加情報を時間範囲でリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Getaworkspaceadditionalenhancements)
- [デスクの割り当てを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Getadeskassignment)
- [ワークスペースの予約をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/listReservations)
- [ワークスペースをリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/listWorkspaces)

### ワークスペース:read:admin

ワークスペース予約情報を見る

**関連するAPI**

- [ユーザーのワークスペースの予約を取得します。](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/userListReservations)
- [ワークスペースをリストする](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/listWorkspaces)
- [ワークスペースカレンダーを無料で/イベントをゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/GetWorkspaceCalendarFree/BusyEvent)
- [ワークスペースを手に入れよう](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getWorkspace)
- [ワークスペースQRコードを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getWorkspaceQRCode)
- [ワークスペースアセットの取得](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/get_workspace_asset)
- [予約でワークスペース予約をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/GETGetaworkspacereservationbyreservationID)
- [デスクの割り当てを取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Getadeskassignment)
- [ワークスペースの追加情報を時間範囲でリスト](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Getaworkspaceadditionalenhancements)
- [タイムアウトによるワークスペースの公開リスト](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getWorksapceReservationReleaseInof)
- [ワークスペースの予約をゲット](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/listReservations)
- [ワークスペースアセットをすべて取得](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Getallworkspaceassets)
- [位置のホットデスクの使用状況を取得する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/getHotDeskUsage)
- [リスト ワークスペース予約アンケート](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Listworkspacereservationquestionnaires)

### ワークスペース:write

ワークスペースの予約情報を編集する

**関連するAPI**

- [ワークスペースの設定を更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/updateWorkspaceSettings)
- [予約削除](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteReservation)
- [宿泊予約](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/updateReservation)
- [予約を作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/createReservation)

### ワークスペース:write:admin

ワークスペースの予約情報をアカウントに編集する

**関連するAPI**

- [ワークスペースフロアマップの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/DeleteWorkspaceFloorMap)
- [ワークスペースの更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/updateWorkspace)
- [宿泊予約](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/updateReservation)
- [ワークスペースアセットを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/AddaWorkspaceasset)
- [ワークスペースアセットの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/DeleteaWorkspaceasset)
- [予約削除](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteReservation)
- [ワークスペースカレンダーの無料/バスイベントを設定する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/SetCalendarFree/BusyEvent)
- [ワークスペースを作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/createWorkspace)
- [ワークスペースフロアマップの追加または更新](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/AddOrUpdateAWorkspaceFloorMap)
- [ワークスペースアセットの編集](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/PatchWorkspaceasset)
- [ワークスペースの削除](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteWorkspace)
- [デスクの割り当てを削除します](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/Deleteadeskassignment)
- [予約を作成する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/createReservation)
- [予約の確認・チェックアウト](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/reservationEvent)
- [ワークスペースの設定を更新する](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/updateWorkspaceSettings)
- [デスク割付けの設定](https://developers.zoom.us/docs/api/rest/reference/zoom-rooms/methods/#operation/setADeskAssignment)

## Zoomレンズ AIC

### aic_archive :read:admin(未読)

すべてのユーザーの AIC アーカイブファイルを見る

## Zoomアカウント

### data_request :read:admin(未読)

データのリクエスト情報を表示およびダウンロードすることを可能にします

**関連するAPI**

- [データアクセスリクエストファイルのダウンロードリンク](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/DownloadfilesfromDataRequest)
- [リストデータ履歴リクエスト](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/GetDataRequestsHistory)
- [エクスポートリクエストのダウンロード可能なファイルをリスト](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/GetDownloadableFilesforDataRequest)

### data_request :write:admin の

データリクエストの作成と変更が可能

**関連するAPI**

- [データの生成(エクスポート/削除)リクエスト](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/CreateDataAccessRequest)
- [エクスポートリクエストのダウンロード可能なファイルをリスト](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/GetDownloadableFilesforDataRequest)
- [データアクセスリクエストファイルのダウンロードリンク](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/DownloadfilesfromDataRequest)
- [リストデータ履歴リクエスト](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/GetDataRequestsHistory)
- [データの削除リクエストのキャンセル](https://developers.zoom.us/docs/api/rest/reference/account/methods/#operation/CancelDataRequest)

## Zoomレンズの自動Dialer

### ダイヤル:read:admin

ダイアラーを見る

### ダイヤル:write:admin

ダイアラーの管理

## Zoomクリップ

### クリップ:read:master

サブアカウントクリップ情報を見る

**関連するAPI**

- [すべてのクリップをリスト](https://developers.zoom.us/docs/api/rest/reference/clips/ma/#operation/GetUserClips)

## Zoomドキュメント

### ドキュメント:read

ファイルの基本情報を入手

**関連するAPI**

- [ファイルのメタデータを取得する](https://developers.zoom.us/docs/api/rest/reference/Docs/methods/#operation/QueryFileMetadata)
- [ファイルのすべての子供をリストする](https://developers.zoom.us/docs/api/rest/reference/Docs/methods/#operation/ListAllChildren)

### docs:write ディレクティブ

ファイルの基本的な情報編集

**関連するAPI**

- [新規ファイルを作成する](https://developers.zoom.us/docs/api/rest/reference/Docs/methods/#operation/CreateDoc)
- [ファイルのメタデータを変更する](https://developers.zoom.us/docs/api/rest/reference/Docs/methods/#operation/ModifyMetadata)

## Zoomイベント

### zoom_events_access_links :read(未読)

イベントのアクセスリンクを見る

**関連するAPI**

- [イベントアクセスリンク](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/GetEventAccessLink)
- [イベントアクセスリンク一覧](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getEventAccessLinks)

### zoom_events_access_links :read:admin(未読)

イベントのアクセスリンクを見る

**関連するAPI**

- [イベントアクセスリンク](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/GetEventAccessLink)
- [イベントアクセスリンク一覧](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getEventAccessLinks)

### zoom_events_access_links :write(ライト)

Zoomイベントのアクセスリンクを表示および管理

**関連するAPI**

- [イベントアクセスリンクを作成する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createEventAccessLink)
- [イベントアクセスの更新](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateEventAccess)
- [イベントアクセスリンクの削除](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/deleteEventAccessLink)

### zoom_events_access_links :write:admin の

Zoomイベントのアクセスリンクを表示および管理

**関連するAPI**

- [イベントアクセスリンクを作成する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createEventAccessLink)
- [イベントアクセスの更新](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateEventAccess)
- [イベントアクセスリンクの削除](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/deleteEventAccessLink)

### zoom_events_attendee_actions :read(未読)

主催者がイベント/セッションのために行うアッセンテージアクションを表示

**関連するAPI**

- [セッションの参加者アクションをリスト](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/ListSessionAttendeeActions)
- [リストイベント参加者アクション](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/ListEventAttendeeActions)

### zoom_events_attendee_actions :read:admin(未読)

主催者がイベント/セッションのために行うアッセンテージアクションを表示

**関連するAPI**

- [リストイベント参加者アクション](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/ListEventAttendeeActions)
- [セッションの参加者アクションをリスト](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/ListSessionAttendeeActions)

### zoom_events_attendee_actions :write(ライト)

イベント/セッションのホストによる出席者アクションの表示と管理

**関連するAPI**

- [イベント参加者のアクションを更新する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/UpdateEventAttendeeActions)
- [セッション参加者のアクションを更新する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/UpdateSessionAttendeeActions)

### zoom_events_attendee_actions :write:admin の

イベント/セッションのホストによる出席者アクションの表示と管理

**関連するAPI**

- [セッション参加者のアクションを更新する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/UpdateSessionAttendeeActions)
- [イベント参加者のアクションを更新する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/UpdateEventAttendeeActions)

### zoom_events_basic :read(未読)

Zoomイベントを見る

**関連するAPI**

- [リストイベント](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getEvents)
- [イベントをゲット](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getEventInfo)

### zoom_events_basic :read:admin(未読)

すべてのイベント情報を見る

**関連するAPI**

- [イベントをゲット](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getEventInfo)
- [リストイベント](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getEvents)

### zoom_events_basic :write(ライト)

Zoomイベントの管理

**関連するAPI**

- [イベントの削除](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/deleteEvent)
- [イベントのアクション](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/EventActions)
- [イベントの更新](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateEvent)
- [イベントの作成](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createEvent)

### zoom_events_basic :write:admin の

イベント情報の表示と管理

**関連するAPI**

- [イベントの更新](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateEvent)
- [イベントの作成](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createEvent)
- [イベントのアクション](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/EventActions)
- [イベントの削除](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/deleteEvent)

### zoom_events_coeditor :write(ライト)

編集者情報の表示と管理

**関連するAPI**

- [イベントの共同編集者の追加または削除](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/coeditoractions)

### zoom_events_coeditor :write:admin の

編集者情報の表示と管理

**関連するAPI**

- [イベントの共同編集者の追加または削除](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/coeditoractions)

### zoom_events_coeditors :read(未読)

Zoomイベントの編集者情報を見る

**関連するAPI**

- [リスト編集者](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getCoEditors)

### zoom_events_coeditors :read:admin(未読)

Zoomイベントのコディット情報を見る

**関連するAPI**

- [リスト編集者](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getCoEditors)

### zoom_events_email :read(未読)

イベントのメールを見る

**関連するAPI**

- [イベントメールの種類をリストする](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/listEmailTypes)
- [リスト イベントのメール送信ステータス](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/listEmailSentStatuses)

### zoom_events_email :read:admin(未読)

イベントのメールを見る

**関連するAPI**

- [イベントメールの種類をリストする](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/listEmailTypes)
- [リスト イベントのメール送信ステータス](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/listEmailSentStatuses)

### zoom_events_exhibitors :read(未読)

出展者情報を表示

**関連するAPI**

- [出展者をゲット](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getExhibitorInfo)
- [スポンサーの入札](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/ListSponsorTiers)
- [出展者リスト](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getExhibitors)

### zoom_events_exhibitors :read:admin(未読)

出展者情報を表示

**関連するAPI**

- [出展者をゲット](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getExhibitorInfo)
- [スポンサーの入札](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/ListSponsorTiers)
- [出展者リスト](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getExhibitors)

### zoom_events_exhibitors :write(ライト)

出展者情報の表示・管理

**関連するAPI**

- [出展者の作成](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createExhibitor)
- [出展者削除](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/deleteExhibitor)
- [イベント出展者情報](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateExhibitor)

### zoom_events_exhibitors :write:admin の

出展者情報の表示・管理

**関連するAPI**

- [出展者の作成](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createExhibitor)
- [イベント出展者情報](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateExhibitor)
- [出展者削除](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/deleteExhibitor)

### zoom_events_file :write(ライト)

Zoomイベントファイルアップロード

**関連するAPI**

- [イベントファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/uploadEventFile)
- [イベントのマルチパートファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/uploadMultipartEventFile)
- [複数パートのファイルのアップロードを初期化し、完了](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/initiateAndCompleteAEventMultipartUpload.)

### zoom_events_file :write:admin の

Zoomイベントファイルアップロードアカウントレベル

**関連するAPI**

- [イベントファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/uploadEventFile)
- [イベントのマルチパートファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/uploadMultipartEventFile)
- [複数パートのファイルのアップロードを初期化し、完了](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/initiateAndCompleteAEventMultipartUpload.)

### zoom_events_hub :write(ライト)

Zoomイベントハブの設定を更新

**関連するAPI**

- [ハブホストを新規作成](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createHubHost)
- [ハブホストを削除します](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/deleteHubHost)

### zoom_events_hub :write:admin の

Zoomイベントハブ情報を更新

**関連するAPI**

- [ハブホストを削除します](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/deleteHubHost)
- [ハブホストを新規作成](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createHubHost)

### zoom_events_hubs :read(未読)

すべてのハブ情報を見る

**関連するAPI**

- [リストハブ](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getHubList)
- [リストハブホスト](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/gethubhostList)
- [ハブ動画をリスト](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/ListHubVideos)

### zoom_events_hubs :read:admin(未読)

すべてのハブ情報を見る

**関連するAPI**

- [リストハブ](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getHubList)
- [ハブ動画をリスト](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/ListHubVideos)
- [リストハブホスト](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/gethubhostList)

### zoom_events_registrants :read(未読)

イベント登録者情報を見る

**関連するAPI**

- [セッション参加者リスト](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getSessionAttendeeList)
- [リスト登録者](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getRegistrants)

### zoom_events_registrants :read:admin(未読)

イベント登録者情報を見る

**関連するAPI**

- [リスト登録者](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getRegistrants)
- [セッション参加者リスト](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getSessionAttendeeList)

### zoom_events_reports :read(未読)

Zoomイベントレポートを見る

**関連するAPI**

- [セッション出席レポートを入手](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/SessionAttendanceReport)
- [カスタムレポートを入手](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getCustomEventReport)
- [チャットのトランスクリプトレポートを入手する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/ChatTranscriptsReport)
- [イベント調査レポートを入手](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/EventSurveyReportApi)
- [イベント出席(ライブまたはロビー)レポートを入手](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/EventAttendanceReport)
- [イベント登録レポートを入手](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/EventRegistrationsReport)

### zoom_events_reports :read:admin(未読)

Zoomイベントレポートを見る

**関連するAPI**

- [イベント登録レポートを入手](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/EventRegistrationsReport)
- [チャットのトランスクリプトレポートを入手する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/ChatTranscriptsReport)
- [イベント調査レポートを入手](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/EventSurveyReportApi)
- [カスタムレポートを入手](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getCustomEventReport)
- [イベント出席(ライブまたはロビー)レポートを入手](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/EventAttendanceReport)
- [セッション出席レポートを入手](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/SessionAttendanceReport)

### zoom_events_sessions :read(未読)

イベントセッション情報を見る

**関連するAPI**

- [リストセッション予約](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/ListSessionReservations)
- [イベントIDとセッションIDでチケットセッションに参加](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getSessionJoinToken)
- [セッション通訳者リスト](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getSessionInterpreterList)
- [セッション情報の取得](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getEventSessionInfo)
- [リストセッション](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getEventSessionList)
- [リストセッションの投票](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getSessionPolls)
- [セッションのライブストリーム構成を取得する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getSessionLivestreamConfiguration)

### zoom_events_sessions :read:admin(未読)

イベントセッション情報を見る

**関連するAPI**

- [セッションのライブストリーム構成を取得する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getSessionLivestreamConfiguration)
- [イベントIDとセッションIDでチケットセッションに参加](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getSessionJoinToken)
- [セッション通訳者リスト](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getSessionInterpreterList)
- [リストセッションの投票](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getSessionPolls)
- [セッション情報の取得](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getEventSessionInfo)
- [リストセッション予約](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/ListSessionReservations)
- [リストセッション](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getEventSessionList)

### zoom_events_sessions :write(ライト)

イベントセッション情報の表示と管理

**関連するAPI**

- [セッションの投票を作成または更新する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateSessionPolls)
- [セッションを更新する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateEventSession)
- [セッション予約の追加](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/AddSessionReservations)
- [セッション予約の削除](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/DeleteSessionReservations)
- [セッションのライブストリーム構成を更新する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/UpdateSessionLivestreamConfiguration)
- [セッションを削除](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/deleteEventSession)
- [セッションを作成する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createEventSession)
- [セッション通訳者を作成または更新する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateSessionInterpreters)

### zoom_events_sessions :write:admin の

イベントセッション情報の表示と管理

**関連するAPI**

- [セッションの投票を作成または更新する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateSessionPolls)
- [セッション予約の追加](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/AddSessionReservations)
- [セッションを削除](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/deleteEventSession)
- [セッションを作成する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createEventSession)
- [セッションのライブストリーム構成を更新する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/UpdateSessionLivestreamConfiguration)
- [セッション予約の削除](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/DeleteSessionReservations)
- [セッションを更新する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateEventSession)
- [セッション通訳者を作成または更新する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateSessionInterpreters)

### zoom_events_speakers :read(未読)

イベントスピーカー情報を見る

**関連するAPI**

- [リストスピーカー](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getSpeakers)
- [スピーカーを入手](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getSpeaker)

### zoom_events_speakers :read:admin(未読)

イベントスピーカー情報を見る

**関連するAPI**

- [リストスピーカー](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getSpeakers)
- [スピーカーを入手](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getSpeaker)

### zoom_events_speakers :write(ライト)

イベントスピーカー情報の管理

**関連するAPI**

- [スピーカーを作成する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createSpeaker)
- [スピーカーの更新](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateSpeaker)
- [スピーカーの削除](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/deleteSpeaker)

### zoom_events_speakers :write:admin の

イベントスピーカー情報の管理

**関連するAPI**

- [スピーカーを作成する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createSpeaker)
- [スピーカーの削除](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/deleteSpeaker)
- [スピーカーの更新](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateSpeaker)

### zoom_events_ticket_types :read(未読)

チケットの種類をすべて表示

**関連するAPI**

- [チケットの種類](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getEventTicketTypes)
- [チケットタイプにご登録いただく際の質問](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getRegistrationQuestionsForTicketType)
- [イベントの登録質問をリスト](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getRegistrationQuestionsForEvent)

### zoom_events_ticket_types :read:admin(未読)

チケットの種類をすべて表示

**関連するAPI**

- [チケットの種類](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getEventTicketTypes)
- [イベントの登録質問をリスト](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getRegistrationQuestionsForEvent)
- [チケットタイプにご登録いただく際の質問](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getRegistrationQuestionsForTicketType)

### zoom_events_ticket_types :write(ライト)

イベントチケットの種類を表示および管理

**関連するAPI**

- [イベントチケットタイプを作成する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createTicketType)
- [イベントの登録質問の更新](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateRegistrationQuestionsForEvent)
- [イベントのチケットタイプを更新](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateTicketType)
- [チケットタイプを削除します。](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/deleteEventTicketType)
- [チケットタイプ登録質問の更新](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateRegistrationQuestionsForTicketType)

### zoom_events_ticket_types :write:admin の

イベントチケットの種類を表示および管理

**関連するAPI**

- [イベントのチケットタイプを更新](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateTicketType)
- [イベントの登録質問の更新](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateRegistrationQuestionsForEvent)
- [イベントチケットタイプを作成する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createTicketType)
- [チケットタイプ登録質問の更新](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateRegistrationQuestionsForTicketType)
- [チケットタイプを削除します。](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/deleteEventTicketType)

### zoom_events_tickets :read(未読)

イベントチケット・イベントチケットの詳細を見る

**関連するAPI**

- [チケットをゲット](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getTicketDetails)
- [チケット一覧](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getTickets)

### zoom_events_tickets :read:admin(未読)

イベントチケット情報を見る

**関連するAPI**

- [チケットをゲット](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getTicketDetails)
- [チケット一覧](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getTickets)

### zoom_events_tickets :write(ライト)

イベントチケットの作成

**関連するAPI**

- [チケットの作成](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createTickets)
- [チケットの削除](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/deleteTicket)
- [チケットの更新](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/Updateticket)

### zoom_events_tickets :write:admin の

イベントチケット情報の表示と管理

**関連するAPI**

- [チケットの削除](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/deleteTicket)
- [チケットの作成](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createTickets)
- [チケットの更新](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/Updateticket)

### zoom_events_vod_channels :read(未読)

オンデマンドのビデオチャンネルを見る

**関連するAPI**

- [VODチャンネルで、VODチャンネルを視聴](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getVODChannelDetail)
- [チャンネル動画一覧 VOD](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/ListVODChannelVideos)
- [チャンネルリスト](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getVODChannels)

### zoom_events_vod_channels :read:admin(未読)

オンデマンドのビデオチャンネルを見る

**関連するAPI**

- [チャンネルリスト](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getVODChannels)
- [チャンネル動画一覧 VOD](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/ListVODChannelVideos)
- [VODチャンネルで、VODチャンネルを視聴](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getVODChannelDetail)

### zoom_events_vod_channels :write(ライト)

オンデマンドのビデオチャンネルの表示と管理

**関連するAPI**

- [VODチャンネル動画を追加](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/AddVODChannelVideos)
- [VODチャンネルを作成する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createVodChannel)
- [VODチャンネル動画を削除します。](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/DeleteVODChannelVideo)
- [VOD チャンネルアクション](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/vodChannelActions)
- [更新 VOD チャンネル](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/UpdateVideoChannel)
- [VODチャンネルを削除します。](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/DeleteVODChannel)

### zoom_events_vod_channels :write:admin の

オンデマンドのビデオチャンネルの表示と管理

**関連するAPI**

- [更新 VOD チャンネル](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/UpdateVideoChannel)
- [VODチャンネル動画を追加](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/AddVODChannelVideos)
- [VODチャンネルを作成する](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/createVodChannel)
- [VODチャンネル動画を削除します。](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/DeleteVODChannelVideo)
- [VOD チャンネルアクション](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/vodChannelActions)
- [VODチャンネルを削除します。](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/DeleteVODChannel)

### zoom_events_vod_registration :read(未読)

VODチャンネル登録を読む

**関連するAPI**

- [リストVOD登録](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/ListVODRegistration)
- [VOD登録の質問をゲット](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getRegistrationQuestionsForVODChannel)

### zoom_events_vod_registration :read:admin(未読)

VODチャンネル登録設定を読む

**関連するAPI**

- [リストVOD登録](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/ListVODRegistration)
- [VOD登録の質問をゲット](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/getRegistrationQuestionsForVODChannel)

### zoom_events_vod_registration :write(ライト)

VODチャンネル登録を更新

**関連するAPI**

- [更新 VOD チャンネル登録質問](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateRegistrationQuestionsForVODchannel)
- [VODチャンネル登録](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/VODTicketRegistration)

### zoom_events_vod_registration :write:admin の

VODチャンネル登録を更新

**関連するAPI**

- [更新 VOD チャンネル登録質問](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/updateRegistrationQuestionsForVODchannel)
- [VODチャンネル登録](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/VODTicketRegistration)

### zoom_events_vod_reports :read(未読)

ZoomイベントVODレポート

**関連するAPI**

- [VODチャンネル登録レポートを入手](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/VodChannelReigistration)

### zoom_events_vod_reports :read:admin(未読)

ZoomイベントVODレポート

**関連するAPI**

- [VODチャンネル登録レポートを入手](https://developers.zoom.us/docs/api/rest/reference/event/methods/#operation/VodChannelReigistration)

## ZoomIQ

### iq_account :read:admin(未読)

すべてのアカウント設定情報を見る

**関連するAPI**

- [インジケータの設定を取得します。（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/accountSettingsIndicatorsDeprecated)
- [インジケータの設定を取得します。](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/accountIndicatorsSettings)

### iq_coaching :read(未読)

コーチング情報を見る

**関連するAPI**

- [会話スコアカードを入手](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationScorecardsById)
- [会話スコアカードを入手（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationScorecardsDeprecated)

### iq_coaching :read:admin(未読)

コーチング情報をすべて見る

**関連するAPI**

- [会話スコアカードを入手](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationScorecardsById)
- [会話スコアカードを入手（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationScorecardsDeprecated)

### iq_comment :read(未読)

コメント情報を見る

**関連するAPI**

- [会話のコメントを得る](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationCommentsById)
- [会話のコメントを得る（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationCommentsDeprecated)

### iq_comment :read:admin(未読)

すべてのコメント情報を管理する

**関連するAPI**

- [会話のコメントを得る](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationCommentsById)
- [会話のコメントを得る（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationCommentsDeprecated)

### iq_comment :write(ライト)

コメントの内容をマンガで投稿

**関連するAPI**

- [会話のコメントを得る（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationCommentsDeprecated)
- [会話のコメントを得る](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationCommentsById)
- [会話に新しいコメントを追加する](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/addConversationComments)
- [会話に新しいコメントを追加する（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/addConversationCommentDeprecated)
- [会話のコメントを削除します。](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/deleteConversationCommentById)
- [会話のコメントを編集する](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/editConversationCommentById)
- [会話のコメントを削除します。（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/deleteConversationCommentDeprecated)
- [会話のコメントを編集する（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/editConversationCommentDeprecated)

### iq_comment :write:admin の

すべてのコメント情報を管理する

**関連するAPI**

- [会話に新しいコメントを追加する（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/addConversationCommentDeprecated)
- [会話のコメントを編集する](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/editConversationCommentById)
- [会話のコメントを削除します。（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/deleteConversationCommentDeprecated)
- [会話のコメントを削除します。](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/deleteConversationCommentById)
- [会話のコメントを編集する（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/editConversationCommentDeprecated)
- [会話に新しいコメントを追加する](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/addConversationComments)
- [会話のコメントを得る（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationCommentsDeprecated)
- [会話のコメントを得る](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationCommentsById)

### iq_conversation :read(未読)

会話情報を見る

**関連するAPI**

- [会話コンテンツ分析](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationContentAnalysisById)
- [会話コンテンツ分析（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationContentAnalysisDeprecated)
- [会話のやり取りを（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationInteractionsDeprecated)
- [会話をリストする](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/listAllConversations)
- [会話情報を入手（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationInfoDeprecated)
- [会話のやり取りを](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationInteraction)
- [スケジュールされたミーティングをリスト](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/Listallscheduledmeetings)
- [会話情報を入手](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationDetail)
- [会話をリストする（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/listConversationsDeprecated)

### iq_conversation :read:admin(未読)

すべての会話情報を見る

**関連するAPI**

- [会話コンテンツ分析](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationContentAnalysisById)
- [会話をリストする](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/listAllConversations)
- [会話のやり取りを（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationInteractionsDeprecated)
- [会話コンテンツ分析（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationContentAnalysisDeprecated)
- [会話情報を入手（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationInfoDeprecated)
- [会話をリストする（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/listConversationsDeprecated)
- [会話のやり取りを](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationInteraction)
- [スケジュールされたミーティングをリスト](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/Listallscheduledmeetings)
- [会話情報を入手](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationDetail)

### iq_conversation :write(ライト)

会話情報を管理する

**関連するAPI**

- [会話のホスト ID を新しいホスト ID に更新する id（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/UpdateconversationhostidtonewhostidbyconversationidDeprecated)
- [会話情報を入手（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationInfoDeprecated)
- [会話のやり取りを（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationInteractionsDeprecated)
- [会話IDで会話を削除（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/deleteConversationDeprecated)
- [idファイルで会話を追加したり、urlをダウンロードしたりできます。](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/AddConversationByFileIdOrDownloadUrl)
- [会議レコードのurlやUUIDに会うことによって会話を追加.](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/addConversationByRecord)
- [IQファイルをアップロードする（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/UploadIQFileDeprecated)
- [会話のやり取りを](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationInteraction)
- [スケジュールされたミーティングをリスト](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/Listallscheduledmeetings)
- [複数パートのアップロードを初期化して完了します。](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/InitiateAndCompleteAMultipartUpload)
- [会話情報を入手](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationDetail)
- [idファイルで会話を追加したり、urlをダウンロードしたりできます。（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/AddConversationByFileIdOrDownloadUrlDeprecated)
- [会議レコードのurlやUUIDに会うことによって会話を追加.（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/addConversationDeprecated)
- [iqのマルチパートファイルをアップロードします。](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/UploadZraMultipartFile.)
- [会話コンテンツ分析（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationContentAnalysisDeprecated)
- [IQファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/UploadZraFile)
- [会話のホスト ID を新しいホスト ID に更新する id](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/UpdateConversationhostid2NewHostidByConversationId)
- [会話IDで会話を削除](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/deleteConversationById)
- [会話コンテンツ分析](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationContentAnalysisById)
- [会話をリストする](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/listAllConversations)
- [会話をリストする（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/listConversationsDeprecated)
- [iqのマルチパートファイルをアップロードします。（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/UploadIqMultipartFileDeprecated)

### iq_conversation :write:admin の

すべての会話情報を管理

**関連するAPI**

- [会話のやり取りを](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationInteraction)
- [会話をリストする（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/listConversationsDeprecated)
- [iqのマルチパートファイルをアップロードします。（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/UploadIqMultipartFileDeprecated)
- [会話IDで会話を削除（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/deleteConversationDeprecated)
- [会話のホスト ID を新しいホスト ID に更新する id（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/UpdateconversationhostidtonewhostidbyconversationidDeprecated)
- [会話をリストする](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/listAllConversations)
- [IQファイルをアップロードする（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/UploadIQFileDeprecated)
- [会話のやり取りを（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationInteractionsDeprecated)
- [iqのマルチパートファイルをアップロードします。](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/UploadZraMultipartFile.)
- [会議レコードのurlやUUIDに会うことによって会話を追加.（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/addConversationDeprecated)
- [スケジュールされたミーティングをリスト](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/Listallscheduledmeetings)
- [会話情報を入手](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationDetail)
- [会議レコードのurlやUUIDに会うことによって会話を追加.](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/addConversationByRecord)
- [会話のホスト ID を新しいホスト ID に更新する id](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/UpdateConversationhostid2NewHostidByConversationId)
- [会話コンテンツ分析](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationContentAnalysisById)
- [idファイルで会話を追加したり、urlをダウンロードしたりできます。（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/AddConversationByFileIdOrDownloadUrlDeprecated)
- [会話コンテンツ分析（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationContentAnalysisDeprecated)
- [IQファイルをアップロードする](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/UploadZraFile)
- [複数パートのアップロードを初期化して完了します。](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/InitiateAndCompleteAMultipartUpload)
- [会話情報を入手（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getConversationInfoDeprecated)
- [idファイルで会話を追加したり、urlをダウンロードしたりできます。](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/AddConversationByFileIdOrDownloadUrl)
- [会話IDで会話を削除](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/deleteConversationById)

### iq_deal :read(未読)

アクティビティでZoomIQディール情報を取得する

**関連するAPI**

- [リストの取引（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/listDealsDeprecated)
- [取引情報の取得](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getDealDetail)
- [リストの取引](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/listAllDeals)
- [取引活動の取得](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/geAllActivitiesFromDeal)
- [取引情報の取得（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getDealInfoDeprecated)
- [取引活動の取得（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getDealActivitiesDeprecated)

### iq_deal :read:admin(未読)

アクティビティでZoomIQディール情報を取得する

**関連するAPI**

- [取引情報の取得](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getDealDetail)
- [リストの取引（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/listDealsDeprecated)
- [取引情報の取得（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getDealInfoDeprecated)
- [取引活動の取得（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getDealActivitiesDeprecated)
- [取引活動の取得](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/geAllActivitiesFromDeal)
- [リストの取引](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/listAllDeals)

### iq_deal :write(ライト)

取引活動の閲覧と管理

**関連するAPI**

- [リストの取引（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/listDealsDeprecated)
- [取引情報の取得](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getDealDetail)
- [取引活動の取得（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getDealActivitiesDeprecated)
- [取引からアクティビティを削除](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/DeleteActivityFromDeal)
- [取引情報の取得（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getDealInfoDeprecated)
- [取引活動の取得](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/geAllActivitiesFromDeal)
- [取引からアクティビティを削除（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/DeleteActivityFromTheDealDeprecated)
- [リストの取引](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/listAllDeals)

### iq_deal :write:admin の

取引活動の閲覧と管理

**関連するAPI**

- [取引からアクティビティを削除（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/DeleteActivityFromTheDealDeprecated)
- [取引活動の取得（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getDealActivitiesDeprecated)
- [取引からアクティビティを削除](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/DeleteActivityFromDeal)
- [リストの取引（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/listDealsDeprecated)
- [取引情報の取得（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getDealInfoDeprecated)
- [取引情報の取得](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getDealDetail)
- [リストの取引](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/listAllDeals)
- [取引活動の取得](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/geAllActivitiesFromDeal)

### iq_playlist :read(未読)

プレイリスト情報をすべて表示

**関連するAPI**

- [ユーザーのプレイリストを取得する（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getUserPlaylistDeprecated)
- [ユーザーのプレイリストを取得する](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getUserPlaylists)

### iq_playlist :read:admin(未読)

プレイリスト情報をすべて表示

**関連するAPI**

- [ユーザーのプレイリストを取得する（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getUserPlaylistDeprecated)
- [ユーザーのプレイリストを取得する](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/getUserPlaylists)

### iq_team :read(未読)

ユーザーレベルのチーム情報を入手

**関連するAPI**

- [リストアカウントチーム](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/ListTeams)
- [リストアカウントチーム（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/ListAccountTeamsDeprecated)

### iq_team :read:admin(未読)

チーム情報の取得

**関連するAPI**

- [リストアカウントチーム（非推奨）](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/ListAccountTeamsDeprecated)
- [チームユーザーを割り当てるリスト](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/ListUnassignedTeamUsers)
- [チームの詳細を取得](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/GetTeamDetail)
- [チームマネージャーをリスト](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/ListTeamManagers)
- [リストアカウントチーム](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/ListTeams)
- [チームメンバー一覧](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/ListTeamMembers)

### iq_team :write:admin の

チームリソースの読み込みと編集

**関連するAPI**

- [現在のチームからの追加アクセスを削除](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/DeleteSharedFromTeams)
- [チームメンバーの割り当て](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/AssignTeamMembers)
- [チームを新しい親に移動する](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/MoveTeam)
- [チームマネージャーを割り当てる](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/AssignTeamManagers)
- [チームマネージャーをUnassign](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/UnassignTeamManagers)
- [チームの作成](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/CreateTeam)
- [チーム削除](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/DeleteTeam)
- [チーム名の更新](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/UpdateTeam)
- [ターゲットチームからの追加アクセスを削除](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/DeleteSharedToTeams)
- [チームへの追加アクセスを付与](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/AddSharedFromTeams)
- [チームメンバーを解任](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/UnassignTeamMembers)
- [ターゲットチームへの追加アクセスを付与](https://developers.zoom.us/docs/api/rest/reference/iq/methods/#operation/AddSharedToTeams)

## Zoom会議

### meeting_summary :write(ライト)

ミーティングの要約を表示および管理

**関連するAPI**

- [ミーティングやウェビナーの要約を削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/Deletemeetingorwebinarsummary)

### meeting_summary :write:admin の

すべてのユーザーミーティングの要約を表示および管理

**関連するAPI**

- [ミーティングやウェビナーの要約を削除します。](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/Deletemeetingorwebinarsummary)

## Zoom品質管理

### qm_interactions :write(ライト)

やり取りを管理します。

### qm_interactions :write:admin の

やり取りを管理します。

## Zoomユーザー

### 担当部署:read:admin

部門を見る

**関連するAPI**

- [リスト部門](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/listDivisions)
- [分裂を得られる](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/Getdivision)
- [リスト部門メンバー](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/listDivisionMembers)

### 担当部署:wirte:admin

分裂の表示と管理

**関連するAPI**

- [分裂を作成する](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/Createadivision)
- [分割更新](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/Updateadivision)
- [分裂を得られる](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/Getdivision)
- [分割を割り当てる](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/assigndivisionMember)
- [分割削除](https://developers.zoom.us/docs/api/rest/reference/user/methods/#operation/Deletedivision)

## Zoomビデオ管理

### video_mgmt_channels :read(未読)

ビデオチャンネル情報を見る

**関連するAPI**

- [チャンネルリスト](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/listVideoChannels)
- [チャンネル権限をリストする](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/listChannelPermissions)
- [チャンネル動画を一覧表示](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListChannelVideos)
- [チャンネルプレイリストを一覧表示](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListChannelPlaylists)
- [チャンネルの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/getChannelDetail)

### video_mgmt_channels :read:admin(未読)

ビデオチャンネル情報を見る

**関連するAPI**

- [チャンネル権限をリストする](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/listChannelPermissions)
- [チャンネルの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/getChannelDetail)
- [チャンネルプレイリストを一覧表示](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListChannelPlaylists)
- [チャンネル動画を一覧表示](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListChannelVideos)
- [チャンネルリスト](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/listVideoChannels)

### video_mgmt_channels :write(ライト)

ビデオチャネルの管理

**関連するAPI**

- [チャンネルプレイリストの追加](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/AddChannelPlaylists)
- [チャネルの削除](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeleteChannel)
- [チャネルアクション](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/channelActions)
- [チャンネル更新](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/UpdateVideoChannel)
- [チャネルを作成する](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/createChannel)
- [チャンネル動画の削除](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeleteChannelVideos)
- [チャネル権限を作成する](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/createChannelPermissions)
- [チャネル権限の削除](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeleteChannelPermissions)
- [チャンネル動画を追加](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/AddChannelVideos)
- [チャンネルプレイリストを削除します。](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeleteChannelPlaylists)
- [チャンネル権限の更新](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/updateChannelPermissions)

### video_mgmt_channels :write:admin の

ビデオチャネルの管理

**関連するAPI**

- [チャンネルプレイリストの追加](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/AddChannelPlaylists)
- [チャネルアクション](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/channelActions)
- [チャンネル更新](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/UpdateVideoChannel)
- [チャネル権限の削除](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeleteChannelPermissions)
- [チャンネル動画を追加](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/AddChannelVideos)
- [チャンネル動画の削除](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeleteChannelVideos)
- [チャンネル権限の更新](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/updateChannelPermissions)
- [チャネルを作成する](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/createChannel)
- [チャネル権限を作成する](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/createChannelPermissions)
- [チャンネルプレイリストを削除します。](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeleteChannelPlaylists)
- [チャネルの削除](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeleteChannel)

### video_mgmt_file :write(ライト)

ファイルをアップロードしてビデオ管理に

**関連するAPI**

- [アップロードファイルビデオ管理](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/uploadVODtFile)

### video_mgmt_file :write:admin の

ファイルをアップロードして動画管理

**関連するAPI**

- [アップロードファイルビデオ管理](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/uploadVODtFile)

### video_mgmt_playlists :read(未読)

プレイリストを見る

**関連するAPI**

- [プレイリストの動画を一覧表示](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListPlaylistVideos)
- [プレイリストを一覧表示](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListPlaylists)

### video_mgmt_playlists :read:admin(未読)

プレイリストを見る

**関連するAPI**

- [プレイリストを一覧表示](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListPlaylists)
- [プレイリストの動画を一覧表示](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListPlaylistVideos)

### video_mgmt_playlists :write(ライト)

プレイリストの管理

**関連するAPI**

- [プレイリストのビデオを削除します。](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeletePlaylistVideos)
- [プレイリストを削除](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeletePlaylist)
- [プレイリストを作成する](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/createPlaylist)
- [プレイリストの更新](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/UpdatePlaylist)
- [playlist動画を追加](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/AddPlaylistVideos)

### video_mgmt_playlists :write:admin の

プレイリストの管理

**関連するAPI**

- [プレイリストを作成する](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/createPlaylist)
- [プレイリストを削除](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeletePlaylist)
- [プレイリストの更新](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/UpdatePlaylist)
- [プレイリストのビデオを削除します。](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeletePlaylistVideos)
- [playlist動画を追加](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/AddPlaylistVideos)

### video_mgmt_videos :read(未読)

動画情報を見る

**関連するAPI**

- [すべての動画を一覧表示](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListAllVideos)

### video_mgmt_videos :read:admin(未読)

動画情報を見る

**関連するAPI**

- [すべての動画を一覧表示](https://developers.zoom.us/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListAllVideos)

## ZoomCommerce

### zoom_commerce :read:admin(未読)

Zoom コマース API は、アカウント管理者のアクセスを読み取ります

**関連するAPI**

- [Zoomパートナーのすべての引用符を入手](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getAllQuotes)
- [パートナーの有効なディール登録をすべて取得](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getAllDealRegs)
- [Zoomパートナー/サブリセラーに関連付けられているすべてのアカウントのリストを取得する, アカウントタイプによって](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getAllAccounts)
- [引用符または取引登録に関連するすべてのファイルの詳細情報を取得します。](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/allFileDetails)
- [代理店または販売店のための特定の請求書に関する詳細な情報を入手する](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getInvoiceDetail)
- [請求文書IDのPDFドキュメントを入手](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/downloadBillingDoc)
- [取引登録による取引登録の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getDealRegDetails)
- [契約登録が関連するすべての有効なZoomキャンペーンを取得します。](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getCampaigns)
- [Zoom製品やオファーの詳細を取得します。](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getOfferDetail)
- [Zoomパートナーの注文をすべて取得します。](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getAllOrders)
- [引用符または取引登録に関連するファイルをダウンロードします。](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/downloadFile.)
- [Zoomパートナー向けのZoom製品カタログを入手](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getOffers)
- [Zoomアカウント番号またはトライアルIDでエンドの顧客のための試用詳細を入手](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getTrialDetails)
- [サブスクリプション番号の購読の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getSubscriptionDetails)
- [代理店または販売業者にすべての請求書類を入手](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getAllBillingDocs)
- [注文参照IDで注文の詳細を取得](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getOrderDetails)
- [引用参照IDで引用の細部を得て下さい](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getQuoteDetails)
- [サブスクリプション番号のサブスクリプション変更/バージョンを取得します。](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getSubscriptionVersions)
- [Zoomパートナーのトライアルサブスクリプションを入手](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getAllTrialSubscriptions)
- [Zoomパートナー/サブレセラー/エンド顧客向けのアカウント情報を入手](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getAccountDetails)
- [ダウンロード可能なファイルで価格表を入手する](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/downloadPricebook)
- [Zoomパートナーの有料サブスクリプションを入手します。](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/getAllSubscriptions)

### zoom_commerce :write:admin の

Zoomコマース API は、アカウント管理者へのアクセスを書き込みます

**関連するAPI**

- [エンドカスタマーアカウントを作成する](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/createAccount)
- [Zoomパートナーのサブスクリプション見積を更新](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/updateQuote)
- [プレビュー デルタの注文メトリックとサブスクリプション 順番で](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/createOrderPreview)
- [添付ファイル pdf ファイルを、取引登録や引用文のコンテキストにアップロードする](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/uploadFile)
- [既存の取引登録を更新](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/Updatesanexistingdealregistration)
- [Zoomパートナーのサブスクリプション注文を作成する](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/createOrder)
- [プレビュー デルタ引用メトリックと引用符でサブスクリプション](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/createQuotePreview)
- [既存のエンド顧客または自分のアカウントに連絡先を追加します。](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/addAccountContact)
- [パートナーの新しい取引登録を](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/createDealReg)
- [Zoomパートナーのサブスクリプション見積を作成する](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/createQuote)
- [規定のためのサブスクリプション見積書を提出する](https://developers.zoom.us/docs/api/rest/reference/commerce/methods/#operation/provisionQuote)

## ZoomVirtualAgent

### zva:read: km_kbs

知識ベースと記事を見る

**関連するAPI**

- [投稿記事](https://developers.zoom.us/docs/api/rest/reference/virtual-agent/methods/#operation/GetArticle)
- [投稿記事](https://developers.zoom.us/docs/api/rest/reference/virtual-agent/methods/#operation/GetArticles)
- [同期する](https://developers.zoom.us/docs/api/rest/reference/virtual-agent/methods/#operation/GetSync)

### zva:write:km_kbs を記述します。

知識ベースと記事の閲覧・管理

**関連するAPI**

- [同期リクエストを作成する](https://developers.zoom.us/docs/api/rest/reference/virtual-agent/methods/#operation/CreateSyncRequest)
- [記事の作成](https://developers.zoom.us/docs/api/rest/reference/virtual-agent/methods/#operation/CreateArticle)
- [記事の削除](https://developers.zoom.us/docs/api/rest/reference/virtual-agent/methods/#operation/DeleteArticle)
- [更新記事](https://developers.zoom.us/docs/api/rest/reference/virtual-agent/methods/#operation/UpdateArticle)

### zva_report :read(未読)

zva エンゲージメントを見る

**関連するAPI**

- [ZVA クエリの詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVAQueryDetails)
- [ZVAのトランスクリプトを入手する](https://developers.zoom.us/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVATranscripts)
- [ZVA変数の詳細を取得する](https://developers.zoom.us/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVAengagementvariabledetails)
- [ZVA エンゲージメントを得る](https://developers.zoom.us/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVAEngagements)
- [ZVA調査を入手](https://developers.zoom.us/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVASurveys)

## workforce_management

### workforce_management :read:admin(未読)

労働力管理情報を見る

**関連するAPI**

- [次 移行スコープ](https://developers.zoom.us/docs/integrations/migrate/)
- [GitHub](https://github.com/zoom)
- [ツイート](https://www.youtube.com/@ZoomDevelopers)
- [開発者フォーラム](https://devforum.zoom.us/)
- おすすめ
- [会員規約](https://zoom.us/terms)
- [個人情報保護方針](https://zoom.us/privacy)
- [API利用規約](https://explore.zoom.us/docs/en-us/zoom_api_license_and_tou.html)
- [マーケットプレイス開発者契約](https://explore.zoom.us/en/marketplace-developer-agreement/)

---

<details>
<summary>原文を開く</summary>

````text
# Classic OAuth Scopes

> Source: https://developers.zoom.us/docs/integrations/oauth-scopes/

## Account

### account:master

View and manage sub accounts

**Associated APIs:**

- [Update the account owner](/docs/api/rest/reference/account/ma/#operation/UpdateTheAccountOwner)
- [Get sub account details](/docs/api/rest/reference/account/ma/#operation/GetSubAccountDetails)
- [Get account's managed domains](/docs/api/rest/reference/account/ma/#operation/accountManagedDomain)
- [List upcoming renewal accounts](/docs/api/rest/reference/billing/ma/#operation/Getupcomingrenewalaccounts)
- [Delete virtual background files](/docs/api/rest/reference/account/ma/#operation/delVB)
- [Create a sub account](/docs/api/rest/reference/account/ma/#operation/accountCreate)
- [Update options](/docs/api/rest/reference/account/ma/#operation/UpdateOptions)
- [Get plan usage](/docs/api/rest/reference/billing/ma/#operation/GetPlanUsage)
- [Get account's trusted domains](/docs/api/rest/reference/account/ma/#operation/accountTrustedDomain)
- [List sub accounts](/docs/api/rest/reference/account/ma/#operation/accounts)
- [Disassociate a sub account](/docs/api/rest/reference/account/ma/#operation/DisassociateASubAccount)
- [Upload virtual background files](/docs/api/rest/reference/account/ma/#operation/uploadVB)

### account:read:admin

View account info

**Associated APIs:**

- [Get locked settings](/docs/api/rest/reference/account/methods/#operation/getAccountLockSettings)
- [Get indicators settings](/docs/api/rest/reference/iq/methods/#operation/accountIndicatorsSettings)
- [Get an account's webinar registration settings](/docs/api/rest/reference/account/ma/#operation/accountSettingsRegistration)
- [Get account settings](/docs/api/rest/reference/account/ma/#operation/accountSettings)
- [Get account's managed domains](/docs/api/rest/reference/account/methods/#operation/accountManagedDomain)
- [Get account's trusted domains](/docs/api/rest/reference/account/methods/#operation/accountTrustedDomain)
- [Get indicators settings [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/accountSettingsIndicatorsDeprecated)

### account:write:admin

View and manage account info

**Associated APIs:**

- [Update locked settings](/docs/api/rest/reference/account/methods/#operation/UpdateLockedSettings)
- [Get locked settings](/docs/api/rest/reference/account/ma/#operation/getAccountLockSettings)
- [Get indicators settings](/docs/api/rest/reference/iq/methods/#operation/accountIndicatorsSettings)
- [Update the account owner](/docs/api/rest/reference/account/methods/#operation/UpdateTheAccountOwner)
- [Upload virtual background files](/docs/api/rest/reference/account/ma/#operation/uploadVB)
- [Update account settings](/docs/api/rest/reference/account/methods/#operation/accountSettingsUpdate)
- [Get indicators settings [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/accountSettingsIndicatorsDeprecated)
- [Get an account's webinar registration settings](/docs/api/rest/reference/account/ma/#operation/accountSettingsRegistration)
- [Delete virtual background files](/docs/api/rest/reference/account/ma/#operation/delVB)
- [Update an account's webinar registration settings](/docs/api/rest/reference/account/ma/#operation/accountSettingsRegistrationUpdate)
- [Get account settings](/docs/api/rest/reference/account/ma/#operation/accountSettings)

## Billing

### billing:master

View and manage sub account's billing info

**Associated APIs:**

- [Subscribe an account to a plan](/docs/api/rest/reference/billing/ma/#operation/SubscribeAccountToAPlan)
- [Get invoice details](/docs/api/rest/reference/billing/ma/#operation/GetInvoiceDetails)
- [Cancel additional plans](/docs/api/rest/reference/billing/ma/#operation/CancelAdditionalPlans)
- [Get account plan information](/docs/api/rest/reference/billing/ma/#operation/GetAccountPlanInformation)
- [Generate sub accounts' billing invoice reports](/docs/api/rest/reference/billing/ma/#operation/generateSubInvoiceReport)
- [Get billing information](/docs/api/rest/reference/billing/ma/#operation/GetBillingInformation)
- [Delete subaccounts' billing invoice report](/docs/api/rest/reference/billing/ma/#operation/deleteBillingInvoiceReport)
- [Subscribe subaccount to an additional plan](/docs/api/rest/reference/billing/ma/#operation/SubscribeAccountToAnAdditionalPlan)
- [Update an account's additional plan](/docs/api/rest/reference/billing/ma/#operation/UpdateAnAccount'sAdditionalPlan)
- [Download an invoice file](/docs/api/rest/reference/billing/ma/#operation/downloadInvoicePDF)
- [Update a base plan](/docs/api/rest/reference/billing/ma/#operation/UpdateABasePlan)
- [List upcoming renewal accounts](/docs/api/rest/reference/billing/ma/#operation/Getupcomingrenewalaccounts)
- [List billing invoices](/docs/api/rest/reference/billing/ma/#operation/ListBillingInvoices)
- [List sub accounts' billing invoice reports](/docs/api/rest/reference/billing/ma/#operation/listSubInvoiceReport)
- [Download subaccounts' billing invoice reports](/docs/api/rest/reference/billing/ma/#operation/downloadBillingInvoiceReport)
- [Download an invoice file (v2)](/docs/api/rest/reference/billing/ma/#operation/downloadInvoicePDFFile)
- [Cancel a base plan](/docs/api/rest/reference/billing/ma/#operation/CancelABasePlan)
- [Update billing information](/docs/api/rest/reference/billing/ma/#operation/UpdateBillingInformation)
- [Get plan usage](/docs/api/rest/reference/billing/ma/#operation/GetPlanUsage)

## Calendar

### calendar:read

View calendar

**Associated APIs:**

- [Get the specified user calendar settings of the authenticated user](/docs/api/rest/reference/zoom-calendar/methods/#operation/Getsetting)
- [Get the color definitions for calendars and events](/docs/api/rest/reference/zoom-calendar/methods/#operation/Getcolor)
- [Query freebusy information for a set of calendars](/docs/api/rest/reference/zoom-calendar/methods/#operation/Queryfreebusy)
- [List ACL rules of specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Listacl)
- [List all user calendar settings of the authenticated user](/docs/api/rest/reference/zoom-calendar/methods/#operation/Listsettings)
- [Get a specified calendar from the user's own calendarList](/docs/api/rest/reference/zoom-calendar/methods/#operation/GetcalendarList)
- [Get the specified event on the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Getevent)
- [List events on the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Listevent)
- [List the calendars in the user's own calendarList](/docs/api/rest/reference/zoom-calendar/methods/#operation/ListcalendarList)
- [Get the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Getcalendar)
- [List all instances of the specified recurring event](/docs/api/rest/reference/zoom-calendar/methods/#operation/Instanceevent)
- [Get the specified ACL rule](/docs/api/rest/reference/zoom-calendar/methods/#operation/Getacl)

### calendar:read:admin

View calendar

**Associated APIs:**

- [Get the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Getcalendar)
- [Get the specified event on the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Getevent)
- [Query freebusy information for a set of calendars](/docs/api/rest/reference/zoom-calendar/methods/#operation/Queryfreebusy)
- [List ACL rules of specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Listacl)
- [Get the specified user calendar settings of the authenticated user](/docs/api/rest/reference/zoom-calendar/methods/#operation/Getsetting)
- [List all user calendar settings of the authenticated user](/docs/api/rest/reference/zoom-calendar/methods/#operation/Listsettings)
- [List all instances of the specified recurring event](/docs/api/rest/reference/zoom-calendar/methods/#operation/Instanceevent)
- [Get the color definitions for calendars and events](/docs/api/rest/reference/zoom-calendar/methods/#operation/Getcolor)
- [Get the specified ACL rule](/docs/api/rest/reference/zoom-calendar/methods/#operation/Getacl)
- [List events on the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Listevent)
- [Get a specified calendar from the user's own calendarList](/docs/api/rest/reference/zoom-calendar/methods/#operation/GetcalendarList)
- [List the calendars in the user's own calendarList](/docs/api/rest/reference/zoom-calendar/methods/#operation/ListcalendarList)

### calendar:write

Manage calendar

**Associated APIs:**

- [Insert an existing calendar to the user's own calendarList](/docs/api/rest/reference/zoom-calendar/methods/#operation/InsertcalendarList)
- [Insert a new event to the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Insertevent)
- [Quick add an event to the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Quickaddevent)
- [Delete a calendar owned by a user](/docs/api/rest/reference/zoom-calendar/methods/#operation/Deletecalendar)
- [Move the specified event from a calendar to another specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Moveevent)
- [Update the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Patchcalendar)
- [Import event to the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Importevent)
- [Create a new secondary calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Insertcalendar)
- [Create a new ACL rule](/docs/api/rest/reference/zoom-calendar/methods/#operation/Insertacl)
- [Delete an existing ACL rule](/docs/api/rest/reference/zoom-calendar/methods/#operation/Deleteacl)
- [Delete an existing calendar from the user's own calendarList](/docs/api/rest/reference/zoom-calendar/methods/#operation/DeletecalendarList)
- [Update the specified event on the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Patchevent)
- [Update the specified ACL rule](/docs/api/rest/reference/zoom-calendar/methods/#operation/Patchacl)
- [Update an existing calendar in the user's own calendarList](/docs/api/rest/reference/zoom-calendar/methods/#operation/PatchcalendarList)
- [Patch the specified user calendar settings of the authenticated user](/docs/api/rest/reference/zoom-calendar/methods/#operation/Patchsetting)
- [Delete an existing event from the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Deleteevent)

### calendar:write:admin

Manage calendar

**Associated APIs:**

- [Delete an existing ACL rule](/docs/api/rest/reference/zoom-calendar/methods/#operation/Deleteacl)
- [Create a new ACL rule](/docs/api/rest/reference/zoom-calendar/methods/#operation/Insertacl)
- [Delete an existing event from the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Deleteevent)
- [Quick add an event to the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Quickaddevent)
- [Delete an existing calendar from the user's own calendarList](/docs/api/rest/reference/zoom-calendar/methods/#operation/DeletecalendarList)
- [Update the specified event on the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Patchevent)
- [Insert an existing calendar to the user's own calendarList](/docs/api/rest/reference/zoom-calendar/methods/#operation/InsertcalendarList)
- [Insert a new event to the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Insertevent)
- [Create a new secondary calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Insertcalendar)
- [Update an existing calendar in the user's own calendarList](/docs/api/rest/reference/zoom-calendar/methods/#operation/PatchcalendarList)
- [Patch the specified user calendar settings of the authenticated user](/docs/api/rest/reference/zoom-calendar/methods/#operation/Patchsetting)
- [Import event to the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Importevent)
- [Update the specified ACL rule](/docs/api/rest/reference/zoom-calendar/methods/#operation/Patchacl)
- [Update the specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Patchcalendar)
- [Delete a calendar owned by a user](/docs/api/rest/reference/zoom-calendar/methods/#operation/Deletecalendar)
- [Move the specified event from a calendar to another specified calendar](/docs/api/rest/reference/zoom-calendar/methods/#operation/Moveevent)

## Chat

### chat:read

View Chat Message Info

**Associated APIs:**

- [List shared space members](/docs/api/rest/reference/chat/methods/#operation/listSharedSpaceMembers)
- [List shared spaces](/docs/api/rest/reference/chat/methods/#operation/listSharedSpaces)
- [List custom emojis](/docs/api/rest/reference/chat/methods/#operation/listCustomEmojis)
- [Get file info](/docs/api/rest/reference/chat/methods/#operation/getFileInfo)
- [List pinned history messages of channel](/docs/api/rest/reference/chat/methods/#operation/listChannelPinnedMessages)
- [Get a shared space](/docs/api/rest/reference/chat/methods/#operation/getASharedSpace)
- [List shared space channels](/docs/api/rest/reference/chat/methods/#operation/listSharedSpaceChannels)

### chat:read:admin

View Chat Message Info

**Associated APIs:**

- [List custom emojis](/docs/api/rest/reference/chat/methods/#operation/listCustomEmojis)
- [List shared space channels](/docs/api/rest/reference/chat/methods/#operation/listSharedSpaceChannels)
- [Get a shared space](/docs/api/rest/reference/chat/methods/#operation/getASharedSpace)
- [List shared space members](/docs/api/rest/reference/chat/methods/#operation/listSharedSpaceMembers)
- [List pinned history messages of channel](/docs/api/rest/reference/chat/methods/#operation/listChannelPinnedMessages)
- [List shared spaces](/docs/api/rest/reference/chat/methods/#operation/listSharedSpaces)

### chat:write

Manage Chat Message Info

**Associated APIs:**

- [Delete a shared space](/docs/api/rest/reference/chat/methods/#operation/deleteSpace)
- [Create a shared space](/docs/api/rest/reference/chat/methods/#operation/createSpace)
- [List shared space members](/docs/api/rest/reference/chat/methods/#operation/listSharedSpaceMembers)
- [Add a custom emoji](/docs/api/rest/reference/chat/methods/#operation/addACustomEmoji)
- [Demote shared space administrators to members](/docs/api/rest/reference/chat/methods/#operation/demoteSpaceAdmins)
- [List custom emojis](/docs/api/rest/reference/chat/methods/#operation/listCustomEmojis)
- [Promote shared space members to administrators](/docs/api/rest/reference/chat/methods/#operation/promoteSpaceMembers)
- [Remove members from a shared space](/docs/api/rest/reference/chat/methods/#operation/deleteSpaceMembers)
- [Delete a chat file](/docs/api/rest/reference/chat/methods/#operation/deleteChatFile)
- [Update shared space settings](/docs/api/rest/reference/chat/methods/#operation/updateSharedSpaceSettings)
- [Transfer shared space ownership](/docs/api/rest/reference/chat/methods/#operation/transferSpaceOwner)
- [Move shared space channels](/docs/api/rest/reference/chat/methods/#operation/updateSharedSpaceChannels)
- [List pinned history messages of channel](/docs/api/rest/reference/chat/methods/#operation/listChannelPinnedMessages)
- [Delete a custom emoji](/docs/api/rest/reference/chat/methods/#operation/DeleteCustomEmoji)
- [Get a shared space](/docs/api/rest/reference/chat/methods/#operation/getASharedSpace)
- [List shared space channels](/docs/api/rest/reference/chat/methods/#operation/listSharedSpaceChannels)
- [Perform operations on the message of channel](/docs/api/rest/reference/chat/methods/#operation/PerformMessageOfChannel)
- [Add members to a shared space](/docs/api/rest/reference/chat/methods/#operation/addSpaceMembers)
- [List shared spaces](/docs/api/rest/reference/chat/methods/#operation/listSharedSpaces)

### chat:write:admin

Manage Chat Message Info

**Associated APIs:**

- [List custom emojis](/docs/api/rest/reference/chat/methods/#operation/listCustomEmojis)
- [Create a shared space](/docs/api/rest/reference/chat/methods/#operation/createSpace)
- [Demote shared space administrators to members](/docs/api/rest/reference/chat/methods/#operation/demoteSpaceAdmins)
- [Add a custom emoji](/docs/api/rest/reference/chat/methods/#operation/addACustomEmoji)
- [List shared spaces](/docs/api/rest/reference/chat/methods/#operation/listSharedSpaces)
- [Promote shared space members to administrators](/docs/api/rest/reference/chat/methods/#operation/promoteSpaceMembers)
- [Update shared space settings](/docs/api/rest/reference/chat/methods/#operation/updateSharedSpaceSettings)
- [Remove members from a shared space](/docs/api/rest/reference/chat/methods/#operation/deleteSpaceMembers)
- [Delete a custom emoji](/docs/api/rest/reference/chat/methods/#operation/DeleteCustomEmoji)
- [Add members to a shared space](/docs/api/rest/reference/chat/methods/#operation/addSpaceMembers)
- [Get a shared space](/docs/api/rest/reference/chat/methods/#operation/getASharedSpace)
- [List shared space channels](/docs/api/rest/reference/chat/methods/#operation/listSharedSpaceChannels)
- [Delete a shared space](/docs/api/rest/reference/chat/methods/#operation/deleteSpace)
- [List shared space members](/docs/api/rest/reference/chat/methods/#operation/listSharedSpaceMembers)
- [Transfer shared space ownership](/docs/api/rest/reference/chat/methods/#operation/transferSpaceOwner)

### chat_channel:read

View current user's team chat channels

**Associated APIs:**

- [Get a channel](/docs/api/rest/reference/chat/methods/#operation/getUserLevelChannel)
- [List channel members](/docs/api/rest/reference/chat/methods/#operation/listChannelMembers)
- [List channel administrators](/docs/api/rest/reference/chat/methods/#operation/listChannelAdministrators)
- [List the members of a mention group](/docs/api/rest/reference/chat/methods/#operation/listTheMembersOfMentionGroup)
- [Search user's or account's channels](/docs/api/rest/reference/chat/methods/#operation/searchChannels)
- [List channel mention groups](/docs/api/rest/reference/chat/methods/#operation/getChannelMentionGroup)
- [List user's channels](/docs/api/rest/reference/chat/methods/#operation/getChannels)

### chat_channel:read:admin

View all users' team chat channels

**Associated APIs:**

- [List channel activity logs](/docs/api/rest/reference/chat/methods/#operation/listChannelActivityLogs)
- [List user's channels](/docs/api/rest/reference/chat/methods/#operation/getChannels)
- [List channel members (Groups)](/docs/api/rest/reference/chat/methods/#operation/listChannelMembersGroups)
- [Get a channel](/docs/api/rest/reference/chat/methods/#operation/getUserLevelChannel)
- [List channel mention groups](/docs/api/rest/reference/chat/methods/#operation/getChannelMentionGroup)
- [List channel members](/docs/api/rest/reference/chat/methods/#operation/listChannelMembers)
- [List channel administrators](/docs/api/rest/reference/chat/methods/#operation/listChannelAdministrators)
- [List account's public channels](/docs/api/rest/reference/chat/methods/#operation/getAccountChannels)
- [Search user's or account's channels](/docs/api/rest/reference/chat/methods/#operation/searchChannels)
- [Get retention policy of a channel](/docs/api/rest/reference/chat/methods/#operation/getChannelRetention)

### chat_channel:read:member

View team chat channels as a member

**Associated APIs:**

- [List the members of a mention group](/docs/api/rest/reference/chat/methods/#operation/listTheMembersOfMentionGroup)

### chat_channel:write

View and manage current user's team chat channels

**Associated APIs:**

- [List user's channels](/docs/api/rest/reference/chat/methods/#operation/getChannels)
- [Batch demote channel administrators](/docs/api/rest/reference/chat/methods/#operation/batchDemoteChannelAdministrators)
- [Leave a channel](/docs/api/rest/reference/chat/methods/#operation/leaveChannel)
- [Perform operations on channels](/docs/api/rest/reference/chat/methods/#operation/PerformOperationsOnChannels)
- [Join a channel](/docs/api/rest/reference/chat/methods/#operation/joinChannel)
- [Search user's or account's channels](/docs/api/rest/reference/chat/methods/#operation/searchChannels)
- [Add channel members to a mention group](/docs/api/rest/reference/chat/methods/#operation/addAChannelMembersToMentionGroup)
- [Update a channel](/docs/api/rest/reference/chat/methods/#operation/updateUserLevelChannel)
- [Delete a channel mention group](/docs/api/rest/reference/chat/methods/#operation/deleteAChannelMentionGroup)
- [List channel members](/docs/api/rest/reference/chat/methods/#operation/listChannelMembers)
- [Invite channel members](/docs/api/rest/reference/chat/methods/#operation/InviteUserLevelChannelMembers)
- [Batch delete channels](/docs/api/rest/reference/chat/methods/#operation/batchDeleteChannelsAccountLevel)
- [Update a channel mention group information](/docs/api/rest/reference/chat/methods/#operation/updateChannelMentionGroup)
- [Create a channel mention group](/docs/api/rest/reference/chat/methods/#operation/createChannelMentionGroup)
- [Promote channel members to administrators](/docs/api/rest/reference/chat/methods/#operation/promoteChannelMembersAsAdmin)
- [Batch remove members from a user's channel](/docs/api/rest/reference/chat/methods/#operation/batchRemoveUserChannelMembers)
- [Get a channel](/docs/api/rest/reference/chat/methods/#operation/getUserLevelChannel)
- [Delete a channel](/docs/api/rest/reference/chat/methods/#operation/deleteChannel)
- [Batch remove members from a channel](/docs/api/rest/reference/chat/methods/#operation/batchRemoveChannelMembers)
- [Remove a member](/docs/api/rest/reference/chat/methods/#operation/removeAUserLevelChannelMember)
- [Create a channel](/docs/api/rest/reference/chat/methods/#operation/createChannel)
- [Remove channel mention group members](/docs/api/rest/reference/chat/methods/#operation/removeChannelMentionGroupMembers)

### chat_channel:write:admin

View and manage all users' team chat channels

**Associated APIs:**

- [Get a channel](/docs/api/rest/reference/chat/methods/#operation/getChannel)
- [Update a channel](/docs/api/rest/reference/chat/methods/#operation/updateChannel)
- [Batch remove members from a channel](/docs/api/rest/reference/chat/methods/#operation/batchRemoveChannelMembers)
- [Delete a channel](/docs/api/rest/reference/chat/methods/#operation/deleteChannel)
- [List channel members](/docs/api/rest/reference/chat/methods/#operation/listUserLevelChannelMembers)
- [Get retention policy of a channel](/docs/api/rest/reference/chat/methods/#operation/getChannelRetention)
- [Remove a member](/docs/api/rest/reference/chat/methods/#operation/removeAChannelMember)
- [List the members of a mention group](/docs/api/rest/reference/chat/methods/#operation/listTheMembersOfMentionGroup)
- [Update retention policy of a channel](/docs/api/rest/reference/chat/methods/#operation/updateChannelRetention)
- [Create a channel](/docs/api/rest/reference/chat/methods/#operation/createChannel)
- [Join a channel](/docs/api/rest/reference/chat/methods/#operation/joinChannel)
- [Remove channel mention group members](/docs/api/rest/reference/chat/methods/#operation/removeChannelMentionGroupMembers)
- [Search user's or account's channels](/docs/api/rest/reference/chat/methods/#operation/searchChannels)
- [Invite channel members (Groups)](/docs/api/rest/reference/chat/methods/#operation/inviteChannelMembersGroups)
- [Invite channel members](/docs/api/rest/reference/chat/methods/#operation/InviteUserLevelChannelMembers)
- [Batch demote channel administrators](/docs/api/rest/reference/chat/methods/#operation/batchDemoteChannelAdministrators)
- [List channel members (Groups)](/docs/api/rest/reference/chat/methods/#operation/listChannelMembersGroups)
- [Leave a channel](/docs/api/rest/reference/chat/methods/#operation/leaveChannel)
- [Remove a member (group)](/docs/api/rest/reference/chat/methods/#operation/removeAMemberGroup)
- [Perform operations on channels](/docs/api/rest/reference/chat/methods/#operation/PerformOperationsOnChannels)
- [Add channel members to a mention group](/docs/api/rest/reference/chat/methods/#operation/addAChannelMembersToMentionGroup)
- [List user's channels](/docs/api/rest/reference/chat/methods/#operation/getChannels)
- [Delete a channel mention group](/docs/api/rest/reference/chat/methods/#operation/deleteAChannelMentionGroup)
- [List account's public channels](/docs/api/rest/reference/chat/methods/#operation/getAccountChannels)
- [Batch delete channels](/docs/api/rest/reference/chat/methods/#operation/batchDeleteChannelsAccountLevel)
- [Update a channel mention group information](/docs/api/rest/reference/chat/methods/#operation/updateChannelMentionGroup)
- [Promote channel members to administrators](/docs/api/rest/reference/chat/methods/#operation/promoteChannelMembersAsAdmin)
- [Create a channel mention group](/docs/api/rest/reference/chat/methods/#operation/createChannelMentionGroup)
- [Batch remove members from a user's channel](/docs/api/rest/reference/chat/methods/#operation/batchRemoveUserChannelMembers)

### chat_contact:read

View current user's team chat contact information

**Associated APIs:**

- [Get user's contact details](/docs/api/rest/reference/chat/methods/#operation/getUserContact)
- [List user's contacts](/docs/api/rest/reference/chat/methods/#operation/getUserContacts)

### chat_contact:write

Send Contact Invitation

**Associated APIs:**

- [Send new contact invitation](/docs/api/rest/reference/chat/methods/#operation/sendNewContactInvitation)

### chat_contact:write:admin

Send contact invitation

**Associated APIs:**

- [Send new contact invitation](/docs/api/rest/reference/chat/methods/#operation/sendNewContactInvitation)

### chat_event:write

Manage your chat event info

**Associated APIs:**

- [Star or unstar a channel or contact user](/docs/api/rest/reference/chat/methods/#operation/starUnstarChannelContact)

### chat_event:write:admin

Manage account's chat event info

**Associated APIs:**

- [Star or unstar a channel or contact user](/docs/api/rest/reference/chat/methods/#operation/starUnstarChannelContact)

### chat_history_legal_hold:read:admin

View Chat History Legal Hold Info

**Associated APIs:**

- [List legal hold files by given matter](/docs/api/rest/reference/chat/methods/#operation/listLegalHoldFiles)
- [Download legal hold files for given matter](/docs/api/rest/reference/chat/methods/#operation/downloadLegalHoldFiles)
- [List legal hold matters](/docs/api/rest/reference/chat/methods/#operation/listLegalHoldMatters)

### chat_history_legal_hold:write:admin

Manage Chat History Legal Hold Info

**Associated APIs:**

- [Update legal hold matter](/docs/api/rest/reference/chat/methods/#operation/updateLegalHoldMatter)
- [List legal hold files by given matter](/docs/api/rest/reference/chat/methods/#operation/listLegalHoldFiles)
- [Download legal hold files for given matter](/docs/api/rest/reference/chat/methods/#operation/downloadLegalHoldFiles)
- [List legal hold matters](/docs/api/rest/reference/chat/methods/#operation/listLegalHoldMatters)
- [Delete legal hold matters](/docs/api/rest/reference/chat/methods/#operation/deleteLegalHoldMatters)
- [Add a legal hold matter](/docs/api/rest/reference/chat/methods/#operation/addLegalHoldMatter)

### chat_message:read

View current user's team chat messages

**Associated APIs:**

- [Get a forwarded message](/docs/api/rest/reference/chat/methods/#operation/getForwardedMessage)
- [Retrieve a thread](/docs/api/rest/reference/chat/methods/#operation/retrieveThread)
- [Get a message](/docs/api/rest/reference/chat/methods/#operation/getChatMessage)
- [List reminders](/docs/api/rest/reference/chat/methods/#operation/listReminders)
- [List bookmarks](/docs/api/rest/reference/chat/methods/#operation/fetchBookmarks)
- [List a user's chat sessions](/docs/api/rest/reference/chat/methods/#operation/getChatSessions)
- [List scheduled messages](/docs/api/rest/reference/chat/methods/#operation/listScheduledMessages)
- [List user's chat messages](/docs/api/rest/reference/chat/methods/#operation/getChatMessages)

### chat_message:read:admin

View all users' team chat messages

**Associated APIs:**

- [Get a message](/docs/api/rest/reference/chat/methods/#operation/getChatMessage)
- [Retrieve a thread](/docs/api/rest/reference/chat/methods/#operation/retrieveThread)
- [List user's chat messages](/docs/api/rest/reference/chat/methods/#operation/getChatMessages)
- [Get a forwarded message](/docs/api/rest/reference/chat/methods/#operation/getForwardedMessage)
- [List a user's chat sessions](/docs/api/rest/reference/chat/methods/#operation/getChatSessions)

### chat_message:write

View and manage current user's team chat messages

**Associated APIs:**

- [Mark message read or unread](/docs/api/rest/reference/chat/methods/#operation/markMessage)
- [Create a reminder message](/docs/api/rest/reference/chat/methods/#operation/createReminderForMessage)
- [Send a chat file](/docs/api/rest/reference/chat/methods/#operation/sendChatFile)
- [Send a chat message](/docs/api/rest/reference/chat/methods/#operation/sendaChatMessage)
- [React to a chat message](/docs/api/rest/reference/chat/methods/#operation/reactMessage)
- [Get a message](/docs/api/rest/reference/chat/methods/#operation/getChatMessage)
- [List bookmarks](/docs/api/rest/reference/chat/methods/#operation/fetchBookmarks)
- [Add or remove a bookmark](/docs/api/rest/reference/chat/methods/#operation/addOrRemoveABookmark)
- [Update a message](/docs/api/rest/reference/chat/methods/#operation/editMessage)
- [Delete a reminder for a message](/docs/api/rest/reference/chat/methods/#operation/deleteReminderForMessage)
- [Delete a scheduled message](/docs/api/rest/reference/chat/methods/#operation/deleteScheduleMessage)
- [Delete a message](/docs/api/rest/reference/chat/methods/#operation/deleteChatMessage)
- [Upload a chat file](/docs/api/rest/reference/chat/methods/#operation/uploadAChatFile)
- [List scheduled messages](/docs/api/rest/reference/chat/methods/#operation/listScheduledMessages)
- [List user's chat messages](/docs/api/rest/reference/chat/methods/#operation/getChatMessages)
- [Get a forwarded message](/docs/api/rest/reference/chat/methods/#operation/getForwardedMessage)

### chat_message:write:admin

View and manage all users' team chat messages

**Associated APIs:**

- [Get a forwarded message](/docs/api/rest/reference/chat/methods/#operation/getForwardedMessage)
- [Mark message read or unread](/docs/api/rest/reference/chat/methods/#operation/markMessage)
- [React to a chat message](/docs/api/rest/reference/chat/methods/#operation/reactMessage)
- [Delete a message](/docs/api/rest/reference/chat/methods/#operation/deleteChatMessage)
- [Send a chat message](/docs/api/rest/reference/chat/methods/#operation/sendaChatMessage)
- [Update a message](/docs/api/rest/reference/chat/methods/#operation/editMessage)
- [Get a message](/docs/api/rest/reference/chat/methods/#operation/getChatMessage)
- [Send a chat file](/docs/api/rest/reference/chat/methods/#operation/sendChatFile)
- [List user's chat messages](/docs/api/rest/reference/chat/methods/#operation/getChatMessages)
- [Upload a chat file](/docs/api/rest/reference/chat/methods/#operation/uploadAChatFile)

### chat_migration:read:admin

View information about a chat history migration

**Associated APIs:**

- [Get migrated Zoom user IDs](/docs/api/rest/reference/chat/methods/#operation/getMigrationUsersMapping)
- [Get migrated Zoom channel IDs](/docs/api/rest/reference/chat/methods/#operation/getMigrationChannelsMapping)

### chat_migration:write:admin

Migrate chat history from another vendor

**Associated APIs:**

- [Migrate channel members](/docs/api/rest/reference/chat/methods/#operation/MigrateChannelMembers)
- [Migrate 1:1 conversation or channel operations](/docs/api/rest/reference/chat/methods/#operation/Migrate1:1ConversationOrChannelOperations)
- [Migrate a chat channel](/docs/api/rest/reference/chat/methods/#operation/MigrateAChatChannel)
- [Migrate chat message reactions](/docs/api/rest/reference/chat/methods/#operation/MigrateChatMessageReactions)
- [Migrate chat messages](/docs/api/rest/reference/chat/methods/#operation/MigrateChatMessages)

### imchat:bot

Enable Chatbot within Zoom Team Chat Client

**Associated APIs:**

- [Delete a Chatbot message](/docs/api/rest/reference/chatbot/methods/#operation/deleteAChatbotMessage)
- [Send Chatbot messages](/docs/api/rest/reference/chatbot/methods/#operation/sendChatbot)
- [Link Unfurls](/docs/api/rest/reference/chatbot/methods/#operation/unfurlingLink)
- [Edit a Chatbot message](/docs/api/rest/reference/chatbot/methods/#operation/editChatbotMessage)

### imchat:read:admin

View all users history and channels

**Associated APIs:**

- [Get chat message reports](/docs/api/rest/reference/chat/methods/#operation/reportChatMessages)
- [Get chat sessions reports](/docs/api/rest/reference/chat/methods/#operation/reportChatSessions)

### imchat:write

Send a team chat message to a Zoom Team Chat user or channel

**Associated APIs:**

- [Send IM messages](/docs/api/rest/reference/chat/methods/#operation/sendimmessages)

## Clips

### clips:read

View your clips information

**Associated APIs:**

- [List clip comments](/docs/api/rest/reference/clips/methods/#operation/Listclipcomments)
- [Get collaborators of a clip](/docs/api/rest/reference/clips/methods/#operation/GetClipCollaborators)
- [Download a clip](/docs/api/rest/reference/clips/methods/#operation/downloadClip)
- [Get a clip](/docs/api/rest/reference/clips/methods/#operation/GetClipById)
- [List all clips](/docs/api/rest/reference/clips/methods/#operation/GetUserClips)

### clips:read:admin

View your clips information

**Associated APIs:**

- [List clip comments](/docs/api/rest/reference/clips/methods/#operation/Listclipcomments)
- [Get collaborators of a clip](/docs/api/rest/reference/clips/methods/#operation/GetClipCollaborators)
- [Download a clip](/docs/api/rest/reference/clips/methods/#operation/downloadClip)
- [Transfer task status check](/docs/api/rest/reference/clips/methods/#operation/Transfertaskstatuscheck)
- [Get a clip](/docs/api/rest/reference/clips/methods/#operation/GetClipById)
- [List all clips](/docs/api/rest/reference/clips/methods/#operation/GetUserClips)

### clips:write

Manage your clips information

**Associated APIs:**

- [Delete a clip(soft delete)](/docs/api/rest/reference/clips/methods/#operation/DeleteClip)
- [Remove the collaborator from a clip](/docs/api/rest/reference/clips/methods/#operation/DeleteCollaborator)
- [Initiate and complete the multipart file upload for a clip](/docs/api/rest/reference/clips/methods/#operation/InitiateAndCompleteAClipMultipartUpload.)
- [Upload clip multipart files](/docs/api/rest/reference/clips/methods/#operation/UploadIqMultipartClipFile)
- [Delete a comment](/docs/api/rest/reference/clips/methods/#operation/Deleteacomment)
- [Upload clip file](/docs/api/rest/reference/clips/methods/#operation/UploadClipFile)

### clips:write:admin

Manage your clips information

**Associated APIs:**

- [Transfer clips owner](/docs/api/rest/reference/clips/methods/#operation/Transferclipsowner)
- [Remove the collaborator from a clip](/docs/api/rest/reference/clips/methods/#operation/DeleteCollaborator)
- [Initiate and complete the multipart file upload for a clip](/docs/api/rest/reference/clips/methods/#operation/InitiateAndCompleteAClipMultipartUpload.)
- [Upload clip file](/docs/api/rest/reference/clips/methods/#operation/UploadClipFile)
- [Delete a clip(soft delete)](/docs/api/rest/reference/clips/methods/#operation/DeleteClip)
- [Delete a comment](/docs/api/rest/reference/clips/methods/#operation/Deleteacomment)
- [Upload clip multipart files](/docs/api/rest/reference/clips/methods/#operation/UploadIqMultipartClipFile)

## Conference Room Connector (CRC)

### apiconnector:master

This scope allows an app to view and manage sub account’s API Connector information

**Associated APIs:**

- [List API Connectors](/docs/api/rest/reference/crc/ma/#operation/GetListAPIConnectors)
- [Get an API Connector](/docs/api/rest/reference/crc/ma/#operation/GetAPIConnector)
- [Update an API Connector](/docs/api/rest/reference/crc/ma/#operation/UpdateAPIConnector)
- [Create an API Connector](/docs/api/rest/reference/crc/ma/#operation/CreateAPIConnector)
- [Update an API Connector's private key](/docs/api/rest/reference/crc/ma/#operation/UpdateAPIConnectorPrivateKey)
- [Get an API Connector's private key](/docs/api/rest/reference/crc/ma/#operation/GetanAPIConnector'sprivatekey)
- [Delete an API Connector](/docs/api/rest/reference/crc/ma/#operation/DeleteAPIConnector)

### apiconnector:read:admin

This scope allow an app to view all API Connector information

**Associated APIs:**

- [Get an API Connector](/docs/api/rest/reference/crc/methods/#operation/GetAPIConnector)
- [List API Connectors](/docs/api/rest/reference/crc/methods/#operation/GetListAPIConnectors)
- [Get an API Connector's private key](/docs/api/rest/reference/crc/methods/#operation/GetanAPIConnector'sprivatekey)

### apiconnector:write:admin

This scope allow an app to view and manage all API Connector information

**Associated APIs:**

- [Update an API Connector](/docs/api/rest/reference/crc/methods/#operation/UpdateAPIConnector)
- [Delete an API Connector](/docs/api/rest/reference/crc/methods/#operation/DeleteAPIConnector)
- [Update an API Connector's private key](/docs/api/rest/reference/crc/methods/#operation/UpdateAPIConnectorPrivateKey)
- [Create an API Connector](/docs/api/rest/reference/crc/methods/#operation/CreateAPIConnector)

### crc:master

View and manage sub account's CRC configuration

**Associated APIs:**

- [Get participant identifier code](/docs/api/rest/reference/crc/methods/#operation/get_participant_identifier_code)

### crc:read:admin

View and manage CRC configuration

**Associated APIs:**

- [Get participant identifier code](/docs/api/rest/reference/crc/methods/#operation/get_participant_identifier_code)

### crc_account:master

View and manage all sub account's Cisco/Polycom room account setting

**Associated APIs:**

- [Get Cisco/Polycom Room Account Setting](/docs/api/rest/reference/crc/ma/#operation/getCiscoPolycomRoomAccountSetting)
- [Update Cisco/Polycom Room Account Setting](/docs/api/rest/reference/crc/ma/#operation/UpdateCiscoPolycomRoomAccountSetting)

### crc_account:read:admin

View Cisco/Polycom rooms account setting

**Associated APIs:**

- [Get Cisco/Polycom Room Account Setting](/docs/api/rest/reference/crc/methods/#operation/getCiscoPolycomRoomAccountSetting)

### crc_account:write:admin

View and manage Cisco/Polycom rooms account setting

**Associated APIs:**

- [Update Cisco/Polycom Room Account Setting](/docs/api/rest/reference/crc/methods/#operation/UpdateCiscoPolycomRoomAccountSetting)

### crc_rooms:master

View and manage sub account’s managed Cisco and Polycom rooms information

**Associated APIs:**

- [Delete a room template](/docs/api/rest/reference/crc/ma/#operation/Deletearoomtemplate)
- [Update a Managed Room](/docs/api/rest/reference/crc/ma/#operation/UpdateaManagedRoom)
- [Update a Room Template](/docs/api/rest/reference/crc/ma/#operation/UpdateaRoomTemplate)
- [Create a Managed Room](/docs/api/rest/reference/crc/ma/#operation/CreateaManagedRoom)
- [Get a Managed Room](/docs/api/rest/reference/crc/ma/#operation/GetaManagedRoom)
- [Get a Room Template](/docs/api/rest/reference/crc/ma/#operation/GetaRoomTemplate)
- [List Room Templates](/docs/api/rest/reference/crc/ma/#operation/ListRoomTemplates)
- [Delete a managed room](/docs/api/rest/reference/crc/ma/#operation/Deleteamanagedroom)
- [List Managed Rooms](/docs/api/rest/reference/crc/ma/#operation/ListManagedRooms)
- [Create a Room Template](/docs/api/rest/reference/crc/ma/#operation/CreateaRoomTemplate)

### crc_rooms:read:admin

View all managed Cisco and Polycom rooms information

**Associated APIs:**

- [Get a Room Template](/docs/api/rest/reference/crc/methods/#operation/GetaRoomTemplate)
- [List Managed Rooms](/docs/api/rest/reference/crc/methods/#operation/ListManagedRooms)
- [List Room Templates](/docs/api/rest/reference/crc/methods/#operation/ListRoomTemplates)
- [Get a Managed Room](/docs/api/rest/reference/crc/methods/#operation/GetaManagedRoom)

### crc_rooms:write:admin

View and manage all managed Cisco and Polycom rooms information

**Associated APIs:**

- [Delete a room template](/docs/api/rest/reference/crc/methods/#operation/Deletearoomtemplate)
- [Update a Room Template](/docs/api/rest/reference/crc/methods/#operation/UpdateaRoomTemplate)
- [Create a Room Template](/docs/api/rest/reference/crc/methods/#operation/CreateaRoomTemplate)
- [Create a Managed Room](/docs/api/rest/reference/crc/methods/#operation/CreateaManagedRoom)
- [Delete a managed room](/docs/api/rest/reference/crc/methods/#operation/Deleteamanagedroom)
- [Update a Managed Room](/docs/api/rest/reference/crc/methods/#operation/UpdateaManagedRoom)

## Contact Center

### contact_center_attachment:read:admin

View your contact center attachment information

**Associated APIs:**

- [Get an engagement's attachments](/docs/api/rest/reference/contact-center/methods/#operation/ListAttachments)

### contact_center_flow:write:admin

flow write

**Associated APIs:**

- [Delete a flow](/docs/api/rest/reference/contact-center/methods/#operation/DeleteFlow)
- [Edit a flow](/docs/api/rest/reference/contact-center/methods/#operation/EditFlow)
- [Publish a flow](/docs/api/rest/reference/contact-center/methods/#operation/PublishFlow)
- [Remove flow entry points](/docs/api/rest/reference/contact-center/methods/#operation/RemoveFlowEntryPoints)
- [Import a flow](/docs/api/rest/reference/contact-center/methods/#operation/ImportFlow)
- [Add flow entry points](/docs/api/rest/reference/contact-center/methods/#operation/AddFlowEntryPoints)

### contact_center_messaging:read:admin

Get message

**Associated APIs:**

- [List work item message history](/docs/api/rest/reference/contact-center/methods/#operation/getWorkItemMessageHistory)
- [List email message history](/docs/api/rest/reference/contact-center/methods/#operation/getEmailMessageHistory)
- [List message history](/docs/api/rest/reference/contact-center/methods/#operation/getMessageHistory)

### contact_center_messaging:write:admin

send message

**Associated APIs:**

- [Send a message](/docs/api/rest/reference/contact-center/methods/#operation/SendaMessage)

### contact_center_routing_profile:write:admin

Edit agent routing profile.

**Associated APIs:**

- [Update a consumer routing profile's details](/docs/api/rest/reference/contact-center/methods/#operation/Updateaconsumerroutingprofile'sdetails)
- [Delete an agent routing profile](/docs/api/rest/reference/contact-center/methods/#operation/Deleteanagentroutingprofile)
- [Create an agent routing profile](/docs/api/rest/reference/contact-center/methods/#operation/Createanagentroutingprofile)
- [Update an agent routing profile's details](/docs/api/rest/reference/contact-center/methods/#operation/Updateanagentroutingprofile'sdetails)
- [Delete a consumer routing profile](/docs/api/rest/reference/contact-center/methods/#operation/Deleteaconsumerroutingprofile)
- [Create a consumer routing profile](/docs/api/rest/reference/contact-center/methods/#operation/Createaconsumerroutingprofile)

### contact_center_team:read:admin

View your contact center team information

**Associated APIs:**

- [List teams](/docs/api/rest/reference/contact-center/methods/#operation/listTeams)
- [List team's parent teams](/docs/api/rest/reference/contact-center/methods/#operation/getTeamParentTeams)
- [Get a team](/docs/api/rest/reference/contact-center/methods/#operation/getTeamDetail)
- [List team supervisors](/docs/api/rest/reference/contact-center/methods/#operation/listTeamSupervisors)
- [List a team's child teams](/docs/api/rest/reference/contact-center/methods/#operation/getTeamChildTeams)
- [List team agents](/docs/api/rest/reference/contact-center/methods/#operation/listTeamAgents)

### contact_center_team:write:admin

Manage your contact center team information

**Associated APIs:**

- [Create a team](/docs/api/rest/reference/contact-center/methods/#operation/CreateTeam)
- [Assign team supervisors](/docs/api/rest/reference/contact-center/methods/#operation/assignTeamSupervisors)
- [Assign team agents](/docs/api/rest/reference/contact-center/methods/#operation/assignTeamAgents)
- [Delete a team](/docs/api/rest/reference/contact-center/methods/#operation/deleteTeam)
- [Unassign team agents](/docs/api/rest/reference/contact-center/methods/#operation/unassignTeamAgents)
- [Update a team](/docs/api/rest/reference/contact-center/methods/#operation/Updateateam)
- [Move a team](/docs/api/rest/reference/contact-center/methods/#operation/moveTeam)
- [Unassign team supervisors](/docs/api/rest/reference/contact-center/methods/#operation/unassignTeamSupervisors)

### contact_center_user_template:read:admin

View all contact center user template’s details.

**Associated APIs:**

- [Get a user template](/docs/api/rest/reference/contact-center/methods/#operation/Getanusertemplate)

### contact_center_user_template:write:admin

View and manage all contact center user template's details.

**Associated APIs:**

- [Update a user template](/docs/api/rest/reference/contact-center/methods/#operation/updateAUserTemplate)
- [Create a user template](/docs/api/rest/reference/contact-center/methods/#operation/createAUserTemplate)
- [Delete a user template](/docs/api/rest/reference/contact-center/methods/#operation/deleteAUserTemplate)

## ContactCenter

### contact_center_asset_library:read:admin

View your contact center asset library information

**Associated APIs:**

- [List assets](/docs/api/rest/reference/contact-center/methods/#operation/listAssets)
- [List asset categories](/docs/api/rest/reference/contact-center/methods/#operation/listAssetCategories)
- [Get an asset](/docs/api/rest/reference/contact-center/methods/#operation/getAnAsset)
- [Get an asset category](/docs/api/rest/reference/contact-center/methods/#operation/getAnAssetCategory)

### contact_center_asset_library:write:admin

Manage your contact center asset library information

**Associated APIs:**

- [Create an asset](/docs/api/rest/reference/contact-center/methods/#operation/createAnAsset)
- [Delete an asset](/docs/api/rest/reference/contact-center/methods/#operation/deleteAnAsset)
- [Update an asset](/docs/api/rest/reference/contact-center/methods/#operation/updateAnAsset)
- [Delete an asset category](/docs/api/rest/reference/contact-center/methods/#operation/deleteAnAssetCategory)
- [Create an asset category](/docs/api/rest/reference/contact-center/methods/#operation/createAnAssetCategory)
- [Update an asset category](/docs/api/rest/reference/contact-center/methods/#operation/updateAnAssetCategory)
- [Delete asset items](/docs/api/rest/reference/contact-center/methods/#operation/Deleteassetitems)
- [Duplicate an asset](/docs/api/rest/reference/contact-center/methods/#operation/duplicateAnAsset)

### contact_center_contact:read:admin

View address book information

**Associated APIs:**

- [List address books](/docs/api/rest/reference/contact-center/methods/#operation/listAddressBooks)
- [Get an address book unit](/docs/api/rest/reference/contact-center/methods/#operation/getUnit)
- [List address book units](/docs/api/rest/reference/contact-center/methods/#operation/listUnits)
- [List a contact's custom fields](/docs/api/rest/reference/contact-center/methods/#operation/ListContactCustomFields)
- [List an address book's custom fields](/docs/api/rest/reference/contact-center/methods/#operation/Listaddressbookcustomfields)
- [Get an address book](/docs/api/rest/reference/contact-center/methods/#operation/getAddressBook)
- [Get an address book contact](/docs/api/rest/reference/contact-center/methods/#operation/getContact)
- [List address book contacts](/docs/api/rest/reference/contact-center/methods/#operation/listContacts)
- [Get an address book's custom field](/docs/api/rest/reference/contact-center/methods/#operation/Getaaddressbookcustomfield)

### contact_center_contact:write:admin

Update address book information

**Associated APIs:**

- [Update an address book unit](/docs/api/rest/reference/contact-center/methods/#operation/updateUnit)
- [Update an address book contact](/docs/api/rest/reference/contact-center/methods/#operation/updateContact)
- [Update an address book custom field](/docs/api/rest/reference/contact-center/methods/#operation/Updateacustomfield)
- [Create an address book contact](/docs/api/rest/reference/contact-center/methods/#operation/createContact)
- [Create an address book unit](/docs/api/rest/reference/contact-center/methods/#operation/createUnit)
- [Create an address book custom field](/docs/api/rest/reference/contact-center/methods/#operation/Createacustomfield)
- [Delete an address book contact](/docs/api/rest/reference/contact-center/methods/#operation/contactDelete)
- [Delete an address book custom field](/docs/api/rest/reference/contact-center/methods/#operation/Deleteancustomfield)
- [Delete an address book unit](/docs/api/rest/reference/contact-center/methods/#operation/deleteUnit)
- [Delete an address book](/docs/api/rest/reference/contact-center/methods/#operation/deleteAddressBook)
- [Create an address book](/docs/api/rest/reference/contact-center/methods/#operation/createAddressBook)
- [Update an address book](/docs/api/rest/reference/contact-center/methods/#operation/updateAddressBook)

### contact_center_disposition:read:admin

View your contact center disposition information

**Associated APIs:**

- [Get a disposition set](/docs/api/rest/reference/contact-center/methods/#operation/getSet)
- [List disposition sets](/docs/api/rest/reference/contact-center/methods/#operation/listSets)
- [Get a disposition](/docs/api/rest/reference/contact-center/methods/#operation/getDisposition)
- [List dispositions](/docs/api/rest/reference/contact-center/methods/#operation/listDispositions)

### contact_center_disposition:write:admin

Manage your contact center disposition information

**Associated APIs:**

- [Create a disposition set](/docs/api/rest/reference/contact-center/methods/#operation/createSet)
- [Delete a disposition](/docs/api/rest/reference/contact-center/methods/#operation/deleteDisposition)
- [Update a disposition](/docs/api/rest/reference/contact-center/methods/#operation/updateDisposition)
- [Delete a disposition set](/docs/api/rest/reference/contact-center/methods/#operation/deleteSet)
- [Update a disposition set](/docs/api/rest/reference/contact-center/methods/#operation/updateSet)
- [Create a disposition](/docs/api/rest/reference/contact-center/methods/#operation/createDisposition)

### contact_center_engagement:read:admin

View all contact center engagement information

**Associated APIs:**

- [Poll an engagement recording's status](/docs/api/rest/reference/contact-center/methods/#operation/EngagementRecordingStatus)
- [Get an engagement's survey](/docs/api/rest/reference/contact-center/methods/#operation/getEngagementSurvey)

### contact_center_engagement:write:admin

Manage all contact center engagement information

**Associated APIs:**

- [Control an engagement's recording](/docs/api/rest/reference/contact-center/methods/#operation/engagementRecordingControl)
- [Update an engagement](/docs/api/rest/reference/contact-center/methods/#operation/updateEngagement)
- [Start an engagement](/docs/api/rest/reference/contact-center/methods/#operation/Startworkitemengagement)

### contact_center_flow:read:admin

View all contact center flow information

**Associated APIs:**

- [List the closures' flows](/docs/api/rest/reference/contact-center/methods/#operation/listClosureSetFlows)
- [List flows](/docs/api/rest/reference/contact-center/methods/#operation/listFlows)
- [Export a flow](/docs/api/rest/reference/contact-center/methods/#operation/ExportFlow)
- [List entry points](/docs/api/rest/reference/contact-center/methods/#operation/ListentryPoints)
- [List flow's entry points](/docs/api/rest/reference/contact-center/methods/#operation/ListFlowEntryPoints)
- [Get a flow](/docs/api/rest/reference/contact-center/methods/#operation/getAFlow)
- [List the business hours' flows](/docs/api/rest/reference/contact-center/methods/#operation/listBusinessHourFlows)

### contact_center_inbox:read:admin

View all contact center inbox information

**Associated APIs:**

- [List an inbox's messages](/docs/api/rest/reference/contact-center/methods/#operation/listInboxMessages)
- [Get an inbox](/docs/api/rest/reference/contact-center/methods/#operation/getInbox)
- [List inboxes](/docs/api/rest/reference/contact-center/methods/#operation/listInbox)
- [Get inbox email notification list](/docs/api/rest/reference/contact-center/methods/#operation/Getinboxemailnotificationlist)
- [List an account's inbox messages](/docs/api/rest/reference/contact-center/methods/#operation/listInboxesMessages)

### contact_center_inbox:write:admin

Manage all contact center inbox information

**Associated APIs:**

- [Update an inbox](/docs/api/rest/reference/contact-center/methods/#operation/inboxUpdate)
- [Delete an inbox's messages](/docs/api/rest/reference/contact-center/methods/#operation/inboxMessagesDelete)
- [Delete inboxes](/docs/api/rest/reference/contact-center/methods/#operation/inboxesDelete)
- [Update an inbox email notification](/docs/api/rest/reference/contact-center/methods/#operation/Updateaninboxemailnotification)
- [Create an inbox](/docs/api/rest/reference/contact-center/methods/#operation/inboxCreate)
- [Delete inbox messages](/docs/api/rest/reference/contact-center/methods/#operation/inboxesMessagesDelete)
- [Delete an inbox message](/docs/api/rest/reference/contact-center/methods/#operation/inboxMessageDelete)

### contact_center_note:read:admin

View all contact center note information

**Associated APIs:**

- [List notes](/docs/api/rest/reference/contact-center/methods/#operation/notes)
- [Get a note](/docs/api/rest/reference/contact-center/methods/#operation/getNote)
- [List engagement notes](/docs/api/rest/reference/contact-center/methods/#operation/engagementNotes)

### contact_center_note:write

Manage all contact center note information

**Associated APIs:**

- [Update a note](/docs/api/rest/reference/contact-center/methods/#operation/noteUpdate)

### contact_center_operating_hours:read:admin

View all contact center operating hours information

**Associated APIs:**

- [List business hours](/docs/api/rest/reference/contact-center/methods/#operation/listBusinessHours)
- [Get a closure set](/docs/api/rest/reference/contact-center/methods/#operation/getAClosureSet)
- [List closures](/docs/api/rest/reference/contact-center/methods/#operation/listClosures)
- [Get business hours](/docs/api/rest/reference/contact-center/methods/#operation/getABusinessHour)

### contact_center_operating_hours:write:admin

Manage all contact center operating hours information

**Associated APIs:**

- [Create business hours](/docs/api/rest/reference/contact-center/methods/#operation/businessHourCreate)
- [Delete business hours](/docs/api/rest/reference/contact-center/methods/#operation/businessHourDelete)
- [Update business hours](/docs/api/rest/reference/contact-center/methods/#operation/businessHourUpdate)
- [Create a closure set](/docs/api/rest/reference/contact-center/methods/#operation/closuresSetCreate)
- [Delete a closure set](/docs/api/rest/reference/contact-center/methods/#operation/closureSetDelete)
- [Update a closure set](/docs/api/rest/reference/contact-center/methods/#operation/closureSetUpdate)

### contact_center_operation_logs:read:admin

Read permission for Operation logs

**Associated APIs:**

- [List operation logs](/docs/api/rest/reference/contact-center/methods/#operation/listOperationLogs)

### contact_center_outbound_campaign:delete:admin

Delete an Outbound Campaign.

**Associated APIs:**

- [Delete an outbound campaign](/docs/api/rest/reference/contact-center/methods/#operation/deleteOutboundCampaign)

### contact_center_outbound_campaign:read:admin

View an Outbound Campaign.

**Associated APIs:**

- [List outbound campaigns](/docs/api/rest/reference/contact-center/methods/#operation/listOutboundCampaigns)
- [Get an outbound campaign](/docs/api/rest/reference/contact-center/methods/#operation/getOutboundCampaign)

### contact_center_outbound_campaign:update:admin

Update an Outbound Campaign

**Associated APIs:**

- [Update an outbound campaign](/docs/api/rest/reference/contact-center/methods/#operation/updateOutboundCampaign)

### contact_center_outbound_campaign:write:admin

Create an Outbound Campaign

**Associated APIs:**

- [Update an outbound campaign status](/docs/api/rest/reference/contact-center/methods/#operation/Updateanoutboundcampaignstatus)
- [Create an outbound campaign](/docs/api/rest/reference/contact-center/methods/#operation/createOutboundCampaign)

### contact_center_outbound_campaign_contactlist:read:admin

Get campaign contact list

**Associated APIs:**

- [Get a campaign contact list](/docs/api/rest/reference/contact-center/methods/#operation/getCampaignContactList)
- [List campaign contact lists](/docs/api/rest/reference/contact-center/methods/#operation/listCampaignContactLists)

### contact_center_outbound_campaign_contactlist:write:admin

Create campaign contact list

**Associated APIs:**

- [Create a campaign contact list](/docs/api/rest/reference/contact-center/methods/#operation/createCampaignContactList)
- [Update a campaign contact list](/docs/api/rest/reference/contact-center/methods/#operation/updateCampaignContactList)
- [Remove a campaign contact list](/docs/api/rest/reference/contact-center/methods/#operation/deleteCampaignContactList)

### contact_center_outbound_campaign_contacts:read:admin

Get campaign contact list contact

**Associated APIs:**

- [Get a campaign contact list's contact](/docs/api/rest/reference/contact-center/methods/#operation/getCampaignContactListContact)
- [List campaign contact list contacts](/docs/api/rest/reference/contact-center/methods/#operation/listCampaignContactListContacts)

### contact_center_outbound_campaign_contacts:write:admin

Create campaign contact list contact

**Associated APIs:**

- [Create a campaign contact list's contact](/docs/api/rest/reference/contact-center/methods/#operation/createCampaignContactListContact)
- [Update contact on a campaign contact list](/docs/api/rest/reference/contact-center/methods/#operation/updateCampaignContactListContact)
- [Remove campaign contact list's contact](/docs/api/rest/reference/contact-center/methods/#operation/deleteCampaigncontactListContact)

### contact_center_preference:read:admin

View your contact center preference information

**Associated APIs:**

- [List system statuses](/docs/api/rest/reference/contact-center/methods/#operation/listSystemStatus)
- [Get a system status](/docs/api/rest/reference/contact-center/methods/#operation/getAStatus)

### contact_center_preference:write:admin

Manage your contact center preference information

**Associated APIs:**

- [Update a system status](/docs/api/rest/reference/contact-center/methods/#operation/updateSystemStatus)
- [Create a system status](/docs/api/rest/reference/contact-center/methods/#operation/createSystemStatus)
- [Delete a system status](/docs/api/rest/reference/contact-center/methods/#operation/deleteSystemStatus)

### contact_center_queue:read:admin

View your contact center queue information

**Associated APIs:**

- [List a queue's scheduled callbacks availability](/docs/api/rest/reference/contact-center/methods/#operation/Listqueuescheduledcallbacksavailability)
- [List queue templates](/docs/api/rest/reference/contact-center/methods/#operation/Listqueuetemplates)
- [List queue disposition sets](/docs/api/rest/reference/contact-center/methods/#operation/getQueueDispositionSets)
- [Get a closure set](/docs/api/rest/reference/contact-center/methods/#operation/getAClosureSet)
- [List queue supervisors](/docs/api/rest/reference/contact-center/methods/#operation/getQueueSupervisors)
- [List closures](/docs/api/rest/reference/contact-center/methods/#operation/listClosures)
- [List queue dispositions](/docs/api/rest/reference/contact-center/methods/#operation/getQueueDispositions)
- [List business hours](/docs/api/rest/reference/contact-center/methods/#operation/listBusinessHours)
- [List queue agents](/docs/api/rest/reference/contact-center/methods/#operation/getQueueAgents)
- [Get inbox access queues](/docs/api/rest/reference/contact-center/methods/#operation/listInboxQueues)
- [List the business hours' queues](/docs/api/rest/reference/contact-center/methods/#operation/listBusinessHourQueues)
- [Get a queue](/docs/api/rest/reference/contact-center/methods/#operation/getAQueue)
- [List the closures' queues](/docs/api/rest/reference/contact-center/methods/#operation/listClosureSetQueues)
- [Get a queue's operating hours](/docs/api/rest/reference/contact-center/methods/#operation/getAQueueOperatingHours)
- [Get business hours](/docs/api/rest/reference/contact-center/methods/#operation/getABusinessHour)
- [List queues](/docs/api/rest/reference/contact-center/methods/#operation/listQueues)

### contact_center_queue:write:admin

Manage your contact center queue information

**Associated APIs:**

- [Unassign a queue team](/docs/api/rest/reference/contact-center/methods/#operation/deleteQueueTeam)
- [Delete a queue's interrupt menu configuration](/docs/api/rest/reference/contact-center/methods/#operation/deleteQueueInterruptMenu)
- [Unassign multiple teams in a queue](/docs/api/rest/reference/contact-center/methods/#operation/batchDeleteQueueTeams)
- [Assign queue dispositions](/docs/api/rest/reference/contact-center/methods/#operation/assignQueueDispositions)
- [Batch create queues with a template](/docs/api/rest/reference/contact-center/methods/#operation/Batchcreatequeueswithatemplate)
- [Unassign a queue agent](/docs/api/rest/reference/contact-center/methods/#operation/deleteQueueAgent)
- [Update a queue](/docs/api/rest/reference/contact-center/methods/#operation/queueUpdate)
- [Update a queue's operating hours](/docs/api/rest/reference/contact-center/methods/#operation/QueueOperatingHoursUpdate)
- [Create business hours](/docs/api/rest/reference/contact-center/methods/#operation/businessHourCreate)
- [Unassign a queue supervisor](/docs/api/rest/reference/contact-center/methods/#operation/deleteQueueSupervisor)
- [Batch delete queues](/docs/api/rest/reference/contact-center/methods/#operation/Batchdeletequeues)
- [Assign queue teams](/docs/api/rest/reference/contact-center/methods/#operation/assignQueueTeams)
- [Unassign a queue disposition set](/docs/api/rest/reference/contact-center/methods/#operation/deleteQueueDispositionSet)
- [Remove inbox access queues](/docs/api/rest/reference/contact-center/methods/#operation/unassignInboxQueues)
- [Update a queue's interrupt settings](/docs/api/rest/reference/contact-center/methods/#operation/updateQueueInterrupts)
- [Assign inbox access queues](/docs/api/rest/reference/contact-center/methods/#operation/assignInboxQueues)
- [Delete an attendee from a scheduled callback event](/docs/api/rest/reference/contact-center/methods/#operation/Deleteascheduledcallbackforanattendee)
- [Schedule a callback on a queue](/docs/api/rest/reference/contact-center/methods/#operation/Scheduleacallbackonaqueue)
- [Unassign a queue disposition](/docs/api/rest/reference/contact-center/methods/#operation/deleteQueueDisposition)
- [Update a queue agent](/docs/api/rest/reference/contact-center/methods/#operation/updateQueueAgent)
- [Delete a queue](/docs/api/rest/reference/contact-center/methods/#operation/queueDelete)
- [Create a closure set](/docs/api/rest/reference/contact-center/methods/#operation/closuresSetCreate)
- [Create a queue](/docs/api/rest/reference/contact-center/methods/#operation/queueCreate)
- [Assign queue disposition sets](/docs/api/rest/reference/contact-center/methods/#operation/assignQueueDispositionSets)
- [Assign queue agents](/docs/api/rest/reference/contact-center/methods/#operation/assignQueueAgents)
- [Assign a queue menu based interrupt](/docs/api/rest/reference/contact-center/methods/#operation/assignQueueMenuBasedInterrupt)
- [Assign queue supervisors](/docs/api/rest/reference/contact-center/methods/#operation/assignQueueSupervisors)

### contact_center_recording:read

View your contact center recording information.

**Associated APIs:**

- [List queue recordings](/docs/api/rest/reference/contact-center/methods/#operation/listQueueRecordings)
- [List a user's recordings](/docs/api/rest/reference/contact-center/methods/#operation/listUserRecordings)

### contact_center_recording:read:admin

View all contact center recording information

**Associated APIs:**

- [List recordings](/docs/api/rest/reference/contact-center/methods/#operation/listRecordings)
- [List a user's recordings](/docs/api/rest/reference/contact-center/methods/#operation/listUserRecordings)
- [List queue recordings](/docs/api/rest/reference/contact-center/methods/#operation/listQueueRecordings)
- [List engagement recordings](/docs/api/rest/reference/contact-center/methods/#operation/listEngagementRecordings)

### contact_center_recording:write:admin

Manage all contact center recording information

**Associated APIs:**

- [Delete a recording](/docs/api/rest/reference/contact-center/methods/#operation/deleteRecording)
- [Delete engagement recordings](/docs/api/rest/reference/contact-center/methods/#operation/deleteEngagementRecordings)
- [Delete queue recordings](/docs/api/rest/reference/contact-center/methods/#operation/deleteQueueRecordings)
- [Delete a user's recordings](/docs/api/rest/reference/contact-center/methods/#operation/deleteUserRecordings)

### contact_center_region:read:admin

View all contact center region information

**Associated APIs:**

- [Get a region](/docs/api/rest/reference/contact-center/methods/#operation/GetARegion)
- [List regions](/docs/api/rest/reference/contact-center/methods/#operation/ListRegions)
- [List a region's users](/docs/api/rest/reference/contact-center/methods/#operation/ListRegion'sUsers)

### contact_center_region:write:admin

Manage all contact center region information

**Associated APIs:**

- [Delete a region](/docs/api/rest/reference/contact-center/methods/#operation/DeleteARegion)
- [Update a region](/docs/api/rest/reference/contact-center/methods/#operation/UpdateARegion)
- [Create a region](/docs/api/rest/reference/contact-center/methods/#operation/CreateARegion)
- [Assign users to a region](/docs/api/rest/reference/contact-center/methods/#operation/AssignUsersToARegion)

### contact_center_report:read:admin

View all contact center report information

**Associated APIs:**

- [List historical queue's agents reports](/docs/api/rest/reference/contact-center/methods/#operation/listQueueAgentMetric)
- [List agent's status history reports](/docs/api/rest/reference/contact-center/methods/#operation/listAgentStatusHistory)
- [Get an engagement's events](/docs/api/rest/reference/contact-center/methods/#operation/getEngagementEvents)
- [List historical outbound dialer performance dataset data](/docs/api/rest/reference/contact-center/methods/#operation/Listhistoricaloutbounddialerperformancedatasetdata)
- [List historical disposition dataset data](/docs/api/rest/reference/contact-center/methods/#operation/Listhistoricaldispositiondatasetdata)
- [Get an engagement](/docs/api/rest/reference/contact-center/methods/#operation/getEngagement)
- [List historical queue reports](/docs/api/rest/reference/contact-center/methods/#operation/listHistoricalQueueMetric)
- [List historical engagement dataset data](/docs/api/rest/reference/contact-center/methods/#operation/Listengagementdatasetdata)
- [List historical detail reports](/docs/api/rest/reference/contact-center/methods/#operation/listHistoricalDetailMetric)
- [List historical queue performance dataset data](/docs/api/rest/reference/contact-center/methods/#operation/Listhistoricalqueueperformancedatasetdata)
- [List historical flow performance dataset data](/docs/api/rest/reference/contact-center/methods/#operation/Listhistoricalflowperformancedatasetdata)
- [List historical agent timecard dataset data](/docs/api/rest/reference/contact-center/methods/#operation/Listhistoricalagenttimecarddatasetdata)
- [List agent leg reports](/docs/api/rest/reference/contact-center/methods/#operation/listAgentLegMetric)
- [List agent's time sheet reports](/docs/api/rest/reference/contact-center/methods/#operation/listAgentTimeSheet)
- [List historical agent reports by queue](/docs/api/rest/reference/contact-center/methods/#operation/listQueueAgentsMetrics)
- [List engagements](/docs/api/rest/reference/contact-center/methods/#operation/listEngagements)
- [List historical Zoom Phone to Contact Center call journey data](/docs/api/rest/reference/contact-center/methods/#operation/ListhistoricalZoomphonetozcccalljourneydata)
- [List historical engagement log data](/docs/api/rest/reference/contact-center/methods/#operation/Listhistoricalengagementlogs)
- [List historical agent performance dataset data](/docs/api/rest/reference/contact-center/methods/#operation/Listhistoricalagentperformancedatasetdata)

### contact_center_role:read:admin

View your contact center role information

**Associated APIs:**

- [Get a role](/docs/api/rest/reference/contact-center/methods/#operation/getRole)
- [List users of a role](/docs/api/rest/reference/contact-center/methods/#operation/getRoleUsers)
- [List roles](/docs/api/rest/reference/contact-center/methods/#operation/listRoles)

### contact_center_role:write:admin

Manage your contact center role information

**Associated APIs:**

- [Delete a role](/docs/api/rest/reference/contact-center/methods/#operation/deleteRole)
- [Assign a role](/docs/api/rest/reference/contact-center/methods/#operation/assignRoleUsers)
- [Delete role privileges](/docs/api/rest/reference/contact-center/methods/#operation/Deleteroleprivileges)
- [Update a role](/docs/api/rest/reference/contact-center/methods/#operation/updateRole)
- [Create a role](/docs/api/rest/reference/contact-center/methods/#operation/createRole)
- [Unassign a role](/docs/api/rest/reference/contact-center/methods/#operation/deleteRoleUser)
- [Duplicate a role](/docs/api/rest/reference/contact-center/methods/#operation/Duplicatearole)

### contact_center_routing_profile:read:admin

View routing profile information.

**Associated APIs:**

- [Get a consumer routing profile](/docs/api/rest/reference/contact-center/methods/#operation/Getaconsumerroutingprofile)
- [List agent routing profiles](/docs/api/rest/reference/contact-center/methods/#operation/Listagentroutingprofiles)
- [Get an agent routing profile](/docs/api/rest/reference/contact-center/methods/#operation/getAgentRoutingProfile)
- [List consumer routing profiles](/docs/api/rest/reference/contact-center/methods/#operation/Listconsumerroutingprofiles)

### contact_center_skill:read:admin

View all contact center skill information

**Associated APIs:**

- [List user's skills](/docs/api/rest/reference/contact-center/methods/#operation/ListAUserSkills)
- [Get a skill](/docs/api/rest/reference/contact-center/methods/#operation/getSkill)
- [Get a skill category](/docs/api/rest/reference/contact-center/methods/#operation/getSkillCategory)
- [List skills](/docs/api/rest/reference/contact-center/methods/#operation/listSkills)
- [List skill categories](/docs/api/rest/reference/contact-center/methods/#operation/listSkillCategory)

### contact_center_skill:write:admin

Manage all contact center skill information

**Associated APIs:**

- [Update a skill category](/docs/api/rest/reference/contact-center/methods/#operation/SkillCategoryUpdate)
- [Create a skill category](/docs/api/rest/reference/contact-center/methods/#operation/SkillCategoryCreate)
- [Delete a skill category](/docs/api/rest/reference/contact-center/methods/#operation/SkillCategoryDelete)
- [Update a skill](/docs/api/rest/reference/contact-center/methods/#operation/skillNameUpdate)
- [Assign user's skills](/docs/api/rest/reference/contact-center/methods/#operation/assignSkills)
- [Create a skill](/docs/api/rest/reference/contact-center/methods/#operation/skillCreate)
- [Delete a skill](/docs/api/rest/reference/contact-center/methods/#operation/skillDelete)
- [Unassign user's skill](/docs/api/rest/reference/contact-center/methods/#operation/deleteASkill)

### contact_center_sms:master

View sub account’s SMS log information

**Associated APIs:**

- [List SMS logs](/docs/api/rest/reference/contact-center/ma/#operation/listSMS)

### contact_center_sms:read:admin

View all contact center SMS log information

**Associated APIs:**

- [List SMS logs](/docs/api/rest/reference/contact-center/methods/#operation/listSMS)

### contact_center_user:read:admin

View all contact center user’s details

**Associated APIs:**

- [List users of a skill](/docs/api/rest/reference/contact-center/methods/#operation/listSkillUsers)
- [List user's devices](/docs/api/rest/reference/contact-center/methods/#operation/Listuserdevices)
- [List users' profiles](/docs/api/rest/reference/contact-center/methods/#operation/users)
- [Get a user's profile](/docs/api/rest/reference/contact-center/methods/#operation/userGet)
- [List user's queues](/docs/api/rest/reference/contact-center/methods/#operation/listUserQueues)
- [List user templates](/docs/api/rest/reference/contact-center/methods/#operation/ListUserTemplates)
- [Get an inbox's users](/docs/api/rest/reference/contact-center/methods/#operation/listInboxUsers)

### contact_center_user:write:admin

View and manage all contact center user's details

**Associated APIs:**

- [Update a user's profile](/docs/api/rest/reference/contact-center/methods/#operation/userUpdate)
- [Assign inbox access users](/docs/api/rest/reference/contact-center/methods/#operation/assignInboxUsers)
- [Batch update user status](/docs/api/rest/reference/contact-center/methods/#operation/Batchupdateuserstatus)
- [Unassign inbox access users](/docs/api/rest/reference/contact-center/methods/#operation/unassignInboxUsers)
- [Batch delete user profiles](/docs/api/rest/reference/contact-center/methods/#operation/batchDeleteUsers)
- [Create a user's profile](/docs/api/rest/reference/contact-center/methods/#operation/createUser)
- [Batch create user profiles](/docs/api/rest/reference/contact-center/methods/#operation/BatchCreateUsers)
- [Batch update user profiles](/docs/api/rest/reference/contact-center/methods/#operation/BatchUpdateUsers)
- [Update a user's status](/docs/api/rest/reference/contact-center/methods/#operation/Updateauser'sstatus)
- [Delete a user's profile](/docs/api/rest/reference/contact-center/methods/#operation/userDelete)
- [Command control of a user](/docs/api/rest/reference/contact-center/methods/#operation/userControl)

### contact_center_variable:read:admin

View all contact center variable information

**Associated APIs:**

- [Get a variable](/docs/api/rest/reference/contact-center/methods/#operation/variableGet)
- [Get a variable group](/docs/api/rest/reference/contact-center/methods/#operation/getAVariableGroup)
- [List variable groups](/docs/api/rest/reference/contact-center/methods/#operation/listVariableGroups)
- [List variables](/docs/api/rest/reference/contact-center/methods/#operation/variables)

### contact_center_variable:write:admin

Manage all contact center variable information

**Associated APIs:**

- [Create a variable](/docs/api/rest/reference/contact-center/methods/#operation/createVariable)
- [Create a variable group](/docs/api/rest/reference/contact-center/methods/#operation/createVariableGroup)
- [Update a variable](/docs/api/rest/reference/contact-center/methods/#operation/variableUpdate)
- [Update a variable group](/docs/api/rest/reference/contact-center/methods/#operation/updateVariableGroup)
- [Delete a variable](/docs/api/rest/reference/contact-center/methods/#operation/variableDelete)
- [Delete a variable group](/docs/api/rest/reference/contact-center/methods/#operation/DeleteGroup)

### contact_center_variable_log:read:admin

View variable log information

**Associated APIs:**

- [List variable logs](/docs/api/rest/reference/contact-center/methods/#operation/listVariableLogs)
- [Get a variable log](/docs/api/rest/reference/contact-center/methods/#operation/getVariableLog)

### contact_center_variable_log:write:admin

Manage variable log information

**Associated APIs:**

- [Delete a variable log](/docs/api/rest/reference/contact-center/methods/#operation/deleteVariableLog)

### contact_center_voice_call:master

View sub account’s voice call information

**Associated APIs:**

- [List voice call logs](/docs/api/rest/reference/contact-center/ma/#operation/listVoiceCall)

### contact_center_voice_call:read:admin

view voice call information

**Associated APIs:**

- [List voice call logs](/docs/api/rest/reference/contact-center/methods/#operation/listVoiceCall)

## Contacts

### contact:read

View current user's contacts

**Associated APIs:**

- [Search company contacts](/docs/api/rest/reference/chat/methods/#operation/searchCompanyContacts)

### contact:read:admin

View all users' contacts

**Associated APIs:**

- [Search company contacts](/docs/api/rest/reference/chat/methods/#operation/searchCompanyContacts)

## Dashboard

### dashboard:master

View sub account's Dashboard data

**Associated APIs:**

- [Get issues of Zoom Rooms](/docs/api/rest/reference/account/ma/#operation/dashboardIssueDetailZoomRoom)
- [List webinars](/docs/api/rest/reference/account/ma/#operation/dashboardWebinars)
- [Get meeting sharing/recording details](/docs/api/rest/reference/account/ma/#operation/dashboardMeetingParticipantShare)
- [Get meeting quality scores](/docs/api/rest/reference/account/ma/#operation/dashboardQuality)
- [List client meeting satisfaction](/docs/api/rest/reference/account/ma/#operation/listMeetingSatisfaction)
- [Get CRC port usage](/docs/api/rest/reference/account/ma/#operation/dashboardCRC)
- [List meeting participants](/docs/api/rest/reference/account/ma/#operation/dashboardMeetingParticipants)
- [Get post meeting feedback](/docs/api/rest/reference/account/ma/#operation/participantFeedback)
- [List meeting participants QoS Summary](/docs/api/rest/reference/qss/ma/#operation/dashboardMeetingParticipantsQOSSummary)
- [Get chat metrics](/docs/api/rest/reference/account/ma/#operation/dashboardChat)
- [Get webinar participant QoS](/docs/api/rest/reference/account/ma/#operation/dashboardWebinarParticipantQOS)
- [Get Zoom Rooms details](/docs/api/rest/reference/account/ma/#operation/dashboardZoomRoom)
- [Get webinar sharing/recording details](/docs/api/rest/reference/account/ma/#operation/dashboardWebinarParticipantShare)
- [Get zoom meetings client feedback](/docs/api/rest/reference/account/ma/#operation/dashboardClientFeedbackDetail)
- [List the client versions](/docs/api/rest/reference/account/ma/#operation/getClientVersions)
- [Get webinar details](/docs/api/rest/reference/account/ma/#operation/dashboardWebinarDetail)
- [Get webinar participants](/docs/api/rest/reference/account/ma/#operation/dashboardWebinarParticipants)
- [List webinar participant QoS](/docs/api/rest/reference/account/ma/#operation/dashboardWebinarParticipantsQOS)
- [List Zoom meetings client feedback](/docs/api/rest/reference/account/ma/#operation/dashboardClientFeedback)
- [List webinar participants QoS Summary](/docs/api/rest/reference/qss/ma/#operation/dashboardWebinarParticipantsQOSSummary)
- [List Zoom Rooms](/docs/api/rest/reference/account/ma/#operation/dashboardZoomRooms)
- [Get meeting participant QoS](/docs/api/rest/reference/account/ma/#operation/dashboardMeetingParticipantQOS)
- [Get meeting details](/docs/api/rest/reference/account/ma/#operation/dashboardMeetingDetail)
- [Get post webinar feedback](/docs/api/rest/reference/account/ma/#operation/participantWebinarFeedback)
- [Get top 25 issues of Zoom Rooms](/docs/api/rest/reference/account/ma/#operation/dashboardZoomRoomIssue)
- [List meeting participants QoS](/docs/api/rest/reference/account/ma/#operation/dashboardMeetingParticipantsQOS)
- [Get top 25 Zoom Rooms with issues](/docs/api/rest/reference/account/ma/#operation/dashboardIssueZoomRoom)

### dashboard:read:admin

View Dashboard data

**Associated APIs:**

- [Get issues of Zoom Rooms](/docs/api/rest/reference/account/methods/#operation/dashboardIssueDetailZoomRoom)
- [List webinars](/docs/api/rest/reference/account/methods/#operation/dashboardWebinars)
- [Get meeting sharing/recording details](/docs/api/rest/reference/account/methods/#operation/dashboardMeetingParticipantShare)
- [Get meeting quality scores](/docs/api/rest/reference/account/methods/#operation/dashboardQuality)
- [Get webinar participant QoS](/docs/api/rest/reference/account/methods/#operation/dashboardWebinarParticipantQOS)
- [Get chat metrics](/docs/api/rest/reference/account/methods/#operation/dashboardChat)
- [Get top 25 issues of Zoom Rooms](/docs/api/rest/reference/account/methods/#operation/dashboardZoomRoomIssue)
- [Get meeting participant QoS](/docs/api/rest/reference/account/methods/#operation/dashboardMeetingParticipantQOS)
- [List Zoom Rooms](/docs/api/rest/reference/account/methods/#operation/dashboardZoomRooms)
- [List meeting participants QoS Summary](/docs/api/rest/reference/qss/methods/#operation/dashboardMeetingParticipantsQOSSummary)
- [List meeting participants](/docs/api/rest/reference/account/methods/#operation/dashboardMeetingParticipants)
- [Get CRC port usage](/docs/api/rest/reference/account/methods/#operation/dashboardCRC)
- [List webinar participant QoS](/docs/api/rest/reference/account/methods/#operation/dashboardWebinarParticipantsQOS)
- [List Zoom meetings client feedback](/docs/api/rest/reference/account/methods/#operation/dashboardClientFeedback)
- [List webinar participants QoS Summary](/docs/api/rest/reference/qss/methods/#operation/dashboardWebinarParticipantsQOSSummary)
- [List the client versions](/docs/api/rest/reference/account/methods/#operation/getClientVersions)
- [Get webinar details](/docs/api/rest/reference/account/methods/#operation/dashboardWebinarDetail)
- [Get webinar participants](/docs/api/rest/reference/account/methods/#operation/dashboardWebinarParticipants)
- [List meetings](/docs/api/rest/reference/account/methods/#operation/dashboardMeetings)
- [Get post webinar feedback](/docs/api/rest/reference/account/methods/#operation/participantWebinarFeedback)
- [Get meeting details](/docs/api/rest/reference/account/methods/#operation/dashboardMeetingDetail)
- [Get Zoom Rooms details](/docs/api/rest/reference/account/methods/#operation/dashboardZoomRoom)
- [Get webinar sharing/recording details](/docs/api/rest/reference/account/methods/#operation/dashboardWebinarParticipantShare)
- [Get zoom meetings client feedback](/docs/api/rest/reference/account/methods/#operation/dashboardClientFeedbackDetail)
- [List meeting participants QoS](/docs/api/rest/reference/account/methods/#operation/dashboardMeetingParticipantsQOS)
- [Get top 25 Zoom Rooms with issues](/docs/api/rest/reference/account/methods/#operation/dashboardIssueZoomRoom)
- [Get post meeting feedback](/docs/api/rest/reference/account/methods/#operation/participantFeedback)
- [List client meeting satisfaction](/docs/api/rest/reference/account/methods/#operation/listMeetingSatisfaction)

### dashboard_crc:read:admin

View all users' usage statistics of CRC

**Associated APIs:**

- [Get CRC port usage](/docs/api/rest/reference/account/methods/#operation/dashboardCRC)

### dashboard_home:read:admin

View overview of usage statistics for Meetings and Zoom Rooms

**Associated APIs:**

- [Get issues of Zoom Rooms](/docs/api/rest/reference/account/methods/#operation/dashboardIssueDetailZoomRoom)
- [Get top 25 Zoom Rooms with issues](/docs/api/rest/reference/account/methods/#operation/dashboardIssueZoomRoom)
- [List client meeting satisfaction](/docs/api/rest/reference/account/methods/#operation/listMeetingSatisfaction)
- [List Zoom meetings client feedback](/docs/api/rest/reference/account/methods/#operation/dashboardClientFeedback)
- [Get zoom meetings client feedback](/docs/api/rest/reference/account/methods/#operation/dashboardClientFeedbackDetail)
- [Get meeting quality scores](/docs/api/rest/reference/account/methods/#operation/dashboardQuality)
- [List the client versions](/docs/api/rest/reference/account/methods/#operation/getClientVersions)

### dashboard_im:read:admin

View all users' usage statistics of team chat messages and message types

**Associated APIs:**

- [Get chat metrics](/docs/api/rest/reference/account/methods/#operation/dashboardChat)

### dashboard_meetings:read:admin

View all users' meetings information on Dashboard

**Associated APIs:**

- [List meeting participants QoS Summary](/docs/api/rest/reference/qss/methods/#operation/dashboardMeetingParticipantsQOSSummary)
- [List meeting participants QoS](/docs/api/rest/reference/account/methods/#operation/dashboardMeetingParticipantsQOS)
- [List meeting participants](/docs/api/rest/reference/account/methods/#operation/dashboardMeetingParticipants)
- [Get post meeting feedback](/docs/api/rest/reference/account/methods/#operation/participantFeedback)
- [Get meeting sharing/recording details](/docs/api/rest/reference/account/methods/#operation/dashboardMeetingParticipantShare)
- [List meetings](/docs/api/rest/reference/account/methods/#operation/dashboardMeetings)
- [Get meeting details](/docs/api/rest/reference/account/methods/#operation/dashboardMeetingDetail)
- [Get meeting participant QoS](/docs/api/rest/reference/account/methods/#operation/dashboardMeetingParticipantQOS)

### dashboard_webinars:read:admin

View all users' webinar information on Dashboard

**Associated APIs:**

- [Get webinar participants](/docs/api/rest/reference/account/methods/#operation/dashboardWebinarParticipants)
- [Get webinar sharing/recording details](/docs/api/rest/reference/account/methods/#operation/dashboardWebinarParticipantShare)
- [List webinars](/docs/api/rest/reference/account/methods/#operation/dashboardWebinars)
- [List webinar participant QoS](/docs/api/rest/reference/account/methods/#operation/dashboardWebinarParticipantsQOS)
- [Get webinar participant QoS](/docs/api/rest/reference/account/methods/#operation/dashboardWebinarParticipantQOS)
- [Get post webinar feedback](/docs/api/rest/reference/account/methods/#operation/participantWebinarFeedback)
- [List webinar participants QoS Summary](/docs/api/rest/reference/qss/methods/#operation/dashboardWebinarParticipantsQOSSummary)
- [Get webinar details](/docs/api/rest/reference/account/methods/#operation/dashboardWebinarDetail)

### dashboard_zr:read:admin

View all users' Zoom Room usage statistics and information

**Associated APIs:**

- [Get Zoom Rooms details](/docs/api/rest/reference/account/methods/#operation/dashboardZoomRoom)
- [List Zoom Rooms](/docs/api/rest/reference/account/methods/#operation/dashboardZoomRooms)
- [Get top 25 issues of Zoom Rooms](/docs/api/rest/reference/account/methods/#operation/dashboardZoomRoomIssue)

## Device

### device:read:admin

Manage device

**Associated APIs:**

- [Get Zoom Phone Appliance settings by user ID](/docs/api/rest/reference/zoom-api/methods/#operation/GetZpaDeviceListProfileSettingOfaUser)
- [Get device detail](/docs/api/rest/reference/zoom-api/methods/#operation/getDevice)
- [Get ZPA version info](/docs/api/rest/reference/zoom-api/methods/#operation/GetZpaVersioninfo)
- [Get ZDM group info](/docs/api/rest/reference/zoom-api/methods/#operation/Getzdmgroupinfo)
- [List devices](/docs/api/rest/reference/zoom-api/methods/#operation/listDevices)

### device:write:admin

View and manage device

**Associated APIs:**

- [Get device detail](/docs/api/rest/reference/zoom-api/methods/#operation/getDevice)
- [Assign a device to a user or commonarea](/docs/api/rest/reference/zoom-api/methods/#operation/Assigndevicetoauser/commonarea)
- [List devices](/docs/api/rest/reference/zoom-api/methods/#operation/listDevices)
- [Delete device](/docs/api/rest/reference/zoom-api/methods/#operation/deleteDevice)
- [Add new device](/docs/api/rest/reference/zoom-api/methods/#operation/addDevice)
- [Assign a device to a group](/docs/api/rest/reference/zoom-api/methods/#operation/assginGroup)
- [Change device](/docs/api/rest/reference/zoom-api/methods/#operation/updateDevice)
- [Upgrade ZPA firmware or app](/docs/api/rest/reference/zoom-api/methods/#operation/UpgradeZpas/app)
- [Delete ZPA device by vendor and mac address](/docs/api/rest/reference/zoom-api/methods/#operation/DeleteZpaDeviceByVendorAndMacAddress)
- [Change device association](/docs/api/rest/reference/zoom-api/methods/#operation/changeDeviceAssociation)

## Devices (H323)

### h323:master

View and manage sub account's H.323 devices

**Associated APIs:**

- [Delete a H.323/SIP device](/docs/api/rest/reference/zoom-api/ma/#operation/deviceDelete)
- [Update a H.323/SIP device](/docs/api/rest/reference/zoom-api/ma/#operation/deviceUpdate)
- [List all H.323/SIP devices](/docs/api/rest/reference/zoom-api/ma/#operation/deviceList)
- [Create a H.323/SIP device](/docs/api/rest/reference/zoom-api/ma/#operation/deviceCreate)

### h323:read:admin

View all users' H.323 devices

**Associated APIs:**

- [List all H.323/SIP devices](/docs/api/rest/reference/zoom-api/methods/#operation/deviceList)

### h323:write:admin

View and manage all users' H.323 devices

**Associated APIs:**

- [Update a H.323/SIP device](/docs/api/rest/reference/zoom-api/methods/#operation/deviceUpdate)
- [Delete a H.323/SIP device](/docs/api/rest/reference/zoom-api/methods/#operation/deviceDelete)
- [Create a H.323/SIP device](/docs/api/rest/reference/zoom-api/methods/#operation/deviceCreate)

## Docs

### docs:delete

Delete a file

**Associated APIs:**

- [Delete a file](/docs/api/rest/reference/Docs/methods/#operation/DeleteFile)

### docs:delete:admin

Delete a file

**Associated APIs:**

- [Delete a file](/docs/api/rest/reference/Docs/methods/#operation/DeleteFile)

### docs:read:admin

Get basic info of the file

**Associated APIs:**

- [List all children of a file](/docs/api/rest/reference/Docs/methods/#operation/ListAllChildren)
- [Get metadata of a file](/docs/api/rest/reference/Docs/methods/#operation/QueryFileMetadata)

### docs:write:admin

Edit basic info of a file

**Associated APIs:**

- [Create a new file](/docs/api/rest/reference/Docs/methods/#operation/CreateDoc)
- [Modify metadata of a file](/docs/api/rest/reference/Docs/methods/#operation/ModifyMetadata)

### docs_file_uploads:write

Create a file upload

**Associated APIs:**

- [Create file upload for docs import or attachments](/docs/api/rest/reference/Docs/methods/#operation/Uploadfilefordocsimportorattachments)

### docs_file_uploads:write:admin

Create a file upload

**Associated APIs:**

- [Create file upload for docs import or attachments](/docs/api/rest/reference/Docs/methods/#operation/Uploadfilefordocsimportorattachments)

### docs_import:read

Get import task status

**Associated APIs:**

- [Get file import status](/docs/api/rest/reference/Docs/methods/#operation/Getdocsfileimportstatus)

### docs_import:read:admin

Get import task status

**Associated APIs:**

- [Get file import status](/docs/api/rest/reference/Docs/methods/#operation/Getdocsfileimportstatus)

### docs_import:write

Create new file by import

**Associated APIs:**

- [Create a new file by import](/docs/api/rest/reference/Docs/methods/#operation/Createanewfilebyimport)

### docs_import:write:admin

Create new file by import

**Associated APIs:**

- [Create a new file by import](/docs/api/rest/reference/Docs/methods/#operation/Createanewfilebyimport)

## Group

### group:master

View and manage sub account's groups

**Associated APIs:**

- [Get locked settings](/docs/api/rest/reference/user/ma/#operation/getGroupLockSettings)
- [Get a group's webinar registration settings](/docs/api/rest/reference/user/ma/#operation/groupSettingsRegistration)
- [Update a group's webinar registration settings](/docs/api/rest/reference/user/ma/#operation/groupSettingsRegistrationUpdate)
- [Update locked settings](/docs/api/rest/reference/user/ma/#operation/groupLockedSettings)
- [List group members](/docs/api/rest/reference/user/ma/#operation/groupMembers)
- [Upload Virtual Background files](/docs/api/rest/reference/user/ma/#operation/uploadGroupVB)
- [Delete a group admin](/docs/api/rest/reference/user/ma/#operation/groupAdminsDelete)
- [Get a group](/docs/api/rest/reference/user/ma/#operation/group)
- [Get a group's settings](/docs/api/rest/reference/user/ma/#operation/getGroupSettings)
- [List group channels](/docs/api/rest/reference/user/ma/#operation/groupChannels)
- [Update a group member](/docs/api/rest/reference/user/ma/#operation/updateAGroupMember)
- [List groups](/docs/api/rest/reference/user/ma/#operation/groups)
- [Create a group](/docs/api/rest/reference/user/ma/#operation/groupCreate)
- [List group admins](/docs/api/rest/reference/user/ma/#operation/groupAdmins)
- [Update a group's settings](/docs/api/rest/reference/user/ma/#operation/updateGroupSettings)
- [Add group members](/docs/api/rest/reference/user/ma/#operation/groupMembersCreate)
- [Delete Virtual Background files](/docs/api/rest/reference/user/ma/#operation/delGroupVB)
- [Add group admins](/docs/api/rest/reference/user/ma/#operation/groupAdminsCreate)
- [Delete a group member](/docs/api/rest/reference/user/ma/#operation/groupMembersDelete)
- [Delete a group](/docs/api/rest/reference/user/ma/#operation/groupDelete)
- [Update a group](/docs/api/rest/reference/user/ma/#operation/groupUpdate)

### group:read:admin

View groups

**Associated APIs:**

- [List group members](/docs/api/rest/reference/user/methods/#operation/groupMembers)
- [List groups](/docs/api/rest/reference/user/methods/#operation/groups)
- [List group admins](/docs/api/rest/reference/user/methods/#operation/groupAdmins)
- [Get a group's webinar registration settings](/docs/api/rest/reference/user/methods/#operation/groupSettingsRegistration)
- [List group channels](/docs/api/rest/reference/user/methods/#operation/groupChannels)
- [Get locked settings](/docs/api/rest/reference/user/methods/#operation/getGroupLockSettings)
- [Get a group's settings](/docs/api/rest/reference/user/methods/#operation/getGroupSettings)
- [Get a group](/docs/api/rest/reference/user/methods/#operation/group)

### group:write:admin

View and manage groups

**Associated APIs:**

- [Get a group](/docs/api/rest/reference/user/methods/#operation/group)
- [Update a group](/docs/api/rest/reference/user/methods/#operation/groupUpdate)
- [List group members](/docs/api/rest/reference/user/methods/#operation/groupMembers)
- [Update a group's webinar registration settings](/docs/api/rest/reference/user/methods/#operation/groupSettingsRegistrationUpdate)
- [Add group members](/docs/api/rest/reference/user/methods/#operation/groupMembersCreate)
- [Delete a group admin](/docs/api/rest/reference/user/methods/#operation/groupAdminsDelete)
- [Get locked settings](/docs/api/rest/reference/user/methods/#operation/getGroupLockSettings)
- [List group admins](/docs/api/rest/reference/user/methods/#operation/groupAdmins)
- [Create a group](/docs/api/rest/reference/user/methods/#operation/groupCreate)
- [Update a group's settings](/docs/api/rest/reference/user/methods/#operation/updateGroupSettings)
- [List groups](/docs/api/rest/reference/user/methods/#operation/groups)
- [Get a group's settings](/docs/api/rest/reference/user/methods/#operation/getGroupSettings)
- [Delete a group](/docs/api/rest/reference/user/methods/#operation/groupDelete)
- [Delete Virtual Background files](/docs/api/rest/reference/user/methods/#operation/delGroupVB)
- [Add group admins](/docs/api/rest/reference/user/methods/#operation/groupAdminsCreate)
- [Upload Virtual Background files](/docs/api/rest/reference/user/methods/#operation/uploadGroupVB)
- [Get a group's webinar registration settings](/docs/api/rest/reference/user/methods/#operation/groupSettingsRegistration)
- [Delete a group member](/docs/api/rest/reference/user/methods/#operation/groupMembersDelete)
- [List group channels](/docs/api/rest/reference/user/methods/#operation/groupChannels)
- [Update a group member](/docs/api/rest/reference/user/methods/#operation/updateAGroupMember)
- [Update locked settings](/docs/api/rest/reference/user/methods/#operation/groupLockedSettings)

## IM Group

### contact_group:read:admin

View all contact group information

**Associated APIs:**

- [List contact groups](/docs/api/rest/reference/user/methods/#operation/contactGroups)
- [List contact group members](/docs/api/rest/reference/user/methods/#operation/contactGroupMembers)

### contact_group:write:admin

Manage all contact group information

**Associated APIs:**

- [Add contact group members](/docs/api/rest/reference/user/methods/#operation/contactGroupMemberAdd)
- [Remove members in a contact group](/docs/api/rest/reference/user/methods/#operation/contactGroupMemberRemove)
- [Get a contact group](/docs/api/rest/reference/user/methods/#operation/contactGroup)
- [Update a contact group](/docs/api/rest/reference/user/methods/#operation/contactGroupUpdate)
- [Delete a contact group](/docs/api/rest/reference/user/methods/#operation/contactGroupDelete)
- [Create a contact group](/docs/api/rest/reference/user/methods/#operation/contactGroupCreate)

### imgroup:master

View and manage sub account's Zoom Team Chat Groups

**Associated APIs:**

- [Retrieve an IM directory group](/docs/api/rest/reference/chat/ma/#operation/imGroup)
- [List IM directory groups](/docs/api/rest/reference/chat/ma/#operation/imGroups)
- [Add IM directory group members](/docs/api/rest/reference/chat/ma/#operation/imGroupMembersCreate)
- [Delete an IM directory group](/docs/api/rest/reference/chat/ma/#operation/imGroupDelete)
- [Update an IM directory group](/docs/api/rest/reference/chat/ma/#operation/imGroupUpdate)
- [Delete IM directory group member](/docs/api/rest/reference/chat/ma/#operation/imGroupMembersDelete)
- [List IM directory group members](/docs/api/rest/reference/chat/ma/#operation/imGroupMembers)
- [Create an IM directory group](/docs/api/rest/reference/chat/ma/#operation/imGroupCreate)

### imgroup:read:admin

View Zoom Team Chat Group information

**Associated APIs:**

- [List IM directory group members](/docs/api/rest/reference/chat/methods/#operation/imGroupMembers)
- [List IM directory groups](/docs/api/rest/reference/chat/methods/#operation/imGroups)
- [Retrieve an IM directory group](/docs/api/rest/reference/chat/methods/#operation/imGroup)

### imgroup:write:admin

View and manage Zoom Team Chat Groups

**Associated APIs:**

- [Delete an IM directory group](/docs/api/rest/reference/chat/methods/#operation/imGroupDelete)
- [Create an IM directory group](/docs/api/rest/reference/chat/methods/#operation/imGroupCreate)
- [Update an IM directory group](/docs/api/rest/reference/chat/methods/#operation/imGroupUpdate)
- [List IM directory group members](/docs/api/rest/reference/chat/methods/#operation/imGroupMembers)
- [List IM directory groups](/docs/api/rest/reference/chat/methods/#operation/imGroups)
- [Retrieve an IM directory group](/docs/api/rest/reference/chat/methods/#operation/imGroup)
- [Add IM directory group members](/docs/api/rest/reference/chat/methods/#operation/imGroupMembersCreate)
- [Delete IM directory group member](/docs/api/rest/reference/chat/methods/#operation/imGroupMembersDelete)

## Integration Healthcare

### clinical_note:read:admin

Read Clinical Notes

### clinical_note:update:admin

Update Clinical Notes

## Mail

### mail:read

Read user’s own mailbox content.

**Associated APIs:**

- [Get the specified attachment for an email](/docs/api/rest/reference/zoom-mail/methods/#operation/get_email_attachment)
- [List labels in the mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/list_labels_in_mailbox)
- [Get the specified email thread](/docs/api/rest/reference/zoom-mail/methods/#operation/get_email_thread)
- [Get the mailbox profile](/docs/api/rest/reference/zoom-mail/methods/#operation/get_mailbox_profile)
- [List email threads from the mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/list_email_threads)
- [Get the specified draft email](/docs/api/rest/reference/zoom-mail/methods/#operation/get_draft_email)
- [List delegates on the mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/list_mailbox_delegates)
- [Get the specified email](/docs/api/rest/reference/zoom-mail/methods/#operation/get_email)
- [List history of events for mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/list_mailbox_history)
- [List email filters](/docs/api/rest/reference/zoom-mail/methods/#operation/list_email_filters)
- [Get the specified email filter](/docs/api/rest/reference/zoom-mail/methods/#operation/get_email_filter)
- [Get the specified delegate on the mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/get_mailbox_delegate)
- [Get mailbox vacation response setting](/docs/api/rest/reference/zoom-mail/methods/#operation/get_mail_vacation_response_setting)
- [List emails from draft folder](/docs/api/rest/reference/zoom-mail/methods/#operation/list_draft_emails)
- [Get the specified label in mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/get_label_in_mailbox)
- [List emails from the mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/list_emails)

### mail:read:admin

Read all mailboxes' content under the account, and account level settings.

**Associated APIs:**

- [Get the mailbox profile](/docs/api/rest/reference/zoom-mail/methods/#operation/get_mailbox_profile)
- [Get the specified attachment for an email](/docs/api/rest/reference/zoom-mail/methods/#operation/get_email_attachment)
- [Get the specified email filter](/docs/api/rest/reference/zoom-mail/methods/#operation/get_email_filter)
- [Get the specified email](/docs/api/rest/reference/zoom-mail/methods/#operation/get_email)
- [Get the specified draft email](/docs/api/rest/reference/zoom-mail/methods/#operation/get_draft_email)
- [Get mailbox vacation response setting](/docs/api/rest/reference/zoom-mail/methods/#operation/get_mail_vacation_response_setting)
- [Get the specified label in mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/get_label_in_mailbox)
- [List emails from draft folder](/docs/api/rest/reference/zoom-mail/methods/#operation/list_draft_emails)
- [Get the specified delegate on the mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/get_mailbox_delegate)
- [List emails from the mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/list_emails)
- [List labels in the mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/list_labels_in_mailbox)
- [Get the specified email thread](/docs/api/rest/reference/zoom-mail/methods/#operation/get_email_thread)
- [List history of events for mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/list_mailbox_history)
- [List email filters](/docs/api/rest/reference/zoom-mail/methods/#operation/list_email_filters)
- [List email threads from the mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/list_email_threads)
- [List delegates on the mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/list_mailbox_delegates)

### mail:write

Read and write user’s own mailbox content.

**Associated APIs:**

- [Delete an existing email thread](/docs/api/rest/reference/zoom-mail/methods/#operation/delete_email_thread)
- [Create a new draft email](/docs/api/rest/reference/zoom-mail/methods/#operation/create_draft_email)
- [Create a new email](/docs/api/rest/reference/zoom-mail/methods/#operation/create_email)
- [Delete an existing label from mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/delete_label_from_mailbox)
- [Grant a new delegate access on the mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/grant_mailbox_delegate)
- [Send out a draft email](/docs/api/rest/reference/zoom-mail/methods/#operation/send_draft_email)
- [Update mailbox vacation response setting](/docs/api/rest/reference/zoom-mail/methods/#operation/update_mailbox_vacation_response_setting)
- [Batch modify the specified emails](/docs/api/rest/reference/zoom-mail/methods/#operation/batch_modify_emails)
- [Delete an existing draft email](/docs/api/rest/reference/zoom-mail/methods/#operation/delete_draft_email)
- [Revoke an existing delegate access from the mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/revoke_mailbox_delegate)
- [Update the specified draft email](/docs/api/rest/reference/zoom-mail/methods/#operation/update_draft_email)
- [Create a new label in mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/create_label_in_mailbox)
- [Patch the specified label in mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/patch_label_in_mailbox)
- [Send out an email](/docs/api/rest/reference/zoom-mail/methods/#operation/send_email)
- [Move the specified thread out of TRASH folder](/docs/api/rest/reference/zoom-mail/methods/#operation/untrash_email_thread)
- [Delete an existing email](/docs/api/rest/reference/zoom-mail/methods/#operation/delete_email)
- [Move the specified thread to TRASH folder](/docs/api/rest/reference/zoom-mail/methods/#operation/trash_email_thread)
- [Update the specified label in mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/update_label_in_mailbox)
- [Update the specified email](/docs/api/rest/reference/zoom-mail/methods/#operation/update_email)
- [Update the specified thread](/docs/api/rest/reference/zoom-mail/methods/#operation/update_email_thread)
- [Batch delete the specified emails](/docs/api/rest/reference/zoom-mail/methods/#operation/batch_delete_emails)
- [Move the specified email to TRASH folder](/docs/api/rest/reference/zoom-mail/methods/#operation/trash_email)
- [Move the specified email out of TRASH folder](/docs/api/rest/reference/zoom-mail/methods/#operation/untrash_email)
- [Create an email filter](/docs/api/rest/reference/zoom-mail/methods/#operation/create_email_filter)
- [Delete the specified email filter](/docs/api/rest/reference/zoom-mail/methods/#operation/delete_email_filter)

### mail:write:admin

Read and write all mailboxes' content under the account, and account level settings.

**Associated APIs:**

- [Update mailbox vacation response setting](/docs/api/rest/reference/zoom-mail/methods/#operation/update_mailbox_vacation_response_setting)
- [Delete an existing label from mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/delete_label_from_mailbox)
- [Move the specified thread to TRASH folder](/docs/api/rest/reference/zoom-mail/methods/#operation/trash_email_thread)
- [Update the specified thread](/docs/api/rest/reference/zoom-mail/methods/#operation/update_email_thread)
- [Revoke an existing delegate access from the mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/revoke_mailbox_delegate)
- [Move the specified email out of TRASH folder](/docs/api/rest/reference/zoom-mail/methods/#operation/untrash_email)
- [Delete an existing email thread](/docs/api/rest/reference/zoom-mail/methods/#operation/delete_email_thread)
- [Batch modify the specified emails](/docs/api/rest/reference/zoom-mail/methods/#operation/batch_modify_emails)
- [Create a new draft email](/docs/api/rest/reference/zoom-mail/methods/#operation/create_draft_email)
- [Update the specified draft email](/docs/api/rest/reference/zoom-mail/methods/#operation/update_draft_email)
- [Patch the specified label in mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/patch_label_in_mailbox)
- [Move the specified email to TRASH folder](/docs/api/rest/reference/zoom-mail/methods/#operation/trash_email)
- [Update the specified label in mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/update_label_in_mailbox)
- [Delete an existing draft email](/docs/api/rest/reference/zoom-mail/methods/#operation/delete_draft_email)
- [Send out a draft email](/docs/api/rest/reference/zoom-mail/methods/#operation/send_draft_email)
- [Update the specified email](/docs/api/rest/reference/zoom-mail/methods/#operation/update_email)
- [Send out an email](/docs/api/rest/reference/zoom-mail/methods/#operation/send_email)
- [Create a new email](/docs/api/rest/reference/zoom-mail/methods/#operation/create_email)
- [Create an email filter](/docs/api/rest/reference/zoom-mail/methods/#operation/create_email_filter)
- [Move the specified thread out of TRASH folder](/docs/api/rest/reference/zoom-mail/methods/#operation/untrash_email_thread)
- [Delete an existing email](/docs/api/rest/reference/zoom-mail/methods/#operation/delete_email)
- [Delete the specified email filter](/docs/api/rest/reference/zoom-mail/methods/#operation/delete_email_filter)
- [Create a new label in mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/create_label_in_mailbox)
- [Grant a new delegate access on the mailbox](/docs/api/rest/reference/zoom-mail/methods/#operation/grant_mailbox_delegate)
- [Batch delete the specified emails](/docs/api/rest/reference/zoom-mail/methods/#operation/batch_delete_emails)

## Marketplace

### marketplace_app:master

View and manage sub accounts' marketplace app info

**Associated APIs:**

- [Create apps](/docs/api/rest/reference/marketplace/ma/#operation/CreateApps)

### marketplace_app:read

View your marketplace app information

**Associated APIs:**

- [Get information about an app](/docs/api/rest/reference/marketplace/methods/#operation/getAppInfo)
- [Get a user's app requests](/docs/api/rest/reference/marketplace/methods/#operation/getUserAppRequests)
- [Validate an app manifest](/docs/api/rest/reference/marketplace/methods/#operation/validatingManifest)
- [Export an app manifest from an existing app](/docs/api/rest/reference/marketplace/methods/#operation/getAppManifest)
- [Get webhook logs](/docs/api/rest/reference/marketplace/methods/#operation/getWebhookLogs)

### marketplace_app:read:admin

View marketplace app information for the account

**Associated APIs:**

- [Export an app manifest from an existing app](/docs/api/rest/reference/marketplace/methods/#operation/getAppManifest)
- [Get a user's app requests](/docs/api/rest/reference/marketplace/methods/#operation/getUserAppRequests)
- [Get an app's user requests](/docs/api/rest/reference/marketplace/methods/#operation/getAppUserRequests)
- [Get webhook logs](/docs/api/rest/reference/marketplace/methods/#operation/getWebhookLogs)
- [Validate an app manifest](/docs/api/rest/reference/marketplace/methods/#operation/validatingManifest)
- [Get information about an app](/docs/api/rest/reference/marketplace/methods/#operation/getAppInfo)
- [List apps](/docs/api/rest/reference/marketplace/methods/#operation/ListApps)

### marketplace_app:write

Edit marketplace app

**Associated APIs:**

- [Deletes an app](/docs/api/rest/reference/marketplace/methods/#operation/deleteApp)
- [Create apps](/docs/api/rest/reference/marketplace/methods/#operation/CreateApps)
- [Update an app by manifest](/docs/api/rest/reference/marketplace/methods/#operation/updateAppByManifest)

### marketplace_app:write:admin

View and Manage marketplace app information for the account

**Associated APIs:**

- [Enable or disable user app subscription](/docs/api/rest/reference/marketplace/methods/#operation/Enable/Disableuserappsubscription)
- [Update app pre approval setting](/docs/api/rest/reference/marketplace/methods/#operation/Updateapppreapprovalsetting)
- [Add app allow requests for users](/docs/api/rest/reference/marketplace/methods/#operation/AddAppAllowRequestsForUsers)
- [Generate Zoom App Deeplink](/docs/api/rest/reference/marketplace/methods/#operation/GenerateZoomAppDeeplink)
- [Update an app by manifest](/docs/api/rest/reference/marketplace/methods/#operation/updateAppByManifest)
- [Create apps](/docs/api/rest/reference/marketplace/methods/#operation/CreateApps)
- [Update app's request status](/docs/api/rest/reference/marketplace/methods/#operation/updateAppRequestStatus)
- [Deletes an app](/docs/api/rest/reference/marketplace/methods/#operation/deleteApp)

### marketplace_custom_fields:read

Read custom field values

**Associated APIs:**

- [Get user's custom field values](/docs/api/rest/reference/marketplace/methods/#operation/getCustomFieldValues)

### marketplace_custom_fields:read:admin

Read custom field values

**Associated APIs:**

- [Get user's custom field values](/docs/api/rest/reference/marketplace/methods/#operation/getCustomFieldValues)

### marketplace_entitlement:read

View entitlements

**Associated APIs:**

- [Get app user entitlements](/docs/api/rest/reference/marketplace/methods/#operation/getAppUserEntitlementRequests)
- [Get a user's entitlements](/docs/api/rest/reference/marketplace/methods/#operation/getUserEntitlementRequests)

### marketplace_entitlement:read:admin

View entitlements

**Associated APIs:**

- [Get app user entitlements](/docs/api/rest/reference/marketplace/methods/#operation/getAppUserEntitlementRequests)
- [Get a user's entitlements](/docs/api/rest/reference/marketplace/methods/#operation/getUserEntitlementRequests)

## Meeting

### information_barriers:read:admin

View information barriers

**Associated APIs:**

- [List information Barrier policies](/docs/api/rest/reference/account/methods/#operation/InformationBarriersList)
- [Get an Information Barrier policy by ID](/docs/api/rest/reference/account/methods/#operation/InformationBarriersGet)

### information_barriers:read:master

View information barriers

**Associated APIs:**

- [Get an Information Barrier policy by ID](/docs/api/rest/reference/account/ma/#operation/InformationBarriersGet)
- [List information Barrier policies](/docs/api/rest/reference/account/ma/#operation/InformationBarriersList)

### information_barriers:write:admin

View and manage information barriers

**Associated APIs:**

- [Remove an Information Barrier policy](/docs/api/rest/reference/account/methods/#operation/InformationBarriersDelete)
- [Create an Information Barrier policy](/docs/api/rest/reference/account/methods/#operation/InformationBarriersCreate)
- [Update an Information Barriers policy](/docs/api/rest/reference/account/methods/#operation/InformationBarriersUpdate)

### information_barriers:write:master

View and manage information barriers

**Associated APIs:**

- [Remove an Information Barrier policy](/docs/api/rest/reference/account/ma/#operation/InformationBarriersDelete)
- [Create an Information Barrier policy](/docs/api/rest/reference/account/ma/#operation/InformationBarriersCreate)
- [Update an Information Barriers policy](/docs/api/rest/reference/account/ma/#operation/InformationBarriersUpdate)

### meeting:master

View and manage sub account's user meetings

**Associated APIs:**

- [List meeting registrants](/docs/api/rest/reference/zoom-api/ma/#operation/meetingRegistrants)
- [List meeting templates](/docs/api/rest/reference/zoom-api/ma/#operation/listMeetingTemplates)
- [Update livestream status](/docs/api/rest/reference/zoom-api/ma/#operation/meetingLiveStreamStatusUpdate)
- [List registration questions](/docs/api/rest/reference/zoom-api/ma/#operation/meetingRegistrantsQuestionsGet)
- [Add a meeting registrant](/docs/api/rest/reference/zoom-api/ma/#operation/meetingRegistrantCreate)
- [Create a meeting template from an existing meeting](/docs/api/rest/reference/zoom-api/ma/#operation/meetingTemplateCreate)
- [List past meeting instances](/docs/api/rest/reference/zoom-api/ma/#operation/pastMeetings)
- [List meetings](/docs/api/rest/reference/zoom-api/ma/#operation/meetings)
- [Use in-meeting controls](/docs/api/rest/reference/zoom-api/ma/#operation/inMeetingControl)
- [Create a meeting](/docs/api/rest/reference/zoom-api/ma/#operation/meetingCreate)
- [Get a meeting survey](/docs/api/rest/reference/zoom-api/ma/#operation/meetingSurveyGet)
- [Update a meeting](/docs/api/rest/reference/zoom-api/ma/#operation/meetingUpdate)
- [Update a meeting survey](/docs/api/rest/reference/zoom-api/ma/#operation/meetingSurveyUpdate)
- [Delete a meeting registrant](/docs/api/rest/reference/zoom-api/ma/#operation/meetingregistrantdelete)
- [List meeting polls](/docs/api/rest/reference/zoom-api/ma/#operation/meetingPolls)
- [Create a meeting's invite links](/docs/api/rest/reference/zoom-api/ma/#operation/meetingInviteLinksCreate)
- [Get livestream details](/docs/api/rest/reference/zoom-api/ma/#operation/getMeetingLiveStreamDetails)
- [Update registration questions](/docs/api/rest/reference/zoom-api/ma/#operation/meetingRegistrantQuestionUpdate)
- [Get a meeting registrant](/docs/api/rest/reference/zoom-api/ma/#operation/meetingRegistrantGet)
- [Update registrant's status](/docs/api/rest/reference/zoom-api/ma/#operation/meetingRegistrantStatus)
- [Get meeting invitation](/docs/api/rest/reference/zoom-api/ma/#operation/meetingInvitation)
- [Perform batch registration](/docs/api/rest/reference/zoom-api/ma/#operation/addBatchRegistrants)
- [Update a meeting poll](/docs/api/rest/reference/zoom-api/ma/#operation/meetingPollUpdate)
- [Get a meeting](/docs/api/rest/reference/zoom-api/ma/#operation/meeting)
- [Get a meeting poll](/docs/api/rest/reference/zoom-api/ma/#operation/meetingPollGet)
- [Delete a meeting survey](/docs/api/rest/reference/zoom-api/ma/#operation/meetingSurveyDelete)
- [Delete a meeting poll](/docs/api/rest/reference/zoom-api/ma/#operation/meetingPollDelete)
- [Delete a meeting](/docs/api/rest/reference/zoom-api/ma/#operation/meetingDelete)
- [Update meeting status](/docs/api/rest/reference/zoom-api/ma/#operation/meetingStatus)
- [Update a livestream](/docs/api/rest/reference/zoom-api/ma/#operation/meetingLiveStreamUpdate)
- [Get meeting's token](/docs/api/rest/reference/zoom-api/ma/#operation/meetingToken)
- [Create a meeting poll](/docs/api/rest/reference/zoom-api/ma/#operation/meetingPollCreate)
- [Perform batch poll creation](/docs/api/rest/reference/zoom-api/ma/#operation/createBatchPolls)

### meeting:read

View your meetings

**Associated APIs:**

- [Get livestream details](/docs/api/rest/reference/zoom-api/methods/#operation/getMeetingLiveStreamDetails)
- [List past meeting instances](/docs/api/rest/reference/zoom-api/methods/#operation/pastMeetings)
- [Get a meeting survey](/docs/api/rest/reference/zoom-api/methods/#operation/meetingSurveyGet)
- [Get a meeting registrant](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantGet)
- [List meetings](/docs/api/rest/reference/zoom-api/methods/#operation/meetings)
- [Get a meeting](/docs/api/rest/reference/zoom-api/methods/#operation/meeting)
- [List past meeting's poll results](/docs/api/rest/reference/zoom-api/methods/#operation/listPastMeetingPolls)
- [Get past meeting details](/docs/api/rest/reference/zoom-api/methods/#operation/pastMeetingDetails)
- [List past meetings' Q&A](/docs/api/rest/reference/zoom-api/methods/#operation/listPastMeetingQA)
- [List meeting templates](/docs/api/rest/reference/zoom-api/methods/#operation/listMeetingTemplates)
- [Get past meeting participants](/docs/api/rest/reference/zoom-api/methods/#operation/pastMeetingParticipants)
- [List registration questions](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantsQuestionsGet)
- [Get meeting invitation](/docs/api/rest/reference/zoom-api/methods/#operation/meetingInvitation)
- [List meeting registrants](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrants)
- [Get a meeting poll](/docs/api/rest/reference/zoom-api/methods/#operation/meetingPollGet)
- [List meeting polls](/docs/api/rest/reference/zoom-api/methods/#operation/meetingPolls)
- [List upcoming meetings](/docs/api/rest/reference/zoom-api/methods/#operation/listUpcomingMeeting)
- [Get meeting's token](/docs/api/rest/reference/zoom-api/methods/#operation/meetingToken)

### meeting:read:admin

View all user meetings

**Associated APIs:**

- [Get livestream details](/docs/api/rest/reference/zoom-api/methods/#operation/getMeetingLiveStreamDetails)
- [List past meeting's poll results](/docs/api/rest/reference/zoom-api/methods/#operation/listPastMeetingPolls)
- [List meeting polls](/docs/api/rest/reference/zoom-api/methods/#operation/meetingPolls)
- [Get a meeting survey](/docs/api/rest/reference/zoom-api/methods/#operation/meetingSurveyGet)
- [List past meetings' Q&A](/docs/api/rest/reference/zoom-api/methods/#operation/listPastMeetingQA)
- [List past meeting instances](/docs/api/rest/reference/zoom-api/methods/#operation/pastMeetings)
- [Get past meeting participants](/docs/api/rest/reference/zoom-api/methods/#operation/pastMeetingParticipants)
- [List meetings](/docs/api/rest/reference/zoom-api/methods/#operation/meetings)
- [Get a meeting](/docs/api/rest/reference/zoom-api/methods/#operation/meeting)
- [Get past meeting details](/docs/api/rest/reference/zoom-api/methods/#operation/pastMeetingDetails)
- [List meeting templates](/docs/api/rest/reference/zoom-api/methods/#operation/listMeetingTemplates)
- [List meeting registrants](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrants)
- [List upcoming meetings](/docs/api/rest/reference/zoom-api/methods/#operation/listUpcomingMeeting)
- [List registration questions](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantsQuestionsGet)
- [Get meeting's token](/docs/api/rest/reference/zoom-api/methods/#operation/meetingToken)
- [Get meeting invitation](/docs/api/rest/reference/zoom-api/methods/#operation/meetingInvitation)
- [Get a meeting registrant](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantGet)
- [Get a meeting poll](/docs/api/rest/reference/zoom-api/methods/#operation/meetingPollGet)

### meeting:write

View and manage your meetings

**Associated APIs:**

- [Update registrant's status](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantStatus)
- [Add a meeting app](/docs/api/rest/reference/zoom-api/methods/#operation/meetingAppAdd)
- [Update livestream status](/docs/api/rest/reference/zoom-api/methods/#operation/meetingLiveStreamStatusUpdate)
- [Add a meeting registrant](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantCreate)
- [Delete a meeting poll](/docs/api/rest/reference/zoom-api/methods/#operation/meetingPollDelete)
- [Update a meeting poll](/docs/api/rest/reference/zoom-api/methods/#operation/meetingPollUpdate)
- [Delete a meeting survey](/docs/api/rest/reference/zoom-api/methods/#operation/meetingSurveyDelete)
- [Delete a meeting registrant](/docs/api/rest/reference/zoom-api/methods/#operation/meetingregistrantdelete)
- [Delete a live meeting message](/docs/api/rest/reference/zoom-api/methods/#operation/deleteMeetingChatMessageById)
- [Update registration questions](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantQuestionUpdate)
- [Create a meeting poll](/docs/api/rest/reference/zoom-api/methods/#operation/meetingPollCreate)
- [Perform batch poll creation](/docs/api/rest/reference/zoom-api/methods/#operation/createBatchPolls)
- [Perform batch registration](/docs/api/rest/reference/zoom-api/methods/#operation/addBatchRegistrants)
- [Create a meeting](/docs/api/rest/reference/zoom-api/methods/#operation/meetingCreate)
- [Delete a meeting app](/docs/api/rest/reference/zoom-api/methods/#operation/meetingAppDelete)
- [Update a meeting](/docs/api/rest/reference/zoom-api/methods/#operation/meetingUpdate)
- [Create a meeting's invite links](/docs/api/rest/reference/zoom-api/methods/#operation/meetingInviteLinksCreate)
- [Update a livestream](/docs/api/rest/reference/zoom-api/methods/#operation/meetingLiveStreamUpdate)
- [Update a meeting survey](/docs/api/rest/reference/zoom-api/methods/#operation/meetingSurveyUpdate)
- [Update meeting status](/docs/api/rest/reference/zoom-api/methods/#operation/meetingStatus)
- [Delete a meeting](/docs/api/rest/reference/zoom-api/methods/#operation/meetingDelete)
- [Create a meeting template from an existing meeting](/docs/api/rest/reference/zoom-api/methods/#operation/meetingTemplateCreate)
- [Use in-meeting controls](/docs/api/rest/reference/zoom-api/methods/#operation/inMeetingControl)
- [Update participant Real-Time Media Streams (RTMS) app status](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRTMSStatusUpdate)
- [Update a live meeting message](/docs/api/rest/reference/zoom-api/methods/#operation/updateMeetingChatMessageById)

### meeting:write:admin

View and manage all user meetings

**Associated APIs:**

- [Update a livestream](/docs/api/rest/reference/zoom-api/methods/#operation/meetingLiveStreamUpdate)
- [Perform batch registration](/docs/api/rest/reference/zoom-api/methods/#operation/addBatchRegistrants)
- [Create a meeting template from an existing meeting](/docs/api/rest/reference/zoom-api/methods/#operation/meetingTemplateCreate)
- [Delete a meeting app](/docs/api/rest/reference/zoom-api/methods/#operation/meetingAppDelete)
- [Create a meeting's invite links](/docs/api/rest/reference/zoom-api/methods/#operation/meetingInviteLinksCreate)
- [Update a meeting survey](/docs/api/rest/reference/zoom-api/methods/#operation/meetingSurveyUpdate)
- [Update meeting status](/docs/api/rest/reference/zoom-api/methods/#operation/meetingStatus)
- [Delete a live meeting message](/docs/api/rest/reference/zoom-api/methods/#operation/deleteMeetingChatMessageById)
- [Update a live meeting message](/docs/api/rest/reference/zoom-api/methods/#operation/updateMeetingChatMessageById)
- [Use in-meeting controls](/docs/api/rest/reference/zoom-api/methods/#operation/inMeetingControl)
- [Update participant Real-Time Media Streams (RTMS) app status](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRTMSStatusUpdate)
- [Delete a meeting](/docs/api/rest/reference/zoom-api/methods/#operation/meetingDelete)
- [Create a meeting poll](/docs/api/rest/reference/zoom-api/methods/#operation/meetingPollCreate)
- [Delete a meeting survey](/docs/api/rest/reference/zoom-api/methods/#operation/meetingSurveyDelete)
- [Add a meeting app](/docs/api/rest/reference/zoom-api/methods/#operation/meetingAppAdd)
- [Update livestream status](/docs/api/rest/reference/zoom-api/methods/#operation/meetingLiveStreamStatusUpdate)
- [Add a meeting registrant](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantCreate)
- [Delete a meeting registrant](/docs/api/rest/reference/zoom-api/methods/#operation/meetingregistrantdelete)
- [Delete a meeting poll](/docs/api/rest/reference/zoom-api/methods/#operation/meetingPollDelete)
- [Perform batch poll creation](/docs/api/rest/reference/zoom-api/methods/#operation/createBatchPolls)
- [Create a meeting](/docs/api/rest/reference/zoom-api/methods/#operation/meetingCreate)
- [Update a meeting](/docs/api/rest/reference/zoom-api/methods/#operation/meetingUpdate)
- [Update registrant's status](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantStatus)
- [Update a meeting poll](/docs/api/rest/reference/zoom-api/methods/#operation/meetingPollUpdate)
- [Update registration questions](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRegistrantQuestionUpdate)

### meeting:write:admin:sip_dialing

Get CRC dial string with passcode

**Associated APIs:**

- [Get a meeting SIP URI with passcode](/docs/api/rest/reference/zoom-api/methods/#operation/getSipDialingWithPasscode)

### meeting:write:sip_dialing

Get CRC dial string with passcode

**Associated APIs:**

- [Get a meeting SIP URI with passcode](/docs/api/rest/reference/zoom-api/methods/#operation/getSipDialingWithPasscode)

### meeting_summary:master

View and manage sub account's user meeting summaries

**Associated APIs:**

- [Get a meeting or webinar summary](/docs/api/rest/reference/zoom-api/ma/#operation/Getameetingsummary)
- [List an account's meeting or webinar summaries](/docs/api/rest/reference/zoom-api/ma/#operation/Listmeetingsummaries)
- [Delete a meeting or webinar summary](/docs/api/rest/reference/zoom-api/ma/#operation/Deletemeetingorwebinarsummary)

### meeting_summary:read

View your meeting summaries

**Associated APIs:**

- [Get a meeting or webinar summary](/docs/api/rest/reference/zoom-api/methods/#operation/Getameetingsummary)

### meeting_summary:read:admin

View all user meeting summaries

**Associated APIs:**

- [List an account's meeting or webinar summaries](/docs/api/rest/reference/zoom-api/methods/#operation/Listmeetingsummaries)
- [Get a meeting or webinar summary](/docs/api/rest/reference/zoom-api/methods/#operation/Getameetingsummary)

### meeting_token:read:admin:live_streaming

View live streaming meeting token information

**Associated APIs:**

- [Get a meeting's join token for live streaming](/docs/api/rest/reference/zoom-api/methods/#operation/meetingLiveStreamingJoinToken)

### meeting_token:read:admin:local_archiving

View local archiving meeting token information

**Associated APIs:**

- [Get a meeting's archive token for local archiving](/docs/api/rest/reference/zoom-api/methods/#operation/meetingLocalArchivingArchiveToken)

### meeting_token:read:admin:local_recording

This scope allows an app to view an account's users' local recording meeting token information

**Associated APIs:**

- [Get a meeting's join token for local recording](/docs/api/rest/reference/zoom-api/methods/#operation/meetingLocalRecordingJoinToken)

### meeting_token:read:live_streaming

View live streaming meeting token information

**Associated APIs:**

- [Get a meeting's join token for live streaming](/docs/api/rest/reference/zoom-api/methods/#operation/meetingLiveStreamingJoinToken)

### meeting_token:read:local_recording

This scope allows an app to view a user's local recording meeting token information

**Associated APIs:**

- [Get a meeting's join token for local recording](/docs/api/rest/reference/zoom-api/methods/#operation/meetingLocalRecordingJoinToken)

## NumberManagement

### number_management_numbers:read:admin

View all phone number detail in "Number Management".

### number_management_numbers:read:master

View and manage sub account's phone number detail in "Number Management".

### number_management_numbers:write:admin

Manage phone number detail in "Number Management".

### number_management_numbers:write:master

Manage sub account's phone number detail in "Number Management".

## PAC

### pac:master

**Associated APIs:**

- [List a user's PAC accounts](/docs/api/rest/reference/zoom-api/ma/#operation/userPACs)

### pac:read

View your audio conference info

**Associated APIs:**

- [List a user's PAC accounts](/docs/api/rest/reference/zoom-api/methods/#operation/userPACs)

### pac:read:admin

View all users' audio conference info

**Associated APIs:**

- [List a user's PAC accounts](/docs/api/rest/reference/zoom-api/methods/#operation/userPACs)

## Phone

### phone:master

View and manage all sub accounts' Zoom Phone information

**Associated APIs:**

- [Delete an extension's inbound block rule](/docs/api/rest/reference/phone/ma/#operation/DeleteExtensiontLevelInboundBlockRules)
- [Delete users from a directory](/docs/api/rest/reference/phone/ma/#operation/DeleteUsersFromDirectory)
- [Get device details](/docs/api/rest/reference/phone/ma/#operation/getADevice)
- [Get a list of monitoring groups on an account](/docs/api/rest/reference/phone/ma/#operation/listMonitoringGroup)
- [Upload fax file](/docs/api/rest/reference/phone/ma/#operation/UploadFaxFiles)
- [Update a user's profile](/docs/api/rest/reference/phone/ma/#operation/updateUserProfile)
- [Unassign a member](/docs/api/rest/reference/phone/ma/#operation/unassignMemberFromCallQueue)
- [Add audio items](/docs/api/rest/reference/phone/ma/#operation/AddAudioItem)
- [Update user policy](/docs/api/rest/reference/phone/ma/#operation/updateUserPolicy)
- [Add a Zoom Room to a Zoom Phone](/docs/api/rest/reference/phone/ma/#operation/addZoomRoom)
- [Update user level outbound calling exception rule](/docs/api/rest/reference/phone/ma/#operation/UpdateUserOutboundCallingExceptionRule)
- [Update an emergency address](/docs/api/rest/reference/phone/ma/#operation/updateEmergencyAddress)
- [Get call log details](/docs/api/rest/reference/phone/ma/#operation/getCallLogDetails)
- [Update an SLG policy setting](/docs/api/rest/reference/phone/ma/#operation/updateSLGPolicySubSetting)
- [List call logs](/docs/api/rest/reference/phone/ma/#operation/listCallLogsMetrics)
- [Get an auto receptionist](/docs/api/rest/reference/phone/ma/#operation/getAutoReceptionistDetail)
- [Delete a blocked list](/docs/api/rest/reference/phone/ma/#operation/deleteABlockedList)
- [List auto receptionists](/docs/api/rest/reference/phone/ma/#operation/listAutoReceptionists)
- [Assign a phone number to a user](/docs/api/rest/reference/phone/ma/#operation/assignPhoneNumber)
- [Download a phone recording transcript](/docs/api/rest/reference/phone/ma/#operation/phoneDownloadRecordingTranscript)
- [Add a policy subsetting to a call queue](/docs/api/rest/reference/phone/ma/#operation/addCQPolicySubSetting)
- [Update account level outbound calling countries or regions](/docs/api/rest/reference/phone/ma/#operation/UpdateAccountOutboundCallingCountriesOrRegions)
- [Add a client code to a call history](/docs/api/rest/reference/phone/ma/#operation/addClientCodeToCallHistory)
- [Assign phone numbers to a common area](/docs/api/rest/reference/phone/ma/#operation/assignPhoneNumbersToCommonArea)
- [Unassign a calling plan from the common area](/docs/api/rest/reference/phone/ma/#operation/unassignCallingPlansFromCommonArea)
- [Get blocked list details](/docs/api/rest/reference/phone/ma/#operation/getABlockedList)
- [Remove a member from a private directory](/docs/api/rest/reference/phone/ma/#operation/removeAMemberFromAPrivateDirectory)
- [Add phone numbers for users' customized outbound caller ID](/docs/api/rest/reference/phone/ma/#operation/addUserOutboundCallerNumbers)
- [Delete a call queue](/docs/api/rest/reference/phone/ma/#operation/deleteACallQueue)
- [List real time location for IP phones](/docs/api/rest/reference/phone/ma/#operation/listPhoneRealtimelocation)
- [Delete a shared line group](/docs/api/rest/reference/phone/ma/#operation/deleteASharedLineGroup)
- [Create a call queue](/docs/api/rest/reference/phone/ma/#operation/createCallQueue)
- [List opt statuses of phone numbers assigned to SMS campaign](/docs/api/rest/reference/phone/ma/#operation/getNumberCampaignOptStatus)
- [Update the group call pickup information](/docs/api/rest/reference/phone/ma/#operation/updateGCP)
- [Add members to roles](/docs/api/rest/reference/phone/ma/#operation/AddRoleMembers)
- [Get common area settings](/docs/api/rest/reference/phone/ma/#operation/getCommonAreaSettings)
- [Sync user's call history](/docs/api/rest/reference/phone/ma/#operation/syncUserCallHistory)
- [List setting templates](/docs/api/rest/reference/phone/ma/#operation/listSettingTemplates)
- [Get call QoS](/docs/api/rest/reference/phone/ma/#operation/getCallQoS)
- [List customized outbound caller ID phone numbers](/docs/api/rest/reference/phone/ma/#operation/listSiteCustomizeOutboundCallerNumbers)
- [List users' phone numbers for a customized outbound caller ID](/docs/api/rest/reference/phone/ma/#operation/listUserCustomizeOutboundCallerNumbers)
- [Get user voicemail details from a call log](/docs/api/rest/reference/phone/ma/#operation/getVoicemailDetailsByCallIdOrCallLogId)
- [Get group policy details](/docs/api/rest/reference/phone/ma/#operation/GetGroupPolicyDetails)
- [Delete an audio item](/docs/api/rest/reference/phone/ma/#operation/DeleteAudioItem)
- [Get user level outbound calling countries and regions](/docs/api/rest/reference/phone/ma/#operation/GetUserOutboundCallingCountriesAndRegions)
- [Update an alert setting](/docs/api/rest/reference/phone/ma/#operation/UpdateAnAlertSetting)
- [Delete a device](/docs/api/rest/reference/phone/ma/#operation/deleteADevice)
- [Create a blocked list](/docs/api/rest/reference/phone/ma/#operation/addAnumberToBlockedList)
- [Assign an entity to a device](/docs/api/rest/reference/phone/ma/#operation/addExtensionsToADevice)
- [Update Recording Status](/docs/api/rest/reference/phone/ma/#operation/UpdateRecordingStatus)
- [Update a user's shared access setting](/docs/api/rest/reference/phone/ma/#operation/updateUserSetting)
- [Remove a Zoom Room from a ZP account](/docs/api/rest/reference/phone/ma/#operation/RemoveZoomRoom)
- [Get account's call logs](/docs/api/rest/reference/phone/ma/#operation/accountCallLogs)
- [Delete an account's inbound blocked statistics](/docs/api/rest/reference/phone/ma/#operation/DeleteAccountLevelInboundBlockedStatistics)
- [Get fax charges usage report](/docs/api/rest/reference/phone/ma/#operation/Getfaxchargesusagereport)
- [List phone users](/docs/api/rest/reference/phone/ma/#operation/listPhoneUsers)
- [Update Voicemail Read Status](/docs/api/rest/reference/phone/ma/#operation/updateVoicemailReadStatus)
- [Update a shared line group policy](/docs/api/rest/reference/phone/ma/#operation/updateSharedLineGroupPolicy)
- [Update a provision template](/docs/api/rest/reference/phone/ma/#operation/updateProvisionTemplate)
- [Delete common area level outbound calling exception rule](/docs/api/rest/reference/phone/ma/#operation/deleteCommonAreaOutboundCallingExceptionRule)
- [Delete directory backup routing rule](/docs/api/rest/reference/phone/ma/#operation/deleteRoutingRule)
- [Assign numbers to a call queue](/docs/api/rest/reference/phone/ma/#operation/assignPhoneToCallQueue)
- [List call queues](/docs/api/rest/reference/phone/ma/#operation/listCallQueues)
- [Add a site setting](/docs/api/rest/reference/phone/ma/#operation/addSiteSetting)
- [Add a setting template](/docs/api/rest/reference/phone/ma/#operation/addSettingTemplate)
- [Get emergency address details](/docs/api/rest/reference/phone/ma/#operation/getEmergencyAddress)
- [List audio items](/docs/api/rest/reference/phone/ma/#operation/ListAudioItems)
- [Update an audio item](/docs/api/rest/reference/phone/ma/#operation/UpdateAudioItem)
- [Get call queue recordings](/docs/api/rest/reference/phone/ma/#operation/getCallQueueRecordings)
- [List Zoom Rooms without Zoom Phone assignment](/docs/api/rest/reference/phone/ma/#operation/listUnassignedZoomRooms)
- [Add peering phone numbers](/docs/api/rest/reference/phone/ma/#operation/addPeeringPhoneNumbers)
- [Apply template to common areas](/docs/api/rest/reference/phone/ma/#operation/ApplyTemplatetoCommonAreas)
- [Update phone account settings](/docs/api/rest/reference/phone/ma/#operation/updatePhoneSettings)
- [Generate activation codes for common areas](/docs/api/rest/reference/phone/ma/#operation/Generateactivationcodesforcommonareas)
- [Update a shared line group](/docs/api/rest/reference/phone/ma/#operation/updateASharedLineGroup)
- [Delete an emergency location](/docs/api/rest/reference/phone/ma/#operation/deleteLocation)
- [List an extension's inbound block rules](/docs/api/rest/reference/phone/ma/#operation/ListExtensionLevelInboundBlockRules)
- [Remove a calling plan from a Zoom Room](/docs/api/rest/reference/phone/ma/#operation/unassignCallingPlanFromRoom)
- [Get phone account settings](/docs/api/rest/reference/phone/ma/#operation/phoneSetting)
- [List plan information](/docs/api/rest/reference/phone/ma/#operation/listPhonePlans)
- [Remove members from call pickup group](/docs/api/rest/reference/phone/ma/#operation/removeGCPMembers)
- [Update common area level outbound calling exception rule](/docs/api/rest/reference/phone/ma/#operation/UpdateCommonAreaOutboundCallingExceptionRule)
- [Get a phone number](/docs/api/rest/reference/phone/ma/#operation/getPhoneNumberDetails)
- [Add BYOC phone numbers](/docs/api/rest/reference/phone/ma/#operation/addBYOCNumber)
- [Update account policy](/docs/api/rest/reference/phone/ma/#operation/updateAccountPolicy)
- [Update Auto Delete Field](/docs/api/rest/reference/phone/ma/#operation/UpdateAutoDeleteField)
- [List nomadic emergency services users](/docs/api/rest/reference/phone/ma/#operation/listUserNomadicEmergencyServices)
- [Get alert setting details](/docs/api/rest/reference/phone/ma/#operation/GetAlertSettingDetails)
- [Add members to a monitoring group](/docs/api/rest/reference/phone/ma/#operation/addMembers)
- [Add an external contact](/docs/api/rest/reference/phone/ma/#operation/addExternalContact)
- [Delete a user's call log](/docs/api/rest/reference/phone/ma/#operation/deleteCallLog)
- [Unassign all phone numbers](/docs/api/rest/reference/phone/ma/#operation/unassignAllPhoneNumsAutoReceptionist)
- [Get a Zoom Room under Zoom Phone license](/docs/api/rest/reference/phone/ma/#operation/getZoomRoom)
- [Delete site level outbound calling exception rule](/docs/api/rest/reference/phone/ma/#operation/deleteSiteOutboundCallingExceptionRule)
- [The list of shared line groups](/docs/api/rest/reference/phone/ma/#operation/listSharedLineGroups)
- [Delete an emergency address](/docs/api/rest/reference/phone/ma/#operation/deleteEmergencyAddress)
- [List activation codes](/docs/api/rest/reference/phone/ma/#operation/listActivationCodes)
- [Batch add emergency service locations](/docs/api/rest/reference/phone/ma/#operation/batchAddLocations)
- [List phone numbers](/docs/api/rest/reference/phone/ma/#operation/listCRPhoneNumbers)
- [Send fax](/docs/api/rest/reference/phone/ma/#operation/SendEFax)
- [List emergency addresses](/docs/api/rest/reference/phone/ma/#operation/listEmergencyAddresses)
- [List firmware update rules](/docs/api/rest/reference/phone/ma/#operation/ListFirmwareRules)
- [Get call recordings](/docs/api/rest/reference/phone/ma/#operation/getPhoneRecordings)
- [Update a phone number](/docs/api/rest/reference/phone/ma/#operation/updatePhoneNumberDetails)
- [Update user level outbound calling countries or regions](/docs/api/rest/reference/phone/ma/#operation/UpdateUserOutboundCallingCountriesOrRegions)
- [Update a device](/docs/api/rest/reference/phone/ma/#operation/updateADevice)
- [Unassign a member from a shared line group](/docs/api/rest/reference/phone/ma/#operation/deleteAMemberSLG)
- [Update an auto receptionist policy](/docs/api/rest/reference/phone/ma/#operation/updateAutoReceptionistPolicy)
- [Sync user's call logs](/docs/api/rest/reference/phone/ma/#operation/syncUserCallLogs)
- [Add an emergency address](/docs/api/rest/reference/phone/ma/#operation/addEmergencyAddress)
- [Add a policy setting to a shared line group](/docs/api/rest/reference/phone/ma/#operation/addSLGPolicySubSetting)
- [Get account policy details](/docs/api/rest/reference/phone/ma/#operation/GetAccountPolicyDetails)
- [List common areas](/docs/api/rest/reference/phone/ma/#operation/listCommonAreas)
- [Delete an external contact](/docs/api/rest/reference/phone/ma/#operation/deleteAExternalContact)
- [List ported numbers](/docs/api/rest/reference/phone/ma/#operation/listPortedNumbers)
- [Unassign members from a shared line group](/docs/api/rest/reference/phone/ma/#operation/deleteMembersOfSLG)
- [Get a provision template](/docs/api/rest/reference/phone/ma/#operation/GetProvisionTemplate)
- [Get user's recordings](/docs/api/rest/reference/phone/ma/#operation/phoneUserRecordings)
- [Delete a monitoring group](/docs/api/rest/reference/phone/ma/#operation/deleteMonitoringGroup)
- [Update a phone role](/docs/api/rest/reference/phone/ma/#operation/UpdatePhoneRole)
- [Delete a common area](/docs/api/rest/reference/phone/ma/#operation/deleteCommonArea)
- [Sync SMS by session ID](/docs/api/rest/reference/phone/ma/#operation/smsSessionSync)
- [Add common area level outbound calling exception rule](/docs/api/rest/reference/phone/ma/#operation/AddCommonAreaOutboundCallingExceptionRule)
- [Get members of a monitoring group](/docs/api/rest/reference/phone/ma/#operation/listMembers)
- [Get call details from call log](/docs/api/rest/reference/phone/ma/#operation/getCallLogMetricsDetails)
- [Add members to a call queue](/docs/api/rest/reference/phone/ma/#operation/addMembersToCallQueue)
- [List blocked lists](/docs/api/rest/reference/phone/ma/#operation/listBlockedList)
- [List tracked locations](/docs/api/rest/reference/phone/ma/#operation/listTrackedLocations)
- [Update common area pin code](/docs/api/rest/reference/phone/ma/#operation/UpdateCommonAreaPinCode)
- [Get a phone site setting](/docs/api/rest/reference/phone/ma/#operation/getSiteSettingForType)
- [Add phone numbers for an account's customized outbound caller ID](/docs/api/rest/reference/phone/ma/#operation/addOutboundCallerNumbers)
- [List BYOC SIP trunks](/docs/api/rest/reference/phone/ma/#operation/listBYOCSIPTrunk)
- [Get SMS session details](/docs/api/rest/reference/phone/ma/#operation/smsSessionDetails)
- [Get call queue details](/docs/api/rest/reference/phone/ma/#operation/getACallQueue)
- [List users in directory](/docs/api/rest/reference/phone/ma/#operation/ListUsersFromDirectory)
- [Reboot a desk phone](/docs/api/rest/reference/phone/ma/#operation/rebootPhoneDevice)
- [Update opt statuses of phone numbers assigned to SMS campaign](/docs/api/rest/reference/phone/ma/#operation/updateNumberCampaignOptStatus)
- [Get monitoring group by ID](/docs/api/rest/reference/phone/ma/#operation/getMonitoringGroupById)
- [Get user's SMS sessions](/docs/api/rest/reference/phone/ma/#operation/userSmsSession)
- [Get SMS/MMS charges usage report](/docs/api/rest/reference/phone/ma/#operation/GetSMSChargesUsageReport)
- [Batch update device line key position](/docs/api/rest/reference/phone/ma/#operation/batchUpdateDeviceLineKeySetting)
- [Delete a user's shared access setting](/docs/api/rest/reference/phone/ma/#operation/deleteUserSetting)
- [Unassign an entity from the device](/docs/api/rest/reference/phone/ma/#operation/deleteExtensionFromADevice)
- [Assign phone numbers](/docs/api/rest/reference/phone/ma/#operation/assignPhoneNumbersAutoReceptionist)
- [Update emergency service location](/docs/api/rest/reference/phone/ma/#operation/updateLocation)
- [Assign a phone number to SMS campaign](/docs/api/rest/reference/phone/ma/#operation/assignCampaignPhoneNumbers)
- [List an account's inbound blocked statistics](/docs/api/rest/reference/phone/ma/#operation/ListAccountLevelInboundBlockedStatistics)
- [Update common area](/docs/api/rest/reference/phone/ma/#operation/updateCommonArea)
- [Download a phone voicemail](/docs/api/rest/reference/phone/ma/#operation/phoneDownloadVoicemailFile)
- [Delete firmware update rule](/docs/api/rest/reference/phone/ma/#operation/DeleteFirmwareUpdateRule)
- [Get account's SMS sessions](/docs/api/rest/reference/phone/ma/#operation/accountSmsSession)
- [Download fax file](/docs/api/rest/reference/phone/ma/#operation/Downloadfaxfile)
- [Add directory backup routing rule](/docs/api/rest/reference/phone/ma/#operation/addRoutingRule)
- [Get a user's profile settings](/docs/api/rest/reference/phone/ma/#operation/phoneUserSettings)
- [Get ported numbers details](/docs/api/rest/reference/phone/ma/#operation/getPortedNumbersDetails)
- [Unassign a phone number](/docs/api/rest/reference/phone/ma/#operation/unAssignPhoneNumCallQueue)
- [Delete a call recording](/docs/api/rest/reference/phone/ma/#operation/deleteCallRecording)
- [Get account voicemails](/docs/api/rest/reference/phone/ma/#operation/accountVoiceMails)
- [Add a device](/docs/api/rest/reference/phone/ma/#operation/addPhoneDevice)
- [List real time location for users](/docs/api/rest/reference/phone/ma/#operation/listUserRealtimeLocation)
- [Add an audio item for text-to-speech conversion](/docs/api/rest/reference/phone/ma/#operation/AddAnAudio)
- [Activate phone numbers](/docs/api/rest/reference/phone/ma/#operation/activeCRPhoneNumbers)
- [Add a user's shared access setting](/docs/api/rest/reference/phone/ma/#operation/addUserSetting)
- [Update peering phone numbers](/docs/api/rest/reference/phone/ma/#operation/updatePeeringPhoneNumbers)
- [Add members to a shared line group](/docs/api/rest/reference/phone/ma/#operation/addMembersToSharedLineGroup)
- [Get extension's fax logs](/docs/api/rest/reference/phone/ma/#operation/Getuser'sfaxlogs)
- [Update group policy](/docs/api/rest/reference/phone/ma/#operation/updateGroupPolicy)
- [Get operation logs report](/docs/api/rest/reference/phone/ma/#operation/getPSOperationLogs)
- [List phone sites](/docs/api/rest/reference/phone/ma/#operation/listPhoneSites)
- [Unassign phone numbers from common area](/docs/api/rest/reference/phone/ma/#operation/unassignPhoneNumbersFromCommonArea)
- [Add a client code to a call log](/docs/api/rest/reference/phone/ma/#operation/addClientCodeToCallLog)
- [Get directory backup routing rule](/docs/api/rest/reference/phone/ma/#operation/getRoutingRule)
- [Add a call handling setting](/docs/api/rest/reference/phone/ma/#operation/addCallHandling)
- [List phone roles](/docs/api/rest/reference/phone/ma/#operation/ListPhoneRoles)
- [List billing accounts](/docs/api/rest/reference/phone/ma/#operation/listBillingAccount)
- [Get account level outbound calling countries and regions](/docs/api/rest/reference/phone/ma/#operation/GetAccountOutboundCallingCountriesAndRegions)
- [Delete account level outbound calling exception rule](/docs/api/rest/reference/phone/ma/#operation/deleteAccountOutboundCallingExceptionRule)
- [Delete phone numbers for an account's customized outbound caller ID](/docs/api/rest/reference/phone/ma/#operation/deleteOutboundCallerNumbers)
- [Delete a phone role](/docs/api/rest/reference/phone/ma/#operation/DeletePhoneRole)
- [Post SMS message](/docs/api/rest/reference/phone/ma/#operation/postSmsMessage)
- [Delete a voicemail](/docs/api/rest/reference/phone/ma/#operation/deleteVoicemail)
- [Batch add users](/docs/api/rest/reference/phone/ma/#operation/batchAddUsers)
- [Get line key position and settings information](/docs/api/rest/reference/phone/ma/#operation/listLineKeySetting)
- [Sync deskphones](/docs/api/rest/reference/phone/ma/#operation/syncPhoneDevice)
- [Update an auto receptionist](/docs/api/rest/reference/phone/ma/#operation/updateAutoReceptionist)
- [Update user's calling plan](/docs/api/rest/reference/phone/ma/#operation/updateCallingPlan)
- [List account level outbound calling exception rules](/docs/api/rest/reference/phone/ma/#operation/listAccountOutboundCallingExceptionRule)
- [Get role information](/docs/api/rest/reference/phone/ma/#operation/getRoleInformation)
- [Update phone site details](/docs/api/rest/reference/phone/ma/#operation/updateSiteDetails)
- [List emergency service locations](/docs/api/rest/reference/phone/ma/#operation/listLocations)
- [List an account's customized outbound caller ID phone numbers](/docs/api/rest/reference/phone/ma/#operation/listCustomizeOutboundCallerNumbers)
- [Delete group call pickup objects](/docs/api/rest/reference/phone/ma/#operation/deleteGCP)
- [Get voicemail details](/docs/api/rest/reference/phone/ma/#operation/getVoicemailDetails)
- [Get emergency service location details](/docs/api/rest/reference/phone/ma/#operation/getLocation)
- [Add an emergency service location](/docs/api/rest/reference/phone/ma/#operation/addLocation)
- [Update auto receptionist IVR](/docs/api/rest/reference/phone/ma/#operation/updateAutoReceptionistIVR)
- [Update a user's profile settings](/docs/api/rest/reference/phone/ma/#operation/updateUserSettings)
- [Get auto receptionist IVR](/docs/api/rest/reference/phone/ma/#operation/getAutoReceptionistIVR)
- [List site level outbound calling exception rules](/docs/api/rest/reference/phone/ma/#operation/listSiteOutboundCallingExceptionRule)
- [Update a setting template](/docs/api/rest/reference/phone/ma/#operation/updateSettingTemplate)
- [Get group phone settings](/docs/api/rest/reference/phone/ma/#operation/getGroupPhoneSettings)
- [Add members to a private directory](/docs/api/rest/reference/phone/ma/#operation/addMembersToAPrivateDirectory)
- [List updatable firmwares](/docs/api/rest/reference/phone/ma/#operation/ListFirmwares)
- [Add a group call pickup object](/docs/api/rest/reference/phone/ma/#operation/addGCP)
- [Download a phone recording](/docs/api/rest/reference/phone/ma/#operation/phoneDownloadRecordingFile)
- [Get site level outbound calling countries and regions](/docs/api/rest/reference/phone/ma/#operation/GetSiteOutboundCallingCountriesAndRegions)
- [Mark a phone number as blocked for all extensions](/docs/api/rest/reference/phone/ma/#operation/MarkPhoneNumberAsBlockedForAllExtensions)
- [Delete a call handling setting](/docs/api/rest/reference/phone/ma/#operation/deleteCallHandling)
- [List common area level outbound calling exception rules](/docs/api/rest/reference/phone/ma/#operation/listCommonAreaOutboundCallingExceptionRule)
- [Delete a line key setting.](/docs/api/rest/reference/phone/ma/#operation/DeleteLineKey)
- [List opt statuses of phone numbers assigned to SMS consent](/docs/api/rest/reference/phone/ma/#operation/getNumberConsentOptStatus)
- [Create a monitoring group](/docs/api/rest/reference/phone/ma/#operation/createMonitoringGroup)
- [Remove all monitors or monitored members from a monitoring group](/docs/api/rest/reference/phone/ma/#operation/removeMembers)
- [Get setting template details](/docs/api/rest/reference/phone/ma/#operation/getSettingTemplate)
- [Delete a non-primary auto receptionist](/docs/api/rest/reference/phone/ma/#operation/deleteAutoReceptionist)
- [Update a call handling setting](/docs/api/rest/reference/phone/ma/#operation/updateCallHandling)
- [Create a phone site](/docs/api/rest/reference/phone/ma/#operation/createPhoneSite)
- [Update common area level outbound calling countries or regions](/docs/api/rest/reference/phone/ma/#operation/UpdateCommonAreaOutboundCallingCountriesOrRegions)
- [Get User AI Call Summary Detail](/docs/api/rest/reference/phone/ma/#operation/getUserAICallSummary)
- [Get common area details](/docs/api/rest/reference/phone/ma/#operation/getACommonArea)
- [List directory backup routing rules](/docs/api/rest/reference/phone/ma/#operation/listRoutingRule)
- [Update the site setting](/docs/api/rest/reference/phone/ma/#operation/updateSiteSetting)
- [Delete a site setting](/docs/api/rest/reference/phone/ma/#operation/deleteSiteSetting)
- [Delete unassigned phone numbers](/docs/api/rest/reference/phone/ma/#operation/deleteUnassignedPhoneNumbers)
- [Delete a phone site](/docs/api/rest/reference/phone/ma/#operation/deletePhoneSite)
- [List an account's Zoom Phone settings](/docs/api/rest/reference/phone/ma/#operation/listZoomPhoneAccountSettings)
- [Get fax log details](/docs/api/rest/reference/phone/ma/#operation/GetFaxLogDetails)
- [Get a shared line group policy](/docs/api/rest/reference/phone/ma/#operation/getSharedLineGroupPolicy)
- [Add customized outbound caller ID phone numbers](/docs/api/rest/reference/phone/ma/#operation/addSiteOutboundCallerNumbers)
- [Get a user's profile](/docs/api/rest/reference/phone/ma/#operation/phoneUser)
- [Get call pickup group by ID](/docs/api/rest/reference/phone/ma/#operation/GetGCP)
- [List call queue members](/docs/api/rest/reference/phone/ma/#operation/listCallQueueMembers)
- [List call pickup group members](/docs/api/rest/reference/phone/ma/#operation/listGCPMembers)
- [Duplicate a phone role](/docs/api/rest/reference/phone/ma/#operation/DuplicatePhoneRole)
- [Update a blocked list](/docs/api/rest/reference/phone/ma/#operation/updateBlockedList)
- [List members in a role](/docs/api/rest/reference/phone/ma/#operation/ListRoleMembers)
- [List group call pickup objects](/docs/api/rest/reference/phone/ma/#operation/listGCP)
- [Add a provision template](/docs/api/rest/reference/phone/ma/#operation/addProvisionTemplate)
- [Update a policy subsetting](/docs/api/rest/reference/phone/ma/#operation/updatePolicy)
- [List carrier peering phone numbers.](/docs/api/rest/reference/phone/ma/#operation/listCarrierPeeringPhoneNumbers)
- [Assign calling plan to a user](/docs/api/rest/reference/phone/ma/#operation/assignCallingPlan)
- [Remove users' customized outbound caller ID phone numbers](/docs/api/rest/reference/phone/ma/#operation/deleteUserOutboundCallerNumbers)
- [Delete a user's call history](/docs/api/rest/reference/phone/ma/#operation/deleteUserCallHistory)
- [List SMS campaigns](/docs/api/rest/reference/phone/ma/#operation/listAccountSMSCampaigns)
- [Delete common area setting](/docs/api/rest/reference/phone/ma/#operation/deleteCommonAreaSetting)
- [Add members to a call pickup group](/docs/api/rest/reference/phone/ma/#operation/addGCPMembers)
- [List devices](/docs/api/rest/reference/phone/ma/#operation/listPhoneDevices)
- [Update a monitoring group](/docs/api/rest/reference/phone/ma/#operation/updateMonitoringGroup)
- [List private directory members](/docs/api/rest/reference/phone/ma/#operation/listPrivateDirectoryMembers)
- [List user's SMS sessions in descending order](/docs/api/rest/reference/phone/ma/#operation/GetSmsSessions)
- [Remove a phone number from a Zoom Room](/docs/api/rest/reference/phone/ma/#operation/UnassignPhoneNumberFromZoomRoom)
- [List shared line appearances](/docs/api/rest/reference/phone/ma/#operation/listSharedLineAppearances)
- [Add users to a directory](/docs/api/rest/reference/phone/ma/#operation/AddUsersToDirectory)
- [Remove customized outbound caller ID phone numbers](/docs/api/rest/reference/phone/ma/#operation/deleteSiteOutboundCallerNumbers)
- [Delete a phone number](/docs/api/rest/reference/phone/ma/#operation/deleteCRPhoneNumber)
- [Add an account's inbound block rule](/docs/api/rest/reference/phone/ma/#operation/AddAccountLevelInboundBlockRules)
- [Add common area setting](/docs/api/rest/reference/phone/ma/#operation/AddCommonAreaSetting)
- [Remove a member from a monitoring group](/docs/api/rest/reference/phone/ma/#operation/removeMember)
- [Delete an account's inbound block rule](/docs/api/rest/reference/phone/ma/#operation/DeleteAccountLevelInboundBlockRules)
- [List alert settings with paging query](/docs/api/rest/reference/phone/ma/#operation/ListAlertSettingsWithPagingQuery)
- [Get external contact details](/docs/api/rest/reference/phone/ma/#operation/getAExternalContact)
- [Update an account's inbound block rule](/docs/api/rest/reference/phone/ma/#operation/UpdateAccountLevelInboundBlockRule)
- [Assign phone numbers to a Zoom Room](/docs/api/rest/reference/phone/ma/#operation/assignPhoneNumberToZoomRoom)
- [List past call metrics](/docs/api/rest/reference/phone/ma/#operation/listPastCallMetrics)
- [List Smartphones](/docs/api/rest/reference/phone/ma/#operation/ListSmartphones)
- [Update external contact](/docs/api/rest/reference/phone/ma/#operation/updateExternalContact)
- [Add a common area](/docs/api/rest/reference/phone/ma/#operation/addCommonArea)
- [Create a shared line group](/docs/api/rest/reference/phone/ma/#operation/createASharedLineGroup)
- [Get an audio item](/docs/api/rest/reference/phone/ma/#operation/GetAudioItem)
- [List an account's inbound block rules](/docs/api/rest/reference/phone/ma/#operation/ListAccountLevelInboundBlockRules)
- [Add an alert setting](/docs/api/rest/reference/phone/ma/#operation/AddAnAlertSetting)
- [Delete user level outbound calling exception rule](/docs/api/rest/reference/phone/ma/#operation/deleteUserOutboundCallingExceptionRule)
- [Update site level outbound calling exception rule](/docs/api/rest/reference/phone/ma/#operation/UpdateSiteOutboundCallingExceptionRule)
- [Remove peering phone numbers](/docs/api/rest/reference/phone/ma/#operation/deletePeeringPhoneNumbers)
- [Add account level outbound calling exception rule](/docs/api/rest/reference/phone/ma/#operation/AddAccountOutboundCallingExceptionRule)
- [Delete members in a role](/docs/api/rest/reference/phone/ma/#operation/DelRoleMembers)
- [Update a call queue's policy subsetting](/docs/api/rest/reference/phone/ma/#operation/updateCQPolicySubSetting)
- [Update common area setting](/docs/api/rest/reference/phone/ma/#operation/UpdateCommonAreaSetting)
- [List user's opt statuses of phone numbers](/docs/api/rest/reference/phone/ma/#operation/getUserNumberCampaignOptStatus)
- [Update a Zoom Room under Zoom Phone license](/docs/api/rest/reference/phone/ma/#operation/updateZoomRoom)
- [Update multiple users' properties in batch](/docs/api/rest/reference/phone/ma/#operation/updateUsersPropertiesInBatch)
- [Update a private directory member](/docs/api/rest/reference/phone/ma/#operation/updateAPrivateDirectoryMember)
- [Add users to a directory of a site](/docs/api/rest/reference/phone/ma/#operation/AddUsersToDirectoryBySite)
- [Create phone numbers](/docs/api/rest/reference/phone/ma/#operation/createCRPhoneNumbers)
- [Update directory backup routing rule](/docs/api/rest/reference/phone/ma/#operation/updateRoutingRule)
- [List SIP groups](/docs/api/rest/reference/phone/ma/#operation/listSipGroups)
- [List users permission for location sharing](/docs/api/rest/reference/phone/ma/#operation/listUserLocationSharingPermission)
- [Get device line keys information](/docs/api/rest/reference/phone/ma/#operation/listDeviceLineKeySetting)
- [Update account level outbound calling exception rule](/docs/api/rest/reference/phone/ma/#operation/UpdateAccountOutboundCallingExceptionRule)
- [Update a site's unassigned phone numbers](/docs/api/rest/reference/phone/ma/#operation/updateSiteForUnassignedPhoneNumbers)
- [List peering phone numbers](/docs/api/rest/reference/phone/ma/#operation/listPeeringPhoneNumbers)
- [Get call charges usage report](/docs/api/rest/reference/phone/ma/#operation/GetCallChargesUsageReport)
- [Add a firmware update rule](/docs/api/rest/reference/phone/ma/#operation/AddFirmwareRule)
- [Update site level outbound calling countries or regions](/docs/api/rest/reference/phone/ma/#operation/UpdateSiteOutboundCallingCountriesOrRegions)
- [Get user policy details](/docs/api/rest/reference/phone/ma/#operation/GetUserPolicyDetails)
- [List calling plans](/docs/api/rest/reference/phone/ma/#operation/listCallingPlans)
- [Add an extension's inbound block rule](/docs/api/rest/reference/phone/ma/#operation/AddExtensiontLevelInboundBlockRules)
- [Get firmware update rule information](/docs/api/rest/reference/phone/ma/#operation/GetFirmwareRuleDetail)
- [Batch update line key position and settings information](/docs/api/rest/reference/phone/ma/#operation/BatchUpdateLineKeySetting)
- [Unassign all members](/docs/api/rest/reference/phone/ma/#operation/unassignAllMembers)
- [Get user's call logs](/docs/api/rest/reference/phone/ma/#operation/phoneUserCallLogs)
- [Update provision template of a device](/docs/api/rest/reference/phone/ma/#operation/updateProvisionTemplateToDevice)
- [Get account's fax logs](/docs/api/rest/reference/phone/ma/#operation/GetAccount'sFaxLogs)
- [Delete an alert setting](/docs/api/rest/reference/phone/ma/#operation/DeleteAnAlertSetting)
- [Unassign user's calling plan](/docs/api/rest/reference/phone/ma/#operation/unassignCallingPlan)
- [Get SMS by message ID](/docs/api/rest/reference/phone/ma/#operation/smsByMessageId)
- [Delete a policy subsetting](/docs/api/rest/reference/phone/ma/#operation/DeletePolicy)
- [Get recording by call ID](/docs/api/rest/reference/phone/ma/#operation/getPhoneRecordingsByCallIdOrCallLogId)
- [List detectable personal location users](/docs/api/rest/reference/phone/ma/#operation/listUserDetectablePersonalLocation)
- [List Zoom Rooms under Zoom Phone license](/docs/api/rest/reference/phone/ma/#operation/listZoomRooms)
- [Assign calling plans to a common area](/docs/api/rest/reference/phone/ma/#operation/assignCallingPlansToCommonArea)
- [Get common area level outbound calling countries and regions](/docs/api/rest/reference/phone/ma/#operation/GetCommonAreaOutboundCallingCountriesAndRegions)
- [List default emergency address users](/docs/api/rest/reference/phone/ma/#operation/listUserDefaultEmergencyAddress)
- [List provision templates](/docs/api/rest/reference/phone/ma/#operation/listAccountProvisionTemplate)
- [List external contacts](/docs/api/rest/reference/phone/ma/#operation/listExternalContacts)
- [Get an SMS campaign](/docs/api/rest/reference/phone/ma/#operation/GetSMSCampaign)
- [Delete an SLG policy setting](/docs/api/rest/reference/phone/ma/#operation/removeSLGPolicySubSetting)
- [Add an auto receptionist](/docs/api/rest/reference/phone/ma/#operation/addAutoReceptionist)
- [List users in a directory by site](/docs/api/rest/reference/phone/ma/#operation/ListUsersFromDirectoryBySite)
- [Get a shared line group](/docs/api/rest/reference/phone/ma/#operation/getASharedLineGroup)
- [Get phone site details](/docs/api/rest/reference/phone/ma/#operation/getASite)
- [Delete a CQ policy setting](/docs/api/rest/reference/phone/ma/#operation/removeCQPolicySubSetting)
- [Assign calling plans to a Zoom Room](/docs/api/rest/reference/phone/ma/#operation/assignCallingPlanToRoom)
- [Get call handling settings](/docs/api/rest/reference/phone/ma/#operation/getCallHandling)
- [Add a policy subsetting](/docs/api/rest/reference/phone/ma/#operation/AddPolicy)
- [Get billing account details](/docs/api/rest/reference/phone/ma/#operation/GetABillingAccount)
- [Delete users from a directory of a site](/docs/api/rest/reference/phone/ma/#operation/DeleteUsersFromDirectoryBySite)
- [List user level outbound calling exception rules](/docs/api/rest/reference/phone/ma/#operation/listUserOutboundCallingExceptionRule)
- [Add site level outbound calling exception rule](/docs/api/rest/reference/phone/ma/#operation/AddSiteOutboundCallingExceptionRule)
- [Get user's voicemails](/docs/api/rest/reference/phone/ma/#operation/phoneUserVoiceMails)
- [Update firmware update rule](/docs/api/rest/reference/phone/ma/#operation/UpdateFirmwareRule)
- [Delete a provision template](/docs/api/rest/reference/phone/ma/#operation/deleteProvisionTemplate)
- [Get an auto receptionist policy](/docs/api/rest/reference/phone/ma/#operation/getAutoReceptionistsPolicy)
- [Add user level outbound calling exception rule](/docs/api/rest/reference/phone/ma/#operation/AddUserOutboundCallingExceptionRule)

### phone:read

View your phone information

**Associated APIs:**

- [List user's opt statuses of phone numbers](/docs/api/rest/reference/phone/methods/#operation/getUserNumberCampaignOptStatus)
- [Download fax file](/docs/api/rest/reference/phone/methods/#operation/Downloadfaxfile)
- [Download a phone recording transcript](/docs/api/rest/reference/phone/methods/#operation/phoneDownloadRecordingTranscript)
- [Get call element](/docs/api/rest/reference/phone/methods/#operation/getCallElement)
- [Get a user's profile settings](/docs/api/rest/reference/phone/methods/#operation/phoneUserSettings)
- [Sync user's call logs](/docs/api/rest/reference/phone/methods/#operation/syncUserCallLogs)
- [List user's SMS sessions in descending order](/docs/api/rest/reference/phone/methods/#operation/GetSmsSessions)
- [List an extension's inbound block rules](/docs/api/rest/reference/phone/methods/#operation/ListExtensionLevelInboundBlockRules)
- [Download a phone recording](/docs/api/rest/reference/phone/methods/#operation/phoneDownloadRecordingFile)
- [Get user's recordings](/docs/api/rest/reference/phone/methods/#operation/phoneUserRecordings)
- [Get device line keys information](/docs/api/rest/reference/phone/methods/#operation/listDeviceLineKeySetting)
- [Sync user's call history](/docs/api/rest/reference/phone/methods/#operation/syncUserCallHistory)
- [Get user's voicemails](/docs/api/rest/reference/phone/methods/#operation/phoneUserVoiceMails)
- [Get User AI Call Summary Detail](/docs/api/rest/reference/phone/methods/#operation/getUserAICallSummary)
- [Get extension's fax logs](/docs/api/rest/reference/phone/methods/#operation/Getuser'sfaxlogs)
- [Get call history detail](/docs/api/rest/reference/phone/methods/#operation/getCallHistoryDetail)
- [List users' phone numbers for a customized outbound caller ID](/docs/api/rest/reference/phone/methods/#operation/listUserCustomizeOutboundCallerNumbers)
- [Get user voicemail details from a call log](/docs/api/rest/reference/phone/methods/#operation/getVoicemailDetailsByCallIdOrCallLogId)
- [List audio items](/docs/api/rest/reference/phone/methods/#operation/ListAudioItems)
- [Get user's call logs](/docs/api/rest/reference/phone/methods/#operation/phoneUserCallLogs)
- [Sync SMS by session ID](/docs/api/rest/reference/phone/methods/#operation/smsSessionSync)
- [Get SMS session details](/docs/api/rest/reference/phone/methods/#operation/smsSessionDetails)
- [Get voicemail details](/docs/api/rest/reference/phone/methods/#operation/getVoicemailDetails)
- [Get a user's profile](/docs/api/rest/reference/phone/methods/#operation/phoneUser)
- [Get call log details](/docs/api/rest/reference/phone/methods/#operation/getCallLogDetails)
- [Get line key position and settings information](/docs/api/rest/reference/phone/methods/#operation/listLineKeySetting)
- [Get an audio item](/docs/api/rest/reference/phone/methods/#operation/GetAudioItem)
- [Get user's SMS sessions](/docs/api/rest/reference/phone/methods/#operation/userSmsSession)
- [Get SMS by message ID](/docs/api/rest/reference/phone/methods/#operation/smsByMessageId)
- [Download a phone voicemail](/docs/api/rest/reference/phone/methods/#operation/phoneDownloadVoicemailFile)

### phone:read:admin

View all users' phone information

**Associated APIs:**

- [Get directory backup routing rule](/docs/api/rest/reference/phone/methods/#operation/getRoutingRule)
- [List emergency addresses](/docs/api/rest/reference/phone/methods/#operation/listEmergencyAddresses)
- [Get call history detail](/docs/api/rest/reference/phone/ma/#operation/getCallHistoryDetail)
- [Get a phone number](/docs/api/rest/reference/phone/methods/#operation/getPhoneNumberDetails)
- [Get a provision template](/docs/api/rest/reference/phone/methods/#operation/GetProvisionTemplate)
- [Get call charges usage report](/docs/api/rest/reference/phone/methods/#operation/GetCallChargesUsageReport)
- [List user's SMS sessions in descending order](/docs/api/rest/reference/phone/methods/#operation/GetSmsSessions)
- [Get an audio item](/docs/api/rest/reference/phone/methods/#operation/GetAudioItem)
- [List alert settings with paging query](/docs/api/rest/reference/phone/methods/#operation/ListAlertSettingsWithPagingQuery)
- [List phone numbers](/docs/api/rest/reference/phone/methods/#operation/listCRPhoneNumbers)
- [List an account's inbound block rules](/docs/api/rest/reference/phone/methods/#operation/ListAccountLevelInboundBlockRules)
- [List phone role targets](/docs/api/rest/reference/phone/methods/#operation/ListPhoneRoleTargets)
- [List ported numbers](/docs/api/rest/reference/phone/methods/#operation/listPortedNumbers)
- [Get external contact details](/docs/api/rest/reference/phone/methods/#operation/getAExternalContact)
- [List firmware update rules](/docs/api/rest/reference/phone/methods/#operation/ListFirmwareRules)
- [List default emergency address users](/docs/api/rest/reference/phone/methods/#operation/listUserDefaultEmergencyAddress)
- [Get device line keys information](/docs/api/rest/reference/phone/methods/#operation/listDeviceLineKeySetting)
- [Get SMS by message ID](/docs/api/rest/reference/phone/methods/#operation/smsByMessageId)
- [List common areas](/docs/api/rest/reference/phone/methods/#operation/listCommonAreas)
- [Get user's SMS sessions](/docs/api/rest/reference/phone/methods/#operation/userSmsSession)
- [Get emergency address details](/docs/api/rest/reference/phone/methods/#operation/getEmergencyAddress)
- [List BYOC SIP trunks](/docs/api/rest/reference/phone/methods/#operation/listBYOCSIPTrunk)
- [Get call recordings](/docs/api/rest/reference/phone/methods/#operation/getPhoneRecordings)
- [List users permission for location sharing](/docs/api/rest/reference/phone/methods/#operation/listUserLocationSharingPermission)
- [List past call metrics](/docs/api/rest/reference/phone/methods/#operation/listPastCallMetrics)
- [Get account policy details](/docs/api/rest/reference/phone/methods/#operation/GetAccountPolicyDetails)
- [Get a shared line group policy](/docs/api/rest/reference/phone/methods/#operation/getSharedLineGroupPolicy)
- [Get user's call logs](/docs/api/rest/reference/phone/methods/#operation/phoneUserCallLogs)
- [Get a Zoom Room under Zoom Phone license](/docs/api/rest/reference/phone/methods/#operation/getZoomRoom)
- [The list of shared line groups](/docs/api/rest/reference/phone/methods/#operation/listSharedLineGroups)
- [List user's opt statuses of phone numbers](/docs/api/rest/reference/phone/methods/#operation/getUserNumberCampaignOptStatus)
- [Sync user's call logs](/docs/api/rest/reference/phone/methods/#operation/syncUserCallLogs)
- [List calling plans](/docs/api/rest/reference/phone/methods/#operation/listCallingPlans)
- [List blocked lists](/docs/api/rest/reference/phone/methods/#operation/listBlockedList)
- [Get call details from call log](/docs/api/rest/reference/phone/methods/#operation/getCallLogMetricsDetails)
- [Get firmware update rule information](/docs/api/rest/reference/phone/methods/#operation/GetFirmwareRuleDetail)
- [Get members of a monitoring group](/docs/api/rest/reference/phone/methods/#operation/listMembers)
- [List users in directory](/docs/api/rest/reference/phone/methods/#operation/ListUsersFromDirectory)
- [List peering phone numbers](/docs/api/rest/reference/phone/methods/#operation/listPeeringPhoneNumbers)
- [Get SMS/MMS charges usage report](/docs/api/rest/reference/phone/methods/#operation/GetSMSChargesUsageReport)
- [Get user's recordings](/docs/api/rest/reference/phone/methods/#operation/phoneUserRecordings)
- [List detectable personal location users](/docs/api/rest/reference/phone/methods/#operation/listUserDetectablePersonalLocation)
- [Get account's fax logs](/docs/api/rest/reference/phone/methods/#operation/GetAccount'sFaxLogs)
- [Get ported numbers details](/docs/api/rest/reference/phone/methods/#operation/getPortedNumbersDetails)
- [Get common area settings](/docs/api/rest/reference/phone/methods/#operation/getCommonAreaSettings)
- [List SIP groups](/docs/api/rest/reference/phone/methods/#operation/listSipGroups)
- [Get recording by call ID](/docs/api/rest/reference/phone/methods/#operation/getPhoneRecordingsByCallIdOrCallLogId)
- [Get SMS session details](/docs/api/rest/reference/phone/methods/#operation/smsSessionDetails)
- [Get call queue details](/docs/api/rest/reference/phone/methods/#operation/getACallQueue)
- [Download a phone recording transcript](/docs/api/rest/reference/phone/methods/#operation/phoneDownloadRecordingTranscript)
- [Get an SMS campaign](/docs/api/rest/reference/phone/methods/#operation/GetSMSCampaign)
- [List tracked locations](/docs/api/rest/reference/phone/methods/#operation/listTrackedLocations)
- [List provision templates](/docs/api/rest/reference/phone/methods/#operation/listAccountProvisionTemplate)
- [Get common area level outbound calling countries and regions](/docs/api/rest/reference/phone/methods/#operation/GetCommonAreaOutboundCallingCountriesAndRegions)
- [List Zoom Rooms under Zoom Phone license](/docs/api/rest/reference/phone/methods/#operation/listZoomRooms)
- [List an account's inbound blocked statistics](/docs/api/rest/reference/phone/methods/#operation/ListAccountLevelInboundBlockedStatistics)
- [List external contacts](/docs/api/rest/reference/phone/methods/#operation/listExternalContacts)
- [Get user's voicemails](/docs/api/rest/reference/phone/methods/#operation/phoneUserVoiceMails)
- [Get call history](/docs/api/rest/reference/phone/methods/#operation/getCallPath)
- [Download a phone voicemail](/docs/api/rest/reference/phone/methods/#operation/phoneDownloadVoicemailFile)
- [List an account's customized outbound caller ID phone numbers](/docs/api/rest/reference/phone/methods/#operation/listCustomizeOutboundCallerNumbers)
- [Get account voicemails](/docs/api/rest/reference/phone/methods/#operation/accountVoiceMails)
- [Get call handling settings](/docs/api/rest/reference/phone/methods/#operation/getCallHandling)
- [List real time location for users](/docs/api/rest/reference/phone/methods/#operation/listUserRealtimeLocation)
- [Get monitoring group by ID](/docs/api/rest/reference/phone/methods/#operation/getMonitoringGroupById)
- [Get account's SMS sessions](/docs/api/rest/reference/phone/methods/#operation/accountSmsSession)
- [List user level outbound calling exception rules](/docs/api/rest/reference/phone/methods/#operation/listUserOutboundCallingExceptionRule)
- [Get an auto receptionist policy](/docs/api/rest/reference/phone/methods/#operation/getAutoReceptionistsPolicy)
- [Get billing account details](/docs/api/rest/reference/phone/methods/#operation/GetABillingAccount)
- [Download fax file](/docs/api/rest/reference/phone/methods/#operation/Downloadfaxfile)
- [List phone sites](/docs/api/rest/reference/phone/methods/#operation/listPhoneSites)
- [List users in a directory by site](/docs/api/rest/reference/phone/methods/#operation/ListUsersFromDirectoryBySite)
- [Get a shared line group](/docs/api/rest/reference/phone/methods/#operation/getASharedLineGroup)
- [Get a user's profile settings](/docs/api/rest/reference/phone/methods/#operation/phoneUserSettings)
- [Get a phone site setting](/docs/api/rest/reference/phone/methods/#operation/getSiteSettingForType)
- [Get operation logs report](/docs/api/rest/reference/phone/methods/#operation/getPSOperationLogs)
- [Get extension's fax logs](/docs/api/rest/reference/phone/methods/#operation/Getuser'sfaxlogs)
- [Get role information](/docs/api/rest/reference/phone/methods/#operation/getRoleInformation)
- [Get voicemail details](/docs/api/rest/reference/phone/methods/#operation/getVoicemailDetails)
- [List setting templates](/docs/api/rest/reference/phone/methods/#operation/listSettingTemplates)
- [Get an auto receptionist](/docs/api/rest/reference/phone/methods/#operation/getAutoReceptionistDetail)
- [Get call QoS](/docs/api/rest/reference/phone/methods/#operation/getCallQoS)
- [List opt statuses of phone numbers assigned to SMS campaign](/docs/api/rest/reference/phone/methods/#operation/getNumberCampaignOptStatus)
- [List emergency service locations](/docs/api/rest/reference/phone/methods/#operation/listLocations)
- [Get line key position and settings information](/docs/api/rest/reference/phone/methods/#operation/listLineKeySetting)
- [List updatable firmwares](/docs/api/rest/reference/phone/methods/#operation/ListFirmwares)
- [Get call log details](/docs/api/rest/reference/phone/methods/#operation/getCallLogDetails)
- [List account level outbound calling exception rules](/docs/api/rest/reference/phone/methods/#operation/listAccountOutboundCallingExceptionRule)
- [List real time location for IP phones](/docs/api/rest/reference/phone/methods/#operation/listPhoneRealtimelocation)
- [Get blocked list details](/docs/api/rest/reference/phone/methods/#operation/getABlockedList)
- [List call logs](/docs/api/rest/reference/phone/methods/#operation/listCallLogsMetrics)
- [Get call element](/docs/api/rest/reference/phone/ma/#operation/getCallElement)
- [Get group phone settings](/docs/api/rest/reference/phone/methods/#operation/getGroupPhoneSettings)
- [List auto receptionists](/docs/api/rest/reference/phone/methods/#operation/listAutoReceptionists)
- [Get phone site details](/docs/api/rest/reference/phone/methods/#operation/getASite)
- [List an extension's inbound block rules](/docs/api/rest/reference/phone/methods/#operation/ListExtensionLevelInboundBlockRules)
- [Get a list of monitoring groups on an account](/docs/api/rest/reference/phone/methods/#operation/listMonitoringGroup)
- [List phone roles](/docs/api/rest/reference/phone/methods/#operation/ListPhoneRoles)
- [Get group policy details](/docs/api/rest/reference/phone/methods/#operation/GetGroupPolicyDetails)
- [List call pickup group members](/docs/api/rest/reference/phone/methods/#operation/listGCPMembers)
- [List common area level outbound calling exception rules](/docs/api/rest/reference/phone/methods/#operation/listCommonAreaOutboundCallingExceptionRule)
- [Get common area details](/docs/api/rest/reference/phone/methods/#operation/getACommonArea)
- [Download a phone recording](/docs/api/rest/reference/phone/methods/#operation/phoneDownloadRecordingFile)
- [Get site level outbound calling countries and regions](/docs/api/rest/reference/phone/methods/#operation/GetSiteOutboundCallingCountriesAndRegions)
- [Get User AI Call Summary Detail](/docs/api/rest/reference/phone/methods/#operation/getUserAICallSummary)
- [Get auto receptionist IVR](/docs/api/rest/reference/phone/methods/#operation/getAutoReceptionistIVR)
- [Get account level outbound calling countries and regions](/docs/api/rest/reference/phone/methods/#operation/GetAccountOutboundCallingCountriesAndRegions)
- [List billing accounts](/docs/api/rest/reference/phone/methods/#operation/listBillingAccount)
- [Get account's call history](/docs/api/rest/reference/phone/ma/#operation/accountCallHistory)
- [List site level outbound calling exception rules](/docs/api/rest/reference/phone/methods/#operation/listSiteOutboundCallingExceptionRule)
- [Get fax log details](/docs/api/rest/reference/phone/methods/#operation/GetFaxLogDetails)
- [List users' phone numbers for a customized outbound caller ID](/docs/api/rest/reference/phone/methods/#operation/listUserCustomizeOutboundCallerNumbers)
- [Get setting template details](/docs/api/rest/reference/phone/methods/#operation/getSettingTemplate)
- [Get device details](/docs/api/rest/reference/phone/methods/#operation/getADevice)
- [List customized outbound caller ID phone numbers](/docs/api/rest/reference/phone/methods/#operation/listSiteCustomizeOutboundCallerNumbers)
- [Get user level outbound calling countries and regions](/docs/api/rest/reference/phone/methods/#operation/GetUserOutboundCallingCountriesAndRegions)
- [Get user voicemail details from a call log](/docs/api/rest/reference/phone/methods/#operation/getVoicemailDetailsByCallIdOrCallLogId)
- [List opt statuses of phone numbers assigned to SMS consent](/docs/api/rest/reference/phone/methods/#operation/getNumberConsentOptStatus)
- [List directory backup routing rules](/docs/api/rest/reference/phone/methods/#operation/listRoutingRule)
- [Get user policy details](/docs/api/rest/reference/phone/methods/#operation/GetUserPolicyDetails)
- [List carrier peering phone numbers.](/docs/api/rest/reference/phone/methods/#operation/listCarrierPeeringPhoneNumbers)
- [Sync SMS by session ID](/docs/api/rest/reference/phone/methods/#operation/smsSessionSync)
- [List members in a role](/docs/api/rest/reference/phone/methods/#operation/ListRoleMembers)
- [Sync user's call history](/docs/api/rest/reference/phone/methods/#operation/syncUserCallHistory)
- [Get user's call history](/docs/api/rest/reference/phone/methods/#operation/phoneUserCallHistory)
- [Get fax charges usage report](/docs/api/rest/reference/phone/methods/#operation/Getfaxchargesusagereport)
- [List call queue members](/docs/api/rest/reference/phone/methods/#operation/listCallQueueMembers)
- [Get a user's profile](/docs/api/rest/reference/phone/methods/#operation/phoneUser)
- [List private directory members](/docs/api/rest/reference/phone/methods/#operation/listPrivateDirectoryMembers)
- [List an account's Zoom Phone settings](/docs/api/rest/reference/phone/methods/#operation/listZoomPhoneAccountSettings)
- [List audio items](/docs/api/rest/reference/phone/methods/#operation/ListAudioItems)
- [List call queue analytics](/docs/api/rest/reference/phone/ma/#operation/callqueueanalytics)
- [List call queues](/docs/api/rest/reference/phone/methods/#operation/listCallQueues)
- [List group call pickup objects](/docs/api/rest/reference/phone/methods/#operation/listGCP)
- [List shared line appearances](/docs/api/rest/reference/phone/methods/#operation/listSharedLineAppearances)
- [Get emergency service location details](/docs/api/rest/reference/phone/methods/#operation/getLocation)
- [Get call pickup group by ID](/docs/api/rest/reference/phone/methods/#operation/GetGCP)
- [List activation codes](/docs/api/rest/reference/phone/methods/#operation/listActivationCodes)
- [List phone users](/docs/api/rest/reference/phone/methods/#operation/listPhoneUsers)
- [Get call queue recordings](/docs/api/rest/reference/phone/methods/#operation/getCallQueueRecordings)
- [List Zoom Rooms without Zoom Phone assignment](/docs/api/rest/reference/phone/methods/#operation/listUnassignedZoomRooms)
- [List Smartphones](/docs/api/rest/reference/phone/methods/#operation/ListSmartphones)
- [List nomadic emergency services users](/docs/api/rest/reference/phone/methods/#operation/listUserNomadicEmergencyServices)
- [Get phone account settings](/docs/api/rest/reference/phone/methods/#operation/phoneSetting)
- [List devices](/docs/api/rest/reference/phone/methods/#operation/listPhoneDevices)
- [List SMS campaigns](/docs/api/rest/reference/phone/methods/#operation/listAccountSMSCampaigns)
- [Get account's call logs](/docs/api/rest/reference/phone/methods/#operation/accountCallLogs)
- [List plan information](/docs/api/rest/reference/phone/methods/#operation/listPhonePlans)
- [Get alert setting details](/docs/api/rest/reference/phone/methods/#operation/GetAlertSettingDetails)

### phone:write

View and manage your phone information

**Associated APIs:**

- [Add an audio item for text-to-speech conversion](/docs/api/rest/reference/phone/methods/#operation/AddAnAudio)
- [Update user's calling plan](/docs/api/rest/reference/phone/methods/#operation/updateCallingPlan)
- [Unassign user's calling plan](/docs/api/rest/reference/phone/methods/#operation/unassignCallingPlan)
- [Delete a line key setting.](/docs/api/rest/reference/phone/methods/#operation/DeleteLineKey)
- [Batch update device line key position](/docs/api/rest/reference/phone/methods/#operation/batchUpdateDeviceLineKeySetting)
- [Update Voicemail Read Status](/docs/api/rest/reference/phone/methods/#operation/updateVoicemailReadStatus)
- [Delete a user's shared access setting](/docs/api/rest/reference/phone/methods/#operation/deleteUserSetting)
- [Add audio items](/docs/api/rest/reference/phone/methods/#operation/AddAudioItem)
- [Add phone numbers for users' customized outbound caller ID](/docs/api/rest/reference/phone/methods/#operation/addUserOutboundCallerNumbers)
- [Remove users' customized outbound caller ID phone numbers](/docs/api/rest/reference/phone/methods/#operation/deleteUserOutboundCallerNumbers)
- [Delete a user's call history](/docs/api/rest/reference/phone/methods/#operation/deleteUserCallHistory)
- [Update Recording Status](/docs/api/rest/reference/phone/methods/#operation/UpdateRecordingStatus)
- [Delete a user's call log](/docs/api/rest/reference/phone/methods/#operation/deleteCallLog)
- [Update Auto Delete Field](/docs/api/rest/reference/phone/methods/#operation/UpdateAutoDeleteField)
- [Delete an audio item](/docs/api/rest/reference/phone/methods/#operation/DeleteAudioItem)
- [Add an extension's inbound block rule](/docs/api/rest/reference/phone/methods/#operation/AddExtensiontLevelInboundBlockRules)
- [Send fax](/docs/api/rest/reference/phone/methods/#operation/SendEFax)
- [Add a user's shared access setting](/docs/api/rest/reference/phone/methods/#operation/addUserSetting)
- [Post SMS message](/docs/api/rest/reference/phone/methods/#operation/postSmsMessage)
- [Unassign a phone number](/docs/api/rest/reference/phone/methods/#operation/UnassignPhoneNumber)
- [Delete a call recording](/docs/api/rest/reference/phone/methods/#operation/deleteCallRecording)
- [Update a user's shared access setting](/docs/api/rest/reference/phone/methods/#operation/updateUserSetting)
- [Delete a voicemail](/docs/api/rest/reference/phone/methods/#operation/deleteVoicemail)
- [Update a user's profile settings](/docs/api/rest/reference/phone/methods/#operation/updateUserSettings)
- [Upload fax file](/docs/api/rest/reference/phone/methods/#operation/UploadFaxFiles)
- [Delete an extension's inbound block rule](/docs/api/rest/reference/phone/methods/#operation/DeleteExtensiontLevelInboundBlockRules)
- [Batch update line key position and settings information](/docs/api/rest/reference/phone/methods/#operation/BatchUpdateLineKeySetting)
- [Update an audio item](/docs/api/rest/reference/phone/methods/#operation/UpdateAudioItem)
- [Update a user's profile](/docs/api/rest/reference/phone/methods/#operation/updateUserProfile)
- [Assign calling plan to a user](/docs/api/rest/reference/phone/methods/#operation/assignCallingPlan)
- [Assign a phone number to a user](/docs/api/rest/reference/phone/methods/#operation/assignPhoneNumber)

### phone:write:admin

View and manage all users' phone information

**Associated APIs:**

- [Unassign a phone number](/docs/api/rest/reference/phone/methods/#operation/UnassignPhoneNumber)
- [Create a shared line group](/docs/api/rest/reference/phone/methods/#operation/createASharedLineGroup)
- [Send fax](/docs/api/rest/reference/phone/methods/#operation/SendEFax)
- [Update site level outbound calling exception rule](/docs/api/rest/reference/phone/methods/#operation/UpdateSiteOutboundCallingExceptionRule)
- [Delete an emergency address](/docs/api/rest/reference/phone/methods/#operation/deleteEmergencyAddress)
- [Batch add emergency service locations](/docs/api/rest/reference/phone/methods/#operation/batchAddLocations)
- [Update site level outbound calling countries or regions](/docs/api/rest/reference/phone/methods/#operation/UpdateSiteOutboundCallingCountriesOrRegions)
- [Delete a phone number](/docs/api/rest/reference/phone/methods/#operation/deleteCRPhoneNumber)
- [Update Auto Delete Field](/docs/api/rest/reference/phone/methods/#operation/UpdateAutoDeleteField)
- [Remove users' customized outbound caller ID phone numbers](/docs/api/rest/reference/phone/methods/#operation/deleteUserOutboundCallerNumbers)
- [Update a Zoom Room under Zoom Phone license](/docs/api/rest/reference/phone/methods/#operation/updateZoomRoom)
- [Delete a monitoring group](/docs/api/rest/reference/phone/methods/#operation/deleteMonitoringGroup)
- [Delete common area setting](/docs/api/rest/reference/phone/methods/#operation/deleteCommonAreaSetting)
- [Generate activation codes for common areas](/docs/api/rest/reference/phone/methods/#operation/Generateactivationcodesforcommonareas)
- [Batch update device line key position](/docs/api/rest/reference/phone/methods/#operation/batchUpdateDeviceLineKeySetting)
- [Add an account's inbound block rule](/docs/api/rest/reference/phone/methods/#operation/AddAccountLevelInboundBlockRules)
- [Unassign an entity from the device](/docs/api/rest/reference/phone/methods/#operation/deleteExtensionFromADevice)
- [Remove peering phone numbers](/docs/api/rest/reference/phone/methods/#operation/deletePeeringPhoneNumbers)
- [Add a setting template](/docs/api/rest/reference/phone/methods/#operation/addSettingTemplate)
- [Delete members in a role](/docs/api/rest/reference/phone/methods/#operation/DelRoleMembers)
- [Delete a user's shared access setting](/docs/api/rest/reference/phone/methods/#operation/deleteUserSetting)
- [Assign calling plans to a Zoom Room](/docs/api/rest/reference/phone/methods/#operation/assignCallingPlanToRoom)
- [Batch update line key position and settings information](/docs/api/rest/reference/phone/methods/#operation/BatchUpdateLineKeySetting)
- [Add a provision template](/docs/api/rest/reference/phone/methods/#operation/addProvisionTemplate)
- [Delete a device](/docs/api/rest/reference/phone/methods/#operation/deleteADevice)
- [Remove customized outbound caller ID phone numbers](/docs/api/rest/reference/phone/methods/#operation/deleteSiteOutboundCallerNumbers)
- [Update an alert setting](/docs/api/rest/reference/phone/methods/#operation/UpdateAnAlertSetting)
- [Delete a policy subsetting](/docs/api/rest/reference/phone/methods/#operation/DeletePolicy)
- [Delete phone role targets](/docs/api/rest/reference/phone/ma/#operation/DeletePhoneRoleTargets)
- [Update opt statuses of phone numbers assigned to SMS campaign](/docs/api/rest/reference/phone/methods/#operation/updateNumberCampaignOptStatus)
- [Update a provision template](/docs/api/rest/reference/phone/methods/#operation/updateProvisionTemplate)
- [Add BYOC phone numbers](/docs/api/rest/reference/phone/methods/#operation/addBYOCNumber)
- [Update the site setting](/docs/api/rest/reference/phone/methods/#operation/updateSiteSetting)
- [Add members to a monitoring group](/docs/api/rest/reference/phone/methods/#operation/addMembers)
- [Add common area level outbound calling exception rule](/docs/api/rest/reference/phone/methods/#operation/AddCommonAreaOutboundCallingExceptionRule)
- [Update common area level outbound calling countries or regions](/docs/api/rest/reference/phone/methods/#operation/UpdateCommonAreaOutboundCallingCountriesOrRegions)
- [Update Recording Status](/docs/api/rest/reference/phone/methods/#operation/UpdateRecordingStatus)
- [Assign phone numbers](/docs/api/rest/reference/phone/methods/#operation/assignPhoneNumbersSLG)
- [Add members to a call pickup group](/docs/api/rest/reference/phone/methods/#operation/addGCPMembers)
- [Remove a member from a monitoring group](/docs/api/rest/reference/phone/methods/#operation/removeMember)
- [Delete an audio item](/docs/api/rest/reference/phone/methods/#operation/DeleteAudioItem)
- [Add members to a call queue](/docs/api/rest/reference/phone/methods/#operation/addMembersToCallQueue)
- [Delete an emergency location](/docs/api/rest/reference/phone/methods/#operation/deleteLocation)
- [Update a setting template](/docs/api/rest/reference/phone/methods/#operation/updateSettingTemplate)
- [Add peering phone numbers](/docs/api/rest/reference/phone/methods/#operation/addPeeringPhoneNumbers)
- [Update common area level outbound calling exception rule](/docs/api/rest/reference/phone/methods/#operation/UpdateCommonAreaOutboundCallingExceptionRule)
- [Delete an external contact](/docs/api/rest/reference/phone/methods/#operation/deleteAExternalContact)
- [Remove a phone number from a Zoom Room](/docs/api/rest/reference/phone/methods/#operation/UnassignPhoneNumberFromZoomRoom)
- [Update user level outbound calling countries or regions](/docs/api/rest/reference/phone/methods/#operation/UpdateUserOutboundCallingCountriesOrRegions)
- [Update Voicemail Read Status](/docs/api/rest/reference/phone/methods/#operation/updateVoicemailReadStatus)
- [Create a call queue](/docs/api/rest/reference/phone/methods/#operation/createCallQueue)
- [Unassign a member](/docs/api/rest/reference/phone/methods/#operation/unassignMemberFromCallQueue)
- [Update user level outbound calling exception rule](/docs/api/rest/reference/phone/methods/#operation/UpdateUserOutboundCallingExceptionRule)
- [Update a user's profile](/docs/api/rest/reference/phone/methods/#operation/updateUserProfile)
- [Create a monitoring group](/docs/api/rest/reference/phone/methods/#operation/createMonitoringGroup)
- [Add a user's shared access setting](/docs/api/rest/reference/phone/methods/#operation/addUserSetting)
- [Delete users from a directory](/docs/api/rest/reference/phone/methods/#operation/DeleteUsersFromDirectory)
- [Add members to a shared line group](/docs/api/rest/reference/phone/methods/#operation/addMembersToSharedLineGroup)
- [Add a call handling setting](/docs/api/rest/reference/phone/methods/#operation/addCallHandling)
- [Delete a voicemail](/docs/api/rest/reference/phone/methods/#operation/deleteVoicemail)
- [Update user policy](/docs/api/rest/reference/phone/methods/#operation/updateUserPolicy)
- [Unassign a calling plan from the common area](/docs/api/rest/reference/phone/methods/#operation/unassignCallingPlansFromCommonArea)
- [Mark a phone number as blocked for all extensions](/docs/api/rest/reference/phone/methods/#operation/MarkPhoneNumberAsBlockedForAllExtensions)
- [Update the group call pickup information](/docs/api/rest/reference/phone/methods/#operation/updateGCP)
- [Add an audio item for text-to-speech conversion](/docs/api/rest/reference/phone/methods/#operation/AddAnAudio)
- [Delete a site setting](/docs/api/rest/reference/phone/methods/#operation/deleteSiteSetting)
- [Update a shared line group](/docs/api/rest/reference/phone/methods/#operation/updateASharedLineGroup)
- [Update phone account settings](/docs/api/rest/reference/phone/methods/#operation/updatePhoneSettings)
- [Update account level outbound calling countries or regions](/docs/api/rest/reference/phone/methods/#operation/UpdateAccountOutboundCallingCountriesOrRegions)
- [Update phone site details](/docs/api/rest/reference/phone/methods/#operation/updateSiteDetails)
- [Update peering phone numbers](/docs/api/rest/reference/phone/methods/#operation/updatePeeringPhoneNumbers)
- [Delete a shared line group](/docs/api/rest/reference/phone/methods/#operation/deleteASharedLineGroup)
- [Update a blocked list](/docs/api/rest/reference/phone/methods/#operation/updateBlockedList)
- [Batch add users](/docs/api/rest/reference/phone/methods/#operation/batchAddUsers)
- [Add a policy subsetting to a call queue](/docs/api/rest/reference/phone/methods/#operation/addCQPolicySubSetting)
- [Update a policy subsetting](/docs/api/rest/reference/phone/methods/#operation/updatePolicy)
- [Delete firmware update rule](/docs/api/rest/reference/phone/methods/#operation/DeleteFirmwareUpdateRule)
- [Update an audio item](/docs/api/rest/reference/phone/methods/#operation/UpdateAudioItem)
- [Reboot a desk phone](/docs/api/rest/reference/phone/methods/#operation/rebootPhoneDevice)
- [Add phone numbers for an account's customized outbound caller ID](/docs/api/rest/reference/phone/methods/#operation/addOutboundCallerNumbers)
- [Delete a call recording](/docs/api/rest/reference/phone/methods/#operation/deleteCallRecording)
- [Remove a Zoom Room from a ZP account](/docs/api/rest/reference/phone/methods/#operation/RemoveZoomRoom)
- [Activate phone numbers](/docs/api/rest/reference/phone/methods/#operation/activeCRPhoneNumbers)
- [Add members to roles](/docs/api/rest/reference/phone/methods/#operation/AddRoleMembers)
- [Delete a common area](/docs/api/rest/reference/phone/methods/#operation/deleteCommonArea)
- [Add phone role targets](/docs/api/rest/reference/phone/methods/#operation/AddPhoneRoleTargets)
- [Add a client code to a call log](/docs/api/rest/reference/phone/methods/#operation/addClientCodeToCallLog)
- [Unassign phone numbers from common area](/docs/api/rest/reference/phone/methods/#operation/unassignPhoneNumbersFromCommonArea)
- [Update group policy](/docs/api/rest/reference/phone/methods/#operation/updateGroupPolicy)
- [Unassign a member from a shared line group](/docs/api/rest/reference/phone/methods/#operation/deleteAMemberSLG)
- [Update a phone number](/docs/api/rest/reference/phone/methods/#operation/updatePhoneNumberDetails)
- [Add a device](/docs/api/rest/reference/phone/methods/#operation/addPhoneDevice)
- [Unassign members from a shared line group](/docs/api/rest/reference/phone/methods/#operation/deleteMembersOfSLG)
- [Add audio items](/docs/api/rest/reference/phone/methods/#operation/AddAudioItem)
- [Remove a member from a private directory](/docs/api/rest/reference/phone/methods/#operation/removeAMemberFromAPrivateDirectory)
- [Delete phone numbers for an account's customized outbound caller ID](/docs/api/rest/reference/phone/methods/#operation/deleteOutboundCallerNumbers)
- [Assign a phone number to SMS campaign](/docs/api/rest/reference/phone/methods/#operation/assignCampaignPhoneNumbers)
- [Add an emergency address](/docs/api/rest/reference/phone/methods/#operation/addEmergencyAddress)
- [Add directory backup routing rule](/docs/api/rest/reference/phone/methods/#operation/addRoutingRule)
- [Unassign all phone numbers](/docs/api/rest/reference/phone/methods/#operation/unassignAPhoneNumCallQueue)
- [Update common area](/docs/api/rest/reference/phone/methods/#operation/updateCommonArea)
- [Update account level outbound calling exception rule](/docs/api/rest/reference/phone/methods/#operation/UpdateAccountOutboundCallingExceptionRule)
- [Delete site level outbound calling exception rule](/docs/api/rest/reference/phone/methods/#operation/deleteSiteOutboundCallingExceptionRule)
- [Update a site's unassigned phone numbers](/docs/api/rest/reference/phone/methods/#operation/updateSiteForUnassignedPhoneNumbers)
- [Update an account's inbound block rule](/docs/api/rest/reference/phone/methods/#operation/UpdateAccountLevelInboundBlockRule)
- [Delete a user's call log](/docs/api/rest/reference/phone/methods/#operation/deleteCallLog)
- [Delete a provision template](/docs/api/rest/reference/phone/methods/#operation/deleteProvisionTemplate)
- [Update directory backup routing rule](/docs/api/rest/reference/phone/methods/#operation/updateRoutingRule)
- [Add account level outbound calling exception rule](/docs/api/rest/reference/phone/methods/#operation/AddAccountOutboundCallingExceptionRule)
- [Add an external contact](/docs/api/rest/reference/phone/methods/#operation/addExternalContact)
- [Update an auto receptionist policy](/docs/api/rest/reference/phone/methods/#operation/updateAutoReceptionistPolicy)
- [Create phone numbers](/docs/api/rest/reference/phone/methods/#operation/createCRPhoneNumbers)
- [Assign numbers to a call queue](/docs/api/rest/reference/phone/methods/#operation/assignPhoneToCallQueue)
- [Update a shared line group policy](/docs/api/rest/reference/phone/methods/#operation/updateSharedLineGroupPolicy)
- [Add a policy setting to a shared line group](/docs/api/rest/reference/phone/methods/#operation/addSLGPolicySubSetting)
- [Update emergency service location](/docs/api/rest/reference/phone/methods/#operation/updateLocation)
- [Add a common area](/docs/api/rest/reference/phone/methods/#operation/addCommonArea)
- [Unassign user's calling plan](/docs/api/rest/reference/phone/methods/#operation/unassignCallingPlan)
- [Assign calling plan to a user](/docs/api/rest/reference/phone/methods/#operation/assignCallingPlan)
- [Update a user's shared access setting](/docs/api/rest/reference/phone/methods/#operation/updateUserSetting)
- [Delete an account's inbound blocked statistics](/docs/api/rest/reference/phone/methods/#operation/DeleteAccountLevelInboundBlockedStatistics)
- [Assign an entity to a device](/docs/api/rest/reference/phone/methods/#operation/addExtensionsToADevice)
- [Create a blocked list](/docs/api/rest/reference/phone/methods/#operation/addAnumberToBlockedList)
- [Update a phone role](/docs/api/rest/reference/phone/methods/#operation/UpdatePhoneRole)
- [Delete a phone site](/docs/api/rest/reference/phone/methods/#operation/deletePhoneSite)
- [Delete an alert setting](/docs/api/rest/reference/phone/methods/#operation/DeleteAnAlertSetting)
- [Add customized outbound caller ID phone numbers](/docs/api/rest/reference/phone/methods/#operation/addSiteOutboundCallerNumbers)
- [Delete an account's inbound block rule](/docs/api/rest/reference/phone/methods/#operation/DeleteAccountLevelInboundBlockRules)
- [Update a call handling setting](/docs/api/rest/reference/phone/methods/#operation/updateCallHandling)
- [Create a phone site](/docs/api/rest/reference/phone/methods/#operation/createPhoneSite)
- [Remove all monitors or monitored members from a monitoring group](/docs/api/rest/reference/phone/methods/#operation/removeMembers)
- [Remove members from call pickup group](/docs/api/rest/reference/phone/methods/#operation/removeGCPMembers)
- [Update a device](/docs/api/rest/reference/phone/methods/#operation/updateADevice)
- [Add a client code to a call history](/docs/api/rest/reference/phone/methods/#operation/addClientCodeToCallHistory)
- [Update common area pin code](/docs/api/rest/reference/phone/methods/#operation/UpdateCommonAreaPinCode)
- [Add an extension's inbound block rule](/docs/api/rest/reference/phone/methods/#operation/AddExtensiontLevelInboundBlockRules)
- [Add common area setting](/docs/api/rest/reference/phone/methods/#operation/AddCommonAreaSetting)
- [Add a site setting](/docs/api/rest/reference/phone/methods/#operation/addSiteSetting)
- [Add users to a directory](/docs/api/rest/reference/phone/methods/#operation/AddUsersToDirectory)
- [Remove a calling plan from a Zoom Room](/docs/api/rest/reference/phone/methods/#operation/unassignCallingPlanFromRoom)
- [Update multiple users' properties in batch](/docs/api/rest/reference/phone/methods/#operation/updateUsersPropertiesInBatch)
- [Update a monitoring group](/docs/api/rest/reference/phone/methods/#operation/updateMonitoringGroup)
- [Delete a blocked list](/docs/api/rest/reference/phone/methods/#operation/deleteABlockedList)
- [Add an alert setting](/docs/api/rest/reference/phone/methods/#operation/AddAnAlertSetting)
- [Assign phone numbers to a Zoom Room](/docs/api/rest/reference/phone/methods/#operation/assignPhoneNumberToZoomRoom)
- [Delete unassigned phone numbers](/docs/api/rest/reference/phone/methods/#operation/deleteUnassignedPhoneNumbers)
- [Update a private directory member](/docs/api/rest/reference/phone/methods/#operation/updateAPrivateDirectoryMember)
- [Delete directory backup routing rule](/docs/api/rest/reference/phone/methods/#operation/deleteRoutingRule)
- [Assign a phone number to a user](/docs/api/rest/reference/phone/methods/#operation/assignPhoneNumber)
- [Delete a phone role](/docs/api/rest/reference/phone/methods/#operation/DeletePhoneRole)
- [Post SMS message](/docs/api/rest/reference/phone/methods/#operation/postSmsMessage)
- [Delete an extension's inbound block rule](/docs/api/rest/reference/phone/methods/#operation/DeleteExtensiontLevelInboundBlockRules)
- [Delete a non-primary auto receptionist](/docs/api/rest/reference/phone/methods/#operation/deleteAutoReceptionist)
- [Sync deskphones](/docs/api/rest/reference/phone/methods/#operation/syncPhoneDevice)
- [Update an emergency address](/docs/api/rest/reference/phone/methods/#operation/updateEmergencyAddress)
- [Update an auto receptionist](/docs/api/rest/reference/phone/methods/#operation/updateAutoReceptionist)
- [Update an SLG policy setting](/docs/api/rest/reference/phone/methods/#operation/updateSLGPolicySubSetting)
- [Update account policy](/docs/api/rest/reference/phone/methods/#operation/updateAccountPolicy)
- [Add a policy subsetting](/docs/api/rest/reference/phone/methods/#operation/AddPolicy)
- [Delete a line key setting.](/docs/api/rest/reference/phone/methods/#operation/DeleteLineKey)
- [Delete account level outbound calling exception rule](/docs/api/rest/reference/phone/methods/#operation/deleteAccountOutboundCallingExceptionRule)
- [Add site level outbound calling exception rule](/docs/api/rest/reference/phone/methods/#operation/AddSiteOutboundCallingExceptionRule)
- [Delete a user's call history](/docs/api/rest/reference/phone/methods/#operation/deleteUserCallHistory)
- [Apply template to common areas](/docs/api/rest/reference/phone/methods/#operation/ApplyTemplatetoCommonAreas)
- [Delete group call pickup objects](/docs/api/rest/reference/phone/methods/#operation/deleteGCP)
- [Add an auto receptionist](/docs/api/rest/reference/phone/methods/#operation/addAutoReceptionist)
- [Duplicate a phone role](/docs/api/rest/reference/phone/methods/#operation/DuplicatePhoneRole)
- [Add phone numbers for users' customized outbound caller ID](/docs/api/rest/reference/phone/methods/#operation/addUserOutboundCallerNumbers)
- [Delete a call handling setting](/docs/api/rest/reference/phone/methods/#operation/deleteCallHandling)
- [Upload fax file](/docs/api/rest/reference/phone/methods/#operation/UploadFaxFiles)
- [Update provision template of a device](/docs/api/rest/reference/phone/methods/#operation/updateProvisionTemplateToDevice)
- [Delete common area level outbound calling exception rule](/docs/api/rest/reference/phone/methods/#operation/deleteCommonAreaOutboundCallingExceptionRule)
- [Assign calling plans to a common area](/docs/api/rest/reference/phone/methods/#operation/assignCallingPlansToCommonArea)
- [Delete users from a directory of a site](/docs/api/rest/reference/phone/methods/#operation/DeleteUsersFromDirectoryBySite)
- [Add a group call pickup object](/docs/api/rest/reference/phone/methods/#operation/addGCP)
- [Add members to a private directory](/docs/api/rest/reference/phone/methods/#operation/addMembersToAPrivateDirectory)
- [Unassign all members](/docs/api/rest/reference/phone/methods/#operation/unassignAllMembers)
- [Add users to a directory of a site](/docs/api/rest/reference/phone/methods/#operation/AddUsersToDirectoryBySite)
- [Update firmware update rule](/docs/api/rest/reference/phone/methods/#operation/UpdateFirmwareRule)
- [Add user level outbound calling exception rule](/docs/api/rest/reference/phone/methods/#operation/AddUserOutboundCallingExceptionRule)
- [Delete user level outbound calling exception rule](/docs/api/rest/reference/phone/methods/#operation/deleteUserOutboundCallingExceptionRule)
- [Assign phone numbers to a common area](/docs/api/rest/reference/phone/methods/#operation/assignPhoneNumbersToCommonArea)
- [Add a firmware update rule](/docs/api/rest/reference/phone/methods/#operation/AddFirmwareRule)
- [Update common area setting](/docs/api/rest/reference/phone/methods/#operation/UpdateCommonAreaSetting)
- [Update call queue details](/docs/api/rest/reference/phone/methods/#operation/updateCallQueue)
- [Add a Zoom Room to a Zoom Phone](/docs/api/rest/reference/phone/methods/#operation/addZoomRoom)
- [Update external contact](/docs/api/rest/reference/phone/methods/#operation/updateExternalContact)
- [Add an emergency service location](/docs/api/rest/reference/phone/methods/#operation/addLocation)
- [Delete a call queue](/docs/api/rest/reference/phone/methods/#operation/deleteACallQueue)
- [Delete a CQ policy setting](/docs/api/rest/reference/phone/methods/#operation/removeCQPolicySubSetting)
- [Update user's calling plan](/docs/api/rest/reference/phone/methods/#operation/updateCallingPlan)
- [Update a user's profile settings](/docs/api/rest/reference/phone/methods/#operation/updateUserSettings)
- [Update auto receptionist IVR](/docs/api/rest/reference/phone/methods/#operation/updateAutoReceptionistIVR)
- [Delete an SLG policy setting](/docs/api/rest/reference/phone/methods/#operation/removeSLGPolicySubSetting)
- [Update a call queue's policy subsetting](/docs/api/rest/reference/phone/methods/#operation/updateCQPolicySubSetting)

### phone_call_log:master

View and manage all subaccounts' call logs

**Associated APIs:**

- [Get user's call logs](/docs/api/rest/reference/phone/ma/#operation/phoneUserCallLogs)
- [Get account's call logs](/docs/api/rest/reference/phone/ma/#operation/accountCallLogs)
- [Get call log details](/docs/api/rest/reference/phone/ma/#operation/getCallLogDetails)
- [Delete a user's call log](/docs/api/rest/reference/phone/ma/#operation/deleteCallLog)
- [Delete a user's call history](/docs/api/rest/reference/phone/ma/#operation/deleteUserCallHistory)

### phone_call_log:read

View your call history information

**Associated APIs:**

- [Get user's call history](/docs/api/rest/reference/phone/ma/#operation/phoneUserCallHistory)
- [Get user's call logs](/docs/api/rest/reference/phone/methods/#operation/phoneUserCallLogs)
- [Get call element](/docs/api/rest/reference/phone/methods/#operation/getCallElement)
- [Get call history detail](/docs/api/rest/reference/phone/methods/#operation/getCallHistoryDetail)
- [Get call log details](/docs/api/rest/reference/phone/methods/#operation/getCallLogDetails)

### phone_call_log:read:admin

View all users' call history information

**Associated APIs:**

- [Get account's call history](/docs/api/rest/reference/phone/methods/#operation/accountCallHistory)
- [Get call log details](/docs/api/rest/reference/phone/methods/#operation/getCallLogDetails)
- [Get call history detail](/docs/api/rest/reference/phone/methods/#operation/getCallHistoryDetail)
- [Get user's call logs](/docs/api/rest/reference/phone/methods/#operation/phoneUserCallLogs)
- [Get call element](/docs/api/rest/reference/phone/ma/#operation/getCallElement)
- [Get account's call logs](/docs/api/rest/reference/phone/methods/#operation/accountCallLogs)
- [Get call history](/docs/api/rest/reference/phone/ma/#operation/getCallPath)

### phone_call_log:write

View and manage your call log information

**Associated APIs:**

- [Delete a user's call log](/docs/api/rest/reference/phone/methods/#operation/deleteCallLog)
- [Delete a user's call history](/docs/api/rest/reference/phone/methods/#operation/deleteUserCallHistory)

### phone_call_log:write:admin

View and manage all users' call log information

**Associated APIs:**

- [Delete a user's call log](/docs/api/rest/reference/phone/methods/#operation/deleteCallLog)
- [Delete a user's call history](/docs/api/rest/reference/phone/methods/#operation/deleteUserCallHistory)

### phone_peering:master

View and manage subaccounts' E164 numbers sent via peering API

**Associated APIs:**

- [List peering phone numbers](/docs/api/rest/reference/phone/ma/#operation/listPeeringPhoneNumbers)
- [Add peering phone numbers](/docs/api/rest/reference/phone/ma/#operation/addPeeringPhoneNumbers)
- [Remove peering phone numbers](/docs/api/rest/reference/phone/ma/#operation/deletePeeringPhoneNumbers)
- [Update peering phone numbers](/docs/api/rest/reference/phone/ma/#operation/updatePeeringPhoneNumbers)
- [List carrier peering phone numbers.](/docs/api/rest/reference/phone/ma/#operation/listCarrierPeeringPhoneNumbers)

### phone_peering:read:admin

View the E164 numbers sent via peering API

**Associated APIs:**

- [List ported numbers](/docs/api/rest/reference/phone/methods/#operation/listPortedNumbers)
- [Get ported numbers details](/docs/api/rest/reference/phone/methods/#operation/getPortedNumbersDetails)
- [List peering phone numbers](/docs/api/rest/reference/phone/methods/#operation/listPeeringPhoneNumbers)
- [List carrier peering phone numbers.](/docs/api/rest/reference/phone/methods/#operation/listCarrierPeeringPhoneNumbers)

### phone_peering:write:admin

View and manage the E164 numbers sent via peering API

**Associated APIs:**

- [Update peering phone numbers](/docs/api/rest/reference/phone/methods/#operation/updatePeeringPhoneNumbers)
- [Remove peering phone numbers](/docs/api/rest/reference/phone/methods/#operation/deletePeeringPhoneNumbers)
- [Add peering phone numbers](/docs/api/rest/reference/phone/methods/#operation/addPeeringPhoneNumbers)

### phone_recording:master

View and manage subaccounts' call recording information

**Associated APIs:**

- [Get user's recordings](/docs/api/rest/reference/phone/ma/#operation/phoneUserRecordings)
- [Download a phone recording transcript](/docs/api/rest/reference/phone/ma/#operation/phoneDownloadRecordingTranscript)
- [Get call recordings](/docs/api/rest/reference/phone/ma/#operation/getPhoneRecordings)
- [Get recording by call ID](/docs/api/rest/reference/phone/ma/#operation/getPhoneRecordingsByCallIdOrCallLogId)
- [Download a phone recording](/docs/api/rest/reference/phone/ma/#operation/phoneDownloadRecordingFile)

### phone_recording:read

View your call recording information

**Associated APIs:**

- [Get user's recordings](/docs/api/rest/reference/phone/methods/#operation/phoneUserRecordings)
- [Download a phone recording](/docs/api/rest/reference/phone/methods/#operation/phoneDownloadRecordingFile)
- [Get recording by call ID](/docs/api/rest/reference/phone/methods/#operation/getPhoneRecordingsByCallIdOrCallLogId)
- [Download a phone recording transcript](/docs/api/rest/reference/phone/methods/#operation/phoneDownloadRecordingTranscript)

### phone_recording:read:admin

View all users' recording information

**Associated APIs:**

- [Download a phone recording transcript](/docs/api/rest/reference/phone/methods/#operation/phoneDownloadRecordingTranscript)
- [Get call recordings](/docs/api/rest/reference/phone/methods/#operation/getPhoneRecordings)
- [Get meeting recordings](/docs/api/rest/reference/zoom-api/methods/#operation/recordingGet)
- [Download a phone recording](/docs/api/rest/reference/phone/methods/#operation/phoneDownloadRecordingFile)
- [Get recording by call ID](/docs/api/rest/reference/phone/methods/#operation/getPhoneRecordingsByCallIdOrCallLogId)
- [Get user's recordings](/docs/api/rest/reference/phone/methods/#operation/phoneUserRecordings)

### phone_recording:write

View and manage your call recording information

**Associated APIs:**

- [Delete a call recording](/docs/api/rest/reference/phone/methods/#operation/deleteCallRecording)
- [Update Auto Delete Field](/docs/api/rest/reference/phone/methods/#operation/UpdateAutoDeleteField)
- [Update Recording Status](/docs/api/rest/reference/phone/methods/#operation/UpdateRecordingStatus)

### phone_recording:write:admin

View and manage all users' call recording information

**Associated APIs:**

- [Update Auto Delete Field](/docs/api/rest/reference/phone/methods/#operation/UpdateAutoDeleteField)
- [Delete a call recording](/docs/api/rest/reference/phone/methods/#operation/deleteCallRecording)
- [Update Recording Status](/docs/api/rest/reference/phone/methods/#operation/UpdateRecordingStatus)

### phone_sms:master

View and manage all sub accounts' Zoom Phone SMS information

**Associated APIs:**

- [Get user's SMS sessions](/docs/api/rest/reference/phone/ma/#operation/userSmsSession)
- [Get account's SMS sessions](/docs/api/rest/reference/phone/ma/#operation/accountSmsSession)
- [Get SMS by message ID](/docs/api/rest/reference/phone/ma/#operation/smsByMessageId)
- [Get SMS session details](/docs/api/rest/reference/phone/ma/#operation/smsSessionDetails)

### phone_sms:read

View your Zoom Phone SMS information

**Associated APIs:**

- [Get SMS by message ID](/docs/api/rest/reference/phone/methods/#operation/smsByMessageId)
- [Get user's SMS sessions](/docs/api/rest/reference/phone/methods/#operation/userSmsSession)
- [List user's SMS sessions in descending order](/docs/api/rest/reference/phone/methods/#operation/GetSmsSessions)
- [Sync SMS by session ID](/docs/api/rest/reference/phone/methods/#operation/smsSessionSync)
- [Get account's SMS sessions](/docs/api/rest/reference/phone/methods/#operation/accountSmsSession)
- [Get SMS session details](/docs/api/rest/reference/phone/methods/#operation/smsSessionDetails)

### phone_sms:read:admin

View all users' Zoom Phone SMS information

**Associated APIs:**

- [Get user's SMS sessions](/docs/api/rest/reference/phone/methods/#operation/userSmsSession)
- [Get account's SMS sessions](/docs/api/rest/reference/phone/methods/#operation/accountSmsSession)
- [Get SMS session details](/docs/api/rest/reference/phone/methods/#operation/smsSessionDetails)
- [Get SMS by message ID](/docs/api/rest/reference/phone/methods/#operation/smsByMessageId)
- [List user's SMS sessions in descending order](/docs/api/rest/reference/phone/methods/#operation/GetSmsSessions)
- [Sync SMS by session ID](/docs/api/rest/reference/phone/methods/#operation/smsSessionSync)

### phone_sms:write

View and manage your Zoom Phone SMS information

**Associated APIs:**

- [Post SMS message](/docs/api/rest/reference/phone/methods/#operation/postSmsMessage)

### phone_sms:write:admin

View and manage all users' Zoom Phone SMS information

**Associated APIs:**

- [Post SMS message](/docs/api/rest/reference/phone/methods/#operation/postSmsMessage)

### phone_voicemail:master

View and manage subaccounts' call voicemails

**Associated APIs:**

- [Download a phone voicemail](/docs/api/rest/reference/phone/ma/#operation/phoneDownloadVoicemailFile)
- [Delete a voicemail](/docs/api/rest/reference/phone/ma/#operation/deleteVoicemail)
- [Get user voicemail details from a call log](/docs/api/rest/reference/phone/ma/#operation/getVoicemailDetailsByCallIdOrCallLogId)
- [Get voicemail details](/docs/api/rest/reference/phone/ma/#operation/getVoicemailDetails)
- [Get account voicemails](/docs/api/rest/reference/phone/ma/#operation/accountVoiceMails)
- [Get user's voicemails](/docs/api/rest/reference/phone/ma/#operation/phoneUserVoiceMails)

### phone_voicemail:read

View your call voicemail information

**Associated APIs:**

- [Get voicemail details](/docs/api/rest/reference/phone/methods/#operation/getVoicemailDetails)
- [Get user voicemail details from a call log](/docs/api/rest/reference/phone/methods/#operation/getVoicemailDetailsByCallIdOrCallLogId)
- [Get user's voicemails](/docs/api/rest/reference/phone/methods/#operation/phoneUserVoiceMails)
- [Download a phone voicemail](/docs/api/rest/reference/phone/methods/#operation/phoneDownloadVoicemailFile)

### phone_voicemail:read:admin

View all users' call voicemail information

**Associated APIs:**

- [Get account voicemails](/docs/api/rest/reference/phone/methods/#operation/accountVoiceMails)
- [Download a phone voicemail](/docs/api/rest/reference/phone/methods/#operation/phoneDownloadVoicemailFile)
- [Get voicemail details](/docs/api/rest/reference/phone/methods/#operation/getVoicemailDetails)
- [Get user's voicemails](/docs/api/rest/reference/phone/methods/#operation/phoneUserVoiceMails)
- [Get user voicemail details from a call log](/docs/api/rest/reference/phone/methods/#operation/getVoicemailDetailsByCallIdOrCallLogId)

### phone_voicemail:write

View and manage your call voicemail information

**Associated APIs:**

- [Delete a voicemail](/docs/api/rest/reference/phone/methods/#operation/deleteVoicemail)
- [Update Voicemail Read Status](/docs/api/rest/reference/phone/methods/#operation/updateVoicemailReadStatus)

### phone_voicemail:write:admin

View and manage all users' call voicemail information

**Associated APIs:**

- [Delete a voicemail](/docs/api/rest/reference/phone/methods/#operation/deleteVoicemail)
- [Update Voicemail Read Status](/docs/api/rest/reference/phone/methods/#operation/updateVoicemailReadStatus)

## QualityManagement

### qm_evaluations:read

Read evaluations

### qm_evaluations:read:admin

Read evaluations

### qm_interactions:read

View interactions

### qm_interactions:read:admin

View interactions

## Recording

### recording:master

View and manage sub account's user recordings

**Associated APIs:**

- [List all recordings](/docs/api/rest/reference/zoom-api/ma/#operation/recordingsList)
- [List archived files](/docs/api/rest/reference/zoom-api/ma/#operation/listArchivedFiles)
- [List an account's recordings](/docs/api/rest/reference/zoom-api/ma/#operation/ListRecordingsOfAnAccount)
- [Delete a recording file for a meeting or webinar](/docs/api/rest/reference/zoom-api/ma/#operation/recordingDeleteOne)
- [Recover meeting recordings](/docs/api/rest/reference/zoom-api/ma/#operation/recordingStatusUpdate)
- [Update registration questions](/docs/api/rest/reference/zoom-api/ma/#operation/recordingRegistrantQuestionUpdate)
- [Create a recording registrant](/docs/api/rest/reference/zoom-api/ma/#operation/meetingRecordingRegistrantCreate)
- [Recover a single recording](/docs/api/rest/reference/zoom-api/ma/#operation/recordingStatusUpdateOne)
- [Get meeting recording settings](/docs/api/rest/reference/zoom-api/ma/#operation/recordingSettingUpdate)
- [Delete meeting or webinar recordings](/docs/api/rest/reference/zoom-api/ma/#operation/recordingDelete)
- [Update a registrant's status](/docs/api/rest/reference/zoom-api/ma/#operation/meetingRecordingRegistrantStatus)
- [Update meeting recording settings](/docs/api/rest/reference/zoom-api/ma/#operation/recordingSettingsUpdate)
- [Get meeting recordings](/docs/api/rest/reference/zoom-api/ma/#operation/recordingGet)
- [List recording registrants](/docs/api/rest/reference/zoom-api/ma/#operation/meetingRecordingRegistrants)
- [Get registration questions](/docs/api/rest/reference/zoom-api/ma/#operation/recordingRegistrantsQuestionsGet)

### recording:read

View your recordings

**Associated APIs:**

- [Get a meeting transcript](/docs/api/rest/reference/zoom-api/methods/#operation/GetMeetingTranscript)
- [Get meeting recordings](/docs/api/rest/reference/zoom-api/methods/#operation/recordingGet)
- [Get registration questions](/docs/api/rest/reference/zoom-api/methods/#operation/recordingRegistrantsQuestionsGet)
- [List recording registrants](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRecordingRegistrants)
- [List all recordings](/docs/api/rest/reference/zoom-api/methods/#operation/recordingsList)
- [Get a meeting's archived files](/docs/api/rest/reference/zoom-api/methods/#operation/getArchivedFiles)
- [Get meeting recording settings](/docs/api/rest/reference/zoom-api/methods/#operation/recordingSettingUpdate)

### recording:read:admin

View all user recordings

**Associated APIs:**

- [Get a meeting transcript](/docs/api/rest/reference/zoom-api/methods/#operation/GetMeetingTranscript)
- [List recording registrants](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRecordingRegistrants)
- [Get meeting recording settings](/docs/api/rest/reference/zoom-api/methods/#operation/recordingSettingUpdate)
- [List all recordings](/docs/api/rest/reference/zoom-api/methods/#operation/recordingsList)
- [List archived files](/docs/api/rest/reference/zoom-api/methods/#operation/listArchivedFiles)
- [Get registration questions](/docs/api/rest/reference/zoom-api/methods/#operation/recordingRegistrantsQuestionsGet)
- [Get archived file statistics](/docs/api/rest/reference/zoom-api/methods/#operation/getArchivedFileStatistics)

### recording:write

View and manage your recordings

**Associated APIs:**

- [Create a recording registrant](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRecordingRegistrantCreate)
- [Update a registrant's status](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRecordingRegistrantStatus)
- [Delete a recording file for a meeting or webinar](/docs/api/rest/reference/zoom-api/methods/#operation/recordingDeleteOne)
- [Update an archived file's auto-delete status](/docs/api/rest/reference/zoom-api/methods/#operation/updateArchivedFile)
- [Recover meeting recordings](/docs/api/rest/reference/zoom-api/methods/#operation/recordingStatusUpdate)
- [Update meeting recording settings](/docs/api/rest/reference/zoom-api/methods/#operation/recordingSettingsUpdate)
- [Delete a meeting or webinar transcript](/docs/api/rest/reference/zoom-api/methods/#operation/DeleteMeetingTranscript)
- [Recover a single recording](/docs/api/rest/reference/zoom-api/methods/#operation/recordingStatusUpdateOne)
- [Get a meeting transcript](/docs/api/rest/reference/zoom-api/methods/#operation/GetMeetingTranscript)
- [Delete meeting or webinar recordings](/docs/api/rest/reference/zoom-api/methods/#operation/recordingDelete)
- [Update registration questions](/docs/api/rest/reference/zoom-api/methods/#operation/recordingRegistrantQuestionUpdate)

### recording:write:admin

View and manage all user recordings

**Associated APIs:**

- [Recover a single recording](/docs/api/rest/reference/zoom-api/methods/#operation/recordingStatusUpdateOne)
- [Delete meeting or webinar recordings](/docs/api/rest/reference/zoom-api/methods/#operation/recordingDelete)
- [Update an archived file's auto-delete status](/docs/api/rest/reference/zoom-api/methods/#operation/updateArchivedFile)
- [Update registration questions](/docs/api/rest/reference/zoom-api/methods/#operation/recordingRegistrantQuestionUpdate)
- [Create a recording registrant](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRecordingRegistrantCreate)
- [Update meeting recording settings](/docs/api/rest/reference/zoom-api/methods/#operation/recordingSettingsUpdate)
- [Delete a meeting's archived files](/docs/api/rest/reference/zoom-api/methods/#operation/deleteArchivedFiles)
- [Update a registrant's status](/docs/api/rest/reference/zoom-api/methods/#operation/meetingRecordingRegistrantStatus)
- [Delete a recording file for a meeting or webinar](/docs/api/rest/reference/zoom-api/methods/#operation/recordingDeleteOne)
- [Recover meeting recordings](/docs/api/rest/reference/zoom-api/methods/#operation/recordingStatusUpdate)
- [Get a meeting transcript](/docs/api/rest/reference/zoom-api/methods/#operation/GetMeetingTranscript)
- [Delete a meeting or webinar transcript](/docs/api/rest/reference/zoom-api/methods/#operation/DeleteMeetingTranscript)

## Report

### report:master

View sub account's report data

**Associated APIs:**

- [Get webinar participant reports](/docs/api/rest/reference/zoom-api/ma/#operation/reportWebinarParticipants)
- [Get meeting reports](/docs/api/rest/reference/zoom-api/ma/#operation/reportMeetings)
- [Get webinar Q&A report](/docs/api/rest/reference/zoom-api/ma/#operation/reportWebinarQA)
- [Get telephone reports](/docs/api/rest/reference/zoom-api/ma/#operation/reportTelephone)
- [Get operation logs report](/docs/api/rest/reference/zoom-api/ma/#operation/reportOperationLogs)
- [Get remote support report](/docs/api/rest/reference/zoom-api/ma/#operation/Getremotesupportreport)
- [Get sign In / sign out activity report](/docs/api/rest/reference/zoom-api/ma/#operation/reportSignInSignOutActivities)
- [Get webinar poll reports](/docs/api/rest/reference/zoom-api/ma/#operation/reportWebinarPolls)
- [Get upcoming events reports](/docs/api/rest/reference/zoom-api/ma/#operation/reportUpcomingEvents)
- [Get a meeting activities report](/docs/api/rest/reference/zoom-api/ma/#operation/reportMeetingactivitylogs)
- [Get cloud recording usage report](/docs/api/rest/reference/zoom-api/ma/#operation/reportCloudRecording)
- [Get meeting Q&A report](/docs/api/rest/reference/zoom-api/ma/#operation/reportMeetingQA)
- [Get daily usage report](/docs/api/rest/reference/zoom-api/ma/#operation/reportDaily)
- [Get webinar detail reports](/docs/api/rest/reference/zoom-api/ma/#operation/reportWebinarDetails)
- [Get billing invoice reports](/docs/api/rest/reference/zoom-api/ma/#operation/getBillingInvoicesReports)
- [Get meeting poll reports](/docs/api/rest/reference/zoom-api/ma/#operation/reportMeetingPolls)
- [Get meeting participant reports](/docs/api/rest/reference/zoom-api/ma/#operation/reportMeetingParticipants)
- [Get history meeting and webinar list](/docs/api/rest/reference/zoom-api/ma/#operation/Gethistorymeetingandwebinarlist)
- [Get billing reports](/docs/api/rest/reference/zoom-api/ma/#operation/getBillingReport)
- [Get meeting survey report](/docs/api/rest/reference/zoom-api/ma/#operation/reportMeetingSurvey)
- [Get meeting detail reports](/docs/api/rest/reference/zoom-api/ma/#operation/reportMeetingDetails)
- [Get active or inactive host reports](/docs/api/rest/reference/zoom-api/ma/#operation/reportUsers)

### report:read:admin

View report data

**Associated APIs:**

- [Get upcoming events reports](/docs/api/rest/reference/zoom-api/methods/#operation/reportUpcomingEvents)
- [Get meeting detail reports](/docs/api/rest/reference/zoom-api/methods/#operation/reportMeetingDetails)
- [Get sign In / sign out activity report](/docs/api/rest/reference/zoom-api/methods/#operation/reportSignInSignOutActivities)
- [Get remote support report](/docs/api/rest/reference/zoom-api/methods/#operation/Getremotesupportreport)
- [Get billing reports](/docs/api/rest/reference/zoom-api/methods/#operation/getBillingReport)
- [Get meeting survey report](/docs/api/rest/reference/zoom-api/methods/#operation/reportMeetingSurvey)
- [Get daily usage report](/docs/api/rest/reference/zoom-api/methods/#operation/reportDaily)
- [Get billing invoice reports](/docs/api/rest/reference/zoom-api/methods/#operation/getBillingInvoicesReports)
- [Get webinar Q&A report](/docs/api/rest/reference/zoom-api/methods/#operation/reportWebinarQA)
- [Get active or inactive host reports](/docs/api/rest/reference/zoom-api/methods/#operation/reportUsers)
- [Get meeting participant reports](/docs/api/rest/reference/zoom-api/methods/#operation/reportMeetingParticipants)
- [Get meeting poll reports](/docs/api/rest/reference/zoom-api/methods/#operation/reportMeetingPolls)
- [Get webinar survey report](/docs/api/rest/reference/zoom-api/methods/#operation/reportWebinarSurvey)
- [Get webinar detail reports](/docs/api/rest/reference/zoom-api/methods/#operation/reportWebinarDetails)
- [Get telephone reports](/docs/api/rest/reference/zoom-api/methods/#operation/reportTelephone)
- [Get history meeting and webinar list](/docs/api/rest/reference/zoom-api/methods/#operation/Gethistorymeetingandwebinarlist)
- [Get meeting Q&A report](/docs/api/rest/reference/zoom-api/methods/#operation/reportMeetingQA)
- [Get webinar participant reports](/docs/api/rest/reference/zoom-api/methods/#operation/reportWebinarParticipants)
- [Get cloud recording usage report](/docs/api/rest/reference/zoom-api/methods/#operation/reportCloudRecording)
- [Get meeting reports](/docs/api/rest/reference/zoom-api/methods/#operation/reportMeetings)
- [Get webinar poll reports](/docs/api/rest/reference/zoom-api/methods/#operation/reportWebinarPolls)
- [Get a meeting activities report](/docs/api/rest/reference/zoom-api/methods/#operation/reportMeetingactivitylogs)
- [Get operation logs report](/docs/api/rest/reference/zoom-api/methods/#operation/reportOperationLogs)

### report_chat:read:admin

View your team chat history report

**Associated APIs:**

- [Get chat message reports](/docs/api/rest/reference/chat/methods/#operation/reportChatMessages)
- [Get chat sessions reports](/docs/api/rest/reference/chat/methods/#operation/reportChatSessions)

### zva_report:read:admin

View zva engagements

**Associated APIs:**

- [Get ZVA transcripts](/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVATranscripts)
- [Get ZVA variable details](/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVAengagementvariabledetails)
- [Get ZVA query details](/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVAQueryDetails)
- [Get ZVA Surveys](/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVASurveys)
- [Get ZVA engagements](/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVAEngagements)

## Role

### role:master

View and manage sub account user roles

**Associated APIs:**

- [Assign a role](/docs/api/rest/reference/account/ma/#operation/AddRoleMembers)
- [Get role information](/docs/api/rest/reference/account/ma/#operation/getRoleInformation)
- [Create a role](/docs/api/rest/reference/account/ma/#operation/createRole)
- [Update role information](/docs/api/rest/reference/account/ma/#operation/updateRole)
- [List members in a role](/docs/api/rest/reference/account/ma/#operation/roleMembers)
- [List roles](/docs/api/rest/reference/account/ma/#operation/roles)
- [Unassign a role](/docs/api/rest/reference/account/ma/#operation/roleMemberDelete)
- [Delete a role](/docs/api/rest/reference/account/ma/#operation/deleteRole)

### role:read:admin

View all user roles

**Associated APIs:**

- [List members in a role](/docs/api/rest/reference/account/methods/#operation/roleMembers)
- [List roles](/docs/api/rest/reference/account/methods/#operation/roles)
- [Get role information](/docs/api/rest/reference/account/methods/#operation/getRoleInformation)

### role:write:admin

View and manage all user roles

**Associated APIs:**

- [List roles](/docs/api/rest/reference/account/methods/#operation/roles)
- [Update role information](/docs/api/rest/reference/account/methods/#operation/updateRole)
- [Delete a role](/docs/api/rest/reference/account/methods/#operation/deleteRole)
- [Unassign a role](/docs/api/rest/reference/account/methods/#operation/roleMemberDelete)
- [Assign a role](/docs/api/rest/reference/account/methods/#operation/AddRoleMembers)
- [Get role information](/docs/api/rest/reference/account/methods/#operation/getRoleInformation)
- [Create a role](/docs/api/rest/reference/account/methods/#operation/createRole)
- [List members in a role](/docs/api/rest/reference/account/methods/#operation/roleMembers)

## Room

### room:master

View and manage sub account's Zoom Rooms information

**Associated APIs:**

- [Get Digital Signage content folder](/docs/api/rest/reference/zoom-rooms/ma/#operation/Getdigitalsignagecontentfolderdetails)
- [Get device information](/docs/api/rest/reference/zoom-rooms/ma/#operation/getRoomDevices)
- [Change a Zoom Room's location](/docs/api/rest/reference/zoom-rooms/ma/#operation/changeZRLocation)
- [List Digital Signage library playlists](/docs/api/rest/reference/zoom-rooms/ma/#operation/ListDigitalSignagelibraryplaylists)
- [Create a device profile](/docs/api/rest/reference/zoom-rooms/ma/#operation/createRoomDeviceProfile)
- [Get Digital Signage library playlist content items](/docs/api/rest/reference/zoom-rooms/ma/#operation/GetDigitalSignagelibraryplaylistcontentitems)
- [Get Digital Signage library playlist](/docs/api/rest/reference/zoom-rooms/ma/#operation/GetDigitalSignagelibraryplaylist)
- [Get Zoom Room location profile](/docs/api/rest/reference/zoom-rooms/ma/#operation/getZRLocationProfile)
- [Update Zoom Room location profile](/docs/api/rest/reference/zoom-rooms/ma/#operation/updateZRLocationProfile)
- [Get Zoom Room account profile](/docs/api/rest/reference/zoom-rooms/ma/#operation/getZRAccountProfile)
- [Delete a location](/docs/api/rest/reference/zoom-rooms/ma/#operation/deleteAZRLocation)
- [Get Digital Signage content item](/docs/api/rest/reference/zoom-rooms/ma/#operation/Getdigitalsignagecontentitem)
- [Get Zoom Room settings](/docs/api/rest/reference/zoom-rooms/ma/#operation/getZRSettings)
- [Delete a device profile](/docs/api/rest/reference/zoom-rooms/ma/#operation/deleteRoomProfile)
- [List digital signage contents](/docs/api/rest/reference/zoom-rooms/ma/#operation/listDigitalSignageContent)
- [Get Zoom Rooms virtual controller URL](/docs/api/rest/reference/zoom-rooms/ma/#operation/getWebzrcUrl)
- [Add a digital signage URL](/docs/api/rest/reference/zoom-rooms/ma/#operation/AddadigitalsignageURL)
- [Get location settings](/docs/api/rest/reference/zoom-rooms/ma/#operation/getZRLocationSettings)
- [List Zoom Rooms](/docs/api/rest/reference/zoom-rooms/ma/#operation/listZoomRooms)
- [List Digital Signage content items](/docs/api/rest/reference/zoom-rooms/ma/#operation/GETListdigitalsignagecontentitems)
- [Update Zoom Room account profile](/docs/api/rest/reference/zoom-rooms/ma/#operation/updateZRAccProfile)
- [Use Zoom Room controls](/docs/api/rest/reference/zoom-rooms/ma/#operation/ZoomRoomsControls)
- [List device profiles](/docs/api/rest/reference/zoom-rooms/ma/#operation/getRoomProfiles)
- [Update Zoom Room account settings](/docs/api/rest/reference/zoom-rooms/ma/#operation/updateZoomRoomAccSettings)
- [Update Digital Signage library playlist content items](/docs/api/rest/reference/zoom-rooms/ma/#operation/UpdateDigitalSignagelibraryplaylistcontentitems)
- [Get Zoom Room location structure](/docs/api/rest/reference/zoom-rooms/ma/#operation/getZRLocationStructure)
- [Update location settings](/docs/api/rest/reference/zoom-rooms/ma/#operation/updateZRLocationSettings)
- [Change Zoom Rooms app version](/docs/api/rest/reference/zoom-rooms/ma/#operation/changeZoomRoomsAppVersion)
- [Delete a Digital Signage content folder](/docs/api/rest/reference/zoom-rooms/ma/#operation/Deleteadigitalsignagecontentfolder)
- [Change the assigned parent location](/docs/api/rest/reference/zoom-rooms/ma/#operation/changeParentLocation)
- [Add a location](/docs/api/rest/reference/zoom-rooms/ma/#operation/addAZRLocation)
- [Update a digital signage content folder](/docs/api/rest/reference/zoom-rooms/ma/#operation/Updateadigitalsignagecontentfolder)
- [Update E911 digital signage](/docs/api/rest/reference/zoom-rooms/ma/#operation/manageE911signage)
- [Add a digital signage content folder](/docs/api/rest/reference/zoom-rooms/ma/#operation/Addadigitalsignagecontentfolder)
- [Add a Zoom Room](/docs/api/rest/reference/zoom-rooms/ma/#operation/addARoom)
- [Add a Digital Signage library playlist](/docs/api/rest/reference/zoom-rooms/ma/#operation/AddaDigitalSignagelibraryplaylist)
- [Config Zoom Room Controller Apps](/docs/api/rest/reference/zoom-rooms/methods/#operation/ConfigZoomRoomControllerApps)
- [Delete Digital Signage library playlist](/docs/api/rest/reference/zoom-rooms/ma/#operation/DeleteDigitalSignagelibraryplaylist)
- [Delete a Digital Signage content item](/docs/api/rest/reference/zoom-rooms/ma/#operation/Deleteadigitalsignagecontentitem)
- [Delete a Zoom Room](/docs/api/rest/reference/zoom-rooms/ma/#operation/deleteAZoomRoom)
- [Update Zoom Room settings](/docs/api/rest/reference/zoom-rooms/ma/#operation/updateZRSettings)
- [Update Zoom Rooms location structure](/docs/api/rest/reference/zoom-rooms/ma/#operation/updateZoomRoomsLocationStructure)
- [List Zoom Room locations](/docs/api/rest/reference/zoom-rooms/ma/#operation/listZRLocations)
- [Get Zoom Room account settings](/docs/api/rest/reference/zoom-rooms/ma/#operation/getZRAccountSettings)
- [Update a device profile](/docs/api/rest/reference/zoom-rooms/ma/#operation/updateDeviceProfile)
- [Update a Digital Signage content item attributes](/docs/api/rest/reference/zoom-rooms/ma/#operation/Updateadigitalsignagecontentitemattributes)
- [Get a device profile](/docs/api/rest/reference/zoom-rooms/ma/#operation/getRoomProfile)
- [Update a Digital Signage library playlist](/docs/api/rest/reference/zoom-rooms/ma/#operation/UpdateaDigitalSignagelibraryplaylist)
- [List Zoom Room devices](/docs/api/rest/reference/zoom-rooms/ma/#operation/listZRDevices)

### room:read:admin

View all users' Zoom Rooms information

**Associated APIs:**

- [Get Digital Signage content folder](/docs/api/rest/reference/zoom-rooms/methods/#operation/Getdigitalsignagecontentfolderdetails)
- [Get device information](/docs/api/rest/reference/zoom-rooms/methods/#operation/getRoomDevices)
- [List released workspaces by timeout](/docs/api/rest/reference/zoom-rooms/methods/#operation/getWorksapceReservationReleaseInof)
- [Get Zoom Rooms virtual controller URL](/docs/api/rest/reference/zoom-rooms/methods/#operation/getWebzrcUrl)
- [List digital signage contents](/docs/api/rest/reference/zoom-rooms/methods/#operation/listDigitalSignageContent)
- [Get Digital Signage library playlist](/docs/api/rest/reference/zoom-rooms/methods/#operation/GetDigitalSignagelibraryplaylist)
- [List Digital Signage library playlists](/docs/api/rest/reference/zoom-rooms/methods/#operation/ListDigitalSignagelibraryplaylists)
- [Get Zoom Room account profile](/docs/api/rest/reference/zoom-rooms/methods/#operation/getZRAccountProfile)
- [Get Digital Signage content item](/docs/api/rest/reference/zoom-rooms/methods/#operation/Getdigitalsignagecontentitem)
- [List Zoom Rooms background image library contents](/docs/api/rest/reference/zoom-rooms/methods/#operation/ListZoomRoomsbackgroundimagelibrarycontents)
- [Get Zoom Room settings](/docs/api/rest/reference/zoom-rooms/methods/#operation/getZRSettings)
- [Get Digital Signage library playlist content items](/docs/api/rest/reference/zoom-rooms/methods/#operation/GetDigitalSignagelibraryplaylistcontentitems)
- [List Zoom Room devices](/docs/api/rest/reference/zoom-rooms/methods/#operation/listZRDevices)
- [Get Zoom Room account settings](/docs/api/rest/reference/zoom-rooms/methods/#operation/getZRAccountSettings)
- [Get Zoom Room sensor data](/docs/api/rest/reference/zoom-rooms/methods/#operation/getZRSensorData)
- [Get Zoom Rooms background image library content](/docs/api/rest/reference/zoom-rooms/methods/#operation/GetZoomRoomsBackgroundImageLibraryContent)
- [Get a device profile](/docs/api/rest/reference/zoom-rooms/methods/#operation/getRoomProfile)
- [Get a calendar resource by ID](/docs/api/rest/reference/zoom-rooms/methods/#operation/getCalendarResourceById)
- [List Digital Signage library playlist published rooms](/docs/api/rest/reference/zoom-rooms/methods/#operation/ListDigitalSignagelibraryplaylistpublishedrooms)
- [List all Zoom Room Tags](/docs/api/rest/reference/zoom-rooms/methods/#operation/listZoomRoomTags)
- [List device profiles](/docs/api/rest/reference/zoom-rooms/methods/#operation/getRoomProfiles)
- [List default Zoom Rooms background image library contents](/docs/api/rest/reference/zoom-rooms/methods/#operation/ListDefaultZoomRoomsBackgroundImageLibrarycontents)
- [Get Zoom Room profile](/docs/api/rest/reference/zoom-rooms/methods/#operation/getZRProfile)
- [List Zoom Room locations](/docs/api/rest/reference/zoom-rooms/methods/#operation/listZRLocations)
- [List calendar services](/docs/api/rest/reference/zoom-rooms/methods/#operation/getCalendarServices)
- [Get Zoom Rooms Background Image Library Folder](/docs/api/rest/reference/zoom-rooms/methods/#operation/GetZoomRoomsBackgroundLibraryFolder)
- [List Zoom Rooms Background Image Library Folders](/docs/api/rest/reference/zoom-rooms/methods/#operation/ListZoomRoomsBackgroundLibraryFolders)
- [List Zoom Rooms](/docs/api/rest/reference/zoom-rooms/methods/#operation/listZoomRooms)
- [List Digital Signage content items](/docs/api/rest/reference/zoom-rooms/methods/#operation/GETListdigitalsignagecontentitems)
- [List calendar resources by calendar service](/docs/api/rest/reference/zoom-rooms/methods/#operation/getCalendarResourcesByServiceId)
- [Get Zoom Room location structure](/docs/api/rest/reference/zoom-rooms/methods/#operation/getZRLocationStructure)
- [Get Zoom Room location profile](/docs/api/rest/reference/zoom-rooms/methods/#operation/getZRLocationProfile)
- [Get location settings](/docs/api/rest/reference/zoom-rooms/methods/#operation/getZRLocationSettings)

### room:write:admin

View and manage all users' Zoom Rooms information

**Associated APIs:**

- [Delete a Digital Signage content item](/docs/api/rest/reference/zoom-rooms/methods/#operation/Deleteadigitalsignagecontentitem)
- [Delete a Zoom Room](/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteAZoomRoom)
- [Update Zoom Room account profile](/docs/api/rest/reference/zoom-rooms/methods/#operation/updateZRAccProfile)
- [Delete a calendar service](/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteACalendarService)
- [Update location settings](/docs/api/rest/reference/zoom-rooms/methods/#operation/updateZRLocationSettings)
- [Change Zoom Rooms app version](/docs/api/rest/reference/zoom-rooms/methods/#operation/changeZoomRoomsAppVersion)
- [Update a Zoom Room profile](/docs/api/rest/reference/zoom-rooms/methods/#operation/updateRoomProfile)
- [Add a calendar resource to a calendar service](/docs/api/rest/reference/zoom-rooms/methods/#operation/addACalendarResourceToCalendarService)
- [Update Digital Signage library playlist published rooms](/docs/api/rest/reference/zoom-rooms/methods/#operation/UpdateDigitalSignagelibraryplaylistpublishedrooms)
- [Add a digital signage content folder](/docs/api/rest/reference/zoom-rooms/methods/#operation/Addadigitalsignagecontentfolder)
- [Add a Digital Signage library playlist](/docs/api/rest/reference/zoom-rooms/methods/#operation/AddaDigitalSignagelibraryplaylist)
- [Delete Zoom Rooms Background Image Library Content](/docs/api/rest/reference/zoom-rooms/methods/#operation/DeleteZoomRoomsBackgroundImageLibraryContent)
- [Un-assign Tags from a Zoom Room](/docs/api/rest/reference/zoom-rooms/methods/#operation/unassignZoomRoomTag)
- [Config Zoom Room Controller Apps](/docs/api/rest/reference/zoom-rooms/methods/#operation/ConfigZoomRoomControllerApps)
- [Delete Digital Signage library playlist](/docs/api/rest/reference/zoom-rooms/methods/#operation/DeleteDigitalSignagelibraryplaylist)
- [Add a digital signage URL](/docs/api/rest/reference/zoom-rooms/methods/#operation/AddadigitalsignageURL)
- [Update Zoom Room settings](/docs/api/rest/reference/zoom-rooms/methods/#operation/updateZRSettings)
- [Update Zoom Rooms location structure](/docs/api/rest/reference/zoom-rooms/methods/#operation/updateZoomRoomsLocationStructure)
- [Update Digital Signage library playlist content items](/docs/api/rest/reference/zoom-rooms/methods/#operation/UpdateDigitalSignagelibraryplaylistcontentitems)
- [Start calendar service sync process](/docs/api/rest/reference/zoom-rooms/methods/#operation/syncACalendarService)
- [Create a new Zoom Rooms Tag](/docs/api/rest/reference/zoom-rooms/methods/#operation/createZoomRoomTag)
- [Create a device profile](/docs/api/rest/reference/zoom-rooms/methods/#operation/createRoomDeviceProfile)
- [Delete Zoom Rooms Background Image Library Folder](/docs/api/rest/reference/zoom-rooms/methods/#operation/DeleteZoomRoomsBackgroundLibraryFolder)
- [Delete a Digital Signage content folder](/docs/api/rest/reference/zoom-rooms/methods/#operation/Deleteadigitalsignagecontentfolder)
- [Change a Zoom Room's location](/docs/api/rest/reference/zoom-rooms/methods/#operation/changeZRLocation)
- [Update Zoom Room account settings](/docs/api/rest/reference/zoom-rooms/methods/#operation/updateZoomRoomAccSettings)
- [Delete a calendar resource](/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteACalendarResource)
- [Update a Digital Signage image or video file](/docs/api/rest/reference/zoom-rooms/methods/#operation/Updateadigitalsignageimageorvideofile)
- [Add a Zoom Room](/docs/api/rest/reference/zoom-rooms/methods/#operation/addARoom)
- [Add a digital signage image or video](/docs/api/rest/reference/zoom-rooms/methods/#operation/Adddigitalsignageimageorvideo)
- [Use Zoom Room controls](/docs/api/rest/reference/zoom-rooms/methods/#operation/ZoomRoomsControls)
- [Update a digital signage content folder](/docs/api/rest/reference/zoom-rooms/methods/#operation/Updateadigitalsignagecontentfolder)
- [Update a Digital Signage content item attributes](/docs/api/rest/reference/zoom-rooms/methods/#operation/Updateadigitalsignagecontentitemattributes)
- [Add a location](/docs/api/rest/reference/zoom-rooms/methods/#operation/addAZRLocation)
- [Update E911 digital signage](/docs/api/rest/reference/zoom-rooms/methods/#operation/manageE911signage)
- [Delete a Zoom Room user device](/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteDevice)
- [Assign Tags to Zoom Rooms By Location ID](/docs/api/rest/reference/zoom-rooms/methods/#operation/AssignTagsToZoomRoomsByLocationID)
- [Delete a device profile](/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteRoomProfile)
- [Delete a location](/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteAZRLocation)
- [Delete Tag](/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteZoomRoomTag)
- [Update a device profile](/docs/api/rest/reference/zoom-rooms/methods/#operation/updateDeviceProfile)
- [Get a device profile](/docs/api/rest/reference/zoom-rooms/methods/#operation/getRoomProfile)
- [Update Zoom Rooms background image library content](/docs/api/rest/reference/zoom-rooms/methods/#operation/UpdateZoomRoomsBackgroundImageLibraryContent)
- [Update a Digital Signage library playlist](/docs/api/rest/reference/zoom-rooms/methods/#operation/UpdateaDigitalSignagelibraryplaylist)
- [Edit Tag](/docs/api/rest/reference/zoom-rooms/methods/#operation/editZoomRoomTag)
- [Update Zoom Room location profile](/docs/api/rest/reference/zoom-rooms/methods/#operation/updateZRLocationProfile)
- [Add Zoom Rooms Background Image Library Folder](/docs/api/rest/reference/zoom-rooms/methods/#operation/AddZoomRoomsBackgroundLibraryFolder)
- [Change the assigned parent location](/docs/api/rest/reference/zoom-rooms/methods/#operation/changeParentLocation)
- [Assign Tags to a Zoom Room](/docs/api/rest/reference/zoom-rooms/methods/#operation/AssignTagsToAZoomRoom)
- [Update Zoom Rooms Background Image Library Folder](/docs/api/rest/reference/zoom-rooms/methods/#operation/UpdateaZoomRoomsBackgroundLibraryFolderName)
- [Add Zoom Rooms background image library content](/docs/api/rest/reference/zoom-rooms/methods/#operation/AddZoomRoomsBackgroundImageLibraryContent)

## Rooms Web

### room:read:master

View sub account's Zoom Rooms information

**Associated APIs:**

- [List Digital Signage library playlist published rooms](/docs/api/rest/reference/zoom-rooms/ma/#operation/ListDigitalSignagelibraryplaylistpublishedrooms)

### room:write:master

Manage sub account's Zoom Rooms information

**Associated APIs:**

- [Update Digital Signage library playlist published rooms](/docs/api/rest/reference/zoom-rooms/ma/#operation/UpdateDigitalSignagelibraryplaylistpublishedrooms)
- [Add a digital signage image or video](/docs/api/rest/reference/zoom-rooms/ma/#operation/Adddigitalsignageimageorvideo)
- [Delete a Digital Signage content item](/docs/api/rest/reference/zoom-rooms/methods/#operation/Deleteadigitalsignagecontentitem)
- [Update a Digital Signage image or video file](/docs/api/rest/reference/zoom-rooms/ma/#operation/Updateadigitalsignageimageorvideofile)

## SCIM2

### scim2

Call Zoom SCIM2 API

**Associated APIs:**

- [Get a user](/docs/api/rest/reference/scim-api/methods/#operation/userSCIM2Get)
- [List users](/docs/api/rest/reference/scim-api/methods/#operation/userSCIM2List)
- [List groups](/docs/api/rest/reference/scim-api/methods/#operation/groupSCIM2List)
- [Delete a group](/docs/api/rest/reference/scim-api/methods/#operation/groupSCIM2Delete)
- [Create a group](/docs/api/rest/reference/scim-api/methods/#operation/groupScim2Create)
- [Update a group](/docs/api/rest/reference/scim-api/methods/#operation/groupSCIM2Update)
- [Deactivate a user](/docs/api/rest/reference/scim-api/methods/#operation/userADSCIM2Deactivate)
- [Get a group](/docs/api/rest/reference/scim-api/methods/#operation/groupSCIM2Get)
- [Update a user](/docs/api/rest/reference/scim-api/methods/#operation/userSCIM2Update)
- [Create a user](/docs/api/rest/reference/scim-api/methods/#operation/userScim2Create)
- [Delete a user](/docs/api/rest/reference/scim-api/methods/#operation/userSCIM2Delete)

## SIP

### sip_phone:master

View and manage sub account's SIP phone information

**Associated APIs:**

- [Delete SIP phone](/docs/api/rest/reference/zoom-api/ma/#operation/deleteSIPPhonePhones)
- [Enable SIP phone](/docs/api/rest/reference/zoom-api/ma/#operation/EnableSIPPhonePhones)
- [Update SIP phone](/docs/api/rest/reference/zoom-api/ma/#operation/UpdateSIPPhonePhones)
- [List SIP phones](/docs/api/rest/reference/zoom-api/ma/#operation/ListSIPPhonePhones)

### sip_phone:read:admin

View all users' SIP phone information

**Associated APIs:**

- [List SIP phones](/docs/api/rest/reference/zoom-api/methods/#operation/ListSIPPhonePhones)

### sip_phone:write:admin

View and manage all users' SIP phone information

**Associated APIs:**

- [Delete SIP phone](/docs/api/rest/reference/zoom-api/methods/#operation/deleteSIPPhonePhones)
- [Update SIP phone](/docs/api/rest/reference/zoom-api/methods/#operation/UpdateSIPPhonePhones)
- [Enable SIP phone](/docs/api/rest/reference/zoom-api/methods/#operation/EnableSIPPhonePhones)

### sip_trunk:master

View and manage sub account's SIP trunk information

**Associated APIs:**

- [Delete a SIP trunk](/docs/api/rest/reference/zoom-api/ma/#operation/DeleteASIPTrunk)
- [Delete all numbers](/docs/api/rest/reference/zoom-api/ma/#operation/DeleteAllNumbers)
- [Update an internal number](/docs/api/rest/reference/zoom-api/ma/#operation/UpdateAnInternalNumber)
- [Assign SIP trunk configuration](/docs/api/rest/reference/zoom-api/ma/#operation/AssignSIPTrunkConfiguration)
- [Get SIP trunk configuration](/docs/api/rest/reference/zoom-api/ma/#operation/GetSIPTrunkConfiguration)
- [Assign numbers](/docs/api/rest/reference/zoom-api/ma/#operation/AssignNumbers)
- [Delete internal call-out country](/docs/api/rest/reference/zoom-api/ma/#operation/DeleteInternalCall-outCountry)
- [Add internal numbers](/docs/api/rest/reference/zoom-api/ma/#operation/AddInternalNumbers)
- [Delete an internal number](/docs/api/rest/reference/zoom-api/ma/#operation/DeleteAnInternalNumber)
- [List SIP trunks](/docs/api/rest/reference/zoom-api/ma/#operation/ListSIPTrunks)
- [Add internal call-out countries](/docs/api/rest/reference/zoom-api/ma/#operation/AddInternalCall-outCountries)
- [Assign SIP trunks](/docs/api/rest/reference/zoom-api/ma/#operation/AssignSIPTrunks)
- [List SIP trunk numbers](/docs/api/rest/reference/zoom-api/ma/#operation/listSipTrunkNumbers)
- [List internal numbers](/docs/api/rest/reference/zoom-api/ma/#operation/ListInternalNumbers)
- [List internal call-out countries](/docs/api/rest/reference/zoom-api/ma/#operation/ListInternalCall-outCountries)

## SMS

### contact_center_sms:write:admin

send sms

**Associated APIs:**

- [Send an SMS](/docs/api/rest/reference/contact-center/methods/#operation/contactCenterSMS)

## Scheduler

### scheduler:read

View scheduler

**Associated APIs:**

- [List schedules](/docs/api/rest/reference/phone/methods/#operation/list_schedules)
- [List scheduled events](/docs/api/rest/reference/phone/methods/#operation/list_scheduled_events)
- [get routing response](/docs/api/rest/reference/phone/methods/#operation/Getroutingresponse)
- [List availability](/docs/api/rest/reference/phone/methods/#operation/list_availability)
- [Get scheduled event attendee](/docs/api/rest/reference/phone/methods/#operation/get_scheduled_event_attendee)
- [Report analytics](/docs/api/rest/reference/phone/methods/#operation/report_analytics)
- [List team](/docs/api/rest/reference/phone/methods/#operation/Listteam)
- [Get user](/docs/api/rest/reference/phone/methods/#operation/get_user)
- [Get availability](/docs/api/rest/reference/phone/methods/#operation/get_availability)
- [Get schedules](/docs/api/rest/reference/phone/methods/#operation/get_schedule)
- [Get scheduled events](/docs/api/rest/reference/phone/methods/#operation/get_scheduled_events)

### scheduler:read:admin

View scheduler

**Associated APIs:**

- [Get availability](/docs/api/rest/reference/phone/methods/#operation/get_availability)
- [Get scheduled event attendee](/docs/api/rest/reference/phone/methods/#operation/get_scheduled_event_attendee)
- [List team](/docs/api/rest/reference/phone/methods/#operation/Listteam)
- [Get schedules](/docs/api/rest/reference/phone/methods/#operation/get_schedule)
- [Get user](/docs/api/rest/reference/phone/methods/#operation/get_user)
- [Get scheduled events](/docs/api/rest/reference/phone/methods/#operation/get_scheduled_events)
- [List schedules](/docs/api/rest/reference/phone/methods/#operation/list_schedules)
- [List scheduled events](/docs/api/rest/reference/phone/methods/#operation/list_scheduled_events)
- [Report analytics](/docs/api/rest/reference/phone/methods/#operation/report_analytics)
- [get routing response](/docs/api/rest/reference/phone/methods/#operation/Getroutingresponse)
- [List availability](/docs/api/rest/reference/phone/methods/#operation/list_availability)

### scheduler:write

Manage scheduler

**Associated APIs:**

- [Create shares](/docs/api/rest/reference/phone/methods/#operation/create_shares)
- [Delete scheduled events](/docs/api/rest/reference/phone/methods/#operation/delete_scheduled_events)
- [Patch schedules](/docs/api/rest/reference/phone/methods/#operation/patch_schedule)
- [Insert schedules](/docs/api/rest/reference/phone/methods/#operation/insert_schedule)
- [Patch scheduled events](/docs/api/rest/reference/phone/methods/#operation/patch_scheduled_events)
- [Patch availability](/docs/api/rest/reference/phone/methods/#operation/patch_availability)
- [Insert availability](/docs/api/rest/reference/phone/methods/#operation/insert_availability)
- [Delete schedules](/docs/api/rest/reference/phone/methods/#operation/delete_schedules)
- [Delete availability](/docs/api/rest/reference/phone/methods/#operation/delete_availability)
- [Single use link](/docs/api/rest/reference/phone/methods/#operation/single_use_link)

### scheduler:write:admin

Manage scheduler

**Associated APIs:**

- [Insert availability](/docs/api/rest/reference/phone/methods/#operation/insert_availability)
- [Patch availability](/docs/api/rest/reference/phone/methods/#operation/patch_availability)
- [Delete availability](/docs/api/rest/reference/phone/methods/#operation/delete_availability)
- [Delete scheduled events](/docs/api/rest/reference/phone/methods/#operation/delete_scheduled_events)
- [Single use link](/docs/api/rest/reference/phone/methods/#operation/single_use_link)
- [Delete schedules](/docs/api/rest/reference/phone/methods/#operation/delete_schedules)
- [Create shares](/docs/api/rest/reference/phone/methods/#operation/create_shares)
- [Insert schedules](/docs/api/rest/reference/phone/methods/#operation/insert_schedule)
- [Patch scheduled events](/docs/api/rest/reference/phone/methods/#operation/patch_scheduled_events)
- [Patch schedules](/docs/api/rest/reference/phone/methods/#operation/patch_schedule)

## Special

### app:deeplink:write

Generate an app deeplink

**Associated APIs:**

- [Generate an app deeplink](/docs/api/rest/reference/marketplace/methods/#operation/generateAppDeeplink)

### app:deeplink:write:admin

Generate an app deeplink

**Associated APIs:**

- [Generate an app deeplink](/docs/api/rest/reference/marketplace/methods/#operation/generateAppDeeplink)

## Special&ChatBot

### app:notification:read

View chat app notification

**Associated APIs:**

- [Send app notifications](/docs/api/rest/reference/marketplace/methods/#operation/Sendappnotifications)

### app:notification:write

View and Manage chat app notification

**Associated APIs:**

- [Send app notifications](/docs/api/rest/reference/marketplace/methods/#operation/Sendappnotifications)

## Survey Management

### survey:master

View survey information

**Associated APIs:**

- [Get survey info](/docs/api/rest/reference/account/ma/#operation/getSurveyInfo)
- [Get survey answers](/docs/api/rest/reference/account/ma/#operation/getSurveyAnswers)
- [Get survey instances](/docs/api/rest/reference/account/ma/#operation/getSurveyInstancesInfo)
- [Get surveys](/docs/api/rest/reference/account/ma/#operation/getAccountSurveys)

### survey:read:admin

View survey information

**Associated APIs:**

- [Get survey answers](/docs/api/rest/reference/account/methods/#operation/getSurveyAnswers)
- [Get survey info](/docs/api/rest/reference/account/methods/#operation/getSurveyInfo)
- [Get survey instances](/docs/api/rest/reference/account/methods/#operation/getSurveyInstancesInfo)
- [Get surveys](/docs/api/rest/reference/account/methods/#operation/getAccountSurveys)

## TSP

### tsp:master

View and manage sub account's TSP account info

**Associated APIs:**

- [Set global dial-in URL for a TSP user](/docs/api/rest/reference/zoom-api/ma/#operation/tspUrlUpdate)
- [Update a TSP account](/docs/api/rest/reference/zoom-api/ma/#operation/userTSPUpdate)
- [Delete a user's TSP account](/docs/api/rest/reference/zoom-api/ma/#operation/userTSPDelete)
- [Get account's TSP information](/docs/api/rest/reference/zoom-api/ma/#operation/tsp)
- [Get a user's TSP account](/docs/api/rest/reference/zoom-api/ma/#operation/userTSP)
- [List user's TSP accounts](/docs/api/rest/reference/zoom-api/ma/#operation/userTSPs)
- [Update an account's TSP information](/docs/api/rest/reference/zoom-api/ma/#operation/tspUpdate)
- [Add a user's TSP account](/docs/api/rest/reference/zoom-api/ma/#operation/userTSPCreate)

### tsp:read

View your TSP account info

**Associated APIs:**

- [List user's TSP accounts](/docs/api/rest/reference/zoom-api/methods/#operation/userTSPs)
- [Get a user's TSP account](/docs/api/rest/reference/zoom-api/methods/#operation/userTSP)

### tsp:read:admin

View TSP info

**Associated APIs:**

- [Get a user's TSP account](/docs/api/rest/reference/zoom-api/methods/#operation/userTSP)
- [List user's TSP accounts](/docs/api/rest/reference/zoom-api/methods/#operation/userTSPs)
- [Get account's TSP information](/docs/api/rest/reference/zoom-api/methods/#operation/tsp)

### tsp:write

View and manage your TSP account info

**Associated APIs:**

- [Delete a user's TSP account](/docs/api/rest/reference/zoom-api/methods/#operation/userTSPDelete)
- [Update a TSP account](/docs/api/rest/reference/zoom-api/methods/#operation/userTSPUpdate)
- [Add a user's TSP account](/docs/api/rest/reference/zoom-api/methods/#operation/userTSPCreate)
- [Set global dial-in URL for a TSP user](/docs/api/rest/reference/zoom-api/methods/#operation/tspUrlUpdate)

### tsp:write:admin

View and manage TSP info

**Associated APIs:**

- [Set global dial-in URL for a TSP user](/docs/api/rest/reference/zoom-api/methods/#operation/tspUrlUpdate)
- [Update an account's TSP information](/docs/api/rest/reference/zoom-api/methods/#operation/tspUpdate)
- [Delete a user's TSP account](/docs/api/rest/reference/zoom-api/methods/#operation/userTSPDelete)
- [Add a user's TSP account](/docs/api/rest/reference/zoom-api/methods/#operation/userTSPCreate)
- [Update a TSP account](/docs/api/rest/reference/zoom-api/methods/#operation/userTSPUpdate)

## Tasks

### tasks:delete

Delete user's task(s)

**Associated APIs:**

- [Delete a task](/docs/api/rest/reference/Tasks/methods/#operation/deleteTask)

### tasks:delete:admin

Delete account's task(s)

**Associated APIs:**

- [Delete a task](/docs/api/rest/reference/Tasks/methods/#operation/deleteTask)

### tasks:read

Get user’s task(s)

**Associated APIs:**

- [Get task details](/docs/api/rest/reference/Tasks/methods/#operation/getTaskDetail)
- [List tasks](/docs/api/rest/reference/Tasks/methods/#operation/getMyTasks)

### tasks:read:admin

Get account's task(s)

**Associated APIs:**

- [List tasks](/docs/api/rest/reference/Tasks/methods/#operation/getMyTasks)
- [Get task details](/docs/api/rest/reference/Tasks/methods/#operation/getTaskDetail)

### tasks:write

Update or trash tasks

**Associated APIs:**

- [Create a new task](/docs/api/rest/reference/Tasks/methods/#operation/createTask)
- [Update task fields](/docs/api/rest/reference/Tasks/methods/#operation/updateTask)

### tasks:write:admin

Management the account's task

**Associated APIs:**

- [Update task fields](/docs/api/rest/reference/Tasks/methods/#operation/updateTask)

### tasks_assignee:read

View task's assignee(s)

**Associated APIs:**

- [Get assignees of a task](/docs/api/rest/reference/Tasks/methods/#operation/GetAssigneesOfATask)

### tasks_assignee:read:admin

View account's task assignees

**Associated APIs:**

- [Get assignees of a task](/docs/api/rest/reference/Tasks/methods/#operation/GetAssigneesOfATask)

### tasks_assignee:write

Add or remove task's assignee

**Associated APIs:**

- [Add assignees to a task](/docs/api/rest/reference/Tasks/methods/#operation/addTasksAssignees)
- [Remove Assignee from task](/docs/api/rest/reference/Tasks/methods/#operation/removeTaskAssignee)

### tasks_assignee:write:admin

Add or update task's assignees

**Associated APIs:**

- [Remove Assignee from task](/docs/api/rest/reference/Tasks/methods/#operation/removeTaskAssignee)
- [Add assignees to a task](/docs/api/rest/reference/Tasks/methods/#operation/addTasksAssignees)

### tasks_collaborator:read

View user's task collaborator information

**Associated APIs:**

- [Get collaborators of a task](/docs/api/rest/reference/Tasks/methods/#operation/Getcollaboratorsofatask)

### tasks_collaborator:read:admin

View account's task collaborators

**Associated APIs:**

- [Get collaborators of a task](/docs/api/rest/reference/Tasks/methods/#operation/Getcollaboratorsofatask)

### tasks_collaborator:write

Add or update task's collaborator

**Associated APIs:**

- [Remove collaborator from task](/docs/api/rest/reference/Tasks/methods/#operation/removeTaskCollaborator)
- [Add collaborators to a task](/docs/api/rest/reference/Tasks/methods/#operation/addTasksCollaborators)

### tasks_collaborator:write:admin

View and update account's task collaborator information

**Associated APIs:**

- [Remove collaborator from task](/docs/api/rest/reference/Tasks/methods/#operation/removeTaskCollaborator)
- [Add collaborators to a task](/docs/api/rest/reference/Tasks/methods/#operation/addTasksCollaborators)

### tasks_comment:read

Read user's task comment

**Associated APIs:**

- [Get a task's comments](/docs/api/rest/reference/Tasks/methods/#operation/GetAV1TasksComment)

### tasks_comment:read:admin

View account's task comment

**Associated APIs:**

- [Get a task's comments](/docs/api/rest/reference/Tasks/methods/#operation/GetAV1TasksComment)

### tasks_comment:write

Manage and view the user's task comments

**Associated APIs:**

- [Add a comment to task](/docs/api/rest/reference/Tasks/methods/#operation/addComment)
- [Delete a task's comment](/docs/api/rest/reference/Tasks/methods/#operation/DeleteTaskComment)

### tasks_comment:write:admin

View and manage account's task comment.

**Associated APIs:**

- [Delete a task's comment](/docs/api/rest/reference/Tasks/methods/#operation/DeleteTaskComment)
- [Add a comment to task](/docs/api/rest/reference/Tasks/methods/#operation/addComment)

## TrackingField

### tracking_fields:master

View and manage sub account user tracking fields

**Associated APIs:**

- [Update a tracking field](/docs/api/rest/reference/zoom-api/ma/#operation/trackingfieldUpdate)
- [Get a tracking field](/docs/api/rest/reference/zoom-api/ma/#operation/trackingfieldGet)
- [Create a tracking field](/docs/api/rest/reference/zoom-api/ma/#operation/trackingfieldCreate)
- [List tracking fields](/docs/api/rest/reference/zoom-api/ma/#operation/trackingfieldList)
- [Delete a tracking field](/docs/api/rest/reference/zoom-api/ma/#operation/trackingfieldDelete)

### tracking_fields:read:admin

View all users' tracking fields

**Associated APIs:**

- [List tracking fields](/docs/api/rest/reference/zoom-api/methods/#operation/trackingfieldList)
- [Get a tracking field](/docs/api/rest/reference/zoom-api/methods/#operation/trackingfieldGet)

### tracking_fields:write:admin

View and manage all users' tracking fields

**Associated APIs:**

- [Create a tracking field](/docs/api/rest/reference/zoom-api/methods/#operation/trackingfieldCreate)
- [Update a tracking field](/docs/api/rest/reference/zoom-api/methods/#operation/trackingfieldUpdate)
- [Delete a tracking field](/docs/api/rest/reference/zoom-api/methods/#operation/trackingfieldDelete)

## User

### user:master

View and manage sub account's user information

**Associated APIs:**

- [Update user settings](/docs/api/rest/reference/user/ma/#operation/userSettingsUpdate)
- [Delete user assistants](/docs/api/rest/reference/user/ma/#operation/userAssistantsDelete)
- [Get user permissions](/docs/api/rest/reference/user/ma/#operation/userPermission)
- [Update a user](/docs/api/rest/reference/user/ma/#operation/userUpdate)
- [Get a user](/docs/api/rest/reference/user/ma/#operation/user)
- [Revoke a user's SSO token](/docs/api/rest/reference/user/ma/#operation/userSSOTokenDelete)
- [Delete a user assistant](/docs/api/rest/reference/user/ma/#operation/userAssistantDelete)
- [Get user summary](/docs/api/rest/reference/user/ma/#operation/userSummary)
- [List users](/docs/api/rest/reference/user/ma/#operation/users)
- [Update a user's email](/docs/api/rest/reference/user/ma/#operation/userEmailUpdate)
- [Delete a user](/docs/api/rest/reference/user/ma/#operation/userDelete)
- [Delete a user's profile picture](/docs/api/rest/reference/user/ma/#operation/userPictureDelete)
- [List user schedulers](/docs/api/rest/reference/user/ma/#operation/userSchedulers)
- [Get user settings](/docs/api/rest/reference/user/ma/#operation/userSettings)
- [Delete a scheduler](/docs/api/rest/reference/user/ma/#operation/userSchedulerDelete)
- [Upload Virtual Background files](/docs/api/rest/reference/user/ma/#operation/uploadVBuser)
- [Add assistants](/docs/api/rest/reference/user/ma/#operation/userAssistantCreate)
- [Bulk update features for users](/docs/api/rest/reference/user/ma/#operation/bulkUpdateFeature)
- [Upload a user's profile picture](/docs/api/rest/reference/user/ma/#operation/userPicture)
- [Delete user schedulers](/docs/api/rest/reference/user/ma/#operation/userSchedulersDelete)
- [Get a user's token](/docs/api/rest/reference/user/ma/#operation/userToken)
- [Update user status](/docs/api/rest/reference/user/ma/#operation/userStatus)
- [Delete Virtual Background files](/docs/api/rest/reference/user/ma/#operation/delUserVB)
- [Create users](/docs/api/rest/reference/user/ma/#operation/userCreate)
- [Update a user's password](/docs/api/rest/reference/user/ma/#operation/userPassword)
- [List user assistants](/docs/api/rest/reference/user/ma/#operation/userAssistants)
- [Switch a user's account](/docs/api/rest/reference/user/ma/#operation/SwitchAUser'sAccount)

### user:read

View your user information

**Associated APIs:**

- [Check a user's PM room](/docs/api/rest/reference/user/methods/#operation/userVanityName)
- [Get user summary](/docs/api/rest/reference/user/methods/#operation/userSummary)
- [List users](/docs/api/rest/reference/user/methods/#operation/users)
- [Get a user presence status](/docs/api/rest/reference/user/methods/#operation/getUserPresenceStatus)
- [List user schedulers](/docs/api/rest/reference/user/methods/#operation/userSchedulers)
- [List a user's collaboration devices](/docs/api/rest/reference/user/methods/#operation/listCollaborationDevices)
- [Get meeting summary templates](/docs/api/rest/reference/user/methods/#operation/Getmeetingsummarytemplates)
- [Get a user](/docs/api/rest/reference/user/methods/#operation/user)
- [Check a user email](/docs/api/rest/reference/user/methods/#operation/userEmail)
- [Get user permissions](/docs/api/rest/reference/user/methods/#operation/userPermission)
- [Get user settings](/docs/api/rest/reference/user/methods/#operation/userSettings)
- [Get collaboration device detail](/docs/api/rest/reference/user/methods/#operation/getCollaborationDevice)
- [Get Meeting Template detail](/docs/api/rest/reference/user/methods/#operation/getUserMeetingTemplates)
- [List user assistants](/docs/api/rest/reference/user/methods/#operation/userAssistants)
- [Get a user's token](/docs/api/rest/reference/user/methods/#operation/userToken)

### user:read:admin

View all user information

**Associated APIs:**

- [Get a user's token](/docs/api/rest/reference/user/methods/#operation/userToken)
- [Get a user presence status](/docs/api/rest/reference/user/methods/#operation/getUserPresenceStatus)
- [List users](/docs/api/rest/reference/user/methods/#operation/users)
- [Get user settings](/docs/api/rest/reference/user/methods/#operation/userSettings)
- [Get collaboration device detail](/docs/api/rest/reference/user/methods/#operation/getCollaborationDevice)
- [Get a user](/docs/api/rest/reference/user/methods/#operation/user)
- [List a user's collaboration devices](/docs/api/rest/reference/user/methods/#operation/listCollaborationDevices)
- [List user assistants](/docs/api/rest/reference/user/methods/#operation/userAssistants)
- [List user schedulers](/docs/api/rest/reference/user/methods/#operation/userSchedulers)
- [Get user summary](/docs/api/rest/reference/user/methods/#operation/userSummary)
- [Get user permissions](/docs/api/rest/reference/user/methods/#operation/userPermission)
- [Get Meeting Template detail](/docs/api/rest/reference/user/methods/#operation/getUserMeetingTemplates)
- [Check a user's PM room](/docs/api/rest/reference/user/methods/#operation/userVanityName)
- [Get meeting summary templates](/docs/api/rest/reference/user/methods/#operation/Getmeetingsummarytemplates)
- [Check a user email](/docs/api/rest/reference/user/methods/#operation/userEmail)

### user:write

View and manage your user information

**Associated APIs:**

- [Update a user's presence status](/docs/api/rest/reference/user/methods/#operation/updatePresenceStatus)
- [List user assistants](/docs/api/rest/reference/user/methods/#operation/userAssistants)
- [Add assistants](/docs/api/rest/reference/user/methods/#operation/userAssistantCreate)
- [Get collaboration device detail](/docs/api/rest/reference/user/methods/#operation/getCollaborationDevice)
- [Delete a user assistant](/docs/api/rest/reference/user/methods/#operation/userAssistantDelete)
- [Get a user](/docs/api/rest/reference/user/methods/#operation/user)
- [Delete user assistants](/docs/api/rest/reference/user/methods/#operation/userAssistantsDelete)
- [Update a user's password](/docs/api/rest/reference/user/methods/#operation/userPassword)
- [Check a user's PM room](/docs/api/rest/reference/user/methods/#operation/userVanityName)
- [Create users](/docs/api/rest/reference/user/methods/#operation/userCreate)
- [Get a user's token](/docs/api/rest/reference/user/methods/#operation/userToken)
- [Bulk update features for users](/docs/api/rest/reference/user/methods/#operation/bulkUpdateFeature)
- [Delete Virtual Background files](/docs/api/rest/reference/user/methods/#operation/delUserVB)
- [Delete user schedulers](/docs/api/rest/reference/user/methods/#operation/userSchedulersDelete)
- [List users](/docs/api/rest/reference/user/methods/#operation/users)
- [Get user summary](/docs/api/rest/reference/user/methods/#operation/userSummary)
- [Update user status](/docs/api/rest/reference/user/methods/#operation/userStatus)
- [List a user's collaboration devices](/docs/api/rest/reference/user/methods/#operation/listCollaborationDevices)
- [Upload a user's profile picture](/docs/api/rest/reference/user/methods/#operation/userPicture)
- [Get user permissions](/docs/api/rest/reference/user/methods/#operation/userPermission)
- [List user schedulers](/docs/api/rest/reference/user/methods/#operation/userSchedulers)
- [Update user settings](/docs/api/rest/reference/user/methods/#operation/userSettingsUpdate)
- [Delete a user's profile picture](/docs/api/rest/reference/user/methods/#operation/userPictureDelete)
- [Check a user email](/docs/api/rest/reference/user/methods/#operation/userEmail)
- [Upload Virtual Background files](/docs/api/rest/reference/user/methods/#operation/uploadVBuser)
- [Delete a user](/docs/api/rest/reference/user/methods/#operation/userDelete)
- [Delete a scheduler](/docs/api/rest/reference/user/methods/#operation/userSchedulerDelete)
- [Get user settings](/docs/api/rest/reference/user/methods/#operation/userSettings)
- [Update a user](/docs/api/rest/reference/user/methods/#operation/userUpdate)
- [Revoke a user's SSO token](/docs/api/rest/reference/user/methods/#operation/userSSOTokenDelete)
- [Update a user's email](/docs/api/rest/reference/user/methods/#operation/userEmailUpdate)

### user:write:admin

View users information and manage users

**Associated APIs:**

- [List user assistants](/docs/api/rest/reference/user/methods/#operation/userAssistants)
- [Update a user's presence status](/docs/api/rest/reference/user/methods/#operation/updatePresenceStatus)
- [Delete a user's profile picture](/docs/api/rest/reference/user/methods/#operation/userPictureDelete)
- [Check a user email](/docs/api/rest/reference/user/methods/#operation/userEmail)
- [Create users](/docs/api/rest/reference/user/methods/#operation/userCreate)
- [Delete Virtual Background files](/docs/api/rest/reference/user/methods/#operation/delUserVB)
- [Get a user's token](/docs/api/rest/reference/user/methods/#operation/userToken)
- [Delete a user](/docs/api/rest/reference/user/methods/#operation/userDelete)
- [Delete a user assistant](/docs/api/rest/reference/user/methods/#operation/userAssistantDelete)
- [Check a user's PM room](/docs/api/rest/reference/user/methods/#operation/userVanityName)
- [Get user settings](/docs/api/rest/reference/user/methods/#operation/userSettings)
- [Delete user schedulers](/docs/api/rest/reference/user/methods/#operation/userSchedulersDelete)
- [Get user summary](/docs/api/rest/reference/user/methods/#operation/userSummary)
- [Update user status](/docs/api/rest/reference/user/methods/#operation/userStatus)
- [Update a user's email](/docs/api/rest/reference/user/methods/#operation/userEmailUpdate)
- [Update a user's password](/docs/api/rest/reference/user/methods/#operation/userPassword)
- [Bulk update features for users](/docs/api/rest/reference/user/methods/#operation/bulkUpdateFeature)
- [Revoke a user's SSO token](/docs/api/rest/reference/user/methods/#operation/userSSOTokenDelete)
- [Upload Virtual Background files](/docs/api/rest/reference/user/methods/#operation/uploadVBuser)
- [Get user permissions](/docs/api/rest/reference/user/methods/#operation/userPermission)
- [Update a user](/docs/api/rest/reference/user/methods/#operation/userUpdate)
- [Get collaboration device detail](/docs/api/rest/reference/user/methods/#operation/getCollaborationDevice)
- [Update user settings](/docs/api/rest/reference/user/methods/#operation/userSettingsUpdate)
- [Delete a scheduler](/docs/api/rest/reference/user/methods/#operation/userSchedulerDelete)
- [Delete user assistants](/docs/api/rest/reference/user/methods/#operation/userAssistantsDelete)
- [Add assistants](/docs/api/rest/reference/user/methods/#operation/userAssistantCreate)
- [List a user's collaboration devices](/docs/api/rest/reference/user/methods/#operation/listCollaborationDevices)
- [Get a user](/docs/api/rest/reference/user/methods/#operation/user)
- [List users](/docs/api/rest/reference/user/methods/#operation/users)
- [List user schedulers](/docs/api/rest/reference/user/methods/#operation/userSchedulers)
- [Upload a user's profile picture](/docs/api/rest/reference/user/methods/#operation/userPicture)

### user_info:read

View user info

**Associated APIs:**

- [Get a user](/docs/api/rest/reference/user/methods/#operation/user)

### user_profile

View your profile information

**Associated APIs:**

- [Get a user's token](/docs/api/rest/reference/user/methods/#operation/userToken)
- [List user schedulers](/docs/api/rest/reference/user/methods/#operation/userSchedulers)
- [Get user permissions](/docs/api/rest/reference/user/methods/#operation/userPermission)
- [Get a user](/docs/api/rest/reference/user/methods/#operation/user)
- [List user assistants](/docs/api/rest/reference/user/methods/#operation/userAssistants)

### user_zak:read

View user’s zak token

**Associated APIs:**

- [Get the user's ZAK](/docs/api/rest/reference/user/methods/#operation/userZak)

## Visitor Management

### visitor_management:read

View visitor management information

**Associated APIs:**

- [Get a list of visitors by location](/docs/api/rest/reference/zoom-rooms/methods/#operation/invitationList)
- [Invitation details by invitationID](/docs/api/rest/reference/zoom-rooms/methods/#operation/getInvitation)

### visitor_management:write

Update visitor management information

**Associated APIs:**

- [Delete an Invitation](/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteInvitation)
- [Update an invitation](/docs/api/rest/reference/zoom-rooms/methods/#operation/updateInvitation)
- [Check in a visitor](/docs/api/rest/reference/zoom-rooms/methods/#operation/checkinVisitor)

### visitor_management:write:admin

Update visitor management information

**Associated APIs:**

- [Send an invitation](/docs/api/rest/reference/zoom-rooms/methods/#operation/createInvitation)

## Webinar

### webinar:master

View and manage sub account's user webinars

**Associated APIs:**

- [Get webinar tracking sources](/docs/api/rest/reference/zoom-api/ma/#operation/getTrackingSources)
- [Delete a webinar survey](/docs/api/rest/reference/zoom-api/ma/#operation/webinarSurveyDelete)
- [List past webinar instances](/docs/api/rest/reference/zoom-api/ma/#operation/pastWebinars)
- [Remove all panelists](/docs/api/rest/reference/zoom-api/ma/#operation/webinarPanelistsDelete)
- [Get a webinar poll](/docs/api/rest/reference/zoom-api/ma/#operation/webinarPollGet)
- [Update a webinar's branding name tag](/docs/api/rest/reference/zoom-api/ma/#operation/updateWebinarBrandingNameTag)
- [Delete a webinar's branding wallpaper](/docs/api/rest/reference/zoom-api/ma/#operation/deleteWebinarBrandingWallpaper)
- [Set webinar's default branding virtual background](/docs/api/rest/reference/zoom-api/ma/#operation/setWebinarBrandingVB)
- [Delete a webinar registrant](/docs/api/rest/reference/zoom-api/ma/#operation/deleteWebinarRegistrant)
- [Get a webinar](/docs/api/rest/reference/zoom-api/ma/#operation/webinar)
- [List webinar templates](/docs/api/rest/reference/zoom-api/ma/#operation/listWebinarTemplates)
- [Update a webinar](/docs/api/rest/reference/zoom-api/ma/#operation/webinarUpdate)
- [Delete a webinar poll](/docs/api/rest/reference/zoom-api/ma/#operation/webinarPollDelete)
- [Get webinar's session branding](/docs/api/rest/reference/zoom-api/ma/#operation/getWebinarBranding)
- [Upload a webinar's branding wallpaper](/docs/api/rest/reference/zoom-api/ma/#operation/uploadWebinarBrandingWallpaper)
- [Delete a webinar](/docs/api/rest/reference/zoom-api/ma/#operation/webinarDelete)
- [Get webinar's token](/docs/api/rest/reference/zoom-api/ma/#operation/webinarToken)
- [Update a webinar survey](/docs/api/rest/reference/zoom-api/ma/#operation/webinarSurveyUpdate)
- [List webinars](/docs/api/rest/reference/zoom-api/ma/#operation/webinars)
- [Add a webinar registrant](/docs/api/rest/reference/zoom-api/ma/#operation/webinarRegistrantCreate)
- [Update registrant's status](/docs/api/rest/reference/zoom-api/ma/#operation/webinarRegistrantStatus)
- [Update a live stream](/docs/api/rest/reference/zoom-api/ma/#operation/webinarLiveStreamUpdate)
- [List a webinar's polls](/docs/api/rest/reference/zoom-api/ma/#operation/webinarPolls)
- [Delete a webinar's branding name tag](/docs/api/rest/reference/zoom-api/ma/#operation/deleteWebinarBrandingNameTag)
- [Get a webinar survey](/docs/api/rest/reference/zoom-api/ma/#operation/webinarSurveyGet)
- [Create a webinar](/docs/api/rest/reference/zoom-api/ma/#operation/webinarCreate)
- [List webinar registrants](/docs/api/rest/reference/zoom-api/ma/#operation/webinarRegistrants)
- [Upload a webinar's branding virtual background](/docs/api/rest/reference/zoom-api/ma/#operation/uploadWebinarBrandingVB)
- [Update registration questions](/docs/api/rest/reference/zoom-api/ma/#operation/webinarRegistrantQuestionUpdate)
- [Perform batch registration](/docs/api/rest/reference/zoom-api/ma/#operation/addBatchWebinarRegistrants)
- [Get a webinar registrant](/docs/api/rest/reference/zoom-api/ma/#operation/webinarRegistrantGet)
- [Add panelists](/docs/api/rest/reference/zoom-api/ma/#operation/webinarPanelistCreate)
- [Remove a panelist](/docs/api/rest/reference/zoom-api/ma/#operation/webinarPanelistDelete)
- [Update a webinar poll](/docs/api/rest/reference/zoom-api/ma/#operation/webinarPollUpdate)
- [Create a webinar template](/docs/api/rest/reference/zoom-api/ma/#operation/webinarTemplateCreate)
- [List registration questions](/docs/api/rest/reference/zoom-api/ma/#operation/webinarRegistrantsQuestionsGet)
- [Create a webinar's branding name tag](/docs/api/rest/reference/zoom-api/ma/#operation/createWebinarBrandingNameTag)
- [Create webinar's invite links](/docs/api/rest/reference/zoom-api/ma/#operation/webinarInviteLinksCreate)
- [Update live stream status](/docs/api/rest/reference/zoom-api/ma/#operation/webinarLiveStreamStatusUpdate)
- [Get webinar absentees](/docs/api/rest/reference/zoom-api/ma/#operation/webinarAbsentees)
- [List panelists](/docs/api/rest/reference/zoom-api/ma/#operation/webinarPanelists)
- [Create a webinar's poll](/docs/api/rest/reference/zoom-api/ma/#operation/webinarPollCreate)
- [Delete a webinar's branding virtual backgrounds](/docs/api/rest/reference/zoom-api/ma/#operation/deleteWebinarBrandingVB)
- [Get live stream details](/docs/api/rest/reference/zoom-api/ma/#operation/getWebinarLiveStreamDetails)
- [Update webinar status](/docs/api/rest/reference/zoom-api/ma/#operation/webinarStatus)

### webinar:read

View your webinars

**Associated APIs:**

- [Get webinar's token](/docs/api/rest/reference/zoom-api/methods/#operation/webinarToken)
- [Get a webinar registrant](/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantGet)
- [List webinars](/docs/api/rest/reference/zoom-api/methods/#operation/webinars)
- [Get a webinar poll](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPollGet)
- [Get a webinar](/docs/api/rest/reference/zoom-api/methods/#operation/webinar)
- [Get webinar's session branding](/docs/api/rest/reference/zoom-api/methods/#operation/getWebinarBranding)
- [Get a webinar survey](/docs/api/rest/reference/zoom-api/methods/#operation/webinarSurveyGet)
- [Get webinar tracking sources](/docs/api/rest/reference/zoom-api/methods/#operation/getTrackingSources)
- [Get live stream details](/docs/api/rest/reference/zoom-api/methods/#operation/getWebinarLiveStreamDetails)
- [List webinar registrants](/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrants)
- [List a webinar's polls](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPolls)
- [List webinar templates](/docs/api/rest/reference/zoom-api/methods/#operation/listWebinarTemplates)
- [List registration questions](/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantsQuestionsGet)
- [List past webinar poll results](/docs/api/rest/reference/zoom-api/methods/#operation/listPastWebinarPollResults)
- [List webinar participants](/docs/api/rest/reference/zoom-api/methods/#operation/listWebinarParticipants)
- [List past webinar instances](/docs/api/rest/reference/zoom-api/methods/#operation/pastWebinars)
- [List panelists](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPanelists)
- [Get webinar absentees](/docs/api/rest/reference/zoom-api/methods/#operation/webinarAbsentees)
- [List Q&As of a past webinar](/docs/api/rest/reference/zoom-api/methods/#operation/listPastWebinarQA)

### webinar:read:admin

View all user Webinars

**Associated APIs:**

- [Get webinar's session branding](/docs/api/rest/reference/zoom-api/methods/#operation/getWebinarBranding)
- [List panelists](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPanelists)
- [List Q&As of a past webinar](/docs/api/rest/reference/zoom-api/methods/#operation/listPastWebinarQA)
- [Get webinar absentees](/docs/api/rest/reference/zoom-api/methods/#operation/webinarAbsentees)
- [List webinar participants](/docs/api/rest/reference/zoom-api/methods/#operation/listWebinarParticipants)
- [List registration questions](/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantsQuestionsGet)
- [List webinar templates](/docs/api/rest/reference/zoom-api/methods/#operation/listWebinarTemplates)
- [List past webinar instances](/docs/api/rest/reference/zoom-api/methods/#operation/pastWebinars)
- [List a webinar's polls](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPolls)
- [Get a webinar survey](/docs/api/rest/reference/zoom-api/methods/#operation/webinarSurveyGet)
- [List webinar registrants](/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrants)
- [Get a webinar poll](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPollGet)
- [Get a webinar registrant](/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantGet)
- [Get a webinar](/docs/api/rest/reference/zoom-api/methods/#operation/webinar)
- [Get webinar tracking sources](/docs/api/rest/reference/zoom-api/methods/#operation/getTrackingSources)
- [List webinars](/docs/api/rest/reference/zoom-api/methods/#operation/webinars)
- [List past webinar poll results](/docs/api/rest/reference/zoom-api/methods/#operation/listPastWebinarPollResults)
- [Get live stream details](/docs/api/rest/reference/zoom-api/methods/#operation/getWebinarLiveStreamDetails)
- [Get webinar's token](/docs/api/rest/reference/zoom-api/methods/#operation/webinarToken)

### webinar:write

View and manage your webinars

**Associated APIs:**

- [Delete a webinar's branding wallpaper](/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarBrandingWallpaper)
- [Update a webinar's branding name tag](/docs/api/rest/reference/zoom-api/methods/#operation/updateWebinarBrandingNameTag)
- [Set webinar's default branding virtual background](/docs/api/rest/reference/zoom-api/methods/#operation/setWebinarBrandingVB)
- [Update a webinar poll](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPollUpdate)
- [Create a webinar's branding name tag](/docs/api/rest/reference/zoom-api/methods/#operation/createWebinarBrandingNameTag)
- [Add a webinar registrant](/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantCreate)
- [Upload a webinar's branding virtual background](/docs/api/rest/reference/zoom-api/methods/#operation/uploadWebinarBrandingVB)
- [Remove all panelists](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPanelistsDelete)
- [Delete a webinar's branding name tag](/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarBrandingNameTag)
- [Create webinar's invite links](/docs/api/rest/reference/zoom-api/methods/#operation/webinarInviteLinksCreate)
- [Update a webinar](/docs/api/rest/reference/zoom-api/methods/#operation/webinarUpdate)
- [Delete a webinar poll](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPollDelete)
- [Delete a webinar survey](/docs/api/rest/reference/zoom-api/methods/#operation/webinarSurveyDelete)
- [Add panelists](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPanelistCreate)
- [Update registration questions](/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantQuestionUpdate)
- [Delete a webinar](/docs/api/rest/reference/zoom-api/methods/#operation/webinarDelete)
- [Update a webinar survey](/docs/api/rest/reference/zoom-api/methods/#operation/webinarSurveyUpdate)
- [Update a live stream](/docs/api/rest/reference/zoom-api/methods/#operation/webinarLiveStreamUpdate)
- [Remove a panelist](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPanelistDelete)
- [Create a webinar template](/docs/api/rest/reference/zoom-api/methods/#operation/webinarTemplateCreate)
- [Create a webinar's poll](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPollCreate)
- [Create a webinar](/docs/api/rest/reference/zoom-api/methods/#operation/webinarCreate)
- [Update registrant's status](/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantStatus)
- [Upload a webinar's branding wallpaper](/docs/api/rest/reference/zoom-api/methods/#operation/uploadWebinarBrandingWallpaper)
- [Update webinar status](/docs/api/rest/reference/zoom-api/methods/#operation/webinarStatus)
- [Delete a webinar's branding virtual backgrounds](/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarBrandingVB)
- [Delete a live webinar message](/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarChatMessageById)
- [Delete a webinar registrant](/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarRegistrant)
- [Update live stream status](/docs/api/rest/reference/zoom-api/methods/#operation/webinarLiveStreamStatusUpdate)
- [Perform batch registration](/docs/api/rest/reference/zoom-api/methods/#operation/addBatchWebinarRegistrants)

### webinar:write:admin

View and manage all user Webinars

**Associated APIs:**

- [Remove all panelists](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPanelistsDelete)
- [Delete a webinar registrant](/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarRegistrant)
- [Delete a webinar poll](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPollDelete)
- [Delete a webinar's branding wallpaper](/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarBrandingWallpaper)
- [Set webinar's default branding virtual background](/docs/api/rest/reference/zoom-api/methods/#operation/setWebinarBrandingVB)
- [Update live stream status](/docs/api/rest/reference/zoom-api/methods/#operation/webinarLiveStreamStatusUpdate)
- [Delete a webinar survey](/docs/api/rest/reference/zoom-api/methods/#operation/webinarSurveyDelete)
- [Update a webinar](/docs/api/rest/reference/zoom-api/methods/#operation/webinarUpdate)
- [Delete a webinar's branding virtual backgrounds](/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarBrandingVB)
- [Create a webinar's poll](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPollCreate)
- [Update webinar status](/docs/api/rest/reference/zoom-api/methods/#operation/webinarStatus)
- [Update registrant's status](/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantStatus)
- [Upload a webinar's branding virtual background](/docs/api/rest/reference/zoom-api/methods/#operation/uploadWebinarBrandingVB)
- [Delete a webinar's branding name tag](/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarBrandingNameTag)
- [Create a webinar](/docs/api/rest/reference/zoom-api/methods/#operation/webinarCreate)
- [Create a webinar's branding name tag](/docs/api/rest/reference/zoom-api/methods/#operation/createWebinarBrandingNameTag)
- [Delete a live webinar message](/docs/api/rest/reference/zoom-api/methods/#operation/deleteWebinarChatMessageById)
- [Create webinar's invite links](/docs/api/rest/reference/zoom-api/methods/#operation/webinarInviteLinksCreate)
- [Update registration questions](/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantQuestionUpdate)
- [Perform batch registration](/docs/api/rest/reference/zoom-api/methods/#operation/addBatchWebinarRegistrants)
- [Add panelists](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPanelistCreate)
- [Update a webinar poll](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPollUpdate)
- [Remove a panelist](/docs/api/rest/reference/zoom-api/methods/#operation/webinarPanelistDelete)
- [Delete a webinar](/docs/api/rest/reference/zoom-api/methods/#operation/webinarDelete)
- [Update a webinar survey](/docs/api/rest/reference/zoom-api/methods/#operation/webinarSurveyUpdate)
- [Upload a webinar's branding wallpaper](/docs/api/rest/reference/zoom-api/methods/#operation/uploadWebinarBrandingWallpaper)
- [Create a webinar template](/docs/api/rest/reference/zoom-api/methods/#operation/webinarTemplateCreate)
- [Add a webinar registrant](/docs/api/rest/reference/zoom-api/methods/#operation/webinarRegistrantCreate)
- [Update a webinar's branding name tag](/docs/api/rest/reference/zoom-api/methods/#operation/updateWebinarBrandingNameTag)
- [Update a live stream](/docs/api/rest/reference/zoom-api/methods/#operation/webinarLiveStreamUpdate)

### webinar:write:admin:sip_dialing

Get CRC dial string with passcode

**Associated APIs:**

- [Get a webinar SIP URI with passcode](/docs/api/rest/reference/zoom-api/methods/#operation/getWebinarSipDialingWithPasscode)

### webinar:write:sip_dialing

Get CRC dial string with passcode

**Associated APIs:**

- [Get a webinar SIP URI with passcode](/docs/api/rest/reference/zoom-api/methods/#operation/getWebinarSipDialingWithPasscode)

### webinar_token:read:admin:live_streaming

View live streaming webinar token information

**Associated APIs:**

- [Get a webinar's join token for live streaming](/docs/api/rest/reference/zoom-api/methods/#operation/webinarLiveStreamingJoinToken)

### webinar_token:read:admin:local_archiving

View local archiving webinar token information

**Associated APIs:**

- [Get a webinar's archive token for local archiving](/docs/api/rest/reference/zoom-api/methods/#operation/webinarLocalArchivingArchiveToken)

### webinar_token:read:admin:local_recording

This scope allows an app to view an account's users' local recording webinar token information

**Associated APIs:**

- [Get a webinar's join token for local recording](/docs/api/rest/reference/zoom-api/methods/#operation/webinarLocalRecordingJoinToken)

### webinar_token:read:live_streaming

View live streaming webinar token information

**Associated APIs:**

- [Get a webinar's join token for live streaming](/docs/api/rest/reference/zoom-api/methods/#operation/webinarLiveStreamingJoinToken)

### webinar_token:read:local_recording

This scope allows an app to view a user's local recording webinar token information

**Associated APIs:**

- [Get a webinar's join token for local recording](/docs/api/rest/reference/zoom-api/methods/#operation/webinarLocalRecordingJoinToken)

## Whiteboard

### whiteboard:read

Get my whiteboard(s)

**Associated APIs:**

- [List all whiteboards](/docs/api/rest/reference/Whiteboard/methods/#operation/ListWhiteboards)
- [Get a whiteboard](/docs/api/rest/reference/Whiteboard/methods/#operation/GetAWhiteboard)

### whiteboard:read:admin

Get account’s whiteboard(s)

**Associated APIs:**

- [List all whiteboards](/docs/api/rest/reference/Whiteboard/methods/#operation/ListWhiteboards)
- [Get a whiteboard](/docs/api/rest/reference/Whiteboard/methods/#operation/GetAWhiteboard)

### whiteboard:write

Update or trash my whiteboard

**Associated APIs:**

- [Delete a whiteboard](/docs/api/rest/reference/Whiteboard/methods/#operation/DeleteAWhiteboard)
- [Create a new whiteboard](/docs/api/rest/reference/Whiteboard/methods/#operation/newWhiteboardCreate)

### whiteboard:write:admin

Update or trash my whiteboard

**Associated APIs:**

- [Update whiteboard basic information](/docs/api/rest/reference/Whiteboard/methods/#operation/UpdateAWhiteboardMetadata)
- [Delete a whiteboard](/docs/api/rest/reference/Whiteboard/methods/#operation/DeleteAWhiteboard)

### whiteboard_collaborator:read:admin

View account's whiteboard collaborator information

**Associated APIs:**

- [Get collaborators of a whiteboard](/docs/api/rest/reference/Whiteboard/methods/#operation/GetAWhiteboardCollaborator)

### whiteboard_collaborator:write:admin

View and manage account's whiteboard collaborator information

**Associated APIs:**

- [Update whiteboard collaborators](/docs/api/rest/reference/Whiteboard/methods/#operation/UpdateAWhiteboardCollaborator)
- [Share a whiteboard to new users or team chat channels.](/docs/api/rest/reference/Whiteboard/methods/#operation/AddAWhiteboardCollaborator)
- [Remove the collaborator from a whiteboard](/docs/api/rest/reference/Whiteboard/methods/#operation/DeleteAWhiteboardCollaborator)

### whiteboard_content:read

View and export whiteboard content

**Associated APIs:**

- [Download Whiteboards activity file](/docs/api/rest/reference/Whiteboard/methods/#operation/Downloadwhiteboardsactivityfile)
- [Get whiteboard export generation status](/docs/api/rest/reference/Whiteboard/methods/#operation/Getwhiteboardexportdatagenerationstatus)
- [List whiteboards sessions](/docs/api/rest/reference/Whiteboard/methods/#operation/Createwhiteboardsarchivefiles)
- [Download whiteboard export](/docs/api/rest/reference/Whiteboard/methods/#operation/Downloadwhiteboardexport)
- [List whiteboard sessions activities](/docs/api/rest/reference/Whiteboard/methods/#operation/Listwhiteboardsessionsarchivedfiles)

### whiteboard_content:read:admin

View and export account’s whiteboard(s) content

**Associated APIs:**

- [List whiteboards sessions](/docs/api/rest/reference/Whiteboard/methods/#operation/Createwhiteboardsarchivefiles)
- [Download Whiteboards activity file](/docs/api/rest/reference/Whiteboard/methods/#operation/Downloadwhiteboardsactivityfile)
- [Download whiteboard export](/docs/api/rest/reference/Whiteboard/methods/#operation/Downloadwhiteboardexport)
- [List whiteboard sessions activities](/docs/api/rest/reference/Whiteboard/methods/#operation/Listwhiteboardsessionsarchivedfiles)
- [Get whiteboard export generation status](/docs/api/rest/reference/Whiteboard/methods/#operation/Getwhiteboardexportdatagenerationstatus)

### whiteboard_export:write

Create my whiteboard export data

**Associated APIs:**

- [Create whiteboard export](/docs/api/rest/reference/Whiteboard/methods/#operation/Createwhiteboardsexport)

### whiteboard_export:write:admin

Create account's whiteboard export data

**Associated APIs:**

- [Create whiteboard export](/docs/api/rest/reference/Whiteboard/methods/#operation/Createwhiteboardsexport)

### whiteboard_file:read

View whiteboard file information

**Associated APIs:**

- [Download Imported Whiteboard File](/docs/api/rest/reference/Whiteboard/methods/#operation/Downloadembeddedwhiteboardfile)

### whiteboard_file:read:admin

View whiteboard file information

**Associated APIs:**

- [Download Imported Whiteboard File](/docs/api/rest/reference/Whiteboard/methods/#operation/Downloadembeddedwhiteboardfile)

### whiteboard_file:write

View and manage whiteboard file informanation

**Associated APIs:**

- [Upload file for whiteboard import](/docs/api/rest/reference/Whiteboard/methods/#operation/Uploadfileforwhiteboardimport)

### whiteboard_file:write:admin

View and manage account's whiteboard file information

**Associated APIs:**

- [Upload file for whiteboard import](/docs/api/rest/reference/Whiteboard/methods/#operation/Uploadfileforwhiteboardimport)

### whiteboard_import:read

View user's whiteboard import information

**Associated APIs:**

- [Get whiteboard import status](/docs/api/rest/reference/Whiteboard/methods/#operation/GetWhiteboardimportstatus)

### whiteboard_import:read:admin

View account's whiteboard import information

**Associated APIs:**

- [Get whiteboard import status](/docs/api/rest/reference/Whiteboard/methods/#operation/GetWhiteboardimportstatus)

### whiteboard_import:write

View and manage user's whiteboard import information

**Associated APIs:**

- [Create a new whiteboard by import](/docs/api/rest/reference/Whiteboard/methods/#operation/CreateWhiteboardImport)

### whiteboard_import:write:admin

view and manage account's whiteboard import information

**Associated APIs:**

- [Create a new whiteboard by import](/docs/api/rest/reference/Whiteboard/methods/#operation/CreateWhiteboardImport)

### whiteboard_project:read

View user's project information

**Associated APIs:**

- [Get a project](/docs/api/rest/reference/Whiteboard/methods/#operation/Getaproject)
- [List all projects](/docs/api/rest/reference/Whiteboard/methods/#operation/Listallprojects)

### whiteboard_project:read:admin

View account's project information

**Associated APIs:**

- [List all projects](/docs/api/rest/reference/Whiteboard/methods/#operation/Listallprojects)
- [Get a project](/docs/api/rest/reference/Whiteboard/methods/#operation/Getaproject)

### whiteboard_project:write

View and manage user's project information

**Associated APIs:**

- [Update project basic information](/docs/api/rest/reference/Whiteboard/methods/#operation/Updateproject)
- [Move whiteboards to a project](/docs/api/rest/reference/Whiteboard/methods/#operation/Movewhiteboardstoproject)
- [Create a new project](/docs/api/rest/reference/Whiteboard/methods/#operation/Createproject)
- [Remove whiteboards from a project](/docs/api/rest/reference/Whiteboard/methods/#operation/Removewhiteboardsfromaproject)
- [Delete a project](/docs/api/rest/reference/Whiteboard/methods/#operation/Deleteproject)

### whiteboard_project:write:admin

View and manage account's project information

**Associated APIs:**

- [Update project basic information](/docs/api/rest/reference/Whiteboard/methods/#operation/Updateproject)
- [Remove whiteboards from a project](/docs/api/rest/reference/Whiteboard/methods/#operation/Removewhiteboardsfromaproject)
- [Delete a project](/docs/api/rest/reference/Whiteboard/methods/#operation/Deleteproject)
- [Create a new project](/docs/api/rest/reference/Whiteboard/methods/#operation/Createproject)
- [Move whiteboards to a project](/docs/api/rest/reference/Whiteboard/methods/#operation/Movewhiteboardstoproject)

### whiteboard_project_collaborator:read

View user's project collaborator information

**Associated APIs:**

- [Get collaborators of a project](/docs/api/rest/reference/Whiteboard/methods/#operation/Getcollaboratorsofaproject)

### whiteboard_project_collaborator:read:admin

View account's project collaborator information

**Associated APIs:**

- [Get collaborators of a project](/docs/api/rest/reference/Whiteboard/methods/#operation/Getcollaboratorsofaproject)

### whiteboard_project_collaborator:write

View and update user's project collaborator information

**Associated APIs:**

- [Share a project to new users](/docs/api/rest/reference/Whiteboard/methods/#operation/Shareaprojecttonewusers)
- [Update project collaborators](/docs/api/rest/reference/Whiteboard/methods/#operation/Updateprojectcollaborators)
- [Remove the collaborator from a project](/docs/api/rest/reference/Whiteboard/methods/#operation/Removethecollaboratorfromaproject)

### whiteboard_project_collaborator:write:admin

View and update account's project collaborator information

**Associated APIs:**

- [Share a project to new users](/docs/api/rest/reference/Whiteboard/methods/#operation/Shareaprojecttonewusers)
- [Remove the collaborator from a project](/docs/api/rest/reference/Whiteboard/methods/#operation/Removethecollaboratorfromaproject)
- [Update project collaborators](/docs/api/rest/reference/Whiteboard/methods/#operation/Updateprojectcollaborators)

### whiteboard_share_setting:write

View and manage your whiteboard sharing settings

**Associated APIs:**

- [Update whiteboard share setting](/docs/api/rest/reference/Whiteboard/methods/#operation/UpdateAWhiteboardShareSetting)

### whiteboard_share_setting:write:admin

View and manage account's whiteboard sharing settings

**Associated APIs:**

- [Update whiteboard share setting](/docs/api/rest/reference/Whiteboard/methods/#operation/UpdateAWhiteboardShareSetting)

## Workspace

### workspace:read

View workspace reservation information

**Associated APIs:**

- [Get a workspace location floor map](/docs/api/rest/reference/zoom-rooms/methods/#operation/Getlocationfloormap)
- [Get a location's hot desk usage](/docs/api/rest/reference/zoom-rooms/methods/#operation/getHotDeskUsage)
- [Get a workspace reservation by reservationId](/docs/api/rest/reference/zoom-rooms/methods/#operation/GETGetaworkspacereservationbyreservationID)
- [List workspace additional information with time range](/docs/api/rest/reference/zoom-rooms/methods/#operation/Getaworkspaceadditionalenhancements)
- [Get a desk assignment](/docs/api/rest/reference/zoom-rooms/methods/#operation/Getadeskassignment)
- [Get a workspace's reservations](/docs/api/rest/reference/zoom-rooms/methods/#operation/listReservations)
- [List workspaces](/docs/api/rest/reference/zoom-rooms/methods/#operation/listWorkspaces)

### workspace:read:admin

View workspace reservation information for the account

**Associated APIs:**

- [Get a user's workspace's reservations](/docs/api/rest/reference/zoom-rooms/methods/#operation/userListReservations)
- [List workspaces](/docs/api/rest/reference/zoom-rooms/methods/#operation/listWorkspaces)
- [Get Workspace Calendar Free/Busy Event](/docs/api/rest/reference/zoom-rooms/methods/#operation/GetWorkspaceCalendarFree/BusyEvent)
- [Get a workspace](/docs/api/rest/reference/zoom-rooms/methods/#operation/getWorkspace)
- [Get a workspace QR code](/docs/api/rest/reference/zoom-rooms/methods/#operation/getWorkspaceQRCode)
- [Get a workspace asset](/docs/api/rest/reference/zoom-rooms/methods/#operation/get_workspace_asset)
- [Get a workspace reservation by reservationId](/docs/api/rest/reference/zoom-rooms/methods/#operation/GETGetaworkspacereservationbyreservationID)
- [Get a desk assignment](/docs/api/rest/reference/zoom-rooms/methods/#operation/Getadeskassignment)
- [List workspace additional information with time range](/docs/api/rest/reference/zoom-rooms/methods/#operation/Getaworkspaceadditionalenhancements)
- [List released workspaces by timeout](/docs/api/rest/reference/zoom-rooms/methods/#operation/getWorksapceReservationReleaseInof)
- [Get a workspace's reservations](/docs/api/rest/reference/zoom-rooms/methods/#operation/listReservations)
- [Get all workspace assets](/docs/api/rest/reference/zoom-rooms/methods/#operation/Getallworkspaceassets)
- [Get a location's hot desk usage](/docs/api/rest/reference/zoom-rooms/methods/#operation/getHotDeskUsage)
- [List workspace reservation questionnaires](/docs/api/rest/reference/zoom-rooms/methods/#operation/Listworkspacereservationquestionnaires)

### workspace:write

Edit workspace reservation information

**Associated APIs:**

- [Update workspace settings](/docs/api/rest/reference/zoom-rooms/methods/#operation/updateWorkspaceSettings)
- [Delete a reservation](/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteReservation)
- [Update a reservation](/docs/api/rest/reference/zoom-rooms/methods/#operation/updateReservation)
- [Create a reservation](/docs/api/rest/reference/zoom-rooms/methods/#operation/createReservation)

### workspace:write:admin

Edit workspace reservation information for the account

**Associated APIs:**

- [Delete Workspace floor map](/docs/api/rest/reference/zoom-rooms/methods/#operation/DeleteWorkspaceFloorMap)
- [Update a workspace](/docs/api/rest/reference/zoom-rooms/methods/#operation/updateWorkspace)
- [Update a reservation](/docs/api/rest/reference/zoom-rooms/methods/#operation/updateReservation)
- [Create a workspace asset](/docs/api/rest/reference/zoom-rooms/methods/#operation/AddaWorkspaceasset)
- [Delete a workspace asset](/docs/api/rest/reference/zoom-rooms/methods/#operation/DeleteaWorkspaceasset)
- [Delete a reservation](/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteReservation)
- [Set Workspace Calendar Free/Busy Event](/docs/api/rest/reference/zoom-rooms/methods/#operation/SetCalendarFree/BusyEvent)
- [Create a workspace](/docs/api/rest/reference/zoom-rooms/methods/#operation/createWorkspace)
- [Add or Update a Workspace floor map](/docs/api/rest/reference/zoom-rooms/methods/#operation/AddOrUpdateAWorkspaceFloorMap)
- [Edit a workspace asset](/docs/api/rest/reference/zoom-rooms/methods/#operation/PatchWorkspaceasset)
- [Delete a workspace](/docs/api/rest/reference/zoom-rooms/methods/#operation/deleteWorkspace)
- [Delete a desk assignment](/docs/api/rest/reference/zoom-rooms/methods/#operation/Deleteadeskassignment)
- [Create a reservation](/docs/api/rest/reference/zoom-rooms/methods/#operation/createReservation)
- [Check in/out of a reservation](/docs/api/rest/reference/zoom-rooms/methods/#operation/reservationEvent)
- [Update workspace settings](/docs/api/rest/reference/zoom-rooms/methods/#operation/updateWorkspaceSettings)
- [Set a desk assignment](/docs/api/rest/reference/zoom-rooms/methods/#operation/setADeskAssignment)

## Zoom AIC

### aic_archive:read:admin

View all user's AIC archive files

## Zoom Account

### data_request:read:admin

Allows viewing and downloading data request information

**Associated APIs:**

- [Get download link for data access request file](/docs/api/rest/reference/account/methods/#operation/DownloadfilesfromDataRequest)
- [List data request history](/docs/api/rest/reference/account/methods/#operation/GetDataRequestsHistory)
- [List downloadable files for export data request](/docs/api/rest/reference/account/methods/#operation/GetDownloadableFilesforDataRequest)

### data_request:write:admin

Allows creation and modification of data requests

**Associated APIs:**

- [Create data (export/deletion) request](/docs/api/rest/reference/account/methods/#operation/CreateDataAccessRequest)
- [List downloadable files for export data request](/docs/api/rest/reference/account/methods/#operation/GetDownloadableFilesforDataRequest)
- [Get download link for data access request file](/docs/api/rest/reference/account/methods/#operation/DownloadfilesfromDataRequest)
- [List data request history](/docs/api/rest/reference/account/methods/#operation/GetDataRequestsHistory)
- [Cancel data deletion request](/docs/api/rest/reference/account/methods/#operation/CancelDataRequest)

## Zoom Auto Dialer

### dialer:read:admin

View Dialer

### dialer:write:admin

Manage Dialer

## Zoom Clips

### clips:read:master

view your subAccount clips info

**Associated APIs:**

- [List all clips](/docs/api/rest/reference/clips/ma/#operation/GetUserClips)

## Zoom Docs

### docs:read

Get basic info of the file

**Associated APIs:**

- [Get metadata of a file](/docs/api/rest/reference/Docs/methods/#operation/QueryFileMetadata)
- [List all children of a file](/docs/api/rest/reference/Docs/methods/#operation/ListAllChildren)

### docs:write

Edit basic info of a file

**Associated APIs:**

- [Create a new file](/docs/api/rest/reference/Docs/methods/#operation/CreateDoc)
- [Modify metadata of a file](/docs/api/rest/reference/Docs/methods/#operation/ModifyMetadata)

## Zoom Events

### zoom_events_access_links:read

View event's Access Link

**Associated APIs:**

- [Get event access link](/docs/api/rest/reference/event/methods/#operation/GetEventAccessLink)
- [List event access links](/docs/api/rest/reference/event/methods/#operation/getEventAccessLinks)

### zoom_events_access_links:read:admin

View event's Access Link

**Associated APIs:**

- [Get event access link](/docs/api/rest/reference/event/methods/#operation/GetEventAccessLink)
- [List event access links](/docs/api/rest/reference/event/methods/#operation/getEventAccessLinks)

### zoom_events_access_links:write

View and Manage Zoom Event's access links

**Associated APIs:**

- [Create event access link](/docs/api/rest/reference/event/methods/#operation/createEventAccessLink)
- [Update event access](/docs/api/rest/reference/event/methods/#operation/updateEventAccess)
- [Delete event access link](/docs/api/rest/reference/event/methods/#operation/deleteEventAccessLink)

### zoom_events_access_links:write:admin

View and Manage Zoom Event's access links

**Associated APIs:**

- [Create event access link](/docs/api/rest/reference/event/methods/#operation/createEventAccessLink)
- [Update event access](/docs/api/rest/reference/event/methods/#operation/updateEventAccess)
- [Delete event access link](/docs/api/rest/reference/event/methods/#operation/deleteEventAccessLink)

### zoom_events_attendee_actions:read

View attendee actions performed by host for an event/session

**Associated APIs:**

- [List session attendee actions](/docs/api/rest/reference/event/methods/#operation/ListSessionAttendeeActions)
- [List event attendee actions](/docs/api/rest/reference/event/methods/#operation/ListEventAttendeeActions)

### zoom_events_attendee_actions:read:admin

View attendee actions performed by host for an event/session

**Associated APIs:**

- [List event attendee actions](/docs/api/rest/reference/event/methods/#operation/ListEventAttendeeActions)
- [List session attendee actions](/docs/api/rest/reference/event/methods/#operation/ListSessionAttendeeActions)

### zoom_events_attendee_actions:write

View and manage attendee actions performed by host for an event/session

**Associated APIs:**

- [Update event attendee actions](/docs/api/rest/reference/event/methods/#operation/UpdateEventAttendeeActions)
- [Update session attendee actions](/docs/api/rest/reference/event/methods/#operation/UpdateSessionAttendeeActions)

### zoom_events_attendee_actions:write:admin

View and manage attendee actions performed by host for an event/session

**Associated APIs:**

- [Update session attendee actions](/docs/api/rest/reference/event/methods/#operation/UpdateSessionAttendeeActions)
- [Update event attendee actions](/docs/api/rest/reference/event/methods/#operation/UpdateEventAttendeeActions)

### zoom_events_basic:read

View your Zoom events

**Associated APIs:**

- [List events](/docs/api/rest/reference/event/methods/#operation/getEvents)
- [Get an event](/docs/api/rest/reference/event/methods/#operation/getEventInfo)

### zoom_events_basic:read:admin

View all events information

**Associated APIs:**

- [Get an event](/docs/api/rest/reference/event/methods/#operation/getEventInfo)
- [List events](/docs/api/rest/reference/event/methods/#operation/getEvents)

### zoom_events_basic:write

Manage your Zoom events

**Associated APIs:**

- [Delete an event](/docs/api/rest/reference/event/methods/#operation/deleteEvent)
- [Event actions](/docs/api/rest/reference/event/methods/#operation/EventActions)
- [Update an event](/docs/api/rest/reference/event/methods/#operation/updateEvent)
- [Create an event](/docs/api/rest/reference/event/methods/#operation/createEvent)

### zoom_events_basic:write:admin

View and manage events information

**Associated APIs:**

- [Update an event](/docs/api/rest/reference/event/methods/#operation/updateEvent)
- [Create an event](/docs/api/rest/reference/event/methods/#operation/createEvent)
- [Event actions](/docs/api/rest/reference/event/methods/#operation/EventActions)
- [Delete an event](/docs/api/rest/reference/event/methods/#operation/deleteEvent)

### zoom_events_coeditor:write

View and manage coeditor information

**Associated APIs:**

- [Add or remove event co-editors](/docs/api/rest/reference/event/methods/#operation/coeditoractions)

### zoom_events_coeditor:write:admin

View and manage coeditor information

**Associated APIs:**

- [Add or remove event co-editors](/docs/api/rest/reference/event/methods/#operation/coeditoractions)

### zoom_events_coeditors:read

View Zoom event coeditors information

**Associated APIs:**

- [List coeditors](/docs/api/rest/reference/event/methods/#operation/getCoEditors)

### zoom_events_coeditors:read:admin

View Zoom events coeditor information

**Associated APIs:**

- [List coeditors](/docs/api/rest/reference/event/methods/#operation/getCoEditors)

### zoom_events_email:read

View emails for an event

**Associated APIs:**

- [List event email types](/docs/api/rest/reference/event/methods/#operation/listEmailTypes)
- [List event emails sent status](/docs/api/rest/reference/event/methods/#operation/listEmailSentStatuses)

### zoom_events_email:read:admin

View emails for an event

**Associated APIs:**

- [List event email types](/docs/api/rest/reference/event/methods/#operation/listEmailTypes)
- [List event emails sent status](/docs/api/rest/reference/event/methods/#operation/listEmailSentStatuses)

### zoom_events_exhibitors:read

View exhibitor information for an event

**Associated APIs:**

- [Get an exhibitor](/docs/api/rest/reference/event/methods/#operation/getExhibitorInfo)
- [List sponsor tiers](/docs/api/rest/reference/event/methods/#operation/ListSponsorTiers)
- [List exhibitors](/docs/api/rest/reference/event/methods/#operation/getExhibitors)

### zoom_events_exhibitors:read:admin

View exhibitor information for an event

**Associated APIs:**

- [Get an exhibitor](/docs/api/rest/reference/event/methods/#operation/getExhibitorInfo)
- [List sponsor tiers](/docs/api/rest/reference/event/methods/#operation/ListSponsorTiers)
- [List exhibitors](/docs/api/rest/reference/event/methods/#operation/getExhibitors)

### zoom_events_exhibitors:write

View and manage exhibitor information for an event

**Associated APIs:**

- [Create an exhibitor](/docs/api/rest/reference/event/methods/#operation/createExhibitor)
- [Delete an exhibitor](/docs/api/rest/reference/event/methods/#operation/deleteExhibitor)
- [Update exhibitor for an event](/docs/api/rest/reference/event/methods/#operation/updateExhibitor)

### zoom_events_exhibitors:write:admin

View and manage exhibitor information for an event

**Associated APIs:**

- [Create an exhibitor](/docs/api/rest/reference/event/methods/#operation/createExhibitor)
- [Update exhibitor for an event](/docs/api/rest/reference/event/methods/#operation/updateExhibitor)
- [Delete an exhibitor](/docs/api/rest/reference/event/methods/#operation/deleteExhibitor)

### zoom_events_file:write

zoom events file upload

**Associated APIs:**

- [Upload events file](/docs/api/rest/reference/event/methods/#operation/uploadEventFile)
- [Upload events multipart files](/docs/api/rest/reference/event/methods/#operation/uploadMultipartEventFile)
- [Initiate and complete the multipart file upload](/docs/api/rest/reference/event/methods/#operation/initiateAndCompleteAEventMultipartUpload.)

### zoom_events_file:write:admin

zoom events file upload account level

**Associated APIs:**

- [Upload events file](/docs/api/rest/reference/event/methods/#operation/uploadEventFile)
- [Upload events multipart files](/docs/api/rest/reference/event/methods/#operation/uploadMultipartEventFile)
- [Initiate and complete the multipart file upload](/docs/api/rest/reference/event/methods/#operation/initiateAndCompleteAEventMultipartUpload.)

### zoom_events_hub:write

Update Zoom Events hub configuration

**Associated APIs:**

- [Creates a new hub host](/docs/api/rest/reference/event/methods/#operation/createHubHost)
- [Remove hub host](/docs/api/rest/reference/event/methods/#operation/deleteHubHost)

### zoom_events_hub:write:admin

Update Zoom Events hub information

**Associated APIs:**

- [Remove hub host](/docs/api/rest/reference/event/methods/#operation/deleteHubHost)
- [Creates a new hub host](/docs/api/rest/reference/event/methods/#operation/createHubHost)

### zoom_events_hubs:read

View all hubs information

**Associated APIs:**

- [List hubs](/docs/api/rest/reference/event/methods/#operation/getHubList)
- [List hub Hosts](/docs/api/rest/reference/event/methods/#operation/gethubhostList)
- [List hub videos](/docs/api/rest/reference/event/methods/#operation/ListHubVideos)

### zoom_events_hubs:read:admin

View all hubs information

**Associated APIs:**

- [List hubs](/docs/api/rest/reference/event/methods/#operation/getHubList)
- [List hub videos](/docs/api/rest/reference/event/methods/#operation/ListHubVideos)
- [List hub Hosts](/docs/api/rest/reference/event/methods/#operation/gethubhostList)

### zoom_events_registrants:read

View event registrants information

**Associated APIs:**

- [List session attendees](/docs/api/rest/reference/event/methods/#operation/getSessionAttendeeList)
- [List registrants](/docs/api/rest/reference/event/methods/#operation/getRegistrants)

### zoom_events_registrants:read:admin

View event registrants information

**Associated APIs:**

- [List registrants](/docs/api/rest/reference/event/methods/#operation/getRegistrants)
- [List session attendees](/docs/api/rest/reference/event/methods/#operation/getSessionAttendeeList)

### zoom_events_reports:read

View Zoom events report

**Associated APIs:**

- [Get session attendance report](/docs/api/rest/reference/event/methods/#operation/SessionAttendanceReport)
- [Get custom report](/docs/api/rest/reference/event/methods/#operation/getCustomEventReport)
- [Get chat transcripts report](/docs/api/rest/reference/event/methods/#operation/ChatTranscriptsReport)
- [Get event survey report](/docs/api/rest/reference/event/methods/#operation/EventSurveyReportApi)
- [Get event attendance (Live or Lobby) report](/docs/api/rest/reference/event/methods/#operation/EventAttendanceReport)
- [Get event registrations report](/docs/api/rest/reference/event/methods/#operation/EventRegistrationsReport)

### zoom_events_reports:read:admin

View Zoom events reports

**Associated APIs:**

- [Get event registrations report](/docs/api/rest/reference/event/methods/#operation/EventRegistrationsReport)
- [Get chat transcripts report](/docs/api/rest/reference/event/methods/#operation/ChatTranscriptsReport)
- [Get event survey report](/docs/api/rest/reference/event/methods/#operation/EventSurveyReportApi)
- [Get custom report](/docs/api/rest/reference/event/methods/#operation/getCustomEventReport)
- [Get event attendance (Live or Lobby) report](/docs/api/rest/reference/event/methods/#operation/EventAttendanceReport)
- [Get session attendance report](/docs/api/rest/reference/event/methods/#operation/SessionAttendanceReport)

### zoom_events_sessions:read

View event session information

**Associated APIs:**

- [List session reservations](/docs/api/rest/reference/event/methods/#operation/ListSessionReservations)
- [Get ticket session join token by Event ID and Session ID](/docs/api/rest/reference/event/methods/#operation/getSessionJoinToken)
- [List session interpreters](/docs/api/rest/reference/event/methods/#operation/getSessionInterpreterList)
- [Get the session information](/docs/api/rest/reference/event/methods/#operation/getEventSessionInfo)
- [List sessions](/docs/api/rest/reference/event/methods/#operation/getEventSessionList)
- [List session polls](/docs/api/rest/reference/event/methods/#operation/getSessionPolls)
- [Get session livestream configuration](/docs/api/rest/reference/event/methods/#operation/getSessionLivestreamConfiguration)

### zoom_events_sessions:read:admin

View event session information

**Associated APIs:**

- [Get session livestream configuration](/docs/api/rest/reference/event/methods/#operation/getSessionLivestreamConfiguration)
- [Get ticket session join token by Event ID and Session ID](/docs/api/rest/reference/event/methods/#operation/getSessionJoinToken)
- [List session interpreters](/docs/api/rest/reference/event/methods/#operation/getSessionInterpreterList)
- [List session polls](/docs/api/rest/reference/event/methods/#operation/getSessionPolls)
- [Get the session information](/docs/api/rest/reference/event/methods/#operation/getEventSessionInfo)
- [List session reservations](/docs/api/rest/reference/event/methods/#operation/ListSessionReservations)
- [List sessions](/docs/api/rest/reference/event/methods/#operation/getEventSessionList)

### zoom_events_sessions:write

View and manage event session information

**Associated APIs:**

- [Create or update session polls](/docs/api/rest/reference/event/methods/#operation/updateSessionPolls)
- [Update a session](/docs/api/rest/reference/event/methods/#operation/updateEventSession)
- [Add session reservations](/docs/api/rest/reference/event/methods/#operation/AddSessionReservations)
- [Delete session reservations](/docs/api/rest/reference/event/methods/#operation/DeleteSessionReservations)
- [Update session livestream configuration](/docs/api/rest/reference/event/methods/#operation/UpdateSessionLivestreamConfiguration)
- [Delete a session](/docs/api/rest/reference/event/methods/#operation/deleteEventSession)
- [Create a session](/docs/api/rest/reference/event/methods/#operation/createEventSession)
- [Create or update session interpreters](/docs/api/rest/reference/event/methods/#operation/updateSessionInterpreters)

### zoom_events_sessions:write:admin

View and manage event session information

**Associated APIs:**

- [Create or update session polls](/docs/api/rest/reference/event/methods/#operation/updateSessionPolls)
- [Add session reservations](/docs/api/rest/reference/event/methods/#operation/AddSessionReservations)
- [Delete a session](/docs/api/rest/reference/event/methods/#operation/deleteEventSession)
- [Create a session](/docs/api/rest/reference/event/methods/#operation/createEventSession)
- [Update session livestream configuration](/docs/api/rest/reference/event/methods/#operation/UpdateSessionLivestreamConfiguration)
- [Delete session reservations](/docs/api/rest/reference/event/methods/#operation/DeleteSessionReservations)
- [Update a session](/docs/api/rest/reference/event/methods/#operation/updateEventSession)
- [Create or update session interpreters](/docs/api/rest/reference/event/methods/#operation/updateSessionInterpreters)

### zoom_events_speakers:read

View event speaker information

**Associated APIs:**

- [List speakers](/docs/api/rest/reference/event/methods/#operation/getSpeakers)
- [Get a speaker](/docs/api/rest/reference/event/methods/#operation/getSpeaker)

### zoom_events_speakers:read:admin

View event speaker information

**Associated APIs:**

- [List speakers](/docs/api/rest/reference/event/methods/#operation/getSpeakers)
- [Get a speaker](/docs/api/rest/reference/event/methods/#operation/getSpeaker)

### zoom_events_speakers:write

Manage event speaker information

**Associated APIs:**

- [Create a speaker](/docs/api/rest/reference/event/methods/#operation/createSpeaker)
- [Update a speaker](/docs/api/rest/reference/event/methods/#operation/updateSpeaker)
- [Delete a speaker](/docs/api/rest/reference/event/methods/#operation/deleteSpeaker)

### zoom_events_speakers:write:admin

Manage event speaker information

**Associated APIs:**

- [Create a speaker](/docs/api/rest/reference/event/methods/#operation/createSpeaker)
- [Delete a speaker](/docs/api/rest/reference/event/methods/#operation/deleteSpeaker)
- [Update a speaker](/docs/api/rest/reference/event/methods/#operation/updateSpeaker)

### zoom_events_ticket_types:read

View all event ticket types

**Associated APIs:**

- [List ticket types](/docs/api/rest/reference/event/methods/#operation/getEventTicketTypes)
- [List registration questions for ticket type](/docs/api/rest/reference/event/methods/#operation/getRegistrationQuestionsForTicketType)
- [List registration questions for an event](/docs/api/rest/reference/event/methods/#operation/getRegistrationQuestionsForEvent)

### zoom_events_ticket_types:read:admin

View all event ticket types

**Associated APIs:**

- [List ticket types](/docs/api/rest/reference/event/methods/#operation/getEventTicketTypes)
- [List registration questions for an event](/docs/api/rest/reference/event/methods/#operation/getRegistrationQuestionsForEvent)
- [List registration questions for ticket type](/docs/api/rest/reference/event/methods/#operation/getRegistrationQuestionsForTicketType)

### zoom_events_ticket_types:write

View and manage event ticket types

**Associated APIs:**

- [Create an event ticket type](/docs/api/rest/reference/event/methods/#operation/createTicketType)
- [Update registration questions for an event](/docs/api/rest/reference/event/methods/#operation/updateRegistrationQuestionsForEvent)
- [Update ticket type for an event](/docs/api/rest/reference/event/methods/#operation/updateTicketType)
- [Delete a ticket type](/docs/api/rest/reference/event/methods/#operation/deleteEventTicketType)
- [Update registration questions for ticket type](/docs/api/rest/reference/event/methods/#operation/updateRegistrationQuestionsForTicketType)

### zoom_events_ticket_types:write:admin

View and manage event ticket types

**Associated APIs:**

- [Update ticket type for an event](/docs/api/rest/reference/event/methods/#operation/updateTicketType)
- [Update registration questions for an event](/docs/api/rest/reference/event/methods/#operation/updateRegistrationQuestionsForEvent)
- [Create an event ticket type](/docs/api/rest/reference/event/methods/#operation/createTicketType)
- [Update registration questions for ticket type](/docs/api/rest/reference/event/methods/#operation/updateRegistrationQuestionsForTicketType)
- [Delete a ticket type](/docs/api/rest/reference/event/methods/#operation/deleteEventTicketType)

### zoom_events_tickets:read

View event tickets and event ticket details

**Associated APIs:**

- [Get a ticket](/docs/api/rest/reference/event/methods/#operation/getTicketDetails)
- [List tickets](/docs/api/rest/reference/event/methods/#operation/getTickets)

### zoom_events_tickets:read:admin

View event tickets information

**Associated APIs:**

- [Get a ticket](/docs/api/rest/reference/event/methods/#operation/getTicketDetails)
- [List tickets](/docs/api/rest/reference/event/methods/#operation/getTickets)

### zoom_events_tickets:write

Create event tickets

**Associated APIs:**

- [Create tickets](/docs/api/rest/reference/event/methods/#operation/createTickets)
- [Delete a ticket](/docs/api/rest/reference/event/methods/#operation/deleteTicket)
- [Update ticket](/docs/api/rest/reference/event/methods/#operation/Updateticket)

### zoom_events_tickets:write:admin

View and manage event tickets information

**Associated APIs:**

- [Delete a ticket](/docs/api/rest/reference/event/methods/#operation/deleteTicket)
- [Create tickets](/docs/api/rest/reference/event/methods/#operation/createTickets)
- [Update ticket](/docs/api/rest/reference/event/methods/#operation/Updateticket)

### zoom_events_vod_channels:read

View on-demand video channels

**Associated APIs:**

- [Get VOD channel details](/docs/api/rest/reference/event/methods/#operation/getVODChannelDetail)
- [List VOD channel videos](/docs/api/rest/reference/event/methods/#operation/ListVODChannelVideos)
- [List channels](/docs/api/rest/reference/event/methods/#operation/getVODChannels)

### zoom_events_vod_channels:read:admin

View on-demand video channels

**Associated APIs:**

- [List channels](/docs/api/rest/reference/event/methods/#operation/getVODChannels)
- [List VOD channel videos](/docs/api/rest/reference/event/methods/#operation/ListVODChannelVideos)
- [Get VOD channel details](/docs/api/rest/reference/event/methods/#operation/getVODChannelDetail)

### zoom_events_vod_channels:write

View and manage on-demand video channels

**Associated APIs:**

- [Add VOD channel videos](/docs/api/rest/reference/event/methods/#operation/AddVODChannelVideos)
- [Create VOD channel](/docs/api/rest/reference/event/methods/#operation/createVodChannel)
- [Delete VOD channel video](/docs/api/rest/reference/event/methods/#operation/DeleteVODChannelVideo)
- [VOD channel actions](/docs/api/rest/reference/event/methods/#operation/vodChannelActions)
- [Update VOD channel](/docs/api/rest/reference/event/methods/#operation/UpdateVideoChannel)
- [Delete VOD Channel](/docs/api/rest/reference/event/methods/#operation/DeleteVODChannel)

### zoom_events_vod_channels:write:admin

View and manage on-demand video channels

**Associated APIs:**

- [Update VOD channel](/docs/api/rest/reference/event/methods/#operation/UpdateVideoChannel)
- [Add VOD channel videos](/docs/api/rest/reference/event/methods/#operation/AddVODChannelVideos)
- [Create VOD channel](/docs/api/rest/reference/event/methods/#operation/createVodChannel)
- [Delete VOD channel video](/docs/api/rest/reference/event/methods/#operation/DeleteVODChannelVideo)
- [VOD channel actions](/docs/api/rest/reference/event/methods/#operation/vodChannelActions)
- [Delete VOD Channel](/docs/api/rest/reference/event/methods/#operation/DeleteVODChannel)

### zoom_events_vod_registration:read

Read VOD channel registrations

**Associated APIs:**

- [List VOD Registration](/docs/api/rest/reference/event/methods/#operation/ListVODRegistration)
- [Get VOD Registration Questions](/docs/api/rest/reference/event/methods/#operation/getRegistrationQuestionsForVODChannel)

### zoom_events_vod_registration:read:admin

Read VOD channel registration settings

**Associated APIs:**

- [List VOD Registration](/docs/api/rest/reference/event/methods/#operation/ListVODRegistration)
- [Get VOD Registration Questions](/docs/api/rest/reference/event/methods/#operation/getRegistrationQuestionsForVODChannel)

### zoom_events_vod_registration:write

Update VOD channel registrations

**Associated APIs:**

- [update VOD channel registration questions](/docs/api/rest/reference/event/methods/#operation/updateRegistrationQuestionsForVODchannel)
- [VOD channel registration](/docs/api/rest/reference/event/methods/#operation/VODTicketRegistration)

### zoom_events_vod_registration:write:admin

Update VOD channel registrations

**Associated APIs:**

- [update VOD channel registration questions](/docs/api/rest/reference/event/methods/#operation/updateRegistrationQuestionsForVODchannel)
- [VOD channel registration](/docs/api/rest/reference/event/methods/#operation/VODTicketRegistration)

### zoom_events_vod_reports:read

Zoom Events VOD reports

**Associated APIs:**

- [Get VOD channel registration report](/docs/api/rest/reference/event/methods/#operation/VodChannelReigistration)

### zoom_events_vod_reports:read:admin

Zoom events VOD reports

**Associated APIs:**

- [Get VOD channel registration report](/docs/api/rest/reference/event/methods/#operation/VodChannelReigistration)

## Zoom IQ

### iq_account:read:admin

View all account settings information

**Associated APIs:**

- [Get indicators settings [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/accountSettingsIndicatorsDeprecated)
- [Get indicators settings](/docs/api/rest/reference/iq/methods/#operation/accountIndicatorsSettings)

### iq_coaching:read

View your coaching information

**Associated APIs:**

- [Get conversation scorecards](/docs/api/rest/reference/iq/methods/#operation/getConversationScorecardsById)
- [Get conversation scorecards [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationScorecardsDeprecated)

### iq_coaching:read:admin

View all coaching information

**Associated APIs:**

- [Get conversation scorecards](/docs/api/rest/reference/iq/methods/#operation/getConversationScorecardsById)
- [Get conversation scorecards [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationScorecardsDeprecated)

### iq_comment:read

View your comments information

**Associated APIs:**

- [Get conversation comments](/docs/api/rest/reference/iq/methods/#operation/getConversationCommentsById)
- [Get conversation comments [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationCommentsDeprecated)

### iq_comment:read:admin

Manage all comments information

**Associated APIs:**

- [Get conversation comments](/docs/api/rest/reference/iq/methods/#operation/getConversationCommentsById)
- [Get conversation comments [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationCommentsDeprecated)

### iq_comment:write

Mangage your comments information

**Associated APIs:**

- [Get conversation comments [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationCommentsDeprecated)
- [Get conversation comments](/docs/api/rest/reference/iq/methods/#operation/getConversationCommentsById)
- [Add new comments to the conversation](/docs/api/rest/reference/iq/methods/#operation/addConversationComments)
- [Add new comments to the conversation [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/addConversationCommentDeprecated)
- [Delete conversation's comment](/docs/api/rest/reference/iq/methods/#operation/deleteConversationCommentById)
- [Edit conversation comment](/docs/api/rest/reference/iq/methods/#operation/editConversationCommentById)
- [Delete conversation's comment [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/deleteConversationCommentDeprecated)
- [Edit conversation comment [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/editConversationCommentDeprecated)

### iq_comment:write:admin

Manage all comments information

**Associated APIs:**

- [Add new comments to the conversation [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/addConversationCommentDeprecated)
- [Edit conversation comment](/docs/api/rest/reference/iq/methods/#operation/editConversationCommentById)
- [Delete conversation's comment [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/deleteConversationCommentDeprecated)
- [Delete conversation's comment](/docs/api/rest/reference/iq/methods/#operation/deleteConversationCommentById)
- [Edit conversation comment [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/editConversationCommentDeprecated)
- [Add new comments to the conversation](/docs/api/rest/reference/iq/methods/#operation/addConversationComments)
- [Get conversation comments [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationCommentsDeprecated)
- [Get conversation comments](/docs/api/rest/reference/iq/methods/#operation/getConversationCommentsById)

### iq_conversation:read

View your conversations information

**Associated APIs:**

- [Get conversation content analysis](/docs/api/rest/reference/iq/methods/#operation/getConversationContentAnalysisById)
- [Get conversation content analysis [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationContentAnalysisDeprecated)
- [Get conversation interactions [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationInteractionsDeprecated)
- [List conversations](/docs/api/rest/reference/iq/methods/#operation/listAllConversations)
- [Get conversation information [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationInfoDeprecated)
- [Get conversation interactions](/docs/api/rest/reference/iq/methods/#operation/getConversationInteraction)
- [List scheduled meetings](/docs/api/rest/reference/iq/methods/#operation/Listallscheduledmeetings)
- [Get conversation information](/docs/api/rest/reference/iq/methods/#operation/getConversationDetail)
- [List conversations [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/listConversationsDeprecated)

### iq_conversation:read:admin

View all conversations information

**Associated APIs:**

- [Get conversation content analysis](/docs/api/rest/reference/iq/methods/#operation/getConversationContentAnalysisById)
- [List conversations](/docs/api/rest/reference/iq/methods/#operation/listAllConversations)
- [Get conversation interactions [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationInteractionsDeprecated)
- [Get conversation content analysis [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationContentAnalysisDeprecated)
- [Get conversation information [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationInfoDeprecated)
- [List conversations [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/listConversationsDeprecated)
- [Get conversation interactions](/docs/api/rest/reference/iq/methods/#operation/getConversationInteraction)
- [List scheduled meetings](/docs/api/rest/reference/iq/methods/#operation/Listallscheduledmeetings)
- [Get conversation information](/docs/api/rest/reference/iq/methods/#operation/getConversationDetail)

### iq_conversation:write

Manage your conversations information

**Associated APIs:**

- [Update conversation host id to new host id by conversation id [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/UpdateconversationhostidtonewhostidbyconversationidDeprecated)
- [Get conversation information [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationInfoDeprecated)
- [Get conversation interactions [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationInteractionsDeprecated)
- [Delete conversation by conversation ID [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/deleteConversationDeprecated)
- [Add conversation by file id or download url.](/docs/api/rest/reference/iq/methods/#operation/AddConversationByFileIdOrDownloadUrl)
- [Add conversation by meeting record url or meeting UUID.](/docs/api/rest/reference/iq/methods/#operation/addConversationByRecord)
- [Upload IQ file [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/UploadIQFileDeprecated)
- [Get conversation interactions](/docs/api/rest/reference/iq/methods/#operation/getConversationInteraction)
- [List scheduled meetings](/docs/api/rest/reference/iq/methods/#operation/Listallscheduledmeetings)
- [Initiate and complete a multipart upload.](/docs/api/rest/reference/iq/methods/#operation/InitiateAndCompleteAMultipartUpload)
- [Get conversation information](/docs/api/rest/reference/iq/methods/#operation/getConversationDetail)
- [Add conversation by file id or download url. [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/AddConversationByFileIdOrDownloadUrlDeprecated)
- [Add conversation by meeting record url or meeting UUID. [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/addConversationDeprecated)
- [Upload iq multipart file.](/docs/api/rest/reference/iq/methods/#operation/UploadZraMultipartFile.)
- [Get conversation content analysis [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationContentAnalysisDeprecated)
- [Upload IQ file](/docs/api/rest/reference/iq/methods/#operation/UploadZraFile)
- [Update conversation host id to new host id by conversation id](/docs/api/rest/reference/iq/methods/#operation/UpdateConversationhostid2NewHostidByConversationId)
- [Delete conversation by conversation ID](/docs/api/rest/reference/iq/methods/#operation/deleteConversationById)
- [Get conversation content analysis](/docs/api/rest/reference/iq/methods/#operation/getConversationContentAnalysisById)
- [List conversations](/docs/api/rest/reference/iq/methods/#operation/listAllConversations)
- [List conversations [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/listConversationsDeprecated)
- [Upload iq multipart file. [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/UploadIqMultipartFileDeprecated)

### iq_conversation:write:admin

Manage all conversations information

**Associated APIs:**

- [Get conversation interactions](/docs/api/rest/reference/iq/methods/#operation/getConversationInteraction)
- [List conversations [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/listConversationsDeprecated)
- [Upload iq multipart file. [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/UploadIqMultipartFileDeprecated)
- [Delete conversation by conversation ID [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/deleteConversationDeprecated)
- [Update conversation host id to new host id by conversation id [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/UpdateconversationhostidtonewhostidbyconversationidDeprecated)
- [List conversations](/docs/api/rest/reference/iq/methods/#operation/listAllConversations)
- [Upload IQ file [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/UploadIQFileDeprecated)
- [Get conversation interactions [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationInteractionsDeprecated)
- [Upload iq multipart file.](/docs/api/rest/reference/iq/methods/#operation/UploadZraMultipartFile.)
- [Add conversation by meeting record url or meeting UUID. [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/addConversationDeprecated)
- [List scheduled meetings](/docs/api/rest/reference/iq/methods/#operation/Listallscheduledmeetings)
- [Get conversation information](/docs/api/rest/reference/iq/methods/#operation/getConversationDetail)
- [Add conversation by meeting record url or meeting UUID.](/docs/api/rest/reference/iq/methods/#operation/addConversationByRecord)
- [Update conversation host id to new host id by conversation id](/docs/api/rest/reference/iq/methods/#operation/UpdateConversationhostid2NewHostidByConversationId)
- [Get conversation content analysis](/docs/api/rest/reference/iq/methods/#operation/getConversationContentAnalysisById)
- [Add conversation by file id or download url. [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/AddConversationByFileIdOrDownloadUrlDeprecated)
- [Get conversation content analysis [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationContentAnalysisDeprecated)
- [Upload IQ file](/docs/api/rest/reference/iq/methods/#operation/UploadZraFile)
- [Initiate and complete a multipart upload.](/docs/api/rest/reference/iq/methods/#operation/InitiateAndCompleteAMultipartUpload)
- [Get conversation information [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getConversationInfoDeprecated)
- [Add conversation by file id or download url.](/docs/api/rest/reference/iq/methods/#operation/AddConversationByFileIdOrDownloadUrl)
- [Delete conversation by conversation ID](/docs/api/rest/reference/iq/methods/#operation/deleteConversationById)

### iq_deal:read

Retrieve ZoomIQ Deal information with activity

**Associated APIs:**

- [List deals [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/listDealsDeprecated)
- [Get deal information](/docs/api/rest/reference/iq/methods/#operation/getDealDetail)
- [List deals](/docs/api/rest/reference/iq/methods/#operation/listAllDeals)
- [Get deal activities](/docs/api/rest/reference/iq/methods/#operation/geAllActivitiesFromDeal)
- [Get deal information [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getDealInfoDeprecated)
- [Get deal activities [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getDealActivitiesDeprecated)

### iq_deal:read:admin

Retrieve ZoomIQ Deal information with activity

**Associated APIs:**

- [Get deal information](/docs/api/rest/reference/iq/methods/#operation/getDealDetail)
- [List deals [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/listDealsDeprecated)
- [Get deal information [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getDealInfoDeprecated)
- [Get deal activities [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getDealActivitiesDeprecated)
- [Get deal activities](/docs/api/rest/reference/iq/methods/#operation/geAllActivitiesFromDeal)
- [List deals](/docs/api/rest/reference/iq/methods/#operation/listAllDeals)

### iq_deal:write

View and manage deal activities

**Associated APIs:**

- [List deals [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/listDealsDeprecated)
- [Get deal information](/docs/api/rest/reference/iq/methods/#operation/getDealDetail)
- [Get deal activities [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getDealActivitiesDeprecated)
- [Delete activity from the deal](/docs/api/rest/reference/iq/methods/#operation/DeleteActivityFromDeal)
- [Get deal information [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getDealInfoDeprecated)
- [Get deal activities](/docs/api/rest/reference/iq/methods/#operation/geAllActivitiesFromDeal)
- [Delete activity from the deal [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/DeleteActivityFromTheDealDeprecated)
- [List deals](/docs/api/rest/reference/iq/methods/#operation/listAllDeals)

### iq_deal:write:admin

View and manage deal activities

**Associated APIs:**

- [Delete activity from the deal [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/DeleteActivityFromTheDealDeprecated)
- [Get deal activities [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getDealActivitiesDeprecated)
- [Delete activity from the deal](/docs/api/rest/reference/iq/methods/#operation/DeleteActivityFromDeal)
- [List deals [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/listDealsDeprecated)
- [Get deal information [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getDealInfoDeprecated)
- [Get deal information](/docs/api/rest/reference/iq/methods/#operation/getDealDetail)
- [List deals](/docs/api/rest/reference/iq/methods/#operation/listAllDeals)
- [Get deal activities](/docs/api/rest/reference/iq/methods/#operation/geAllActivitiesFromDeal)

### iq_playlist:read

View all playlists information

**Associated APIs:**

- [Get a user's playlist [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getUserPlaylistDeprecated)
- [Get a user's playlist](/docs/api/rest/reference/iq/methods/#operation/getUserPlaylists)

### iq_playlist:read:admin

View all playlists information

**Associated APIs:**

- [Get a user's playlist [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/getUserPlaylistDeprecated)
- [Get a user's playlist](/docs/api/rest/reference/iq/methods/#operation/getUserPlaylists)

### iq_team:read

Get team info in User level

**Associated APIs:**

- [List Account Teams](/docs/api/rest/reference/iq/methods/#operation/ListTeams)
- [List Account Teams [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/ListAccountTeamsDeprecated)

### iq_team:read:admin

Get team info

**Associated APIs:**

- [List Account Teams [Deprecated]](/docs/api/rest/reference/iq/methods/#operation/ListAccountTeamsDeprecated)
- [List Unassigned Team Users](/docs/api/rest/reference/iq/methods/#operation/ListUnassignedTeamUsers)
- [Get Team Detail](/docs/api/rest/reference/iq/methods/#operation/GetTeamDetail)
- [List Team Managers](/docs/api/rest/reference/iq/methods/#operation/ListTeamManagers)
- [List Account Teams](/docs/api/rest/reference/iq/methods/#operation/ListTeams)
- [List Team Members](/docs/api/rest/reference/iq/methods/#operation/ListTeamMembers)

### iq_team:write:admin

team resource read&edit

**Associated APIs:**

- [Remove additional access from current team](/docs/api/rest/reference/iq/methods/#operation/DeleteSharedFromTeams)
- [Assign Team Members](/docs/api/rest/reference/iq/methods/#operation/AssignTeamMembers)
- [Move team to new parent](/docs/api/rest/reference/iq/methods/#operation/MoveTeam)
- [Assign Team Managers](/docs/api/rest/reference/iq/methods/#operation/AssignTeamManagers)
- [Unassign Team Managers](/docs/api/rest/reference/iq/methods/#operation/UnassignTeamManagers)
- [Create Team](/docs/api/rest/reference/iq/methods/#operation/CreateTeam)
- [Delete Team](/docs/api/rest/reference/iq/methods/#operation/DeleteTeam)
- [Update Team name](/docs/api/rest/reference/iq/methods/#operation/UpdateTeam)
- [Remove additional access from target teams](/docs/api/rest/reference/iq/methods/#operation/DeleteSharedToTeams)
- [Grant additional access to current team](/docs/api/rest/reference/iq/methods/#operation/AddSharedFromTeams)
- [Unassign Team Members](/docs/api/rest/reference/iq/methods/#operation/UnassignTeamMembers)
- [Grant additional access to target teams](/docs/api/rest/reference/iq/methods/#operation/AddSharedToTeams)

## Zoom Meeting

### meeting_summary:write

View and manage your meeting summaries

**Associated APIs:**

- [Delete a meeting or webinar summary](/docs/api/rest/reference/zoom-api/methods/#operation/Deletemeetingorwebinarsummary)

### meeting_summary:write:admin

View and manage all user meeting summaries

**Associated APIs:**

- [Delete a meeting or webinar summary](/docs/api/rest/reference/zoom-api/methods/#operation/Deletemeetingorwebinarsummary)

## Zoom Quality Management

### qm_interactions:write

Manage the interactions.

### qm_interactions:write:admin

Manage the interactions.

## Zoom User

### division:read:admin

View divisions

**Associated APIs:**

- [List divisions](/docs/api/rest/reference/user/methods/#operation/listDivisions)
- [Get a division](/docs/api/rest/reference/user/methods/#operation/Getdivision)
- [List division members](/docs/api/rest/reference/user/methods/#operation/listDivisionMembers)

### division:wirte:admin

View and manage divisions

**Associated APIs:**

- [Create a division](/docs/api/rest/reference/user/methods/#operation/Createadivision)
- [Update a division](/docs/api/rest/reference/user/methods/#operation/Updateadivision)
- [Get a division](/docs/api/rest/reference/user/methods/#operation/Getdivision)
- [Assign a division](/docs/api/rest/reference/user/methods/#operation/assigndivisionMember)
- [Delete a division](/docs/api/rest/reference/user/methods/#operation/Deletedivision)

## Zoom Video Management

### video_mgmt_channels:read

View video channels information

**Associated APIs:**

- [List channels](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/listVideoChannels)
- [List channel permissions](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/listChannelPermissions)
- [List channel videos](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListChannelVideos)
- [List channel playlists](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListChannelPlaylists)
- [Get channel details](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/getChannelDetail)

### video_mgmt_channels:read:admin

View video channels information

**Associated APIs:**

- [List channel permissions](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/listChannelPermissions)
- [Get channel details](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/getChannelDetail)
- [List channel playlists](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListChannelPlaylists)
- [List channel videos](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListChannelVideos)
- [List channels](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/listVideoChannels)

### video_mgmt_channels:write

Manage video channels

**Associated APIs:**

- [Add channel playlists](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/AddChannelPlaylists)
- [Delete channel](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeleteChannel)
- [Channel actions](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/channelActions)
- [Update channel](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/UpdateVideoChannel)
- [Create a channel](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/createChannel)
- [Delete channel videos](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeleteChannelVideos)
- [Create channel permissions](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/createChannelPermissions)
- [Delete channel permissions](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeleteChannelPermissions)
- [Add channel videos](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/AddChannelVideos)
- [Delete channel playlists](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeleteChannelPlaylists)
- [Update channel permissions](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/updateChannelPermissions)

### video_mgmt_channels:write:admin

Manage video channels

**Associated APIs:**

- [Add channel playlists](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/AddChannelPlaylists)
- [Channel actions](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/channelActions)
- [Update channel](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/UpdateVideoChannel)
- [Delete channel permissions](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeleteChannelPermissions)
- [Add channel videos](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/AddChannelVideos)
- [Delete channel videos](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeleteChannelVideos)
- [Update channel permissions](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/updateChannelPermissions)
- [Create a channel](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/createChannel)
- [Create channel permissions](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/createChannelPermissions)
- [Delete channel playlists](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeleteChannelPlaylists)
- [Delete channel](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeleteChannel)

### video_mgmt_file:write

Upload file to video management

**Associated APIs:**

- [Upload file for video management](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/uploadVODtFile)

### video_mgmt_file:write:admin

upload a file to video management

**Associated APIs:**

- [Upload file for video management](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/uploadVODtFile)

### video_mgmt_playlists:read

View playlists

**Associated APIs:**

- [List playlist videos](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListPlaylistVideos)
- [List playlists](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListPlaylists)

### video_mgmt_playlists:read:admin

View playlists

**Associated APIs:**

- [List playlists](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListPlaylists)
- [List playlist videos](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListPlaylistVideos)

### video_mgmt_playlists:write

Manage playlists

**Associated APIs:**

- [Delete playlist videos](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeletePlaylistVideos)
- [Delete playlist](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeletePlaylist)
- [Create a playlist](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/createPlaylist)
- [Update playlist](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/UpdatePlaylist)
- [Add playlist videos](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/AddPlaylistVideos)

### video_mgmt_playlists:write:admin

Manage playlists

**Associated APIs:**

- [Create a playlist](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/createPlaylist)
- [Delete playlist](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeletePlaylist)
- [Update playlist](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/UpdatePlaylist)
- [Delete playlist videos](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/DeletePlaylistVideos)
- [Add playlist videos](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/AddPlaylistVideos)

### video_mgmt_videos:read

View videos information

**Associated APIs:**

- [List all videos](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListAllVideos)

### video_mgmt_videos:read:admin

View videos information

**Associated APIs:**

- [List all videos](/docs/api/rest/reference/https:/developers.zoom.us/docs/api/methods/#operation/ListAllVideos)

## ZoomCommerce

### zoom_commerce:read:admin

Zoom commerce API read access for account admin

**Associated APIs:**

- [Gets all quotes for a Zoom partner](/docs/api/rest/reference/commerce/methods/#operation/getAllQuotes)
- [Gets all valid Deal Registrations for a partner](/docs/api/rest/reference/commerce/methods/#operation/getAllDealRegs)
- [Get the list of all accounts associated with a Zoom Partner/Sub-Reseller, by the account type](/docs/api/rest/reference/commerce/methods/#operation/getAllAccounts)
- [Gets details of all files associated with a quote or deal registration](/docs/api/rest/reference/commerce/methods/#operation/allFileDetails)
- [Get detailed information about a specific invoice for a distributor or a reseller](/docs/api/rest/reference/commerce/methods/#operation/getInvoiceDetail)
- [Gets the PDF document for the billing document ID](/docs/api/rest/reference/commerce/methods/#operation/downloadBillingDoc)
- [Gets details of a deal registration by the deal registration](/docs/api/rest/reference/commerce/methods/#operation/getDealRegDetails)
- [Retrieves all valid Zoom Campaigns which a deal registration can be associated with.](/docs/api/rest/reference/commerce/methods/#operation/getCampaigns)
- [Gets the details for a Zoom product or offer.](/docs/api/rest/reference/commerce/methods/#operation/getOfferDetail)
- [Gets all orders for a Zoom partner.](/docs/api/rest/reference/commerce/methods/#operation/getAllOrders)
- [Download a file associated with a quote or deal registration.](/docs/api/rest/reference/commerce/methods/#operation/downloadFile.)
- [Gets Zoom Product Catalog for a Zoom Partner](/docs/api/rest/reference/commerce/methods/#operation/getOffers)
- [Get trial details for an end customer by their Zoom account number or the trial ID](/docs/api/rest/reference/commerce/methods/#operation/getTrialDetails)
- [Gets subscription details for a given subscription number](/docs/api/rest/reference/commerce/methods/#operation/getSubscriptionDetails)
- [Gets all billing documents for a distributor or a reseller](/docs/api/rest/reference/commerce/methods/#operation/getAllBillingDocs)
- [Get order details by order reference ID](/docs/api/rest/reference/commerce/methods/#operation/getOrderDetails)
- [Get quote details by quote reference ID](/docs/api/rest/reference/commerce/methods/#operation/getQuoteDetails)
- [Gets subscription changes/versions for a given subscription number.](/docs/api/rest/reference/commerce/methods/#operation/getSubscriptionVersions)
- [Get trial subscriptions for a Zoom partner](/docs/api/rest/reference/commerce/methods/#operation/getAllTrialSubscriptions)
- [Get the account details for a Zoom Partner/Subreseller/End Customer](/docs/api/rest/reference/commerce/methods/#operation/getAccountDetails)
- [Gets the pricebook in a downloadable file](/docs/api/rest/reference/commerce/methods/#operation/downloadPricebook)
- [Gets paid subscriptions for a Zoom partner.](/docs/api/rest/reference/commerce/methods/#operation/getAllSubscriptions)

### zoom_commerce:write:admin

Zoom Commerce API write access for account admin

**Associated APIs:**

- [Create an end customer account](/docs/api/rest/reference/commerce/methods/#operation/createAccount)
- [Update a subscription quote for a Zoom partner](/docs/api/rest/reference/commerce/methods/#operation/updateQuote)
- [Preview delta order metrics and subscriptions in an order](/docs/api/rest/reference/commerce/methods/#operation/createOrderPreview)
- [Upload an attachment pdf file in context of a deal registration or quote](/docs/api/rest/reference/commerce/methods/#operation/uploadFile)
- [Updates an existing deal registration](/docs/api/rest/reference/commerce/methods/#operation/Updatesanexistingdealregistration)
- [Create a subscription order for a Zoom partner](/docs/api/rest/reference/commerce/methods/#operation/createOrder)
- [Preview delta quote metrics and subscriptions in a quote](/docs/api/rest/reference/commerce/methods/#operation/createQuotePreview)
- [Add contacts to an existing end customer or your own account.](/docs/api/rest/reference/commerce/methods/#operation/addAccountContact)
- [Creates a new deal registration for a partner](/docs/api/rest/reference/commerce/methods/#operation/createDealReg)
- [Create a subscription quote for a Zoom Partner](/docs/api/rest/reference/commerce/methods/#operation/createQuote)
- [Submits a subscription quote for provisioning](/docs/api/rest/reference/commerce/methods/#operation/provisionQuote)

## ZoomVirtualAgent

### zva:read:km_kbs

View your knowledge bases and articles

**Associated APIs:**

- [Get article](/docs/api/rest/reference/virtual-agent/methods/#operation/GetArticle)
- [Get articles](/docs/api/rest/reference/virtual-agent/methods/#operation/GetArticles)
- [Get sync](/docs/api/rest/reference/virtual-agent/methods/#operation/GetSync)

### zva:write:km_kbs

View and manage your knowledge bases and articles

**Associated APIs:**

- [Create sync request](/docs/api/rest/reference/virtual-agent/methods/#operation/CreateSyncRequest)
- [Create article](/docs/api/rest/reference/virtual-agent/methods/#operation/CreateArticle)
- [Delete article](/docs/api/rest/reference/virtual-agent/methods/#operation/DeleteArticle)
- [Update article](/docs/api/rest/reference/virtual-agent/methods/#operation/UpdateArticle)

### zva_report:read

View zva engagements

**Associated APIs:**

- [Get ZVA query details](/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVAQueryDetails)
- [Get ZVA transcripts](/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVATranscripts)
- [Get ZVA variable details](/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVAengagementvariabledetails)
- [Get ZVA engagements](/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVAEngagements)
- [Get ZVA Surveys](/docs/api/rest/reference/virtual-agent/methods/#operation/GetZVASurveys)

## workforce_management

### workforce_management:read:admin

View workforce management information

**Associated APIs:**

- [Next Migrate scopes](/docs/integrations/migrate/)
- [GitHub](https://github.com/zoom)
- [Youtube](https://www.youtube.com/@ZoomDevelopers)
- [Developer Forum](https://devforum.zoom.us/)
- [Help](/support/)
- [Terms](https://zoom.us/terms)
- [Privacy Policy](https://zoom.us/privacy)
- [API Terms of Use](https://explore.zoom.us/docs/en-us/zoom_api_license_and_tou.html)
- [Marketplace Developer Agreement](https://explore.zoom.us/en/marketplace-developer-agreement/)

````

</details>
