# よい/悪いパターン

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/tax-season-organizer/reference/gotchas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/tax-season-organizer/reference/gotchas.md`

# よい/悪いパターン

一般的な故障モードとそれらを避ける方法。

---

## 計算

**バンド:** 売上総数に22%を加算
``````text
総収益:USD 120,000
税率の見積もり:USD 120,000 x 22% = USD 26,400 ← ワイルドに間違っています
``````

**グッド:** 純利益AFTER SE税控除にブラケットレートを適用します。
``````text
総収益:USD 120,000
費用:USD 45,000
純利益:米ドル 75,000
消費税:米ドル 75,000 × 92.35% × 15.3% = USD 10,628
引き込み可能 1⁄2:USD 5,314
調整された網:米ドル 75,000 - USD 5,314 = USD 69,686
税金 est。: USD 69,686 x 22% = USD 15,331
合計:USD 10,628 + USD 15,331 = USD 25,959
``````

---

## 前提条件

**バンド:** 任意の文脈のないドルの数字を状態に。
> 「Q2の見積りは、USD 6,500」

**グッド:** 前提表の図を状態に。
> 「22%の連邦ブラケット、唯一のプロピュータ構造に基づいており、前年なし
> 安全な港データ: **Q2 支払い ≈ USD 6,500** . 州税は含まれていません。
> QBI の控除は適用されません。あなたの会計士と見直して下さい。

---

## 1099 しきい値

**バンド:** フラグベンダーのみQuickBooks "1099 対象となる" タグ。
多くのQuickBooks ユーザーはこのフラグを設定しません。無声に行方不明の契約者は悪くありません
オーバーフラッギングよりも。

**グッド:** 支払いで、すべてのベンダーをUSD 600以上で引き、その場合、どのベンダーが
クイックブックとカテゴリのヒューリスティックスによってフラグが付けられている1099の資格があります。
会計士が最終電話をかけるようにしましょう。

---

## ペイ・デジュレプリケーション

**バンド:** 同じ音を鳴らすため、自動マージ「Bob Smith」と「Robert Smith Design LLC」。
これらは、異なる人々または同じ人の唯一のプロップ対LLCである可能性があります。

**グッド:** 人間のレビューのために重複する可能性があるフラグ。
> 「同じ人物になるかもしれないように見える」と、ファイリング前に確認します。
> ボブ・スミス(USD 1,200) | ロバート・スミス・デザイン (USD 800) — 組み合わせてみると、USD 2,000

---

## PayPal / ストライプ 1099-K オーバーラップ

**バンド:** 利用者がPayPalで支払ったすべての契約者に対して1099-NECsを提出するよう指示する。

**グッド:** オーバーラップをフラグし、会計士に反する。
> 「PayPalまたはStripeで支払われた契約者は、すでに1099-Kを受け取った可能性があります
> プラットフォーム。あなたの会計士は、あなたがまた問題にする必要があるかどうかを確認する必要があります
> 1099-NEC — 複報は、会計士が異なる問題です。

---

## 法人の免除

**バンド:** 「Smith Consulting Inc.」を1099リストから自動除外
お名前に「Inc」をつけます。

**グッド:** 会計士にノートをつけてもらう
> 「Smith Consulting Inc. — USD 4,500」は、一般に1099-NECから除外されます。
> 要件, しかし、あなたの会計士で確認 (S-corpsといくつかの専門会社)
> 例外です。

---

## 税務アドバイスの境界

**バンド:** 「SEP-IRAを使って税金の請求書を削減する」

**グッド:** 「あなたの会計士は、SEP-IRAまたはソロ401(k)の貢献を勧告するかもしれません
税率の所得を削減する — 上記見積もりを大幅に変更できます。

スキル面のオプション;会計士は助言します。

---

## S-corpオーナー

**バンド:** 法人のオーナー様が正式にSE税を申し込む

**グッド:**SE税は、S社株式のW-2賃金のみ適用されます。
K-1の配布 — ユーザが、そのビジネス構造を前に確認するよう求めます
実行中の計算。未保証なら、デフォルトはプロップの数学をのみし、仮定に注意する。

---

<details>
<summary>原文を開く</summary>

````text
# Good / Bad Patterns

Common failure modes and how to avoid them.

---

## Calculations

**BAD:** Apply 22% to gross revenue.
```
Gross revenue: USD 120,000
Tax estimate: USD 120,000 × 22% = USD 26,400  ← wildly wrong
```

**GOOD:** Apply bracket rate to net profit AFTER SE tax deduction.
```
Gross revenue: USD 120,000
Expenses:      USD 45,000
Net profit:    USD 75,000
SE tax:        USD 75,000 × 92.35% × 15.3% = USD 10,628
Deductible ½: USD 5,314
Adjusted net:  USD 75,000 − USD 5,314 = USD 69,686
Fed. tax est.: USD 69,686 × 22% = USD 15,331
Total:         USD 10,628 + USD 15,331 = USD 25,959
```

---

## Assumptions

**BAD:** State a dollar figure without any context.
> "Your Q2 estimated payment is USD 6,500."

**GOOD:** State the figure with the assumptions table.
> "Based on 22% federal bracket, sole proprietor structure, and no prior-year
> safe harbor data: **Q2 payment ≈ USD 6,500**. State taxes not included.
> QBI deduction not applied. Review with your accountant."

---

## 1099 threshold

**BAD:** Only flag vendors with a QuickBooks "1099 eligible" tag.
Many QuickBooks users never set this flag. Silently missing contractors is worse
than over-flagging.

**GOOD:** Pull ALL vendors with ≥ USD 600 in payments, then note which ones are
1099-eligible per QuickBooks and which are flagged by category heuristics.
Let the accountant make the final call.

---

## Payee deduplication

**BAD:** Auto-merge "Bob Smith" and "Robert Smith Design LLC" because they sound similar.
These could be different people or the same person's sole-prop vs. LLC.

**GOOD:** Flag likely duplicates for human review.
> "These look like they may be the same person — confirm before filing:
> Bob Smith (USD 1,200) | Robert Smith Design (USD 800) — combined would be USD 2,000"

---

## PayPal / Stripe 1099-K overlap

**BAD:** Instruct the user to file 1099-NECs for all contractors paid via PayPal.

**GOOD:** Flag the overlap and defer to the accountant.
> "Contractors paid via PayPal or Stripe may already receive a 1099-K from those
> platforms. Your accountant should confirm whether you also need to issue a
> 1099-NEC — double-reporting is an issue some accountants handle differently."

---

## Corporation exemption

**BAD:** Automatically exclude "Smith Consulting Inc." from the 1099 list because it
has "Inc." in the name.

**GOOD:** Flag it for the accountant with a note.
> "Smith Consulting Inc. — USD 4,500. Corporations are generally exempt from 1099-NEC
> requirements, but confirm with your accountant (S-corps and some professional corps
> are exceptions)."

---

## Tax advice boundary

**BAD:** "You should use a SEP-IRA to reduce your tax bill."

**GOOD:** "Your accountant may recommend a SEP-IRA or Solo 401(k) contribution to
reduce taxable income — these can significantly change the estimate above."

The skill surfaces options; the accountant advises.

---

## S-corp owners

**BAD:** Apply SE tax to an S-corp owner's full income.

**GOOD:** Note that SE tax applies only to W-2 wages for S-corp shareholders, not to
K-1 distributions — and ask the user to confirm their business structure before
running calculations. If unsure, default to sole prop math and note the assumption.
````

</details>
