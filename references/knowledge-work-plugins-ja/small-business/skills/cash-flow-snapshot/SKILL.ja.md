# 資金繰りを確認する

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/cash-flow-snapshot/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/cash-flow-snapshot/SKILL.md`

## 定義情報

- 登録名　`cash-flow-snapshot`
用途
  リードガーからAR / AP、歴史的な現金のタイミング、および既知の固定コストを読みます
  (MYOB、NetSuite、QuickBooks、Xero、Zoho Books)、またはPayPal、Square、Stripeから
  CSVアップロード — 生成 30/60/90-day キャッシュフロー予測と
  パーセンテージ・バリアンス・エッセンス・バンドとリスク・フラグの名前が付けられています。チャットを配信
  要約とダウンロード可能なXLSX。ユーザーが「現金を強制的に確認」を求めるときに使用します
  流れ、「給与をあげて」と「滑走路」とか「現金のパンク」とか。
  コネクターが住んでいないとき CSV のアップロードに戻って落ちて下さい。
互換性: "1つ以上が必要です。レジャーMCP(MYOB、NetSuite、QuickBooks、Xero、Zoho Books)、PayPal MCP、Shopify MCP、Square MCP、Stripe MCP、ファイルアップロード(CSVフォールバック)。出力はxlsxスキルを使用しています。"


# キャッシュフロースナップショット

パーセンテージ・バリアンス・自信で 30/60/90-day キャッシュフロー予測を生成
バンドと名前付きリスクフラグ。 2 部の出力を配信: 簡潔なチャットサマリー
とダウンロード可能なXLSXのワークブック。

**クイックスタート**

> 「翌月は給与を稼ぐの?」

クラウデは、現在の銀行残高、AR/AP、および接続されたコストを削減します
出典、30日、60日、90日間にわたる期待の流入と流出を計算
窓は、各顧客の支払の分散からの信任バンドを加え、
名前で特定のリスクをフラグします。

---

## 作業の流れ

### ステップ1 — 利用可能なデータソースを特定する

どのコネクタが生きているかを確認します。 1つのバッチで、あるすべてのものから引きます:

1. レジャー — MYOB、NetSuite、QuickBooks、Xero、またはZoho Booksは、ARの老化、AP、固定コスト、および現金残高のために、接続されています。 Ledgersはピア( `../../shared/connector-neutrality.md`)です。 2つが接続されている場合は、レコードのソースであり、その1だけから合計を取るようにしてください
2. PayPal — 取引履歴と決済タイミング
3. スクエア — セールス&ペイアウト履歴
4. ストライプ — チャージとペイアウトの履歴
5. Shopify — 注文 ( `list-orders` ) は、流入すると同時に、支払いのタイミングです。Shopify は、その実行に十分です: 商取引事業では、多くの場合、最大の流入です。コネクターのスコープがShopify Paymentsを除外しているため、ペイアウトリードが失敗する可能性があります。その後、支払いスケジュールとモデルの所有者に尋ねます。決してラグを侵入しません( `reference/v2_sources.md`)
6. CSV のアップロード — コネクタが接続されていないとき

コネクターが住んでいない、ファイルが添付されていない場合は、接続するユーザに問い合わせてください。
ソースまたはCSV(インカム/拡張表データ、任意の合理的なフォーマット)をアップロードします。
出力でどのソースが使われていたかに注意しましょう。これは、自信の帯域幅に影響します。

**常にスタート現金残高を確立** — 「給与を稼ぐ」は
残高に関する質問、ネットではなく。ステップ2でそれを引き取るか、「何」を尋ねます
現時点での事業アカウント、およびその日付について? **決して1つを仮定しません。**
誰も知っている、出力「開口バランスなし」を押し、ネット変更のみを下げる
リスクフラグからキャッシュオンハンド。

### ステップ2 — データを引き出す

**導かれた者から:**
- バランスシート:銀行と現金残高の日付 - 開口部のバランス
  (MYOB は誰も保持しない。 `reference/v2_sources.md` 参照)
- AR の老化のレポート:顧客の名前、請求書の量、請求書の日付、期限、日は顕著に時間を計ります
- AP: ベンダー名、期限、期限
- 固定費用の回収:家賃、給与、サブスクリプション(再発取引の検討)

**接続されたとき、グストから:**
- 次回の給与計算実行日と予想額、定期払いスケジュール
  年数 — 最大の固定コストの実数、推論ではなく
  再発取引から給与。 ガストとレジャーが同意する際
  ペイロール、信頼する ギストのタイミングと量を信頼し、出力で言う

**PayPal / ストライプ / スクエア:**
- 決済履歴:取引日、金額、決済日
- 決済遅延(トランザクション日→支払い日)を使用して、各ソースの計算を行います
  平均および分散の支払遅延

**CSVアップロードから:**
- 収入/経費表データとしてパース
- 必須カラム(柔軟なネーミング):日付、量、タイプ(収入または費用)、説明
- 列があいまいの場合、ヘッダー行を表示し、ユーザにマッピングを確認するように要求します。

### ステップ3 — 歴史の支払いタイミングを計算する

各AR顧客(またはCSVから収入源)の場合、計算します。
- **平均支払の遅れ** — 請求書/取引日から受領までの平均日
- **支払の分散** — 過去6〜12回の支払いで、決済遅延の標準的な偏差
- バリアンスを使用して、自信の帯域幅を設定(手順4)

お客様が3つ以上の支払いがない場合、人口は、そのように意味します。
点推定値として±30%の分散バンドをデフォルトで適用して下さい。動くとき
十分な歴史(ソースごとの≥3の支払)のCSVデータ、バンドを計算して下さい
実際の支払い分散から、±30%を想定しない。

### ステップ4 - ビルドします。 30/60/90-day 予測

紙の3つの時間窓を生成:0〜30日、31〜60日、61〜90日間。

各ウィンドウで計算します。

| ライン | メソッド |
|---|---|
| 期待される流入 | 窓のAR、平均支払の遅れのために調節される |
| 期待される流出 | 窓の AP + 窓に落ちる固定コスト |
| 純現金ポジション | 流入 - アウトフロー |
| 機密バンド | ± は期待される流出の % として平均支払の分散を重くしました |

機密のバンド方式:
``````text
band_pct = weighted_avg_stddev_days / avg_payment_lag_days
低い = net_cash × (1 - band_pct)
高度 = net_cash × (1 + band_pct)
``````

ラウンド band_pct 1つの小数点に。 ±50%のキャップ — より高い分散は、
データをモデルに薄く、代わりにフラグを付けます(ステップ5参照)。

### ステップ5 - リスク名を付けられたフラグ

帯域幅が低い状態のスキャンや、マイナス値の推定をプッシュする
流動性は、各リスクが見つかった場合は、1行のフラグを生成します。

- **授受リスク:** 「顧客Xは、歴史的に18日遅れを支払った。 そのシフト
  一日中30日ウィンドウから48インチまでのUSD 8,400の請求書。
- **ペイロールのパンチ:** 「Payroll (USD 22,000) が 4月15日でヒット。 残高の開始 USD 31,000
  4月1日、プラス流入、マイナス流出、手札入れ 4月14日
  米ドル 19,200. 不足リスク:USD 2,800. ソース残高が必要です.
- **薄いデータ警告:** 「顧客Yの記録に2回のみ支払い — 自信
  バンドはデフォルト ±30% に置きました。
- **コネクターなしの警告:** 「CSVデータのみで実行する」リアルタイムAPなし
  コストデータを再発する。 機密バンドは、通常のよりも広い」

重度(最初のドルの影響を最大に)で最大5リスクを制限します。

### ステップ6 — 出力を配信

**チャットの要約**(常に)。 予報のマークダウンテーブルを使用して、フェンスされていない
コードブロック — チャット サーフェスはマークダウン表をレンダリングします。フェンスブロックは、
原文テキストとして。形:

- タイトルライン:キャッシュフロースナップショット — `&lt;date range>`
- ソース: `&lt;connectors used>`
- 開始バランス: AUD X、XXXの `&lt;date>` (または:ファイルなし — ネット変更のみ)

それから予測はマークダウンテーブル、ビジネスの通貨を運ぶ量として
コード ( `../../shared/currency-and-locale.md` ), 決してベアシンボル:

| ウィンドウ | 期待される | 低いです | グレード |
|---|---|---|---|
| 30日ネット | アウター X,XXX | アウター X,XXX | アウター X,XXX |
| 60日ネット | アウター X,XXX | アウター X,XXX | アウター X,XXX |
| 90日ネット | アウター X,XXX | アウター X,XXX | アウター X,XXX |

それから、"NULL リスク"の下の短い箇条書きリストとしてリスクをフラグにしました: `&lt;count>`"。

**XLSX ワークブック**(常に): 読みます `xlsx/SKILL.md` 最初に, その後、3枚のシートを生成します:

1. **要点** — 30/60/90 自信のバンドを持つ予報表。下
   各ウィンドウ行、個々のトランザクションを示すインラインサブルーを拡大
   流入(緑)と流出(赤)を上げる。これは推定値になります
   まとめシートを離れることなく、監査可能。

2. **詳細情報** — ウィンドウがグループ化した全ての取引は、各日付でソートされます。
   グループ。 実行中のネット列(累積的な流入マイナス流を内包含)
   ウィンドウ)と各ウィンドウの下部にあるサブトタル行が合計を示す
   流入、全流出、ネット。 別のトランザクションで過去の取引をグレーアウト
   参照のための底のセクション。すべての3つの窓に列がさえあることを確認してください
   もし、もし空の場合 — プレースホルダー行の「トランザクションなし」を表示します。

3. **リスク** — 影響力のあるウィンドウと影響を受けるリスク

保存する `cash-flow-snapshot-[YYYY-MM-DD].xlsx` .

**予報ページ** (常にチャットの要約に沿って、ではなく、
)、所有者の保存された出力設定ごとに配信される — デフォルトではない場合
マークダウンファイル。 `## Business context` ブロックの `Output preference` をチェックします。
(共有スタイルガイドルール、 `../../shared/artifact-style.md` ):

- **ビジュアルアーティファクト(デフォルト):** 完全な予測を HTML ページとしてレンダリングする
  家のスタイル。 30/60/90-day ネットは自信を持ってスタットタイルです
  各タイルのコンテキスト・ラインとして範囲;トランザクションの細部はテーブルです
  右揃えの表数の量;各リスクフラグはステータスピルを運ぶ —
  投影された不足分、遅延支払者および薄いデータ旗のための警告のために重要;
  ソースと残高の開口部は、小さなヘッダーパネルに座っています。
- **docx / md / ノニオン / キャンバスの好み:** 同じコンテンツをその中に配信する
  フォーム — DOCX またはマークダウンファイル、コネクターを介して作成されたノクションページ
  (名前付き宛先、決して上書きしない)、またはCanva Docによって作成される
  コネクタ(日付で示される新しい設計各実行;テーブルはなります
  リスト。NotionまたはCanvaがそうでなければ視覚的アーティファクトに戻ってきて下さい
  接続 — と言い、その理由は、XLSX が並行して出荷されます。
- **スキルのベスト:** ビジュアルアーティファクトを使って、予測は一目で読みます
  頻繁に再実行します。

---

## 実行後

何が起こったのかを1行目:予測が構築され、リスクが名前付けられます。
それから、近くのほとんどの2人の他の1つの最も関連した次のステップを、プラス提供して下さい:

- ペイロールのパンクがフラグが付けられた場合: "私はペイロールを作ることができます" 実行します `/plan-payroll` .
- 「お金が掛かったの?」 は、コレクションを先に引き出すために `invoice-chase` を実行します。
- 「月を閉じる」が実行 `/close-month` そこで、次の予報は、きれいな本で実行されます。

マックス3つのオファーは、所有者がこのセッションを辞退したことを繰り返すことはありません。

## 承認ゲート

予測を生成する前に、このスキルは読み取り専用です。承認ゲートはありません。

配達の後でユーザーを思い出しました:
> 「この予報は[記載されたソース]に基づいています。 代替ではありません
> 会計アドバイス — 融資決定を行う前に、ブックキーパーで検証します。

---

## より多くの情報源とスケジュール

完全なマッピングのために `reference/v2_sources.md` を読みます:

- **ショップ** — 取引業の最大の単一流入であり、モデル化に相当する遅延を解決する支払い流出タイミング
- **NetSuite** — レコードのレジャー、セグメントの大きい端で共通:AR、AP、固定コスト、およびレポートとS SuiteQLによるキャッシュバランス
- **サインイン** — 記録の定着:高齢者の受取人、請求書、銀行残高、および組織の通貨と財政年
- **ランプ** — 予報が静かに最適化される最も一般的な理由である、まだ本に当たらないカード支出
- **ランプ残高** — 実際のビジネスと財務会計は歴史とのバランスをとっています。 Ramp の所有者銀行が、記憶に必要としていた数ではなく、ソースコードのオープンバランスです
- **MYOB** — MYOB ショップの AR と AP 脚。 読み込み専用で、それは **銀行や現金残高が全くない** を保持します。

予測ロジックの変更は何もありません。これらは同じモデルに追加の脚です。

### スケジュールで実行

月間プリセットは、月が切れる前のキャッシュヘッドです。

所有者が見つけた予測後、一度にそれを提供してください。

``````text
月々の日数が過ぎてほしい? 一番役に立つ時、
同じ予報を手に入れました。
``````

シュドゥルリングはこのスキルのプロパティです。それには別のコマンドはありません。

**QuickBooks 要約フィールドは嘘です。** 読みます `../../shared/quickbooks-report-traps.md` クイックブックス要約オブジェクトから合計を引用する前に:AP 老化の要約ネットベンダーは、そのバケットにクレジットを発行し、負のオーバーデュー図を表示することができ、P&L 要約は、実際の行に対してゼロとして経費を報告することができます。 行全体、または詳細コールを使用する。

## 参照ファイル

| ファイル | 負荷時 |
|---|---|
| `reference/gotchas.md` | コネクターが予期しないデータまたは分散を極端に返すとき |
| `reference/examples/worked-example.md` | 出力フォーマットを新しいデータ形状にモデル化する場合 |

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: cash-flow-snapshot
description: >
  Reads AR/AP, historical cash timing, and known fixed costs from the ledger
  (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) or from PayPal, Square, or Stripe — or
  a CSV upload — and produces a 30/60/90-day cash flow forecast with
  percentage-variance confidence bands and named risk flags. Delivers a chat
  summary and a downloadable XLSX. Use when the user asks "forecast my cash
  flow," "will I make payroll," mentions "runway," or says "cash crunch."
  Falls back to CSV upload when no connector is live.
compatibility: "Requires one or more of: a ledger MCP (MYOB, NetSuite, QuickBooks, Xero, Zoho Books), PayPal MCP, Shopify MCP, Square MCP, Stripe MCP, file upload (CSV fallback). Output uses xlsx skill."
---

# Cash Flow Snapshot

Produces a 30/60/90-day cash flow forecast with percentage-variance confidence
bands and named risk flags. Delivers a two-part output: a concise chat summary
and a downloadable XLSX workbook.

**Quick start**

> "Will I make payroll next month?"

Claude pulls the current bank balance, AR/AP, and fixed costs from connected
sources, calculates expected inflows and outflows across 30, 60, and 90-day
windows, applies confidence bands from each customer's payment variance, and
flags specific risks by name.

---

## Workflow

### Step 1 — Identify available data sources

Check which connectors are live. Pull from every one that is, in one batch:

1. The ledger — MYOB, NetSuite, QuickBooks, Xero, or Zoho Books, whichever is connected — for AR aging, AP, fixed costs, and the cash balance. Ledgers are peers (`../../shared/connector-neutrality.md`); if two are connected, ask which is the source of record and take totals from that one only
2. PayPal — transaction history and settlement timing
3. Square — sales and payout history
4. Stripe — charge and payout history
5. Shopify — orders (`list-orders`) as the inflow, plus payout timing. Shopify on its own is enough to run: for a commerce business it is often the largest inflow. The payout read may fail because the connector's scopes exclude Shopify Payments — then ask the owner for their payout schedule and model from that; never infer a lag (`reference/v2_sources.md`)
6. CSV upload — when no connector is connected

If no connector is live and no file is attached, ask the user to either connect
a source or upload a CSV (income/expense tabular data, any reasonable format).
Note which sources were used in the output — this affects confidence band width.

**Always establish the starting cash balance** — "will I make payroll" is a
question about the balance, not the net. Pull it in Step 2, or ask: "What's in
the business account right now, and as of what date?" **Never assume one.** If
nobody knows, head the output "no opening balance — net change only" and drop
cash-on-hand from the risk flags.

### Step 2 — Pull the data

**From the ledger:**
- Balance sheet: bank and cash balances with the as-of date — the opening balance
  (MYOB holds none; see `reference/v2_sources.md`)
- AR aging report: customer name, invoice amount, invoice date, due date, days outstanding
- AP: vendor name, amount due, due date
- Recurring fixed costs: rent, payroll, subscriptions (look for recurring transactions)

**From Gusto, when connected:**
- The next payroll run's date and expected amount, and the regular pay-schedule
  cadence — the real numbers for the biggest fixed cost, instead of inferring
  payroll from recurring transactions. When Gusto and the ledger disagree on
  payroll, trust Gusto for timing and amount and say so in the output

**From PayPal / Stripe / Square:**
- Settlement history: transaction date, amount, settlement date
- Use settlement lag (transaction date → payout date) to compute each source's
  average and variance payment delay

**From CSV upload:**
- Parse as income/expense tabular data
- Required columns (flexible naming): date, amount, type (income or expense), description
- If columns are ambiguous, show the header row and ask the user to confirm mapping

### Step 3 — Compute historical payment timing

For each AR customer (or income source from CSV), calculate:
- **Mean payment lag** — average days from invoice/transaction date to receipt
- **Payment variance** — standard deviation of payment lag across last 6–12 payments
- Use variance to set confidence band width (see Step 4)

If fewer than 3 payments exist for a customer, use the population mean as the
point estimate and apply a ±30% variance band as the default. When running on
CSV data with sufficient history (≥3 payments per source), compute the band
from the actual payment variance — do not assume ±30%.

### Step 4 — Build the 30/60/90-day forecast

Produce three time windows: 0–30 days, 31–60 days, 61–90 days.

For each window, compute:

| Line | Method |
|---|---|
| Expected inflows | AR due in window, adjusted for mean payment lag |
| Expected outflows | AP due in window + fixed costs falling in window |
| Net cash position | Inflows − Outflows |
| Confidence band | ± weighted average payment variance as a % of expected inflows |

Confidence band formula:
```
band_pct = weighted_avg_stddev_days / avg_payment_lag_days
low  = net_cash × (1 − band_pct)
high = net_cash × (1 + band_pct)
```

Round band_pct to one decimal place. Cap at ±50% — higher variance means the
data is too thin to model; flag it instead (see Step 5).

### Step 5 — Flag named risks

Scan for conditions that push the low-band estimate negative or create a
liquidity crunch. For each risk found, produce a one-line flag:

- **Late-payer risk:** "Customer X historically pays 18 days late; that shifts
  their USD 8,400 invoice out of the 30-day window into day 48."
- **Payroll crunch:** "Payroll (USD 22,000) hits April 15. Opening balance USD 31,000
  on April 1, plus inflows, minus outflows, puts low-band cash on hand April 14
  at USD 19,200. Shortfall risk: USD 2,800." Needs a sourced balance.
- **Thin data warning:** "Only 2 payments on record for Customer Y — confidence
  band set to default ±30%."
- **No-connector warning:** "Running on CSV data only — no real-time AP or
  recurring cost data. Confidence bands are wider than normal."

Limit to the top 5 risks by severity (largest dollar impact first).

### Step 6 — Deliver outputs

**Chat summary** (always). Use a markdown table for the forecast, not a fenced
code block — the chat surface renders markdown tables; a fenced block shows up
as raw monospace text. Shape:

- Title line: Cash Flow Snapshot — <date range>
- Source(s): <connectors used>
- Opening balance: AUD X,XXX as of <date> (or: none on file — net change only)

Then the forecast as a markdown table, amounts carrying the business's currency
code (`../../shared/currency-and-locale.md`), never a bare symbol:

| Window | Expected | Low | High |
|---|---|---|---|
| 30-day net | AUD X,XXX | AUD X,XXX | AUD X,XXX |
| 60-day net | AUD X,XXX | AUD X,XXX | AUD X,XXX |
| 90-day net | AUD X,XXX | AUD X,XXX | AUD X,XXX |

Then risks as a short bulleted list under "⚠ Risks flagged: <count>".

**XLSX workbook** (always): read `xlsx/SKILL.md` first, then produce three sheets:

1. **Summary** — the 30/60/90 forecast table with confidence bands. Beneath
   each window row, expand inline sub-rows showing the individual transactions
   that make up its inflows (green) and outflows (red). This makes the estimates
   auditable without leaving the Summary sheet.

2. **Detail** — all transactions grouped by window, sorted by date within each
   group. Include a running net column (cumulative inflows minus outflows within
   the window) and a subtotal row at the bottom of each window showing total
   inflows, total outflows, and net. Grey out past transactions in a separate
   section at the bottom for reference. Ensure all three windows have rows even
   if one is empty — show a "No transactions in this window" placeholder row.

3. **Risks** — the flagged risks with dollar impact and affected window.

Save as `cash-flow-snapshot-[YYYY-MM-DD].xlsx`.

**The forecast page** (always, alongside the chat summary — never instead of
it), delivered per the owner's stored output preference — never default to a
markdown file. Check the `## Business context` block's `Output preference`
(shared style guide rule, `../../shared/artifact-style.md`):

- **Visual artifact (the default):** render the full forecast as an HTML page
  in the house style. The 30/60/90-day nets are stat tiles with the confidence
  range as each tile's context line; the transaction detail is a table with
  right-aligned tabular-nums amounts; each risk flag carries a status pill —
  critical for a projected shortfall, warn for late-payer and thin-data flags;
  sources and opening balance sit in a small header panel.
- **docx / md / notion / canva preference:** deliver the same content in that
  form — a DOCX or markdown file, a Notion page created via the connector
  (named destination, never overwriting), or a Canva Doc created via the Canva
  connector (a new design each run, named with the date; tables become
  lists); fall back to the visual artifact if Notion or Canva is not
  connected — and say that is why. The XLSX still ships alongside.
- **Best for skill:** use the visual artifact — a forecast is read at a glance
  and re-run often.

---

## After the run

One line on what just happened: the forecast is built and the risks are named.
Then offer the single most relevant next step, plus at most two others nearby:

- If a payroll crunch was flagged: "can I make payroll" runs `/plan-payroll`.
- "Who owes me money?" runs `invoice-chase` to pull collections forward.
- "Close the month" runs `/close-month` so next forecast runs on clean books.

Max three offers, and never repeat an offer the owner declined this session.

## Approval gates

This skill is read-only — no approval gate before generating the forecast.

Remind the user after delivery:
> "This forecast is based on [sources listed]. It is not a substitute for
> accounting advice — verify with your bookkeeper before making financing decisions."

---

## More sources, and a schedule

Read `reference/v2_sources.md` for the full mapping:

- **Shopify** — payments inflow timing, which is often the largest single inflow for a commerce business and settles on a delay worth modeling
- **NetSuite** — a ledger of record, common at the larger end of the segment: AR, AP, fixed costs, and the cash balance via reports and SuiteQL
- **Xero** — a ledger of record: aged receivables, bills, bank balances, and the organisation's currency and financial year
- **Ramp** — card spend that hasn't hit the books yet, which is the most common reason a forecast is quietly optimistic
- **Ramp balances** — real business and treasury account balances with history. When the owner banks with Ramp this is a sourced opening balance rather than a number they had to remember
- **MYOB** — AR and AP legs for MYOB shops. Read-only, and it holds **no bank or cash balances at all** — never source an opening balance from it

Nothing about the forecast logic changes. These are additional legs into the same model.

### Running on a schedule

This skill is schedulable. The monthly preset is a cash heads-up before the month turns.

Offer it once, after a forecast the owner found useful:

```
Want this monthly, a few days before month end? That's when it's most useful,
and it's the same forecast you just got.
```

Scheduling is a property of this skill. There is no separate command for it.

**QuickBooks summary fields lie.** Read `../../shared/quickbooks-report-traps.md` before quoting any total from a QuickBooks summary object: the AP aging summary nets vendor credits into its buckets and can show a negative overdue figure, and the P&L summary can report expenses as zero against real rows. Total the rows, or use the detail call.

## Reference files

| File | Load when |
|---|---|
| `reference/gotchas.md` | When a connector returns unexpected data or variance is extreme |
| `reference/examples/worked-example.md` | When modeling the output format for a new data shape |

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
