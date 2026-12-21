# 運用手順書を作る

[総合目次](../../../README.md) ｜ [業務運用](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/skills/runbook/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`operations/skills/runbook/SKILL.md`

**スキル名**　`runbook`

**用途**　定期的な作業や繰り返す手順のための運用手順書を作成・更新します。当番や運用担当が繰り返し実施する仕事を記録するとき、一部の人しか知らない方法を正確なコマンドの手順に落とし込むとき、既存手順にトラブル対応や切戻しを追加するとき、異常時の連絡経路を記すときに使います。

**引数**　業務またはタスク名

# /runbook

> 見慣れない仮の表記がある場合や、接続中のツールを確認したい場合は、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

定期的な作業や繰り返す業務について、操作を一つずつ記した運用手順書を作成します。

## 使い方

```
/runbook $ARGUMENTS
```

## 出力

````markdown
## 運用手順書　[作業名]
**責任者**　[チーム・担当者] | **頻度**　[毎日・毎週・毎月・必要時]
**最終更新日**　[日付] | **最終実施日**　[日付]

### 目的
[この手順で達成することと、使用する場面]

### 事前条件
- [ ] [必要なアクセス権や許可]
- [ ] [必要なツールやシステム]
- [ ] [必要なデータや入力情報]

### 作業手順

#### 手順1　[名称]
```
[正確なコマンド、操作または指示]
```
**期待結果**　[何が起きるはずか]
**失敗した場合**　[対処方法]

#### 手順2　[名称]
```
[正確なコマンド、操作または指示]
```
**期待結果**　[何が起きるはずか]
**失敗した場合**　[対処方法]

### 検証
- [ ] [作業が正しく完了したことを確かめる方法]
- [ ] [点検する項目]

### トラブル対応
| 症状 | 考えられる原因 | 解決方法 |
|---|---|---|
| [何が見えるか] | [なぜ起きたか] | [対処方法] |

### 切戻し
[問題が起きた場合に元に戻す方法]

### 上位担当への連絡
| 状況 | 連絡先 | 手段 |
|---|---|---|
| [どんなときに連絡するか] | [誰に] | [どのように連絡するか] |

### 実施履歴
| 日付 | 実施者 | 備考 |
|---|---|---|
| [日付] | [担当者] | [問題や気づいた点] |
````

## コネクターを利用できる場合

**ナレッジベース**（`~~knowledge base`）を接続している場合

- 既存の運用手順書を検索し、一から作らず更新できるものを探します。
- 完成した運用手順書を運用チームのWikiに公開します。

**ITサービス管理**（`~~ITSM`）を接続している場合

- 運用手順書を関連するインシデントの種類や変更申請にひも付けます。
- 当番表から異常時の連絡先を自動入力します。

## 使い方のコツ

1. **細部まで具体的に書く**　「スクリプトを実行する」だけでは手順が分かりません。「運用サーバーから `python sync.py --prod --dry-run` を実行する」のように書きます。
2. **失敗する場合を含める**　各工程で何が起こり得るか、そのときどう対処するかを明記します。
3. **手順を試す**　流れを知らない人に手順どおりに進めてもらい、つまずいた箇所を直します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: runbook
description: Create or update an operational runbook for a recurring task or procedure. Use when documenting a task that on-call or ops needs to run repeatably, turning tribal knowledge into exact step-by-step commands, adding troubleshooting and rollback steps to an existing procedure, or writing escalation paths for when things go wrong.
argument-hint: "<process or task name>"
---

# /runbook

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Create a step-by-step operational runbook for a recurring task or procedure.

## Usage

```
/runbook $ARGUMENTS
```

## Output

```markdown
## Runbook: [Task Name]
**Owner:** [Team/Person] | **Frequency:** [Daily/Weekly/Monthly/As Needed]
**Last Updated:** [Date] | **Last Run:** [Date]

### Purpose
[What this runbook accomplishes and when to use it]

### Prerequisites
- [ ] [Access or permission needed]
- [ ] [Tool or system required]
- [ ] [Data or input needed]

### Procedure

#### Step 1: [Name]
```
[Exact command, action, or instruction]
```
**Expected result:** [What should happen]
**If it fails:** [What to do]

#### Step 2: [Name]
```
[Exact command, action, or instruction]
```
**Expected result:** [What should happen]
**If it fails:** [What to do]

### Verification
- [ ] [How to confirm the task completed successfully]
- [ ] [What to check]

### Troubleshooting
| Symptom | Likely Cause | Fix |
|---------|-------------|-----|
| [What you see] | [Why] | [What to do] |

### Rollback
[How to undo this if something goes wrong]

### Escalation
| Situation | Contact | Method |
|-----------|---------|--------|
| [When to escalate] | [Who] | [How to reach them] |

### History
| Date | Run By | Notes |
|------|--------|-------|
| [Date] | [Person] | [Any issues or observations] |
```

## If Connectors Available

If **~~knowledge base** is connected:
- Search for existing runbooks to update rather than create from scratch
- Publish the completed runbook to your ops wiki

If **~~ITSM** is connected:
- Link the runbook to related incident types and change requests
- Auto-populate escalation contacts from on-call schedules

## Tips

1. **Be painfully specific** — "Run the script" is not a step. "Run `python sync.py --prod --dry-run` from the ops server" is.
2. **Include failure modes** — What can go wrong at each step and what to do about it.
3. **Test the runbook** — Have someone unfamiliar with the process follow it. Fix where they get stuck.
````

</details>
