# 映像SDK（React Native）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/react-native/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/react-native/SKILL.md`

## 定義情報

- 登録名　`zoom-video-sdk-react-native`
用途
  ZoomビデオSDKはReact Nativeの対象となります。カスタムモバイル動画セッション体験をビルドする際に利用します
  @zoom/react-native-videosdk、イベントリスナー、ヘルパーベースのAPI、JWTトークンのバックエンドフロー。
- 利用者による呼び出し　`false`
呼び出しの例
  - ネイティブビデオsdkを反応させる
  - zoom はネイティブビデオの sdk を反応させます
  - 映像制作:@zoom/react-native-videosdk
  - カスタムビデオはネイティブ反応
  - ネイティブセッションの呼び出し
  - zoom videodk はネイティブ反応


# ZoomビデオSDK(React Native)

ZoomビデオSDKを使用して、完全なカスタムビデオセッションエクスペリエンスを必要とするReact Nativeアプリのこのスキルを使用します。

## クイックリンク

1. [ライフサイクルワークフロー](concepts/lifecycle-workflow.md) - 入口 -> リスナー → 参加 -> ヘルパー → 退去 → クリーンアップ
2. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - プロバイダー+ヘルパーモデル
3. [高レベルシナリオ](concepts/high-level-scenarios.md) - 一般的なモバイル製品パターン
4. [セットアップガイド](examples/setup-guide.md) - パッケージ+プラットフォームのセットアップベースライン
5. [セッション参加パターン](examples/session-join-pattern.md) - トークン化された結合フロー
6. [イベントハンドリングパターン](examples/event-handling-pattern.md) - ステートルーティングのイベントリスナー
7. [SKILL.md](SKILL.ja.md) - 完全なナビゲーション

## コアノート

- ビデオSDKセッションは、ミーティングをZoomしたり、セッショントークンを使用することはありません。
- JWT世代は、バックエンド側を留まなければなりません。
- Wrapper はヘルパーヘビー ( audio/video/chat/share/recording/transcription など) です。
- 堅牢なUI状態にイベント主導のデザインが必要です。

## 参考資料

- [React ネイティブリファレンスインデックス](references/react-native-reference.md)
- [モジュールマップ](references/module-map.md)
- [オフィシャルソース](references/official-sources.md)
- [予期しないと矛盾](troubleshooting/deprecated-and-contradictions.md)

## 関連スキル

- [zoom-video-sdk](../SKILL.ja.md)
- [zoom-oauth](../../oauth/SKILL.ja.md)
- [zoom-general](../../general/SKILL.ja.md)

## ドキュメントインデックス

### 詳細はこちら

1. [SKILL.md](SKILL.ja.md)
2. [ライフサイクルワークフロー](concepts/lifecycle-workflow.md)
3. [SDK 建築パターン](concepts/sdk-architecture-pattern.md)
4. [セットアップガイド](examples/setup-guide.md)

### コンセプト

- [ライフサイクルワークフロー](concepts/lifecycle-workflow.md)
- [SDK 建築パターン](concepts/sdk-architecture-pattern.md)
- [高レベルシナリオ](concepts/high-level-scenarios.md)

### 使用例

- [セットアップガイド](examples/setup-guide.md)
- [セッション参加パターン](examples/session-join-pattern.md)
- [イベントハンドリングパターン](examples/event-handling-pattern.md)

### 参考資料

- [React ネイティブリファレンスインデックス](references/react-native-reference.md)
- [モジュールマップ](references/module-map.md)
- [オフィシャルソース](references/official-sources.md)

### 問題への対処

- [よくある問題](troubleshooting/common-issues.md)
- [バージョンドリフト](troubleshooting/version-drift.md)
- [予期しないと矛盾](troubleshooting/deprecated-and-contradictions.md)

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-video-sdk-react-native
description: |
  Zoom Video SDK for React Native. Use when building custom mobile video session experiences
  with @zoom/react-native-videosdk, event listeners, helper-based APIs, and backend JWT token flows.
user-invocable: false
triggers:
  - react native video sdk
  - zoom react native video sdk
  - "@zoom/react-native-videosdk"
  - custom video react native
  - react native session join
  - zoom videosdk react native
---

# Zoom Video SDK (React Native)

Use this skill for React Native apps that need fully custom video session experiences using Zoom Video SDK.

## Quick Links

1. **[Lifecycle Workflow](concepts/lifecycle-workflow.md)** - init -> listeners -> join -> helpers -> leave -> cleanup
2. **[SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)** - provider + helper model
3. **[High-Level Scenarios](concepts/high-level-scenarios.md)** - common mobile product patterns
4. **[Setup Guide](examples/setup-guide.md)** - package + platform setup baseline
5. **[Session Join Pattern](examples/session-join-pattern.md)** - tokenized join flow
6. **[Event Handling Pattern](examples/event-handling-pattern.md)** - event listener to state routing
7. **[SKILL.md](SKILL.md)** - complete navigation

## Core Notes

- Video SDK sessions are not Zoom Meetings and use session tokens.
- JWT generation must stay backend-side.
- Wrapper is helper-heavy (audio/video/chat/share/recording/transcription, etc.).
- Event-driven design is required for robust UI state.

## References

- [React Native Reference Index](references/react-native-reference.md)
- [Module Map](references/module-map.md)
- [Official Sources](references/official-sources.md)
- [Deprecated and Contradictions](troubleshooting/deprecated-and-contradictions.md)

## Related Skills

- [zoom-video-sdk](../SKILL.md)
- [zoom-oauth](../../oauth/SKILL.md)
- [zoom-general](../../general/SKILL.md)

## Documentation Index

### Start Here

1. [SKILL.md](SKILL.md)
2. [Lifecycle Workflow](concepts/lifecycle-workflow.md)
3. [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)
4. [Setup Guide](examples/setup-guide.md)

### Concepts

- [Lifecycle Workflow](concepts/lifecycle-workflow.md)
- [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)
- [High-Level Scenarios](concepts/high-level-scenarios.md)

### Examples

- [Setup Guide](examples/setup-guide.md)
- [Session Join Pattern](examples/session-join-pattern.md)
- [Event Handling Pattern](examples/event-handling-pattern.md)

### References

- [React Native Reference Index](references/react-native-reference.md)
- [Module Map](references/module-map.md)
- [Official Sources](references/official-sources.md)

### Troubleshooting

- [Common Issues](troubleshooting/common-issues.md)
- [Version Drift](troubleshooting/version-drift.md)
- [Deprecated and Contradictions](troubleshooting/deprecated-and-contradictions.md)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
