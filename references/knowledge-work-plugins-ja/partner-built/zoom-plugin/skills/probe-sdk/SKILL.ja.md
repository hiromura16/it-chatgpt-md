# SDKの機能を調べる

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/probe-sdk/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/probe-sdk/SKILL.md`

## 定義情報

- 登録名　`probe-sdk`
- 用途　「Zoom Probe SDKのリファレンススキル。ブラウザの互換性、メディアの許可、音声またはビデオ診断、およびユーザーが参加する前にネットワークの信頼性をテストする際に、プレプライトワークフローにルーティングした後に使用します。」
- 利用者による呼び出し　`false`
呼び出しの例
  - プローブスドク
  - 「Zoomプローブ」
  - ツイート
  - 「メディア診断」
  - 「ネットワーク診断」
  - 「プリフライトチェック」
  - 「音声ビデオの診断」
  - 「ブラウザの互換性診断」
  - 「診断報告」


# ZoomプローブSDK

会議やセッションワークフローの前に、ユーザーデバイスとネットワーク上のプレッライト診断のための背景参照。

公式の文書:
- https://developers.zoom.us/docs/probe-sdk/
- https://marketplacefront.zoom.us/sdk/probe/index.html

参照のサンプル:
- https://github.com/zoom/probesdk-web

## ルーティングガードレール

- 顧客側診断と準備のコ リング(device/network/browser機能)が必要なときにプローブSDKを使用して、会議/セッションに参加しません。
- ユーザーが埋め込まれたミーティングフローが必要な場合は、[../meeting-sdk/SKILL.md](../meeting-sdk/SKILL.ja.md) にルートします。
- ユーザがカスタムリアルタイムセッションUXを必要とする場合、[../video-sdk/SKILL.md](../video-sdk/SKILL.ja.md)にルートします。
- イベント/ API のバックエンドのオーケストレーションが必要な場合は、[../rivet-sdk/SKILL.md](../rivet-sdk/SKILL.ja.md) と [../oauth/SKILL.md](../oauth/SKILL.ja.md) でチェーンをチェーンし、[../rest-api/SKILL.md](../rest-api/SKILL.ja.md) をチェーンします。

## クイックリンク

詳細はこちら:
1. [プローブSDK.Md](probe-sdk.md)
2. [concepts/architecture-and-lifecycle.md](concepts/architecture-and-lifecycle.md)
3. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
4. [examples/diagnostic-page-pattern.md](examples/diagnostic-page-pattern.md)
5. [examples/comprehensive-network-pattern.md](examples/comprehensive-network-pattern.md)
6. [references/probe-reference-map.md](references/probe-reference-map.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
9. [references/samples-validation.md](references/samples-validation.md)
10. [references/source-map.md](references/source-map.md)
11. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
12. [RUNBOOK.md](RUNBOOK.md)

## 共通のライフサイクルパターン

1. 初期化 `Prober` / `Reporter` .
2. メディアの許可を要求し、デバイスを列挙します。
3. 標的診断を実行します。 ( `diagnoseAudio` , `diagnoseVideo` ).
4. 包括的なネットワーク診断を実行します。 ( `startToDiagnose`) と 統計をUIにストリーム.
5. 最終報告書を作成し、準備ゲートを適用する。
6. ストップ/クリーンアップ ( `stopToDiagnose` , `stopToDiagnoseVideo` , `releaseMediaStream` , `cleanup` ).

## 高レベルシナリオ

- 会議SDKの参加前の事前の診察ページ。
- 顧客トラブルシューティングのための構造報告書をキャプチャするワークフローをサポートします。
- キオスクや制御エンドポイント環境のデバイス認証フロー。
- 高度なメディア機能のためのブラウザ機能の格子。

詳しくは[scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)を参照してください。

## チェーン

- 会議前集合ゲート: [../meeting-sdk/web/SKILL.md](../meeting-sdk/web/SKILL.ja.md)
- ビデオセッションの信頼性ゲート: [../video-sdk/web/SKILL.md](../video-sdk/web/SKILL.ja.md)
- テレメトリー/レポートの摂取バックエンド: [../rivet-sdk/SKILL.md](../rivet-sdk/SKILL.ja.md) + [../rest-api/SKILL.md](../rest-api/SKILL.ja.md)

## 環境変数

- おすすめ [references/environment-variables.md](references/environment-variables.md) 任意のため `.env` キーと値のソース方法。

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: probe-sdk
description: "Reference skill for Zoom Probe SDK. Use after routing to a preflight workflow when testing browser compatibility, media permissions, audio or video diagnostics, and network readiness before users join."
user-invocable: false
triggers:
  - "probe sdk"
  - "zoom probe"
  - "@zoom/probesdk"
  - "media diagnostics"
  - "network diagnostic"
  - "preflight check"
  - "diagnose audio video"
  - "browser compatibility diagnostics"
  - "diagnostic report"
---

# Zoom Probe SDK

Background reference for preflight diagnostics on user devices and networks before meeting or session workflows.

Official docs:
- https://developers.zoom.us/docs/probe-sdk/
- https://marketplacefront.zoom.us/sdk/probe/index.html

Reference sample:
- https://github.com/zoom/probesdk-web

## Routing Guardrail

- Use Probe SDK when the user needs client-side diagnostics and readiness scoring (device/network/browser capability), not meeting/session join.
- If user needs embedded meeting flows, route to [../meeting-sdk/SKILL.md](../meeting-sdk/SKILL.md).
- If user needs custom real-time session UX, route to [../video-sdk/SKILL.md](../video-sdk/SKILL.md).
- If user needs backend orchestration of events/APIs, chain with [../rivet-sdk/SKILL.md](../rivet-sdk/SKILL.md), [../oauth/SKILL.md](../oauth/SKILL.md), and [../rest-api/SKILL.md](../rest-api/SKILL.md).

## Quick Links

Start here:
1. [probe-sdk.md](probe-sdk.md)
2. [concepts/architecture-and-lifecycle.md](concepts/architecture-and-lifecycle.md)
3. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
4. [examples/diagnostic-page-pattern.md](examples/diagnostic-page-pattern.md)
5. [examples/comprehensive-network-pattern.md](examples/comprehensive-network-pattern.md)
6. [references/probe-reference-map.md](references/probe-reference-map.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
9. [references/samples-validation.md](references/samples-validation.md)
10. [references/source-map.md](references/source-map.md)
11. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
12. [RUNBOOK.md](RUNBOOK.md)

## Common Lifecycle Pattern

1. Initialize `Prober` / `Reporter`.
2. Request media permissions and enumerate devices.
3. Run targeted diagnostics (`diagnoseAudio`, `diagnoseVideo`).
4. Run comprehensive network diagnostic (`startToDiagnose`) and stream stats to UI.
5. Produce final report and apply readiness gates.
6. Stop/cleanup (`stopToDiagnose`, `stopToDiagnoseVideo`, `releaseMediaStream`, `cleanup`).

## High-Level Scenarios

- Pre-join diagnostics page before Meeting SDK join action.
- Support workflow that captures structured report for customer troubleshooting.
- Device certification flow for kiosk or controlled endpoint environments.
- Browser capability gating for advanced media features.

See [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md) for details.

## Chaining

- Meeting pre-join gate: [../meeting-sdk/web/SKILL.md](../meeting-sdk/web/SKILL.md)
- Video session readiness gate: [../video-sdk/web/SKILL.md](../video-sdk/web/SKILL.md)
- Telemetry/report ingestion backend: [../rivet-sdk/SKILL.md](../rivet-sdk/SKILL.md) + [../rest-api/SKILL.md](../rest-api/SKILL.md)

## Environment Variables

- See [references/environment-variables.md](references/environment-variables.md) for optional `.env` keys and how to source values.

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
