# MCPの処理手順を設計する

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/design-mcp-workflow/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/design-mcp-workflow/SKILL.md`

## 定義情報

- 登録名　`design-mcp-workflow`
- 用途　ロード用のZoomMCPワークフローの設計。Zoom MCPがタスクに合致するかどうかを判断するとき、ツールベースのAIワークフローを計画するか、REST APIの責任からMCPの責任を分離するときに使用します。
- 利用者による呼び出し　`false`


# MCPワークフローの設計

ユーザーがClaudeまたは別のMCP-capableクライアントを望むときに、このスキルを使用して、決定的なAPIコードではなくツールコールを介してZoomとやり取りします。

## カバー

- MCP適合評価
- REST API と MCP 境界
- ハイブリッドアーキテクチャ
- コネクターの予想
- ホワイトボード固有のMCPルーティング

## 作業の流れ

1. 問題が有力な工具細工、決定的なオートメーションか両方であるかどうか決定して下さい。
2. MCP 専用タスクをルート化 [zoom-mcp](../zoom-mcp/SKILL.ja.md) .
3. ハイブリッドタスクを両方にルート [zoom-mcp](../zoom-mcp/SKILL.ja.md) とりあえず [rest-api](../rest-api/SKILL.ja.md) .
4. Whiteboardが中央にある場合は、[zoom-mcp/whiteboard](../zoom-mcp/whiteboard/SKILL.ja.md) にルートします。
5. 輸送、auth、クライアントの能力を明示的に呼び出します。

## よくある間違い

- REST に滞在すべき決定的なバックエンドジョブの MCP を使用する
- すべてのAPI設計の代替としてMCPを扱います
- クライアントの輸送サポートとauth要件を無視する

---

<details>
<summary>原文を開く</summary>

````text
---
name: design-mcp-workflow
description: Design a Zoom MCP workflow for Claude. Use when deciding whether Zoom MCP fits a task, when planning tool-based AI workflows, or when separating MCP responsibilities from REST API responsibilities.
user-invocable: false
---

# Design MCP Workflow

Use this skill when the user wants Claude or another MCP-capable client to interact with Zoom via tool calls instead of only deterministic API code.

## Covers

- MCP fit assessment
- REST API vs MCP boundaries
- Hybrid architectures
- Connector expectations
- Whiteboard-specific MCP routing

## Workflow

1. Decide whether the problem is agentic tooling, deterministic automation, or both.
2. Route MCP-only tasks to [zoom-mcp](../zoom-mcp/SKILL.md).
3. Route hybrid tasks to both [zoom-mcp](../zoom-mcp/SKILL.md) and [rest-api](../rest-api/SKILL.md).
4. If Whiteboard is central, route to [zoom-mcp/whiteboard](../zoom-mcp/whiteboard/SKILL.md).
5. Call out transport, auth, and client capability assumptions explicitly.

## Common Mistakes

- Using MCP for deterministic backend jobs that should stay in REST
- Treating MCP as a replacement for all API design
- Ignoring client transport support and auth requirements
````

</details>
