# コードをレビューする

[総合目次](../../../README.md) ｜ [ソフトウェア開発](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/skills/code-review/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`engineering/skills/code-review/SKILL.md`

**識別子**　`code-review`  
**用途**　セキュリティ、性能、正確性の観点で変更を確認します。PRのURLや差分を渡されたとき、「マージ前にレビューして」「このコードは安全？」と聞かれたとき、変更に伴うN+1クエリ、インジェクションの危険、境界条件の見落とし、エラー処理の漏れを調べるときに使います。  
**引数**　〈PRのURL、差分またはファイルパス〉

# /code-review

> 見慣れないプレースホルダーがあるときや、接続済みのツールを確認したいときは、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

セキュリティ、性能、正確性、保守性の観点を整理してコード変更をレビューします。

## 使い方

```
/code-review <PRのURLまたはファイルパス>
```

提示されたコード変更 `@$1` をレビューします。

具体的なファイルやURLが指定されていなければ、対象を尋ねます。

## 仕組み

```
コードレビュー

単独で常時利用できる機能
  ✓ 差分やPRのURLを貼り付ける、またはファイルを指定する
  ✓ セキュリティ監査（OWASP Top 10、インジェクション、認証）
  ✓ 性能レビュー（N+1、メモリリーク、計算量）
  ✓ 正確性（境界条件、エラー処理、競合状態）
  ✓ 書き方（命名、構造、読みやすさ）
  ✓ コード例を添えた具体的な改善提案

ツール接続で加わる機能
  + ソース管理からPRの差分を自動取得
  + プロジェクト管理で指摘事項をチケットに関連付け
  + ナレッジベースでチームのコーディング規約と照合
```

## レビューの観点

### セキュリティ
- SQLインジェクション、XSS、CSRF
- 認証・認可の不備
- コード内の秘密情報や認証情報
- 安全でないデシリアライズ
- パストラバーサル
- SSRF

### 性能
- N+1クエリ
- 不要なメモリ割り当て
- アルゴリズムの計算量（頻繁に実行される箇所でのO(n²)など）
- データベースのインデックス不足
- 上限のないクエリやループ
- リソースリーク

### 正確性
- 境界条件（空の入力、null、オーバーフロー）
- 競合状態や並行処理の問題
- エラー処理と伝播
- 境界で一つずれる誤り
- 型安全性

### 保守性
- 名前の分かりやすさ
- 単一責任
- 重複
- テストカバレッジ
- 読んだだけでは分かりにくい処理の説明

## 出力

```markdown
## コードレビュー　[PRの題名またはファイル]

### 概要
[変更内容と全体の品質を1〜2文で説明]

### 重大な問題
| 番号 | ファイル | 行 | 問題 | 重大度 |
|---|---|---|---|---|
| 1 | [ファイル] | [行] | [説明] | 🔴 重大 |

### 改善提案
| 番号 | ファイル | 行 | 提案 | 分類 |
|---|---|---|---|---|
| 1 | [ファイル] | [行] | [説明] | 性能 |

### 良い点
- [評価できる点]

### 結論
[承認／変更を依頼／要相談]
```

## コネクターが使える場合

**ソース管理**（`~~source control`）を接続している場合

- URLからPRの差分を自動で取得します。
- CIの状態とテスト結果を確認します。

**プロジェクト管理**（`~~project tracker`）を接続している場合

- 指摘事項を関連チケットにひも付けます。
- PRが明示された要件を満たすか確認します。

**ナレッジベース**（`~~knowledge base`）を接続している場合

- 変更内容をチームのコーディング規約やスタイルガイドと照合します。

## 依頼のコツ

1. **背景を伝える。** 「頻繁に実行される箇所です」「個人を特定できる情報を扱います」などの説明があれば、重点を置く箇所が分かります。
2. **気になる点を指定する。** 「セキュリティに絞ってください」と伝えるとレビュー対象を限定できます。
3. **テストも含める。** テストの網羅性と品質も確認します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: code-review
description: Review code changes for security, performance, and correctness. Trigger with a PR URL or diff, "review this before I merge", "is this code safe?", or when checking a change for N+1 queries, injection risks, missing edge cases, or error handling gaps.
argument-hint: "<PR URL, diff, or file path>"
---

# /code-review

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Review code changes with a structured lens on security, performance, correctness, and maintainability.

## Usage

```
/code-review <PR URL or file path>
```

Review the provided code changes: @$1

If no specific file or URL is provided, ask what to review.

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                      CODE REVIEW                                   │
├─────────────────────────────────────────────────────────────────┤
│  STANDALONE (always works)                                       │
│  ✓ Paste a diff, PR URL, or point to files                      │
│  ✓ Security audit (OWASP top 10, injection, auth)               │
│  ✓ Performance review (N+1, memory leaks, complexity)           │
│  ✓ Correctness (edge cases, error handling, race conditions)    │
│  ✓ Style (naming, structure, readability)                        │
│  ✓ Actionable suggestions with code examples                    │
├─────────────────────────────────────────────────────────────────┤
│  SUPERCHARGED (when you connect your tools)                      │
│  + Source control: Pull PR diff automatically                    │
│  + Project tracker: Link findings to tickets                     │
│  + Knowledge base: Check against team coding standards           │
└─────────────────────────────────────────────────────────────────┘
```

## Review Dimensions

### Security
- SQL injection, XSS, CSRF
- Authentication and authorization flaws
- Secrets or credentials in code
- Insecure deserialization
- Path traversal
- SSRF

### Performance
- N+1 queries
- Unnecessary memory allocations
- Algorithmic complexity (O(n²) in hot paths)
- Missing database indexes
- Unbounded queries or loops
- Resource leaks

### Correctness
- Edge cases (empty input, null, overflow)
- Race conditions and concurrency issues
- Error handling and propagation
- Off-by-one errors
- Type safety

### Maintainability
- Naming clarity
- Single responsibility
- Duplication
- Test coverage
- Documentation for non-obvious logic

## Output

```markdown
## Code Review: [PR title or file]

### Summary
[1-2 sentence overview of the changes and overall quality]

### Critical Issues
| # | File | Line | Issue | Severity |
|---|------|------|-------|----------|
| 1 | [file] | [line] | [description] | 🔴 Critical |

### Suggestions
| # | File | Line | Suggestion | Category |
|---|------|------|------------|----------|
| 1 | [file] | [line] | [description] | Performance |

### What Looks Good
- [Positive observations]

### Verdict
[Approve / Request Changes / Needs Discussion]
```

## If Connectors Available

If **~~source control** is connected:
- Pull the PR diff automatically from the URL
- Check CI status and test results

If **~~project tracker** is connected:
- Link findings to related tickets
- Verify the PR addresses the stated requirements

If **~~knowledge base** is connected:
- Check changes against team coding standards and style guides

## Tips

1. **Provide context** — "This is a hot path" or "This handles PII" helps me focus.
2. **Specify concerns** — "Focus on security" narrows the review.
3. **Include tests** — I'll check test coverage and quality too.
````

</details>
