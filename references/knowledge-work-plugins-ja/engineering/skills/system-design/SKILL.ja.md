# システムを設計する

[総合目次](../../../README.md) ｜ [ソフトウェア開発](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/skills/system-design/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`engineering/skills/system-design/SKILL.md`

**識別子**　`system-design`  
**用途**　システム、サービス、アーキテクチャを設計します。「〜のシステムを設計して」「どう構成するべき？」「〜のシステム設計」「〜に適したアーキテクチャは？」という依頼や、API設計、データモデリング、サービス境界の検討を支援するときに使います。

# システム設計

システムの設計とアーキテクチャに関する意思決定の評価を支援します。

## 検討の進め方

### 1. 要件の聞き取り
- 機能要件（何をするか）
- 非機能要件（規模、遅延、可用性、費用）
- 制約（チームの規模、日程、既存の技術構成）

### 2. 全体設計
- コンポーネント図
- データの流れ
- APIで取り交わす仕様
- データの保存方式の選択

### 3. 詳細の検討
- データモデルの設計
- APIエンドポイントの設計（REST、GraphQL、gRPC）
- キャッシュの利用方針
- キューとイベントの設計
- エラー処理と再試行のロジック

### 4. 規模と信頼性
- 負荷の見積もり
- 水平拡張と垂直拡張の比較
- 障害時の切り替えと冗長化
- 監視とアラート通知

### 5. トレードオフの分析
- どんな判断にもトレードオフがあります。何を優先し、何を譲るのかを明示します。
- 複雑さ、費用、チームの習熟度、市場投入までの時間、保守性を検討します。

## 出力

図（ASCII文字による図または文章による図の説明）、明示した前提条件、トレードオフの分析を含め、構成を整理した分かりやすい設計書を作成します。システムの規模が拡大したときに見直す点を必ず挙げます。

---

<details>
<summary>原文を開く</summary>

````text
---
name: system-design
description: Design systems, services, and architectures. Trigger with "design a system for", "how should we architect", "system design for", "what's the right architecture for", or when the user needs help with API design, data modeling, or service boundaries.
---

# System Design

Help design systems and evaluate architectural decisions.

## Framework

### 1. Requirements Gathering
- Functional requirements (what it does)
- Non-functional requirements (scale, latency, availability, cost)
- Constraints (team size, timeline, existing tech stack)

### 2. High-Level Design
- Component diagram
- Data flow
- API contracts
- Storage choices

### 3. Deep Dive
- Data model design
- API endpoint design (REST, GraphQL, gRPC)
- Caching strategy
- Queue/event design
- Error handling and retry logic

### 4. Scale and Reliability
- Load estimation
- Horizontal vs. vertical scaling
- Failover and redundancy
- Monitoring and alerting

### 5. Trade-off Analysis
- Every decision has trade-offs. Make them explicit.
- Consider: complexity, cost, team familiarity, time to market, maintainability

## Output

Produce clear, structured design documents with diagrams (ASCII or described), explicit assumptions, and trade-off analysis. Always identify what you'd revisit as the system grows.
````

</details>
