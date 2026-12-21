# 会議SDK（Electron）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/electron/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/electron/SKILL.md`

## 定義情報

- 登録名　`zoom-meeting-sdk-electron`
用途
  電子デスクトップアプリケーション用のZoom会議SDK。電子アプリでZoom会議を埋め込むときに使用します
  Node addon wrapper、JWT auth、join/start flows、設定コントローラー、および生データ統合。
- 利用者による呼び出し　`false`
呼び出しの例
  - 電子会議 sdk
  - Zoom会議sdk電子
  - 電子にZoomイン
  - 電子Zoomボット
  - Zoomノードアドオン
  - Zoom生データ電子


# Zoom会議SDK(電子)

Zoom会議SDK機能を電子ラッパーで埋め込む電子デスクトップアプリを構築する際のこのスキルを使用します。

## 詳細はこちら

1. [ライフサイクルワークフロー](concepts/lifecycle-workflow.md) - init -> auth -> 参加/スタート -> ミーティング-> クリーンアップ
2. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - service/controller/event エレクトロンモデル
3. [セットアップガイド](examples/setup-guide.md) 依存性と期待を築き、
4. [認証パターン](examples/authentication-pattern.md) - SDK JWT の生成とユースコールバック
5. [会議パターンに参加する](examples/join-meeting-pattern.md) - 会議の実行フローの開始/ジョイント
6. [SKILL.md](SKILL.ja.md) - 完全なナビゲーション

## コアノート

- ノードアドオンブリッジでネイティブミーティングSDKの上に電子ラッパーが構築されています。
- SDK キー/シークレットサーバー側をキー/シークレットし、バックエンドでSDK JWTを生成します。
- 機能サポートはプラットフォーム/バージョンによって異なります。実装前にモジュールのドキュメントを確認してください。
- 生データとIPCパターンは、生産におけるセキュリティの確保を明示的に要求します。

## 参考資料

- [電子APIリファレンスインデックス](references/electron-reference.md)
- [モジュールマップ](references/module-map.md)
- [予期しないと矛盾](troubleshooting/deprecated-and-contradictions.md)

## 関連スキル

- [zoom-meeting-sdk](../SKILL.ja.md)
- [zoom-oauth](../../oauth/SKILL.ja.md)
- [zoom-general](../../general/SKILL.ja.md)


## から合併 meeting-sdk/electron/SKILL.md

# Zoom会議SDK 電子ドキュメントインデックス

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
- [認証パターン](examples/authentication-pattern.md)
- [会議パターンに参加する](examples/join-meeting-pattern.md)
- [未加工データ パターン](examples/raw-data-pattern.md)

## 参考資料

- [電子APIリファレンス](references/electron-reference.md)
- [モジュールマップ](references/module-map.md)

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
name: zoom-meeting-sdk-electron
description: |
  Zoom Meeting SDK for Electron desktop applications. Use when embedding Zoom meetings in an Electron app
  with the Node addon wrapper, JWT auth, join/start flows, settings controllers, and raw data integration.
user-invocable: false
triggers:
  - electron meeting sdk
  - zoom meeting sdk electron
  - embed zoom in electron
  - electron zoom bot
  - zoom node addon
  - zoom raw data electron
---

# Zoom Meeting SDK (Electron)

Use this skill when building Electron desktop apps that embed Zoom Meeting SDK capabilities through the Electron wrapper.

## Start Here

1. **[Lifecycle Workflow](concepts/lifecycle-workflow.md)** - init -> auth -> join/start -> in-meeting -> cleanup
2. **[SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)** - service/controller/event model in Electron
3. **[Setup Guide](examples/setup-guide.md)** - dependency and build expectations
4. **[Authentication Pattern](examples/authentication-pattern.md)** - SDK JWT generation and auth callbacks
5. **[Join Meeting Pattern](examples/join-meeting-pattern.md)** - start/join meeting execution flow
6. **[SKILL.md](SKILL.md)** - full navigation

## Core Notes

- Electron wrapper is built on top of native Meeting SDK with Node addon bridges.
- Keep SDK key/secret server-side; generate SDK JWT on backend.
- Feature support differs by platform/version; check module docs before implementation.
- Raw data and IPC patterns require explicit security hardening in production.

## References

- [Electron API Reference Index](references/electron-reference.md)
- [Module Map](references/module-map.md)
- [Deprecated and Contradictions](troubleshooting/deprecated-and-contradictions.md)

## Related Skills

- [zoom-meeting-sdk](../SKILL.md)
- [zoom-oauth](../../oauth/SKILL.md)
- [zoom-general](../../general/SKILL.md)


## Merged from meeting-sdk/electron/SKILL.md

# Zoom Meeting SDK Electron - Documentation Index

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
- [Authentication Pattern](examples/authentication-pattern.md)
- [Join Meeting Pattern](examples/join-meeting-pattern.md)
- [Raw Data Pattern](examples/raw-data-pattern.md)

## References

- [Electron API Reference](references/electron-reference.md)
- [Module Map](references/module-map.md)

## Troubleshooting

- [Common Issues](troubleshooting/common-issues.md)
- [Version Drift](troubleshooting/version-drift.md)
- [Deprecated and Contradictions](troubleshooting/deprecated-and-contradictions.md)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
