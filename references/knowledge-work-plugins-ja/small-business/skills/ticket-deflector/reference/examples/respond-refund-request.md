# 例:返金リクエスト — PayPal トランザクションが見つかった

[総合目次](../../../../../README.md) ｜ [小規模事業の実務](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/ticket-deflector/reference/examples/respond-refund-request.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/ticket-deflector/reference/examples/respond-refund-request.md`

# 例:返金リクエスト — PayPal トランザクションが見つかった

**シナリオ:** お客様が製品が破損したと判断したメールは、全額返金を請求します。所有者はメールを転送し、「この顧客を満足させる」と言います。

---

## 顧客メール(前方)

> **演題:** 破損した製品 — 払い戻しが必要
>
> こんにちは、先月はカッティングボードを注文して、ひびが入った。 全額払い戻しをお願いしたいと思います。 私の注文番号はPP-3847-XXXXです。
>
> — サラ・M

---

## ステップ2 - PayPalの検索結果

取引マッチングのsarah.m@email.comを見つけました。

- **取引ID:** PP-3847-XXXX(シーケンス)
- **数量:** 米ドル 64.00
- **日程:** 2026-03-28
- **ステータス:** 完了
- **払い戻し:** いいえ

---

## ステップ3 — HubSpotの検索結果

お問い合わせは、サラ・M・(sarah.m@email.com)まで。
- ライフサイクルステージ:顧客
- 先行注文: 2
- 備考:「顧客を返還する — 休日の予報を送った 12月 2025」

---

## ステップ4 — ドラフト返信(レビューの所有者に表示)

> **演題:** 再:破損した製品 — 払い戻しが必要
>
> サラ,
>
> そこで、あなたのカッティングボードセットが割れたと聞いて申し訳ありません。それは間違いなく大丈夫ではありません。 私はあなたの注文を引き出し、私はUSD 64.00の完全な払い戻しを発行しています。 3〜5営業日以内に元の支払い方法に戻ったはずです。
>
> 感謝して、感謝の気持ちをありがとう。本当に申し訳ありません。
>
> [所有者名]

---

## ステップ5 — 所有者は草案を承認 (編集なし)

---

## ステップ6 — 返金承認プロンプト

> *「取引PP-3847-XXXXのUSD 64.00からサラM.(sarah.m@email.com)への返金は? 送金するYを返します。」*

所有者の返信: **Y**

→ PayPalで発行された払い戻し。

---

## ステップ7 — + HubSpotノートを送信

Gmail で送信された返信

HubSpot は Sarah M. の連絡先に記録されています。
> 「チケットのデフレクター — 2026-04-23: お客様が破損した製品について報告しました。 PayPal(PP-3847-XXXX)で発行されたUSD 64.00の全額返金。メールによる返信」

---

## ステップ8 — レポート

> サラM.・USD 64.00の返金(PP-3847-XXXX)・HubSpot記帳に送付

---

<details>
<summary>原文を開く</summary>

````text
# Example: Refund request — PayPal transaction found

**Scenario:** A customer emails saying their product arrived damaged and they want a full refund. The owner forwards the email and says "answer this customer."

---

## Customer email (forwarded)

> **Subject:** Damaged product — need refund
>
> Hi, I ordered a cutting board set last month and it arrived cracked. I'd like a full refund please. My order number is PP-3847-XXXX.
>
> — Sarah M.

---

## Step 2 — PayPal lookup result

Found 1 transaction matching sarah.m@email.com:

- **Transaction ID:** PP-3847-XXXX
- **Amount:** USD 64.00
- **Date:** 2026-03-28
- **Status:** Completed
- **Refund issued:** No

---

## Step 3 — HubSpot lookup result

Contact found: Sarah M. (sarah.m@email.com)
- Lifecycle stage: Customer
- Prior orders: 2
- Notes: "Returning customer — sent holiday promo Dec 2025."

---

## Step 4 — Draft reply (presented to owner for review)

> **Subject:** Re: Damaged product — need refund
>
> Hi Sarah,
>
> So sorry to hear your cutting board set arrived cracked — that's definitely not okay. I've pulled up your order and I'm issuing a full refund of USD 64.00. You should see it back on your original payment method within 3–5 business days.
>
> Thanks for letting me know, and I appreciate your patience. Really sorry about this.
>
> [Owner name]

---

## Step 5 — Owner approves draft (no edits)

---

## Step 6 — Refund approval prompt

> *"Issue refund of USD 64.00 to Sarah M. (sarah.m@email.com) for transaction PP-3847-XXXX? Reply Y to proceed."*

Owner replies: **Y**

→ Refund issued via PayPal.

---

## Step 7 — Send + HubSpot note

Reply sent via Gmail.

HubSpot note logged on Sarah M.'s contact:
> "Ticket Deflector — 2026-04-23: Customer reported damaged product. Full refund of USD 64.00 issued via PayPal (PP-3847-XXXX). Reply sent via email."

---

## Step 8 — Report

> Reply sent to Sarah M. · Refund of USD 64.00 issued (PP-3847-XXXX) · HubSpot note logged.
````

</details>
