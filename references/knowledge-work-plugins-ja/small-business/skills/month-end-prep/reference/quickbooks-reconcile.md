# QuickBooks — 再調整リファレンス

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/month-end-prep/reference/quickbooks-reconcile.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/month-end-prep/reference/quickbooks-reconcile.md`

# QuickBooks — 再調整リファレンス

## プルするレポート

### 利益及び損失(P&L)

QuickBooks コネクターを使用して **利益と損失** レポートを使用します。
- 期間:対象月の初日～最終日
- 会計方法: **アクチュアリー** ユーザーが現金ベースを実行していると述べた場合を除き
- すべてのアカウントを含む

主フィールドは下流を使用しました:
| 項目 | 補足 |
|---|---|
| `TotalRevenue` | 売上トップ |
| `GrossProfit` | 収益マイナスCOGS |
| `GrossProfitMargin` | TotalProfit / TotalRevenue として計算する |
| `NetIncome` | 最下線 |
| `TotalExpenses` | 運営費 サブトタル |

### 取引登録

プルする **取引リスト(日付別)** 対象月と同等の報告
これは、分類されていないフラグと重複検出に使用する行列項目の詳細です。

主分野:
| 項目 | 補足 |
|---|---|
| `TxnDate` | 取引日(投稿日ではなく) |
| `TxnType` | Invoice, Payment, Expense, Deposit, etc. |
| `Amount` | 正当 = 所得、負 = ほとんどの QB 輸出の費用 |
| `AccountRef.name` | GLアカウントカテゴリ |
| `EntityRef.name` | ベンダーまたは顧客名 |
| `Memo` | 自由テキスト記述 |
| `AttachmentCount` | > 0 は、QB に受領が添付されることを意味します |

## 未分類取引の特定

`AccountRef.name` がいずれかの場合、トランザクションを非分類化としてフラグ付けします。
- 「無分類所得」
- 「無分類費」
- 「無分類資産」
- blank / null の
- 「Ask My Accountant」 (QB の組み込み "私は知りません" カテゴリ)

## パージネーション

QB API はリクエストごとに最大 1,000 行を返します。高いビジネスの場合
トランザクションのボリューム、`startPosition`と`maxResults`パラメータを使用してパギン。
制限の下で安全に滞在するために500列のバッチで要求します。

## 共通のデータ問題

**分割取引** — 複数のカテゴリに1つの購入分割が表示される
同じ日付とベンダーが異なる複数の行。これらは、
重複。重複をフラグ付けする前に、グループ列を`TxnID`で行ないます。
トランザクションの分割は 1 つのトランザクションです。

**銀行フィード対手動エントリ** — 銀行取引は `PrivateNote` にセットされています
「銀行フィード」 または類似。マニュアルエントリは、メモを欠くことが多いです。 どちらも、
問題は自分で解決するが、トランザクションがレシートを欠く可能性がある理由を説明するのに役立ちます。

**QB の PayPal 取引は既にあります** — PayPal-QB自動同期がユーザにインストールされている場合
有効にすると、PayPalの取引は既に登録時に表示されます。 二重口座はありません
調整中(ステップ3)。 QBのデポジットラインが持っているかどうかを確認してください
マッチング前にアカウントまたはメモの「PayPal」。

**保有者/預金取引** — 顧客入金は、収益がなくなるまで
ユーザーがこの区別事項を会計するキャッシュベースにしている場合
少ないが、マッチング請求書なしで大きな預金型取引をフラグリングする
自分の意識。

---

<details>
<summary>原文を開く</summary>

````text
# QuickBooks — Reconciliation Reference

## Reports to pull

### Profit & Loss (P&L)

Use the **Profit and Loss** report via the QuickBooks connector:
- Date range: first day to last day of target month
- Accounting method: **Accrual** unless the user has told you they run cash-basis
- Include all accounts

Key fields used downstream:
| Field | Notes |
|---|---|
| `TotalRevenue` | Top-line revenue |
| `GrossProfit` | Revenue minus COGS |
| `GrossProfitMargin` | Compute as GrossProfit / TotalRevenue |
| `NetIncome` | Bottom line |
| `TotalExpenses` | Operating expenses subtotal |

### Transaction Register

Pull the **Transaction List by Date** report or equivalent for the target month.
This is the line-item detail used for uncategorized flagging and duplicate detection.

Key fields:
| Field | Notes |
|---|---|
| `TxnDate` | Transaction date (not posting date) |
| `TxnType` | Invoice, Payment, Expense, Deposit, etc. |
| `Amount` | Positive = income, negative = expense in most QB exports |
| `AccountRef.name` | The GL account category |
| `EntityRef.name` | Vendor or customer name |
| `Memo` | Free-text description |
| `AttachmentCount` | > 0 means a receipt is attached in QB |

## Identifying uncategorized transactions

Flag a transaction as uncategorized if `AccountRef.name` is any of:
- "Uncategorized Income"
- "Uncategorized Expense"
- "Uncategorized Asset"
- blank / null
- "Ask My Accountant" (QB's built-in "I don't know" category)

## Pagination

The QB API returns a maximum of 1,000 rows per request. For businesses with high
transaction volumes, paginate using `startPosition` and `maxResults` parameters.
Request in 500-row batches to stay safely under the limit.

## Common data issues

**Split transactions** — a single purchase split across multiple categories appears as
multiple rows with the same date and vendor but different amounts. These are NOT
duplicates. Before flagging duplicates, group rows by `TxnID` — rows sharing an ID
are splits of one transaction.

**Bank feeds vs. manual entries** — bank-feed transactions have `PrivateNote` set to
"bank feed" or similar. Manual entries often lack a memo. Neither is a signal of a
problem on its own, but it helps explain why a transaction might lack a receipt.

**PayPal transactions already in QB** — if the user has the PayPal-QB auto-sync
enabled, PayPal transactions will already appear in the register. Don't double-count
them during reconciliation (Step 3). Check whether the QB deposit lines have
"PayPal" in the account or memo before matching.

**Retainer / deposit transactions** — a customer deposit is not revenue until the
work is delivered. If the user is on cash-basis accounting this distinction matters
less, but flag any large Deposit-type transactions without a matching Invoice for
their awareness.
````

</details>
