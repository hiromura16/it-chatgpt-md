# 出力ひな型

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/report-builder/reference/output_template.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/report-builder/reference/output_template.md`

# 出力ひな型

チャットサマリー、XLSXワークブックの2つのアーティファクト。サマリーは製品です。ワークブックは付属書です。

---

## チャットの要約

``````text
## <Report name> — <period>

<One sentence: the single most important thing this report says.>

**<Metric 1>** — `<value>`, `<delta versus comparison>`
**<Metric 2>** — `<value>`, `<delta versus comparison>`
**<Metric 3>** — `<value>`, `<delta versus comparison>`

### どんなスタンドアウト

- <Finding, naming the specific record or group and the number>
- <Finding>
- <Finding>

### 一見の価値あり

- <Anything that needs a decision, with the suggested next step>

<Workbook attached. Tabs: summary, one per metric group, raw data.>
``````

3つの検索結果の最大。9つの箇条書きの要約は、追加のステップを持つテーブルです。

---

## 作業例

``````text
## 月曜日の営業パック — 7月20日(月)

昨年のポートランドは、昨年の唯一の場所であり、その理由は総販売が平らです。

**営業** — 昨年のUSD 43,200、最大2%対同じ週
**過去30日間** — USD 18,400 を渡る 6 請求書
**労働力** — 収益の31%、最大28%

### どんなスタンドアウト

- ポートランドは、毎年22%のUSD 6,100を下回りました。
- 労働者は、販売員で過度に運転し、9週間で初めて30%を横断しました。
- アクメ株式会社は、5月12日からの支払いなしで、USD 4,200と47日の過去の期限です。

### 一見の価値あり

- ポートランドのドロップは、今の4週間で1週間のバリップではなく実行されます。 見てみる価値
  四半期のストーリーになる前に、スタッフやローカルの競争。

ワークブックを添付。タブ:位置、AR老化、労働詳細、生データによる要約、販売。
``````

要約が何をするか:場所の名前をつけ、数字を与え、傾向の長さを述べ、次のステップを提案します。 「販売は混合されました」何も言わないでしょう。

---

## XLSX のワークブック

タブの注文事項 — 所有者は最初のタブを開き、多くの場合、そこに止まります。

1. **要点** — チャットサマリーと同じメトリックは、比較できれいなテーブルとして
2. **メトリックグループごとの1つのタブ** — 位置、AR の老化、労働詳細による販売
3. **生データ** — 引き出された、変更されていない、つまり所有者またはその会計士は数学をチェックすることができます

ワークブックを使えるようにするためのルールの書式:

- ヘッダー行大胆で凍結
- 通貨としてフォーマットされた通貨、パーセンテージとしての割合 — 生のフロートではなく
- 自分の列のデルタは、値セルにジャムされていない
- 括弧または赤の負数、一貫して
- ソースとプルタイムスタンプを命名する各タブのフッター列

セルを手で組み立てるのではなく、スクリプトでワークブックを構築します。より速く、翌月と同じ再実行されます。

---

## データの欠落が起きるとき

決してメトリックを黙って省略しないでください。 行が不足していると、所有者が狩猟に行くデータの問題として読みます。

``````text
**労働力** — n/a (QuickBooks のペイロールアカウントがこの実行不可)
``````

それから、下で一度すべての利用できなくなった源を繰り返して下さい:

``````text
利用不可:QuickBooksの給与計算、スクエア(有効期限切れ)
他には、きれいに引っ張られたものすべて。
``````

---

## パートタイム

月間日付の数値は、前月の正月比で常に崩壊のように見えます。 どちらが似ているか、またはラベル付けします。

``````text
**営業** — USD 21,400 月～日付 7 月 27 日(同日:USD 19,800, 8%)
``````

決して、そう言っても、完全な1に対して部分的な期間を表示しません。その単一の間違いは、罰金だった数の上に所有者をパニックに送っています。

---

<details>
<summary>原文を開く</summary>

````text
# Output Template

Two artifacts every run: a chat summary, then an XLSX workbook. The summary is the product. The workbook is the appendix.

---

## The chat summary

```
## <Report name> — <period>

<One sentence: the single most important thing this report says.>

**<Metric 1>** — <value>, <delta versus comparison>
**<Metric 2>** — <value>, <delta versus comparison>
**<Metric 3>** — <value>, <delta versus comparison>

### What stands out

- <Finding, naming the specific record or group and the number>
- <Finding>
- <Finding>

### Worth a look

- <Anything that needs a decision, with the suggested next step>

<Workbook attached. Tabs: summary, one per metric group, raw data.>
```

Three findings maximum. A summary with nine bullets is a table with extra steps.

---

## Worked example

```
## Monday operating pack — week of Jul 20

Portland is the only location below last year, and it's the reason total sales are flat.

**Sales** — USD 43,200, up 2% vs. same week last year
**AR past 30 days** — USD 18,400 across 6 invoices
**Labor** — 31% of revenue, up from 28%

### What stands out

- Portland did USD 6,100, down 22% year over year. Every other location is up.
- Labor crossed 30% for the first time in nine weeks, driven by overtime at Salem.
- Acme Corp is USD 4,200 and 47 days past due, with no payment since May 12.

### Worth a look

- Portland's drop is four weeks running now, not a one-week blip. Worth a look at
  staffing or local competition before it becomes the quarter's story.

Workbook attached. Tabs: summary, sales by location, AR aging, labor detail, raw data.
```

Notice what the summary does: it names the location, gives the number, states the trend length, and proposes a next step. "Sales were mixed" would have said nothing.

---

## The XLSX workbook

Tab order matters — owners open the first tab and often stop there.

1. **Summary** — the same metrics as the chat summary, as a clean table with comparisons
2. **One tab per metric group** — sales by location, AR aging, labor detail
3. **Raw data** — everything pulled, unmodified, so the owner or their accountant can check the math

Formatting rules that make a workbook usable:

- Header row bold and frozen
- Currency formatted as currency, percentages as percentages — not raw floats
- Deltas in their own column, not jammed into the value cell
- Negative numbers in parentheses or red, consistently
- A footer row on each tab naming the source and the pull timestamp

Build the workbook with a script rather than assembling cells by hand. It is faster, and it reruns identically next month.

---

## When data is missing

Never omit a metric silently. A missing row reads as a data problem the owner will go hunting for.

```
**Labor** — n/a (QuickBooks payroll accounts unavailable this run)
```

Then repeat every unavailable source once, at the bottom:

```
Not available this run: QuickBooks payroll accounts, Square (auth expired).
Everything else pulled clean.
```

---

## Partial periods

A month-to-date figure compared against a full prior month always looks like a collapse. Either compare like-for-like, or label it:

```
**Sales** — USD 21,400 month-to-date through Jul 27 (prior month same-day: USD 19,800, up 8%)
```

Never show a partial period against a full one without saying so. That single mistake has sent owners into a panic over a number that was fine.
````

</details>
