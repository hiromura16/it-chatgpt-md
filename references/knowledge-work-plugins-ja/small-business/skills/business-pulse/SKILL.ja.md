# 事業の現状を把握する

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/business-pulse/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/business-pulse/SKILL.md`

## 定義情報

- 登録名　`business-pulse`
用途
  SMBオーナー向けワンページ横断型ビジネススナップショットを制作
  キャッシュポジション(ローダ:MYOB、NetSuite、QuickBooks、Xero、Zoho Books)、販売トレンド
  ( PayPal/Square/Stripe ), パイプラインの動き (HubSpot), 今週の約束
  (カレンダー)、緊急時計リストのアイテム(GmailまたはM365、Slack)、およびシングル・その他
  注目の今日を要する重要なことは。
  利用可能なコネクタを適切に試し、スコープをうまく配置
  接続されているもの - 1つのコネクタは部分的なパルスを与えます。フルスタック
  完全な映像を与えます。ユーザーがビジネスがいかにあるか尋ねるときのトリガー
  スナップショット、日常の簡単な、金曜日のリキャップ、または何かを言う
  「欠落しているもの」や「ビジネスを追いかける」など、週始の1週間
  /monday-brief への簡単なルートは、このスキルを最初のリンクとして実行します。


# ビジネス パルス

1つのプロンプト、1ページ。 接続されたすべてのツールからライブデータを引き、それを単一のスキャン可能な簡単なものに合成し、今日で動作する最も重要なものをすべて表面します。 仕事を行う - ユーザーがデータを見つけるのを助けるように依頼しないでください。

## ステップ1 — データを並列で引き出す

**単一並列バッチですべてのコネクター呼び出しをディスパッチ** — 正確なツール対メトリックマッピングの `reference/data_sources.md` を参照してください。シリアルを引っ張りません。レイテンシは30秒のスキルを痛みを伴う待機にします。

コネクタを同時に試みる:

- **QuickBooks** — 現金残高、MTD収益、優れた受取人、過剰支払い請求書
- **サインイン** — Xero ショップで同じレジャーが読み込まれる: 現金ポジション、受取人、P&L トレンド
- **蔵書・書籍** — Zoho の店舗で同じレジャーが読み込まれる: 銀行残高、請求書発行された収益、過剰な請求書(P&L エンドポイントなし、収益ラインは請求された収益であり、そう言う)
- **ペイパル/スクエア** — 7日間の決済、販売傾向、失敗/取引
- **ストライプ** — 決済と販売のトレンド、支払いに失敗し、新しい紛争は、時計リスト(接続されている場合)に直接移動します。
- **ランプ** — 週に会社カードが費やし、口座残高、読み取り専用(接続されている場合)
- **ガスト** — 翌々の給与計算日と金額、週の最大キャッシュコミットメント(接続した場合)
- **TikTok 広告** — 先週の広告費、結果、および結果ごとのコスト、つまり、有料支出は、その売上の横に表示され、それが運転すると主張します(接続されている場合)
- **費用** — 先週のカード支出と、出金が欠落している費用、読み取り専用なので、月間スクランブル(接続した場合)の前にサプライズ面を費やす
- **HubSpot** — ステージによるパイプライン、取引が移動/閉鎖され、取引は風邪を消し、新しいリード
- **Googleカレンダー** — 主要会議、締め切り、今週のイベントと翌日7日間
- **Gmail または Microsoft 365 の** — 急な顧客クレーム、時間感度リクエストをフラグを立てるスレッド
- **Slack/チーム** — 緊急内部信号、所有者の注意を必要とするスレッド
- **RingExチャット** — リングエクスの店で同じ内部署名読み込み: 所有者を必要とする緊急のチームチャット投稿 (接続されている場合)
- **DocuSign** — 署名無しに座って、数日以上あるとフラグを立てる封筒 — 署名で待ち受けるお金 (接続されている場合)
- **ゾーホデスク** — チケット、エスカレーション(接続されている場合)
- **ショップ** — 注文、収益、販売傾向、およびフルフィルメントの問題が、その取引ビジネスは実際の日(接続されている場合)を見ている
- **スクエア** — 満たす問題(接続されている場合)

コネクターのエラーやデータが返らない場合は、内部で記録して移動します。単一の悪い統合にパルスをブロックしないでください。

**QuickBooksのフォールバック** : QBOが予期しない状態(アカウントが接続されていない場合、保留中の同期、空の応答)を返す場合は、「n/a — QuickBooksが利用できなくなった」とマークし、続行します。 再接続または再接続するユーザーに尋ねないでください。

**Gmailのフォールバック** : Gmail auth は、断続的に不十分です。呼び出しエラーがない場合、Watch List セクションを静かにスキップし、付録の "Gmail が利用できなくなった" に注意してください。エラー中核を表面しません。

**何も接続されていないのは、サポートされたパスではなく、失敗です。** コネクタが利用できなくなったら、所有者に物事を接続する指示をしないでください。 一度、短いメッセージで、パルスを運ぶ数字の便利な数を尋ねます。

- 今の銀行で現金を支払い、約1週間前にあったもの
- 何か過剰なもの — 請求書は彼らに借りて、請求書を
- 今週の営業は、ほぼ毎日、大体でも
- 今週も、もう心配しているもの

同じ1ページパルスをそれらの回答からビルドし、ソースライン「所有者が提案する、引っ張りません」をラベル付けし、任意のセクションをスキップします。 むしろ数字を入力していない場合は、代わりにファイルエクスポートをオフに実行する兄弟でそれらを指す - `cash-flow-snapshot` そして `report-builder` 両方CSVをとり、部分的な画像を与えるという文句を言う。

## ステップ2 — メトリックの計算

読む `reference/thresholds.md` のために red/yellow/green カットオフ. 計算:

- **AR エイジング** — 期限以降にグループ化されたクイックブックス請求書を開く (0–30, 31–60, 61+)
- **パイプラインの適用範囲** — HubSpot はパイプライン ÷ 月次収益ターゲットを重ねました
- **収益トレンド** — 月次QBOの収益対前月(または7日間のPayPal /平方ル対7日前)

それぞれのセクションに . ソースが返さない場合, メトリック "n/a" マークし、付録に注意してください。.

## ステップ3 — リスクを積極的にフラグする

実用的なアイテムをスキャンします。すべてのリスクエントリは、特定のレコードと次のステップの名前を付ける必要があります。 "いくつかの過剰な請求書"は役に立たないです。 "USD 3,400 アカムコープ、47日以降、応答が3月12日以降になります。" 動作可能。

- 過去のレジャー請求書 > 30日 — 顧客、金額、日超過
- HubSpotは7日以上で活動を行い、過去の日付を閉じてもまだ開いている
- 急ぎのメールスレッド、または「エスカレーション」、「苦情」、「キャンセル」、「返金」を含む
- 失敗または終了 PayPal/Square/Stripe のしきい値上の取引 `reference/thresholds.md` (ビジネス通貨の200)

## ステップ4 — 出力を構成

正確なテンプレートを`reference/output_template.md`で使用してください。実際のデータが存在するセクションだけを含みます。利用可能なコネクタの省略ヘッダー。 コンテキストへの深度を指定する:カジュアルな「やり直し」が、より完全なレポートを取得します。 「コールの前にスナップショットを締める」と、より厳しいものになります。

クロスコネクター合成は、このスキルがそのキープを得られる場所です。 Slackメッセージが押されたHubSpotの取引に接続すると、#1優先セクションにリンクする表面です。 Synthesisは、各ツールを個別にチェックするよりも、パルスをより有用にするものです。

ルールを書く:
- 数字がリードし、単語が続きます。 「収益は健康です」と書いていません。 "USD 43k 今月、 ▲ 8% MOM" と所有者が判断します。
- 利用可能な前の期間は、すべての番号がデルタ対を運ぶ。絶対的なスナップショット(キャッシュバランス)は、WoWのデルタを示しています。
- 名とドルは、非依存症です。 "USD 4,200 から アッメ、23 日超過" が「受容可能なものについて」を打ち破ります。
- フィラーなし。セクションに報告が足りないと、「材料の変更なし」を書いて、移動してください。

## ステップ5 — パルスページを配信

チャットパルスの代わりに — ではなく、フルパルスを1個ずつ配信
所有者の保存された出力設定 — マークダウンファイルへのデフォルトは決してありません。
`## Business context`ブロックのチェック`Output preference` (共有スタイル)
ガイドルール, `../../shared/artifact-style.md` ):

- **ビジュアルアーティファクト(デフォルト):** パルスをHTMLページとしてレンダリングする
  家のスタイル。現金バランス、MTDの収入および重みのあるパイプラインは統計的なタイルです
  それぞれのセクションの ̇/ は、そのデルタがコンテキスト行として表示され、各セクションの 保存/ / はステータスとなります。
  丸薬(良い、警告、クリティカル)。 時計リストのリスクはテーブルと
  表数の列;#1優先順位は、トップで独自のパネルを取得します。
  利用可能なコネクタは、静音の付録ラインで行きます。
- **docx / md / ノニオン / キャンバスの好み:** 同じコンテンツをその中に配信する
  フォーム — DOCX またはマークダウンファイル、コネクターを介して作成されたノクションページ
  (名前付き宛先、決して上書きしない)、またはCanva Docによって作成される
  コネクタ(日付で示される新しい設計各実行;テーブルはなります
  リスト。NotionまたはCanvaがそうでなければ視覚的アーティファクトに戻ってきて下さい
  接続 — と言ったのはなぜか。
- **スキルのベスト:** ビジュアルアーティファクトを使用する — パルスはスキャンされず、ファイルされていない。

## ステップ6 — エクスポートと共有(オンス)

パルスを提示した後、一度提供:
- 「ファイルとして保存したいですか? (利用可能な場合は、ファイルコネクタを使用してください。つまり、そのドライブのコピーを意味し、アーティファクトの横にある2番目のHTMLのダウンロードではありません)
- 「Slackに投稿したのは?」 (Slackが接続されているとユーザが確認した場合のみ — Slack 書き込みには明示的な承認が必要です)

もしもそうだとすれば、それを行う。もし何も反応しないか、応答しないと、やり直しはいけない。

## 実行後

脈拍が覆われるものの1ラインと閉まり、そして最も関連性が高い選抜して下さい
隣接するステップと、近辺の2人で:

- 現金またはARが赤くフラグが付けられた場合: "お金が借りる" 実行 `invoice-chase` .
- 成長の質問が支配人である場合:「私のマーケティング作業」は実行します `growth-pulse` .
- 再発をするために:「月曜日の簡単な」が実行されます `/monday-brief` 毎週日曜日

マックス3つのオファー。このセッションを低下させ、提供者を繰り返すことはありません。

## スコープの変形

所有者は、より狭いカットを求めることができます。

- **「現金を渡し」/「金融チェック」** → 現金・金融のみ+AR関連リスク
- **「パイプラインのみ」/「お得なチェック」** → パイプラインセクション+ 固定取引リスクのみ
- **「時計リスト」/「緊急事態」** → リスト+すべてのリスク、メトリックセクションを監視する
- **「コール前のクイックスナップショット」** → TL;DR + #1優先順位のみ、全セクションなし

## 何をすべきか

- **データを引き出す前に許可を要求しないでください。** スキルが呼び出されたら、それを実行します。 「QuickBooksをチェックするのか?」と尋ねると、全ポイントを倒します。
- **数字を発明または引用しないでください。** ソースが何も返さなかったら、「n/a」と明示的に言う。決して、推測を埋める。
- **デルタをスキップしないでください。** 比較のない数字は見逃されたインサイトです。優先ベースラインがない場合、フィールドを省略するのではなく「(以前のベースラインなし)」と言います。
- **コネクターの誤差を中脈拍にしないでください。** 付録にログをかける。 パルスは、配信されたもののリードをリードします。
- **QuickBooks の要約オブジェクトを信頼しないでください。** 行や詳細呼び出し( `../../shared/quickbooks-report-traps.md`)から、支出、マージン、AP エイジングの Bucket が来ます。

## より多くのソース、およびスケジュールされたプリセット

マッピングの`reference/v2_sources.md`を読みます。

- **ショップ** — 注文、収益、およびフルフィルメントのステータスが、その取引は実際の日をパルスで見ている
- **任意のレジャー** — MYOB、NetSuite、QuickBooks、Xero、または Zoho Books は、現金と金融セクションをフィードします。 彼らは仲間です( `../../shared/connector-neutrality.md`)。 2つ接続すると、所有者は合計のレコードのソースとして1つに名前を付けます

パルスは、接続されたものからビルドされ、優雅に劣化します。 1つのコネクタは部分的なパルスを与えます、フルスタックは完全な画像を与えます。

### スケジュールされたプリセット

このスキルはスケジューラ可能で、プリセットは形状を決めます。

| プリセット | いつか | 形状: |
|---|---|---|
| 月曜日(祝日) | 週始発 | 完全な脈拍、先を向ける。何が来るし、何の注意を必要とします |
| 金曜日 | 週末まで | 要約。何が動かされたか、閉まるもの、スリップしたものが |

シェードリングは、別のコマンドの理由ではなく、このスキルのプロパティです。

一度に10年を経ち、その人が有益であると感じた。2回は依頼しないでください。

## 参照ファイル

- `reference/data_sources.md` — コネクターの正確なツール → フォールバックによるメトリックマッピング
- `reference/thresholds.md` — オーナー様1名につきまして、 / 1956 の締切
- `reference/output_template.md` — 正確なマークダウン構造; 逸脱しない
- `reference/gotchas.md` — 既知の故障モード (QB 状態、Gmail auth、Slack 書き込み)

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: business-pulse
description: >
  Produces a one-page cross-functional business snapshot for SMB owners —
  cash position (the ledger: MYOB, NetSuite, QuickBooks, Xero, or Zoho Books), sales trend
  (PayPal/Square/Stripe), pipeline movement (HubSpot), this week's commitments
  (Calendar), urgent watch-list items (Gmail or M365, Slack), and the single most
  important thing needing attention today.
  Proactively tries every available connector and gracefully scopes to
  whatever is connected — one connector gives a partial pulse; the full stack
  gives the full picture. Trigger when the user asks how the business is
  doing, wants a snapshot, a daily brief, a Friday recap, or says anything
  like "what am I missing" or "catch me up on the business." A start-of-week
  briefing routes to /monday-brief, which runs this skill as its first link.
---

# Business Pulse

One prompt, one page. Pull live data from every connected tool, synthesize it into a single scannable brief, and surface the single most important thing to act on today. Do the work — don't ask the user to help find the data.

## Step 1 — Pull data in parallel

**Dispatch all connector calls in a single parallel batch** — see `reference/data_sources.md` for the exact tool-to-metric mapping. Do not pull serially; latency turns a 30-second skill into a painful wait.

Connectors to attempt simultaneously:

- **QuickBooks** — cash balance, MTD revenue, outstanding receivables, overdue invoices
- **Xero** — same ledger read for Xero shops: cash position, receivables, P&L trend
- **Zoho Books** — same ledger read for Zoho shops: bank balances, invoiced revenue, overdue invoices (no P&L endpoint, so the revenue line is invoiced revenue and says so)
- **PayPal / Square** — 7-day settlements, sales trend, failed/pending transactions
- **Stripe** — settlements and sales trend, failed payments, and any new disputes — a fresh dispute goes straight to the watch list (if connected)
- **Ramp** — company card spend for the week and the account balance, read-only (if connected)
- **Gusto** — next payroll run date and amount, the week's biggest cash commitment (if connected)
- **TikTok Ads** — last week's ad spend, results, and cost per result, so paid spend shows up next to the sales it claims to drive (if connected)
- **Expensify** — last week's card spend and any expenses missing receipts, read-only, so spending surprises surface before the month-end scramble (if connected)
- **HubSpot** — pipeline by stage, deals moved/closed, deals gone cold, new leads
- **Google Calendar** — key meetings, deadlines, events this week and next 7 days
- **Gmail or Microsoft 365** — threads flagged urgent, customer complaints, time-sensitive requests
- **Slack / Teams** — urgent internal signals, threads needing owner attention
- **RingEx Chat** — the same internal-signal read for RingEx shops: urgent team-chat posts needing the owner (if connected)
- **DocuSign** — envelopes sitting unsigned, flagged once they are more than a few days old — money waiting on a signature (if connected)
- **Zoho Desk** — open tickets, escalations (if connected)
- **Shopify** — orders, revenue, sales trend, and fulfillment issues, so a commerce business sees its actual day (if connected)
- **Square** — fulfillment issues (if connected)

If a connector errors or returns no data, record it internally and move on. Never block the pulse on a single bad integration.

**QuickBooks fallback**: if QBO returns an unexpected state (account not connected, sync pending, empty response), mark the Cash section "n/a — QuickBooks unavailable" and proceed. Do not retry or ask the user to reconnect.

**Gmail fallback**: Gmail auth is intermittently flaky. If the call errors, skip the Watch List section silently and note "Gmail unavailable" in the appendix — do not surface an error mid-pulse.

**Nothing connected at all is a supported path, not a failure.** If every connector is unavailable, don't stop and don't tell the owner to go connect things. Ask once, in one short message, for the handful of numbers that carry the pulse:

- Cash in the bank right now, and roughly what it was a week ago
- Anything overdue — invoices owed to them, bills they owe
- Sales this week versus a normal week, even roughly
- Anything already worrying them this week

Build the same one-page pulse from those answers, label the source line "owner-supplied, not pulled," and skip any section they had no number for. If they'd rather not type numbers, point them at the siblings that run off a file export instead — `cash-flow-snapshot` and `report-builder` both take a CSV — and say plainly that gives a partial picture, not the full one.

## Step 2 — Compute metrics

Read `reference/thresholds.md` for red/yellow/green cutoffs. Compute:

- **AR aging** — open QuickBooks invoices grouped by days since due date (0–30, 31–60, 61+)
- **Pipeline coverage** — HubSpot weighted pipeline ÷ monthly revenue target
- **Revenue trend** — this month's QBO revenue vs. prior month (or 7-day PayPal/Square vs. prior 7 days)

Assign a 🟢/🟡/🔴 status to each section. If a source returned nothing, mark the metric "n/a" and note it in the appendix.

## Step 3 — Flag risks proactively

Scan for actionable items. Every risk entry must name a specific record and a next step — "some overdue invoices" is useless; "USD 3,400 from Acme Corp, 47 days overdue, no response since Mar 12" is actionable.

- Ledger invoices past due > 30 days — name customer, amount, days overdue
- HubSpot deals with no activity in 7+ days, or close date in past but still open
- Mail threads marked urgent or containing "escalation," "complaint," "cancel," "refund"
- Failed or pending PayPal/Square/Stripe transactions above the threshold in `reference/thresholds.md` (200 in the business's currency)

## Step 4 — Compose the output

Use the exact template in `reference/output_template.md`. Include only sections where real data exists — omit headers for connectors that weren't available. Adapt depth to context: a casual "how are we doing" gets a fuller report; "quick snapshot before a call" gets a tighter one.

Cross-connector synthesis is where this skill earns its keep. If a Slack message connects to a stalled HubSpot deal, surface that link in the #1 Priority section. Synthesis is what makes the pulse more useful than checking each tool separately.

Writing rules:
- Numbers lead, words follow. Never write "revenue is healthy" — write "USD 43k this month, ▲ 8% MoM" and let the owner judge.
- Every number carries a delta vs. the prior period where available. Absolute snapshots (cash balance) still show WoW delta.
- Names and dollars, not adjectives. "USD 4,200 from Acme, 23 days overdue" beats "some concerning receivables."
- No filler. If a section has nothing worth reporting, write "No material changes" and move on.

## Step 5 — Deliver the pulse page

Alongside the chat pulse — never instead of it — deliver the full pulse per
the owner's stored output preference — never default to a markdown file.
Check the `## Business context` block's `Output preference` (shared style
guide rule, `../../shared/artifact-style.md`):

- **Visual artifact (the default):** render the pulse as an HTML page in the
  house style. Cash balance, MTD revenue, and weighted pipeline are stat tiles
  with their deltas as context lines; each section's 🟢/🟡/🔴 becomes a status
  pill (good, warn, critical); the watch-list risks are a table with
  tabular-nums amount columns; the #1 Priority gets its own panel at the top;
  unavailable connectors go in one quiet appendix line.
- **docx / md / notion / canva preference:** deliver the same content in that
  form — a DOCX or markdown file, a Notion page created via the connector
  (named destination, never overwriting), or a Canva Doc created via the Canva
  connector (a new design each run, named with the date; tables become
  lists); fall back to the visual artifact if Notion or Canva is not
  connected — and say that is why.
- **Best for skill:** use the visual artifact — a pulse is scanned, not filed.

## Step 6 — Export and share (once)

After presenting the pulse, offer once:
- "Want me to save this as a file?" (use Files connector if available — this means a copy in their drive, not a second HTML download beside the artifact)
- "Should I post this to your Slack?" (only if Slack is connected and the user confirms — Slack write requires explicit approval)

If they say yes, do it. If they say no or don't respond, move on — don't ask again.

## After the run

Close with one line on what the pulse covered, then the single most relevant
next step and at most two others nearby:

- If cash or AR flagged red: "who owes me money" runs `invoice-chase`.
- If growth questions dominate: "is my marketing working" runs `growth-pulse`.
- To make this recurring: "Monday brief" runs `/monday-brief` every week.

Max three offers. Never repeat an offer the owner declined this session.

## Scope variants

The owner may ask for a narrower cut:

- **"Just cash" / "financial check"** → only Cash & Finance + AR-related risks
- **"Pipeline only" / "deals check"** → only Pipeline section + stalled-deal risks
- **"Watch list" / "anything urgent"** → only Watch List + all risks, no metric sections
- **"Quick snapshot before a call"** → TL;DR + #1 Priority only, no full sections

## What not to do

- **Do not ask permission before pulling data.** If the skill was invoked, run it. Asking "should I check QuickBooks?" defeats the whole point.
- **Do not invent or estimate numbers.** If a source returned nothing, say "n/a" explicitly. Never fill a gap with guesswork.
- **Do not skip the delta.** A number without a comparison is a missed insight. If there's no prior-period baseline, say "(no prior baseline)" rather than omitting the field.
- **Do not surface connector errors mid-pulse.** Log them to the appendix. The pulse leads with what was delivered.
- **Do not trust a QuickBooks summary object.** Expenses, margin, and AP aging buckets come from the rows or the detail call (`../../shared/quickbooks-report-traps.md`).

## More sources, and scheduled presets

Read `reference/v2_sources.md` for the mapping:

- **Shopify** — orders, revenue, and fulfillment status, so a commerce business sees its actual day in the pulse
- **Any ledger** — MYOB, NetSuite, QuickBooks, Xero, or Zoho Books feed the Cash & Finance section; they are peers (`../../shared/connector-neutrality.md`). With two connected, the owner names one as the source of record for totals

The pulse still builds from whatever is connected and degrades gracefully — one connector gives a partial pulse, the full stack gives the full picture.

### Scheduled presets

This skill is schedulable, and the preset decides the shape:

| Preset | When | Shape |
|---|---|---|
| Monday | Start of week | Full pulse, forward-looking. What's coming and what needs attention |
| Friday | End of week | Recap. What moved, what closed, what slipped |

Scheduling is a property of this skill, not a reason for a separate command.

Offer a cadence once, after a pulse the owner found useful. Don't ask twice.

## Reference files

- `reference/data_sources.md` — exact connector tool → metric mapping with fallbacks
- `reference/thresholds.md` — 🟢/🟡/🔴 cutoffs, tunable per owner
- `reference/output_template.md` — exact markdown structure; do not deviate
- `reference/gotchas.md` — known failure modes (QB states, Gmail auth, Slack write)

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
