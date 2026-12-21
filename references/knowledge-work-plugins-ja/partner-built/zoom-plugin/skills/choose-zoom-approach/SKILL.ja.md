# 開発方式を選ぶ

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/choose-zoom-approach/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/choose-zoom-approach/SKILL.md`

## 定義情報

- 登録名　`choose-zoom-approach`
- 用途　ユースケースに適したZoomアーキテクチャを選択します。REST API、Webhooks、WebSockets、会議SDK、ビデオSDK、ZoomアプリSDK、ZoomMCP、電話、コンタクトセンター、またはハイブリッドアプローチの決定時に使用します。
- 利用者による呼び出し　`false`


# Zoomのアプローチを選択

作業に最適なZoom面を最小限に選び、実際に必要なサポート部分だけをレイヤーにします。

## 意思決定フレームワーク

| 問題のタイプ | 第一次Zoom表面 |
|---|---|
| 決定的なバックエンドの自動化、アカウント管理、レポート、スケジュールされたジョブ | [rest-api](../rest-api/SKILL.ja.md) |
| バックエンドへのイベント配信 | [ウェビオク](../webhooks/SKILL.ja.md) または [websockets(ウェブソケット)](../websockets/SKILL.ja.md) |
| Zoom会議をアプリに埋め込む | [meeting-sdk](../meeting-sdk/SKILL.ja.md) |
| 完全なカスタムビデオ体験をビルドする | [video-sdk](../video-sdk/SKILL.ja.md) |
| Zoomクライアント内で構築 | [zoom-apps-sdk](../zoom-apps-sdk/SKILL.ja.md) |
| Zoomデータ上におけるAIエージェントツールワークフロー | [zoom-mcp](../zoom-mcp/SKILL.ja.md) |
| リアルタイムメディア抽出またはボット会議 | [トムス](../rtms/SKILL.ja.md) 必要に応じて [meeting-sdk](../meeting-sdk/SKILL.ja.md) |
| 電話ワークフロー | [携帯電話](../phone/SKILL.ja.md) |
| コンタクトセンターまたはバーチャルエージェントフロー | [contact-center](../contact-center/SKILL.ja.md) または [virtual-agent](../virtual-agent/SKILL.ja.md) |

## ガードレール

- ユーザーが実際にZoom会議のセマティクスを必要とするときにビデオSDKを推薦しません。
- ユーザーがカスタムセッション製品を必要とするときにSDKを会議することをお勧めしません。
- MCP 専用ガイドで決定的なバックエンドの自動化を交換しないでください。
- ユーザが安定したシステムアクションとAI主導の発見の両方を必要とするときに、Preferハイブリッド `rest-api + zoom-mcp`。

## 制作する

- おすすめのパス
- 最小サポートコンポーネント
- 厳しい制約とトレードオフ
- 次の実装ステップを即時化

---

<details>
<summary>原文を開く</summary>

````text
---
name: choose-zoom-approach
description: Choose the right Zoom architecture for a use case. Use when deciding between REST API, Webhooks, WebSockets, Meeting SDK, Video SDK, Zoom Apps SDK, Zoom MCP, Phone, Contact Center, or a hybrid approach.
user-invocable: false
---

# Choose Zoom Approach

Pick the smallest correct Zoom surface for the job, then layer in only the supporting pieces that are actually required.

## Decision Framework

| Problem Type | Primary Zoom Surface |
|---|---|
| Deterministic backend automation, account management, reporting, scheduled jobs | [rest-api](../rest-api/SKILL.md) |
| Event delivery to your backend | [webhooks](../webhooks/SKILL.md) or [websockets](../websockets/SKILL.md) |
| Embed Zoom meetings into your app | [meeting-sdk](../meeting-sdk/SKILL.md) |
| Build a fully custom video experience | [video-sdk](../video-sdk/SKILL.md) |
| Build inside the Zoom client | [zoom-apps-sdk](../zoom-apps-sdk/SKILL.md) |
| AI-agent tool workflows over Zoom data | [zoom-mcp](../zoom-mcp/SKILL.md) |
| Real-time media extraction or meeting bots | [rtms](../rtms/SKILL.md) plus [meeting-sdk](../meeting-sdk/SKILL.md) when needed |
| Phone workflows | [phone](../phone/SKILL.md) |
| Contact Center or Virtual Agent flows | [contact-center](../contact-center/SKILL.md) or [virtual-agent](../virtual-agent/SKILL.md) |

## Guardrails

- Do not recommend Video SDK when the user actually needs Zoom meeting semantics.
- Do not recommend Meeting SDK when the user needs a fully custom session product.
- Do not replace deterministic backend automation with MCP-only guidance.
- Prefer hybrid `rest-api + zoom-mcp` when the user needs both stable system actions and AI-driven discovery.

## What To Produce

- One recommended path
- Minimum supporting components
- Hard constraints and tradeoffs
- Immediate next implementation step
````

</details>
