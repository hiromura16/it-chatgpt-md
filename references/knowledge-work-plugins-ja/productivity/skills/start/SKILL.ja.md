# 利用を始める

[総合目次](../../../README.md) ｜ [日々の仕事の整理](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/productivity/skills/start/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`productivity/skills/start/SKILL.md`

## 定義情報

- 登録名　`start`
- 用途　生産性システムを初期化し、ダッシュボードを開きます。プラグインを初めて設定するときに使用して、既存のタスクリストから作業メモリをブートストラップしたり、Todosで使うショートカット(ニックネーム、頭字語、プロジェクトコード名)をデコードするなど、既存のタスクリストから作業メモリをブートストラップします。


# コマンドの開始

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

タスクとメモリシステムを初期化し、統一されたダッシュボードを開きます。

## 手順

### 1. 検査の検査

作業ディレクトリのチェック:
- `TASKS.md` — タスクリスト
- `CLAUDE.md` — ワーキングメモリ
- `memory/` — ディープメモリディレクトリ
- `dashboard.html` — ビジュアルUI

### 2. 何が欠けているかを作成

**もし `TASKS.md` が存在しない場合:** 標準テンプレートで作成します(タスク管理スキルを参照してください)。現在の作業ディレクトリに置きます。

**`dashboard.html` が存在しない場合:** 作業ディレクトリの`${CLAUDE_PLUGIN_ROOT}/skills/dashboard.html`からコピーします。

**もし `CLAUDE.md` と `memory/` が存在しない場合:** ダッシュボードを開くと、メモリブートストラップワークフロー(以下を参照)を開始します。現在の作業ディレクトリにこれらを配置します。

### 3. ダッシュボードを開く

`open` または `xdg-open` は、Cowork では、エージェントが VM で実行され、シェルのオープンコマンドはユーザーのブラウザーに到達しません。代わりに、ユーザに「ダッシュボードは `dashboard.html` で準備されます。ファイルブラウザから起動するには開きます」と指示します。

### 4. ユーザーのオリエント

既に初期化されていた場合:
``````text
ダッシュボードが開きます。タスクとメモリは両方ロードされます。
- /productivity:update タスクを同期し、メモリをチェックする
- /productivity:update --すべての活動の深いスキャンのための包括的な
``````

メモリがまだブートストラップされていない場合、ステップ5を続けてください。

### 5. ブートストラップメモリ(初回のみ実行)

それでも、この場合は`CLAUDE.md`と`memory/`がまだ存在しません。

職場の言語の最高のソースは、ユーザーの実際のタスクリストです。 実際のタスク = 実際のショートカット。

**ユーザに尋ねる:**
``````text
どこであなたのTodosやタスクリストを保持しますか? これは次のことができます:
- ローカルファイル(例:TASKS.md、todo.txt)
- アプリ(例:浅名、リニア、平、調停、戸藤)
- ノートファイル

職場の不足を把握するために、タスクを使っています。
``````

**タスクリストにアクセスしたら:**

各タスク項目について、潜在的なショートハンドに対して分析します。
- ニックネームがなれる名前
- 頭字語または省略語
- プロジェクト参照またはコード名
- 内部条件または瓶ゴン

**各項目について、対話形式でデコードします。**

``````text
タスク: 「PSRをトッddにしたい:フェニックスブロッカーを送ろう」

私は私が理解していることを確認するために望むいくつかの用語を参照してください:

1. **PSR** - どのようなスタンドですか?
2. **トード** - 誰がトッディ? (フルネーム、ロール)
3. **フェニックス** - このプロジェクト名は? 何がですか?
``````

それぞれのタスクを続けて、未解読の条項だけを尋ねます。

### 6. 任意広範囲スキャン

タスクリストのデコード後、オファー:
``````text
メッセージ、メール、文書の包括的なスキャンをしたいですか?
これにより、作業中の人やプロジェクト、条件についてより豊かなコンテキストを構築できます。

または、後からコンテキストを追加して、持っているものに固執することができます。
``````

**包括的なスキャンを選択した場合:**

利用可能なMCPソースからデータを収集:
- **チャット:** 最近のメッセージ、チャンネル、DM
- **電子メール:** 送信メッセージ、受信者
- **ドキュメント:** 最近のドキュメント、コラボレーター
- **カレンダー:** 会議、出席者

人々の頭脳形成の構築、プロジェクト、および条件の発見。自信をもってグループ化した結果:
- **準備が整ったら**(自信が高い) — 直接追加するオファー
- **ニーズの明確化** — ユーザに尋ねる
- **低い頻度/不明** — 後で注意

### 7. メモリファイルを書く

集めたものから、次のものを作成します。

**CLAUDE.md** (作業メモリ、〜50-80行):
``````text
# メモリ

## メイト
[名前], [チーム] の [ロール] 。

## スタッフ
| スタッフ | 役割 |
|-----|------|
| **[ニックネーム]** | [フルネーム], [ロール] |

## 会員規約
| 用語集 | 意味する |
|------|---------|
| [匿名] | [展示会] |

## 作品紹介
| 名称 | 新着情報 |
|------|------|
| **[コード名]** | [説明] |

## 設定
- [参考文献]
``````

**memory/** ディレクトリ:
- `memory/glossary.md` — 完全なデコーダーリング(匿名、用語、ニックネーム、コードネーム)
- `memory/people/{name}.md` — 個々のプロフィール
- `memory/projects/{name}.md` — プロジェクトの詳細
- `memory/context/company.md` — チーム、ツール、プロセス

### 8. 報告書結果

``````text
生産性システムの準備:
- タスク: TASKS.md (X項目)
- メモリ:X人、X用語、Xプロジェクト
- ダッシュボード:ブラウザで開く

/productivity:update を使用して、現在のものを維持します(---comprehensive をディープスキャンに追加)。
``````

## 補足

- メモリが初期化されている場合は、ダッシュボードを開くだけです。
- ニックネームは重要 — 常に人が実際に参照している方法をキャプチャします
- ソースが利用できない場合は、それをスキップしてギャップに注意
- 自然会話を通して、自然に成長する記憶はブートストラップを背後から

---

<details>
<summary>原文を開く</summary>

````text
---
name: start
description: Initialize the productivity system and open the dashboard. Use when setting up the plugin for the first time, bootstrapping working memory from your existing task list, or decoding the shorthand (nicknames, acronyms, project codenames) you use in your todos.
---

# Start Command

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Initialize the task and memory systems, then open the unified dashboard.

## Instructions

### 1. Check What Exists

Check the working directory for:
- `TASKS.md` — task list
- `CLAUDE.md` — working memory
- `memory/` — deep memory directory
- `dashboard.html` — the visual UI

### 2. Create What's Missing

**If `TASKS.md` doesn't exist:** Create it with the standard template (see task-management skill). Place it in the current working directory.

**If `dashboard.html` doesn't exist:** Copy it from `${CLAUDE_PLUGIN_ROOT}/skills/dashboard.html` to the current working directory.

**If `CLAUDE.md` and `memory/` don't exist:** This is a fresh setup — after opening the dashboard, begin the memory bootstrap workflow (see below). Place these in the current working directory.

### 3. Open the Dashboard

Do NOT use `open` or `xdg-open` — in Cowork, the agent runs in a VM and shell open commands won't reach the user's browser. Instead, tell the user: "Dashboard is ready at `dashboard.html`. Open it from your file browser to get started."

### 4. Orient the User

If everything was already initialized:
```
Dashboard open. Your tasks and memory are both loaded.
- /productivity:update to sync tasks and check memory
- /productivity:update --comprehensive for a deep scan of all activity
```

If memory hasn't been bootstrapped yet, continue to step 5.

### 5. Bootstrap Memory (First Run Only)

Only do this if `CLAUDE.md` and `memory/` don't exist yet.

The best source of workplace language is the user's actual task list. Real tasks = real shorthand.

**Ask the user:**
```
Where do you keep your todos or task list? This could be:
- A local file (e.g., TASKS.md, todo.txt)
- An app (e.g. Asana, Linear, Jira, Notion, Todoist)
- A notes file

I'll use your tasks to learn your workplace shorthand.
```

**Once you have access to the task list:**

For each task item, analyze it for potential shorthand:
- Names that might be nicknames
- Acronyms or abbreviations
- Project references or codenames
- Internal terms or jargon

**For each item, decode it interactively:**

```
Task: "Send PSR to Todd re: Phoenix blockers"

I see some terms I want to make sure I understand:

1. **PSR** - What does this stand for?
2. **Todd** - Who is Todd? (full name, role)
3. **Phoenix** - Is this a project codename? What's it about?
```

Continue through each task, asking only about terms you haven't already decoded.

### 6. Optional Comprehensive Scan

After task list decoding, offer:
```
Do you want me to do a comprehensive scan of your messages, emails, and documents?
This takes longer but builds much richer context about the people, projects, and terms in your work.

Or we can stick with what we have and add context later.
```

**If they choose comprehensive scan:**

Gather data from available MCP sources:
- **Chat:** Recent messages, channels, DMs
- **Email:** Sent messages, recipients
- **Documents:** Recent docs, collaborators
- **Calendar:** Meetings, attendees

Build a braindump of people, projects, and terms found. Present findings grouped by confidence:
- **Ready to add** (high confidence) — offer to add directly
- **Needs clarification** — ask the user
- **Low frequency / unclear** — note for later

### 7. Write Memory Files

From everything gathered, create:

**CLAUDE.md** (working memory, ~50-80 lines):
```markdown
# Memory

## Me
[Name], [Role] on [Team].

## People
| Who | Role |
|-----|------|
| **[Nickname]** | [Full Name], [role] |

## Terms
| Term | Meaning |
|------|---------|
| [acronym] | [expansion] |

## Projects
| Name | What |
|------|------|
| **[Codename]** | [description] |

## Preferences
- [preferences discovered]
```

**memory/** directory:
- `memory/glossary.md` — full decoder ring (acronyms, terms, nicknames, codenames)
- `memory/people/{name}.md` — individual profiles
- `memory/projects/{name}.md` — project details
- `memory/context/company.md` — teams, tools, processes

### 8. Report Results

```
Productivity system ready:
- Tasks: TASKS.md (X items)
- Memory: X people, X terms, X projects
- Dashboard: open in browser

Use /productivity:update to keep things current (add --comprehensive for a deep scan).
```

## Notes

- If memory is already initialized, this just opens the dashboard
- Nicknames are critical — always capture how people are actually referred to
- If a source isn't available, skip it and note the gap
- Memory grows organically through natural conversation after bootstrap
````

</details>
