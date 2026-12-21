# Zoom連携を計画する

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/plan-zoom-integration/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/plan-zoom-integration/SKILL.md`

## 定義情報

- 登録名　`plan-zoom-integration`
- 用途　Zoomインテグレーションのアイデアをアーキテクチャ、auth、および配信マイルストーンで実装計画に変えます。 実用的なビルドプラン、フェーズドデリバリーシーケンス、リスクリスト、および次のステップの推奨が必要な場合に使用します。
- 引数の例　"<what you want to build>"
- 利用者による呼び出し　`false`


# /plan-zoom-integration

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

Zoomインまたはアプリ用の実用的なビルドプランを作成します。

## 使い方

``````text
/plan-zoom-integration $ の費用
``````

## 作業の流れ

1. ターゲットユーザーの流れと成功基準をキャプチャします。
2. 正しいZoom面とサポートサービスを選択します。
3. auth の要件、スコープ、およびアカウントの仮定を定義します。
4. フェーズへの実装をブレーク:プロトタイプ、コア統合、信頼性、および起動。
5. 初期のリスクを呼び出します。OAuth の設定、webhook 検証、SDK 環境制限、マーケットプレースレビュー、または MCP クライアント制約。
6. 建築を証明する最も小さい成果物と終わり。

## 出力

- 建築概要
- Zoom製品とAPIが必要
- Auth とスコープチェックリスト
- 配達段階
- リスク、質問のオープン、および次の行動を即座に

## 関連スキル

- [スタート](../start/SKILL.ja.md)
- [setup-zoom-oauth](../setup-zoom-oauth/SKILL.ja.md)
- [build-zoom-meeting-app](../build-zoom-meeting-app/SKILL.ja.md)
- [build-zoom-bot](../build-zoom-bot/SKILL.ja.md)

---

<details>
<summary>原文を開く</summary>

````text
---
name: plan-zoom-integration
description: Turn a Zoom integration idea into an implementation plan with architecture, auth, and delivery milestones. Use when you need a practical build plan, phased delivery sequence, risk list, and next-step recommendation.
argument-hint: "<what you want to build>"
user-invocable: false
---

# /plan-zoom-integration

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Create a practical build plan for a Zoom integration or app.

## Usage

```text
/plan-zoom-integration $ARGUMENTS
```

## Workflow

1. Capture the target user flow and success criteria.
2. Choose the correct Zoom surface and supporting services.
3. Define auth requirements, scopes, and account assumptions.
4. Break implementation into phases: prototype, core integration, reliability, and launch.
5. Call out hard risks early: OAuth setup, webhook verification, SDK environment limits, marketplace review, or MCP client constraints.
6. End with the smallest deliverable that proves the architecture.

## Output

- Architecture summary
- Zoom products and APIs required
- Auth and scope checklist
- Delivery phases
- Risks, open questions, and immediate next action

## Related Skills

- [start](../start/SKILL.md)
- [setup-zoom-oauth](../setup-zoom-oauth/SKILL.md)
- [build-zoom-meeting-app](../build-zoom-meeting-app/SKILL.md)
- [build-zoom-bot](../build-zoom-bot/SKILL.md)
````

</details>
