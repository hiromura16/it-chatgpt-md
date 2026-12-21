# ゴッチャ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/content-strategy/reference/gotchas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/content-strategy/reference/gotchas.md`

# ゴッチャ

## Gotcha: カスエーションと相関関係の融合

営業データは3月にピークした商品を示しています。それは3月マーケティングを意味しません。季節的な需要があります。

**重要な理由** 一度よく売れたため、スローモフ製品にハードをプッシュすると、実際に共鳴しないものを創造力を無駄にします。

### ✗ Bad
「3月10台を買いました。3月が働いたので、5月にウィジェットをハード押します」

### ✓ グッド
「3月に買った野菜が売られています。季節的な需要(税金・季節のギフト?)、または一枚のスパイクかどうかを確認してください。季節ごとに、翌年3月のポジションを置きます。一旦オフにしても、インデックスを上回らない」

---

## ゴッチャ:低速、高マージン製品を無視

収益は魅力的です。低ボリューム、高マージンサービス(コンサルティングなど)は安価な商品よりも少ない総収益を生成するかもしれませんが、それははるかに収益性があります。

**重要な理由** ボリューム勝者を突破し、マージンリーダーを無視すると、利益を上回る多額の作業を優先します。

### ✗ Bad
「サービスパッケージはUSD 500合計を販売していますが、ウィジェットはUSD 2000で販売されています。 ウィジェットを押します」

### ✓ グッド
「リスク:単位当たりの利益が最も多くなるのか? サービスパッケージは70%のマージン×USD 500 = USD 350の利益である可能性があります。 ウィジェットバンドルは20%のマージン×USD 2000 = USD 400の利益かもしれません。 今別の物語」

---

## Gotcha: ニッチに合わない季節的なベンチマーク

「11月のリテールピーク」は、多くの人にとっては真正ではありません。3月に税金のプレップサービスピーク、プール会社が5月にピークを迎えます。

**重要な理由** 一般的なベンチマークは、誤ったシスターを指しています。常に「この季節性が現実にマッチしますか?」と尋ねてください。

### ✗ Bad
「業界ベンチマークはQ4がピーク小売だと言います。プール会社です。Q4をとにかく押して」

### ✓ グッド
「プール企業は5月～8月ピークを迎えます。Q4ベンチマークは適用されません。ユーザー確認:「売り上げは5月～8月ピークですか?」」

---

## Gotcha: 複合画像の欠如

「何を販売している」とは、収益、マージン、速度、顧客寿命値、または保持によって意味することができます。異なるメトリックは異なる物語を伝えます。

**重要な理由** 間違ったメトリックを受け取り、一度見栄えの良い製品を優先しますが、繰り返しの顧客には提供しません。

### ✗ Bad
「トップセラー」 = 収益が最も高い。売上高のみでランク付け。

### ✓ グッド
「成功をどのように測定しますか?収益?顧客生涯価値?購入を繰り返しますか?」そして選択したメトリックでランク付けするか、複数のメトリックをバランスに組み込む。

---

## Gotcha: 在庫制約の考慮無し

棚を飛んでも商品が飛んでいるかもしれませんが、在庫が低い場合は、ハードを押すと、ストックアウトや不満が生じる可能性があります。

**重要な理由** 顧客体験を損なわない販売を運転したい

### ✗ Bad
「ウィジェットの売上は強い。ウィジェットをハードに押します」

### ✓ グッド
「ウィジェットの売上は強烈ですが、在庫は5台まで下がっています。 フラグ:「押し上げ前」で在庫を確認します。 同様の代替または再入荷までのパウジングを促進することを検討してください。」

---

## Gotcha: 初めて使用する前にQuickBooks プロファイルがセットアップされていない

新しいQuickBooks ユーザーは、ビジネスプロファイルのセットアップ(業界、ビジネス名)をスキップすることが多いです。 P&L データをプルしようとすると、コネクタは `profile_info_required` エラーを返します。

**重要な理由** デッドエンドエラーは、ユーザを不満にします。事前フライト検証により、無駄な時間を防ぎます。

### ✗ Bad
ユーザ:「投稿するべきこと」
スキル: [コール profit_loss_quickbooks_account] → エラー: "プロファイルが必要"
ユーザ: [混乱して、次のことを知らない]

### ✓ グッド
ユーザ:「投稿するべきこと」
スキル: [会社情報を呼び出します] → 業界 = "未知"
スキル:「業界が正しいベンチマークを引っ張る必要があります。業界はどのようなものがありますか?」
ユーザ: [業界を発展させる]
スキル: [クイックブックス-profile-info-updateを呼び出します] → プロフィール更新
スキル: [現在コール profit_loss_quickbooks_account 成功]

---

## Gotcha: ペイパルのレート制限

急な成功(例えば、日付範囲をループする)で`list_transactions`を複数回呼び出すと、PayPalは429エラーを率制限し返すことができます。

**重要な理由** 再試行ロジックがなければ、上品な劣化を伴って、真中解読が失敗します。

### ✗ Bad
コール list_transactions → 429エラー → スキルクラッシュ

### ✓ グッド
コール list_transactions → 429エラー→30秒待ち→リトライ→ブロック解除すると、フォールバックが「PayPalは一時的にレート制限されます。QuickBooks/Squareに切り替えたり、部分的なデータで続行したりしたいですか?

---

<details>
<summary>原文を開く</summary>

````text
# Gotchas

## Gotcha: Confusing correlation with causation

Sales data shows a product peaked in March. That doesn't mean March marketing caused it — it might be seasonal demand.

**Why it matters:** If you push hard on a slow-moving product just because it sold well once, you waste creative energy on something that doesn't actually resonate.

### ✗ Bad
"Widgets sold 10 units in March. Push widgets hard in May because March worked."

### ✓ Good
"Widgets sell well in March. Check if that's seasonal demand (tax-season gifting?) or a one-off spike. If seasonal, position for March next year. If one-off, don't over-index on it."

---

## Gotcha: Ignoring low-velocity, high-margin products

Revenue is tempting. A low-volume, high-margin service (like consulting) might generate less total revenue than a cheap commodity product, but it's far more profitable.

**Why it matters:** If you obsess over volume winners and ignore margin leaders, you prioritize busy-work over profit.

### ✗ Bad
"Service packages sold USD 500 total, but widget bundles sold USD 2000. Push widgets."

### ✓ Good
"Ask: Which brings in the most profit per unit? Service packages might be 70% margin × USD 500 = USD 350 profit. Widget bundles might be 20% margin × USD 2000 = USD 400 profit. Different story now."

---

## Gotcha: Seasonal benchmarks that don't fit your niche

"Retail peaks in November" is true for many, but not all. A tax prep service peaks in March; a swimming pool company peaks in May.

**Why it matters:** Generic benchmarks steer you wrong. Always ask the user: "Does this seasonality match your reality?"

### ✗ Bad
"Industry benchmarks say Q4 is peak retail. You're a pool company. Push hard in Q4 anyway."

### ✓ Good
"Pool companies peak May–August. Q4 benchmarks don't apply. Confirm with user: 'Do your sales match May–August peak?'"

---

## Gotcha: Missing the composite picture

"What's selling" can mean by revenue, margin, velocity, customer lifetime value, or retention. Different metrics tell different stories.

**Why it matters:** Pick the wrong metric and you prioritize products that look good once but don't deliver repeat customers.

### ✗ Bad
Assume "top seller" = highest revenue. Rank by revenue only.

### ✓ Good
"How do you measure success? Revenue? Profit? Customer lifetime value? Repeat purchases?" Then rank by their chosen metric — or combine multiple metrics for balance.

---

## Gotcha: Not accounting for inventory constraints

A product might be flying off the shelves, but if inventory is low, pushing hard could create stockouts and frustration.

**Why it matters:** You want to drive sales, not broken customer experiences.

### ✗ Bad
"Widget sales are strong. Push widgets harder."

### ✓ Good
"Widget sales are strong, but inventory is down to 5 units. Flag: 'Before pushing, confirm inventory. Consider promoting a similar alternative or pausing until restock.'"

---

## Gotcha: QuickBooks profile not set up before first use

New QuickBooks users often skip the business profile setup (industry, business name). When you try to pull P&L data, the connector returns `profile_info_required` error.

**Why it matters:** A dead-end error frustrates the user. Pre-flight validation prevents wasted time.

### ✗ Bad
User: "What should I post?"
Skill: [calls profit_loss_quickbooks_account] → Error: "Profile required"
User: [confused, doesn't know what to do next]

### ✓ Good
User: "What should I post?"
Skill: [calls company-info] → Industry = "Unknown"
Skill: "I need your industry to pull the right benchmarks. What industry are you in?"
User: [provides industry]
Skill: [calls quickbooks-profile-info-update] → Profile updated
Skill: [now calls profit_loss_quickbooks_account successfully]

---

## Gotcha: PayPal rate-limiting on repeated calls

If you call `list_transactions` multiple times in rapid succession (e.g., looping through date ranges), PayPal may rate-limit and return 429 errors.

**Why it matters:** Without retry logic, the skill fails mid-analysis when it should gracefully degrade.

### ✗ Bad
Call list_transactions → 429 error → Skill crashes

### ✓ Good
Call list_transactions → 429 error → Wait 30 seconds → Retry → If still blocked, offer fallback: "PayPal is temporarily rate-limited. Would you like to switch to QuickBooks/Square, or continue with partial data?"
````

</details>
