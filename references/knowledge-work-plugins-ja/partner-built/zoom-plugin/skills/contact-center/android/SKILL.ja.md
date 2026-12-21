# コンタクトセンター（Android）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/android/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/android/SKILL.md`

## 定義情報

- 登録名　`contact-center/android`
- 用途　「ZoomコンタクトセンターSDK for Android」。ネイティブAndroid chat/video/ZVA/scheduledコールバック統合、キャンペーンモード、サービスライフサイクル、および再結合処理に使用します。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「コンタクトセンターアンドロイド」
  - 「zccアンドロイド」
  - 「zoomccinterfaceアンドロイド」
  - 「zoomccchatservice」の動画
  - "zoomccvideoservice" の動画サービス
  - 「releasezoomccservice」リリース
  - 「アンドロイドが再結合する」


# ZoomコンタクトセンターSDK - Android

公式の文書:
- https://developers.zoom.us/docs/contact-center/android/
- https://marketplacefront.zoom.us/sdk/contact/android/index.html

## クイックリンク

1. [concepts/sdk-lifecycle.md](concepts/sdk-lifecycle.md)
2. [examples/service-patterns.md](examples/service-patterns.md)
3. [references/android-reference-map.md](references/android-reference-map.md)
4. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## SDK 表面概要

- SDK マネージャー: `ZoomCCInterface`
- チャネル サービス:
- `getZoomCCChatService()`
- `getZoomCCVideoService()`
- `getZoomCCZVAService()`
- `getZoomCCScheduledCallbackService()`
- ウェブキャンペーンサービスやキャンペーンメタデータによるキャンペーンサポート

## 堅いガードレール

- SDK の初期化 `Application.onCreate` .
- チャンネル + 識別子を定義するには、`ZoomCCItem` を使用します。
- 用途 `entryId` for chat/video/ZVA.
- 利用条件 `apiKey` スケジュールされたコールバックとキャンペーンモードの場合。
- 涙を流すためのサービス

## 共通の鎖

- コンタクトセンターアプリとエンゲージメントコンテキスト: [../../zoom-apps-sdk/SKILL.md](../../zoom-apps-sdk/SKILL.ja.md)
- コンタクトセンター API の自動化: [../../rest-api/SKILL.md](../../rest-api/SKILL.ja.md)

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: contact-center/android
description: "Zoom Contact Center SDK for Android. Use for native Android chat/video/ZVA/scheduled callback integrations, campaign mode, service lifecycle, and rejoin handling."
user-invocable: false
triggers:
  - "contact center android"
  - "zcc android"
  - "zoomccinterface android"
  - "zoomccchatservice"
  - "zoomccvideoservice"
  - "releasezoomccservice"
  - "android rejoin"
---

# Zoom Contact Center SDK - Android

Official docs:
- https://developers.zoom.us/docs/contact-center/android/
- https://marketplacefront.zoom.us/sdk/contact/android/index.html

## Quick Links

1. [concepts/sdk-lifecycle.md](concepts/sdk-lifecycle.md)
2. [examples/service-patterns.md](examples/service-patterns.md)
3. [references/android-reference-map.md](references/android-reference-map.md)
4. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## SDK Surface Summary

- SDK manager: `ZoomCCInterface`
- Channel services:
- `getZoomCCChatService()`
- `getZoomCCVideoService()`
- `getZoomCCZVAService()`
- `getZoomCCScheduledCallbackService()`
- Campaign support via web campaign service and campaign metadata.

## Hard Guardrails

- Initialize SDK in `Application.onCreate`.
- Use `ZoomCCItem` to define channel + identifiers.
- Use `entryId` for chat/video/ZVA.
- Use `apiKey` for scheduled callback and campaign mode.
- Release services on teardown.

## Common Chains

- Contact Center app and engagement context: [../../zoom-apps-sdk/SKILL.md](../../zoom-apps-sdk/SKILL.md)
- Contact Center API automation: [../../rest-api/SKILL.md](../../rest-api/SKILL.md)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
