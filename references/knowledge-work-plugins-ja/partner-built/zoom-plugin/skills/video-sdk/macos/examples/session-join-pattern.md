# macOSセッションがパターンに参加

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/macos/examples/session-join-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/macos/examples/session-join-pattern.md`

# macOSセッションがパターンに参加

``````text
func joinSession(sessionName: String, userName: String) async throws {
  let token = try await tokenService.fetchVideoToken(sessionName: sessionName, userName: userName)

  try videoSDK.initialize(with: initParams)
  videoSDK.delegate = self

  try videoSDK.joinSession(
    sessionName: sessionName,
    userName: userName,
    token: token
  )

  try videoSDK.videoHelper.startVideo()
  try videoSDK.audioHelper.startAudio()
}
``````

## 補足

- セッションコールバックにメディアの開始/停止を縛らないようにします。
- デスクトップデバイスを切り替え、パーミッションの拒否をクリーンに処理します。

---

<details>
<summary>原文を開く</summary>

````text
# macOS Session Join Pattern

```swift
func joinSession(sessionName: String, userName: String) async throws {
  let token = try await tokenService.fetchVideoToken(sessionName: sessionName, userName: userName)

  try videoSDK.initialize(with: initParams)
  videoSDK.delegate = self

  try videoSDK.joinSession(
    sessionName: sessionName,
    userName: userName,
    token: token
  )

  try videoSDK.videoHelper.startVideo()
  try videoSDK.audioHelper.startAudio()
}
```

## Notes

- Keep media start/stop tied to session callbacks.
- Handle desktop device switching and permission denials cleanly.
````

</details>
