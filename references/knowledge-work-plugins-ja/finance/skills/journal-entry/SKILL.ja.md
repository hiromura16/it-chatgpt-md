# 仕訳を作成する

[総合目次](../../../README.md) ｜ [経理・財務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/journal-entry/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`finance/skills/journal-entry/SKILL.md`

## 定義情報

- 登録名　`journal-entry`
- 用途　適切なデビット、クレジット、およびサポートの詳細でジャーナルエントリを用意します。月間accruals(AP、ペイロール、プリペイド)の予約、償却または償却の記録、収益の認識や不良な収益調整の投稿、または監査レビューのエントリーを文書化する際に使用します。
- 引数の例　" `<entry type>` [期間]


# ジャーナルエントリー準備

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

**重要** : ジャーナルのエントリーワークフローを補助するが、財務アドバイスを提供していない。投稿前に、全てのエントリは、資格のあるファイナンシャルの専門家によって審査されるべきである。

適切なデビット、クレジット、サポートの詳細、およびレビュー文書でジャーナルエントリを用意します。

## 使い方

``````text
/je <type> <period>
``````

### 引数

- `type` — ジャーナルエントリータイプ。次のいずれか:
  - `ap-accrual` — 受取された商品/サービスに対して支払可能なアクスルを支払い、まだ請求されない
  - `fixed-assets` — 固定資産および無形化のための非推奨化と償却エントリ
  - `prepaid` プリペイド費用の償却(保険、ソフトウェア、家賃など)
  - `payroll` — 給与、給付、税金、ボーナスの加算を含む給与計算
  - `revenue` — 収益の決定調整を含む収益認識エントリ
- `period` — 会計期間(例、 `2024-12` 、 `2024-Q4` 、 `2024` )

## 作業の流れ

### 1. 収集したソースデータ

~~erp または ~~data 倉庫が接続されている場合:
- 指定された期間の試行残高をプルする
- 関連するアカウントのサブレッガー詳細をプルする
- 参照のための同じタイプの前の期間の記入項目を引っ張って下さい
- 影響を受けたアカウントの現在のGL残高を特定する

データソースが接続されていない場合:
> ~~erp または ~~data 倉庫を接続して、GL データを自動的に引きます。トライアル残高データを貼り付けたり、スプレッドシートをアップロードしたりすることもできます。

ユーザーに提供するためにプロンプト:
- 影響を受けるアカウントのトライアル残高またはGL残高
- 補助的なスケジュールやサポートのスケジュール
- 参照のための事前の期間エントリ(オプション)

### 2. エントリーの計算

JE 型に基づく:

**APのAccrual:**
- 受けた商品・サービスを特定するが、期限の終了までに請求されない
- 受取人、契約者、見積りから請求額を計算する
- 取引: 経費口座(または資本金を対象とする資産口座)
- クレジット: 負債の責任

**固定資産:**
- 固定資産の登録または非推奨スケジュールをプルする
- 資産クラスと方法による期間減価償却(ストレートライン、デクライニングバランス、生産単位)
- デビット:非推奨費用(部門/コストセンター)
- クレジット: 累積非推奨

**プリペイド:**
- プリペイド償却スケジュールをプル
- プリペイドアイテムごとに期間の償却を計算する
- 取引口座:保険、ソフトウェア、家賃等による費用の勘定
- クレジット: プリペイド費用口座

**給与:**
- 日勤の給料を計算するが、まだ支払われていない
- 認定給付(健康・退職給付、PTO)の計算
- 雇用主の給与税額の計算
- ボーナスの資格を計算する(該当する場合、プラン条件に基づく)
- 取引:給与、給付費、給与税負担
- クレジット: 破棄された給与、認定給付、認定給与税

**収入:**
- 契約および性能義務の見直し
- 配送/性能に基づく収益を計算
- 繰延した収益残高を調整する
- 取引: 繰延収益(または受取可能なアカウント)
- クレジット: 収益口座(ストリーム/カテゴリ)

### 3. ジャーナルエントリーを生成

エントリーを標準形式で提示します。

``````text
ジャーナルエントリー: [タイプ] — [期間]
準備: [ユーザー]
開催日:【期間終了日】

| ライン | 口座コード | 口座名 | クレジット | クレジット | 担当部署 | メモ |
|------|-------------|--------------|-------|--------|------------|------|
| 1    | XXXX        | [お名前] | ,xxx, |        | [締切] | [詳細] |
| 2    | XXXX        | [お名前] |       | ,xxx, | [締切] | [詳細] |
|      |             | **総合TOP**    | ,xxx, | ,xxx, |            |      |

支持の細部:
- [計算基礎と仮定]
- [スケジュールや文書の対応状況について]

逆転: [はい/いいえ — もしそうなら、逆転日を指定]
``````

### 4. チェックリストのレビュー

ファイナライズする前に、確認:

- [ ] 等しいクレジットをデビット
- [ ] 正しい経理期間
- [ ] 口座コードは有効で、右側のGLアカウントにマップされます。
- [ ] 数量は、サポート情報と正しく計算されます。
- [ ] メモ/説明は、監査のために十分に明確で特定の
- [ ] 部/コストセンターのコーディングは正しい
- [ ] エントリーは、事前の期間経過処理と一貫性があります。
- [ ] 逆転フラグは適切に設定されます(accrualsは自動逆転する必要があります)
- [ ] 支援文書の参照または添付
- [ ] エントリーは、ユーザーの承認権限内にあります
- [ ] 調査が必要な異常または外来の金額はありません

### 5. 出力

提供:
1. ジャーナルの形式化されたエントリ
2. 支援計算
3. 同一タイプの事前エントリー(利用可能な場合)の比較
4. どの項目もレビューやフォローアップのためにフラグが付けられます
5. 投稿の手順(ユーザーのERPの手動入力またはアップロード形式)

---

<details>
<summary>原文を開く</summary>

````text
---
name: journal-entry
description: Prepare journal entries with proper debits, credits, and supporting detail. Use when booking month-end accruals (AP, payroll, prepaid), recording depreciation or amortization, posting revenue recognition or deferred revenue adjustments, or documenting an entry for audit review.
argument-hint: "<entry type> [period]"
---

# Journal Entry Preparation

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

**Important**: This command assists with journal entry workflows but does not provide financial advice. All entries should be reviewed by qualified financial professionals before posting.

Prepare journal entries with proper debits, credits, supporting detail, and review documentation.

## Usage

```
/je <type> <period>
```

### Arguments

- `type` — The journal entry type. One of:
  - `ap-accrual` — Accounts payable accruals for goods/services received but not yet invoiced
  - `fixed-assets` — Depreciation and amortization entries for fixed assets and intangibles
  - `prepaid` — Amortization of prepaid expenses (insurance, software, rent, etc.)
  - `payroll` — Payroll accruals including salaries, benefits, taxes, and bonus accruals
  - `revenue` — Revenue recognition entries including deferred revenue adjustments
- `period` — The accounting period (e.g., `2024-12`, `2024-Q4`, `2024`)

## Workflow

### 1. Gather Source Data

If ~~erp or ~~data warehouse is connected:
- Pull the trial balance for the specified period
- Pull subledger detail for the relevant accounts
- Pull prior period entries of the same type for reference
- Identify the current GL balances for affected accounts

If no data source is connected:
> Connect ~~erp or ~~data warehouse to pull GL data automatically. You can also paste trial balance data or upload a spreadsheet.

Prompt the user to provide:
- Trial balance or GL balances for affected accounts
- Subledger detail or supporting schedules
- Prior period entries for reference (optional)

### 2. Calculate the Entry

Based on the JE type:

**AP Accrual:**
- Identify goods/services received but not invoiced by period end
- Calculate accrual amounts from PO receipts, contracts, or estimates
- Debit: Expense accounts (or asset accounts for capitalizable items)
- Credit: Accrued liabilities

**Fixed Assets:**
- Pull the fixed asset register or depreciation schedule
- Calculate period depreciation by asset class and method (straight-line, declining balance, units of production)
- Debit: Depreciation expense (by department/cost center)
- Credit: Accumulated depreciation

**Prepaid:**
- Pull the prepaid amortization schedule
- Calculate the period amortization for each prepaid item
- Debit: Expense accounts (by type — insurance, software, rent, etc.)
- Credit: Prepaid expense accounts

**Payroll:**
- Calculate accrued salaries for days worked but not yet paid
- Calculate accrued benefits (health, retirement contributions, PTO)
- Calculate employer payroll tax accruals
- Calculate bonus accruals (if applicable, based on plan terms)
- Debit: Salary expense, benefits expense, payroll tax expense
- Credit: Accrued payroll, accrued benefits, accrued payroll taxes

**Revenue:**
- Review contracts and performance obligations
- Calculate revenue to recognize based on delivery/performance
- Adjust deferred revenue balances
- Debit: Deferred revenue (or accounts receivable)
- Credit: Revenue accounts (by stream/category)

### 3. Generate the Journal Entry

Present the entry in standard format:

```
Journal Entry: [Type] — [Period]
Prepared by: [User]
Date: [Period end date]

| Line | Account Code | Account Name | Debit | Credit | Department | Memo |
|------|-------------|--------------|-------|--------|------------|------|
| 1    | XXXX        | [Name]       | X,XXX |        | [Dept]     | [Detail] |
| 2    | XXXX        | [Name]       |       | X,XXX  | [Dept]     | [Detail] |
|      |             | **Total**    | X,XXX | X,XXX  |            |      |

Supporting Detail:
- [Calculation basis and assumptions]
- [Reference to supporting schedule or documentation]

Reversal: [Yes/No — if yes, specify reversal date]
```

### 4. Review Checklist

Before finalizing, verify:

- [ ] Debits equal credits
- [ ] Correct accounting period
- [ ] Account codes are valid and map to the right GL accounts
- [ ] Amounts are calculated correctly with supporting detail
- [ ] Memo/description is clear and specific enough for audit
- [ ] Department/cost center coding is correct
- [ ] Entry is consistent with prior period treatment
- [ ] Reversal flag is set appropriately (accruals should auto-reverse)
- [ ] Supporting documentation is referenced or attached
- [ ] Entry is within the user's approval authority
- [ ] No unusual or out-of-pattern amounts that need investigation

### 5. Output

Provide:
1. The formatted journal entry
2. Supporting calculations
3. Comparison to prior period entry of the same type (if available)
4. Any items flagged for review or follow-up
5. Instructions for posting (manual entry or upload format for the user's ERP)
````

</details>
