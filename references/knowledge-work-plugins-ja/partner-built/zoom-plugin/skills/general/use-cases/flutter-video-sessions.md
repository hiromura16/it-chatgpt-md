# フラッタビデオセッション

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/flutter-video-sessions.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/flutter-video-sessions.md`

# フラッタビデオセッション

フラッタモバイルアプリでカスタムリアルタイムのビデオセッションを作成するときにこのフローを使用します。

## 使用する場面

- UI/UX(Zoom Meeting UI) を完全に制御する必要があります。
- Flutter で iOS/Android モバイルセッション体験をビルドします。
- チャット、共有、録音、またはトランスクリプションなどのヘルパー主導の機能が必要です。

## スキルチェーン

1. [video-sdk/flutter](../../video-sdk/flutter/SKILL.ja.md)
2. [zoom-oauth](../../oauth/SKILL.ja.md)

## 典型的な流れ

1. バックエンドサイン ショートライブビデオSDK JWT
2. Flutter アプリは、イベントリスナーを初期化し、イベントリスナーをバインドします。
3. アプリはセッションに参加し、メディア/ヘルパーをアクティブにします。
4. アプリの葉を取り除き、明示的に清掃します。

## 参考資料

- [フラッタビデオSDKスキル](../../video-sdk/flutter/SKILL.ja.md)
- [ライフサイクルワークフロー](../../video-sdk/flutter/concepts/lifecycle-workflow.md)
- [セッション参加パターン](../../video-sdk/flutter/examples/session-join-pattern.md)

---

<details>
<summary>原文を開く</summary>

````text
# Flutter Video Sessions

Use this flow when you are building custom real-time video sessions in a Flutter mobile app.

## When to Use

- You need full control over UI/UX (not Zoom Meeting UI).
- You are building iOS/Android mobile session experiences in Flutter.
- You need helper-driven features such as chat, share, recording, or transcription.

## Skill Chain

1. [video-sdk/flutter](../../video-sdk/flutter/SKILL.md)
2. [zoom-oauth](../../oauth/SKILL.md)

## Typical Flow

1. Backend signs short-lived Video SDK JWT.
2. Flutter app initializes SDK and binds event listeners.
3. App joins session and activates media/helpers.
4. App leaves and cleans up explicitly.

## References

- [Flutter Video SDK Skill](../../video-sdk/flutter/SKILL.md)
- [Lifecycle Workflow](../../video-sdk/flutter/concepts/lifecycle-workflow.md)
- [Session Join Pattern](../../video-sdk/flutter/examples/session-join-pattern.md)
````

</details>
