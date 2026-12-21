# 会議アプリを開発する

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/build-zoom-meeting-app/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/build-zoom-meeting-app/SKILL.md`

## 定義情報

- 登録名　`build-zoom-meeting-app`
- 用途　Zoom会議フローの構築または埋め込む。ミーティングSDKの参加、Web、モバイル会議の埋め込み、ライフサイクルのミーティングフロー、ミーティングSDKとビデオSDKの決定時に使用してください。


# /build-zoom-meeting-app

組み込みミーティング体験やライフサイクルの実装にこのスキルを使用。

## カバー

- SDK の選定とプラットフォームルーティング
- 参加/ユースの実装計画
- 会議作成と参加フローデザイン
- ウェブ対ネイティブプラットフォームの検討
- SDKとビデオSDK境界決定の会議

## 作業の流れ

1. ユーザーがZoom会議やカスタムビデオセッションを望むかどうかを確認します。
2. ユーザーが実際のZoom会議を必要とする場合、SDKを会議へのルート。
3. 関連するプラットフォームの参照をプルします。
4. 会議作成、リソース管理、レポートのみREST APIを追加。
5. 使用ケースが明示的にそれらを必要とするときだけwebhooksまたはRTMSを追加してください。

## 第一次参照

- [meeting-sdk](../meeting-sdk/SKILL.ja.md)
- [rest-api](../rest-api/SKILL.ja.md)
- [ウェビオク](../webhooks/SKILL.ja.md)
- [トムス](../rtms/SKILL.ja.md)
- [video-sdk](../video-sdk/SKILL.ja.md)

## よくある間違い

- 通常のZoom会議用ビデオSDKを使用する
- リソース管理APIをコアの結合フローに混合し、理由なく
- プラットフォーム固有のSDK制約を遅すぎるまでスキップ

---

<details>
<summary>原文を開く</summary>

````text
---
name: build-zoom-meeting-app
description: Build or embed a Zoom meeting flow. Use when implementing Meeting SDK joins, web or mobile meeting embeds, meeting lifecycle flows, or when deciding between Meeting SDK and Video SDK.
---

# /build-zoom-meeting-app

Use this skill for embedded meeting experiences and meeting lifecycle implementation.

## Covers

- Meeting SDK selection and platform routing
- Join/auth implementation planning
- Meeting creation plus join flow design
- Web vs native platform considerations
- Meeting SDK vs Video SDK boundary decisions

## Workflow

1. Confirm whether the user wants a Zoom meeting or a custom video session.
2. Route to Meeting SDK if the user needs actual Zoom meetings.
3. Pull in the relevant platform references.
4. Add REST API only for meeting creation, resource management, or reporting.
5. Add webhooks or RTMS only when the use case explicitly needs them.

## Primary References

- [meeting-sdk](../meeting-sdk/SKILL.md)
- [rest-api](../rest-api/SKILL.md)
- [webhooks](../webhooks/SKILL.md)
- [rtms](../rtms/SKILL.md)
- [video-sdk](../video-sdk/SKILL.md)

## Common Mistakes

- Using Video SDK for normal Zoom meeting embeds
- Mixing resource-management APIs into the core join flow without reason
- Skipping platform-specific SDK constraints until too late
````

</details>
