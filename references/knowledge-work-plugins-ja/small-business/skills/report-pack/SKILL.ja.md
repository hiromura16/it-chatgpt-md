# 報告資料をまとめる

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/report-pack/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/report-pack/SKILL.md`

## 定義情報

- 登録名　`report-pack`
- 用途　所有者のカスタム再帰報告パックをセットの10年で配信 — 保存されたレポート定義をレポートビルダーから実行し、ビジネスパルススナップショットでラップして数字がコンテキストを持ち、1つのチャットサマリーとワークブックの上に手がかりを持っています。 一度定義し、もう一度尋ねずにスケジュールに配信されます。 単一の接続されたデータソース、またはアップロードされたCSVまたはXLSXから完全に実行します。 オーナーがレポートパック、週刊、月間番号を尋ねるときに「いつもの報告を送ろう」と「毎週月曜日に来るまで設定する」とか、「スケジュールでこれらの数字をしたい」と聞いているときなどに使う。


# レポートパック

所有者の再発番号が自分自身に届くように、2つのスキルをチェーンします。, 十分なコンテキストで動作する: `report-builder` パック自体のために, `business-pulse` 周囲の画像のために.

オーナーは、すでに頭の中で欲しいレポートを持っています。 彼らは彼らがそれを追いかけることなく月曜日に表示されていないもの。 これは、ここで全体の仕事です。

## ステップ1 — レポートパック(report-builder)

Invoke `report-builder` . これは、仕様を所有しています, データプル, 数学, そして、ワークブック — ここに任意の再構築しません.

- **で行く:** 所有者のパックの説明、または保存されたものの名前。
- **出ます:** チャット要約、XLSX のワークブック、保存された定義。

`report-builder` 保存した定義を最初にチェックします。すでにパックが存在する場合は、所有者を再解釈することなく再実行します。 そうでない場合は、仕様を作成し、一度確認します。

**ゲート — 仕様確認** 新規パックは、実行前に所有者から1つの確認を取得します。すでに保存された定義を持っているパックはいません。 先月定義したレポートを記述する誰かを再試すことは、このコマンドが壊れている感じを作る最速の方法です。

## ステップ2 — コンテキストスナップショット(ビジネスパルス)

パックが実行した後、同じ期間の`business-pulse`を呼び出します。

- **で行く:** パックの対象となる期間。
- **出ます:** 現金、販売傾向、パイプライン、時計リスト、および注意が必要なもの。

パルスはコンテキストではなく、第二のレポートです。 パックが常に上昇する質問に答えます:数字が移動しましたが、ビジネスは良いですか?

**門限はございません。** どちらの手順も読み取り専用です。何も送信、投稿、またはレジャーに書かれていないので、所有者がそれらの間で承認するのは何もありません。

## ステップ3 — ひとつの事として届ける

一つのメッセージ、この順序で:パックの要約、それから2つまたは3ラインの脈拍は、そしてワークブックを。

レイ・オコンキーコは、オコンキーコの機械で月パックを取得します。昨年、乗組員による収益、ARエイジング、収入の割合としての労働、そしてそれ以下:60日を過ぎた2つの請求書で現金61,400ドル、まだ1つのバン。 彼はナイネット秒で読むと、月曜日が何であるかを知る。

決して2つの別々の成果物を送っていません。パックとパルスが別々に受け取ることは、読み取るべき2つのことです。一緒にそれは1つのブリーフィングです。

家のアーティファクトスタイル( `../../shared/artifact-style.md`)を使用して、HTMLのアーティファクトとしてブリーフィングするレンダリング — チャットサマリーとワークブックに添加し、交換しません。 パックの見出しメトリックは、コンテキストラインとして比較して統計タイルです。グループ化されたレポート列は、表数の表です。パルスコンテキストは、以下の各パネルに座っています。そのウォッチリストアイテムは、ステータスピル(ワーンまたはクリティカル)を運ぶ。 1つの静かなフッターラインで名前を付けたソースを下します。

## ステップ4 - 一度、アカデミーを設定

**オーナーが見つけた実行後、一回スケジュールを配信します。** 以前は、パックに付属した10年がまだサブスクリプションピッチである。

つまり「毎週月曜日の朝にこんなに良い?」と聞かれ、`report-builder`で記帳定義で10年を節約し、1行で確認します。

それからそれを表彰します。すべてのスケジュールされた実行は、質問無しでステップ1から3を繰り返します、再確認なし、そして何の年もオファーしません。所有者に何かがスケジュールされていることを尋ねる予定されたレポート。

いや、沈黙に、それをドロップして、もう一度尋ねないでください。

対話的な実行のみで、スケジュールされたものはありません。配信されたものの1行に閉じて、最も関連性の高い次のステップと、近くの他の2つで:

- パックがキャッシュの質問を提起した場合:「キャッシュ予測」は`cash-flow-snapshot`を実行します。
- パルスがオーバーデューARをフラグした場合: "who owes me money" run `invoice-chase` .
- パックトラックの変更:「レポートを作成」が実行されます`report-builder`。

マックス3つのオファー。このセッションを低下させ、提供者を繰り返すことはありません。

## ステップ5 - 停止せずに細い走りを処理します

スケジュールされた実行は、すべてのコネクタが健康かどうかで起こります。 ソースがダウンしている場合は、`report-builder` メトリック "n/a" とソースの名前のマークをマークします。 パックはまだ出荷されます。

**データの不完全化のため、スケジュールされた配信をスキップしないでください。** 1つのギャップとノートが便利です。 サイレントマンデーは、プラグインが壊れているので読みます。所有者は期待を止めます。

所有者がコネクタが全くない場合、CSVパスはパックです。エクスポートを一度依頼し、ファイルから同一のレポートを実行し、cadenceを保つ。

## 何をすべきか

- **保存パックの所有者を再インタビューしないでください。** 保存された定義を最初にチェックし、実行するたびに確認します。
- **レポートロジックを再構築しないでください。** `report-builder` スペック、数学、およびワークブックを所有しています。
- **パルス番号を返さない。** `business-pulse` 所有しているので、図の1セットがあります。
- **年2回は提供しません。** 一度, 実行後, その後、再び.
- **スケジュールされた実行で何かを尋ねないでください。** スケジュールされたと、ループの所有者なしで到着することを意味します。
- **コネクターが失敗したので、実行をスキップしないでください。** 名付けた隙間で発送します。
- **パックとパルスを2つのメッセージとして配信しないでください。** ワンブリーフィング、1つの読み取り。

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: report-pack
description: Delivers the owner's custom recurring report pack on a set cadence — runs the saved report definition from report-builder, wraps it in a business-pulse snapshot so the numbers have context, and hands over one chat summary plus the workbook. Defined once, then delivered on schedule without being asked again. Runs on any single connected data source, or entirely from an uploaded CSV or XLSX. Use it when the owner asks for their report pack, their weekly or monthly numbers, "send me the usual report," "run my report pack," "set this up to come every Monday," or "I want these numbers on a schedule."
---

# Report Pack

Chain two skills so the owner's recurring numbers arrive on their own, with enough context to act on: `report-builder` for the pack itself, `business-pulse` for the surrounding picture.

Owners already have the report they want in their head. What they do not have is it showing up on Monday without them chasing it. That is the whole job here.

## Step 1 — The report pack (report-builder)

Invoke `report-builder`. It owns the spec, the data pull, the math, and the workbook — do not rebuild any of that here.

- **Goes in:** the owner's description of the pack, or the name of a saved one.
- **Comes out:** a chat summary, an XLSX workbook, and a saved definition.

`report-builder` checks its saved definitions first. If the pack already exists, it reruns without re-interviewing the owner. If it does not, it builds the spec and confirms it once.

**Gate — spec confirmation.** A brand-new pack gets one confirmation from the owner before it runs. A pack that already has a saved definition does not. Re-asking someone to describe a report they defined last month is the fastest way to make this command feel broken.

## Step 2 — The context snapshot (business-pulse)

After the pack runs, invoke `business-pulse` for the same period.

- **Goes in:** the period the pack covered.
- **Comes out:** cash, sales trend, pipeline, watch list, and the one thing needing attention.

The pulse is context, not a second report. It answers the question the pack always raises: the numbers moved, but is the business fine?

**No gate here.** Both steps are read-only. Nothing is sent, posted, or written to a ledger, so there is nothing for the owner to approve between them.

## Step 3 — Deliver as one thing

One message, in this order: the pack summary, then the pulse in two or three lines, then the workbook.

Ray Okonkwo at Okonkwo Mechanical gets his Monday pack — revenue by crew versus last year, AR aging, labor as a percent of revenue — and under it: cash at USD 61,400, two invoices past 60 days, one van still down. He reads both in ninety seconds and knows what Monday is.

Never send two separate deliverables. A pack and a pulse arriving apart is two things to read; together it is one briefing.

Render that briefing as one HTML artifact using the house artifact style (`../../shared/artifact-style.md`) — additive to the chat summary and workbook, never a replacement. The pack's headline metrics are stat tiles with their comparisons as context lines; the grouped report rows are a table with tabular-nums; the pulse context sits in its own panel below, its watch-list items carrying status pills (warn or critical); down sources named in one quiet footer line.

## Step 4 — Set the cadence, once

**Offer the schedule one time, after a run the owner found useful.** Not before — a cadence offered on a pack nobody has seen yet is a subscription pitch.

Ask it plainly: "Want this every Monday morning?" On a yes, save the cadence with the report definition in `report-builder` and confirm in one line: "Saved. This runs every Monday morning."

Then honor it. Every scheduled run repeats Steps 1 through 3 with no questions, no re-confirmation, and no cadence offer. A scheduled report that asks the owner anything has stopped being scheduled.

On a no, or on silence, drop it and never ask again.

On an interactive run only — never a scheduled one — close with one line on what was delivered, then the single most relevant next step and at most two others nearby:

- If the pack raised a cash question: "cash forecast" runs `cash-flow-snapshot`.
- If the pulse flagged overdue AR: "who owes me money" runs `invoice-chase`.
- To change what the pack tracks: "build me a report" runs `report-builder`.

Max three offers. Never repeat an offer the owner declined this session.

## Step 5 — Handle a thin run without stopping it

A scheduled run happens whether or not every connector is healthy. If a source is down, `report-builder` marks that metric "n/a" and names the source; the pack still ships.

**Never skip a scheduled delivery because data was incomplete.** A pack with one gap and a note is useful. A silent Monday reads as the plugin being broken, and the owner stops expecting it.

If the owner has no connectors at all, the CSV path is the pack. Ask once for the export, run the identical report from the file, and keep the cadence.

## What not to do

- **Do not re-interview the owner about a saved pack.** Check the saved definition first, every run.
- **Do not rebuild the report logic here.** `report-builder` owns the spec, the math, and the workbook.
- **Do not recompute the pulse numbers.** `business-pulse` owns them, so there is one set of figures.
- **Do not offer the cadence twice.** Once, after a useful run, then never again.
- **Do not ask anything on a scheduled run.** Scheduled means it arrives without the owner in the loop.
- **Do not skip a run because a connector failed.** Ship it with the gap named.
- **Do not deliver the pack and the pulse as two messages.** One briefing, one read.

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
