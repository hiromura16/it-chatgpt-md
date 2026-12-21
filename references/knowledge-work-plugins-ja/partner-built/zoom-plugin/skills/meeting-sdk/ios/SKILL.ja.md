# 会議SDK（iOS）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/ios/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/ios/SKILL.md`

## 定義情報

- 登録名　`zoom-meeting-sdk-ios`
用途
  iOSネイティブアプリ用のZoom Meeting SDK。iOSでZoomミーティングを埋め込むときに使用します
  デフォルト/カスタム UI、PKCE + SDK のauth、ZAK でホスト開始し、モバイルライフサイクル処理。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「食用sdk ios」
  - 「ZoomオオスSDK」
  - 「モバイルrtc ios」
  - "ios デフォルト ui"
  - "ios カスタムui"
  - 「ミーティング ios」
  - 「ミーティングのiosを始動」


# Zoom会議SDK(iOS)

埋め込まれたZoom会議機能を使用してiOSアプリを構築するときにこのスキルを使用します。

## 詳細はこちら

1. [ios.md](ios.md)
2. [concepts/lifecycle-workflow.md](concepts/lifecycle-workflow.md)
3. [concepts/architecture.md](concepts/architecture.md)
4. [examples/join-start-pattern.md](examples/join-start-pattern.md)
5. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
6. [references/ios-reference-map.md](references/ios-reference-map.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
9. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## 主要ソース

- ドキュメント: https://developers.zoom.us/docs/meeting-sdk/ios/
- API リファレンス: https://marketplacefront.zoom.us/sdk/meeting/ios/annotated.html
- 広いガイド: [../SKILL.md](../SKILL.ja.md)

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-meeting-sdk-ios
description: |
  Zoom Meeting SDK for iOS native apps. Use when embedding Zoom meetings in iOS with
  default/custom UI, PKCE + SDK auth, host start with ZAK, and mobile lifecycle handling.
user-invocable: false
triggers:
  - "meeting sdk ios"
  - "zoom ios sdk"
  - "mobilertc ios"
  - "ios default ui"
  - "ios custom ui"
  - "join meeting ios"
  - "start meeting ios"
---

# Zoom Meeting SDK (iOS)

Use this skill when building iOS apps with embedded Zoom meeting capabilities.

## Start Here

1. [ios.md](ios.md)
2. [concepts/lifecycle-workflow.md](concepts/lifecycle-workflow.md)
3. [concepts/architecture.md](concepts/architecture.md)
4. [examples/join-start-pattern.md](examples/join-start-pattern.md)
5. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
6. [references/ios-reference-map.md](references/ios-reference-map.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
9. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## Key Sources

- Docs: https://developers.zoom.us/docs/meeting-sdk/ios/
- API reference: https://marketplacefront.zoom.us/sdk/meeting/ios/annotated.html
- Broader guide: [../SKILL.md](../SKILL.md)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
