# 仮想エージェント（ウェブ）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/web/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/web/SKILL.md`

## 定義情報

- 登録名　`virtual-agent/web`
- 用途　「Zoom Virtual Agent SDK for Web embeds. キャンペーンやエントリー ID チャットの起動、イベント主導制御、ユーザーコンテキストの更新、CSP-safe 展開に利用」
- 利用者による呼び出し　`false`
呼び出しの例
  - 「バーチャルエージェントウェブ」
  - "zoomCampaignSdk" の動画
  - zcc-sdk(ツク)
  - 「キャンパスエンベデッド」
  - エントリーID
  - "waitForReady" は、
  - "engagement_started"


# 仮想エージェントSDK - Web

公式の文書:
- https://developers.zoom.us/docs/virtual-agent/web/
- https://developers.zoom.us/docs/virtual-agent/web/reference/

## クイックリンク

1. [concepts/lifecycle-and-events.md](concepts/lifecycle-and-events.md)
2. [examples/campaign-and-entry-patterns.md](examples/campaign-and-entry-patterns.md)
3. [references/web-reference-map.md](references/web-reference-map.md)
4. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## 堅いガードレール

- 読みやすさの背後にある呼び出しをゲートします。 ( `zoomCampaignSdk:ready` または `waitForReady()` ).
- SDKの初期化の前に`show/hide/open/close`を呼び出す必要はありません。
- 業務ロジックをデバッグする前に、CSP とスクリプトのホストポリシーが検証されていることを確認してください。
- ユーザーの摩擦を最小限に抑える際、エントリーIDに埋め込まれたキャンペーンは優先的に行われます。

## チェーン

- 製品レベルのアーキテクチャとドリフトチェック: [../SKILL.md](../SKILL.ja.md)
- コンタクトセンターのWebコンテキスト: [../../contact-center/web/SKILL.md](../../contact-center/web/SKILL.ja.md)
- バックエンドワークフローの OAuth または REST: [../../oauth/SKILL.md](../../oauth/SKILL.ja.md) , [../../rest-api/SKILL.md](../../rest-api/SKILL.ja.md)

---

<details>
<summary>原文を開く</summary>

````text
---
name: virtual-agent/web
description: "Zoom Virtual Agent SDK for web embeds. Use for campaign or entry ID chat launch, event-driven controls, user context updates, and CSP-safe deployment."
user-invocable: false
triggers:
  - "virtual agent web"
  - "zoomCampaignSdk"
  - "zcc-sdk"
  - "campaign embed"
  - "entry id"
  - "waitForReady"
  - "engagement_started"
---

# Zoom Virtual Agent SDK - Web

Official docs:
- https://developers.zoom.us/docs/virtual-agent/web/
- https://developers.zoom.us/docs/virtual-agent/web/reference/

## Quick Links

1. [concepts/lifecycle-and-events.md](concepts/lifecycle-and-events.md)
2. [examples/campaign-and-entry-patterns.md](examples/campaign-and-entry-patterns.md)
3. [references/web-reference-map.md](references/web-reference-map.md)
4. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## Hard Guardrails

- Gate calls behind readiness (`zoomCampaignSdk:ready` or `waitForReady()`).
- Do not call `show/hide/open/close` before SDK initialization.
- Keep CSP and script host policy validated before debugging business logic.
- Prefer campaign embed over entry ID when minimizing user friction is a priority.

## Chaining

- Product-level architecture and drift checks: [../SKILL.md](../SKILL.md)
- Contact Center web context: [../../contact-center/web/SKILL.md](../../contact-center/web/SKILL.md)
- OAuth or REST for backend workflows: [../../oauth/SKILL.md](../../oauth/SKILL.md), [../../rest-api/SKILL.md](../../rest-api/SKILL.md)
````

</details>
