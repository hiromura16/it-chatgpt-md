# よくある問題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/react-native/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/react-native/troubleshooting/common-issues.md`

# よくある問題

## `joinMeeting` すぐに失敗

- ミーティング番号の形式とパスワードの有効化
- SDKの初期化が最初に成功したことを確認します。
- JWT の有効期間ウィンドウを確認します。

## `startMeeting` 失敗

- Verify `zoomAccessToken`(ZAK)は、現在および未発表です。
- ホストアカウントと共有オーナーシップマッチをZAKコンテキストで確認します。

## 提供者/ホックの誤用

- コンポーネントが`useZoom()`をラップしていることを確認します。 `ZoomSDKProvider`

## iOS固有の初期問題

- 必要に応じて、正しく設定されたときにのみ、オプションフィールド(`bundleResPath`、`appGroupId`、`replaykitBundleIdentifier`)を確認します。

## アンドロイド言語のクラッシュリスク

- 部分的/無効な言語値を`updateMeetingSetting`に渡すことを避けて下さい。

---

<details>
<summary>原文を開く</summary>

````text
# Common Issues

## `joinMeeting` fails immediately

- Validate meeting number format and password.
- Confirm SDK initialization succeeded first.
- Check JWT validity window.

## `startMeeting` fails

- Verify `zoomAccessToken` (ZAK) is present and unexpired.
- Ensure host account and meeting ownership match ZAK context.

## Provider/hook misuse

- Ensure components calling `useZoom()` are wrapped in `ZoomSDKProvider`.

## iOS-specific init issues

- Confirm optional fields (`bundleResPath`, `appGroupId`, `replaykitBundleIdentifier`) only when needed and correctly configured.

## Android language crash risk

- Avoid passing partial/invalid language values to `updateMeetingSetting`.
````

</details>
