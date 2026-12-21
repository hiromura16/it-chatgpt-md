# 解決策をFAQ記事にする

[総合目次](../../../README.md) ｜ [顧客サポート](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/skills/kb-article/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`customer-support/skills/kb-article/SKILL.md`

## 定義情報

- 登録名　`kb-article`
- 用途　解決された問題や一般的な質問から知識ベース記事をドラフトします。チケットの解決がセルフサービスのために文書化される価値があるとき、同じ質問は、今後の作業状況、掲載すべき問題、または既知の問題が顧客に伝えられるべきであるときに使用します。
- 引数の例　"<resolved issue or ticket>"


# /kb-article

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

解決されたサポートの問題、一般的な質問、または文書化された回避策から公開準備の知識ベース記事をドラフトします。検索可能性とセルフサービスのコンテンツの構造。

## 使い方

``````text
/kb-article <resolved issue, ticket reference, or topic description>
``````

例
- `/kb-article Okta で SSO を設定する方法 — 先月 3 人の顧客のためにこれを解決しました`
- `/kb-article チケット #4521 — 10k行を超えるデータをエクスポートできませんでした`
- `/kb-article 一般的な質問: webhook 通知を設定する方法`
- `/kb-article 既知の問題:Safari 16でロードされていないダッシュボードチャート`

## 作業の流れ

### 1. 源材料を知って下さい

入力をパースして識別します。

- **問題は?** 原題、質問、エラー
- **ソリューションとは?** 解決、回避策、または回答
- **誰がこの影響をしますか?** ユーザタイプ、プランレベル、設定
- **こんなに共通するの?** ワンオフ・再発問題
- **どの記事タイプが最適ですか。** ハウツー、トラブルシューティング、FAQ、既知の問題、または参照(記事の種類は下記を参照)

チケットの参照が提供される場合は、完全なコンテキストを調べます。

- **～サポートプラットフォーム** : チケットのスレッド、解像度、内部のメモをプルする
- **～ナレッジベース～** : 類似記事が既に存在するかどうか確認 (更新 vs. 新規作成)
- **～プロジェクトトラッカー** : 関連するバグや機能リクエストがある場合にチェック

### 2. 投稿を破棄

以下の記事構造、書式規格、検索性ベストプラクティスを使用して:

- 選択した記事タイプ(ハウツー、トラブルシューティング、FAQ、既知の問題、または参照)のテンプレートに従ってください
- 検索性ベストプラクティスを適用します。: 顧客言語のタイトル、プレーンランスの開口部文、正確なエラーメッセージ、一般的な同義語
- スキャン可能に保って下さい:ヘッダー、数られたステップ、短い段落

### 3. 論文の生成

メタデータでドラフトを提示する:

``````text
## KB 記事のドラフト

**タイトル:** [タイトル]
**タイプ:** [How-to/トラブルシューティング/FAQ/既知の問題/参照]
**カテゴリー:** [製品領域またはトピック]
**投稿ナビゲーション** [検索タグ]
**聴衆:** [全ユーザー/管理者/開発者/特定プラン]

---

[記事全体 — 適切なテンプレートを使用して、以下の]

---

### 出版ノート
- **出典** [チケット番号、顧客会話、社内ディスカッション]
- **更新する記事を既存の:** [既存のコンテンツに重複する場合]
- **以下から必要なレビュー:** [技術精度が検証する必要がある場合、中小企業またはチーム]
- **提案されたレビュー日付:** [精度を見直した場合]
``````

### 4. 次のステップを提供して下さい

投稿記事を生成した後:
- 「似ている記事が既に存在するかどうかを調べるにはどうすればよいですか? ~~knowledge ベース?
- 「異なる聴衆のために技術深度を調整したいですか?」
- 「同人誌を起草したい(例、このトラブルシューティングガイドで行く方法)?」
- 「技術詳細を加えて内部のみのバージョンを作成したいですか?

---

## 構造と規格の書式

### ユニバーサル記事要素

KBの記事には、次の記事が含まれます。

1. **件名** : クリア、検索可能、結果や問題について説明(内部のjargonではありません)
2. **概要**: 1-2 文の解説は、この記事がカバーしているものと誰が何をしているのか
3. **ボディ** : 構造化されたコンテンツは、記事タイプに適しています
4. **関連する記事** : 関連する仲間のコンテンツへのリンク
5. **メタデータ** : 更新日、タグ、オーディエンス

### ルールのフォーマット

- **ヘッダー(H2、H3)を使う** コンテンツをスキャン可能なセクションに分割する
- **番号付きリストを使用する** 順次の手順
- **箇条書きリストを使用する** 必須項目以外の項目の場合
- **太字で使う** UI要素名、キー用語、重点的事項
- **コードブロックを使用する** コマンド、API 呼び出し、エラーメッセージ、設定値
- **テーブルを使う** 比較、オプション、参照データ
- **コールアウト/ノートを使用する** 警告、ヒント、重要な洞窟
- **段落を短く保つ** — 2-4 文 max
- **セクションごとの1つの考え** — セクションが2つのトピックをカバーする場合、分割

## 探索性に関する記述

顧客がそれらを見つけることができない場合は記事は役に立っています。検索のためのすべての記事を最適化します:

### タイトルベストプラクティス

| グッドタイトル | 悪いタイトル | おすすめの理由 |
|------------|-----------|-----|
| 「オクタでSSOを設定する方法」 | 「SSOセットアップ」 | 具体的には、ツール名の顧客検索が含まれています |
| 「Fix:ダッシュボードは空白のページが表示されます」 | 「ダッシュボードの問題」 | 症状のあるお客様体験を |
| 「API レート制限とクォータ」 | 「API情報」 | 特定の条件の顧客検索が含まれています |
| 「エラー:データのインポート時に「接続拒否」 | 「問題報告」 | エラーメッセージの正確なメッセージを含む |

### キーワードの最適化

- **エラーメッセージの特定** — 顧客がエラーテキストを検索にコピーペーストする
- **顧客言語の使用** 、内部用語ではなく「ログオンできません」ではなく、「認証障害」
- **一般的な同義語を含める** — "delete/remove", "dashboard/home page", "export/download" の一覧
- **代替句を追加** — 異なる角度から同じ問題に対処します。
- **製品領域のタグ** — お客様が製品について考える方法と、カテゴリーやタグの一致を確かめる

### オープニング・センテンス・フォーミュラ

問題やタスクをプレーン言語で区切る文ですべての記事を始めてください。

- **ハウツー** : 「このガイドは、【X】対応の使い方を案内します。」
- **問題への対処** : 「[症状]を見ていると、この記事では修正方法について説明します。」
- **FAQ** : 「お客様の言葉の質問」? 答えはここにあります。
- **既知の問題** : 「一部のユーザーは[症状]を経験しています。 私たちが知っていることと、その周りの作業方法は次のとおりです。」

## 記事の種類 テンプレート

### ハウツー記事

**目的** : タスクの達成のためのステップバイステップの指示.

**構造:**:
``````text
# [タスクを承認する]

[概要 — このガイドがカバーするものと使用したときに]

## 前提条件
- 【開始前に必要な事項】

## 手順
### 1. [アクション]
【具体的な内容の指示】

### 2. [アクション]
【指示】

## 作業を検証する
【成功確認方法】

## よくある問題
- [課題]:[修正]

## 関連記事
- [リンク]
``````

**ベストプラクティス**:
- 動詞で各ステップを始動
- 特定のパスを含める: "設定>統合> APIキーに移動"
- 各ステップの後にユーザーが確認すべきこと(緑色の確認バナー)
- 自分の手順をテストするか、または最近のチケットの解決で確認します

### トラブルシューティング記事

**目的** : 特定の問題の診断と解決

**構造:**:
``````text
# [問題の説明 — ユーザが何を見えるか]

## 症状
- 【利用者が観察する内容】

## 原因
【なぜこんなことが起こるのか――簡略で非気道な説明】

## 解決方法
### オプション1:【主な修正】
[ステップ]

### オプション2: [Option1が機能しない場合の代替]
[ステップ]

## 予防対策
【将来にこれを回避する方法】

## 問題はまだありましたか?
[ヘルプを取得する方法]
``````

**ベストプラクティス**:
- 症状を導き、原因ではありません。顧客が彼らが見るものを検索
- 可能な場合(最も可能性が高い修正)複数のソリューションを提供
- 支援するポイントに「問題のある状態」セクションを含める
- 根本原因が複雑である場合は、顧客向きの説明をシンプルに保ちます

### よくある質問

**目的** : 一般的な質問への迅速な回答

**構造:**:
``````text
# 【お客様の声】

[直接回答 — 1-3 文]

## 詳細
[必要に応じて追加コンテキスト、ニュアンス、または説明]

## 関連する質問
- 【関連FAQへのリンク】
- 【関連FAQへのリンク】
``````

**ベストプラクティス**:
- 最初の文で質問に答える
- 答えがウォークスルーを必要とする場合は、FAQではなく、どのようにして簡潔にしてください
- グループ関連FAQとリンク

### 既知の問題の記事

**目的** : 既知のバグや回避策で制限を記述する。

**構造:**:
``````text
# [Known Issue]: [Brief 説明]

**ステータス:** [調査・回避可能/進捗状況修正/復旧]
**影響される:** [影響を受ける場所/影響を受けるもの]
**更新履歴:** [開催日]

## 症状
【ユーザー体験とは】

## ワークアラウンド
【問題の回避手順、または「問題の回避」

## Fix タイムライン
[修正日または現在のステータスを期待]

## 更新情報
- [日程]: [更新]
``````

**ベストプラクティス**:
- ステータスの電流を保ちましょう。 迷路の既知の問題記事よりも速く信頼する侵食はありません
- 修正船とマークが解決したときに記事を更新する
- 解決した場合は、古い症状を探しながらも30日間の記事をライブに保つ

## 見直しとメンテナンスのキャデンス

メンテナンスなしでの知識ベースデケイ。このスケジュールに従ってください:

| 活動内容 | 頻度: | スタッフ |
|----------|-----------|-----|
| **新規記事レビュー** | 出版前 | ピアレビュー+技術コンテンツの中小企業 |
| **精度監査** | 四半期報告書 | チームレビュートップトラフィックの記事をサポート |
| **コンテンツのチェック** | 月刊 月刊 | 6ヶ月以上で更新されていない旗の記事 |
| **既知の問題の更新** | 週刊 | 既知の問題をすべて更新する |
| **アナリティクスレビュー** | 月刊 月刊 | どの記事が低有用性の評価または高バウンス率を持っているかをチェック |
| **Gap分析** | 四半期報告書 | KBの記事なしでトップチケットのトピックを特定する |

### 記事のライフサイクル

1. **ドラフト** : 書面、ニーズレビュー
2. **出版情報** : お客様にご好評・ご視聴いただけます
3. **ニーズの更新** : 修正対象のフラグ(製品変更、フィードバック、年齢)
4. **投稿ナビゲーション** : もはや関連性がなかったが、参照のために保存されていない
5. **再婚** : 知識ベースから削除

### アップデート対新規作成時

**既存の更新** 時:
- 製品の変更と手順は、さわやかな必要があります
- 記事は、ほとんど右が、詳細を欠落しています
- フィードバックは、特定のセクションで顧客を混乱させることを意味します
- より良い回避策やソリューションが発見されました

**新規作成** 時:
- 新機能や製品領域は、ドキュメントを必要とします
- 解決されたチケットはギャップを明らかにします。このトピックには記事が存在しません
- 既存の記事はあまりにも多くのトピックをカバーし、分割する必要があります
- 異なるオーディエンスは、異なる情報について説明する同じ情報を必要とします

## 税理士法人税理士事務所

### 部門構成

顧客がどのように考えるかにマッチする階層に記事を整理:

``````text
はじめに
├──アカウント設定
├── 初めての構成
└──クイックスタートガイド

特長と方法
├──【特集エリア1】
├──【特集2】
└──【特集エリア3】

統合
├──【統合1】
├──【統合2】
└── APIリファレンス

問題への対処
├── 一般的なエラー
├──パフォーマンスの問題
└── 既知の問題

請求とアカウント
├──計画と価格設定
├── 請求の質問
└──アカウント管理
``````

### 最適な練習をリンク

- **トラブルシューティングからハウツーへのリンク** : 「設定手順については、「Xの設定方法」を参照してください。
- **トラブルシューティングの手順からリンク** : 「エラーが発生した場合は、「X」のトラブルシューティングを参照してください。
- **よくある質問から記事の詳細なリンク** : 「フルウォークスルーは、【Xへのガイド】」を参照してください。
- **既知の問題から回避策へのリンク** : 問題からチェーンを短く解決するために保持する
- **相対リンクを使用する** KB内では、絶対URLよりも優れた再構築を生き残っています。
- **円リンクを避ける** — B へのリンクが B にリンクされていない場合は、B は両方が本物的に有用なエントリ ポイントである場合を除き A にリンクしないでください

## KBベストプラクティスを書く

1. 答えを探し、不満にしている顧客のために書いて下さい — 明確で、直接的、有用です
2. 顧客がタイプする単語を使用して検索することで、すべての記事が発見可能である必要があります
3. あなたの記事をテスト — 自分自身に従うか、トピックに不慣れな人を持っている
4. 記事は、一の問題、1つの解決策を集中して保存します。記事があまりにも長く成長している場合は分割
5. 積極的な維持 — 間違った記事は記事が悪いよりも悪い
6. 何が欠落しているのかを追跡する — KBの記事がコンテンツギャップである可能性があるすべてのチケット
7. インパクトを測定する — トラフィックを受け取りない記事やチケットを削減しない記事が改善または退職する必要があります

---

<details>
<summary>原文を開く</summary>

````text
---
name: kb-article
description: Draft a knowledge base article from a resolved issue or common question. Use when a ticket resolution is worth documenting for self-service, the same question keeps coming up, a workaround needs to be published, or a known issue should be communicated to customers.
argument-hint: "<resolved issue or ticket>"
---

# /kb-article

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Draft a publish-ready knowledge base article from a resolved support issue, common question, or documented workaround. Structures the content for searchability and self-service.

## Usage

```
/kb-article <resolved issue, ticket reference, or topic description>
```

Examples:
- `/kb-article How to configure SSO with Okta — resolved this for 3 customers last month`
- `/kb-article Ticket #4521 — customer couldn't export data over 10k rows`
- `/kb-article Common question: how to set up webhook notifications`
- `/kb-article Known issue: dashboard charts not loading on Safari 16`

## Workflow

### 1. Understand the Source Material

Parse the input to identify:

- **What was the problem?** The original issue, question, or error
- **What was the solution?** The resolution, workaround, or answer
- **Who does this affect?** User type, plan level, or configuration
- **How common is this?** One-off or recurring issue
- **What article type fits best?** How-to, troubleshooting, FAQ, known issue, or reference (see article types below)

If a ticket reference is provided, look up the full context:

- **~~support platform**: Pull the ticket thread, resolution, and any internal notes
- **~~knowledge base**: Check if a similar article already exists (update vs. create new)
- **~~project tracker**: Check if there's a related bug or feature request

### 2. Draft the Article

Using the article structure, formatting standards, and searchability best practices below:

- Follow the template for the chosen article type (how-to, troubleshooting, FAQ, known issue, or reference)
- Apply the searchability best practices: customer-language title, plain-language opening sentence, exact error messages, common synonyms
- Keep it scannable: headers, numbered steps, short paragraphs

### 3. Generate the Article

Present the draft with metadata:

```
## KB Article Draft

**Title:** [Article title]
**Type:** [How-to / Troubleshooting / FAQ / Known Issue / Reference]
**Category:** [Product area or topic]
**Tags:** [Searchable tags]
**Audience:** [All users / Admins / Developers / Specific plan]

---

[Full article content — using the appropriate template below]

---

### Publishing Notes
- **Source:** [Ticket #, customer conversation, or internal discussion]
- **Existing articles to update:** [If this overlaps with existing content]
- **Review needed from:** [SME or team if technical accuracy needs verification]
- **Suggested review date:** [When to revisit for accuracy]
```

### 4. Offer Next Steps

After generating the article:
- "Want me to check if a similar article already exists in your ~~knowledge base?"
- "Should I adjust the technical depth for a different audience?"
- "Want me to draft a companion article (e.g., a how-to to go with this troubleshooting guide)?"
- "Should I create an internal-only version with additional technical detail?"

---

## Article Structure and Formatting Standards

### Universal Article Elements

Every KB article should include:

1. **Title**: Clear, searchable, describes the outcome or problem (not internal jargon)
2. **Overview**: 1-2 sentences explaining what this article covers and who it's for
3. **Body**: Structured content appropriate to the article type
4. **Related articles**: Links to relevant companion content
5. **Metadata**: Category, tags, audience, last updated date

### Formatting Rules

- **Use headers (H2, H3)** to break content into scannable sections
- **Use numbered lists** for sequential steps
- **Use bullet lists** for non-sequential items
- **Use bold** for UI element names, key terms, and emphasis
- **Use code blocks** for commands, API calls, error messages, and configuration values
- **Use tables** for comparisons, options, or reference data
- **Use callouts/notes** for warnings, tips, and important caveats
- **Keep paragraphs short** — 2-4 sentences max
- **One idea per section** — if a section covers two topics, split it

## Writing for Searchability

Articles are useless if customers can't find them. Optimize every article for search:

### Title Best Practices

| Good Title | Bad Title | Why |
|------------|-----------|-----|
| "How to configure SSO with Okta" | "SSO Setup" | Specific, includes the tool name customers search for |
| "Fix: Dashboard shows blank page" | "Dashboard Issue" | Includes the symptom customers experience |
| "API rate limits and quotas" | "API Information" | Includes the specific terms customers search for |
| "Error: 'Connection refused' when importing data" | "Import Problems" | Includes the exact error message |

### Keyword Optimization

- **Include exact error messages** — customers copy-paste error text into search
- **Use customer language**, not internal terminology — "can't log in" not "authentication failure"
- **Include common synonyms** — "delete/remove", "dashboard/home page", "export/download"
- **Add alternate phrasings** — address the same issue from different angles in the overview
- **Tag with product areas** — make sure category and tags match how customers think about the product

### Opening Sentence Formula

Start every article with a sentence that restates the problem or task in plain language:

- **How-to**: "This guide shows you how to [accomplish X]."
- **Troubleshooting**: "If you're seeing [symptom], this article explains how to fix it."
- **FAQ**: "[Question in the customer's words]? Here's the answer."
- **Known issue**: "Some users are experiencing [symptom]. Here's what we know and how to work around it."

## Article Type Templates

### How-to Articles

**Purpose**: Step-by-step instructions for accomplishing a task.

**Structure**:
```
# How to [accomplish task]

[Overview — what this guide covers and when you'd use it]

## Prerequisites
- [What's needed before starting]

## Steps
### 1. [Action]
[Instruction with specific details]

### 2. [Action]
[Instruction]

## Verify It Worked
[How to confirm success]

## Common Issues
- [Issue]: [Fix]

## Related Articles
- [Links]
```

**Best practices**:
- Start each step with a verb
- Include the specific path: "Go to Settings > Integrations > API Keys"
- Mention what the user should see after each step ("You should see a green confirmation banner")
- Test the steps yourself or verify with a recent ticket resolution

### Troubleshooting Articles

**Purpose**: Diagnose and resolve a specific problem.

**Structure**:
```
# [Problem description — what the user sees]

## Symptoms
- [What the user observes]

## Cause
[Why this happens — brief, non-jargon explanation]

## Solution
### Option 1: [Primary fix]
[Steps]

### Option 2: [Alternative if Option 1 doesn't work]
[Steps]

## Prevention
[How to avoid this in the future]

## Still Having Issues?
[How to get help]
```

**Best practices**:
- Lead with symptoms, not causes — customers search for what they see
- Provide multiple solutions when possible (most likely fix first)
- Include a "Still having issues?" section that points to support
- If the root cause is complex, keep the customer-facing explanation simple

### FAQ Articles

**Purpose**: Quick answer to a common question.

**Structure**:
```
# [Question — in the customer's words]

[Direct answer — 1-3 sentences]

## Details
[Additional context, nuance, or explanation if needed]

## Related Questions
- [Link to related FAQ]
- [Link to related FAQ]
```

**Best practices**:
- Answer the question in the first sentence
- Keep it concise — if the answer needs a walkthrough, it's a how-to, not an FAQ
- Group related FAQs and link between them

### Known Issue Articles

**Purpose**: Document a known bug or limitation with a workaround.

**Structure**:
```
# [Known Issue]: [Brief description]

**Status:** [Investigating / Workaround Available / Fix In Progress / Resolved]
**Affected:** [Who/what is affected]
**Last updated:** [Date]

## Symptoms
[What users experience]

## Workaround
[Steps to work around the issue, or "No workaround available"]

## Fix Timeline
[Expected fix date or current status]

## Updates
- [Date]: [Update]
```

**Best practices**:
- Keep the status current — nothing erodes trust faster than a stale known issue article
- Update the article when the fix ships and mark as resolved
- If resolved, keep the article live for 30 days for customers still searching the old symptoms

## Review and Maintenance Cadence

Knowledge bases decay without maintenance. Follow this schedule:

| Activity | Frequency | Who |
|----------|-----------|-----|
| **New article review** | Before publishing | Peer review + SME for technical content |
| **Accuracy audit** | Quarterly | Support team reviews top-traffic articles |
| **Stale content check** | Monthly | Flag articles not updated in 6+ months |
| **Known issue updates** | Weekly | Update status on all open known issues |
| **Analytics review** | Monthly | Check which articles have low helpfulness ratings or high bounce rates |
| **Gap analysis** | Quarterly | Identify top ticket topics without KB articles |

### Article Lifecycle

1. **Draft**: Written, needs review
2. **Published**: Live and available to customers
3. **Needs update**: Flagged for revision (product change, feedback, or age)
4. **Archived**: No longer relevant but preserved for reference
5. **Retired**: Removed from the knowledge base

### When to Update vs. Create New

**Update existing** when:
- The product changed and steps need refreshing
- The article is mostly right but missing a detail
- Feedback indicates customers are confused by a specific section
- A better workaround or solution was found

**Create new** when:
- A new feature or product area needs documentation
- A resolved ticket reveals a gap — no article exists for this topic
- The existing article covers too many topics and should be split
- A different audience needs the same information explained differently

## Linking and Categorization Taxonomy

### Category Structure

Organize articles into a hierarchy that matches how customers think:

```
Getting Started
├── Account setup
├── First-time configuration
└── Quick start guides

Features & How-tos
├── [Feature area 1]
├── [Feature area 2]
└── [Feature area 3]

Integrations
├── [Integration 1]
├── [Integration 2]
└── API reference

Troubleshooting
├── Common errors
├── Performance issues
└── Known issues

Billing & Account
├── Plans and pricing
├── Billing questions
└── Account management
```

### Linking Best Practices

- **Link from troubleshooting to how-to**: "For setup instructions, see [How to configure X]"
- **Link from how-to to troubleshooting**: "If you encounter errors, see [Troubleshooting X]"
- **Link from FAQ to detailed articles**: "For a full walkthrough, see [Guide to X]"
- **Link from known issues to workarounds**: Keep the chain from problem to solution short
- **Use relative links** within the KB — they survive restructuring better than absolute URLs
- **Avoid circular links** — if A links to B, B shouldn't link back to A unless both are genuinely useful entry points

## KB Writing Best Practices

1. Write for the customer who is frustrated and searching for an answer — be clear, direct, and helpful
2. Every article should be findable through search using the words a customer would type
3. Test your articles — follow the steps yourself or have someone unfamiliar with the topic follow them
4. Keep articles focused — one problem, one solution. Split if an article is growing too long
5. Maintain aggressively — a wrong article is worse than no article
6. Track what's missing — every ticket that could have been a KB article is a content gap
7. Measure impact — articles that don't get traffic or don't reduce tickets need to be improved or retired
````

</details>
