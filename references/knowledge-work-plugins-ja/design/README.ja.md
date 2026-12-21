# デザインの案内

[総合目次](../README.md) ｜ [デザイン](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/design/README.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`design/README.md`

# デザインプラグイン

Anthropicのエージェント機能を備えたデスクトップアプリ[Cowork](https://claude.com/product/cowork)向けに設計された、デザイン業務の効率化を支援するプラグインです。Claude Codeでも使えます。デザインの講評、デザインシステムの管理、UXライティング、アクセシビリティの確認、調査結果の整理、開発者への引継ぎを支援します。どのようなデザインチームでも、入力した情報だけで使い始められます。Figmaなどのツールを接続すると、利用できる機能が広がります。

## インストール

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install design@knowledge-work-plugins
```

## コマンド

スラッシュコマンドで作業を指定して呼び出します。

| コマンド | 機能 |
|---|---|
| `/critique` | 使いやすさ、視覚的な優先順位、アクセシビリティ、一貫性に分けてデザインへの意見をまとめます。 |
| `/design-system` | コンポーネント、デザイントークン、パターンなど、デザインシステムを点検・文書化・拡張します。 |
| `/handoff` | 寸法、トークン、状態、操作時の挙動、例外ケースを含む開発者向けの引継ぎ仕様書を作ります。 |
| `/ux-copy` | 短い案内文、エラーメッセージ、データがないときの表示、初回利用時の案内など、画面の文言を作成・確認します。 |
| `/accessibility` | WCAGへの適合、色のコントラスト、スクリーンリーダーやキーボードでの操作を点検します。 |
| `/research-synthesis` | インタビュー、アンケート、ユーザビリティテストの結果を整理し、具体的な改善につながる知見をまとめます。 |

すべてのコマンドは、デザインを説明するかスクリーンショットを貼るだけで**単独で使えます**。MCPコネクターを使うと**機能を拡張できます**。

## スキル

Claudeは依頼内容に応じて、次の専門知識を自動的に活用します。

| スキル | 機能 |
|---|---|
| `design-critique` | 使いやすさ、視覚的な優先順位、一貫性、デザイン原則への適合度を評価します。 |
| `design-system-management` | デザイントークン、コンポーネントライブラリ、パターンの説明資料を管理します。 |
| `ux-writing` | 明確で簡潔、一貫性があり、ブランドに合った短い案内文を書きます。 |
| `accessibility-review` | デザインとコードがWCAG 2.1のレベルAAに適合しているか点検します。 |
| `user-research` | インタビュー、アンケート、ユーザビリティテストなどの利用者調査を計画・実施し、結果をまとめます。 |
| `design-handoff` | デザインをもとに、開発者に必要な情報を網羅した引継ぎ資料を作ります。 |

## 作業例

### デザインへの意見をもらう

```
/critique
```

Figmaのリンクかスクリーンショットを共有するか、デザインを説明します。使いやすさ、視覚的な優先順位、一貫性、アクセシビリティの観点ごとに意見が返ります。

### デザインシステムを点検する

```
/design-system audit
```

コンポーネントライブラリの一貫性、網羅性、命名規則を確認します。具体的な改善案を含む報告書が得られます。

### 画面の文言を書く

```
/ux-copy error messages for payment flow
```

例では支払い手続きのエラーメッセージを依頼しています。利用場面に合った文言とともに、語調の指針、別案、他言語・地域に合わせる際の注意点が得られます。

### 開発者に引き継ぐ

```
/handoff
```

Figmaのリンクを共有すると、寸法、デザイントークン、コンポーネントの状態、操作時の挙動に関する注意点、例外ケースを網羅した仕様書が得られます。

### アクセシビリティを確認する

```
/accessibility
```

デザインまたはURLを共有します。WCAG 2.1のレベルAAへの適合状況について、具体的な問題、重大度、修正手順をまとめた報告書が得られます。

### 調査結果をまとめる

```
/research-synthesis
```

インタビューの文字起こし、アンケート結果、ユーザビリティテストのメモをアップロードします。共通するテーマ、得られた知見、優先順位付きの提案が返ります。

## 単独で使う場合と連携して使う場合

すべてのコマンドとスキルは、外部ツールを接続せずに使えます。

| 作業 | 単独での使い方 | 連携でできること |
|-----------------|------------|-------------------|
| デザインの講評 | 説明またはスクリーンショットを渡す | Figma MCPでデザインを直接取得 |
| デザインシステム | システムを説明する | Figma MCPでコンポーネントライブラリを点検 |
| 引継ぎ仕様書 | 説明またはスクリーンショットを渡す | Figma MCPで正確な寸法やトークンを取得 |
| 画面の文言 | 利用場面を説明する | ナレッジベースでブランドの文体指針を参照 |
| アクセシビリティ | 説明またはスクリーンショットを渡す | Figma MCPや分析ツールで実際の利用データを参照 |
| 調査結果の整理 | 文字起こしを貼る | 利用者の意見を収集するツールから元データを取得 |

## MCP連携

> 見慣れない仮の記号がある場合や、接続済みツールを確認する場合は、[CONNECTORS.md](CONNECTORS.md)を参照してください。

次のツールと接続すると、より多くの情報を活用できます。

| 分類 | 例 | 利用できる機能・情報 |
|---|---|---|
| **デザインツール** | Figma | デザインの取得、コンポーネントの確認、デザイントークンの参照 |
| **利用者の意見** | Intercom、Productboard | 利用者の声の原文、機能要望、NPSデータ |
| **プロジェクト管理** | Linear、Asana、Jira | デザインとチケットの関連付け、実装状況の追跡 |
| **ナレッジベース** | Notion | ブランド指針、デザイン原則、調査資料の保管場所 |
| **製品分析** | Amplitude、Mixpanel | 調査結果の整理とデザインの判断に使う利用状況データ |

対応する連携先の一覧は[CONNECTORS.md](CONNECTORS.md)を参照してください。

---

<details>
<summary>原文を開く</summary>

````text
# Design Plugin

A design productivity plugin primarily designed for [Cowork](https://claude.com/product/cowork), Anthropic's agentic desktop application — though it also works in Claude Code. Helps with design critique, system management, UX writing, accessibility, research synthesis, and developer handoff. Works with any design team — standalone with your input, supercharged when you connect Figma and other tools.

## Installation

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install design@knowledge-work-plugins
```

## Commands

Explicit workflows you invoke with a slash command:

| Command | Description |
|---|---|
| `/critique` | Get structured design feedback — usability, visual hierarchy, accessibility, and consistency |
| `/design-system` | Audit, document, or extend your design system — components, tokens, patterns |
| `/handoff` | Generate developer handoff specs — measurements, tokens, states, interactions, and edge cases |
| `/ux-copy` | Write or review UX copy — microcopy, error messages, empty states, onboarding flows |
| `/accessibility` | Run an accessibility audit — WCAG compliance, color contrast, screen reader, and keyboard navigation |
| `/research-synthesis` | Synthesize user research — interviews, surveys, usability tests into actionable insights |

All commands work **standalone** (describe your design or paste screenshots) and get **supercharged** with MCP connectors.

## Skills

Domain knowledge Claude uses automatically when relevant:

| Skill | Description |
|---|---|
| `design-critique` | Evaluate designs for usability, visual hierarchy, consistency, and adherence to design principles |
| `design-system-management` | Manage design tokens, component libraries, and pattern documentation |
| `ux-writing` | Write effective microcopy — clear, concise, consistent, and brand-aligned |
| `accessibility-review` | Audit designs and code for WCAG 2.1 AA compliance |
| `user-research` | Plan, conduct, and synthesize user research — interviews, surveys, usability testing |
| `design-handoff` | Create comprehensive developer handoff documentation from designs |

## Example Workflows

### Getting Design Feedback

```
/critique
```

Share a Figma link, screenshot, or describe your design. Get structured feedback on usability, visual hierarchy, consistency, and accessibility.

### Auditing Your Design System

```
/design-system audit
```

I'll review your component library for consistency, completeness, and naming conventions. Get a report with specific improvement recommendations.

### Writing UX Copy

```
/ux-copy error messages for payment flow
```

Get context-appropriate copy with tone guidance, alternatives, and localization notes.

### Developer Handoff

```
/handoff
```

Share a Figma link and get a complete spec: measurements, design tokens, component states, interaction notes, and edge cases.

### Accessibility Check

```
/accessibility
```

Share a design or URL. Get a WCAG 2.1 AA compliance report with specific issues, severity, and remediation steps.

### Synthesizing Research

```
/research-synthesis
```

Upload interview transcripts, survey results, or usability test notes. Get themes, insights, and prioritized recommendations.

## Standalone + Supercharged

Every command and skill works without any integrations:

| What You Can Do | Standalone | Supercharged With |
|-----------------|------------|-------------------|
| Design critique | Describe or screenshot | Figma MCP (pull designs directly) |
| Design system | Describe your system | Figma MCP (audit component library) |
| Handoff specs | Describe or screenshot | Figma MCP (exact measurements, tokens) |
| UX copy | Describe the context | Knowledge base (brand voice guidelines) |
| Accessibility | Describe or screenshot | Figma MCP, analytics for real usage data |
| Research synthesis | Paste transcripts | User feedback tools (pull raw data) |

## MCP Integrations

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

Connect your tools for a richer experience:

| Category | Examples | What It Enables |
|---|---|---|
| **Design tool** | Figma | Pull designs, inspect components, access design tokens |
| **User feedback** | Intercom, Productboard | Raw feedback, feature requests, NPS data |
| **Project tracker** | Linear, Asana, Jira | Link designs to tickets, track implementation |
| **Knowledge base** | Notion | Brand guidelines, design principles, research repository |
| **Product analytics** | Amplitude, Mixpanel | Usage data for research synthesis and design decisions |

See [CONNECTORS.md](CONNECTORS.md) for the full list of supported integrations.
````

</details>
