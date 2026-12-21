# Wrapper API リファレンス(React Native パッケージ)

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/react-native/references/wrapper-api.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/react-native/references/wrapper-api.md`

# Wrapper API リファレンス(React Native パッケージ)

## 設定する

- `jwtToken?: string`
- `domain?: string`
- `enableLog?: boolean`
- `logSize?: number` (Android)
- `bundleResPath?: string` (iOS)
- `appGroupId?: string` (iOS)
- `replaykitBundleIdentifier?: string` (iOS)

## メソッド

- `initSDK(config): Promise&lt;boolean>`
- `isInitialized(): Promise&lt;boolean>`
- `joinMeeting(config): Promise&lt;number>`
- `startMeeting(config): Promise&lt;number>`
- `updateMeetingSetting(config): void`
- `cleanup(): void`

## 設定ハイライトに参加する

- 必須: `userName` , `meetingNumber`
- オプション: `password` , `zoomAccessToken` , `vanityID` , `webinarToken` , `joinToken` , `appPrivilegeToken`

## 設定ハイライトを開始する

- 必須: `userName` , `zoomAccessToken`
- オプション: `meetingNumber` , `vanityID` , `inviteContactId`

---

<details>
<summary>原文を開く</summary>

````text
# Wrapper API Reference (React Native package)

## Init config

- `jwtToken?: string`
- `domain?: string`
- `enableLog?: boolean`
- `logSize?: number` (Android)
- `bundleResPath?: string` (iOS)
- `appGroupId?: string` (iOS)
- `replaykitBundleIdentifier?: string` (iOS)

## Methods

- `initSDK(config): Promise<boolean>`
- `isInitialized(): Promise<boolean>`
- `joinMeeting(config): Promise<number>`
- `startMeeting(config): Promise<number>`
- `updateMeetingSetting(config): void`
- `cleanup(): void`

## Join config highlights

- Required: `userName`, `meetingNumber`
- Optional: `password`, `zoomAccessToken`, `vanityID`, `webinarToken`, `joinToken`, `appPrivilegeToken`

## Start config highlights

- Required: `userName`, `zoomAccessToken`
- Optional: `meetingNumber`, `vanityID`, `inviteContactId`
````

</details>
