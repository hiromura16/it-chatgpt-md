# 経理・財務の案内

[総合目次](../README.md) ｜ [経理・財務](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/README.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`finance/README.md`

# 経理・財務プラグイン

Anthropicのデスクトップ型AIエージェントアプリ [Cowork](https://claude.com/product/cowork) を主な利用環境として開発され、Claude Codeでも動作します。月次決算、仕訳の準備、勘定照合、財務諸表の作成、差異分析、SOX監査対応を支援します。

> **重要**　このプラグインは経理・財務の作業を支援しますが、財務・税務・監査に関する専門的な助言を提供するものではありません。財務報告、規制当局への提出、監査文書に利用する前に、すべての出力について適切な資格を持つ財務の専門家の確認を受けてください。

## インストール

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install finance@knowledge-work-plugins
```

## コマンド

|コマンド|説明|
|---|---|
|`/journal-entry`|仕訳の準備。未払・未収計上、固定資産、前払費用、給与、収益について、適切な借方・貸方と根拠明細を示す仕訳を作成する|
|`/reconciliation`|勘定照合。総勘定元帳（GL）の残高と補助元帳、銀行、第三者の残高を比較し、調整項目を特定する|
|`/income-statement`|損益計算書（P&L）の作成。期間比較と差異分析を含める|
|`/variance-analysis`|差異・増減分析。差異を要因別に分解し、文章とウォーターフォール分析で説明する|
|`/sox-testing`|SOX法への適合性を検証。サンプルを選定し、検証調書と統制評価を作成する|

## スキル

|スキル|説明|
|---|---|
|`journal-entry-prep`|仕訳（JE）作成の推奨事項、一般的な発生計上の種類、証拠書類の要件、確認の流れ|
|`reconciliation`|総勘定元帳と補助元帳の照合、銀行勘定調整、グループ会社間照合の方法、調整項目の分類と経過日数管理|
|`financial-statements`|損益計算書、貸借対照表、キャッシュフロー計算書の様式、一般に公正妥当と認められた会計原則（GAAP）に基づく表示、増減分析の方法|
|`variance-analysis`|差異の分解手法（価格・数量、単価・構成）、重要性の基準値、説明文の作成、ウォーターフォール図|
|`close-management`|月次決算の確認表、作業順、依存関係、進捗追跡、日別の標準的な決算作業|
|`audit-support`|SOX法404条に関する統制テストの方法、サンプル選定、文書化基準、不備の分類|

## 作業例

### 月次決算

1. `/journal-entry ap-accrual 2024-12` で買掛・未払分の発生計上仕訳を作成します。
2. `/journal-entry prepaid 2024-12` で前払費用を期間配分します。
3. `/journal-entry fixed-assets 2024-12` で減価償却費を計上します。
4. `/reconciliation cash 2024-12` で銀行口座の残高を照合します。
5. `/reconciliation accounts-receivable 2024-12` で売掛金補助元帳を照合します。
6. `/income-statement monthly 2024-12` で増減分析付きの損益計算書を作成します。

### 差異分析

1. `/variance-analysis revenue 2024-Q4 vs 2024-Q3` で売上高の差異を分析します。
2. `/variance-analysis opex 2024-12 vs budget` で営業費用の予算差異を調べます。
3. ウォーターフォール分析を確認し、説明のつかない差異について背景情報を補います。

### SOXテスト

1. `/sox-testing revenue-recognition 2024-Q4` で収益に関する統制テストの調書を作成します。
2. `/sox-testing procure-to-pay 2024-Q4` で調達に関する統制を検証します。
3. サンプルの選定内容を確認し、検証結果を記録します。

## MCP連携

> 見慣れない仮の表記がある場合や、接続済みのツールを確認したい場合は [CONNECTORS.md](CONNECTORS.md) を参照してください。

財務データの参照元とMCPサーバー経由で接続すると機能を活用できます。必要なサーバーを `.mcp.json` に追加します。

### ERP・会計システム

ERP（NetSuite、SAPなど）のMCPサーバーに接続し、試算表、補助元帳データ、仕訳を自動取得します。

### データウェアハウス

データウェアハウス（Snowflake、BigQueryなど）のMCPサーバーに接続し、財務データの照会、差異分析、過去の比較データの取得を行います。

### 表計算

表計算ツール（Googleスプレッドシート、Excelなど）に接続し、調書の作成、照合テンプレートの利用、財務モデルの更新を行います。

### 分析・BI

BI基盤（Tableau、Lookerなど）に接続し、差異の説明に使うダッシュボード、KPI、推移データを取得します。

> **補足**　ERPとデータウェアハウスのMCPサーバーに接続すると、財務データを自動取得できます。接続しない場合は、分析用データの貼り付けやファイルのアップロードが可能です。

## 設定

プラグインのディレクトリ内にある `.mcp.json` の `mcpServers` セクションに、データの参照元となるMCPサーバーを追加します。`recommendedCategories` 欄には、機能を広げる連携先の種類が記載されています。

- `erp-accounting`　総勘定元帳、補助元帳、仕訳データを扱うERPまたは会計システム
- `data-warehouse`　財務データの照会と過去データの取得に使うデータウェアハウス
- `spreadsheets`　調書作成用の表計算ツール
- `analytics-bi`　ダッシュボードとKPIデータを扱うBIツール
- `documents`　規程、覚書、根拠資料を保管する文書ストレージ
- `email`　報告書の送付や承認依頼のためのメール
- `chat`　決算の進捗共有や質問に使うチーム内の連絡手段

---

<details>
<summary>原文を開く</summary>

````text
# Finance & Accounting Plugin

A finance and accounting plugin primarily designed for [Cowork](https://claude.com/product/cowork), Anthropic's agentic desktop application — though it also works in Claude Code. Supports month-end close, journal entry preparation, account reconciliation, financial statement generation, variance analysis, and SOX audit support.

> **Important**: This plugin assists with finance and accounting workflows but does not provide financial, tax, or audit advice. All outputs should be reviewed by qualified financial professionals before use in financial reporting, regulatory filings, or audit documentation.

## Installation

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install finance@knowledge-work-plugins
```

## Commands

| Command | Description |
|---------|-------------|
| `/journal-entry` | Journal entry preparation — generate accruals, fixed asset entries, prepaids, payroll, and revenue entries with proper debits/credits and supporting detail |
| `/reconciliation` | Account reconciliation — compare GL balances to subledger, bank, or third-party balances and identify reconciling items |
| `/income-statement` | Income statement generation — produce P&L with period-over-period comparison and variance analysis |
| `/variance-analysis` | Variance/flux analysis — decompose variances into drivers with narrative explanations and waterfall analysis |
| `/sox-testing` | SOX compliance testing — generate sample selections, testing workpapers, and control assessments |

## Skills

| Skill | Description |
|-------|-------------|
| `journal-entry-prep` | JE preparation best practices, standard accrual types, supporting documentation requirements, and review workflows |
| `reconciliation` | Reconciliation methodology for GL-to-subledger, bank recs, and intercompany, with reconciling item categorization and aging |
| `financial-statements` | Income statement, balance sheet, and cash flow statement formats with GAAP presentation and flux analysis methodology |
| `variance-analysis` | Variance decomposition techniques (price/volume, rate/mix), materiality thresholds, narrative generation, and waterfall charts |
| `close-management` | Month-end close checklist, task sequencing, dependencies, status tracking, and common close activities by day |
| `audit-support` | SOX 404 control testing methodology, sample selection, documentation standards, and deficiency classification |

## Example Workflows

### Month-End Close

1. Run `/journal-entry ap-accrual 2024-12` to generate AP accrual entries
2. Run `/journal-entry prepaid 2024-12` to amortize prepaid expenses
3. Run `/journal-entry fixed-assets 2024-12` to book depreciation
4. Run `/reconciliation cash 2024-12` to reconcile bank accounts
5. Run `/reconciliation accounts-receivable 2024-12` to reconcile AR subledger
6. Run `/income-statement monthly 2024-12` to generate the P&L with flux analysis

### Variance Analysis

1. Run `/variance-analysis revenue 2024-Q4 vs 2024-Q3` to analyze revenue variances
2. Run `/variance-analysis opex 2024-12 vs budget` to investigate operating expense variances
3. Review the waterfall analysis and provide context on unexplained variances

### SOX Testing

1. Run `/sox-testing revenue-recognition 2024-Q4` to generate revenue control testing workpapers
2. Run `/sox-testing procure-to-pay 2024-Q4` to test procurement controls
3. Review sample selections and document test results

## MCP Integration

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

This plugin works best when connected to your financial data sources via MCP servers. Add the relevant servers to your `.mcp.json`:

### ERP / Accounting System

Connect your ERP (e.g., NetSuite, SAP) MCP server to pull trial balances, subledger data, and journal entries automatically.

### Data Warehouse

Connect your data warehouse (e.g., Snowflake, BigQuery) MCP server to query financial data, run variance analysis, and pull historical comparisons.

### Spreadsheets

Connect spreadsheet tools (e.g., Google Sheets, Excel) for workpaper generation, reconciliation templates, and financial model updates.

### Analytics / BI

Connect your BI platform (e.g., Tableau, Looker) to pull dashboards, KPIs, and trend data for variance explanations.

> **Note:** Connect your ERP and data warehouse MCP servers to pull financial data automatically. Without these, you can paste data or upload files for analysis.

## Configuration

Add your data source MCP servers to the `mcpServers` section of `.mcp.json` in this plugin directory. The `recommendedCategories` field lists the types of integrations that enhance this plugin's capabilities:

- `erp-accounting` — ERP or accounting system for GL, subledger, and JE data
- `data-warehouse` — Data warehouse for financial queries and historical data
- `spreadsheets` — Spreadsheet tools for workpaper generation
- `analytics-bi` — BI tools for dashboards and KPI data
- `documents` — Document storage for policies, memos, and support
- `email` — Email for sending reports and requesting approvals
- `chat` — Team communication for close status updates and questions
````

</details>
