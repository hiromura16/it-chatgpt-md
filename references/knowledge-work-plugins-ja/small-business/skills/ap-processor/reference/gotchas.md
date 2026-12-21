# ゴッチャ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/ap-processor/reference/gotchas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/ap-processor/reference/gotchas.md`

# ゴッチャ

請求書を2回支払う障害モード、間違ったものを支払うか、静かに本を破棄します。 これらの1つは、$ 値が添付されています。

---

## Gotcha: 読みこない総

**重要な理由** 抽出された合計は、コードされたエントリ、支払い実行、およびキャッシュ予測に流れます。誰も見栄えの数字をチェックしないので、自信のある間違った番号は空白よりも悪くなります。

### かまさ

``````text
ワスコ、インボイス 40218、合計USD 1,847.00
``````
(「1,84」のみが見えるまぶしさを洗った写真から読みます)

### おすすめ

``````text
ワスコ、インボイス40218 — 読みやすく、金額ブロック全体でまぶしさ。
ベンダー、日付、およびPOはクリアです。 数字またはより良い写真を送ってください。
準備が整いました。
``````

---

## Gotcha:メールとステートメントの同じ請求書

**重要な理由** 重複した支払いは、APで間違って行く最も高価なものであり、それは静かです。ベンダーは、あなたが過払いしたと言うことはほとんどありません。

### かまさ

電子メールで送信されたPDFを請求書としてステージします。後で、異なる参照を持っているので、ステートメント行を2番目の請求書としてステージします。両方を支払う。

### おすすめ

ベンダーと請求書番号でマッチして、何かをコーディングする前に。ペアをフラグし、ソースの名前をつけて、所有者が確認してみましょう。ステートメントは自分のエントリを作成しません。

---

## Gotcha: 支払い承認としてコーディングの承認を処理

**重要な理由** これらは異なる決定です。 法案に合意した所有者は、USD 22,000を移動しないことに同意しました。 この誤った場合は、プラグインの残りの部分が有用であるという信頼関係を終了します。

### かまさ

``````text
定額19枚の請求書を予定し、木曜日に支払いが実行される。
``````

### おすすめ

``````text
19 請求書は、すべての非払いとして、QuickBooks、USD 41,208で上演しました。
別々に: 11 のそれらが今週、USD 22,140.
支払いが実行されるようにしたいですか?
``````

---

## Gotcha:再発請求書の自動支払い

**重要な理由** 再発は、アカウントコードを教えてくれます。この月が正しいかどうかは何も伝えます。レートの増加は、再発法の内側に到着し、自動承認された実行は、過去にスリップする場所です。

### かまさ

保険金は、先月のベンダーと口座に着手し、直接実行します。

### おすすめ

コードを自動で、提案に含めて、それがUSD 1,410からUSD 1,690に移動したフラグ - 最 20%. 所有者は、それに合意した可能性があります. 多くの場合、彼らは行いません.

---

## Gotcha: 分割が不明なため、仕事費を均等に割って

**重要な理由** 発明された割当は、Maple Stジョブがお金を失った理由を作業しようとすると、実際の3ヶ月後には消えません。

### かまさ

米ドル 3,400 供給請求書, 3 つのジョブが開きます, コード USD 1,133 各々に.

### おすすめ

一番可能性の高いジョブにすべてのものをコードし、それを非分割としてフラグを立てて尋ねます。フラグが付けられたシングルコーディングは固定されます。 ティディ偽の分割は決してありません。

---

## Gotcha: ランプを押下するか、または有料として料金を調べる

**重要な理由** 既に支払われます。 存在せず、純正の二重支払いをセットアップする責任を負います。

### かまさ

カードフィードと請求書の受信トレイは、同じペイブルリストに処理されます。

### おすすめ

決済の段階ではなく、カードチャージがコード化されます。別のバケットに保管し、まとめて言うようにしてください。

---

## Gotcha: 黙って除外された請求書をドロップする

**重要な理由** よい理由で、まだその上で待機しているベンダーが残っている請求書。 沈黙は、遅刻の支払いに慎重な除外を回します。

### かまさ

11代の手帳をクリアに提示。3代目の何も言わずにいこう。

### おすすめ

``````text
開催3:ヨハネスストーン(12歳、8歳)、グリンジャー(受付記録なし)、
ワスコ(未読)。これらは遅刻です。ベンダーを2つ必要とします。
``````

---

## Gotcha: 悪い名前からベンダーレコードを作成する

**重要な理由** 「ACME SUPPLY #4412」は、将来のコーディング自動を作る履歴を分割し、AP のエイジングレポートが間違っている。

### かまさ

ブランチ番号とフォーマットのバリアントごとに作成される新しいベンダー。

### おすすめ

既存のベンダーと最初にFuzzy-match、マッチを提案し、所有者が真新しいことを確認したときにレコードだけを作成してください。

---

<details>
<summary>原文を開く</summary>

````text
# Gotchas

The failure modes that pay a bill twice, pay the wrong one, or quietly wreck the books. Every one of these has a dollar value attached.

---

## Gotcha: reading a total that isn't legible

**Why it matters:** The extracted total flows into the coded entry, the payment run, and the cash forecast. A confident wrong number is worse than a blank, because nobody checks a number that looks fine.

### Bad

```
Watsco, invoice 40218, total USD 1,847.00
```
(read from a glare-washed photo where only "1,84" was visible)

### Good

```
Watsco, invoice 40218 — total unreadable, glare across the amount block.
Vendor, date, and PO are clear. Send me the figure or a better photo and
this one's ready.
```

---

## Gotcha: the same invoice on the email and the statement

**Why it matters:** Duplicate payment is the most expensive thing that goes wrong in AP, and it is quiet. The vendor rarely calls to say you overpaid.

### Bad

Stage the emailed PDF as a bill. Later, stage the statement line as a second bill because it has a different reference. Pay both.

### Good

Match on vendor plus invoice number before coding anything. Flag the pair, name both sources, and let the owner confirm. Statements never create entries on their own.

---

## Gotcha: treating approval of coding as approval to pay

**Why it matters:** These are different decisions. An owner who agreed to file bills has not agreed to move USD 22,000. Getting this wrong once ends the trust relationship that makes the rest of the plugin useful.

### Bad

```
Staged 19 bills and scheduled the payment run for Thursday.
```

### Good

```
19 bills staged in QuickBooks, USD 41,208, all as unpaid.
Separately: 11 of them are due or discountable this week, USD 22,140.
Want me to build that payment run?
```

---

## Gotcha: auto-paying the recurring bill

**Why it matters:** Recurrence tells you the account code. It tells you nothing about whether the amount is right this month. Rate increases arrive inside recurring bills, and an auto-approved run is where they slip past.

### Bad

Insurance bill arrives, matches last month's vendor and account, goes straight into the run.

### Good

Code it automatically, include it in the proposal, and flag that it moved from USD 1,410 to USD 1,690 — up 20%. The owner may have agreed to that. Often they did not.

---

## Gotcha: splitting a job cost evenly because the split is unknown

**Why it matters:** An invented allocation is indistinguishable from a real one three months later, when the owner is trying to work out why the Maple St job lost money.

### Bad

USD 3,400 supply invoice, three jobs open, code USD 1,133 to each.

### Good

Code the whole thing to the most likely job, flag it as unsplit, and ask. A flagged single coding gets fixed. A tidy fake split never does.

---

## Gotcha: staging a Ramp or Expensify charge as a payable

**Why it matters:** It is already paid. Staging it creates a liability that does not exist and sets up a genuine double payment.

### Bad

Card feed and bill inbox both processed into the same payables list.

### Good

Card charges get coded, not staged for payment. Keep them in a separate bucket and say so in the summary.

---

## Gotcha: dropping an excluded bill silently

**Why it matters:** A bill held back for a good reason still has a vendor waiting on it. Silence turns a careful exclusion into a late payment.

### Bad

Present a clean run of 11 bills. Say nothing about the 3 that were held.

### Good

```
Held 3: Johnstone (billed 12, received 8), Grainger (no receiving record),
Watsco (total unreadable). None of these are late yet. Two need the vendor.
```

---

## Gotcha: creating a vendor record from a bad name read

**Why it matters:** "ACME SUPPLY #4412" as a new vendor splits the history that makes future coding automatic, and it makes the AP aging report wrong.

### Bad

New vendor created for every branch number and formatting variant.

### Good

Fuzzy-match against existing vendors first, propose the match, and only create a record when the owner confirms it is genuinely new.
````

</details>
