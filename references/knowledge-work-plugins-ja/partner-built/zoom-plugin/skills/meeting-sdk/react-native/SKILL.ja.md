# 会議SDK（React Native）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/react-native/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/react-native/SKILL.md`

## 定義情報

- 登録名　`zoom-meeting-sdk-react-native`
- 用途　Zoomイン・ネイティブのためのミーティングSDK。 Zoomオン/ミーティングSDK-リラクティブ、JWTのauth、参加/スタートフロー、プラットフォームのセットアップ、およびネイティブブリッジトラブルシューティングで、React Native iOS/AndroidアプリにZoom会議を埋め込むときに使用します。
- 利用者による呼び出し　`false`
呼び出しの例
  - ネイティブミーティングsdkを反応させる
  - zoom はネイティブ反応します
  - meetingsdk-react-native
  - ネイティブで会議に参加
  - zakとのミーティングを開始
  - ZoomモバイルSDKラッパー


# Zoom会議SDK(React Native)

埋め込まれたZoom会議の結合/開始の流れを必要とする React Native アプリをビルドするときに、このスキルを使用します。

## クイックリンク

1. [ライフサイクルワークフロー](concepts/lifecycle-workflow.md) - init -> auth -> 参加/スタート -> ミーティング-> クリーンアップ
2. [建築設計](concepts/architecture.md) - JSラッパー、ネイティブブリッジ、iOS/Android SDKレイヤー
3. [高レベルシナリオ](concepts/high-level-scenarios.md) - 実用的製品パターン
4. [セットアップガイド](examples/setup-guide.md) - パッケージ+プラットフォームの要件をインストール
5. [会議パターンに参加する](examples/join-meeting-pattern.md) - JWT + ミーティング番号 + パスワード
6. [会議パターンの開始](examples/start-meeting-pattern.md) - ZAK ベースのホストの起動
7. [SKILL.md](SKILL.ja.md) - 完全なナビゲーション

## コア API (Wrapper)

`@zoom/meetingsdk-react-native` ラップパー表面から:

- `initSDK(config)`
- `isInitialized()`
- `updateMeetingSetting(config)`
- `joinMeeting(config)`
- `startMeeting(config)`
- `cleanup()`

参照: [Wrapper API の](references/wrapper-api.md)

## 重要なメモ

- ネイティブiOS/Android Meeting SDK の依存関係が設定されているまま必要です。
- `joinMeeting` と `startMeeting` ネイティブレイヤーから数値ステータス/エラーコードを返します。
- ホスト開始フローの場合は、`zoomAccessToken`(ZAK)を渡します。
- バックエンドでJWT生成を続け、アプリ内でSDKの秘密を埋め込むことはありません。
- 現在のドキュメントは React ネイティブがサポートするので、 `0.75.4` ; 万博はサポートされていません。

## プラットフォームガイド

- [iOS セットアップ](references/ios-setup.md) - Podfile、オプションのReplayKit/appグループフィールド
- [アンドロイドセットアップ](references/android-setup.md) - グレードル依存性+オプションマッピング
- [ネイティブブリッジノート](references/native-bridge-notes.md) - 行動の違いとゲッチャ

## 問題への対処

- [よくある問題](troubleshooting/common-issues.md)
- [バージョンドリフト](troubleshooting/version-drift.md)
- [Deprecated/Contradictions](troubleshooting/deprecated-and-contradictions.md)

## 関連スキル

- [zoom-meeting-sdk](../SKILL.ja.md) - 親会議SDKハブ
- [zoom-oauth](../../oauth/SKILL.ja.md) - auth フローとトークン管理
- [zoom-general](../../general/SKILL.ja.md) - 製品のアーキテクチャの決定

## ドキュメントインデックス

### 詳細はこちら

1. [SKILL.md](SKILL.ja.md)
2. [ライフサイクルワークフロー](concepts/lifecycle-workflow.md)
3. [建築設計](concepts/architecture.md)
4. [セットアップガイド](examples/setup-guide.md)

### コンセプト

- [ライフサイクルワークフロー](concepts/lifecycle-workflow.md)
- [建築設計](concepts/architecture.md)
- [Auth とトークンモデル](concepts/auth-and-token-model.md)
- [高レベルシナリオ](concepts/high-level-scenarios.md)

### 使用例

- [セットアップガイド](examples/setup-guide.md)
- [会議パターンに参加する](examples/join-meeting-pattern.md)
- [会議パターンの開始](examples/start-meeting-pattern.md)
- [提供者ホック パターン](examples/provider-hook-pattern.md)

### 参考資料

- [Wrapper API の](references/wrapper-api.md)
- [アンドロイドセットアップ](references/android-setup.md)
- [iOS セットアップ](references/ios-setup.md)
- [ネイティブブリッジノート](references/native-bridge-notes.md)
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
name: zoom-meeting-sdk-react-native
description: Zoom Meeting SDK for React Native. Use when embedding Zoom meetings in React Native iOS/Android apps with @zoom/meetingsdk-react-native, JWT auth, join/start flows, platform setup, and native bridge troubleshooting.
user-invocable: false
triggers:
  - react native meeting sdk
  - zoom react native
  - meetingsdk-react-native
  - join meeting in react native
  - start meeting with zak
  - zoom mobile sdk wrapper
---

# Zoom Meeting SDK (React Native)

Use this skill when building React Native apps that need embedded Zoom meeting join/start flows.

## Quick Links

1. **[Lifecycle Workflow](concepts/lifecycle-workflow.md)** - init -> auth -> join/start -> in-meeting -> cleanup
2. **[Architecture](concepts/architecture.md)** - JS wrapper, native bridge, iOS/Android SDK layers
3. **[High-Level Scenarios](concepts/high-level-scenarios.md)** - practical product patterns
4. **[Setup Guide](examples/setup-guide.md)** - install package + platform requirements
5. **[Join Meeting Pattern](examples/join-meeting-pattern.md)** - JWT + meetingNumber + password
6. **[Start Meeting Pattern](examples/start-meeting-pattern.md)** - ZAK-based host start
7. **[SKILL.md](SKILL.md)** - full navigation

## Core APIs (Wrapper)

From `@zoom/meetingsdk-react-native` wrapper surface:

- `initSDK(config)`
- `isInitialized()`
- `updateMeetingSetting(config)`
- `joinMeeting(config)`
- `startMeeting(config)`
- `cleanup()`

See: **[Wrapper API](references/wrapper-api.md)**

## Critical Notes

- You still need native iOS/Android Meeting SDK dependencies configured.
- `joinMeeting` and `startMeeting` return numeric status/error codes from native layer.
- For host start flow, pass `zoomAccessToken` (ZAK).
- Keep JWT generation on backend, never embed SDK secret in app.
- Current docs note React Native support up to `0.75.4`; Expo is not supported.

## Platform Guides

- **[iOS Setup](references/ios-setup.md)** - Podfile, optional ReplayKit/app group fields
- **[Android Setup](references/android-setup.md)** - Gradle dependency + options mapping
- **[Native Bridge Notes](references/native-bridge-notes.md)** - behavior differences and gotchas

## Troubleshooting

- **[Common Issues](troubleshooting/common-issues.md)**
- **[Version Drift](troubleshooting/version-drift.md)**
- **[Deprecated/Contradictions](troubleshooting/deprecated-and-contradictions.md)**

## Related Skills

- **[zoom-meeting-sdk](../SKILL.md)** - parent Meeting SDK hub
- **[zoom-oauth](../../oauth/SKILL.md)** - auth flow and token management
- **[zoom-general](../../general/SKILL.md)** - cross-product architecture decisions

## Documentation Index

### Start Here

1. [SKILL.md](SKILL.md)
2. [Lifecycle Workflow](concepts/lifecycle-workflow.md)
3. [Architecture](concepts/architecture.md)
4. [Setup Guide](examples/setup-guide.md)

### Concepts

- [Lifecycle Workflow](concepts/lifecycle-workflow.md)
- [Architecture](concepts/architecture.md)
- [Auth and Token Model](concepts/auth-and-token-model.md)
- [High-Level Scenarios](concepts/high-level-scenarios.md)

### Examples

- [Setup Guide](examples/setup-guide.md)
- [Join Meeting Pattern](examples/join-meeting-pattern.md)
- [Start Meeting Pattern](examples/start-meeting-pattern.md)
- [Provider Hook Pattern](examples/provider-hook-pattern.md)

### References

- [Wrapper API](references/wrapper-api.md)
- [Android Setup](references/android-setup.md)
- [iOS Setup](references/ios-setup.md)
- [Native Bridge Notes](references/native-bridge-notes.md)
- [Official Sources](references/official-sources.md)

### Troubleshooting

- [Common Issues](troubleshooting/common-issues.md)
- [Version Drift](troubleshooting/version-drift.md)
- [Deprecated and Contradictions](troubleshooting/deprecated-and-contradictions.md)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
