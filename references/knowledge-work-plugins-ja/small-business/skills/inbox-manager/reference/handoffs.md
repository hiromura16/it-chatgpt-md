# ハンドオフ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/inbox-manager/reference/handoffs.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/inbox-manager/reference/handoffs.md`

# ハンドオフ

受信トレイは、ほとんどのビジネスイベントが最初に表示される場所です。請求書、新しいリード、スケジューリングリクエスト、そして顧客が他の場所で存在する前に、メールとしてすべての苦情を申し立てます。これにより、プラグインの残りの部分にトリガー面が作成されます。

**ダイジェストのラインを手に入れる。** 別のスキルに消えてしまうアイテムは、所有者に失われたメールとして読み込まれず、その1つは週の信頼を奪い去る。

---

## どこへ行くべきか

| 到着した | おすすめ | スキルがそれで何をするか |
|---|---|---|
| 所有者のしきい値の上に金銭請求書、請求書、声明、領収書 | `ap-processor` | ラインアイテムを抽出し、それらをコードし、エントリをステージ化し、別の承認のための支払い実行を提案します |
| Webフォーム通知、インバウンド問い合わせ、見知らぬ人から「...」を処理する | `speed-to-lead` | 資格をつけ、リアルタイムで即応の返信を書いて、人のための熱いものをフラグを立てます |
| 会議、カレンダーのリクエストは、すでに予約した何かのための議題をバックアンドフォース、 | ここまでは、手渡なし | スケジュールの返信は、ここに一旦、 `reply_drafting.md` 、名前付けされたカレンダーの衝突を使って |
| 過剰な請求書に対するお客様の回答 | `invoice-chase` | 回収糸と決済手配を所有 |
| 契約、NDA、MSA、または付随する契約 | `contract-review` | フラグ非標準の用語をフラグし、赤字を生成します |

マッチしないものはここにとどまり、通常はトライエージを取得しません。

**未だに手書きのお問い合わせは、まだ原稿のみとなります。** `speed-to-lead` 自分のどちらかに送信してはならない。この受信トレイでの生活を開始する応答は、所有者のはいのような他のすべての草案をここに待ちます。 handoffは、送信権限ではなく、修飾された作業を移動します。

**所有者の手を残すために、Norはスケジューリングスレッドを続けます。** このスキルは、返信を草案化し、本や受容、または何かを落とすことはありません。 回答が草案され、待っています。

---

## それぞれのスポットを

**請求書、受領しない。** 請求書は、まだ移動していないお金を求めます:請求書番号、期限、金額の返金、支払い指示。 領収書は既に移動したお金を確認します。 領収書は処理され、提出されます。 請求書は、 `ap-processor` . この後方を取得すると、過去の期限までにアーカイブに収蔵される請求書を意味します。

**実際のお問い合わせは、販売ピッチではなく。** 問い合わせは、自分の問題について説明し、所有者が助けることができるかどうかを尋ねます。 ピッチは、送信者の製品の説明です。 ピッチは処理され、決して表面化されません。 それは本物的にあいまいであるとき、お問い合わせとしてそれを扱う - 1つの無駄な資格のコストは、1つの欠落した顧客の費用のはるかに下にあります。

**スケジュールスレッド、日付の言及ではなく。** 「2月は木曜日にできる」のスケジューリングです。「木曜日に終わらせました」とは、

---

## 渡るもの

スレッド全体に渡って、要約ではなく、受けるスキルは、添付ファイル、送信者のアドレス、完全な履歴、およびタイムスタンプを必要とします。 要約では、請求書PDFが失われ、唯一の部分です `ap-processor` 実際には必要です。

**過去モードでは、所有者がそれを与えられたように正確に貼り付けられたテキストを完全に渡しました** 、添付ファイルが存在しないと明らかに言ってください。

``````text
ファーグソン法案→ap-processor. 私は、PDFではなく、貼り付けられたテキストを持っているので、
行の項目は、ファイル自体から何を以下または受けなければならない。
``````

既に知っているものを渡すと、作業が繰り返されることはありません。

- どのバケットをつけておいたか
- 抽出した期限または金額
- 既にビジネスで誰が答えたのか

---

## 受取技能がインストールされていない場合

名をつけて、アイテムをキープしておいてください。それをドロップしないようにしてください。

``````text
2つのベンダーの請求書が入って来ました(Ferguson USD 1,847、Sid Harvey USD 612)。 ap-processorはそうではありません
インストールして、期限が切れて「ネズ・ユア」に残しました。
``````

所有者は、それをインストールするか、手作業で請求書を処理するかを決定することができます。 どちらの方法も失われる、それは約束このスキルが作り出しています。

---

## 作業例 — Okonkwo 機械

レイの火曜日のトリエージは3つの手渡を生成しました:

- **ファーグソンエンタープライズ請求書 #88214、USD 1,847、純30、8月12日** → `ap-processor` . 添付PDF, コードなしはまだ.
- **サード・ハーヴェイの声明、USD 612** → `ap-processor` . 声明, 請求書ではなく, レイのためにフラグを立てて、すでに支払った2つの請求書にマッチすることを確認します。
- **Webフォーム — アラモハイツホメニア「ACノン冷却上階」** → `speed-to-lead` . 11:40発, 未回答, 応答時間で行列の中で最も古いもの.

ひとつのラインで「手が切って」の下の消化器に3つ登場。レイは、どこに行ったのかを知っています。

---

<details>
<summary>原文を開く</summary>

````text
# Handoffs

The inbox is where most business events first appear. A bill, a new lead, a scheduling request, and a customer complaint all arrive as email before they exist anywhere else. That makes this skill the trigger surface for the rest of the plugin.

**Every handoff gets a line in the digest.** An item that disappears into another skill without being mentioned reads to the owner as a lost email, and one of those undoes a week of trust.

---

## What goes where

| What arrived | Goes to | What that skill does with it |
|---|---|---|
| Vendor bill, invoice, statement, receipt over the owner's threshold | `ap-processor` | Extracts line items, codes them, stages the entry, and proposes a payment run for separate approval |
| Web form notification, inbound inquiry, "do you handle…" from a stranger | `speed-to-lead` | Qualifies, writes the instant reply with real meeting times, flags hot ones for a human |
| Meeting request, calendar back-and-forth, agenda for something already booked | stays in this skill — no handoff | The scheduling reply is drafted here, per `reply_drafting.md`, with any calendar conflict named |
| Customer replying about an overdue invoice | `invoice-chase` | Owns the collection thread and the payment arrangement |
| Contract, NDA, MSA, or agreement attached | `contract-review` | Flags non-standard terms and produces a redline |

Anything that does not match stays here and gets triaged normally.

**A handed-off inquiry is still draft-only.** `speed-to-lead` never sends on its own either; a reply that starts life in this inbox waits for the owner's yes like every other draft here. The handoff moves the qualifying work, not the send permission.

**Nor does a scheduling thread ever leave the owner's hands.** This skill drafts the reply; it never books, accepts, or declines anything. Say the reply is drafted and waiting.

---

## How to spot each one

**A bill, not a receipt.** A bill asks for money that has not moved yet: an invoice number, a due date, an amount owed, payment instructions. A receipt confirms money that already moved. Receipts are handled and filed; bills go to `ap-processor`. Getting this backwards means a bill sits in the archive until it goes past due.

**A real inquiry, not a sales pitch.** An inquiry describes their own problem and asks whether the owner can help. A pitch describes the sender's product. Pitches are handled and never surfaced. When it is genuinely ambiguous, treat it as an inquiry — the cost of one wasted qualification is far below the cost of one missed customer.

**A scheduling thread, not a mention of a date.** "Can we do Thursday at 2" is scheduling. "We finished Thursday" is not.

---

## What to pass along

Hand over the whole thread, not a summary. The receiving skill needs the attachment, the sender's address, the full history, and the timestamps. A summary loses the invoice PDF, which is the only part `ap-processor` actually needs.

**In pasted mode, hand over the full pasted text exactly as the owner gave it**, and say plainly that the attachment is not there:

```
Ferguson bill → ap-processor. I only have the pasted text, not the PDF, so
the line items will have to come from what's below or from the file itself.
```

Also pass what you already know, so the work is not repeated:

- Which bucket you had put it in
- Any deadline or amount you extracted
- Whether anyone at the business already replied

---

## When the receiving skill is not installed

Say so by name and keep the item. Do not drop it and do not pretend it was handled.

```
2 vendor bills came in (Ferguson USD 1,847, Sid Harvey USD 612). ap-processor isn't
installed, so I've left them in "needs you" with the due dates pulled out.
```

The owner can then decide whether to install it or handle the bills by hand. Either way nothing is lost, which is the promise this skill is making.

---

## Worked example — Okonkwo Mechanical

Ray's Tuesday triage produced three handoffs:

- **Ferguson Enterprises invoice #88214, USD 1,847, net 30, due Aug 12** → `ap-processor`. Full PDF attached, coded nothing yet.
- **Sid Harvey statement, USD 612** → `ap-processor`. Statement, not an invoice, so flagged for Ray to confirm it matches the two bills already paid.
- **Web form — Alamo Heights homeowner, "AC not cooling upstairs"** → `speed-to-lead`. Arrived 11:40 pm, unanswered, so it is the oldest thing in the queue by response-time.

All three appeared in the digest under "handed off," with one line each. Ray knows where they went.
````

</details>
