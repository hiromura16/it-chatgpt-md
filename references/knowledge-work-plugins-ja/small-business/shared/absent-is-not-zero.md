# 絶対値がゼロではない

[総合目次](../../README.md) ｜ [小規模事業の実務](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/shared/absent-is-not-zero.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/shared/absent-is-not-zero.md`

# 絶対値がゼロではない

これらのスキルは、自信の悪い答えを生成する最も一般的な方法の1つです。

実際のコネクターに対して、反対ではなく、以下の欠陥が現れます
備品、および理由は構造的です:**固定は完了します
構造および実質データは穴の完全です。**穴はよいニュースとして限り読みます
それ以外の場合は、スキルが話されます。

---

## 形状の形状

フィールドは空の、ゼロ、トランジケート、または追跡されていない状態に戻ります。 スキルは、そのように読みます
事実ではなく、データに関するビジネスについての事実。その答え
隠れる方向に清潔で自信があり、間違っている
問題 — それは必要なような何も見えないので、それは最悪の方向です
チェック。

| データの処理 | スキルが締結したこと | 何が正しいか |
|---|---|---|
| 上昇レポートは10にトップにtruncated | 受取人 合計 USD 25,907 | USD 37,055 および 91 日のみの借金が欠落していた |
| P&L 要約 省略された費用 | ゼロコスト、100%総利益率 | 下記の行の費用のUSD 984,591 |
| 未来に日付を付けられた応答タイムスタンプ | パイプラインのホットテストリード | 破損した記録、すべての最近の接触無し |
| 取引に欠如した活動日 | ディールは新鮮でパイプラインがきれいです | 誰にも触れない、 |
| IDによるラベル検索は何も返さない | 受信トレイにリードなし | ラベルの下の201件の実際のお問い合わせ |
| 異種間を追跡する在庫 | 誰も買い、決して注文しませんプロダクト | コーヒーをカタログにベストセラー |
| 4 年上の給与未処理 | 支払期限 1 | 誰も支払わなかった4つの期間 |
| 返された収益フィールド `0.0` | 会社の利益は何もない | データプロバイダは、その数値を持っていません |
| プロセッサ残高 `available: 0` | このプロセッサーでお金なし | USD 3,071 保留中, 2 日で上陸 |

ニインインスタンス、9つの異なるコネクタ、1つの間違い。

---

## ルール

**図を報告する前は、その姿がこんな感じになるのか尋ねる
業務がうまくいったり、データがあったらこんな感じになれば
壊れた。2つを別々に伝えられない場合は、その代わりに1つを選ぶと言います。**

具体的に、それが噛む頻度の順序で:

1. **制約または発祥のコールは、そのスライスを記述し、決して全体ではありません。**
   制約のないソースから合計が来る — バランスシートライン、フルカウント —
   または、部分的にラベルをつけます。本合計としてトップNの要約を提示しないでください。

2. **要約オブジェクトは、ソースではなく、便利です。** ペイロードオファーが提供される場合
   要約と計算された行、行の合計。 いくつか
   コネクターは、自分の行を矛盾させる要約を出荷します。

3. **ゼロと非公開の事実は異なるため、ほとんどの API はそれらを混同します。** A
   の収入 `0.0` , 空の日付, a `null` カウント — 盗用されるかどうかを決定します。.
   収益が全くない企業はまれです。数字がないデータプロバイダは共通です。
   ゼロが不可視の場合、未知のように読み、不明と言える。

4. **空は新鮮ではありません。** 活動日が触れず、記録が触れない
   健康ではなく最悪のケースです。 日付は静かに比較します
   空のフィールドを除外するので、ほとんどの問題のレコードはリストから削除されます
   それらを見つけるために構築された。最も古い日付の上に潜在的ランクをつけ、それを異なる名前を付けます。

5. **あとは、今日よりも破損している日付です。** レイシアンスコーリングは、最大で読みます
   最近のところ、悪いレコードがトップに浮かび上がっています。今日の全ての日付を比較します
   それをスコーリングする前に、未来のものを空のものにします。

6. **空の結果と失敗したクエリは同一です。** 前のクロスチェック
   ラベル検索がゼロを返すが、ラベルレポートがゼロを返す場合
   メッセージ、クエリはメールボックスではなく間違っています。 "結果なし" は、
   業務内容が不明確に、他者と同じスクラッチニーに値する。

7. **別のものとは言い換える1つのカウントは、丸みのあるエラーではなく、発見です。**
   二つのエンドポイントが同じことを記述し、順序によって異なる場合
   大きさ、そのうちの1つは何か他のものを測定しています。 あなたが使用したと言います
   どうしても静かにピックするのではなく、

---

## よく言う

所有者は、メカニズムを必要としません。 彼らはどの数字が信頼するのかを知る必要があります。

> *「20名様でご利用いただくと、お客様の本が米ドル37,055ドルとなりました。1アカウント、パールストリート
> ビストロは、米ドル467で91日遅れる - それは正式に古い債務である」*

表紙の真正なところ、偽りの「受取不能」はUSD 25,907ではありません。
営業品目

> ※「Shopifyの在庫レポートは、販売レポートよりも売れる数が少ない」
> そのため、ほとんどのバリアントで割ってみると、売り上げの数字が使われていました。
> スピードと在庫の数値のみを手元に。*

一つは、所有者が正確に数を信頼する方法を知っている。

何かが本物に決定できないと、その旨を言い、止まる。**名前のギャップ
便利です。 所有者が機能するので、製造されたゼロは沈黙よりも悪くない**です
つまり、これらの出力は銀行やボード、会計士に転送されます。

---

## コネクタ固有のインスタンス

コネクターに所属する細部は:

- `quickbooks-report-traps.md` — 自身の行を矛盾するオブジェクトのまとめ
- `gmail-inbox-traps.md` — ラベルのクエリ、機械騒音、認証情報

---

<details>
<summary>原文を開く</summary>

````text
# Absent is not zero

The single most common way these skills produce a confident wrong answer.

Every defect below shows up against a real connector, not against
fixtures, and the reason is structural: **fixtures are complete by
construction, and real data is full of holes.** A hole reads as good news unless
the skill is told otherwise.

---

## The shape of it

A field comes back empty, zero, truncated, or untracked. The skill reads that as
a fact about the business rather than a fact about the data. The answer that
comes out is clean, confident, and wrong in the direction that hides the
problem — which is the worst direction, because nothing looks like it needs
checking.

| What the data did | What the skill concluded | What was true |
|---|---|---|
| Aging report truncated to top 10 | Receivables total USD 25,907 | USD 37,055, and the only 91-day debt was missing |
| P&L summary omitted expenses | Zero expenses, 100% gross margin | USD 984,591 of expenses in the rows below |
| Reply timestamp dated in the future | Hottest lead in the pipeline | Corrupt record, no recent contact at all |
| Activity date absent on a deal | Deal is fresh, pipeline is clean | Never touched by anyone, ever |
| Label search by ID returned nothing | No leads in the inbox | 201 real inquiries under that label |
| Inventory tracking off for a variant | Product nobody buys, never reorder | Best-selling coffee in the catalogue |
| Four older payrolls unprocessed | One payroll due | Four periods where nobody got paid |
| Revenue field returned `0.0` | Company earns nothing | Data provider has no figure for it |
| Processor balance `available: 0` | No money at this processor | USD 3,071 pending, landing in two days |

Nine instances, nine different connectors, one mistake.

---

## The rule

**Before reporting any figure, ask what would make it look like this if the
business were fine, and what would make it look like this if the data were
broken. If you cannot tell the two apart, say so instead of picking one.**

Concretely, in order of how often it bites:

1. **A constrained or paginated call describes its own slice, never the whole.**
   Totals come from an unconstrained source — a balance-sheet line, a full count —
   or they are labelled as partial. Never present a top-N summary as a book total.

2. **A summary object is a convenience, not a source.** When a payload offers
   both a summary and the rows it was computed from, total the rows. Several
   connectors ship summaries that contradict their own rows.

3. **Zero and absent are different facts, and most APIs conflate them.** A
   revenue of `0.0`, an empty date, a `null` count — decide which is plausible.
   A company with no revenue is rare; a data provider with no figure is common.
   When zero is implausible, read it as unknown and say unknown.

4. **Empty is not fresh.** A record with no activity date has never been touched,
   which is the worst case rather than the healthiest. Date comparisons silently
   exclude empty fields, so the records in most trouble drop out of the very list
   built to find them. Rank absent above the oldest date, and name it differently.

5. **A date later than today is corrupt.** Recency scoring reads it as maximally
   recent, so bad records float to the top. Compare every date against today
   before scoring it, and treat anything in the future as empty.

6. **An empty result and a failed query look identical.** Cross-check before
   reporting nothing: if a label search returns zero but the label reports
   messages, the query is wrong, not the mailbox. "No results" is a claim about
   the business and deserves the same scrutiny as any other.

7. **One count disagreeing with another is a finding, not a rounding error.**
   When two endpoints describe the same thing and differ by an order of
   magnitude, one of them is measuring something else. Say which you used and
   why, rather than picking silently.

---

## Saying it well

The owner does not need the mechanism. They need to know which numbers to trust.

> *"Your books show USD 37,055 owed across 20 customers. One account, Pearl Street
> Bistro, is 91 days late at USD 467 — that is the only genuinely old debt."*

Not "receivables are USD 25,907," which was true of the slice and false of the
business.

> *"Shopify's inventory report shows far fewer units sold than its sales report,
> so tracking looks switched off on most variants. I used the sales figures for
> velocity and the inventory figures only for stock on hand."*

One sentence, and the owner knows exactly how much to trust the number.

When something genuinely cannot be determined, say that and stop. **A named gap
is useful. A fabricated zero is worse than silence**, because the owner acts on
it — and these outputs get forwarded to banks, boards and accountants.

---

## Connector-specific instances

The detail lives with the connector it belongs to:

- `quickbooks-report-traps.md` — summary objects contradicting their own rows
- `gmail-inbox-traps.md` — label queries, machine noise, and credentials
````

</details>
