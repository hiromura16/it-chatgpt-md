# コンタクトセンター（ウェブ）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/web/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/web/SKILL.md`

## 定義情報

- 登録名　`contact-center/web`
- 用途　「Zoom コンタクトセンター SDK for Web」 ウェブ向け chat/video/campaign 組み込み、エンゲージメントイベントの処理、アプリコンテキスト統合、スマートエンベッドポストメッセージワークフロー。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「コンタクトセンターウェブ」
  - 「zcc web sdk」の動画をアップしました。
  - 「getengagementcontext web」のサイト
  - 「onengagementcontextchange」の文字を「onengagementcontextchange」に置き換える
  - 「コンタクトセンタースマート埋め込み」
  - 「zcc-init-config-request」の一覧


# ZoomコンタクトセンターSDK - Web

公式の文書:
- https://developers.zoom.us/docs/contact-center/web/
- https://developers.zoom.us/docs/contact-center/web/sdk-reference/

## クイックリンク

1. [concepts/lifecycle-and-events.md](concepts/lifecycle-and-events.md)
2. [examples/app-context-and-state.md](examples/app-context-and-state.md)
3. [references/web-reference-map.md](references/web-reference-map.md)
4. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## 統合モード

1. Zoomクライアントのコンタクトセンターアプリ:
- Zoomアプリ SDK エンゲージメント API/events をZoomします。

2. 外部サイトを埋め込む:
- キャンペーンSDK/webスクリプト() `zoomCampaignSdk` パターン)。
- ビデオクライアントの初期化パターン。

3. スマートな埋め込まれて下さい:
- iframe + `postMessage` イベント契約

## 堅いガードレール

- キャンペーンSDKの場合、ゲートコールが遅れる `zoomCampaignSdk:ready` .
- パーシスト状態 `engagementId` .
- コンテキスト切り替えと背景アプリの動作を期待します。
- ロジックをデバッグする前に、CSP と allow-list の設定を有効にします。

## チェーン

- クライアントアプリ API と auth フローの入力: [../../zoom-apps-sdk/SKILL.md](../../zoom-apps-sdk/SKILL.ja.md)
- アイデンティティと OAuth の場合: [../../oauth/SKILL.md](../../oauth/SKILL.ja.md)
- ワークフローの共同利用: [../../cobrowse-sdk/SKILL.md](../../cobrowse-sdk/SKILL.ja.md)

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: contact-center/web
description: "Zoom Contact Center SDK for Web. Use for web chat/video/campaign embeds, engagement event handling, app-context integrations, and Smart Embed postMessage workflows."
user-invocable: false
triggers:
  - "contact center web"
  - "zcc web sdk"
  - "getengagementcontext web"
  - "onengagementcontextchange"
  - "contact center smart embed"
  - "zcc-init-config-request"
---

# Zoom Contact Center SDK - Web

Official docs:
- https://developers.zoom.us/docs/contact-center/web/
- https://developers.zoom.us/docs/contact-center/web/sdk-reference/

## Quick Links

1. [concepts/lifecycle-and-events.md](concepts/lifecycle-and-events.md)
2. [examples/app-context-and-state.md](examples/app-context-and-state.md)
3. [references/web-reference-map.md](references/web-reference-map.md)
4. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## Integration Modes

1. Contact Center App in Zoom client:
- Zoom Apps SDK engagement APIs/events.

2. External website embed:
- Campaign SDK/web scripts (`zoomCampaignSdk` pattern).
- Video client initialization pattern.

3. Smart Embed:
- iframe + `postMessage` event contract.

## Hard Guardrails

- For campaign SDK, gate calls behind `zoomCampaignSdk:ready`.
- Persist state by `engagementId`.
- Expect context switching and background app behavior.
- Validate CSP and allow-list settings before debugging logic.

## Chaining

- For in-client app APIs and auth flows: [../../zoom-apps-sdk/SKILL.md](../../zoom-apps-sdk/SKILL.md)
- For identity and OAuth: [../../oauth/SKILL.md](../../oauth/SKILL.md)
- For cobrowse workflow: [../../cobrowse-sdk/SKILL.md](../../cobrowse-sdk/SKILL.md)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
