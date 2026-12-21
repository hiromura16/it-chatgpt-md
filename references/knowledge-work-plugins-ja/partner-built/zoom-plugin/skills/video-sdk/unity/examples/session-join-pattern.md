# Unityセッション パターンを結合

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/unity/examples/session-join-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/unity/examples/session-join-pattern.md`

# Unityセッション パターンを結合

``````text
public async Task JoinVideoSession(string sessionName, string userName)
{
    var token = await tokenClient.FetchVideoToken(sessionName, userName);

    zoomSdk.Initialize(initParams);
    zoomSdk.OnSessionJoin += HandleSessionJoin;

    zoomSdk.JoinSession(sessionName, userName, token);

    zoomSdk.GetAudioHelper().StartAudio();
    zoomSdk.GetVideoHelper().StartVideo();
}
``````

## 補足

- シーンのライフサイクル中にUnityイベントハンドラを結合/アンバインドします。
- シーンをリロードするときに階段のハンドラからガードします。

---

<details>
<summary>原文を開く</summary>

````text
# Unity Session Join Pattern

```csharp
public async Task JoinVideoSession(string sessionName, string userName)
{
    var token = await tokenClient.FetchVideoToken(sessionName, userName);

    zoomSdk.Initialize(initParams);
    zoomSdk.OnSessionJoin += HandleSessionJoin;

    zoomSdk.JoinSession(sessionName, userName, token);

    zoomSdk.GetAudioHelper().StartAudio();
    zoomSdk.GetVideoHelper().StartVideo();
}
```

## Notes

- Bind/unbind Unity event handlers during scene lifecycle.
- Guard against stale handlers when reloading scenes.
````

</details>
