# 製品のデータをコンテンツに表示

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/social-content-engine/reference/shopify-assets.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/social-content-engine/reference/shopify-assets.md`

# 製品のデータをコンテンツに表示

Shopifyが接続されると、製品の写真、タイトル、説明、価格
デザインフィールドとキャプションにまっすぐ流れます。 2つのステップを取り除きます
所有者は、上を放棄します: 写真の狩猟と彼らが得る価格を再入力
不二、

---

## 引っ張るもの

製品のバリエーションや種類を読んでください。その分野は、

| Shopify フィールド | 用途 |
|---|---|
| `title` | 見出しスロット、キャプションの主題 |
| `body_html` | 利点ラインのソース — ストリップタグ、生のHTMLを貼り付けることはありません |
| `images[].src` | 設計イメージのスロット |
| `variants[].price` | キャプションまたは価格スロットの価格 |
| `variants[].compare_at_price` | "was / 今" クレームのソースだけ |
| `variants[].inventory_quantity` | どんな機能でも |
| `tags`, `product_type` | 製品をテーマにグループ化 |

---

## 製品をポストに変える

1. **投稿する価値のある製品を選ぶ。** 株式の切れや、
   在庫が薄くなり、ポストの作業を生き延ばします。 売り切れ製品
   火曜日に特集されたのは、水曜日に顧客の苦情です。
2. **画像をCanvaに取得します。** ShopifyイメージURLからアップロード、投票
   ジョブを成功にアップロードし、返されたアセット ID を記録します。その ID は
   オートフィルイメージフィールドのみが受け入れます。
3. **説明から恩恵を書いて、それではない。** 産品展示
   説明は、フィードではなく、製品ページのために書かれています。 1 つを引っ張る
   コンクリートの事柄を落とし、休息を落とす。
4. **変更されていない価格で価格を運ぶ。** APIから番号をコピーする
   応答。それを丸めないでください、それを変換するか、または販売価格を推論してください。

---

## 価格とクレームルール

公共のポストで間違った価格が最も高価なエラーですこのスキルは、
オーナーは、100人で見てきたら静かに修正できません。

- コネクターが実際に返した価格だけを状態にして下さい。
- `compare_at_price` が存在し、より高い場合の「x, now Y」とのみ言われます。
  `price` . Shopifyがインフィクションしなかった割引率を計算しないでください。
- 在庫番号がなければ「最小限の在庫」または「最もなくなった」を記述しないでください。
  対応する。
- 価格は欠落している場合、そう言ってください。 最後の価格に戻って落ちないでください
  以前のセッションで見た — 価格変更とカレンダーは長生きしています。

---

## 1つの設計の複数のプロダクト

製品のグリッドとカルーセルは、製品ごとに1つのイメージスロットを持っています。それらを列挙する
生成する前に、それぞれを特定の製品にマップします。

``````text
スロット Product1_Image → 「18k BTU Mini-Split」 → asset_id 確認済み
スロット Product2_Image → 「スマートサーモスタット」 → asset_id 確認済み
スロット Product3_Image → → ミス・ミシン、オーナーに尋ねる
``````

要求せずに繰り返し写真をスロットに埋めてはいけません。 3つの同一のタイル
グリッドは「3つの製品」で、間違いとして読み込まれます。

---

## Shopifyなし

フォールバックは所有者のフォトフォルダと、簡単な状態です。
完全なパス — アップロードとタイプされた価格、および価格だけを削減します。
何かを公開する前に、大声で確認する必要があります。

---

<details>
<summary>原文を開く</summary>

````text
# Shopify product data into content

When Shopify is connected, product photos, titles, descriptions, and prices
flow straight into design fields and captions. That removes the two steps
owners abandon on: hunting for a photo, and retyping a price they then get
wrong.

---

## What to pull

Read products and their variants. The fields that matter:

| Shopify field | Used for |
|---|---|
| `title` | Headline slot, caption subject |
| `body_html` | Source for the benefit line — strip tags, never paste raw HTML |
| `images[].src` | Design image slots |
| `variants[].price` | Price in the caption or a price slot |
| `variants[].compare_at_price` | Only source for a "was / now" claim |
| `variants[].inventory_quantity` | Whether to feature it at all |
| `tags`, `product_type` | Grouping products into a theme |

---

## Turning a product into a post

1. **Pick products worth posting.** Skip anything out of stock or with
   inventory too thin to survive the post working. A sold-out product
   featured on a Tuesday is a customer complaint on Wednesday.
2. **Get the image into Canva.** Upload from the Shopify image URL, poll the
   upload job to success, and record the returned asset ID. That ID is the
   only value an autofill image field accepts.
3. **Write the benefit line from the description, not with it.** Product
   descriptions are written for a product page, not a feed. Pull the one
   concrete thing and drop the rest.
4. **Carry the price through unchanged.** Copy the number from the API
   response. Do not round it, convert it, or infer a sale price.

---

## Price and claim rules

A wrong price in a public post is the most expensive error this skill can
make. The owner cannot quietly fix it after a hundred people have seen it.

- Only state a price the connector actually returned.
- Only say "was X, now Y" when `compare_at_price` exists and is higher than
  `price`. Never compute a discount percentage that Shopify did not imply.
- Never write "limited stock" or "almost gone" unless the inventory number
  supports it.
- If a price is missing, say so and ask. Do not fall back to the last price
  seen in an earlier session — prices change and the calendar is long-lived.

---

## Multiple products in one design

Product grids and carousels have one image slot per product. Enumerate them
individually and map each to a specific product before generating:

```
Slot Product1_Image → "18k BTU Mini-Split"  → asset_id confirmed
Slot Product2_Image → "Smart Thermostat"    → asset_id confirmed
Slot Product3_Image → —                     → MISSING, ask the owner
```

Never fill a slot with a repeated photo without asking. Three identical tiles
in a "three products" grid reads as a mistake, because it is one.

---

## Without Shopify

The fallback is the owner's photo folder plus whatever the brief states. It is
a complete path — it just costs an upload and a typed price, and the price
then needs confirming out loud before anything publishes.
````

</details>
