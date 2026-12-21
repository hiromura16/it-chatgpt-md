# 規程を検索する

[総合目次](../../../README.md) ｜ [人事・採用](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/human-resources/skills/policy-lookup/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`human-resources/skills/policy-lookup/SKILL.md`

## 定義情報

- 登録名　`policy-lookup`
- 用途　会社の方針を平文で見つけ、説明する。「PTOの方針とは何か」とトリガーし、「別の国から遠隔に仕事をすることができます」、または費用の仕事をする方法、または利点、旅行、休暇、またはハンドブックに関する任意の明白な言語質問。
- 引数の例　"<policy topic — PTO, benefits, travel, expenses, etc.>"


# /policy-lookup

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

社内ポリシーを平文で調べて説明しましょう。従業員に、関連した知識ベースを検索したり、提供されたハンドブックコンテンツを使用してポリシー、利点、手順について質問を回答してください。

## 使い方

``````text
/policy-lookup $ の費用
``````

マッチングするポリシーを検索: $ の費用

## 仕組み

``````text
┌─────────────────────────────────────────────────────────────────┐
│ 政策のロクプ │
├─────────────────────────────────────────────────────────────────┤
│ スタンドアロン(常に作品) │
│ ✓ 任意のポリシー質問をプレーン言語で │
│ ✓ 従業員の手帳を貼り付けて、それを検索します │
│ ✓ クリア、jargon-free 回答 │
├─────────────────────────────────────────────────────────────────┤
│ スーパーチャージド(工具を接続する際に) │
│ + ナレッジベース:ハンドブックとポリシーのドキュメントを自動的に検索する │
│ + HRIS: 従業員固有の詳細(PTO残高、特典)をプルする │
└─────────────────────────────────────────────────────────────────┘
``````

## 共通政策トピック

- **PTOと葉** : 休暇、病気休暇、育児休暇、救出、坐骨
- **メリット** : 健康保険、歯科、視力、401k、HSA/FSA、ウェルネス
- **報酬** : 支払スケジュール、ボーナスタイミング、株式の獲得、経費払い戻し
- **リモートワーク** : WFH ポリシー、リモートロケーション、機器のステージ、コワーキング
- **旅行旅行** : ダイム、経費報告、承認プロセスごとの予約ポリシー
- **行動規範** : 行動規範、ハラスメント方針、利益相反
- **成長率** : 専門開発予算、会議の方針、授業料の払い戻し

## 回答方法

1. 関連するポリシー文書の~~knowledgeベースを検索
2. 明確で明白な言語の答えを提供して下さい
3. 特定のポリシー言語を引用
4. 例外や特別なケースは、
5. エッジケースの接触を誰にするか

**重要なガードレール:**
- 常にソース文書とセクションを引用
- 政策が見つからない場合、そう明らかに推測するよりも
- 法的またはコンプライアンスに関する質問については、コンサルティングの人事や法律を直接推奨します。

## 出力

``````text
## 政策: [トピック]

### 迅速な回答
[1-2 文は、質問に対する直接回答]

### 詳細
[関連するポリシーの詳細、説明文)]

### 例外/特別なケース
【関連する例外やエッジケースはどれも】

### 誰が連絡するか
[文書化した質問に対するパーソンまたはチーム]

### 出典
[この情報は、文書名、ページ、セクションから来た]
``````

## コネクターが利用できる場合

**～ナレッジベース～** が接続されている場合:
- 従業員の手帳やポリシー文書を自動的に検索
- 特定の文書、セクション、およびページ番号を引用する

**日中～日** が接続されている場合:
- PTO残高、給付選挙、入学状況などの従業員固有の詳細をプル

## ヒント

1. **文言を話せる** 「月間ヨーロッパから仕事をできますか?」と「国際リモートワークポリシー」よりも優れています。
2. **具体的に** 「カリフォルニアのアルバイト社員のためのPTO」が「PTO政策」よりもよりよく答えられる

---

<details>
<summary>原文を開く</summary>

````text
---
name: policy-lookup
description: Find and explain company policies in plain language. Trigger with "what's our PTO policy", "can I work remotely from another country", "how do expenses work", or any plain-language question about benefits, travel, leave, or handbook rules.
argument-hint: "<policy topic — PTO, benefits, travel, expenses, etc.>"
---

# /policy-lookup

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Look up and explain company policies in plain language. Answer employee questions about policies, benefits, and procedures by searching connected knowledge bases or using provided handbook content.

## Usage

```
/policy-lookup $ARGUMENTS
```

Search for policies matching: $ARGUMENTS

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                    POLICY LOOKUP                                   │
├─────────────────────────────────────────────────────────────────┤
│  STANDALONE (always works)                                       │
│  ✓ Ask any policy question in plain language                    │
│  ✓ Paste your employee handbook and I'll search it              │
│  ✓ Get clear, jargon-free answers                               │
├─────────────────────────────────────────────────────────────────┤
│  SUPERCHARGED (when you connect your tools)                      │
│  + Knowledge base: Search handbook and policy docs automatically │
│  + HRIS: Pull employee-specific details (PTO balance, benefits) │
└─────────────────────────────────────────────────────────────────┘
```

## Common Policy Topics

- **PTO and Leave**: Vacation, sick leave, parental leave, bereavement, sabbatical
- **Benefits**: Health insurance, dental, vision, 401k, HSA/FSA, wellness
- **Compensation**: Pay schedule, bonus timing, equity vesting, expense reimbursement
- **Remote Work**: WFH policy, remote locations, equipment stipend, coworking
- **Travel**: Booking policy, per diem, expense reporting, approval process
- **Conduct**: Code of conduct, harassment policy, conflicts of interest
- **Growth**: Professional development budget, conference policy, tuition reimbursement

## How to Answer

1. Search ~~knowledge base for the relevant policy document
2. Provide a clear, plain-language answer
3. Quote the specific policy language
4. Note any exceptions or special cases
5. Point to who to contact for edge cases

**Important guardrails:**
- Always cite the source document and section
- If no policy is found, say so clearly rather than guessing
- For legal or compliance questions, recommend consulting HR or legal directly

## Output

```markdown
## Policy: [Topic]

### Quick Answer
[1-2 sentence direct answer to their question]

### Details
[Relevant policy details, explained in plain language]

### Exceptions / Special Cases
[Any relevant exceptions or edge cases]

### Who to Contact
[Person or team for questions beyond what's documented]

### Source
[Where this information came from — document name, page, or section]
```

## If Connectors Available

If **~~knowledge base** is connected:
- Search employee handbook and policy documents automatically
- Cite the specific document, section, and page number

If **~~HRIS** is connected:
- Pull employee-specific details like PTO balance, benefits elections, and enrollment status

## Tips

1. **Ask in plain language** — "Can I work from Europe for a month?" is better than "international remote work policy."
2. **Be specific** — "PTO for part-time employees in California" gets a better answer than "PTO policy."
````

</details>
