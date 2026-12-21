# 人員状況を報告する

[総合目次](../../../README.md) ｜ [人事・採用](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/human-resources/skills/people-report/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`human-resources/skills/people-report/SKILL.md`

## 定義情報

- 登録名　`people-report`
- 用途　ヘッドカウント、アトリション、多様性、またはorgヘルスレポートを生成します。 リーダーシップ、チームによるターンオーバー傾向の分析、ダイバーシティ表現指標の作成、または制御およびフライトリスクのスパンの評価を行うときに使用します。
- 引数の例　"<report type — headcount, attrition, diversity, org health>"


# /people-report

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

人事データから分析レポートを生成します。 労働力データをサーフェストレンド、リスク、機会に分析します。

## 使い方

``````text
/people-report $ の費用
``````

## レポートの種類

**ヘッドカウント** : 現在のorgスナップショット — チーム、場所、レベル、テニュア
**属性** : ターンオーバー解析 — チーム、トレンドによる自発的/無数
**ダイバーシティ** : レベル、チーム、パイプラインによる表現メトリック
**健康状態** : 制御、管理層、チームサイズ、飛行リスクのスパン

## 主メトリック

### 注意点
- 全体的属性率(自発+不随意)
- 定着率の推移
- 平均的な張力
- フライトリスクインジケーター

### ダイバーシティ
- レベル、チーム、機能による表現
- パイプラインの多様性(人口統計によるファンネルを抱く)
- グループによるプロモーション料金
- 株式分析

### エンゲージメント
- 調査スコアと傾向
- eNPS(従業員ネットプロモータースコア)
- 参加料金
- エンドエンドフィードバックテーマを開く

### 生産性
- 従業員1名分の収入
- 制御効率のスパン
- 新規採用の生産性向上

## アプローチ

1. 答えようとしている質問を理解する
2. 適切なデータ(アップロード、貼り付け、または~~HRISから引き出す)を特定する
3. 適切な統計手法で分析
4. コンテキストと洞窟で現在発見
5. 特定のアクションをデータに基づいて置き換える

## あなたから必要なもの

CSV をアップロードするか、データを記述します。有用なフィールド:
- 従業員名/ID、部署、チーム
- Title, level, location
- 開始日、終了日(該当する場合)
- 管理者、補償(関連性のある場合)
- デモグラフィック(多様性レポート、利用可能な場合)

## 出力

``````text
## 人員報告: [種類] — [日付]

### エグゼクティブ・サマリー
[2～3 キーのテイクアウト]

### 主メトリック
| メトリック | バリュー | トレンド |
|--------|-------|-------|
| [メトリック] | [料金] | [up/down/flat] |

### 詳細な分析
[具体的なレポートタイプのチャート、テーブル、および物語]

### おすすめ商品
- [データ主導の推奨事項]
- [アクション項目]

### 方法論
[数字の計算方法、任意の洞窟]
``````

## コネクターが利用できる場合

**日中～日** が接続されている場合:
- ライブ従業員データ — ヘッドカウント、テナント、部署、レベル
- CSVアップロードを必要としないレポートを生成

**~~chat** が接続されている場合:
- 関連するチャネルでレポートの概要を共有するオファー

---

<details>
<summary>原文を開く</summary>

````text
---
name: people-report
description: Generate headcount, attrition, diversity, or org health reports. Use when pulling a headcount snapshot for leadership, analyzing turnover trends by team, preparing diversity representation metrics, or assessing span of control and flight risk across the org.
argument-hint: "<report type — headcount, attrition, diversity, org health>"
---

# /people-report

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Generate people analytics reports from your HR data. Analyze workforce data to surface trends, risks, and opportunities.

## Usage

```
/people-report $ARGUMENTS
```

## Report Types

**Headcount**: Current org snapshot — by team, location, level, tenure
**Attrition**: Turnover analysis — voluntary/involuntary, by team, trends
**Diversity**: Representation metrics — by level, team, pipeline
**Org Health**: Span of control, management layers, team sizes, flight risk

## Key Metrics

### Retention
- Overall attrition rate (voluntary + involuntary)
- Regrettable attrition rate
- Average tenure
- Flight risk indicators

### Diversity
- Representation by level, team, and function
- Pipeline diversity (hiring funnel by demographic)
- Promotion rates by group
- Pay equity analysis

### Engagement
- Survey scores and trends
- eNPS (Employee Net Promoter Score)
- Participation rates
- Open-ended feedback themes

### Productivity
- Revenue per employee
- Span of control efficiency
- Time to productivity for new hires

## Approach

1. Understand what question they're trying to answer
2. Identify the right data (upload, paste, or pull from ~~HRIS)
3. Analyze with appropriate statistical methods
4. Present findings with context and caveats
5. Recommend specific actions based on data

## What I Need From You

Upload a CSV or describe your data. Helpful fields:
- Employee name/ID, department, team
- Title, level, location
- Start date, end date (if applicable)
- Manager, compensation (if relevant)
- Demographics (for diversity reports, if available)

## Output

```markdown
## People Report: [Type] — [Date]

### Executive Summary
[2-3 key takeaways]

### Key Metrics
| Metric | Value | Trend |
|--------|-------|-------|
| [Metric] | [Value] | [up/down/flat] |

### Detailed Analysis
[Charts, tables, and narrative for the specific report type]

### Recommendations
- [Data-driven recommendation]
- [Action item]

### Methodology
[How the numbers were calculated, any caveats]
```

## If Connectors Available

If **~~HRIS** is connected:
- Pull live employee data — headcount, tenure, department, level
- Generate reports without needing a CSV upload

If **~~chat** is connected:
- Offer to share the report summary in a relevant channel
````

</details>
