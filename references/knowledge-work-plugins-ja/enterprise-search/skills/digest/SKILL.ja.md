# 最新情報を要約する

[総合目次](../../../README.md) ｜ [社内横断検索](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/enterprise-search/skills/digest/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`enterprise-search/skills/digest/SKILL.md`

**スキル名**　`digest`

**説明**　接続済みの全情報源での活動を日次または週次でまとめる。休み明けに状況を把握する場合、一日の始めにメンションや対応事項を確認する場合、1週間の決定事項や文書の更新をプロジェクト別に振り返る場合に使う。

**引数の例**　`[--daily | --weekly | --since <date>]`

# ダイジェストコマンド

> 見慣れない仮の名称がある場合や、接続済みのツールを確認する場合は、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

接続済みの全情報源で最近の活動を調べ、重要事項が目に留まるように整理したダイジェストを作る。

## 手順

### 1. フラグを読み取る

利用者の入力から対象期間を決める。

- `--daily`　直近24時間。フラグを省略した場合の既定値。
- `--weekly`　直近7日間。

利用者は次のように任意の起点も指定できる。

- `--since yesterday`　昨日から
- `--since Monday`　月曜日から
- `--since 2025-01-20`　2025年1月20日から

### 2. 利用可能な情報源を確認する

検索コマンドと同じ方法で、MCPを通じて接続している情報源を特定する。

- **`~~chat`**　チャンネル、DM、メンション
- **`~~email`**　受信箱、送信済みメール、スレッド
- **`~~cloud storage`**　利用者に共有された最近変更のあった文書
- **`~~project tracker`**　割り当て、完了、コメントのあったタスク
- **`~~CRM`**　商談の更新、取引先に関する活動
- **`~~knowledge base`**　最近更新されたWikiページ

接続先がひとつもなければ、次のように利用者に案内する。

```
ダイジェストの作成には、少なくとも1つの情報源への接続が必要です。
MCP設定から ~~chat、~~email、~~cloud storage などのツールを追加してください。
```

### 3. 各情報源から活動を集める

**`~~chat`**

- 利用者へのメンションを含むメッセージ（`to:me`）を検索する。
- 利用者が参加しているチャンネルの最近の動きを確認する。
- 利用者が参加したスレッドを探す。
- 主要チャンネルの新着メッセージを特定する。

**`~~email`**

- 受信箱の最近のメールを検索する。
- 新しい返信のあるスレッドを特定する。
- 利用者宛ての依頼や質問が含まれるメールに印を付ける。

**`~~cloud storage`**

- 最近変更された文書や利用者に共有された文書を探す。
- 利用者が所有または共同編集する文書の新着コメントを記録する。

**`~~project tracker`**

- 利用者に割り当てられた新規または更新済みのタスク
- 利用者がフォローしていて、ほかの人が完了したタスク
- 利用者が関わるタスクへのコメント

**`~~CRM`**

- 商談ステージの変更
- 利用者が担当する取引先に新たに記録された活動
- 更新された連絡先や取引先

**`~~knowledge base`**

- 関連するコレクションで最近更新された文書
- ウォッチ対象の領域で新たに作成された文書

### 4. 重要な項目を特定する

集めたすべての活動から情報を抽出し、次のように分類する。

**対応事項**

- 利用者への直接の依頼（「〜できますか」「〜をお願いします」「@user」など）
- 割り当てられたタスクや期限が近いタスク
- 利用者からの回答を待っている質問
- レビューの依頼

**決定事項**

- スレッドやメールで出た結論
- 承認や却下
- 方針や方向性の変更

**メンション**

- 利用者にメンションした、または利用者について言及した箇所
- 利用者のプロジェクトや担当分野についての議論

**更新情報**

- 利用者がフォローするプロジェクトの状態の変化
- 利用者の担当分野に関係する文書の更新
- 利用者が完了を待っていた項目の完了

### 5. 話題ごとにまとめる

話題、プロジェクト、テーマごとにダイジェストを構成し、情報源をまたいで関連する活動をまとめる。

```
## プロジェクトAurora
- ~~chat：デザインレビューのスレッドが完結。チームは案Bを選択（#design、火曜日）
- ~~email：サラがフィードバックを反映した更新版の仕様書を送付（水曜日）
- ~~cloud storage：サラが「Aurora API仕様書 v3」を更新（水曜日）
- ~~project tracker：3件のタスクが進行中に移り、2件が完了

## 予算計画
- ~~email：財務チームが金曜日までに第2四半期の見通しを提出するよう依頼
- ~~chat：トッドが #finance でテンプレートを共有（月曜日）
- ~~cloud storage：「第2四半期予算テンプレート」があなたに共有された（月曜日）
```

### 6. ダイジェストの書式を整える

項目の関係が分かるように以下の形式で出力する。

```
# [日次・週次] ダイジェスト　[日付または期間]

確認した情報源　~~chat、~~email、~~cloud storage、[その他]

## 対応事項（X件）
- [ ] [対応事項1]　依頼者 [人物]、[情報源]（[日付]）
- [ ] [対応事項2]　依頼者 [人物]、[情報源]（[日付]）

## 決まったこと
- [決定事項1]　[背景]（[情報源]、[日付]）
- [決定事項2]　[背景]（[情報源]、[日付]）

## [話題・プロジェクト群1]
[出典を明記した活動の要約]

## [話題・プロジェクト群2]
[出典を明記した活動の要約]

## メンション
- [言及された経緯]　[情報源]（[日付]）

## 更新された文書
- [文書名]　[更新者、変更内容]（[日付]）
```

### 7. 利用できない情報源に対応する

情報源で障害が発生した、または接続できなかった場合は以下のように伝える。

```
注記　今回のダイジェストでは[情報源名]に接続できませんでした。
次の情報源を集計しました。[取得に成功した情報源の一覧]
```

ひとつの情報源で失敗しても、ダイジェストの作成を止めない。利用可能な情報源からできる限り充実したダイジェストを作る。

### 8. 件数をまとめる

最後に簡単な集計を添える。

```
---
対応事項 [X]件・決定事項 [Y]件・メンション [Z]件・文書の更新 [W]件
情報源 [N]件・対象期間 [期間]
```

## 注意点

- フラグの指定がなければ `--daily` を使う。
- 利用者の関心はどこで何が起きたかのうち、出来事そのものにある。情報源の枠を越えて話題・プロジェクトごとにまとめる。
- すぐに行動に移せる対応事項を必ず先頭に置く。
- 情報源をまたぐ重複を取り除く。`~~chat` とメールに同じ決定事項があれば1件にまとめる。
- 週次ダイジェストでは重要度を優先する。大事な点を際立たせ、重要度の低い情報は省く。
- 利用者が記憶の仕組み（CLAUDE.md）を使っていれば、人物名やプロジェクトへの言及が何を指すのかを読み解くのに活用する。
- リンクを開かなくても詳しく調べるべきか判断できるよう、各項目に十分な背景を添える。

---

<details>
<summary>原文を開く</summary>

````text
---
name: digest
description: Generate a daily or weekly digest of activity across all connected sources. Use when catching up after time away, starting the day and wanting a summary of mentions and action items, or reviewing a week's decisions and document updates grouped by project.
argument-hint: "[--daily | --weekly | --since <date>]"
---

# Digest Command

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Scan recent activity across all connected sources and generate a structured digest highlighting what matters.

## Instructions

### 1. Parse Flags

Determine the time window from the user's input:

- `--daily` — Last 24 hours (default if no flag specified)
- `--weekly` — Last 7 days

The user may also specify a custom range:
- `--since yesterday`
- `--since Monday`
- `--since 2025-01-20`

### 2. Check Available Sources

Identify which MCP sources are connected (same approach as the search command):

- **~~chat** — channels, DMs, mentions
- **~~email** — inbox, sent, threads
- **~~cloud storage** — recently modified docs shared with user
- **~~project tracker** — tasks assigned, completed, commented on
- **~~CRM** — opportunity updates, account activity
- **~~knowledge base** — recently updated wiki pages

If no sources are connected, guide the user:
```
To generate a digest, you'll need at least one source connected.
Check your MCP settings to add ~~chat, ~~email, ~~cloud storage, or other tools.
```

### 3. Gather Activity from Each Source

**~~chat:**
- Search for messages mentioning the user (`to:me`)
- Check channels the user is in for recent activity
- Look for threads the user participated in
- Identify new messages in key channels

**~~email:**
- Search recent inbox messages
- Identify threads with new replies
- Flag emails with action items or questions directed at the user

**~~cloud storage:**
- Find documents recently modified or shared with the user
- Note new comments on docs the user owns or collaborates on

**~~project tracker:**
- Tasks assigned to the user (new or updated)
- Tasks completed by others that the user follows
- Comments on tasks the user is involved with

**~~CRM:**
- Opportunity stage changes
- New activities logged on accounts the user owns
- Updated contacts or accounts

**~~knowledge base:**
- Recently updated documents in relevant collections
- New documents created in watched areas

### 4. Identify Key Items

From all gathered activity, extract and categorize:

**Action Items:**
- Direct requests made to the user ("Can you...", "Please...", "@user")
- Tasks assigned or due soon
- Questions awaiting the user's response
- Review requests

**Decisions:**
- Conclusions reached in threads or emails
- Approvals or rejections
- Policy or direction changes

**Mentions:**
- Times the user was mentioned or referenced
- Discussions about the user's projects or areas

**Updates:**
- Status changes on projects the user follows
- Document updates in the user's domain
- Completed items the user was waiting on

### 5. Group by Topic

Organize the digest by topic, project, or theme rather than by source. Merge related activity across sources:

```
## Project Aurora
- ~~chat: Design review thread concluded — team chose Option B (#design, Tuesday)
- ~~email: Sarah sent updated spec incorporating feedback (Wednesday)
- ~~cloud storage: "Aurora API Spec v3" updated by Sarah (Wednesday)
- ~~project tracker: 3 tasks moved to In Progress, 2 completed

## Budget Planning
- ~~email: Finance team requesting Q2 projections by Friday
- ~~chat: Todd shared template in #finance (Monday)
- ~~cloud storage: "Q2 Budget Template" shared with you (Monday)
```

### 6. Format the Digest

Structure the output clearly:

```
# [Daily/Weekly] Digest — [Date or Date Range]

Sources scanned: ~~chat, ~~email, ~~cloud storage, [others]

## Action Items (X items)
- [ ] [Action item 1] — from [person], [source] ([date])
- [ ] [Action item 2] — from [person], [source] ([date])

## Decisions Made
- [Decision 1] — [context] ([source], [date])
- [Decision 2] — [context] ([source], [date])

## [Topic/Project Group 1]
[Activity summary with source attribution]

## [Topic/Project Group 2]
[Activity summary with source attribution]

## Mentions
- [Mention context] — [source] ([date])

## Documents Updated
- [Doc name] — [who modified, what changed] ([date])
```

### 7. Handle Unavailable Sources

If any source fails or is unreachable:
```
Note: Could not reach [source name] for this digest.
The following sources were included: [list of successful sources].
```

Do not let one failed source prevent the digest from being generated. Produce the best digest possible from available sources.

### 8. Summary Stats

End with a quick summary:
```
---
[X] action items · [Y] decisions · [Z] mentions · [W] doc updates
Across [N] sources · Covering [time range]
```

## Notes

- Default to `--daily` if no flag is specified
- Group by topic/project, not by source — users care about what happened, not where it happened
- Action items should always be listed first — they are the most actionable part of a digest
- Deduplicate cross-source activity (same decision in ~~chat and email = one entry)
- For weekly digests, prioritize significance over completeness — highlight what matters, skip noise
- If the user has a memory system (CLAUDE.md), use it to decode people names and project references
- Include enough context in each item that the user can decide whether to dig deeper without clicking through
````

</details>
