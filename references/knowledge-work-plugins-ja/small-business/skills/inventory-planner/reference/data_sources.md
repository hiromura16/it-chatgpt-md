# データの出典

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/inventory-planner/reference/data_sources.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/inventory-planner/reference/data_sources.md`

# データの出典

売上と株式がどこから来るのか、そして数学のどの前にデータにあるべきかは信頼できる。

---

## 必須項目

ダウンストリームはすべてこれらに依存します。 欠落が一度尋ねられ、記憶されているもの。

| 項目 | 必要とされる | 欠落した場合 |
|---|---|---|
| アイテムID | 全てがすべて | アイテムの続行はできません |
| アイテム名 | 読みやすくなる報告書 | SKUを使用して、名前が欠落していると言います |
| 単位は、日付によって販売しました | ヴェロシティ | 速度無し、在庫なしの日付。項目を旗で止めて下さい |
| 在庫あり | カバーの日 | 旗;速度だけはそれが動かすとき知らせることができません |
| カウントの日付 | あらゆる精度 | 要求する。 階段カウントは、ここで最も一般的なサイレントエラーです |
| ユニットコスト | ドルの数字で購入リスト | レポートユニットは、その項目だけを報告し、なぜ理由を言う |
| 単位価格 | 在庫キャッシュとマージンコンテキスト | オプション、有用 |
| ベンダー | POのドラフト | 「ベンダー不明」としてグループをグループ化し、 |
| リードタイム | 注文する時間があるかどうか | ベンダーに一度依頼して、覚えておいてください。 |
| 注文単位 | 二重注文ではなく | 答えます。これは追いかける価値があります - それは本当の過剰取引を引き起こします |
| パックのサイズ/MOQ | リアルな量 | ユニット全体にラウンドして、適用されないことに注意 |

---

## ショップ

優先するソース。プル:

- 外観ウィンドウ上のライン項目、少なくとも90日、範囲にある場合は400日シーズンの注文
- 位置ごとの異種間ごとの在庫レベル( `get-inventory-levels` 1 は 1 呼び出しあたり `productId`; 実行ニーズをループする — `../../../shared/connector-call-shapes.md` )
- コスト、価格、ベンダーの商品や種類が異なるレコード

観戦:

- **多位置在庫。** 所有者がプールから売る場合のみ、合計の場所に割り当てられます。それ以外の場合は、ストックアウトは場所ごとにおり、合計はそれらを隠します。
- **バリアント** ヴェロシティは、バリアントレベルに属しています。中程度で売れるシャツと、XLでは決して健康に見えません。
- **キャンセルおよび返金注文。** 売ったユニットから除外する。
- **バンドルとキット。** バンドル販売はコンポーネントの在庫を消費します。ストアがバンドルを使用している場合は、数値を信頼する前にコンポーネントがどのように追跡されるかを尋ねます。

## スクエア

同じ形状、異なる名前。 取引から販売が来ます。商品カタログ在庫数から在庫されます。 スクエア在庫の追跡は、部分的に有効化されることが多いです。 実際にゼロをゼロに処理する前にカウントしている項目を確認してください。

## NetSuite

上位のエンドポイントのERPパス。アイテムレコードはコスト、優先ベンダー、リードタイム、および再オーダーポイントを既に設定した人によって実行されます。 **既存のリオーダーポイントをコンテキストとして使用し、真実ではなく** — 彼らは頻繁に数年が経ち、保存されたものから計算された数値が本物的に有用である場所を特定します。

---

## CSVパス

完全サポートされた一流モード。2つのファイルまたは1つ。

**セールス履歴ファイル** , 1列/売り/アイテム/日:

``````text
sku, 日付, units_sold
``````

**ストックファイル:**

``````text
sku, 名前, on_hand , unit_cost , ベンダー, lead_time_days , on_order
``````

どの列名がシステムから出て、それらをマップするのかを受け入れます。 マッピングバックを報告して、所有者は購入注文になる前に誤った推測をキャッチすることができます。

**株式の日付を問わない** ファイルがほとんどなく、右と2週間遅れの1つが、その日の差はファイルにほぼありません。

---

## 数学の前にデータ品質チェック

これらを実行し、それらが見つけたものを報告:

1. **負の株式。** ほとんどのシステムで、カウントが間違っていることを意味します。フラグを付けます。
2. **在庫の記録無しの販売および在庫の項目** 、または在庫および販売記録無し。
3. **重複したSKU** 異なる名前で。
4. **28日未満の履歴ウィンドウ** つまり、28日の速度は信頼できません。
5. **ゼロセールスストレッチ** ゼロストックでコイン化したもの。これらは、ストックアウトではなく、要求ではありません。 `velocity_and_reorder.md`を参照してください。

---

## 作業例

オートバイや店で機械的株式の共通部分。 Shopifyはなし — Rayは、供給ハウスポータルから2つのCSVをエクスポートし、土曜日にショップ棚を数えました。

- 84 SKU、使用履歴120日
- 在庫は3/15のRayと確認しました
- リードタイムは、すべてのために欠落しています。レイはベンダーによって2を与えました:フェルグソン3日、Watsco 10日
- 6 SKUは使用量がなかったが、在庫ラインがない — 部品はジョブにまっすぐ引っ張り、棚付けされていない。 除外され、報告された
- 2 負のカウントは、両方のコンプレッサーをフラグ付け、再計算

---

<details>
<summary>原文を開く</summary>

````text
# Data Sources

Where sales and stock come from, and what has to be in the data before any of the math is trustworthy.

---

## Required fields

Everything downstream depends on these. Anything missing gets asked for once and remembered.

| Field | Needed for | If missing |
|---|---|---|
| SKU or item ID | Everything | Cannot proceed for that item |
| Item name | The report being readable | Use the SKU and say the name is missing |
| Units sold, by date | Velocity | No velocity, no stockout date. Flag the item |
| Stock on hand | Days of cover | Flag; velocity alone cannot tell you when it runs out |
| As-of date for the count | Accuracy of everything | Ask. A stale count is the most common silent error here |
| Unit cost | Dollar figures on the buy list | Report units only for that item and say why |
| Unit price | Overstock cash and margin context | Optional, useful |
| Vendor | PO drafting | Group as "vendor unknown" and ask |
| Lead time | Whether there is still time to order | Ask once per vendor and remember |
| Units on order | Not double-ordering | Ask. This one is worth chasing — it causes real over-buying |
| Pack size / MOQ | Realistic quantities | Round to whole units and note it was not applied |

---

## Shopify

The preferred source. Pull:

- Orders with line items over the lookback window, at least 90 days, 400 days if seasonality is in scope
- Inventory levels per variant per location (`get-inventory-levels` takes one `productId` per call; loop the products the run needs — `../../../shared/connector-call-shapes.md`)
- Product and variant records for cost, price, and vendor

Watch for:

- **Multi-location inventory.** Total across locations only if the owner sells from one pool. Otherwise stockouts are per location and a total hides them.
- **Variants.** Velocity belongs at the variant level. A shirt that sells fine in medium and never in XL looks healthy at the product level.
- **Cancelled and refunded orders.** Exclude them from units sold.
- **Bundles and kits.** A bundle sale consumes component stock. If the store uses bundles, ask how components are tracked before trusting the numbers.

## Square

Same shape, different names. Sales come from transactions, stock from the item catalog inventory counts. Square inventory tracking is often partially enabled — check which items actually have counts before treating a zero as a zero.

## NetSuite

The ERP path for the top end. Item records carry cost, preferred vendor, lead time, and reorder points already set by someone. **Use the existing reorder points as context, not as truth** — they are frequently years stale, and pointing out where the computed number diverges from the stored one is genuinely useful.

---

## The CSV path

A fully supported first-class mode. Two files or one.

**Sales history file**, one row per sale or per item-day:

```
sku, date, units_sold
```

**Stock file:**

```
sku, name, on_hand, unit_cost, vendor, lead_time_days, on_order
```

Accept whatever column names came out of their system and map them. Report the mapping back so the owner can catch a wrong guess before it becomes a purchase order.

**Ask for the as-of date of the stock count.** It is almost never in the file, and it is the difference between a stockout date that is right and one that is two weeks late.

---

## Data quality checks before any math

Run these and report what they find:

1. **Negative stock.** Real in most systems, and it means the count is wrong. Flag it.
2. **Items with sales and no stock record**, or stock and no sales record.
3. **Duplicate SKUs** with different names.
4. **A history window shorter than 28 days** — say so; the 28-day velocity will not be reliable.
5. **Zero-sales stretches** that coincide with zero stock. These are stockouts, not demand. See `velocity_and_reorder.md`.

---

## Worked example

Okonkwo Mechanical stocks common parts on the trucks and in the shop. No Shopify — Ray exported two CSVs from his supply-house portal and counted the shop shelf on a Saturday.

- 84 SKUs, 120 days of usage history
- Stock count as of 3/15, confirmed with Ray
- Lead times missing for all of them; Ray gave two by vendor: Ferguson 3 days, Watsco 10 days
- 6 SKUs had usage but no stock line — parts pulled straight to jobs, never shelved. Excluded and reported
- 2 negative counts flagged, both compressors, both recounted
````

</details>
