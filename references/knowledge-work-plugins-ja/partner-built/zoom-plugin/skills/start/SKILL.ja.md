# 開発を始める

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/start/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/start/SKILL.md`

## 定義情報

- 登録名　`start`
- 用途　Zoomインまたはアプリのアイデアをここに開始します。 正しいZoom面を選択する必要がある場合、アーキテクチャを形づけるか、またはZoom docセット全体を最初に読み込むことなく正しい実装スキルにルートを使用する必要があります。


# スタート

プラグインのデフォルトエントリースキルとしてこれを使用します。

## このスキルでできること

- 製品の名だけでは、ジョブツートーンでリクエストを分類します。
- 正しい実装スキルへのルート
- ルートがクリアされた後のみ、製品固有のZoomリファレンスで引きます
- 一般的な早期の間違い、特にSDKとビデオSDKとREST API対MCPの混乱を会議する

## 選択の目安

| 利用者の目的 | 参照するスキル |
|---|---|
| 正しいZoom面を新規プロジェクトに選定 | [plan-zoom-product](../plan-zoom-product/SKILL.ja.md) |
| OAuth、トークン、スコープ、またはアプリの認証情報の設定 | [setup-zoom-oauth](../setup-zoom-oauth/SKILL.ja.md) |
| Zoom会議フローの埋め込むか、またはカスタマイズ | [build-zoom-meeting-app](../build-zoom-meeting-app/SKILL.ja.md) |
| ボット、レコーダー、またはリアルタイムミーティングプロセッサの構築 | [build-zoom-bot](../build-zoom-bot/SKILL.ja.md) |
| Zoomホスト型MCPをAIワークフローに活用 | [setup-zoom-mcp](../setup-zoom-mcp/SKILL.ja.md) |
| 壊れた統合をデバッグする | [debug-zoom](../debug-zoom/SKILL.ja.md) |

## 支持Zoomレンズの参照

ワークフローを選択した後にのみ使用します。

- [総合案内](../general/SKILL.ja.md)
- [rest-api](../rest-api/SKILL.ja.md)
- [meeting-sdk](../meeting-sdk/SKILL.ja.md)
- [video-sdk](../video-sdk/SKILL.ja.md)
- [ウェビオク](../webhooks/SKILL.ja.md)
- [websockets(ウェブソケット)](../websockets/SKILL.ja.md)
- [oauth(オウス)](../oauth/SKILL.ja.md)
- [zoom-mcp](../zoom-mcp/SKILL.ja.md)

## 運営規則

1. 製品カタログダンプに1つの明確な勧告を優先します。
2. 経路が本物的に曖昧なときだけ短い分裂を要求します。
3. 建築と実用的な最初の応答を保ち、深く行く。
4. より深いリファレンスを引き出し、現在の決定や実装に直接助けるときのみ参照します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: start
description: Start here for any Zoom integration or app idea. Use when you need to choose the right Zoom surface, shape the architecture, or route into the correct implementation skill without reading the whole Zoom doc set first.
---

# Start

Use this as the default entry skill for the plugin.

## What This Skill Does

- Classifies the request by job-to-be-done, not by product name alone
- Routes into the right implementation skill
- Pulls in product-specific Zoom references only after the route is clear
- Prevents common early mistakes, especially Meeting SDK vs Video SDK and REST API vs MCP confusion

## Routing Table

| If the user wants to... | Route to |
|---|---|
| Choose the right Zoom surface for a new project | [plan-zoom-product](../plan-zoom-product/SKILL.md) |
| Set up OAuth, tokens, scopes, or app credentials | [setup-zoom-oauth](../setup-zoom-oauth/SKILL.md) |
| Embed or customize a Zoom meeting flow | [build-zoom-meeting-app](../build-zoom-meeting-app/SKILL.md) |
| Build a bot, recorder, or real-time meeting processor | [build-zoom-bot](../build-zoom-bot/SKILL.md) |
| Use Zoom-hosted MCP for AI workflows | [setup-zoom-mcp](../setup-zoom-mcp/SKILL.md) |
| Debug a broken integration | [debug-zoom](../debug-zoom/SKILL.md) |

## Supporting Zoom References

Use these only after selecting the workflow:

- [general](../general/SKILL.md)
- [rest-api](../rest-api/SKILL.md)
- [meeting-sdk](../meeting-sdk/SKILL.md)
- [video-sdk](../video-sdk/SKILL.md)
- [webhooks](../webhooks/SKILL.md)
- [websockets](../websockets/SKILL.md)
- [oauth](../oauth/SKILL.md)
- [zoom-mcp](../zoom-mcp/SKILL.md)

## Operating Rules

1. Prefer one clear recommendation over a product catalog dump.
2. Ask a short clarifier only when the route is genuinely ambiguous.
3. Keep the first response architectural and actionable, then go deep.
4. Pull in deeper references only when they directly help the current decision or implementation.
````

</details>
