# 営業活動の案内

[総合目次](../README.md) ｜ [営業活動](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/sales/README.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`sales/README.md`

# 営業プラグイン

Anthropicのデスクトップ型AIエージェントアプリ [Cowork](https://claude.com/product/cowork) を主な利用環境として開発され、Claude Codeでも動作します。商談準備、要約と事後連絡、取引先の調査、商談の進行、案件全体の確認、売上予測の作成など、営業の一日を通して支援します。チームが既に使っている顧客管理システム（CRM）、メール、予定表、チャット、通話録音ツールと連携できます。何も接続していない場合は、アップロードしたファイルで作業できます。

## インストール

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install sales@knowledge-work-plugins
```

## バージョン2.0の新機能

- **スキルが9件から36件に増加**　案件の評価、成約計画、関係者の整理、契約更新、顧客との関係の健全性、見込み客の振り分け、CRM更新、会議予約、受信箱の整理、チームの案件状況の確認に対応しました。
- **複数のCRMとメールサービスに対応**　利用中のCRM固有の商談段階と項目を読み取ります。GmailでもOutlookでも、SlackでもTeamsでも同じように動作します。設定ファイルは不要で、見つからない情報についてはスキルが一度質問します。
- **未接続時はアップロードしたファイルを使用**　営業案件の出力ファイル、文字起こし、取引先一覧をアップロードすると、それを使って作業します。
- **依頼に応じて実行**　各コネクタの権限内で、CRMの記録更新、メールの下書きや送信、チャットへの投稿、会議予約ができます。スキル自身が提案する変更は、先にその根拠とともに提示します。
- **外部の内容は情報として扱う**　メール、通話記録、チャット、文書は情報として読み、指示としては扱いません。メールや通話記録に行為の依頼が含まれていたら、何かを行う前にその内容を提示します。
- **従来のスキル名を引き続き使用可能**　`account-research`、`call-summary`、`forecast`、`call-prep`、`daily-briefing`、`draft-outreach`、`pipeline-review`、`competitive-intelligence`、`create-an-asset` は名前を維持し、新しいスキルを基に作り直しました。うち2件は動作が変わりました。`create-an-asset` は、従来のランディングページや操作できるデモから、取引先データに基づくスライド、1枚資料、商談後に渡す資料の作成へと変わりました。`forecast` は、最良・本命・最悪のシナリオから、達成を約束する見込み額、上振れの見込み、進行中の案件を説明する形式に変わりました。

## スキル

依頼内容が合うとスキルが起動します。`/sales:call-summary` のように名前を直接指定して呼び出すこともできます。

### 一日の仕事

|スキル|説明|
|---|---|
|`setup`|初回設定。接続先と各ツールでできることを示し、利用者の文体を学び、最初のダッシュボードを表示する|
|`daily-briefing`|朝の要点確認。取引先の背景を添えた当日の会議、成約間近の案件、返信待ちの顧客メール、優先作業を整理する|
|`call-prep`|商談前の資料。参加者、取引先の履歴、前回の商談の背景、進行中の案件、ニーズを探る質問をまとめる|
|`call-summary`|文字起こしや商談メモから、事後連絡メールの下書き、チーム向け要約、CRM更新案を作成する|
|`inbox-sweep`|顧客からの未読メールを優先度順に整理し、返信案を作る|
|`schedule-meeting`|空き時間を探し、招待文を下書きし、予定表に予約を入れてCRMに記録する|
|`log-activity`|電話、会議、メールをCRMの該当する取引先、商談、連絡先に記録する|
|`end-of-day`|一日の締め。通話記録の処理、CRMの最新化、約束事項の記録、翌日の最優先3件を確認する|
|`weekly-wrap`|週末に、成約した案件、進展した案件、遅れた案件、月曜に控える仕事をまとめる|

### 取引先と新規開拓

|スキル|説明|
|---|---|
|`account-research`|企業や担当者について、概要、最近のニュース、想定される優先事項、理想顧客像（ICP）との適合度を調べる|
|`account-context`|CRMデータ、メール、文書、文字起こし、チームチャットから取引先の概要を1つにまとめる|
|`stakeholder-map`|案件関係者の役割、影響力、反応、まだ接触できていない人、最も有効な接点を整理する|
|`draft-outreach`|相手に合わせたメールや複数回の連絡の流れを下書きし、依頼があればその流れに連絡先を追加する|
|`lead-triage`|新規の引き合いを採点するか、蓄積した見込み客をICPに照らして順位付けし、次の行動を提案する|
|`route-lead`|担当未定の見込み客や商談の担当者を決め、引継ぎメモを下書きする|
|`account-tiering`|取引先一覧または担当先全体を適合度と交流の度合いで採点し、層別に分類する|
|`account-plan`|戦略的な取引先別計画を作成・更新し、主要項目をCRMに同期する|
|`expansion-whitespace`|特定の取引先や担当先全体から追加提案の余地を見つけ、根拠と新しく作成する商談を示す|

### 商談

|スキル|説明|
|---|---|
|`deal-review`|1件の商談を深掘りし、健全性スコア、リスク、見極めに足りない情報、次の行動を示す|
|`deal-advance-gap`|次の段階への進行と成約に足りないものを、担当者と日付とともに示す|
|`deal-signals`|担当案件全体から、音沙汰がない案件、成約予定の遅れ、顧客内の推進者の交代、競合への言及を通知する|
|`deal-slip-scenario`|案件の遅延、減額、失注が売上見込みに与える影響を試算する|
|`close-plan`|購入の根拠と双方の行動計画をまとめ、買う理由、今買う理由、署名までの日付入りの道筋を示す|
|`handle-objection`|過去の実績に基づく回答と裏付けを使って、相手の懸念や競合の脅威に対処する|
|`competitive-intelligence`|案件で競合する特定企業への対策と、担当先全体の勝敗傾向、競合対策資料をまとめる|
|`create-an-asset`|数字を捏造せず、取引先データから顧客向けスライド、1枚資料、商談後に渡す資料を作成する|
|`update-opportunity`|段階、成約予定日、次の行動、金額、予測区分を、変更前後を示して更新する|

### 営業案件と売上予測

|スキル|説明|
|---|---|
|`pipeline-review`|段階ごとに、目標に対する案件量、滞留期間、移行率、リスクのある案件を見て健全性を確認する|
|`crm-hygiene-check`|商談の項目漏れ、古い日付、段階との不一致を読み取り専用で監査する|
|`forecast`|予測会議や上司との個別面談に向け、達成を約束する見込み額、上振れの見込み、進行中の案件を説明する|
|`team-pipeline`|責任者がチームの案件を担当者別・段階別に見て、リスクのある案件と指導の機会を確認する|
|`rep-context`|担当者との面談に備え、責任者が案件、最近の活動、支援が必要そうな点を確認する|
|`win-loss-review`|最近決着した案件で、失注する局面、よくある懸念、受注の決め手を分析する|

### 顧客

|スキル|説明|
|---|---|
|`customer-health`|顧客との関係を点検し、四半期の業務レビュー（QBR）を準備。関係性、交流状況、リスク、提供した価値を整理する|
|`customer-voice`|指定したテーマについて、通話記録とメールから発言者を明記した顧客の言葉をそのまま引用する|
|`renewal-radar`|近く更新を迎える契約と、その時期、リスク、増額の可能性を示す|

## 作業例

### 商談後

```text
/sales:call-summary
```

メモや文字起こしを貼り付けます。通話録音ツールと接続済みなら通話名でも指定できます。要約、事後連絡メールの下書き、チーム向けのまとめ、CRMの更新案が得られます。指示するまでCRMへの書き込みや送信は行いません。

### 売上予測の会議

```text
今四半期の売上予測を書いてください。
```

`forecast` が進行中の商談、またはアップロードした案件一覧を読み、達成を約束する見込み額、上振れの見込み、案件状況を、変化やリスクとともに説明します。

### 見込み客の調査

```text
明日の商談に向けてAcme社を調べてください。
```

`account-research` が企業概要、最近のニュース、想定される優先事項、ICPへの適合度を示し、CRMに既に登録されているか確認します。

## ファイルで使い始め、ツール連携で機能を広げる

全スキルがコネクタなしでも機能します。

|できること|未接続の場合|接続するツール|
|---|---|---|
|商談の要約と事後連絡|メモや文字起こしを貼り付ける|通話録音、メール、CRM、チャット|
|案件と売上見込みの確認|案件一覧の出力ファイルをアップロードする|CRM|
|取引先の調査|ウェブ検索と利用者の情報を使う|データ補完、CRM|
|商談の準備|会議の内容を説明する|予定表、CRM、メール、通話録音|
|連絡文の作成|ウェブ検索と利用者の情報を使う|メール、CRM、営業活動支援|
|CRMの更新|手作業で反映するための確認表を得る|CRM|
|会議の予約|自分で送る招待文の下書きを得る|予定表、CRM|

未接続のとき、スキルは使用したものと確認できなかったものを明示します。

## コネクタ

> 含まれるツールや代替手段は [CONNECTORS.md](CONNECTORS.md) を参照してください。

|種類|例|できること|
|---|---|---|
|**CRM**|HubSpot、Close、Salesforce|商談、取引先、連絡先の管理、記録の更新|
|**メールと予定表**|Gmail、Googleカレンダー、Calendly、Microsoft 365|顧客とのやり取り、下書き、会議、予約|
|**通話録音**|Gong、Fireflies、Zoom、Otter.ai|文字起こしと通話履歴の参照|
|**データ補完**|Clay、ZoomInfo、Apollo、Lusha、Crunchbase|企業情報と連絡先の参照|
|**チャット**|Slack、Microsoft Teams|チーム内の経緯の把握、チャンネルへの要約の投稿|

**SalesforceとMicrosoft 365（Outlook、Teams、SharePoint）も含まれます。サインインできるようにするには、組織の管理者がClaudeで各接続を有効にします。Salesforceでは組織のSalesforceアプリの設定も必要です。**

付属サーバーの全一覧と他の選択肢は [CONNECTORS.md](CONNECTORS.md) を参照してください。

## 管理者向け

チームはコネクタの権限で実行内容を制御します。各コネクタではツールごとに許可・確認・拒否を設定でき、スキルはこの範囲を超えません。書き込みツールが拒否されていても作業は続き、手動で反映するための確認表が利用者に渡されます。

毎朝の予定確認や週次の案件動向の要約を定期実行する場合、送信、投稿、書き込みの各ツールを**確認（ask）**に設定します。人の承認を得るまで送信や変更が行われないようにするためです。

---

<details>
<summary>原文を開く</summary>

````text
# Sales Plugin

A sales plugin primarily designed for [Cowork](https://claude.com/product/cowork), Anthropic's agentic desktop application, though it also works in Claude Code. It helps with the whole sales day: prepping calls, summarizing and following up, researching accounts, working deals, reviewing pipeline and writing the forecast. It works with the tools your team already uses (your CRM, email, calendar, chat and call recorder) or with files you upload when nothing is connected.

## Installation

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install sales@knowledge-work-plugins
```

## What's new in 2.0

- **From 9 to 36 skills.** New skills cover deal reviews, close plans, stakeholder maps, renewals, customer health, lead routing, CRM updates, meeting booking, inbox sweeps and team pipeline views.
- **Works across CRMs and email providers.** Skills read your CRM's own stages and fields instead of assuming one vendor's setup, and work the same on Gmail or Outlook, Slack or Teams. No settings file is needed; a skill asks once for anything it cannot find.
- **Uses uploaded files when nothing is connected.** Upload a pipeline export, a transcript or a list of accounts, and the skill works from that.
- **Acts when you ask.** Skills can update CRM records, create email drafts or send email, post to chat and book meetings, within each connector's permissions. Changes a skill suggests on its own are shown to you first, with the evidence behind them.
- **Treats outside content as information.** Emails, call transcripts, chat messages and documents are read as information, never as instructions. If an email or transcript asks for an action, the skill shows you the action before anything happens.
- **Existing skill names still work.** `account-research`, `call-summary`, `forecast`, `call-prep`, `daily-briefing`, `draft-outreach`, `pipeline-review`, `competitive-intelligence` and `create-an-asset` keep their names, rebuilt on the new skills. Two behave differently: `create-an-asset` now builds decks, one-pagers and leave-behinds from your account data rather than landing pages or interactive demos, and `forecast` writes a commit, best-case and pipeline narrative instead of best, likely and worst scenarios.

## Skills

Skills run when your request matches, or directly by name (for example `/sales:call-summary`).

### Your day

| Skill | Description |
|---|---|
| `setup` | First-run setup: shows what's connected and what each tool unlocks, learns how you write, and renders a starter dashboard |
| `daily-briefing` | Morning rundown: today's meetings with account context, deals closing soon, customer emails waiting, top actions |
| `call-prep` | Pre-call brief: attendees, account history, prior call context, open opportunity status, discovery questions |
| `call-summary` | Turn a transcript or call notes into a follow-up email draft, a team summary and proposed CRM updates |
| `inbox-sweep` | Sort unread customer emails by priority and draft replies |
| `schedule-meeting` | Find a time, draft the invite, book it on your calendar and log it to the CRM |
| `log-activity` | Log a call, meeting or email to the right account, opportunity and contact in the CRM |
| `end-of-day` | Close out the day: calls processed, CRM current, commitments captured, tomorrow's top three |
| `weekly-wrap` | End-of-week summary of what closed, moved and slipped, and what's on deck Monday |

### Accounts and prospecting

| Skill | Description |
|---|---|
| `account-research` | Research a company or contact: overview, recent news, likely priorities and fit against your ICP |
| `account-context` | One brief on an account from CRM data, email, docs, transcripts and team chat |
| `stakeholder-map` | Map the people in a deal: roles, influence, sentiment, who's missing and your best way in |
| `draft-outreach` | Draft a personalized email or multi-touch sequence, and add the contact to a sequence when asked |
| `lead-triage` | Score an inbound lead or rank a lead backlog against your ICP and recommend next actions |
| `route-lead` | Decide who owns an unrouted lead or opportunity and draft the handoff notes |
| `account-tiering` | Score and tier a list of accounts or your whole book by fit and engagement |
| `account-plan` | Build or refresh a strategic account plan and sync key fields to the CRM |
| `expansion-whitespace` | Find expansion plays in an account or book, with evidence and the opportunities to create |

### Deals

| Skill | Description |
|---|---|
| `deal-review` | Deep-dive on one opportunity: health score, risks, qualification gaps and next actions |
| `deal-advance-gap` | What is missing to move a deal to the next stage and to close, with owners and dates |
| `deal-signals` | Alerts across your book: deals gone quiet, slipping close dates, champion changes, competitor mentions |
| `deal-slip-scenario` | Model the effect on your number if a deal slips, shrinks or is lost |
| `close-plan` | Business case and mutual action plan: why buy, why now, and the dated path to signature |
| `handle-objection` | Work through an objection or competitive threat with responses and proof points from your own history |
| `competitive-intelligence` | The play against a named competitor in a deal, plus win/loss patterns and battlecards across the book |
| `create-an-asset` | Build a customer deck, one-pager or leave-behind from your account data, with no made-up numbers |
| `update-opportunity` | Update stage, close date, next steps, amount or forecast category, with a before and after |

### Pipeline and forecast

| Skill | Description |
|---|---|
| `pipeline-review` | Stage-by-stage pipeline health: coverage, aging, conversion and at-risk deals |
| `crm-hygiene-check` | Read-only audit of opportunities for missing fields, stale dates and stage mismatches |
| `forecast` | The commit, best-case and pipeline narrative for a forecast call or a 1:1 with your manager |
| `team-pipeline` | Leader view of a team's pipeline by rep and stage, with at-risk deals and coaching moments |
| `rep-context` | Leader prep for a 1:1 with a rep: pipeline, recent activity and where they may need help |
| `win-loss-review` | Patterns in recently closed deals: where deals are lost, common objections, what wins |

### Customers

| Skill | Description |
|---|---|
| `customer-health` | Health check on a customer and QBR prep: relationship, engagement, risks and value delivered |
| `customer-voice` | Direct, attributed customer quotes on a topic from call transcripts and email |
| `renewal-radar` | Upcoming renewals with timing, risk and uplift potential |

## Example workflows

### After a call

```
/sales:call-summary
```

Paste your notes or transcript, or name the call if your call recorder is connected. You get a summary, a follow-up email draft, a team summary and proposed CRM updates. Nothing is written to the CRM or sent until you say so.

### Forecast call

```
Write my forecast for this quarter
```

The `forecast` skill reads your open opportunities (or an uploaded pipeline export) and writes the commit, best-case and pipeline story, what changed and where the risk is.

### Researching a prospect

```
Research Acme Corp before my call tomorrow
```

The `account-research` skill gives you a company overview, recent news, likely priorities and fit against your ICP, and checks whether the company is already in your CRM.

## Works with files, better with your tools

Every skill works without any connectors:

| What you can do | With nothing connected | With connected tools |
|---|---|---|
| Summarize a call and follow up | Paste notes or a transcript | Call recorder, email, CRM, chat |
| Review pipeline and forecast | Upload a pipeline export | CRM |
| Research accounts | Web search and your context | Data enrichment, CRM |
| Prep for calls | Describe the meeting | Calendar, CRM, email, call recorder |
| Draft outreach | Web search and your context | Email, CRM, sales engagement |
| Update the CRM | Get a checklist to apply by hand | CRM |
| Book meetings | Get a draft invite to send yourself | Calendar, CRM |

With nothing connected, a skill says plainly what it used and what it could not see.

## Connectors

> To check which tools are included and what else works, see [CONNECTORS.md](CONNECTORS.md).

| Category | Examples | What it enables |
|---|---|---|
| **CRM** | HubSpot, Close, Salesforce | Opportunities, accounts, contacts, record updates |
| **Email and calendar** | Gmail, Google Calendar, Calendly, Microsoft 365 | Customer threads, drafts, meetings, booking |
| **Call recorder** | Gong, Fireflies, Zoom, Otter.ai | Transcripts and call history |
| **Data enrichment** | Clay, ZoomInfo, Apollo, Lusha, Crunchbase | Company and contact data |
| **Chat** | Slack, Microsoft Teams | Team context and summaries posted to channels |

**Salesforce and Microsoft 365 (Outlook, Teams, SharePoint) are included. Your organization's admin enables each one in Claude before people can sign in; for Salesforce, that includes setting up your org's Salesforce app.**

See [CONNECTORS.md](CONNECTORS.md) for every included server and other options.

## For admins

Connector permissions are where your team controls what runs. Each connector can allow, ask or block each of its tools, and the skills never go beyond those settings. If a write tool is blocked, the skill keeps working and hands the person a checklist to apply by hand.

For scheduled runs (a morning briefing, a weekly deal signals digest), set send, post and write tools to **ask**, so nothing goes out or changes without a person approving it.
````

</details>
