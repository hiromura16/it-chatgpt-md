# Rivet SDK

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rivet-sdk/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rivet-sdk/SKILL.md`

## 定義情報

- 登録名　`rivet-sdk`
- 用途　「Zoom Rivet SDK のリファレンススキル。auth 処理、Webhook 消費者、API のラッパー、マルチモジュール構成、または Lambda 受信機パターンを実行する際に、Rivet ベースのサーバーワークフローにルーティングした後に使用します。」
- 利用者による呼び出し　`false`
呼び出しの例
  - 「リベット」
  - 「Zoomリベット」
  - ツイート
  - 「リベット・Javascript」
  - 「リベット・スドク」
  - 「リベット・ウェブホーク」
  - 「リベット・オース」
  - 「リベット・ラムダ」
  - 「リベットチームチャット」
  - 「リベットチャットボット」


# ZoomリベットSDK

Zoom Rivet のバックグラウンドリファレンスは、Zoom の統合のための JavaScript および TypeScript サーバーフレームワークとして使用されます。

Zoomリベット(JavaScript/TypeScript)の実装ガイドをサーバー側のフレームワークとして実行します。
- OAuth とトークンの処理
- Webhookイベント消費量
- REST API エンドポイントラッパー
- マルチモジュールサーバー構成

公式の文書:
- https://developers.zoom.us/docs/rivet/
- https://developers.zoom.us/docs/rivet/javascript/
- https://zoom.github.io/rivet-javascript/

参照のサンプル:
- https://github.com/zoom/rivet-javascript-sample
- https://github.com/zoom/isv-rivet-starter
- https://github.com/zoom/Rivet-Server-Sample
- https://github.com/zoom/rivet-javascript

## ルーティングガードレール

- Rivet SDKは、Zoomの認証処理、Webhook受信、型付きAPIラッパーをまとめたNode.jsフレームワークです。
- リベットはサーバ側の足場がより速いのに推奨されますが、必須ではありません。
- 計画開始時、設定を確認します。
- `Rivet SDKを使用しますか。それともOAuthとRESTを直接組み合わせますか。`
- ユーザーがZoomのauth + webhooks + APIを組み合わせるNode.jsサーバーを望むときにリベットを使用する 最小限の接着コードで呼び出します。
- ユーザーが既存のバックエンドから直接 API 呼び出しを必要とする場合、[../rest-api/SKILL.md](../rest-api/SKILL.ja.md) のチェーン。
- ユーザーがZoom Teamチャットアプリカード/コマンドの動作に焦点を当てている場合、チェーンを[../team-chat/SKILL.md](../team-chat/SKILL.ja.md)で囲む。
- SDK の組み込み(SDK/Video SDK クライアントランタイム)が必要な場合は、[../meeting-sdk/SKILL.md](../meeting-sdk/SKILL.ja.md) または [../video-sdk/SKILL.md](../video-sdk/SKILL.ja.md) にルートします。

## クイックリンク

詳細はこちら:
1. [concepts/architecture-and-lifecycle.md](concepts/architecture-and-lifecycle.md)
2. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
3. [examples/getting-started-pattern.md](examples/getting-started-pattern.md)
4. [examples/multi-client-pattern.md](examples/multi-client-pattern.md)
5. [references/rivet-reference-map.md](references/rivet-reference-map.md)
6. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
7. [references/samples-validation.md](references/samples-validation.md)
8. [references/source-map.md](references/source-map.md)
9. [references/environment-variables.md](references/environment-variables.md)
10. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
11. [RUNBOOK.md](RUNBOOK.md)
12. [ライベット・スドク.md](rivet-sdk.md)

## 共通のライフサイクルパターン

1. モジュールごとのモジュールおよびauthモデル(クライアント認証、ユーザーOAuth、S2S OAuth、ビデオSDK JWT)を選択します。
2. 認証、webhook の秘密、および per-module ポートをインスタンス化します。
3. イベントハンドラ( `webEventConsumer.event(...)` またはショートカット)を登録します。
4. API 呼び出しを介した実装 `client.endpoints.*` .
5. 受信者を起動し、webhookエンドポイントをZoomに表示する( `/zoom/events`)。
6. OAuth のワーClaudeと署名検証のための永続トークン/状態。
7. モジュール固有の失敗を監視し、変更ログのcadenceでsecrets/versionを回転させます。

## 高レベルシナリオ

- チームチャットスラッシュコマンドボット+チームチャットデータAPIの充実。
- 複数のモジュールのバックエンド(ユーザー+ミーティング+チームチャット+電話)が1つのプロセスを共有します。
- ビデオSDKの遠隔操作のバックエンドの使用 `videosdk` モジュールイベントストリーム+ API表面。
- テナント・アウェア・トークン・ストレージとパー・モジュール・ウェブホックを備えた ISV のオーケストレーションレイヤー。
- リベット付きのAWS Lambda webhookプロセッサー `AwsLambdaReceiver` .

詳しくは[scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)を参照してください。

## チェーン

- OAuth アーキテクチャと助成金の選択: [../oauth/SKILL.md](../oauth/SKILL.ja.md)
- API エンドポイントのセマティクスリクエストとペイロードの詳細: [../rest-api/SKILL.md](../rest-api/SKILL.ja.md)
- チームチャットアプリカード、コマンド、ボットUX: [../team-chat/SKILL.md](../team-chat/SKILL.ja.md)
- ビデオSDK API固有の動作とBYOOSのコンテキスト: [../video-sdk/SKILL.md](../video-sdk/SKILL.ja.md)

## 環境変数

- おすすめ [references/environment-variables.md](references/environment-variables.md) 標準化のため `.env` キーと各値のどこから検索するか

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: rivet-sdk
description: "Reference skill for Zoom Rivet SDK. Use after routing to a Rivet-based server workflow when implementing auth handling, webhook consumers, API wrappers, multi-module composition, or Lambda receiver patterns."
user-invocable: false
triggers:
  - "rivet"
  - "zoom rivet"
  - "@zoom/rivet"
  - "rivet javascript"
  - "rivet sdk"
  - "rivet webhook"
  - "rivet oauth"
  - "rivet lambda"
  - "rivet team chat"
  - "rivet chatbot"
---

# Zoom Rivet SDK

Background reference for Zoom Rivet as a JavaScript and TypeScript server framework for Zoom integrations.

Implementation guidance for Zoom Rivet (JavaScript/TypeScript) as a server-side framework for:
- OAuth and token handling
- Webhook event consumption
- Typed REST API endpoint wrappers
- Multi-module server composition

Official docs:
- https://developers.zoom.us/docs/rivet/
- https://developers.zoom.us/docs/rivet/javascript/
- https://zoom.github.io/rivet-javascript/

Reference samples:
- https://github.com/zoom/rivet-javascript-sample
- https://github.com/zoom/isv-rivet-starter
- https://github.com/zoom/Rivet-Server-Sample
- https://github.com/zoom/rivet-javascript

## Routing Guardrail

- Rivet SDK is a Node.js framework that bundles Zoom auth handling, webhook receivers, and typed API wrappers.
- Rivet is recommended for faster server-side scaffolding, but it is not mandatory.
- At planning start, confirm preference:
- `Do you want Rivet SDK, or direct OAuth + REST without Rivet?`
- Use Rivet when the user wants a Node.js server that combines Zoom auth + webhooks + API calls with minimal glue code.
- If the user only needs direct API calls from an existing backend, chain with [../rest-api/SKILL.md](../rest-api/SKILL.md).
- If the user is focused on Zoom Team Chat app cards/commands behavior, chain with [../team-chat/SKILL.md](../team-chat/SKILL.md).
- If the user needs SDK embed (Meeting SDK/Video SDK client runtime), route to [../meeting-sdk/SKILL.md](../meeting-sdk/SKILL.md) or [../video-sdk/SKILL.md](../video-sdk/SKILL.md).

## Quick Links

Start here:
1. [concepts/architecture-and-lifecycle.md](concepts/architecture-and-lifecycle.md)
2. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
3. [examples/getting-started-pattern.md](examples/getting-started-pattern.md)
4. [examples/multi-client-pattern.md](examples/multi-client-pattern.md)
5. [references/rivet-reference-map.md](references/rivet-reference-map.md)
6. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
7. [references/samples-validation.md](references/samples-validation.md)
8. [references/source-map.md](references/source-map.md)
9. [references/environment-variables.md](references/environment-variables.md)
10. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
11. [RUNBOOK.md](RUNBOOK.md)
12. [rivet-sdk.md](rivet-sdk.md)

## Common Lifecycle Pattern

1. Choose modules and auth model per module (Client Credentials, User OAuth, S2S OAuth, Video SDK JWT).
2. Instantiate client(s) with credentials, webhook secret, and per-module port.
3. Register event handlers (`webEventConsumer.event(...)` or shortcuts).
4. Implement API calls through `client.endpoints.*`.
5. Start receiver(s) and expose webhook endpoint(s) (`/zoom/events`) to Zoom.
6. Persist tokens/state for OAuth workloads and enforce signature verification.
7. Monitor module-specific failures and rotate secrets/version with changelog cadence.

## High-Level Scenarios

- Team Chat slash-command bot + Team Chat data API enrichment.
- Multi-module backend (Users + Meetings + Team Chat + Phone) sharing one process.
- Video SDK telemetry backend using `videosdk` module event stream + API surfaces.
- ISV orchestration layer with tenant-aware token storage and per-module webhooks.
- AWS Lambda webhook processor with Rivet `AwsLambdaReceiver`.

See [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md) for details.

## Chaining

- OAuth architecture and grant selection: [../oauth/SKILL.md](../oauth/SKILL.md)
- API endpoint semantics and request payload details: [../rest-api/SKILL.md](../rest-api/SKILL.md)
- Team Chat app cards, command and bot UX: [../team-chat/SKILL.md](../team-chat/SKILL.md)
- Video SDK API-specific behavior and BYOS context: [../video-sdk/SKILL.md](../video-sdk/SKILL.md)

## Environment Variables

- See [references/environment-variables.md](references/environment-variables.md) for standardized `.env` keys and where to find each value.

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
