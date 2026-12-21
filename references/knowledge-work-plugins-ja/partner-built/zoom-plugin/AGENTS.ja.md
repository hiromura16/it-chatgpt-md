# Zoomプラグイン

[総合目次](../../README.md) ｜ [Zoomの開発・連携](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/AGENTS.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/AGENTS.md`

# Zoomプラグイン

エージェントツールの`AGENTS.md`を探るクロスプラットフォーム検出ファイル。

## このリポジトリが提供するもの

このリポジトリには、 `SKILL.md` - ベースのワークフローと参照材料を中心としたZoom開発者プラグインが含まれています。

第一次機能:
- ユースケースに適したZoom面を選択します
- REST API、SDK、Webhooks、OAuth、MCP の全体でZoomインを計画
- バグの壊れたZoomイン
- 会議、ボット、チャット、電話、コンタクトセンター、バーチャルエージェントワークフローの集中型Zoom実装の構築
- 深部製品固有の参照材料を1未満に提供してください。 `skills/`

## 第一次エントリースキル

- `skills/start/SKILL.md` — デフォルトのルーティングエントリ ポイント
- `skills/plan-zoom-product/SKILL.md` — 適切なZoom開発者製品を選ぶ
- `skills/plan-zoom-integration/SKILL.md` — アイデアを実装計画に変える
- `skills/setup-zoom-oauth/SKILL.md` — auth モデルを選択し、フローをリダイレクトする
- `skills/build-zoom-meeting-app/SKILL.md` — 組み込みまたは管理されたミーティングアプリを実装
- `skills/build-zoom-bot/SKILL.md` — ミーティングボットまたはレコーダーを実行
- `skills/debug-zoom/SKILL.md` — 失敗した統合レイヤーを分離する
- `skills/setup-zoom-mcp/SKILL.md` — クラウデのZoomMCPワークフローを計画

## リポジトリ形状

- `.claude-plugin/plugin.json` — クローデプラグインマニフェスト
- `.mcp.json` — バンドルされたZoomMCPサーバー定義
- `skills/` — すべてのプラグインスキルとサポートリファレンス
- `README.md` — ユーザの顔の概観
- `CONNECTORS.md` — MCP コネクタのノートをバンドル

## 使用法のノート

- Claudeコードの場合、プラグインとしてインストールまたは読み込みます。
- 他のエージェントエコシステムでは、第一次再利用可能な資産として `skills/` ツリーを処理します。
- ワークフロースキルはフロントドアです。 `skills/` 製品の固有のフォルダーは、参照をサポートしています。

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Plugin

Cross-platform discovery file for agent tools that look for `AGENTS.md`.

## What This Repo Provides

This repository contains a Zoom developer plugin centered on `SKILL.md`-based workflows and reference material.

Primary capabilities:
- choose the right Zoom surface for a use case
- plan Zoom integrations across REST APIs, SDKs, webhooks, OAuth, and MCP
- debug broken Zoom integrations
- build focused Zoom implementations for meetings, bots, chat, phone, contact center, and virtual agent workflows
- provide deep product-specific reference material under `skills/`

## Primary Entry Skills

- `skills/start/SKILL.md` — default routing entry point
- `skills/plan-zoom-product/SKILL.md` — pick the right Zoom developer product
- `skills/plan-zoom-integration/SKILL.md` — turn an idea into an implementation plan
- `skills/setup-zoom-oauth/SKILL.md` — choose the auth model and redirect flow
- `skills/build-zoom-meeting-app/SKILL.md` — implement an embedded or managed meeting app
- `skills/build-zoom-bot/SKILL.md` — implement a meeting bot or recorder
- `skills/debug-zoom/SKILL.md` — isolate the failing integration layer
- `skills/setup-zoom-mcp/SKILL.md` — plan a Zoom MCP workflow for Claude

## Repo Shape

- `.claude-plugin/plugin.json` — Claude plugin manifest
- `.mcp.json` — bundled Zoom MCP server definition
- `skills/` — all plugin skills and supporting references
- `README.md` — user-facing overview
- `CONNECTORS.md` — bundled MCP connector notes

## Usage Notes

- For Claude Code, install or load this as a plugin.
- For other agent ecosystems, treat the `skills/` tree as the primary reusable asset.
- Workflow skills are the front door; product-specific folders under `skills/` are supporting references.
````

</details>
