# ゴッチャ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/inventory-planner/reference/gotchas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/inventory-planner/reference/gotchas.md`

# ゴッチャ

パレットでベストセラーやベリーキャッシュをストックする間違い。在庫エラーは遅く、高価です。見逃し売りとして表示したり、誰も2年間触れない棚に。

---

## Gotcha:ゼロの要求としてストックアウトを数える

**重要な理由** これは、全スキルで最もダメージの多いエラーであり、それは自己補強です。 売り切れているので、アイテムが実行されます。 ゼロセールス日は速度を低下させる。 次の注文は小さくなります。 それは早く実行されます。 繰り返します。

### かまさ

``````text
メルブ11フィルター:28日で販売される12単位=0.43/日。遅い移動体、順序無し。
``````
(28日間は、棚が空にありました)

### おすすめ

``````text
メルブ11フィルター: 8日で12単位の在庫 = 1.5/日。
過去28日間に20の在庫切れ — 需要を抑え、売上を遅くしない。
当日の1.5日を予定
``````

---

## 五ツ茶:一週間のスイケに注文

**重要な理由** 単価で普通のアイテムは、まさに7日間走査のように見えます。その番号がパレットである場合、所有者が支払われ、1年間見ていきますカバーの6日間。

### かまさ

7日速度5.8/日対28日0.4/日。 サイズ 5.8/日で60日。

### おすすめ

``````text
7日料金は14倍、28日料金です。注文を見る:40単位の1販売
に 9th. これは、仕事です, トレンドではありません. 28日レートでサイジングし、指摘
お客さまが戻って来たら、その場で。
``````

---

## Gotcha:ゼロベロシティアイテムの注文をお勧め

**重要な理由** 28日でゼロ販売は購入を中止することを意味します。ERPの注文ポイントは、そうでなければ言い換えると、作業資本を棚の装飾に変換します。

### かまさ

NetSuite の注文ポイントは 24 を、手元は 6 です、従って 18 を発注します。

### おすすめ

``````text
28日で販売されているゼロ単位。保存された注文ポイントは24と言う - 屋台です。
注文はしていません。6ユニット、最大340米ドルの2層。クリアリングの価値。
``````

---

## Gotcha: 注文に既にあることを忘れて

**重要な理由** 同じ項目の2つの注文は3週間離れて古典的なダブルバイです、そしてそれは通常所有者が注意を払っているとき急いで急に急いで起こります。

### かまさ

ハンド38、ターゲット258、注文240。

### おすすめ

``````text
ハンド38、160はすでに3/2の注文からインバウンドし、合計258をターゲットにします。
つまり60〜40の場合2件、80件。そのインバウンド番号が
間違ったことを私に言う、それはこれを変えます。
``````

---

## ゴッチャ: 株式数の日付なし

**重要な理由** 速度によって割られたすべての下流は在庫です。高速な移動体に2週間のカウントが、既に渡されたストックアウト日を生成します。

### かまさ

アップロードされたカウントを今日から顔値とプロジェクトで取得します。

### おすすめ

カウントされたとき、尋ねます。 1stからカウントが、今日は15thの場合、売上高の2週間のうちにネットアウトするか、高速な移動者に新鮮な数を尋ねる、とあなたがしたと言います。

---

## 五反田:部分的な歴史から生まれる季節性

**重要な理由** 9ヶ月から計算されたマルチプライヤーは、まさに3年から計算したようなもののように見えます。実際の株式を購入するために使われ、誰がどの種類だったのかを後で伝えることができるわけではありません。

### かまさ

``````text
6月要因:1.6x (計算される)
``````
(6月には含まれない120日間のデータ)

### おすすめ

``````text
歴史の120日 — 6月も無いので、季節を計算できません。
データをより良く知っている。6月はどのくらいの重荷がかかっているのか?
``````

---

## Gotcha: 変異物の代わりに製品レベルで速度

**重要な理由** 別々に売る商品が、集合体で健康に見えません。不良サイズが蓄積し、製品レベルの番号は表示されません。

### かまさ

フィルター、20x25: 4.1/日、38 の手、健康。

### おすすめ

変形によって分割。 1インチは4日で実行されます。 4インチのカバーの9か月があります。 2つの異なる問題、1つの製品ライン。

---

## Gotcha:ドルなしでユニットを報告する

**重要な理由** 所有者は現金について決定します。. 「注文 240 フィルター」は、彼らが作ることができる決定ではありません; "USD 888" あります.

### かまさ

コスト列なしで数量の買いリスト。

### おすすめ

あらゆる行は、承認の質問の前に、すべてのベンダーがサブトタル化され、記載された合計を要しました。

---

## Gotcha: ベンダーの置換を静かに受け入れる

**重要な理由** 異なる部品番号は、顧客の機器に行きます。それは所有者の呼び出しであり、時には保証質問です。配送の詳細はありません。

### かまさ

Vendorは、互換性のあるコンデンサーを交換し、更新された注文は何も述べていません。

### おすすめ

置換、部分番号を両方報告し、所有者がそれを拒絶した場合にカバーの効果。その後、それらを決定させます。

---

<details>
<summary>原文を開く</summary>

````text
# Gotchas

The mistakes that stock out a bestseller or bury cash in a pallet. Inventory errors are slow and expensive — they show up as a missed sale or a shelf nobody touches for two years.

---

## Gotcha: counting a stockout as zero demand

**Why it matters:** This is the most damaging error in the whole skill, and it is self-reinforcing. The item ran out because it sells. The zero-sales days drag the velocity down. The next order is smaller. It runs out sooner. Repeat.

### Bad

```
Merv 11 filter: 12 units sold in 28 days = 0.43/day. Slow mover, no reorder.
```
(the shelf was empty for 20 of those 28 days)

### Good

```
Merv 11 filter: 12 units in the 8 days it was actually in stock = 1.5/day.
Out of stock 20 of the last 28 days — that is suppressed demand, not slow sales.
Planning on 1.5/day.
```

---

## Gotcha: ordering into a one-week spike

**Why it matters:** A single bulk order makes an ordinary item look like a runaway for exactly seven days. Sixty days of cover sized off that number is a pallet the owner paid for and will look at for a year.

### Bad

7-day velocity 5.8/day vs 28-day 0.4/day. Size 60 days at 5.8/day.

### Good

```
7-day rate is 14x the 28-day rate. Looking at the orders: one sale of 40 units
on the 9th. That is a job, not a trend. Sizing on the 28-day rate and noting
it in case that customer comes back.
```

---

## Gotcha: recommending a reorder for a zero-velocity item

**Why it matters:** Zero sales in 28 days means stop buying. A reorder point set years ago in the ERP will happily say otherwise, and following it converts working capital into shelf decoration.

### Bad

NetSuite reorder point says 24, on hand is 6, so order 18.

### Good

```
Zero units sold in 28 days. The stored reorder point says 24 — that is stale.
Not a reorder. Six units, USD 340 tied up. Worth clearing.
```

---

## Gotcha: forgetting what is already on order

**Why it matters:** Two orders for the same item three weeks apart is the classic double-buy, and it usually happens right after a stockout scare when the owner is paying attention.

### Bad

On hand 38, target 258, order 240.

### Good

```
On hand 38, 160 already inbound from the 3/2 order, target 258 total.
That leaves 60 — 2 cases of 40, so 80 units. If that inbound number is
wrong tell me, it changes this.
```

---

## Gotcha: a stock count with no as-of date

**Why it matters:** Everything downstream is stock divided by velocity. A two-week-old count on a fast mover produces a stockout date that has already passed.

### Bad

Take the uploaded count at face value and project from today.

### Good

Ask when it was counted. If the count is from the 1st and today is the 15th, either net out two weeks of sales or ask for a fresh count on the fast movers, and say which you did.

---

## Gotcha: seasonality invented from partial history

**Why it matters:** A multiplier computed from nine months looks exactly like one computed from three years. It gets used to buy real stock, and nobody can tell later which kind it was.

### Bad

```
June factor: 1.6x (computed)
```
(from 120 days of data that do not include a June)

### Good

```
120 days of history — no June in there, so I cannot compute a season.
You know this better than the data does. Roughly how much heavier is June?
```

---

## Gotcha: velocity at the product level instead of the variant

**Why it matters:** A product that sells well in one size and never in another looks healthy in aggregate. The good size stocks out while the bad size accumulates, and the product-level number shows neither.

### Bad

Filter, 20x25: 4.1/day, 38 on hand, healthy.

### Good

Split by variant. The 1-inch is running out in four days; the 4-inch has nine months of cover. Two different problems, one product line.

---

## Gotcha: reporting units without dollars

**Why it matters:** Owners decide about cash. "Order 240 filters" is not a decision they can make; "USD 888" is.

### Bad

A buy list of quantities with no cost column.

### Good

Every line costed, every vendor subtotaled, and the total stated before the approval question.

---

## Gotcha: quietly accepting a vendor substitution

**Why it matters:** A different part number goes onto a customer's equipment. That is the owner's call and sometimes a warranty question, never a shipping detail.

### Bad

Vendor swaps a compatible capacitor, order updated, nothing said.

### Good

Report the substitution, the part numbers both ways, and the effect on cover if the owner rejects it. Then let them decide.
````

</details>
