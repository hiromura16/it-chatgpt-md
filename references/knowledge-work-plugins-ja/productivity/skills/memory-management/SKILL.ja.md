# 記憶と前提情報を管理する

[総合目次](../../../README.md) ｜ [日々の仕事の整理](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/productivity/skills/memory-management/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`productivity/skills/memory-management/SKILL.md`

## 定義情報

- 登録名　`memory-management`
- 用途　Claudeを真の職場の共同作業者とする2層のメモリシステム。 ショートハンド、頭字語、ニックネーム、内部言語をデコードし、Claudeは同僚のような要求を理解しています。 CLAUDE.mdは、完全な知識ベースのためのメモリ、メモリ/ディレクトリの作業に使用されます。
- 利用者による呼び出し　`false`


# メモリ管理

メモリは職場の共同作業者をクローデします。

## ゴール

短い手が理解に変える:

``````text
ユーザ: 「OracleのPSRをするために、フォークトッド」
              ↓ Claudeデコード
「Ask Todd Martinez(ファイナンスリード)」がパイプラインステータスレポートを準備
 Oracle Systemsの取引($2.3M、Q2を閉じる)
``````

メモリがなければ、その要求は意味がありません。メモリでは、Claudeは知っています:
- **トーダー** → トード・マルティネス、ファイナンスリード、Slackを好む
- **PSR** → パイプラインステータスレポート(週刊販売文書)
- **オルタクル** → Oracle Systemsの取引、会社ではなく

## 建築設計

``````text
CLAUDE.md ← 熱いキャッシュ (～30人、共通語)
memory/
  glossary.md ← フルデコーダーリング(エバーシング)
  人/ ← プロフィールを完成させる
  プロジェクト/ ← プロジェクト詳細
  コンテキスト/ ← 会社、チーム、ツール
``````

**CLAUDE.md (ホットキャッシュ):**
- 一番のやりとりで30人以上
- ～30 最も一般的な頭字語/用語
- 活動的なプロジェクト (5-15)
- あなたの好み
- **目標:毎日解読の必要性の90%を覆って下さい**

**記憶/glossary.md (完全な用語集):**
- 完全なデコーダーリング - すべてのすべての用語
- CLAUDE.md にないものを検索
- 不精に成長することができます

**メモリ/人、プロジェクト/コンテキスト/:**
- 実行に必要な十分な詳細
- 完全なプロフィール、歴史、文脈

## 探査フロー

``````text
ユーザ: 「フェニックスのPSRについて、フォークトッド」

1. CLAUDE.md チェック (hot cache)
   → トード? ✓ トッド・マルティネス、ファイナンス
   → PSR? ✓ パイプラインステータスレポート
   → フェニックス? ✓ DBマイグレーションプロジェクト

2. 見つからなかった場合 → 検索メモリ/glossary.md
   → 完全な用語集は皆/あらゆることを持っています

3. 未発見の場合 → ユーザに問い合わせる
   → 「Xとはどういう意味ですか?記憶する」
``````

メモリ/で無制限のスケールをサポートしながら、この階層アプローチはCLAUDE.mdのリーン(〜100行)を維持します。

## ファイルの場所

- **働く記憶:** `CLAUDE.md` 現在の作業ディレクトリに
- **深い記憶:** `memory/` サブディレクトリ

## ワーキング・メモリのフォーマット(CLAUDE.md)

コンパクト化にテーブルを使用。対象は～50-80行の合計です。

``````text
# メモリ

## メイト
[名前], [チーム] の [ロール]. [私が何をするかについて1つの文]

## スタッフ
| スタッフ | 役割 |
|-----|------|
| **トード** | トード・マルティネス、ファイナンス・リード |
| **サラ** | サラ・チェン、エンジニアリング(プラットフォーム) |
| **グレッグ** | グレッグ・ウィルソン(販売) |
→ 完全なリスト: メモリ/用語集.md、プロファイル: メモリ/人/

## 会員規約
| 用語集 | 意味する |
|------|---------|
| PSR | パイプラインステータスレポート |
| P0 | すべてを優先する |
| スタンドアップ | 日替わり午前9時同期 |
→完全なglossary:記憶/glossary.md

## 作品紹介
| 名称 | 新着情報 |
|------|------|
| **フェニックス** | DBマイグレーション、Q2ローンチ |
| **オリゾン** | モバイルアプリの再設計 |
→ 内容:メモリ/プロジェクト/

## 設定
- バッファ付き25分ミーティング
- Async-first、Slack はメールを上回る
- 金曜日の午後の会議なし
``````

## ディープ・メモリ形式(メモリー/)

**memory/glossary.md** - デコーダーリング:
``````text
# 用語集

作業場の短縮、頭字語、内部言語。

## 頭文字
| 用語集 | 意味する | 背景 |
|------|---------|---------|
| PSR | パイプラインステータスレポート | 週刊販売のdoc |
| OKR | 目的と主な結果 | 四半期計画 |
| P0/P1/P2 | 優先レベル | P0 = すべてをドロップする |

## 内部条件
| 用語集 | 意味する |
|------|---------|
| スタンドアップ | #engineering で毎日 9am が同期 |
| 移行 | プロジェクトフェニックスデータベースの作業 |
| 発送 | 生産への展開 |
| エスカレート | リーダーシップのループ |

## ニックネーム → フルネーム
| ニックネーム: ニックネーム | スタッフ |
|----------|--------|
| トード | トード・マルティネス(ファイナンス) |
| T | トード・マルティネス |

## プロジェクトコード名
| 郵便番号 | 作品紹介 |
|----------|---------|
| フェニックス | データベースの移行 |
| オリゾン | 新しいモバイルアプリ |
``````

**メモリ/人/{name}.md:**
``````text
# トード・マルティネス

**別名で知られている:** トード, T
**役割:** 財務リード
**チーム:** 財務
**レポート:** CFO(マイケル・チェン)

## コミュニケーション
- プレハブ Slack DM
- 速い応答、非常に直接
- 朝のベストタイム

## 背景
- PSRや財務報告をすべて処理
- 取引承認のための主要な連絡先 $500k
- 予測販売に密接に取り組みます

## 補足
- キューブファン、野球を話しているような
``````

**メモリ/プロジェクト/{name}.md:**
``````text
# プロジェクトフェニックス

**コード名:** フェニックス
**とも呼ばれる:** 「移行」
**ステータス:** アクティブ、Q2の起動

## 何が
OracleからPostgreSQLへのデータベース移行

## 主人公
- サラ - テックリード
- 予算の所有者
- グレッグ - 株式(販売影響)

## 背景
$1.2M予算、6ヶ月のタイムライン。 Horizonプロジェクトのための重要なパス。
``````

**メモリ/コンテキスト/company.md:**
``````text
# 会社のコンテキスト

## ツールとシステム
| ツール | 用途 | 社内名 |
|------|----------|---------------|
| Slack | コミュニケーション | - |
| Asana | エンジニアリングタスク | - |
| Salesforce | CRM | 「SF」または「CRM」 |
| Notion | Docs/wiki | - |

## チーム
| チームメンバー | 彼らが何をするか | 主要人物 |
|------|--------------|------------|
| プラットフォーム | インフラ | サラ (lead) |
| 財務・業績 | お金のもの | トード (lead) |
| 営業 | 返品について | グレッグ |

## プロセス
| プロセス | 意味とは |
|---------|---------------|
| 週単位同期 | 月曜日 10am オールハンド |
| 船舶レビュー | 木曜日の承認をデプロイ |
``````

## インターアクティブの使い方

### ユーザ入力のデコード(ティアドルックアップ)

**常に** リクエストを操作する前にショートハンドをデコードします。

``````text
1. CLAUDE.md(ホットキャッシュ)→ 最初にチェックし、90%のケースをカバー
2. メモリ/glossary.md → 熱いキャッシュでなければ完全な用語集
3. 必要に応じて、メモリ/人/プロジェクト/ → 豊富な詳細
4. ユーザに尋ねる → 未知の用語? それを学ぶ.
``````

事例:
``````text
ユーザ: 「OracleのPSRをするために、フォークトッド」

CLAUDE.md の検索:
  「トッド」→「トッド・マルティネス」、ファイナンス ✓
  「PSR」→「パイプラインステータスレポート」 ○
  "oracle" → (ホットキャッシュではない場合)

メモリ/用語集.md の検索:
  「oracle」→ Oracle Systemsの取引($2.3M) ○

今、Claudeは完全なコンテキストで機能することができます。
``````

### メモリの追加

ユーザーが「これを思い出させる」か「X は Y を意味します」と言ったとき:

1. **用語集アイテム**(匿名、用語、要約):
   - メモリ/用語集に追加します。md
   - 頻繁に使用される場合、CLAUDE.mdの速い用語集にを加えて下さい

2. **人:**
   - 作成/更新メモリ/人/{name}.md
   - 重要な場合は、CLAUDE.mdキーパープルに追加します
   - **ニックネームのキャプチャ** - 解読のための重要な

3. **プロジェクト:**
   - 作成/更新メモリ/プロジェクト/{name}.md
   - 現在の場合は、CLAUDE.md Active Projectsに追加します
   - **コード名をキャプチャする** - 「フェニックス」、「マイグレーション」など

4. **設定:** CLAUDE.md の設定セクションに追加

### 記憶を呼び起こす

ユーザーが「X」または「Xの意味とは」を尋ねるとき:

1. CLAUDE.md を最初にチェック
2. メモリー/詳細を確認できます
3. 見つからなかった場合、「まだXが何を意味するのかわからない」。教えてもらえますか?

### 進歩的なディスクロージャー

1. あらゆる要求の速いparsingのためのCLAUDE.mdを荷を積んで下さい
2. 実行のための完全なコンテキストが必要な場合は、メモリに飛び込む
3. 例:PSRについてトッズするメールをドラフトする
   - CLAUDE.md は Todd = Todd Martinez, PSR = Pipeline Status Report を教えてくれます。
   - memory/people/todd-martinez.md Slack を好むと、直接

## ブーツトラップ

利用条件 `/productivity:start` チャット、カレンダー、メール、ドキュメントをスキャンして初期化します。 人々、プロジェクトを抽出し、用語集の構築を開始します。

## コンベンション

- **ボールド** スキャンの可否に関するCLAUDE.mdの用語
- CLAUDE.md を 100 行 (「30」ルール) で保持する
- ファイル名: アンダーケース, ハイフン ( `todd-martinez.md` , `project-phoenix.md` )
- ニックネームと名前を常にキャプチャ
- 簡単なルックアップのための用語集テーブル
- よく使うと、CLAUDE.mdに宣伝します。
- 何かが階段を上がるとき、それを記憶にだけ払い戻して下さい/

## どこへ行くべきか

| 種類 | CLAUDE.md (ホットキャッシュ) | メモリ/(フルストレージ) |
|------|----------------------|------------------------|
| スタッフ | トップ〜30頻繁に連絡先 | 用語集.md + 人/{name}.md |
| Acronym/term | ～30 最も一般的な | glossary.md (完全なリスト) |
| 作品紹介 | アクティブプロジェクトのみ | 用語集.md + プロジェクト/{name}.md |
| ニックネーム: ニックネーム | 主人公がトップ30を望む | glossary.md (すべてのニックネーム) |
| 会社の文脈 | クイックリファレンスのみ | context/company.md |
| 設定 | すべての好み | - |
| Historical/stale | 削除 | ✓ メモリに保管する/ |

## プロモーション・プロモーション

**CLAUDE.md に次のとき推進します。**
- 頻繁に利用する用語/人
- 活動的な仕事の一部です

**メモリにのみデモ/:**
- プロジェクト完了
- 連絡が不在
- まれに使用される言葉

新しく、関連性のある CLAUDE.md を保持します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: memory-management
description: Two-tier memory system that makes Claude a true workplace collaborator. Decodes shorthand, acronyms, nicknames, and internal language so Claude understands requests like a colleague would. CLAUDE.md for working memory, memory/ directory for the full knowledge base.
user-invocable: false
---

# Memory Management

Memory makes Claude your workplace collaborator - someone who speaks your internal language.

## The Goal

Transform shorthand into understanding:

```
User: "ask todd to do the PSR for oracle"
              ↓ Claude decodes
"Ask Todd Martinez (Finance lead) to prepare the Pipeline Status Report
 for the Oracle Systems deal ($2.3M, closing Q2)"
```

Without memory, that request is meaningless. With memory, Claude knows:
- **todd** → Todd Martinez, Finance lead, prefers Slack
- **PSR** → Pipeline Status Report (weekly sales doc)
- **oracle** → Oracle Systems deal, not the company

## Architecture

```
CLAUDE.md          ← Hot cache (~30 people, common terms)
memory/
  glossary.md      ← Full decoder ring (everything)
  people/          ← Complete profiles
  projects/        ← Project details
  context/         ← Company, teams, tools
```

**CLAUDE.md (Hot Cache):**
- Top ~30 people you interact with most
- ~30 most common acronyms/terms
- Active projects (5-15)
- Your preferences
- **Goal: Cover 90% of daily decoding needs**

**memory/glossary.md (Full Glossary):**
- Complete decoder ring - everyone, every term
- Searched when something isn't in CLAUDE.md
- Can grow indefinitely

**memory/people/, projects/, context/:**
- Rich detail when needed for execution
- Full profiles, history, context

## Lookup Flow

```
User: "ask todd about the PSR for phoenix"

1. Check CLAUDE.md (hot cache)
   → Todd? ✓ Todd Martinez, Finance
   → PSR? ✓ Pipeline Status Report
   → Phoenix? ✓ DB migration project

2. If not found → search memory/glossary.md
   → Full glossary has everyone/everything

3. If still not found → ask user
   → "What does X mean? I'll remember it."
```

This tiered approach keeps CLAUDE.md lean (~100 lines) while supporting unlimited scale in memory/.

## File Locations

- **Working memory:** `CLAUDE.md` in current working directory
- **Deep memory:** `memory/` subdirectory

## Working Memory Format (CLAUDE.md)

Use tables for compactness. Target ~50-80 lines total.

```markdown
# Memory

## Me
[Name], [Role] on [Team]. [One sentence about what I do.]

## People
| Who | Role |
|-----|------|
| **Todd** | Todd Martinez, Finance lead |
| **Sarah** | Sarah Chen, Engineering (Platform) |
| **Greg** | Greg Wilson, Sales |
→ Full list: memory/glossary.md, profiles: memory/people/

## Terms
| Term | Meaning |
|------|---------|
| PSR | Pipeline Status Report |
| P0 | Drop everything priority |
| standup | Daily 9am sync |
→ Full glossary: memory/glossary.md

## Projects
| Name | What |
|------|------|
| **Phoenix** | DB migration, Q2 launch |
| **Horizon** | Mobile app redesign |
→ Details: memory/projects/

## Preferences
- 25-min meetings with buffers
- Async-first, Slack over email
- No meetings Friday afternoons
```

## Deep Memory Format (memory/)

**memory/glossary.md** - The decoder ring:
```markdown
# Glossary

Workplace shorthand, acronyms, and internal language.

## Acronyms
| Term | Meaning | Context |
|------|---------|---------|
| PSR | Pipeline Status Report | Weekly sales doc |
| OKR | Objectives & Key Results | Quarterly planning |
| P0/P1/P2 | Priority levels | P0 = drop everything |

## Internal Terms
| Term | Meaning |
|------|---------|
| standup | Daily 9am sync in #engineering |
| the migration | Project Phoenix database work |
| ship it | Deploy to production |
| escalate | Loop in leadership |

## Nicknames → Full Names
| Nickname | Person |
|----------|--------|
| Todd | Todd Martinez (Finance) |
| T | Also Todd Martinez |

## Project Codenames
| Codename | Project |
|----------|---------|
| Phoenix | Database migration |
| Horizon | New mobile app |
```

**memory/people/{name}.md:**
```markdown
# Todd Martinez

**Also known as:** Todd, T
**Role:** Finance Lead
**Team:** Finance
**Reports to:** CFO (Michael Chen)

## Communication
- Prefers Slack DM
- Quick responses, very direct
- Best time: mornings

## Context
- Handles all PSRs and financial reporting
- Key contact for deal approvals over $500k
- Works closely with Sales on forecasting

## Notes
- Cubs fan, likes talking baseball
```

**memory/projects/{name}.md:**
```markdown
# Project Phoenix

**Codename:** Phoenix
**Also called:** "the migration"
**Status:** Active, launching Q2

## What It Is
Database migration from legacy Oracle to PostgreSQL.

## Key People
- Sarah - tech lead
- Todd - budget owner
- Greg - stakeholder (sales impact)

## Context
$1.2M budget, 6-month timeline. Critical path for Horizon project.
```

**memory/context/company.md:**
```markdown
# Company Context

## Tools & Systems
| Tool | Used for | Internal name |
|------|----------|---------------|
| Slack | Communication | - |
| Asana | Engineering tasks | - |
| Salesforce | CRM | "SF" or "the CRM" |
| Notion | Docs/wiki | - |

## Teams
| Team | What they do | Key people |
|------|--------------|------------|
| Platform | Infrastructure | Sarah (lead) |
| Finance | Money stuff | Todd (lead) |
| Sales | Revenue | Greg |

## Processes
| Process | What it means |
|---------|---------------|
| Weekly sync | Monday 10am all-hands |
| Ship review | Thursday deploy approval |
```

## How to Interact

### Decoding User Input (Tiered Lookup)

**Always** decode shorthand before acting on requests:

```
1. CLAUDE.md (hot cache)     → Check first, covers 90% of cases
2. memory/glossary.md        → Full glossary if not in hot cache
3. memory/people/, projects/ → Rich detail when needed
4. Ask user                  → Unknown term? Learn it.
```

Example:
```
User: "ask todd to do the PSR for oracle"

CLAUDE.md lookup:
  "todd" → Todd Martinez, Finance ✓
  "PSR" → Pipeline Status Report ✓
  "oracle" → (not in hot cache)

memory/glossary.md lookup:
  "oracle" → Oracle Systems deal ($2.3M) ✓

Now Claude can act with full context.
```

### Adding Memory

When user says "remember this" or "X means Y":

1. **Glossary items** (acronyms, terms, shorthand):
   - Add to memory/glossary.md
   - If frequently used, add to CLAUDE.md Quick Glossary

2. **People:**
   - Create/update memory/people/{name}.md
   - Add to CLAUDE.md Key People if important
   - **Capture nicknames** - critical for decoding

3. **Projects:**
   - Create/update memory/projects/{name}.md
   - Add to CLAUDE.md Active Projects if current
   - **Capture codenames** - "Phoenix", "the migration", etc.

4. **Preferences:** Add to CLAUDE.md Preferences section

### Recalling Memory

When user asks "who is X" or "what does X mean":

1. Check CLAUDE.md first
2. Check memory/ for full detail
3. If not found: "I don't know what X means yet. Can you tell me?"

### Progressive Disclosure

1. Load CLAUDE.md for quick parsing of any request
2. Dive into memory/ when you need full context for execution
3. Example: drafting an email to todd about the PSR
   - CLAUDE.md tells you Todd = Todd Martinez, PSR = Pipeline Status Report
   - memory/people/todd-martinez.md tells you he prefers Slack, is direct

## Bootstrapping

Use `/productivity:start` to initialize by scanning your chat, calendar, email, and documents. Extracts people, projects, and starts building the glossary.

## Conventions

- **Bold** terms in CLAUDE.md for scannability
- Keep CLAUDE.md under ~100 lines (the "hot 30" rule)
- Filenames: lowercase, hyphens (`todd-martinez.md`, `project-phoenix.md`)
- Always capture nicknames and alternate names
- Glossary tables for easy lookup
- When something's used frequently, promote it to CLAUDE.md
- When something goes stale, demote it to memory/ only

## What Goes Where

| Type | CLAUDE.md (Hot Cache) | memory/ (Full Storage) |
|------|----------------------|------------------------|
| Person | Top ~30 frequent contacts | glossary.md + people/{name}.md |
| Acronym/term | ~30 most common | glossary.md (complete list) |
| Project | Active projects only | glossary.md + projects/{name}.md |
| Nickname | In Key People if top 30 | glossary.md (all nicknames) |
| Company context | Quick reference only | context/company.md |
| Preferences | All preferences | - |
| Historical/stale | ✗ Remove | ✓ Keep in memory/ |

## Promotion / Demotion

**Promote to CLAUDE.md when:**
- You use a term/person frequently
- It's part of active work

**Demote to memory/ only when:**
- Project completed
- Person no longer frequent contact
- Term rarely used

This keeps CLAUDE.md fresh and relevant.
````

</details>
