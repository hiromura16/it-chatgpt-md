# iOSセッション パターンに参加する

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/ios/examples/session-join-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/ios/examples/session-join-pattern.md`

# iOSセッション パターンに参加する

``````text
func joinSession(sessionName: String, userName: String) async throws {
  let token = try await tokenClient.fetchVideoToken(sessionName: sessionName, userName: userName)

  try videoSDK.initialize(with: initParams)
  videoSDK.delegate = self

  try videoSDK.joinSession(
    sessionName: sessionName,
    userName: userName,
    token: token
  )

  try videoSDK.audioHelper.startAudio()
  try videoSDK.videoHelper.startVideo()
}
``````

## 補足

- トリガーメディアは、可能なときに成功するコールバックの参加を開始した後に開始します。
- トークンの有効期限を切れる処理(refresh/rejoin) explicit を保って下さい。

---

<details>
<summary>原文を開く</summary>

````text
# iOS Session Join Pattern

```swift
func joinSession(sessionName: String, userName: String) async throws {
  let token = try await tokenClient.fetchVideoToken(sessionName: sessionName, userName: userName)

  try videoSDK.initialize(with: initParams)
  videoSDK.delegate = self

  try videoSDK.joinSession(
    sessionName: sessionName,
    userName: userName,
    token: token
  )

  try videoSDK.audioHelper.startAudio()
  try videoSDK.videoHelper.startVideo()
}
```

## Notes

- Trigger media start after successful join callback when possible.
- Keep token expiry handling (refresh/rejoin) explicit.
````

</details>
