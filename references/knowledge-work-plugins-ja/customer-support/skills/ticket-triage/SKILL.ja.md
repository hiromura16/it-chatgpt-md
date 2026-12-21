# 問い合わせを分類し優先順位を付ける

[総合目次](../../../README.md) ｜ [顧客サポート](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/skills/ticket-triage/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`customer-support/skills/ticket-triage/SKILL.md`

## 定義情報

- 登録名　`ticket-triage`
- 用途　サポートチケットや顧客の問題のトリエージと優先順位付け。新しいチケットが入っていて、分類が必要になったら、P1-P4優先を割り当て、どのチームが処理すべきかを決定し、またはルーティングする前に重複したまたは既知の問題かどうかを確認します。
- 引数の例　"<ticket or issue description>"


# /ticket-triage

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

着信サポートチケットや顧客問題の解決、優先順位付け、ルート化。提案された応急対応で構造化されたトライア評価を生成します。

## 使い方

``````text
/ticket-triage <ticket text, customer message, or issue description>
``````

例
- `/ticket-triage お客様がダッシュボードが今朝から空白のページを見せていると述べています`
- `/ticket-triage 「今月2回サブスクリプションを請求しました」`
- `/ticket-triage ユーザーは、SSO を接続できません。コールバック URL で 403 エラーが発生します。`
- `/ticket-triage 特集:PDFとしてレポートをエクスポートしたい`

## 作業の流れ

### 1. 課題を解析する

入力およびエキスを読んで下さい:

- **コア問題** : 実際に体験しているお客様は何ですか?
- **症状** : 特定の動作やエラーが表示されるのは?
- **顧客コンテキスト** : 誰ですか?アカウントの詳細、プランレベル、または履歴は利用できますか?
- **緊急信号** : ブロックされているか?この制作は? どのユーザーが影響したのか?
- **感情的な状態** : 不満、混乱、問題の要因、エスケーラリング?

### 2. 分類し、優先順位を付ける

カテゴリの分類と優先フレームワークを使用して、以下:

- 割り当てる **第一次カテゴリー** (バグ、ハウツー、機能リクエスト、課金、アカウント、統合、セキュリティ、データ、パフォーマンス) およびオプションの二次カテゴリ
- 割り当てる **優先順位** (P1-P4) 衝撃と緊急性に基づく
- **製品エリア** の問題を識別する 問題は、

### 3. 重複し、既知の問題をチェックする

ルーティングの前に、利用可能なソースを確認してください。

- **～サポートプラットフォーム** : 類似の開いているか最近解決されたチケットを検索
- **～ナレッジベース～** : 既知の問題や既存の文書のチェック
- **～プロジェクトトラッカー** : 既存のバグ報告や機能リクエストがあるかどうか確認

重複検出プロセスを以下に適用します。

### 4. ルーティングを決定

ルーティングルールを使用して、カテゴリと複雑さに基づいて、どのチームやキューがこれを処理するべきかをお勧めします。

### 5. トリム出力を発生させます

``````text
## トライエイジ:【ワンライン問題まとめ】

**カテゴリー:** [対象者] / [該当する場合の二次]
**優先順位:** [P1-P4] — [Brief 正当化]
**プロダクト区域:** [エリア/チーム]

### 課題まとめ
【2～3 お客さまが体験している内容の文章要】

### 主要情報
- **顧客:** [既知の場合には名前/アカウント]
- **影響:** [誰が影響を受けたのか]
- **回避策:** [可燃性/不可/未知]
- **関連チケット:** [見つかった場合、同様の問題へのリンク]
- **既知の問題:** [はい] リンク / なし / チェック

### ルーティングの推奨事項
**交通アクセス:** [チームまたはキュー]
**理由:** [理由]

### 初期処理の提案
【お客様第一の対応を徹底】問題の認識、
期待を置き、利用できるかどうかの回避を提供します。
先頭の代わりに、自動応答テンプレートを使用します。

### 内部注記
- [このエージェントが取り上げるための追加コンテキストはどれも追加で利用可能]
- 【バグのあったら、ヒントを再生成】
- [拡張トリガーで視聴できます]
``````

### 6. 次のステップを提供して下さい

トリアージを提示した後:
- 「お客様に対する完全な対応を図ってもらえますか?
- 「この問題のコンテキストを調べる」
- 「トラッカーでよくあるバグなのか、チェックしたいですか?
- 「これにエスカレートするの?/customer-escalationでパッケージ化できる」

---

## 分類 税理士

チケットを全て割り当てる **第一次カテゴリー** 任意に **二次カテゴリー** :

| 分類 | 説明 | 信号の単語 |
|----------|-------------|-------------|
| **バグ** | 誤って、または予期しないと、製品が美化されます | エラー、壊れた、クラッシュ、機能しない、予期しない、誤った、失敗 |
| **ハウツー** | お客さまは、製品の使用に関するご案内をお願いしております。 | どうすれば、どこにあるか、設定、設定、ヘルプをすることができます |
| **特徴 要求** | 顧客は存在しない能力を望んでいます | 希望するなら、私はできる、任意の計画を要求する |
| **請求する** | 支払い、サブスクリプション、請求書、または価格設定の問題 | Charge, invoice, payment, subscription, refund, upgrade, downgrade |
| **アカウント** | 口座アクセス、許可、設定、ユーザー管理 | ログイン、パスワード、アクセス、許可、SSO、ロックアウト、サインインできません |
| **統合統合** | サードパーティのツールやAPIに接続する問題 | API, webhook, integration, connect, OAuth, sync, third-party |
| **セキュリティ** | セキュリティ上の懸念、データアクセス、またはコンプライアンスの質問 | データ侵害、不正な、コンプライアンス、GDPR、SOC 2、脆弱性 |
| **コンテンツ** | データ品質、移行、インポート/エクスポートの問題 | データの不足、エクスポート、インポート、移行、誤ったデータ、重複 |
| **パフォーマンス** | スピード、信頼性、可用性の問題 | Slow, timeout, latency, down, unavailable, degraded |

### カテゴリー決定のヒント

- 顧客が報告する場合 **両方とも** バグと機能リクエスト、バグはプライマリ
- バグによりログインできない場合は、カテゴリが**バグ**(アカウントなし)です。rootはカテゴリを駆動します
- 「今は仕事に使われて、そうじゃない」 = **バグ**
- 「違う仕事をしたい」= **特徴 要求**
- 「どうしたらいいのか?」 = **ハウツー**
- 疑わしい時は、 **バグ** に傾く。 却下よりも調べる方が良い

## 優先フレームワーク

### P1 — 重要な
**基準:** 生産システムダウン、データ損失または破損、セキュリティ侵害、すべてのユーザーまたはほとんどのユーザーが影響を受ける。

- お客様が製品をご利用いただけません。
- データの紛失、破損、露出
- セキュリティーインシデントが進行中
- 問題はスコープ内で悪化または拡大しています

**SLAの予想:** 1時間以内に応答。 解決または緩和されるまで連続作業。 1〜2時間ごとに更新。

### P2 — 高
**基準:** 機能が壊れ、重要なワークフローブロック、多くのユーザーが影響を受ける、回避策なし。

- コアワークフローは壊れていますが、部分的に使用可能です
- 複数のユーザーが影響を受けるか、または重要なアカウントが影響される
- 問題は時間感度の高い作業をブロックしています
- 合理的な回避策が存在しません

**SLAの予想:** 4時間以内に回答。 一日中アクティブ調査。 4時間ごとに更新。

### P3 — ミディアム
**基準:** 部分的に壊れた、利用可能な回避策、単一ユーザーまたは小さなチームが影響を受ける。

- 機能が正しく機能しないが、回避策が存在している
- 問題は不便ですが、重要な作業をブロックしない
- 単一ユーザーまたは小規模なチームが影響を受ける
- お客様が急激にエスケープされていない

**SLAの予想:** 1営業日以内に回答。3営業日以内に解決または更新する。

### P4 — 低い
**基準:** 未成年者、化粧品問題、一般的な質問、機能要求。

- 機能性に影響を与えない化粧品やUIの問題
- 機能の要求および高められた考え
- 一般的な質問やお問い合わせ
- シンプルで文書化されたソリューションの問題

**SLAの予想:** 2営業日以内に対応。通常のペースでの解像度。

### 優先エスカレーショントリガー

自動的に優先する:
- SLA が許すよりも、お客様が長く待たせてきた
- 複数のお客さまが同じ問題を報告(特許検出)
- 顧客は明示的にエスカレートや役員の関与を言及します
- 職場で勤務を中止する回避策
- スコープ内での問題が拡大します(より多くのユーザー、より多くのデータ、新しい症状)

## ルールのルール

コースチケットは、カテゴリと複雑性に基づいて:

| 参照するスキル | いつか |
|----------|------|
| **層 1 (フロントラインサポート)** | 質問、文書化されたソリューション、請求の問い合わせ、パスワードリセットに関する既知の問題 |
| **層2(上級サポート)** | 調査、複雑な構成、統合トラブルシューティング、アカウントの問題が必要なバグ |
| **エンジニアリング** | コード修正、インフラの問題、パフォーマンス劣化が必要なバグの確認 |
| **産品展示** | 重要な要求、設計決定、ワークフローギャップを伴った機能要求 |
| **セキュリティ** | データアクセスの懸念、脆弱性レポート、コンプライアンスに関する質問 |
| **Billing/Finance** | 返金リクエスト、契約紛争、複雑な請求調整 |

## 重複検出

新規のチケットやルーティングを作成する前に、重複をチェックしてください。

1. **症状から探す** : 同様のエラーメッセージや説明でチケットを探す
2. **顧客から探す** : お客様が同じ問題のチケットをお持ちの場合、確認
3. **製品エリアから探す** : 同エリアの最近のチケットを探す
4. **既知の問題をチェック** : 既知の問題と比較

**重複が見つからない場合:**
- 新規チケットを既存のチケットにリンクする
- 追跡されている既知の問題である顧客を通知します。
- 新規レポートから既存のチケットに新しい情報を追加
- 新規のレポートが緊急時(影響を受けたお客様など)を追加した場合、Bump優先

## カテゴリ別自動応答テンプレート

### Bug — 初期の応答
``````text
報告をありがとうございます。【特異的な影響】についてご確認いただけます。
作品の破壊は、あなたの仕事にかかっています。

これを[優先]として記録し、当社のチームは
調査。 [回避策が存在する場合: "その間に、あなたは
ワークアラウンドをすることができます。

見つけたものを「SLAの時間枠」内に更新します。
``````

### 方法 - 初期応答
``````text
よくある質問! [直接回答やドキュメントへのリンク]

[もっと複雑になら:「一歩を踏み出そう」
[手順またはガイダンス]

助けるかどうか、またはフォローアップを持っているかどうかを私に知らせてください。
ご質問
``````

### 機能リクエスト — 初期応答
``````text
今回、この提案をありがとう — なぜ【機能】なのか分かりやすくなります。
ワークフローに価値がある。

これを文書化し、製品チームと共有しました。
特定のタイムラインにコミットできないが、フィードバック
ロードマップの優先順位を直接通知します。

[代替が存在した場合:「その間に、あなたは見つけるかもしれません
[代替] 何かを同様の達成のために有用である。
``````

### 請求 — 初期の応答
``````text
請求の問題は、迅速な注意が必要であることを理解しています。 私に聞かせてください
あなたのためにこれを見てください。

[矯正:解像度の詳細]
[複雑にしたら:「今すぐアカウントを見直して、アカウントが持つ」
[時間枠] 内の回答]
``````

### セキュリティ — 初期の応答
``````text
これをフラグを立てていただきありがとうございます — 私たちは、セキュリティ上の懸念を払っています
真剣に検討中です。

調査のために、セキュリティチームにこれをエスカレーションしました。
弊社では、お客様の「タイムフレーム」内での検索結果についてご確認いただけます。

【アクションが必要の場合】「その間に、おすすめ
[保護作用]
``````

## トライアジベストプラクティス

1. 分類する前に、フルチケットを読む — 後でメッセージのコンテキストはしばしば評価を変更します
2. 引用語句 **根本原因** , だけでなく、単なる症状が記述
3. 優先的に疑問に思うと、より高い側面のerr - それは見逃されたSLAから回復するよりも、エスカレートをデエスカレートしやすくなります
4. ルーティング前の重複や既知の問題は常にチェック
5. 次回の人がコンテキストをすばやく拾うのに役立つ内部メモを書く
6. 重複調査を避けるために既にチェックされているか、または除外したものを含める
7. フラグパターン — 同じ問題が繰り返し見ていると、個々のチケットが優先的に低い場合でもパターンをエスカレートします

---

<details>
<summary>原文を開く</summary>

````text
---
name: ticket-triage
description: Triage and prioritize a support ticket or customer issue. Use when a new ticket comes in and needs categorization, assigning P1-P4 priority, deciding which team should handle it, or checking whether it's a duplicate or known issue before routing.
argument-hint: "<ticket or issue description>"
---

# /ticket-triage

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Categorize, prioritize, and route an incoming support ticket or customer issue. Produces a structured triage assessment with a suggested initial response.

## Usage

```
/ticket-triage <ticket text, customer message, or issue description>
```

Examples:
- `/ticket-triage Customer says their dashboard has been showing a blank page since this morning`
- `/ticket-triage "I was charged twice for my subscription this month"`
- `/ticket-triage User can't connect their SSO — getting a 403 error on the callback URL`
- `/ticket-triage Feature request: they want to export reports as PDF`

## Workflow

### 1. Parse the Issue

Read the input and extract:

- **Core problem**: What is the customer actually experiencing?
- **Symptoms**: What specific behavior or error are they seeing?
- **Customer context**: Who is this? Any account details, plan level, or history available?
- **Urgency signals**: Are they blocked? Is this production? How many users affected?
- **Emotional state**: Frustrated, confused, matter-of-fact, escalating?

### 2. Categorize and Prioritize

Using the category taxonomy and priority framework below:

- Assign a **primary category** (bug, how-to, feature request, billing, account, integration, security, data, performance) and an optional secondary category
- Assign a **priority** (P1–P4) based on impact and urgency
- Identify the **product area** the issue maps to

### 3. Check for Duplicates and Known Issues

Before routing, check available sources:

- **~~support platform**: Search for similar open or recently resolved tickets
- **~~knowledge base**: Check for known issues or existing documentation
- **~~project tracker**: Check if there's an existing bug report or feature request

Apply the duplicate detection process below.

### 4. Determine Routing

Using the routing rules below, recommend which team or queue should handle this based on category and complexity.

### 5. Generate Triage Output

```
## Triage: [One-line issue summary]

**Category:** [Primary] / [Secondary if applicable]
**Priority:** [P1-P4] — [Brief justification]
**Product area:** [Area/team]

### Issue Summary
[2-3 sentence summary of what the customer is experiencing]

### Key Details
- **Customer:** [Name/account if known]
- **Impact:** [Who and what is affected]
- **Workaround:** [Available / Not available / Unknown]
- **Related tickets:** [Links to similar issues if found]
- **Known issue:** [Yes — link / No / Checking]

### Routing Recommendation
**Route to:** [Team or queue]
**Why:** [Brief reasoning]

### Suggested Initial Response
[Draft first response to the customer — acknowledge the issue,
set expectations, provide workaround if available.
Use the auto-response templates below as a starting point.]

### Internal Notes
- [Any additional context for the agent picking this up]
- [Reproduction hints if it's a bug]
- [Escalation triggers to watch for]
```

### 6. Offer Next Steps

After presenting the triage:
- "Want me to draft a full response to the customer?"
- "Should I search for more context on this issue?"
- "Want me to check if this is a known bug in the tracker?"
- "Should I escalate this? I can package it with /customer-escalation."

---

## Category Taxonomy

Assign every ticket a **primary category** and optionally a **secondary category**:

| Category | Description | Signal Words |
|----------|-------------|-------------|
| **Bug** | Product is behaving incorrectly or unexpectedly | Error, broken, crash, not working, unexpected, wrong, failing |
| **How-to** | Customer needs guidance on using the product | How do I, can I, where is, setting up, configure, help with |
| **Feature request** | Customer wants a capability that doesn't exist | Would be great if, wish I could, any plans to, requesting |
| **Billing** | Payment, subscription, invoice, or pricing issues | Charge, invoice, payment, subscription, refund, upgrade, downgrade |
| **Account** | Account access, permissions, settings, or user management | Login, password, access, permission, SSO, locked out, can't sign in |
| **Integration** | Issues connecting to third-party tools or APIs | API, webhook, integration, connect, OAuth, sync, third-party |
| **Security** | Security concerns, data access, or compliance questions | Data breach, unauthorized, compliance, GDPR, SOC 2, vulnerability |
| **Data** | Data quality, migration, import/export issues | Missing data, export, import, migration, incorrect data, duplicates |
| **Performance** | Speed, reliability, or availability issues | Slow, timeout, latency, down, unavailable, degraded |

### Category Determination Tips

- If the customer reports **both** a bug and a feature request, the bug is primary
- If they can't log in due to a bug, category is **Bug** (not Account) — root cause drives the category
- "It used to work and now it doesn't" = **Bug**
- "I want it to work differently" = **Feature request**
- "How do I make it work?" = **How-to**
- When in doubt, lean toward **Bug** — it's better to investigate than dismiss

## Priority Framework

### P1 — Critical
**Criteria:** Production system down, data loss or corruption, security breach, all or most users affected.

- The customer cannot use the product at all
- Data is being lost, corrupted, or exposed
- A security incident is in progress
- The issue is worsening or expanding in scope

**SLA expectation:** Respond within 1 hour. Continuous work until resolved or mitigated. Updates every 1-2 hours.

### P2 — High
**Criteria:** Major feature broken, significant workflow blocked, many users affected, no workaround.

- A core workflow is broken but the product is partially usable
- Multiple users are affected or a key account is impacted
- The issue is blocking time-sensitive work
- No reasonable workaround exists

**SLA expectation:** Respond within 4 hours. Active investigation same day. Updates every 4 hours.

### P3 — Medium
**Criteria:** Feature partially broken, workaround available, single user or small team affected.

- A feature isn't working correctly but a workaround exists
- The issue is inconvenient but not blocking critical work
- A single user or small team is affected
- The customer is not escalating urgently

**SLA expectation:** Respond within 1 business day. Resolution or update within 3 business days.

### P4 — Low
**Criteria:** Minor inconvenience, cosmetic issue, general question, feature request.

- Cosmetic or UI issues that don't affect functionality
- Feature requests and enhancement ideas
- General questions or how-to inquiries
- Issues with simple, documented solutions

**SLA expectation:** Respond within 2 business days. Resolution at normal pace.

### Priority Escalation Triggers

Automatically bump priority up when:
- Customer has been waiting longer than the SLA allows
- Multiple customers report the same issue (pattern detected)
- The customer explicitly escalates or mentions executive involvement
- A workaround that was in place stops working
- The issue expands in scope (more users, more data, new symptoms)

## Routing Rules

Route tickets based on category and complexity:

| Route to | When |
|----------|------|
| **Tier 1 (frontline support)** | How-to questions, known issues with documented solutions, billing inquiries, password resets |
| **Tier 2 (senior support)** | Bugs requiring investigation, complex configuration, integration troubleshooting, account issues |
| **Engineering** | Confirmed bugs needing code fixes, infrastructure issues, performance degradation |
| **Product** | Feature requests with significant demand, design decisions, workflow gaps |
| **Security** | Data access concerns, vulnerability reports, compliance questions |
| **Billing/Finance** | Refund requests, contract disputes, complex billing adjustments |

## Duplicate Detection

Before creating a new ticket or routing, check for duplicates:

1. **Search by symptom**: Look for tickets with similar error messages or descriptions
2. **Search by customer**: Check if this customer has an open ticket for the same issue
3. **Search by product area**: Look for recent tickets in the same feature area
4. **Check known issues**: Compare against documented known issues

**If a duplicate is found:**
- Link the new ticket to the existing one
- Notify the customer that this is a known issue being tracked
- Add any new information from the new report to the existing ticket
- Bump priority if the new report adds urgency (more customers affected, etc.)

## Auto-Response Templates by Category

### Bug — Initial Response
```
Thank you for reporting this. I can see how [specific impact]
would be disruptive for your work.

I've logged this as a [priority] issue and our team is
investigating. [If workaround exists: "In the meantime, you
can [workaround]."]

I'll update you within [SLA timeframe] with what we find.
```

### How-to — Initial Response
```
Great question! [Direct answer or link to documentation]

[If more complex: "Let me walk you through the steps:"]
[Steps or guidance]

Let me know if that helps, or if you have any follow-up
questions.
```

### Feature Request — Initial Response
```
Thank you for this suggestion — I can see why [capability]
would be valuable for your workflow.

I've documented this and shared it with our product team.
While I can't commit to a specific timeline, your feedback
directly informs our roadmap priorities.

[If alternative exists: "In the meantime, you might find
[alternative] helpful for achieving something similar."]
```

### Billing — Initial Response
```
I understand billing issues need prompt attention. Let me
look into this for you.

[If straightforward: resolution details]
[If complex: "I'm reviewing your account now and will have
an answer for you within [timeframe]."]
```

### Security — Initial Response
```
Thank you for flagging this — we take security concerns
seriously and are reviewing this immediately.

I've escalated this to our security team for investigation.
We'll follow up with you within [timeframe] with our findings.

[If action is needed: "In the meantime, we recommend
[protective action]."]
```

## Triage Best Practices

1. Read the full ticket before categorizing — context in later messages often changes the assessment
2. Categorize by **root cause**, not just the symptom described
3. When in doubt on priority, err on the side of higher — it's easier to de-escalate than to recover from a missed SLA
4. Always check for duplicates and known issues before routing
5. Write internal notes that help the next person pick up context quickly
6. Include what you've already checked or ruled out to avoid duplicate investigation
7. Flag patterns — if you're seeing the same issue repeatedly, escalate the pattern even if individual tickets are low priority
````

</details>
