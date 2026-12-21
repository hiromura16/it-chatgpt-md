# Zoomの開発・連携の案内

[総合目次](../../README.md) ｜ [Zoomの開発・連携](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/README.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/README.md`

# Zoomプラグイン

Zoomインの計画、構築、デバッグのためのClaudeプラグイン。 これは、ユーザーが最初に全体のドキュメントツリーを読んでいない適切なZoomリファレンスに実装、デバッグ障害、およびルートを形状する正しいZoomアウトを選択するのに役立ちます。

## インストール

ローカルClaudeプラグインとしてこのディレクトリをインストールします。プラグインマニフェストは[`.claude-plugin/plugin.json`](claude-plugin-files/plugin.json.md)にあり、バンドルされたZoom MCPコネクタは[`.mcp.json`](mcp.json.md)で定義されています。

バンドルしたMCPサーバーを使用する前に、Claudeが使用するZoomの表面にベアトークンをエクスポートします。

``````text
export ZOOM_MCP_ACCESS_TOKEN="your_zoom_user_oauth_access_token"
export ZOOM_DOCS_MCP_ACCESS_TOKEN="your_zoom_docs_mcp_access_token"
export ZOOM_WHITEBOARD_MCP_ACCESS_TOKEN="your_zoom_user_oauth_access_token"
``````

## ワークフローをスラッシュ

スキルとして実装されたExplicit slashワークフロー `skills/` :

| 作業の流れ | 説明 |
|---|---|
| [`/start`](skills/start/SKILL.ja.md) | Zoomアプリのアイデアで始まり、正しい製品にルーティングされ、パスを作成 |
| [`/setup-zoom-oauth`](skills/setup-zoom-oauth/SKILL.ja.md) | Zoomアプリのauthモデル、スコープ、リダイレクトフローを選択します。 |
| [`/build-zoom-meeting-app`](skills/build-zoom-meeting-app/SKILL.ja.md) | 埋め込まれたか、または管理されたZoom会議の流れを造ります |
| [`/build-zoom-bot`](skills/build-zoom-bot/SKILL.ja.md) | ボット、レコーダー、リアルタイムミーティングプロセッサの構築 |
| [`/debug-zoom`](skills/debug-zoom/SKILL.ja.md) | 壊れたZoomインテグレーションをトリエードし、失敗したレイヤーを分離します |
| [`/setup-zoom-mcp`](skills/setup-zoom-mcp/SKILL.ja.md) | ZoomMCPが適合し、安全なClaudeワークフローを設定するときに決定 |
| [`/build-zoom-rest-api-app`](skills/rest-api/SKILL.ja.md) | ZoomRESTエンドポイント、スコープ、リソースパターンへのルート |
| [`/build-zoom-meeting-sdk-app`](skills/meeting-sdk/SKILL.ja.md) | 埋め込まれたZoom会議の実装の詳細へのルート |
| [`/build-zoom-video-sdk-app`](skills/video-sdk/SKILL.ja.md) | カスタムビデオセッションの実装の詳細へのルート |
| [`/setup-zoom-webhooks`](skills/webhooks/SKILL.ja.md) | Zoomウェブホックのサブスクリプション、シグネチャ認証、およびハンドラを設定する |
| [`/setup-zoom-websockets`](skills/websockets/SKILL.ja.md) | Webhooksよりも優れているときにZoomWebSocketイベントの配信を設定する |
| [`/build-zoom-team-chat-app`](skills/team-chat/SKILL.ja.md) | チームチャットユーザーやチャットボットの統合をビルドする |
| [`/build-zoom-phone-integration`](skills/phone/SKILL.ja.md) | スマートエンベッド、API、イベントの周りのZoom電話統合の構築 |
| [`/build-zoom-contact-center-app`](skills/contact-center/SKILL.ja.md) | コンタクトセンターアプリ、Web、ネイティブ統合の構築 |
| [`/build-zoom-virtual-agent`](skills/virtual-agent/SKILL.ja.md) | 仮想エージェントのWebまたはモバイルラッパーの統合を構築 |

## 内部のルーティングスキル

これらは、自動ルーティングヘルパーとしてプラグインに残りますが、パブリックスラッシュコマンドの表面にはもうありません。

- [`start`](skills/start/SKILL.ja.md)
- [`plan-zoom-product`](skills/plan-zoom-product/SKILL.ja.md)
- [`plan-zoom-integration`](skills/plan-zoom-integration/SKILL.ja.md)
- [`choose-zoom-approach`](skills/choose-zoom-approach/SKILL.ja.md)
- [`design-mcp-workflow`](skills/design-mcp-workflow/SKILL.ja.md)
- [`debug-zoom-integration`](skills/debug-zoom-integration/SKILL.ja.md)

## 深い参照

プラグインは、元のZoom製品固有の参照ライブラリを下に保持する `skills/` . これらは第一次記入項目の表面ではなく参照を、支えます:

- [`skills/general/`](skills/general/SKILL.ja.md)
- [`skills/rest-api/`](skills/rest-api/SKILL.ja.md)
- [`skills/meeting-sdk/`](skills/meeting-sdk/SKILL.ja.md)
- [`skills/video-sdk/`](skills/video-sdk/SKILL.ja.md)
- [`skills/webhooks/`](skills/webhooks/SKILL.ja.md)
- [`skills/websockets/`](skills/websockets/SKILL.ja.md)
- [`skills/oauth/`](skills/oauth/SKILL.ja.md)
- [`skills/zoom-mcp/`](skills/zoom-mcp/SKILL.ja.md)

## 業務の流れの例

### Zoomアプリのアイデアから始める

``````text
/start コールに参加したり、アクションアイテムを抽出したり、要約を保存したりする内部ミーティングアシスタントを作成
``````

### 新規アプリの企画

``````text
/start 顧客がスケジュールし、製品からZoom会議に参加できるように React アプリを構築
``````

### 壊れた webhook をデバッグする

``````text
/debug-zoom 私のZoomウェブホークのシグネチャ検証は、生産で失敗しますが、ローカルでは失敗しません
``````

### MCPフローの設計

``````text
/setup-zoom-mcp ミーティングを検索したり、レコードリソースをプルしたり、フォローアップのドキュメントを作成したりするにはClaudeが欲しい
``````

## 接続先

[CONNECTORS.md](CONNECTORS.md) . プラグインはバンドルされたスキルからスタンドアローンを動作させ、Claude がバンドルした Zoom MCP サーバーを [`.mcp.json`](mcp.json.md) から使用できるときにスーパーチャージされます。

## クロスプラットフォームノート

このリポジトリは、Claudeプラグインとして最初にパッケージされていますが、リポジトリレベルの検出ファイルを使用するエージェントエコシステムには [AGENTS.md](AGENTS.ja.md) も含まれています。再利用可能なコアは、`skills/`ツリーとその `SKILL.md`ファイルを保持します。

## 構造:

``````text
Zoomプラグイン/
├──.claude-plugin/plugin.json の使い方
├──.mcp.json の使い方
├── コネクターズムド
├──スキル/
│ ├──プランZoom製品/
│ ├──計画Zoomイン/
│ ├── デバッグZoom/
│ ├── セットアップZoomMcp/
│ ├── スタート/
│ ├── セレクト・Zoom・アプローチ
│ ├── セットアップ・Zoom・オース/
│ ├── ビルドZoomミートアップアプリ/
│ ├── ビルドZoomボット/
│ ├── デザイン・mcp-workflow/
│ ├── デバッグZoomイン/
│ └──... 既存のZoomリファレンススキル
└── README.md(練語版)
``````

## ライセンス

MIT

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Plugin

A Claude plugin for planning, building, and debugging Zoom integrations. It helps choose the right Zoom surface, shape implementations, debug failures, and route into the right Zoom references without making the user read the whole doc tree first.

## Installation

Install this directory as a local Claude plugin. The plugin manifest is at [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json) and the bundled Zoom MCP connectors are defined in [`.mcp.json`](.mcp.json).

Before using the bundled MCP servers, export bearer tokens for the Zoom surfaces you want Claude to use:

```bash
export ZOOM_MCP_ACCESS_TOKEN="your_zoom_user_oauth_access_token"
export ZOOM_DOCS_MCP_ACCESS_TOKEN="your_zoom_docs_mcp_access_token"
export ZOOM_WHITEBOARD_MCP_ACCESS_TOKEN="your_zoom_user_oauth_access_token"
```

## Slash Workflows

Explicit slash workflows implemented as skills under `skills/`:

| Workflow | Description |
|---|---|
| [`/start`](skills/start/SKILL.md) | Start with a Zoom app idea and get routed to the right product and build path |
| [`/setup-zoom-oauth`](skills/setup-zoom-oauth/SKILL.md) | Choose the auth model, scopes, and redirect flow for a Zoom app |
| [`/build-zoom-meeting-app`](skills/build-zoom-meeting-app/SKILL.md) | Build an embedded or managed Zoom meeting flow |
| [`/build-zoom-bot`](skills/build-zoom-bot/SKILL.md) | Build bots, recorders, and real-time meeting processors |
| [`/debug-zoom`](skills/debug-zoom/SKILL.md) | Triage a broken Zoom integration and isolate the failing layer |
| [`/setup-zoom-mcp`](skills/setup-zoom-mcp/SKILL.md) | Decide when Zoom MCP fits and set up a safe Claude workflow |
| [`/build-zoom-rest-api-app`](skills/rest-api/SKILL.md) | Route into Zoom REST endpoints, scopes, and resource patterns |
| [`/build-zoom-meeting-sdk-app`](skills/meeting-sdk/SKILL.md) | Route into embedded Zoom meeting implementation details |
| [`/build-zoom-video-sdk-app`](skills/video-sdk/SKILL.md) | Route into custom video-session implementation details |
| [`/setup-zoom-webhooks`](skills/webhooks/SKILL.md) | Set up Zoom webhook subscriptions, signature verification, and handlers |
| [`/setup-zoom-websockets`](skills/websockets/SKILL.md) | Set up Zoom WebSocket event delivery when it fits better than webhooks |
| [`/build-zoom-team-chat-app`](skills/team-chat/SKILL.md) | Build Team Chat user or chatbot integrations |
| [`/build-zoom-phone-integration`](skills/phone/SKILL.md) | Build Zoom Phone integrations around Smart Embed, APIs, and events |
| [`/build-zoom-contact-center-app`](skills/contact-center/SKILL.md) | Build Contact Center app, web, or native integrations |
| [`/build-zoom-virtual-agent`](skills/virtual-agent/SKILL.md) | Build Virtual Agent web or mobile wrapper integrations |

## Internal Routing Skills

These remain in the plugin as automatic routing helpers, but they are no longer part of the public slash-command surface:

- [`start`](skills/start/SKILL.md)
- [`plan-zoom-product`](skills/plan-zoom-product/SKILL.md)
- [`plan-zoom-integration`](skills/plan-zoom-integration/SKILL.md)
- [`choose-zoom-approach`](skills/choose-zoom-approach/SKILL.md)
- [`design-mcp-workflow`](skills/design-mcp-workflow/SKILL.md)
- [`debug-zoom-integration`](skills/debug-zoom-integration/SKILL.md)

## Deep References

The plugin also keeps the original Zoom product-specific reference library under `skills/`. These are supporting references, not the primary entry surface:

- [`skills/general/`](skills/general/)
- [`skills/rest-api/`](skills/rest-api/)
- [`skills/meeting-sdk/`](skills/meeting-sdk/)
- [`skills/video-sdk/`](skills/video-sdk/)
- [`skills/webhooks/`](skills/webhooks/)
- [`skills/websockets/`](skills/websockets/)
- [`skills/oauth/`](skills/oauth/)
- [`skills/zoom-mcp/`](skills/zoom-mcp/)

## Example Workflows

### Starting from a Zoom app idea

```text
/start Build an internal meeting assistant that joins calls, extracts action items, and stores summaries
```

### Planning a new app

```text
/start Build a React app that lets customers schedule and join Zoom meetings from our product
```

### Debugging a broken webhook

```text
/debug-zoom My Zoom webhook signature verification fails in production but not locally
```

### Designing an MCP flow

```text
/setup-zoom-mcp I want Claude to search meetings, pull recording resources, and create follow-up docs
```

## Connectors

See [CONNECTORS.md](CONNECTORS.md). The plugin works standalone from the bundled skills, and gets supercharged when Claude can use the bundled Zoom MCP servers from [`.mcp.json`](.mcp.json).

## Cross-Platform Notes

This repo is packaged first as a Claude plugin, but it also includes [AGENTS.md](AGENTS.md) for agent ecosystems that use a repo-level discovery file. The reusable core remains the `skills/` tree and its `SKILL.md` files.

## Structure

```text
Zoom Plugin/
├── .claude-plugin/plugin.json
├── .mcp.json
├── CONNECTORS.md
├── skills/
│   ├── plan-zoom-product/
│   ├── plan-zoom-integration/
│   ├── debug-zoom/
│   ├── setup-zoom-mcp/
│   ├── start/
│   ├── choose-zoom-approach/
│   ├── setup-zoom-oauth/
│   ├── build-zoom-meeting-app/
│   ├── build-zoom-bot/
│   ├── design-mcp-workflow/
│   ├── debug-zoom-integration/
│   └── ... existing Zoom reference skills
└── README.md
```

## License

MIT
````

</details>
