# 統計分析を行う

[総合目次](../../../README.md) ｜ [データ分析](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/statistical-analysis/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`data/skills/statistical-analysis/SKILL.md`

## 定義情報

- 登録名　`statistical-analysis`
- 用途　記述的な統計情報、傾向分析、慣性検出、仮説検査を含む統計手法を適用します。分布を分析するときに使用してください。, 意義のテスト, 異常を検出する, 相関の計算, または統計結果の解釈.
- 利用者による呼び出し　`false`


# 統計分析スキル

統計的クレームを慎重に判断する際の記述統計、傾向分析、知覚検査、およびガイダンス。

## 記述的統計法

### セントラル・テンデンシティ

データセンターの適切な測定値を選択します。

| サイチュエーション | 利用条件 | おすすめの理由 |
|---|---|---|
| 対称分布、非アウター | 意味: | ほとんどの効率的な推定器 |
| スクワット分布 | メディアン | 工房から工房まで |
| 組織的または元のデータ | モード | 数値以外のオプションのみ |
| アウトリア(例えば、ユーザーごとの収益)で高度にスキュード | メディア+意味 | レポートの両方;ギャップはスキューを示しています |

**常にビジネスメトリックの手段を報告し、一緒にメディアン.** 著しく掘り下げると、データがスキュードされ、単独で誤解を招くことになります。

### スプレッドとバリエーション

- **標準偏差** : 平均値がどのくらいの頻度で低下するか。通常分散したデータで使用します。
- **インタークォリティアレンジ(IQR)** : p25からp75までの距離。 堅牢なから外れ。 串焼きデータで使用してください。
- **変動係数(CV)** : StdDev/Mean. 異なるスケールでメトリック間での分散性を比較するために使用します。
- **レンジ** : 最大マイナス最小値。 感知性から遠近距離まで、データの素早い感覚を得られる。

### ビジネスコンテキストのパーセンタイル

単独で意味よりも豊かな物語を伝えるために重要なパーセンシーを報告:

``````text
p1: 1%未満(床/最低の典型的な値)
p5: 正常な範囲の低い端
p25: 最初の象形
p50: 媒体(典型的なユーザー)
p75: 第三の象形
p90: 上位10%/パワーユーザー
p95: 正常な範囲の高い端
p99: 1% / 極端なユーザー
``````

**事例紹介** : 「セッションの時間は4.2分ですが、セッション1回あたり22分以上でご利用いただくユーザーの最上位10%が最大7.8分まで引きます。」

### 流通の記述

分析するすべての数値分布を特徴付ける:

- **形状:** : ノーマル、右スキュード、左スキュード、二段、均一、重荷
- **インフォメーション** : 意味とメディアン(それら間のギャップ)
- **スプレッド** : 標準偏差またはIQR
- **アトリエ** : どのくらいの極端なのでしょうか?
- **バウンド** : 天然床(ゼロ)や天井(100%)はありますか?

## トレンド分析と予測

### トレンドの特定

**移動平均** スムーズなノイズ:
``````text
# 7日間の移動平均(週1回分の季節で毎日データを保存しておくと良い)
df['ma_7d'] = df['metric'].rolling(window=7, min_periods=1).mean()

# 28日移動平均(週1回と月間パターン)
df['ma_28d'] = df['metric'].rolling(window=28, min_periods=1).mean()
``````

**期間超過期間比較**:
- 週1回(週2回):先週の同じ日と比較して下さい
- 月間(MoM):前年同期比
- 年上の(YoY):季節営業のための金規格
- 同日～最終年:特定のカレンダーの日を比較

**成長率**:
``````text
単純成長:(現在の - 前) / 前
CAGR:(終了/始まり) ^(1 /年) - 1
ログ成長: ln(current/以前の) -- 揮発性シリーズの方が良好
``````

### 季節性検出

定期的なパターンをチェック:
1. 生のタイムシリーズをプロット -- 目視検査最初に
2. 週平均計算:週単位のパターンが明確?
3. 月平均計算:年間サイクルはありますか?
4. 期間を比較するときは、常にヨーイまたは同じ期間の比較を使用して、季節性のある傾向を汚染することを避ける

### 予測(簡易方法)

ビジネスアナリスト(データサイエンティストではない)には、簡単な方法を使用します。

- **ネイブ・予測** : 明日 = 今日. ベースラインとして使用.
- **季節限定のネイブ** : 明日 = 先週/年と同じ日。
- **リニアトレンド** : 歴史データにラインを合わせます。 明確な線形傾向のためだけ。
- **平均予測の移動** : 予測として平均を追跡する

**常に不確実性を伝えます** . 範囲を提供, ポイントの推定値ではありません:
- 「月間トレンドを3ヵ月に合わせ、翌月10K-12Kのサインアップが期待されます」
- 月次は11,234のサインアップを正確に取得しません。

**データの科学者にエスカレーションするとき** : 非線形傾向、複数の季節性、外部要因(マーケティング支出、休日)、または資源配分の予測精度の問題。

## アウトリエと異常検知

### 統計的方法

**Zスコア方式**(通常分散データの場合):
``````text
z_scores = (df['value'] - df['value'].mean()) / df['value'].std()
outliers = df[abs(z_scores) > 3]  # 3つの標準的な偏差以上
``````

**IQRメソッド**(非正規分布に強い):
``````text
Q1 = df['value'].quantile(0.25)
Q3 = df['value'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
outliers = df[(df['value'] < lower_bound) | (df['value'] > upper_bound)]
``````

**パーセンタイル方式** (簡単な):
``````text
outliers = df[(df['value'] < df['value'].quantile(0.01)) |
              (df['value'] > df['value'].quantile(0.99))]
``````

### 取扱分野

自動的に外れを取らない。代わりに:

1. **調査研究** : このデータエラー、正当な極端な値、または異なる人口ですか?
2. **データエラー** : 修正または削除(例、負の年齢、1970年タイムスタンプ)
3. **純正極端** : 堅牢な統計(代わりにメディア)を使って、それらを保存する
4. **異なる人口** : 別々の分析(例、企業対SMB顧客)のためにそれらをセグメント化

**自分が何をしたかを報告する** : 「取引量で47レコード(0.3%)を除外する >$50K、一括注文が個別に分析される」

### 時間シリーズ異常検知

時系列で異常な値を検出するため:

1. 想定値(平均値または同期間末値の取得)
2. 予想から絶対偏差
3. しきい値(典型的に2-3の残留期間)を超えてフラグの逸脱
4. 点異常(単一異常値)とポイント(持続シフト)の区別

## 仮説のテストの基礎

### 使用する場面

観察された違いが現実的であるか、またはランダムなチャンスのためにできるかどうかを決定する必要があるときに仮説テストを使用してください。 一般的なシナリオ:

- A/Bテスト結果: バリアントBはAよりも優れていますか?
- 比較前:製品が実際にメトリックを移動したのか?
- セグメント比較:企業のお客様は、本当により高い保持を持っていますか?

### フレームワーク

1. **核仮説 (H0)** : 違いはありません(デフォルト仮定)
2. **代替仮説 (H1)** : 違いがあります
3. **重要度(アルファ)を選択してください** : 通常0.05(偽陽の5%チャンス)
4. **試験統計とp値の計算**
5. **通訳** : p &lt; alpha の場合、H0 を拒絶する(実際の違いの証拠)

### 共通テスト

| シナリオ | 試験結果 | 使用する場面 |
|---|---|---|
| 2つのグループの平均値を比較 | t-test(独立) | 通常のデータ、2グループ |
| 2つのグループ比率を比較する | z-test 比例 | 変換率、バイナリ結果 |
| ペアリングされた測定値を比較する | ペアリングtテスト | 同一団体の前後に |
| 3+グループの平均値 | ANOVA | 複数のセグメントまたは多様体 |
| 非常態データ、2グループ | マン・ウィットニー U テスト | 軸線メトリック、元のデータ |
| 部門間の会 | チンスクエアテスト | 2つの分類変数 |

### 実用的意義対統計的意義

**統計的意義** チャンスにとらわれず、違いは違っている。

**実用的な意義** 業務上の決定に問題が生じた場合、その違いは大きくなります。

違いは統計的に重要でありながら、実質的に意味のない(大検体と共通)。常に報告する:
- **効果のサイズ** : 差分が大きいのは?(例えば、「Variant B は 0.3 パーセント ポイントによる変換を改善しました」)
- **機密間隔** : 可塑性真の効果の範囲は何ですか?
- **業務への影響** : 収益、ユーザー、その他のビジネス用語にどのような意味で翻訳されるのでしょうか?

### サンプル サイズ 考慮事項

- 小さいサンプルは重要なp値と、信頼できない結果を作り出します
- 比率のための親指のルール:基本的な信頼性のためのグループごとの少なくとも30のでき事を必要とします
- 小さい効果(例えば、1%の転換率の変更)を検出するために、グループごとの観察の幾千が必要であるかもしれません
- もしサンプルが小さい場合は、「グループごとの200の観測のみで、X%よりも効果を小さくするだけのパワー」と言います。

## 統計的な主張について慎重になるとき

### 相関関係は原因ではありません

相関関係を見つけたら、明示的に検討してください。
- **逆キャッシエーション** : 多分BはAを引き起こし、Bが原因ではない
- **変数の統合** : A と B の両方の原因となる C
- **コインシス** : 十分な変数により、微妙な相関は避けられない

**言うことができるもの** : 「X機能を利用するユーザーは30%の高保持率」
**より多くの証拠なしで言うことができないもの** : 「Xは30%の高保持率を発揮する」

### 複数の比較問題

複数の仮説を試すと、その一部は「重要」となります。
- p=0.05 で 20 メトリックをテストする ~1 は偽りなく有意
- 異なるものを見つける前に、多くのセグメントを見ている場合は、注意してください
- Bonferroniの修正(テスト数によるアルファを分割)または実行されたテストの数を複数の比較で調整する

### シンプソンのパラドックス

集計されたデータの傾向は、データがセグメント化されるときに逆にすることができます。
- 結論がキーセグメント全体で保持されているかどうかを常にチェック
- 例: 全体変換が進んでいますが、コンバージョンは各セグメントで下がります。なぜなら、コンバージョンはコンバートのセグメントにシフトしたからです。

### 生存者バイアス

データをセットに「生存」するエンティティティを分析することができます。
- アクティブユーザを分析すると、急にしたユーザーを無視します
- 成功した企業が失敗した人を無視する分析
- 常に尋ねます: 「このデータセットから誰が欠落しているのか、そしてその包含は結論を変えますか?」

### エコロジー・フォールシー

集計傾向は個人に適用されない場合があります。
- 「Xの高騰に伴うカウントはY」とは「Xが高騰する個人差はY」という意味ではありません。
- 個々のケースにグループレベルの検索を適用することに注意

### 特定の数値の固定

偽の精度に反する:
- 「炉は4.73%次の四半期になります」保証よりも多くの確実性を意味します
- 好適範囲:「歴史パターンに基づく4～6%の焼成を期待」
- 適切にラウンド:「約5%」は、多くの場合、「4.73%」よりも正直です

---

<details>
<summary>原文を開く</summary>

````text
---
name: statistical-analysis
description: Apply statistical methods including descriptive stats, trend analysis, outlier detection, and hypothesis testing. Use when analyzing distributions, testing for significance, detecting anomalies, computing correlations, or interpreting statistical results.
user-invocable: false
---

# Statistical Analysis Skill

Descriptive statistics, trend analysis, outlier detection, hypothesis testing, and guidance on when to be cautious about statistical claims.

## Descriptive Statistics Methodology

### Central Tendency

Choose the right measure of center based on the data:

| Situation | Use | Why |
|---|---|---|
| Symmetric distribution, no outliers | Mean | Most efficient estimator |
| Skewed distribution | Median | Robust to outliers |
| Categorical or ordinal data | Mode | Only option for non-numeric |
| Highly skewed with outliers (e.g., revenue per user) | Median + mean | Report both; the gap shows skew |

**Always report mean and median together for business metrics.** If they diverge significantly, the data is skewed and the mean alone is misleading.

### Spread and Variability

- **Standard deviation**: How far values typically fall from the mean. Use with normally distributed data.
- **Interquartile range (IQR)**: Distance from p25 to p75. Robust to outliers. Use with skewed data.
- **Coefficient of variation (CV)**: StdDev / Mean. Use to compare variability across metrics with different scales.
- **Range**: Max minus min. Sensitive to outliers but gives a quick sense of data extent.

### Percentiles for Business Context

Report key percentiles to tell a richer story than mean alone:

```
p1:   Bottom 1% (floor / minimum typical value)
p5:   Low end of normal range
p25:  First quartile
p50:  Median (typical user)
p75:  Third quartile
p90:  Top 10% / power users
p95:  High end of normal range
p99:  Top 1% / extreme users
```

**Example narrative**: "The median session duration is 4.2 minutes, but the top 10% of users spend over 22 minutes per session, pulling the mean up to 7.8 minutes."

### Describing Distributions

Characterize every numeric distribution you analyze:

- **Shape**: Normal, right-skewed, left-skewed, bimodal, uniform, heavy-tailed
- **Center**: Mean and median (and the gap between them)
- **Spread**: Standard deviation or IQR
- **Outliers**: How many and how extreme
- **Bounds**: Is there a natural floor (zero) or ceiling (100%)?

## Trend Analysis and Forecasting

### Identifying Trends

**Moving averages** to smooth noise:
```python
# 7-day moving average (good for daily data with weekly seasonality)
df['ma_7d'] = df['metric'].rolling(window=7, min_periods=1).mean()

# 28-day moving average (smooths weekly AND monthly patterns)
df['ma_28d'] = df['metric'].rolling(window=28, min_periods=1).mean()
```

**Period-over-period comparison**:
- Week-over-week (WoW): Compare to same day last week
- Month-over-month (MoM): Compare to same month prior
- Year-over-year (YoY): Gold standard for seasonal businesses
- Same-day-last-year: Compare specific calendar day

**Growth rates**:
```
Simple growth: (current - previous) / previous
CAGR: (ending / beginning) ^ (1 / years) - 1
Log growth: ln(current / previous)  -- better for volatile series
```

### Seasonality Detection

Check for periodic patterns:
1. Plot the raw time series -- visual inspection first
2. Compute day-of-week averages: is there a clear weekly pattern?
3. Compute month-of-year averages: is there an annual cycle?
4. When comparing periods, always use YoY or same-period comparisons to avoid conflating trend with seasonality

### Forecasting (Simple Methods)

For business analysts (not data scientists), use straightforward methods:

- **Naive forecast**: Tomorrow = today. Use as a baseline.
- **Seasonal naive**: Tomorrow = same day last week/year.
- **Linear trend**: Fit a line to historical data. Only for clearly linear trends.
- **Moving average forecast**: Use trailing average as the forecast.

**Always communicate uncertainty**. Provide a range, not a point estimate:
- "We expect 10K-12K signups next month based on the 3-month trend"
- NOT "We will get exactly 11,234 signups next month"

**When to escalate to a data scientist**: Non-linear trends, multiple seasonalities, external factors (marketing spend, holidays), or when forecast accuracy matters for resource allocation.

## Outlier and Anomaly Detection

### Statistical Methods

**Z-score method** (for normally distributed data):
```python
z_scores = (df['value'] - df['value'].mean()) / df['value'].std()
outliers = df[abs(z_scores) > 3]  # More than 3 standard deviations
```

**IQR method** (robust to non-normal distributions):
```python
Q1 = df['value'].quantile(0.25)
Q3 = df['value'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
outliers = df[(df['value'] < lower_bound) | (df['value'] > upper_bound)]
```

**Percentile method** (simplest):
```python
outliers = df[(df['value'] < df['value'].quantile(0.01)) |
              (df['value'] > df['value'].quantile(0.99))]
```

### Handling Outliers

Do NOT automatically remove outliers. Instead:

1. **Investigate**: Is this a data error, a genuine extreme value, or a different population?
2. **Data errors**: Fix or remove (e.g., negative ages, timestamps in year 1970)
3. **Genuine extremes**: Keep them but consider using robust statistics (median instead of mean)
4. **Different population**: Segment them out for separate analysis (e.g., enterprise vs. SMB customers)

**Report what you did**: "We excluded 47 records (0.3%) with transaction amounts >$50K, which represent bulk enterprise orders analyzed separately."

### Time Series Anomaly Detection

For detecting unusual values in a time series:

1. Compute expected value (moving average or same-period-last-year)
2. Compute deviation from expected
3. Flag deviations beyond a threshold (typically 2-3 standard deviations of the residuals)
4. Distinguish between point anomalies (single unusual value) and change points (sustained shift)

## Hypothesis Testing Basics

### When to Use

Use hypothesis testing when you need to determine whether an observed difference is likely real or could be due to random chance. Common scenarios:

- A/B test results: Is variant B actually better than A?
- Before/after comparison: Did the product change actually move the metric?
- Segment comparison: Do enterprise customers really have higher retention?

### The Framework

1. **Null hypothesis (H0)**: There is no difference (the default assumption)
2. **Alternative hypothesis (H1)**: There is a difference
3. **Choose significance level (alpha)**: Typically 0.05 (5% chance of false positive)
4. **Compute test statistic and p-value**
5. **Interpret**: If p < alpha, reject H0 (evidence of a real difference)

### Common Tests

| Scenario | Test | When to Use |
|---|---|---|
| Compare two group means | t-test (independent) | Normal data, two groups |
| Compare two group proportions | z-test for proportions | Conversion rates, binary outcomes |
| Compare paired measurements | Paired t-test | Before/after on same entities |
| Compare 3+ group means | ANOVA | Multiple segments or variants |
| Non-normal data, two groups | Mann-Whitney U test | Skewed metrics, ordinal data |
| Association between categories | Chi-squared test | Two categorical variables |

### Practical Significance vs. Statistical Significance

**Statistical significance** means the difference is unlikely due to chance.

**Practical significance** means the difference is large enough to matter for business decisions.

A difference can be statistically significant but practically meaningless (common with large samples). Always report:
- **Effect size**: How big is the difference? (e.g., "Variant B improved conversion by 0.3 percentage points")
- **Confidence interval**: What's the range of plausible true effects?
- **Business impact**: What does this translate to in revenue, users, or other business terms?

### Sample Size Considerations

- Small samples produce unreliable results, even with significant p-values
- Rule of thumb for proportions: Need at least 30 events per group for basic reliability
- For detecting small effects (e.g., 1% conversion rate change), you may need thousands of observations per group
- If your sample is small, say so: "With only 200 observations per group, we have limited power to detect effects smaller than X%"

## When to Be Cautious About Statistical Claims

### Correlation Is Not Causation

When you find a correlation, explicitly consider:
- **Reverse causation**: Maybe B causes A, not A causes B
- **Confounding variables**: Maybe C causes both A and B
- **Coincidence**: With enough variables, spurious correlations are inevitable

**What you can say**: "Users who use feature X have 30% higher retention"
**What you cannot say without more evidence**: "Feature X causes 30% higher retention"

### Multiple Comparisons Problem

When you test many hypotheses, some will be "significant" by chance:
- Testing 20 metrics at p=0.05 means ~1 will be falsely significant
- If you looked at many segments before finding one that's different, note that
- Adjust for multiple comparisons with Bonferroni correction (divide alpha by number of tests) or report how many tests were run

### Simpson's Paradox

A trend in aggregated data can reverse when data is segmented:
- Always check whether the conclusion holds across key segments
- Example: Overall conversion goes up, but conversion goes down in every segment -- because the mix shifted toward a higher-converting segment

### Survivorship Bias

You can only analyze entities that "survived" to be in your dataset:
- Analyzing active users ignores those who churned
- Analyzing successful companies ignores those that failed
- Always ask: "Who is missing from this dataset, and would their inclusion change the conclusion?"

### Ecological Fallacy

Aggregate trends may not apply to individuals:
- "Countries with higher X have higher Y" does NOT mean "individuals with higher X have higher Y"
- Be careful about applying group-level findings to individual cases

### Anchoring on Specific Numbers

Be wary of false precision:
- "Churn will be 4.73% next quarter" implies more certainty than is warranted
- Prefer ranges: "We expect churn between 4-6% based on historical patterns"
- Round appropriately: "About 5%" is often more honest than "4.73%"
````

</details>
