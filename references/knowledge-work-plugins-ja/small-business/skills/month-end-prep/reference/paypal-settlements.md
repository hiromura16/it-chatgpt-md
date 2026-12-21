# 支払プロセッサの決済の参照

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/month-end-prep/reference/paypal-settlements.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/month-end-prep/reference/paypal-settlements.md`

# 支払プロセッサの決済の参照

## コンテンツ

- PayPal
- スクエア
- ストライプ
- 調整ロジック(全プロセッサ)

---

## PayPal

### 決算報告書構造

PayPal コネクタは、**取引履歴** または **定価総額** レポートを返します。
主分野:

| 項目 | 補足 |
|---|---|
| `transaction_info.transaction_id` | PayPal トランザクション ID |
| `transaction_info.transaction_initiation_date` | トランザクションが発生したとき |
| `transaction_info.transaction_amount.value` | 総計額(陽性=お金) |
| `transaction_info.fee_amount.value` | Paypal(必須) |
| `transaction_info.transaction_status` | のみ利用 `S`(成功)と`P`(終了) |
| `payer_info.email_address` | 顧客メール — マッチングに便利な |

**入金日と取引日:** PayPal の一括支払い。 4 月 28 日の販売
5月2日まで入金できません。 **預金日** QBとの調整時
取引日ではなく、銀行のエントリー。

**払い戻し:** 負の金額を提示する `transaction_type` = `T1107` または
`T1114` . 元の販売をオフセットするべきで、払い戻しをそのままフラグしない
QBレジスタに対して、対応するQBクレジットがない場合、QBレジスタに不備があります。

**ホールド:** ステータスの取引 `F` (ホールドの金額)はまだ入金されていません。
別途注意して、翌月の決算に表示します。

---

## スクエア

### 決算報告書構造

スクエアは、これらの呼び出しを呼びます **ペイアウト** . 各支払は販売の1–2営業日をカバーします。

スクエアペイアウトAPIからの主なフィールド:

| 項目 | 補足 |
|---|---|
| `id` | ペイアウトID |
| `arrived_at` | 銀行口座に資金を上陸させる日付 |
| `amount_money.amount` | ネットペイアウト(マイナスの正方形の手数料) |
| `status` | 再調整のための `PAID` ステータスのみを使用する |

**参加費:** 四角形は、支払い前の手数料を差し引くので、`amount_money.amount`はネットです。
QBとのマッチング時、ネット銀行預金と比較すると、総売上高合計ではありません。

**当日の支払い:** ユーザーがSquare Instant Transferを持っている場合、資金は到着する可能性があります
トランザクションの日付。デフォルトは、次の営業日です。

---

## ストライプ

### 決算報告書構造

ストライプは、これらの**ペイアウト**を呼び出します。ストライプコネクタは、ペイアウトオブジェクトを返すプラス
各ペイアウト内の残高取引。

主分野:

| 項目 | 補足 |
|---|---|
| `id` | ペイアウトID |
| `arrival_date` | 銀行到着日 Unix 時刻 |
| `amount` | ネットペイアウトのセント(既に引き落とされた) |
| `status` | 利用のみ `paid` 再調整のため |

**ストライプ料金:** スクエアのように、ペイアウト前に手数料が差し引かれます。純額を比較します。

**ストライプコネクト/プラットフォームアカウント:** ユーザーがStripeでプラットフォームを実行する場合
接続、個人転送の支払いは珍しいことがあります。 確認するためにユーザーを尋ねる
支払いパターンが期待に一致しない場合、自分のStripeアカウントタイプ。

---

## 調整ロジック(全プロセッサ)

QuickBooks銀行預金に対するプロセッサ預金に一致させるために、このロジックを使用します。

``````text
対象月の各プロセッサ預金の場合:
    QBの預金を見つける:
        スワップ(QB.amount - processor.net_amount) < USD 0.50
        と abs(QB.date - processor.arrival_date) <= 2日

    マッチが見つからない場合:
        再構成としてマーク
    elif abs(QB.amount - processor.net_amount) < USD 0.50 (日付の不一致のみ):
        フラグとして DATE_MISMATCH (通常はタイミング差が低いため優先度が低い)
    elifプロセッサのデポジットは、すべて一致していません。
        フラグとして MISSING_IN_QB
    elif QBの沈殿物はプロセッサ記録に一致しません:
        フラグとして UNMATCHED_DEPOSIT (キャッシュ、チェック、その他収入)
``````

**多加工業者の事業:** プロセッサーごとにこのロジックを独立して実行し、
フラグを集約します。 PayPalに一致しないQB入金は正当にあるかもしれません
スクエアペイアウト — 接続されたすべてのプロセッサーをチェックするまでフラグが付けられません。

---

<details>
<summary>原文を開く</summary>

````text
# Payment Processor Settlements Reference

## Contents

- [PayPal](#paypal)
- [Square](#square)
- [Stripe](#stripe)
- [Reconciliation logic (all processors)](#reconciliation-logic-all-processors)

---

## PayPal

### Settlement report structure

The PayPal connector returns a **Transaction History** or **Settlement** report.
Key fields:

| Field | Notes |
|---|---|
| `transaction_info.transaction_id` | PayPal transaction ID |
| `transaction_info.transaction_initiation_date` | When the transaction occurred |
| `transaction_info.transaction_amount.value` | Gross amount (positive = money in) |
| `transaction_info.fee_amount.value` | PayPal fee (negative) |
| `transaction_info.transaction_status` | Use only `S` (Success) and `P` (Pending) |
| `payer_info.email_address` | Customer email — useful for matching |

**Deposit date vs. transaction date:** PayPal batches payouts. A sale on April 28
may not deposit until May 2. Match by **deposit date** when reconciling against QB
bank entries, not transaction date.

**Refunds:** Appear as negative amounts with `transaction_type` = `T1107` or
`T1114`. They should offset the original sale — don't flag a refund as a
discrepancy against the QB register unless there's no corresponding QB credit.

**Holds:** Transactions in status `F` (Funds on Hold) have not been deposited yet.
Note them separately — they'll appear in next month's settlement.

---

## Square

### Settlement report structure

Square calls these **Payouts**. Each payout covers 1–2 business days of sales.

Key fields from the Square Payouts API:

| Field | Notes |
|---|---|
| `id` | Payout ID |
| `arrived_at` | Date the funds landed in the bank account |
| `amount_money.amount` | Net payout in cents (already minus Square fees) |
| `status` | Use only `PAID` status for reconciliation |

**Fees:** Square deducts fees before the payout — so `amount_money.amount` is net.
When matching against QB, compare to the net bank deposit, not the gross sale total.

**Same-day payouts:** If the user has Square Instant Transfer, funds may arrive on
the transaction date. The default is next business day.

---

## Stripe

### Settlement report structure

Stripe calls these **Payouts**. The Stripe connector returns payout objects plus
the balance transactions within each payout.

Key fields:

| Field | Notes |
|---|---|
| `id` | Payout ID |
| `arrival_date` | Unix timestamp of bank arrival date |
| `amount` | Net payout in cents (fees already deducted) |
| `status` | Use only `paid` for reconciliation |

**Stripe fees:** Like Square, fees are deducted before payout. Compare net amounts.

**Stripe Connect / platform accounts:** If the user runs a platform on Stripe
Connect, individual transfer payouts may look unusual. Ask the user to confirm
their Stripe account type if payout patterns don't match expectations.

---

## Reconciliation logic (all processors)

Use this logic to match processor deposits against QuickBooks bank deposits:

```
for each processor deposit in target month:
    find QB deposit where:
        abs(QB.amount - processor.net_amount) < USD 0.50
        AND abs(QB.date - processor.arrival_date) <= 2 days

    if match found:
        mark as RECONCILED
    elif abs(QB.amount - processor.net_amount) < USD 0.50 (date mismatch only):
        flag as DATE_MISMATCH (usually a timing difference — low priority)
    elif processor deposit not matched at all:
        flag as MISSING_IN_QB
    elif QB deposit not matched to any processor record:
        flag as UNMATCHED_DEPOSIT (may be ACH, check, or other income)
```

**Multi-processor businesses:** Run this logic independently per processor, then
aggregate flags. A QB deposit that doesn't match PayPal may legitimately be a
Square payout — don't flag it until you've checked all connected processors.
````

</details>
