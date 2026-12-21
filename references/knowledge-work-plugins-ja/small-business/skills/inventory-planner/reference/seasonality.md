# 季節性

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/inventory-planner/reference/seasonality.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/inventory-planner/reference/seasonality.md`

# 季節性

季節に合わせて調整するときは、代わりに尋ねるとき、そして自分が何をしたかを言う方法。

---

## しきい値

**歴史の少なくとも400日だけ調節して下さい。** 年1回に同じ週の年を比較するのに十分な重複を通年と与えます。

それよりも少ないので、マルチプライヤーを計算しないでください。所有者に尋ねてください。

理由は単純です:データ数の9ヶ月から得られる季節要因は、仮定で演算されます。それは本当の数のように見えます - 「6月のための1.6x」 - それは実際の株式を購入するために使用されます。所有者はすでにその数よりも、そのシーズンが良く知っているし、1行を尋ねる。

---

## 年数以上

昨年同じカレンダーウィンドウ、アイテムまたはカテゴリごとに、予定されている計画ウィンドウを比較します。

``````text
seasonal_factor = units_sold (昨年の正窓) ÷ units_sold (去年28dの予告)
``````

ステージに映る速度(28日レート)と、シーズンにプロジェクションするときのストックアウト速度に要因を適用します。キャップをかからず、0.3x未満は、通常極端な要因がプロモーション、ストックアウト、または昨年のデータではなく、実際の季節ではなく1回のイベントを意味するので、静かに適用されるよりも所有者に示されます。

個々の歴史を薄くしたアイテムは、 **カテゴリレベルの要因** を優先します。1 枚の 年単位の ago 番号が騒々しい;カテゴリは ありません。

**昨年の比較画面で在庫状況をチェックしてください。** 過去6月発売の商品が在庫切れとなった場合、6月発行の過小数需要と、その要因が6月を受注したことになります。

---

## 年なし

質問をしたり、質問をしたりする

> 私は120日間の歴史を持っているので、私はデータの中であなたの季節を見ることができません。 あなたは夏に向かう - フィルターやコンデンサは、あなたのために異なる動きを行いますか? 私には、ラフな複数のものを与えられ、私はそれに注文をサイズします。 そうでなければ、私は現在の速度を計画し、それが動くように調整します。

と言ったものは何でも使う。 **買いリストをラベルを付けて、番号がから来た場所** :

> 履歴からではなく、見積りあたりの1.8x電流速度でサイズ変更。

つまり、所有者が次の四半期を再較正することを可能にするラベルです。 ラベルなしの調整番号は、計算された6週間後に消えることは不可能です。

---

## オーナーが季節に終わるとき

季節には2つの日付があり、2番目の日付はダメージを受けます。 忙しい期間が終了する前に、60日間の在庫をシズし、6週間は在庫が1ヶ月で購入され、それは起こりません。そして、それは古い費用で翌年まで棚にとどまります。

**所有者名が終日の場合、シーズンの残日で注文を受け取ります。** 静かにキャップしないでください。

``````text
days_left       = season_end_date − expected_arrival_date
target_uncapped = (60 + lead_time_days) × sizing_velocity
target_capped   = days_left × sizing_velocity
``````

数字を両方表示し、注文されているものを示します。

> レイは、ACシーズンが8月末に風を下ると述べています — この後47日間
> 注文土地、60。 手元に20の7.0/日で、309単位です、従って8の場合:
> USD 1,184. 未処理の番号は、米ドルで11件ありました 1,628 — 余分な
> 次回5月までは3つのケースが座ります。

オーナーは、望むたびにこれを上書きします。いくつかのアイテムは持ち運びに価値があります。フィルタは細かく保ち、価格が上がるだけです。その他はそうではありませんし、オフシーズンの遅い尾は現金が立ち往生する場所です。 **彼らの呼び出しは、それらの前に両方の数字で作られています。**

所有者がそれを尋ねるとき、終了日を過ぎた尾の数日間を運ぶことは罰金です - 文は、黙ってそれを追加しないでください。

在庫が切れる前にシーズンが終わると、まったく注文できません。 そのため、平らに言って、その日の決定を下した状態で、次のシーズンの時計リストにアイテムを置く。

---

## 既知の防止調整

季節性はカレンダーだけでなく、そのカレンダーを尋ねる。

- 在庫を引く大きな仕事、契約、またはイベントが出てくる
- プロモーションや販売予定
- ベンダー価格が発表され、時々早期購入を正当化
- ベンダーのシャットダウン — ストレッチとリードタイムが2倍近く、多くのサプライヤー

これらは、特定の項目に適用され、常に計算されたよりも所有者が提案するワンタイム調整です。

---

## 調整を報告する

季節ごとに調整されたラインは、両方の番号を示しています。

``````text
圧縮機、3トンのSKU CMP-3T
  現在の速度 0.4/日(28d)
  季節1.9x — 6月 1.9x 春のレート 昨年
  0.76/日でサイジング
  ハンド11ユニット、季節料金の14日間カバー
  状態 順序 無し
``````

調整されたものの隣に不調整率を表示することは、調整を見直しやすくなります。1.9xがホットなと考える所有者は、POが出て行く前に言うことができます。

---

## 作業例

レイズショップ、6月予定

- 歴史の120日間のみ。 計算された要因はありません。
- レイ・レイは直接尋ねた。「フェルトとコンデンサーが最初の暑い週に狂っている。コンプレッサーは二重である。他のすべてが同じである」
- レイの推定値でフィルタ、コンデンサー、コンプレッサーに2.0xを適用。現在28日間で予定されているものはすべて。
- ラベル付きリストを購入:レイの季節推定値に3つのカテゴリサイズ、残りは速度を追跡します。
- 翌年は注目すべき。次の春までに歴史の満期を迎え、これらの要因は計算され、推測したものを調べることができます。

---

<details>
<summary>原文を開く</summary>

````text
# Seasonality

When to adjust for the season, when to ask instead, and how to say which you did.

---

## The threshold

**Adjust only with at least 400 days of history.** That gives a full year plus enough overlap to compare the same weeks year over year.

With less than that, do not compute a multiplier. Ask the owner.

The reason is simple: a seasonal factor derived from nine months of data is arithmetic performed on an assumption. It comes out looking like a real number — "1.6x for June" — and it will be used to buy real stock. The owner already knows their season better than that number does, and asking takes one line.

---

## With a year or more

Compare the upcoming planning window against the same calendar window last year, per item or per category.

```
seasonal_factor = units_sold(same window, last year) ÷ units_sold(trailing 28d, last year)
```

Apply the factor to the sizing velocity (the 28-day rate), and to the stockout velocity when projecting into the season. Cap it — anything above 3x or below 0.3x gets shown to the owner rather than applied silently, because factors that extreme usually mean a promotion, a stockout, or a one-time event in last year's data rather than a real season.

Prefer **category-level factors** for items with thin individual history. A single SKU's year-ago numbers are noisy; the category's are not.

**Check for a stockout in last year's comparison window.** If the item was out of stock last June, last June's units understate demand, and the factor built from them will under-order this June. Say so instead of applying it.

---

## Without a year

Say what you have and ask one question:

> I have 120 days of history, so I cannot see your season in the data. You are heading into summer — do filters and capacitors move differently for you then? Give me a rough multiple and I will size the order to it. Otherwise I will plan on the current rate and we adjust as it moves.

Then use whatever they say and **label the buy list with where the number came from**:

> Sized at 1.8x current velocity per your estimate, not from history.

That label is what lets the owner recalibrate next quarter. An unlabeled adjusted number is indistinguishable from a computed one six weeks later.

---

## When the owner names an end to the season

A season has two dates and the second one does the damage. Sizing 60 days of stock at the busy rate, six weeks before the busy period ends, buys a month of stock for a month that will not happen — and it stays on the shelf until next year at the old cost.

**When the owner names an end date, cap the order at the days left in the season.** Do not cap silently:

```
days_left       = season_end_date − expected_arrival_date
target_uncapped = (60 + lead_time_days) × sizing_velocity
target_capped   = days_left × sizing_velocity
```

Show both numbers and say which one is being ordered:

> Ray says the AC season winds down at the end of August — 47 days after this
> order lands, not 60. At 7.0/day with 20 on hand, that's 309 units, so 8 cases:
> USD 1,184. The uncapped number would have been 11 cases at USD 1,628 — the extra
> three cases would sit until next May.

The owner overrides this whenever they want to. Some items are worth carrying over — a filter keeps fine and the price only goes up. Others do not, and a slow tail into the off-season is exactly where the cash gets stuck. **Their call, made with both numbers in front of them.**

Carrying a few days of tail past the end date is fine when the owner asks for it — say the sentence, do not add it silently.

Where the season ends before the stock could even land, do not order at all. Say so plainly and put the item on the watch list for next season with the decide-by date already on it.

---

## Known-event adjustments

Seasonality is not only the calendar. Ask about, and record:

- A big job, contract, or event coming up that will draw down stock
- A promotion or sale planned
- A vendor price increase announced, which sometimes justifies buying early
- A vendor shutdown — many suppliers close for a stretch and lead times double around it

These are one-time adjustments, applied to specific items, and always labeled as owner-supplied rather than computed.

---

## Reporting the adjustment

Every seasonally adjusted line shows both numbers:

```
Compressor, 3-ton                SKU CMP-3T
  Current velocity   0.4/day (28d)
  Seasonal           1.9x — June ran 1.9x the spring rate last year
  Sizing at          0.76/day
  On hand            11 units, 14 days of cover at the seasonal rate
  Status             ORDER NOW
```

Showing the unadjusted rate next to the adjusted one is what makes the adjustment reviewable. An owner who thinks 1.9x is too hot can say so before the PO goes out.

---

## Worked example

Ray's shop, planning into June.

- 120 days of history only. No computed factors.
- Asked Ray directly. His answer: "Filters and capacitors go crazy the first hot week. Compressors maybe double. Everything else is the same."
- Applied 2.0x to filters, capacitors, and compressors on Ray's estimate. Everything else planned at the current 28-day rate.
- Buy list labeled: three categories sized on Ray's seasonal estimate, the rest on trailing velocity.
- Noted for next year: with a full year of history by next spring, these factors can be computed and checked against what he guessed.
````

</details>
