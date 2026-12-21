# 最新の状態に更新する

[総合目次](../../../README.md) ｜ [日々の仕事の整理](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/productivity/skills/update/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`productivity/skills/update/SKILL.md`

## 定義情報

- 登録名　`update`
- 用途　タスクを同期し、現在の活動からメモリをリフレッシュします。プロジェクトトラッカーから新しい課題をTASKS.mdに引き出すとき、階段や上りタスクを試したり、未知の人々やプロジェクトのためのメモリギャップを埋めたり、チャットやメールで埋められたトルドをキャッチするために包括的なスキャンを実行したりするときに使用します。
- 引数の例　「[---


# コマンドの更新

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

タスクリストとメモリの電流を保ちます。 2つのモード:

- **デフォルト:** 外部ツールからタスクを同期し、階段項目をトライし、ギャップのメモリをチェック
- **'---** ディープスキャンチャット、メール、カレンダー、ドキュメント — フラグが見逃し、新しい思い出を提案

## 使い方

``````text
/productivity:update
/productivity:update --comprehensive
``````

## デフォルトモード

### 1. 負荷流れの状態

`TASKS.md` と `memory/` ディレクトリを読んでください。もし存在しなかった場合は、まず `/productivity:start` をお勧めします。

### 2. 外部ソースからのタスクを同期

利用可能なタスクソースをチェック:
- **プロジェクトトラッカー**(例:浅名、リニア、ジラ)(MCP対応)
- **GitHub の問題** (レポでなければ): `gh issue list --assignee=@me`

ソースがない場合は、ステップ3にスキップしてください。

**ユーザに割り当てられたタスクをフェッチする**(オープン/進行中)。TASKS.md と比較してください:

| 外部タスク | TASKS.md のマッチ? | 対応 |
|---------------|-----------------|--------|
| 発見、TASKS.mdでではなく | マッチなし | オファーを追加 |
| すでにTASKS.mdで発見 | タイトル(ファジー)によるマッチ | ツイート |
| TASKS.mdでは、外部ではない | マッチなし | 潜在的に階段として旗 |
| 外部に完全 | アクティブセクション | マークを付けるオファー |

diff を提示し、ユーザが add/complete を決定させます。

### 3. トライエイジの階段項目

TASKS.md とフラグでアクティブなタスクをレビュー:
- 過去の期限のあるタスク
- 30日以上有効にタスク
- 文脈のないタスク(人、プロジェクトなし)

マークは、それぞれ提示する? 再スケジュール? いつか移動?

### 4. 記憶ギャップのためのデコードのタスク

各タスクでは、すべてのエンティティティ(人、プロジェクト、頭字語、ツール、リンク)をデコードしようとします。

``````text
タスク: 「PSRをトッddにしたい:フェニックスブロッカーを送ろう」

解読:
- PSR → ✓ パイプラインステータスレポート(用語集)
- トード → ✓ トッド・マルティネス (人/)
- フェニックス → ? メモリにない
``````

ギャップがあるものの完全にデコードされた対を追跡します。

### 5. ガップスを埋める

未発表の用語集:
``````text
私は、私は、コンテキストを持たないタスクの用語を見つけました:

1. 「フェニックスブロック」 (Phoenix: "Send PSR to Todd re: フェニックスブロッカー")
   → フェニックスとは?

2. 「Maya」 (API デザインでマヤと同期)
   → メイヤとは?
``````

適切なメモリファイル(人/プロジェクト/、glossary.md)に回答を追加します。

### 6. キャプチャの充実

タスクは、メモリよりも豊富なコンテキストを頻繁に含んでいます。 抽出と更新:
- **リンク集** タスクから → プロジェクト/人ファイルに追加
- **ステータス変更**(「実行される」)→プロジェクトの状態を更新し、CLAUDE.mdから削除
- **関係性**(「マヤの提案に関するトッズサインオフ」) → 横向きの人々
- **デッドライン** → プロジェクトファイルに追加

### 7. レポート

``````text
更新完了:
- タスク:プロジェクトトラッカー(例:Asana)から+3、完了した1、2優先度の判定
- 記憶:満たされる2つのギャップ1のプロジェクトは豊かにしました
- すべてのタスクは、 ✓ をデコード
``````

## 包括的なモード( `--comprehensive` )

デフォルトモードのすべて、および最近の活動の深いスキャン。

### 余分ステップ: スキャン活動の源

利用可能なMCPソースからデータを収集:
- **チャット:** 最近のメッセージを検索し、アクティブなチャンネルを読み込みます
- **電子メール:** 送信されたメッセージを検索
- **ドキュメント:** 最近触ったドキュメントをリスト
- **カレンダー:** 最近のリスト+イベントの予定

### 余分なステップ: フラッグはTodosを欠かせていました

TASKS.md に対するアクティビティを比較します。追跡されていないサーフェスアクション項目:

``````text
## タスクを欠くことが可能

活動から、これらは、キャプチャされていないtodosのように見えます。

1. チャットから (Jan 18):
   「金曜日に更新されたモックアップをお送りします」
   → TASKS.md に追加?

2. 会議「フェニックススタンドアップ」(Jan 17):
   再発会議がなくても、フェニックスのタスクはアクティブにありません
   → 必要なものは?

3. 電子メール(Jan 16):
   「今週のAPIスペックを見直してみよう」
   → TASKS.md に追加?
``````

ユーザーが追加する場所を選ぶようにしましょう。

### 余分なステップ:新しい記憶を提案して下さい

メモリにない新しいエンティティティティを表面:

``````text
## 新規人(メモリにない)
| 名称 | 頻度: | 背景 |
|------|-----------|---------|
| マヤ・ロドリゲス | 12 の言及 | デザイン、UIレビュー |
| アレックス K | 8 言及 | APIに関するDM |

## 新規プロジェクト/トピックス
| 名称 | 頻度: | 背景 |
|------|-----------|---------|
| 星の光 | 15 言及 | ドキュメント、製品企画 |

## 提案されたクリーンアップ
- **Horizon プロジェクト** — 30日で言及なし。マークは完了?
``````

自信をもってグループ化。直接追加する、自信の低い商品。依頼された自信が低いもの。

## 補足

- ユーザーの確認なしでタスクや思い出を自動追加しないでください
- 外部のソースリンクは、利用可能なときに保存されます
- タスクタイトルにマッチするFuzzyは、マイナーなワーキングの違いを扱います
- 頻繁に実行する安全 — 新しい情報がある場合にのみ更新
- `--comprehensive` 常に対話的に実行

---

<details>
<summary>原文を開く</summary>

````text
---
name: update
description: Sync tasks and refresh memory from your current activity. Use when pulling new assignments from your project tracker into TASKS.md, triaging stale or overdue tasks, filling memory gaps for unknown people or projects, or running a comprehensive scan to catch todos buried in chat and email.
argument-hint: "[--comprehensive]"
---

# Update Command

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Keep your task list and memory current. Two modes:

- **Default:** Sync tasks from external tools, triage stale items, check memory for gaps
- **`--comprehensive`:** Deep scan chat, email, calendar, docs — flag missed todos and suggest new memories

## Usage

```bash
/productivity:update
/productivity:update --comprehensive
```

## Default Mode

### 1. Load Current State

Read `TASKS.md` and `memory/` directory. If they don't exist, suggest `/productivity:start` first.

### 2. Sync Tasks from External Sources

Check for available task sources:
- **Project tracker** (e.g. Asana, Linear, Jira) (if MCP available)
- **GitHub Issues** (if in a repo): `gh issue list --assignee=@me`

If no sources are available, skip to Step 3.

**Fetch tasks assigned to the user** (open/in-progress). Compare against TASKS.md:

| External task | TASKS.md match? | Action |
|---------------|-----------------|--------|
| Found, not in TASKS.md | No match | Offer to add |
| Found, already in TASKS.md | Match by title (fuzzy) | Skip |
| In TASKS.md, not in external | No match | Flag as potentially stale |
| Completed externally | In Active section | Offer to mark done |

Present diff and let user decide what to add/complete.

### 3. Triage Stale Items

Review Active tasks in TASKS.md and flag:
- Tasks with due dates in the past
- Tasks in Active for 30+ days
- Tasks with no context (no person, no project)

Present each for triage: Mark done? Reschedule? Move to Someday?

### 4. Decode Tasks for Memory Gaps

For each task, attempt to decode all entities (people, projects, acronyms, tools, links):

```
Task: "Send PSR to Todd re: Phoenix blockers"

Decode:
- PSR → ✓ Pipeline Status Report (in glossary)
- Todd → ✓ Todd Martinez (in people/)
- Phoenix → ? Not in memory
```

Track what's fully decoded vs. what has gaps.

### 5. Fill Gaps

Present unknown terms grouped:
```
I found terms in your tasks I don't have context for:

1. "Phoenix" (from: "Send PSR to Todd re: Phoenix blockers")
   → What's Phoenix?

2. "Maya" (from: "sync with Maya on API design")
   → Who is Maya?
```

Add answers to the appropriate memory files (people/, projects/, glossary.md).

### 6. Capture Enrichment

Tasks often contain richer context than memory. Extract and update:
- **Links** from tasks → add to project/people files
- **Status changes** ("launch done") → update project status, demote from CLAUDE.md
- **Relationships** ("Todd's sign-off on Maya's proposal") → cross-reference people
- **Deadlines** → add to project files

### 7. Report

```
Update complete:
- Tasks: +3 from project tracker (e.g. Asana), 1 completed, 2 triaged
- Memory: 2 gaps filled, 1 project enriched
- All tasks decoded ✓
```

## Comprehensive Mode (`--comprehensive`)

Everything in Default Mode, plus a deep scan of recent activity.

### Extra Step: Scan Activity Sources

Gather data from available MCP sources:
- **Chat:** Search recent messages, read active channels
- **Email:** Search sent messages
- **Documents:** List recently touched docs
- **Calendar:** List recent + upcoming events

### Extra Step: Flag Missed Todos

Compare activity against TASKS.md. Surface action items that aren't tracked:

```
## Possible Missing Tasks

From your activity, these look like todos you haven't captured:

1. From chat (Jan 18):
   "I'll send the updated mockups by Friday"
   → Add to TASKS.md?

2. From meeting "Phoenix Standup" (Jan 17):
   You have a recurring meeting but no Phoenix tasks active
   → Anything needed here?

3. From email (Jan 16):
   "I'll review the API spec this week"
   → Add to TASKS.md?
```

Let user pick which to add.

### Extra Step: Suggest New Memories

Surface new entities not in memory:

```
## New People (not in memory)
| Name | Frequency | Context |
|------|-----------|---------|
| Maya Rodriguez | 12 mentions | design, UI reviews |
| Alex K | 8 mentions | DMs about API |

## New Projects/Topics
| Name | Frequency | Context |
|------|-----------|---------|
| Starlight | 15 mentions | planning docs, product |

## Suggested Cleanup
- **Horizon project** — No mentions in 30 days. Mark completed?
```

Present grouped by confidence. High-confidence items offered to add directly; low-confidence items asked about.

## Notes

- Never auto-add tasks or memories without user confirmation
- External source links are preserved when available
- Fuzzy matching on task titles handles minor wording differences
- Safe to run frequently — only updates when there's new info
- `--comprehensive` always runs interactively
````

</details>
