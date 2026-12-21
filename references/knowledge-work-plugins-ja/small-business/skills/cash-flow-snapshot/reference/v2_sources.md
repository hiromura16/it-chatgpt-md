# より多くのソース

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/cash-flow-snapshot/reference/v2_sources.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/cash-flow-snapshot/reference/v2_sources.md`

# より多くのソース

同じ予測モデルに追加のデータ足。ロジックは変更されません。これは、それが見ることができるものの幅を広げます。

並列バッチですべてを引き出します。 5つのシステムにシリアルに触れる予測は、所有者が待ち合わせを停止する予報です。

---

## Ledger ソース — 接続される

Ledgers はピア ( `../../../shared/connector-neutrality.md`) です。レジャーの脚を繋いでいます。

| 出典 | 供給する |
|---|---|
| MYOB | **ARとAPの脚のみ** — 読み取り専用、銀行や現金残高なし、および報告は3つの財務年に達する |
| NetSuite | AR、AP、固定コスト、およびキャッシュバランス、報告書およびS SuiteQL による |
| QuickBooks | AR のエイジング、AP は 2 つのコールで: バランスシートの A/P ライン合計、および `qbo_accounting_get_ap_aging_detail` と `due_before` は、その葉のタイミング(期限までにバケットを閉じる)予測地平線にセットします。 AP 老化の要約ネットベンダークレジットが負になっているので、ソースではなく、未使用の詳細コールオーバーフロー (Trap 1). プラス再発コストとバランスシート |
| サインイン | 高齢者の受取人、請求書、銀行口座残高、組織記録(通貨、金融年) |
| ゾホブックス | 現金( `list_bank_accounts`)`current_balance`、活動的なアカウントをまとめたもの。 AR から `list_invoices` `status=unpaid` 請求書ごと `due_date` ( `response_option=1` 要約残高); 開いているAP `list_purchase_orders` プラス `list_expenses` `status=unbilled` ; 組織の記録を経由して `get_organization` . **法案の対象外、キャッシュフローレポートなし:** 固定費用の回収は、所有者からまたは再発費から来ており、予想される期間は、レジャーの予測ではなく、請求書による期限と購入注文予定日から構築されます。

**接続されている2つのレジャー:両方を読みます, 合計 1から.** レコードのソースであるかどうかを尋ねる, 出力で、すべての合計を取る (残高を開く, AR, AP) その1から. 他には、ユニークに保持されている詳細のためにのみ読んでください. 2つのレジャーを渡って同じ数字を決して合計しません.

**MYOBは、開口バランスを付与できない1つのレジャーです。** AR のエイジング、ペイブル、売上合計、および標準支払い条件を引き出し、銀行残高の所有者に尋ねたり、プロセッサから取ります。予測「開口バランスなし」を誰も供給できないとき、正直な結果です。

レジャーから:ARは、期限が過ぎた日付、APと期限切れの日付で老化し、固定コストを再発し、現金残高を削減します。

---

## Shopify — 流入タイミング

商取引事業では、これは多くの場合、最大の単一の流入であり、注文が行われるとき、それは到着しません。

注文、支払い、および支払いスケジュールを引き出します。 注文日付と支払い日のギャップは、重要なことです。この週に40,000ドルの取引で、2日間の支払い遅延が週単位で30日分の1の写真よりも非常に異なることがあります。

注文日ではなく、支払い日をモデル化します。注文日を使用して、常に決済遅延によって最適化された予測を行います。

**支払いは読み込めない場合があります。** ShopifyコネクタのスコープはShopify Paymentを除外するので、注文が成功したときに支払いが失敗します。 その際、所有者に支払いスケジュール(毎日、週ごとに、日中の遅延)とモデルを要求し、その時からのタイミングが所有者から来たソースラインで言う。 注文日からの遅延を推測しないでください。

---

## ランプ — 上陸していない支出

現金の予測が静かに間違っている最も一般的な理由:カードは、まだ本にコードされていないが、作られているが、カード支出。

優れたカード取引と未許可の費用を引き出します。 レジャーエントリがまだなくても、既知のアウトフローとして追加してください。

**ランプは、開口バランスの質問にも答えます。** 歴史にビジネスと財務会計のバランスをとり、経営の銀行振り分けを行なう。Rampで銀行口座を取引することで、問題からソースコードへの「今のアカウント」が変化する。これは給与の回答と給与の差です。

Rampから引き出す払い戻しは、所有者の費用ツール(Expensify)にもライブすることができます。一度それらをカウントします。

何が追加されたのか、そこから来た場所を言う:

``````text
アウトフローには、QuickBooksに当たることはありませんRampからカードでの消費量が4,180米ドルです。
それでもこの予測がなければ、USD 4kの最適化についてなる。
``````

つまり、出力の一番便利な行は、しばしば1つあります。

---

## 変更しない

- 機密バンドは、顧客の履歴決済の分散からまだ来ます
- リスクフラグは、特定の顧客、金額、および期限超過を名前付けても残っています。
- CSVパスは引き続き完全にサポートされ、同じ予測を生成します
- 決して数を発明しません。 何も返されたソースは、名前が利用できなくなった時点で報告されます

---

## レポートソース

常に予測が組み込まれたことを言う。所有者はこれらを貸し手に連れて行き、「QuickBooksに基づいており、7月27日までのShopify支払い」はそれが守備可能になります。

利用できないものもリストします。

``````text
から構築:QuickBooks(AR、AP、固定コスト)、Shopify(支払いタイミング)、Ramp
(未定のカード利用)
この実行が利用できていない: ストライプ — auth は期限切れです。 任意のストライプの収益は欠落しています
これら流入から。
``````

後半は、最初のものよりも重要である。 欠落しているものが数字を判断できるを知っている所有者。 完全に信頼しない人。

---

<details>
<summary>原文を開く</summary>

````text
# More sources

Additional data legs into the same forecast model. The logic is unchanged — these widen what it can see.

Pull everything in one parallel batch. A forecast that touches five systems serially is a forecast the owner stops waiting for.

---

## Ledger sources — whichever is connected

Ledgers are peers (`../../../shared/connector-neutrality.md`). Whichever is connected supplies the ledger legs.

| Source | What it supplies |
|---|---|
| MYOB | **AR and AP legs only** — read-only, no bank or cash balances, and reporting reaches back three financial years |
| NetSuite | AR, AP, fixed costs, and the cash balance, via reports and SuiteQL |
| QuickBooks | AR aging, AP in two calls: the balance sheet's A/P line for the total, and `qbo_accounting_get_ap_aging_detail` with `due_before` set to the forecast horizon for the timing of what leaves (rows bucketed by due date, credits kept apart); the AP aging summary nets vendor credits and goes negative, so it is never the source, and an unconstrained detail call overflows (Trap 1). Plus recurring costs and the balance sheet |
| Xero | Aged receivables, bills, bank account balances, and the organisation record (currency, financial year) |
| Zoho Books | Cash from `list_bank_accounts` (`current_balance`, summed across active accounts); AR from `list_invoices` `status=unpaid` with `due_date` per invoice (`response_option=1` for the summed balance); AP from open `list_purchase_orders` plus `list_expenses` `status=unbilled`; the organisation record via `get_organization`. **No bill object and no cash-flow report:** recurring fixed costs come from the owner or from recurring expenses, and the forecast is built from invoice due dates and purchase-order expected dates, not from a ledger projection — say so in the sources line |

**Two ledgers connected: read both, total from one.** Ask which is the source of record, say which in the output, and take every total (opening balance, AR, AP) from that one. Read the other only for detail it uniquely holds. Never sum the same figure across two ledgers.

**MYOB is the one ledger that cannot give you the opening balance.** Pull AR aging, payables, sales totals, and standard payment terms from it, then ask the owner for the bank balance or take it from a processor. Heading the forecast "no opening balance — net change only" is the honest outcome when nobody can supply one.

From the ledger: AR aging with due dates, AP with due dates, recurring fixed costs, and the cash balance.

---

## Shopify — inflow timing

For a commerce business this is often the largest single inflow, and it does not arrive when the order does.

Pull orders, payouts, and the payout schedule. The gap between order date and payout date is the thing that matters — a business with USD 40,000 in orders this week and a two-day payout delay has a very different 30-day picture than one on a weekly settlement cycle.

Model the payout dates, not the order dates. Using order dates makes a forecast that is optimistic by exactly the settlement lag, every time.

**Payouts may not be readable.** The Shopify connector's scopes exclude Shopify Payments, so payout reads fail while orders succeed. When that happens, ask the owner for their payout schedule (daily, weekly, the lag in days) and model from that, and say in the Sources line that the timing came from the owner. Never infer a settlement lag from order dates or from another store's norm.

---

## Ramp — the spend that hasn't landed

The most common reason a cash forecast is quietly wrong: card spend that has been made but not yet coded into the books.

Pull outstanding card transactions and unsubmitted expenses. Add them as a known outflow even where they have no ledger entry yet.

**Ramp also answers the opening-balance question.** It exposes business and treasury account balances with history. For an owner banking on Ramp that turns "what's in the account right now" from a question into a sourced figure — which is the difference between a payroll answer and a payroll guess.

Reimbursements pulled from Ramp may also live in the owner's expense tool (Expensify). Count them once.

Say what was added and where it came from:

```
Outflows include USD 4,180 in card spend from Ramp that hasn't hit QuickBooks
yet. Without it this forecast would be about USD 4k optimistic.
```

That sentence is often the single most useful line in the output.

---

## What doesn't change

- Confidence bands still come from each customer's historical payment variance
- Risk flags still name the specific customer, amount, and days overdue
- The CSV path is still fully supported and still produces the same forecast
- Never invent a number. A source that returned nothing is reported by name as unavailable

---

## Reporting sources

Always say what the forecast was built from. Owners take these to lenders, and "based on QuickBooks and Shopify payouts through Jul 27" is what makes it defensible.

List anything unavailable too:

```
Built from: QuickBooks (AR, AP, fixed costs), Shopify (payout timing), Ramp
(uncoded card spend).
Not available this run: Stripe — auth expired. Any Stripe revenue is missing
from these inflows.
```

The second half matters more than the first. An owner who knows what's missing can judge the number. One who doesn't will trust it completely.
````

</details>
