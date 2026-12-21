# 会議SDK（macOS）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/macos/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/macos/SKILL.md`

## 定義情報

- 登録名　`zoom-meeting-sdk-macos`
用途
  macOS ネイティブアプリ用のZoom会議 SDK。macOS でZoom会議を埋め込むときに使用します
  デフォルト/カスタム UI、PKCE + SDK のauth、ホストの開始/join フロー、デスクトップミーティング機能コントローラー。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「食用スドクマコス」
  - 「ZoomマックスSDK」
  - 「マック・スドク会議」
  - 「マックカスタムui」
  - "Mac デフォルト ui"
  - 「会議マック」の共同
  - 「会議のmacを始動」


# Zoom会議SDK(macOS)

組み込みZoom会議機能を備えたmacOSアプリを構築するときに、このスキルを使用します。

## 詳細はこちら

1. [macos.md](macos.md)
2. [concepts/lifecycle-workflow.md](concepts/lifecycle-workflow.md)
3. [concepts/architecture.md](concepts/architecture.md)
4. [examples/join-start-pattern.md](examples/join-start-pattern.md)
5. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
6. [references/macos-reference-map.md](references/macos-reference-map.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
9. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## 主要ソース

- ドキュメント: https://developers.zoom.us/docs/meeting-sdk/macos/
- API リファレンス: https://marketplacefront.zoom.us/sdk/meeting/macos/annotated.html
- 広いガイド: [../SKILL.md](../SKILL.ja.md)

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-meeting-sdk-macos
description: |
  Zoom Meeting SDK for macOS native apps. Use when embedding Zoom meetings in macOS with
  default/custom UI, PKCE + SDK auth, host start/join flows, and desktop meeting feature controllers.
user-invocable: false
triggers:
  - "meeting sdk macos"
  - "zoom macos sdk"
  - "mac sdk meeting"
  - "mac custom ui"
  - "mac default ui"
  - "join meeting mac"
  - "start meeting mac"
---

# Zoom Meeting SDK (macOS)

Use this skill when building macOS apps with embedded Zoom meeting capabilities.

## Start Here

1. [macos.md](macos.md)
2. [concepts/lifecycle-workflow.md](concepts/lifecycle-workflow.md)
3. [concepts/architecture.md](concepts/architecture.md)
4. [examples/join-start-pattern.md](examples/join-start-pattern.md)
5. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
6. [references/macos-reference-map.md](references/macos-reference-map.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
9. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## Key Sources

- Docs: https://developers.zoom.us/docs/meeting-sdk/macos/
- API reference: https://marketplacefront.zoom.us/sdk/meeting/macos/annotated.html
- Broader guide: [../SKILL.md](../SKILL.md)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
