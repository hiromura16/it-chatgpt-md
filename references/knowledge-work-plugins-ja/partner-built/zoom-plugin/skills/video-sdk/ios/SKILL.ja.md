# 映像SDK（iOS）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/ios/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/ios/SKILL.md`

## 定義情報

- 登録名　`zoom-video-sdk-ios`
用途
  iOSネイティブアプリ用のビデオSDKをZoomします。カスタムiOSのビデオセッションを作成するときに使用します
  UI の制御、トークンベースのセッションのオース、イベント主導のメディア/参加者フロー。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「ビデオsdk ios」
  - 「Zoomビデオ ios」
  - 「ios カスタムビデオ」
  - 「xcframeworkビデオsdk」
  - 「ios ビデオセッション」


# ZoomビデオSDK(iOS)

カスタムiOSのビデオセッション体験を作成するときにこのスキルを使用します。

## 詳細はこちら

1. [ios.md](ios.md)
2. [concepts/lifecycle-workflow.md](concepts/lifecycle-workflow.md)
3. [concepts/architecture.md](concepts/architecture.md)
4. [examples/session-join-pattern.md](examples/session-join-pattern.md)
5. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
6. [references/ios-reference-map.md](references/ios-reference-map.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
9. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## 主要ソース

- ドキュメント: https://developers.zoom.us/docs/video-sdk/ios/
- API リファレンス: https://marketplacefront.zoom.us/sdk/custom/ios/annotated.html
- 広いガイド: [../SKILL.md](../SKILL.ja.md)

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-video-sdk-ios
description: |
  Zoom Video SDK for iOS native apps. Use when building custom iOS video sessions with
  full UI control, token-based session auth, and event-driven media/participant flows.
user-invocable: false
triggers:
  - "video sdk ios"
  - "zoom video ios"
  - "ios custom video"
  - "xcframework video sdk"
  - "ios video session"
---

# Zoom Video SDK (iOS)

Use this skill when building custom iOS video session experiences.

## Start Here

1. [ios.md](ios.md)
2. [concepts/lifecycle-workflow.md](concepts/lifecycle-workflow.md)
3. [concepts/architecture.md](concepts/architecture.md)
4. [examples/session-join-pattern.md](examples/session-join-pattern.md)
5. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
6. [references/ios-reference-map.md](references/ios-reference-map.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
9. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## Key Sources

- Docs: https://developers.zoom.us/docs/video-sdk/ios/
- API reference: https://marketplacefront.zoom.us/sdk/custom/ios/annotated.html
- Broader guide: [../SKILL.md](../SKILL.md)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
