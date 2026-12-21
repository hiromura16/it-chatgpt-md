# 速度と順序のサイジング

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/inventory-planner/reference/velocity_and_reorder.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/inventory-planner/reference/velocity_and_reorder.md`

# 速度と順序のサイジング

数学と数学の周りの判断。

---

## 2つの窓

**7日速度** = 過去7日間に販売された単位 ÷ 7
**28日速度** = 過去28日間に販売された単位 ÷ 28

どちらも、常に全ての項目に対して。その点は一つを選ぶべきではありません。それら間のギャップが何かを伝えているからです。

| パターン | 読書 | 対応 |
|---|---|---|
| 7日 ≈ 28日間 | ステディ | 28日料金でプラン。 簡単 |
| 7日以上 | トレンドアップ、またはバルクオーダー | 注文の詳細を確認してから、それを信じてください。 |
| 7日以上下がる | 冷却、または在庫の半週中 | 在庫が週中利用可能かどうか確認 |
| 7日ゼロ、28日プラス | 停止販売、または在庫切れ | 死んだことを呼び出す前に株式履歴をチェック |

**上記2つが50%以上で解散すると、何かをお勧めする前に、下書き注文を見てください。** 40単位の卸売注文は、スローアイテムを正確に1週間ベストセラーのように見えるようにし、そのスパイクに注文することはパレットが購入する方法です。

---

## 計画する速度

異なる2つの数字は、混合されてはならない:

- **`stockout_velocity`** = 7日と28日の料金の **より高価**。 カバーの日と在庫日のために使用される。
- **`sizing_velocity`** = **28-day** 値。 注文数量に使用されます。

つまり、非対称性は非審議的である:

- 株式の日付は、非分岐的である必要があります。早期にコストを運ぶため。遅れて販売し、時には顧客にコストがかかります。
- 注文数量は、大豆でなければなりません。 1週間のスパイクを離れて60日をサイジングすることは、現金が埋蔵される方法です。

どのレートが各番号に入ったかを言う。 「5.8率で実行し、4.1率で注文」できる所有者は、1秒で1つオーバーライドできます。 どちらの単語も使用しないでください - 「速度を計画する」 - 両方のために、2つの数字は正確に問題のある項目に異なるため。

---

## ストリップアウトへの分裂

**株式の期限。** ゼロ在庫の日はゼロ需要の日ではありません。デノミネーターから除外します:速度は、実際にアイテムが利用可能になった÷日を売っています。この恒久的に実行し続けるアイテムを行わないことに注意する。

**バルクまたは卸売注文。** 通常の注文サイズの外で1つの注文は、それが埋め込まれるウィンドウを歪めます。それを識別し、それを報告し、両方の番号を提供 - となし。

**返品について** 売られた期間のうち、買い戻ってきた期間ではなく、それらをネットで送る。

**プロモーション** 割引ランニング期間はベースラインではありません。プロモーションデータが利用可能であれば、その期間をマークしてください。もしそうでなければ、所有者は販売について言及し、尋ねます。

**新規アイテム** 28日未満のアイテムは、信頼できる28日間の速度はありません。 週を年々増すよりも、SKUによって「十分な歴史ではない」と言います。

---

## カバーの日と注文決定

``````text
days_of_cover = (stock_on_hand + units_on_order) ÷ stockout_velocity
``````

在庫数。棚とパレットの着陸に4日分のアイテムは、木曜日に在庫を外さないため、緊急時に所有者に緊急リストを無視するように指示するようにフラグを立てます。

**ゼロ速度はカバーの日がありません。** ゼロの分割は、エラーまたはアブストラルされた番号のいずれかを生成し、アイテムがこの梯子に属さない方法 - 何も販売されていないので、何も実行されていません。 カバーの計算を完全にスキップして、それで縛られた現金でスロームーバーリストにそれをまっすぐに送信します。 1つの例外は、所有者が名前付けられている季節です。 以下を参照してください。

リードタイムと安全バッファと比較してください。デフォルトバッファは7日間、またはリードタイムの半分です。これは大きいです。長いリードタイムは比例してより多くの部屋を必要とします。 **バッファを30日でキャップします。**

``````text
バッファ = min(30, max(7, lead_time_days ÷ 2))
``````

キャップは、遅い輸入に問題があります。 120日リードタイムは、60日間のバッファを生成し、静かに60日注文を150日1回に変え、コンテナ内の年の現金の四半期を埋めます。 過去30日間の正しい回答は、より頻繁に注文され、これ以上注文しません。

| 条件: | 状態 | ワード |
|---|---|---|
| カバー &lt; リードタイム | 土岐 後半 | 「注文が上陸できる前に在庫を外します。注文は今ギャップを短くし、それを閉じません」 |
| カバー &lt; リードタイム + バッファ | 今すぐ注文する | 「表紙のX日、Y日リードタイム。今週は」 |
| カバー &lt; 45日 | 注文はすぐに | 「今は、次のサイクルに置く」 |
| カバー 45〜120日 | ふりがな | アクションなし |
| カバー > 120日 | オーバーストック | 再注文しない。遅いmoverリストを参照してください |

### ゼロ速度の1つのカーブアウト

プールヒーターは2月で何も販売していないし、それがデッドストックではない - それは2月です。所有者がアイテムやカテゴリのシーズンの名前を付けられたとき、その季節内のゼロベロシティ項目は、クリアする何かとしてスローオーバーリストに行かない。

代わりに**デイトウォッチリスト**に行きます:アイテム、所有者がシーズンが始まり、決定が行われる日付は、シーズンがリードタイムマイナスになる必要があります。

``````text
プールのヒーター、400k BTUのSKU PHT-400
  ヴェロシティ 0/日 (28d) — レイは、シーズンが5月15日頃から始まると述べています
  ハンド4台
  季節スタートから35日リードタイムを4月10日までに決定
  ステータス WATCH、遅い移動体ではなく
``````

二つのルールは、この正直に保ちます。 **オーナーは季節を名付けています。決して劣らずに** 静かな月やアイテムがどのようなものから聞こえるのかから. そして **時計の記入項目は日付を運びます** , 過度な「季節的チェック後」ビジネスは、完全に最初の暑い週を逃す方法であるため. 決定による日付がまだ販売履歴に到着したとき, 尋ねてください — 開始していないシーズンからの注文を大きさで分類しないでください.

---

## 注文数量

一日の料金に28日分の料金で、ホットな料金ではございません。

``````text
対象 = (60 + lead_time_days) × sizing_velocity
order_qty = 対象 - stock_on_hand △ units_on_order
``````

対象は60日間販売 **プラス** 株式が次の注文土地まで、それが土地から最後しなければならないので、リードタイム。 60日平らにサイジングは、すべてのサイクル上のリードタイムの長さによって不足していることを意味します。

それから調節して下さい:

- ラウンド **アップアップ**のサイズをパック, そのサイジング速度でカバーの90日をオーバーシュートしない限り、, その場合は、丸みとそう言う
- 最小注文数量を調べる — 以下を参照してください。
- 負の量を返さない。ゼロ以下は、既に十分であることを意味します。その項目は、アクションリストに行きます
- **注文時に常にユニットを差し引く。** 入出量が不明な場合、その数字はインバウンドとは言えません。

### 最小注文数量

**MOQは、各行ではなく、ベンダー全体の注文にほぼ常に床です。** ベンダーは、出荷ごとに最低ドルまたは単位の金額を設定します。 最初から合計をチェックしてください。各落下が一緒にクリアでき、3つの項目で、発送最小注文在庫が不要になるために1ラインを分割します。

注文がまだ短くなり、ベンダーが出荷されないと、所有者は実際の決定を持っているので、注文を静かにパディングするのではなく、実際の数字を与えます。

``````text
ファーグソンの最小値は1,000米ドルです。 大きさの注文は888ドルになります。
最小限のクリアは、複数のケースを1つにします。 40個のフィルター、USD 148、約10個の追加
4.1/日レートで在庫日数。
注文する追加の場合、次の項目が原因になるまで注文を保持するか、または
ベンダーを2つに分ける
``````

ユニット、超過ドル、および過剰日 — 3つ、毎回。 所有者は決定します。 **ベンダーの最小限まで注文をサイレントに丸めないでください。**

---

## あらゆるラインが作品を見せてくれます。

``````text
メルブ 11 フィルター、20x25x1 SKU FLT-2025
  速度 4.1/日(28d)、5.8/日(7d) — ランニングホット
  ハンド38ユニット、インバウンドなし
  5.8率のカバーの6.6日(38 ÷ 5.8)を動かして下さい
  調達期間 3日(ファーグソン) + 7日 緩衝
  状態 順序 無し
  4.1/日、28-日レートでサイズ変更 — 7日間スパイクは1週間の古い
  対象 258戸 — 63日(60+3リード) × 4.1
  注文 240単位(258〜38本=220本、最大6件まで40回)
  コスト USD 888 USD 3.70/単位
``````

ラベル付けされたブロックの2つの異なるレート。アイテムは、遅く販売を失うため、高速な速度で実行されます。 1週間のスパイクがパレットを購入する理由ではないので、それは遅い速度で注文されます。 スパイクを考えている所有者は本当に言うので、注文は1ステップで再サイズされます。

丸みチェック: 38 手でプラス 240 注文は 278 単位です, 約 68 日 4.1/日. 下に 90 日 の天井, ので、フルケースまで丸めが細かく. 以上上陸 90 日, 注文は 5 つのケースに落ちると、ラインはなぜ言う.

オーナーは、推論が見えるので10秒でこれを承認します。 ベア「注文240」は毎回手作業で再構築されます。

---

<details>
<summary>原文を開く</summary>

````text
# Velocity and Reorder Sizing

The math, and the judgment around the math.

---

## The two windows

**7-day velocity** = units sold in the last 7 days ÷ 7
**28-day velocity** = units sold in the last 28 days ÷ 28

Both, always, for every item. The point is not to pick one — it is that the gap between them tells you something.

| Pattern | Reading | Action |
|---|---|---|
| 7-day ≈ 28-day | Steady | Plan on the 28-day rate. Easy |
| 7-day much higher | Trending up, or one bulk order | Check the order detail before believing it |
| 7-day much lower | Cooling, or a stockout mid-week | Check whether stock was available all week |
| 7-day zero, 28-day positive | Stopped selling, or stocked out | Check stock history before calling it dead |

**When the two disagree by more than 50%, look at the underlying orders before recommending anything.** One wholesale order of 40 units makes a slow item look like a bestseller for exactly one week, and ordering into that spike is how a pallet gets bought.

---

## Which velocity to plan on

Two different numbers, and they must not be mixed up:

- **`stockout_velocity`** = the **higher** of the 7-day and 28-day rates. Used for days of cover and the stockout date.
- **`sizing_velocity`** = the **28-day** rate. Used for the reorder quantity.

That asymmetry is deliberate:

- Stockout dates should be pessimistic. Being early costs a little carrying cost. Being late costs the sale and sometimes the customer.
- Reorder quantities should be sober. Sizing 60 days of stock off a one-week spike is how cash gets buried.

Say which rate went into each number. An owner who can see "running out on the 5.8 rate, ordered on the 4.1 rate" can override either one in seconds. Never use one word — "planning velocity" — for both, because the two numbers are different on exactly the items that matter most.

---

## Distortions to strip out

**Stockout periods.** Days with zero stock are not days of zero demand. Exclude them from the denominator: velocity is units sold ÷ days the item was actually available. Failing to do this permanently under-orders exactly the items that keep running out.

**Bulk or wholesale orders.** A single order well outside the normal order size distorts the window it lands in. Identify it, report it, and offer both numbers — with and without.

**Returns.** Net them out of the period they were sold in, not the period they came back in.

**Promotions.** A period with a discount running is not a baseline. If promotion data is available, mark those periods. If it is not, and the owner mentions a sale, ask.

**New items.** An item with under 28 days of history has no reliable 28-day velocity. Say "not enough history" by SKU rather than annualizing a week.

---

## Days of cover and the order decision

```
days_of_cover = (stock_on_hand + units_on_order) ÷ stockout_velocity
```

Inbound stock counts. An item with 4 days on the shelf and a pallet landing Thursday is not about to stock out, and flagging it as urgent teaches the owner to ignore the urgent list.

**Zero velocity has no days of cover.** Dividing by zero produces either an error or an absurd number, and either way the item does not belong on this ladder — nothing is selling, so nothing is running out. Skip the cover calculation entirely and send it straight to the slow-mover list with the cash tied up in it. The one exception is a season the owner has named; see below.

Compare against lead time plus a safety buffer. Default buffer is 7 days, or half the lead time, whichever is larger — long lead times need proportionally more room. **Cap the buffer at 30 days.**

```
buffer = min(30, max(7, lead_time_days ÷ 2))
```

The cap matters on slow imports. A 120-day lead time would otherwise produce a 60-day buffer, which quietly turns a 60-day order into a 150-day one and buries a quarter of the year's cash in a container. Past 30 days the right answer is ordering more often, not ordering more.

| Condition | Status | Wording |
|---|---|---|
| cover < lead time | Too late | "Will stock out before an order can land. Ordering now shortens the gap, it does not close it" |
| cover < lead time + buffer | Order now | "X days of cover, Y-day lead time. This is the week" |
| cover < 45 days | Order soon | "Fine for now, put it on the next cycle" |
| cover 45–120 days | Fine | No action |
| cover > 120 days | Overstock | Not a reorder. See the slow-mover list |

### The one carve-out for zero velocity

A pool heater sells nothing in February and that is not dead stock — it is February. When the owner has named a season for an item or a category, a zero-velocity item inside that season does not go on the slow-mover list as something to clear.

It goes on a **dated watch list** instead: the item, the date the owner says its season starts, and the date the decision has to be made, which is the season start minus the lead time.

```
Pool heater, 400k BTU        SKU PHT-400
  Velocity      0/day (28d) — Ray says the season starts around May 15
  On hand       4 units
  Decide by     April 10 — 35-day lead time from the season start
  Status        WATCH, not a slow mover
```

Two rules keep this honest. **The owner names the season; it is never inferred** from a quiet month or from what the item sounds like. And **the watch entry carries a date**, because an undated "seasonal, check later" is how a business misses the first hot week entirely. When the decide-by date arrives with still no sales history, ask — do not size an order from a season that has not started.

---

## Reorder quantity

Sized on the 28-day rate, never on the hot one.

```
target    = (60 + lead_time_days) × sizing_velocity
order_qty = target − stock_on_hand − units_on_order
```

The target covers 60 days of selling **plus** the lead time, because the stock has to last from the day it lands until the next order lands. Sizing 60 days flat means running short by the length of the lead time on every single cycle.

Then adjust:

- Round **up** to pack size, unless that overshoots 90 days of cover at the sizing velocity, in which case round down and say so
- Respect minimum order quantity — see below
- Never return a negative quantity. Below zero means there is already enough; that item goes on the no-action list
- **Always subtract units on order.** When inbound quantity is unknown, say the number assumes nothing is inbound

### Minimum order quantity

**An MOQ is almost always a floor on the whole vendor order, not on each line.** Vendors set a minimum dollar or unit amount per shipment. Check the total against it first — three items that each fall short may clear it together, and splitting one line to hit a shipment minimum orders stock nobody needs.

When the order still falls short and the vendor will not ship, the owner has a real decision, so give them the real numbers rather than quietly padding the order:

```
Ferguson's minimum is USD 1,000. The order as sized comes to USD 888.
Clearing the minimum means one more case — 40 filters, USD 148, about 10 extra
days of stock at the 4.1/day rate.
Order the extra case, hold the order until the next item comes due, or
split it across two vendors?
```

Excess units, excess dollars, and excess days — all three, every time. Then the owner decides. **Never silently round an order up to a vendor minimum.**

---

## Every line shows its work

```
Merv 11 filter, 20x25x1        SKU FLT-2025
  Velocity      4.1/day (28d), 5.8/day (7d) — running hot
  On hand       38 units, none inbound
  Runs out      6.6 days of cover on the 5.8 rate (38 ÷ 5.8)
  Lead time     3 days (Ferguson) + 7-day buffer
  Status        ORDER NOW
  Sized on      4.1/day, the 28-day rate — the 7-day spike is one week old
  Target        258 units — 63 days (60 + 3 lead) × 4.1
  Order         240 units (258 − 38 on hand = 220, rounded up to 6 cases of 40)
  Cost          USD 888 at USD 3.70/unit
```

Two different rates in one block, each labeled. The item runs out on the fast rate because being late loses the sale; it is ordered on the slow rate because a one-week spike is not a reason to buy a pallet. An owner who thinks the spike is real says so and the order gets resized in one step.

The rounding check: 38 on hand plus 240 ordered is 278 units, about 68 days at 4.1/day. Under the 90-day ceiling, so rounding up to a full case is fine. Had it landed over 90 days, the order drops to 5 cases and the line says why.

The owner approves this in ten seconds because the reasoning is visible. A bare "order 240" gets rebuilt by hand every time.
````

</details>
