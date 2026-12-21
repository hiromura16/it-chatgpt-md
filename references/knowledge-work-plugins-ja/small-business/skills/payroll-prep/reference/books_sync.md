# 書籍の同期

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/payroll-prep/reference/books_sync.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/payroll-prep/reference/books_sync.md`

# 書籍の同期

実行後にレジャーにペイロールを投稿する — コネクタを介して、それが持っている
ジャーナル・ライト・パス、所有者またはブックキーパーに渡すバランスの取れたエントリーとして
鍵。どの導かれた者たちが彼らのコネクターを通してポストを取ることができるか機能はである
リリースによる変更; それを調達する前にチェックし、一度のレジャーを名前付けないでください
エントリーの予定家。

---

## タイミング

**実行後に同期する、前には送信されません。** 提案された実行と実際に起きた実行は、所有者が最後のステップで行を編集し、提案書を投稿すると、銀行に反しないジャーナルエントリが作成されます。

可能であれば、ペイロールプロバイダから最終的な数字を引き出します。所有者が手動でペイロールを実行すると、投稿前に最終総数と税金額を確認するためにそれらに尋ねます。

---

## エントリー

標準的な給与ジャーナルには、これらのコンポーネントがあります。

| アカウント | サイド | 出典 |
|---|---|---|
| 賃金費用(または仕事費) | クレジット | 人による総賃金、割り当てられる |
| 雇用主の給与税額 | クレジット | 雇用者のみのシェア |
| 給与責任 — 税金の負担 | クレジット | 従業員の見守り |
| 給与責任 — 雇用主税 | クレジット | 雇用者シェア |
| キャッシュ | クレジット | ネットペイは実際に捨てられた |

エントリーはバランスがとれなければなりません。もしそうでなければ、ソースの数字に何かが間違っているのです。つまり、サスペンスアカウントへの差を差し込むのではなく、ストップします。強制的な残高はエラーを永久に隠します。

---

## 求人費用

業務が仕事に労力を追跡するとき、雇用時間によって賃金を割り当てる。

- オーナーが負担率を与えられた場合、 **完全負担コスト** で割り当てます。そうしないと、生の賃金を割り当て、ラベルを付けます。
- **負担率を発明しないでください。** 作製22%のローディングは、同一の見えない方向ですべてのジョブマージンが間違っています。
- 割り当てられた仕事無しの時間は、見つかりに労働を、目に見えるように、所有者はそこに漂流するどのくらいを見ることができます。 大規模な無割り当てのバケツは、報告する価値があります。

---

## 承諾チェック

投稿後、確認:

1. 総クレジットは、同等総クレジットを同等に禁止します
2. エントリーのネットペイは、ペイロールプロバイダから実際の銀行デビットにマッチします
3. 勤務時間合計の支払時間合計、マイナスは割り当てられなかった
4. 期限が終了していない、支払い日と一致するエントリの土地の期間

ポイント4は月間ストランドをキャッチします。 4月の4日の支払い日付投稿で3月末の期間は4月の現金に、所有者がaccrues、3月の賃金の場合。 彼らが1つを選ぶのではなく、使用する治療を尋ねます。

---

## 資格情報

所有者が月末に賃金を請求する場合、前の月に働いた期間の部分は、資格の記入項目と逆転を取得します。彼らがaccrueを認めて、答えを覚えているかどうかを一度尋ねてください。ほとんどの中小企業はそうではありません、そしてそれらが決して持っていなかった本にaccrualsを追加することは、年を閉じるのを難しくありません。

---

## バックナンバーの確認

投稿後、報告書を明白に報告する:

> ポストする QuickBooks、3月20日:USD 9,840賃金、USD 812雇用主税、USD 10,652現金。
> 米ドル 7,210 に割り当てられた 4 つのジョブ, USD 2,630 が割り当てられていない.
> エントリーバランスとグストデビットにマッチします。

ラインアップに失敗する3人は、上が滑らかではない大声で言った。

---

<details>
<summary>原文を開く</summary>

````text
# Books Sync

Posting the payroll to the ledger after it runs — through the connector when it has a
journal-write path, otherwise as a balanced entry handed to the owner or bookkeeper to
key in. Which ledgers can take the post through their connector is a capability that
changes by release; check before promising it, and never name one ledger as the
expected home for the entry.

---

## Timing

**Sync after the run is submitted, never before.** The proposed run and the run that actually happened differ any time the owner edited a line at the last step, and posting the proposal creates a journal entry that will not reconcile to the bank.

Pull the final figures from the payroll provider where possible. Where the owner ran payroll manually, ask them to confirm the final gross and tax amounts before posting.

---

## The entry

A standard payroll journal has these components:

| Account | Side | Source |
|---|---|---|
| Wages expense (or job cost) | Debit | Gross wages by person, allocated |
| Employer payroll tax expense | Debit | Employer share only |
| Payroll liabilities — taxes withheld | Credit | Employee withholding |
| Payroll liabilities — employer taxes | Credit | Employer share |
| Cash | Credit | Net pay actually disbursed |

The entry must balance. If it does not, something in the source figures is wrong — say so and stop rather than plugging the difference to a suspense account. A forced balance hides the error permanently.

---

## Job costing

When the business tracks labor to jobs, allocate wages expense by the job hours already captured on the timesheets.

- Allocate at **fully burdened cost** when the owner has given a burden rate. Otherwise allocate raw wages and label it as such.
- **Do not invent a burden rate.** A made-up 22% loading makes every job margin wrong in the same invisible direction.
- Hours with no job assigned go to unallocated labor, visibly, so the owner can see how much is drifting there. A large unallocated bucket is itself worth reporting.

---

## Reconciliation check

After posting, verify:

1. Total debits equal total credits
2. Net pay in the entry matches the actual bank debit from the payroll provider
3. Job-allocated hours sum to total paid hours, minus whatever went unallocated
4. The period the entry lands in matches the pay date, not the period end

Point 4 catches the month-end straddle. A period ending March 31 with an April 4 pay date posts to April cash and, if the owner accrues, March wages. Ask which treatment they use rather than picking one.

---

## Accruals

If the owner accrues wages at month end, the portion of the period worked in the prior month gets an accrual entry and a reversal. Ask once whether they accrue and remember the answer. Most small businesses do not, and adding accruals to books that have never had them makes the year harder to close, not easier.

---

## What to confirm back

After posting, report plainly:

> Posted to QuickBooks, March 20: USD 9,840 wages, USD 812 employer taxes, USD 10,652 cash.
> USD 7,210 allocated across four jobs, USD 2,630 unallocated.
> Entry balances and matches the Gusto debit.

Any of those three failing to line up gets said out loud, not smoothed over.
````

</details>
