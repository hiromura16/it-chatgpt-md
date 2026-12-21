# パワードラフトとベンダーの電子メール

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/inventory-planner/reference/po_drafting.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/inventory-planner/reference/po_drafting.md`

# パワードラフトとベンダーの電子メール

承認された買物リストを文書に変え、両者の正面の門。

---

## 門口の

購入注文は、所有者のお金とベンダーのメールが自分の名前の下に出ます。 どちらも明示的にはいなくても起こります。

要求する前に状態:

> ファーグソン: 8項目、640単位、USD 4,180。 ワッツコ:3項目、USD 2,290。
> 合計 USD 6,470 に 2 つの PO を渡します。. それらをドラフト?

**ドルの合計は、質問の前に行きます。** 所有者は現金について決定され、ユニットは、彼らが知っている必要があるものを彼らに伝えません。

買いリストではなく、ベンダーごとに承認します。所有者は、今日のFerguson注文とWatsco 1次週を望むことができ、またはすべてのノスメントを強制する はい いいえ。

---

## 購入注文構造

ベンダーごとの1つのPO。標準コンテンツ:

- PO番号、所有者の既存の番号を1つを持っている場合は、その所有者の既存の番号に従って - 新しいシリーズを開始するよりもむしろ尋ねます
- 納期および納期に基づく納期
- 船に、手札を
- ライン項目: 、記述、量、パックまたは単位のメートル、単位の価格、延長価格
- 貨物、予想貨物、合計
- オーナーの利用規約、支払い方法、および連絡先

**アイテムごとに最後の既知の価格を使用して、それがからあるとき言います。** 4ヶ月前からの価格がうまく機能するのは良いことです。後で割当引数を設定していないと、現在の価格が表示されます。知られていない価格がない場合、それを空白にしてしまうと、ベンダーはそれを価格します。

---

## ベンダーの電子メール

共有ボイスプロファイルを読んでください `../../../shared/voice-profile.md` 執筆前に。これらは、所有者の名前の下に、彼らが本当の関係を持っている人々と、ソフトウェアの損傷のような聞こえるメッセージが出てきます。

短くしてください。有用な内容は次のとおりです。

- 注文されているもの、または付随するPOへの参照
- 必要なタイミングがタイトな時、
- 質問 — 可用性、置換、価格チェック
- 所有者が確認を望んでいる方法

避けるべきこと:注文、過剰の説明、そして所有者が実際に書くことはないであろうことを強調する。

**価格は、最後の既知の価格が階段であるときを含む価値があります。** 「このままUSD 14.80の場合?」と1行を要し、その分散を防ぎます。 `ap-processor` 請求が到着したときに、そうでなければフラグが付けられます。

---

## 置換とバックオーダー

ベンダーが置換や部分的な状態に戻ってくるとき:

- 実際に何を来るのかについてのカバーの日、注文されたものではない
- ギャップを報告し、それが株式アウト日を変更するかどうか
- 所有者の代用に置換を認めないでください。異なる部分番号は、顧客の仕事に行くことについての決定です

---

## ハンドオフへAP

QuickBooks または NetSuite が接続されている場合、承認された PO はレジャーに入ります。 `ap-processor` は、請求書が到着したときに 3 方向のマッチを実行できます。ループを閉じます: 注文されたもの、何が表示されたのか、請求されたもの。

接続されていないときは、POをファイルとして保存し、所有者にマッチングレコードであることを伝えてください。 POの誰も後で見つかることができないPOは、過信をキャッチできません。

---

## カレンダーのリズム

Googleカレンダーが接続されていると、鉛時間に応じて、毎週または隔週の在庫レビューの再発ブロックを提供します。

緊急時よりも、リズムとしてはるかに優れています。毎週火曜日に買物リストを見ている所有者は、ほとんど在庫をしていません。顧客がすでに何か問題を持っていることを尋ねるとき、見ている1人。

一度提供してください。もし、その場合、再び尋ねないでください。

---

## 作業例

レイの6月注文、承認後。

**PO 2041 - ファーグソン供給** , 要求される 6/12
- 240 ea、Merv 11 フィルター20x25x1、USD 3.70 ea、USD 888.00
- 24 ea、45/5 コンデンサー、USD 11.40 ea、USD 273.60
- 6 ea、接触器 2-pole 30A、USD 18.90 ea、USD 113.40
- 基質的なUSD 1,275.00、通常の条件ごとの貨物

レイの担当者にメールをドラフトし、3つの文、フィルタ価格がまだ保持しているかどうかを尋ねて木曜日の配達を確認します。 送信する前にレイの承認のために開催されました。

---

<details>
<summary>原文を開く</summary>

````text
# PO Drafting and Vendor Emails

Turning an approved buy list into documents, and the gate in front of both.

---

## The gate

A purchase order commits the owner's money and a vendor email goes out under their name. Neither happens without an explicit yes.

State before asking:

> Ferguson: 8 items, 640 units, USD 4,180. Watsco: 3 items, USD 2,290.
> Total USD 6,470 across two POs. Draft them?

**The dollar total goes before the question.** The owner is deciding about cash, and units alone do not tell them what they need to know.

Approve per vendor, not per buy list. An owner may want the Ferguson order today and the Watsco one next week, and forcing an all-or-nothing yes gets a no.

---

## Purchase order structure

One PO per vendor. Standard contents:

- PO number, following the owner's existing numbering if they have one — ask rather than starting a new series
- Date, and the requested delivery date based on lead time
- Ship-to and bill-to
- Line items: SKU, description, quantity, pack or unit of measure, unit price, extended price
- Subtotal, expected freight, total
- The owner's terms, payment method, and contact

**Use the last known price per item and say when it is from.** A price from four months ago is fine to work with; a price presented as current when it is not sets up a variance argument later. When there is no known price, leave it blank rather than guessing — the vendor will price it.

---

## Vendor email

Read the shared voice profile at `../../../shared/voice-profile.md` before writing. These go out under the owner's name to people they have real relationships with, and a message that sounds like software damages that.

Keep it short. The useful content is:

- What is being ordered, or a reference to the attached PO
- When they need it by, and why if the timing is tight
- Any question — availability, a substitution, a price check
- How the owner wants confirmation

What to avoid: apologizing for ordering, over-explaining, and any pleasantry the owner would not actually write.

**A price question is worth including when the last known price is stale.** Asking "is this still USD 14.80 a case?" costs one line and prevents the variance that `ap-processor` would otherwise flag when the bill arrives.

---

## Substitutions and backorders

When a vendor comes back with a substitution or a partial:

- Recompute days of cover on what is actually coming, not what was ordered
- Report the gap and whether it changes the stockout date
- Never accept a substitution on the owner's behalf. A different part number is a decision about what goes on a customer's job

---

## Handoff to AP

When QuickBooks or NetSuite is connected, approved POs go into the ledger so `ap-processor` can run the three-way match when the bill arrives. That closes the loop: what was ordered, what showed up, what was billed.

When they are not connected, keep the POs as files and tell the owner they are the matching record. A PO nobody can find later is a PO that cannot catch an overbilling.

---

## Calendar rhythm

With Google Calendar connected, offer a recurring block for the restock review — weekly or biweekly, depending on lead times.

This works far better as a rhythm than as an emergency. An owner who looks at the buy list every Tuesday for twenty minutes rarely stocks out. One who looks when a customer asks for something already has the problem.

Offer once. If they decline, do not ask again.

---

## Worked example

Ray's June order, after approval.

**PO 2041 — Ferguson Supply**, requested 6/12
- 240 ea, Merv 11 filter 20x25x1, USD 3.70 ea, USD 888.00
- 24 ea, 45/5 capacitor, USD 11.40 ea, USD 273.60
- 6 ea, contactor 2-pole 30A, USD 18.90 ea, USD 113.40
- Subtotal USD 1,275.00, freight per usual terms

Email drafted to Ray's rep, three sentences, asking whether the filter price still holds and confirming the Thursday delivery. Held for Ray's approval before sending.
````

</details>
