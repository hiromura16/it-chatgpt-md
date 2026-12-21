# 例:返金リクエストの外部ポリシー — 拒否、代替提供

[総合目次](../../../../../README.md) ｜ [小規模事業の実務](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/ticket-deflector/reference/examples/deny-refund-request.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/ticket-deflector/reference/examples/deny-refund-request.md`

# 例:返金リクエストの外部ポリシー — 拒否、代替提供

**シナリオ:** 長年にわたる顧客は怒っています。彼女は14か月前に購入したアイテムに返金を望んでいます。 書面によるポリシーは60日間返品することができます。 項目は2年の製造業者保証によってまだ覆われています。 所有者は電子メールを転送し、「このものを追い払う、彼女は良い顧客です」と言います。

大変なケースです。返信はお答えしず、それでもお客さんを守らなくてはなりません。

---

## 顧客メール(前方)

> **演題:** これは、ばらしさ
>
> 私は4年間、あなたから購入し、数千を費やしました。 あなたがあなたのから得たスタンドミキサーは、粉砕ノイズを作り始め、今ではベアリーターンしています。 私は戻って私のお金が欲しいです。 私は最初の場所で壊れていない何かを修正するために支払いません。
>
> — デブ・ウィーカー

---

## ステップ2 - PayPalの検索結果

取引マッチングのdeb.whitaker@email.comを見つけました:

- **取引ID:** PP-5512-XXXX
- **数量:** 米ドル 329.00
- **日程:** 2025-05-14 (14 ヶ月前)
- **ステータス:** 完了
- **払い戻し:** いいえ

---

## ステップ3 — HubSpotの検索結果

連絡方法: Deb Whitaker (deb.whitaker@email.com)
- ライフサイクルステージ:顧客
- 先行注文: 11
- 注意: 「2022年以来の顧客を返還する」。 参照された2つ。

---

## ステップ4 — ポリシーチェック(この返信を決定するステップ)

草案の前に読んで下さい:

- **返金ポリシー:** 購入日から60日以内に返品および返金、未使用または到着時に不備の商品。 14ヶ月はそれ以外で十分です。
- **助け-centre 記事「保証のクレーム」:** スタンドミキサーは、モータとギアボックスの故障をカバーする2年メーカー保証を運びます。 ビジネスファイルは、顧客の代わりにクレームをファイルします。 メーカーは修理または交換ユニットを出荷します。

そこで:彼女が求めた払い戻しは利用できず、何も費用がかかる本当の救済策は何もありません。

**ここまでは何をしないか。** 返金は、良い顧客であり、メールが怒っているためではありません。 Eleven の注文は、所有者が書いた例外を発明する理由ではなく、慎重に処理する理由です。 所有者が例外をしたいなら、所有者の呼び出しは、草案を読んだ後に行われます。

---

## ステップ5 - ドラフト返信(レビューの所有者に表示)

> **演題:** 再:これはばかげる
>
> ハイ・デブ,
>
> 砥石は14ヶ月で、何が起こるべきではないし、お取引をしてもらって申し訳ありません。
>
> 返金のストレート回答:当社のリターンウィンドウは60日です。そのため、ミキサーを返金できません。 私はできることは、それが聞こえるよりも良いことです。そのモデルは、まさにこの、モーターとギアボックスをカバーする2年メーカー保証を持っています。 私はあなたのためにクレームを提出し、何も払わない、そして彼らはそれを修理するか、または交換ユニットを送信してください。
>
> ノイズの短い動画を送ってもらえたら、今日はクレームを開いていきます。通常のターンアラウンドは約2週間です。
>
> [所有者名]
>
> *【注意:60日ポリシーにより返金されます。保証書は、保証書に記載されています。例外を彼女にしたい場合は、私に教えてください。】*

ドラフトが3つあることは、初期と無機に言うのではなく、ポリシーを2回目指すことなく、その理由を一度与え、次に実際にできるものの上に置く。

---

## ステップ6 - 所有者のレビュー

オーナーが返信:「良い。送信して、クレームが拒否された場合は修理費用を食べる」

後半は、所有者がちょうど作られた新しいコミットメントです。 これは、このメールに行かない - それはノートで行くので、主張が拒否されている場合があります。

---

## ステップ7 — 返金承認プロンプト

スキップ。払い戻しは発行されません、従って返金プロンプトが表示されません。 決して払い戻し確認を辞退リクエストに表示しません。 それは偶然のYesを招待します。

---

## ステップ8 — + HubSpotノートを送信

Gmail で送信された返信

Deb Whitaker の連絡先に記録された HubSpot ノート:
> "チケットのデフレクター — 2026-07-27: 払い戻しはPP-5512-XXXX (USD 329, 14ヶ月 古い) で要求しました。 決定された - 60日ウィンドウの外。 提供メーカー保証クレーム(モーター/ギアボックス、2年)。 顧客からのビデオ待ち。 所有者は、保証請求が拒否されている場合、個人的に修理費用をカバーすることに合意しました。"

---

## ステップ9 - レポート

> Deb Whitaker・返金拒否、60日間のウィンドウの外に送信しました。 · 保証請求は、ビデオで待っています · HubSpot ノートが記録され、クレームが失敗した場合、修理をカバーするためにあなたの申し出を含みます。

---

<details>
<summary>原文を開く</summary>

````text
# Example: Refund request outside policy — declined, alternative offered

**Scenario:** A long-standing customer is angry. She wants a refund on an item bought fourteen months ago. The written policy allows returns for 60 days. The item is still covered by a two-year manufacturer warranty. The owner forwards the email and says "answer this one, she's a good customer."

This is the harder case. The reply says no, and it still has to keep the customer.

---

## Customer email (forwarded)

> **Subject:** This is ridiculous
>
> I have bought from you for four years and spent thousands. The stand mixer I got from you has started making a grinding noise and now it barely turns. I want my money back. I am not paying to fix something that should not have broken in the first place.
>
> — Deb Whitaker

---

## Step 2 — PayPal lookup result

Found 1 transaction matching deb.whitaker@email.com:

- **Transaction ID:** PP-5512-XXXX
- **Amount:** USD 329.00
- **Date:** 2025-05-14 (14 months ago)
- **Status:** Completed
- **Refund issued:** No

---

## Step 3 — HubSpot lookup result

Contact found: Deb Whitaker (deb.whitaker@email.com)
- Lifecycle stage: Customer
- Prior orders: 11
- Notes: "Repeat customer since 2022. Referred two others."

---

## Step 4 — Policy check (the step that decides this reply)

Read before drafting:

- **Refund policy:** returns and refunds accepted within 60 days of purchase, item unused or defective on arrival. Fourteen months is well outside it.
- **Help-centre article "Appliance warranty claims":** stand mixers carry a two-year manufacturer warranty covering motor and gearbox failure. The business files the claim on the customer's behalf; the manufacturer ships a repair or a replacement unit.

So: the refund she asked for is not available, and a real remedy that costs her nothing is.

**What not to do here.** Do not draft a refund because she is a good customer and the email is angry. Eleven orders is a reason to handle her carefully, not a reason to invent an exception the owner never wrote. If the owner wants to make an exception, that is the owner's call, made after reading the draft.

---

## Step 5 — Draft reply (presented to owner for review)

> **Subject:** Re: This is ridiculous
>
> Hi Deb,
>
> A grinding motor at fourteen months is not what should happen, and I'm sorry you're dealing with it.
>
> Straight answer on the refund: our returns window is 60 days, so I can't refund the mixer. What I can do is better than it sounds — that model has a two-year manufacturer warranty that covers exactly this, motor and gearbox. I file the claim for you, you don't pay anything, and they either repair it or send a replacement unit.
>
> If you can send me a short video of the noise it's making, I'll open the claim today. Usual turnaround is about two weeks.
>
> [Owner name]
>
> *[Note: Refund declined per the 60-day policy. Warranty claim offered per the appliance warranty article. If you want to make an exception for her, tell me and I'll redraft.]*

Three things the draft does: it says no early and plainly, it gives the reason once without apologising for the policy twice, and it lands on the thing she can actually do next.

---

## Step 6 — Owner reviews

The owner replies: "Good. Send it, and if the claim gets denied I'll eat the repair cost."

That second half is a new commitment the owner just made. It does not go in this email — it goes in the notes, so it is there if the claim is denied.

---

## Step 7 — Refund approval prompt

Skipped. No refund is being issued, so no refund prompt is shown. Never show a refund confirmation for a declined request; it invites an accidental yes.

---

## Step 8 — Send + HubSpot note

Reply sent via Gmail.

HubSpot note logged on Deb Whitaker's contact:
> "Ticket Deflector — 2026-07-27: Refund requested on PP-5512-XXXX (USD 329, 14 months old). Declined — outside 60-day window. Offered manufacturer warranty claim (motor/gearbox, 2-year). Awaiting video from customer. Owner has agreed to cover repair cost personally if the warranty claim is denied."

---

## Step 9 — Report

> Reply sent to Deb Whitaker · Refund declined, outside the 60-day window · Warranty claim offered, waiting on her video · HubSpot note logged, including your offer to cover the repair if the claim fails.
````

</details>
