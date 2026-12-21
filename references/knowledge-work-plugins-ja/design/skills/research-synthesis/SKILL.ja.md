# 調査結果を整理する

[総合目次](../../../README.md) ｜ [デザイン](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/design/skills/research-synthesis/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`design/skills/research-synthesis/SKILL.md`

## 定義情報

- 登録名　`research-synthesis`
- 用途　テーマ、インサイト、推奨事項にユーザーリサーチを合成します。 インタビューの成績、アンケート結果、ユーザビリティテストノート、サポートチケット、またはパターン、ユーザーセグメントに蒸留し、次の手順を優先する必要があるNPS応答を使用するときに使用します。
- 引数の例　"<research data, transcripts, or survey results>"


# /research-synthesis

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

ユーザのリサーチデータを実用的なインサイトに統合します。**user-research** のリサーチ方法、インタビューガイド、分析フレームワークのスキルを参照してください。

## 使い方

``````text
/research-synthesis $ の費用
``````

## 受け入れる

- インタビューの成績証明書またはメモ
- 調査結果(CSV、過去のデータ)
- ユーザビリティテストの録音やノート
- チケットやフィードバックのサポート
- NPS/CSAT 応答
- App Storeのレビュー

## 出力

``````text
## 研究統合: [研究名]
**方法:** [インタビュー/調査/ユーザビリティテスト] | **参加者:** [X]
**日程:** [日時範囲] | **研究者:** [名称]

### エグゼクティブ・サマリー
[3～4文の基幹的知見の概要]

### テーマのキー

#### テーマ1: [名前]
**優先順位:** [Y参加者のX]
**概要:** [このテーマについて]
**支持の証拠:**
- ”[Quote] — P[X]
- ”[Quote] — P[X]
**影響:** [製品について]

#### テーマ2: [名前]
[Same形式]

### 洞察 → 機会

| インタビュー | 機会 | ソリューション | 活動内容 |
|---------|-------------|--------|--------|
| [私たちが学んだこと] | 【できること】 | High/Med/Low | High/Med/Low |

### 識別されるユーザーセグメント
| セグメント | 仕様 | ニーズ | 寸法: |
|---------|----------------|-------|------|
| [お名前] | [説明] | [主なニーズ] | [粗度 %] |

### おすすめ商品
1. **[高い優先度]** — [なぜ、その発見に基づいているのか]
2. **[中性優先]** — [なぜ]
3. **[優先度が低い]** — [なぜ]

### さらなる研究に関する質問
- 【まだわからないこと】

### 方法論のノート
【研究の遂行方法、制限事項、注意点のバイアス】
``````

## コネクターが利用できる場合

**～ユーザーフィードバック～** が接続されている場合:
- 支援チケット、機能リクエスト、NPS対応を補足する研究データ
- 実際のユーザー苦情やリクエストでクロスリファレンステーマ

**～製品分析～** が接続されている場合:
- 利用データと行動メトリックによる定性的検索を検証
- 特定された痛みのポイントの影響を定量化

**～ナレッジベース～** が接続されている場合:
- 事前の研究や比較のための検索
- 統合を研究リポジトリに公開する

## ヒント

1. **未加工引用符を含んで下さい** — 直接参加者の引用は、明確で記憶に残る洞察を生み出します。
2. **通訳から分離された観察** — 「8人のユーザーが間違ったボタンをクリックした」の5は、観察です。 「ボタン配置が混同する」という解釈です。
3. **可能であれば定量化** — 「一番のユーザー」は漠然としている。 「7 の 10 ユーザー」は特定のものだ。

---

<details>
<summary>原文を開く</summary>

````text
---
name: research-synthesis
description: Synthesize user research into themes, insights, and recommendations. Use when you have interview transcripts, survey results, usability test notes, support tickets, or NPS responses that need to be distilled into patterns, user segments, and prioritized next steps.
argument-hint: "<research data, transcripts, or survey results>"
---

# /research-synthesis

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Synthesize user research data into actionable insights. See the **user-research** skill for research methods, interview guides, and analysis frameworks.

## Usage

```
/research-synthesis $ARGUMENTS
```

## What I Accept

- Interview transcripts or notes
- Survey results (CSV, pasted data)
- Usability test recordings or notes
- Support tickets or feedback
- NPS/CSAT responses
- App store reviews

## Output

```markdown
## Research Synthesis: [Study Name]
**Method:** [Interviews / Survey / Usability Test] | **Participants:** [X]
**Date:** [Date range] | **Researcher:** [Name]

### Executive Summary
[3-4 sentence overview of key findings]

### Key Themes

#### Theme 1: [Name]
**Prevalence:** [X of Y participants]
**Summary:** [What this theme is about]
**Supporting Evidence:**
- "[Quote]" — P[X]
- "[Quote]" — P[X]
**Implication:** [What this means for the product]

#### Theme 2: [Name]
[Same format]

### Insights → Opportunities

| Insight | Opportunity | Impact | Effort |
|---------|-------------|--------|--------|
| [What we learned] | [What we could do] | High/Med/Low | High/Med/Low |

### User Segments Identified
| Segment | Characteristics | Needs | Size |
|---------|----------------|-------|------|
| [Name] | [Description] | [Key needs] | [Rough %] |

### Recommendations
1. **[High priority]** — [Why, based on which findings]
2. **[Medium priority]** — [Why]
3. **[Lower priority]** — [Why]

### Questions for Further Research
- [What we still don't know]

### Methodology Notes
[How the research was conducted, any limitations or biases to note]
```

## If Connectors Available

If **~~user feedback** is connected:
- Pull support tickets, feature requests, and NPS responses to supplement research data
- Cross-reference themes with real user complaints and requests

If **~~product analytics** is connected:
- Validate qualitative findings with usage data and behavioral metrics
- Quantify the impact of identified pain points

If **~~knowledge base** is connected:
- Search for prior research studies and findings to compare against
- Publish the synthesis to your research repository

## Tips

1. **Include raw quotes** — Direct participant quotes make insights credible and memorable.
2. **Separate observations from interpretations** — "5 of 8 users clicked the wrong button" is an observation. "The button placement is confusing" is an interpretation.
3. **Quantify where possible** — "Most users" is vague. "7 of 10 users" is specific.
````

</details>
