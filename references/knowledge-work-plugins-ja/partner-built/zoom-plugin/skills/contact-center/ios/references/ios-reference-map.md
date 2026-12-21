# iOS リファレンスマップ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/ios/references/ios-reference-map.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/ios/references/ios-reference-map.md`

# iOS リファレンスマップ

第一次参照:
- https://marketplacefront.zoom.us/sdk/contact/ios/index.html
- iOS SDK zip でパッケージ化した SDK ヘッダ (SDK) `ZoomCCInterface.h` )

## コアタイプ

- `ZoomCCInterface`
- `ZoomCCContext`
- `ZoomCCItem`
- `ZoomCCCampaignInfo`

## サービスプロトコル

- `ZoomCCService`
- `ZoomCCChatService`
- `ZoomCCVideoService`
- `ZoomCCScheduledCallbackService`

## プロトコルの委任

- `ZoomCCServiceDelegate`
- `ZoomCCChatServiceDelegate`
- `ZoomCCAppLifecyleDelegate`

## キーメソッド

- インターフェイス:
- `sharedInstance`
- `chatService`
- `zvaService`
- `videoService`
- `scheduledCallbackService`
- `getCampaigns`
- サービス ライフサイクル:
- `initializeWithItem`
- `login`
- `logout`
- `fetchUI`
- ビデオ:
- `handleRejoinVideoOpenURL:item:videoDelegate:complete:`

## 推奨事項

- `onService:error:detail:` 廃止予定
- 利用する `onService:error:detail:description:`

---

<details>
<summary>原文を開く</summary>

````text
# iOS Reference Map

Primary references:
- https://marketplacefront.zoom.us/sdk/contact/ios/index.html
- SDK headers packaged in iOS SDK zip (`ZoomCCInterface.h`)

## Core Types

- `ZoomCCInterface`
- `ZoomCCContext`
- `ZoomCCItem`
- `ZoomCCCampaignInfo`

## Service Protocols

- `ZoomCCService`
- `ZoomCCChatService`
- `ZoomCCVideoService`
- `ZoomCCScheduledCallbackService`

## Delegate Protocols

- `ZoomCCServiceDelegate`
- `ZoomCCChatServiceDelegate`
- `ZoomCCAppLifecyleDelegate`

## Key Methods

- Interface:
- `sharedInstance`
- `chatService`
- `zvaService`
- `videoService`
- `scheduledCallbackService`
- `getCampaigns`
- Service lifecycle:
- `initializeWithItem`
- `login`
- `logout`
- `fetchUI`
- Video:
- `handleRejoinVideoOpenURL:item:videoDelegate:complete:`

## Deprecation Note

- `onService:error:detail:` is deprecated.
- Use `onService:error:detail:description:`.

````

</details>
