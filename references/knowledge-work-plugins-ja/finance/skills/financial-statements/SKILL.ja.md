# 財務諸表を作成する

[総合目次](../../../README.md) ｜ [経理・財務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/financial-statements/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`finance/skills/financial-statements/SKILL.md`

## 定義情報

- 登録名　`financial-statements`
- 用途　経理分析と経常期間比較と分散解析で財務ステートメント(収入ステートメント、バランスシート、キャッシュフロー)を生成します。月間または四半期ごとのP&Lの準備、書籍の閉鎖、および予算に応じた材料の分散をフラグする必要があり、リーダーシップレビューのための財務要約を構築したり、GAAPプレゼンテーション要件や期間調整を検討したりすることができます。
- 引数の例　"<frequency> <period>"


# /financial-statements

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

**重要** : このコマンドは財務諸表ワークフローを支援しますが、金融アドバイスを提供していません。すべてのステートメントは、レポートやファイリングで使用する前に、有資格の財務専門家によってレビューする必要があります。

経理ステートメントを期間比比較と分散分析で生成します。下にあるワークフローは、所得ステートメント生成を経由して歩きます。残高シートとキャッシュフローの参照形式、GAAPプレゼンテーション要件(ASC 220/210/230)、一般的な期間調整は、参考資料として含まれています。

## 使い方

``````text
/financial-statements <period-type> <period>
``````

### 引数

- `period-type` — 報告期間タイプ:
  - `monthly` — 月間、年月前比較で1か月のP&L
  - `quarterly` — 四半期前四半期比と前年度四半期比のP&L
  - `annual` — 年中前の比較でフルイヤーP&L
  - `ytd` — 年始のP&LとYTD比較
- `period` — 報告期間(例: `2024-12` , `2024-Q4` , `2024` )

## 作業の流れ

### 1. 財務データ収集

~~erp または ~~data 倉庫が接続されている場合:
- 指定された期間の試算残高または所得申告データを引き出す
- 比較期間データ(前年度、予算/見通し)を請求する
- プレゼンテーションのためのアカウント階層とグループ化をプル

データソースが接続されていない場合:
> 財務データを自動で引き出すために、 ~~erp または ~~data 倉庫を接続します。また、トライアル残高データを貼り付けたり、スプレッドシートをアップロードしたり、分析のために収入ステートメントデータを提供したりすることもできます。

ユーザーに提供するためにプロンプト:
- 現行の収益と経費データ(アカウントまたはカテゴリ別)
- 比較期間データ(年・前年・予算)
- 既知の調整やリフィケーション

### 2. 収入声明の生成

標準的な複数のコラムのフォーマットで現在:

``````text
継続的な状況
期間:【期間の説明】
(その他記載されていない限り、数千本)

                              現行優先変種予算
                              期間($) (%) 数量 VA ($)
                              --------   --------   --------   --------   --------  --------
REVENUE
  商品の収益 $XX,XXX $XX,XXX $X,XXX X.X% $XX,XXX $X,XXX
  サービスの収益 $ XX、XXX $ XX、XXX $ X、XXX X% $ XX、XXX $ XX、XXX
  その他の収益 $XX、XXX $XX、XXX $X、XXX X% $XX、XXX $X、XXX
                              --------   --------   --------              --------  --------
対称リバイナ $XX,XXX $XXX,XXX $XX% $XXXX,XXX $XX,XXX

返信の費用
  [コスト] $ XX、XXX $ XX、XXX $ X、XXX X% $ XX、XXX $ XX、XXX $ X、XXX
                              --------   --------   --------              --------  --------
ブロンズプロフィット $XX、XXX $XXX、XXX $X、XXX X% $XX、XXX $X、XXX
  総合マージン XX% XX.X%

動作の拡張
  研究開発 $XX、XXX $XX、XXX $X、XXX X% $XX、XXX $X、XXX
  セールス&マーケティング $ XX、XXX $ XX、XXX $ XX% $ XX、XXX $ XX、XXX
  管理 $XX、XXX $XX、XXX $X、XXX X% $XX、XXX $X、XXX
                              --------   --------   --------              --------  --------
対称動作例 $XX,XXX $XX,XXX $X,XXX $X,XXX X.X% $XX,XXX $X,XXX

オペレーティング·インカム (LOSS) $ XX,XXX $XX,XXX $X,XXX $X,XXX X.X% $XX,XXX $X,XXX
  オペレーティング・マージンXXX% XX.X%

その他のインカム(EXPENSE)
  利息所得 $ XX、XXX $ XX、XXX $ X、XXX X.X%
  利息費用($XX、XXX) ($XXX、XXX) $X、XXX X.X%
  その他, ネット $XX,XXX $XX,XXX $X,XXX X.X%
                              --------   --------   --------
対面のインカム(EXPENSE) $ XX、XXX $ XX、XXX $ XX、XXX X.X%

近日発売予定の「XXX」、XXX $XX、XXX $X、XXX XX%
  所得税の費用 $XX、XXX $XX、XXX $X、XXX X.X%
                              --------   --------   --------

NET INCOME (LOSS) $XX,XXX $XX,XXX $X,XXX $X% $XXX,XXX $X,XXX
  ネットマージンXX% XX.X%
``````

### 3. 変化解析

各ライン項目の計算とフラグ材料の分散.

#### 変種計算

各行項目の計算:
- **ドルの分散:** 現行期間 - 事前期間(または現在の期間-予算)
- **パーセンテージの分散:**(現行～先着)/ |Prior|x100
- **ベーシスポイント変更:** 証拠金・比率、基本ポイント(1bp = 0.01%)の急激な変化

#### 物質性閾値

調査を必要とする「材料」の分散を構成するものを定義します。 一般的なアプローチ:

- **固定ドルのしきい値:** 設定金額を超えたバリエーション(例:$50K、$100K)
- **パーセンテージのしきい値:** 設定したパーセンテージを上回るバリエーション(例:10%、15%)
- **結合される:** ドルまたはパーセンテージの閾値が超過される
- **スケール:** 大きさとボラティリティに基づいて異なるラインアイテムの異なるしきい値

※閾値(組織の調整)例:*

| ライン項目 サイズ | ドルの閾値 | パーセンテージの閾値 |
|---------------|-----------------|---------------------|
| > $10M        | $500K           | 5%                  |
| $1M - $10M    | $100K           | 10%                 |
| &lt; $1M         | $50K            | 15%                 |

#### 変化分解

コンポーネントのドライバーに合計分散を破壊:

- **容積/量の効果:** 事前の期間料金でボリュームの変更
- **率/価格の効果:** 現行の期間の料金/価格変更
- **組合せの効果:** 異なる料金/証拠金を含む項目間の組成物シフト
- **新規/非連続アイテム:** 1期に存在するものではなく、他のものではないもの
- **ワンタイム/非再発アイテム:** 繰り返す予定のないアイテム
- **タイミングの効果:** 期間間のシフト項目(実行速度の真の変化ではない)
- **通貨効果:** 翻訳結果のFXレート変更の影響

#### 調査と評価

各材料の分散のため:
1. 分散性($と%)を定量化
2. 好ましいか、または不利なかどうかを識別します
3. 上記カテゴリを使用してドライバに分解
4. 業務上の理由を解説する
5. 分散が一時的であるか、トレンド変化を表すかを評価する
6. 必要なアクション(ファーザー調査、予測更新、プロセス変更)に注意して下さい

### 4. 主要なメートルの概観

``````text
主要設備
                              現在の優先変更
収益成長(%) X.X%
総証拠金(%) XX.X% XX.X% X.X% X.X pp
動作マージン(%) XX.X% XX.X% X.X.X pp
純正率(%) XX.X% XX.X% X.X.X pp
収益の%としてOpEx XX.X% XX% X.X% X.X pp
有効な税率(%) XX.X% XX.X% X.X.X pp
``````

### 5. 物質的な変化の概観

調査を必要とするすべての材料の変数をリスト:

| ライン項目 | 変奏曲 ($) | 変化(%) | インフォメーション | 予備運転者 | 対応 |
|-----------|-------------|-------------|-----------|-------------------|--------|
| [アイテム] | のりば,XXX | X.X%        | ウンファフ。 | [既知の場合には] | 調査研究 |

### 6. 出力

提供:
1. 比較による所得ステートメントのフォーマット
2. 主要メトリックスの概要
3. 調査の旗とリストする物質的な変化
4. 未説明の分散のための推奨フォローアップ質問
5. 特定の分散にドリルするオファー `/flux`

## GAAPプレゼンテーションの要件

### 所得税(ASC 220 / IAS 1)

- 所得・経費の全ての項目を一定期間に認めたもの
- 自然(材料、労働、減価償却)または機能(COGS、R&D、S&M、G&A)による費用を分類する—米国企業にとってより一般的である
- 機能別に分類された場合、非推奨化、償却、およびノートの自然による従業員の利益率を開示します
- 営業・非運営品を別途提示
- 所得税の費用を別々の線として表示する
- 米国GAAPとIFRSの両国で、特異的な商品が禁止されています。
- 別途、消費税の純利益を分配

**一般的なプレゼンテーションの検討:**

- **収入のdisaggregation:** ASC 606は、自然、量、タイミング、収益の不確実性が経済要因の影響を受ける可能性があるカテゴリーに収益の不一致を要求します
- **株式ベースの補償:** 機能費のカテゴリ(R&D、S&M、G&A)内で、ノートで開示したSBCの総括で分類
- **再建費用:** 資料の提示、またはノート開示による運用費に含めた場合は別途提示
- **非GAAPの調節:** GAAP以外の対策(決算発表において共通)を提示する場合、明確にラベルを付けてGAAPに再構成する

### バランスシート(ASC 210 / IAS 1)

- 現行資産と非現在の資産と負債の区別
- Current: 12ヶ月以内に、使用、または決済する予定(または、動作サイクルが長い場合)
- 流動性(第一液)の順に現物資産 — 米国標準慣行
- クレジット損失の許容額の受理可能表示ネット(ASC 326)
- 蓄積された非推奨の純を示す特性および装置
- グッドウィルは、毎年障害のためにテストされていない(ASC 350)
- リース:運用および金融リース(ASC 842)の適切な資産とリース債務を認識

### キャッシュフローステートメント(ASC 230 / IAS 7)

- 間接方式は最も一般的です(正当所得で始まり、非キャッシュ項目の調整)
- 直接方法が許されているが、まれに使用されていない(補足間接的な調整が必要)
- 有利な納税・所得税は、開示しなければならない(顔やメモの)
- 個別に開示する非キャッシュ投資および資金調達活動(リースに基づく資産の取得、取得のために発行される株式等)
- 現金同等物:3か月以内の元の成熟度と短期、高流動投資

## バランスシート参照フォーマット

``````text
ASSETS
現在の資産
  現金及び現金同等物
  短期投資
  受取可能なアカウント、ネット
  導入事例
  払戻し費用及びその他の現物資産
現行資産の総本数

非現役資産
  プロパティと機器、ネット
  運用リース 利用資産の適正化
  グッドウィル
  有形資産、純
  長期投資
  その他非現在の資産
投資資産の合計

トータルアセット

リアビリティーとストークホールダーの設備
現在の能力
  支払可能なアカウント
  事故の責任
  売上高、現在の部分
  長期借金の現在の部分
  運用リース責任、現行部分
  その他の現在の負債
現行の責任

非流用性
  長期債務
  不確定な収益、非電流
  運用リース責任、非電流
  その他非現在の負債
完全非流用負債

責任の合計

株主資本の株式
  普通株式
  追加の支払済資本金
  保有利益(累積分)
  累積他の総合所得(損失)
  トレアリー株式
株主資本の総株式

法的責任と在庫業者の設備
``````

## キャッシュフローステートメント参照形式(間接方法)

``````text
開業活動の事例
純利益(損失)
純利益を運用から純現金に交換する調整:
  減価償却と償却
  株式ベースの補償
  債務発行コストの償却
  所得税の控除
  資産の処分に関する損失(gain)
  減災費用
  その他の非キャッシュアイテム
運用資産および責任の変化:
  受取可能なアカウント
  導入事例
  プリペイド費用とその他の資産
  支払可能なアカウント
  事故の責任
  利益を延期
  その他の責任
ネットキャッシュ(利用)による運用活動

投資活動からの流れ
  物件・設備の購入
  投資の買付け
  投資の売買・成熟度から受け継がれ
  取得、取得済現金の純
  その他の投資活動
投資活動による純現金(使用済み)

金融活動の事例
  債務の発行から受け継がれ
  債務の返済
  普通株式の発行から受け継がれ
  普通株式の買取
  支払った配当
  債務発行費用の支払い
  その他 資金調達活動
ネットキャッシュ(利用)による資金調達活動

現金での為替レート変更の影響

現金および現金同等物における純増減(減少)
現金及び現金同等物、期間の始まり
現金及び現金同等物、期間終了
``````

## 一般的な調整とリフィケーションクラス

### 期間終了調整

1. **資格:** 被保険者による記録費が未払い(AP の請求、給与計算、利息の請求)
2. **退役:** 前払い費用の調整、売上の延期、期間の繰延コストの調整
3. **減価償却と償却:** 固定資産と無形スケジュールによる定期減価償却/償却
4. **悪い債務条項:** 経年分析と過去の損失率に基づく信用損失の許容度を調整する
5. **在庫の調節:** 記録の書き込みダウン、削除、または在庫の削除
6. **FXの評価:** 長期滞在費で外国通貨の減損金資産と債務をリベート
7. **税制:** 記録電流と繰延所得税の費用
8. **公平な価値の調節:** 市場投資、デリバティブ、その他の公正な価値項目へのマークツー・マーケット

### 再分類

1. **現行/非現在の再分類:** 長期借入金を12か月以内に再分類
2. **取引口座のネット:** 総資産に対する純正の許容差、総資産に対する減価償却
3. **社内の除去:** 連結における社内の残高と取引を解消
4. **中断された操作:** 中断された操作の結果を別々のライン項目に分類する
5. **平衡方法調節:** 投資主収入/株式投資の損失の記録共有
6. **区分の再分類:** 取引が正しくセグメント別に分類されていることを確認します

---

<details>
<summary>原文を開く</summary>

````text
---
name: financial-statements
description: Generate financial statements (income statement, balance sheet, cash flow) with period-over-period comparison and variance analysis. Use when preparing a monthly or quarterly P&L, closing the books and need to flag material variances, comparing actuals to budget, building a financial summary for leadership review, or looking up GAAP presentation requirements and period-end adjustments.
argument-hint: "<frequency> <period>"
---

# /financial-statements

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

**Important**: This command assists with financial statement workflows but does not provide financial advice. All statements should be reviewed by qualified financial professionals before use in reporting or filings.

Generate financial statements with period-over-period comparison and variance analysis. The workflow below walks through income statement generation; balance sheet and cash flow statement reference formats, GAAP presentation requirements (ASC 220/210/230), and common period-end adjustments are included as supporting reference material.

## Usage

```
/financial-statements <period-type> <period>
```

### Arguments

- `period-type` — The reporting period type:
  - `monthly` — Single month P&L with prior month and prior year month comparison
  - `quarterly` — Quarter P&L with prior quarter and prior year quarter comparison
  - `annual` — Full year P&L with prior year comparison
  - `ytd` — Year-to-date P&L with prior year YTD comparison
- `period` — The period to report (e.g., `2024-12`, `2024-Q4`, `2024`)

## Workflow

### 1. Gather Financial Data

If ~~erp or ~~data warehouse is connected:
- Pull trial balance or income statement data for the specified period
- Pull comparison period data (prior period, prior year, budget/forecast)
- Pull account hierarchy and groupings for presentation

If no data source is connected:
> Connect ~~erp or ~~data warehouse to pull financial data automatically. You can also paste trial balance data, upload a spreadsheet, or provide income statement data for analysis.

Prompt the user to provide:
- Current period revenue and expense data (by account or category)
- Comparison period data (prior period, prior year, and/or budget)
- Any known adjustments or reclassifications

### 2. Generate Income Statement

Present in standard multi-column format:

```
INCOME STATEMENT
Period: [Period description]
(in thousands, unless otherwise noted)

                              Current    Prior      Variance   Variance   Budget    Budget
                              Period     Period     ($)        (%)        Amount    Var ($)
                              --------   --------   --------   --------   --------  --------
REVENUE
  Product revenue             $XX,XXX    $XX,XXX    $X,XXX     X.X%       $XX,XXX   $X,XXX
  Service revenue             $XX,XXX    $XX,XXX    $X,XXX     X.X%       $XX,XXX   $X,XXX
  Other revenue               $XX,XXX    $XX,XXX    $X,XXX     X.X%       $XX,XXX   $X,XXX
                              --------   --------   --------              --------  --------
TOTAL REVENUE                 $XX,XXX    $XX,XXX    $X,XXX     X.X%       $XX,XXX   $X,XXX

COST OF REVENUE
  [Cost items]                $XX,XXX    $XX,XXX    $X,XXX     X.X%       $XX,XXX   $X,XXX
                              --------   --------   --------              --------  --------
GROSS PROFIT                  $XX,XXX    $XX,XXX    $X,XXX     X.X%       $XX,XXX   $X,XXX
  Gross Margin                XX.X%      XX.X%

OPERATING EXPENSES
  Research & development      $XX,XXX    $XX,XXX    $X,XXX     X.X%       $XX,XXX   $X,XXX
  Sales & marketing           $XX,XXX    $XX,XXX    $X,XXX     X.X%       $XX,XXX   $X,XXX
  General & administrative    $XX,XXX    $XX,XXX    $X,XXX     X.X%       $XX,XXX   $X,XXX
                              --------   --------   --------              --------  --------
TOTAL OPERATING EXPENSES      $XX,XXX    $XX,XXX    $X,XXX     X.X%       $XX,XXX   $X,XXX

OPERATING INCOME (LOSS)       $XX,XXX    $XX,XXX    $X,XXX     X.X%       $XX,XXX   $X,XXX
  Operating Margin            XX.X%      XX.X%

OTHER INCOME (EXPENSE)
  Interest income             $XX,XXX    $XX,XXX    $X,XXX     X.X%
  Interest expense           ($XX,XXX)  ($XX,XXX)   $X,XXX     X.X%
  Other, net                  $XX,XXX    $XX,XXX    $X,XXX     X.X%
                              --------   --------   --------
TOTAL OTHER INCOME (EXPENSE)  $XX,XXX    $XX,XXX    $X,XXX     X.X%

INCOME BEFORE TAXES           $XX,XXX    $XX,XXX    $X,XXX     X.X%
  Income tax expense          $XX,XXX    $XX,XXX    $X,XXX     X.X%
                              --------   --------   --------

NET INCOME (LOSS)             $XX,XXX    $XX,XXX    $X,XXX     X.X%       $XX,XXX   $X,XXX
  Net Margin                  XX.X%      XX.X%
```

### 3. Variance Analysis

For each line item, calculate and flag material variances.

#### Variance Calculation

For each line item, calculate:
- **Dollar variance:** Current period - Prior period (or current period - budget)
- **Percentage variance:** (Current - Prior) / |Prior| x 100
- **Basis point change:** For margins and ratios, express change in basis points (1 bp = 0.01%)

#### Materiality Thresholds

Define what constitutes a "material" variance requiring investigation. Common approaches:

- **Fixed dollar threshold:** Variances exceeding a set dollar amount (e.g., $50K, $100K)
- **Percentage threshold:** Variances exceeding a set percentage (e.g., 10%, 15%)
- **Combined:** Either the dollar OR percentage threshold is exceeded
- **Scaled:** Different thresholds for different line items based on their size and volatility

*Example thresholds (adjust for your organization):*

| Line Item Size | Dollar Threshold | Percentage Threshold |
|---------------|-----------------|---------------------|
| > $10M        | $500K           | 5%                  |
| $1M - $10M    | $100K           | 10%                 |
| < $1M         | $50K            | 15%                 |

#### Variance Decomposition

Break down total variance into component drivers:

- **Volume/quantity effect:** Change in volume at prior period rates
- **Rate/price effect:** Change in rate/price at current period volume
- **Mix effect:** Shift in composition between items with different rates/margins
- **New/discontinued items:** Items present in one period but not the other
- **One-time/non-recurring items:** Items that are not expected to repeat
- **Timing effect:** Items shifting between periods (not a true change in run rate)
- **Currency effect:** Impact of FX rate changes on translated results

#### Investigation and Narrative

For each material variance:
1. Quantify the variance ($ and %)
2. Identify whether favorable or unfavorable
3. Decompose into drivers using the categories above
4. Provide a narrative explanation of the business reason
5. Assess whether the variance is temporary or represents a trend change
6. Note any actions required (further investigation, forecast update, process change)

### 4. Key Metrics Summary

```
KEY METRICS
                              Current    Prior      Change
Revenue growth (%)                                  X.X%
Gross margin (%)              XX.X%      XX.X%      X.X pp
Operating margin (%)          XX.X%      XX.X%      X.X pp
Net margin (%)                XX.X%      XX.X%      X.X pp
OpEx as % of revenue          XX.X%      XX.X%      X.X pp
Effective tax rate (%)        XX.X%      XX.X%      X.X pp
```

### 5. Material Variance Summary

List all material variances requiring investigation:

| Line Item | Variance ($) | Variance (%) | Direction | Preliminary Driver | Action |
|-----------|-------------|-------------|-----------|-------------------|--------|
| [Item]    | $X,XXX      | X.X%        | Unfav.    | [If known]        | Investigate |

### 6. Output

Provide:
1. Formatted income statement with comparisons
2. Key metrics summary
3. Material variance listing with investigation flags
4. Suggested follow-up questions for unexplained variances
5. Offer to drill into any specific variance with `/flux`

## GAAP Presentation Requirements

### Income Statement (ASC 220 / IAS 1)

- Present all items of income and expense recognized in a period
- Classify expenses either by nature (materials, labor, depreciation) or by function (COGS, R&D, S&M, G&A) — function is more common for US companies
- If classified by function, disclose depreciation, amortization, and employee benefit costs by nature in the notes
- Present operating and non-operating items separately
- Show income tax expense as a separate line
- Extraordinary items are prohibited under both US GAAP and IFRS
- Discontinued operations presented separately, net of tax

**Common presentation considerations:**

- **Revenue disaggregation:** ASC 606 requires disaggregation of revenue into categories that depict how the nature, amount, timing, and uncertainty of revenue are affected by economic factors
- **Stock-based compensation:** Classify within the functional expense categories (R&D, S&M, G&A) with total SBC disclosed in notes
- **Restructuring charges:** Present separately if material, or include in operating expenses with note disclosure
- **Non-GAAP adjustments:** If presenting non-GAAP measures (common in earnings releases), clearly label and reconcile to GAAP

### Balance Sheet (ASC 210 / IAS 1)

- Distinguish between current and non-current assets and liabilities
- Current: expected to be realized, consumed, or settled within 12 months (or the operating cycle if longer)
- Present assets in order of liquidity (most liquid first) — standard US practice
- Accounts receivable shown net of allowance for credit losses (ASC 326)
- Property and equipment shown net of accumulated depreciation
- Goodwill is not amortized — tested for impairment annually (ASC 350)
- Leases: recognize right-of-use assets and lease liabilities for operating and finance leases (ASC 842)

### Cash Flow Statement (ASC 230 / IAS 7)

- Indirect method is most common (start with net income, adjust for non-cash items)
- Direct method is permitted but rarely used (requires supplemental indirect reconciliation)
- Interest paid and income taxes paid must be disclosed (either on the face or in notes)
- Non-cash investing and financing activities disclosed separately (e.g., assets acquired under leases, stock issued for acquisitions)
- Cash equivalents: short-term, highly liquid investments with original maturities of 3 months or less

## Balance Sheet Reference Format

```
ASSETS
Current Assets
  Cash and cash equivalents
  Short-term investments
  Accounts receivable, net
  Inventory
  Prepaid expenses and other current assets
Total Current Assets

Non-Current Assets
  Property and equipment, net
  Operating lease right-of-use assets
  Goodwill
  Intangible assets, net
  Long-term investments
  Other non-current assets
Total Non-Current Assets

TOTAL ASSETS

LIABILITIES AND STOCKHOLDERS' EQUITY
Current Liabilities
  Accounts payable
  Accrued liabilities
  Deferred revenue, current portion
  Current portion of long-term debt
  Operating lease liabilities, current portion
  Other current liabilities
Total Current Liabilities

Non-Current Liabilities
  Long-term debt
  Deferred revenue, non-current
  Operating lease liabilities, non-current
  Other non-current liabilities
Total Non-Current Liabilities

Total Liabilities

Stockholders' Equity
  Common stock
  Additional paid-in capital
  Retained earnings (accumulated deficit)
  Accumulated other comprehensive income (loss)
  Treasury stock
Total Stockholders' Equity

TOTAL LIABILITIES AND STOCKHOLDERS' EQUITY
```

## Cash Flow Statement Reference Format (Indirect Method)

```
CASH FLOWS FROM OPERATING ACTIVITIES
Net income (loss)
Adjustments to reconcile net income to net cash from operations:
  Depreciation and amortization
  Stock-based compensation
  Amortization of debt issuance costs
  Deferred income taxes
  Loss (gain) on disposal of assets
  Impairment charges
  Other non-cash items
Changes in operating assets and liabilities:
  Accounts receivable
  Inventory
  Prepaid expenses and other assets
  Accounts payable
  Accrued liabilities
  Deferred revenue
  Other liabilities
Net Cash Provided by (Used in) Operating Activities

CASH FLOWS FROM INVESTING ACTIVITIES
  Purchases of property and equipment
  Purchases of investments
  Proceeds from sale/maturity of investments
  Acquisitions, net of cash acquired
  Other investing activities
Net Cash Provided by (Used in) Investing Activities

CASH FLOWS FROM FINANCING ACTIVITIES
  Proceeds from issuance of debt
  Repayment of debt
  Proceeds from issuance of common stock
  Repurchases of common stock
  Dividends paid
  Payment of debt issuance costs
  Other financing activities
Net Cash Provided by (Used in) Financing Activities

Effect of exchange rate changes on cash

Net Increase (Decrease) in Cash and Cash Equivalents
Cash and cash equivalents, beginning of period
Cash and cash equivalents, end of period
```

## Common Adjustments and Reclassifications

### Period-End Adjustments

1. **Accruals:** Record expenses incurred but not yet paid (AP accruals, payroll accruals, interest accruals)
2. **Deferrals:** Adjust prepaid expenses, deferred revenue, and deferred costs for the period
3. **Depreciation and amortization:** Book periodic depreciation/amortization from fixed asset and intangible schedules
4. **Bad debt provision:** Adjust allowance for credit losses based on aging analysis and historical loss rates
5. **Inventory adjustments:** Record write-downs for obsolete, slow-moving, or impaired inventory
6. **FX revaluation:** Revalue foreign-currency-denominated monetary assets and liabilities at period-end rates
7. **Tax provision:** Record current and deferred income tax expense
8. **Fair value adjustments:** Mark-to-market investments, derivatives, and other fair-value items

### Reclassifications

1. **Current/non-current reclassification:** Reclassify long-term debt maturing within 12 months to current
2. **Contra account netting:** Net allowances against gross receivables, accumulated depreciation against gross assets
3. **Intercompany elimination:** Eliminate intercompany balances and transactions in consolidation
4. **Discontinued operations:** Reclassify results of discontinued operations to a separate line item
5. **Equity method adjustments:** Record share of investee income/loss for equity method investments
6. **Segment reclassifications:** Ensure transactions are properly classified by operating segment
````

</details>
