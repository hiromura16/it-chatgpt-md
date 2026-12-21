# グラフを作成する

[総合目次](../../../README.md) ｜ [データ分析](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/create-viz/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`data/skills/create-viz/SKILL.md`

# /create-viz　データを可視化する

**スキル名**　`create-viz`  
**説明**　Pythonで公開資料に使える品質のグラフを作ります。クエリ結果やDataFrameのグラフ化、傾向や比較に合うグラフの選択、報告書や発表用の図の作成、カーソルを合わせると詳細が表示される機能や拡大・縮小機能が必要な場合に使います。  
**引数**　`<データソース> [グラフの種類]`

> 見慣れない仮の記号や名前がある場合、または接続中のツールを確認したい場合は [CONNECTORS.md](../../CONNECTORS.md) を参照してください。

Pythonで公開資料に使える品質のグラフを作ります。明確さ、正確さ、デザインの推奨事項に沿って、データからグラフを生成します。

## 使い方

```
/create-viz <データソース> [グラフの種類] [追加の指示]
```

## 作業の流れ

### 1. 依頼を理解する

次の項目を明らかにします。

- **データソース**　クエリの結果、貼り付けたデータ、CSV・Excelファイル、これから問い合わせるデータ。
- **グラフの種類**　明示されているか、提案が必要か。
- **目的**　探索、発表、報告書、ダッシュボードの一部。
- **対象読者**　技術チーム、経営陣、社外関係者。

### 2. データを取得する

**データウェアハウスに接続していて、クエリの実行が必要な場合**

1. クエリを作成して実行します。
2. 結果をpandasのDataFrameに読み込みます。

**データを貼り付けた場合やアップロードした場合**

1. データを解析してpandasのDataFrameに変換します。
2. 必要に応じて型の変換やNULLの処理などを行い、データを整えます。

**会話中の以前の分析からデータを使う場合**

1. 既存のデータを参照します。

### 3. グラフの種類を選ぶ

利用者が種類を指定していない場合、データと問いに基づき提案します。

| データの関係 | 推奨グラフ |
|---|---|
| 時間に伴う変化 | 折れ線グラフ |
| 分類間の比較 | 棒グラフ（分類が多ければ横棒） |
| 全体に占める内訳 | 積み上げ棒グラフ、面グラフ（6分類以上なら円グラフを避ける） |
| 値の分布 | ヒストグラム、箱ひげ図 |
| 二つの変数の相関 | 散布図 |
| 二つの変数の時系列比較 | 2軸の折れ線グラフ、集合棒グラフ |
| 地理情報 | 地域別の塗り分け地図 |
| 順位 | 横棒グラフ |
| 流れや工程 | サンキー図 |
| 関係の行列 | ヒートマップ |

種類の指定がなかった場合は、選んだ理由を簡単に説明します。

### 4. グラフを生成する

目的に応じて次のライブラリを選び、Pythonコードを書きます。

- **matplotlibとseaborn**　公開資料に使える静的なグラフに適します。既定の選択肢です。
- **plotly**　対話型のグラフや、利用者が操作できる機能を求める場合に適します。

**コードの要件**

```python
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# 業務用のスタイルを設定
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

# 適切なサイズで図を作成
fig, ax = plt.subplots(figsize=(10, 6))

# [グラフの種類に応じたコード]

# 次の項目を必ず含める
ax.set_title('内容を明確に表すタイトル', fontsize=14, fontweight='bold')
ax.set_xlabel('X軸のラベル', fontsize=11)
ax.set_ylabel('Y軸のラベル', fontsize=11)

# 数値を適切に整形
# - 割合は '0.452' を '45.2%' と表示
# - 通貨は '1200000' を '$1.2M' と表示
# - 大きな数は '2300' や '1500000' を '2.3K' や '1.5M' と表示

# 不要な装飾を削除
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig('chart_name.png', dpi=150, bbox_inches='tight')
plt.show()
```

### 5. デザイン上の推奨事項を適用する

**色**

- 色覚の違いに配慮した配色を統一して使います。
- 色には情報を伝える役割を持たせ、装飾だけの着色を避けます。
- 重要な点や傾向を対照的な色で強調します。
- 重要度の低い参考データはグレーで表示します。

**文字**

- タイトルには指標名に加えて分かったことを書きます。例えば「月別売上」を「売上は前年同期比23%増」にします。
- 軸ラベルは読みやすくします。できる限り90度回転させる配置を避けます。
- 理解しやすくなる場合は重要な点にデータラベルを付けます。

**配置**

- 適切な空白と余白を取ります。
- 凡例でデータを隠さないようにします。
- 自然な順序がない分類は、アルファベット順を避け、値の順に並べます。

**正確さ**

- 棒グラフのY軸はゼロから始めます。
- 誤解を招く軸の途中省略は避け、省略する場合は明示します。
- 複数の図を比較するときは目盛りを統一します。
- 数値は適切な精度で示し、小数点以下10桁まで表示するような過剰な表記を避けます。

### 6. 保存して提示する

1. 内容が分かるファイル名でPNG形式に保存します。
2. 利用者にグラフを表示します。
3. 利用者が修正できるよう、使ったコードを提示します。
4. 別の種類のグラフ、別のグループ分け、対象期間の拡大表示などの案を出します。

## 使用例

```
/create-viz 過去12か月の月別売上を折れ線グラフにし、傾向を強調してください。
```

```
/create-viz 製品別のNPSはこちらです。（データを貼り付ける）得点順に製品を並べた横棒グラフを作ってください。
```

```
/create-viz orders テーブルに問い合わせ、曜日別・時間帯別の注文量のヒートマップを作ってください。
```

## 使い方のヒント

- 詳細表示、拡大・縮小、絞り込みができるグラフが欲しい場合、「対話型」と伝えるとClaudeがplotlyを使います。
- 大きな文字と強いコントラストが必要な場合は「発表用」と指定します。
- 「2行2列で複数のグラフを並べてください」など、一度に複数のグラフを依頼できます。
- グラフは現在のディレクトリにPNGファイルとして保存されます。

---

<details>
<summary>原文を開く</summary>

````text
---
name: create-viz
description: Create publication-quality visualizations with Python. Use when turning query results or a DataFrame into a chart, selecting the right chart type for a trend or comparison, generating a plot for a report or presentation, or needing an interactive chart with hover and zoom.
argument-hint: "<data source> [chart type]"
---

# /create-viz - Create Visualizations

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Create publication-quality data visualizations using Python. Generates charts from data with best practices for clarity, accuracy, and design.

## Usage

```
/create-viz <data source> [chart type] [additional instructions]
```

## Workflow

### 1. Understand the Request

Determine:

- **Data source**: Query results, pasted data, CSV/Excel file, or data to be queried
- **Chart type**: Explicitly requested or needs to be recommended
- **Purpose**: Exploration, presentation, report, dashboard component
- **Audience**: Technical team, executives, external stakeholders

### 2. Get the Data

**If data warehouse is connected and data needs querying:**
1. Write and execute the query
2. Load results into a pandas DataFrame

**If data is pasted or uploaded:**
1. Parse the data into a pandas DataFrame
2. Clean and prepare as needed (type conversions, null handling)

**If data is from a previous analysis in the conversation:**
1. Reference the existing data

### 3. Select Chart Type

If the user didn't specify a chart type, recommend one based on the data and question:

| Data Relationship | Recommended Chart |
|---|---|
| Trend over time | Line chart |
| Comparison across categories | Bar chart (horizontal if many categories) |
| Part-to-whole composition | Stacked bar or area chart (avoid pie charts unless <6 categories) |
| Distribution of values | Histogram or box plot |
| Correlation between two variables | Scatter plot |
| Two-variable comparison over time | Dual-axis line or grouped bar |
| Geographic data | Choropleth map |
| Ranking | Horizontal bar chart |
| Flow or process | Sankey diagram |
| Matrix of relationships | Heatmap |

Explain the recommendation briefly if the user didn't specify.

### 4. Generate the Visualization

Write Python code using one of these libraries based on the need:

- **matplotlib + seaborn**: Best for static, publication-quality charts. Default choice.
- **plotly**: Best for interactive charts or when the user requests interactivity.

**Code requirements:**

```python
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Set professional style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

# Create figure with appropriate size
fig, ax = plt.subplots(figsize=(10, 6))

# [chart-specific code]

# Always include:
ax.set_title('Clear, Descriptive Title', fontsize=14, fontweight='bold')
ax.set_xlabel('X-Axis Label', fontsize=11)
ax.set_ylabel('Y-Axis Label', fontsize=11)

# Format numbers appropriately
# - Percentages: '45.2%' not '0.452'
# - Currency: '$1.2M' not '1200000'
# - Large numbers: '2.3K' or '1.5M' not '2300' or '1500000'

# Remove chart junk
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig('chart_name.png', dpi=150, bbox_inches='tight')
plt.show()
```

### 5. Apply Design Best Practices

**Color:**
- Use a consistent, colorblind-friendly palette
- Use color meaningfully (not decoratively)
- Highlight the key data point or trend with a contrasting color
- Grey out less important reference data

**Typography:**
- Descriptive title that states the insight, not just the metric (e.g., "Revenue grew 23% YoY" not "Revenue by Month")
- Readable axis labels (not rotated 90 degrees if avoidable)
- Data labels on key points when they add clarity

**Layout:**
- Appropriate whitespace and margins
- Legend placement that doesn't obscure data
- Sorted categories by value (not alphabetically) unless there's a natural order

**Accuracy:**
- Y-axis starts at zero for bar charts
- No misleading axis breaks without clear notation
- Consistent scales when comparing panels
- Appropriate precision (don't show 10 decimal places)

### 6. Save and Present

1. Save the chart as a PNG file with descriptive name
2. Display the chart to the user
3. Provide the code used so they can modify it
4. Suggest variations (different chart type, different grouping, zoomed time range)

## Examples

```
/create-viz Show monthly revenue for the last 12 months as a line chart with the trend highlighted
```

```
/create-viz Here's our NPS data by product: [pastes data]. Create a horizontal bar chart ranking products by score.
```

```
/create-viz Query the orders table and create a heatmap of order volume by day-of-week and hour
```

## Tips

- If you want interactive charts (hover, zoom, filter), mention "interactive" and Claude will use plotly
- Specify "presentation" if you need larger fonts and higher contrast
- You can request multiple charts at once (e.g., "create a 2x2 grid of charts showing...")
- Charts are saved to your current directory as PNG files
````

</details>
