# ゴッチャ — チケットデフレクター

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/ticket-deflector/reference/gotchas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/ticket-deflector/reference/gotchas.md`

# ゴッチャ — チケットデフレクター

このスキルが間違って行く可能性が最も高いエッジケース。

---

## Gotcha: 所有者の声にマッチする、ジェネリックな「プロフェッショナル」のトーンではなく

**重要な理由** このスキルの値は、所有者が書いたような応答音です。 土地の企業草案はゼロから書き換えられます。

### ✗ Bad

> 顧客を遅らせて下さい、
>
> 誠に有難うございます。ご迷惑をお掛けし、何卒ご理解のほどよろしくお願い申し上げます。
>
> 誠に、カスタマーサポート

### ✓ グッド

読む `../../../shared/voice-profile.md` 所有者の実登録簿に最初に、草案を書いてください。 それでもファイルがプロファイルがない場合は、「サンプルがない」という指示に従ってください。所有者に満足していた3つのメールを尋ねます。 彼らが落ちたり、手がかりがないならば、文句を書いて、ドラフトは人格を発明するのではなく、無声であると言う。 ショート、ダイレクトオーナーが直進する。 暖かい、チャットの所有者は温かみと、保存された句を取得します。

---

## Gotcha: データのギャップをインラインにフラグを付け、エンドでではなく

**重要な理由** PayPalがマッチング取引がないと、ドラフトは「64.00ドルの返金処理」と述べた場合、所有者は偽のクレームを送信します。 データのギャップは、メッセージに影響を及ぼす時点で表示されなければなりません。

### ✗ Bad

すべてのデータが利用可能であるかどうかを返信をドラッグし、フットノートを追加します。 "注意: PayPalトランザクションが見つからなかったです。"

### ✓ グッド

問題のある正確な文で草案内のギャップ通知をインサートします。

> こんにちはサラさん、感謝の気持ちで。注文を調べました*[注:このメールに見つかったPayPal取引はなし — 注文IDを送る前に確認]*と並べ替えてもらいたいです。

所有者は送信をクリックする前に問題を見ます。

---

## Gotcha:同じ顧客のための複数のPayPal取引

**重要な理由** 払い戻しが1つである2つの注文を持つ顧客は、その場合、単純に「最新の」ルックアップを破り、誤ったドラフトを生成します。

### ✗ Bad

最近の取引を自動選択し、所有者に指示することなく進めます。

### ✓ グッド

マッチング取引を全て表し、一時停止します。

> ※「2 PayPal 取引を本件数:1 USD 49.00・2026-03-14・完了・2 USD 129.00・2026-04-01・完了。これではどうなるか」

所有者が原稿を書いて前に確認するのを待ってください。

---

<details>
<summary>原文を開く</summary>

````text
# Gotchas — ticket-deflector

Edge cases where this skill is most likely to go wrong.

---

## Gotcha: Matching the owner's voice, not a generic "professional" tone

**Why it matters:** The value of this skill is that responses sound like the owner wrote them. A bland corporate draft gets rewritten from scratch — wasted effort.

### ✗ Bad

> Dear Customer,
>
> Thank you for reaching out. We apologize for any inconvenience and are committed to resolving your issue in a timely manner. Please allow 3–5 business days for processing.
>
> Sincerely, Customer Support

### ✓ Good

Read `../../../shared/voice-profile.md` first and draft in the owner's actual register. If that file holds no profile yet, follow its "When there is no sample" instruction — ask for three emails the owner was happy with. If they decline or have nothing handy, write plainly and say the draft is un-voiced rather than inventing a personality. A short, direct owner gets a short direct draft. A warm, chatty owner gets warmth and their punctuation quirks preserved.

---

## Gotcha: Flagging data gaps inline, not at the end

**Why it matters:** If PayPal has no matching transaction and the draft says "your refund of USD 64.00 is being processed," the owner will send a false claim. Data gaps must be visible at the point they affect the message.

### ✗ Bad

Draft the reply as if all data is available, then add a footnote: "Note: I couldn't find a PayPal transaction."

### ✓ Good

Insert the gap notice inside the draft at the exact sentence where it matters:

> Hi Sarah, thanks for reaching out. I've looked into your order *[Note: No PayPal transaction found for this email — verify order ID before sending]* and want to get this sorted.

The owner sees the problem before clicking send.

---

## Gotcha: Multiple PayPal transactions for the same customer

**Why it matters:** A customer with two orders — one refunded, one not — will break a simple "most recent" lookup and produce the wrong draft.

### ✗ Bad

Auto-pick the most recent transaction and proceed without telling the owner.

### ✓ Good

Surface all matching transactions and pause:

> *"Found 2 PayPal transactions for this customer: (1) USD 49.00 · 2026-03-14 · Completed · (2) USD 129.00 · 2026-04-01 · Completed. Which one is this about?"*

Wait for the owner to confirm before writing the draft.
````

</details>
