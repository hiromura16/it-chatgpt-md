# 在庫を補充する

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/restock/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/restock/SKILL.md`

## 定義情報

- 登録名　`restock`
- 用途　実際に注文決定に販売されているものを有効にし、書籍のすべての方法を取得する - アイテムごとの売上速度と保守的な在庫日数を計算し、注文のサイズをサイズし、購入注文書を草案化し、ベンダーのメールを発行し、その後、請求書が到着したときにPOと一致するように一致するエントリを段階的にします。 それでも座っているお金のフラグも、再注文された代わりにデッドストックがクリアされます。 Shopify、Square、またはアップロードされた販売および在庫CSVで実行し、QuickBooks、GmailまたはM365、カレンダー、NetSuiteで深化します。 承認なしに、POが送信されず、ベンダーはメールが送られません。 オーナーが「注文する必要があるのは何か」「実行する午前」と言ったときに、それを使用してください。「再入荷」と「フィルターから実行し続ける」と「サプライヤーにPOを差し引く」または「倉庫に現金がどれだけ座っているか」。


# 在庫管理

忘れたメールではなく、本の中で2つのスキルをチェーンして、その書籍の端を並べ替える: `inventory-planner` 購入するべきことを決定します。 `ap-processor` 費用がかかるステージ.

このクローズのギャップは小さくて高価です。 再注文は、POが引き落とされ、メールが送信され、その後、どこにも記録されません。 請求額が6週間後に着陸すると、価格や数量が正しいかどうかを誰も伝えることができます。

## ステップ1 - 購入するもの(在庫プランナー)を調べる

呼びます `inventory-planner` .

- **で行く:** Shopify、Square、NetSuite、またはアップロードされたCSVから販売履歴と在庫を手に取ります。
- **出ます:** 7日28日/アイテム、保存料の発行日、米ドルの手数料で60日分の注文、別々のスローオーバーリスト。

`inventory-planner` 数学のすべてを所有しています。2つの速度ウィンドウ、歪み処理、リードタイム比較、季節性ルール。ここでそれをやり直しないでください。

チェーンに名前を付けるのに十分なルールの2つ:

- **ゼロベロシティアイテムは、候補者をリオーダーするものではありません。** 彼らは、それらに縛ら現金で遅い移動体として来ます. 売上は買いを停止しません, 多くを購入しません.
- **在庫期間がゼロにならないようにします。** 需要を抑え、アイテムを永遠にゼロにし、処理する。

**ゲート — 購入リスト。** 発行される前に、合計ドルと在庫切れのアイテムの数を表示します。所有者はリストを承認し、それをトリムするか、または量を変更します。各ラインは速度、カバー日、リードタイム、数量、およびコストを運びますので、再構築の代わりに決定は分かかります。

## ステップ2 — POとベンダーのメール(インベントリープランナー)をドラッグ

承認された行については、 `inventory-planner` ベンダーと電子メールごとに購入注文を書草案し、所有者のボイスに書かれています。

**ゲート — 両方とも、ステップ1から別々に明示的なはいを待ちます。** 購入リストの承認は、注文する内容に同意します。 PO を送金すると、送金してベンダー関係を費やすことになります。 ベンダー、ラインアイテム、およびリクエストする前に合計を状態にします。

接続されていないメールコネクター(GmailまたはMicrosoft 365)が、POとEメールは、所有者が手元に送信するファイルです。 これは完全な結果です。

## ステップ3 — 将来の請求書をレコードに残しておくと、対比できる

ここは違う2つのこと、そしてその技術を身につける事柄が重要である。

**購入注文自体を保ち続ける「在庫プランナー」。** 承認されたPOは、その文書です。ベンダー、ラインアイテム、数量、価格、予想日。それは、ステップ2の所有者に保存され、注文したものの記録です。

**`ap-processor` は、PO ではなくコード化されたメモをとります。** ベンダー、PO番号、合計、予想される日付、アカウント、クラス、および支出のジョブを指す。 `ap-processor` 買い注文は、レジャー内で作成しません。請求書が到着したときに、受取券に対してPOに対する3方向の法案の一致を実行します。 このステップから必要なものは、そのマッチがそれを見るコード化されたレコードです。

- **で行く:** ベンダー、PO番号、合計、予想される日付、およびコーディング。
- **出ます:** ベンダーにファイルされたコード化されたメモ。そのため、6週間の請求書が発行されると、実際に承認したものを調べることができます。

**ゲート — コーディングの承認。** これは `ap-processor` 's の独自のゲートと、ここに保持します。所有者がはい言うまで、レジャーに書かれているものは何もありません、そして何も納税として土地はありません。 **お金は、このコマンドで全て動かない** - 到着のために支払うことは `/pay-the-bills`です。

新規ベンダーにコードが不確実な場合は、 `ap-processor` は推測ではなく尋ねます。 1 つの質問は誤った年を打ち破ります。

レジャーコネクタがなければ、コードされたメモは、インポートファイルとして出てきて、POと一緒に要約します。3方向のマッチは、後で、手作業で、レコードに対して存在します。

## ステップ4 — リズムを作ろう

Ray Okonkwoは、何かが欠落しているとき、彼はチェック部品棚から機械的オフオコンコレクトを実行します, これは常に遅すぎる. Googleカレンダーが接続して, 提供し、所有者が有用な再入荷後 — 再注文決定のためのカレンダーに再発ブロックを置くために.

火のドリルよりもリズムとしてはるかに優れています。一度提供してください。無音、または消毒で、それをドロップします。

## フォールバックパス

セールスCSVと在庫カウントは完全にサポートされる入力です。 多くの企業がクリップボードにカウントし、正当なデータです。 Velocity、株式の日付、リオーダーサイジング、PO、ベンダーメールはすべて同じになります。 本エントリはインポートファイルとなります。

## 何をすべきか

- **承認なしにPOまたはベンダーのメールを送らないでください。** お金は、もう良いところを費やす。
- **購入リストの承認を承認として送るために扱うべきではないです。** 2つの門、二つの決定。
- **ゼロベロシティ項目をリオーダーしないでください。**
- **既にインバウンドしているものを割くことなく、リオーダーをサイズしないでください。** 年々の現金を埋蔵するスローアイテムをダブルオーダー。
- **速度、リードタイム、またはストックアウトの日付を発明しないでください。** 土岐に渡る歴史は、SKUが報告する。
- **お支払いは、こちらからお願いします。** お支払いは、ポイントが段階的に行われます。 `/pay-the-bills` .
- **単位をドルなしで報告しないでください。** 所有者は現金、片ではなく、決定されます。

## 出力

**所有者の保存された出力設定ごとに再オーダープランを渡す — マークダウンファイルへのデフォルトは決してありません。** チェック `## Business context` ブロックの`Output preference` (共有スタイルのガイドルール, `../../shared/artifact-style.md` ):

- **ビジュアルアーティファクト(デフォルト):** 家のスタイルでHTMLページとして計画をレンダリング — 合計は、ドルの鉛スタットタイルとしてコミット, 各SKUは速度と行列をレンダリングします, 在庫日, そして、表数の注文サイズ, そして、すでにインバウンド何かの丸薬. PO文書や作業ファイルとして一緒に任意のインポートファイル, ない秒の成果物.
- **docx / md / ノニオン / キャンバスの好み:** 同じ内容の形式 — DOCX またはマークダウンファイル、コネクター(名前付き宛先、上書きなし)で作成されるノクションページ、または Canva コネクタを介して作成したカンバ ドキュメント (日付に示されている新しいデザイン、テーブルがリストになる)。Notion や Canva が接続されていない場合は視覚的アーティファクトに戻り、理由は言う。
- **スキルのベスト:** ビジュアルアーティファクトを使用する — この出力は、偽りなく買い決定です。

## 実行後

案件が終了し、コードレコードは対決する請求を待っています。 土地に残ったときは、次のステップは「請求書を払います」- `/pay-the-bills` マッチ、現金チェック、支払いゲートを実行します。 近隣:「キャッシュ・予測」( `cash-flow-snapshot` ) 約束された注文が次の60日間に何をするか、そして「月を閉じる」を見るために( `/close-month` ) 期間が終了したとき。 ほとんどの3つでオファーを行い、すでにこのセッションを辞退したオーナーがオファーをスキップします。

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: restock
description: Turns what is actually selling into a reorder decision and gets it all the way into the books — computes sales velocity and conservative stockout dates per item, sizes the reorder, drafts the purchase order and the vendor email, and then stages the matching entry so the bill matches against the PO when it arrives. Flags the money sitting still too, so dead stock gets cleared instead of reordered. Runs on Shopify, Square, or an uploaded sales and stock CSV, and deepens with QuickBooks, Gmail or M365, Calendar, and NetSuite. No PO is sent and no vendor is emailed without approval. Use it when the owner says "what do I need to reorder," "am I going to run out," "restock," "we keep running out of filters," "draft a PO for my supplier," or "how much cash is sitting in the warehouse."
---

# Restock

Chain two skills so reordering ends in the books rather than in a forgotten email: `inventory-planner` decides what to buy, `ap-processor` stages what it will cost.

The gap this closes is small and expensive. The reorder gets figured out, the PO gets drafted, the email gets sent — and then nothing is recorded anywhere, so when the bill lands six weeks later nobody can tell whether the price or the quantity was right.

## Step 1 — Work out what to buy (inventory-planner)

Invoke `inventory-planner`.

- **Goes in:** sales history and stock on hand from Shopify, Square, or NetSuite, or an uploaded CSV of both.
- **Comes out:** 7-day and 28-day velocity per item, conservative stockout dates, a sized 60-day reorder with dollar costs, and a separate slow-mover list.

`inventory-planner` owns all of the math — the two velocity windows, the distortion handling, the lead-time comparison, the seasonality rule. Do not redo any of it here.

Two of its rules matter enough to name in the chain:

- **Zero-velocity items are never reorder candidates.** They come through as slow movers with the cash tied up in them. No sales means stop buying, not buy more.
- **An out-of-stock period is not zero demand.** It is suppressed demand, and treating it as zero under-orders the item forever.

**Gate — the buy list.** Show the total dollars and the count of items about to stock out before anything is drafted. The owner approves the list, trims it, or changes quantities. Every line carries its velocity, days of cover, lead time, quantity, and cost, so the decision takes a minute instead of a rebuild.

## Step 2 — Draft the PO and the vendor email (inventory-planner)

For the approved lines, `inventory-planner` drafts a purchase order per vendor and the email to go with it, written in the owner's voice.

**Gate — both wait for an explicit yes, separately from Step 1.** Approving the buy list is agreeing on what to order. Sending the PO is committing the money and spending the vendor relationship. State the vendor, the line items, and the total before asking.

Without a mail connector (Gmail or Microsoft 365) connected, the PO and the email are files the owner sends by hand. That is a complete outcome.

## Step 3 — Leave a record the future bill can match against

Two different things happen here, and it matters which skill owns which.

**`inventory-planner` keeps the purchase order itself.** The approved PO is its document — vendor, line items, quantities, prices, expected date. It is saved and handed to the owner in Step 2, and that is the record of what was ordered.

**`ap-processor` takes the coded memo, not the PO.** Hand it the vendor, the PO number, the total, the expected date, and the account, class, and job the spend belongs to. `ap-processor` does not create purchase orders in the ledger — it reads them when a bill arrives, to run the three-way match of bill against PO against receiving ticket. What it needs from this step is a coded record sitting where that match will look for it.

- **Goes in:** vendor, PO number, total, expected date, and the coding.
- **Comes out:** a coded memo filed against the vendor, so when the bill lands in six weeks the price and the quantity can be checked against what was actually approved.

**Gate — the coding approval.** This is `ap-processor`'s own gate and it holds here. Nothing is written to the ledger until the owner says yes, and nothing lands as a bill and never as a payment. **No money moves in this command at all** — paying for what arrives is `/pay-the-bills`.

If a code is uncertain on a new vendor, `ap-processor` asks rather than guessing. One question now beats a miscoded year.

Without a ledger connector, the coded memo comes out as an import file and a summary alongside the PO. The three-way match still happens later, by hand, against a record that exists.

## Step 4 — Make it a rhythm

Ray Okonkwo runs Okonkwo Mechanical off a parts shelf he checks when something is missing, which is always too late. With Google Calendar connected, offer once — after a restock the owner found useful — to put a recurring block on the calendar for the reorder decision.

This works far better as a rhythm than as a fire drill. Offer it once. On a no or on silence, drop it.

## Fallback path

A sales CSV plus a stock count is a fully supported input. Many businesses count on a clipboard, and that is legitimate data. Velocity, stockout dates, reorder sizing, the PO, and the vendor email all come out the same. The books entry becomes an import file.

## What not to do

- **Do not send a PO or a vendor email without approval.** One spends money, the other spends goodwill.
- **Do not treat the buy-list approval as approval to send.** Two gates, two decisions.
- **Do not reorder a zero-velocity item.**
- **Do not size a reorder without subtracting what is already inbound.** Double-ordering a slow item buries cash for years.
- **Do not invent a velocity, a lead time, or a stockout date.** Too little history is reported by SKU.
- **Do not pay anything here.** POs are staged, not paid. Payment is `/pay-the-bills`.
- **Do not report units without dollars.** The owner is deciding about cash, not pieces.

## Output

**Deliver the reorder plan per the owner's stored output preference — never default to a markdown file.** Check the `## Business context` block's `Output preference` (shared style guide rule, `../../shared/artifact-style.md`):

- **Visual artifact (the default):** render the plan as an HTML page in the house style — total committed as the lead stat tile in dollars, each SKU a row with velocity, stockout date, and reorder size in tabular-nums, and a pill on anything already inbound. The PO documents and any import file ride along as working files, not second deliverables.
- **docx / md / notion / canva preference:** deliver the same content in that form — a DOCX or markdown file, a Notion page created via the connector (named destination, never overwriting), or a Canva Doc created via the Canva connector (a new design each run, named with the date; tables become lists); fall back to the visual artifact if Notion or Canva is not connected — and say that is why.
- **Best for skill:** use the visual artifact — this output is a buy decision, not prose.

## After the run

The POs are out and a coded record is waiting for the bills to match against. When those bills land, the natural next step is "pay the bills" — `/pay-the-bills` runs the match, the cash check, and the payment gate. Also nearby: "cash forecast" (`cash-flow-snapshot`) to see what the committed orders do to the next 60 days, and "close the month" (`/close-month`) when the period ends. Offer at most three, and skip any offer the owner already declined this session.

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
