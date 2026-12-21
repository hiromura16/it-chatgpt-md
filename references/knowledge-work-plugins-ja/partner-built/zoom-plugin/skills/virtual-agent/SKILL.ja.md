# 仮想エージェント

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/SKILL.md`

## 定義情報

- 登録名　`build-zoom-virtual-agent`
- 用途　「Zoom Virtual Agent のリファレンススキル。Web embeds、Android、iOS のラッパー統合、ナレッジベース同期、ライフサイクル処理、トラブルシューティングを実施する際に仮想エージェントワークフローにルーティングした後に使用します。」
呼び出しの例
  - 「バーチャルエージェント」
  - ツヴァ
  - 「バーチャルアシスタントSDK」
  - 「ナレッジベースシンク」


# /build-zoom-virtual-agent

Zoomバーチャルエージェントのバックグラウンドリファレンス:
- キャンペーン/チャットが組み込まれています。
- Android WebView のラッパー。
- iOS WKWebView のラッパー。
- ナレッジベース同期とカスタムAPIの摂取。

公式の文書:
- https://developers.zoom.us/docs/virtual-agent/
- https://developers.zoom.us/docs/virtual-agent/web/
- https://developers.zoom.us/docs/virtual-agent/android/
- https://developers.zoom.us/docs/virtual-agent/ios/

## ルーティングガードレール

- ユーザーがZoomクライアント内のコンタクトセンターアプリ表面を実装している場合、チェーンは[../contact-center/SKILL.md](../contact-center/SKILL.ja.md)になります。
- ユーザーがナレッジベースCRUDまたは自動化スクリプトをバックエンドする必要がある場合は、[../rest-api/SKILL.md](../rest-api/SKILL.ja.md)と[../oauth/SKILL.md](../oauth/SKILL.ja.md)のチェーン。
- ユーザーがウェブサイトのボットが埋め込まれ、キャンペーン管理を要求する場合、[web/SKILL.md](web/SKILL.ja.md)に滞在してください。
- ユーザーがWebチャットの周りのモバイルネイティブラッパーを尋ねた場合、[android/SKILL.md](android/SKILL.ja.md)または[ios/SKILL.md](ios/SKILL.ja.md)にルートします。

## クイックリンク

1. [concepts/architecture-and-lifecycle.md](concepts/architecture-and-lifecycle.md)
2. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
3. [references/versioning-and-drift.md](references/versioning-and-drift.md)
4. [references/samples-validation.md](references/samples-validation.md)
5. [references/environment-variables.md](references/environment-variables.md)
6. [troubleshooting/common-drift-and-breaks.md](troubleshooting/common-drift-and-breaks.md)
7. [RUNBOOK.md](RUNBOOK.md)

プラットフォームスキル:
- [web/SKILL.md](web/SKILL.ja.md)
- [android/SKILL.md](android/SKILL.ja.md)
- [ios/SKILL.md](ios/SKILL.ja.md)

## 共通のライフサイクルパターン

1. バーチャルエージェント管理者のキャンペーンやエントリーIDの設定
2. Web や WebView コンテナで SDK を初期化します。
3. APIを呼び出す前に、読みやすさ(`zoomCampaignSdk:ready`または`waitForReady()`)を待ちます。
4. ネイティブオーケストレーションが必要なときにブリッジハンドラ(`exitHandler`、`commonHandler`、`support_handoff`)を登録します。
5. 会話のライフサイクル( `engagement_started` , `engagement_ended` )と UI の状態を処理します。
6. エンドチャット (End chat) `endChat` ) リスナーを清掃します。

## 高レベルシナリオ

- コンテキスト顧客属性を持つウェブサイトキャンペーンランチャー。
- ネイティブクローズ/ハンドオフブリッジでモバイルアプリ WebView チャット。
- 外部URL処理システムブラウザとアプリ内ブラウザポリシー
- カスタムAPIコネクタを使用して外部システムからナレッジベース同期。
- ボットからエスカレートするクロスチームサポートフローで、手渡金によるライブサポートを行います。

## チェーン

- コンタクトセンター app/web/mobile パターン: [../contact-center/SKILL.md](../contact-center/SKILL.ja.md)
- OAuth アプリのセットアップとトークン: [../oauth/SKILL.md](../oauth/SKILL.ja.md)
- KB 自動化のための API ワークフロー: [../rest-api/SKILL.md](../rest-api/SKILL.ja.md)
- イベント主導のバックエンドフォローアップ: [../webhooks/SKILL.md](../webhooks/SKILL.ja.md)

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: build-zoom-virtual-agent
description: "Reference skill for Zoom Virtual Agent. Use after routing to a virtual-agent workflow when implementing web embeds, Android or iOS wrapper integrations, knowledge-base sync, lifecycle handling, or troubleshooting."
triggers:
  - "virtual agent"
  - "zva"
  - "virtual assistant sdk"
  - "knowledge base sync"
---

# /build-zoom-virtual-agent

Background reference for Zoom Virtual Agent across:
- Web campaign/chat embeds.
- Android WebView wrappers.
- iOS WKWebView wrappers.
- Knowledge-base sync and custom API ingestion.

Official docs:
- https://developers.zoom.us/docs/virtual-agent/
- https://developers.zoom.us/docs/virtual-agent/web/
- https://developers.zoom.us/docs/virtual-agent/android/
- https://developers.zoom.us/docs/virtual-agent/ios/

## Routing Guardrail

- If the user is implementing Contact Center app surfaces inside Zoom client, chain with [../contact-center/SKILL.md](../contact-center/SKILL.md).
- If the user needs backend knowledge-base CRUD or automation scripts, chain with [../rest-api/SKILL.md](../rest-api/SKILL.md) and [../oauth/SKILL.md](../oauth/SKILL.md).
- If the user asks only for website bot embed and campaign controls, stay on [web/SKILL.md](web/SKILL.md).
- If the user asks for mobile native wrappers around web chat, route to [android/SKILL.md](android/SKILL.md) or [ios/SKILL.md](ios/SKILL.md).

## Quick Links

1. [concepts/architecture-and-lifecycle.md](concepts/architecture-and-lifecycle.md)
2. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
3. [references/versioning-and-drift.md](references/versioning-and-drift.md)
4. [references/samples-validation.md](references/samples-validation.md)
5. [references/environment-variables.md](references/environment-variables.md)
6. [troubleshooting/common-drift-and-breaks.md](troubleshooting/common-drift-and-breaks.md)
7. [RUNBOOK.md](RUNBOOK.md)

Platform skills:
- [web/SKILL.md](web/SKILL.md)
- [android/SKILL.md](android/SKILL.md)
- [ios/SKILL.md](ios/SKILL.md)

## Common Lifecycle Pattern

1. Configure campaign or entry ID in Virtual Agent admin.
2. Initialize SDK in web or WebView container.
3. Wait for readiness (`zoomCampaignSdk:ready` or `waitForReady()`) before calling APIs.
4. Register bridge handlers (`exitHandler`, `commonHandler`, `support_handoff`) when native orchestration is needed.
5. Handle conversation lifecycle (`engagement_started`, `engagement_ended`) and UI state.
6. End chat (`endChat`) and clean up listeners.

## High-Level Scenarios

- Website campaign launcher with contextual customer attributes.
- Mobile app WebView chat with native close/handoff bridge.
- External URL handling via system browser vs in-app browser policy.
- Knowledge-base sync from external systems using custom API connector.
- Cross-team support flow that escalates from bot to live support with handoff payload.

## Chaining

- Contact Center app/web/mobile patterns: [../contact-center/SKILL.md](../contact-center/SKILL.md)
- OAuth app setup and tokens: [../oauth/SKILL.md](../oauth/SKILL.md)
- API workflows for KB automation: [../rest-api/SKILL.md](../rest-api/SKILL.md)
- Event-driven backend follow-up: [../webhooks/SKILL.md](../webhooks/SKILL.md)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
