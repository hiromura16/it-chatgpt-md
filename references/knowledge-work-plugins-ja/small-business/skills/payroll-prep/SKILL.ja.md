# 給与計算の準備をする

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/payroll-prep/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/payroll-prep/SKILL.md`

## 定義情報

- 登録名　`payroll-prep`
用途
  誰が不足することなく実行する準備ができ、給与をゲット:タイムシートをプル
  から Gusto、QuickBooksの給与計算、またはアップロードされたスプレッドシート、合計規則的な、
  オーバータイム、PTO
  人によって時間、それが見つける異常にフラグを付けて下さい — 逃されたパンチ、残業
  スパイク、レート変更、中性採用および終了、オフ時間
  スケジュール — 所有者が行を承認する実行を前に段階的に
  ドルの動き。異常は常に上昇し、静かに修正されることはありません。一度
  所有者はそれを実行します。, レジャーへのジャーナル投稿や、
  bookkeeper。 ペイロールがすべてで来るとき、このためにリーチ
  — 「給与を履行」「給与が支払われている」 「時間カードのチェック」 「全員を支払った」
  時計切れ、「乗組員が入れた時間は何時間も経った」 「なぜ給与が高い」
  今週は「金曜日にみんなを支払います」と、その後使用してみる
  オーナーが給与がクリアかどうかを心配しているときにキャッシュフロースナップショット。


# ペイロールプレップ

誰が支払われる前に、すぐに時間を取得する。

Payrollは、エラーのための少なくとも部屋で財務ワークフローです。間違った請求書が翌週に修正されます。間違ったペイチェックは、家賃をカバーすることができない人であり、所有者が乗組員を失う最速の方法です。このスキルのすべてのものは、その不法の周りに構築されています:マシンは組み立ててチェックします、所有者は決定します。

## ステップ1 — それ以外のものの前に期間を修正

支払い期間の開始日と終了日、支払日、およびこの実行中の人を確認します。 期限が誤った重複をしたり、誰かの支払いの週をスキップしたり、月が終わる期間が経過したときに驚くべき簡単な間違いです。

ルースターも確認:中ペリオドを始めた新しい雇用、誰が終了したか、誰が残っているのか。参照してください `reference/timesheet_intake.md` .

## ステップ2 — タイムシートをプルする

**Gusto 接続** , まず、グスト自身に何かを立っているか尋ねます: 何も構築する前に、その給与-ブロッバーチェック ( `list_payroll_blockers` ) を呼び出します. ブロックが戻っていれば、それぞれを普通の英語に変換します。つまり、修正した人、どこにいるのかです。 例えば「未サポートの決済チェック」とは、統合が段階的にできない紙のチェックで支払う会社なので、所有者は直接Gustoの一部を運営しています。 「銀行口座はPrad経由で接続されていない」とは、所有者がGustoの設定で銀行を接続することを意味します。 この実行がSalaried-onlyである場合でも、「時間的に従業員がサポートされていない」というアカウントレベルでブロックすることができます。 遮断器はルーティング信号ではなく、失敗です。実行はまだここに構築され検証され、実行可能は、ブロッカーリストと一緒に走るランシートになります。

それから、それぞれのツールから、期間の入力をそれぞれ引きます。 **日:** `list_time_records` 支払期間の`source`フィールドを読んでください。 `native` クロックイン、クロックアウト、ブレイクアウトでシフトを返します。 `third_party` 会社のタイムトラッキングパートナーからタイムシートを返し、 `get_time_sheet` は 1 つの行のアイテムを 1 日ごとに 1 つに渡します(ネイティブシフト ID を拒否します)。 `none` つまり、この会社に数時間しか持たないため、下図表の配布経路は供給しています。 **休息:** `list_time_off_requests` 期間の期間 `status: approved` — 承認された日は、PTOや病気として支払われ、働いたことのない、保留中のリクエストは、有給の日ではなく、フラグです。 **バランス:** `get_time_off_balances` , は、 "利用可能な残高を超えたPTO" チェックのステップ 4 に反して読みます. **レートと分類:** からロスター `list_employees` 一人ひとりの補償で 料金は、グストから来ています。 これらは `../../shared/connector-call-shapes.md` の呼び出し形式です。

**オーナーが記入できるパンチを欠かせません。** ステップ4は、時計を使わずにシフトをフラグし、所有者がリアルタイムに与えるとき、`record_time`はそれらを書き込みます。所有者が最初に示した時間だけ、そして2番目のエントリではなく既存のシフトの`update`として。 欠落(タイムゾーン、Gistoの独自のトラッキングでジョブを中断するパラメータは、IDがシフトとしてカウント)と1つの再読み込みトラップ(契約者の確認した時間は空白クロック時間に戻ります。もう一度書きません)は`record_time`行に含まれています `../../shared/connector-call-shapes.md`。 呼び出し前の行を読みます。 パンチを変化させるスキルは、唯一、想定される時間が決して記述されていない。

**ソースが何かをステージする前にデータを返していることを確認します。** ルースター( `list_employees`)とスケジュール( `list_pay_schedules` )をプルします。 リストが空に戻り、またはブロッカーが応答するのではなくエラーを呼び出す間、ヘッドカウントを報告する会社は、接続されているが配信されていないペイロールソースです。 ステージングパスを止めて、一行で「グストは接続していますが、従業員や支払いスケジュールは返さず、ステージングはできない」と言い、下図表のパスを提供できます。 空のロスターから実行をビルドし、データがそこにある証拠として緑の接続バッジを扱いません。

**QuickBooks Payroll が接続されている** 、そこから同じフィールドをプルします。 ここには2つの異なる失敗が見え、所有者はそれらを異なっていると聞きます。 アナウンス **空のソース** (Gustoの一覧は、ヘッドカウントを報告する会社に行がない場合) はデータギャップです。つまり、実行シートを使用します。 A **自己矛盾の源** ツールの欠陥です。 `qbo_payroll_get_company_payroll_readiness` 回答の答え `has_employees: false` とりあえず `run_payroll_ready: false` しばらくの間 `qbo_payroll_get_employees` 同じ会社で返す `total_count` 50 のどちらかが真似できない 会社は、会社が持つデータ量に依存しています。 この場合、従業員リストをロスター(返された行の呼び出しです)に使用し、readiness が準備されていないと実行を段階的にしないようにし、所有者に両方の番号を 1 行で言うと、矛盾は "準備ができていない"後ろに隠さではなくレコード上にあります。 その後、そのroster で下のスプレッドシートパスを取り出します: 検証された実行シートは、所有者キーをQuickBooks Payroll に 結果は、空のソースと同じです。 これは、フォールバックではなく、ファーストクラスのソースです。 支払タイプ、料金および頻度、雇用状況およびPTOの方針バランスとフル従業員のロスターを運びます;支払スケジュールおよび頻度;そして最後の完了された操業は/従業員の総郵便物と支払、時間および税務線と。 タイムシートから来た時間がレコードはそう言っているので、ステップ4で異常にチェックするものです。

このソースに固有の2つの注意。従業員は、アクティブなフラグとは別々の雇用状況を運びます。そのため、誰かがアクティブにマークされた人は、まだオン・ペイロールや支払済休暇にすることはできません。実行中に誰を置く前に両方を読みます。そして、単一の従業員は、ゼロ時間で座っている数十以上の支払い率を保持することができます。したがって、実際に最初のレートではなく、それに時間を持っているレートから合計。

**なし** , アップロードされたスプレッドシートまたはCSVを取って下さい. これは完全にサポートされているパスです — 検証済みの実行シート所有者のキーは、そのペイロールプロバイダに完全な結果です. 多くの小さな乗組員はまだ週の終わりに撮影した紙のタイムシートで実行されます, そしてそれはあまりにも動作します.

日、時、休憩、定時間、過時間、PTO、および業務がジョブに労力を追跡する場合のジョブまたはクラスのいずれか1列に正規化します。

## ステップ3 - 時間の合計

通常の、過度、ダブルタイム、PTO、休日、および1人当たりの未払いの時間、その後、実行のために。

期限切れのルールは、状態によって変化し、ビジネスが人々を分類する方法によって、誰かがそれらを誤ったアンダーペイする。所有者の記載された規則を使用し、そして1つがないとき、プレーンウィークリーオーバータイムのデフォルトを使用して、適用した規則を言います。 `reference/anomaly_rules.md` 計算エッジ - 週中料金の変更、マルチジョブの日、および深夜交差をシフトします。

**パンチをパンチにしないように、想定した時間でパンチを埋める。** 時計の入ったシフトとクロックアウトが不明な時間がないため、未知の時間が報告される。

## ステップ4 - 異常にすべてのフラグ

これは、スキルのコアです。 `reference/anomaly_rules.md` でフルチェックを実行し、その人の名前、日付、および具体的に間違っているものをすべて表面します。

- パンチを欠かせ、時計を切らないでシフト
- 上記の不在のパターンは、両方の数字で
- 普段は仕事で働く人のためのゼロ時間
- スケジュールが何を呼び出すかをよく上回る時間
- 最後の実行以来のレート変更
- 重複または重複したエントリ
- 利用可能なバランスを超えたPTO
- 誰かがこの1から欠落している最後の期間を支払った
- 採用記録がない新規の人

**旗は所有者に行きます。彼らは静かに修正されることはありません。** パンチが欠いたのは、従業員と所有者だけが知っているという本当の答えであり、その途中で盗まれた推測は、レポート上で正しいように見える間違ったペイチェックになります。

## ステップ5 - 承認する前に実行を表示する

実行シートを提示:人によって、タイプ、総支払い、およびその属する人に添付されているすべてのフラグ。その後、合計 - 合計時間、総総所得、雇用主税、および利用可能な場合の貢献、合計現金が必要、および支払日。

前の期間と比較し、10%を超える移動を記述します。 4,000米ドルのジャンプした給与は理由を持ち、所有者は銀行残高でそれを見つけるのではなく、このスキルからそれを聞いてください。

キャッシュデータが利用できる場合、実行がクリアであるかを言います。もしそれが利用できない場合は、その代わりにそれを暗黙的に意味するのは良いです。

## ステップ6 — フラグを解決する、一度に1つ

オーナーを各フラグで歩きます。それぞれが発見されたもの、左がそのままに、何をしたいのか、そして自分が何をしたか。答えを録音してそれを適用する。

フラグを単一の「見栄えがいい?」の質問にバッチしない。それぞれは人一人の支払いである。

## ステップ7 - 承認ゲート

**所有者が明示的に実行を承認するまでのステージはありません。**

申し立てる前に、州はっきりと述べています。人数、総時間、総合計金額、口座を離れる現金、支払日、およびそのフラグのカウントが開封されるようにしました。

それから尋ねなさい。この門をスキップしたいの所有者は、一度、そして何も選択せずに、間違った走りが直接預金の土地後に戻って取ることができるものではないので、それが滞在するべきだと伝えるべきである。

Gusto が接続して実行を段階的に: 処理されていないペイロールと `list_payrolls` フィルタリング `processing_statuses: unprocessed` と と は `end_date` 数週間先(日付フィルターは支払期限にあり、まだ終了していない期間を逃すことができる)、最も近いチェック日で1つを取る、それを読む `get_payroll` 、それから承認された時間、PTOおよびとあらゆるボーナス ラインをと書きます `update_payroll` . 二つの形状の物質と両方が `../../shared/connector-call-shapes.md` : 値 **交換する** むしろ、追加するよりも、「Give Maria 5 時間」は、最初に所有者に示した新しい合計を「40 → 45」送ることを意味します。そして、ロスターがまだ材料化されていない給与は1つの空を取ります `update_payroll` 実際のものの前にそれを暗記するために呼びます。 残します `run_payroll` 一人で — 所有者のボタンです, グストで. QuickBooks Payroll に接続されたコネクタは、読み取り(ロスタ、レート、スケジュール、準備、最終実行)とラン・ステージング・書き込みなしを保持しているため、結果には、検証済みの実行シートが所有者のキーである。 これは、コネクタが今日保持しているものではなく、より少ないパスである。 **オーナーがそれを提出する** いずれかのシステムで。 どちらも、検証済みの実行シートを手動入力に出力します。 ステップ2からグストのブロッカーが接続を経由してステージングを防ぐ場合、検証済みの実行シートとプレーン・イングリッシュ・ブロッカーリストは結果です。つまり、問題として扱いません。

## ステップ8 - 書籍に同期する

実行後、帳簿に記帳簿を掲示します。: 賃金、雇用主税、およびジョブに割り当てられた労働。 機能をテストし、ロゴではなく: コネクターがジャーナルライトパスを持たない接続されたレジャーは投稿を取らないので、一行でバランスの取れたエントリを所有者またはブックキーに渡すと、完全な結果が失敗しません。 実際に実行した金額を確定し、提案されたものではなく、所有者が最後のステップで何かを編集したときに異なる値を確認します。

## 何をすべきか

- **パンチ、レート、分類は推測しないでください。** 未知の時間は、本人と日付で名付けられます。
- **異常を黙って修正しないでください。** 明らかに見えるものであっても。所有者は、あなたがしない何かを知っているかもしれません。
- **給与を提出しないでください。** ステージを上げ、オーナーが提出する。 `run_payroll`はこのスキルによって呼び出されることはありません。これは、接続されたペイロールシステムがペイロールを実行するための許可されていない、Gustoのために保持されているように正確にQuickBooks給与を保有しています。
- **デルタを `update_payroll` に送らないでください。** その値が置換されます。新しい合計を計算します `get_payroll` , 数字を両方表示し、合計を送信します。
- **オーナーが状態にしなかったパンチを書いてはいけない。** `record_time` 所有者が与えられた時だけを運ぶ, と彼らはエントリを見た後だけ.
- **上記料金を必ずお読みいただき、ご確認の上、ご入金ください。** QuickBooks Payrollでは、ほとんどの人で0時間で多くの料金を運ぶことができます。
- **フラグをまとめて埋めないでください。** それぞれの人に影響する影響を伝えます。
- **フラグの見直しをバッチしない。** 本人の課題につき1人1件を決定
- **ブロックとして欠落したコネクタを扱いません。** スプレッドシートは、検証済みの実行シートアウトで、設計されているパスです。
- **優先順位比較をスキップしないでください。** 説明のない大きな動きは、利用可能な最も有用な警告です。
- **従業員を報告するが、誰を返すかの給与源から実行をステージしないでください。** 接続されたバッジはデータではありません。ソースが配信されていないと、スプレッドシートパスを使用します。
- **従業員のSSN、生年月日、住所、銀行、カード番号を再現しないでください。** 実行シート、チャット、またはレンダリングされたページで。 GustoとQuickBooks Payrollのペイロードはそれらを運びます。 過去にそれらを読みます( `../../shared/personal-data.md` )。

## 出力

**所有者の保存された出力設定ごとに検証済みの実行シートを渡す — マークダウンファイルへのデフォルトは決してありません。** チェック `## Business context` ブロックの`Output preference` (共有スタイルのガイドルール, `../../shared/artifact-style.md` ):

- **ビジュアルアーティファクト(デフォルト):** 実行シートを家様式のHTMLページとしてレンダリングします。 - ヘッドカウント、総括、およびキャッシュは、アカウントを統計タイルとして残し、各人が時間とともに列を出し、表数で支払い、その属する人物に付随するすべてのフラグの丸薬を処理します。 ブロックア、Gustoがそれらを報告するとき、独自の明白な英語パネルを入手してください。
- **docx / md / ノニオン / キャンバスの好み:** 同じ内容の形式 — DOCX またはマークダウンファイル、コネクター(名前付き宛先、上書きなし)で作成されるノクションページ、または Canva コネクタを介して作成したカンバ ドキュメント (日付に示されている新しいデザイン、テーブルがリストになる)。Notion や Canva が接続されていない場合は視覚的アーティファクトに戻り、理由は言う。
- **スキルのベスト:** ビジュアルアーティファクトを使用する — この出力は、所有者が承認する人を個人的にシートすることです。

## 実行後

実行は段階的に、フラグが解決され、書籍のエントリが投稿されます。 現金が心配だったら、次のステップは「給与を稼ぐことができる」です。 `/plan-payroll` 予報と請求書のチェイスが次の実行前に実行されます。 また、近隣:「キャッシュ・予測」( `cash-flow-snapshot` )では、この実行が次の30日間に何をするか、四半期の見積もりや1099年代が来ているときに「税」( `/tax-prep`)を参照してください。 ほとんどの3つでオファーを行い、すでにこのセッションを辞退したオーナーがオファーをスキップします。

## 参照ファイル

- `reference/timesheet_intake.md` — Gustoプル、スプレッドシートのアップロード、ロスター、期間の設定
- `reference/anomaly_rules.md` — あらゆるチェック、そのしきい値、そしてそれが語られる方法
- `reference/run_sheet_format.md` — 実行シートのレイアウトと総ブロック
- `reference/books_sync.md` — ジャーナルエントリー構造と仕事コスト配分
- `reference/gotchas.md` — 人や二回払いを短期間で交換する間違い

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: payroll-prep
description: >
  Gets payroll ready to run without anyone getting shorted: pulls timesheets
  from Gusto, QuickBooks Payroll, or an uploaded spreadsheet, totals regular,
  overtime, and PTO
  hours by person, flags every anomaly it finds — missed punches, overtime
  spikes, rate changes, mid-period hires and terminations, hours off the
  schedule — and stages the run for the owner to approve line by line before
  a dollar moves. Anomalies are always raised, never quietly corrected. Once
  the owner runs it, the journal posts to the ledger or goes to the
  bookkeeper. Reach for this whenever payroll comes up at all
  — "run payroll," "payroll is due," "check the timecards," "did everyone
  clock out," "how many hours did the crew put in," "why is payroll so high
  this week," "I need to pay the guys Friday" — and use it after
  cash-flow-snapshot when the owner is worried about whether payroll clears.
---

# Payroll Prep

Get the hours right before anyone gets paid.

Payroll is the finance workflow with the least room for error. A wrong invoice gets corrected next week. A wrong paycheck is a person who cannot cover rent, and it is the fastest way for an owner to lose a crew. Everything in this skill is built around that asymmetry: the machine assembles and checks, the owner decides.

## Step 1 — Fix the period before anything else

Confirm the pay period start and end dates, the pay date, and who is in this run. Getting the period wrong duplicates or skips a week of someone's pay, and it is a surprisingly easy mistake when a period straddles a month end.

Confirm the roster too: new hires who started mid-period, anyone terminated, anyone on leave. See `reference/timesheet_intake.md`.

## Step 2 — Pull the timesheets

**With Gusto connected**, first ask Gusto itself what stands in the way: call its payroll-blockers check (`list_payroll_blockers`) before building anything. If blockers come back, translate each into plain English — what it means, who fixes it, and where. For example: "check payments unsupported" means this company pays by paper check, which the integration cannot stage, so the owner runs that part in Gusto directly; "bank account not connected via Plaid" means the owner connects the bank in Gusto's settings; "hourly employees unsupported" can block at the account level even when this run is salaried-only. Blockers are a routing signal, not a failure — the run still gets built and validated here, and the deliverable becomes the run sheet with the blocker list riding along.

Then pull the period's inputs, each from its own tool. **Hours:** `list_time_records` for the pay period; read its `source` field before anything else. `native` returns shifts with clock-in, clock-out, and breaks; `third_party` returns timesheets from the company's time-tracking partner, and `get_time_sheet` gives the per-day line items for any one of them (it refuses native shift ids); `none` means Gusto holds no hours for this company, so the spreadsheet path below supplies them. **Leave:** `list_time_off_requests` for the period with `status: approved` — every approved day is paid as PTO or sick, never as worked, and a pending request is a flag, not a paid day. **Balances:** `get_time_off_balances`, which is what the "PTO beyond available balance" check in Step 4 reads against. **Rates and classifications:** the roster from `list_employees` with each person's compensations. Rates come from Gusto, never from a timesheet. Call shapes for these are in `../../shared/connector-call-shapes.md`.

**A missing punch the owner can fill.** When Step 4 flags a shift with no clock-out and the owner gives the real times, `record_time` writes them — only the times the owner stated, shown to them first, and as an `update` of the existing shift rather than a second entry. The parameters that refuse if missing (timezone, job on Gusto's own tracking, which id counts as the shift) and the one re-read trap (a contractor's confirmed hours come back with blank clock times; do not write again) are in the `record_time` row of `../../shared/connector-call-shapes.md`. Read that row before the call. This is the only way the skill ever changes a punch; an assumed time is never written.

**Then prove the source is returning its data before anything is staged.** Pull the roster (`list_employees`) and the schedules (`list_pay_schedules`). A company that reports a headcount while either list comes back empty, or a blockers call that errors instead of answering, is a payroll source that is connected but not delivering. Stop the staging path, say so in one line ("Gusto is connected but returned no employees or pay schedules, so I cannot stage a run against it"), and offer the spreadsheet path below. Never build a run from an empty roster, and never treat a green connection badge as proof the data is there.

**With QuickBooks Payroll connected**, pull the same fields from there. Two different failures look alike here, and the owner hears them differently. An **empty source** (Gusto's lists come back with no rows on a company that reports a headcount) is a data gap: say so and use the run sheet. A **self-contradicting source** is a tool defect: `qbo_payroll_get_company_payroll_readiness` answering `has_employees: false` and `run_payroll_ready: false` while `qbo_payroll_get_employees` on the same company returns a `total_count` of 50 cannot both be true. This is independent of how much data the company has. When that happens, use the employee list for the roster (it is the call that returned rows), do not stage a run while readiness says not ready, and say both numbers to the owner in one line so the contradiction is on record rather than hidden behind "not ready." Then take the spreadsheet path below with that roster: a validated run sheet the owner keys into QuickBooks Payroll is the outcome, the same as for an empty source. This is a first-class source, not a fallback. It carries the full employee roster with pay type, rate and frequency, employment status, and PTO policy balances; the pay schedule and its frequency; and the last completed run with per-employee gross pay, hours, and the tax lines. Where hours came from a timesheet the record says so, which is what the anomaly checks in Step 4 need.

Two cautions specific to this source. Employees carry an employment status separate from an active flag, so someone marked active can still be not-on-payroll or on paid leave; read both before putting anyone in the run. And a single employee can hold a dozen or more pay rates, most sitting at zero hours, so total from the rate that actually has hours against it rather than the first rate listed.

**Without either**, take an uploaded spreadsheet or CSV. This is a fully supported path — a validated run sheet the owner keys into their payroll provider is a complete outcome. Many small crews still run on a paper timesheet photographed at the end of the week, and that works too.

Normalize into one row per person per day: date, in, out, break, regular hours, overtime hours, PTO, and the job or class if the business tracks labor to jobs.

## Step 3 — Total the hours

Compute regular, overtime, double time, PTO, holiday, and unpaid time per person, then per crew, then for the run.

Overtime rules vary by state and by how the business classifies people, and getting them wrong underpays someone. Use the owner's stated rule, and when there isn't one, use the plain weekly-overtime default and say which rule you applied. `reference/anomaly_rules.md` covers the calculation edges — mid-week rate changes, multi-job days, and shifts crossing midnight.

**Never fill a missing punch with an assumed time.** A shift with a clock-in and no clock-out has unknown hours, and unknown hours is what gets reported.

## Step 4 — Flag every anomaly

This is the core of the skill. Run the full check in `reference/anomaly_rules.md` and surface everything it finds, each with the person's name, the date, and what specifically looks wrong:

- Missing punches and shifts with no clock-out
- Overtime above this person's normal pattern, with both numbers
- Zero hours for someone who normally works
- Hours well above what the schedule called for
- Rate changes since the last run
- Duplicate or overlapping entries
- PTO taken beyond the available balance
- Someone paid last period who is missing from this one
- A new person appearing with no hire record

**Flags go to the owner. They never get silently corrected.** A missed punch has a real answer that only the employee and the owner know, and a plausible guess in the middle of that becomes a wrong paycheck that looks correct on the report.

## Step 5 — Show the run before approving it

Present the run sheet: person by person, hours by type, gross pay, and every flag attached to the person it belongs to. Then the totals — total hours, total gross, employer taxes and contributions if available, total cash needed, and the pay date.

Compare against the prior period and explain any move over 10%. A payroll that jumped USD 4,000 has a reason, and the owner should hear it from this skill rather than find it in the bank balance.

If cash data is available, say whether the run clears. If it is not available, say that plainly instead of implying it is fine.

## Step 6 — Resolve the flags, one at a time

Walk the owner through each flag. For each: what was found, what it would mean if left as is, and what they want done. Record the answer and apply it.

Do not batch flags into a single "looks good?" question. Each one is a person's pay.

## Step 7 — The approval gate

**Nothing stages until the owner explicitly approves the run.**

State plainly before asking: number of people, total hours, total gross, total cash leaving the account, the pay date, and the count of any flags they chose to leave open.

Then ask. An owner who wants to skip this gate should be told, once and without lecturing, that it stays because a wrong run is not something they can take back after direct deposit lands.

With Gusto connected, stage the run: find the unprocessed payroll with `list_payrolls` filtered to `processing_statuses: unprocessed` and an `end_date` a few weeks ahead (its date filter is on the pay period, and a bare call can miss a period that has not ended yet), take the one with the nearest check date, read it with `get_payroll`, then write the approved hours, PTO, and any bonus lines with `update_payroll`. Two shapes matter and both are in `../../shared/connector-call-shapes.md`: values **replace** rather than add, so "give Maria five more hours" means sending her new total, shown to the owner as "40 → 45" first; and a payroll whose roster is not yet materialized takes one empty `update_payroll` call to populate it before the real one. Leave `run_payroll` alone — that is the owner's button, in Gusto. With QuickBooks Payroll connected, the connector holds the reads (roster, rates, schedules, readiness, last run) and no run-staging write, so the outcome there is the validated run sheet the owner keys in; that is what the connector holds today, not a lesser path. **The owner submits it** in either system. With neither, produce the validated run sheet for manual entry. If Gusto's blockers from Step 2 prevent staging through the connection, the validated run sheet plus the plain-English blocker list is the outcome — say so without treating it as a failure.

## Step 8 — Sync to the books

After the run is submitted, post the journal entry to the ledger: gross wages, employer taxes, and any labor allocated to jobs. Test the capability, not the logo: a connected ledger whose connector has no journal-write path cannot take the post, so say so in one line and hand the balanced entry to the owner or bookkeeper to key in — a complete outcome, not a failure. Confirm the amounts match what actually ran, not what was proposed — those differ whenever the owner edited something at the last step.

## What not to do

- **Do not guess a punch, a rate, or a classification.** Unknown hours get named with the person and the date.
- **Do not correct an anomaly silently,** even an obvious-looking one. The owner may know something you do not.
- **Do not submit payroll.** Stage it; the owner submits. `run_payroll` is never called by this skill. This holds for QuickBooks Payroll exactly as it holds for Gusto — a connected payroll system is not permission to run payroll.
- **Do not send a delta to `update_payroll`.** Its values replace. Compute the new total from `get_payroll`, show both numbers, send the total.
- **Do not write a punch the owner did not state.** `record_time` carries only times the owner gave, and only after they saw the entry.
- **Do not read a pay rate without checking the hours against it.** In QuickBooks Payroll one person can carry many rates with zero hours on most of them.
- **Do not bury flags in a summary.** Attach each one to the person it affects.
- **Do not batch the flag review.** One decision per person per issue.
- **Do not treat a missing connector as a blocker.** A spreadsheet in, a validated run sheet out, is a designed path.
- **Do not skip the prior-period comparison.** A large move with no explanation is the most useful warning available.
- **Do not stage a run from a payroll source that reports employees but returns none.** A connected badge is not data. Say the source is not delivering, and use the spreadsheet path.
- **Do not reproduce an employee's SSN, date of birth, home address, or bank or card number** in the run sheet, the chat, or any rendered page. Gusto and QuickBooks Payroll payloads carry them; read past them (`../../shared/personal-data.md`).

## Output

**Deliver the validated run sheet per the owner's stored output preference — never default to a markdown file.** Check the `## Business context` block's `Output preference` (shared style guide rule, `../../shared/artifact-style.md`):

- **Visual artifact (the default):** render the run sheet as an HTML page in the house style — headcount, total gross, and cash leaving the account as stat tiles, each person a row with hours and pay in tabular-nums, and a pill on every flag attached to the person it belongs to. Blockers, when Gusto reports them, get their own plain-English panel.
- **docx / md / notion / canva preference:** deliver the same content in that form — a DOCX or markdown file, a Notion page created via the connector (named destination, never overwriting), or a Canva Doc created via the Canva connector (a new design each run, named with the date; tables become lists); fall back to the visual artifact if Notion or Canva is not connected — and say that is why.
- **Best for skill:** use the visual artifact — this output is a sheet the owner approves person by person.

## After the run

The run is staged, the flags are resolved, and the books entry is posted. If cash was the worry going in, the natural next step is "can I make payroll" — `/plan-payroll` runs the forecast and the invoice chase in front of the next run. Also nearby: "cash forecast" (`cash-flow-snapshot`) to see what this run does to the next 30 days, and "taxes" (`/tax-prep`) when quarterly estimates or 1099s are coming due. Offer at most three, and skip any offer the owner already declined this session.

## Reference files

- `reference/timesheet_intake.md` — Gusto pull, spreadsheet upload, roster and period setup
- `reference/anomaly_rules.md` — every check, its threshold, and how it is worded
- `reference/run_sheet_format.md` — the run sheet layout and the totals block
- `reference/books_sync.md` — journal entry structure and job-cost allocation
- `reference/gotchas.md` — the mistakes that shortchange a person or double-pay a period

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
