# 仕訳の準備をする

[総合目次](../../../README.md) ｜ [経理・財務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/journal-entry-prep/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`finance/skills/journal-entry-prep/SKILL.md`

## 定義情報

- 登録名　`journal-entry-prep`
- 用途　月間近で適切なデビット、クレジット、およびサポート文書でジャーナルエントリを用意します。 認定書、前払い償却、固定資産減価償却、給与計算、収益認識、またはマニュアルジャーナルのエントリの予約時に使用してください。
- 利用者による呼び出し　`false`


# ジャーナルエントリー準備

**重要** : ジャーナルのエントリーワークフローを補助するが、財務アドバイスを提供していない。投稿前に、全てのエントリは、資格のあるファイナンシャル専門家によって審査されるべきである。

ジャーナルエントリの準備のためのベストプラクティス、標準エントリータイプ、ドキュメント要件、およびレビューワークフロー。

## 標準的なAccrualタイプおよびそれらのエントリ

### 支払可能なAccrualsのアカウント

商品の受け取り、またはサービスが受け取られたが、期限切れに請求されていないため。

**典型的な記入項目:**
- 取引: 経費口座(または資産資格を認めた場合に資本金を)
- クレジット: 負債の責任

**計算のためのソース:**
- 確認されたレシートで購入注文を開く
- レンダリングされたが、未解決のサービスとの契約
- ベンダーの手配を回収(ユーティリティ、サブスクリプション、プロフェッショナルサービス)
- 従業員の費用報告は提出されたが、まだ処理されていない

**主な検討:**
- 下記の期間(自動逆転推奨)で逆転
- 一定期間にわたる一貫した推定方法論の期間を使用する
- 見積書(PO額、契約条件、履歴実行レート)の文書化
- 実際の対accrualを追跡して将来の見積もりを精製

### 固定資産の非推奨化

有形資産および無形資産の定期的非推奨費用を予約します。

**典型的な記入項目:**
- デビット:非推奨/償却費(部門またはコストセンターによる)
- クレジット: 累積非推奨/償却

**減価償却方法:**
- **ストレートライン:** (コスト - 給与) / 有用な生活 — 財務報告の最も一般的な
- **バランスの低下:** ネットブック値に固定レートを適用した加速方式
- **生産の単位:** 実際の使用状況や出力対予想

**主な検討:**
- 固定資産のレジスタやスケジュールから非推奨化を実行
- 新たな追加を正しい耐用年数と方法で確認する
- 書き込みが必要な処分や障害のチェック
- 書籍と税務の非推奨トラッキング間の一貫性を確保

### プリペイド費用償却

支給期間に前払い費用を償還する。

**典型的な記入項目:**
- 取引口座(保険、ソフトウェア、家賃など)
- クレジット:前払い費用

**一般的な前払いされた部門:**
- 保険料(通常12か月のポリシー)
- ソフトウェアライセンスとサブスクリプション
- プリペイド賃貸料(リース条件下で適用した場合)
- プリペイドメンテナンス契約
- 会議およびイベントの預金

**主な検討:**
- 開始/終了日と月間金額でアンサライゼーションスケジュールを維持
- 全額を要するべき任意のプリペイドアイテムのレビュー(材料量)
- 加速された償却を必要とする契約を解除または終了させるチェック
- スケジュールに新プリペイドを速やかに追加

### 給与計算

期間の補償および関連費用。

**典型的なエントリ:**

※給与(月末比でない場合の支払期限)※
- 取引:給与(部門別)
- クレジット: 破棄された給与

*本能:*
- 禁止:ボーナス費用(部門別)
- クレジット: ボーナスを承認

※特典:*
- 禁止:利点の費用
- クレジット: リスクのある利点

※給与税 保険料:*
- クレジット:給与税額
- クレジット: 破産された給与税

**主な検討:**
- 期間の営業日と支払期間に基づいて給与計算
- ボーナスのaccrualsは、プランの用語(ターゲット額、パフォーマンスメトリック、支払いタイミング)を反映しるべきです。
- 雇用主側税と利益(FICA、FUTA、健康、401kマッチ)を含める
- 法令に基づく場合、PTO/Value の責任を追跡

### 収益評価

パフォーマンスの義務と配送に基づいて収益を認識します。

**典型的なエントリ:**

*過去に不当な収益を認める:*
- 取引: 利益を延期
- クレジット:収入

*新入生収益を認める:*
- 禁止: 受取可能なアカウント
- クレジット:収入

※前売のデビア収入は、*
- 禁止: 現金/受取可能なアカウント
- クレジット: 売上を延期

**主な検討:**
- 顧客との契約のためのASC 606の5ステップフレームワークに従ってください
- 各契約における異なる性能義務を特定する
- 取引価格の決定(変数検討を含む)
- トランザクション価格をパフォーマンス義務に割り当てる
- パフォーマンスの義務が満たされているとき、収益を認める
- 監査サポートのための契約レベルの詳細を維持

## ドキュメントの要件をサポート

ジャーナルのエントリーは、次のものでなければなりません。

1. **記入項目の記述/メモ:** エントリー記録と理由の明確で具体的な説明
2. **計算サポート:** 取得した金額(形式、スケジュール、ソースデータ参照)
3. **ソース文書:** 取引やイベントの進行状況(PO番号、請求書番号、契約参照、給与登録)
4. **期間:** エントリーの会計期間は適用されます
5. **準備者の同一証明:** エントリーの準備と参加時
6. **承認:** 承認行列ごとのレビューと承認の証拠
7. **逆転の表示器:** エントリーのオートレバースと反転日にかかわらず

## 審査・承認ワークフロー

### 典型的な承認のマトリックス

| エントリータイプ | 限界の境界 | リリース |
|-----------|-----------------|----------|
| 標準的な再帰化 | 任意の金額 | 会計マネージャー |
| ノンリカール/マニュアル | &lt; $50K | 会計マネージャー |
| ノンリカール/マニュアル | $50K - $250K | コントローラー |
| ノンリカール/マニュアル | > $250K | CFO / VPファイナンス |
| トップサイド/統合 | 任意の金額 | コントローラーか上 |
| ペリヨード調整のアウト | 任意の金額 | コントローラーか上 |

※注記:組織の重要性とリスク許容度に基づいて、閾値を設定する必要があります。*

### チェックリストのレビュー

ジャーナルエントリ承認する前に、査読者は確認する必要があります。

- [ ] 等しいクレジットをデビット(エントリーがバランスをとる)
- [ ] 会計期間の修正(定額に投稿しない)
- [ ] 口座コードが存在し、取引に適している
- [ ] 計算によって数学的に正確で、サポートされる量
- [ ] 説明は、明確で、特定の、および監査目的のために十分です
- [ ] 部/コストセンター/プロジェクトプログラミングが正しい
- [ ] 治療は、事前の期間と会計方針に一貫しています
- [ ] オートレバージカルは適切に設定されます(アクスルは逆にする必要があります)
- [ ] 支援文書の完成と参考文献
- [ ] エントリー金額は、準備者の権限レベル内です。
- [ ] 既存のエントリの重複なし
- [ ] 説明や正当化の不当な金額

## 共通のエラーでチェック

1. **不均衡なエントリ:** クレジットが等しいことはありません(システムが防ぐべきではありませんが、マニュアルエントリをチェックしてください)
2. **間違った期間:** 不正確または既に閉鎖した期間に掲示されるエントリー
3. **間違った印:** クレジットまたはその逆に入力されたデビット
4. **重複したエントリ:** 同一の取引は2回記録されます(投稿前に重複をチェック)
5. **間違ったアカウント:** 不正確GLアカウント(特に同様のアカウントコード)に投稿されたエントリー
6. **逆転を欠く:** 二重カウントを起こさない、自動逆にないAccrualエントリー
7. **主任の資格:** 変更された状況に不備の発生を未更新
8. **ラウンド番号の見積もり:** 実際の計算を反映しない可能性のある総括的に丸み
9. **FX のレートを誤って:** 為替の誤った為替レートまたは日付を使用した外貨のエントリー
10. **社内の排除を欠く:** 対応する排除のない事業者間のエントリ
11. **増大エラー:** 資金を調達すべき経費、または費用を払うべき資本金
12. **切断エラー:** 配送・サービス日に基づく誤った期間に記録された取引

---

<details>
<summary>原文を開く</summary>

````text
---
name: journal-entry-prep
description: Prepare journal entries with proper debits, credits, and supporting documentation for month-end close. Use when booking accruals, prepaid amortization, fixed asset depreciation, payroll entries, revenue recognition, or any manual journal entry.
user-invocable: false
---

# Journal Entry Preparation

**Important**: This skill assists with journal entry workflows but does not provide financial advice. All entries should be reviewed by qualified financial professionals before posting.

Best practices, standard entry types, documentation requirements, and review workflows for journal entry preparation.

## Standard Accrual Types and Their Entries

### Accounts Payable Accruals

Accrue for goods or services received but not yet invoiced at period end.

**Typical entry:**
- Debit: Expense account (or capitalize if asset-qualifying)
- Credit: Accrued liabilities

**Sources for calculation:**
- Open purchase orders with confirmed receipts
- Contracts with services rendered but unbilled
- Recurring vendor arrangements (utilities, subscriptions, professional services)
- Employee expense reports submitted but not yet processed

**Key considerations:**
- Reverse in the following period (auto-reversal recommended)
- Use consistent estimation methodology period over period
- Document basis for estimates (PO amount, contract terms, historical run-rate)
- Track actual vs accrual to refine future estimates

### Fixed Asset Depreciation

Book periodic depreciation expense for tangible and intangible assets.

**Typical entry:**
- Debit: Depreciation/amortization expense (by department or cost center)
- Credit: Accumulated depreciation/amortization

**Depreciation methods:**
- **Straight-line:** (Cost - Salvage) / Useful life — most common for financial reporting
- **Declining balance:** Accelerated method applying fixed rate to net book value
- **Units of production:** Based on actual usage or output vs total expected

**Key considerations:**
- Run depreciation from the fixed asset register or schedule
- Verify new additions are set up with correct useful life and method
- Check for disposals or impairments requiring write-off
- Ensure consistency between book and tax depreciation tracking

### Prepaid Expense Amortization

Amortize prepaid expenses over their benefit period.

**Typical entry:**
- Debit: Expense account (insurance, software, rent, etc.)
- Credit: Prepaid expense

**Common prepaid categories:**
- Insurance premiums (typically 12-month policies)
- Software licenses and subscriptions
- Prepaid rent (if applicable under lease terms)
- Prepaid maintenance contracts
- Conference and event deposits

**Key considerations:**
- Maintain an amortization schedule with start/end dates and monthly amounts
- Review for any prepaid items that should be fully expensed (immaterial amounts)
- Check for cancelled or terminated contracts requiring accelerated amortization
- Verify new prepaids are added to the schedule promptly

### Payroll Accruals

Accrue compensation and related costs for the period.

**Typical entries:**

*Salary accrual (for pay periods not aligned with month-end):*
- Debit: Salary expense (by department)
- Credit: Accrued payroll

*Bonus accrual:*
- Debit: Bonus expense (by department)
- Credit: Accrued bonus

*Benefits accrual:*
- Debit: Benefits expense
- Credit: Accrued benefits

*Payroll tax accrual:*
- Debit: Payroll tax expense
- Credit: Accrued payroll taxes

**Key considerations:**
- Calculate salary accrual based on working days in the period vs pay period
- Bonus accruals should reflect plan terms (target amounts, performance metrics, payout timing)
- Include employer-side taxes and benefits (FICA, FUTA, health, 401k match)
- Track PTO/vacation accrual liability if required by policy or jurisdiction

### Revenue Recognition

Recognize revenue based on performance obligations and delivery.

**Typical entries:**

*Recognize previously deferred revenue:*
- Debit: Deferred revenue
- Credit: Revenue

*Recognize revenue with new receivable:*
- Debit: Accounts receivable
- Credit: Revenue

*Defer revenue received in advance:*
- Debit: Cash / Accounts receivable
- Credit: Deferred revenue

**Key considerations:**
- Follow ASC 606 five-step framework for contracts with customers
- Identify distinct performance obligations in each contract
- Determine transaction price (including variable consideration)
- Allocate transaction price to performance obligations
- Recognize revenue as/when performance obligations are satisfied
- Maintain contract-level detail for audit support

## Supporting Documentation Requirements

Every journal entry should have:

1. **Entry description/memo:** Clear, specific description of what the entry records and why
2. **Calculation support:** How amounts were derived (formula, schedule, source data reference)
3. **Source documents:** Reference to the underlying transactions or events (PO numbers, invoice numbers, contract references, payroll register)
4. **Period:** The accounting period the entry applies to
5. **Preparer identification:** Who prepared the entry and when
6. **Approval:** Evidence of review and approval per the authorization matrix
7. **Reversal indicator:** Whether the entry auto-reverses and the reversal date

## Review and Approval Workflows

### Typical Approval Matrix

| Entry Type | Amount Threshold | Approver |
|-----------|-----------------|----------|
| Standard recurring | Any amount | Accounting manager |
| Non-recurring / manual | < $50K | Accounting manager |
| Non-recurring / manual | $50K - $250K | Controller |
| Non-recurring / manual | > $250K | CFO / VP Finance |
| Top-side / consolidation | Any amount | Controller or above |
| Out-of-period adjustments | Any amount | Controller or above |

*Note: Thresholds should be set based on your organization's materiality and risk tolerance.*

### Review Checklist

Before approving a journal entry, the reviewer should verify:

- [ ] Debits equal credits (entry is balanced)
- [ ] Correct accounting period (not posting to a closed period)
- [ ] Account codes exist and are appropriate for the transaction
- [ ] Amounts are mathematically accurate and supported by calculations
- [ ] Description is clear, specific, and sufficient for audit purposes
- [ ] Department/cost center/project coding is correct
- [ ] Treatment is consistent with prior periods and accounting policies
- [ ] Auto-reversal is set appropriately (accruals should reverse)
- [ ] Supporting documentation is complete and referenced
- [ ] Entry amount is within the preparer's authority level
- [ ] No duplicate of an existing entry
- [ ] Unusual or large amounts are explained and justified

## Common Errors to Check For

1. **Unbalanced entries:** Debits do not equal credits (system should prevent, but check manual entries)
2. **Wrong period:** Entry posted to an incorrect or already-closed period
3. **Wrong sign:** Debit entered as credit or vice versa
4. **Duplicate entries:** Same transaction recorded twice (check for duplicates before posting)
5. **Wrong account:** Entry posted to incorrect GL account (especially similar account codes)
6. **Missing reversal:** Accrual entry not set to auto-reverse, causing double-counting
7. **Stale accruals:** Recurring accruals not updated for changed circumstances
8. **Round-number estimates:** Suspiciously round amounts that may not reflect actual calculations
9. **Incorrect FX rates:** Foreign currency entries using wrong exchange rate or date
10. **Missing intercompany elimination:** Entries between entities without corresponding elimination
11. **Capitalization errors:** Expenses that should be capitalized, or capitalized items that should be expensed
12. **Cut-off errors:** Transactions recorded in the wrong period based on delivery or service date
````

</details>
