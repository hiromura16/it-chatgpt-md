# カタログが更新されます

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/seo-ai-visibility/reference/catalog_refresh.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/seo-ai-visibility/reference/catalog_refresh.md`

# カタログが更新されます

店舗のバルク製品パス。すべての製品をスコアし、最悪を再開し、承認されたバッチで適用します。

Shopify と Wix は接続されたパスです。 Wix は、完全な読み込み/書き込みサイト API を公開しているため、一括
カタログとサイトリフレッシュは、Shopifyで行う方法と同じところに直接適用されます。
スコアリング、収益注文、および下のバッチゲートは両方で同一です。

どちらの場合でも、製品CSVエクスポートから作業し、インポート用に正しいCSVを手元に返します。
スコアリングと書き換えは同じです。

---

## スコアが得られるもの

製品の4つのフィールド、各パスまたは理由で失敗します。

| 項目 | いつ渡る |
|---|---|
| 件名 | 製品の言葉が明白であると言う。 キーワードではなく、SKUをまつげない。 約70文字 |
| 説明 | 答えは、それが何であるか、それが収まるもの、含まれているもの、そしてそれは異なるものにします。少なくともいくつかの実際の文 |
| 画像altテキスト | あらゆるイメージに提示し、イメージを記述して下さい。コピーされるプロダクト タイトルではないです |
| SEOのタイトルと説明 | 製品のタイトルとは異なる長さの制限の下で、提示、ユニーク |

実行する価値のある5番目のチェック: **重複した記述** . 定期的に、40製品に同じ段落を持っている店. クラスターをフラグ.

---

## スコアリングパス

何も書き込む前に、まず全カタログを渡します。所有者は問題のサイズを見る必要があります。

``````text
カタログスキャン — 412 の商品

ミスSEOの説明 318 77%
テキストを欠損または複製 287 70%
説明 40ワード未満 201 49%
重複記述テキスト 94 23% (11 クラスター)
タイトルは、バールSKU 38 9%です

完全完全41 10%

収入によって25をワースト: 19はSEOフィールドを持っていませんし、22はaltテキストがありません。 これらの
お金を失うものだから、まず最初に行く。
``````

**スコアではなく、収益による注文。** 1年1回販売する商品が所有者の承認の注意の無駄である問題を修正しました。 過去90日間に販売または収益を並べ替え、トップで開始します。 あなたが何をしているかを言いなさい。

---

## 書道について

読む [共有ボイスプロファイル](../../../shared/voice-profile.md) . 商品コピーは、メールが行っている限り、ストアの音声を運ぶ.

**タイトル** つまり、その区別の詳細。ブランド、モデル、サイズ、およびバイヤーに問題のある材料。

``````text
悪い: HVAC-FLT-2025-B
悪い:最もよい優れた良質のエア フィルターの炉AC HVAC MERV 13は安くします
よい:MERV 13のプリーツをつけられた炉フィルター- 20x25x1、6パック
``````

**説明。** 最初の文は、それが何であるか、誰が誰なのかを言います。それから特異主義—寸法、互換性、ボックスにあるもの、それはどれくらいの期間続きます。そして、何かは本物的に区別します。

``````text
MERV 13は標準的な20x25x1の炉およびACリターンのためのろ過をpleated。 捕獲物
ポーレン、ほこり、ペットのダンダー、および0.3ミクロンまで粒子を煙らします —
ほとんどのアレルギーの患者を等級別にして下さい。6つのフィルター、約1年の適用範囲
推奨60日変更時。住宅用システムが最も多く搭載
1995年以降、注文前に既存のフィルターを測定します。
``````

**テキストを Alt に変換します。** 画面を記述し、見られない人のために。まずアクセシビリティの要件と検索メリット秒です。

``````text
悪い: MERV 13 フィルターはオンラインで最もよい価格を買います
グッド:白色のプリーツ炉フィルター、20x25x1サイズを示すフロントビュー
       段ボールフレームに印刷
``````

**決して製品事実を発明しません。** 既存の製品データや所有者から、原産物、素材、互換性、認証、国が来る。それらが欠けているとき、それらを書き出し、それをフラグを立てる———推測ではなく、14製品に必要な適合性リスト。間違った互換性要求はリターンを生成します。

---

## バッチ承認

**20〜25のバッチ。各バッチは、それ自体を取得します。** 3つのサンプルを細かく見、400製品を渡る誤ったパターンは、undoの非常に長い午後です。

最初のバッチの前に、サンプルを3本満点前後に表示し、パターンに関する合意を得る。3つの製品に対するアプローチが何も費用を削減する。

``````text
バッチ3の17 — 製品の 51-75、90日間の収益によってランク付け

変更: 25タイトル、25の説明、61altテキスト、25のSEOの説明
サンプル: `<3 full before-and-after pairs>`
触れない:価格、在庫、変種、コレクション、公開ステータス
リバーシブル: はい — 元の値がカタログバックアップ-2026-07-27.csvに保存されます

これら25を適用する?
``````

この安全を保つ規則:

- **最初に書き込む前に元の保存をします。** 現在の値の CSV は、例外なく常に値します。
- **価格、在庫、バリアント、または公開ステータスに触れることはありません。** この技術は、製品が説明する方法を編集します。 他に何もありません。
- **初めてのサプライズを止めてください。** 書き込みエラーやフィールドが送信されたものと異なる場合、残りのバッチを継続するのではなく、実行とレポートを停止します。
- **バッチごとのレポート。** 製品の名称で、適用、スキップ、失敗。

---

## 製品の構造データ

説明がきれいになったら、`Product`スキーマを`Offer`に追加します。ほとんどのストアプラットフォームはそれを生成します。2秒を追加する前に、すでにそこにあるものを確認してください。競合ブロック。

真実で目に見えるものだけをマークアップ: 価格、可用性、ブランド、SKU、および評価ページ上で実際のレビューから来る。

---

## Shopify や Wix なし

製品エクスポートを依頼する — ほとんどのプラットフォームには 1 つがあり、インポートの修正されたファイルを返します。

パスを「CSVに製品をエクスポートし、ファイルを送信し、タイトル、説明、altテキスト、およびSEOフィールドが書き換えてバージョンを返します。 実行を許可する前に、それをインポートして最初の数を確認します」

同じスコアリング、同じ収益注文、レビューで同じバッチ処理。唯一の違いは、所有者がインポートをクリックするだけです。

---

<details>
<summary>原文を開く</summary>

````text
# Catalog Refresh

The bulk product pass for stores. Score every product, rewrite the worst, apply in approved batches.

Shopify and Wix are the connected paths. Wix exposes a full read/write site API, so a bulk
catalog and site refresh applies directly there the same way it does on Shopify — the
scoring, the revenue ordering, and the batch gates below are identical on both.

Without either, work from a product CSV export and hand back a corrected CSV for import —
the scoring and the rewriting are identical again.

---

## What gets scored

Four fields per product, each pass or fail with a reason.

| Field | Passes when |
|---|---|
| Title | Says what the product is in plain terms. Not a bare SKU, not a keyword pile. Under about 70 characters |
| Description | Answers what it is, what it fits, what is included, and what makes it different. At least a few real sentences |
| Image alt text | Present on every image and describes the image. Not the product title copied in |
| SEO title and description | Present, unique, under the length limits, distinct from the product title |

A fifth check worth running: **duplicate descriptions**. Stores routinely have the same paragraph on forty products. Flag the clusters.

---

## The scoring pass

Run across the whole catalog first, before writing anything. The owner needs to see the size of the problem.

```
Catalog scan — 412 products

Missing SEO description        318   77%
Missing or duplicate alt text  287   70%
Description under 40 words     201   49%
Duplicate description text      94   23%  (11 clusters)
Title is a bare SKU             38    9%

Fully complete                  41   10%

Worst 25 by revenue: 19 have no SEO fields and 22 have no alt text. Those
are the ones losing money, so they go first.
```

**Order by revenue, not by score.** Fixing a product that sells one unit a year is a waste of the owner's approval attention. Sort by units sold or revenue over the last 90 days and start at the top. Say that this is what you are doing.

---

## Rewriting

Read [the shared voice profile](../../../shared/voice-profile.md). Product copy carries the store's voice as much as email does.

**Titles.** What it is, then the distinguishing detail. Brand, model, size, and material where they matter to a buyer.

```
Bad:   HVAC-FLT-2025-B
Bad:   Best Premium High Quality Air Filter Furnace AC HVAC MERV 13 Cheap
Good:  MERV 13 Pleated Furnace Filter — 20x25x1, 6-Pack
```

**Descriptions.** First sentence says what it is and who it is for. Then specifics — dimensions, compatibility, what is in the box, how long it lasts. Then anything genuinely distinguishing.

```
MERV 13 pleated filter for standard 20x25x1 furnace and AC returns. Catches
pollen, dust, pet dander, and smoke particles down to 0.3 microns — the
grade most allergy sufferers want. Six filters, about a year of coverage
at the recommended 60-day change. Fits most residential systems built
after 1995; measure your existing filter before ordering.
```

**Alt text.** Describe the image, for someone who cannot see it. This is an accessibility requirement first and a search benefit second.

```
Bad:   MERV 13 filter buy online best price
Good:  White pleated furnace filter, front view, showing the 20x25x1 size
       printed on the cardboard frame
```

**Never invent product facts.** Dimensions, materials, compatibility, certifications, and country of origin come from the existing product data or from the owner. When they are missing, write around them and flag it — "compatibility list needed for 14 products" — rather than guessing. A wrong compatibility claim generates returns.

---

## Batch approval

**Batches of 20 to 25. Every batch gets its own yes.** A rewrite pattern that looked fine on three samples and is wrong across 400 products is a very long afternoon of undo.

Before the first batch, show three full before-and-after examples and get agreement on the pattern. Fixing the approach on three products costs nothing.

```
Batch 3 of 17 — products 51-75, ranked by 90-day revenue

Changing:  25 titles, 25 descriptions, 61 alt texts, 25 SEO descriptions
Sample:    <3 full before-and-after pairs>
Not touching: prices, inventory, variants, collections, publish status
Reversible: Yes — original values saved to catalog-backup-2026-07-27.csv

Apply these 25?
```

Rules that keep this safe:

- **Save the originals before the first write.** A CSV of the current values, always, no exception.
- **Never touch price, inventory, variants, or publish status.** This skill edits how products are described. Nothing else.
- **Stop on the first surprise.** If a write errors or a field comes back different from what was sent, stop the run and report rather than continuing through the remaining batches.
- **Report per batch.** Applied, skipped, failed, with product names.

---

## Structured data for products

Once descriptions are clean, add `Product` schema with `Offer`. Most store platforms generate it — check what is already there before adding a second, conflicting block.

Only mark up what is true and visible: price, availability, brand, SKU, and ratings that come from real reviews on the page.

---

## Without Shopify or Wix

Ask for the product export — most platforms have one — and return a corrected file for import.

Say the path plainly: "Export your products to CSV, send me the file, and I'll send back a version with the titles, descriptions, alt text, and SEO fields rewritten. You import it and check the first few before letting it run."

Same scoring, same revenue ordering, same batching in the review. The only difference is the owner clicks import.
````

</details>
