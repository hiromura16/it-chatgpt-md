# React ネイティブビデオセッション

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/react-native-video-sessions.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/react-native-video-sessions.md`

# React ネイティブビデオセッション

React Native でカスタムモバイルビデオセッション製品にこのフローを使用します。

## 使用する場面

- 完全なカスタムUX(Zoom Meeting UIではありません)が必要です。
- iOS/Androidアプリは、 `@zoom/react-native-videosdk` を使って作成します。
- ヘルパーベースの機能が必要です。 chat/share/recording/transcription.

## スキルチェーン

1. [video-sdk/react-native](../../video-sdk/react-native/SKILL.ja.md)
2. [zoom-oauth](../../oauth/SKILL.ja.md)

## 典型的な流れ

1. バックエンドサイン ショートライブビデオSDK JWT
2. SDK プロバイダとリスナーを初期化
3. App は、トークセッションにトークセッションを設定しました。
4. ヘルパー API とイベントベースの UI ステートをアプリでドライブします。
5. アプリはセッションを離れ、リソースをクリーンアップします。

## 参考資料

- [ネイティブビデオSDKスキルを反応させる](../../video-sdk/react-native/SKILL.ja.md)
- [ライフサイクルワークフロー](../../video-sdk/react-native/concepts/lifecycle-workflow.md)
- [セッション参加パターン](../../video-sdk/react-native/examples/session-join-pattern.md)

---

<details>
<summary>原文を開く</summary>

````text
# React Native Video Sessions

Use this flow for custom mobile video session products in React Native.

## When to Use

- You need full custom UX (not Zoom Meeting UI).
- You are building iOS/Android apps using `@zoom/react-native-videosdk`.
- You need helper-based features such as chat/share/recording/transcription.

## Skill Chain

1. [video-sdk/react-native](../../video-sdk/react-native/SKILL.md)
2. [zoom-oauth](../../oauth/SKILL.md)

## Typical Flow

1. Backend signs short-lived Video SDK JWT.
2. App initializes SDK provider and listeners.
3. App joins session with tokenized config.
4. App drives helper APIs and event-based UI state.
5. App leaves session and cleans up resources.

## References

- [React Native Video SDK Skill](../../video-sdk/react-native/SKILL.md)
- [Lifecycle Workflow](../../video-sdk/react-native/concepts/lifecycle-workflow.md)
- [Session Join Pattern](../../video-sdk/react-native/examples/session-join-pattern.md)
````

</details>
