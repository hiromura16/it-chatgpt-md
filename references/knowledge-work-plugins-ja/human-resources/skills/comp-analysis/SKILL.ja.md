# 報酬水準を分析する

[総合目次](../../../README.md) ｜ [人事・採用](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/human-resources/skills/comp-analysis/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`human-resources/skills/comp-analysis/SKILL.md`

## 定義情報

- 登録名　`comp-analysis`
- 用途　補償を分析 — ベンチマーキング、バンド配置、およびエクイティモデリング。 「私たちが[role]を支払うべきこと」とトリガー、「このオファーの競争的です」、 "このエクイティ付与をモデル化"、またはコンデータをアップロードして、アウターや保持リスクを見つけます。
- 引数の例　"<role, level, or dataset>"


# /comp-analysis

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

ベンチマーク、バンド配置、計画のための補償データを分析します。 採用、保持、および株式計画の市場データに対するベンチマーク補償を支援します。

## 使い方

``````text
/comp-analysis $ の費用
``````

## あなたから必要なもの

**オプションA:単一ロール分析**
「SFでシニアソフトウェアエンジニアを支払いるべきこと」

**オプションB:コンプリートデータをアップロードする**
CSV をアップロードするか、コンプリートバンドを貼り付けます。配置を分析し、アウトリエを特定し、市場と比較します。

**オプションC: エクイティモデリング**
「株式数が4年以上の10K株を50ドル未満で更新する」

## 報酬フレームワーク

### 総合報酬の構成要素
- **基礎給与** : 現金補償
- **エクイティ** : RSU、株式オプション、その他株式
- **ボーナス** : 年間目標ボーナス、署名ボーナス
- **メリット** : 健康・退職・パーク(定量化の難しさ)

### 主変数
- **役割** : 機能と専門化
- **レベル** : ICレベル、管理レベル
- **所在地:東京都** : 地理的支払い調整
- **会社の段階** : スタートアップ対成長対公共
- **業界トップ** : テック対財務とヘルスケア

### データの出典
- **～コンペンスデータ** : 検証ベンチマークをプル
- **なし** : ウェブ調査、公正な給与データ、ユーザー認証コンテキストの使用
- 常にデータの鮮度とソースの制限に注意

## 出力

ベース、エクイティ、およびトータルコンプリート用のパーセンシーバンド(25th、50th、75th、90th)を提供します。位置調整と社内ステージのコンテキストを含める。

``````text
## 補償分析: [ロール/スコープ]

### 市場ベンチマーク
| パーセンタイル | ベース | エクイティ | トータルコンプリート |
|------------|------|--------|------------|
| 25日 | $[X] | $[X] | $[X] |
| 50代目 | $[X] | $[X] | $[X] |
| 75位 | $[X] | $[X] | $[X] |
| 90位 | $[X] | $[X] | $[X] |

**ソース:** [Web調査、補正データツール、ユーザー認証データ]

### バンド解析(データ提供時)
| 社員雇用 | 電流ベース | バンド分 | バンド・ミッド | バンドマックス | ポジション |
|----------|-------------|----------|----------|----------|----------|
| [お名前] | $[X] | $[X] | $[X] | $[X] | [Below/At/Above] |

### おすすめ商品
- 【具体的な補償の提言】
- 【お問い合わせ】
- 【適用可能であれば保持リスク】
``````

## コネクターが利用できる場合

**～コンペンスデータ** が接続されている場合:
- 役割、レベルおよび位置によって確認された市場のベンチマークを引っ張って下さい
- リアルタイム市場データに対するバンドを比較

**日中～日** が接続されている場合:
- バンド解析のための現在の従業員のコンプリートデータをプル
- アウターや保持リスクを自動的に識別

## ヒント

1. **所在地・事業所** — ベンチマークの場所を常に指定します。SF対オースティン対ロンドンは非常に異なります。
2. **ベースだけでなく、総コンプ** — 完全な画像の株式、ボーナス、利点を含める。
3. **データの機密保持** — データのやりとりは、機密性です。結果は会話にとどまります。

---

<details>
<summary>原文を開く</summary>

````text
---
name: comp-analysis
description: Analyze compensation — benchmarking, band placement, and equity modeling. Trigger with "what should we pay a [role]", "is this offer competitive", "model this equity grant", or when uploading comp data to find outliers and retention risks.
argument-hint: "<role, level, or dataset>"
---

# /comp-analysis

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Analyze compensation data for benchmarking, band placement, and planning. Helps benchmark compensation against market data for hiring, retention, and equity planning.

## Usage

```
/comp-analysis $ARGUMENTS
```

## What I Need From You

**Option A: Single role analysis**
"What should we pay a Senior Software Engineer in SF?"

**Option B: Upload comp data**
Upload a CSV or paste your comp bands. I'll analyze placement, identify outliers, and compare to market.

**Option C: Equity modeling**
"Model a refresh grant of 10K shares over 4 years at a $50 stock price."

## Compensation Framework

### Components of Total Compensation
- **Base salary**: Cash compensation
- **Equity**: RSUs, stock options, or other equity
- **Bonus**: Annual target bonus, signing bonus
- **Benefits**: Health, retirement, perks (harder to quantify)

### Key Variables
- **Role**: Function and specialization
- **Level**: IC levels, management levels
- **Location**: Geographic pay adjustments
- **Company stage**: Startup vs. growth vs. public
- **Industry**: Tech vs. finance vs. healthcare

### Data Sources
- **With ~~compensation data**: Pull verified benchmarks
- **Without**: Use web research, public salary data, and user-provided context
- Always note data freshness and source limitations

## Output

Provide percentile bands (25th, 50th, 75th, 90th) for base, equity, and total comp. Include location adjustments and company-stage context.

```markdown
## Compensation Analysis: [Role/Scope]

### Market Benchmarks
| Percentile | Base | Equity | Total Comp |
|------------|------|--------|------------|
| 25th | $[X] | $[X] | $[X] |
| 50th | $[X] | $[X] | $[X] |
| 75th | $[X] | $[X] | $[X] |
| 90th | $[X] | $[X] | $[X] |

**Sources:** [Web research, compensation data tools, or user-provided data]

### Band Analysis (if data provided)
| Employee | Current Base | Band Min | Band Mid | Band Max | Position |
|----------|-------------|----------|----------|----------|----------|
| [Name] | $[X] | $[X] | $[X] | $[X] | [Below/At/Above] |

### Recommendations
- [Specific compensation recommendations]
- [Equity considerations]
- [Retention risks if applicable]
```

## If Connectors Available

If **~~compensation data** is connected:
- Pull verified market benchmarks by role, level, and location
- Compare your bands against real-time market data

If **~~HRIS** is connected:
- Pull current employee comp data for band analysis
- Identify outliers and retention risks automatically

## Tips

1. **Location matters** — Always specify location for benchmarking. SF vs. Austin vs. London are very different.
2. **Total comp, not just base** — Include equity, bonus, and benefits for a complete picture.
3. **Keep data confidential** — Comp data is sensitive. Results stay in your conversation.
````

</details>
