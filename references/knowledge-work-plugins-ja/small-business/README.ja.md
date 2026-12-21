# 小規模事業の実務の案内

[総合目次](../README.md) ｜ [小規模事業の実務](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/README.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/README.md`

# 小規模事業向けプラグイン　事業運営を支えるAIアシスタント

**提供　Anthropic**

このプラグイン一つで、Claudeが小規模事業の運営を支援するための機能がそろいます。財務、営業、マーケティング、業務運営、採用にまたがる44のスキルと、日常的な英語の依頼を理解して適切な処理に振り分ける機能があります。

コマンドを暗記する必要はありません。「給与を支払えるか心配だ」「お客様が怒っている」「どこからの入金がまだ？」など、必要なことをClaudeに伝えてください。適したスキルを選び、手順を案内します。どのスキルも実行前にいったん止まります。利用者が許可するまで、送信、投稿、支払いは行われません。

> **重要**　このプラグインは小規模事業の日常業務を支援します。財務、税務、法律、人事に関する専門的な助言は提供しません。すべての出力は、使用前に利用者自身が確認し、必要に応じて資格を持つ専門家の確認も受けてください。

---

## 使い始める

1. プラグインをインストールします。Coworkでは[claude.com/plugins](https://claude.com/plugins/)からインストールします。Claude Codeでは次を実行します。

   ```bash
   claude plugin marketplace add anthropics/knowledge-work-plugins
   claude plugin install small-business@knowledge-work-plugins
   ```
2. **「get me started」（初期設定を始めて）** と伝えます。約15分の初期設定で、最初の2つのツールを接続し、実際の仕事を一度試して効果を確かめます。Claudeは事業内容を把握し、すべての報告書にブランドカラーを使えるようブランドの情報を取り込みます。
3. それ以降は、必要なことを伝えるだけです。

まだツールに接続していなくても、書き出したCSV、貼り付けたメール、アップロードしたPDF、あるいは日常的な会話だけで、すべてのスキルを使えます。コネクターは任意で、接続するとより詳しい情報を活用できます。

プラグインをインストールする前にツールを接続していると、自分のコネクター一覧と、このプラグインの「Connectors」タブの両方に同じツールが表示されることがあります。どちらの項目でも使えます。プラグインは認可済みの接続を使用するため、両方を接続する必要はありません。

---

## 依頼の例

**お金と資金繰り**
- 「給与を支払える？」「資金繰りを予測して」「帳簿を締めて」
- 「請求書の支払いをして」「どこからの入金がまだ？」「税金について」「米国の税務書類1099について」
- 「報告書を作って」「定期報告書を予定どおりに作って」

**営業と成長**
- 「顧客を探して」「誰に電話したらいい？」「電話をかける先の一覧を作って」
- 「この相手への連絡文を書いて」「見込み客を増やして」「しばらく取引のない顧客を呼び戻して」
- 「この仕事の見積もりを作って」「提案書」「提案依頼書（RFP）」「顧客管理システム（CRM）を更新して」

**マーケティング**
- 「販促は効果が出ている？」「今週の事業の伸びをまとめて」
- 「コンテンツを作って」「この依頼書に沿って進めて」「うちの広告について」「検索エンジン最適化（SEO）について」
- 「何を売り込んだらいい？」

**顧客と評判**
- 「お客様は何と言っている？」「お客様が不満を抱えている」
- 「注文を確認して。大きな問題になりそうなものはある？」

**業務運営と人事**
- 「メールを整理して」「要点を教えて」「月曜の報告をまとめて」
- 「再発注して」「在庫について」「求人票を書いて」「この応募書類を選考して」
- 「この契約書を確認して」「助成金について」「官公庁の入札について」

**自分の事業に合わせる**
- 「ブランド情報を更新して」　リンクを一つ渡すと、全ページにブランドカラーとロゴが入ります。
- 「これを自動化して」　繰り返す作業を、名前を付けて呼び出せるスキルにします。
- 「うちのERPに接続して」　公式コネクターがないツールを接続します。

## 44のスキル

**財務（12件）**　ap-processor · cash-flow-snapshot · close-month · invoice-chase · month-end-prep · pay-the-bills · payroll-prep · plan-payroll · report-builder · report-pack · tax-prep · tax-season-organizer

**営業・見込み客（8件）**　call-list · crm-autopilot · grow-pipeline · lead-finder · lead-triage · outreach-composer · reactivate · speed-to-lead

**マーケティング（8件）**　ad-manager · canva-creator · content-strategy · growth-pulse · marketing-monday · review-reputation · seo-ai-visibility · social-content-engine

**顧客・提案（4件）**　contract-review · grant-rfp-writer · proposal-builder · ticket-deflector

**業務運営・採用（5件）**　hiring-screener · inbox-manager · inventory-planner · job-post-builder · restock

**状況報告（2件）**　business-pulse · monday-brief

**初期設定・作成（5件）**　smb-onboard · smb-router · brand-style · build-agent · build-connector

このうちclose-monthやplan-payrollなどの11件は、他のスキルを順につなぎ、各段階で承認を求める一連の作業手順です。

---

## 安全性を保つ仕組み

- **各段階で承認を確認します。** 明示的な同意を得るまで、送信、投稿、支払い、利用者のシステムへの書き込みは行いません。請求書の勘定科目の割り当てと支払いは、それぞれ個別に承認します。給与の支払いは実行直前まで準備し、最後に利用者がボタンを押します。
- **数値を作りません。** 読み取れない数値は「読み取り不可」として報告します。推測で埋めることはありません。
- **データは利用者が管理します。** スキルが読み取るのは今回の作業に必要な情報だけで、書き込むのは利用者が承認した内容だけです。

---

**現行バージョン**　1.35.4（2026年12月16日）

---

<details>
<summary>原文を開く</summary>

````text
# Small Business — Your AI Business Assistant

**By Anthropic**

One plugin that gives Claude everything it needs to help run your small
business: 44 skills spanning finance, sales, marketing, operations, and
hiring, plus a router that understands plain English.

You don't need to memorize anything. Just tell Claude what you need — "I'm
stressed about making payroll," "a customer is angry," "who owes me money?" —
and it picks the right skill and walks you through it. Every skill pauses
before taking action: nothing sends, posts, or gets paid without your say-so.

> **Important**: This plugin assists with small business workflows but does not
> provide financial, tax, legal, or HR advice. All outputs should be reviewed by
> you (and where appropriate, a qualified professional) before use.

---

## Getting started

1. Install the plugin. In Cowork, install it from
   [claude.com/plugins](https://claude.com/plugins/). In Claude Code:

   ```bash
   claude plugin marketplace add anthropics/knowledge-work-plugins
   claude plugin install small-business@knowledge-work-plugins
   ```
2. Say **"get me started"** — a 15-minute setup connects your first two
   tools, proves value with one real run, learns your business, and captures
   your brand so every report comes out in your colors.
3. From then on, just describe what you need.

No tools connected yet? Every skill still works — from a CSV export, a
pasted email, an uploaded PDF, or plain conversation. Connectors make it
deeper, never mandatory.

Already connected a tool before installing? You may see it listed twice:
once under your own connectors and once on this plugin's Connectors tab.
It is the same tool. Either entry works, the plugin uses whichever is
authorized, and you never need to connect both.

---

## What you can say

**Money & cash**
- "Can I make payroll?" · "Cash forecast" · "Close the books"
- "Pay the bills" · "Who owes me money?" · "Taxes" / "1099s"
- "Build me a report" · "My recurring reports, on schedule"

**Sales & growth**
- "Find me customers" · "Who should I call?" · "Call list"
- "Write this outreach" · "Fill my funnel" · "Win back quiet customers"
- "Quote this job" / "proposal" / "RFP" · "Update the CRM"

**Marketing**
- "Is my marketing working?" · "Weekly growth brief"
- "Make the content" · "Run this brief" · "My ads" · "SEO"
- "What should I promote?"

**Customers & reputation**
- "What are customers saying?" · "A customer is upset"
- "Check my orders — anything about to blow up?"

**Operations & people**
- "Go through my email" · "Brief me" · "Monday brief"
- "Reorder" / "stock" · "Write a job post" · "Screen these applications"
- "Review this contract" · "Grants" / "government bids"

**Make it yours**
- "Update my brand" — your colors and logo on every page, from one link
- "Automate this" — turn a task you repeat into a named skill
- "Connect to my ERP" — connect a tool that has no official connector

## The 44 skills

**Finance (12):** ap-processor · cash-flow-snapshot · close-month ·
invoice-chase · month-end-prep · pay-the-bills · payroll-prep · plan-payroll
· report-builder · report-pack · tax-prep · tax-season-organizer

**Sales & leads (8):** call-list · crm-autopilot · grow-pipeline ·
lead-finder · lead-triage · outreach-composer · reactivate · speed-to-lead

**Marketing (8):** ad-manager · canva-creator · content-strategy ·
growth-pulse · marketing-monday · review-reputation · seo-ai-visibility ·
social-content-engine

**Customers & proposals (4):** contract-review · grant-rfp-writer ·
proposal-builder · ticket-deflector

**Operations & hiring (5):** hiring-screener · inbox-manager ·
inventory-planner · job-post-builder · restock

**Briefings (2):** business-pulse · monday-brief

**Setup & building (5):** smb-onboard · smb-router · brand-style ·
build-agent · build-connector

Eleven of these (like close-month and plan-payroll) are workflows that chain
other skills together with an approval checkpoint at every step.

---

## How it keeps you safe

- **Approval gates everywhere.** Nothing is sent, posted, paid, or written
  to your systems without an explicit yes. Coding bills and paying bills are
  two separate approvals. Payroll is staged; you press the button.
- **No invented numbers.** A figure that can't be read is reported as
  unreadable, never guessed.
- **Your data stays yours.** Skills read what they need for the run and
  write only what you approve.

---

**Current version:** 1.35.4 — 2026-12-16
````

</details>
