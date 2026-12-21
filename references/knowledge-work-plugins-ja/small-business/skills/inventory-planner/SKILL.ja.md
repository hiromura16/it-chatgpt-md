# 在庫を計画する

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/inventory-planner/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/inventory-planner/SKILL.md`

## 定義情報

- 登録名　`inventory-planner`
用途
  実際に販売しているものから、何を注文するか、いつかは何かを動作させる:プル
  Shopify、スクエア、NetSuite、または
  アップロード CSV、7日と28日の売上速度を1項目に計算し、プロジェクトを1
  保存可能在庫日は60日間注文数量をサイズし、
  購入注文とベンダーのメールをカバーします。 お金のフラグ
  残っているのは、過剰ストック、デッドストック、ゼロベロシティー項目、報告
  物事よりも多くの購入をクリアするスローなムーバーとして. 季節性はあります
  履歴がそれを支え、どこにも名前を付けた場所を応用。何も
  注文されず、承認なしでベンダーが電子メールで送信されます。 これに対処する
  在庫が出てくるたびに「注文する必要があるのは何か」 「実行するつもり
  先月「今月の注文は何か」 「フィルターを使わずに走らせ続ける」
  「倉庫に現金が何とか座っている」と「動いていないもの」や「案」
  私の製造者のためのPO。


# 在庫プランナー

売るものを買う, それが実行する前に, としないものを買い停止.

株式は、所有者が既に費やした現金です。 2つのことは間違いを起こします: 顧客が来たアイテムから実行し、誰も望んでいないもののパレットに座って。 両方とも、彼らが問題になる前に、販売履歴でよく表示されます。これはこのスキルが読み込まれているものです。

## ステップ1 - 販売と在庫を入手する

**優先される:** 営業と在庫レベルをShopify。スクエアとネットスイートは同じように機能します。

**フォールバック、完全にサポート:** CSVの販売履歴と在庫管理数。2つのファイル、または1つを両方使用。このパスはゼロコネクターで動作し、同じ出力を与えます。多くの企業がクリップボードにカウントされ、正当な入力です。

必要な項目ごとに:SKU、名前、日付で販売された単位、手元に現在の在庫、単価、ベンダー、および既知の場合にはリードタイム。 リードタイムを一度尋ねて覚えている - 参照してください `reference/data_sources.md` 。

**カウントが何であるかを言う。** 株式2週間の旧が発行された株式を2週間以内に誤って作成します。

## ステップ2 — 両方のウィンドウの計算速度

あらゆる項目のために、計算して下さい:

- **7日速度** — 先週に1日単位で、今の出来事をキャッチします。
- **28日速度** — 1日4週間以上単位。安定したベースライン。

問題と、それら間の不一致は情報です。今週の28日間のレートを販売するアイテムは、トレンドまたは1つのバルク注文を持っていたり、それらの異なる応答を必要とする。 `reference/velocity_and_reorder.md`はそれらを離れて伝える方法について説明します。

それらを識別できるベースラインから一オフの歪みを除外します。単一の卸売注文、返されたバッチ、アイテムが販売できない在庫期間。 **在庫がゼロの要求がないため、ゼロ販売期間** 、およびそのような物として扱うことは、アイテムが無秩序な順に受け取る方法です。

## ステップ3 - プロジェクトストックアウトの日付、保存可能

ストックアウト日付は、少なくともあなたが信頼する毎日の速度によって分かれて手元に在庫されます - 2つのウィンドウのより高い。初期であることは安いです。遅れている販売を失う。

リードタイムと比べると、問題がなくなった場合、注文する時間があるかどうかは、次の数値です。

- **返りのポイントを過ぎて** — リードタイムはカバーの日を超えています。すでに在庫を外します。そう明白に言ってください。
- **今すぐ注文する** — カバーはリードタイムと安全バッファ内で行われます。
- **注文はすぐに** 快適で次のサイクル。
- **ふりがな** — アクションなし

**信頼できる速度のない項目の在庫日を決して状態にしません。** 営業が中断された2週間の履歴とアイテムが「十分な歴史ではなく」という名前でフラグを立てる新商品。

## ステップ4 - 注文のサイズ

デフォルトターゲットは **カバーの60日とリードタイム** 、大きさで分類される **28日料金** — 2 の高速ではありません。 在庫は、次の注文が土地まで、それが着陸する日から続く必要があります。そのため、リードタイムを離れると、各サイクルに数日を正確に実行します。 その後、パックのサイズ、最小注文数量、およびすでに注文されているものを調整します。

2つのレートは異なるジョブを行い、両方の行に名前を付けます。実行すると、28日1回は購入回数を言うでしょう。 60日間の注文を1週間のスピーキングでサイジングすることは、パレットでキャッシュが終わる方法です。

決して、インバウンド株式を差し引くことなく、リオーダーをサイズしないでください。スローアイテムをダブルオーダーすると、ビジネスが3年で終わる方法です。

ベンダーのパックサイズにラウンドし、あなたが丸みを帯びた方向を言う。 すべての推奨事項のドルコストを表示 — 所有者は、単位ではなく、現金について決定されます。

## ステップ5 — 動かないアイテムを扱います

ゼロ・ヴェロシティと非常に遅いアイテムは、別の目的のために別々のリストです。 **候補者は、決して再注文しません。**

- **ゼロ速度** — 28 日間単位はありません。 それに縛られた現金で遅い移動体として報告してください。 **カバーの日を計算しない** — 何も販売されていないので、何も実行されません。番号はエラーまたはナンセンスです。 1 つの例外は、所有者が名前付けた季節内の項目です。これは、クリアアウトリストの代わりに日付表示リストになります。
- **オーバーストック** — カバーの120日以上。 超過単位とドルを報告します。
- **デッドストック** — 90 日間で動きません。クリア、バウンディング、または割引を提案します。

これらに座っている現金を合計します。その図は通常、全体のレポートで最も驚くべき数であり、多くの場合、最も有用なものです。

## ステップ6 — 歴史が支える季節だけを適用する

少なくとも1年の歴史を持ち、昨年と同じ期間に来ている期間を比較し、調整します。

**年数が少ないので、調整しないようにしましょう。** 季節的なマルチプライヤーは、9ヶ月のデータから発明されたのは、スーツを着ていると推測する。所有者に尋ねる代わりに、彼らは短い歴史よりもより良いシーズンを知っている。 `reference/seasonality.md` 両方のパスをカバーしています。

## ステップ7 — 購入リストを提示

総額と在庫切れのアイテムのカウントをリードします。その後:注文はすぐに、遅くなる、そして判断する余りに小さな歴史を持つもの。

あらゆるラインは、その背後にある数字を運ぶ - 速度、カバーの日、リードタイム、数量、コスト。推論が分単位で承認されるのを見ることができます所有者; 1つは、手で全体のものを再構築することはできません。

買いリストを家アーティファクトスタイル( `../../shared/artifact-style.md`):単額の数字、緊急時のステータスピル(注文今すぐ/注文直近/罰金/返品なしのポイント)、数量とドル合計の注文パネル、それに縛られた現金で遅い移動セクションでソートされた在庫表をレンダリングします。 チャットの要約は、アーティファクトがフル画像で、唯一のものではありません。

## ステップ8 — 承認で、POとベンダーのメールをドラフト

注文を購入して、送金元とベンダーのメールが所有者の名前の下にあるので、両方とも明示的に待つ。

ベンダー、ラインアイテム、および要求する前に合計を状態にします。 所有者のボイスにベンダーメールをドラッグ [共有ボイスプロファイル](../../shared/voice-profile.md) . **プロファイルが存在しない場合は、そのファイルの「サンプルがないとき」指示に従ってください** — 既にサプライヤーに送られた3つのメールを要求します。 彼らがそうでなければ、電子メールの文脈と中立を書き、それが彼らの声ではないと言う。 ベンダー関係の人格を発明してはならない。

Googleカレンダーが接続して、再入荷決定のための再発ブロックを提供します。これは消防訓練よりもリズムとしてはるかに優れています。 承認されたPO文書をここに保管してください。このスキルはそれを所有しています。 QuickBooks または NetSuite に接続された、手 `ap-processor` それぞれのメモ(ベンダー、PO番号、合計、予想日、アカウント、クラス、ジョブ)のコード化されたメモなので、到着時に実際のレコードに対して3方向にマッチする。 `ap-processor` PO を読み、それを生成しません。

## 定休日 定休

決まったものの1ラインで閉じる - 合計購入と実行するアイテム。 次に、その正確なトリガーフレーズで最も関連性の高い次のステップを提供します: "reorder" () `/restock` )所有者がPOSの草案を望んで、終了に終って送信したとき。 「キャッシュ予測」など、ルーターのテーブルから2つまで。 `cash-flow-snapshot` )または「請求書を支払います」( `/pay-the-bills` ). ほとんどの3つのオファーで、すでにこのセッションを辞退したオーナーが1つを繰り返すことはありません。

## 何をすべきか

- **速度、リードタイム、またはストックアウトの日付を発明しないでください。** 少し歴史が表れていないSKUで報告されている。
- **在庫期間をゼロの要求として処理しないで下さい。** 要求を抑え、ダウンストリームをすべて消去します。
- **ゼロベロシティー項目のリオーダーはお勧めしません。** 買い取りを中止する販売手段はなくなり、購入しません。
- **既にインバウンドしているものを割くことなく、リオーダーをサイズしないでください。**
- **歴史の年を経ずに季節性を適用することはありません。** 所有者に代わり依頼する。
- **承認なしにPOまたはベンダーのメールを送らないでください。** 両方ともお金を使うか、良いところを費やす。
- **単位をドルなしで報告しないでください。** オーナーが現金で考える

## 参照ファイル

- `reference/data_sources.md` — 必要なフィールドでShopify、Square、NetSuite、CSVパス
- `reference/velocity_and_reorder.md` — 7/28 日数学、歪み処理、および再オーダーサイジング
- `reference/seasonality.md` 調整するとき、いつ尋ねるのか、そして自分が何をしたかを言うとき
- `reference/po_drafting.md` — 注文構造とベンダーのメール作成
- `reference/gotchas.md` — パレットでベストセラーやベリーキャッシュをストックする間違い

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: inventory-planner
description: >
  Works out what to reorder and when, from what is actually selling: pulls
  sales history and stock on hand from Shopify, Square, NetSuite, or an
  uploaded CSV, computes 7-day and 28-day sales velocity per item, projects a
  conservative stockout date for each, sizes a 60-day reorder quantity, and
  drafts the purchase orders and vendor emails to cover it. Flags the money
  sitting still too — overstock, dead stock, and zero-velocity items, reported
  as slow movers to clear rather than things to buy more of. Seasonality is
  applied where the history supports it and named where it does not. Nothing
  is ordered and no vendor is emailed without approval. Reach for this
  whenever stock comes up — "what do I need to reorder," "am I going to run
  out," "what should I order this month," "we keep running out of filters,"
  "how much cash is sitting in the warehouse," "what is not moving," or "draft
  a PO for my supplier."
---

# Inventory Planner

Buy what sells, before it runs out, and stop buying what doesn't.

Stock is cash the owner already spent. Two things go wrong: running out of the item customers came for, and sitting on a pallet of something nobody wants. Both are visible in the sales history well before they become a problem, which is what this skill reads for.

## Step 1 — Get sales and stock

**Preferred:** Shopify for sales and inventory levels. Square and NetSuite work the same way.

**Fallback, fully supported:** a CSV of sales history plus a stock-on-hand count. Two files, or one with both. This path works with zero connectors and gives the same output. Many businesses count on a clipboard, and that is a legitimate input.

You need, per item: SKU, name, units sold by date, current stock on hand, unit cost, unit price, vendor, and lead time if known. Missing lead time is asked for once and remembered — see `reference/data_sources.md`.

**Say what the count is as of.** A stock figure two weeks old produces a stockout date two weeks wrong.

## Step 2 — Compute velocity, both windows

For every item, compute:

- **7-day velocity** — units per day over the last week. Catches what is happening now.
- **28-day velocity** — units per day over four weeks. The stable baseline.

Both matter, and disagreement between them is information. An item selling three times its 28-day rate this week is either trending or had one bulk order, and those need different responses. `reference/velocity_and_reorder.md` covers how to tell them apart.

Exclude one-off distortions from the baseline where you can identify them: a single wholesale order, a returned batch, a stockout period where the item could not sell. **A period of zero sales because there was no stock is not zero demand**, and treating it as such is how an item gets under-ordered forever.

## Step 3 — Project stockout dates, conservatively

Stockout date is stock on hand divided by the daily velocity you trust least — the higher of the two windows. Being early is cheap; being late loses the sale.

Then compare against lead time. The number that matters is not when it runs out, it is whether there is still time to order:

- **Past the point of no return** — lead time exceeds days of cover. Already going to stock out. Say so plainly.
- **Order now** — cover is within lead time plus a safety buffer.
- **Order soon** — comfortable, but on the next cycle.
- **Fine** — no action.

**Never state a stockout date for an item with no reliable velocity.** New items with two weeks of history and items whose sales were interrupted get flagged as "not enough history," by name.

## Step 4 — Size the reorder

Default target is **60 days of cover plus the lead time**, sized on the **28-day rate** — not on the faster of the two. The stock has to last from the day it lands until the next order lands, so leaving the lead time out runs the item short by exactly that many days every cycle. Then adjust for pack size, minimum order quantity, and what is already on order.

The two rates do different jobs and both get named on the line: the higher one says when it runs out, the 28-day one says how much to buy. Sizing a 60-day order off a one-week spike is how cash ends up in a pallet.

Never size a reorder without subtracting inbound stock. Double-ordering a slow item is how a business ends up with three years of it.

Round to the vendor's pack size and say which direction you rounded. Show the dollar cost of every recommendation — the owner is deciding about cash, not units.

## Step 5 — Handle the items that are not moving

Zero-velocity and very slow items are a separate list with a separate purpose. **They are never reorder candidates.**

- **Zero velocity** — no units in 28 days. Report as a slow mover with the cash tied up in it. **Never compute days of cover for these** — nothing is selling, so nothing is running out, and the number is either an error or nonsense. The one exception is an item inside a season the owner has named, which goes on a dated watch list instead of the clear-out list.
- **Overstock** — more than 120 days of cover. Report the excess units and the dollars.
- **Dead stock** — no movement in 90 days. Suggest clearing, bundling, or discounting.

Total the cash sitting in these. That figure is usually the most surprising number in the whole report and often the most useful one.

## Step 6 — Apply seasonality only where history supports it

With at least a year of history, compare the coming period against the same period last year and adjust.

**With less than a year, say so and do not adjust.** A seasonal multiplier invented from nine months of data is a guess wearing a suit. Ask the owner instead — they know their season better than a short history does. `reference/seasonality.md` covers both paths.

## Step 7 — Present the buy list

Lead with the total dollar amount and the count of items about to stock out. Then: order now, order soon, slow movers, and anything with too little history to judge.

Every line carries the numbers behind it — velocity, days of cover, lead time, quantity, cost. An owner who can see the reasoning approves in a minute; one who cannot rebuilds the whole thing by hand.

Render the buy list as an HTML artifact using the house artifact style (`../../shared/artifact-style.md`): a stockout table sorted by stockout date with mono tabular-nums numerals, urgency status pills (order now / order soon / fine / past the point of no return), a reorder panel with quantities and dollar totals, and a slow-movers section with the cash tied up in it. The chat summary stays — the artifact is the full picture, not the only one.

## Step 8 — Draft POs and vendor emails, with approval

Purchase orders commit money and vendor emails go out under the owner's name, so both wait for an explicit yes.

State the vendor, the line items, and the total before asking. Draft the vendor email in the owner's voice per [the shared voice profile](../../shared/voice-profile.md). **If no profile exists yet, follow that file's "When there is no sample" instruction** — ask for three emails they have already sent a supplier. If they would rather not, write the email plain and neutral and say it is not in their voice. Never invent a personality for someone's vendor relationship.

With Google Calendar connected, offer a recurring block for the restock decision — this works far better as a rhythm than as a fire drill. Keep the approved PO document here — this skill owns it. With QuickBooks or NetSuite connected, hand `ap-processor` the coded memo for each one (vendor, PO number, total, expected date, and the account, class, and job), so the bill three-way-matches against a real record when it arrives. `ap-processor` reads POs; it does not create them.

## Closing offer

Close with one line on what was decided — the total buy and the items about to run out. Then offer the most relevant next step with its exact trigger phrase: "reorder" (`/restock`) when the owner wants the POs drafted and sent end to end. Up to two more from the router's table, such as "cash forecast" (`cash-flow-snapshot`) or "pay the bills" (`/pay-the-bills`). Three offers at most, and never repeat one the owner already declined this session.

## What not to do

- **Do not invent a velocity, a lead time, or a stockout date.** Too little history is reported by SKU, not smoothed over.
- **Do not treat an out-of-stock period as zero demand.** It is suppressed demand and it biases everything downstream.
- **Do not recommend reordering a zero-velocity item.** No sales means stop buying, not buy more.
- **Do not size a reorder without subtracting what is already inbound.**
- **Do not apply seasonality without a year of history.** Ask the owner instead.
- **Do not send a PO or a vendor email without approval.** Both spend money or spend goodwill.
- **Do not report units without dollars.** The owner thinks in cash.

## Reference files

- `reference/data_sources.md` — Shopify, Square, NetSuite, and the CSV path, with required fields
- `reference/velocity_and_reorder.md` — the 7/28-day math, distortion handling, and reorder sizing
- `reference/seasonality.md` — when to adjust, when to ask, and how to say which you did
- `reference/po_drafting.md` — purchase order structure and vendor email drafting
- `reference/gotchas.md` — the mistakes that stock out a bestseller or bury cash in a pallet

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
