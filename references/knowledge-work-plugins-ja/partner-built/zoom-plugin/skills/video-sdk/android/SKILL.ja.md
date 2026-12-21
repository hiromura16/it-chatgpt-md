# 映像SDK（Android）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/android/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/android/SKILL.md`

## 定義情報

- 登録名　`zoom-video-sdk-android`
用途
  Android ネイティブアプリ用のビデオ SDK をZoomします。カスタム Android ビデオ体験を作成するときに使用します
  UI の制御、セッショントークン、生メディアオプション、イベント主導の参加者状態をフル使用。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「ビデオSDKアンドロイド」
  - 「Zoomビデオアンドロイド」
  - "androidカスタムビデオ"
  - 「アンドロイドビデオセッション」


# ZoomビデオSDK(Android)

リアルタイムのビデオセッションでAndroidアプリをビルドするときに、このスキルを使用します。

## 詳細はこちら

1. [android.md](android.md)
2. [concepts/lifecycle-workflow.md](concepts/lifecycle-workflow.md)
3. [concepts/architecture.md](concepts/architecture.md)
4. [examples/session-join-pattern.md](examples/session-join-pattern.md)
5. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
6. [references/android-reference-map.md](references/android-reference-map.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
9. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## 主要ソース

- ドキュメント: https://developers.zoom.us/docs/video-sdk/android/
- API リファレンス: https://marketplacefront.zoom.us/sdk/custom/android/index.html
- 広いガイド: [../SKILL.md](../SKILL.ja.md)

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-video-sdk-android
description: |
  Zoom Video SDK for Android native apps. Use when building custom Android video experiences
  with full UI control, session tokens, raw media options, and event-driven participant state.
user-invocable: false
triggers:
  - "video sdk android"
  - "zoom video android"
  - "android custom video"
  - "android video session"
---

# Zoom Video SDK (Android)

Use this skill when building Android apps with custom real-time video sessions.

## Start Here

1. [android.md](android.md)
2. [concepts/lifecycle-workflow.md](concepts/lifecycle-workflow.md)
3. [concepts/architecture.md](concepts/architecture.md)
4. [examples/session-join-pattern.md](examples/session-join-pattern.md)
5. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
6. [references/android-reference-map.md](references/android-reference-map.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
9. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## Key Sources

- Docs: https://developers.zoom.us/docs/video-sdk/android/
- API reference: https://marketplacefront.zoom.us/sdk/custom/android/index.html
- Broader guide: [../SKILL.md](../SKILL.md)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
