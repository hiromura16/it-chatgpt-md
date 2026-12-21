# 税務申告を準備する

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/tax-prep/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/tax-prep/SKILL.md`

## 定義情報

- 登録名　`tax-prep`
- 用途　月間は、本が閉鎖され、最初に再調整されたことを確認し、2つのリンクチェーンとして税材料を用意します。その後、税務-Season-organizerは四半期ごとに見積りを計算したり、年末1099-NECリストとそれらのクローズされた数字から会計パケットを作成したりします。 レジャー(MYOB、NetSuite、QuickBooks、Xero、または Zoho Books)が必要です。接続された際のGusto、PayPal、Stripeを使用してください。 米国連邦税数学;米国非政府のビジネスは、閉鎖したブックパケットを取得します。 CPAのプレプ素材、税務アドバイス、何も提出しません。 「四半期税」、「最寄の税金支払い」、「私はどうか私は取っておくべきか」1099s、「1099-NEC」、「W-9s」、「年末税額の事前払い」 "私の会計士のための準備ができて、私の本を手に入れます" 税務期限が来る示唆する任意のフレーズ、または税法案について心配するネット利益やYTD所得に関する質問。 期間の本を直近に納税制士に納税したコースを閉鎖していると述べた所有者。


税務チェーンを実行します。最初に書籍を書いて、その後の税制品を課します。依存性はオプションではありません。未承諾の本で計算された見積もりは、所有者がIRSに送信する番号です。

引数をパース:
- `--mode` (デフォルト:日付から推論 — 1 月までのデフォルトは `both` 、それ以外の場合は、`quarterly` ) — `quarterly` 、 `1099` 、または `both`
- `--year` (デフォルト:現在の年)

**フラミング:** 「会計士による審査の準備をし、税務相談ではなく」で、すべての成果物を開く。

**レジャーが要求される** — MYOB、NetSuite、QuickBooks、Xero、またはZoho Booksが接続されている( `../../shared/connector-neutrality.md`)。 一つなく、P&Lのエクスポートとペイリーレベルの支払いエクスポートを始めましょう。

**ステップ1の前に国を確認してください。** フィードバック `Country` から まで `## Business context` ブロック (block) `../../shared/currency-and-locale.md` )。 ステップ2の税数学は米国連邦です。 米国に事業がない場合、その1行で言うと、ステップ1を実行して、本は閉鎖され、所有者は米国の見積りまたは1099リストの代わりに会計士のためのクローズドブックパケットを渡します。 米国計算を実行しないでください。

**接続時に、読み書きして、必要な価値のあるものを追加することで、** 費用の負担
受領なし。見積りと合計とカウントする表面 — 未保証
控除は会計士が最初に尋ねる項目であり、今よりも見つけることは安いです
4月1日

## ステップ0 — モードの確認

`--mode`が与えられていない場合は、1行で推論モードを記述して、所有者がリダイレクトしてみましょう。 「それは1月下旬です。だから私はQ4の見積もりと1099リストの両方を用意します。 何か違うものをご希望ですか? 発見インタビューを実行しないでください - 所有者は/tax-prepをタイプしました。

## ステップ1 — 書籍の初回(月間)

実行する `month-end-prep` 期間を超えて税制上の仕事は、最終四半期を通して年〜日付によって異なります `quarterly` , のための完全な税の年 `1099` .

**再閉鎖する前に確認します。** スコープの毎月が閉じられているかどうか確認 — 再調整、オープンフラグドアイテム、パケット生成なし。

- **既に閉鎖** → 確認のみ。 調整のスタンドを確認し、閉じた後に投稿されたものを確認し、「6月～3月は既に閉鎖され、まだ解約されます。 見積もりに移動」と1行で、所有者が先週を終えた月のクローズを完全に実行しないでください。
- **定休日なし** → 開いている期間のクローズを実行します。 `month-end-prep` 's Own Step 6 サインオフゲートを保持します。
- **一部休館** → 開いている月だけを閉じて、残りを確認します。

**で:** スコープ内の期間。 **アウト:** YTD 純利益を調節し、ベンダーと契約者支払いの詳細を再調整し、まだ解決されていないもののリスト。

### 階段2前のゲート

スコープ内の本が解決するまでは何も計算しないでください。アイテムがまだ開いている場合は、それらが何であるかを税務番号に言う:

> 「11の取引はまだ非分類され、合計USD 6,800。 これらがコード化されるまで、見積りは、約USD 1,500でオフすることができます。 それらを分類するか、または私に進むように教えて、私は仮定としてそれを述べます」

オーナーがとにかく進むと、それは、譲渡可能ではなく、その代名詞となる。

## ステップ2 — 税制品(税金・季節制機)

選択したモードでは、ステップ1の調整された数字のみを使用して`tax-season-organizer`を実行します。

- **で:** クローズド・ブックYTD純利益(四半期パス)または受取人レベルの支払い詳細(1099パス)を見直します。
- **アウト:** 期限と全額の仮定表、またはW-9ステータスと欠落したW-9アクションリストを含む1099-NEC候補リストによる推定支払いの内訳
- **ゲート:** パケットを生成するのはどれも。何もファイルされていない。

モードが実行されると、最初に1099のプリプを実行します。初期の期限でアクションアイテムを生成し、四半期ごとの推定値です。

数字がどこから来たのかを言う:「この推定は、生のレジスタではなく6月30日までにクローズドブック上に構築されています。」と、その文章は、チェーンが実行する価値があるものです。

例:「オクオンクオ機械:Q3見積り:USD 7,240、9月15日。6月クローズでUSD 92,000 YTDネット上に構築された。22%ブラケットと単独の預言者を仮定して、会計士との両方を確認します」

## 何をすべきか

- **不一致の本を解約した税番号を計算しないでください。** チェーンの理由は、すべてです。
- **既に休館日が過ぎる月を休むことはしないでください。** 確認して、移動します。
- **税務相談は行いません。** 出力は、CPA のプリップ素材で、ヘッダに記述します。
- **想定を隠さない。** ブラケット、ビジネスタイプ、除外された州税、控除は適用されません。これらすべてをリストして、会計士はレバーを持っています。
- **自動的に受取人をマージしないでください。** 「ヨハネ・スミス」と「ジョン・A・スミス」が人間のために主力化
- **何もファイルしないで、**

## 出力

**所有者の保存された出力設定ごとに会計パケットを渡す — マークダウンファイルへのデフォルトは決してありません。** チェック `## Business context` ブロックの`Output preference` (共有スタイルのガイドルール, `../../shared/artifact-style.md` ):

- **ビジュアルアーティファクト(デフォルト):** パケットカバーを、家のスタイルでHTMLページとしてレンダリングします。その期限、仮定テーブル、および会計チェックリストの先頭の日付でリードスタットタイルとしての見積もりです。非税務上の行で開きます。パケットは、フォーマットを保持します。
- **docx / md / ノニオン / キャンバスの好み:** 同じ内容の形式 — DOCX またはマークダウンファイル、コネクター(名前付き宛先、上書きなし)で作成されるノクションページ、または Canva コネクタを介して作成したカンバ ドキュメント (日付に示されている新しいデザイン、テーブルがリストになる)。Notion や Canva が接続されていない場合は視覚的アーティファクトに戻り、理由は言う。
- **スキルのベスト:** ビジュアルアーティファクトを使用する — この出力は、会計士に行く前に所有者のレビューページです。

会計士の次のステップチェックリストで終了: W-9 を収集する欠落, 確認する前提, 数字を移動することができるブック項目を開く, ヒットする期限.

それから、もう1つの短い閉じる:パケットは会計士のために準備が整っており、閉鎖した本の上に構築されています。 自然次のステップは「キャッシュ予測」です。 `cash-flow-snapshot` は、その期限に推定された支払いがクリアかどうかを示しています。 また、近隣:「月を閉じる」(1 `/close-month` )は、次の四半期の調整された数値の推定値を維持し、「報告を作った」( `report-builder` )を追跡して、時間とともに税額のセットを追跡します。 ほとんどの3つでオファーを行い、すでにこのセッションを辞退したオーナーがオファーをスキップします。

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: tax-prep
description: Prepares tax materials as a two-link chain — month-end-prep confirms the books are closed and reconciled first, then tax-season-organizer calculates the quarterly estimated payment or builds the year-end 1099-NEC list and accountant packet from those closed numbers. Requires a ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books); uses Gusto, PayPal, and Stripe when connected, else CSV upload. US federal tax math; a non-US business gets the closed-books packet. Prep material for a CPA, never tax advice, nothing filed. Trigger on "quarterly taxes," "estimated tax payment," "how much should I set aside," "1099s," "1099-NEC," "W-9s," "year-end tax prep," "get my books ready for my accountant," any phrasing that suggests a tax deadline is coming, or a question about net profit or YTD income that sounds like worry about a tax bill. An owner who says the period's books are already closed routes to tax-season-organizer directly.
---

Run the tax chain. Books first, then tax materials. The dependency is not optional — an estimate calculated on unreconciled books is a number the owner will send to the IRS.

Parse arguments:
- `--mode` (default: infer from the date — Oct through Jan defaults to `both`, otherwise `quarterly`) — `quarterly`, `1099`, or `both`
- `--year` (default: current year)

**Framing:** open every deliverable with "Prepared for review by your accountant — not tax advice."

**A ledger is required** — MYOB, NetSuite, QuickBooks, Xero, or Zoho Books, whichever is connected (`../../shared/connector-neutrality.md`). Without one, ask for a P&L export and a payee-level payment export before starting.

**Check the country before Step 1.** Read `Country` from the `## Business context` block (`../../shared/currency-and-locale.md`). The tax math in Step 2 is US federal. If the business is not in the US, say so in one line, run Step 1 so the books are closed, and hand the owner the closed-books packet for their accountant in place of a US estimate or 1099 list. Do not run the US calculation.

**Expensify, when connected, is read-only and adds one thing worth having:** the expenses with
no receipt attached. Surface that total and count alongside the estimate — an unsubstantiated
deduction is the item the accountant will ask about first, and it is cheaper to find now than
in April.

## Step 0 — Confirm the mode

If `--mode` was not given, state the inferred mode in one line and let the owner redirect: "It's late January, so I'll prepare both the Q4 estimate and your 1099 list. Want something different?" Do not run a discovery interview — the owner typed /tax-prep.

## Step 1 — Books first (month-end-prep)

Run `month-end-prep` over the periods the tax work depends on: year-to-date through the last completed quarter for `quarterly`, the full tax year for `1099`.

**Verify before you re-close.** Check whether each month in scope is already closed — reconciled, no open flagged items, packet produced.

- **Already closed** → verify only. Confirm the reconciliation stands, confirm nothing was posted after the close, and say so in one line: "March through June are already closed and still reconcile. Moving to the estimate." Do not re-run the full close on a month the owner finished last week.
- **Not closed** → run the close for the open periods. `month-end-prep`'s own Step 6 sign-off gate holds.
- **Partially closed** → close only the open months and verify the rest.

**In:** the periods in scope. **Out:** reconciled YTD net income, reconciled vendor and contractor payment detail, and a list of anything still unresolved.

### The gate before Step 2

Do not calculate anything until the books in scope are settled. If items are still open, say what they are and what they do to the tax number:

> "Eleven transactions are still uncategorized, totalling USD 6,800. Until those are coded, your estimate could be off by roughly USD 1,500 either way. Categorize them, or tell me to proceed and I'll state it as an assumption."

If the owner proceeds anyway, that becomes a stated assumption in the deliverable — not a footnote.

## Step 2 — Tax materials (tax-season-organizer)

Run `tax-season-organizer` in the chosen mode, using only Step 1's reconciled figures.

- **In:** closed-books YTD net income (quarterly path) or reconciled payee-level payment detail (1099 path).
- **Out:** the estimated-payment breakdown with due date and full assumptions table, or the 1099-NEC candidate list with W-9 status and the missing-W-9 action list — or both.
- **Gate:** none for producing the packet. Nothing is filed, ever.

When both modes run, do 1099 prep first — it generates the action items with the earliest deadline — then the quarterly estimate.

Say where the number came from: "This estimate is built on closed books through June 30, not the raw register." That sentence is what makes the chain worth running.

Example, Okonkwo Mechanical: "Q3 estimate: USD 7,240, due September 15. Built on USD 92,000 YTD net through the June close. Assumes a 22% bracket and sole proprietorship — confirm both with your accountant."

## What not to do

- **Do not calculate a tax number off unreconciled books.** That is the entire reason this is a chain.
- **Do not re-close a month that is already closed.** Verify it and move on.
- **Do not give tax advice.** Every output is prep material for a CPA and says so in its header.
- **Do not hide an assumption.** Bracket, business type, excluded state taxes, deductions not applied — list them all so the accountant has the levers.
- **Do not merge payees automatically.** "John Smith" and "John A. Smith" get flagged for a human.
- **Do not file anything, ever.**

## Output

**Deliver the accountant packet per the owner's stored output preference — never default to a markdown file.** Check the `## Business context` block's `Output preference` (shared style guide rule, `../../shared/artifact-style.md`):

- **Visual artifact (the default):** render the packet cover as an HTML page in the house style — the estimate as the lead stat tile with its due date, the assumptions table, and the accountant checklist as rows. Open with the not-tax-advice line. The packet documents themselves keep their formats.
- **docx / md / notion / canva preference:** deliver the same content in that form — a DOCX or markdown file, a Notion page created via the connector (named destination, never overwriting), or a Canva Doc created via the Canva connector (a new design each run, named with the date; tables become lists); fall back to the visual artifact if Notion or Canva is not connected — and say that is why.
- **Best for skill:** use the visual artifact — this output is a review page for the owner before it goes to the accountant.

End with a next-steps checklist for the accountant: missing W-9s to collect, assumptions to verify, open book items that could move the number, and the deadlines to hit.

Then one short close: the packet is ready for the accountant, built on closed books. The natural next step is "cash forecast" — `cash-flow-snapshot` shows whether the estimated payment clears on its due date. Also nearby: "close the month" (`/close-month`) to keep the next quarter's estimate on reconciled numbers, and "build me a report" (`report-builder`) to track the tax set-aside over time. Offer at most three, and skip any offer the owner already declined this session.

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
