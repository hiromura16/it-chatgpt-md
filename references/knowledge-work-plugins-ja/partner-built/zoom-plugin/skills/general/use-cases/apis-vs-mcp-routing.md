# API と MCP のルーティング

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/apis-vs-mcp-routing.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/apis-vs-mcp-routing.md`

# API と MCP のルーティング

リクエストをZoom API、Zoom MCP、または両方にルートするかどうかを決定します。

## 概要

Zoom API とZoom MCP は補完的です。

- Zoom API は、決定的なシステム統合に最適です。
- ZoomMCPはAI主導のツールベースのワークフローに最適です。
- 安定したオートメーションコアと適応型AIレイヤーが必要なエンタープライズAIシステムの両方で使用できます。
- Zoomホスト型MCPは、製品スコープ型のサーバーモデルに従い、アクセスはOAuth-scopedで管理されています。

## 意思決定のマトリックス

| 第一次条件 | ルート案内 | 補足 |
|---------------------|-------|-------|
| 決定的な自動化、構成、報告、スケジュールされたジョブ、厳格なレトリート/エラー処理 | **zoom-rest-api** | リクエスト、レトリー、および出土に対する直接制御 |
| AIの相互作用、動的ツールの発見、AIのコンパニオンワークフロー、外部AIの相互運用性 | **zoom-mcp** | エージェントは、MCP を通してコンテキストでツールを選択します。 |
| 量産自動化とAIアシスタントワークフロー | **Zoomレスト・API + Zoomム・マクプ** | API でコアアクションを保持し、MCP によるキュレーションツールの表面を露出 |

## 典型的なルーティング例

| ユーザーリクエスト | ルート案内 |
|--------------|-------|
| 「会議を夜間に作成し、BIへのメトリックを同期」 | **zoom-rest-api** |
| 「アシスタント検索ミーティング内容と、トランスクリプトをフェッチしよう」 | **zoom-mcp** |
| 「会議のライフサイクルを自動化し、エージェントが要約から質問に答える」 | **Zoomレスト・API + Zoomム・マクプ** |

## チェーンパターン

### パターンA: APIのみの決定的なバックエンド

1. `zoom-oauth` アプリのauth/tokenのライフサイクルのため。
2. `zoom-rest-api` の create/read/update/reporting エンドポイント.
3. `zoom-webhooks` 必要に応じて非同期イベント処理のため。

### パターンB:MCP-first AIツールワークフロー

1. `zoom-oauth` MCP サーバーで必要なユーザ OAuth トークン
2. `zoom-mcp` 学会検索、要約、記録/成績表、ツールの呼び出し。

### パターンC:ハイブリッド企業AIアーキテクチャ

1. `zoom-rest-api` 規定、ポリシー/構成、スケジュールされたインジェクションジョブの処理
2. `zoom-webhooks` または `zoom-websockets` はイベントの摂取を処理します。
3. `zoom-mcp` AI Companion や外部エージェントの高レベルなツールをキュレーションする。

## MCP 適合チェックリスト(FAQ-Aligned)

ご利用の際には、`zoom-mcp` を使用します。

- AIモデルのカスタムツールの構築
- AIアシスタント向けデータ統合サービスの作成
- ツールの発見が必要な特殊なアシスタントを開発。
- MCP による外部サービスでAI機能を拡張する
- 相互運用可能なエージェント・ツーリングを必要とするエンタープライズAIソリューションの構築

## MCPクライアントとトランスポートコントレイン

- リモートMCPサーバーをZoomで利用する際は、ストリーム可能なHTTP/SSE上で消費されます。
- 典型的なサポートMCPクライアントには、ClaudeとVSコードMCP対応ツールがあります。
- クライアントの設定によりローカルのstdioモードが使用可能ですが、リモートZoom MCPルーティングはHTTP/SSEトランスポートを想定しています。
- エンドポイントモデルはインスタンス/クラースターで共有されます。 顧客専用のエンドポイント生成を想定しません。
- MCP サーバー表面は、製品スコープ(例会議、チームチャット、ホワイトボード)で使用できます。これらの表面が利用可能な場合、製品によるルート。

## ルーティングガードレール

- MCP への決定的なバックエンドの自動化を行わない。
- REST に AI-agent ツールの検出タスクをルート化しないでください。
- 決定的なバックエンド操作とAI主導のやり取りの両方が必要となる場合に、ハイブリッドルーティングを優先します。

## 関連スキル

- [zoom-rest-api](../../rest-api/SKILL.ja.md)
- [zoom-mcp](../../zoom-mcp/SKILL.ja.md)
- [zoom-oauth](../../oauth/SKILL.ja.md)
- [zoom-webhooks](../../webhooks/SKILL.ja.md)
- [zoom-websockets](../../websockets/SKILL.ja.md)

## 出典

- https://developers.zoom.us/docs/mcp/library/resources/apis-vs-mcp/

---

<details>
<summary>原文を開く</summary>

````text
# APIs vs MCP Routing

Decide whether to route a request to Zoom APIs, Zoom MCP, or both.

## Overview

Zoom APIs and Zoom MCP are complementary:

- Zoom APIs are best for deterministic system integrations.
- Zoom MCP is best for AI-driven tool-based workflows.
- Use both for enterprise AI systems that need a stable automation core and an adaptive AI layer.
- Zoom-hosted MCP follows a product-scoped server model; access is OAuth-scoped and governed.

## Decision Matrix

| Primary requirement | Route | Notes |
|---------------------|-------|-------|
| Deterministic automation, configuration, reporting, scheduled jobs, strict retries/error handling | **zoom-rest-api** | Direct control over requests, retries, and idempotency |
| AI interaction, dynamic tool discovery, AI Companion workflows, external AI interoperability | **zoom-mcp** | Agent chooses tools contextually through MCP |
| High-volume production automation plus AI assistant workflows | **zoom-rest-api + zoom-mcp** | Keep core actions in APIs; expose curated tool surfaces via MCP |

## Typical Routing Examples

| User request | Route |
|--------------|-------|
| "Create meetings nightly and sync metrics to BI" | **zoom-rest-api** |
| "Let my assistant search meeting content and fetch transcripts" | **zoom-mcp** |
| "Automate meeting lifecycle, then let agents answer questions from summaries" | **zoom-rest-api + zoom-mcp** |

## Chaining Patterns

### Pattern A: API-only deterministic backend

1. `zoom-oauth` for app auth/token lifecycle.
2. `zoom-rest-api` for create/read/update/reporting endpoints.
3. `zoom-webhooks` for async event processing if needed.

### Pattern B: MCP-first AI tool workflows

1. `zoom-oauth` for user OAuth token required by MCP server.
2. `zoom-mcp` for semantic meeting search, summaries, recordings/transcripts, and tool invocation.

### Pattern C: Hybrid enterprise AI architecture

1. `zoom-rest-api` handles provisioning, policy/configuration, and scheduled ingestion jobs.
2. `zoom-webhooks` or `zoom-websockets` handles event ingestion.
3. `zoom-mcp` exposes curated higher-level tools for AI Companion or external agents.

## MCP Fit Checklist (FAQ-Aligned)

Use `zoom-mcp` when you are:

- Building custom tools for AI models.
- Creating data integration services for AI assistants.
- Developing specialized assistants that need tool discovery.
- Extending AI capabilities with external services via MCP.
- Building enterprise AI solutions that need interoperable agent tooling.

## MCP Client and Transport Constraints

- Zoom remote MCP server is consumed over Streamable HTTP/SSE.
- Typical supported MCP clients include Claude and VS Code MCP-capable tooling.
- A local stdio mode may be available depending on client setup, but remote Zoom MCP routing assumes HTTP/SSE transport.
- Endpoint model is shared by instance/cluster; do not assume per-customer dedicated endpoint generation.
- MCP server surfaces can be product-scoped (for example Meetings, Team Chat, Whiteboard). Route by product when those surfaces are available.

## Routing Guardrails

- Do not route deterministic backend automation to MCP only.
- Do not route AI-agent tool discovery tasks to REST only.
- Prefer hybrid routing when both deterministic backend operations and AI-driven interactions are required.

## Related Skills

- [zoom-rest-api](../../rest-api/SKILL.md)
- [zoom-mcp](../../zoom-mcp/SKILL.md)
- [zoom-oauth](../../oauth/SKILL.md)
- [zoom-webhooks](../../webhooks/SKILL.md)
- [zoom-websockets](../../websockets/SKILL.md)

## Source

- https://developers.zoom.us/docs/mcp/library/resources/apis-vs-mcp/
````

</details>
