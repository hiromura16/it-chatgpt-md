# QuickBooks レポートトラップ

[総合目次](../../README.md) ｜ [小規模事業の実務](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/shared/quickbooks-report-traps.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/shared/quickbooks-report-traps.md`

# QuickBooks レポートトラップ

**コネクタ固有の。** このファイルは、一つのコネクターの実際の動作を文書化します。
クイックブックの好みや反対ではなく、それが付随リストです
( `connector-neutrality.md`) MYOB、NetSuite、Xero の場合
同じ読み込み規律
ほとんどは確かに当てはまりますが、ここで検証されていないものはそれらに対して検証されています。

クイックブックスツールは、自信を持って間違った番号を渡します。
あらゆるスキルを呼び出す
QuickBooksツール — レポート、エイジング、ペイロール — は、すべての規則をここに適用する必要があります。

テーマ:QuickBooksツールの便利な回答 — `summary`オブジェクト、
読みやすさのフラグ — 行がそうでなければ言うと信頼できません。 合計
自分自身を漕ぎ、返された行の呼び出しを信じてください。**

---

## ゴミ箱1 — 制約されたコールは、書籍全体として独自のサブセットを報告します

老化レポートは制約を受けなければならないか、出力限界をオーバーフローする必要があります。 しかし、
`summary` 制約された呼び出しのブロックは、*のみが来た行だけを計算します
back** は部分的にラベルを付けるものではありません。

同じレジャーで測定された日:

| コールセンター | `summary.totalReceivables` | 顧客サービス | 91+のバケツ |
|---|---|---|---|
| `top_n = 10` | 米ドル 25,907.38 | 10 | 米ドル 0 |
| なし `top_n` | 米ドル 37,054.65 | 20 | 米ドル 467.00 |

トップ10コールは30%で受取可能な状態を呼び出し、91日バケットを次のように報告します。
空。本書の真剣な負債は、顧客はそのスキルが存在します
表面 — 静かに消えます。応答の何も、それが切り離されたと言います。

**ルール。** 禁忌のコールは「誰が最大の犯罪者である」と答える
「合計とは何か」 ランクリストと真の合計の両方をスキルが必要とするとき、
呼び出しは2つをとります。

1. 名称とランキングの制約を受けた呼び出し。
2. 全体に対する別々の呼び出し — バランスシート A/R または A/P 線、つまり
   いつも本全体と小ぶり。

決して引用しません `summary.totalReceivables` または `summary.totalPayables` から
制約された呼び出し。制約されたコールのみが利用可能な場合、図をラベル付けます
出力中の「トップNのみ」と、大声で言う。

## ゴミ箱2 — P&Lの要約はゼロとして経費を報告

利益と損失の応答は、そのとの不一致をトップレベルの要約を運びます
行。例えば:

- 列: `Expenses` 合計 `USD 984,590.63`
- 概要: `totalExpenses: 0` , `summaryBreakdown.expenses: 0`
- 要約: `grossProfit` 総所得に等しい `grossProfitMargin: 100`

`netIncome`は正しいので、実際の費用の数値から計算されるためです。
スキルが読み込まれないとエラーは見えない`totalExpenses`、`grossProfit`、または
`grossProfitMargin` 直接 — およびビジネスを報告するスキル
コストと完璧なマージンなし。

**ルール。** 収入、費用、COGSを通報行から取得する
`monthlyBreakdown` , も正しい. トリート `totalExpenses` , `grossProfit`
と `grossProfitMargin` は、未設定のまとめです。 `netIncome` のみ
`totalIncome` 要約から読み込むことができます。

**証拠金を発行する前に、Sanityチェック:** 正確に総数のマージン
100%、または実質の収入に対するゼロ経費を示すビジネスは、この罠を意味します
火をつけた。それを報告するのではなく、行から応答する。

## トラップ3 - 顧客による販売倍数の両親

セールスバイカスタムサマリーは、任意の顧客のための2列を返します
サブ顧客下:親のサマリー行と別々合計
同じ図を運ぶ行。レポートのトップカスタムリストには、両方が含まれています。

きちんと読むと、顧客はランキングで2回およびあらゆる濃度に現れます
から得られる数字は、過度に過ぎ去り、集中が最も重要である。
ボードに報告

**ルール。**メタデータ型が前から合計でマークする行をドロップ
順位、合計、または計算の集中。親の要約行を保ち、それは実質です
1。 セールスバイ- **取扱商品** は影響を受けません。それは親子構造を持たないからです。

---

## ゴミ 4 — お客様が求めた日付を無視する製品による販売

`qbo_accounting_get_sales_by_product_summary` 受付 `startDate` と `endDate`
そしてそれらを捨てます。それは常に年をから日付に戻り、それはそう静かに言う:
ペイロードは運びます `"period": "This Year"` リクエストを要求する間
四半期。

同じ呼出し、2 つの異なる範囲:

| 要求範囲 | 返品について |
|---|---|
| 2026-04-01 → 2026-06-30 | USD 36,587.65, 22 単位, `period: "This Year"` |
| 2026-01-01 → 2026-01-31 | USD 36,587.65, 22 単位, `period: "This Year"` |

センチメートルにイデジティカル。パラメータは何もしません。

これは、ビルドされたすべての比較を破壊するので、これは誤った合計よりも悪いです
です。この四半期と最終四半期を尋ね、同じ番号を2回取得しますので、
**すべての製品の成長率は正確にゼロに計算します** トレンドは、次のように読みます
実際に何が起こったのかを平らに。 「トップとボトムのパフォーマー」
四半期」セクションは、年ごとにサイレントに日付リストです。

**ルール。** 期間を覆うと、この報告は絶対に提示しません。 `period` オフ
実際に戻ってきたものをとった数字をペイロードしてラベルを付けます。 スキル
窓の商品収益を本物に必要と —四半期レビュー、注文
サイクル, 価格チェック — ソースからそれを得る 名誉の日付 (請求書
リスト、または Shopify のオンライン スライスのセールス データセット) と使用していたもの
期間経過した製品の成長をこのコールから報告しないでください。

---

## ゴミ 5 — 商品詳細は収益のほんの一部をカバー

同じコールは1つの製品、卸売コーヒー、USD 36,587.65で返します。 P&Lは、
同じ四半期報告書のUSD 971,794.04の収入。 **製品レポートは3.8%をカバーしています
のビジネス。**残りは、製品の詳細なしで予約された収益です - 預金,
雑誌のエントリー、カフェでの撮影 — あらゆる製品レベルのビューに見えない

ペイロードに何も言う。 `% of Sales` 読みます `100.0%` 、それは意味するので
会社の100%ではなく、返された行の100%。

**ルール。** 製品の故障、合計、比較を理由から
同じ期間の所得に対して。 故障が材料的に少ない場合
P&L よりも、最初の結論の前にカバーをシェアすると言う:

> ※「製品レベルの詳細は、米ドル36,588の四半期のUSD 971,794をカバー — 約4%。
> これらは、ビジネスだけでなく、卸売ラインを記述する。*

証拠金分析、価格の推奨、またはボードファサーシング「トップ製品」
売上高の4%に構築されたセクションでは、会社全体が説明している
同じエラーは、100%の総数マージンとして、別のドアによって到着します。

---

## 罠6 — AP 老化の要約ネットベンダーがバケットにクレジット

`qbo_accounting_get_ap_aging_summary` ベンダーのクレジットを差し引く(クレジット)
メモ、過払い、リターン) の代わりに、老化する Bucket の内部
それぞれ。大きなクレジットを持つベンダーは、全体のバケットの負をドラッグします。
そして、レポートのオーバーデュー合計はそれで行きます。例えば、オーバーデュー合計
**米ドル -10,976.21** . 当日の詳細は、同日を呼び出します
( `qbo_accounting_get_ap_aging_detail` ) は、すべてのオープン・ビルとクレジットを以下のようにリストします。
右サインで行を移動します。

**ルール。** 要約は、何もソースではなく、
ランキング: ベンダーの合計は既にネット化されているため、USD 2.4M のベンダー
オーバーデューとUSD 1.5Mクレジットは、USD 911kでランク付けします。 何よりも優れている、何
今週、ベンダーが何を借りているのか、そして誰が最も借りたのか、
詳細なレポートと行の合計:期限までに請求、クレジットが保存される
クレジットとして別々に報告。それを禁じる(Trap 1): `due_before` a
ウィンドウ, `vendor_name` ベンダー1名の場合、全本合計は残高
シートのA/Pライン。 要約でどこでも負の数字は、このトラップを意味します
火をつけた; ベンダーは負の過剰デュースを報告するのではなく、クレジットを保持していると言う
お金.

有料ツインのツイン `ap-processor` 's "ベンダーの合計は純数字です"
任意の老化源に同じ読書を適用するルール。

---

## ゴミ 7 — 従業員リストを反論する給与の信頼性

`qbo_payroll_get_company_payroll_readiness` と `qbo_payroll_get_employees`
異なる場所から答えられ、彼らは同意しない。 1
会社の、同じ分:

| コールセンター | 回答: |
|---|---|
| `qbo_payroll_get_employees` | `total_count: 50` |
| `qbo_payroll_get_company_payroll_readiness` | `has_employees: false`, `run_payroll_ready: false` |

これは薄いデータではなく、従業員が戻ってきたら、それは準備です
ツールは、その兄弟のdisprovesを報告します。 それは異なる失敗です
単に何も返すペイロールソース,
`payroll-prep` は2つの異なる処理を行います。

**ルール。** 呼び出しを両方読みます。 従業員リストからロスターを取り、以来
返された行の呼び出しです。 読みやすさをしながら実行する
準備が整っていない、リストが言うものは何でも。 どちらの回答を1行の所有者に言っても
そのため、矛盾は記録上にあり、コネクターをかなり引き上げます
周りの作業よりも。

---

## 知っておく価値も

**コストがかかる場合でもCOGSは空になる場合があります。** 運用コスト
費用の口座が届かない `totalCogs` なので、総利益率は100%読み込まれる
業務内容に、コストがかかっています。`totalCogs`が0の場合、費用はかかりません。
書籍は、100%の証拠金を報告するよりもコストのかかる分割はありません。

**コネクターは購入書を書いておくことができません。** QuickBooksの書き込み面は
営業面のみ:請求書、見積り、顧客、製品、支払いリンク、
請求書、給与を再発する。 作成方法、作成ベンダーはありません
作成費用のツール。 スキルは、請求書を入力するために提供しなくてはなりません。ベンダーを作成してください。
またはQuickBooksで費用を記録する - それはそれらを読み、仕事の段階だけをすることができます
他の場所。

---

<details>
<summary>原文を開く</summary>

````text
# QuickBooks report traps

**Connector-specific.** This file documents real behaviour of one connector;
it is a gotcha list, not a preference for or against QuickBooks
(`connector-neutrality.md`). For MYOB, NetSuite, and Xero
the same read-the-rows discipline
almost certainly applies, but nothing here has been verified against them.

Seven ways a QuickBooks tool will hand you a confident, wrong number.
Every skill that calls
any QuickBooks tool — reports, aging, payroll — must apply every rule here.

The theme: **a QuickBooks tool's convenience answer — a `summary` object, a
readiness flag — is not trustworthy when the rows say otherwise. Total the
rows yourself, and believe the call that returned rows.**

---

## Trap 1 — a constrained call reports its own subset as the whole book

Aging reports must be constrained or they overflow the output limit. But the
`summary` block on a constrained call is computed over **only the rows that came
back**, and it is not labelled as partial.

Measured on the same ledger, same day:

| Call | `summary.totalReceivables` | Customers | 91+ bucket |
|---|---|---|---|
| `top_n = 10` | USD 25,907.38 | 10 | USD 0 |
| no `top_n` | USD 37,054.65 | 20 | USD 467.00 |

The top-10 call understates receivables by 30% and reports the 91-day bucket as
empty. The one genuinely bad debt on the book — the customer the skill exists to
surface — disappears silently. Nothing in the response says it was truncated.

**The rule.** A constrained call answers "who are the biggest offenders," never
"what is the total." When a skill needs both a ranked list and a true total, it
takes two calls:

1. A constrained call for the names and the ranking.
2. A separate call for the total — the balance-sheet A/R or A/P line, which is
   always the whole book and always small.

Never quote `summary.totalReceivables` or `summary.totalPayables` from a
constrained call. If only the constrained call is available, label the figure
"top N only" in the output and say so out loud.

## Trap 2 — the P&L summary reports expenses as zero

The profit-and-loss response carries a top-level summary that disagrees with its
own rows. For example:

- Rows: `Expenses` total `USD 984,590.63`
- Summary: `totalExpenses: 0`, `summaryBreakdown.expenses: 0`
- Summary: `grossProfit` equal to total income, `grossProfitMargin: 100`

`netIncome` is correct, because it is computed from the real expense figure. So
the error is invisible unless a skill reads `totalExpenses`, `grossProfit`, or
`grossProfitMargin` directly — and any skill that does will report a business
with no costs and a perfect margin.

**The rule.** Take income, expenses and COGS from the report rows, or from
`monthlyBreakdown`, which is also correct. Treat `totalExpenses`, `grossProfit`
and `grossProfitMargin` on the summary as unset. Only `netIncome` and
`totalIncome` may be read from the summary.

**Sanity check before publishing any margin figure:** a gross margin of exactly
100%, or a business showing zero expenses against real revenue, means this trap
fired. Recompute from the rows rather than reporting it.

## Trap 3 — sales by customer double-counts parents

The sales-by-customer summary returns two rows for any customer with
sub-customers underneath it: a summary row for the parent, and a separate total
row carrying the same figure. The report's own top-customer list contains both.

Read naively, a customer appears twice in the ranking and every concentration
figure derived from it is overstated. This matters most where concentration is
reported to a board.

**The rule.** Drop rows whose metadata type marks them as a total before you
rank, sum, or compute concentration. Keep the parent summary row; it is the real
one. Sales-by-**product** is unaffected — it has no parent/child structure.

---

## Trap 4 — sales by product ignores the dates you asked for

`qbo_accounting_get_sales_by_product_summary` accepts `startDate` and `endDate`
and then discards them. It always returns year-to-date, and it says so quietly:
the payload carries `"period": "This Year"` while the request asked for a
quarter.

Same call, two different ranges:

| Requested range | Returned |
|---|---|
| 2026-04-01 → 2026-06-30 | USD 36,587.65, 22 units, `period: "This Year"` |
| 2026-01-01 → 2026-01-31 | USD 36,587.65, 22 units, `period: "This Year"` |

Identical to the cent. The parameters do nothing.

This is worse than a wrong total, because it destroys every comparison built on
it. Ask for this quarter and last quarter and you get the same number twice, so
**every product's growth rate computes to exactly zero** and the trend reads as
flat no matter what actually happened. A "top and bottom performers this
quarter" section is silently a year-to-date list.

**The rule.** Never present this report as covering a period. Read `period` off
the payload and label the figures with what actually came back. When a skill
genuinely needs product revenue for a window — a quarterly review, a reorder
cycle, a price check — get it from a source that honours dates (the invoice
list, or Shopify's sales dataset for the online slice) and say which was used.
Never report period-over-period product growth from this call.

---

## Trap 5 — product detail covers a fraction of revenue

The same call returns one product, Wholesale Coffee, at USD 36,587.65. The P&L for
the same quarter reports USD 971,794.04 of income. **The product report covers 3.8%
of the business.** The rest is revenue booked without product detail — deposits,
journal entries, café takings — and it is invisible to every product-level view.

Nothing in the payload says so. `% of Sales` reads `100.0%`, because it means
100% of the rows returned, not 100% of the company.

**The rule.** Before reasoning from any product breakdown, total it and compare
against income for the same period. When the breakdown covers materially less
than the P&L, say what share it covers before the first conclusion:

> *"Product-level detail covers USD 36,588 of the quarter's USD 971,794 — about 4%.
> These rankings describe the wholesale line only, not the business."*

A margin analysis, a price recommendation, or a board-facing "top products"
section built on 4% of revenue while implying it describes the whole company is
the same error as a 100% gross margin, arriving by a different door.

---

## Trap 6 — the AP aging summary nets vendor credits into the buckets

`qbo_accounting_get_ap_aging_summary` subtracts a vendor's credits (credit
memos, overpayments, returns) inside the aging buckets instead of showing
them separately. A vendor with a large credit drags a whole bucket negative,
and the report's overdue total goes with it. For example, an overdue total of
**USD -10,976.21**. The detail call for the same day
(`qbo_accounting_get_ap_aging_detail`) lists every open bill and credit as
its own row with the right sign.

**The rule.** The summary is not a source for anything, including a
ranking: its per-vendor totals are already netted, so a vendor with USD 2.4M
overdue and a USD 1.5M credit ranks at USD 911k. For what is overdue, what is
due this week, what a vendor is owed, and who is owed the most, read the
detail report and total the rows yourself: bills by due date, credits kept
apart and reported as credits. Constrain it (Trap 1): `due_before` for a
window, `vendor_name` for one vendor; the whole-book total is the balance
sheet's A/P line. A negative figure anywhere in a summary means this trap
fired; say the vendor holds a credit rather than reporting negative overdue
money.

This is the payables twin of `ap-processor`'s "a vendor total is a net figure"
rule, which applies the same reading to any aging source.

---

## Trap 7 — payroll readiness contradicts the employee list

`qbo_payroll_get_company_payroll_readiness` and `qbo_payroll_get_employees`
are answered from different places, and they disagree. On one
company, same minute:

| Call | Answer |
|---|---|
| `qbo_payroll_get_employees` | `total_count: 50` |
| `qbo_payroll_get_company_payroll_readiness` | `has_employees: false`, `run_payroll_ready: false` |

This is not thin data — fifty employees came back — it is the readiness
tool reporting a state its sibling disproves. It is a different failure from
a payroll source that simply returns nothing,
and `payroll-prep` treats the two differently.

**The rule.** Read both calls. Take the roster from the employee list, since
it is the call that returned rows. Never stage a run while readiness says
not ready, whatever the list says. Say both answers to the owner in one line
so the contradiction is on record, and raise it with the connector rather
than working around it.

---

## Also worth knowing

**COGS may be empty even when costs exist.** Costs booked to an operating
expense account never reach `totalCogs`, so gross margin reads 100% while the
business plainly has costs. When `totalCogs` is 0 and expenses are not, say the
books have no cost-of-goods split rather than reporting a 100% margin.

**The connector cannot write purchases.** QuickBooks' write surface is
sales-side only: invoices, estimates, customers, products, payment links,
recurring invoices, payroll. There is no create-bill, create-vendor or
create-expense tool. A skill must never offer to enter a bill, create a vendor,
or record an expense in QuickBooks — it can only read them and stage the work
elsewhere.
````

</details>
