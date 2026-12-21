# 映像SDK（Unity）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/unity/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/unity/SKILL.md`

## 定義情報

- 登録名　`zoom-video-sdk-unity`
用途
  Unity のラッパー統合用のZoomビデオ SDK。カスタム Unity ベースのビルド時に使用
  ビデオセッション体験とUnityシーン/UI状態をビデオSDKイベントにマッピング。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「ビデオsdk unity」
  - 「Zoomイン ユニリー sdk」
  - 「unity カスタム ビデオ」
  - 「unity ビデオセッション」
  - 「unity ビデオ ラップパー」


# ZoomビデオSDK(Unity)

ZoomビデオSDKラッパーAPIを統合したUnityアプリを作成する際のこのスキルを使用します。

## 詳細はこちら

1. [unity.md](unity.md)
2. [concepts/lifecycle-workflow.md](concepts/lifecycle-workflow.md)
3. [concepts/architecture.md](concepts/architecture.md)
4. [examples/session-join-pattern.md](examples/session-join-pattern.md)
5. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
6. [references/unity-reference-map.md](references/unity-reference-map.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
9. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## 主要ソース

- ドキュメント: https://developers.zoom.us/docs/video-sdk/unity/
- API リファレンス: https://marketplacefront.zoom.us/sdk/custom/unity/index.html
- 広いガイド: [../SKILL.md](../SKILL.ja.md)

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-video-sdk-unity
description: |
  Zoom Video SDK for Unity wrapper integrations. Use when building custom Unity-based
  video session experiences and mapping Unity scene/UI state to Video SDK events.
user-invocable: false
triggers:
  - "video sdk unity"
  - "zoom unity sdk"
  - "unity custom video"
  - "unity video session"
  - "unity video wrapper"
---

# Zoom Video SDK (Unity)

Use this skill when building Unity apps that integrate Zoom Video SDK wrapper APIs.

## Start Here

1. [unity.md](unity.md)
2. [concepts/lifecycle-workflow.md](concepts/lifecycle-workflow.md)
3. [concepts/architecture.md](concepts/architecture.md)
4. [examples/session-join-pattern.md](examples/session-join-pattern.md)
5. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
6. [references/unity-reference-map.md](references/unity-reference-map.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
9. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## Key Sources

- Docs: https://developers.zoom.us/docs/video-sdk/unity/
- API reference: https://marketplacefront.zoom.us/sdk/custom/unity/index.html
- Broader guide: [../SKILL.md](../SKILL.md)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
