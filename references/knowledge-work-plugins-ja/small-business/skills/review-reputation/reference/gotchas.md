# Gotchas — レビュー評判

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/review-reputation/reference/gotchas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/review-reputation/reference/gotchas.md`

# Gotchas — レビュー評判

## Gotcha: 承認なしに公開応答を投稿する

**重要な理由** レビューの応答は永続的、公的、および属性的です
オーナーの名前で。レビューを見つけるすべての将来の顧客によって読み込まれています。
それを解凍する「次の実行を修正する」のバージョンはありません。

### ✗ Bad

回答を8回し、それらをすべて投稿してから、所有者が何を出て行ったかを示す。

### ✓ グッド

回答するレビューの横にある各草案を提示し、その1にイエスを得る
投稿前に。 1回承認 — 8つのパブリックのバッチ承認
応答は、間違ったものが生きて行く方法です。

---

## Gotcha:プラットフォーム間での評価の平均をブレンドする

**重要な理由** Googleの4.3とYelpの4.0は異なる人口を記述
査読者の平均は、どこにも存在する数であり、
オーナーは、顧客に対して繰り返したり、トラックに乗せる。

### ✗ Bad

> 全体的に評価されるのは、45件の口コミで4.2です。

### ✓ グッド

> Google:4.3(34レビュー)、4.6の四半期から下。
> Yelp: 4.0 (11 可視)。異なるリビュアープール — 平均値ではありません。

---

## Gotcha: 部分的なWebスクレイプを完全なプルとして扱う

**重要な理由** 公開レビューページは、ページをパギン化、トランク、およびリオーダーします。 A
このページは、全文として読み込まれたページで作成したレポートです。
ページの2に3つがあると、新しい苦情がない場合、結論はいません。

### ✗ Bad

> Yelpレビュー: 6

### ✓ グッド

> Yelp(web、partial): 6 — ページの一番最近は最新です

一度に輸出を依頼してください。所有者2分をとり、すべての修正を行います
あとで実行します。

---

## 五反田:サイレンスだけでも静かに顧客をランキング

**重要な理由** 最長のギャップが一年中顧客と分類されるリスト
誰が完璧に満足して、一度の買い手は戻って来なかった。
オーナーはリストの一番上に、価値がないものを見つけ、使用を中止します。

### ✗ Bad

注文から200名を超える注文と手元で、毎日注文を注文してください。

### ✓ グッド

顧客を自分のメディアの間隔に測定し、過去にランク付け
値。所有者が実際に2億ウォンを打つと呼び出すと、15名の名
ない。悪いレビューを残して、トップで静かに行っている人を置く
値に関係なく、彼らは何が間違っていたととにかく残っていたと言いました。

---

## Gotcha: 所有者が許可されていない割引を提供

**重要な理由** 約束するウィンバックメッセージは20%オフが約束
所有者はそれが土地に一度表彰しなければなりません。 彼氏を尋ねる前にそれを抜く
問題は余白問題に、所有者は顧客をいつ見つけます
それを償い.

### ✗ Bad

> こんにちはダナ — 私たちはあなたを逃しました。 ここでは 20% 次のサービスオフ.

誰も20%合意した。

### ✓ グッド

ドラフトする前にテーブルにあるものを尋ねる:オファー、プレーンノート、またはコール
所有者から。その答えの中にのみを漂流し、電話時に普通に言う
クーポンを打つ — お金を費やした人にメールを送る 9,000 USD のメーリングリストとして読み込まれる.

---

## Gotcha: 公開中の査読者と議論

**重要な理由** 聴衆は査読者ではありません。次の顧客です
交換を読んで、この事業が改善したときにどのように動作するかを決定します。 A
正しい、十分に避けられた転帰はまだ読者を失う。

### ✗ Bad

> 弊社レコードは、スケジュールされたウィンドウと当社の記録に技術者が到着したことを示します。
> 方針は、部品注文が5-7営業日かかります。

### ✓ グッド

実際のポイントを修正し、実際の連絡先ルートを提供し、停止します。 60歳未満
単語。レビューがプラットフォームルールを破ると、削除パスを説明します
オーナーは正直に—ほとんどのリクエストが低下するのを含む — ではなく
期待を裏切って、

---

## Gotcha: 紛争の問い合わせに対するPayPalのレート制限

**重要な理由** PayPalの紛争APIは、多くの紛争を抱える日付ウィンドウに積極的にスロットルします。無声で、フィードバックなしでユーザーの時間を消費します。

### ✗ Bad
フィードバックなしで自動的に3×を繰り返します。 エラーの前に30秒間スピナーが表示されるユーザーです。

### ✓ グッド
最初のレート・リミットエラーで、PayPal をスキップし、[ソース] セクションに `PayPal: rate-limited — not included` を追加し、残りのコネクターを続行します。 ユーザがより狭い日付ウィンドウで再度試すことができます。

---

## Gotcha: Verbatim は、パラフレーズまたは要約を引用します

**重要な理由** 所有者は、実際の顧客の言葉を見る必要があります。, クラウデの解釈ではありません. パラファラーゼは、レポートの信頼性を破壊します.

### ✗ Bad
**テーマ: スローの船積み** (8信号)
> お客さまからお越しいただいたお荷物は、ご到着の翌日以降に順次発送予定とさせていただきます。

### ✓ グッド
**テーマ: スローの船積み** (8信号)
> 「2週間前に注文して、まだ何もない」 — 不承諾のもの。 — [Gmail]
> 「荷物は10日遅れて対応しなくなった」 — [蔵書デスク]

---

## Gotcha: HubSpot エラーとして扱われた 0 枚のチケットを返す

**重要な理由** テストポータルと新規アカウントは正当に0枚のチケットを持っています。警告をサーフィンすると、ノイズや腐食物の信頼が生まれます。

### ✗ Bad
> ⚠️ HubSpot は 0 枚のチケットを返却しました。接続または許可を確認してください。

### ✓ グッド
Sources セクションで `HubSpot tickets: 0` を録音し続けます。認証自体が失敗した場合にのみ、コネクターの問題のフラグを立てます。

---

## Gotcha: Gmail キーワードリストも狭く

**重要な理由** お客様が標準の苦情キーワードを使用しないでください。1つ星体験は、「永遠に」または「何度も」ではなく「失望」と表されます。

### ✗ Bad
のみ検索: `refund cancel unhappy`

### ✓ グッド
”トックフォーエバー”や“never”といったフレーズを含む `sources.md`のフルシードリストを使ってください。テーマ抽出フィルター信号をノイズから取りましょう。オーバーインクルージョンは見逃しのテーマよりも安いです。

---

<details>
<summary>原文を開く</summary>

````text
# Gotchas — review-reputation

## Gotcha: Posting a public response without approval

**Why it matters:** A review response is permanent, public, and attributed to
the owner by name. It is read by every future customer who finds the review.
There is no version of "we'll fix it next run" that undoes it.

### ✗ Bad

Draft eight responses, post them all, then show the owner what went out.

### ✓ Good

Present each draft next to the review it answers and get a yes on that one
before posting it. Approve one at a time — a batch approval on eight public
responses is how the wrong one goes live.

---

## Gotcha: Blending rating averages across platforms

**Why it matters:** Google's 4.3 and Yelp's 4.0 describe different populations
of reviewers. An average of the two is a number that exists nowhere, and the
owner will repeat it to a customer or put it on a truck.

### ✗ Bad

> Your overall rating is 4.2 across 45 reviews.

### ✓ Good

> Google: 4.3 (34 reviews), down from 4.6 last quarter.
> Yelp: 4.0 (11 visible). Different reviewer pools — not averaged.

---

## Gotcha: Treating a partial web scrape as a complete pull

**Why it matters:** Public review pages paginate, truncate, and reorder. A
report built on the first page reads as the whole picture, so the owner
concludes there are no new complaints when there are three on page two.

### ✗ Bad

> Yelp reviews: 6

### ✓ Good

> Yelp (web, partial): 6 — page shows most recent only

Then ask for an export once. It takes the owner two minutes and fixes every
run afterward.

---

## Gotcha: Ranking quiet customers by silence alone

**Why it matters:** A list sorted by longest gap fills with annual customers
who are perfectly happy and one-time buyers who were never coming back. The
owner works the top of the list, finds it worthless, and stops using it.

### ✗ Bad

Sort every customer by days since last order and hand over 200 names.

### ✓ Good

Measure each customer against their own median interval, then rank by past
value. Fifteen names the owner will actually call beats two hundred they
won't. Put anyone who left a bad review and then went quiet at the top
regardless of value — they said what was wrong and left anyway.

---

## Gotcha: Offering a discount the owner never authorized

**Why it matters:** A win-back message that promises 20% off is a commitment
the owner has to honor once it lands. Drafting it before asking turns a churn
problem into a margin problem, and the owner finds out when the customer
redeems it.

### ✗ Bad

> Hi Dana — we've missed you. Here's 20% off your next service.

Nobody agreed to 20%.

### ✓ Good

Ask what is on the table before drafting: an offer, a plain note, or a call
from the owner. Draft only inside that answer, and say plainly when a call
beats a coupon — an email to someone who spent USD 9,000 reads as a mailing list.

---

## Gotcha: Arguing with a reviewer in public

**Why it matters:** The audience is not the reviewer. It is the next customer
reading the exchange, deciding how this business behaves when provoked. A
correct, well-evidenced rebuttal still loses that reader.

### ✗ Bad

> Our records show the technician arrived within the scheduled window and our
> policy clearly states parts orders take 5-7 business days.

### ✓ Good

Correct one factual point, offer a real contact route, and stop. Under 60
words. If the review breaks platform rules, explain the removal path to the
owner honestly — including that most requests are declined — rather than
promising it will come down.

---

## Gotcha: PayPal rate limits on dispute queries

**Why it matters:** PayPal's disputes API throttles aggressively on date windows with many disputes. Silent retries burn the user's time with no feedback.

### ✗ Bad
Retry 3× automatically with no feedback. User sees a spinner for 30+ seconds before an error.

### ✓ Good
On the first rate-limit error, skip PayPal, add `PayPal: rate-limited — not included` to the Sources section, and continue with the remaining connectors. Mention that the user can try again with a narrower date window.

---

## Gotcha: Verbatim quotes paraphrased or summarized

**Why it matters:** The owner needs to see the actual customer words — not Claude's interpretation. Paraphrase destroys the credibility of the report.

### ✗ Bad
**Theme: Slow shipping** (8 signals)
> Customers reported that deliveries arrived later than expected.

### ✓ Good
**Theme: Slow shipping** (8 signals)
> "Ordered 2 weeks ago and still nothing — this is unacceptable." — [Gmail]
> "Package was 10 days late and support never responded." — [Zoho Desk]

---

## Gotcha: HubSpot returning 0 tickets treated as an error

**Why it matters:** Test portals and new accounts legitimately have 0 tickets. Surfacing a warning creates noise and erodes trust.

### ✗ Bad
> ⚠️ HubSpot returned 0 tickets. Check your connection or permissions.

### ✓ Good
Record `HubSpot tickets: 0` in the Sources section and continue. Only flag a connector issue if authentication itself fails.

---

## Gotcha: Gmail keyword list too narrow

**Why it matters:** Customers don't use standard complaint keywords. A 1-star experience often surfaces as "took forever" or "never again," not "disappointed."

### ✗ Bad
Search only for: `refund cancel unhappy`

### ✓ Good
Use the full seed list in `sources.md`, which includes phrasings like "took forever" and "never again." Let theme extraction filter signal from noise — over-inclusion is cheaper than a missed theme.
````

</details>
