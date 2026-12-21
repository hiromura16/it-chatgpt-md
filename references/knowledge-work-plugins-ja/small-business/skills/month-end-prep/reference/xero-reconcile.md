# Xero — 再構成リファレンス

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/month-end-prep/reference/xero-reconcile.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/month-end-prep/reference/xero-reconcile.md`

# Xero — 再構成リファレンス

兄弟の [クイックブックス・レコシル.md](quickbooks-reconcile.md) . 同じ閉じる
順序、同じパケット;読み物および「針の注意」信号は異なります
Xeroのデータモデルがないので。

※Xeroコネクタの公開表面から下記のツール名が届きます。
接続されたサーバーに対して、最初のライブを閉じる前に各サーバーに確認します。**

---

## プルするレポート

### 利益と損失

`get_profit_and_loss` 対象月、初日～最終日。
所有者が現金を実行しない限り。QuickBooksパスと同じダウンストリームフィールド:
総収益、総利益、純利益、総運用費。

### レジスタ — Xero で「全ての行項目」の意味

Xero は、毎月のトランザクション登録を一括して取得できません。
クローズは3つの事で、別々に引き分けられます。

| パート | ツール | 保有するもの |
|---|---|---|
| ビルズ | `get_bills` と `include_line_items=true` | 製造者の請求書、支払済および未払い |
| 請求書 | `get_invoices` と `include_line_items=true` | 顧客請求書、支払済および未払い |
| 銀行のキュー | `get_bank_account_transactions` | 銀行フィードライン、調整および解約 |

`get_bank_account_transactions` 月間登録は、その月間登録ではありません。
独自の説明は、その方法を扱うしないことを言います。 ビルとインボイスは、
コードされた詳細; 銀行のキューは、何を持っているかを運ぶし、一致していない。

**パケット内のスコープを記述します。** 「再調整」行が読み込まれる:*"Xero
(レガー:請求書、請求書、銀行取引)*
パケットを読み取り、レジスタが組み立てられたことを知らなければならない
文書と銀行線、輸出されていない1つのレポート。

主分野:

| 項目 | 補足 |
|---|---|
| `date` | 書類または銀行の日付 |
| `status` | `AUTHORISED` (承認、未払い), `PAID` , `DRAFT` , `VOIDED` . ラフトは、クローズから除外されます |
| `contact.name` | サプライヤーまたは顧客 |
| `total` | 書類合計;マッチング時に銀行線の金額を比較 |
| `account_code` | 各ライン項目のGLアカウント |
| `line_item_cardinality` | ドキュメント上の行数。 1 を超えると分割 |
| `has_attachments` | プレゼントはいつしか `include_line_items=true` |
| `is_reconciled`(銀行線) | 銀行フィードの行が文書に一致しているかどうか |

---

## 「ネズミの注意」信号:無合意の銀行線、非分類

Xeroは銀行線が調整されるとき、口座コードを必要とします。
QuickBooksのカテゴリ(「無分類費」、 "Ask My Accountant")は、
arise. 等しい信号は **銀行線は月間も解禁されない** です:
移動したが、請求、請求書、または支出/受取に一致していないお金
トランザクション。

Xeroのレジャーレポートのステップ2:

``````text
銀行ラインの解約: 14 行、AUD 6,240 を 2 つのアカウントで
``````

オーナーがXeroで解読をする前に、閉じる前にリストします。
ステップ6 概要ブロックの「注目」行は、このカウントを運びます。

未確認の行をエラーとして提示しないでください。まだ動作していません、
所有者は理由(まだ分割されていない支払い、サプライヤーの請求書を持っていない
とはいえ、入力します。名前をつけて、それをカウントし、それらを決定させます。

---

## 重複検出: スキャン文書、銀行線ではなく

Xeroに2回入る請求書は2つに座っています。 `AUTHORISED` 文書と生成
**銀行が支払われるまで行いません** . 銀行側の重複スキャンはできない
参照してください。 Xero Ledgerの場合、ステップ4は請求書と請求書をスキャンします。

ペアを4つすべてを保持したときに疑わしい重複としてフラグを立てます。

- 同じ `contact.name`
- 同じ `total` (ビジネス通貨の0.01以内)
- カレンダーの日は、それぞれ5日以内に
- 未払い( `AUTHORISED`)、または1つの未払いおよび1つはウィンドウ内で支払われます

QuickBooks パスが実行されていると、オーナーに即座にペアリングします。再発
同じ製造者からの週単位の手形は正常な偽陽性です。

**分割は 1 つの文書です。** 複数の行の項目を持つ請求書は1つの文書です
とりあえず `line_item_cardinality` 上記1. QuickBooks規則「グループによるグループ `TxnID`
比較する前に「ここには、決して行かない」にマップします。 2行目
重複したペアは、一度に1つの請求書が決してありません。

---

## 受信: ドキュメントを最初にチェックし、フォルダー

Xeroは、請求書や請求書に添付ファイルを保存します。 領収書をスキャンする前に
フォルダ(ステップ 5)、読みます `has_attachments` 上記の各経費文書に
注意しきい値。 `include_line_items=true`がいつしか返される
`get_bills` と `get_invoices` に渡される; そのパラメータなしでフィールドは
不在で、すべての文書はレシートレスに見えます。

- `has_attachments = true` → 「ファイル(Xero)へのレシート」
- `false` → フォルダのスキャンに戻り、所有者に尋ねる

銀行からの直接送金から送金された支払いは、その後ろに請求しないようにします(a)
送金手数料は添付する文書はありません。 そのようなものを扱います
添付ファイルなしでQuickBooksの費用。

---

## プロセッサの決済:ペイアウトは既にレジャーラインです

お客様が一般的に、スクエア、ストライプ、ペイパルの支払いを通し、
銀行供給。ペイアウトは従って既に銀行ラインとして導かれた者で、
再調整質問は、その行が一致しているかどうかです。
レジャーラインが存在するかどうか。

Xeroのledgerのためのステップ3:

1. 銀行取引が未確認のなか、ペイリーまたは
   参照名 プロセッサー(スクエア、ストライプ、ペイパル、Shopify支払い)。
2. アクションアイテムとしてプロセッサごとにリスト: *「ストライプ: 4 ペイアウト,
   未承諾の3,180ドル*
3. プロセッサの決済レポートに、再調整されたプロセッサーラインを一致させます
   正式にネットを送ろう。料金確認のため、CSVパスを決済
   銀行フィードや所有者が手数料チェックを望んでいるとき、プロセッサのため。

銀行線無しでプロセッサーペイアウト(フィードが設定されていない、またはマニュアル)
銀行) CSV マッチに戻り、
[ペイパル・セトルメント.md](paypal-settlements.md).

---

## 年、通貨、金融年

`get_organisation_info` 組織の通貨と国を返し、
`get_organisation_financial_year` 年末を返し、一度に読んでください。
既に事業内容が持ち込まれていない場合は、クローズの開始
以下に使用します。

- パケット内のすべての量( `AUD 12,400` , 決して `$` )
- ベース通貨にある0.50 / 0.01 / 25のしきい値、
- ステップ9が提供されているかどうか `/tax-prep` 全て(米国のみ)

ルールは`../../../shared/currency-and-locale.md`です。

---

## グレースフルな劣化 — Xero が接続されていないか、承認されていない

Xeroエントリーが動作しないときにのみこのパスを服用してください。 許可されていない `small-business:xero`
オーナーのライブ Xero の横にあると、所有者のエントリを呼び出します。
( `../../../shared/connector-neutrality.md` ,「1つのコネクター,2つの登録」)

申し込む **2つの輸出** から Xero: **利益と損失** 報告
月、および **口座取引** 選択したすべてのアカウントでレポート
同じ期間。 1つは他のものを含んでいません。 アカウント取引
レポートはレジスタです。未確認の行が表示されないので、
銀行の調整画面から解明されていないカウントのための所有者は、
3番目の項目は、利用可能なパケットで言うか、または使用できませんでした。

---

## 調整と制限

各読み取りはページを返します。銀行口座1回の呼び出しで月をリクエストし、
ドキュメントタイプごとに1つ、応答まではこれ以上ないと言えるページです。
まずは、登録完了画面に電話をかけないでください。

---

<details>
<summary>原文を開く</summary>

````text
# Xero — Reconciliation Reference

Sibling of [quickbooks-reconcile.md](quickbooks-reconcile.md). Same close
sequence, same packet; the reads and the "needs attention" signal differ
because Xero's data model does.

**Tool names below come from the Xero connector's published surface.
Confirm each against the connected server before the first live close.**

---

## Reports to pull

### Profit & Loss

`get_profit_and_loss` for the target month, first to last day. Accrual basis
unless the owner runs cash. Same downstream fields as the QuickBooks path:
total revenue, gross profit, net income, total operating expenses.

### The register — what "every line item" means in Xero

Xero has no single monthly transaction-register read. The register for the
close is three things, pulled separately:

| Part | Tool | What it holds |
|---|---|---|
| Bills | `get_bills` with `include_line_items=true` | Supplier invoices, paid and unpaid |
| Invoices | `get_invoices` with `include_line_items=true` | Customer invoices, paid and unpaid |
| Bank queue | `get_bank_account_transactions` | Bank-feed lines, reconciled and unreconciled |

`get_bank_account_transactions` is not the monthly register on its own; its
own description says not to treat it that way. Bills and invoices carry the
coded detail; the bank queue carries what has and has not been matched.

**State the scope in the packet.** The "Reconciled" line reads: *"Xero
(ledger: bills, invoices, and bank transactions for the month)."* An
accountant reading the packet needs to know the register was assembled from
documents plus bank lines, not exported as one report.

Key fields:

| Field | Notes |
|---|---|
| `date` | Document or bank line date |
| `status` | `AUTHORISED` (approved, unpaid), `PAID`, `DRAFT`, `VOIDED`. Drafts are excluded from the close |
| `contact.name` | Supplier or customer |
| `total` | Document total; compare to bank line amount when matching |
| `account_code` | GL account on each line item |
| `line_item_cardinality` | Number of lines on the document. Above 1 means a split |
| `has_attachments` | Present only when `include_line_items=true` |
| `is_reconciled` (bank line) | Whether the bank-feed line has been matched to a document |

---

## The "needs attention" signal: unreconciled bank lines, not uncategorized

Xero requires an account code when a bank line is reconciled, so the
QuickBooks categories ("Uncategorized Expense," "Ask My Accountant") do not
arise. The equivalent signal is **bank lines still unreconciled at month end**:
money that moved but has not been matched to a bill, invoice, or spend/receive
transaction.

Step 2 for a Xero ledger reports:

```
Unreconciled bank lines:   14 lines, AUD 6,240 across 2 accounts
```

and lists them for the owner to reconcile in Xero before the close advances.
The Step 6 summary block's "Needs attention" row carries this count.

Do not present an unreconciled line as an error. It is work not yet done,
and the owner may have a reason (a payout not yet split, a supplier bill not
yet entered). Name it, count it, and let them decide.

---

## Duplicate detection: scan documents, not bank lines

A bill entered twice in Xero sits as two `AUTHORISED` documents and produces
**no bank line until one of them is paid**. A bank-side duplicate scan cannot
see it. For a Xero ledger, Step 4 scans bills and invoices:

Flag a pair as a suspected duplicate when all four hold:

- Same `contact.name`
- Same `total` (within 0.01 in the business currency)
- Dated within 5 calendar days of each other
- Both unpaid (`AUTHORISED`), or one unpaid and one paid within the window

Present pairs to the owner exactly as the QuickBooks path does. Recurring
weekly bills from the same supplier are the usual false positive.

**Splits are one document.** A bill with several line items is one document
with `line_item_cardinality` above 1. The QuickBooks rule "group by `TxnID`
before comparing" maps to "compare documents, never lines" here. Two lines on
one bill are never a duplicate pair.

---

## Receipts: check the document first, then the folder

Xero stores attachments on the bill or invoice. Before scanning a receipts
folder (Step 5), read `has_attachments` on each expense document above the
attention threshold. It is returned only when `include_line_items=true` is
passed to `get_bills` and `get_invoices`; without that parameter the field is
absent and every document looks receipt-less.

- `has_attachments = true` → "receipt on file (Xero)"
- `false` → fall back to the folder scan, then to asking the owner

Payments made straight from the bank feed with no bill behind them (a
spend-money transaction) have no document to attach to. Treat those like a
QuickBooks expense with no attachment.

---

## Processor settlements: the payout is already a ledger line

Xero customers commonly receive Square, Stripe, and PayPal payouts through a
bank feed. The payout is therefore already in the ledger as a bank line, and
the reconciliation question is whether that line has been matched, not
whether a ledger line exists.

Step 3 for a Xero ledger:

1. Among the unreconciled bank transactions, find lines whose payee or
   reference names a processor (Square, Stripe, PayPal, Shopify Payments).
2. List them per processor as the action items: *"Stripe: 4 payouts,
   AUD 3,180, unreconciled."*
3. Match reconciled processor lines to the processor's settlement report
   net-to-net as usual, for fee verification. Keep the settlement CSV path
   for a processor with no bank feed or when the owner wants fees checked.

A processor payout with no bank line at all (feed not set up, or a manual
bank) falls back to the CSV match in
[paypal-settlements.md](paypal-settlements.md).

---

## Country, currency, and financial year

`get_organisation_info` returns the organisation's base currency and country;
`get_organisation_financial_year` returns the year end. Read them once at
the start of the close if the business context does not already carry them,
and use them for:

- Every amount in the packet (`AUD 12,400`, never `$`)
- The 0.50 / 0.01 / 25 thresholds, which are in the base currency
- Whether Step 9 offers `/tax-prep` at all (US only)

The rule is `../../../shared/currency-and-locale.md`.

---

## Graceful degradation — Xero not connected or not authorised

Take this path only when no Xero entry works. An unauthorized `small-business:xero`
beside the owner's own live Xero is connected — call the owner's entry instead
(`../../../shared/connector-neutrality.md`, "One connector, two registrations").

Ask for **two exports** from Xero: the **Profit and Loss** report for the
month, and the **Account Transactions** report with all accounts selected for
the same period. One does not contain the other. The Account Transactions
report is the register; unreconciled lines do not appear in it, so ask the
owner for the unreconciled count from the bank reconciliation screen as a
third item, or say in the packet that it was not available.

---

## Pagination and limits

Each read returns a page. Request the month in one call per bank account and
one per document type, and page until the response says there is no more.
Do not stop at the first page and call the register complete.
````

</details>
