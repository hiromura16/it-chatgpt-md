# 確定申告期の資料を整理する

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/tax-season-organizer/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/tax-season-organizer/SKILL.md`

## 定義情報

- 登録名　`tax-season-organizer`
用途
  オーナーの会計士に税務申告書を提出し、税務相談は行いません。
  米国連邦税; 非米国事業は、代わりに、その閉鎖したブックパケットを取得します。 2
  モード: (1) 四半期に、イットドの純利益から推定される税(MYOB、
  NetSuite、QuickBooks、Xero、または Zoho Books。 (2) 年末1099 準備、スキャン
  請負業者のためのレジャー、ペイパル、およびストライプはUSD 600以上を支払いました
  未就航W-9フラグを持つ1099-NECリスト。

  税務上の経路は、書籍が確認した/tax-prepに最初に要求されます。
  クローズドとこのスキルを実行する前に再調整. このスキルを直接使用
  所有者が、期間の本が既に閉鎖されていると述べたときだけ:「本は
  閉幕、今は1099年代に「四半期を経って閉鎖を予測する」
  数値、"または"契約者W-9リストを省略する"。


# 税制シーズン 主催者

> **フラミング:** この技術は、CPA のプリップ材料を生成します。, 税務アドバイスではありません. そう初期に言う
> 会計士が調整できるので、すべての仮定を明示的に状態にします。

## クイックスタート

ユーザーが必要とするモードを決定し、関連するデータをプルし、計算またはコンパイルします。
会計士が直接働ける構造化された文書を届けます。

``````text
利用者:「この四半期の推定税金を借りる」
→ QuickBooks から YTD P&L を引っ張る
→ 推定連邦所得税を計算する + SE税
→ 今年はすでに決済を請け負う
→ 記載された期限と仮定により、Q固有の金額を表示
→ 出力:「6月16日(金)の見積もりQ2決済:USD X — 下記の全割込み参照」

ユーザ:「1099sを送らなければならない」
→ クイックブック+ペイパル+ストライプからすべての契約者/ベンダーの支払いを引き出します
→ 請負業者の支払済≥USD 600 YTDを識別して下さい
→ フラグレコードがW-9 / EINを欠落
→ 出力: 1099-NEC候補リスト+W-9のアクションリスト
``````

## ステップ0 - 最初に国をチェックする

以下は、 **米国連邦税** : 自営業税、連邦ブラケット表、1099-NECおよびW-9。モードを選ぶ前に、読みます `Country` から まで `## Business context` ブロック(ルール: `../../shared/currency-and-locale.md` ). 不在の場合, お願い.

- **US** → モードを決定し続けます。
- **その他** → つまり、アメリカ連邦の税金のために建てられている「四半期推定と1099パス」の1行で米国数学を停止します。あなたの本は英国にあるので、米国の見積もりではなく会計士に準備されたクローズド・ブックのパケットがもらえます」* それからスコープ内の期間は`/close-month`を提供します。非米国事業で米国の計算を実行し、一般的な見積りとして1つを返さない。

出力の金額は、ビジネスの通貨コードです。USD 600ラインは米国法で、そのように名付けられます。

## モードを決定

ユーザーのメッセージとコンテキストを読んで、どのパスが適用されるかを決めます。

- **四半期決算** — キーワード: 推定支払い、四半期ごとの税金、片側の設定方法、安全な港 Q1/Q2/Q3/Q4
- **年末 1099 準備** — キーワード: 1099, 1099-NEC, 年末, 請負業者, W-9, 送信 1099s, ファイル 1099s
- **結合される** — 一部のユーザーは「年末サマリー」を尋ね、両方が必要です。四半期末に実行し、1099のプレップを最初に実行して、最もアクションアイテムを駆動します。

意図が曖昧な場合は、「この四半期の税金の支払いを調べているか、契約者のために1099sの準備しているのか」と尋ねてください。

---

## パス1:四半期の推定税

### 1. YTD の財務を引っ張って下さい

接続されたレジャー(MYOB、NetSuite、QuickBooks、Xero、または Zoho Books - ピア、/ `../../shared/connector-neutrality.md` ) 最近完了した四半期の最終日を通して、現在の年の1月から利益と損失の報告を引っ張る。 キャプチャ:
- **総収入**(総所得)
- **費用合計**(運用費、COGS等)
- **純正所得** = 収入 - 費用

レジャーが接続されていない場合は、ユーザにCSVとしてP&Lをアップロードするか、キー番号を貼り付けるようにしてください。レジャーごとのフィールド名とクエリのアプローチについては、[reference/connector-queries.md](reference/connector-queries.md)を参照してください。

### 2. 事前の支払いを依頼する

計算する前に、次のように尋ねます:「今年度は、予想される税金で既に支払った金額はいくらですか?」ユーザーがわからない場合は、総責任を計算します。支払い自体を割ったり、会計士に確認したりできます。

### 3. 推定責任の計算

出力に含める必要があります全数学と仮定テーブルについては[reference/calculation-assumptions.md](reference/calculation-assumptions.md)を参照してください。

**まずは、年単位で統一します。** 数学は、YTDではなく、計画された正年純利益で実行されます。
`annualized net = YTD net ÷ months elapsed × 12` . 両方表示, ラベル付き. 季節限定
業務:ストレートライニングではなく、お尋ねください。

ショートバージョン、6つのステップがすべて実行 **年間単位** 純利益:
1. **消費税** = 年間純利益×0.9235×0.153(その後、それを半減算して収入を相殺)
2. **調整された網** = 年毎の純利益 − (SE税・2)
3. **連邦所得税** = ユーザーのビジネスタイプと推定年収(デフォルトは22%で、ユーザーがブラケットに指示しない限り)、ブラケットレートを適切に適用します。
4. **年間総責任** = 連邦所得税 + SE税
5. **四半期の支払い** = (前払いの1年責任を負う)÷四半期はまだ先
6. **安全な港の点検** 利用者が前年税(前年100%、またはAGIが150kの場合110%)に対して確認すべきかどうかに注意

**期限が未払いの場合** 、それの名前をつけ、捕獲物を自身の上に示して下さい
行、次の支払いとは別々にします。 罰則と関心は会計士の旗に行く
応募者は、決してお見積もりをしません。残った四半期がない場合、返品によるものです。

### 4. 状態の仮定は出力をおよび渡します

セクションごとに文書構造が完全に整っている
[reference/output-formats.md](reference/output-formats.md).

交渉できない2つのこと: **ヘッダーに納税年が表示されます**および
**想定セクションでは、すべての仮定を一覧表示** — ブラケットレート、ビジネス構造、状態
除かれる税、控除されたSEの半分および控除は適用されません。会計士は調節します
それらのレバーから、その1つのアウトコストを削減する。

---

## パス2:年末1099準備

### 1. 契約者全員の支払いをすべてのソースから引き出す

税単位で1. **個人の支払いやサービスのためのビジネス**の接続されたソースをそれぞれ問い合わせます。商品、払い戻し、または内部送金の支払いは含まれません。

**レジャー — ライブコネクタを最初に試し、CSVエクスポートに戻します。** クイックブック
ペイアウトなしでカテゴリレベルの合計だけを返すことができる, 必要な場合
Vendor でトランザクションリストをエクスポートするユーザ。Xeroは、連絡先による請求書と支払いを供給します。
米国組織の1099レポート要約。 検出ロジック、正確な単語
と尋ね、レジャーごとの列マッピングは
[reference/connector-queries.md](reference/connector-queries.md).

**ペイパル:** 送金された「商品&サービス」をすべて引きます。注記: PayPalは、所有する1099-Kを閾値上にある業者に発行します。これらは出力中に別々にフラグを立てて、会計士が1099-NECが必要かどうかを判断できます。

**ストライプ:** 外部のパーティに行われた全ての転送/支払いを引き出します。 PayPal と同じ1099-K の洞窟は適用されます。

**スクエア:** コネクターを介して外部のパーティーへの支払いは保持されません(支払いは所有者の銀行に行く; 請負業者の支払いは、それが到達していない正方形のペイロールにあります)。 それを無声にドロップするよりも貢献するために何もソースとして名前を付けてください。 1099-Kノートは、ビジネスの自身の領収書に適用されます。 詳細 で [reference/connector-queries.md](reference/connector-queries.md).

**デスクトップ/CSV:** ユーザーがCSVを直接アップロードする場合(QuickBooksエクスポートを経由しない)、マップ列:ペイリー名、金額、日付、支払方法、EIN/SSNステータス。

### 2. ペイリーによるアグレゲート

個々の事業体や企業によるソースと総支払いを組み合わせる。名前(「ジョン・スミス」と「ジョン・エイ・スミス」の腕時計)で重複し、自動マージではなく、人間のレビューを複製する可能性がある。

### 3. USD 600のしきい値を適用して下さい

- **1099-NECの旗:** 有料サービス(請負業者、フリーランサー、コンサルタント)の600ドル
- **1099-MISC の旗:** 支払われた保険料は、600米ドル(家賃、手数料、賞品/賞品)を支払った。
- **閾値アラート:** 受取人 支払ったUSD 400-USD 599 — しきい値に近い、会計士は確認したい

法人(株式会社、CまたはS社として課税されるLLC)は、一般的に1099-NECを必要としません。会計確認の旗はこれに注意してください。

### 4. W-9 ステータスの確認

各フラグドペイは、W-9 / EINがレジャーのファイルにあるかどうかに注意します。 マークとして:
- ✅ W-9 ファイル(レジャーのベンダーやコンタクトレコードに記録されたEIN/SSN)
- ⚠️ ミス — W-9 ファイルではなく、ファイリング前に収集する必要があります
- 未知の — 利用可能なデータから判断することはできません

### 5. 1099 のプレップのパッケージを渡して下さい

セクションごとに構成される全セクション構造はあります
[reference/output-formats.md](reference/output-formats.md).

ほとんどの重量を運ぶ部品: **行方不明W-9 アクションリスト**、それらブロックのために
出願と期限は1月31日、 **支払プロセッサのノート** です。
PayPalまたはStripeのみで支払われた契約者はすでに1099-Kおよび
会計士は1099-NECが必要とするかどうかを判断しなければなりません。

---

## ガードレール

- **消費税は、毎年の出力で表記します。** ブラケット、賃金ベース、および期限
  [reference/calculation-assumptions.md](reference/calculation-assumptions.md) は、
  **2025 数字** . 別の年を準備: 数字を表示する前に、大声で言う
  その後、IRS.govから現在の図を引用するか、所有者に尋ねます。 **ブラケットを発明しないでください。
  賃金ベース、または期限。**
- **税務相談は行いません。** 配信可能なすべての機能が「会計士によるレビューの準備 — 税務アドバイスではなく」です。チャットだけでなく、ドキュメントヘッダーに含めます。
- **あらゆる前提条件を状態にして下さい。** 22%ブラケットを想定した場合、そうとします。 状態の税金を除外した場合は、その旨を明記してください。 会計士は調整します。 レバーを当てます。
- **送金者を自動でマージしないでください。** 人間のレビューのために重複する可能性があるフラグ。
- **何もファイルしません。** 出力はプレップ材料です。 ファイリングはスコープ外です。
- **法人の免除は、判断コールです。** 注意:自動除外は行いません。
- **契約者の SSN や銀行口座、カード番号をコピーしてはならない** パケット、チャット、またはレンダリングされたページで。 1099 のビジネス EIN は 1 つの設計例外 ( `../../shared/personal-data.md` ) です。

## より多くのソース

- **ガスト** — 実際に実行される給与:賃金、保留期間、および契約者支払い。この両モードは、四半期ごとに推定値が支払額で推測しなくなり、1099の事前入金は、既に提出したGustoに対して契約者の支払いを解除することができます。Gustoショーがすでにペイリーのために発行された1099が、二重準備ではなくフラグを立てるようになりました。
- **サインイン** — 四半期パスのP&L; ペイリストの連絡先による請求書と支払い; そして、米国組織にとって、1099は、Path 2の予想される出力である要約を1つの読み取りで報告します。 `reference/connector-queries.md` .
- **ランプ、費用** — カードの支出と四半期の控除側のための費用の詳細, ベンダーの支払い詳細が確認するのに役立ちます 1099 リストが完了します。. Expensifyのレシートフィルタは、サブスタンテーションを生き残ることはありません経費を見つけます, これは、会計士がファイリングする前に最も望んでいるフラグです.
- **MYOB** — MYOBの店舗のみ、P&L。 読むだけ、3つの財務年の歴史、 **請負業者やベンダーのペイリーの詳細なし** — 四半期の推定値に送り、1099 個のプレップでプレーしません。

同じ税数学、同じ会計パケット。より多くのソース、状態への仮定。

## 出力

**所有者の保存された出力設定ごとに見積もりまたは1099パッケージを渡す — マークダウンファイルへのデフォルトは決してありません。** チェック `## Business context` ブロックの`Output preference` (共有スタイルのガイドルール, `../../shared/artifact-style.md` ):

- **ビジュアルアーティファクト(デフォルト):** 家のスタイルでHTMLページとしてまとめます。 リードスタットタイル、仮定テーブル、各丸太の行数と期限が上にあるW-9を欠落させると推定値または1099カウントです。 開いては、税制上の行で開きます。 会計文書自体は構造を維持します `reference/output-formats.md` .
- **docx / md / ノニオン / キャンバスの好み:** 同じ内容の形式 — DOCX またはマークダウンファイル、コネクター(名前付き宛先、上書きなし)で作成されるノクションページ、または Canva コネクタを介して作成したカンバ ドキュメント (日付に示されている新しいデザイン、テーブルがリストになる)。Notion や Canva が接続されていない場合は視覚的アーティファクトに戻り、理由は言う。
- **スキルのベスト:** ビジュアルアーティファクトを使用する — この出力は、会計処理の文書を上回るステータスページです。

## パケットの後に

会計士の手元に、お見積もりまたは1099パッケージが記載されていると仮定します。 自然次のステップは「月を閉じる」です。 `/close-month` は、生のレジスタではなく、再構成された数値で実行される次の推定値を保持します。 また、近隣:「キャッシュ・予測」( `cash-flow-snapshot`)は、その期限に支払いがクリアされ、コレクションがカバーする必要がある場合、「お金が借りる」( `invoice-chase` )。 ほとんどの3つでオファーを行い、すでにこのセッションを辞退したオーナーがオファーをスキップします。

## 参照ファイル

- [reference/calculation-assumptions.md](reference/calculation-assumptions.md) — フルな税数学、2025ブラケットテーブル、SEの税制上、YTD-vs-annualized、見逃された四半期
- [reference/output-formats.md](reference/output-formats.md) — 四半期のまとめと1099パッケージのドキュメント構造
- [reference/connector-queries.md](reference/connector-queries.md) — それぞれのレジャー(MYOB、NetSuite、QuickBooks、Xero、Zoho Books)、ペイパル、スクエア、およびストライプからデータを抽出する方法
- [reference/gotchas.md](reference/gotchas.md) — 一般的な故障モードのよい/悪いパターン
- [reference/examples/quarterly-estimate.md](reference/examples/quarterly-estimate.md) — 四半期の見積もり例
- [reference/examples/year-end-1099.md](reference/examples/year-end-1099.md) — 年始1099件例

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: tax-season-organizer
description: >
  Prepares tax-season materials for the owner's accountant, not tax advice.
  US federal tax; a non-US business gets its closed-books packet instead. Two
  modes: (1) quarterly estimated tax from YTD net income in the ledger (MYOB,
  NetSuite, QuickBooks, Xero, or Zoho Books); (2) year-end 1099 prep, scanning
  the ledger, PayPal, and Stripe for contractors paid over USD 600 into a
  1099-NEC list with missing W-9 flags.

  Any tax request routes first to /tax-prep, which confirms the books are
  closed and reconciled before running this skill. Use this skill directly
  only when the owner says the period's books are already closed: "books are
  closed, now do the 1099s," "run the quarterly estimate off the closed
  numbers," or "just the contractor W-9 list."
---

# Tax Season Organizer

> **Framing:** This skill produces prep material for a CPA, not tax advice. Say so early
> and state every assumption explicitly so the accountant can adjust.

## Quick start

Determine which mode the user needs, pull the relevant data, calculate or compile,
and deliver a structured document the accountant can work from directly.

```
User: "what do I owe for estimated taxes this quarter?"
→ Pull YTD P&L from QuickBooks
→ Calculate estimated federal income tax + SE tax
→ Subtract payments already made this year
→ Show Q-specific amount due with due date and assumptions stated
→ Output: "Estimated Q2 payment due June 16: USD X — see full breakdown below"

User: "I need to send out 1099s"
→ Pull all contractor/vendor payments from QuickBooks + PayPal + Stripe
→ Identify contractors paid ≥ USD 600 YTD
→ Flag records missing W-9 / EIN
→ Output: 1099-NEC candidate list + missing W-9 action list
```

## Step 0 — Check the country first

Both paths below are **US federal tax**: self-employment tax, the federal bracket table, 1099-NEC and W-9. Before choosing a mode, read `Country` from the `## Business context` block (rule: `../../shared/currency-and-locale.md`). If it is absent, ask.

- **US** → continue to Determine mode.
- **Anything else** → say so in one line and stop the US math: *"The quarterly-estimate and 1099 paths here are built for US federal tax. Your books are in the UK, so I'll get your closed-books packet ready for your accountant instead of a US estimate."* Then offer `/close-month` for the periods in scope. Do not run a US calculation on a non-US business, and do not relabel one as a generic estimate.

Every amount in the output is in the business's currency code; the USD 600 line is US law and is named as such.

## Determine mode

Read the user's message and context to decide which path applies:

- **Quarterly estimate** — keywords: estimated payment, quarterly taxes, how much to set aside, safe harbor, Q1/Q2/Q3/Q4
- **Year-end 1099 prep** — keywords: 1099, 1099-NEC, year-end, contractors, W-9, send 1099s, file 1099s
- **Combined** — some users will ask "year-end summary" and need both. Run quarterly last; run 1099 prep first since it drives the most action items.

If the intent is ambiguous, ask: "Are you looking at your estimated tax payment for this quarter, or are you preparing 1099s for your contractors — or both?"

---

## Path 1: Quarterly estimated tax

### 1. Pull YTD financials

Use the connected ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books — peers, per `../../shared/connector-neutrality.md`) to pull a Profit & Loss report from January 1 of the current year through the last day of the most recently completed quarter. Capture:
- **Gross revenue** (total income)
- **Total expenses** (operating expenses, COGS, etc.)
- **Net ordinary income** = revenue − expenses

If no ledger is connected, ask the user to upload a P&L as CSV or paste the key numbers. For field names and query approach per ledger, see [reference/connector-queries.md](reference/connector-queries.md).

### 2. Ask about prior estimated payments

Before calculating, ask: "How much have you already paid in estimated taxes so far this year?" If the user doesn't know, note that you'll calculate total liability — they can subtract payments themselves or check with their accountant.

### 3. Calculate estimated liability

See [reference/calculation-assumptions.md](reference/calculation-assumptions.md) for the full math and the assumptions table you must include in output.

**First, annualize.** The math runs on projected full-year net profit, not YTD:
`annualized net = YTD net ÷ months elapsed × 12`. Show both, labeled. Seasonal
business: ask rather than straight-lining.

Short version, all six steps running on **annualized** net profit:
1. **SE tax** = annualized net profit × 0.9235 × 0.153 (then halve it — the deductible half offsets income)
2. **Adjusted net** = annualized net profit − (SE tax / 2)
3. **Federal income tax** = apply the bracket rate appropriate to the user's business type and estimated annual income (default to 22% unless the user tells you their bracket; note this assumption explicitly)
4. **Total annual liability** = federal income tax + SE tax
5. **Quarterly payment** = (total annual liability − payments made) ÷ quarters still ahead
6. **Safe harbor check** — note whether the user should verify against prior-year tax (100% of prior year, or 110% if AGI > USD 150k)

**If a due date has already passed unpaid**, name it and show the catch-up on its own
line, separate from the next payment. Penalty and interest go to the accountant — flag
that they apply, never estimate them. With no quarters left, it is due with the return.

### 4. State assumptions and deliver output

The full section-by-section document structure is in
[reference/output-formats.md](reference/output-formats.md).

Two things that are not negotiable: the **tax year appears in the header**, and the
**Assumptions section lists every assumption** — bracket rate, business structure, state
taxes excluded, deductible SE half, and the deductions not applied. The accountant adjusts
from those levers, so leaving one out costs them a rebuild.

---

## Path 2: Year-end 1099 prep

### 1. Pull contractor payments from all sources

Query each connected source for **all payments made to individuals or businesses for services** in the tax year. Do not include payments for goods, refunds, or internal transfers.

**The ledger — try the live connector first, fall back to a CSV export.** QuickBooks
may return only category-level totals with no payee breakdown, in which case you need the
user to export a Transaction List by Vendor. Xero supplies bills and payments by contact,
and a 1099 report summary for US organisations. The detection logic, the exact wording to
ask with, and the column mapping per ledger are in
[reference/connector-queries.md](reference/connector-queries.md).

**PayPal:** Pull all "Goods & Services" payments sent. Note: PayPal issues its own 1099-K to contractors above the threshold — flag these separately in output so the accountant can determine whether a 1099-NEC is also needed.

**Stripe:** Pull all transfers/payouts made to external parties. Same 1099-K caveat as PayPal applies.

**Square:** holds no payments to external parties through the connector (payouts go to the owner's own bank; contractor pay is in Square Payroll, which it does not reach). Name it as a source with nothing to contribute rather than dropping it silently; the 1099-K note applies to the business's own receipts. Detail in [reference/connector-queries.md](reference/connector-queries.md).

**Desktop/CSV:** If the user uploads a CSV directly (without going through QuickBooks export), map columns: payee name, amount, date, payment method, EIN/SSN status.

### 2. Aggregate by payee

Combine across sources and sum payments by individual or business entity. Deduplicate by name (watch for "John Smith" vs "John A. Smith" — flag likely duplicates for human review rather than auto-merging).

### 3. Apply the USD 600 threshold

- **Flag for 1099-NEC:** any payee paid ≥ USD 600 for services (contractors, freelancers, consultants)
- **Flag for 1099-MISC:** any payee paid ≥ USD 600 for rent, attorney fees, prizes/awards
- **Near-threshold alert:** flag payees paid USD 400–USD 599 — close to the threshold, accountant may want to verify

Corporations (Inc., Corp., LLC taxed as C or S corp) generally do not need a 1099-NEC — note this but flag for accountant confirmation.

### 4. Check W-9 status

For each flagged payee, note whether a W-9 / EIN is on file in the ledger. Mark as:
- ✅ W-9 on file (EIN/SSN recorded in the ledger's vendor or contact record)
- ⚠️ Missing — W-9 not on file; must collect before filing
- ❓ Unknown — cannot determine from available data

### 5. Deliver the 1099 prep package

The full section-by-section structure is in
[reference/output-formats.md](reference/output-formats.md).

The parts that carry the most weight: the **missing-W-9 action list**, because those block
filing and the deadline is January 31, and the **payment processor note**, because a
contractor paid only through PayPal or Stripe may already be getting a 1099-K and the
accountant has to decide whether a 1099-NEC is also needed.

---

## Guardrails

- **Name the tax year in every output.** The brackets, wage base, and due dates in
  [reference/calculation-assumptions.md](reference/calculation-assumptions.md) are
  **2025 figures**. Preparing a different year: say so loudly before showing any number,
  then cite current figures from IRS.gov or ask the owner. **Never invent a bracket,
  a wage base, or a due date.**
- **Not tax advice.** Open every deliverable with this: "Prepared for review by your accountant — not tax advice." Include it in the document header, not just in chat.
- **State every assumption.** If you assumed a 22% bracket, say so. If you excluded state taxes, say so. The accountant will adjust; give them the levers.
- **Don't merge payees automatically.** Flag likely duplicates for human review.
- **Don't file anything.** The output is prep material. Filing is out of scope.
- **Corporation exemption is a judgment call.** Note it; don't auto-exclude.
- **Never reproduce a contractor's SSN or a full bank or card number** in the packet, the chat, or a rendered page. A business EIN on a 1099 is the one designed exception (`../../shared/personal-data.md`).

## More sources

- **Gusto** — payroll actually run: wages, withholdings, and contractor payments. This deepens both modes — quarterly estimates stop guessing at payroll figures, and 1099 prep can reconcile contractor payments against what Gusto already filed. When Gusto shows a 1099 was already issued for a payee, flag it rather than double-preparing.
- **Xero** — P&L for the quarterly path; bills and payments by contact for the payee list; and, for a US organisation, a 1099 report summary that is the expected output of Path 2 in one read. Queries in `reference/connector-queries.md`.
- **Ramp, Expensify** — card spend and expense detail for the deduction side of the quarterly estimate, and vendor payment detail that helps confirm the 1099 list is complete. Expensify's receipt filter finds the expenses that will not survive substantiation, which is the flag an accountant most wants before filing.
- **MYOB** — P&L only, for MYOB shops. Read-only, three financial years of history, **and no contractor or vendor payee detail** — so it feeds the quarterly estimate and plays no part in 1099 prep.

Same tax math, same accountant packet. More sources, fewer assumptions to state.

## Output

**Deliver the estimate or 1099 package per the owner's stored output preference — never default to a markdown file.** Check the `## Business context` block's `Output preference` (shared style guide rule, `../../shared/artifact-style.md`):

- **Visual artifact (the default):** render the summary as an HTML page in the house style — the estimate or 1099 count as the lead stat tile, the assumptions table, missing W-9s as rows with a pill each, and the deadline up top. Open with the not-tax-advice line. The accountant documents themselves keep the structure in `reference/output-formats.md`.
- **docx / md / notion / canva preference:** deliver the same content in that form — a DOCX or markdown file, a Notion page created via the connector (named destination, never overwriting), or a Canva Doc created via the Canva connector (a new design each run, named with the date; tables become lists); fall back to the visual artifact if Notion or Canva is not connected — and say that is why.
- **Best for skill:** use the visual artifact — this output is a status page over accountant-bound documents.

## After the packet

The estimate or the 1099 package is in the accountant's hands, assumptions stated. The natural next step is "close the month" — `/close-month` keeps the next estimate running on reconciled numbers instead of the raw register. Also nearby: "cash forecast" (`cash-flow-snapshot`) to confirm the payment clears on its due date, and "who owes me money" (`invoice-chase`) if collections need to cover it. Offer at most three, and skip any offer the owner already declined this session.

## Reference files

- [reference/calculation-assumptions.md](reference/calculation-assumptions.md) — full tax math, 2025 bracket table, SE tax walkthrough, YTD-vs-annualized, missed quarters
- [reference/output-formats.md](reference/output-formats.md) — document structure for both the quarterly summary and the 1099 package
- [reference/connector-queries.md](reference/connector-queries.md) — how to pull data from each ledger (MYOB, NetSuite, QuickBooks, Xero, Zoho Books), PayPal, Square, and Stripe, including the vendor-level fallback
- [reference/gotchas.md](reference/gotchas.md) — Good / Bad patterns for common failure modes
- [reference/examples/quarterly-estimate.md](reference/examples/quarterly-estimate.md) — worked quarterly estimate example
- [reference/examples/year-end-1099.md](reference/examples/year-end-1099.md) — worked year-end 1099 prep example

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
