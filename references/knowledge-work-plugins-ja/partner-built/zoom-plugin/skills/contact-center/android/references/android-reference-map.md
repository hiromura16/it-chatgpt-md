# アンドロイドの参照マップ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/android/references/android-reference-map.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/android/references/android-reference-map.md`

# アンドロイドの参照マップ

第一次参照:
- https://marketplacefront.zoom.us/sdk/contact/android/index.html

## コアタイプ

- `ZoomCCInterface`
- `ZoomCCItem`
- `ZoomCCContext`
- `ZoomCCService`
- `ZoomCCChatService`
- `ZoomCCVideoService`
- `ZoomCCScheduledCallbackService`

## リスナータイプ

- `ZoomCCServiceListener`
- `ZoomCCChatListener`
- `ZoomCCVideoListener`

## コンテンツ

- `ZoomCCIInterfaceType`
- `ClientEvent`
- `IMStatus`
- `CCServerType`
- `VideoPreviewOption`

## 共通方法

- SDK の init/context:
- `ZoomCCInterface.init(...)`
- `ZoomCCInterface.setContext(...)`
- サービス工場:
- `getZoomCCChatService()`
- `getZoomCCVideoService()`
- `getZoomCCZVAService()`
- `getZoomCCScheduledCallbackService()`
- サービス ライフサイクル:
- `init(item)`, `login()`, `logoff()`, `fetchUI()`
- エンゲージメント制御:
- `endChat()`, `endVideo()`
- リリース:
- `releaseZoomCCService(key)`

## 推奨事項

- 各SDKバージョンパッケージで`deprecated.html`のレビューをお読みください。
- 実行時間ガードを enum/value の追加とオプションのコールバックに保ちます。

---

<details>
<summary>原文を開く</summary>

````text
# Android Reference Map

Primary reference:
- https://marketplacefront.zoom.us/sdk/contact/android/index.html

## Core Types

- `ZoomCCInterface`
- `ZoomCCItem`
- `ZoomCCContext`
- `ZoomCCService`
- `ZoomCCChatService`
- `ZoomCCVideoService`
- `ZoomCCScheduledCallbackService`

## Listener Types

- `ZoomCCServiceListener`
- `ZoomCCChatListener`
- `ZoomCCVideoListener`

## Enums

- `ZoomCCIInterfaceType`
- `ClientEvent`
- `IMStatus`
- `CCServerType`
- `VideoPreviewOption`

## Common Methods

- SDK init/context:
- `ZoomCCInterface.init(...)`
- `ZoomCCInterface.setContext(...)`
- service factory:
- `getZoomCCChatService()`
- `getZoomCCVideoService()`
- `getZoomCCZVAService()`
- `getZoomCCScheduledCallbackService()`
- service lifecycle:
- `init(item)`, `login()`, `logoff()`, `fetchUI()`
- engagement control:
- `endChat()`, `endVideo()`
- release:
- `releaseZoomCCService(key)`

## Deprecation Notes

- Review `deprecated.html` in each SDK version package.
- Keep runtime guards for enum/value additions and optional callbacks.

````

</details>
