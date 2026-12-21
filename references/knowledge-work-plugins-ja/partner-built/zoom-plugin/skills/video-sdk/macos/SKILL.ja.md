# 映像SDK（macOS）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/macos/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/macos/SKILL.md`

## 定義情報

- 登録名　`zoom-video-sdk-macos`
用途
  macOS ネイティブデスクトップアプリ用のビデオ SDK をZoomします。カスタム macOS ビデオセッションを作成するときに使用します
  ネイティブUIコントロール、トークン化された結合、デスクトップ指向のメディア/デバイスワークフローで。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「ビデオSDK macos」
  - 「Zoomビデオマック」
  - 「macos カスタムビデオ」
  - 「マックデスクトップビデオSDK」
  - 「ビデオsdkココア」


# ZoomビデオSDK(macOS)

カスタム macOS デスクトップのビデオセッションアプリを作成するときにこのスキルを使用します。

## 詳細はこちら

1. [macos.md](macos.md)
2. [concepts/lifecycle-workflow.md](concepts/lifecycle-workflow.md)
3. [concepts/architecture.md](concepts/architecture.md)
4. [examples/session-join-pattern.md](examples/session-join-pattern.md)
5. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
6. [references/macos-reference-map.md](references/macos-reference-map.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
9. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## 主要ソース

- ドキュメント: https://developers.zoom.us/docs/video-sdk/macos/
- API リファレンス: https://marketplacefront.zoom.us/sdk/custom/macos/annotated.html
- 広いガイド: [../SKILL.md](../SKILL.ja.md)

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-video-sdk-macos
description: |
  Zoom Video SDK for macOS native desktop apps. Use when building custom macOS video sessions
  with native UI control, tokenized join, and desktop-oriented media/device workflows.
user-invocable: false
triggers:
  - "video sdk macos"
  - "zoom video mac"
  - "macos custom video"
  - "mac desktop video sdk"
  - "video sdk cocoa"
---

# Zoom Video SDK (macOS)

Use this skill when building custom macOS desktop video session apps.

## Start Here

1. [macos.md](macos.md)
2. [concepts/lifecycle-workflow.md](concepts/lifecycle-workflow.md)
3. [concepts/architecture.md](concepts/architecture.md)
4. [examples/session-join-pattern.md](examples/session-join-pattern.md)
5. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
6. [references/macos-reference-map.md](references/macos-reference-map.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
9. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## Key Sources

- Docs: https://developers.zoom.us/docs/video-sdk/macos/
- API reference: https://marketplacefront.zoom.us/sdk/custom/macos/annotated.html
- Broader guide: [../SKILL.md](../SKILL.md)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
