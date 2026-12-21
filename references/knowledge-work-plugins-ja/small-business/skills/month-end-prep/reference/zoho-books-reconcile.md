# 蔵書 — 再編文献

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/month-end-prep/reference/zoho-books-reconcile.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/month-end-prep/reference/zoho-books-reconcile.md`

# 蔵書 — 再編文献

[クイックブックス・レコシル.md](quickbooks-reconcile.md)の兄弟と
[エクセロ・レコンシル.md](xero-reconcile.md) . 同じクローズシーケンス、同じパケット。
コネクターの「ネッズ・ケア」信号が異なっているので、読み物や「ネッズ・ケア」信号は
表面は。

通話料は、 `organization_id` ; から一度それを得て下さい
`list_organizations` (または `get_organization`) , ロケールも返します
フィールド) 再使用

---

## コネクターが保持するもの、そしてそれがないもの

| ホールド | 保持しない |
|---|---|
| 請求書、見積り、販売注文、顧客の支払い | ビル、ベンダーの支払い |
| 費用、購入注文 | 銀行取引または銀行フィード |
| 残高と未分類のカウントで銀行口座と現金口座 | 学会誌 |
| コンタクト(顧客およびベンダー、1099フラグ) | 報告: P&L、キャッシュフロー、エイジング |
| 残高のあるアカウントのチャート () `list_chart_of_accounts` とりあえず `showbalance` ) | |
| 組織記録:国・通貨・年度始業 | |

パケットにこれを記述:会計士は、どの部品がどこから来たのかを知る必要があります
コネクターおよび輸出から。

---

## プルするレポート

### 利益と損失 - 輸出から

P&Lエンドポイントはありません。 **利益と損失** エクスポートを依頼してください(レポート →
利益と損失 → 輸出, ターゲット月) ステップ2が実行される前に、, でも、
コネクタが接続されています。 1行でなぜ言う: *「Zoho Booksは露出しません
コネクターを通して報告するので、私はP&Lの輸出を必要とします。 私は他のすべて
直接読むことができます。*

所有者がエクスポートできない際のスタンドイン: 請求書発行された収益から
`list_invoices` ( `date_start` / `date_end` , `response_option=3` 要約
`total` ) マイナスの記録費は、同じ範囲で `list_expenses` から。
ラベルをつけます *「記録されたマイナス、P&Lではなく」* どこでも表示されます。

### レジスタ — 3つのドキュメントリスト

| パート | ツール | 保有するもの |
|---|---|---|
| 請求書 | `list_invoices` と `date_start` / `date_end` , `per_page` まで 200 | 顧客請求書、すべてのステータス; `status` フィルター `paid` , `unpaid` , `overdue` , `draft` , `void` |
| 費用について | `list_expenses` とりあえず `date_start` / `date_end` | お金は、 `account_name` にコードされ、 `vendor_name` と `status` |
| 注文を購入 | `list_purchase_orders` 月間 | ベンダーへのコミットメントを開く |

除外 `draft` と `void` 閉じる文書. ページまで
`page_context.has_more_page` 偽物、単一ページは月ではなく

主分野:

| 項目 | 補足 |
|---|---|
| `date`, `due_date` | ドキュメントの日付 |
| `status`, `current_sub_status` | `overdue` ミッション `due_days` テキスト(「323日経」) |
| `customer_name` / `vendor_name` | カウンターパーティー |
| `total`, `balance` | 文書の合計と未払いのもの |
| `has_attachment` | 添付文書または書類 |
| `reminders_sent`, `last_reminder_sent_date` | 請求書チェイス履歴 |
| `currency_code`, `exchange_rate` | 文書ごとに、 `bcy_*` フィールドはベース通貨です |

---

## 「ネズミの注意」信号:アカウントごとの取引を整理

`list_bank_accounts` ( `filter_by=Status.Active` ) 各銀行と現金を返し
とアカウント `current_balance` , `bank_balance` , および
`uncategorized_transactions` . そのカウントは注意信号です — 銀行フィード
所有者がまだコードされていない行を行ないます。

ゾーホブックスレジャーレポートのステップ2:

``````text
銀行取引の未分類: 2口座に9件(7件、貯蓄2件)
``````

コネクターを通してライン自体はリストできません。所有者に知らせて下さい
カウントとアカウント、そして彼らは Zoho Books で分類されていること
(銀行→口座→未分類) 直前の事前手続き前の手順6
要約ブロックの「注目」行がこのカウントを運びます。

`Undeposited Funds` 銀行ではなく、このリストのキャッシュアカウントです。 大
月間残高は、顧客の支払いが受けられず、まだ受けていないことを意味します
入金 — 開いた項目として、手元に現金ではなく名前を付けます。

---

## 重複検出:スキャン文書

Xeroと同じルール — ドキュメントは2回キードされる。 ステップ4スキャン
請求書と費用は別々に:

- 同じ `customer_name` (請求書) または `vendor_name` (経費)
- 同じ `total` (ベース通貨の0.01以内)
- カレンダーの日は、それぞれ5日以内に
- 未払い、またはウィンドウ内で支払われるもの

再発費用( `recurring_expense_id`セット)と請求書(インボイス)
再発インボイス() `recurring_invoice_id` set) は通常の false の正当性です。
オーナーがなぜ見てもidを表示

---

## 受信:ドキュメントをチェックし、フォルダーをコピーします。

`has_attachment` 請求書と費用については、ファイルが添付されているかを言います。
注意のしきい値の上に、最初にそれを読んでください。

- `true` → 「ファイルへの領収書(ゾホブックス)」
- `false` → フォルダのスキャンに戻り、所有者に尋ねる

---

## プロセッサの決済:銀行フィード無し、従ってCSVのマッチは動きます

コネクターは銀行取引リストがないので、ペイアウトはそのままに見えません。
レジャーライン。 Zohoの本レジャーのためのステップ3は、CSVマッチに直接行きます
[ペイパル・セトルメント.md](paypal-settlements.md) : プロセッサの決済
報告する **銀行口座** 所有者のアップロード。 依頼する
P&L のエクスポートと同じ呼吸のステートメント。

コネクタがこの足のために供給する2つのこと:

- `list_customer_payments` 月間 — 対比で記録された支払い
  請求書、 `payment_mode` と `reference_number` . プロセッサーの支払い
  顧客決済ショーとして記録されたこと。
- 請求書は持ち運びます `payment_options.payment_gateways` — ゲートウェイ (ストライプ)
  PayPal) 請求書が承認されるまで設定されました。 つまり、どのプロセッサーの
  期待するべき姿を解明

---

## 年、通貨、金融年

`get_organization` は、 `country_code` , `currency_code` , , ,
`fiscal_year_start_month` ゼロベース月インデックス( `0` = 1月)
年末は、インデックスの前の月の最終日です。それらを読んでください
業務コンテキストがそれらを運ぶことができない場合は、閉じ始めて、それらを使用する
あらゆる量、しきい値、およびステップ9が提供するかどうかについて `/tax-prep`。
ルールは`../../../shared/currency-and-locale.md`です。

---

## 恵みある劣化 — Zoho Books は接続していません

蔵書の応募作品がない場合のみ、このパスを服用してください。
`small-business:zoho-books` オーナーのライブゾホブックの横に繋がる
オーナーのエントリーを代わりに呼びます( `../../../shared/connector-neutrality.md` , "One"
コネクター、2つの登録。

**3つの輸出** 申し立て: **利益と損失** 報告, **アカウント
取引の取引 **報告(口座、月)、および報告** 銀行口座**
銀行画面から分類されていないカウントが来ます。 4番目の番号としてそれを尋ねます
アイテムや、それが利用できなかったパケットで言う。

---

## 調整と制限

`per_page` は、請求書に200個まで行きます。デフォルトは10です。設定し、ページをオンにします
`has_more_page` . サムはより安いです `response_option=3` (count and
文書の一覧からのみ)

---

<details>
<summary>原文を開く</summary>

````text
# Zoho Books — Reconciliation Reference

Sibling of [quickbooks-reconcile.md](quickbooks-reconcile.md) and
[xero-reconcile.md](xero-reconcile.md). Same close sequence, same packet;
the reads and the "needs attention" signal differ because the connector's
surface does.

Every call takes `organization_id`; get it once from
`list_organizations` (or `get_organization`, which also returns the locale
fields) and reuse it.

---

## What the connector holds, and what it does not

| Holds | Does not hold |
|---|---|
| Invoices, estimates, sales orders, customer payments | Bills, vendor payments |
| Expenses, purchase orders | Bank transactions or a bank feed |
| Bank and cash accounts with balances and an uncategorised count | Journals |
| Contacts (customers and vendors, with a 1099 flag) | Any report: P&L, cash flow, aging |
| Chart of accounts with balances (`list_chart_of_accounts` with `showbalance`) | |
| Organisation record: country, currency, fiscal year start | |

State this in the packet: an accountant needs to know which parts came from
the connector and which from an export.

---

## Reports to pull

### Profit & Loss — from an export

There is no P&L endpoint. Ask for the **Profit and Loss** export (Reports →
Profit and Loss → Export, target month) before Step 2 runs, even when the
connector is connected. Say why in one line: *"Zoho Books doesn't expose
reports through the connector, so I need the P&L export; everything else I
can read directly."*

A stand-in when the owner cannot export: invoiced revenue from
`list_invoices` (`date_start`/`date_end`, `response_option=3` for the summed
`total`) minus recorded expenses from `list_expenses` for the same range.
Label it *"invoiced minus recorded, not a P&L"* everywhere it appears.

### The register — three document lists

| Part | Tool | What it holds |
|---|---|---|
| Invoices | `list_invoices` with `date_start` / `date_end`, `per_page` up to 200 | Customer invoices, all statuses; `status` filter for `paid`, `unpaid`, `overdue`, `draft`, `void` |
| Expenses | `list_expenses` with `date_start` / `date_end` | Money spent, coded to an `account_name`, with `vendor_name` and `status` |
| Purchase orders | `list_purchase_orders` for the month | Open commitments to vendors |

Exclude `draft` and `void` documents from the close. Page until
`page_context.has_more_page` is false; a single page is not the month.

Key fields:

| Field | Notes |
|---|---|
| `date`, `due_date` | Document dates |
| `status`, `current_sub_status` | `overdue` carries `due_days` as text ("Overdue by 323 days") |
| `customer_name` / `vendor_name` | Counterparty |
| `total`, `balance` | Document total and what is still unpaid |
| `has_attachment` | Receipt or document attached |
| `reminders_sent`, `last_reminder_sent_date` | Invoice chase history |
| `currency_code`, `exchange_rate` | Per document; `bcy_*` fields are base currency |

---

## The "needs attention" signal: uncategorised transactions per account

`list_bank_accounts` (`filter_by=Status.Active`) returns each bank and cash
account with `current_balance`, `bank_balance`, and
`uncategorized_transactions`. That count is the attention signal — bank-feed
lines the owner has not yet coded.

Step 2 for a Zoho Books ledger reports:

```
Uncategorised bank transactions:   9 across 2 accounts (Operating 7, Savings 2)
```

The lines themselves cannot be listed through the connector. Tell the owner
the count and the account, and that they are categorised in Zoho Books
(Banking → account → Uncategorized) before the close advances. The Step 6
summary block's "Needs attention" row carries this count.

`Undeposited Funds` is a cash account in this list, not a bank. A large
balance there at month end means customer payments received and not yet
deposited — name it as an open item, not as cash on hand.

---

## Duplicate detection: scan documents

Same rule as Xero — a document keyed twice is two documents. Step 4 scans
invoices and expenses separately:

- Same `customer_name` (invoices) or `vendor_name` (expenses)
- Same `total` (within 0.01 in the base currency)
- Dated within 5 calendar days of each other
- Both unpaid, or one paid inside the window

Recurring expenses (`recurring_expense_id` set) and invoices created from a
recurring invoice (`recurring_invoice_id` set) are the usual false positive;
show the id so the owner sees why.

---

## Receipts: check the document, then the folder

`has_attachment` on invoices and expenses says whether a file is attached.
Above the attention threshold, read it first:

- `true` → "receipt on file (Zoho Books)"
- `false` → fall back to the folder scan, then to asking the owner

---

## Processor settlements: no bank feed, so the CSV match runs

The connector has no bank-transaction list, so a payout cannot be found as a
ledger line. Step 3 for a Zoho Books ledger goes straight to the CSV match in
[paypal-settlements.md](paypal-settlements.md): the processor's settlement
report against the **bank statement** the owner uploads. Ask for the
statement in the same breath as the P&L export.

Two things the connector does supply for this leg:

- `list_customer_payments` for the month — payments recorded against
  invoices, with `payment_mode` and `reference_number`. A processor payout
  that was recorded as a customer payment shows here.
- Invoices carry `payment_options.payment_gateways` — which gateways (Stripe,
  PayPal) the invoice was set up to accept. That tells you which processor's
  settlement to expect for it.

---

## Country, currency, and financial year

`get_organization` returns `country_code`, `currency_code`, and
`fiscal_year_start_month` as a zero-based month index (`0` = January, so the
year end is the last day of the month before the index). Read them at the
start of the close if the business context does not carry them, and use them
for every amount, the thresholds, and whether Step 9 offers `/tax-prep`. The
rule is `../../../shared/currency-and-locale.md`.

---

## Graceful degradation — Zoho Books not connected

Take this path only when no Zoho Books entry works. An unauthorized
`small-business:zoho-books` beside the owner's own live Zoho Books is connected —
call the owner's entry instead (`../../../shared/connector-neutrality.md`, "One
connector, two registrations").

Ask for **three exports**: the **Profit and Loss** report, the **Account
Transactions** report (all accounts, the month), and the **bank statement**.
The uncategorised count comes from the Banking screen; ask for it as a fourth
item or say in the packet that it was not available.

---

## Pagination and limits

`per_page` goes to 200 on invoices; the default is 10. Set it, and page on
`has_more_page`. Sums come cheaper from `response_option=3` (count and
totals only) than from listing every document.
````

</details>
