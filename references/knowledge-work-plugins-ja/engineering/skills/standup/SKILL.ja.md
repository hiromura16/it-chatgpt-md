# 朝会の報告をまとめる

[総合目次](../../../README.md) ｜ [ソフトウェア開発](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/skills/standup/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`engineering/skills/standup/SKILL.md`

**識別子**　`standup`  
**用途**　直近の活動から朝会用の報告を作ります。毎日の朝会を準備するとき、昨日のコミット、PR、チケットの変動をまとめるとき、作業を「昨日・今日・進行を妨げる要因」の形に整理するとき、走り書きを共有できる報告に整えるときに使います。  
**引数**　[yesterday（昨日） | today（今日） | blockers（進行を妨げる要因）]

# /standup

> 見慣れないプレースホルダーがあるときや、接続済みのツールを確認したいときは、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

複数のツールから直近の活動をまとめ、朝会の報告を作成します。

## 仕組み

```
朝会

単独で常時利用できる機能
  ✓ 伝えられた作業内容を整理
  ✓ 毎日の朝会の形式にまとめる（昨日／今日／進行を妨げる要因）
  ✓ 簡潔に、具体的な行動が分かるように記載

ツール接続で加わる情報
  + ソース管理から直近のコミットとPR
  + プロジェクト管理からチケットの状態の変化
  + チャットから関係する議論と決定事項
  + CI/CDからビルドとデプロイの状況
```

## お知らせいただきたい情報

**方法A　自動で取得する**  
ツールを接続済みなら `/standup` と入力するだけで自動収集します。

**方法B　作業内容を伝える**  
「認証の移行を進め、PRを3件レビューしました。APIのレート制限の問題で作業が止まっています。」

## 出力

```markdown
## 朝会　[日付]

### 昨日
- [完了事項。該当する場合はチケットの参照先を付ける]
- [完了事項]

### 今日
- [予定とチケットの参照先]
- [予定]

### 進行を妨げる要因
- [障害となっていること、背景、支援できる人]
```

## コネクターが使える場合

**ソース管理**（`~~source control`）を接続している場合

- 直近のコミットや、作成・レビュー・マージしたPRを取得します。
- コード変更の概要をまとめます。

**プロジェクト管理**（`~~project tracker`）を接続している場合

- 「進行中」「完了」に移動したチケットを取得します。
- 今後のスプリントの項目を表示します。

**チャット**（`~~chat`）を接続している場合

- 関係する議論や決定事項を探します。
- 自分が返信する必要のあるスレッドに印を付けます。

## 依頼のコツ

1. **毎朝実行する。** 習慣にすれば、朝会の直前に慌ててメモを探す手間を省けます。
2. **背景を添える。** 報告案ができたら、進行を妨げる要因や優先度の細かい事情を補ってください。
3. **共有先の形式を指定する。** Slack、メール、チームの朝会用ツールの形式に整えるよう頼んでください。

---

<details>
<summary>原文を開く</summary>

````text
---
name: standup
description: Generate a standup update from recent activity. Use when preparing for daily standup, summarizing yesterday's commits and PRs and ticket moves, formatting work into yesterday/today/blockers, or structuring a few rough notes into a shareable update.
argument-hint: "[yesterday | today | blockers]"
---

# /standup

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Generate a standup update by pulling together recent activity across your tools.

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                        STANDUP                                    │
├─────────────────────────────────────────────────────────────────┤
│  STANDALONE (always works)                                       │
│  ✓ Tell me what you worked on and I'll structure it             │
│  ✓ Format for daily standup (yesterday / today / blockers)      │
│  ✓ Keep it concise and action-oriented                          │
├─────────────────────────────────────────────────────────────────┤
│  SUPERCHARGED (when you connect your tools)                      │
│  + Source control: Recent commits and PRs                        │
│  + Project tracker: Ticket status changes                        │
│  + Chat: Relevant discussions and decisions                      │
│  + CI/CD: Build and deploy status                                │
└─────────────────────────────────────────────────────────────────┘
```

## What I Need From You

**Option A: Let me pull it**
If your tools are connected, just say `/standup` and I'll gather everything automatically.

**Option B: Tell me what you did**
"Worked on the auth migration, reviewed 3 PRs, got blocked on the API rate limiting issue."

## Output

```markdown
## Standup — [Date]

### Yesterday
- [Completed item with ticket reference if available]
- [Completed item]

### Today
- [Planned item with ticket reference]
- [Planned item]

### Blockers
- [Blocker with context and who can help]
```

## If Connectors Available

If **~~source control** is connected:
- Pull recent commits and PRs (opened, reviewed, merged)
- Summarize code changes at a high level

If **~~project tracker** is connected:
- Pull tickets moved to "in progress" or "done"
- Show upcoming sprint items

If **~~chat** is connected:
- Scan for relevant discussions and decisions
- Flag threads needing your response

## Tips

1. **Run it every morning** — Build a habit and never scramble for standup notes.
2. **Add context** — After I generate, add any nuance about blockers or priorities.
3. **Share format** — Ask me to format for Slack, email, or your team's standup tool.
````

</details>
