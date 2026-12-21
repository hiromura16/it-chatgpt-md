# 分析結果を検証する

[総合目次](../../../README.md) ｜ [データ分析](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/validate-data/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`data/skills/validate-data/SKILL.md`

# /validate-data　分析結果を共有前に検証する

**スキル名**　`validate-data`  
**説明**　分析を共有する前に、手法、正確さ、偏りを点検します。関係者に発表する前のレビュー、計算や集計ロジックの抜き取り確認、SQLクエリの結果の妥当性確認、データが実際に結論を裏付けているかの評価に使います。  
**引数**　`<検証する分析>`

> 見慣れない仮の記号や名前がある場合、または接続中のツールを確認したい場合は [CONNECTORS.md](../../CONNECTORS.md) を参照してください。

関係者と共有する前に、分析の正確さ、手法、偏りの可能性を確認します。結果の信頼度を評価し、改善案を示します。

## 使い方

```
/validate-data <検証する分析>
```

次のような形で分析を渡せます。

- 会話中の文書や報告書
- ファイル（Markdown、ノートブック、表計算）
- SQLクエリと実行結果
- グラフとその元データ
- 手法と分析結果の説明

## 作業の流れ

### 1. 手法と前提を確認する

次の項目を調べます。

- **問いの立て方**　答えるべき問いに答えているか。別の解釈ができないか。
- **データの選択**　適切なテーブルやデータセットを使っているか。期間は妥当か。
- **母集団の定義**　分析対象を正しく定義しているか。意図しない除外がないか。
- **指標の定義**　明確で一貫しているか。関係者の理解と一致しているか。
- **基準と比較**　公平な比較か。対象期間、コホートの規模、背景事情は比較できる条件か。

### 2. 提出前の品質チェックリストを使う

後述のチェックリストに従って、データ品質、計算、妥当性、見せ方を確認します。

### 3. よくある分析の落とし穴を確認する

後述の一覧に沿って、結合による行数の急増、生存者バイアス、途中の期間と完了した期間の比較、分母の変化、平均値同士の平均、タイムゾーンの違い、選択バイアスを順に確認します。

### 4. 計算と集計を検証する

できる範囲で抜き取り確認を行います。

- 主要な数値をいくつか独立に再計算します。
- 小計の和が合計に一致するか確かめます。
- 割合を足すと100%になるはずの箇所で、合計が100%またはそれに近い値になるか調べます。
- 前年同期比や前月比で、基準期間が正しいか確認します。
- すべての指標で絞り込み条件を一貫して適用しているか検証します。

後述する妥当性の確認手法（数値の大きさ、複数の方法による照合、要調査の兆候の検出）を使います。

### 5. 可視化を評価する

グラフを含む分析では次の点を確認します。

- 軸は適切な値から始まっているか。棒グラフはゼロから始まるか。
- 比較するグラフ同士で目盛りが統一されているか。
- グラフのタイトルは表示内容を正確に表しているか。
- ざっと読んだ人が誤解するおそれはないか。
- 軸の途中省略、不均一な間隔、立体効果が見た目を歪めていないか。

### 6. 説明と結論を評価する

次の点を確認します。

- 提示したデータが結論を裏付けているか。
- ほかの解釈もあることに触れているか。
- 不確実性を適切に伝えているか。
- 調査結果から論理的に提言を導いているか。
- 証拠の強さに見合った確信度か。

### 7. 改善を提案する

実際に取り組める具体的な提案を行います。

- 結論の裏付けを強くする追加分析
- 明示すべき注意点や限界
- 要点がより伝わるグラフや説明の切り口
- 関係者が知りたいはずの、欠けている背景情報

### 8. 信頼度を評価する

次の3段階で分析を評価します。

**共有可能**　手法が妥当で、計算を検証済みで、注意点も明記されています。軽微な改善提案はありますが、共有を妨げる問題はありません。

**注意点を添えて共有可能**　分析は概ね正しいものの、関係者に伝える必要がある具体的な限界や前提があります。伝えるべき注意点を列挙します。

**要修正**　共有前に解決すべき誤り、手法の問題、分析漏れが見つかりました。必要な修正を優先順に列挙します。

## 出力形式

```
## 検証報告書

### 総合評価　[共有可能／注意点を添えて共有可能／要修正]

### 手法の確認
[進め方、データ選択、定義に関する所見]

### 見つかった問題
1. [重大度　高／中／低] [問題の説明と影響]
2. …

### 計算の抜き取り確認
- [指標]　[検証済み／不一致あり]
- …

### 可視化の確認
[グラフや視覚表現の問題点]

### 改善提案
1. [改善内容とその重要性]
2. …

### 関係者に必ず伝える注意点
- [伝えるべき注意点]
- …
```

---

## 提出前の品質チェックリスト

分析を関係者と共有する前に、この項目を順に確認します。

### データ品質の確認

- [ ] **出典の検証**　使用したテーブルとデータの出典を確認した。問いに対して適切なものを選んでいる。
- [ ] **鮮度**　分析に必要な新しさを満たし、いつ時点のデータかを記載した。
- [ ] **完全性**　想定外の時系列の抜けや対象グループの欠落がない。
- [ ] **NULLの処理**　主要列のNULL率を調べ、除外、補完、注意表示などで適切に処理した。
- [ ] **重複排除**　結合の誤りや元レコードの重複による二重計上がないことを確認した。
- [ ] **絞り込みの検証**　すべてのWHERE句とフィルターが正しく、意図しない除外がない。

### 計算の確認

- [ ] **集計ロジック**　集計対象外の列をすべてGROUP BYに含め、集計単位が分析の粒度と合っている。
- [ ] **分母の正しさ**　率や百分率の計算に正しい分母を使い、分母がゼロでない。
- [ ] **日付の対応**　同じ長さの期間を比較している。途中までの期間は除外するか注記した。
- [ ] **結合の正しさ**　INNERとLEFTを使い分け、多対多の結合で件数が膨らんでいない。
- [ ] **指標の定義**　関係者が定めた定義と一致し、違いはすべて明記した。
- [ ] **小計の合計**　内訳の合計が全体と一致すべき箇所で一致している。不一致なら対象の重複などの理由を説明した。

### 妥当性の確認

- [ ] **数値の範囲**　値が妥当な範囲にある。売上額は負でなく、割合は0〜100%の範囲にある。
- [ ] **傾向の連続性**　時系列に説明のつかない急増や急減がない。
- [ ] **他資料との照合**　主要な数値が既知の資料（ダッシュボード、過去の報告書、財務データ）と一致する。
- [ ] **桁の確認**　売上総額がおおむね想定の規模にあり、利用者数が既知の数字と一致する。
- [ ] **境界例**　対象者がいないグループ、活動がゼロの期間、新しく加わった対象など、境界での振る舞いを確認した。

### 見せ方の確認

- [ ] **グラフの正確さ**　棒グラフはゼロから始まり、軸にラベルがあり、複数の図で目盛りが統一されている。
- [ ] **数値の書式**　精度は適切で、通貨や割合の表記を統一し、必要な箇所に桁区切りを入れた。
- [ ] **タイトルの明確さ**　タイトルから指標と読み取れる知見が分かり、日付範囲も記載した。
- [ ] **注意点の明示**　既知の限界と前提を明記した。
- [ ] **再現性**　提供した文書に基づいてほかの人が同じ分析を再現できる。

## データ分析でよくある落とし穴

### 結合による行数の急増

**問題**　多対多の結合で気付かないうちに行数が増え、件数や合計が膨らみます。

**検出方法**

```sql
-- 結合の前後で行数を確認
SELECT COUNT(*) FROM table_a;  -- 1,000
SELECT COUNT(*) FROM table_a a JOIN table_b b ON a.id = b.a_id;  -- 3,500（要注意）
```

**予防方法**

- 結合後は必ず行数を確認します。
- 件数が増えたら、実際の関係が1対1か1対多かを調べます。
- 結合を介して対象の数を数えるときは `COUNT(*)` の代わりに `COUNT(DISTINCT a.id)` を使います。

### 生存者バイアス

**問題**　現在残っている対象だけを分析し、削除済みの対象、解約者、失敗例を見落とします。

**例**

- 「現在の利用者」の行動分析では、解約者が抜けます。
- 「自社製品を使っている企業」だけを見ると、評価した後に離れた企業が抜けます。
- 成功例だけの特徴を調べ、失敗例を調べない場合も該当します。

**予防方法**　結論を出す前に「このデータセットに含まれていないのは誰か」と問いかけます。

### 途中までの期間と完了した期間の比較

**問題**　期間の一部だけの値を、期間全体の値と比較します。

**例**

- 1月が終わっていないのに「1月の売上は50万ドル、12月は80万ドルだった」と比較する。
- 水曜日の時点で先週の丸1週間と比較し、「今週の登録数は落ちている」と述べる。

**予防方法**　完了した期間だけに絞るか、月の同じ日まで、または同じ日数で比較します。

### 分母の変化

**問題**　期間によって分母が変わり、率を比較できなくなります。

**例**

- 「対象となる利用者」の数え方を変えたため転換率が改善した。
- 「活動中」の定義を更新したため解約率が変化した。

**予防方法**　比較対象の全期間で定義を統一し、変更は明記します。

### 平均値同士の平均

**問題**　グループの大きさが違うと、集計済みの平均値を単純に平均しても正しい結果になりません。

**例**

- グループA　100人、平均売上50ドル
- グループB　10人、平均売上200ドル
- 誤り　平均の単純平均＝（50＋200）÷2＝125ドル
- 正解　加重平均＝（100×50＋10×200）÷110＝63.64ドル

**予防方法**　常に生データから集計し、集計済みの平均値同士を単純に平均しないようにします。

### タイムゾーンの不一致

**問題**　データソースによってタイムゾーンが違うと、対応関係がずれます。

**例**

- イベントのタイムスタンプはUTC、利用者が見る日付は現地時間。
- 日次集計ごとに締め時刻が違う。

**予防方法**　分析前にすべてのタイムスタンプを一つのタイムゾーン（推奨はUTC）に統一します。使用したタイムゾーンを記録します。

### グループ分けによる選択バイアス

**問題**　測定対象の結果をグループ分けの条件に使い、論理が循環します。

**例**

- 「利用開始手続きを完了した人は継続率が高い」。完了するかを本人が選んだことによる偏りがあります。
- 「ヘビーユーザーは売上が大きい」。そもそも売上が大きい人をヘビーユーザーと呼んでいました。

**予防方法**　施策を受ける前の特徴に基づきグループを定義し、施策の結果を条件に使わないようにします。

### その他の統計上の落とし穴

- **シンプソンのパラドックス**　全体の集計とグループごとの集計で傾向が逆転する。
- 十分な根拠なしに**相関を因果関係として示す**。
- **標本数の少なさ**により結論が不安定になる。
- **外れ値が平均値に大きく影響する**。中央値を使うべきか検討する。
- **多重検定や結果の選り好み**により、有意な結果だけを取り上げる。
- **先読みバイアス**　将来の情報を使って過去の出来事を説明する。
- 特定の説明に都合のよい**期間だけを選ぶ**。

## 結果の妥当性確認

### 数値の大きさの確認

重要な数値は、直感的にもおかしな点がないか確かめます。

| 指標の種類 | 確認する内容 |
|---|---|
| 利用者数 | 既知の月間・日間アクティブ利用者数（MAU・DAU）と一致するか。 |
| 売上 | 既知の年間経常収益（ARR）と比較して妥当な桁か。 |
| 転換率 | 0〜100%の範囲内か。ダッシュボードと一致するか。 |
| 成長率 | 前月比で50%以上の成長は現実的か。データに問題がないか。 |
| 平均値 | 把握している分布から見て妥当か。 |
| 百分率 | グループ別の割合を足すとおおむね100%になるか。 |

### 複数の方法による照合

1. **同じ指標を二通りの方法で計算**し、一致するか確認します。
2. **個別レコードを抜き取り確認**し、いくつかの対象について手作業でデータを追います。
3. **既知の基準値と比較**し、公開済みのダッシュボード、財務報告書、過去の分析と照合します。
4. **逆算**します。例えば売上総額がXなら、利用者1人あたりの売上に利用者数を掛けるとおおむねXになるか確認します。
5. **境界を確認**します。1日、1人、1分類だけに絞った場合に、結果が妥当か調べます。

### 調査すべき兆候

- 明確な原因が見当たらないのに前の期間から50%を超えて変化した指標。
- 件数や合計がきれいな切りのよい数。フィルターや既定値に問題がある可能性があります。
- 率がちょうど0%または100%。データの欠落が疑われます。
- 仮説と完全に一致する結果。現実のデータには普通もう少しばらつきがあります。
- 異なる期間やグループでまったく同じ値。クエリが集計の切り口を無視している可能性があります。

## 再現性を確保する文書化の基準

### 分析記録のひな型

単純な確認以上の分析には、次の情報を含めます。

```markdown
## 分析　[タイトル]

### 問い
[答える具体的な質問]

### データソース
- テーブル　[schema.table_name]（[日付]時点）
- テーブル　[schema.other_table]（[日付]時点）
- ファイル　[ファイル名]（出典　[入手先]）

### 定義
- [指標A]　[正確な計算方法]
- [グループX]　[所属を決める正確な条件]
- [対象期間]　[開始日]から[終了日]まで、[タイムゾーン]

### 分析手法
1. [分析方法の手順1]
2. [手順2]
3. [手順3]

### 前提と限界
- [前提1とそれが妥当な理由]
- [限界1と結論に及ぼし得る影響]

### 主な発見
1. [発見1とそれを裏付ける根拠]
2. [発見2とそれを裏付ける根拠]

### SQLクエリ
[使用したすべてのクエリをコメント付きで記載]

### 注意事項
- [読者が結果に基づいて行動する前に知っておくべきこと]
```

### コードの文書化

再利用する可能性のあるコード（SQL、Python）には次の情報を記載します。

```python
"""
分析名　月次コホート継続率
作成者　[氏名]
日付　[日付]
データソース　events テーブル、users テーブル
最終検証日　[日付]　ダッシュボードとの差は2%以内

目的
    初回活動日を基準に、月次の利用者コホート別継続率を計算する。

前提
    - 当月に1件以上のイベントがあれば「活動中」とする。
    - テスト用・内部利用のアカウントを除外する（user_type != 'internal'）。
    - すべてUTCの日付を使う。

出力
    行を cohort_month、列を months_since_signup とするコホート継続率の行列。
    値は継続率（0〜100%）。
"""
```

### 分析の版管理

- クエリやコードは版管理システム（Git）または共有文書システムに保存します。
- 使用したデータのスナップショットの日付を記載します。
- 更新されたデータで再分析した場合、何がどう変わったかと、その理由を記録します。
- 定期的な分析では過去の版へのリンクを付け、傾向を比較できるようにします。

## 使用例

```
/validate-data 経営陣に送る前に、この四半期売上分析を確認してください。[分析資料]
```

```
/validate-data 解約分析を確認してください。第4四半期の解約率と第3四半期の解約率を比較していますが、第4四半期の測定期間のほうが短くなっています。
```

```
/validate-data 転換に至る各段階を調べたSQLクエリと結果です。ロジックは妥当ですか。[クエリと結果]
```

## 使い方のヒント

- 重要な発表や判断の前には `/validate-data` を実行します。
- 簡単な分析でも妥当性を確認しましょう。ほんの短い確認で信頼を失わずに済むことがあります。
- 検証で問題が見つかったら、修正して再検証します。
- 検証結果を分析と一緒に共有すると、関係者が安心して結果を利用できます。

---

<details>
<summary>原文を開く</summary>

````text
---
name: validate-data
description: QA an analysis before sharing -- methodology, accuracy, and bias checks. Use when reviewing an analysis before a stakeholder presentation, spot-checking calculations and aggregation logic, verifying a SQL query's results look right, or assessing whether conclusions are actually supported by the data.
argument-hint: "<analysis to review>"
---

# /validate-data - Validate Analysis Before Sharing

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Review an analysis for accuracy, methodology, and potential biases before sharing with stakeholders. Generates a confidence assessment and improvement suggestions.

## Usage

```
/validate-data <analysis to review>
```

The analysis can be:
- A document or report in the conversation
- A file (markdown, notebook, spreadsheet)
- SQL queries and their results
- Charts and their underlying data
- A description of methodology and findings

## Workflow

### 1. Review Methodology and Assumptions

Examine:

- **Question framing**: Is the analysis answering the right question? Could the question be interpreted differently?
- **Data selection**: Are the right tables/datasets being used? Is the time range appropriate?
- **Population definition**: Is the analysis population correctly defined? Are there unintended exclusions?
- **Metric definitions**: Are metrics defined clearly and consistently? Do they match how stakeholders understand them?
- **Baseline and comparison**: Is the comparison fair? Are time periods, cohort sizes, and contexts comparable?

### 2. Run the Pre-Delivery QA Checklist

Work through the checklist below — data quality, calculation, reasonableness, and presentation checks.

### 3. Check for Common Analytical Pitfalls

Systematically review against the detailed pitfall catalog below (join explosion, survivorship bias, incomplete period comparison, denominator shifting, average of averages, timezone mismatches, selection bias).

### 4. Verify Calculations and Aggregations

Where possible, spot-check:

- Recalculate a few key numbers independently
- Verify that subtotals sum to totals
- Check that percentages sum to 100% (or close to it) where expected
- Confirm that YoY/MoM comparisons use the correct base periods
- Validate that filters are applied consistently across all metrics

Apply the result sanity-checking techniques below (magnitude checks, cross-validation, red-flag detection).

### 5. Assess Visualizations

If the analysis includes charts:

- Do axes start at appropriate values (zero for bar charts)?
- Are scales consistent across comparison charts?
- Do chart titles accurately describe what's shown?
- Could the visualization mislead a quick reader?
- Are there truncated axes, inconsistent intervals, or 3D effects that distort perception?

### 6. Evaluate Narrative and Conclusions

Review whether:

- Conclusions are supported by the data shown
- Alternative explanations are acknowledged
- Uncertainty is communicated appropriately
- Recommendations follow logically from findings
- The level of confidence matches the strength of evidence

### 7. Suggest Improvements

Provide specific, actionable suggestions:

- Additional analyses that would strengthen the conclusions
- Caveats or limitations that should be noted
- Better visualizations or framings for key points
- Missing context that stakeholders would want

### 8. Generate Confidence Assessment

Rate the analysis on a 3-level scale:

**Ready to share** -- Analysis is methodologically sound, calculations verified, caveats noted. Minor suggestions for improvement but nothing blocking.

**Share with noted caveats** -- Analysis is largely correct but has specific limitations or assumptions that must be communicated to stakeholders. List the required caveats.

**Needs revision** -- Found specific errors, methodological issues, or missing analyses that should be addressed before sharing. List the required changes with priority order.

## Output Format

```
## Validation Report

### Overall Assessment: [Ready to share | Share with caveats | Needs revision]

### Methodology Review
[Findings about approach, data selection, definitions]

### Issues Found
1. [Severity: High/Medium/Low] [Issue description and impact]
2. ...

### Calculation Spot-Checks
- [Metric]: [Verified / Discrepancy found]
- ...

### Visualization Review
[Any issues with charts or visual presentation]

### Suggested Improvements
1. [Improvement and why it matters]
2. ...

### Required Caveats for Stakeholders
- [Caveat that must be communicated]
- ...
```

---

## Pre-Delivery QA Checklist

Run through this checklist before sharing any analysis with stakeholders.

### Data Quality Checks

- [ ] **Source verification**: Confirmed which tables/data sources were used. Are they the right ones for this question?
- [ ] **Freshness**: Data is current enough for the analysis. Noted the "as of" date.
- [ ] **Completeness**: No unexpected gaps in time series or missing segments.
- [ ] **Null handling**: Checked null rates in key columns. Nulls are handled appropriately (excluded, imputed, or flagged).
- [ ] **Deduplication**: Confirmed no double-counting from bad joins or duplicate source records.
- [ ] **Filter verification**: All WHERE clauses and filters are correct. No unintended exclusions.

### Calculation Checks

- [ ] **Aggregation logic**: GROUP BY includes all non-aggregated columns. Aggregation level matches the analysis grain.
- [ ] **Denominator correctness**: Rate and percentage calculations use the right denominator. Denominators are non-zero.
- [ ] **Date alignment**: Comparisons use the same time period length. Partial periods are excluded or noted.
- [ ] **Join correctness**: JOIN types are appropriate (INNER vs LEFT). Many-to-many joins haven't inflated counts.
- [ ] **Metric definitions**: Metrics match how stakeholders define them. Any deviations are noted.
- [ ] **Subtotals sum**: Parts add up to the whole where expected. If they don't, explain why (e.g., overlap).

### Reasonableness Checks

- [ ] **Magnitude**: Numbers are in a plausible range. Revenue isn't negative. Percentages are between 0-100%.
- [ ] **Trend continuity**: No unexplained jumps or drops in time series.
- [ ] **Cross-reference**: Key numbers match other known sources (dashboards, previous reports, finance data).
- [ ] **Order of magnitude**: Total revenue is in the right ballpark. User counts match known figures.
- [ ] **Edge cases**: What happens at the boundaries? Empty segments, zero-activity periods, new entities.

### Presentation Checks

- [ ] **Chart accuracy**: Bar charts start at zero. Axes are labeled. Scales are consistent across panels.
- [ ] **Number formatting**: Appropriate precision. Consistent currency/percentage formatting. Thousands separators where needed.
- [ ] **Title clarity**: Titles state the insight, not just the metric. Date ranges are specified.
- [ ] **Caveat transparency**: Known limitations and assumptions are stated explicitly.
- [ ] **Reproducibility**: Someone else could recreate this analysis from the documentation provided.

## Common Data Analysis Pitfalls

### Join Explosion

**The problem**: A many-to-many join silently multiplies rows, inflating counts and sums.

**How to detect**:
```sql
-- Check row count before and after join
SELECT COUNT(*) FROM table_a;  -- 1,000
SELECT COUNT(*) FROM table_a a JOIN table_b b ON a.id = b.a_id;  -- 3,500 (uh oh)
```

**How to prevent**:
- Always check row counts after joins
- If counts increase, investigate the join relationship (is it really 1:1 or 1:many?)
- Use `COUNT(DISTINCT a.id)` instead of `COUNT(*)` when counting entities through joins

### Survivorship Bias

**The problem**: Analyzing only entities that exist today, ignoring those that were deleted, churned, or failed.

**Examples**:
- Analyzing user behavior of "current users" misses churned users
- Looking at "companies using our product" ignores those who evaluated and left
- Studying properties of "successful" outcomes without "unsuccessful" ones

**How to prevent**: Ask "who is NOT in this dataset?" before drawing conclusions.

### Incomplete Period Comparison

**The problem**: Comparing a partial period to a full period.

**Examples**:
- "January revenue is $500K vs. December's $800K" -- but January isn't over yet
- "This week's signups are down" -- checked on Wednesday, comparing to a full prior week

**How to prevent**: Always filter to complete periods, or compare same-day-of-month / same-number-of-days.

### Denominator Shifting

**The problem**: The denominator changes between periods, making rates incomparable.

**Examples**:
- Conversion rate improves because you changed how you count "eligible" users
- Churn rate changes because the definition of "active" was updated

**How to prevent**: Use consistent definitions across all compared periods. Note any definition changes.

### Average of Averages

**The problem**: Averaging pre-computed averages gives wrong results when group sizes differ.

**Example**:
- Group A: 100 users, average revenue $50
- Group B: 10 users, average revenue $200
- Wrong: Average of averages = ($50 + $200) / 2 = $125
- Right: Weighted average = (100*$50 + 10*$200) / 110 = $63.64

**How to prevent**: Always aggregate from raw data. Never average pre-aggregated averages.

### Timezone Mismatches

**The problem**: Different data sources use different timezones, causing misalignment.

**Examples**:
- Event timestamps in UTC vs. user-facing dates in local time
- Daily rollups that use different cutoff times

**How to prevent**: Standardize all timestamps to a single timezone (UTC recommended) before analysis. Document the timezone used.

### Selection Bias in Segmentation

**The problem**: Segments are defined by the outcome you're measuring, creating circular logic.

**Examples**:
- "Users who completed onboarding have higher retention" -- obviously, they self-selected
- "Power users generate more revenue" -- they became power users BY generating revenue

**How to prevent**: Define segments based on pre-treatment characteristics, not outcomes.

### Other Statistical Traps

- **Simpson's paradox**: Trend reverses when data is aggregated vs. segmented
- **Correlation presented as causation** without supporting evidence
- **Small sample sizes** leading to unreliable conclusions
- **Outliers disproportionately affecting averages** (should medians be used instead?)
- **Multiple testing / cherry-picking** significant results
- **Look-ahead bias**: Using future information to explain past events
- **Cherry-picked time ranges** that favor a particular narrative

## Result Sanity Checking

### Magnitude Checks

For any key number in your analysis, verify it passes the "smell test":

| Metric Type | Sanity Check |
|---|---|
| User counts | Does this match known MAU/DAU figures? |
| Revenue | Is this in the right order of magnitude vs. known ARR? |
| Conversion rates | Is this between 0% and 100%? Does it match dashboard figures? |
| Growth rates | Is 50%+ MoM growth realistic, or is there a data issue? |
| Averages | Is the average reasonable given what you know about the distribution? |
| Percentages | Do segment percentages sum to ~100%? |

### Cross-Validation Techniques

1. **Calculate the same metric two different ways** and verify they match
2. **Spot-check individual records** -- pick a few specific entities and trace their data manually
3. **Compare to known benchmarks** -- match against published dashboards, finance reports, or prior analyses
4. **Reverse engineer** -- if total revenue is X, does per-user revenue times user count approximately equal X?
5. **Boundary checks** -- what happens when you filter to a single day, a single user, or a single category? Are those micro-results sensible?

### Red Flags That Warrant Investigation

- Any metric that changed by more than 50% period-over-period without an obvious cause
- Counts or sums that are exact round numbers (suggests a filter or default value issue)
- Rates exactly at 0% or 100% (may indicate incomplete data)
- Results that perfectly confirm the hypothesis (reality is usually messier)
- Identical values across time periods or segments (suggests the query is ignoring a dimension)

## Documentation Standards for Reproducibility

### Analysis Documentation Template

Every non-trivial analysis should include:

```markdown
## Analysis: [Title]

### Question
[The specific question being answered]

### Data Sources
- Table: [schema.table_name] (as of [date])
- Table: [schema.other_table] (as of [date])
- File: [filename] (source: [where it came from])

### Definitions
- [Metric A]: [Exactly how it's calculated]
- [Segment X]: [Exactly how membership is determined]
- [Time period]: [Start date] to [end date], [timezone]

### Methodology
1. [Step 1 of the analysis approach]
2. [Step 2]
3. [Step 3]

### Assumptions and Limitations
- [Assumption 1 and why it's reasonable]
- [Limitation 1 and its potential impact on conclusions]

### Key Findings
1. [Finding 1 with supporting evidence]
2. [Finding 2 with supporting evidence]

### SQL Queries
[All queries used, with comments]

### Caveats
- [Things the reader should know before acting on this]
```

### Code Documentation

For any code (SQL, Python) that may be reused:

```python
"""
Analysis: Monthly Cohort Retention
Author: [Name]
Date: [Date]
Data Source: events table, users table
Last Validated: [Date] -- results matched dashboard within 2%

Purpose:
    Calculate monthly user retention cohorts based on first activity date.

Assumptions:
    - "Active" means at least one event in the month
    - Excludes test/internal accounts (user_type != 'internal')
    - Uses UTC dates throughout

Output:
    Cohort retention matrix with cohort_month rows and months_since_signup columns.
    Values are retention rates (0-100%).
"""
```

### Version Control for Analyses

- Save queries and code in version control (git) or a shared docs system
- Note the date of the data snapshot used
- If an analysis is re-run with updated data, document what changed and why
- Link to prior versions of recurring analyses for trend comparison

## Examples

```
/validate-data Review this quarterly revenue analysis before I send it to the exec team: [analysis]
```

```
/validate-data Check my churn analysis -- I'm comparing Q4 churn rates to Q3 but Q4 has a shorter measurement window
```

```
/validate-data Here's a SQL query and its results for our conversion funnel. Does the logic look right? [query + results]
```

## Tips

- Run /validate-data before any high-stakes presentation or decision
- Even quick analyses benefit from a sanity check -- it takes a minute and can save your credibility
- If the validation finds issues, fix them and re-validate
- Share the validation output alongside your analysis to build stakeholder confidence
````

</details>
