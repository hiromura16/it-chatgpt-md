# タスクを管理する

[総合目次](../../../README.md) ｜ [日々の仕事の整理](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/productivity/skills/task-management/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`productivity/skills/task-management/SKILL.md`

## 定義情報

- 登録名　`task-management`
- 用途　共有した TASKS.md ファイルを使用して簡単なタスク管理。ユーザーが自分のタスクについて尋ねるときにこれを参照し、タスクを追加/完了したいか、コミットメントを追跡するのに役立ちます。
- 利用者による呼び出し　`false`


# タスク管理

タスクは、ユーザが編集できるファイルと、シンプルでシンプルな`TASKS.md`ファイルで追跡されます。

## ファイルの場所

**常に現在の作業ディレクトリに `TASKS.md` を使用します。**

- 存在する場合は、それを読み書きします。
- 存在しない場合は、以下のテンプレートで作成します。

## ダッシュボードセットアップ(初回実行)

タスクとメモリの管理にはビジュアルダッシュボードが利用できます。 **タスクとのやり取り:**

1. 現在の作業ディレクトリに `dashboard.html` が存在しているかどうかをチェックする
2. 未使用の場合、作業ディレクトリの`${CLAUDE_PLUGIN_ROOT}/skills/dashboard.html`からコピーしてください。
3. ユーザを入力: "ダッシュボードを追加しました。`/productivity:start`を実行してシステム全体を設定します。"

タスクボード:
- 同じ `TASKS.md` ファイルに読み書きする
- 自動保存の変更
- 外部変更の時計(CLI経由で編集したときに同期)
- タスクとセクションのドラッグアンドドロップ再オーダーをサポート

## フォーマットとテンプレート

新しい TASKS.md を作成するときは、このテンプレートを(例のないタスク)使用してください。

``````text
# タスク

## アクティブ

## 待たせます

## いつか

## ドネ
``````

タスク形式:
- `- [ ] **Task title** - context, for whom, due date`
- 追加の詳細のためのサブパンフレット
- 完了: `- [x] ~~Task~~ (date)`

## インターアクティブの使い方

**ユーザーが「私のプレートに何か」/「マイタスク」を尋ねるとき:**
- TASKS.md を読んで下さい
- セクションでアクティブと待機を要約
- 何かを上回るか、緊急に強調表示します

**ユーザーが「タスクを追加」と言ったとき/ "私に送金":**
- アクティブセクションに追加 `- [ ] **Task**` 形式
- 提供した(いつ、期限)の場合にはコンテキストを含める

**ユーザーが「Xで1つ」/ "finished X" と言ったとき:**
- タスクを探す
- 変更 `[ ]` へ `[x]`
- ストライクスルーを追加: `~~task~~`
- 完了日を追加
- ドネセクションに移動

**ユーザーが「待ち合わせしているもの」を尋ねるとき:**
- セクションで待機する
- 各アイテムが待ち受ける時間が

## コンベンション

- **ボールド** スキャンのタスクタイトル
- 誰かに約束をしているとき「人」のために含めて下さい
- 期限の「日付」を「追加」に含める
- 待ち物の「since [date]」を同梱
- 追加のコンテキストのためのサブブレット
- ドネセクションを1週間保存してから、古いアイテムをクリア

## タスクの抽出

ミーティングや会話をまとめると、抽出されたタスクを追加できます。
- ユーザが作ったコミット(「送信する」)
- それらに割り当てられたアクション項目
- フォローアップについて

確認なしで自動追加しないでください - 追加する前に尋ねます。

---

<details>
<summary>原文を開く</summary>

````text
---
name: task-management
description: Simple task management using a shared TASKS.md file. Reference this when the user asks about their tasks, wants to add/complete tasks, or needs help tracking commitments.
user-invocable: false
---

# Task Management

Tasks are tracked in a simple `TASKS.md` file that both you and the user can edit.

## File Location

**Always use `TASKS.md` in the current working directory.**

- If it exists, read/write to it
- If it doesn't exist, create it with the template below

## Dashboard Setup (First Run)

A visual dashboard is available for managing tasks and memory. **On first interaction with tasks:**

1. Check if `dashboard.html` exists in the current working directory
2. If not, copy it from `${CLAUDE_PLUGIN_ROOT}/skills/dashboard.html` to the current working directory
3. Inform the user: "I've added the dashboard. Run `/productivity:start` to set up the full system."

The task board:
- Reads and writes to the same `TASKS.md` file
- Auto-saves changes
- Watches for external changes (syncs when you edit via CLI)
- Supports drag-and-drop reordering of tasks and sections

## Format & Template

When creating a new TASKS.md, use this exact template (without example tasks):

```markdown
# Tasks

## Active

## Waiting On

## Someday

## Done
```

Task format:
- `- [ ] **Task title** - context, for whom, due date`
- Sub-bullets for additional details
- Completed: `- [x] ~~Task~~ (date)`

## How to Interact

**When user asks "what's on my plate" / "my tasks":**
- Read TASKS.md
- Summarize Active and Waiting On sections
- Highlight anything overdue or urgent

**When user says "add a task" / "remind me to":**
- Add to Active section with `- [ ] **Task**` format
- Include context if provided (who it's for, due date)

**When user says "done with X" / "finished X":**
- Find the task
- Change `[ ]` to `[x]`
- Add strikethrough: `~~task~~`
- Add completion date
- Move to Done section

**When user asks "what am I waiting on":**
- Read the Waiting On section
- Note how long each item has been waiting

## Conventions

- **Bold** the task title for scannability
- Include "for [person]" when it's a commitment to someone
- Include "due [date]" for deadlines
- Include "since [date]" for waiting items
- Sub-bullets for additional context
- Keep Done section for ~1 week, then clear old items

## Extracting Tasks

When summarizing meetings or conversations, offer to add extracted tasks:
- Commitments the user made ("I'll send that over")
- Action items assigned to them
- Follow-ups mentioned

Ask before adding - don't auto-add without confirmation.
````

</details>
