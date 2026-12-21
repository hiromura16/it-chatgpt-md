# 不具合の原因を調べる

[総合目次](../../../README.md) ｜ [ソフトウェア開発](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/skills/debug/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`engineering/skills/debug/SKILL.md`

**識別子**　`debug`  
**用途**　再現、切り分け、診断、修正の順でデバッグを進めます。エラーメッセージやスタックトレースを受け取ったとき、「ステージングでは動くが本番では動かない」「デプロイ後に壊れた」と言われたとき、期待と動作が異なり原因が分からないときに使います。  
**引数**　〈エラーメッセージまたは問題の説明〉

# /debug

> 見慣れないプレースホルダーがあるときや、接続済みのツールを確認したいときは、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

段階を追ってデバッグし、問題を特定して修正します。

## 使い方

```
/debug $ARGUMENTS
```

## 仕組み

```
デバッグ

手順1　再現
  ✓ 期待する動作と実際の動作を把握する
  ✓ 正確な再現手順を特定する
  ✓ いつから、誰に影響があるかを把握する

手順2　切り分け
  ✓ 対象の構成要素、サービス、コードの実行経路を絞り込む
  ✓ 直近の変更（デプロイ、設定変更、依存関係）を確認する
  ✓ ログとエラーメッセージを確認する

手順3　診断
  ✓ 仮説を立て、検証する
  ✓ コードの実行経路をたどる
  ✓ 症状を引き起こした根本原因まで特定する

手順4　修正
  ✓ 説明を添えて修正案を示す
  ✓ 副作用や境界条件を検討する
  ✓ 再発を防ぐテストを提案する
```

## お知らせいただきたい情報

問題について教えてください。次のどの情報も役に立ちます。

- エラーメッセージまたはスタックトレース
- 再現手順
- 最近変更されたこと
- ログまたはスクリーンショット
- 期待する動作と実際の動作

## 出力

```markdown
## デバッグ報告　[問題の概要]

### 再現
- **期待**　[本来どう動くか]
- **実際**　[どんな動作になるか]
- **手順**　[再現方法]

### 根本原因
[不具合が起きる理由]

### 修正
[必要なコードや設定の変更]

### 予防
- [追加するテスト]
- [導入する防止策]
```

## コネクターが使える場合

**監視**（`~~monitoring`）を接続している場合

- 問題発生の前後のログ、エラー率、指標を取得します。
- 関係する可能性のある直近のデプロイと設定変更を表示します。

**ソース管理**（`~~source control`）を接続している場合

- 影響のある実行経路に変更を加えた直近のコミットとPRを特定します。
- 特定の変更と問題に関連があるかを確認します。

**プロジェクト管理**（`~~project tracker`）を接続している場合

- 関連する不具合報告や既知の問題を検索します。
- 修正内容が分かり次第、対応チケットを作成します。

## 依頼のコツ

1. **エラー文を正確に共有する。** 表現の違いも重要なので言い換えずに伝えてください。
2. **変更内容に触れる。** 直近のデプロイ、依存関係の更新、設定変更は、まず疑うべき候補です。
3. **背景を添える。** 「ステージングでは動くが本番では動かない」「大きなデータを送ったときだけ起こる」といった情報で、素早く絞り込めます。

---

<details>
<summary>原文を開く</summary>

````text
---
name: debug
description: Structured debugging session — reproduce, isolate, diagnose, and fix. Trigger with an error message or stack trace, "this works in staging but not prod", "something broke after the deploy", or when behavior diverges from expected and the cause isn't obvious.
argument-hint: "<error message or problem description>"
---

# /debug

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Run a structured debugging session to find and fix issues systematically.

## Usage

```
/debug $ARGUMENTS
```

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                       DEBUG                                        │
├─────────────────────────────────────────────────────────────────┤
│  Step 1: REPRODUCE                                                │
│  ✓ Understand the expected vs. actual behavior                   │
│  ✓ Identify exact reproduction steps                             │
│  ✓ Determine scope (when did it start? who is affected?)        │
│                                                                    │
│  Step 2: ISOLATE                                                   │
│  ✓ Narrow down the component, service, or code path             │
│  ✓ Check recent changes (deploys, config changes, dependencies) │
│  ✓ Review logs and error messages                                │
│                                                                    │
│  Step 3: DIAGNOSE                                                  │
│  ✓ Form hypotheses and test them                                 │
│  ✓ Trace the code path                                           │
│  ✓ Identify root cause (not just symptoms)                      │
│                                                                    │
│  Step 4: FIX                                                       │
│  ✓ Propose a fix with explanation                                │
│  ✓ Consider side effects and edge cases                          │
│  ✓ Suggest tests to prevent regression                           │
└─────────────────────────────────────────────────────────────────┘
```

## What I Need From You

Tell me about the problem. Any of these help:
- Error message or stack trace
- Steps to reproduce
- What changed recently
- Logs or screenshots
- Expected vs. actual behavior

## Output

```markdown
## Debug Report: [Issue Summary]

### Reproduction
- **Expected**: [What should happen]
- **Actual**: [What happens instead]
- **Steps**: [How to reproduce]

### Root Cause
[Explanation of why the bug occurs]

### Fix
[Code changes or configuration fixes needed]

### Prevention
- [Test to add]
- [Guard to put in place]
```

## If Connectors Available

If **~~monitoring** is connected:
- Pull logs, error rates, and metrics around the time of the issue
- Show recent deploys and config changes that may correlate

If **~~source control** is connected:
- Identify recent commits and PRs that touched affected code paths
- Check if the issue correlates with a specific change

If **~~project tracker** is connected:
- Search for related bug reports or known issues
- Create a ticket for the fix once identified

## Tips

1. **Share error messages exactly** — Don't paraphrase. The exact text matters.
2. **Mention what changed** — Recent deploys, dependency updates, and config changes are top suspects.
3. **Include context** — "This works in staging but not prod" or "Only affects large payloads" narrows things fast.
````

</details>
