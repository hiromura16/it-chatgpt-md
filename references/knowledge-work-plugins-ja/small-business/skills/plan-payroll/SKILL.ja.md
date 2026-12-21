# 給与支払いを計画する

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/plan-payroll/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/plan-payroll/SKILL.md`

## 定義情報

- 登録名　`plan-payroll`
- 用途　ペイロール・カンファレンスのチェーンエンドを最後まで実行 — キャッシュ・フロー・スナップショット、ランク、ドラフトでペイロール・ウィンドウを渡るキャッシュ・オーバー・インボイス・リマインダーを予測して、どのギャップをクローズし、タイムシートを組み立て、あらゆる異常にフラグを立て、ペイロール・プレップで実行します。 Gusto の実行は、所有者が送信するステージです。 QuickBooks Payroll または有料システムがない場合には、最後のステップは、所有者のキーを検証された実行シートです。 ペイロールボタンを押さないチェーンです。 レジャー(MYOB、NetSuite、QuickBooks、Xero、または Zoho Books)にGmailまたはM365、PayPal、Square、Stripe、およびGustoまたはQuickBooks Payrollを追加詳細を作成してCSVとタイムシートのアップロードに戻ります。 「給与を稼ぐ」というような心配は、いつでも使う「給与を稼ぐ」と「給与が金曜日に過ぎている」「プランの給与」とか「乗務員の支払いが十分だ」とか、「給与を履く必要があるけどお金がきつく」といった。オプションの基準や支払方法の引数を受け入れます。


# プラン・ペイロール

注文する3つのスキル:給与が覆われていることを知っています。, それがない場合はギャップを閉じます, その後、それを実行.

オーナーは、ここで2つの別々の質問をしません。 「給与を稼ぐ」と「給与を実行」は1つの心配であり、2つのセッションでそれらを分割することは、銀行残高を最初にチェックすることなく、11pmで実行がキーを取得する方法です。

引数をパース:

- `--horizon` (デフォルト `30` ) — 日の予測ウィンドウ: 30、60、または 90
- `--payroll-date` (オプション) — 支払期限が実行されます。次の定額支払い日へのデフォルト

## ステップ1 - ペイロールは覆われていますか? (キャッシュフロースナップショット)

Invoke `cash-flow-snapshot` . これは、予測数学を所有しています, 自信のバンド, CSVフォールバック — ここで、そのいずれかを再構築しません.

- **で行く:** 地平線と給与の日付。
- **出ます:** a 30/60/90-day リスクフラグ、チャットサマリー、XLSX という予測。

何も前に 1 行で頂点を言う: 覆われた、タイトな、または名前付き日付のドルの金額で不足している。

**チェーンが次へ進むゲート —。** ペイロールが快適にカバーされている場合は、コレクションのステップをスキップして実行に直進するかどうかを尋ねます。ギャップがある場合は、それを提示し、ステップ2の前に「収集できるものを見る」明示的な待機を待ちます。

## ステップ2 — ギャップを閉じる(請求書ケース)

Invoke `invoice-chase` . これは、ランキング、トーンマッチング、および請求書のパスを送信します。

- **で行く:** ギャップ量と土地の日付、ステップ1から。
- **出ます:** オーバーデュー請求書をそれぞれドラフトリマインダーでランク付けし、PayPal が送信するような PayPal 発行されたインボイスとメールドラフトとして残ります。

ランキングをステップ1にまとめて、実際に給与ギャップを閉じるかどうかを調べます。 45日間で支払うリマインダーは金曜日の実行には何もしません。

**ゲート — 承認なしで送信する何もない。** 所有者が送信すると言うまでだけ、リマインダーまたは名前のバッチとしてDrafts。

## ステップ3 — 実行をステージ(ペイロールプレップ)

Invoke `payroll-prep` . これは、期間の設定、時間合計、異常チェック、および本同期を所有しています。

- **で行く:** 支払期間、ロスター、およびステップ1の現金評決
- **出ます:** 人がシートを走る者、その人に対して異常にフラグを立てる者は、その人、合計、および支払い日に必要な現金。

繰り返しではなく、ステップ1を運ぶ。 `payroll-prep`が実行クリアかどうかを報告するときは、このチェーンが既に生成した予測を使用しており、ステップ2は収集する予定です。

**ゲート — フラグ、一度に1つ。** `payroll-prep` それぞれ異常に別々に歩きます。それらを「見栄えがいい」に倒さないで、各人が支払うのです。

**ゲート — 実行自体。** 接続されたグストと, 実行は、グストに段階されます ( `payroll-prep` 承認された入力を書いています `update_payroll` ; `run_payroll` は呼ばれません。 QuickBooks Payroll に接続されたコネクタは読み取りとスタンディングなしの書き込みを保持しているため、この結果は検証済みの実行シート所有者キーです。今日のコネクターが保持されているもの、より少ないパスではありません。 ソースが実際にロスターとスケジュールを返すときだけ、ステージングを保持します。ペイロールプレップは、接続されたソースが従業員を報告するが、誰にも届けられ、チェーンは実行シートに終了し、明確に述べました。 **オーナーがそれを提出する。** どちらも、手作業のエントリーが有効な実行シートであり、完全な結果は劣化したものではなく、その成果を検証します。 これは、Gustoレポートブロッカー — 実行シートがブロックリストを継承する時に含まれます。 `payroll-prep` .

## ステップ4 — ループを閉じる

一つのリキャップ、この順序で:現金の評論家、送信されたもの、そして誰に、リマインダーが変換し、ステージドラン - ヘッドカウント、合計時間、総総括、アカウントを残した現金、支払い日、および残っている任意のフラグ。

レイ・オクオンクオは4ラインでそれを見て:現金ショートUSD 4,200 15th、3つのリマインダーは、カバーを送った6,800、窓の中の2つ、9人のために段階的に実行され、USD 18,340で1つの欠落したパンチがマーカスにはまだ開いている。

## 出力

**所有者の保存された出力設定ごとにステップ4のrecapを渡す — マークダウンファイルへのデフォルトは決してありません。** チェック `## Business context` ブロックの`Output preference` (共有スタイルのガイドルール, `../../shared/artifact-style.md` ):

- **ビジュアルアーティファクト(デフォルト):** 家のスタイルでHTMLページとしてrecapをレンダリング — リードスタットタイル、リマインダーが送信され、そのプロジェクトされたコレクションは表数で、ステージドランの合計は、左上の任意のフラグに丸薬で開く。 予測された現金は、投影される。
- **docx / md / ノニオン / キャンバスの好み:** 同じ内容の形式 — DOCX またはマークダウンファイル、コネクター(名前付き宛先、上書きなし)で作成されるノクションページ、または Canva コネクタを介して作成したカンバ ドキュメント (日付に示されている新しいデザイン、テーブルがリストになる)。Notion や Canva が接続されていない場合は視覚的アーティファクトに戻り、理由は言う。
- **スキルのベスト:** ビジュアルアーティファクトを使うと、この出力は「給与を作れる」という答えが1画面です。

## コネクターの失敗

レジャーが到達可能でない(MYOB、NetSuite、QuickBooks、Xero、またはZoho Books)、停止し、カテゴリでそう言うと、予測はチェーンの基礎です。 決済コネクタやメールコネクター(GmailまたはM365)が故障した場合は、その名前をつけて休息を続行してください。 ペイロールシステムが失敗した場合、中絶ではなく、実行シートパスに落ちる。所有者は、実行できるペイロールを取得します。 実行が本にステージングまたは同期できないとき — ブロック、書き込みアクセスを欠落させる — ステップ4で再キャップして実行シートとブックキーのジャーナルエントリー要約を配信すると言う; `payroll-prep` 's blocker check はどのパスが適用されるかを決定します。

## 何をすべきか

- **給与を提出しないでください。** チェーンステージ、オーナーが提出する。所有者が先に進むように要求しても保持されます。
- **承認なしでリマインダーを送信しないでください。** それ以外の場合、Drafts が指示されるまで。
- **オーナーが「給与をただ実行する」と尋ねたので、ステップ1をスキップしないでください。** キャッシュチェックは30秒で、このチェーンが存在する理由です。
- **ステップ3の予報を返さない。** 1つの現金番号の1セット、一か所から。
- **異常なレビューをバッチしないでください。** 本人の課題につき1人1件を決定
- **ブロックとして欠落したペイロールコネクターを扱いません。** 実行シートは、設計パスです。 支払いソースがない場合、クイックブックスペイロールのチェック、QuickBooksでのビジネスは、多くの場合、Gustoを持っていません。
- **貯金した際に回収された現金を約束しないでください。** 処理されたラベルを写し出します。
- **出生日、在宅住所、銀行番号のSSNを複製しないでください** チェーンの出力( `../../shared/personal-data.md` )のどこにでも。

## チェーンの後

給与は、リマインダーが取り出され、オーナーが提出する段階が決定されます。 自然次のステップは「請求書を支払います」です。 `/pay-the-bills` 画面上の同じキャッシュ画像でベンダー側を処理します。 また、近くの: "キャッシュ予測" ( `cash-flow-snapshot` ) リマインダーが変換する位置を見て、期間ラップ時に「月を閉じる」 ( `/close-month` ). ほとんどの3つでオファーを行い、すでにこのセッションを辞退したオーナーがオファーをスキップします。

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: plan-payroll
description: Runs the payroll-confidence chain end to end — forecasts cash across the payroll window with cash-flow-snapshot, ranks and drafts overdue-invoice reminders with invoice-chase to close any gap, then assembles timesheets, flags every anomaly, and stages the run with payroll-prep. On Gusto the run is staged for the owner to submit; on QuickBooks Payroll, or with no payroll system, the last step is a validated run sheet the owner keys in. This chain never presses the payroll button. Builds on the ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books), with Gmail or M365, PayPal, Square, Stripe, and either Gusto or QuickBooks Payroll adding detail, and falls back to CSV and timesheet uploads. Use it whenever payroll is the worry, including "can I make payroll," "payroll is due Friday," "plan payroll," "will I have enough to pay the crew," or "I need to run payroll but money is tight." Accepts optional horizon and payroll-date arguments.
---

# Plan Payroll

Three skills in order: know payroll is covered, close the gap if it is not, then run it.

Owners do not ask two separate questions here. "Can I make payroll" and "run payroll" are one worry, and splitting them across two sessions is how a run gets keyed in at 11pm without anyone checking the bank balance first.

Parse arguments:

- `--horizon` (default `30`) — forecast window in days: 30, 60, or 90
- `--payroll-date` (optional) — the date payroll runs; defaults to the next scheduled pay date

## Step 1 — Is payroll covered? (cash-flow-snapshot)

Invoke `cash-flow-snapshot`. It owns the forecast math, the confidence bands, and the CSV fallback — do not rebuild any of it here.

- **Goes in:** the horizon and the payroll date.
- **Comes out:** a 30/60/90-day forecast, named risk flags, a chat summary, and an XLSX.

Say the verdict in one line before anything else: covered, tight, or short by a named dollar amount on a named date.

**Gate — where the chain goes next.** If payroll is comfortably covered, ask whether to skip the collection step and go straight to the run. If there is a gap, present it and wait for an explicit "see what we can collect" before Step 2.

## Step 2 — Close the gap (invoice-chase)

Invoke `invoice-chase`. It owns the ranking, the tone matching, and the send path per invoice type.

- **Goes in:** the gap amount and the date it lands, from Step 1.
- **Comes out:** ranked overdue invoices with a drafted reminder each, PayPal-issued invoices queued as PayPal sends and the rest as mail drafts.

Tie the ranking back to Step 1: show what gets collected inside the horizon and whether that actually closes the payroll gap. A reminder that pays in 45 days does nothing for a Friday run — say so.

**Gate — nothing sends without approval.** Drafts only until the owner says send, per reminder or as a batch they name.

## Step 3 — Stage the run (payroll-prep)

Invoke `payroll-prep`. It owns the period setup, the hour totals, the anomaly checks, and the books sync.

- **Goes in:** the pay period, the roster, and the cash verdict from Step 1.
- **Comes out:** a run sheet person by person, every anomaly flagged against the person it belongs to, totals, and the cash needed on the pay date.

Carry Step 1 forward instead of recomputing it. When `payroll-prep` reports whether the run clears, it uses the forecast this chain already produced, plus anything Step 2 is expected to collect.

**Gate — the flags, one at a time.** `payroll-prep` walks each anomaly separately. Do not collapse them into a single "looks good?" — each one is a person's pay.

**Gate — the run itself.** With Gusto connected, the run is staged in Gusto (`payroll-prep` writes the approved inputs with `update_payroll`; `run_payroll` is never called). With QuickBooks Payroll connected, the connector holds the reads and no run-staging write, so the outcome is the validated run sheet the owner keys in — what the connector holds today, not a lesser path. Staging holds only when the source actually returned a roster and a schedule: payroll-prep stops the staging path when a connected source reports employees but delivers none, and the chain then ends on the run sheet, stated plainly. **The owner submits it.** With neither, the deliverable is a validated run sheet for manual entry, and that is a complete outcome, not a degraded one. This includes when Gusto reports blockers — the run sheet inherits the blocker list from `payroll-prep`.

## Step 4 — Close the loop

One recap, in this order: the cash verdict, what was sent and to whom, the projected position if the reminders convert, and the staged run — headcount, total hours, total gross, cash leaving the account, pay date, and any flags left open.

Ray Okonkwo sees it in four lines: cash short USD 4,200 on the 15th, three reminders sent covering USD 6,800, two likely inside the window, run staged for 9 people at USD 18,340 with one missing punch still open on Marcus.

## Output

**Deliver the Step 4 recap per the owner's stored output preference — never default to a markdown file.** Check the `## Business context` block's `Output preference` (shared style guide rule, `../../shared/artifact-style.md`):

- **Visual artifact (the default):** render the recap as an HTML page in the house style — the cash verdict as the lead stat tile, the reminders sent and their projected collections in tabular-nums, and the staged run's totals with a pill on any flag left open. Projected cash is labeled projected.
- **docx / md / notion / canva preference:** deliver the same content in that form — a DOCX or markdown file, a Notion page created via the connector (named destination, never overwriting), or a Canva Doc created via the Canva connector (a new design each run, named with the date; tables become lists); fall back to the visual artifact if Notion or Canva is not connected — and say that is why.
- **Best for skill:** use the visual artifact — this output is one screen that answers "can I make payroll".

## Connector failures

If no ledger is reachable (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books — whichever the owner uses), stop and say so by category — the forecast is the foundation of the chain. If a payment connector or the mail connector (Gmail or M365) fails, name it and continue with the rest. If the payroll system fails, fall to the run sheet path rather than aborting; the owner still gets a payroll they can run. When the run cannot be staged or synced into the books — blockers, missing write access — say so in the Step 4 recap and deliver the run sheet plus the journal-entry summary for the bookkeeper to key in; `payroll-prep`'s blocker check decides which path applies.

## What not to do

- **Do not submit payroll.** The chain stages; the owner submits. This holds even when the owner asks it to go ahead.
- **Do not send a reminder without approval.** Drafts until told otherwise.
- **Do not skip Step 1 because the owner asked to "just run payroll."** The cash check is thirty seconds and it is the reason this chain exists.
- **Do not recompute the forecast inside Step 3.** One set of cash numbers, from one place.
- **Do not batch the anomaly review.** One decision per person per issue.
- **Do not treat a missing payroll connector as a blocker.** The run sheet is a designed path. Check for QuickBooks Payroll before concluding there is no payroll source; a business on QuickBooks often has it without having Gusto.
- **Do not promise collected cash as if it landed.** Projected is projected; label it.
- **Do not reproduce anyone's SSN, date of birth, home address, or bank number** anywhere in the chain's outputs (`../../shared/personal-data.md`).

## After the chain

Payroll is covered, the reminders are out, and the run is staged for the owner to submit. The natural next step is "pay the bills" — `/pay-the-bills` handles the vendor side with the same cash picture on screen. Also nearby: "cash forecast" (`cash-flow-snapshot`) to watch the position as the reminders convert, and "close the month" (`/close-month`) when the period wraps. Offer at most three, and skip any offer the owner already declined this session.

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
