# ソース

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/review-reputation/reference/sources.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/review-reputation/reference/sources.md`

# ソース

一つは、背骨を要求し、他のすべてがそれを深化します。 1日目のスキルは、
何も接続されていない。

| 出典 | 状態 | 与えること |
|---|---|---|
| CRM(HubSpot, Monday.com, Salesforce, Zoho CRM), 支払いコネクタ (PayPal, スクエア, ストライプ), **または** 店頭 (Shopify, Square) | 必須 — 3つのカテゴリーのいずれか | チケットとフィードバック;紛争や払い戻し;または注文履歴(いつどこで買ったのか)プラスフルフィルメントと返金パターン |
| サポートデスク(Zohoデスク) | 任意 | 顧客、優先順位、ステータスによるチケット — 顧客の単語の苦情 |
| 電子メール | 任意 | スレッドで文言と称賛 |
| Webリサーチ | 常に利用可能 | Google、Yelp、Facebookで公開されているレビュー |
| 過去のレビューやエクスポート | 常に利用可能 | そこに最高のソース, 日付と評価で |

---

## パブリックレビュー

**優先:輸出。** GoogleビジネスプロフィールとYelpの両者が所有者に許可
彼らのレビューをダウンロードしてください。 輸出は評価、日付、査読者名、および
完全なテキスト、およびそれは公開ページが離れるレビューを含みます。 1を尋ねる
初めてのスキルが実行される。オーナー2分をとって改善する
あとで実行する。

**Fallback: ウェブ上で表示されるもの** 業務の公開審査を受取
ページとレンダリングの読み込み。これは本物的に有用で、本物的に部分的です。
ページは、ページをトランク、パギン、そして再オーダーします。 ソースセクションでそうそう言ってください
部分的な引きを完全なものとして提示するよりも。

**また、罰金: 貼り付けられたテキスト。** 所有者はチャットにレビューをドロップします。 それらをタグ付け
`[Review]` ソースの他、使用

カウントすると、ソース全体で評価平均を合計しません。 Googleの平均
とYelpの平均は異なる人口について異なる数字であり、
ブレンドした数字を顧客に繰り返す所有者は間違っています。

---

## 争訟・チケット

**PayPalの紛争。** ウィンドウにフェッチの紛争が開かれます。 PayPalスロットル
広範囲の日付ウィンドウで積極的に。最初のレート制限エラーでは、停止、記録
`PayPal: rate-limited — not included` ソースで、続行します。再試行しないでください
サイレント;代わりに、より狭いウィンドウを示唆します。

**紛争の解決と払い戻し。** `GET /v1/disputes` ウィンドウで作成
(ビア) `stripe_api_read` )、と `reason` とりあえず `status` ; `GET /v1/refunds` のための
同じウィンドウは、一つの製品に対する返金の実行がテーマであるため
検討される前に。紛争の`evidence_details.due_by`は期限です。
「これら3つのことをする」リストで開いたものをすべて表します。

**正方形の紛争。** 紛争は、貫通し終点 `make_api_request` とりあえず
ウィンドウ。 ストライプと同じ治療。

**HubSpotチケットとフィードバック。** 開封・閉幕のチケットをプレゼント
フィードバックの投稿。ゼロチケットは、新規または新しい正当な状態です
小さなポータル — レコード `HubSpot tickets: 0` をオンにし、移動します。 コネクタのみフラグ
認証自体が失敗したときに問題。

**ゾホデスクチケット** `getTickets` ウィンドウの ( `receivedInDays` 30 または
90 一致; ソート `recentThread` ), その後 `getThreads` の 1 つ
対象は、不満を訴えるように読みます。 `getTicketsMetrics` は、
ヘッダーのオープン、オーバーデュー、およびオンホールドカウント。優先してチケットを開く
テーマリストに限らず、争訟やチケットカウントに所属しています。
`getTickets` 拒否する `include` パラメータ — 追加のフィールドをリクエストする
`fields`.

---

## 電子メール

苦情や賛美的な言語を含むスレッドのウィンドウを検索します。 種子
リスト、意図的に広い:

``````text
返金キャンセル不満の問題問題が不満を失った不満の問題を失望
遅くなって、再び失ったことがなかったので、あなたの人生を永遠に感謝します
素晴らしい仕事を推薦して下さい
``````

お客様が「失望」という言葉を使わないと、“永遠に引く”と書いている。
「何度も繰り返し」テーマ抽出フィルターが含まれているため、このオーバークルージョンは安い
騒音; 狭いキーワードのリストは静かに全体のテーマを失う.

顧客自身の言葉の件名と2つの文をプルする —
後で動詞を引用するのに十分です。

---

## ショップ

カバーされる `churn-signals.md` . 要する: 注文, 満期時刻, と
払い戻し、意見ではなく行動として読みます。

---

## 自分が受けたものを報告する

正直なソースブロックで実行されるすべての実行終了。カウント、および名前付き障害:

``````text
出典 — 4月28日〜7月27日

  Googleのレビュー(エクスポート) 14
  Yelp(web,partial) 6 — 最新ページは、
  ストライプ紛争3
  ストライプ払い戻し 7
  HubSpotチケット 0
  ゾーホデスクチケット12 - 2オープン、優先度の高い
  Gmail スレッド 11
  Shopify 注文 182
``````

実際に各行で読み込まれたコネクタの名前(上記例は
ストライプとゾーホデスクショップ、PayPal、HubSpotショップがリストしています。
数字と同じくらい重要。 欠落しているソースは、まさにのように見えます
名付けがない限り、その中に悪いものがないソース。

---

<details>
<summary>原文を開く</summary>

````text
# Sources

One required backbone, everything else deepens it. The skill works on day one
with nothing connected at all.

| Source | Status | What it gives |
|---|---|---|
| A CRM (HubSpot, Monday.com, Salesforce, Zoho CRM), a payments connector (PayPal, Square, Stripe), **or** a storefront (Shopify, Square) | Required — one of any of the three categories | Tickets and feedback; disputes and refunds; or order history (who bought what and when) plus fulfillment and refund patterns |
| Support desk (Zoho Desk) | Optional | Tickets by customer, priority, and status — complaints in the customer's own words |
| Gmail | Optional | Complaint and praise language in threads |
| Web research | Always available | Publicly visible reviews on Google, Yelp, Facebook |
| Pasted or exported reviews | Always available | The best source there is, with dates and ratings |

---

## Public reviews

**Preferred: an export.** Google Business Profile and Yelp both let the owner
download their reviews. An export carries the rating, date, reviewer name, and
full text, and it includes reviews the public page paginates away. Ask for one
the first time this skill runs; it takes the owner two minutes and improves
every run afterward.

**Fallback: what is visible on the web.** Fetch the business's public review
pages and read what renders. This is genuinely useful and genuinely partial —
pages truncate, paginate, and reorder. Say so in the Sources section rather
than presenting a partial pull as a complete one.

**Also fine: pasted text.** The owner drops reviews into the chat. Tag them
`[Review]` like any other source and use them.

When counting, never total a rating average across sources. Google's average
and Yelp's average are different numbers about different populations, and an
owner who repeats a blended figure to a customer will be wrong.

---

## Disputes and tickets

**PayPal disputes.** Fetch disputes opened in the window. PayPal throttles
aggressively on wide date windows. On the first rate-limit error, stop, record
`PayPal: rate-limited — not included` in Sources, and continue. Do not retry
silently; suggest a narrower window instead.

**Stripe disputes and refunds.** `GET /v1/disputes` created in the window
(via `stripe_api_read`), with `reason` and `status`; `GET /v1/refunds` for
the same window, since a run of refunds against one product is a theme
before it is a review. A dispute's `evidence_details.due_by` is a deadline —
surface any open one in the "do these three things" list.

**Square disputes.** The disputes endpoint through `make_api_request` for the
window. Same treatment as Stripe.

**HubSpot tickets and feedback.** Fetch open and recently closed tickets, plus
any feedback submissions. Zero tickets is a legitimate state for a new or
small portal — record `HubSpot tickets: 0` and move on. Only flag a connector
problem when authentication itself fails.

**Zoho Desk tickets.** `getTickets` for the window (`receivedInDays` 30 or
90 to match it; sort by `recentThread`), then `getThreads` on the ones whose
subject reads as a complaint, for the verbatim. `getTicketsMetrics` gives the
open, overdue, and on-hold counts for the header. Open tickets with priority
High belong in the Disputes and tickets count, not only in the theme list.
`getTickets` rejects an `include` parameter — ask for extra fields with
`fields`.

---

## Email

Search the window for threads containing complaint and praise language. Seed
list, deliberately wide:

```
refund  cancel  unhappy  issue  problem  disappointed  frustrated  broken
late  slow  wrong  missing  never again  took forever  thank you  lifesaver
recommend  great job
```

Customers rarely use the word "disappointed." They write "took forever" and
"never again." Over-inclusion is cheap here because theme extraction filters
the noise; a narrow keyword list silently loses whole themes.

Pull the subject line and one or two sentences of the customer's own words —
enough to quote verbatim later.

---

## Shopify

Covered in `churn-signals.md`. In short: orders, fulfillment times, and
refunds, read as behavior rather than opinion.

---

## Reporting what you got

Every run ends with an honest Sources block. Counts, and named failures:

```
Sources pulled — Apr 28 to Jul 27

  Google reviews (export)      14
  Yelp (web, partial)           6   — page shows most recent only
  Stripe disputes               3
  Stripe refunds                7
  HubSpot tickets               0
  Zoho Desk tickets            12   — 2 open, priority High
  Gmail threads                11
  Shopify orders              182
```

Name the connector that was actually read on each line (the example above is
a Stripe and Zoho Desk shop; a PayPal and HubSpot shop lists those). The dash
matters as much as the numbers. A source that is missing looks exactly like a
source with nothing bad in it unless it is named.
````

</details>
