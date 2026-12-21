# 法務向けの要点をまとめる

[総合目次](../../../README.md) ｜ [法務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/legal/skills/brief/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`legal/skills/brief/SKILL.md`

## 定義情報

- 登録名　`brief`
- 用途　日常的な要約、トピック調査、またはインシデント応答の法的作業のためのコンテキストブリーフィングを生成します。 日を開始し、電子メール、カレンダー、および契約全体で関連性の高いアイテムのスキャンを必要とするときに使用してください。内部ソース全体に特定の法的質問を調べるとき、または開発状況(データ侵害、訴訟の脅威、規制上の問い合わせ)は迅速なコンテキストを必要とします。
- 引数の例　「[daily | トピック `<query>` | インシデント]」


# /brief -- Legal Team Briefing

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

法的な作業のための文脈のブリーフィングを生成します。毎日簡単な、トピックの簡単な、および事件の簡単な3つのモードをサポートしています。

**重要** : 法的ワークフローを補助するが、法的アドバイスを提供していない。 ブリーフィングは、信頼できる法律の専門家によって審査されるべきだ。

## 招聘人数

``````text
/brief 毎日 # 朝の法的関連項目の簡単な
/brief トピック [クエリ] # 特定の法的質問に関する研究の簡単な
/brief 事件 [トピック] #開発状況の急激な簡略化
``````

モードを指定しない場合は、必要なタイプの短いユーザーを尋ねます。

## モード

---

### デイリー・ブリーフ

チームメンバー全員が一日をスタートさせるために必要なことすべてを午前中集計します。

#### スキャンするソース

関連する各関連項目の関連ソースをチェックしてください。

**電子メール(接続されている場合):**
- 新規契約のリクエストやレビューリクエスト
- コンプライアンスに関する質問やレポート
- 積極的な交渉に関する対向者からの応答
- 法的チーム受信トレイからフラグが付けられているか、緊急のアイテム
- 外部の相談窓口
- 規制または法的更新ニュースレター

**カレンダー(接続されている場合):**
- 法的事前の準備が必要な今日の会議(ボードミーティング、取引レビュー、ベンダーコール)
- 今週の締め切りの更新(予定の期限、回答締切を契約)
- 法的チームをリキュールする

**チャット(接続されている場合):**
- 法的チームチャネルで一晩メッセージを送る
- ダイレクトメッセージのリクエスト 法的入力
- 法的関連トピックの言及(契約、コンプライアンス、プライバシー、NDA、条件)
- エスカレーションまたは緊急リクエスト

**CLM (接続されている場合):**
- レビューや署名を待っていた契約
- 満了日(翌日)に近づく
- 新規に実行された合意

**CRM(接続されている場合):**
- 法的関与を必要とする段階に移行する取引
- 法的レビューにフラグが付けられた新しい機会

#### 出力形式

``````text
## 日次法要 -- [日付]

### 緊急/アクション 必須
[緊急時対応が必要な項目]

### 契約パイプライン
- **あなたのレビューを待っています** : [count and list]
- **保留カウンターパーティ対応** : [count and list]
- **デッドラインのアプローチ** : [今週の気温]

### 新規リクエスト
【検討依頼の受託、NDAリクエスト、最終報告書より受付けた対応事項】

### カレンダー 今日
[法的な関連性およびプレップが必要としているミーティング]

### チーム活動
[法的チームチャネルからのメッセージや更新]

### 今週の締め切り
【締切日と提出期限の更新】

### ソースは利用できません
[接続されていない、またはエラーを返すソース]
``````

---

### トピック

特定の法的質問や利用可能な情報源のトピックに関する研究と簡単なこと。

#### 作業の流れ

1. ユーザからトピッククエリを受け付けます
2. 接続されたソースを横断検索:
   - **ドキュメント** : 内部メモ、事前の分析、 Playbooks、優先
   - **電子メール** : トピックに関する事前の通信
   - **チャット** : トピックに関するチームディスカッション
   - **CLM** : 関連する契約や条項
3. 構造的な簡単な発見に合成物

#### 出力形式

``````text
## トピックの報告書: [トピック]

### 要点
[2～3 文幹事の調査結果の概要]

### 背景:
[内部ソースからのコンテキストと履歴]

### 現在の状態
【現在地やアプローチがどのようなものか、利用可能な文書に基づいているのか】

### 主な検討
【重要要因、リスク、オープン質問】

### 内部の事前手続き
[内部ソースに所在するプライアー決定、メモ、位置]

### ガプス
[情報が不足しているか、ソースが利用できなかったか]

### 次のステップをおすすめ
【この情報で利用者が何をすべきか】
``````

#### 注意事項
- トピックの簡単なものは、接続されたソースで利用可能なもの合成します。彼らは正式な法的研究に代わることはありません
- トピックが現在の法的権限またはケースの法律を必要とする場合、ユーザーは法的研究プラットフォーム(Westlaw、Lexsなど)または外部の相談を勧めます
- 常に検索されたソースの制限に注意

---

### 代表取締役社長

即時に法的注意を必要とする状況(データ侵害、訴訟の脅威、規制上のお問い合わせ、IP紛争など)を迅速に開発するための迅速なブリーフィング。

#### 作業の流れ

1. 事件のトピックや説明を受け入れる
2. 関連するコンテキストのすべての接続されたソースを迅速にスキャンします。
   - **電子メール** : 事件の連絡
   - **チャット** : リアルタイムの議論とエスカレーション
   - **ドキュメント** : 関連する方針、対応計画、保険の補償
   - **カレンダー** : 予定された応答会議
   - **CLM** : 影響を受けた契約、補償規定、保険の要件
3. 実用的な事件の簡単なものにコンパイル

#### 出力形式

``````text
## 社長挨拶: [トピック]
**準備完了** : [タイムスタンプ]
**分類: 分類** : [決定可能であれば、重度評価]

### 状況の概略
【事件について知っておくべきこと】

### タイムライン
【利用可能な情報源に基づくイベントの状況まとめ】

### 法的検討の即時化
【規制通知の要件、保存義務、特権的な懸念】

### 関連する合意
【契約、保険ポリシー等、またはそのおそれのある規約】

### 内部応答
[メール/チャットで既に発生した対応活動の状況について]

### 主要連絡先
[ソースから識別される関連内部および外部の連絡先]

### おすすめの即時アクション
1. 【緊急対応の最重要】
2. [2次優先]
3. [その他]

### 情報ギャップ
【未知・決定が必要でないもの】

### ソースチェック
[検索されたもの、何が利用できなかったのか]
``````

#### 社長のご挨拶
- スピードの問題。 完全な情報を待っているよりも、利用可能な情報で簡単に作成
- 直ちに訴訟の保有または保存義務をフラグする
- 特権検討(委任状特権/業務用製品として適格に注意してください)
- 事件がデータ侵害を伴う場合、適用通知期限(GDPRの72時間など)
- 問題が重要である場合、外部の相談会の関与を推薦して下さい

## 一般的な注意事項

- ソースが利用できなくなった場合、目立ったギャップに注意して、ユーザーがチェックされていないことを知っている
- 毎日の簡単な説明のために、ユーザーの好みを時間をかけて学習します(彼らが役立つもの、彼らはフィルタアウトしたいもの)
- 概要は実行可能であるべきです:すべての項目に明確な次のステップか含まれている理由があるべきです
- 簡潔にして下さい。 十分にそれらを作り出すのではなく源材料にリンクして下さい

---

<details>
<summary>原文を開く</summary>

````text
---
name: brief
description: Generate contextual briefings for legal work — daily summary, topic research, or incident response. Use when starting your day and need a scan of legal-relevant items across email, calendar, and contracts, when researching a specific legal question across internal sources, or when a developing situation (data breach, litigation threat, regulatory inquiry) needs rapid context.
argument-hint: "[daily | topic <query> | incident]"
---

# /brief -- Legal Team Briefing

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Generate contextual briefings for legal work. Supports three modes: daily brief, topic brief, and incident brief.

**Important**: This command assists with legal workflows but does not provide legal advice. Briefings should be reviewed by qualified legal professionals before being relied upon.

## Invocation

```
/brief daily              # Morning brief of legal-relevant items
/brief topic [query]      # Research brief on a specific legal question
/brief incident [topic]   # Rapid brief on a developing situation
```

If no mode is specified, ask the user which type of brief they need.

## Modes

---

### Daily Brief

A morning summary of everything a legal team member needs to know to start their day.

#### Sources to Scan

Check each connected source for legal-relevant items:

**Email (if connected):**
- New contract requests or review requests
- Compliance questions or reports
- Responses from counterparties on active negotiations
- Flagged or urgent items from the legal team inbox
- External counsel communications
- Regulatory or legal update newsletters

**Calendar (if connected):**
- Today's meetings that need legal prep (board meetings, deal reviews, vendor calls)
- Upcoming deadlines this week (contract expirations, filing deadlines, response deadlines)
- Recurring legal team syncs

**Chat (if connected):**
- Overnight messages in legal team channels
- Direct messages requesting legal input
- Mentions of legal-relevant topics (contract, compliance, privacy, NDA, terms)
- Escalations or urgent requests

**CLM (if connected):**
- Contracts awaiting review or signature
- Approaching expiration dates (next 30 days)
- Newly executed agreements

**CRM (if connected):**
- Deals moving to stages that require legal involvement
- New opportunities flagged for legal review

#### Output Format

```
## Daily Legal Brief -- [Date]

### Urgent / Action Required
[Items needing immediate attention, sorted by urgency]

### Contract Pipeline
- **Awaiting Your Review**: [count and list]
- **Pending Counterparty Response**: [count and list]
- **Approaching Deadlines**: [items due this week]

### New Requests
[Contract review requests, NDA requests, compliance questions received since last brief]

### Calendar Today
[Meetings with legal relevance and what prep is needed]

### Team Activity
[Key messages or updates from legal team channels]

### This Week's Deadlines
[Upcoming deadlines and filing dates]

### Sources Not Available
[Any sources that were not connected or returned errors]
```

---

### Topic Brief

Research and brief on a specific legal question or topic across available sources.

#### Workflow

1. Accept the topic query from the user
2. Search across connected sources:
   - **Documents**: Internal memos, prior analyses, playbooks, precedent
   - **Email**: Prior communications on the topic
   - **Chat**: Team discussions about the topic
   - **CLM**: Related contracts or clauses
3. Synthesize findings into a structured brief

#### Output Format

```
## Topic Brief: [Topic]

### Summary
[2-3 sentence executive summary of findings]

### Background
[Context and history from internal sources]

### Current State
[What the organization's current position or approach is, based on available documents]

### Key Considerations
[Important factors, risks, or open questions]

### Internal Precedent
[Prior decisions, memos, or positions found in internal sources]

### Gaps
[What information is missing or what sources were not available]

### Recommended Next Steps
[What the user should do with this information]
```

#### Important Notes
- Topic briefs synthesize what is available in connected sources; they do not substitute for formal legal research
- If the topic requires current legal authority or case law, recommend the user consult a legal research platform (Westlaw, Lexis, etc.) or outside counsel
- Always note the limitations of the sources searched

---

### Incident Brief

Rapid briefing for developing situations that require immediate legal attention (data breaches, litigation threats, regulatory inquiries, IP disputes, etc.).

#### Workflow

1. Accept the incident topic or description
2. Rapidly scan all connected sources for relevant context:
   - **Email**: Communications about the incident
   - **Chat**: Real-time discussions and escalations
   - **Documents**: Relevant policies, response plans, insurance coverage
   - **Calendar**: Scheduled response meetings
   - **CLM**: Affected contracts, indemnification provisions, insurance requirements
3. Compile into an actionable incident brief

#### Output Format

```
## Incident Brief: [Topic]
**Prepared**: [timestamp]
**Classification**: [severity assessment if determinable]

### Situation Summary
[What is known about the incident]

### Timeline
[Chronological summary of events based on available sources]

### Immediate Legal Considerations
[Regulatory notification requirements, preservation obligations, privilege concerns]

### Relevant Agreements
[Contracts, insurance policies, or other agreements that may be implicated]

### Internal Response
[What response activity has already occurred based on email/chat]

### Key Contacts
[Relevant internal and external contacts identified from sources]

### Recommended Immediate Actions
1. [Most urgent action]
2. [Second priority]
3. [etc.]

### Information Gaps
[What is not yet known and needs to be determined]

### Sources Checked
[What was searched and what was not available]
```

#### Important Notes for Incident Briefs
- Speed matters. Produce the brief quickly with available information rather than waiting for complete information
- Flag any litigation hold or preservation obligations immediately
- Note privilege considerations (mark the brief as attorney-client privileged / work product if appropriate)
- If the incident may involve a data breach, flag applicable notification deadlines (e.g., 72 hours for GDPR)
- Recommend outside counsel engagement if the matter is significant

## General Notes

- If sources are unavailable, note the gaps prominently so the user knows what was not checked
- For daily briefs, learn the user's preferences over time (what they find useful, what they want filtered out)
- Briefs should be actionable: every item should have a clear next step or reason for inclusion
- Keep briefs concise. Link to source materials rather than reproducing them in full
````

</details>
