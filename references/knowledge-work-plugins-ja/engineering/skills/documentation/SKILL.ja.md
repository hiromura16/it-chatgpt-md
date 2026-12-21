# 技術文書を書く

[総合目次](../../../README.md) ｜ [ソフトウェア開発](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/skills/documentation/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`engineering/skills/documentation/SKILL.md`

**識別子**　`documentation`  
**用途**　技術文書を作成・保守します。「〜の文書を書いて」「これを文書化して」「READMEを作って」「運用手順書を書いて」「新規参加者向けのガイド」といった依頼や、API文書、アーキテクチャ文書、運用手順書など技術文書全般の執筆支援に使います。

# 技術文書

読者や目的に応じた、明確で更新しやすい技術文書を作成します。

## 文書の種類

### README
- 対象の概要と目的
- 5分以内に最初の成果を得られる入門手順
- 設定と使い方
- 開発への参加方法

### API文書
- リクエストとレスポンスの例を添えたエンドポイント一覧
- 認証とエラーコード
- 呼び出し回数の制限とページ分割
- SDKの使用例

### 運用手順書
- この手順書を使う状況
- 前提条件と必要なアクセス権
- 順を追った手順
- 切り戻し手順
- 上位の担当者に引き継ぐ経路

### アーキテクチャ文書
- 背景と目標
- 図を添えた設計の全体像
- 重要な決定とトレードオフ
- データの流れと連携箇所

### 新規参加者向けガイド
- 環境構築
- 主なシステムと相互のつながり
- よく行う作業とその手順の解説
- 何を誰に聞けばよいか

## 原則

1. **読者に合わせて書く。** 誰が読み、何を必要としているかを考えます。
2. **いちばん役立つ情報から始める。** 要点が埋もれないようにします。
3. **具体例で示す。** コード例、コマンド、スクリーンショットを使います。
4. **常に最新の状態にする。** 古い文書は文書がない以上に悪影響を及ぼします。
5. **重複を避けてリンクする。** 他の文書をそのまま複製せず、参照先を示します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: documentation
description: Write and maintain technical documentation. Trigger with "write docs for", "document this", "create a README", "write a runbook", "onboarding guide", or when the user needs help with any form of technical writing — API docs, architecture docs, or operational runbooks.
---

# Technical Documentation

Write clear, maintainable technical documentation for different audiences and purposes.

## Document Types

### README
- What this is and why it exists
- Quick start (< 5 minutes to first success)
- Configuration and usage
- Contributing guide

### API Documentation
- Endpoint reference with request/response examples
- Authentication and error codes
- Rate limits and pagination
- SDK examples

### Runbook
- When to use this runbook
- Prerequisites and access needed
- Step-by-step procedure
- Rollback steps
- Escalation path

### Architecture Doc
- Context and goals
- High-level design with diagrams
- Key decisions and trade-offs
- Data flow and integration points

### Onboarding Guide
- Environment setup
- Key systems and how they connect
- Common tasks with walkthroughs
- Who to ask for what

## Principles

1. **Write for the reader** — Who is reading this and what do they need?
2. **Start with the most useful information** — Don't bury the lede
3. **Show, don't tell** — Code examples, commands, screenshots
4. **Keep it current** — Outdated docs are worse than no docs
5. **Link, don't duplicate** — Reference other docs instead of copying
````

</details>
