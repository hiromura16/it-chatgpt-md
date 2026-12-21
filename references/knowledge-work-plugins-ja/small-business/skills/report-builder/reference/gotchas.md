# ゴッチャ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/report-builder/reference/gotchas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/report-builder/reference/gotchas.md`

# ゴッチャ

右に見えるレポートを生成し、静かに間違っている障害モード。 これらは危険なものです。所有者はこれらのレポートを銀行、ボード、および会計士に転送します。

---

## 五反田:一本一本に比べ部分的な期間

**重要な理由** 7月27日、月間から最新営業までは、毎月20%の崩壊のように見えます。 所有者は、この間違いを断ち、スタッフに決定しました。

### かまさ

``````text
セールス — USD 21,400、ダウン 19% 対 6 月
``````

6月は満月。7月は3日間短く、比較は意味がないと所有者は危機としてそれを読みました。

### おすすめ

``````text
セールス — USD 21,400 ヶ月から日付まで 7月 27
        (6月27日～9月19,800円、8%)
``````

同じデータ、正直な比較、反対の結論。

---

## Gotcha: 同じ販売が2回カウント

**重要な理由** ストライプを解き、QuickBooksに記録されたShopifyの注文は3つのシステムにあります。接続されたソース間でのスムースは、時には2倍に増加します。

### かまさ

``````text
QuickBooks + Shopify + Stripe から収益を引き出し、すべての 3 つを合計します。
レポートはUSD 129,000を示しています。実際の収益はUSD 43,000でした。
``````

### おすすめ

``````text
収益源として1つのシステムを選択します。 これを言う:

収益 — USD 43,000 (ソース:QuickBooks; ShopifyとStripe用
          満員・料金の詳細のみ
``````

親指のルール:本は接続時に収益源です。プロセッサーは手数料とタイミングを供給します。ストアフロントは製品レベルの分割を提供します。

---

## Gotcha: グループがゼロを示す代わりに消えます

**重要な理由** ポートランドが今週も何も販売し、行が消えた場合、所有者はデータが壊れていると見つかると仮定します。 0 は情報です。行が不明なことはノイズです。

### かまさ

``````text
所在地による販売:
  セールスマン USD 18,200
  ユージン USD 19,000
``````

先週ポートランドが存在しました。どこに行っていたのですか?

### おすすめ

``````text
所在地による販売:
  セールスマン USD 18,200
  ユージン USD 19,000
  ポートランド USD 0 (この期間を記録した販売はありません)
``````

---

## Gotcha: グループ化された行は合計にネクタイトしません

**重要な理由** 列を追加し、その後に生成するすべてのレポートを信頼する別の番号の停止を取得する所有者。

### かまさ

それらが同意するチェックなしで合計と内訳を公開します。

### おすすめ

配送前に、要約をチェックしてください。 もし彼らが本物にネクタイをしないならば、なぜ次の理由を言う:

``````text
所在地の合計で販売 USD 41,900. 売上高はUSD 43,200です。
1,300米ドルのギャップは、位置が設定されていない請求書を割り当てられます。
``````

ギャップを浪費すると、隠れるよりも信頼度が高まります。

---

## Gotcha:保存されたレポートの見直し

**重要な理由** このスキルの約束は「一度に説明する」ことです。毎月同じ5つの質問をすると、約束と所有者がそれを使用して停止します。

### かまさ

``````text
オーナー:「月曜日の報告を解除」
クラウド:「確かに、メトリックが好きなもの、そして何の期間はカバーすべきか」
``````

### おすすめ

``````text
オーナー:「月曜日の報告を解除」
クラウド: [reads saved_reports.md ] で、それを見つけ、それを実行します。
        「月定食パック～7月20日(月)の週」
``````

常に読む `saved_reports.md` 最初に.

---

## Gotcha: 欠落した1つのために満たされた可哀しい番号

**重要な理由** これは、スキルの最も深刻な失敗です。 レポートは、ドキュメント所有者が行動し、転送されます。 誰がそれをキャッチする前に、合理的なと思われる発明された数字は、いくつかの手を生き残ることができます。

### かまさ

``````text
労働 - 収入の約30%
``````

どこから来たのか? どこにも。ペイロールアカウントは返らない。

### おすすめ

``````text
労働 — n/a (QuickBooks の給与計算アカウントがこの実行不能)
``````

決して推測してはならない、決して推測に向かって丸みを帯びず、去年の数字を静かに運ぶことはありません。

---

## Gotcha:テーブルをリード

**重要な理由** 所有者は決定を望むため、レポートを求めた。数字の壁は分析を裏返して、彼らが手を離そうとしていた仕事である。

### かまさ

40列テーブルで開くと、それの下にある要約。

### おすすめ

重要な文章、見出し3つの指標、3つの検索で開きます。 それ以外のものは、ワークブックに行きます。

---

<details>
<summary>原文を開く</summary>

````text
# Gotchas

Failure modes that produce a report that looks right and is quietly wrong. Those are the dangerous ones — owners forward these reports to banks, boards, and accountants.

---

## Gotcha: partial period compared against a full one

**Why it matters:** On July 27, month-to-date sales versus last full month looks like a 20% collapse. It isn't. Owners have made staffing decisions off this mistake.

### Bad

```
Sales — USD 21,400, down 19% vs. June
```

June was a full month. July is three days short. The comparison is meaningless and the owner reads it as a crisis.

### Good

```
Sales — USD 21,400 month-to-date through Jul 27
        (June through the 27th: USD 19,800, up 8%)
```

Same data, honest comparison, opposite conclusion.

---

## Gotcha: the same sale counted twice

**Why it matters:** A Shopify order settled through Stripe and recorded in QuickBooks exists in three systems. Summing across connected sources inflates revenue, sometimes by double.

### Bad

```
Pull revenue from QuickBooks + Shopify + Stripe, sum all three.
Report shows USD 129,000. Actual revenue was USD 43,000.
```

### Good

```
Pick one system as the revenue source. Say which:

Revenue — USD 43,000 (source: QuickBooks; Shopify and Stripe used for
          fulfillment and fee detail only)
```

Rule of thumb: the books are the revenue source when connected. Processors supply fees and timing. Storefronts supply product-level splits.

---

## Gotcha: a group disappears instead of showing zero

**Why it matters:** If Portland sold nothing this week and the row vanishes, the owner assumes the data is broken and goes looking. A zero is information; a missing row is noise.

### Bad

```
Sales by location:
  Salem      USD 18,200
  Eugene     USD 19,000
```

Portland existed last week. Where did it go?

### Good

```
Sales by location:
  Salem      USD 18,200
  Eugene     USD 19,000
  Portland   USD 0        (no sales recorded this period)
```

---

## Gotcha: grouped rows don't tie to the total

**Why it matters:** An owner who adds your columns and gets a different number stops trusting every report you produce after that.

### Bad

Publish the total and the breakdown without checking they agree.

### Good

Check the sum before delivering. If they genuinely don't tie, say why:

```
Sales by location sums to USD 41,900. Total sales is USD 43,200.
The USD 1,300 gap is unallocated invoices with no location set.
```

Naming the gap builds more trust than hiding it.

---

## Gotcha: re-interviewing about a saved report

**Why it matters:** The whole promise of this skill is "describe it once." Asking the same five questions every month breaks that promise and the owner stops using it.

### Bad

```
Owner: "Run the Monday report."
Claude: "Sure — which metrics would you like, and what period should it cover?"
```

### Good

```
Owner: "Run the Monday report."
Claude: [reads saved_reports.md, finds it, runs it]
        "Monday operating pack — week of Jul 20..."
```

Always read `saved_reports.md` first.

---

## Gotcha: a plausible number filled in for a missing one

**Why it matters:** This is the most serious failure in the skill. A report is a document owners act on and forward. An invented figure that looks reasonable can survive several hands before anyone catches it.

### Bad

```
Labor — approximately 30% of revenue
```

Where did that come from? Nowhere. Payroll accounts didn't return.

### Good

```
Labor — n/a (QuickBooks payroll accounts unavailable this run)
```

Never estimate, never round toward a guess, never carry last period's figure forward silently.

---

## Gotcha: leading with the table

**Why it matters:** Owners asked for a report because they want a decision. A wall of numbers hands the analysis back to them, which is the job they were trying to hand off.

### Bad

Open with a 40-row table, then a summary underneath it.

### Good

Open with the one sentence that matters, three headline metrics, three findings. Everything else goes in the workbook.
````

</details>
