# 報告書を作る

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/report-builder/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/report-builder/SKILL.md`

## 定義情報

- 登録名　`report-builder`
用途
  再発報告書のプレーン・イングリッシュの説明を、実質的に繰り返し可能に変える
  レポート — メトリックを定義し、データソースが何であるかからそれらを引き出す
  接続、チャットの要約とXLSXのワークブックを配信し、保存します。
  定義は、同じレポートが要求やスケジュールで再実行されるようにします。 ハンドル
  昨年の「位置対局による販売」からAR老化へ
  収益の割合。アップロードされたCSVまたはXLSXから完全に動作しない
  コネクタが利用可能です。所有者がレポートを要求するときに、これを使用してください。
  ダッシュボード、KPIパック、メトリックスサマリー、または再発番号を含む
  「週にこの追跡できる」みたいなフレーズ「これらの数字を見る必要があります
  月間、「レポートをビルド」、前回「正報」、または「一緒に投稿する」
  KPI ダッシュボード。所有者がメトリックを名前付けなくても、その範囲
  ワードレポートを使ってください。


# レポートビルダー

オーナーは一度にレポートを記述します。それをビルドし、それを実行し、定義を保存して、再び説明する必要はありません。

所有者は、手作業で3つのダッシュボードから数字を引き出すことで、ストーリー自体を見つけようとしています。そのジョブは終了することです。

## ステップ1 — 既存の定義をチェックする

それ以外の場合は、`reference/saved_reports.md` を読んで、このレポートが既に存在するかどうかを確認します。また、作業ディレクトリの `report-definitions.md` をチェックしてください。スキルフォルダーが書き込み可能でないときに定義が土地である (ステップ 7 参照)。

所有者が「最後の時間としてサメレポート」と述べた場合、 「週刊1を実行します」または定義したレポートの名前を、ステップ4にまっすぐスキップして実行してください。 すでに定義されたレポートについて誰かを再インタビューすることは、このスキルが壊れているようにするための最速の方法です。

マッチがない場合、続行します。

## ステップ2 — 説明をスペックに変える

所有者は、報告書を緩やかに記述します。 「毎年月曜日、昨年の位置対販売、AR 老化および労働パーセント」。 この文には、4つの別々の決定が含まれています。 フォーマットを使用して仕様にそれらを解決する `reference/report_spec.md`:

- **メトリック** — それぞれが、式とソースで名前付けられます。
- **グループ会社** — 位置、製品、顧客、チャネル、担当者
- **比較比較** — 昨年の期間、対、対
- **期間** — 各実行カバーのウィンドウ
- **ケイデンス** — 週1回、月1回、四半期毎

合理的にできるものを推論する。 「位置対昨年」は、メトリック、グループ化、比較を与える - それらについて尋ねることはありません。 本当にあいまいなものだけを尋ね、一度に1つの質問ではなく、1つのバッチでそれを尋ねます。

ほぼすべての時間を要求する2つの質問:

- どの期間が各ランカバー — カレンダー月、30日間、月〜日付を追跡しますか?
- 収益に対して、または総コストに対して測定される「労働割合」のような数値ですか?

これらの間違った結果は、正しいと静かに間違っているレポートを生成し、要求よりも悪いです。

## ステップ3 — 仕様を確認したら、

解決されたスペックをコンパクトブロックに表示します。 1つの確認を依頼し、ビルドします。 フィールドで仕様フィールドを歩く必要はありません。1つの文でこれを記述して、1つの回答を期待しています。

何かを修正したら、それを適用して行きます。2回目の時間を繰り返すことはありません。

## ステップ4 — データを引き出す

単一並列バッチですべてのソース呼び出しをディスパッチします。メトリックツーツールマッピングについては、`reference/data_sources.md`を参照してください。

ソース、同時に試みました:

- **レジャー** — MYOB、NetSuite、QuickBooks、Xero、またはZoho Booksは、接続されているものの、ピアス/ `../../shared/connector-neutrality.md` 。 P&Lライン、収益、費用、ARエイジング、AP、クラス、ロケーションスプリット。 MYOBはP&L、AR、およびペイブルのみ、3つの財務年をバックしています。 2つのレジャーが接続されている場合は、レコードのソースであり、その1つから合計を取るように尋ねます
- **HubSpot** — 取引、ステージ、所有者、クローズド日付、パイプライン値
- **PayPal, Square, Stripe** — 決済、手数料、返金、取引の詳細
- **ショップ** — 注文、SKUレベルの収益、フルフィルメントステータス
- **ランプ、費用** — カードの支出と費用の詳細。 両方がここにソースを読み込みます。 Expensifyは、読み取り専用検索です

ソースエラーが返されたり、何も戻らない場合は、それを録音して移動します。 1つの悪いコネクタでレポート全体をブロックしないでください。

**コネクタは、すべてのサポートパスではなく、故障です。** CSV や XLSX のエクスポートを依頼し、それを読んで、ファイルから同じレポートを作成してください。 つまり、「接続されたデータソースが見つからないようにします。 システムから販売レポートをエクスポートして、ここでそれをドロップすると、そこから同じレポートを作成します」。 このモードではツールスプロールを持つ所有者が、報告書はただ良いことです。

## ステップ5 - 計算とサンティチェック

仕様に示されているすべてのメトリックを計算します。 次に、結果を確認して表示します。 読む `reference/gotchas.md` 実際に起こる故障モードのため。

実際のエラーをキャッチするチェック:

- **期間の境界。** 毎月の正月比で、常に崩壊のように見える部分的な電流月。 つまり、部分的な期間を明示的にラベル付けするか、等相を比較する。
- **二重カウント。** Shopifyの注文とStripeの決済は1つの販売です。 ソースが接続されている場合、収益源として1つを選択し、その点に注意を払ってください。
- **空グループ。** 売上がなければ、この期間は消えないゼロで表示されるべき場所。消失した行はデータ問題として読み込まれます。
- **ネクタイでない総数。** 集合行が合計に合計されていない場合は、守らないようにする番号を発行するのではなく、そう言ってください。

## ステップ6 — 配信

常にこの順序で、二つのアーティファクト。

**チャットの要約が最初に来ます。** 続いて `reference/output_template.md` . 変更されたものと、それが何を意味するのかをテーブルダンプではなく導きます。 所有者は決定を求めるので、レポートを求めました, スプレッドシートではありません.

ルールを書く、このプラグインのレポートスキルと同じです。

- 数字がリードし、単語が続きます。 「売上が強かった」ではなく、「昨年の年対8%までのUSD 43,200」。
- 数字は比較を繰り返します。ベースラインのない数字は見逃しのインサイトです。
- 船長に「港は22%下がり、昨年のところだけの場所」が「お役立ちが混じった」と名付けました。
- 要約で最大3件見つかります。ワークブックは、他のすべてを保持しています。

**すると、XLSX。** メトリックグループ1タブ、要約タブ、最終タブにデータをプルしたので、所有者は数学をチェックすることができます。手作業ではなくスクリプトでビルドします。

**それから、レポートページは、所有者の保存された出力設定ごとに、デフォルトではマークダウンファイルしません。** チェック `## Business context` ブロックの`Output preference` (共有スタイルのガイドルール, `../../shared/artifact-style.md` ):

- **ビジュアルアーティファクト(デフォルト):** 家のスタイルで HTML ページとしてレポートをレンダリング — 各見出しメトリックは、コンテキストラインと比較してスタットタイルです。グループ化された行(位置、製品、担当者)は、右揃えのタマル数字を持つテーブルです。任意のメトリック対ターゲットは、ステータスピル(ターゲット、警告スリップ、クリティカルミス)を運ぶ。 3つの検索結果が開きます 自分のパネルのページに「n/a」のソースが1つの静かなフッターラインに行きます。 チャットの要約とワークブックに代入して、交換をしないで下さい。
- **docx / md / ノニオン / キャンバスの好み:** 同じ内容の形式 — DOCX またはマークダウンファイル、コネクター(名前付き宛先、上書きなし)で作成されるノクションページ、または Canva コネクタを介して作成したカンバ ドキュメント (日付に示されている新しいデザイン、テーブルがリストになる)。Notion や Canva が接続されていない場合は視覚的アーティファクトに戻り、理由は言う。 XLSX は、引き続き出荷されます。
- **スキルのベスト:** ビジュアルアーティファクトを使って、画面上でのレポートを読み込み、週ごとに比較します。

## ステップ7 — 定義を保存

作成した日付と、年単位で`reference/saved_reports.md`に仕様を付加します。これは、一回限りではなくレポートの再帰を行うものです。

そのファイルが書き込まれないと、ほとんどのインストールされたランタイムでスキルフォルダーが読み取り専用です。 所有者の作業ディレクトリに `report-definitions.md` に定義を書いて、どこに行ったかを言う。 サイレントに失敗した定義は、保存しないと同じバグです。

所有者が10年を尋ねた場合、その行で確認してください。 "保存します。 私は毎月第一月曜日にこれを実行します。"シュッダリングは、このスキルのプロパティです - 別のコマンドは必要ありません。

## 実行後

1行目:レポートランと定義が保存されます。その後、最も関連性の高い次のステップは、近接する2つで行われます。

- 「週パック、スケジュール通り」が実行 `/report-pack` 文脈でこれを巻き込むには、年々。
- 「ビジネスのやり方」は、この数字の周りの画像に `business-pulse` を実行します。
- 「キャッシュ・予測」が実行 `cash-flow-snapshot` 報告が現金の質問を提起したとき。

マックス3つのオファー。このセッションを低下させ、提供者を繰り返すことはありません。

## 何をすべきか

- **既に定義したレポートについてオーナーにインタビューしないでください。** チェック `saved_reports.md` はじめて, 毎回.
- **データの引き込みは許可を要求しません。** スキルは呼び出されました。実行します。
- **数字を発明しないでください。** ソースが何も返さなかったら、"n/a" とソースの名前を書いてください。 盗用された一見は、所有者が銀行に転送するレポートで推測することは深刻な失敗です。
- **表に導かないでください。** 要約は製品です。ブックは付属書です。
- **ブロック機として「コネクターなし」を扱いません。** CSVパスは、クラスレベルのモードです。

## 参照ファイル

- `reference/report_spec.md` — スペック形式、例を作った
- `reference/data_sources.md` — コネクターマッピングへのメトリック、フォールバック
- `reference/output_template.md` — チャットの要約とワークブックの正確な構造
- `reference/saved_reports.md` — 保存されたレポート定義、時間を超えた
- `reference/gotchas.md` — 自信を持って間違ったレポートを生成する失敗モード

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: report-builder
description: >
  Turns a plain-English description of a recurring report into a real, repeatable
  report — defines the metrics, pulls them from whatever data sources are
  connected, delivers a chat summary plus an XLSX workbook, and saves the
  definition so the same report reruns on demand or on a schedule. Handles
  anything from "sales by location versus last year" to AR aging to labor as a
  percentage of revenue. Works fully from an uploaded CSV or XLSX when no
  connector is available. Use this whenever the owner asks for a report,
  dashboard, KPI pack, metrics summary, or recurring numbers — including
  phrasings like "can you track this every week," "I need to see these numbers
  monthly," "build me a report on," "same report as last time," or "put together
  a KPI dashboard." Reach for it even when the owner names the metrics without
  using the word report.
---

# Report Builder

The owner describes a report once. You build it, run it, and save the definition so it never has to be described again.

Owners are pulling numbers out of three dashboards by hand and trying to find the story themselves. The job is to end that.

## Step 1 — Check for an existing definition

Before anything else, read `reference/saved_reports.md` and check whether this report already exists. Also check for a `report-definitions.md` in the working directory — that's where definitions land when the skill folder isn't writable (see Step 7).

If the owner says "same report as last time," "run the weekly one," or names a report you have a definition for, skip straight to Step 4 and run it. Re-interviewing someone about a report they already defined is the fastest way to make this skill feel broken.

If nothing matches, continue.

## Step 2 — Turn the description into a spec

Owners describe reports loosely: "every Monday, sales by location versus last year, AR aging, and labor percent." That sentence contains four separate decisions. Resolve them into a spec using the format in `reference/report_spec.md`:

- **Metrics** — each one named, with its formula and source
- **Grouping** — by location, product, customer, channel, rep
- **Comparison** — versus prior period, versus last year, versus target
- **Period** — the window each run covers
- **Cadence** — one-off, weekly, monthly, quarterly

Infer what you reasonably can. "Sales by location vs last year" gives you the metric, the grouping, and the comparison — don't ask about those. Ask only about what's genuinely ambiguous, and ask it in one batch rather than one question at a time.

The two questions worth asking almost every time:

- Which period does each run cover — calendar month, trailing 30 days, month-to-date?
- Is a number like "labor percent" measured against revenue or against total costs?

Getting these wrong produces a report that looks right and is quietly wrong, which is worse than asking.

## Step 3 — Confirm the spec, once

Show the resolved spec back in a compact block. Ask for one confirmation, then build. Do not walk the owner through the spec field by field — they described this in one sentence and expect one answer.

If they correct something, apply it and go. Do not re-confirm a second time.

## Step 4 — Pull the data

Dispatch every source call in a single parallel batch. See `reference/data_sources.md` for the metric-to-tool mapping.

Sources, tried simultaneously:

- **The ledger** — MYOB, NetSuite, QuickBooks, Xero, or Zoho Books, whichever is connected; peers per `../../shared/connector-neutrality.md`. P&L lines, revenue, expenses, AR aging, AP, class and location splits. MYOB is P&L, AR, and payables only, three financial years back. If two ledgers are connected, ask which is the source of record and take totals from that one
- **HubSpot** — deals, stages, owners, close dates, pipeline value
- **PayPal, Square, Stripe** — settlements, fees, refunds, transaction detail
- **Shopify** — orders, SKU-level revenue, fulfillment status
- **Ramp, Expensify** — card spend and expense detail. Both are read sources here; Expensify is read-only search

If a source errors or returns nothing, record it and move on. Never block the whole report on one bad connector.

**No connectors at all is a supported path, not a failure.** Ask for a CSV or XLSX export, read it, and build the identical report from the file. Say so plainly: "I don't see a connected data source. Export the sales report from your system and drop it here — I'll build the same report from that." Owners with tool sprawl live in this mode, and the report is just as good.

## Step 5 — Compute and sanity-check

Compute every metric named in the spec. Then check the results before showing them. Read `reference/gotchas.md` for the failure modes that actually happen.

The checks that catch real errors:

- **Period boundaries.** A partial current month compared against a full prior month always looks like a collapse. Either compare like-for-like or label the partial period explicitly.
- **Double-counting.** A Shopify order and its Stripe settlement are one sale. If both sources are connected, pick one as the revenue source and note which.
- **Empty groups.** A location with no sales this period should appear with a zero, not vanish. A disappearing row reads as a data problem.
- **Totals that don't tie.** If the grouped rows don't sum to the total, say so rather than publishing a number you can't defend.

## Step 6 — Deliver

Two artifacts, always, in this order.

**The chat summary comes first.** Follow `reference/output_template.md`. Lead with what changed and what it means, not with a table dump. The owner asked for a report because they want a decision, not a spreadsheet.

Writing rules, same as every reporting skill in this plugin:

- Numbers lead, words follow. Not "sales were strong" — "USD 43,200, up 8% versus last year."
- Every number carries its comparison. A figure with no baseline is a missed insight.
- Name the outlier. "Portland is down 22%, the only location below last year" beats "results were mixed."
- Three findings maximum in the summary. The workbook holds everything else.

**Then the XLSX.** One tab per metric group, a summary tab first, raw pulled data on a final tab so the owner can check your math. Build it with a script rather than by hand.

**Then the report page, per the owner's stored output preference — never default to a markdown file.** Check the `## Business context` block's `Output preference` (shared style guide rule, `../../shared/artifact-style.md`):

- **Visual artifact (the default):** render the report as an HTML page in the house style — each headline metric is a stat tile with its comparison as the context line; the grouped rows (by location, product, rep) are a table with right-aligned tabular-nums; any metric versus target carries a status pill (good on target, warn slipping, critical missed); the three findings open the page in their own panel; "n/a" sources go in one quiet footer line. Additive to the chat summary and the workbook, never a replacement.
- **docx / md / notion / canva preference:** deliver the same content in that form — a DOCX or markdown file, a Notion page created via the connector (named destination, never overwriting), or a Canva Doc created via the Canva connector (a new design each run, named with the date; tables become lists); fall back to the visual artifact if Notion or Canva is not connected — and say that is why. The XLSX still ships alongside.
- **Best for skill:** use the visual artifact — a report is read on screen and compared week to week.

## Step 7 — Save the definition

Append the spec to `reference/saved_reports.md` with the date it was created and the cadence. This is what makes the report recurring instead of one-off.

If that file can't be written — the skill folder is read-only in most installed runtimes — write the definition to `report-definitions.md` in the owner's working directory instead and say where it went. A definition that silently failed to save is the same bug as never saving it.

If the owner asked for a cadence, confirm it in one line: "Saved. I'll run this the first Monday of each month." Scheduling is a property of this skill — no separate command needed.

## After the run

One line: the report ran and the definition is saved. Then the single most relevant next step, with at most two others nearby:

- "The weekly pack, on schedule" runs `/report-pack` to wrap this in context on a cadence.
- "How's the business doing?" runs `business-pulse` for the picture around these numbers.
- "Cash forecast" runs `cash-flow-snapshot` when the report raised a cash question.

Max three offers. Never repeat an offer the owner declined this session.

## What not to do

- **Do not interview the owner about a report they already defined.** Check `saved_reports.md` first, every time.
- **Do not ask permission to pull data.** The skill was invoked. Run it.
- **Do not invent a number.** If a source returned nothing, write "n/a" and name the source. A plausible-looking guess in a report the owner forwards to their bank is a serious failure.
- **Do not lead with the table.** The summary is the product; the workbook is the appendix.
- **Do not treat "no connectors" as a blocker.** The CSV path is a first-class mode.

## Reference files

- `reference/report_spec.md` — the spec format, with worked examples
- `reference/data_sources.md` — metric to connector mapping, with fallbacks
- `reference/output_template.md` — exact structure for the chat summary and the workbook
- `reference/saved_reports.md` — stored report definitions, appended to over time
- `reference/gotchas.md` — the failure modes that produce confidently wrong reports

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
