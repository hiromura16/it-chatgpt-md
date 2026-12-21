# 映像SDK（Flutter）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/flutter/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/flutter/SKILL.md`

## 定義情報

- 登録名　`zoom-video-sdk-flutter`
用途
  Flutter 用のビデオ SDK をZoomします。Flutter でカスタムビデオセッションアプリを作成するときに使用します
  flutter_zoom_videosdk , イベント主導アーキテクチャ, セッションのライフサイクル処理, モバイル
  プラットフォームの統合パターン。
- 利用者による呼び出し　`false`
呼び出しの例
  - ビデオ sdk フラッタ
  - ZoomフラッタビデオSDK
  - フラッタビデオセッション
  - flutter_zoom_videosdk
  - Zoomカスタムビデオフラッタ
  - フラッタライブトランスクリプションZoom


# ZoomビデオSDK(フラッタ)

ZoomビデオSDKでカスタムリアルタイムのビデオセッション体験をビルドするFlutterアプリのこのスキルを使用します。

## クイックリンク

1. [ライフサイクルワークフロー](concepts/lifecycle-workflow.md) - 入口 -> 参加セッション -> メディア/コントロール → 出発 → クリーンアップ
2. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - ヘルパーベースAPI表面とイベントモデル
3. [高レベルシナリオ](concepts/high-level-scenarios.md) - 一般的な製品パターン
4. [セットアップガイド](examples/setup-guide.md) - パッケージのセットアップ+プラットフォームの前提条件
5. [セッション参加パターン](examples/session-join-pattern.md) - トークン化されたセッションが流れます
6. [イベントハンドリングパターン](examples/event-handling-pattern.md) - リスナーマッピングとアクションルーティング
7. [SKILL.md](SKILL.ja.md) - 完全なナビゲーション

## コアノート

- ビデオSDKセッションは、Zoom Meetingsではなくカスタムセッションです。
- SDK の認証サーバー側をキープし、バックエンドで JWT トークンを生成します。
- 統合は、イベント主導の強い; bind listener が初期に流れます。
- 機能サポートとエンメンバ名は、ラッパー/ネイティブバージョンでドリフトできます。

## 参考資料

- [フラッタ参照インデックス](references/flutter-reference.md)
- [モジュールマップ](references/module-map.md)
- [オフィシャルソース](references/official-sources.md)
- [予期しないと矛盾](troubleshooting/deprecated-and-contradictions.md)

## 関連スキル

- [zoom-video-sdk](../SKILL.ja.md)
- [zoom-oauth](../../oauth/SKILL.ja.md)
- [zoom-general](../../general/SKILL.ja.md)


## から合併 video-sdk/flutter/SKILL.md

# ZoomビデオSDKフラッタ - ドキュメントインデックス

## 詳細はこちら

1. [SKILL.md](SKILL.ja.md)
2. [ライフサイクルワークフロー](concepts/lifecycle-workflow.md)
3. [SDK 建築パターン](concepts/sdk-architecture-pattern.md)
4. [セットアップガイド](examples/setup-guide.md)

## コンセプト

- [ライフサイクルワークフロー](concepts/lifecycle-workflow.md)
- [SDK 建築パターン](concepts/sdk-architecture-pattern.md)
- [高レベルシナリオ](concepts/high-level-scenarios.md)

## 使用例

- [セットアップガイド](examples/setup-guide.md)
- [セッション参加パターン](examples/session-join-pattern.md)
- [イベントハンドリングパターン](examples/event-handling-pattern.md)

## 参考資料

- [フラッタ参照インデックス](references/flutter-reference.md)
- [モジュールマップ](references/module-map.md)
- [オフィシャルソース](references/official-sources.md)

## 問題への対処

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
name: zoom-video-sdk-flutter
description: |
  Zoom Video SDK for Flutter. Use when building custom video session apps in Flutter with
  flutter_zoom_videosdk, event-driven architecture, session lifecycle handling, and mobile
  platform integration patterns.
user-invocable: false
triggers:
  - video sdk flutter
  - zoom flutter video sdk
  - flutter video session
  - flutter_zoom_videosdk
  - zoom custom video flutter
  - flutter live transcription zoom
---

# Zoom Video SDK (Flutter)

Use this skill for Flutter apps that build custom real-time video session experiences with Zoom Video SDK.

## Quick Links

1. **[Lifecycle Workflow](concepts/lifecycle-workflow.md)** - init -> joinSession -> media/control -> leave -> cleanup
2. **[SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)** - helper-based API surface and event model
3. **[High-Level Scenarios](concepts/high-level-scenarios.md)** - common product patterns
4. **[Setup Guide](examples/setup-guide.md)** - package setup + platform prerequisites
5. **[Session Join Pattern](examples/session-join-pattern.md)** - tokenized session join flow
6. **[Event Handling Pattern](examples/event-handling-pattern.md)** - listener mapping and action routing
7. **[SKILL.md](SKILL.md)** - complete navigation

## Core Notes

- Video SDK sessions are custom sessions, not Zoom Meetings.
- Keep SDK credentials server-side; generate JWT token on backend.
- Integration is strongly event-driven; bind listener flows early.
- Feature support and enum names can drift by wrapper/native version.

## References

- [Flutter Reference Index](references/flutter-reference.md)
- [Module Map](references/module-map.md)
- [Official Sources](references/official-sources.md)
- [Deprecated and Contradictions](troubleshooting/deprecated-and-contradictions.md)

## Related Skills

- [zoom-video-sdk](../SKILL.md)
- [zoom-oauth](../../oauth/SKILL.md)
- [zoom-general](../../general/SKILL.md)


## Merged from video-sdk/flutter/SKILL.md

# Zoom Video SDK Flutter - Documentation Index

## Start Here

1. [SKILL.md](SKILL.md)
2. [Lifecycle Workflow](concepts/lifecycle-workflow.md)
3. [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)
4. [Setup Guide](examples/setup-guide.md)

## Concepts

- [Lifecycle Workflow](concepts/lifecycle-workflow.md)
- [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)
- [High-Level Scenarios](concepts/high-level-scenarios.md)

## Examples

- [Setup Guide](examples/setup-guide.md)
- [Session Join Pattern](examples/session-join-pattern.md)
- [Event Handling Pattern](examples/event-handling-pattern.md)

## References

- [Flutter Reference Index](references/flutter-reference.md)
- [Module Map](references/module-map.md)
- [Official Sources](references/official-sources.md)

## Troubleshooting

- [Common Issues](troubleshooting/common-issues.md)
- [Version Drift](troubleshooting/version-drift.md)
- [Deprecated and Contradictions](troubleshooting/deprecated-and-contradictions.md)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
