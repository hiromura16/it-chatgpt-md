# 電話連携

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/phone/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/phone/SKILL.md`

## 定義情報

- 登録名　`build-zoom-phone-integration`
- 用途　「Zoom Phone のリファレンススキル。OAuth、Phone API、webhooks、スマートエンベッドイベント、URIスキーム、CRM、CTI ダイアル、または処理自動化を実行する際に電話ワークフローにルーティングした後に使用します。」
呼び出しの例
  - 「Zoom電話」
  - 「電話スマート埋め込み」
  - 「Zoom電話api」
  - 「Zoom電話webhook」
  - 「歴史を呼びかけ」
  - 「コールハンドリング」
  - 「Zoomレンズコール」
  - 「Zoomレンズ」
  - 「電話のcrmの統合」
  - 「コール要素」


# /build-zoom-phone-integration

API、webhook、Smart Embed、URI-launchワークフローを横断するZoom Phoneの統合の背景参照。

API、webhook/event、Smart Embed、URI-launchワークフローを横断するZoom Phoneの統合のための実装ガイド。

公式の文書:
- https://developers.zoom.us/docs/phone/
- CRMのサンプル参照: https://github.com/zoom/CRM-Sample

## ルーティングガードレール

- ユーザーがWebアプリで埋め込まれたソフトフォンの動作が必要な場合は、Smart Embed ( [examples/smart-embed-postmessage-bridge.md](examples/smart-embed-postmessage-bridge.md) ) を使用します。
- ユーザーがコールレコード、分析、または自動化を必要とする場合は、Phone REST API および webhooks ( [references/deprecations-and-migrations.md](references/deprecations-and-migrations.md) ) を使用します。
- 外部UIからクリック・ツー・ダイヤル/SMS起動が必要な場合は、URIスキーム(`zoomphonecall://`、`zoomphonesms://`)を使用します。
- ユーザーがZoom電話とコンタクトセンターを混合した場合、[../contact-center/SKILL.md](../contact-center/SKILL.ja.md)でチェーンをチェーンします。

## クイックリンク

詳細はこちら:
1. [concepts/architecture-and-lifecycle.md](concepts/architecture-and-lifecycle.md)
2. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
3. [references/deprecations-and-migrations.md](references/deprecations-and-migrations.md)
4. [references/forum-top-questions.md](references/forum-top-questions.md)
5. [references/smart-embed-event-contract.md](references/smart-embed-event-contract.md)
6. [references/call-handling-patterns.md](references/call-handling-patterns.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/crm-sample-validation.md](references/crm-sample-validation.md)
9. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
10. [RUNBOOK.md](RUNBOOK.md)
11. [examples/smart-embed-postmessage-bridge.md](examples/smart-embed-postmessage-bridge.md)
12. [examples/phone-api-service-pattern.md](examples/phone-api-service-pattern.md)
13. [references/source-map.md](references/source-map.md)

## 共通のライフサイクルパターン

1. 規定のアカウント前提条件(Zoom電話ライセンス、管理セットアップ、SMSの信頼性)。
2. マーケットプレイスで OAuth アプリとスコープを作成します。
3. 統合の表面を選んで下さい:
- スマートエンベッド(iframe + postMessage)
- REST + webhooks のウェブショップ
- URI 起動 ( `callto` , `tel` , `zoomphonecall` , `zoomphonesms` )
4. リアルタイムイベント(スマートエンベッドイベントやWebhooks)をキャプチャします。
5. パーシストは識別子を呼び出し、レコードを関連付けます(`call_id`、`call_history_uuid`、`call_element_id`)。
6. 移行セーフなデータマッピング(v1 -> v2 -> v3)を適用し、名前変更されたフィールドを処理します。
7. セキュリティーの強化(オリジン検証、Webhookのシグニチャリブ、優先範囲)。

## 高レベルシナリオ

- スマートなEmbed +接触の調査/一致のコールバックを使用してCRMのソフトフォンのペイン。
- 口座/連絡先テーブルから`zp-make-call`をクリック-コールします。
- ワークフローを`zp-save-log-event`とカスタムノートページで処理する。
- `zoomphonesms://` と `zp-sms-log-event` の SMS エンゲージメントワークフロー。
- リアルタイムで運用するボードは、 `phone.*` Webhook イベントによって駆動されます。
- 従来のコールログから分析の移行を呼び出し、履歴/コール要素を呼び出します。
- 管理自動化( user/auto-receptionist/call-queue) コールハンドリング設定

詳しくは[scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)を参照してください。

## チェーン

- OAuth セットアップ/トークンライフサイクル: [../oauth/SKILL.md](../oauth/SKILL.ja.md)
- REST による電話とアカウントのリソース: [../rest-api/SKILL.md](../rest-api/SKILL.ja.md)
- イベント配信とシグネチャ検証: [../webhooks/SKILL.md](../webhooks/SKILL.ja.md)
- コンタクトセンターのブレンドの旅: [../contact-center/SKILL.md](../contact-center/SKILL.ja.md)

## 環境変数

- おすすめ [references/environment-variables.md](references/environment-variables.md) 標準化のため `.env` キーと各値のどこから検索するか

---

<details>
<summary>原文を開く</summary>

````text
---
name: build-zoom-phone-integration
description: "Reference skill for Zoom Phone. Use after routing to a phone workflow when implementing OAuth, Phone APIs, webhooks, Smart Embed events, URI schemes, CRM or CTI dialers, or call handling automation."
triggers:
  - "zoom phone"
  - "phone smart embed"
  - "zoom phone api"
  - "zoom phone webhook"
  - "call history"
  - "call handling"
  - "zoomphonecall"
  - "zoomphonesms"
  - "phone crm integration"
  - "call element"
---

# /build-zoom-phone-integration

Background reference for Zoom Phone integrations across API, webhook, Smart Embed, and URI-launch workflows.

Implementation guidance for Zoom Phone integrations across API, webhook/event, Smart Embed, and URI-launch workflows.

Official docs:
- https://developers.zoom.us/docs/phone/
- CRM sample reference: https://github.com/zoom/CRM-Sample

## Routing Guardrail

- If the user needs embedded softphone behavior in a web app, use Smart Embed ([examples/smart-embed-postmessage-bridge.md](examples/smart-embed-postmessage-bridge.md)).
- If the user needs call records, analytics, or automation, use Phone REST API and webhooks ([references/deprecations-and-migrations.md](references/deprecations-and-migrations.md)).
- If the user needs click-to-dial/SMS launch from external UI, use URI schemes (`zoomphonecall://`, `zoomphonesms://`).
- If the user mixes Zoom Phone and Contact Center, chain with [../contact-center/SKILL.md](../contact-center/SKILL.md).

## Quick Links

Start here:
1. [concepts/architecture-and-lifecycle.md](concepts/architecture-and-lifecycle.md)
2. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
3. [references/deprecations-and-migrations.md](references/deprecations-and-migrations.md)
4. [references/forum-top-questions.md](references/forum-top-questions.md)
5. [references/smart-embed-event-contract.md](references/smart-embed-event-contract.md)
6. [references/call-handling-patterns.md](references/call-handling-patterns.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/crm-sample-validation.md](references/crm-sample-validation.md)
9. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
10. [RUNBOOK.md](RUNBOOK.md)
11. [examples/smart-embed-postmessage-bridge.md](examples/smart-embed-postmessage-bridge.md)
12. [examples/phone-api-service-pattern.md](examples/phone-api-service-pattern.md)
13. [references/source-map.md](references/source-map.md)

## Common Lifecycle Pattern

1. Provision account prerequisites (Zoom Phone license, admin setup, SMS readiness).
2. Create OAuth app and scopes in Marketplace.
3. Choose integration surface:
- Smart Embed (iframe + postMessage)
- REST + webhooks
- URI launch (`callto`, `tel`, `zoomphonecall`, `zoomphonesms`)
4. Capture real-time events (Smart Embed events and/or webhooks).
5. Persist call identifiers and correlate records (`call_id`, `call_history_uuid`, `call_element_id`).
6. Apply migration-safe data mapping (v1 -> v2 -> v3) and handle renamed fields.
7. Harden security (origin validation, webhook signature validation, least-privilege scopes).

## High-Level Scenarios

- CRM softphone pane using Smart Embed + contact search/match callbacks.
- Click-to-call from account/contact table via `zp-make-call`.
- Call disposition workflow using `zp-save-log-event` and custom notes page.
- SMS engagement workflow with `zoomphonesms://` and `zp-sms-log-event`.
- Real-time operational board driven by `phone.*` webhook events.
- Call analytics migration from legacy call logs to call history/call elements.
- Admin automation for user/auto-receptionist/call-queue call-handling settings.

See [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md) for details.

## Chaining

- OAuth setup/token lifecycle: [../oauth/SKILL.md](../oauth/SKILL.md)
- Phone and account resources via REST: [../rest-api/SKILL.md](../rest-api/SKILL.md)
- Event delivery and signature validation: [../webhooks/SKILL.md](../webhooks/SKILL.md)
- Contact Center blended journey: [../contact-center/SKILL.md](../contact-center/SKILL.md)

## Environment Variables

- See [references/environment-variables.md](references/environment-variables.md) for standardized `.env` keys and where to find each value.
````

</details>
