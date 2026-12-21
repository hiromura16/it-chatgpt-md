# Zoom製品を選定する

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/plan-zoom-product/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/plan-zoom-product/SKILL.md`

## 定義情報

- 登録名　`plan-zoom-product`
- 用途　適切なZoom構造の表面をユースケースに選び、トレードオフを明確に説明してください。REST API、Webhooks、WebSocket、会議SDK、ビデオSDK、ZoomアプリSDK、電話、コンタクトセンター、またはMCPの間で特定の製品アイデアや統合目標を設定する際に使用します。
- 引数の例　"<product idea, app type, or integration goal>"
- 利用者による呼び出し　`false`


# /plan-zoom-product

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

ZoomREST API、Webhooks、WebSocket、会議SDK、ビデオSDK、ZoomアプリSDK、電話、コンタクトセンター、またはMCPの間で特定のユースケースを選択します。

## 使い方

``````text
/plan-zoom-product $ の費用
``````

## 作業の流れ

1. ユーザーの実際の目標を特定します。
2. 問題が自動化、埋め込まれた会議、カスタムビデオ、固有のアプリの動作、イベント配信、AIツーリング、または support/phone/contact-center作業であるかを分類します。
3. リクエストがあいまいでしたら、推奨をロックする前に1つの短い分数を尋ねてください。
4. プライマリZoom面を修復し、最小支持点をリストします。
5. 拒絶された代替品がこのケースで悪くなる理由を説明します。
6. コンクリートの次のステップ計画で終わります。

## 出力

- 推奨Zoom面
- 必要な支持の部品
- 主要なトレードオフと制約
- 実装シーケンスを提案
- 次のステップのための関連するスキルリンク

## 関連スキル

- [スタート](../start/SKILL.ja.md)
- [choose-zoom-approach](../choose-zoom-approach/SKILL.ja.md)
- [design-mcp-workflow](../design-mcp-workflow/SKILL.ja.md)

---

<details>
<summary>原文を開く</summary>

````text
---
name: plan-zoom-product
description: Choose the right Zoom building surface for a use case and explain the tradeoffs clearly. Use when deciding between REST API, Webhooks, WebSockets, Meeting SDK, Video SDK, Zoom Apps SDK, Phone, Contact Center, or MCP for a specific product idea or integration goal.
argument-hint: "<product idea, app type, or integration goal>"
user-invocable: false
---

# /plan-zoom-product

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Choose between Zoom REST API, Webhooks, WebSockets, Meeting SDK, Video SDK, Zoom Apps SDK, Phone, Contact Center, or MCP for a specific use case.

## Usage

```text
/plan-zoom-product $ARGUMENTS
```

## Workflow

1. Identify the user's actual goal.
2. Classify whether the problem is automation, embedded meetings, custom video, in-client app behavior, event delivery, AI tooling, or support/phone/contact-center work.
3. If the request is ambiguous, ask one short clarifier before locking the recommendation.
4. Recommend the primary Zoom surface and list the minimum supporting pieces.
5. Explain why the rejected alternatives are worse for this case.
6. End with a concrete next-step plan.

## Output

- Recommended Zoom surface
- Supporting components required
- Key tradeoffs and constraints
- Suggested implementation sequence
- Relevant skill links for the next step

## Related Skills

- [start](../start/SKILL.md)
- [choose-zoom-approach](../choose-zoom-approach/SKILL.md)
- [design-mcp-workflow](../design-mcp-workflow/SKILL.md)
````

</details>
