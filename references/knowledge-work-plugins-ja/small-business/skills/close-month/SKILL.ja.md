# 月次決算を行う

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/close-month/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/close-month/SKILL.md`

## 定義情報

- 登録名　`close-month`
- 用途　書籍を閉じて、それらを3リンクチェーンとして決定に変える - 月間準備は、すべての接続された決済プロセッサに対してレジャーを再構成し、P&Lの物語、キャッシュフロースナップショットを書き、生のものではなく30/60/90-dayクローズされた数字を予測し、レポート作成者は近いパケットを公開し、配布します。 レジャー(MYOB、Suite、QuickBooks、Xero、または Zoho Books)を要求し、接続時にGusto、PayPal、Ramp、Shopify、Stripeを使用して、ステートメントやCSVアップロードに戻って落ちる。 「月を閉じる」の「月間終了」にトリガは、本を閉じ、「合意する」、または会計士にクローズパケットを送信します。所有者が、収入やマージンが去月に移動した理由を尋ねた場合。 再調整とそのフラグだけを望む所有者、予測なしのリフレッシュとパケット配布、月間限定プリップに直接ルーティング。


月間チェーンを実行します。閉じると、クローズドブックを予測し、公開します。注文は製品です。

引数をパース:
- `--month` (デフォルト:前のカレンダー月) — `YYYY-MM`
- `--save-to` (デフォルト `files` ) — `files` (ドライブ/ワンドライブ), `desktop` , `both`

**レジャーが要求される** — MYOB、NetSuite、QuickBooks、Xero、またはZoho Booksが接続されているのは、ピア( `../../shared/connector-neutrality.md`)です。 誰が到達可能でなければ、停止し、そう言っても。 レジャーなしでの調整は閉じません。 部分的なパケットを作成するのではなく、`month-end-prep`からCSVパスを提供します。 2つのレジャーが接続されている場合は、書籍が閉鎖され、パケットに名前を付けているように尋ねます。

## ステップ1 — クローズと再構成(月間)

実行する `month-end-prep` 対象月は、スタートしてゴールします。

- **で:** 対象月
- **アウト:** 再調整表、フラグが付けられた項目(無分類、疑わしい重複、欠落した領収書)、P&Lの物語、およびクローズパケットXLSXと1ページPDF。
- **ゲート:** `month-end-prep` 's Own Step 6 のサインオフを保持します。所有者は、すべてのフラグされた項目をトリガするか、または明示的にスキップします。

**数字をつかむステップです。** 取引を整理したり、収益を節約したりするチェーンでは、後から何もない。

### ステップ2前のハードゲート

所有者が閉じてから署名したまで、予測を開始しないでください。 言う 普通に何を待っています:

> 「4月は予約がクローズされます。 - 差分が解決する3,200ドル、まだ2つの領収書が欠落しています。 これらの閉鎖した番号を離れてあなたの現金予測を更新するには準備ができましたか?

フラグが付けられたアイテムがまだ開いている場合は、それらを名前を付けて、とにかく予測するかどうかを尋ねます。11の無分類取引に組み込まれた予測は、推測に基づいて構築された見通しであり、所有者は彼らが取得しているかを知ることに値します。

## ステップ2 — クローズドブック(キャッシュフロースナップショット)をオフ

実行する `cash-flow-snapshot` 歴史ある拠点として、再構成月をご使用ください。

- **で:** 定額の月間図1 — 実際のARコレクションのタイミング、実際の固定コストをコード化、実際の決済遅延。
- **アウト:** 自信のバンドと名前付けされたリスクで 30/60/90-day 予測。
- **ゲート:** なし。予報は読まれている。

**注文が重要である理由を出力で言う。** 生本に関する予測は、すべての誤字の費用と一致するすべての決済を継承しています。 閉じた後に実行すると、支払いタイミングの履歴が現実的であり、固定コストの床が正しいことを意味します。 1行は十分です:

> 「この予報は4月の定款に組み込まれています。そのため、回収時期と費用床は、生の登録ではなく、再調整された数字を反映しています。」

予測を移動するクローズな面取りされたものなら、重複したベンダーの手数料が削除され、最終的には決済が一致しました。最後の月の予報に対してデルタを呼び出します。

## ステップ3 — 公開と配布 (report-builder)

実行 `report-builder` パッケージとクローズを配信します。

- **で:** ステップ1、ステップ2からの予測からP&Lの物語とパケット。
- **アウト:** 合併されたクローズパケット — チャットサマリー、その後のワークブック。 定義を保存して、翌月のクローズは同じパックを再び記述せずに公開します。
- **ゲート:** オーナーのドライブに保存は自動です。 **会計士や他人に送信することはできない** — メッセージのドラフト、表示して待機します。

メルゲは、ステープルしません。 パケットは読みます:月が何であるか、書籍は言うもの、次の90日はそれらの本を離れて見ているもの、そしてまだ開いているもの。

例:オクオンコ機械:「4月はUSD 84,200で閉鎖し、38%で保持される。 38%で保持されているマージン。 2つの領収書が顕著である。 30日間の予測は、ミッドポイントでUSD 11,400純である - ローズウッドのUSD 12,400はスイングです。」

## 何をすべきか

- **閉じる前に、予報しないでください。** 注文はチェーンである理由全体です。
- **フラグされた項目をオートフィックスしないでください。** ギャップを表示し、アクションをお勧めし、待ちます。
- **明示的な確認なしに疑わしい重複を削除しないでください。** 両側にレコードの両側を表示
- **数のダウンストリームを休止しないでください。** ステップ1は本を所有しています。後段はそれらを引用します。
- **承認なしで会計士にパケットを送信しないでください。**
- **レジャーなしでは続行しないでください。** 見つかりがなくなったことをカテゴリで言うと、CSVパスを提示します。

## 出力

一つのパラグラフのrecapで終了: 収益とマージン、ギャップはまだ開いている、30日間の予測のミッドポイントとそのトップリスク、ファイルパス。 何かが解決するのではなくスキップされた場合、所有者はそれに戻ることができるので、それをリストしてください。

また、ハウスアーティファクトスタイル( `../../shared/artifact-style.md` )を使用して、統合された HTML のアーティファクトとして 1 つ近くレンダリングします。チャットレキャップとパケットファイルへの追加は、代わりに使用しません。 収益、余白のパーセント、および30日間の予測の中間点は、コンテキストラインと比較して統計タイルです。 調整およびフラグされた項目は、表数の量と列ごとのステータスピル(良好な調整、警告がスキップされ、重要な未解決)を持つテーブルです。 30/60/90予測は独自のパネルを取得します。 オープン項目はページを閉じます。

## 実行後

1行目:月が閉じられ、予報が更新され、パケットが公開されます。その後、最も関連性の高い次のステップは、近くの他の2つで行われます。

- 予報が給与リスクを強調した場合:「給与を稼ぐ」実行 `/plan-payroll` .
- 「お金がもらえるの?」 `invoice-chase` AR では、閉じるだけ確認しました。
- 「週パック、スケジュール通り」が実行 `/report-pack` そのため、これらの数値は再帰します。

マックス3つのオファー。このセッションを低下させ、提供者を繰り返すことはありません。

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: close-month
description: Closes the books and turns them into a decision as a three-link chain — month-end-prep reconciles the ledger against every connected payment processor and writes the P&L narrative, cash-flow-snapshot then refreshes the 30/60/90-day forecast off the newly closed numbers rather than raw ones, and report-builder publishes and distributes the close packet. Requires a ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) and uses Gusto, PayPal, Ramp, Shopify, Square, and Stripe when connected, falling back to statement or CSV uploads. Trigger on "close the month," "month-end," "close the books," "reconcile," "send the close packet to my accountant," or when the owner asks why revenue or margin moved last month. An owner who wants only the reconciliation and its flags, with no forecast refresh and no packet distribution, routes to month-end-prep directly.
---

Run the month-end chain. Close, then forecast off the closed books, then publish. The ordering is the product.

Parse arguments:
- `--month` (default: previous calendar month) — `YYYY-MM`
- `--save-to` (default `files`) — `files` (Drive / OneDrive), `desktop`, or `both`

**A ledger is required** — MYOB, NetSuite, QuickBooks, Xero, or Zoho Books, whichever is connected; they are peers (`../../shared/connector-neutrality.md`). If none is reachable, stop and say so. Reconciliation without a ledger is not a close. Offer the CSV path from `month-end-prep` rather than producing a partial packet. If two ledgers are connected, ask which holds the books being closed and name it in the packet.

## Step 1 — Close and reconcile (month-end-prep)

Run `month-end-prep` for the target month, start to finish.

- **In:** the target month.
- **Out:** the reconciliation table, the flagged items (uncategorized, suspicious duplicates, missing receipts), the P&L narrative, and the close packet XLSX plus one-page PDF.
- **Gate:** `month-end-prep`'s own Step 6 sign-off holds. The owner triages every flagged item — or explicitly skips it — before anything downstream runs.

**This step owns the numbers.** Nothing later in the chain recategorizes a transaction or restates revenue.

### The hard gate before Step 2

Do not start the forecast until the owner has signed off on the close. Say plainly what is waiting:

> "Books are closed for April — USD 3,200 in variances resolved, two receipts still missing. Ready to refresh your cash forecast off these closed numbers?"

If flagged items are still open, name them and ask whether to forecast anyway. A forecast built on eleven uncategorized transactions is a forecast built on a guess, and the owner deserves to know which they are getting.

## Step 2 — Forecast off the closed books (cash-flow-snapshot)

Run `cash-flow-snapshot` using the reconciled month as its historical base.

- **In:** the closed-month figures from Step 1 — actual AR collection timing, actual fixed costs as coded, actual settlement lag.
- **Out:** the 30/60/90-day forecast with confidence bands and named risks.
- **Gate:** none. The forecast is read-only.

**Say why this ordering matters, in the output.** A forecast run on raw books inherits every miscoded expense and every unmatched settlement. Running it after the close means the payment-timing history is real and the fixed-cost floor is right. One line is enough:

> "This forecast is built on April's closed books, so the collection timing and cost floor reflect reconciled numbers — not the raw register."

If the close surfaced something that moves the forecast — a duplicate vendor charge removed, a settlement finally matched — call out the delta against last month's forecast.

## Step 3 — Publish and distribute (report-builder)

Run `report-builder` to package and deliver the close.

- **In:** the P&L narrative and packet from Step 1, the forecast from Step 2.
- **Out:** the merged close packet — chat summary first, then the workbook. Save the definition so next month's close publishes the same pack without being described again.
- **Gate:** saving to the owner's own drive is automatic. **Sending to an accountant or anyone else is not** — draft the message, show it, and wait.

Merge, do not staple. The packet reads: what the month was, what the books say, what the next 90 days look like off those books, and what is still open.

Example, Okonkwo Mechanical: "April closed at USD 84,200, up 6% on March. Margin held at 38%. Two receipts outstanding. The 30-day forecast is USD 11,400 net at the midpoint — Rosewood's USD 12,400 is the swing."

## What not to do

- **Do not forecast before the close is signed off.** The ordering is the entire reason this is a chain.
- **Do not auto-fix a flagged item.** Show the gap, recommend the action, wait.
- **Do not delete a suspected duplicate without explicit confirmation.** Show both records side by side.
- **Do not restate a number downstream.** Step 1 owns the books; later steps cite them.
- **Do not send the packet to an accountant without approval.**
- **Do not proceed without a ledger.** Say what is missing, by category, and offer the CSV path.

## Output

End with a one-paragraph recap: revenue and margin, gaps still open, the 30-day forecast midpoint and its top risk, and the file paths. If anything was skipped rather than resolved, list it so the owner can come back to it.

Also render the merged close as one HTML artifact using the house artifact style (`../../shared/artifact-style.md`) — additive to the chat recap and the packet files, never instead of them. Revenue, margin percent, and the 30-day forecast midpoint are stat tiles with their comparison as context lines; the reconciliation and flagged items are a table with tabular-nums amounts and a status pill per row (good reconciled, warn skipped, critical unresolved); the 30/60/90 forecast gets its own panel; the open-items checklist closes the page.

## After the run

One line: the month is closed, forecast refreshed, packet published. Then the single most relevant next step, with at most two others nearby:

- If the forecast flagged a payroll risk: "can I make payroll" runs `/plan-payroll`.
- "Who owes me money?" runs `invoice-chase` on the AR the close just confirmed.
- "The weekly pack, on schedule" runs `/report-pack` so these numbers recur.

Max three offers. Never repeat an offer the owner declined this session.

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
