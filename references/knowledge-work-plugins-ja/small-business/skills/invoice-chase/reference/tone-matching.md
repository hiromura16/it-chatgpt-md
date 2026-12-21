# トーンマッチング

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/invoice-chase/reference/tone-matching.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/invoice-chase/reference/tone-matching.md`

# トーンマッチング

論理をスキャリングし、請求書チェスのためのトーンガイドラインに電子メールをトーンします。

## ラインナップ

過去12か月のQuickBooks支払い履歴を使用して、各顧客をスコアします。 スコアに最低3個の請求書が必要です。 3つのデフォルトから`occasionally-late`までは数えません。

| スコア | 基準 |
|---|---|
| `good-payer` | 請求書の≥75%で時間または初期に支払われます |
| `occasionally-late` | 請求書の25〜50%遅れ、またはレコードに3インボイスよりも少ない |
| `repeat-late` | 支払遅延 > 請求書の50% |

「時間」とは、請求書の期限が過ぎる前またはその前に受領した支払いを意味します。

## スコアでトーン

| スコア | トーン | キャラクター |
|---|---|---|
| `good-payer` | ジャンル | フレンドリーで、見過度を想定。優雅に開く。 |
| `occasionally-late` | ネチュラル | 専門家、判断無し。 事実上のフォローアップ。 |
| `repeat-late` | 営業品目 | 直接、期限を述べます。暖かさ、正確さはありません。 |

## 演題行

- ジャンル: `Quick reminder: Invoice #[N] for $[amount]`
- 神経: `Following up: Invoice #[N] — $[amount] past due`
- 事務所: `Past due notice: Invoice #[N] — $[amount] ([X] days overdue)`

## ボディ構造(オールトーン)

毎回リマインダー:請求書番号、合計金額の期限、元の期限、日超過日、および支払いリンクまたは指示。

トーン固有の追加:
- **ジャンル** : 一つ認識文(「物事が忙しくなることを知っています」)
- **ネチュラル** : なし — 事実のみ
- **営業品目** : 1つの期限文(「[日付]までに送金してください」)

電子メールでアクションを1つ呼びます。2つは絶対にありません。

## 統合ルール

お客様が複数のオーバーデュー請求書を持っている場合は、1つのメールに結合します。各インボイス(番号、金額、期限)をリストし、合計を組み合わせます。顧客のスコアを使用して、最も過剰なインボイスのスコアではありません。

---

<details>
<summary>原文を開く</summary>

````text
# Tone Matching

Scoring logic and email tone guidelines for invoice-chase.

## Scoring

Score each customer using QuickBooks payment history for the last 12 months. Require a minimum of 3 invoices to score; fewer than 3 defaults to `occasionally-late`.

| Score | Criteria |
|---|---|
| `good-payer` | Paid on time or early in ≥ 75% of invoices |
| `occasionally-late` | Paid late in 25–50% of invoices, or fewer than 3 invoices on record |
| `repeat-late` | Paid late in > 50% of invoices |

"On time" means payment received on or before the invoice due date.

## Tone by score

| Score | Tone | Character |
|---|---|---|
| `good-payer` | Gentle | Friendly, assumes oversight. Opens with grace. |
| `occasionally-late` | Neutral | Professional, no judgment. Factual follow-up. |
| `repeat-late` | Firm | Direct, states a deadline. No warmth, no accusation. |

## Subject lines

- Gentle: `Quick reminder: Invoice #[N] for $[amount]`
- Neutral: `Following up: Invoice #[N] — $[amount] past due`
- Firm: `Past due notice: Invoice #[N] — $[amount] ([X] days overdue)`

## Body structure (all tones)

Every reminder includes: invoice number(s), total amount due, original due date, days overdue, and payment link or instructions.

Tone-specific additions:
- **Gentle**: one acknowledgment sentence ("I know things get busy")
- **Neutral**: none — facts only
- **Firm**: one deadline sentence ("Please remit by [date]")

One call to action per email. Never two.

## Consolidation rule

If a customer has multiple overdue invoices, combine into one email. List each invoice (number, amount, due date), then state the combined total. Use the customer's score, not the most overdue invoice's score.
````

</details>
