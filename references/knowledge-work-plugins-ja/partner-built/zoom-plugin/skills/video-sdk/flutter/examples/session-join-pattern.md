# セッション参加パターン

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/flutter/examples/session-join-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/flutter/examples/session-join-pattern.md`

# セッション参加パターン

## フローリング

1. バックエンドサイン ビデオSDKセッショントークン。
2. アプリは `JoinSessionConfig` を作成します。
3. アプリの呼び出し `joinSession` .
4. UIはセッション/ユーザーイベントコールバックに反応します。

## 最小形状

``````text
final joinConfig = JoinSessionConfig(
  sessionName: 'my-session',
  token: '<VIDEO_SDK_JWT>',
  userName: 'Mobile User',
  audioOptions: {'connect': true, 'mute': true},
  videoOptions: {'localVideoOn': true},
);
await zoom.joinSession(joinConfig);
``````

---

<details>
<summary>原文を開く</summary>

````text
# Session Join Pattern

## Flow

1. Backend signs Video SDK session token.
2. App creates `JoinSessionConfig`.
3. App calls `joinSession`.
4. UI reacts to session/user event callbacks.

## Minimal shape

```dart
final joinConfig = JoinSessionConfig(
  sessionName: 'my-session',
  token: '<VIDEO_SDK_JWT>',
  userName: 'Mobile User',
  audioOptions: {'connect': true, 'mute': true},
  videoOptions: {'localVideoOn': true},
);
await zoom.joinSession(joinConfig);
```
````

</details>
