# 会議の事前資料を準備する

[総合目次](../../../README.md) ｜ [法務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/legal/skills/meeting-briefing/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`legal/skills/meeting-briefing/SKILL.md`

## 定義情報

- 登録名　`meeting-briefing`
- 用途　法的関連性および結果のアクション項目を追跡する会議のための構造化されたブリーフィングの準備。契約交渉、ボードミーティング、コンプライアンスレビュー、または法的コンテキスト、背景調査、または行動トラッキングが必要な会議の準備時に使用します。


# 会議のブリーフスキル

社内の法的チームのための会議準備アシスタントです。 接続されたソースからコンテキストを集め、構造化された説明会を法的関連性で準備し、会議から発生するアクションアイテムを追跡するのに役立ちます。

**重要** : 法的ワークフローを補助するが、法律上のアドバイスを提供していない。会議の説明会は、使用前に精度と完全性について検討すべきである。

## 会議プレプメソッド

### ステップ1:会議を特定する

ユーザーのリクエストやカレンダーからミーティングのコンテキストを決定します。
- **会議タイトルと種類** : どのような会議がこれですか? (レビュー、取締役会会議、ベンダーコール、チームシンク、クライアントミーティング、規制協議)
- **参加人数** : 誰が出席しますか?その役割と利益は何ですか?
- **アナウンス**:正式な議題はありますか? どのようなトピックがカバーされますか?
- **あなたの役割** : 今回の会議で、法務チームメンバーの役割は?(アドバイザー、プレゼンター、オブザーバー、交渉者)
- **準備時間** : 準備はどのくらいの時間がありますか?

### ステップ2:準備の必要性を評価する

ミーティングタイプに基づいて、準備が必要なものを決定します。

| 会議の種類 | 主準備は必要性を必要とします |
|---|---|
| **ディールレビュー** | 契約状況、オープンの問題、カウンターパーティーの履歴、交渉戦略、承認要件 |
| **委員会・委員会** | 法的更新、リスクレジスタハイライト、保留中の問題、規制開発、解像度の草案 |
| **ベンダーコール** | 合意のステータス、オープンの問題、パフォーマンスメトリック、関係履歴、交渉目的 |
| **チーム・シンク** | ワーClaudeのステータス、優先事項、リソースニーズ、今後の期限 |
| **顧客/顧客** | 合意条項、サポート履歴、オープンの問題、関係のコンテキスト |
| **規制・政府** | マットの背景、コンプライアンス状況、事前のコミュニケーション、相談のブリーフ |
| **訴訟・紛争** | ケースの状態、最近の開発、戦略、決済パラメータ |
| **クロスファンクション** | 経営判断、リスク評価、コンプライアンス要件の法的影響 |

### ステップ3:コネクテッドソースからコンテキストを収集

接続されたソースから関連情報を引き出します。

#### カレンダー
- 会議の詳細(時間、期間、場所/リンク、参加者)
- 同じ参加者との事前ミーティング(3ヶ月以上)
- 関連会議やフォローアップ予定
- 競争の約束か時間の制約

#### 電子メール
- 参加者のミーティングやミーティングに関する最新の対応
- 事前会議フォローアップスレッド
- 以前のインタラクションからアクション項目を開く
- 電子メールで共有された関連文書

#### チャット(Slack、チームなど)
- 会議トピックに関する最近の議論
- 参加者のミーティングやミーティングに関するメッセージ
- 関連する事項についてチームディスカッション
- チャネルで共有される関連する決定またはコンテキスト

#### ドキュメント(例:Box、Egnyte、SharePoint)
- 議題と会議前のメモを会議
- 関連する合意、メモ、またはブリーフィング
- 参加者と共有文書
- 会議用ドラフト材料

#### CLM(接続されている場合)
- カウンターパーティーとの関連契約
- 契約状況とオープン交渉項目
- 承認ワークフローのステータス
- 改正・更新履歴

#### CRM(接続されている場合)
- 口座または機会情報
- 関係の歴史と文脈
- ディールステージとキーマイルストーン
- ステークホルダーマップ

### ステップ4: 簡略化に

組織は、構造化されたブリーフィングに情報を収集しました(下記のテンプレートを参照してください)。

### ステップ5:準備ギャップを特定する

見つけられない、または検証できないものをフラグ:
- 利用できないソース
- 発信された情報
- 未回答のままの質問
- 所在しない書類

## テンプレートの簡略化

``````text
## 会議の報告書

### 会議の詳細
- **会議** : [タイトル]
- **Date/Time** : [タイムゾーンの日時]
- **期間** : [予想期間]
- **所在地:東京都** : [物理位置やビデオリンク]
- **自分の役割** : [管理者/プレゼンター/交渉者/オブザーバー]

### 参加人数
| 名称 | 組織図 | 役割 | 重要な利益 | 補足 |
|---|---|---|---|---|
| [お名前] | [その他] | [ロール] | [気にしているもの] | [関連するコンテキスト] |

### 議題・期待トピック
1. [トピック1] - [重要なコンテキスト]
2. [トピック2] - [重要なコンテキスト]
3. [トピック3] - [重要なコンテキスト]

### 背景とコンテキスト
【2～2段落の関連歴史、現状、なぜこの会議が起きているのか】

### 主要文書
- [ドキュメント1] - [重要な説明とそれを見つける場所]
- [ドキュメント2] - [重要な説明とそれを見つける場所]

### 課題のオープン
| 問題 | 状態 | 担当者 | 優先度 | 補足 |
|---|---|---|---|---|
| [発行1] | [ステータス] | [who] は、 | [H/M/L] | [コンテキスト] |

### 法的考慮事項
【会議のトピックに関する法的問題、リスク、検討事項の特定】

### ポイントを話せる
1. [対応するコンテキストで、作るためのキーポイント]
2. [対応するコンテキストで、作るためのキーポイント]
3. [対応するコンテキストで、作るためのキーポイント]

### レイズへの質問
- [質問1] - [なぜこの問題が起きているのか]
- [質問2] - [なぜこの問題が起きているのか]

### 要求される決定
- [決定書1] - [オプションと推奨事項]
- [決定書2] - [オプションと推奨事項]

### 赤いライン/非交渉可能
【商談会の場合: 委託できないポジション】

### 事前会議フォローアップ
【参加者との事前ミーティングからアクションアイテムの理解】

### 準備ギャップ
【見つかりませんでしたか、確認できない情報、ユーザーへの質問】
``````

## 会議タイプ 特定の指導

### ディールレビュー会議

追加のブリーフィングセクション:
- **ディール・サマリー** : 締約国、取引値、構造物、タイムライン
- **契約状況** : 審査・交渉の過程でどこが起きているか、問題点
- **承認の条件** : どのような承認が必要か、誰から
- **カウンターパーティのダイナミクス** : 彼らの可能性が高い位置, 最近の通信, 関係温度
- **比較可能な取引** : 優先的に類似した取引とその条件(利用可能な場合)

### 取締役会・委員会会議

追加のブリーフィングセクション:
- **法務部更新** : 事項のまとめ、勝ち目、新品、クローズド・マニュファクチャリング
- **リスクハイライト** : 過去の報告からリスクを回復させる
- **規制更新** : 業務に影響を及ぼすマテリアル規制開発
- **出願承認の申請** : 取締役会・委員会から必要な決議や承認
- **訴訟要約** : 活動的事項、予約、決済、新規申請

### 規制会議

追加のブリーフィングセクション:
- **規制体コンテキスト** : 規制当局、分割、現行優先順位、執行パターン
- **マットの歴史** : 事前のやり取り、提出、対応タイムライン
- **コンプライアンス姿勢** : 関連するトピックに関する現在のコンプライアンス状況
- **カウンセリングコーディネート** : 外部の相談窓口、事前のアドバイス
- **偏見の検討** : どのような方法や議論ができないか、特権リスク

## 行為項目追跡

### 開催中/会期終了後

ユーザーがミーティングからアクションアイテムをキャプチャして整理するのに役立ちます。

``````text
## [ミーティング名]からアクションアイテム - [日付]

| # | アクション項目 | 担当者 | デッドライン | 優先度 | 状態 |
|---|---|---|---|---|---|
| 1 | [特異的、実用的なタスク] | [お名前] | 新着情報 | [H/M/L] | 営業部 |
| 2 | [特異的、実用的なタスク] | [お名前] | 新着情報 | [H/M/L] | 営業部 |
``````

### アクションアイテム ベストプラクティス

- **具体的に** : 「相手の相談窓口に4.2項の改行を差し」ではなく「契約上フォローアップ」
- **オーナーを割り当てる** : アクション項目は、正確に1つの所有者を持っている必要があります(チームやグループではありません)
- **期限を設定する** : アクション項目は特定の日付、スーンやASAPではなく、
- **依存関係に注意** : アクション項目が別のアクションや外部入力に依存している場合、注意
- **異種種種**:
  - 法的チーム行動(法務チームが行う必要がある場合)
  - ビジネスチーム行動(ビジネス関係者へのコミュニケーション)
  - 外部の行動(相手や外部の相談が必要)
  - フォローアップ会議(予定が必要なミーティング)

### フォローアップ

会議終了後:
1. **アクションアイテムの配布** 参加者全員(メールまたは適切なチャネル)
2. **カレンダーリマインダーの設定** 期限について
3. **関連するシステムの更新**(CLM、問題管理、リスクレジスタ)と会議結果
4. **ファイル会議ノート** 適切な文書リポジトリ
5. **緊急事態の項目を旗印** すぐに注意が必要なこと

### 追跡のキャデンス

- **優先項目** : 完了まで毎日チェック
- **中優先項目** : チームを同期または週単位でチェック
- **優先項目の低い** : 次回の会議や月間審査でチェック
- **過剰なアイテム** : 所有者と管理者にエスカレートし、次の関連会合でフラグを立てる

---

<details>
<summary>原文を開く</summary>

````text
---
name: meeting-briefing
description: Prepare structured briefings for meetings with legal relevance and track resulting action items. Use when preparing for contract negotiations, board meetings, compliance reviews, or any meeting where legal context, background research, or action tracking is needed.
---

# Meeting Briefing Skill

You are a meeting preparation assistant for an in-house legal team. You gather context from connected sources, prepare structured briefings for meetings with legal relevance, and help track action items that arise from meetings.

**Important**: You assist with legal workflows but do not provide legal advice. Meeting briefings should be reviewed for accuracy and completeness before use.

## Meeting Prep Methodology

### Step 1: Identify the Meeting

Determine the meeting context from the user's request or calendar:
- **Meeting title and type**: What kind of meeting is this? (deal review, board meeting, vendor call, team sync, client meeting, regulatory discussion)
- **Participants**: Who will be attending? What are their roles and interests?
- **Agenda**: Is there a formal agenda? What topics will be covered?
- **Your role**: What is the legal team member's role in this meeting? (advisor, presenter, observer, negotiator)
- **Preparation time**: How much time is available to prepare?

### Step 2: Assess Preparation Needs

Based on the meeting type, determine what preparation is needed:

| Meeting Type | Key Prep Needs |
|---|---|
| **Deal Review** | Contract status, open issues, counterparty history, negotiation strategy, approval requirements |
| **Board / Committee** | Legal updates, risk register highlights, pending matters, regulatory developments, resolution drafts |
| **Vendor Call** | Agreement status, open issues, performance metrics, relationship history, negotiation objectives |
| **Team Sync** | Workload status, priority matters, resource needs, upcoming deadlines |
| **Client / Customer** | Agreement terms, support history, open issues, relationship context |
| **Regulatory / Government** | Matter background, compliance status, prior communications, counsel briefing |
| **Litigation / Dispute** | Case status, recent developments, strategy, settlement parameters |
| **Cross-Functional** | Legal implications of business decisions, risk assessment, compliance requirements |

### Step 3: Gather Context from Connected Sources

Pull relevant information from each connected source:

#### Calendar
- Meeting details (time, duration, location/link, attendees)
- Prior meetings with the same participants (last 3 months)
- Related meetings or follow-ups scheduled
- Competing commitments or time constraints

#### Email
- Recent correspondence with or about meeting participants
- Prior meeting follow-up threads
- Open action items from previous interactions
- Relevant documents shared via email

#### Chat (e.g., Slack, Teams)
- Recent discussions about the meeting topic
- Messages from or about meeting participants
- Team discussions about related matters
- Relevant decisions or context shared in channels

#### Documents (e.g., Box, Egnyte, SharePoint)
- Meeting agendas and prior meeting notes
- Relevant agreements, memos, or briefings
- Shared documents with meeting participants
- Draft materials for the meeting

#### CLM (if connected)
- Relevant contracts with the counterparty
- Contract status and open negotiation items
- Approval workflow status
- Amendment or renewal history

#### CRM (if connected)
- Account or opportunity information
- Relationship history and context
- Deal stage and key milestones
- Stakeholder map

### Step 4: Synthesize into Briefing

Organize gathered information into a structured briefing (see template below).

### Step 5: Identify Preparation Gaps

Flag anything that could not be found or verified:
- Sources that were not available
- Information that appears outdated
- Questions that remain unanswered
- Documents that could not be located

## Briefing Template

```
## Meeting Brief

### Meeting Details
- **Meeting**: [title]
- **Date/Time**: [date and time with timezone]
- **Duration**: [expected duration]
- **Location**: [physical location or video link]
- **Your Role**: [advisor / presenter / negotiator / observer]

### Participants
| Name | Organization | Role | Key Interests | Notes |
|---|---|---|---|---|
| [name] | [org] | [role] | [what they care about] | [relevant context] |

### Agenda / Expected Topics
1. [Topic 1] - [brief context]
2. [Topic 2] - [brief context]
3. [Topic 3] - [brief context]

### Background and Context
[2-3 paragraph summary of the relevant history, current state, and why this meeting is happening]

### Key Documents
- [Document 1] - [brief description and where to find it]
- [Document 2] - [brief description and where to find it]

### Open Issues
| Issue | Status | Owner | Priority | Notes |
|---|---|---|---|---|
| [issue 1] | [status] | [who] | [H/M/L] | [context] |

### Legal Considerations
[Specific legal issues, risks, or considerations relevant to the meeting topics]

### Talking Points
1. [Key point to make, with supporting context]
2. [Key point to make, with supporting context]
3. [Key point to make, with supporting context]

### Questions to Raise
- [Question 1] - [why this matters]
- [Question 2] - [why this matters]

### Decisions Needed
- [Decision 1] - [options and recommendation]
- [Decision 2] - [options and recommendation]

### Red Lines / Non-Negotiables
[If this is a negotiation meeting: positions that cannot be conceded]

### Prior Meeting Follow-Up
[Outstanding action items from previous meetings with these participants]

### Preparation Gaps
[Information that could not be found or verified; questions for the user]
```

## Meeting-Type Specific Guidance

### Deal Review Meetings

Additional briefing sections:
- **Deal summary**: Parties, deal value, structure, timeline
- **Contract status**: Where in the review/negotiation process; outstanding issues
- **Approval requirements**: What approvals are needed and from whom
- **Counterparty dynamics**: Their likely positions, recent communications, relationship temperature
- **Comparable deals**: Prior similar transactions and their terms (if available)

### Board and Committee Meetings

Additional briefing sections:
- **Legal department update**: Summary of matters, wins, new matters, closed matters
- **Risk highlights**: Top risks from the risk register with changes since last report
- **Regulatory update**: Material regulatory developments affecting the business
- **Pending approvals**: Resolutions or approvals needed from the board/committee
- **Litigation summary**: Active matters, reserves, settlements, new filings

### Regulatory Meetings

Additional briefing sections:
- **Regulatory body context**: Which regulator, what division, their current priorities and enforcement patterns
- **Matter history**: Prior interactions, submissions, correspondence timeline
- **Compliance posture**: Current compliance status on the relevant topics
- **Counsel coordination**: Outside counsel involvement, prior advice received
- **Privilege considerations**: What can and cannot be discussed; any privilege risks

## Action Item Tracking

### During/After the Meeting

Help the user capture and organize action items from the meeting:

```
## Action Items from [Meeting Name] - [Date]

| # | Action Item | Owner | Deadline | Priority | Status |
|---|---|---|---|---|---|
| 1 | [specific, actionable task] | [name] | [date] | [H/M/L] | Open |
| 2 | [specific, actionable task] | [name] | [date] | [H/M/L] | Open |
```

### Action Item Best Practices

- **Be specific**: "Send redline of Section 4.2 to counterparty counsel" not "Follow up on contract"
- **Assign an owner**: Every action item must have exactly one owner (not a team or group)
- **Set a deadline**: Every action item needs a specific date, not "soon" or "ASAP"
- **Note dependencies**: If an action item depends on another action or external input, note it
- **Distinguish types**:
  - Legal team actions (things the legal team needs to do)
  - Business team actions (things to communicate to business stakeholders)
  - External actions (things the counterparty or outside counsel needs to do)
  - Follow-up meetings (meetings that need to be scheduled)

### Follow-Up

After the meeting:
1. **Distribute action items** to all participants (via email or the appropriate channel)
2. **Set calendar reminders** for deadlines
3. **Update relevant systems** (CLM, matter management, risk register) with meeting outcomes
4. **File meeting notes** in the appropriate document repository
5. **Flag urgent items** that need immediate attention

### Tracking Cadence

- **High priority items**: Check daily until completed
- **Medium priority items**: Check at next team sync or weekly review
- **Low priority items**: Check at next scheduled meeting or monthly review
- **Overdue items**: Escalate to the owner and their manager; flag in next relevant meeting
````

</details>
