# セッション参加パターン

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/react-native/examples/session-join-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/react-native/examples/session-join-pattern.md`

# セッション参加パターン

## フローリング

1. バックエンドサインビデオSDK JWT
2. App は、コンフィグに参加します。
3. アプリの呼び出し `joinSession` .
4. UI の状態はイベントコールバックによって運転されます。

## 最小形状

``````text
await zoom.joinSession({
  sessionName: 'my-session',
  token: '<VIDEO_SDK_JWT>',
  userName: 'Mobile User',
  audioOptions: { connect: true, mute: false },
  videoOptions: { localVideoOn: true },
  sessionIdleTimeoutMins: 40,
});
``````

---

<details>
<summary>原文を開く</summary>

````text
# Session Join Pattern

## Flow

1. Backend signs Video SDK JWT.
2. App builds join config.
3. App calls `joinSession`.
4. UI state is driven by event callbacks.

## Minimal shape

```ts
await zoom.joinSession({
  sessionName: 'my-session',
  token: '<VIDEO_SDK_JWT>',
  userName: 'Mobile User',
  audioOptions: { connect: true, mute: false },
  videoOptions: { localVideoOn: true },
  sessionIdleTimeoutMins: 40,
});
```
````

</details>
