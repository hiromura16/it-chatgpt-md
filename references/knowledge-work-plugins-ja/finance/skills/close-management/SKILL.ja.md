# 決算作業を管理する

[総合目次](../../../README.md) ｜ [経理・財務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/close-management/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`finance/skills/close-management/SKILL.md`

## 定義情報

- 登録名　`close-management`
- 用途　月間クローズのプロセスをタスクシーケンシング、依存関係、ステータストラッキングで管理します。クローズカレンダーの計画、クローズの進捗状況の追跡、ブロッカーを特定したり、クローズなアクティビティを日単位で実行するときに使用します。
- 利用者による呼び出し　`false`


# クローズ管理

**重要** : 経営ワークフローのクローズを補助するが、財務アドバイスを提供していない。全てのクローズド・アクティビティは、有資格のある金融専門家によって審査されるべきである。

月間クローズチェックリスト、タスクシーケンシングと依存関係、ステータストラッキング、および日常的に整理された一般的なクローズアクティビティ。

## 月間終了 クローズ チェックリスト

### 休館日(月2～3営業日)

- [ ] カレンダーと期限を閉じてすべての投稿者に通知する
- [ ] AP、AR、給与、および財務に関する締切りの手順を確認します。
- [ ] サブシステムが正常に処理されることを確認します(ERP、給与、銀行)
- [ ] 銀行の完全事前調整(一日中活動中)
- [ ] 潜在的なaccrualニーズのためのオープン購入注文のレビュー
- [ ] 決済処理スケジュールをクローズタイムラインで確認
- [ ] 知られた異常な取引に関する情報を収集

### 定休日 1日目(T+1:月次営業日)

- [ ] サブレガーモジュールが終えている処理をすべて確認
- [ ] 受け取られた商品/サービスのためのAPのaccrualsを実行しますが、請求されていません
- [ ] 郵便給与記入と給与計算(月間取引の場合)
- [ ] 月間キャッシュレシートと分配金を発行
- [ ] 社内取引を投稿し、カウンターパーティーで確認
- [ ] 銀行の最終声明との完全な銀行の調整
- [ ] 固定資産非推奨化を実行
- [ ] 郵便前払いの費用償却

### 定休日 2日目(T+2)

- [ ] 完全な収益認識エントリと延期された収益調整
- [ ] 残留資格のジャーナルエントリをすべて投稿する
- [ ] AR の補助者の完全な調整
- [ ] AP の補助金の完全な調整
- [ ] レコード在庫調整(該当する場合)
- [ ] FX の為替表鑑定書を外国通貨残高に投稿
- [ ] バランスシートアカウントの調整を開始

### 休みの日 3 (T+3)

- [ ] バランスシートの調整をすべて完了
- [ ] 調整中に識別されたジャーナルエントリを調整する
- [ ] 社内の完全解約と排除エントリ
- [ ] 予備試験残高と所得ステートメントを実行
- [ ] 所得文の予備フラックス分析を実行
- [ ] 素材の分散を調査し、解決

### クローズデー4(T+4)

- [ ] 税制品(消費税、消費税、財産税)
- [ ] 株式総数(株式報酬、自己株式)
- [ ] ジャーナルエントリの全てを確定 — ソフトクローズ
- [ ] 財務諸表(P&L、BS、CF)の生成
- [ ] 詳細なフラックス解析を行い、バリスの説明を準備する
- [ ] 財務諸表および主要な指標の管理レビュー

### 休館日 5 (T+5)

- [ ] 管理レビューから最終調整を投稿する
- [ ] 財務諸表の確定 — 難易度
- [ ] ERP/GLシステム内の期間をロックする
- [ ] ステークホルダーへの財務報告パッケージの配布
- [ ] 実際の結果に基づく予測/プロジェクトの更新
- [ ] プロセス改善を識別する、近いレトロスペクティブを実行

## タスク シーケンシングと依存関係

### 依存症マップ

次のタスクが始まる前に、タスクは完了しなければならないものによって組織されます。

``````text
LEVEL 1(依存関係なし — T+1ですぐに開始できます):
├──現金レシート/分配記録
├──銀行の声明
├──給与処理・資格
├──資産非推奨化の実行を修正
├── 前払い償却
├──AP accrualの準備
└──Intercompany取引投稿

レベル2(レベル1の完了により):
├──銀行の和解(現金エントリー+銀行口座)
├── 収益認識(ニーズ:課金/配送データ最終決定)
├── AR のサブレッジャーの調整(全ての収益/キャッシュエントリ)
├── APサブレッジャーの調整(APエントリー/アクチュアリング)
├── FXリファレーション(関連:全ての外貨のエントリー)
└── JEs の残留(全てのソースデータの見直し)

LEVEL 3 (レベル2の完了によって):
├──全てのバランスシートの調整(Neds:全JEs掲載)
├──社内の和解(取材・取材)
├── 再会からエントリーを調整する
└──予備試験残高

LEVEL 4(レベル3の完了により):
├──税制(税金前確定申告)
├── エキティロールフォワード
├── 統合と排除
├── 財務諸表
└── 予備フラックス解析

LEVEL 5(レベル4の完了により):
├──経営レビュー
├──最終調整
├──ハードクローズ/期間ロック
├── 財務報告パッケージ
└──予報更新
``````

### 重要な道

重要なパスは、最小限のクローズ期間を決定します。典型的な重要なパス:

``````text
Cash/AP/AR エントリー → サブレッジャーの調整 → バランスシートのリク →
  税務規定 → ドラフト財務 → 経営検討 → 堅実なクローズ
``````

閉じるのを短くするには:
- レベル1エントリー(減価償却、前払い償却、標準accruals)を自動生成
- 月間事前調整口座(継続的再調整)
- 並列処理独立した調整
- 提出後期の提出の結果で明確な期限を設定する
- 標準化されたテンプレートを使用して、調整の事前処理時間を削減

## ステータス追跡とレポート

### ステータスダッシュボードを閉じる

それぞれのクローズタスクを次の属性で追跡します。

| タスク | 担当者 | デッドライン | 状態 | ブロッサー | 補足 |
|------|-------|----------|--------|---------|-------|
| [タスク名] | [パーソン/ロール] | [T+N日目] | 開始しない / 進行中 / 完了 / ブロック | [ブロックすると、ブロック解除する] | [アニーノート] |

### ステータス定義

- **開始しない:** タスクはまだ始まっていない(依存関係を待ちます)
- **進行状況:** タスクは積極的に取り組んでいます
- **完了:** タスクが終了し、レビュー/承認済み
- **ブロックされる:** 依存関係、欠落データ、問題によりタスクが進行できない
- **リスク:** タスクは進行中だが、期限が満たさない

### 日頃定休状態会議(推奨)

休館期間中は、簡単な(15分)の日中スタンドアップをします。

1. **ステータスボードのレビュー:** タスクを開いたままにし、後ろにあるタスクをフラグする
2. **ブロックを識別します。** タスクの完了を防ぐ問題のあらゆる面
3. **再割り当てまたはエスカレート:** 所有権またはエスカレートブロッカーを素早く解決する
4. **タイムラインの更新:** リスクが発生した場合、全体的なクローズタイムラインへの影響を評価する

### タイムを追跡するメトリックを閉じる

| メトリック | 定義定義 | ターゲット |
|--------|-----------|--------|
| クローズ期間 | 期間終了からハードクローズまでの営業日 | 時間を節約して下さい |
| # 柔らかさの近いの後で項目を調節することの | 管理レビュー中に投稿されたエントリ | 最小化 |
| # 遅延タスクの | 期限が過ぎたタスクが完了しました | ゼロ |
| # 再調整例外の | 調査が必要な項目の調整 | 時間を節約して下さい |
| # 安静・修正の | 閉じた後に見つかったエラー | ゼロ |

## 日別共通のクローズ活動

### 典型的な5日クローズカレンダー

| 日 時 | 主な活動 | 責任ある |
|-----|---------------|-------------|
| **T+1** | 現金の記入項目、ペイロール、APのaccruals、非推奨事項、前払いされた償却、社内間接投稿 | スタッフの会計士、給与 |
| **T+2** | 収益認識、残りのaccruals、サブレッジャーの調整(AR、AP、FA)、FX評価 | 収入の会計士、AP/AR、treasury |
| **T+3** | バランスシートの調整、社内の調整、排除、予備試験残高、予備フラックス | 会計チーム、統合 |
| **T+4** | 税務規定、株式ロールフォワード、財務諸表の作成、詳細なフラックス分析、経営レビュー | 税務、コントローラ、FP&A |
| **T+5** | 最終的な調節、懸命に閉まる、期間ロック、報告のパッケージの配分、予測の更新、レトロスペクティブ | 財務・業績ハイライト _ FP&A |

### 加速クローズ(3日間)

より近い組織をターゲットにするため:

| 日 時 | 主な活動 |
|-----|---------------|
| **T+1** | 投稿されたすべてのJE(自動化+マニュアル)、すべてのサブレジャーの調整、銀行の調整、相互会社間の調整、予備試験残高 |
| **T+2** | 残高シートの調整、税制、統合、財務諸表の作成、フラックス分析、管理レビュー |
| **T+3** | 最終的な調節、堅い閉鎖、報告のパッケージ、予測の更新 |

**宿泊予約は3日間以内**
- 自動再発ジャーナルエントリ(非推奨、償却、標準のaccruals)
- 月間連続再調整(月間はすべてではありません)
- 社内自動排除
- 月間終了前のアクティビティ(締切り、見積り)
- 明確な所有権と最小限のハンドオフを持つチームをエンパワー
- リアルタイムまたはほぼリアルタイムサブシステム統合

## プロセス改善のクローズ

### 一般的なボトルネックとソリューション

| ボトルネック | 根本原因 | 解決方法 |
|-----------|-----------|---------|
| レイトAPのアクスル | 部署の支出確認を待っています | 連続したaccrual推定を実行します。 カットオフ期限を設定 |
| マニュアルジャーナルエントリ | 毎月手動で準備されたエントリーの再発 | ERP で標準再発エントリを自動化 |
| スローの調整 | 毎月のスクラッチから始める | 連続/ロール再調整を実施 |
| 社内遅延 | カウンターパーティーの確認を待ちます | 社内マッチングを自動化;厳格な期限を設定 |
| 経営レビューの変更 | 審査中に見つかった大規模な調整 | 予備審査プロセスを改善し、チームを攻撃して問題を早期にキャッチ |
| 支援書類の欠如 | ドキュメントを閉じるスクランブル | 月間ドキュメントを維持 |

### 最近の投稿

それぞれのお近くの方は、次の問い合わせをしてください。
1. これからも、この近くで行ってみてはいかがでしょうか?
2. 期待以上の理由と、なぜ?
3. 私たちが遭遇したブロッカーと、どのようにして防ぐことができるか
4. 過去に捕まえたべき財務結果には、驚きはありますか?
5. 翌月は自動化・合理化できるの?

---

<details>
<summary>原文を開く</summary>

````text
---
name: close-management
description: Manage the month-end close process with task sequencing, dependencies, and status tracking. Use when planning the close calendar, tracking close progress, identifying blockers, or sequencing close activities by day.
user-invocable: false
---

# Close Management

**Important**: This skill assists with close management workflows but does not provide financial advice. All close activities should be reviewed by qualified financial professionals.

Month-end close checklist, task sequencing and dependencies, status tracking, and common close activities organized by day.

## Month-End Close Checklist

### Pre-Close (Last 2-3 Business Days of the Month)

- [ ] Send close calendar and deadline reminders to all contributors
- [ ] Confirm cut-off procedures with AP, AR, payroll, and treasury
- [ ] Verify all sub-systems are processing normally (ERP, payroll, banking)
- [ ] Complete preliminary bank reconciliation (all but last-day activity)
- [ ] Review open purchase orders for potential accrual needs
- [ ] Confirm payroll processing schedule aligns with close timeline
- [ ] Collect information for any known unusual transactions

### Close Day 1 (T+1: First Business Day After Month-End)

- [ ] Confirm all sub-ledger modules have completed period-end processing
- [ ] Run AP accruals for goods/services received but not invoiced
- [ ] Post payroll entries and payroll accrual (if pay period straddles month-end)
- [ ] Record cash receipts and disbursements through month-end
- [ ] Post intercompany transactions and confirm with counterparties
- [ ] Complete bank reconciliation with final bank statement
- [ ] Run fixed asset depreciation
- [ ] Post prepaid expense amortization

### Close Day 2 (T+2)

- [ ] Complete revenue recognition entries and deferred revenue adjustments
- [ ] Post all remaining accrual journal entries
- [ ] Complete AR subledger reconciliation
- [ ] Complete AP subledger reconciliation
- [ ] Record inventory adjustments (if applicable)
- [ ] Post FX revaluation entries for foreign currency balances
- [ ] Begin balance sheet account reconciliations

### Close Day 3 (T+3)

- [ ] Complete all balance sheet reconciliations
- [ ] Post any adjusting journal entries identified during reconciliation
- [ ] Complete intercompany reconciliation and elimination entries
- [ ] Run preliminary trial balance and income statement
- [ ] Perform preliminary flux analysis on income statement
- [ ] Investigate and resolve material variances

### Close Day 4 (T+4)

- [ ] Post tax provision entries (income tax, sales tax, property tax)
- [ ] Complete equity roll-forward (stock compensation, treasury stock)
- [ ] Finalize all journal entries — soft close
- [ ] Generate draft financial statements (P&L, BS, CF)
- [ ] Perform detailed flux analysis and prepare variance explanations
- [ ] Management review of financial statements and key metrics

### Close Day 5 (T+5)

- [ ] Post any final adjustments from management review
- [ ] Finalize financial statements — hard close
- [ ] Lock the period in the ERP/GL system
- [ ] Distribute financial reporting package to stakeholders
- [ ] Update forecasts/projections based on actual results
- [ ] Conduct close retrospective — identify process improvements

## Task Sequencing and Dependencies

### Dependency Map

Tasks are organized by what must complete before the next task can begin:

```
LEVEL 1 (No dependencies — can start immediately at T+1):
├── Cash receipts/disbursements recording
├── Bank statement retrieval
├── Payroll processing/accrual
├── Fixed asset depreciation run
├── Prepaid amortization
├── AP accrual preparation
└── Intercompany transaction posting

LEVEL 2 (Depends on Level 1 completion):
├── Bank reconciliation (needs: cash entries + bank statement)
├── Revenue recognition (needs: billing/delivery data finalized)
├── AR subledger reconciliation (needs: all revenue/cash entries)
├── AP subledger reconciliation (needs: all AP entries/accruals)
├── FX revaluation (needs: all foreign currency entries posted)
└── Remaining accrual JEs (needs: review of all source data)

LEVEL 3 (Depends on Level 2 completion):
├── All balance sheet reconciliations (needs: all JEs posted)
├── Intercompany reconciliation (needs: both sides posted)
├── Adjusting entries from reconciliations
└── Preliminary trial balance

LEVEL 4 (Depends on Level 3 completion):
├── Tax provision (needs: pre-tax income finalized)
├── Equity roll-forward
├── Consolidation and eliminations
├── Draft financial statements
└── Preliminary flux analysis

LEVEL 5 (Depends on Level 4 completion):
├── Management review
├── Final adjustments
├── Hard close / period lock
├── Financial reporting package
└── Forecast updates
```

### Critical Path

The critical path determines the minimum close duration. Typical critical path:

```
Cash/AP/AR entries → Subledger reconciliations → Balance sheet recs →
  Tax provision → Draft financials → Management review → Hard close
```

To shorten the close:
- Automate Level 1 entries (depreciation, prepaid amortization, standard accruals)
- Pre-reconcile accounts during the month (continuous reconciliation)
- Parallel-process independent reconciliations
- Set clear deadlines with consequences for late submissions
- Use standardized templates to reduce reconciliation prep time

## Status Tracking and Reporting

### Close Status Dashboard

Track each close task with the following attributes:

| Task | Owner | Deadline | Status | Blocker | Notes |
|------|-------|----------|--------|---------|-------|
| [Task name] | [Person/role] | [Day T+N] | Not Started / In Progress / Complete / Blocked | [If blocked, what's blocking] | [Any notes] |

### Status Definitions

- **Not Started:** Task has not yet begun (may be waiting on dependencies)
- **In Progress:** Task is actively being worked on
- **Complete:** Task is finished and has been reviewed/approved
- **Blocked:** Task cannot proceed due to a dependency, missing data, or issue
- **At Risk:** Task is in progress but may not meet its deadline

### Daily Close Status Meeting (Recommended)

During the close period, hold a brief (15-minute) daily standup:

1. **Review status board:** Walk through open tasks, flag any that are behind
2. **Identify blockers:** Surface any issues preventing task completion
3. **Reassign or escalate:** Adjust ownership or escalate blockers to resolve quickly
4. **Update timeline:** If any tasks are at risk, assess impact on overall close timeline

### Close Metrics to Track Over Time

| Metric | Definition | Target |
|--------|-----------|--------|
| Close duration | Business days from period end to hard close | Reduce over time |
| # of adjusting entries after soft close | Entries posted during management review | Minimize |
| # of late tasks | Tasks completed after their deadline | Zero |
| # of reconciliation exceptions | Reconciling items requiring investigation | Reduce over time |
| # of restatements / corrections | Errors found after close | Zero |

## Common Close Activities by Day

### Typical 5-Day Close Calendar

| Day | Key Activities | Responsible |
|-----|---------------|-------------|
| **T+1** | Cash entries, payroll, AP accruals, depreciation, prepaid amortization, intercompany posting | Staff accountants, payroll |
| **T+2** | Revenue recognition, remaining accruals, subledger reconciliations (AR, AP, FA), FX revaluation | Revenue accountant, AP/AR, treasury |
| **T+3** | Balance sheet reconciliations, intercompany reconciliation, eliminations, preliminary trial balance, preliminary flux | Accounting team, consolidation |
| **T+4** | Tax provision, equity roll-forward, draft financial statements, detailed flux analysis, management review | Tax, controller, FP&A |
| **T+5** | Final adjustments, hard close, period lock, reporting package distribution, forecast update, retrospective | Controller, FP&A, finance leadership |

### Accelerated Close (3-Day Target)

For organizations targeting a faster close:

| Day | Key Activities |
|-----|---------------|
| **T+1** | All JEs posted (automated + manual), all subledger reconciliations, bank reconciliation, intercompany reconciliation, preliminary trial balance |
| **T+2** | All balance sheet reconciliations, tax provision, consolidation, draft financial statements, flux analysis, management review |
| **T+3** | Final adjustments, hard close, reporting package, forecast update |

**Prerequisites for a 3-day close:**
- Automated recurring journal entries (depreciation, amortization, standard accruals)
- Continuous reconciliation during the month (not all at month-end)
- Automated intercompany elimination
- Pre-close activities completed before month-end (cut-off, accrual estimates)
- Empowered team with clear ownership and minimal handoffs
- Real-time or near-real-time sub-system integration

## Close Process Improvement

### Common Bottlenecks and Solutions

| Bottleneck | Root Cause | Solution |
|-----------|-----------|---------|
| Late AP accruals | Waiting for department spend confirmation | Implement continuous accrual estimation; set cut-off deadlines |
| Manual journal entries | Recurring entries prepared manually each month | Automate standard recurring entries in the ERP |
| Slow reconciliations | Starting from scratch each month | Implement continuous/rolling reconciliation |
| Intercompany delays | Waiting for counterparty confirmation | Automate intercompany matching; set stricter deadlines |
| Management review changes | Large adjustments found during review | Improve preliminary review process; empower team to catch issues earlier |
| Missing supporting documents | Scrambling for documentation at close | Maintain documentation throughout the month |

### Close Retrospective Questions

After each close, ask:
1. What went well this close that we should continue?
2. What took longer than expected and why?
3. What blockers did we encounter and how can we prevent them?
4. Were there any surprises in the financial results we should have caught earlier?
5. What can we automate or streamline for next month?
````

</details>
