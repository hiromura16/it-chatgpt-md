# 支払の操業

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/ap-processor/reference/payment_run.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/ap-processor/reference/payment_run.md`

# 支払の操業

支払うべきものを提案し、その前にゲートを置いて下さい。

---

## 門口の

決済のコード化された請求書をスネージし、支払いを提案する2つの別々の承認は、2つの別々の質問です。

1. **コーディングのゲート:** 「QuickBooksで未払いの請求書として、合計19ドルの入金をしたか?」
2. **支払ゲート:** 「これら11の請求書を支払います, USD 22,140 木曜日に運用口座から?

これらを照合することは、このスキルができることは、単一の最悪のことです。 記帳簿記にはいまだお金が残っていないと述べている所有者。 所有者がそれを処理するように言うときでさえ、二度、常に尋ねる - そして、彼らが言うならば、第二の質問はまだ尋ねられた理由を一度説明してください。

**問題の前の合計を、後ではなく状態にして下さい。** 所有者が実際に決定している金額は、ドル額です。

---

## 提案を造る

このロジックで実行中の請求書を注文する:

1. **すでに遅い** — 過去の理由、遅刻と関係リスクが指摘したこと
2. **早期割引は、服用する価値があります** — 2/10 ネット 30 USD 10,000 請求書は 20 日前から USD 200 です。 通貨の金額を表示し、条件コードではなく
3. **実行ウィンドウ内のデュース** — 普通 7～14日
4. **全て その他** — ホールド

自動的に除外して下さい:

- 未解決例外を持つビル
- 自信の低い総計を持つビル
- RampまたはExpensifyを介してカードで既に支払ったもの
- 積極的な紛争の法案

どうしても排除されたのか、なぜか。黙って落札が遅れてきます。

---

## 現金の意識

`cash-flow-snapshot` データの利用可能な場合、実行後とペイロールがまだクリアしているかどうかの残高が表示されます。 利用できない場合は、実行を暗黙するよりも普通に手頃な価格であると言う。

提案された実行が所有者の所定のフロアの下にある残高を取り出す場合は、要求する前にそう言って、トリムされたバージョンを提供してください。 何も戻って説明せずに小規模な実行を提示しないでください - 所有者はベンダーが待っていることを知る必要があります。

---

## 支払方法

各ベンダーが支払われる方法によるグループ:ACH、チェック、カード、またはベンダーポータル。所有者は銀行やレジャーで支払いを実行します。このスキルステージと提案。

**お支払いは、こちらから開始までとなります。** コネクターが技術的に許可しても、所有者はボタンを押します。その境界は保存する2分以上の価値があります。

---

## 短期の支払いと紛争

所有者が請求書の一部を支払いたい場合:

- 支払額と保有金額を記録
- 請求書番号と特定の行で、短い支払いを説明するベンダーにメモを書き込む - 共有ボイスプロファイルを `../../../shared/voice-profile.md` 書き込む前に
- 承認の通知を保持する
- 紛争された残高を老化に見立てないように、コレクションに静かに年齢をかからずる

---

## 作業例

レイの木曜日の実行、提案:

- 敷金:USD 22,140 合計
- 過去の期間:ヨハネスストーンUSD 1,880 (18日間)、フェルグソンUSD 940(7日間)
- 1 割引あり: ワッツコ USD 6,200 2/10, 米ドル 124 金曜日に支払われる場合
- 3 開催: 数量の分散、未読の合計を持つ 1 つで 2
- 実行後の残高、現金スナップショット当たり:USD 31,400、USDの給与 18,900は15thでクリアします

とおり:「木曜日にUSD 22,140、USD 31,400から15thでUSD 18,900の給与を払ってください。」と答えた。

---

<details>
<summary>原文を開く</summary>

````text
# Payment Run

Proposing what to pay, and the gate in front of it.

---

## The gate

Staging coded bills and proposing a payment are two separate approvals with two separate questions.

1. **Coding gate:** "Stage 19 bills totaling USD 41,208 as unpaid bills in QuickBooks?"
2. **Payment gate:** "Pay these 11 bills, USD 22,140 out of the operating account on Thursday?"

Collapsing these is the single worst thing this skill could do. An owner who says yes to bookkeeping has not said yes to money leaving. Ask twice, always, even when the owner says to just handle it — and if they do say that, explain once why the second question still gets asked.

**State the total before the question, not after.** The dollar amount is what the owner is actually deciding.

---

## Building the proposal

Order bills into the run by this logic:

1. **Already late** — anything past due, with how late and any relationship risk noted
2. **Early-pay discount worth taking** — 2/10 net 30 on a USD 10,000 bill is USD 200 for paying 20 days early. Show the dollar value, not the terms code
3. **Due within the run window** — normally the next 7 to 14 days
4. **Everything else** — hold

Exclude automatically:

- Bills with unresolved exceptions
- Bills with a low-confidence total
- Anything already paid by card through Ramp or Expensify
- Bills in active dispute

Say what was excluded and why. A silently dropped bill becomes a late bill.

---

## Cash awareness

When `cash-flow-snapshot` data is available, show the balance after the run and whether payroll still clears. When it is not available, say that plainly rather than implying the run is affordable.

If the proposed run would take the balance below the owner's stated floor, say so before asking, and offer a trimmed version. Do not just present a smaller run without explaining what was held back — the owner needs to know a vendor is waiting.

---

## Payment methods

Group by how each vendor gets paid: ACH, check, card, or vendor portal. The owner executes the payment in their bank or ledger; this skill stages and proposes.

**No payment is ever initiated here.** Even where a connector technically allows it, the owner presses the button. That boundary is worth more than the two minutes it saves.

---

## Short pays and disputes

When the owner wants to pay part of a bill:

- Record the amount being paid and the amount held
- Draft the note to the vendor explaining the short pay, with the invoice number and the specific line — read the shared voice profile at `../../../shared/voice-profile.md` before writing it
- Hold the note for approval
- Keep the disputed balance visible in aging so it does not quietly age into a collections call

---

## Worked example

Ray's Thursday run, proposed:

- 11 bills, USD 22,140 total
- 2 past due: Johnstone USD 1,880 (18 days), Ferguson USD 940 (7 days)
- 1 discount available: Watsco USD 6,200 at 2/10, worth USD 124 if paid by Friday
- 3 held: two with quantity variances, one with an unreadable total
- Balance after run, per the cash snapshot: USD 31,400, payroll of USD 18,900 clears on the 15th

Asked as: "That's USD 22,140 out on Thursday, leaving USD 31,400 against an USD 18,900 payroll on the 15th. Send it?"
````

</details>
