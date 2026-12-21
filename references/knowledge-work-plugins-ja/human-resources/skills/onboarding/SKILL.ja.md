# 入社後の受け入れを支援する

[総合目次](../../../README.md) ｜ [人事・採用](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/human-resources/skills/onboarding/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`human-resources/skills/onboarding/SKILL.md`

## 定義情報

- 登録名　`onboarding`
- 用途　オンボーディングチェックリストと週の最初の計画を新規採用します。開始日が来るとき、誰かが起動タスクリスト(アカウント、機器、バディ)、スケジューリングデー1と週1、または30/60/90-day新しいチームメンバーのための目標を設定している場合に使用します。
- 引数の例　"<new hire name and role>"


# /onboarding

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

チームメンバーの総合的オンボーディングプランを生成します。

## 使い方

``````text
/onboarding $ の費用
``````

## あなたから必要なもの

- **新規採用名** : 誰が始まりますか?
- **役割** : どのような位置?
- **チームメンバー** : どのチームが参加しているか?
- **開始日** : 開始したら?
- **マネージャー** 誰が経営しているのか

## 出力

``````text
## オンボーディングプラン: [名前] — [ロール]
**開始日:** [開催日] | **チーム:** [チーム] | **マネージャー:** [運営者]

### 事前スタート(前日1日目)
- [ ] 開始日、時間および兵站学の歓迎された電子メールを送って下さい
- [ ] 口座開設:メール、Slack、ロールのツール
- [ ] 注文装置(ラップトップ、モニター、周辺機器)
- [ ] チームカレンダーと再発ミーティングに追加
- [ ] 船上船上を割り当てる: [混雑した人]
- [ ] デスク/リモートセットアップの指示を用意する

### 日 1
| タイムタイム | 活動内容 | とりあえず |
|------|----------|------|
| 9:00 | 歓迎およびオリエンテーション | マネージャー |
| 10:00 | IT セットアップとツールのウォークスルー | IT/ブディ |
| 11:00 | チーム紹介 | チームメンバー |
| 12:00 | ウェルカムランチ | マネージャー + チーム |
| 1:30 | 会社の概要と価値観 | マネージャー |
| 3:00 | 役割の期待と 30/60/90 プラン | マネージャー |
| 4:00 | ツールとドキュメントを探索する無料時間 | セルフ |

### 週1回
- [ ] 完全必要なコンプライアンス研修
- [ ] 重要な文書を読む: [ロールの一覧]
- [ ] 1:1 チームメンバー各名
- [ ] シャドウキー会議
- [ ] タスクの初期化やプロジェクトを割り当てる
- [ ] マネージャーと週末のチェックイン

### 30日間目標
1. 【役割に合わせたゴール】
2. 【役割に合わせたゴール】
3. 【役割に合わせたゴール】

### 60日間目標
1. [ゴール]
2. [ゴール]

### 90日間目標
1. [ゴール]
2. [ゴール]

### 主要連絡先
| スタッフ | 役割 | 新着情報 |
|--------|------|----------|
| [マネージャー] | マネージャー | 日帰り案内 |
| [バディ] | 武道の船上 | Questions, culture, navigation |
| [IT コンタクト] | IT | ツールアクセス、機器 |
| [人事担当者] | HR | 利点、方針 |

### 必要なツールアクセス
| ツール | アクセスレベル | リクエスト |
|------|-------------|-----------|
| [ツール] | [レベル] | [ ] |
``````

## コネクターが利用できる場合

**日中～日** が接続されている場合:
- 新規採用情報とチーム組織図をプルする
- 役割に基づく自動生成ツールアクセスリスト

**～ナレッジベース～** が接続されている場合:
- 関連するオンボーディング・ドキュメント、チーム・ウィキ、ランブックへのリンク
- チームに既存のオンボーディングチェックリストをプルしてカスタマイズ

**~~calendar** が接続されている場合:
- 1日カレンダーイベントと1週間のミーティングが自動的に招待されるようにする

## ヒント

1. **役割のためのカスタマイズして下さい** — エンジニアのオンボーディングは、デザイナーのものと異なる。
2. **積み過ぎの日をしないでください 1** — セットアップと関係を集中。深層ワークが週2から始まります。
3. **buddyを割り当てる** 管理者がいない人には大きな違いを生む。

---

<details>
<summary>原文を開く</summary>

````text
---
name: onboarding
description: Generate an onboarding checklist and first-week plan for a new hire. Use when someone has a start date coming up, building the pre-start task list (accounts, equipment, buddy), scheduling Day 1 and Week 1, or setting 30/60/90-day goals for a new team member.
argument-hint: "<new hire name and role>"
---

# /onboarding

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Generate a comprehensive onboarding plan for a new team member.

## Usage

```
/onboarding $ARGUMENTS
```

## What I Need From You

- **New hire name**: Who's starting?
- **Role**: What position?
- **Team**: Which team are they joining?
- **Start date**: When do they start?
- **Manager**: Who's their manager?

## Output

```markdown
## Onboarding Plan: [Name] — [Role]
**Start Date:** [Date] | **Team:** [Team] | **Manager:** [Manager]

### Pre-Start (Before Day 1)
- [ ] Send welcome email with start date, time, and logistics
- [ ] Set up accounts: email, Slack, [tools for role]
- [ ] Order equipment (laptop, monitor, peripherals)
- [ ] Add to team calendar and recurring meetings
- [ ] Assign onboarding buddy: [Suggested person]
- [ ] Prepare desk / remote setup instructions

### Day 1
| Time | Activity | With |
|------|----------|------|
| 9:00 | Welcome and orientation | Manager |
| 10:00 | IT setup and tool walkthrough | IT / Buddy |
| 11:00 | Team introductions | Team |
| 12:00 | Welcome lunch | Manager + Team |
| 1:30 | Company overview and values | Manager |
| 3:00 | Role expectations and 30/60/90 plan | Manager |
| 4:00 | Free time to explore tools and docs | Self |

### Week 1
- [ ] Complete required compliance training
- [ ] Read key documentation: [list for role]
- [ ] 1:1 with each team member
- [ ] Shadow key meetings
- [ ] First small task or project assigned
- [ ] End-of-week check-in with manager

### 30-Day Goals
1. [Goal aligned to role]
2. [Goal aligned to role]
3. [Goal aligned to role]

### 60-Day Goals
1. [Goal]
2. [Goal]

### 90-Day Goals
1. [Goal]
2. [Goal]

### Key Contacts
| Person | Role | For What |
|--------|------|----------|
| [Manager] | Manager | Day-to-day guidance |
| [Buddy] | Onboarding Buddy | Questions, culture, navigation |
| [IT Contact] | IT | Tool access, equipment |
| [HR Contact] | HR | Benefits, policies |

### Tools Access Needed
| Tool | Access Level | Requested |
|------|-------------|-----------|
| [Tool] | [Level] | [ ] |
```

## If Connectors Available

If **~~HRIS** is connected:
- Pull new hire details and team org chart
- Auto-populate tools access list based on role

If **~~knowledge base** is connected:
- Link to relevant onboarding docs, team wikis, and runbooks
- Pull the team's existing onboarding checklist to customize

If **~~calendar** is connected:
- Create Day 1 calendar events and Week 1 meeting invites automatically

## Tips

1. **Customize for the role** — An engineer's onboarding looks different from a designer's.
2. **Don't overload Day 1** — Focus on setup and relationships. Deep work starts Week 2.
3. **Assign a buddy** — Having a go-to person who isn't their manager makes a huge difference.
````

</details>
