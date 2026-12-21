# 法務の案内

[総合目次](../README.md) ｜ [法務](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/legal/README.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`legal/README.md`

# 法務業務の効率化プラグイン

企業内法務チームの生産性を高めるAIプラグインです。Anthropicのデスクトップ型AIエージェントアプリ [Cowork](https://claude.com/product/cowork) を主な利用環境として開発され、Claude Codeでも動作します。契約書レビュー、秘密保持契約（NDA）の一次審査、法令順守の業務、法務向けの要点説明、定型回答を自動化します。いずれも組織の実務指針とリスク許容度に合わせて設定できます。

> **免責事項**　このプラグインは法務作業を支援しますが、法律上の助言は提供しません。結論は必ず有資格の法律専門家に確認してください。AIによる分析を法的な意思決定の根拠とする前に、弁護士資格を有する人の確認を受けてください。既定の実務指針の例は米国の法的立場と法域（デラウェア州、ニューヨーク州、カリフォルニア州）を前提としています。異なる法体系（EU、英国、オランダ、オーストラリアなど）の下で事業を行う場合は、分析結果を利用する前に、必ず `.claude/legal.local.md` の実務指針に現地の法的要件、標準契約条件、法令順守義務を反映してください。

## 想定する利用者

- **取引法務担当**　契約交渉、取引先管理、案件支援
- **製品法務担当**　製品審査、利用規約、プライバシーポリシー、知的財産関連
- **プライバシー・コンプライアンス担当**　データ保護規制、データ処理契約（DPA）の審査、データ主体からの請求、規制動向の監視
- **訴訟支援担当**　証拠開示に備えた資料保全、文書レビューの準備、事案の概要説明

## インストール

```
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install legal@knowledge-work-plugins
```

## 使い始める

### 1. プラグインをインストールする

```
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install legal@knowledge-work-plugins
```

### 2. 実務指針を設定する

ローカルの設定ファイルを作り、組織の標準的な立場を定めます。チームの交渉指針、リスク許容度、標準条件をここに記述します。

Claudeが参照できる場所に `legal.local.md` を作成します。

- **Cowork**　フォルダー選択画面でCoworkと共有した任意のフォルダーに保存します。プラグインが自動で見つけます。
- **Claude Code**　プロジェクトの `.claude/` ディレクトリに保存します。

```markdown
# 法務の実務指針の設定

## 契約書レビュー時の立場

### 責任の制限
- 標準　双方とも支払済みまたは支払うべき料金の12か月分を上限とする
- 許容範囲　料金の6〜24か月分
- 上位審査　責任に上限がない、結果損害を含む

### 補償
- 標準　知的財産権の侵害とデータ侵害について相互に補償する
- 許容範囲　第三者からの請求のみに補償を限定する
- 上位審査　一方だけが負う補償義務、上限のない補償

### 知的財産の帰属
- 標準　各当事者が従来からの知的財産を保持し、顧客データは顧客に帰属する
- 上位審査　広範な知的財産権の譲渡条項、既存の知的財産を職務著作として扱う規定

### データ保護
- 標準　個人データの処理にはすべてDPAを要求する
- 必須　再委託先の通知、契約終了時のデータ削除、72時間以内の侵害通知
- 上位審査　DPAの提示がない、保護措置を伴わない越境移転

### 契約期間と終了
- 標準　1年契約、30日前の通知による任意解約可
- 許容範囲　初回契約期間の後に任意解約できる複数年契約
- 上位審査　通知期間を設けない自動更新、任意解約不可

### 準拠法
- 希望　［自社の法域］
- 許容範囲　商取引における主要な法域（ニューヨーク州、デラウェア州、カリフォルニア州、イングランド・ウェールズ）
- 上位審査　標準外の法域、不利な場所での仲裁の強制

## NDAの既定条件
- 双方が義務を負うこと
- 期間　通常2〜3年、営業秘密は5年
- 標準の適用除外　独自開発、公知の情報、第三者から適法に受領した情報
- 記憶に残った情報の利用を認める条項　対象を狭く限定する場合は許容

## 回答テンプレート
テンプレートファイルのパスを設定するか、よくある問い合わせ用のテンプレートをここに直接記述する。
```

### 3. 利用中のツールを接続する

既存のツールとMCP経由で接続すると機能を活用できます。Slack、Box、Egnyte、Atlassian、Microsoft 365などのサーバーを設定済みです。対応する種類や選択肢の一覧は [CONNECTORS.md](CONNECTORS.md) を参照してください。

## コマンド

### `/review-contract`　実務指針に沿った契約書レビュー

組織の交渉指針に照らして契約書を確認します。基準から外れた箇所を指摘し、修正文案を作成して事業への影響を分析します。

```
/review-contract
```

ファイルのアップロード、URL、契約文の貼り付けに対応します。自社の立場、期限、重点項目などを質問し、設定した実務指針に沿って条項ごとに確認します。

### `/triage-nda`　NDAの事前審査

届いたNDAを標準の基準に沿って速やかに分類します。GREEN（通常承認）、YELLOW（法務審査）、RED（重大な問題あり）の3区分です。

```
/triage-nda
```

### `/vendor-check`　取引先との契約状況

接続済みのシステムを横断し、取引先との既存の契約状況を確認します。

```
/vendor-check [取引先名]
```

既存のNDA、基本契約（MSA）、DPA、有効期限、主要条件を報告します。

### `/brief`　法務チーム向けの要点説明

法務業務の状況に合わせ、要点をまとめた資料を作成します。

```
/brief daily          # 朝の法務関連事項の要約
/brief topic [質問]   # 特定の法律問題に関する調査概要
/brief incident       # 進行中の事態を速やかに要約
```

### `/respond`　定型回答の作成

よくある問い合わせに対し、設定済みのテンプレートから回答を生成します。

```
/respond [問い合わせの種類]
```

データ主体からの請求、証拠開示に備えた資料保全、取引先からの質問、NDAの依頼、独自に定義した区分などに対応します。

## スキル

|スキル|説明|
|---|---|
|`contract-review`|実務指針に基づく契約分析、逸脱の分類、修正文案の作成|
|`nda-triage`|NDAの審査基準、分類規則、振分け先の提案|
|`compliance`|プライバシー規制（GDPR、CCPA）、DPA審査、データ主体からの請求|
|`canned-responses`|テンプレート管理、回答区分、上位審査が必要な条件|
|`legal-risk-assessment`|リスクの重大性を判断する枠組み、分類段階、上位審査の基準|
|`meeting-briefing`|会議の準備方法、背景情報の収集、対応事項の追跡|

## 作業例

### 契約書レビュー

1. 取引先からメールで契約書を受け取ります。
2. `/review-contract` を実行し、文書をアップロードします。
3. 「当社は顧客側です。四半期末までに締結する必要があり、データ保護と責任を重点的に確認してください」と背景を伝えます。
4. 条項ごとにGREEN・YELLOW・REDの印が付いた分析を受け取ります。
5. YELLOWとREDの項目について具体的な修正文案を取得します。
6. 案件チームに分析を共有します。

### NDAの振り分け

1. 営業チームから新しい見込み客のNDAが届きます。
2. `/triage-nda` を実行し、NDAを貼り付けるかアップロードします。
3. GREEN（署名に回す）、YELLOW（特定の論点を確認）、RED（法務担当による全面審査が必要）の分類をすぐに取得します。
4. GREENなら直接承認し、YELLOWまたはREDなら指摘事項に対応します。

### 毎日の要点確認

1. 朝に `/brief daily` を実行します。
2. 夜間に届いた契約依頼やコンプライアンス上の質問、近づいている期限、法務の事前準備が必要な予定の要約を受け取ります。
3. 緊急度と期限を基に当日の優先順位を決めます。

### 取引先との契約確認

1. 事業部門から既存の取引先との新たな取引について質問が来ます。
2. `/vendor-check Acme Corp` を実行します。
3. 既存契約、有効期限、主要条件を一覧で確認します。
4. 新規のNDAが必要か、既存の条件で進められるかをすぐに把握します。

## MCP連携

> 見慣れない仮の表記がある場合や、接続済みのツールを確認したい場合は [CONNECTORS.md](CONNECTORS.md) を参照してください。

MCP（Model Context Protocol）サーバー経由で各ツールに接続します。

|種類|例|目的|
|---|---|---|
|チャット|Slack、Teams|チームの依頼、通知、振り分け|
|クラウドストレージ|Box、Egnyte|実務指針、テンプレート、先例|
|オフィス製品群|Microsoft 365|メール、予定表、文書|
|プロジェクト管理|Atlassian（Jira・Confluence）|案件追跡、タスク|

契約ライフサイクル管理（CLM）、顧客管理（CRM）、電子署名、その他の選択肢を含む連携先の全一覧は [CONNECTORS.md](CONNECTORS.md) を参照してください。

接続は `.mcp.json` で設定します。ツールが使えない場合は機能を限定して動作し、不足情報を示して手動での確認を提案します。

## カスタマイズ

### 実務指針の設定

実務指針が契約書レビューの中心です。`legal.local.md` に自社の立場を定義します。

- **標準の立場**　自社が希望する契約条件
- **許容範囲**　上位審査なしで合意できる範囲
- **上位審査の条件**　上位者の確認や外部弁護士の関与が必要な条件

### 回答テンプレート

よくある問い合わせのテンプレートを定義します。変数の差し替えに対応し、定型文で回答すべきでない状況を上位審査に回す条件も組み込まれています。

### リスク評価の枠組み

組織としてどの程度リスクを取るか、どのように分類するかに合わせてリスク評価表を調整します。

## ファイル構成

```
legal/
├── .claude-plugin/plugin.json
├── .mcp.json
├── README.md
├── commands/
│   ├── review-contract.md
│   ├── triage-nda.md
│   ├── vendor-check.md
│   ├── brief.md
│   └── respond.md
└── skills/
    ├── contract-review/SKILL.md
    ├── nda-triage/SKILL.md
    ├── compliance/SKILL.md
    ├── canned-responses/SKILL.md
    ├── legal-risk-assessment/SKILL.md
    └── meeting-briefing/SKILL.md
```

---

<details>
<summary>原文を開く</summary>

````text
# Legal Productivity Plugin

An AI-powered productivity plugin for in-house legal teams, primarily designed for [Cowork](https://claude.com/product/cowork), Anthropic's agentic desktop application — though it also works in Claude Code. Automates contract review, NDA triage, compliance workflows, legal briefings, and templated responses -- all configurable to your organization's specific playbook and risk tolerances.

> **Disclaimer:** This plugin assists with legal workflows but does not provide legal advice. Always verify conclusions with qualified legal professionals. AI-generated analysis should be reviewed by licensed attorneys before being relied upon for legal decisions. The default playbook examples in this plugin reflect U.S. legal positions and jurisdictions (Delaware, New York, California). If you operate under different legal systems (EU, UK, Netherlands, Australia, etc.), you must customize the playbook in .claude/legal.local.md to reflect your jurisdiction's specific legal requirements, standard contract terms, and compliance obligations before relying on the plugin's analysis.

## Target Personas

- **Commercial Counsel** -- Contract negotiation, vendor management, deal support
- **Product Counsel** -- Product reviews, terms of service, privacy policies, IP matters
- **Privacy / Compliance** -- Data protection regulations, DPA reviews, data subject requests, regulatory monitoring
- **Litigation Support** -- Discovery holds, document review prep, case briefings

## Installation

```
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install legal@knowledge-work-plugins
```

## Quick Start

### 1. Install the plugin

```
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install legal@knowledge-work-plugins
```

### 2. Configure your playbook

Create a local settings file to define your organization's standard positions. This is where you encode your team's negotiation playbook, risk tolerances, and standard terms.

Create a `legal.local.md` file where Claude can find it:

- **Cowork**: Save it in any folder you've shared with Cowork (via the folder picker). The plugin finds it automatically.
- **Claude Code**: Save it in your project's `.claude/` directory.

```markdown
# Legal Playbook Configuration

## Contract Review Positions

### Limitation of Liability
- Standard position: Mutual cap at 12 months of fees paid/payable
- Acceptable range: 6-24 months of fees
- Escalation trigger: Uncapped liability, consequential damages inclusion

### Indemnification
- Standard position: Mutual indemnification for IP infringement and data breach
- Acceptable: Indemnification limited to third-party claims only
- Escalation trigger: Unilateral indemnification obligations, uncapped indemnification

### IP Ownership
- Standard position: Each party retains pre-existing IP; customer owns customer data
- Escalation trigger: Broad IP assignment clauses, work-for-hire provisions for pre-existing IP

### Data Protection
- Standard position: Require DPA for any personal data processing
- Requirements: Sub-processor notification, data deletion on termination, breach notification within 72 hours
- Escalation trigger: No DPA offered, cross-border transfer without safeguards

### Term and Termination
- Standard position: Annual term with 30-day termination for convenience
- Acceptable: Multi-year with termination for convenience after initial term
- Escalation trigger: Auto-renewal without notice period, no termination for convenience

### Governing Law
- Preferred: [Your jurisdiction]
- Acceptable: Major commercial jurisdictions (NY, DE, CA, England & Wales)
- Escalation trigger: Non-standard jurisdictions, mandatory arbitration in unfavorable venue

## NDA Defaults
- Mutual obligations required
- Term: 2-3 years standard, 5 years for trade secrets
- Standard carveouts: independently developed, publicly available, rightfully received from third party
- Residuals clause: acceptable if narrowly scoped

## Response Templates
Configure paths to your template files or define inline templates for common inquiries.
```

### 3. Connect your tools

The plugin works best when connected to your existing tools via MCP. Pre-configured servers include Slack, Box, Egnyte, Atlassian, and Microsoft 365. See [CONNECTORS.md](CONNECTORS.md) for the full list of supported categories and options.

## Commands

### `/review-contract` -- Contract Review Against Playbook

Review a contract against your organization's negotiation playbook. Flags deviations, generates redlines, and provides business impact analysis.

```
/review-contract
```

Accepts: file upload, URL, or pasted contract text. Will ask for context (your side, deadline, focus areas) and review clause-by-clause against your configured playbook.

### `/triage-nda` -- NDA Pre-Screening

Rapid triage of incoming NDAs against standard criteria. Categorizes as GREEN (standard approval), YELLOW (counsel review), or RED (significant issues).

```
/triage-nda
```

### `/vendor-check` -- Vendor Agreement Status

Check the status of existing agreements with a vendor across your connected systems.

```
/vendor-check [vendor name]
```

Reports on existing NDAs, MSAs, DPAs, expiration dates, and key terms.

### `/brief` -- Legal Team Briefing

Generate contextual briefings for your legal work.

```
/brief daily          # Morning brief of legal-relevant items
/brief topic [query]  # Research brief on a specific legal question
/brief incident       # Rapid brief on a developing situation
```

### `/respond` -- Generate Templated Response

Generate a response from your configured templates for common inquiry types.

```
/respond [inquiry-type]
```

Supported inquiry types include: data subject request, discovery hold, vendor question, NDA request, and custom categories you define.

## Skills

| Skill | Description |
|-------|-------------|
| `contract-review` | Playbook-based contract analysis, deviation classification, redline generation |
| `nda-triage` | NDA screening criteria, classification rules, routing recommendations |
| `compliance` | Privacy regulations (GDPR, CCPA), DPA review, data subject requests |
| `canned-responses` | Template management, response categories, escalation triggers |
| `legal-risk-assessment` | Risk severity framework, classification levels, escalation criteria |
| `meeting-briefing` | Meeting prep methodology, context gathering, action item tracking |

## Example Workflows

### Contract Review

1. Receive a vendor contract via email
2. Run `/review-contract` and upload the document
3. Provide context: "We are the customer, need to close by end of quarter, focus on data protection and liability"
4. Receive clause-by-clause analysis with GREEN/YELLOW/RED flags
5. Get specific redline language for YELLOW and RED items
6. Share the analysis with your deal team

### NDA Triage

1. Sales team sends an NDA from a new prospect
2. Run `/triage-nda` and paste or upload the NDA
3. Get instant classification: GREEN (route for signature), YELLOW (specific issues to review), or RED (needs full counsel review)
4. For GREEN NDAs, approve directly; for YELLOW/RED, address flagged issues

### Daily Brief

1. Start your morning with `/brief daily`
2. Get a summary of overnight contract requests, compliance questions, upcoming deadlines, and calendar items needing legal prep
3. Prioritize your day based on urgency and deadlines

### Vendor Check

1. Business team asks about a new engagement with an existing vendor
2. Run `/vendor-check Acme Corp`
3. See existing agreements, expiration dates, and key terms at a glance
4. Know immediately whether you need a new NDA or can proceed under existing terms

## MCP Integration

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

The plugin connects to your tools through MCP (Model Context Protocol) servers:

| Category | Examples | Purpose |
|----------|----------|---------|
| Chat | Slack, Teams | Team requests, notifications, triage |
| Cloud storage | Box, Egnyte | Playbooks, templates, precedents |
| Office suite | Microsoft 365 | Email, calendar, documents |
| Project tracker | Atlassian (Jira/Confluence) | Matter tracking, tasks |

See [CONNECTORS.md](CONNECTORS.md) for the full list of supported integrations, including CLM, CRM, e-signature, and additional options.

Configure connections in `.mcp.json`. The plugin gracefully degrades when tools are unavailable -- it will note gaps and suggest manual checks.

## Customization

### Playbook Configuration

Your playbook is the heart of the contract review system. Define your positions in `legal.local.md`:

- **Standard positions**: Your preferred contract terms
- **Acceptable ranges**: What you can agree to without escalation
- **Escalation triggers**: Terms that require senior review or outside counsel

### Response Templates

Define templates for common inquiries. Templates support variable substitution and include built-in escalation triggers for situations that should not use a templated response.

### Risk Framework

Customize the risk assessment matrix to match your organization's risk appetite and classification scheme.

## File Structure

```
legal/
├── .claude-plugin/plugin.json
├── .mcp.json
├── README.md
├── commands/
│   ├── review-contract.md
│   ├── triage-nda.md
│   ├── vendor-check.md
│   ├── brief.md
│   └── respond.md
└── skills/
    ├── contract-review/SKILL.md
    ├── nda-triage/SKILL.md
    ├── compliance/SKILL.md
    ├── canned-responses/SKILL.md
    ├── legal-risk-assessment/SKILL.md
    └── meeting-briefing/SKILL.md
```
````

</details>
