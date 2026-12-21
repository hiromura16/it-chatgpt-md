# コンタクトセンター（iOS）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/ios/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/ios/SKILL.md`

## 定義情報

- 登録名　`contact-center/ios`
- 用途　「iOS用ZoomコンタクトセンターSDK。ネイティブiOS chat/video/ZVA/scheduledコールバック統合、アプリライフサイクルブリッジング、リジョイントフロー、コールバック処理に使用します。」
- 利用者による呼び出し　`false`
呼び出しの例
  - 「コンタクトセンター ios」
  - zcc ios(zcc ios)
  - 「zoomccinterface ios」の動画をアップしました。
  - "handleRejoinVideoOpenURL" の使い方
  - "zoomccservicedelegate" の検索結果
  - "スケジュールされたコールバックのios"


# ZoomコンタクトセンターSDK - iOS

公式の文書:
- https://developers.zoom.us/docs/contact-center/ios/
- https://marketplacefront.zoom.us/sdk/contact/ios/index.html

## クイックリンク

1. [concepts/sdk-lifecycle.md](concepts/sdk-lifecycle.md)
2. [examples/service-patterns.md](examples/service-patterns.md)
3. [references/ios-reference-map.md](references/ios-reference-map.md)
4. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## SDK 表面概要

- マネージャー: `ZoomCCInterface.sharedInstance()`
- コンテキスト: `ZoomCCContext`
- アイテム: `ZoomCCItem`
- サービス:
- `chatService`
- `zvaService`
- `videoService`
- `scheduledCallbackService`

## 堅いガードレール

- チャネル操作の前に`ZoomCCContext`を設定します。
- フォワードアプリのライフサイクルコール ( `appDidBecomeActive` , `appDidEnterBackgroud` , `appWillResignActive` , `appWillTerminate` ).
- チャンネルの項目ベースの初期化を使用します。
- 接続されたURL処理をビデオサービスパスに再結合してください。

## 共通の鎖

- Zoomクライアントのコンタクトセンターアプリ: [../../zoom-apps-sdk/SKILL.md](../../zoom-apps-sdk/SKILL.ja.md)
- OAuth と ID: [../../oauth/SKILL.md](../../oauth/SKILL.ja.md)

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: contact-center/ios
description: "Zoom Contact Center SDK for iOS. Use for native iOS chat/video/ZVA/scheduled callback integrations, app lifecycle bridging, rejoin flow, and callback handling."
user-invocable: false
triggers:
  - "contact center ios"
  - "zcc ios"
  - "zoomccinterface ios"
  - "handleRejoinVideoOpenURL"
  - "zoomccservicedelegate"
  - "scheduled callback ios"
---

# Zoom Contact Center SDK - iOS

Official docs:
- https://developers.zoom.us/docs/contact-center/ios/
- https://marketplacefront.zoom.us/sdk/contact/ios/index.html

## Quick Links

1. [concepts/sdk-lifecycle.md](concepts/sdk-lifecycle.md)
2. [examples/service-patterns.md](examples/service-patterns.md)
3. [references/ios-reference-map.md](references/ios-reference-map.md)
4. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## SDK Surface Summary

- Manager: `ZoomCCInterface.sharedInstance()`
- Context: `ZoomCCContext`
- Items: `ZoomCCItem`
- Services:
- `chatService`
- `zvaService`
- `videoService`
- `scheduledCallbackService`

## Hard Guardrails

- Set `ZoomCCContext` before channel operations.
- Forward app lifecycle calls (`appDidBecomeActive`, `appDidEnterBackgroud`, `appWillResignActive`, `appWillTerminate`).
- Use item-based initialization for channels.
- Keep rejoin URL handling connected to the video service path.

## Common Chains

- Contact Center apps in Zoom client: [../../zoom-apps-sdk/SKILL.md](../../zoom-apps-sdk/SKILL.md)
- OAuth and identity: [../../oauth/SKILL.md](../../oauth/SKILL.md)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
