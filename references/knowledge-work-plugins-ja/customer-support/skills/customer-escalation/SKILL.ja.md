# 専門担当に引き継ぐ

[総合目次](../../../README.md) ｜ [顧客サポート](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/skills/customer-escalation/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`customer-support/skills/customer-escalation/SKILL.md`

## 定義情報

- 登録名　`customer-escalation`
- 用途　エンジニアリング、製品、または完全なコンテキストでリーダーシップのエスカレーションをパッケージ化します。 バグが通常のサポートを超えて工学的注意を必要とするとき、複数の顧客は同じ問題を報告し、顧客はチュンに脅迫しているか、問題はSLAを過ぎて解散しました。
- 引数の例　" `<issue summary>` [顧客名]"


# /customer-escalation

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

エンジニアリング、製品、またはリーダーシップのための構造化されたエスカレーション・ブリーフにサポート・の問題をパッケージ化します。コンテキストを収集し、再生手順を構成し、ビジネスへの影響を評価し、適切なエスカレーション・ターゲットを特定します。

## 使い方

``````text
/customer-escalation `<issue description>` [顧客名またはアカウント]
``````

例
- `/customer-escalation API は ACme 社に対して 500 個のエラーを間接的に返す`
- `/customer-escalation データのエクスポートは行方不明 — 今週報告した3人の顧客`
- `/customer-escalation SSO ログインループで、すべてのエンタープライズ顧客に影響を与える`
- `/customer-escalation 顧客を脅かす 監査ログ機能の不足を克服`

## 作業の流れ

### 1. 課題を理解する

入力をパースし、決定します。

- **壊れたか、または必要とされるもの** : コア技術や製品の問題
- **誰が影響を受けたのか** : 特定の顧客、セグメント、またはすべてのユーザー
- **どのくらいの期間** : スタートした時、いつですか? 待ち合わせ期間は?
- **試行錯誤** : トラブルシューティングや回避策の試み
- **エスカレーターが今なぜ** : 通常のサポートよりも、この必要性の注意を得られるもの

下記の「サポートにおけるEscalate対ハンドル」の基準でこの保証エスカレーションを確認するには、ご使用ください。

### 2. ギャザーコンテキスト

利用可能な情報源から関連情報をまとめる:

- **～サポートプラットフォーム** : 関連チケット、通信のタイムライン、前のトラブルシューティング
- **～CRM**(接続されている場合):アカウントの詳細、キーの連絡先、前のエスカレーション
- **~~chat**:この問題に関する内部議論、他の顧客からの同様の報告
- **～プロジェクトトラッカー**(接続されている場合):関連するバグ報告や機能要求、エンジニアリング状況
- **～ナレッジベース～** : 既知の問題や回避策、関連文書

### 3. 業務への影響を評価

影響次元を使用して、quantify:

- **パンス** : 顧客/ユーザーがどのように影響を受けたか?成長?
- **奥行 奥行** : ブロックされた対不便?
- **期間** : どのくらいの時間が経ちますか?
- **返品について** : リスクで攻撃する? 取引の終了は影響を受けますか?
- **時間の圧力** : 期限が切れますか?

### 4.エスカレーションターゲットを決定する

エスカレーション層を使用して、L2サポート、エンジニアリング、製品、セキュリティ、またはリーダーシップの適切なターゲットを特定します。

### 5. 構造の再生ステップ(バグのために)

問題がバグの場合、以下の再生手順のベストプラクティスに従って、環境の詳細と証拠で明確な再プロステップを文書化します。

### 6.エスカレーションブリーフを生成

``````text
## エスカレーション: [1行まとめ]

**重症度:** [ 演算 / 高 / 中]
**ターゲットチーム:** [エンジニアリング/製品/セキュリティ/リーダーシップ]
**報告:** [お名前/チーム]
**日程:** [当日の日付]

### ソリューション
- **顧客影響:** [和風と何の]
- **ワークフローの影響:** [できないもの]
- **リスクの回復:** [適用可能]
- **キュー内の時間:** [この問題が起きた期間]

### 課題の記述
[問題の説明をクリア、簡潔に — 3-5 文]

### 蜂が結ばれるもの
1. [トラブルシューティングのステップと結果]
2. [トラブルシューティングのステップと結果]
3. [トラブルシューティングのステップと結果]

### 再生産ステップ
[該当する場合 — 下記の形式に従ってください]
1. [ステップ]
2. [ステップ]
3. [ステップ]
期待: [X]
実際のところ: [Y]
環境: [詳細]

### 顧客コミュニケーション
- **顧客への最終更新:** [日時と通信内容]
- **顧客の期待:** [いつ、いつから期待しているのか]
- **エスカレーションリスク:** [Xで解決しない場合、さらにエスカレートしますか?]

### 必要なもの
- [特筆すべき — 「根本原因を誘導する」, 「優先順位決定する」,
  「Xで製品決定を下す」と「Yのために例外を承認する」
- **締め切り:** [このニーズの解像度やアップデートが必要]

### 支持のコンテキスト
- [関連チケット・リンク]
- [内部ディスカッションスレッド]
- [ドキュメントまたはログ]
``````

### 7. 次のステップを提供して下さい

エスカレーションを生成した後:
- 「目標チームに1~~chatチャンネルでこれを投稿したいですか?
- 「顧客を暫定的な反応で更新するの?」
- 「このチェックをするためにフォローアップリマインダーを設定するにはどうすればよいですか?
- 「現状で顧客面の更新をしたのは?」

---

## サポートのEscalate対ハンドルへのいつ

### サポートのハンドル:
- 問題は、文書化されたソリューションまたは既知の回避策を持っています
- 解決できる設定やセットアップの問題です
- 顧客は指導か訓練を、固定ではないです必要とします
- 問題は、文書化された代替手段で知られた制限です
- 以前同様のチケットはサポートレベルで解決しました

### エスカレート時:
- **テクニカル** : バグ確認、コード修正、インフラ調査、データの破損や損失が必要
- **複雑さ**: 問題は診断するサポートの能力を超えて、アクセスサポートを必要としません、カスタム実装を含みます
- **ソリューション** : 複数のお客さまが、生産システムに影響を受け、リスク・セキュリティ上の問題に対するデータの整合性
- **営業品目** : リスクの高い顧客、SLA侵害が著しいまたは発生した、顧客要求の執行関与
- **タイムタイム** : SLAを超えて問題が開かれ、顧客は不当に長く待っています。通常のサポートチャネルは進行しません
- **パターン** : 同一の課題は3社以上で報告し、想定通りに修正された問題を再発し、時間をかけて重症度を増大させる。

## エスカレーション・ティアーズ

### L1 → L2 (サポートエスカレーション)
**から:** フロントラインサポート
**に:** シニアサポート/テクニカルサポートスペシャリスト
**場合:** 課題は、より深い調査、専門的製品知識、または高度なトラブルシューティングが必要です
**含めるもの:** チケットの要約、すでに試した手順、顧客コンテキスト

### L2 → エンジニアリング
**から:** シニアサポート
**に:** エンジニアリングチーム(関連製品領域)
**場合:** 確認されたバグ、インフラの問題、コード変更が必要、システムレベルの調査が必要です
**含めるもの:** 完全な再生のステップ、環境の細部、丸太または間違いメッセージ、ビジネス影響、顧客のタイムライン

### L2 → プロダクト
**から:** シニアサポート
**に:** 製品の管理
**場合:** 顧客痛み、設計の決定が必要とされる特徴ギャップは顧客の期待に一致しません、競争の顧客の必要性優先順位付けを要求します
**含めるもの:** 顧客使用事例、ビジネスインパクト、要求頻度、競争力のある圧力(既知の場合)

### 任意の → セキュリティ
**から:** あらゆるサポート層
**に:** セキュリティチーム
**場合:** 潜在的なデータ暴露、不正なアクセス、脆弱性報告、コンプライアンスの懸念
**含めるもの:** 観察されたもの、誰/何が潜在的に影響を受けるのか、即時に摂取される条件の手順、緊急評価
**注意:** セキュリティエスカレーションは、通常のティアの進行を迂回します。あなたのレベルに関係なくすぐにエスカレート

### リーダーシップ
**から:** 任意の階層(通常L2または管理者)
**に:** リーダーシップ、エグゼクティブチームのサポート
**場合:** 顧客を脅かす高収益、Churn、SLA の重大なアカウントへの侵害、クロスファンクションの決定が必要、ポリシーに必要な例外、PRまたは法的リスク
**含めるもの:** 完全なビジネスのコンテキスト、リスクでの収益、試行されたもの、特定の決定または行動が必要になったもの、期限

## 業務への影響評価

エスケーラリングするとき、可能な影響を定量化します。

### 衝撃寸法

| 寸法: | 回答の質問 |
|-----------|-------------------|
| **パンス** | 顧客や利用者が何件影響を受けているのか?成長しているのか? |
| **奥行 奥行** | どのくらい深刻な影響を受けますか?ブロックされた対不便ですか? |
| **期間** | どのくらいの時間が経ちますか? 重要なのはどれくらいの時間ですか? |
| **返品について** | リスクのARRは何ですか? 取引が影響を受けているか? |
| **評判の評判** | ここが公開されるの?参考顧客ですか? |
| **契約条件** | SLAは侵害されていますか?契約義務はありますか? |

### 重症度ショートハンド

- **重要なポイント** : リスク、セキュリティ侵害、または複数の高値の顧客による生産ダウン、データ処理。即時に注意が必要です。
- **グレード** : 主要機能が壊れ、鍵の顧客ブロック、リスクでSLA。同じ日の注意が必要です。
- **メディス** : 労働問題、重要なが緊急のビジネスへの影響は重要ではありません。今週の注意が必要です。

## 複製工程を書く

優れた再生手順は、バグエスカレーションで最も価値のあるものの1つです。 これらの慣行に従ってください:

1. **きれいな状態から始める** : 開始点(アカウントタイプ、設定、権限)を記述する
2. **具体的に** : 「ダッシュボード画面右上の「エクスポート」ボタンを「エクスポートする」ではなくクリックします。
3. **正確な値を含める** : 特定の入力、日付、ID を使用して「一部のデータを入力する」ではなく、
4. **環境に注意** : ブラウザ、OS、アカウントタイプ、機能フラグ、プランレベル
5. **頻度を捕獲して下さい** : 常に再現性? 断続的?特定の条件下だけ?
6. **証拠を含める** : スクリーンショット、エラーメッセージ(正確なテキスト)、ネットワークログ、コンソール出力
7. **ルールを守っていることに注意** : 「ChromeとFirefoxでテスト済み」と「アカウント固有のものではなく、テストアカウントに再現」

## エスカレーション後のフォローアップキャデンス

エスカレーションして忘れてはいけません。顧客関係の所有権を維持します。

| 重症度 | 内部フォローアップ | 顧客更新 |
|----------|-------------------|-----------------|
| **重要なポイント** | 毎回2時間 | 毎～2時間(またはSLA) |
| **グレード** | 毎回4時間 | 毎時4～8時間 |
| **メディス** | 日报社(7月1日) | 1-2営業日ごとに |

### フォローアップアクション
- 受取チームで進行確認
- 新規情報がない場合でも、顧客を更新(「まだ調査中です。ここまで知っている」)
- 状況が変化するかどうか、重症度を調整します(苦境または悪化)
- 監査証書のチケットのすべての更新を文書化
- 解決したときにループを閉じる:顧客で確認し、内部の追跡を更新し、学習をキャプチャします

## 脱エスカレーション

エスカレーションがエスカレーションされるわけではありません。エスカレートは次の場合に行われます:
- 根本原因が発見され、サポート解決可能な問題です
- 顧客をブロック解除するという問題が起きています。
- 問題はそれ自体を解決します(しかしまだ文書の根本原因)
- 新たな情報が重症度評価を変えます

脱エスカレーション時:
- エスカレーションしたチームを通知します。
- 解像度でチケットを更新
- 決断の顧客の変形
- 未来の参考のために学んだこと

## エスカレーションベストプラクティス

1. 常にインパクトを定量化 — 漠然としたエスカレーションが優先的に得られる
2. バグの再現手順を含めて — これは #1 のエンジニアリングニーズです
3. 必要なものについて明確にしてください。 "investigate" 対 "fix" 対 "decide" は異なる要求です
4. 期限を設定し、通信する — 期限のない緊急性があいまい
5. 技術的な問題のエスケーラ化後も、顧客関係の所有権を維持
6. 積極的にフォローアップ — 受信チームがあなたに来るのを待つことはありません
7. ドキュメントすべて — エスカレーション・トレイルはパターンの検出とプロセスの改善に価値があります

---

<details>
<summary>原文を開く</summary>

````text
---
name: customer-escalation
description: Package an escalation for engineering, product, or leadership with full context. Use when a bug needs engineering attention beyond normal support, multiple customers report the same issue, a customer is threatening to churn, or an issue has sat unresolved past its SLA.
argument-hint: "<issue summary> [customer name]"
---

# /customer-escalation

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Package a support issue into a structured escalation brief for engineering, product, or leadership. Gathers context, structures reproduction steps, assesses business impact, and identifies the right escalation target.

## Usage

```
/customer-escalation <issue description> [customer name or account]
```

Examples:
- `/customer-escalation API returning 500 errors intermittently for Acme Corp`
- `/customer-escalation Data export is missing rows — 3 customers reported this week`
- `/customer-escalation SSO login loop affecting all Enterprise customers`
- `/customer-escalation Customer threatening to churn over missing audit log feature`

## Workflow

### 1. Understand the Issue

Parse the input and determine:

- **What's broken or needed**: The core technical or product issue
- **Who's affected**: Specific customer(s), segment, or all users
- **How long**: When did this start? How long has the customer been waiting?
- **What's been tried**: Any troubleshooting or workarounds attempted
- **Why escalate now**: What makes this need attention beyond normal support

Use the "When to Escalate vs. Handle in Support" criteria below to confirm this warrants escalation.

### 2. Gather Context

Pull together relevant information from available sources:

- **~~support platform**: Related tickets, timeline of communications, previous troubleshooting
- **~~CRM** (if connected): Account details, key contacts, previous escalations
- **~~chat**: Internal discussions about this issue, similar reports from other customers
- **~~project tracker** (if connected): Related bug reports or feature requests, engineering status
- **~~knowledge base**: Known issues or workarounds, relevant documentation

### 3. Assess Business Impact

Using the impact dimensions below, quantify:

- **Breadth**: How many customers/users affected? Growing?
- **Depth**: Blocked vs. inconvenienced?
- **Duration**: How long has this been going on?
- **Revenue**: ARR at risk? Pending deals affected?
- **Time pressure**: Hard deadline?

### 4. Determine Escalation Target

Using the escalation tiers below, identify the right target: L2 Support, Engineering, Product, Security, or Leadership.

### 5. Structure Reproduction Steps (for bugs)

If the issue is a bug, follow the reproduction step best practices below to document clear repro steps with environment details and evidence.

### 6. Generate Escalation Brief

```
## ESCALATION: [One-line summary]

**Severity:** [Critical / High / Medium]
**Target team:** [Engineering / Product / Security / Leadership]
**Reported by:** [Your name/team]
**Date:** [Today's date]

### Impact
- **Customers affected:** [Who and how many]
- **Workflow impact:** [What they can't do]
- **Revenue at risk:** [If applicable]
- **Time in queue:** [How long this has been an issue]

### Issue Description
[Clear, concise description of the problem — 3-5 sentences]

### What's Been Tried
1. [Troubleshooting step and result]
2. [Troubleshooting step and result]
3. [Troubleshooting step and result]

### Reproduction Steps
[If applicable — follow the format below]
1. [Step]
2. [Step]
3. [Step]
Expected: [X]
Actual: [Y]
Environment: [Details]

### Customer Communication
- **Last update to customer:** [Date and what was communicated]
- **Customer expectation:** [What they're expecting and by when]
- **Escalation risk:** [Will they escalate further if not resolved by X?]

### What's Needed
- [Specific ask — "investigate root cause", "prioritize fix",
  "make product decision on X", "approve exception for Y"]
- **Deadline:** [When this needs resolution or an update]

### Supporting Context
- [Related tickets or links]
- [Internal discussion threads]
- [Documentation or logs]
```

### 7. Offer Next Steps

After generating the escalation:
- "Want me to post this in a ~~chat channel for the target team?"
- "Should I update the customer with an interim response?"
- "Want me to set a follow-up reminder to check on this?"
- "Should I draft a customer-facing update with the current status?"

---

## When to Escalate vs. Handle in Support

### Handle in Support When:
- The issue has a documented solution or known workaround
- It's a configuration or setup issue you can resolve
- The customer needs guidance or training, not a fix
- The issue is a known limitation with a documented alternative
- Previous similar tickets were resolved at the support level

### Escalate When:
- **Technical**: Bug confirmed and needs a code fix, infrastructure investigation needed, data corruption or loss
- **Complexity**: Issue is beyond support's ability to diagnose, requires access support doesn't have, involves custom implementation
- **Impact**: Multiple customers affected, production system down, data integrity at risk, security concern
- **Business**: High-value customer at risk, SLA breach imminent or occurred, customer requesting executive involvement
- **Time**: Issue has been open beyond SLA, customer has been waiting unreasonably long, normal support channels aren't progressing
- **Pattern**: Same issue reported by 3+ customers, recurring issue that was supposedly fixed, increasing severity over time

## Escalation Tiers

### L1 → L2 (Support Escalation)
**From:** Frontline support
**To:** Senior support / technical support specialists
**When:** Issue requires deeper investigation, specialized product knowledge, or advanced troubleshooting
**What to include:** Ticket summary, steps already tried, customer context

### L2 → Engineering
**From:** Senior support
**To:** Engineering team (relevant product area)
**When:** Confirmed bug, infrastructure issue, needs code change, requires system-level investigation
**What to include:** Full reproduction steps, environment details, logs or error messages, business impact, customer timeline

### L2 → Product
**From:** Senior support
**To:** Product management
**When:** Feature gap causing customer pain, design decision needed, workflow doesn't match customer expectations, competing customer needs require prioritization
**What to include:** Customer use case, business impact, frequency of request, competitive pressure (if known)

### Any → Security
**From:** Any support tier
**To:** Security team
**When:** Potential data exposure, unauthorized access, vulnerability report, compliance concern
**What to include:** What was observed, who/what is potentially affected, immediate containment steps taken, urgency assessment
**Note:** Security escalations bypass normal tier progression — escalate immediately regardless of your level

### Any → Leadership
**From:** Any tier (usually L2 or manager)
**To:** Support leadership, executive team
**When:** High-revenue customer threatening churn, SLA breach on critical account, cross-functional decision needed, exception to policy required, PR or legal risk
**What to include:** Full business context, revenue at risk, what's been tried, specific decision or action needed, deadline

## Business Impact Assessment

When escalating, quantify impact where possible:

### Impact Dimensions

| Dimension | Questions to Answer |
|-----------|-------------------|
| **Breadth** | How many customers/users are affected? Is it growing? |
| **Depth** | How severely are they impacted? Blocked vs. inconvenienced? |
| **Duration** | How long has this been going on? How long until it's critical? |
| **Revenue** | What's the ARR at risk? Are there pending deals affected? |
| **Reputation** | Could this become public? Is it a reference customer? |
| **Contractual** | Are SLAs being breached? Are there contractual obligations? |

### Severity Shorthand

- **Critical**: Production down, data at risk, security breach, or multiple high-value customers affected. Needs immediate attention.
- **High**: Major functionality broken, key customer blocked, SLA at risk. Needs same-day attention.
- **Medium**: Significant issue with workaround, important but not urgent business impact. Needs attention this week.

## Writing Reproduction Steps

Good reproduction steps are the single most valuable thing in a bug escalation. Follow these practices:

1. **Start from a clean state**: Describe the starting point (account type, configuration, permissions)
2. **Be specific**: "Click the Export button in the top-right of the Dashboard page" not "try to export"
3. **Include exact values**: Use specific inputs, dates, IDs — not "enter some data"
4. **Note the environment**: Browser, OS, account type, feature flags, plan level
5. **Capture the frequency**: Always reproducible? Intermittent? Only under certain conditions?
6. **Include evidence**: Screenshots, error messages (exact text), network logs, console output
7. **Note what you've ruled out**: "Tested in Chrome and Firefox — same behavior" "Not account-specific — reproduced on test account"

## Follow-up Cadence After Escalation

Don't escalate and forget. Maintain ownership of the customer relationship.

| Severity | Internal Follow-up | Customer Update |
|----------|-------------------|-----------------|
| **Critical** | Every 2 hours | Every 2-4 hours (or per SLA) |
| **High** | Every 4 hours | Every 4-8 hours |
| **Medium** | Daily | Every 1-2 business days |

### Follow-up Actions
- Check with the receiving team for progress
- Update the customer even if there's no new information ("We're still investigating — here's what we know so far")
- Adjust severity if the situation changes (better or worse)
- Document all updates in the ticket for audit trail
- Close the loop when resolved: confirm with customer, update internal tracking, capture learnings

## De-escalation

Not every escalation stays escalated. De-escalate when:
- Root cause is found and it's a support-resolvable issue
- A workaround is found that unblocks the customer
- The issue resolves itself (but still document root cause)
- New information changes the severity assessment

When de-escalating:
- Notify the team you escalated to
- Update the ticket with the resolution
- Inform the customer of the resolution
- Document what was learned for future reference

## Escalation Best Practices

1. Always quantify impact — vague escalations get deprioritized
2. Include reproduction steps for bugs — this is the #1 thing engineering needs
3. Be clear about what you need — "investigate" vs. "fix" vs. "decide" are different asks
4. Set and communicate a deadline — urgency without a deadline is ambiguous
5. Maintain ownership of the customer relationship even after escalating the technical issue
6. Follow up proactively — don't wait for the receiving team to come to you
7. Document everything — the escalation trail is valuable for pattern detection and process improvement
````

</details>
