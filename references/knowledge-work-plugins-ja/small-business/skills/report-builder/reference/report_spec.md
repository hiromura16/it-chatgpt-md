# レポートの仕様書

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/report-builder/reference/report_spec.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/report-builder/reference/report_spec.md`

# レポートの仕様書

レポートは、データが引き出される前にこの構造に解決します。 仕様は保存され、レポートの繰り返し可能になります。

---

## フォーマット

``````text
報告名: `<short, owner-recognizable>`
キャッシュイン:一休み | 週刊 | 月刊 | 四半期別
期間: `<the window each run covers>`
比較: `<prior period | same period last year | target | none>`
グループ化: `<dimension, or none>`

メートル:
  `<name>` = `<formula>` [ソース]
  `<name>` = `<formula>` [ソース]

ソース: `<connectors used, or "uploaded file">`
注意: `<anything the owner clarified>`
``````

---

## 作業例1 — 古典

**所有者は言いました:** 「毎週月曜日:場所と昨年のAR老化、労働パーセントによる販売」

``````text
レポート名:月曜日の操作パック
休日:毎週、月曜日
期間:7日間
比較:昨年7日間
グループ化: 所在地

メートル:
  売上 = 請求書合計, 税抜き [QuickBooks]
  AR 老化 = オープンインボイスは 0-30 / 31-60 / 61 + 日前に期限切れ [QuickBooks]
  労働パーセント=給与費/純利益[QuickBooks]

ソース: クイックブック
注意: 収入に対して測定された労働は、総コスト(確認)ではなく、
              エイジングは、会社全体で、場所によって分割されていない。
``````

注意して、何を伝えていたのか、尋ねたのか。メトリック、グループ分け、比較は文からまっすぐに来た。労働の分別者とARグループ化が質問を必要としているだけである。

---

## 作業例2 — コネクタなし

**所有者は言いました:** 「商品が最もお金を作る月報を提示する必要があります」

``````text
レポート名:月次製品収益性
ケイデンス:月、最初の営業日
期間: 前のカレンダー月
比較:前月
分類:製品

メートル:
  収益=SKUによるライン総計の合計[増収販売CSV]
  ユニット=SKUによる数量の合計[増量販売CSV]
  総売上高 = (収益 - COGS) / 収益 [増収販売CSV]

ソース:アップロードされたファイル — 月間販売のエクスポート
注意: COGSの列はエクスポートに存在しなければなりません。 不在の場合、報告
              売上高と単位のみでマージンが利用できなくなったと言います。
``````

接続しないパスは、まったく同じスペックの形状を生成します。データ自体が欠落している場合を除き、レポートの劣化は発生しません。

---

## 作業例3 — パイプライン、クロスソース

**所有者は言いました:** 「パイプラインの変換と実際に価値があるものの毎月表示」

``````text
レポート名:月次パイプライン変換
ケイデンス:月
期間: 前のカレンダー月
比較:前月
グループ化: 取引ステージ

メートル:
  期限内に生成された取引数 = 取引回数 [HubSpot]
  取引が勝ちました = 取引のクローズドウォンの期間 [HubSpot]
  ウィンレート = 取引が勝ちました / 取引は解決しました [HubSpot]
  重みのあるパイプライン = 合計(値×ステージ確率) [HubSpot]
  収入は、期間に支払われる請求書を提示しました [QuickBooks]

ソース: HubSpot、QuickBooks
注意: 収入は、CRMではなく、本から意図的に認識されます。
              CRMの取引値は予測です。, 請求書は事実です.
``````

---

## スペックを正直に保つルール

**メトリック名は、そのソースを名前付けます。** ソースのないメトリックは、次の月を再現できるメトリックの誰もいない。

**式は、暗黙ではなく、書き出されます。** 「労働割合」とは、それ自体には何を意味するのか。 「純利益を分けた給与費」は、チェックすることができます。

**黙って解決しないノートでアンビギティが記録されます。** 所有者が何かを明らかにするとき、それらが何を言っているかを書き留めてください。6ヶ月後には、その数字がそれが方法の計算である理由の唯一の記録です。

**一つの報告書、目的1つ。** 所有者が8つの関連しないメトリックを記述する場合、おそらく2つのレポートです。 1つの未読のパックを作成するのではなく、分割を提案します。

---

<details>
<summary>原文を開く</summary>

````text
# Report Spec Format

Every report resolves to this structure before any data is pulled. The spec is what gets saved, and it's what makes a report repeatable.

---

## The format

```
Report name:  <short, owner-recognizable>
Cadence:      one-off | weekly | monthly | quarterly
Period:       <the window each run covers>
Comparison:   <prior period | same period last year | target | none>
Grouping:     <dimension, or none>

Metrics:
  <name>  =  <formula>  [source]
  <name>  =  <formula>  [source]

Sources:      <connectors used, or "uploaded file">
Notes:        <anything the owner clarified>
```

---

## Worked example 1 — the classic

**Owner said:** "Every Monday: sales by location vs last year, AR aging, labor percent."

```
Report name:  Monday operating pack
Cadence:      weekly, Monday
Period:       trailing 7 days
Comparison:   same 7 days last year
Grouping:     location

Metrics:
  Sales          =  sum of invoice totals, excluding tax   [QuickBooks]
  AR aging       =  open invoices bucketed 0-30 / 31-60 / 61+ days past due   [QuickBooks]
  Labor percent  =  payroll expense / net revenue          [QuickBooks]

Sources:      QuickBooks
Notes:        Labor measured against revenue, not total costs (confirmed).
              AR aging is company-wide, not split by location.
```

Note what was inferred and what was asked. Metric, grouping, and comparison came straight from the sentence. Only the labor denominator and the AR grouping needed a question.

---

## Worked example 2 — no connectors

**Owner said:** "I need a monthly report showing which products make the most money."

```
Report name:  Monthly product profitability
Cadence:      monthly, first business day
Period:       prior calendar month
Comparison:   prior month
Grouping:     product

Metrics:
  Revenue       =  sum of line totals by SKU        [uploaded sales CSV]
  Units         =  sum of quantity by SKU           [uploaded sales CSV]
  Gross margin  =  (revenue - COGS) / revenue       [uploaded sales CSV]

Sources:      uploaded file — monthly sales export
Notes:        COGS column must be present in the export. If absent, report
              revenue and units only and say margin is unavailable.
```

The no-connector path produces exactly the same shape of spec. Nothing about the report is degraded except where the data itself is missing.

---

## Worked example 3 — pipeline, cross-source

**Owner said:** "Show me every month how the pipeline is converting and what it's actually worth."

```
Report name:  Monthly pipeline conversion
Cadence:      monthly
Period:       prior calendar month
Comparison:   prior month
Grouping:     deal stage

Metrics:
  Deals entered     =  count of deals created in period       [HubSpot]
  Deals won         =  count of deals closed-won in period    [HubSpot]
  Win rate          =  deals won / deals resolved             [HubSpot]
  Weighted pipeline =  sum of (deal value x stage probability) [HubSpot]
  Revenue realized  =  invoices paid in period                [QuickBooks]

Sources:      HubSpot, QuickBooks
Notes:        Revenue realized is deliberately from the books, not the CRM.
              CRM deal values are forecasts; invoices are facts.
```

---

## Rules that keep specs honest

**Every metric names its source.** A metric without a source is a metric nobody can reproduce next month.

**Formulas are written out, not implied.** "Labor percent" means nothing on its own. "Payroll expense divided by net revenue" can be checked.

**Ambiguity gets recorded in Notes, not silently resolved.** When the owner clarifies something, write down what they said. Six months later that note is the only record of why the number is calculated the way it is.

**One report, one purpose.** If an owner describes eight unrelated metrics, that is probably two reports. Suggest the split rather than building one unreadable pack.
````

</details>
