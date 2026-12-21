# 勘定残高を照合する

[総合目次](../../../README.md) ｜ [経理・財務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/reconciliation/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`finance/skills/reconciliation/SKILL.md`

## 定義情報

- 登録名　`reconciliation`
- 用途　マネージド、銀行口座、またはサードパーティのデータにGL残高を比較することでアカウントを関連付けます。銀行の調整、GL-to-subledgerリREC、社内の調整、および関連する項目の特定および分類を行うときに使用します。
- 引数の例　" `<account>` [期間]


# コンサルティング

**重要** : 調整ワークフローを補助するが、財務アドバイスを提供していない。署名前の有資格の財務専門家によるすべての調整は検討されるべきである。

方法論とアカウントの調整のためのベストプラクティス,GL-to-subledgerを含む, 銀行の調整, そして、社内. 項目の分類を調整カバー, 老化分析, エスカレーション.

## 調整タイプ

### サブレッジャーの調整にGL

一般的なレジャー管理アカウント残高を詳細のサブレジャー残高と比較します。

**一般的なアカウント:**
- 受取可能なアカウント(GL制御とARの補助金)
- 支払可能なアカウント(GLコントロールとAPのサブレジャーエイジング)
- 固定資産(GL制御対固定資産登録)
- 在庫(GL制御と在庫評価レポート)
- 事前払い費用(GLコントロール対前払い償却スケジュール)
- 有利子負債(GL制御対立詳細スケジュール)

**プロセス:**
1. 制御アカウントの期間終了時のGL残高をプル
2. サブレッジャーの試用残高または同日の詳細なレポートをプル
3. 投稿がリアルタイムの場合、合計を比較する
4. 差分を調べる(投稿のタイミング、マニュアルエントリが反映されていない、インターフェイスエラー)

**違いの一般的な原因:**
- 制御アカウントに投稿されたマニュアルジャーナルエントリが、サブレッガーに反映されていない
- サブレッガー取引はまだGLにインターフェイスされていない
- バッチ投稿におけるタイミングの違い
- サブレッダ調整なしでGLのリクラシファイエントリ
- システムインターフェイスのエラーや投稿が失敗しました

### 銀行の承諾

銀行口座残高にGLキャッシュバランスを比較します。

**プロセス:**
1. 末期の銀行口座残高を取得する
2. 同じ日付でGLキャッシュ口座残高を引き出します
3. 優れたチェックを識別する(発行済ではなく銀行でクリアされていない)
4. 入金をトランジットで識別する(GLに記録されているが銀行によってはまだ信用されていない)
5. 銀行の手数料、興味、またはGLに記録されていない調整を識別します
6. 両サイドを調節バランス調整に調整

**標準フォーマット:**

``````text
銀行口座ごとの残高: $XX,XXX
Add: 輸送中の預金 $X,XXX
非表示: チェック ($X,XXX)
Add/Less: 銀行エラー $X,XXX
調整された銀行残高: $XX,XXX

一般的なレジャーごとの残高: $XX,XXX
Add: 興味/クレジットが録画されていない $X,XXX
以後:銀行手数料が記録されていない($X、XXX)
Add/Less: GL エラー $X,XXX
調整されたGLバランス:$XX、XXX

差分: $0.00
``````

### 相互会社再構成

関連するエンティティティティティティ間でバランスを調整し、網を統合でゼロにすること。

**プロセス:**
1. 各団体のペアのための相互会社受取可能/支払可能なバランスを引っ張って下さい
2. Entity A の受取人を比較します。 摂氏 B から Entity B へのペイアブルをエンティティ A に
3. 差分を識別し、解決する
4. 社内の取引が両側に記録されていることを確認し、
5. 排除エントリの統合が正しいことを確認する

**違いの一般的な原因:**
- 一つの団体が記録した取引は、他の事業者ではなく(引用)
- 各事業者が使用するFXレートの異なる
- ミス分類(社内対第三者)
- 失効した金額または不適用された支払い
- 異なる期間のカットオフのプラクティスをエンティティティ

## アイテムの調整 分類

### カテゴリー1: タイミングの違い

通常の処理のタイミングで存在し、行動なしでクリアするアイテム:

- **顕著なチェック:** 発行済のチェックとGL、銀行クリアランス
- **輸送中の預金:** 入金はGL、銀行口座の決済
- **トランザクションの転送:** 1つのシステムに掲示されたものの、他のシステムへのインターフェイスを保留
- **承認の保留:** 投稿承認を一元に待たせた取引

**期待される決断:** これらの項目は、通常の処理サイクル(通常1-5営業日)内でクリアする必要があります。 必要なエントリを調整する必要はありません。

### カテゴリー2: 調整が必要

ジャーナルエントリを正しいものにする必要がある項目:

- **未確認の銀行手数料:** 銀行手数料、ワイヤーチャージ、返品手数料
- **未確認の興味:** 銀行/貸し手からの利益または費用
- **記録の間違い:** 間違った金額、間違ったアカウント、重複
- **エントリーを見逃す:** 他者への応募がない場合、システム内の取引
- **分類の間違い:** 正しく記録されたが、間違ったアカウントで

**アクション:** ジャーナルエントリを調整してGLまたはサブレジャーを修正する準備をします。

### 分類3:調査を要求して下さい

すぐに説明できない項目:

- **未確認の相違:** 明らかな原因のない変化
- **争訟項目:** 締約国間での金額
- **高齢者の優れたアイテム:** 予想される時間枠内でクリアされていない項目
- **未説明の相違を取消して下さい:** それぞれの期間に表示される同じ種類の違い

**アクション:** 根本原因を調べ、文書の見つかり、解決しない場合はエスカレートします。

## 優れたアイテムの老化分析

アイテムを再調整する年齢を追跡して、エスカレーションが必要な階段項目を特定します。

| 年齢のバケツ | 状態 | 対応 |
|-----------|--------|--------|
| 0-30 日 | 流れの | モニター — 通常処理サイクル内で |
| 31-60日 | エイジング | 調査 — アイテムがクリアされていない理由に従う |
| 61-90日 | オーバーデュー | Escalate — 監督者、文書調査に通知する |
| 90日以上 | スタトル | 管理にエスカレート — 潜在的な書き込みオフや調整が必要 |

### エイジングレポート形式

| アイテム # | 説明 | 株式について | 日 起源 | 年齢(日) | 分類 | 状態 | 担当者 |
|--------|-------------|--------|-----------------|------------|----------|--------|-------|
| 1      | [詳細] | のりば,XXX | [日程] | XX         | [タイプ] | [ステータス] | [お名前] |

### トレンド

アイテムの合計を時間をかけて調整して、成長バランスを識別します。

- 前の期間に合計の優れたアイテムを比較する
- アイテムの総調整が物質的なしきい値を超えた場合のフラグ
- 期間を超えてアイテムが増えている期間が増加している場合のフラグ
- 再発項目を毎回表示させる(プロセスの問題を示す)

## エスカレーションの境界

組織のリスク許容に基づいてエスカレーショントリガーを定義します。

| トリガー | 閾値(例) | エスカレーション |
|---------|---------------------|------------|
| 個々の項目の量 | > $10,000 | スーパーバイザーのレビュー |
| 個々の項目の量 | > $50,000 | コントローラレビュー |
| トータルリフォームアイテム | > $100,000 | コントローラレビュー |
| アイテム年齢 | > 60 日 | スーパーバイザーフォローアップ |
| アイテム年齢 | > 90 日 | コントローラ/管理レビュー |
| 比類なき違い | 任意の金額 | 閉じることができない — 解決または文書 |
| 成長傾向 | 3+連続期間 | プロセス改善調査 |

※注:組織の物質的なレベルとリスクを優先して、しきい値を設定してください。上記例はイラストです。*

## 調整のベストプラクティス

1. **タイムライン:** 定休日の期限内に完全調整(通常T+3～T+5営業日)
2. **完全性:** 定義された周波数ですべてのバランスシートアカウントを相互に調整(材料アカウントの場合は月単位、材料の四半期ごとに)
3. **ドキュメント:** 再調整には、すべての再調整項目の準備、査読、日付、および明確な説明が含まれます。
4. **委任:** 再会する者は、そのアカウントで取引を処理する者と同じ人ではない
5. **フォロースルー:** 開いたアイテムを解像度に追跡する — アイテムをそのまま先に運ぶのではなく、
6. **根本原因分析:** 再調整項目の再編成、調査および基礎工程問題の修正のため
7. **標準化:** 一貫性のあるテンプレートと手順をすべてのアカウントで使用
8. **保持:** 組織の文書保持ポリシーごとに、調整とサポートの詳細を維持

---

<details>
<summary>原文を開く</summary>

````text
---
name: reconciliation
description: Reconcile accounts by comparing GL balances to subledgers, bank statements, or third-party data. Use when performing bank reconciliations, GL-to-subledger recs, intercompany reconciliations, or identifying and categorizing reconciling items.
argument-hint: "<account> [period]"
---

# Reconciliation

**Important**: This skill assists with reconciliation workflows but does not provide financial advice. All reconciliations should be reviewed by qualified financial professionals before sign-off.

Methodology and best practices for account reconciliation, including GL-to-subledger, bank reconciliations, and intercompany. Covers reconciling item categorization, aging analysis, and escalation.

## Reconciliation Types

### GL to Subledger Reconciliation

Compare the general ledger control account balance to the detailed subledger balance.

**Common accounts:**
- Accounts receivable (GL control vs AR subledger aging)
- Accounts payable (GL control vs AP subledger aging)
- Fixed assets (GL control vs fixed asset register)
- Inventory (GL control vs inventory valuation report)
- Prepaid expenses (GL control vs prepaid amortization schedule)
- Accrued liabilities (GL control vs accrual detail schedules)

**Process:**
1. Pull GL balance for the control account as of period end
2. Pull subledger trial balance or detail report as of the same date
3. Compare totals — they should match if posting is real-time
4. Investigate any differences (timing of posting, manual entries not reflected, interface errors)

**Common causes of differences:**
- Manual journal entries posted to the control account but not reflected in the subledger
- Subledger transactions not yet interfaced to the GL
- Timing differences in batch posting
- Reclassification entries in the GL without subledger adjustment
- System interface errors or failed postings

### Bank Reconciliation

Compare the GL cash balance to the bank statement balance.

**Process:**
1. Obtain the bank statement balance as of period end
2. Pull the GL cash account balance as of the same date
3. Identify outstanding checks (issued but not cleared at the bank)
4. Identify deposits in transit (recorded in GL but not yet credited by bank)
5. Identify bank charges, interest, or adjustments not yet recorded in GL
6. Reconcile both sides to an adjusted balance

**Standard format:**

```
Balance per bank statement:         $XX,XXX
Add: Deposits in transit            $X,XXX
Less: Outstanding checks           ($X,XXX)
Add/Less: Bank errors               $X,XXX
Adjusted bank balance:              $XX,XXX

Balance per general ledger:         $XX,XXX
Add: Interest/credits not recorded  $X,XXX
Less: Bank fees not recorded       ($X,XXX)
Add/Less: GL errors                 $X,XXX
Adjusted GL balance:                $XX,XXX

Difference:                         $0.00
```

### Intercompany Reconciliation

Reconcile balances between related entities to ensure they net to zero on consolidation.

**Process:**
1. Pull intercompany receivable/payable balances for each entity pair
2. Compare Entity A's receivable from Entity B to Entity B's payable to Entity A
3. Identify and resolve differences
4. Confirm all intercompany transactions have been recorded on both sides
5. Verify elimination entries are correct for consolidation

**Common causes of differences:**
- Transactions recorded by one entity but not the other (timing)
- Different FX rates used by each entity
- Misclassification (intercompany vs third-party)
- Disputed amounts or unapplied payments
- Different period-end cut-off practices across entities

## Reconciling Item Categorization

### Category 1: Timing Differences

Items that exist because of normal processing timing and will clear without action:

- **Outstanding checks:** Checks issued and recorded in GL, pending bank clearance
- **Deposits in transit:** Deposits made and recorded in GL, pending bank credit
- **In-transit transactions:** Items posted in one system but pending interface to the other
- **Pending approvals:** Transactions awaiting approval to post in one system

**Expected resolution:** These items should clear within the normal processing cycle (typically 1-5 business days). No adjusting entry needed.

### Category 2: Adjustments Required

Items that require a journal entry to correct:

- **Unrecorded bank charges:** Bank fees, wire charges, returned item fees
- **Unrecorded interest:** Interest income or expense from bank/lender
- **Recording errors:** Wrong amount, wrong account, duplicates
- **Missing entries:** Transactions in one system with no corresponding entry in the other
- **Classification errors:** Correctly recorded but in the wrong account

**Action:** Prepare adjusting journal entry to correct the GL or subledger.

### Category 3: Requires Investigation

Items that cannot be immediately explained:

- **Unidentified differences:** Variances with no obvious cause
- **Disputed items:** Amounts contested between parties
- **Aged outstanding items:** Items that have not cleared within expected timeframes
- **Recurring unexplained differences:** Same type of difference appearing each period

**Action:** Investigate root cause, document findings, escalate if unresolved.

## Aging Analysis for Outstanding Items

Track the age of reconciling items to identify stale items requiring escalation:

| Age Bucket | Status | Action |
|-----------|--------|--------|
| 0-30 days | Current | Monitor — within normal processing cycle |
| 31-60 days | Aging | Investigate — follow up on why item has not cleared |
| 61-90 days | Overdue | Escalate — notify supervisor, document investigation |
| 90+ days | Stale | Escalate to management — potential write-off or adjustment needed |

### Aging Report Format

| Item # | Description | Amount | Date Originated | Age (Days) | Category | Status | Owner |
|--------|-------------|--------|-----------------|------------|----------|--------|-------|
| 1      | [Detail]    | $X,XXX | [Date]          | XX         | [Type]   | [Status] | [Name] |

### Trending

Track reconciling item totals over time to identify growing balances:

- Compare total outstanding items to prior period
- Flag if total reconciling items exceed materiality threshold
- Flag if number of items is growing period over period
- Identify recurring items that appear every period (may indicate process issue)

## Escalation Thresholds

Define escalation triggers based on your organization's risk tolerance:

| Trigger | Threshold (Example) | Escalation |
|---------|---------------------|------------|
| Individual item amount | > $10,000 | Supervisor review |
| Individual item amount | > $50,000 | Controller review |
| Total reconciling items | > $100,000 | Controller review |
| Item age | > 60 days | Supervisor follow-up |
| Item age | > 90 days | Controller / management review |
| Unreconciled difference | Any amount | Cannot close — must resolve or document |
| Growing trend | 3+ consecutive periods | Process improvement investigation |

*Note: Set thresholds based on your organization's materiality level and risk appetite. The examples above are illustrative.*

## Reconciliation Best Practices

1. **Timeliness:** Complete reconciliations within the close calendar deadline (typically T+3 to T+5 business days after period end)
2. **Completeness:** Reconcile all balance sheet accounts on a defined frequency (monthly for material accounts, quarterly for immaterial)
3. **Documentation:** Every reconciliation should include preparer, reviewer, date, and clear explanation of all reconciling items
4. **Segregation:** The person who reconciles should not be the same person who processes transactions in that account
5. **Follow-through:** Track open items to resolution — do not just carry items forward indefinitely
6. **Root cause analysis:** For recurring reconciling items, investigate and fix the underlying process issue
7. **Standardization:** Use consistent templates and procedures across all accounts
8. **Retention:** Maintain reconciliations and supporting detail per your organization's document retention policy
````

</details>
