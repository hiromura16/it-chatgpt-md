# 予算と実績の差異を分析する

[総合目次](../../../README.md) ｜ [経理・財務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/variance-analysis/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`finance/skills/variance-analysis/SKILL.md`

## 定義情報

- 登録名　`variance-analysis`
- 用途　財務変数を、物語の説明と滝分析でドライバーに分解します。予算対実際の期間経過した変化、収益または経費変動を分析したり、リーダーシップに対する分散コメントの準備をするときに使用します。
- 引数の例　「 `<line item>` `<period>` 対 `<comparison>`」


# 変種解析

**重要** : このスキルは、分散分析ワークフローを支援しますが、財務アドバイスを提供していません。すべての分析は、レポートで使用する前に、資格のある金融専門家によって審査されるべきです。

分散、材料のしきい値、物語的な生成、滝図法、予算対実際の対予測比較を分解するための技術。

## 変異分解技術

### 価格/ボリューム分解

最も基本的な分散分解。 収益、商品コスト、価格xボリュームとして表現できるメトリックに使用されます。

**方式:**
``````text
総変種 = 実際の - 予算(または前)

ボリューム効果 = (実際のボリューム - 予算のボリューム) x 予算価格
価格効果 = (実際の価格 - 予算価格) x 実際のボリューム
ミックスエフェクト = 残留(インタラクション・ター)、または割り当てられた比率

検証:ボリューム効果+価格効果=総変化
               (ミックスが価格・ボリューム条件に埋め込まれるとき)
``````

**3方向分解(分離ミックス):**
``````text
ボリューム効果 = (実際のボリューム - 予算のボリューム) x 予算価格x予算ミックス
価格効果 = (実際の価格 - 予算価格) x 予算ボリューム x 実際のミックス
ミックスエフェクト = 予算価格 x 予算ボリューム x (実際のミックス - 予算ミックス)
``````

**例 — 収益分散:**
- 予算:$ 50 = $500,000で10,000単位
- 実際の: $48 = $528,000で11,000単位
- 総出価:+$28,000 好ましい
  - ボリューム効果:+1,000単位x $50 = +$50,000(有利 - より多くのユニットを販売)
  - 価格効果: - $ 2 x 11,000単位 = - $ 22,000(非推奨) - ASPを下げる
  - ネット:+$28,000

### レート/ミックス分解

異なる単位経済でセグメント全体に混合率を分析するときに使用されます。

**方式:**
``````text
レート効果 = のSum of (実 Volume_i x (実効 Rate_i - 予算 Rate_i))
ミックスエフェクト = サムオブ(Budget Rate_i x (実演 Volume_i - 期待 Volume_i予算ミックス)
``````

**例 — 総証拠金:**
- A: 60%のマージン、プロダクトB:40%のマージン
- 予算ミックス: 50% A, 50% B → ブレンドマージン 50%
- 実際のミックス:40% A、60% B → ブレンドマージン48%
- ミックス効果は、マージン圧縮の2ppを説明します

### ヘッドカウント/報酬分解

給与と人件費の分析に使用されます。

``````text
トータルコンパバリンス = 実際の補償 - 予算の補償

以下に分解します。
1. 頭文字の分散 = (実際のHC - 予算HC) x 予算のAvg Comp
2. レートの分散 = (実際のAvg Comp - 予算Avg Comp) x 予算HC
3. ミックス分散=レベル/デパートミックスシフトによる違い
4. タイミング分散=計画よりも早く/遅刻を雇う(部分的期間効果)
5. 属性影響 = 計画されていない出発から節約 (部分的にバックフィルコストによるオフセット)
``````

### ジャンルの分解を抑える

営業費用分析に利用し、価格・ボリュームが適用されないとき。

``````text
トータルオプコンのバリエーション = 実際のオプエキス - 予算オプコン

以下で分解します。
1. ヘッドカウント駆動コスト(給与、給付、給与税、採用)
2. ボリューム駆動コスト(ホスティング、取引手数料、手数料、配送)
3. 旅行、イベント、プロフェッショナルサービス、マーケティングプログラム
4. 契約/固定費用(家賃、保険、ソフトウェアライセンス、サブスクリプション)
5. 一度/非再発(重度、法定決済、書き込みオフ、プロジェクトコスト)
6. タイミング/ファッスイング(期間対プラン間でシフトを抑える)
``````

## 重要性は、境界と調査のトリガーを投げる

### 境界の設定

物質性閾値は、どの変数が調査や物語的な説明を必要とするかを決定します。以下に基づいてしきい値を設定します:

1. **財務ステートメントの重要性:** 主ベンチマークの典型的に1〜5%(収入、総資産、純利益)
2. **ライン項目のサイズ:** より大きいライン項目は低いパーセントのしきい値を保証します
3. **揮発性:** 揮発性線項目は騒音を避けるためにより高いしきい値を必要とするかもしれません
4. **経営の注意:** どのような変動が決定されるのか

### 推奨境界フレームワーク

| 比較タイプ | ドルの閾値 | パーセンテージの閾値 | トリガー |
|----------------|-----------------|---------------------|---------|
| 実際の対予算 | 組織の特定 | 10% | 超過する |
| 実際の対前期 | 組織の特定 | 15% | 超過する |
| 実際の対予測 | 組織の特定 | 5% | 超過する |
| 連続(MoM) | 組織の特定 | 20% | 超過する |

※組織のサイズに基づいてドルのしきい値を設定します。 一般的な練習:所得文項目の収益の0.5%-1%。*

### 調査優先順位

複数の分散がしきい値を超える場合、次の方法で調査を優先します。

1. **最大の絶対ドルの分散** 最大のP&Lの影響
2. **最大のパーセンテージの分散** — プロセスの問題やエラーを示す可能性がある
3. **予想外方向** — トレンドや期待に反対する分散
4. **新規の分散** — 追跡されたアイテムがオフになりました
5. **累積/保留** 日々成長

## 変種解説のための物語の生成

### 各変種物語の構造

``````text
[ライン項目]: [Favorable/Unfavorable] $[amount]の分散([percentage])%)
[parison base] 対 [period]

ドライバー:【主運転者の説明】
[2-3 特定の分散のビジネス上の理由を説明する文
貢献因子の定量化

展望:【一回/続行する期待/改善/悪化】
行動: [必要ななし/モニター/調査/更新予報]
``````

### ナレーション品質チェックリスト

よい分散の物語はであるべきです:

- [ ] **仕様:** 実際のドライバーの名前は「想定以上に」ではなく、
- [ ] **定量化:** ドライバーのドルと比率の影響
- [ ] **キューサル:** 何が起こったのかだけでなく、それが起こった理由を説明する
- [ ] **フォワード・ビューイング:** 続行する分散が期待されているか否か
- [ ] **アクション可能な:** 必要なフォローアップまたは決定を識別する
- [ ] **簡潔:** 2-4 文、フィラーの段落ではなく

### 一般的な物語のアンチパターンは避けるために

- 「売上が高騰するにつれて、予算が高かった」(円 — 実際の説明なし)
- 「この期間を増加させた支出は、その費用がかかるのか?なぜか」
- 初期/レートの指定なし、正規化時
- アイテムが何であるかを説明せずに「ワンタイム」
- 素材の分散(さらに分解)のための「大きな小物」
- 最大のドライバーと無視するオフセットアイテムだけに焦点を当てる

## 滝図法

### コンセプト

滝(または橋)チャートは、あなたが肯定的なと負の貢献者シリーズを通して、別の値から別の値に得る方法を示しています。 分散分解を視覚化するために使用される。

### データ構造

``````text
開始値: [Base/Budget/Prior 期間の金額]
ドライバー:【署名された金額の積極因子一覧】
終了値: [実演/現行期間]

検証: 値の開始 + すべてのドライバーのSum = 終了値
``````

### テキストベースの滝フォーマット

チャートツールが利用できない場合は、テキストの滝として提示してください。

``````text
ウォーターフォール:収益 — Q4 実際の対 Q4 予算

Q4 予算収入 $10,000K
  |
  |-[+] ボリューム成長(新規顧客) +¥800K
  |-[+] 増幅収益(既存顧客) +¥400K
  |--[-] 値下げ・割引 - $200K
  |-[-] 焼成 / 請負 -$350K
  |-[+] FX tailwind +$50K
  |-[-] タイミング(Q1に滑りやすいお得な運賃) - $150K
  |
Q4 実際の収入 $10,550K

純変量:+$550K (+5.5%の好ましい)
``````

### 橋の調整のテーブル

調整テーブルで滝を補完する:

| ドライバー | 株式について | 変化の% | キュムティブ |
|--------|--------|---------------|------------|
| ボリューム成長 | +$800K | 145% | +$800K |
| 拡大収益 | +$400K | 73% | +$1,200K |
| 価格削減 | -$200K | -36% | +$1,000K |
| チュルン/契約 | -$350K | -64% | +$650K |
| FXテールウィンド | +$50K | 9% | +$700K |
| タイミング(ディール・スリップ) | -$150K | -27% | +$550K |
| **トータル・バリアンス** | **+$550K** | **100%** | |

※注: オフセット項目がある場合、個々のドライバーの割合は100%を超える場合があります。*

### 滝ベストプラクティス

1. 最大の正から最大負(または論理的なビジネスシーケンス)までの注文ドライバー
2. ドライバー最大5-8台まで、より小さいアイテムを「その他」に集約
3. 滝の調整(スタート+ドライバー=終了)を確認します。
4. カラーコード: 好ましい、不利なのための赤のための緑(視覚チャートで)
5. それぞれのバーを量と簡単な説明でラベル付け
6. 「トータル・バリアンス」サマリーバーを同梱

## 予算対実際の対予測の比較

### 3ウェイ比較フレームワーク

| メトリック | 予算 | 新着情報 | 実際の結果 | 仏Var ($) | 芽のVar(%) | キャストVar ($) | キャストVar (%) |
|--------|--------|----------|--------|-------------|-------------|---------------|---------------|
| 返品について | $X | $X | $X | $X | X% | $X | X% |
| COGS | $X | $X | $X | $X | X% | $X | X% |
| 利益総額 | $X | $X | $X | $X | X% | $X | X% |

### 比較ごとに使うとき

- **実際の対予算:** 年間業績測定、補償決定、取締役会報告。予算は年初頭に定められ、通常変更されない。
- **実際の対予測:** 運用管理、新規課題の特定。現在の期待を反映するために、定期的に(月または四半期)更新される。
- **予測対予算:** 計画通りに変化した期待を理解する。計画の精度の問題を特定するのに役立つ。
- **実際の対の前の期間:** トレンド分析、シーケンシャルパフォーマンス。予算が意味がないとき便利です(新しいビジネスライン、後方)。
- **実際の対前年:** 年収増量分析、季節性調整比較。

### 予測精度分析

計画を改善するために、正確な予測が時間をかけてどのように追跡するか:

``````text
予測精度 = 1 - |実効性|予測||||実績|

MAPE(平均値)=平均値|実例|/|実績|
``````

| 期間 | 新着情報 | 実際の結果 | バリアンス | 精度: |
|--------|----------|--------|----------|----------|
| ヤンマー | $X       | $X     | $X (X%)  | のXX% |
| 月別アーカイブ | $X       | $X     | $X (X%)  | のXX% |
| ...    | ...      | ...    | ...      | ...      |
| **エイベグ**|          |        | **MAPE** | **のXX%**  |

### 変化トレンド

悪意が年中進化して体系的なバイアスを識別する方法を追跡:

- **一貫して好ましい:** 予算が保守的すぎる(サンドバッギング)
- **一貫して不利:** 予算が攻撃的または実行上の問題である場合
- **不利な成長:** 性能や非現実的なターゲットを劣化させる
- **収縮の分散:** 年を通した予測精度(通常パターン)
- **揮発性:**予測不可能な事業または予報の悪い方法論

---

<details>
<summary>原文を開く</summary>

````text
---
name: variance-analysis
description: Decompose financial variances into drivers with narrative explanations and waterfall analysis. Use when analyzing budget vs. actual, period-over-period changes, revenue or expense variances, or preparing variance commentary for leadership.
argument-hint: "<line item> <period> vs <comparison>"
---

# Variance Analysis

**Important**: This skill assists with variance analysis workflows but does not provide financial advice. All analyses should be reviewed by qualified financial professionals before use in reporting.

Techniques for decomposing variances, materiality thresholds, narrative generation, waterfall chart methodology, and budget vs actual vs forecast comparisons.

## Variance Decomposition Techniques

### Price / Volume Decomposition

The most fundamental variance decomposition. Used for revenue, cost of goods, and any metric that can be expressed as Price x Volume.

**Formula:**
```
Total Variance = Actual - Budget (or Prior)

Volume Effect  = (Actual Volume - Budget Volume) x Budget Price
Price Effect   = (Actual Price - Budget Price) x Actual Volume
Mix Effect     = Residual (interaction term), or allocated proportionally

Verification:  Volume Effect + Price Effect = Total Variance
               (when mix is embedded in the price/volume terms)
```

**Three-way decomposition (separating mix):**
```
Volume Effect = (Actual Volume - Budget Volume) x Budget Price x Budget Mix
Price Effect  = (Actual Price - Budget Price) x Budget Volume x Actual Mix
Mix Effect    = Budget Price x Budget Volume x (Actual Mix - Budget Mix)
```

**Example — Revenue variance:**
- Budget: 10,000 units at $50 = $500,000
- Actual: 11,000 units at $48 = $528,000
- Total variance: +$28,000 favorable
  - Volume effect: +1,000 units x $50 = +$50,000 (favorable — sold more units)
  - Price effect: -$2 x 11,000 units = -$22,000 (unfavorable — lower ASP)
  - Net: +$28,000

### Rate / Mix Decomposition

Used when analyzing blended rates across segments with different unit economics.

**Formula:**
```
Rate Effect = Sum of (Actual Volume_i x (Actual Rate_i - Budget Rate_i))
Mix Effect  = Sum of (Budget Rate_i x (Actual Volume_i - Expected Volume_i at Budget Mix))
```

**Example — Gross margin variance:**
- Product A: 60% margin, Product B: 40% margin
- Budget mix: 50% A, 50% B → Blended margin 50%
- Actual mix: 40% A, 60% B → Blended margin 48%
- Mix effect explains 2pp of margin compression

### Headcount / Compensation Decomposition

Used for analyzing payroll and people-cost variances.

```
Total Comp Variance = Actual Compensation - Budget Compensation

Decompose into:
1. Headcount variance    = (Actual HC - Budget HC) x Budget Avg Comp
2. Rate variance         = (Actual Avg Comp - Budget Avg Comp) x Budget HC
3. Mix variance          = Difference due to level/department mix shift
4. Timing variance       = Hiring earlier/later than planned (partial-period effect)
5. Attrition impact      = Savings from unplanned departures (partially offset by backfill costs)
```

### Spend Category Decomposition

Used for operating expense analysis when price/volume is not applicable.

```
Total OpEx Variance = Actual OpEx - Budget OpEx

Decompose by:
1. Headcount-driven costs    (salaries, benefits, payroll taxes, recruiting)
2. Volume-driven costs       (hosting, transaction fees, commissions, shipping)
3. Discretionary spend       (travel, events, professional services, marketing programs)
4. Contractual/fixed costs   (rent, insurance, software licenses, subscriptions)
5. One-time / non-recurring  (severance, legal settlements, write-offs, project costs)
6. Timing / phasing          (spend shifted between periods vs plan)
```

## Materiality Thresholds and Investigation Triggers

### Setting Thresholds

Materiality thresholds determine which variances require investigation and narrative explanation. Set thresholds based on:

1. **Financial statement materiality:** Typically 1-5% of a key benchmark (revenue, total assets, net income)
2. **Line item size:** Larger line items warrant lower percentage thresholds
3. **Volatility:** More volatile line items may need higher thresholds to avoid noise
4. **Management attention:** What level of variance would change a decision?

### Recommended Threshold Framework

| Comparison Type | Dollar Threshold | Percentage Threshold | Trigger |
|----------------|-----------------|---------------------|---------|
| Actual vs Budget | Organization-specific | 10% | Either exceeded |
| Actual vs Prior Period | Organization-specific | 15% | Either exceeded |
| Actual vs Forecast | Organization-specific | 5% | Either exceeded |
| Sequential (MoM) | Organization-specific | 20% | Either exceeded |

*Set dollar thresholds based on your organization's size. Common practice: 0.5%-1% of revenue for income statement items.*

### Investigation Priority

When multiple variances exceed thresholds, prioritize investigation by:

1. **Largest absolute dollar variance** — biggest P&L impact
2. **Largest percentage variance** — may indicate process issue or error
3. **Unexpected direction** — variance opposite to trend or expectation
4. **New variance** — item that was on track and is now off
5. **Cumulative/trending variance** — growing each period

## Narrative Generation for Variance Explanations

### Structure for Each Variance Narrative

```
[Line Item]: [Favorable/Unfavorable] variance of $[amount] ([percentage]%)
vs [comparison basis] for [period]

Driver: [Primary driver description]
[2-3 sentences explaining the business reason for the variance, with specific
quantification of contributing factors]

Outlook: [One-time / Expected to continue / Improving / Deteriorating]
Action: [None required / Monitor / Investigate further / Update forecast]
```

### Narrative Quality Checklist

Good variance narratives should be:

- [ ] **Specific:** Names the actual driver, not just "higher than expected"
- [ ] **Quantified:** Includes dollar and percentage impact of each driver
- [ ] **Causal:** Explains WHY it happened, not just WHAT happened
- [ ] **Forward-looking:** States whether the variance is expected to continue
- [ ] **Actionable:** Identifies any required follow-up or decision
- [ ] **Concise:** 2-4 sentences, not a paragraph of filler

### Common Narrative Anti-Patterns to Avoid

- "Revenue was higher than budget due to higher revenue" (circular — no actual explanation)
- "Expenses were elevated this period" (vague — which expenses? why?)
- "Timing" without specifying what was early/late and when it will normalize
- "One-time" without explaining what the item was
- "Various small items" for a material variance (must decompose further)
- Focusing only on the largest driver and ignoring offsetting items

## Waterfall Chart Methodology

### Concept

A waterfall (or bridge) chart shows how you get from one value to another through a series of positive and negative contributors. Used to visualize variance decomposition.

### Data Structure

```
Starting value:  [Base/Budget/Prior period amount]
Drivers:         [List of contributing factors with signed amounts]
Ending value:    [Actual/Current period amount]

Verification:    Starting value + Sum of all drivers = Ending value
```

### Text-Based Waterfall Format

When a charting tool is not available, present as a text waterfall:

```
WATERFALL: Revenue — Q4 Actual vs Q4 Budget

Q4 Budget Revenue                                    $10,000K
  |
  |--[+] Volume growth (new customers)               +$800K
  |--[+] Expansion revenue (existing customers)      +$400K
  |--[-] Price reductions / discounting               -$200K
  |--[-] Churn / contraction                          -$350K
  |--[+] FX tailwind                                  +$50K
  |--[-] Timing (deals slipped to Q1)                 -$150K
  |
Q4 Actual Revenue                                    $10,550K

Net Variance: +$550K (+5.5% favorable)
```

### Bridge Reconciliation Table

Complement the waterfall with a reconciliation table:

| Driver | Amount | % of Variance | Cumulative |
|--------|--------|---------------|------------|
| Volume growth | +$800K | 145% | +$800K |
| Expansion revenue | +$400K | 73% | +$1,200K |
| Price reductions | -$200K | -36% | +$1,000K |
| Churn / contraction | -$350K | -64% | +$650K |
| FX tailwind | +$50K | 9% | +$700K |
| Timing (deal slippage) | -$150K | -27% | +$550K |
| **Total variance** | **+$550K** | **100%** | |

*Note: Percentages can exceed 100% for individual drivers when there are offsetting items.*

### Waterfall Best Practices

1. Order drivers from largest positive to largest negative (or in logical business sequence)
2. Keep to 5-8 drivers maximum — aggregate smaller items into "Other"
3. Verify the waterfall reconciles (start + drivers = end)
4. Color-code: green for favorable, red for unfavorable (in visual charts)
5. Label each bar with both the amount and a brief description
6. Include a "Total Variance" summary bar

## Budget vs Actual vs Forecast Comparisons

### Three-Way Comparison Framework

| Metric | Budget | Forecast | Actual | Bud Var ($) | Bud Var (%) | Fcast Var ($) | Fcast Var (%) |
|--------|--------|----------|--------|-------------|-------------|---------------|---------------|
| Revenue | $X | $X | $X | $X | X% | $X | X% |
| COGS | $X | $X | $X | $X | X% | $X | X% |
| Gross Profit | $X | $X | $X | $X | X% | $X | X% |

### When to Use Each Comparison

- **Actual vs Budget:** Annual performance measurement, compensation decisions, board reporting. Budget is set at the beginning of the year and typically not changed.
- **Actual vs Forecast:** Operational management, identifying emerging issues. Forecast is updated periodically (monthly or quarterly) to reflect current expectations.
- **Forecast vs Budget:** Understanding how expectations have changed since planning. Useful for identifying planning accuracy issues.
- **Actual vs Prior Period:** Trend analysis, sequential performance. Useful when budget is not meaningful (new business lines, post-acquisition).
- **Actual vs Prior Year:** Year-over-year growth analysis, seasonality-adjusted comparison.

### Forecast Accuracy Analysis

Track how accurate forecasts are over time to improve planning:

```
Forecast Accuracy = 1 - |Actual - Forecast| / |Actual|

MAPE (Mean Absolute Percentage Error) = Average of |Actual - Forecast| / |Actual| across periods
```

| Period | Forecast | Actual | Variance | Accuracy |
|--------|----------|--------|----------|----------|
| Jan    | $X       | $X     | $X (X%)  | XX%      |
| Feb    | $X       | $X     | $X (X%)  | XX%      |
| ...    | ...      | ...    | ...      | ...      |
| **Avg**|          |        | **MAPE** | **XX%**  |

### Variance Trending

Track how variances evolve over the year to identify systematic bias:

- **Consistently favorable:** Budget may be too conservative (sandbagging)
- **Consistently unfavorable:** Budget may be too aggressive or execution issues
- **Growing unfavorable:** Deteriorating performance or unrealistic targets
- **Shrinking variance:** Forecast accuracy improving through the year (normal pattern)
- **Volatile:** Unpredictable business or poor forecasting methodology
````

</details>
