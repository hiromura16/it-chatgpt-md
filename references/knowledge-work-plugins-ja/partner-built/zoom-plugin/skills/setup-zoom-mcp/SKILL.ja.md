# Zoom MCPを設定する

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/setup-zoom-mcp/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/setup-zoom-mcp/SKILL.md`

## 定義情報

- 登録名　`setup-zoom-mcp`
- 用途　ZoomMCPが正しいフィット感で、Claudeの安全なセットアッププランを生成するときに決定します。Zoomデータ上にAIワークフローを計画したり、MCPとRESTの間で決定したり、ハイブリッドMCPアーキテクチャを定義したりするときに使用します。
- 引数の例　"<AI workflow or MCP use case>"


# /setup-zoom-mcp

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

ZoomMCPワークフローを計画し、ハイブリッドREST API + MCPアーキテクチャとMCP単独で使用したときに決定します。

## 使い方

``````text
/setup-zoom-mcp $ の費用
``````

## 作業の流れ

1. 目標が決定的な自動化、AIツールのオーケストレーション、またはハイブリッドかどうかを判断します。
2. MCPが適切であれば、可能性が高いZoomMCP表面と輸送の仮定を特定します。
3. MCP だけでは十分でなければ、REST API の責任を別々に定義します。
4. auth、スコープ、クライアント機能の制約を呼び出します。
5. 最小限のプルーフオブコンセプトシーケンスで終了します。

## 出力

- MCP 推奨戦略
- コネクターの予想
- REST も必要であればハイブリッド境界
- リスクとセットアップノート
- 関連するスキルリンク

## 関連スキル

- [design-mcp-workflow](../design-mcp-workflow/SKILL.ja.md)
- [choose-zoom-approach](../choose-zoom-approach/SKILL.ja.md)

---

<details>
<summary>原文を開く</summary>

````text
---
name: setup-zoom-mcp
description: Decide when Zoom MCP is the right fit and produce a safe setup plan for Claude. Use when planning AI workflows over Zoom data, deciding between MCP and REST, or defining a hybrid MCP architecture.
argument-hint: "<AI workflow or MCP use case>"
---

# /setup-zoom-mcp

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Plan a Zoom MCP workflow and decide when to use MCP alone versus a hybrid REST API + MCP architecture.

## Usage

```text
/setup-zoom-mcp $ARGUMENTS
```

## Workflow

1. Determine whether the goal is deterministic automation, AI tool orchestration, or a hybrid.
2. If MCP is appropriate, identify the likely Zoom MCP surface and transport assumptions.
3. If MCP alone is not enough, define the REST API responsibilities separately.
4. Call out auth, scope, and client capability constraints.
5. End with a minimal proof-of-concept sequence.

## Output

- Recommended MCP strategy
- Connector expectations
- Hybrid boundaries if REST is also required
- Risks and setup notes
- Relevant skill links

## Related Skills

- [design-mcp-workflow](../design-mcp-workflow/SKILL.md)
- [choose-zoom-approach](../choose-zoom-approach/SKILL.md)
````

</details>
