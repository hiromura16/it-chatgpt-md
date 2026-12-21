# タイムシートの取入口

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/payroll-prep/reference/timesheet_intake.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/payroll-prep/reference/timesheet_intake.md`

# タイムシートの取入口

期間、ロスター、そしてどこからでも時間を取得する。

---

## 期間の設定

何かを引っ張る前に、すべての4つを確かめてください。

- **期間の開始と終了** — 包括的な日付
- **支払期限** — 実際に土地を敷いたとき
- **支払頻度** — 週単位、隔週、半月、月単位
- **誰がこの実行中なのか** — 時給の乗務員、給与のスタッフ、または両方

週単位で半月単位で常に混合される。隔週は2週間ごとに、26は1年を走る。半月は15日と最終日、24日の実行である。所有者が「月に切る」と述べると、最後の期間は14日までに1回目を走った場合、想定するよりも尋ねる。

**月間は、月間は、最も期間の境界が重要である。** 週 31 を争う仕事の費用がかかるが 1 つのペイチェックのための 2 か月に時間がある。支払期間全体を維持し、本は分割を処理することを同期させる。

---

## ルースター

アクティブな従業員リストをプルし、最後に実行するのに比較します。

| 変更点 | 対応方法 |
|---|---|
| 新規採用中性 | 開始日と除外される時刻を確認します |
| 終了日 | 最終日、未使用のPTOペイアウトを省略した場合は、最終チェックが状態ルールの異なるタイミングを持っているかどうかを確認します。 |
| 出発日 | 支払済か未払いを確かめて下さい、PTOが引かれるかどうか |
| 過去の期間を支払った人、現在欠席 | フラグします。 これは、記録された終了または欠落したタイムシートです |
| 雇用記録無しで新しい人 | それをフラグします。. 決して、ロスターにない人を支払う |

---

## ソース: ガスト

何かを引っ張る前に、 `list_payroll_blockers` 呼び出して、SKILL.md のステップ 2 ごとに英語をプレーするために任意のブロッカーを翻訳します。それらは、グストまたは実行シートとして出荷するランステージかどうかを決定します。

次に、`list_employees`と`list_pay_schedules`をプルします。 ヘッドカウントを報告する会社に空にするか、またはブロックャがエラーを呼び出すと、ソースが配信されていないことを意味します。 これにより、Gistoパスを停止し、そう言ってください。 実行シートパスは結果です。

用具による引き、用具:

| 入力 | ツール | こんな感じで読んでください。 |
|---|---|---|
| 営業品目 | `list_time_records` (開始と終了) | チェック `source` 最初に. `native` : クロックイン、クロックアウト、ブレイクアウトでシフトします。 `third_party` : タイムシート; `get_time_sheet` 日あたりのラインのタイムシートのトップレベルのIDに。 `none` : ここ数時間、スプレッドシートパスを使用します。 |
| 取消し | `list_time_off_requests` (ペリオド, `status: approved` ) | 承認された日は、PTOや病気として支払われます。 保留はフラグです。 ノートはツールによって保護されています。 それらに尋ねないでください。 |
| バランス | `get_time_off_balances` | 利用可能な、accrued、使用、ポリシーごとの保留。 ポリシー名は、期限切れのスコープを必要とします。ポリシーのuidに一致することなく。 オーバーバランスチェックをフィードします。 |
| Roster, rates, classifications | `list_employees` およびその補償 | 雇用状況と有効フラグは、別々のフィールド(下)です。 |
| プライマリラン | `list_payrolls`, `get_payroll` | 最後の処理された実行のパーパーソン合計、比較。 |

所有者が記入するパンチを欠落させると、 `record_time` 、SKILL.mdのステップ2ごとに — 所有者が最初に示した時間だけ。 必要なパラメータとidとre-readトラップは `record_time` 行の列 `../../../shared/connector-call-shapes.md` ; このファイルはそれらを繰り返すことはありません。

料金は、タイムシートからではなく、グストから来ます。 紙のタイムシートに書かれた料金は、レコードではなく、ノートです。

---

## ソース: QuickBooksの給与

従業員のロスターを引き出し、タイプを支払い、頻度、雇用状況、PTOポリシー残高、支払スケジュールと周波数、および前回比比較のための最終完了した実行。 実行詳細は、従業員のロースが支払う時間、およびそれらの時間のソースを運ぶので、タイムシートソースエントリはマニュアル1から区別されます。

料金は、ここでのペイロールレコードから来ています。

このソースで右になれる3つのこと:

- **雇用状況と有効フラグは、別々のフィールドです。** アクティブにフラグが付けられた人は、支払いや支払済の休暇をしても構いません。 誰も含む前に読んでください。
- **社員一同、多くの給与を持たせます。** ほとんどの人は0時間で座っています。その速度から1回が返されたのではなく、その速度から合計。
- **社員の応援ページ。** 集計前の全てのページを読んで、部分的なロースターは、終端から落ちたままに黙って短くします。

---

## ソース:スプレッドシートアップロード

フォールバックパスと共通点。小さなクルーが紙、共有シート、またはホワイトボードの写真で実行されます。

合理的なレイアウトを受け入れ、それをマップします。期待される列が、それらは名前付けされています。

- 従業員名またはID
- 日 時
- 時間 で、時間 アウト
- 数分を割る、またはブレイクするフラグが既に引き落とされている
- シートが既に合計されていれば時間、
- 追跡される場合の仕事、クラス、または費用コード、
- 支払のタイプ: 規則的な、PTO、休日、無払い

**シートが壊れるのにどの規則を使用するか尋ねて下さい。** 既にランチをネットアウトするシートは、そうでないと処理し、一日に半分ずつ全員を交換します。この1つの質問は、最も一般的なアップロードエラーが発生したのを防ぎます。

シートがすでに合計されている場合、パンチが存在するときには、パンチからまだ交換します。 全体だけが存在する場合、それらを使用して、そう言ってください。異常にパンチタイムに依存するチェックが実行されないため、所有者は安全ネットがオフであるかどうかを知る必要があります。

---

## ノーマライズ

1日1列ずつ作成します。

``````text
スタッフ | 最新情報 | インフォメーション | スタッフ break_min | 定例 | ot | pto | 定休日 | 仕事
``````

この正直に保つルール:

- オーナーの方針がそうでなければ、真夜中を横断するシフトは開始日に属します
- 一人の人のための重複エントリが自動的に結合されることはありません。
- 未知の行が、未知のとおりに記録された時間がないと推定されない
- ラウンドは、所有者の規定方針に従います。ポリシーなしで、すべてのラウンドでラウンドしないでください

---

## 作業例

オコンプレックス機械、週末3/15、クルー5回。

- 接続されていない。レイは共有シートをインタイムアウト時間にアップロードし、差し引かれていないことを分割します。
- 確認: 休憩は30分前払い、毎日取られた、パンチされていない。
- 先週のロスターが、新しいアレントニー、ディーは水曜日に始まりました。
- 3/12のマーカスの1列は6:40 AMで、出ません。

報告: 5人、214時間読み取り可能、1シフトなし(マーカス、木曜日)、1新規雇用で1時間確認

---

<details>
<summary>原文を開く</summary>

````text
# Timesheet Intake

Setting the period, the roster, and getting hours in from wherever they live.

---

## Period setup

Confirm all four before pulling anything:

- **Period start and end** — inclusive dates
- **Pay date** — when money actually lands
- **Pay frequency** — weekly, biweekly, semimonthly, monthly
- **Who is in this run** — hourly crew, salaried staff, or both

Biweekly and semimonthly get mixed up constantly. Biweekly is every two weeks, 26 runs a year. Semimonthly is the 15th and the last day, 24 runs. If the owner says "twice a month" and the last period ran the 1st through the 14th, ask rather than assume.

**Period boundaries matter most at month end.** A week that straddles the 31st has hours in two months for job costing but one paycheck. Keep the pay period whole and let the books sync handle the split.

---

## Roster

Pull the active employee list and compare it to the last run.

| Change | What to do |
|---|---|
| New hire mid-period | Confirm the start date and that hours before it are excluded |
| Termination | Confirm the final date, unused PTO payout if owed, and whether a final check has different timing under state rules |
| On leave | Confirm paid or unpaid, and whether PTO is being drawn |
| Someone paid last period, absent now | Flag it. This is either a termination nobody recorded or a missing timesheet |
| Someone new with no hire record | Flag it. Never pay a person who is not on the roster |

---

## Source: Gusto

Before pulling anything, call `list_payroll_blockers` and translate any blockers to plain English per Step 2 of the SKILL.md — they decide whether the run stages in Gusto or ships as a run sheet.

Then pull `list_employees` and `list_pay_schedules`. Either empty on a company that reports a headcount, or a blockers call that errors, means the source is not delivering — stop the Gusto path and say so; the run sheet path is the outcome.

Pull, tool by tool:

| Input | Tool | Read it like this |
|---|---|---|
| Hours | `list_time_records` (period start and end) | Check `source` first. `native`: shifts with clock-in, clock-out, breaks. `third_party`: timesheets; `get_time_sheet` on a timesheet's top-level id for per-day lines. `none`: no hours here, use the spreadsheet path. |
| Leave taken | `list_time_off_requests` (period, `status: approved`) | Each approved day is paid as PTO or sick, not as worked. Pending is a flag. Notes are withheld by the tool; do not ask for them. |
| Balances | `get_time_off_balances` | Available, accrued, used, pending per policy. Policy names need the time-off-policies scope; without it match on policy uuid. Feeds the over-balance check. |
| Roster, rates, classifications | `list_employees` and its compensations | Employment status and the active flag are separate fields (below). |
| Prior run | `list_payrolls`, `get_payroll` | The last processed run's per-person totals, for the comparison. |

A missing punch the owner fills in is written with `record_time`, per Step 2 of the SKILL.md — owner-stated times only, shown first. The required parameters and the id and re-read traps are in the `record_time` row of `../../../shared/connector-call-shapes.md`; this file does not repeat them.

Rates come from Gusto, never from the timesheet. A rate written on a paper timesheet is a note, not a record.

---

## Source: QuickBooks Payroll

Equal footing with Gusto, not a lesser path. Pull the employee roster, pay type and rate with its frequency, employment status, PTO policy balances, the pay schedule and frequency, and the last completed run for the prior-period comparison. The run detail carries per-employee gross pay, hours, and the source of those hours, so a timesheet-sourced entry is distinguishable from a manual one.

Rates come from the payroll record here too, never from the timesheet.

Three things to get right on this source:

- **Employment status and the active flag are separate fields.** Someone flagged active can still be not-on-payroll or on paid leave. Read both before including anyone.
- **One employee can carry many pay rates.** Most sit at zero hours. Total from the rate with hours against it, not the first one returned.
- **The employee roster pages.** Read every page before totaling; a partial roster silently shorts whoever fell off the end.

---

## Source: spreadsheet upload

The fallback path, and a common one. Small crews run on paper, a shared sheet, or a photo of a whiteboard.

Accept any reasonable layout and map it. Expected columns, however they are named:

- Employee name or ID
- Date
- Time in, time out
- Break minutes, or a flag that breaks are already deducted
- Hours, if the sheet is already totaled
- Job, class, or cost code, if tracked
- Pay type: regular, PTO, holiday, unpaid

**Ask which convention the sheet uses for breaks.** A sheet that already nets out lunch, processed as though it doesn't, shortchanges everyone by half an hour a day. This one question prevents the most common upload error there is.

When the sheet is already totaled, still recompute from the punches when punches exist. When only totals exist, use them and say so — the anomaly checks that depend on punch times will not run, and the owner should know which safety nets are off.

---

## Normalizing

Produce one row per person per day:

```
person | date | in | out | break_min | regular | ot | pto | holiday | job
```

Rules that keep this honest:

- A shift crossing midnight belongs to the day it started, unless the owner's policy says otherwise
- Overlapping entries for one person are never merged automatically — they are flagged
- A row with an in and no out gets hours recorded as unknown, not estimated
- Rounding follows the owner's stated policy; with no policy, do not round at all

---

## Worked example

Okonkwo Mechanical, week ending 3/15, five on the crew.

- Gusto not connected. Ray uploaded a shared sheet with in and out times, breaks not deducted.
- Confirmed: breaks are 30 minutes unpaid, taken daily, not punched.
- Roster matched last period except one new apprentice, Dee, started Wednesday.
- One row for Marcus on 3/12 has a 6:40 AM in and no out.

Reported: 5 people, 214 hours readable, 1 shift with no clock-out (Marcus, Thursday), 1 new hire to confirm hours for (Dee, started 3/12).
````

</details>
