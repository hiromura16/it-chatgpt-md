# 参考資料　generate-account-plan.md

[総合目次](../../../README.md) ｜ [Common Roomによる顧客調査](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/common-room/commands/generate-account-plan.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/common-room/commands/generate-account-plan.md`

## 定義情報

- 用途　包括的な戦略的アカウントプランを生成
- 引数の例　<company name or domain>


「$ARGUMENTS」の総合アカウントプランを生成します。

## プロセス

1. **完全なアカウント研究** — 完全なアカウントの概要を生成するために、アカウントリサーチのスキルに従ってください。利用可能なすべてのファーストパーティ(製品)、セカンドパーティー(コミュニティ)、およびサードパーティ(意図)信号、CRMデータ、スコア、およびRoomieAI研究を引き出します。

2. **ステークホルダーマッピング** — 会員スコアの降下でソートされたこの会社でトップ5の連絡先を取得します。各連絡先を分類します。各項目は、チャンピオン、経済バイヤー、インフルエンサー、エンドユーザー、または不明です。利用可能な場合はスパークペルソナデータを使用してください。Sparkが利用できない場合は、エンゲージメントパターンとアクティビティのレジデンシーから差し込みます。アクティビティデータは存在しない場合は、Unknownとして分類します。

3. **エンゲージメント分析** — 過去90日間に組織活動をすべて引きます(最大50アクティビティ)。 トレンドを特定:エンゲージメントの増加、安定的、または低下? どの連絡先が最も活発であるか? 彼らが関与しているチャネルは?

4. **Web検索(必須)** — CRデータが豊富で、スキップしている場合。データの薄い場合や、ユーザーが要求する場合、最近の企業ニュース(最終30日):資金調達、買収、製品起動、リーダーシップの変更、競争的動きを検索します。

5. **シンセシス** — 構造化されたアカウントプランにすべてのデータを組み合わせます。 ユーザーの会社のコンテキストが利用可能である場合(`references/my-company-context.md`参照)、管理の概要、機会、およびアクション項目をユーザー製品とICPに調整します。

## 出力形式

``````text
## 口座プラン:【会社名】

### エグゼクティブ・サマリー
[3-4文:関係状況、重要な機会、プライマリリスク、推奨優先順位]

### 口座概要
| 項目 | バリュー |
|-------|-------|
| 業界トップ | ... |
| 寸法: | ... |
| ドメイン | ... |
| CRMの所有者 | ... |
| Oppステージ | ... |
| ARR | ... |
| スコア | ... |

### ステークホルダーマップ

**チャンピオンズ**
- [名前] — [タイトル] — [キーシグナル、最終アクティビティ日]

**経済バイヤー**
- [名前] — [タイトル] — [キー信号]

**インフルエンサー**
- [名前] — [タイトル] — [キー信号]

**エンドユーザー**
- [名前] — [タイトル] — [キー信号]

### エンゲージメント分析
[取引概要: growing/stable/declining , ほとんどのアクティブな連絡先, トップチャンネル, 比較 90 日前にデータが利用可能]

### 最近のニュース [Web検索が実行された場合]
[ソースと日付でWeb検索結果]

### スタッフ
1. 【次のステップで課題を解決する機会】
2. ...

### リスク
1. [緩和によるシグナルバックリスク]
2. ...

### 優先アクションアイテム
1. [特異的な行動] — [所有者提案] — [タイムライン]
2. ...
3. ...
``````

実際のデータにすべてのインサイトを接近します。データの薄さや使用不能なときに明示的にフラグを立てます。

**Common Room がこのアカウントのスパースデータを返す場合** , 実際のデータを持つセクションだけをカバーする略した計画を作成します。. 最小限の入力からフルアカウントプランを生成しないでください。明確に指摘されたギャップのある正直な計画は、製造された詳細に基づいて構築された包括的な外観計画よりもはるかに有用です。 支援データがない場合、Omitセクション(ステークホルダーマップ、エンゲージメント分析、機会、リスク)は完全に省略します。

---

<details>
<summary>原文を開く</summary>

````text
---
description: Generate a comprehensive strategic account plan
argument-hint: <company name or domain>
---

Generate a comprehensive account plan for "$ARGUMENTS".

## Process

1. **Full account research** — Follow the account-research skill to produce a complete account overview. Pull all available first-party (product), second-party (community), and third-party (intent) signals, CRM data, scores, and RoomieAI research.

2. **Stakeholder mapping** — Fetch the top 5 contacts at this company sorted by member score descending. Classify each into: Champion, Economic Buyer, Influencer, End User, or Unknown. Use Spark persona data if available; if Spark is unavailable, infer from engagement patterns and activity recency. If no activity data exists either, classify as Unknown.

3. **Engagement analysis** — Pull all organization activity for the last 90 days (up to 50 activities). Identify trends: is engagement growing, stable, or declining? Which contacts are most active? What channels are they engaging through?

4. **Web search (supplementary)** — If CR data is rich, skip. If data is thin or the user requests it, search for recent company news (last 30 days): funding, acquisitions, product launches, leadership changes, competitive moves.

5. **Synthesis** — Combine all data into a structured account plan. When the user's company context is available (see `references/my-company-context.md`), tailor the executive summary, opportunities, and action items to the user's product and ICP.

## Output Format

```
## Account Plan: [Company Name]

### Executive Summary
[3-4 sentences: relationship status, key opportunity, primary risk, recommended priority]

### Account Overview
| Field | Value |
|-------|-------|
| Industry | ... |
| Size | ... |
| Domain | ... |
| CRM Owner | ... |
| Opp Stage | ... |
| ARR | ... |
| Scores | ... |

### Stakeholder Map

**Champions**
- [Name] — [Title] — [Key signals, last activity date]

**Economic Buyers**
- [Name] — [Title] — [Key signals]

**Influencers**
- [Name] — [Title] — [Key signals]

**End Users**
- [Name] — [Title] — [Key signals]

### Engagement Analysis
[Trend summary: growing/stable/declining, most active contacts, top channels, comparison to 90 days prior if data available]

### Recent News [If web search was run]
[Web search findings with sources and dates]

### Opportunities
1. [Signal-backed opportunity with specific next step]
2. ...

### Risks
1. [Signal-backed risk with mitigation]
2. ...

### Prioritized Action Items
1. [Specific action] — [Owner suggestion] — [Timeline]
2. ...
3. ...
```

Ground every insight in actual data. Flag explicitly when data is thin or unavailable.

**If Common Room returns sparse data for this account**, produce an abbreviated plan that covers only the sections with real data. Do not generate a full account plan from minimal input — a short honest plan with gaps clearly noted is far more useful than a comprehensive-looking plan built on fabricated details. Omit sections (Stakeholder Map, Engagement Analysis, Opportunities, Risks) entirely if there is no data to support them.
````

</details>
