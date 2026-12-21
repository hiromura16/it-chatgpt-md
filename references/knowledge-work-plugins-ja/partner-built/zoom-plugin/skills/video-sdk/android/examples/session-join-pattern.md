# Androidセッション パターンに参加する

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/android/examples/session-join-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/android/examples/session-join-pattern.md`

# Androidセッション パターンに参加する

``````text
suspend fun joinVideoSession(sessionName: String, userName: String) {
  val token = tokenApi.getVideoSdkToken(sessionName, userName)

  val initResult = videoSdk.initialize(initParams)
  check(initResult.isSuccess) { "SDK init failed" }

  videoSdk.addListener(sessionListener)

  val joinResult = videoSdk.joinSession(
    sessionName = sessionName,
    userName = userName,
    token = token
  )
  check(joinResult.isSuccess) { "Join failed" }

  videoHelper.startVideo()
  audioHelper.startAudio()
}
``````

## 補足

- 成功を収めた後にローカルメディアを始めよう。
- カメラ/マイクの許可と、デニアル処理の明示的な状態を保持します。

---

<details>
<summary>原文を開く</summary>

````text
# Android Session Join Pattern

```kotlin
suspend fun joinVideoSession(sessionName: String, userName: String) {
  val token = tokenApi.getVideoSdkToken(sessionName, userName)

  val initResult = videoSdk.initialize(initParams)
  check(initResult.isSuccess) { "SDK init failed" }

  videoSdk.addListener(sessionListener)

  val joinResult = videoSdk.joinSession(
    sessionName = sessionName,
    userName = userName,
    token = token
  )
  check(joinResult.isSuccess) { "Join failed" }

  videoHelper.startVideo()
  audioHelper.startAudio()
}
```

## Notes

- Start local media after join success.
- Keep camera/mic permissions and denial handling explicit.
````

</details>
