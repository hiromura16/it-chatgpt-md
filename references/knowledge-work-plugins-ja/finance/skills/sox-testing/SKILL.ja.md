# SOX法に基づく内部統制を検証する

[総合目次](../../../README.md) ｜ [経理・財務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/sox-testing/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`finance/skills/sox-testing/SKILL.md`

## 定義情報

- 登録名　`sox-testing`
- 用途　SOX サンプル選択を生成し、ワークペーパーのテストと評価の制御を行います。四半期または年間SOX 404テストを計画するときに使用して、制御(収益、P2P、ITGC、クローズ)のサンプルを引っ張り、テストワークペーパーテンプレートを構築したり、制御欠乏を評価したりします。
- 引数の例　" `<control area>` [期間]


# SOXコンプライアンステスト

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

**重要** : このコマンドは、SOX コンプライアンスワークフローを支援しますが、監査や法的アドバイスを提供していません。すべてのテストワークペーパーと評価は、監査文書で使用する前に、資格のある財務専門家によって審査されるべきです。

サンプル選択を生成し、テストワークペーパーの作成、ドキュメント管理評価の作成、およびSOX 404内部制御のテストテンプレートの財務レポート作成。

## 使い方

``````text
/sox <control-area> <period>
``````

### 引数

- `control-area` — コントロールエリアをテストする:
  - `revenue-recognition` — 収益サイクル制御(オーダーツーキャッシュ)
  - `procure-to-pay` または `p2p` — 調達およびAP制御(購入から支払い)
  - `payroll` — 給与処理と補償制御
  - `financial-close` — 期間終了とレポート制御
  - `treasury` — 現金管理と財務管理
  - `fixed-assets` — 資本資産のライフサイクル管理
  - `inventory` — 在庫評価と管理制御
  - `itgc` — IT全般制御(アクセス、管理変更、運用)
  - `entity-level` — エンティティレベルと監視制御
  - `journal-entries` — ジャーナルエントリ処理制御
  - 特定の制御 ID または名前
- `period` — 試験期間(例: `2024-Q4` , `2024` , `2024-H2` )

## 作業の流れ

### 1. テストへの制御を識別します

制御領域に基づいて、キー制御を識別します。 コントロール行列を提示します:

| コントロール # | 制御の記述 | 種類 | 頻度: | Key/Non-Key | リスク | アスサレーション |
|-----------|-------------------|------|-----------|-------------|------|-----------|
| [ID] は、 | [説明] | Manual/Automated/IT-Dependent | Daily/Weekly/Monthly/Quarterly/Annual | 主キー | High/Medium/Low | [CEAVOP] の使い方 |

**制御タイプ:**
- **自動化:** 手動介入無しのシステム強化制御
- **マニュアル:** 判断で人員による管理
- **IT に依存するマニュアル:** システム生成されたデータに依存する手動制御

**インサート(CEAVOP):**
- **C** 不快感 — すべての取引が記録される
- **E** xistence/職業 — 実際に発生したトランザクション
- **A** キュラシー — 数量が正しく記録される
- **V** 利用 — 資産/負債は適切に値付けされる
- **O** 債務/権利 — 資産、債務の義務の権利
- **P** 再感度・開示 — 適切に分類され、開示

### 2. サンプル サイズを定める

制御周波数とリスクに基づいてサンプルサイズを計算します。

| 制御頻度 | 人口サイズ(約) | おすすめサンプル |
|------------------|--------------------------|-------------------|
| 年間実績 | 1                        | 1 (インスタンスをテストします) |
| 四半期報告書 | 4                        | 2 |
| 月刊 月刊 | 12                       | 2-4(リスクに基づく) |
| 週刊 | 52                       | 5-15(リスクに基づく) |
| 日报社(7月1日) | ~250                     | 20-40(リスクに基づく) |
| パートランザクション | クーポン | 25-60(リスクとボリュームに基づく) |

調整:
- **リスクレベル:** リスク管理が大きい場合、より大きなサンプルが必要
- **年中行事:** 事前に不足している検査で、より大きなサンプルが必要
- **信頼性:** 外部監査人が頼る制御は、より大きなサンプルが必要な場合があります

### 3. サンプル選択を生成

適切な方法を使用して、人口からのサンプルを選択します。

**ランダム選択** (トランザクションレベルの制御のデフォルト):
- ランダムな数値を生成して、人口から特定の項目を選択
- 満期のカバレッジを確保

**体系的な選択**(定期制御用):
- ランダムなスタートポイントで固定間隔で項目を選択
- すべてのサブペリオドを横断して表現する

**ターゲット選定**(リスクベーステストのランダム化)
- 特定のリスク特性(高いドル、珍しい、期間)の項目を選択します。
- 対象となる選択のための文書の合理化

サンプルを提示して下さい:

``````text
サンプルセレクション
コントロール: [制御ID] — [説明]
期間:【試験期間】
人口: [カウント] 項目、 $[合計値]
サンプル サイズ: [N] 項目
選択方法: [ Random/Systematic/Targeted ]

| サンプル # | 取引日 | Reference/ID | 株式について | セレクション・バシス |
|----------|-----------------|--------------|--------|-----------------|
| 1        | [日程] | [参考] | のりば,XXX | ランダム |
| 2        | [日程] | [参考] | のりば,XXX | ランダム |
| ...      | ...             | ...          | ...    | ...             |
``````

### 4. テストのWorkpaperの作成

各制御のテストテンプレートを生成します。

``````text
SOX制御テスト ワークパパー
==============================
制御 #: [ID]
制御内容:【制御活動の完全解説】
管理者: [ロール/タイトル — テスターで満たされる]
制御タイプ: [ Manual/Automated/IT-Dependent マニュアル]
周波数: [制御が動作する頻度]
主制御: [はい/いいえ]
関連するアサーション: [CEAVOP]
試験期間: [期間]

試験の目的:
テスト期間中に有効に動作する[制御説明]かどうかを判断するため。

試験のプロシージャ:
1. [手順1 — 検査、検査、再処理について]
2. [ステップ2 — 取得する証拠]
3. [手順3 — 比較または検証する]
4. [ステップ4 — パフォーマンスの完全性を評価する方法]
5. [ステップ5 — パフォーマンスのタイムラインを評価する方法]

卓越したEVIDENCE:
- [書類1型 — 署名承認書等]
- [ドキュメントタイプ2 — 例、システムスクリーンショットのプレビュー表示レビュー]
- [書類3種 — 例、準備者サインオフとの調整)]

試験結果:

| サンプル # | インフォメーション | プロシージャ 1 | 手順2 | プロシージャ 3 | 結果 | 例外? | 補足 |
|----------|-----|-------------|-------------|-------------|--------|------------|-------|
| 1        |     | Pass/Fail   | Pass/Fail   | Pass/Fail   | Pass/Fail | Y/N    |       |
| 2        |     | Pass/Fail   | Pass/Fail   | Pass/Fail   | Pass/Fail | Y/N    |       |

例外ノート:
| サンプル # | 例外の説明 | 根本原因 | 報酬管理 | ソリューション |
|----------|----------------------|------------|---------------------|--------|
|          |                      |            |                     |        |

コンセプト:
[ ] 有効 — 例外なく効果的に操作された制御
[ ] 例外で有効 - 効果的に制御; 例外は分離されます
[ ] 欠乏 — 制御は有効に動作しなかった
[ ] 重要な欠乏 — 欠損は不連続
[ ] 材料の弱さ — 防腐・検出されない材料の誤りの適度な可能性

によってテスト: ___
投稿者:___
``````

### 5. 共通の制御型テンプレートを提供して下さい

コントロールエリアに基づいて、あらかじめ構築されたテストステップテンプレートを提供します。

**収入の認識:**
- 営業注文の承認および承認を検証して下さい
- 配信/性能の証拠の確認
- 契約条件に対する収益認識のタイミングをテストする
- 契約/価格表への価格設定の正確さを検証
- クレジットメモの承認と妥当性をテストする

**支払いの手続き:**
- 購入注文の承認と承認制限の確認
- 確認 3方向マッチ(PO、レシート、インボイス)
- ベンダーのマスターデータ変更制御をテスト
- 支払い承認と職務の委任を検証する
- 重複した支払い防止制御をテストする

**財務状況:**
- 口座の調整完了とタイムラインの確認
- ジャーナルのエントリー承認と職務の分離をテストする
- 財務諸表の管理レビューを検証する
- 統合と排除エントリのテスト
- 開示チェックリストの完了確認

**ITGC: の**
- ユーザーのアクセスプロビジョニングとデプロビジョニングをテストする
- 特権アクセスレビューを検証
- 変更管理承認と試験テスト
- バッチジョブの監視と例外処理を検証
- バックアップと回復手順をテスト

### 6. 文書管理評価

特定された欠陥を分類して下さい:

**欠乏症:** 管理は、管理や従業員がタイムリーに誤った状態を防止または検出することができません。
- 誤った状態の可能性
- 潜在的な誤差のMagnitude
- コントロールの補正が行われるかどうか

**重要な欠乏:** 過視の責任で注意を出すために十分な材料の弱さよりも厳しい(または組み合わせ)が欠乏する。

**物質的な弱さ:** 素材の誤りが防止されず、タイムリーに検出されない可能性があるような欠乏(または組み合わせ)。

### 7. 出力

提供:
1. 選択した領域の制御行列
2. 方法論の文書によるサンプル選択
3. 事前に入力したテスト手順でワークペーパーテンプレートをテスト
4. ドキュメントテンプレートの検索結果
5. 欠乏評価枠(例外が特定されている場合)
6. 通知された欠陥に対する推奨是正措置

---

<details>
<summary>原文を開く</summary>

````text
---
name: sox-testing
description: Generate SOX sample selections, testing workpapers, and control assessments. Use when planning quarterly or annual SOX 404 testing, pulling a sample for a control (revenue, P2P, ITGC, close), building a testing workpaper template, or evaluating and classifying a control deficiency.
argument-hint: "<control area> [period]"
---

# SOX Compliance Testing

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

**Important**: This command assists with SOX compliance workflows but does not provide audit or legal advice. All testing workpapers and assessments should be reviewed by qualified financial professionals before use in audit documentation.

Generate sample selections, create testing workpapers, document control assessments, and provide testing templates for SOX 404 internal controls over financial reporting.

## Usage

```
/sox <control-area> <period>
```

### Arguments

- `control-area` — The control area to test:
  - `revenue-recognition` — Revenue cycle controls (order-to-cash)
  - `procure-to-pay` or `p2p` — Procurement and AP controls (purchase-to-pay)
  - `payroll` — Payroll processing and compensation controls
  - `financial-close` — Period-end close and reporting controls
  - `treasury` — Cash management and treasury controls
  - `fixed-assets` — Capital asset lifecycle controls
  - `inventory` — Inventory valuation and management controls
  - `itgc` — IT general controls (access, change management, operations)
  - `entity-level` — Entity-level and monitoring controls
  - `journal-entries` — Journal entry processing controls
  - Any specific control ID or name
- `period` — The testing period (e.g., `2024-Q4`, `2024`, `2024-H2`)

## Workflow

### 1. Identify Controls to Test

Based on the control area, identify the key controls. Present the control matrix:

| Control # | Control Description | Type | Frequency | Key/Non-Key | Risk | Assertion |
|-----------|-------------------|------|-----------|-------------|------|-----------|
| [ID]      | [Description]     | Manual/Automated/IT-Dependent | Daily/Weekly/Monthly/Quarterly/Annual | Key | High/Medium/Low | [CEAVOP] |

**Control types:**
- **Automated:** System-enforced controls with no manual intervention
- **Manual:** Controls performed by personnel with judgment
- **IT-dependent manual:** Manual controls that rely on system-generated data

**Assertions (CEAVOP):**
- **C**ompleteness — All transactions are recorded
- **E**xistence/Occurrence — Transactions actually occurred
- **A**ccuracy — Amounts are correctly recorded
- **V**aluation — Assets/liabilities are properly valued
- **O**bligations/Rights — Entity has rights to assets, obligations for liabilities
- **P**resentation/Disclosure — Properly classified and disclosed

### 2. Determine Sample Size

Calculate sample sizes based on control frequency and risk:

| Control Frequency | Population Size (approx.) | Recommended Sample |
|------------------|--------------------------|-------------------|
| Annual           | 1                        | 1 (test the instance) |
| Quarterly        | 4                        | 2 |
| Monthly          | 12                       | 2-4 (based on risk) |
| Weekly           | 52                       | 5-15 (based on risk) |
| Daily            | ~250                     | 20-40 (based on risk) |
| Per-transaction  | Varies                   | 25-60 (based on risk and volume) |

Adjust for:
- **Risk level:** Higher risk controls require larger samples
- **Prior year results:** Controls with prior deficiencies need larger samples
- **Reliance:** Controls relied upon by external auditors may need larger samples

### 3. Generate Sample Selection

Select samples from the population using the appropriate method:

**Random selection** (default for transaction-level controls):
- Generate random numbers to select specific items from the population
- Ensure coverage across the full period

**Systematic selection** (for periodic controls):
- Select items at fixed intervals with a random start point
- Ensure representation across all sub-periods

**Targeted selection** (supplement to random, for risk-based testing):
- Select items with specific risk characteristics (high dollar, unusual, period-end)
- Document rationale for targeted selections

Present the sample:

```
SAMPLE SELECTION
Control: [Control ID] — [Description]
Period: [Testing period]
Population: [Count] items, $[Total value]
Sample size: [N] items
Selection method: [Random/Systematic/Targeted]

| Sample # | Transaction Date | Reference/ID | Amount | Selection Basis |
|----------|-----------------|--------------|--------|-----------------|
| 1        | [Date]          | [Ref]        | $X,XXX | Random          |
| 2        | [Date]          | [Ref]        | $X,XXX | Random          |
| ...      | ...             | ...          | ...    | ...             |
```

### 4. Create Testing Workpaper

Generate a testing template for each control:

```
SOX CONTROL TESTING WORKPAPER
==============================
Control #: [ID]
Control Description: [Full description of the control activity]
Control Owner: [Role/title — to be filled by tester]
Control Type: [Manual/Automated/IT-Dependent Manual]
Frequency: [How often the control operates]
Key Control: [Yes/No]
Relevant Assertion(s): [CEAVOP]
Testing Period: [Period]

TEST OBJECTIVE:
To determine whether [control description] operated effectively throughout the testing period.

TEST PROCEDURES:
1. [Step 1 — What to inspect, examine, or re-perform]
2. [Step 2 — What evidence to obtain]
3. [Step 3 — What to compare or verify]
4. [Step 4 — How to evaluate completeness of performance]
5. [Step 5 — How to assess timeliness of performance]

EXPECTED EVIDENCE:
- [Document type 1 — e.g., signed approval form]
- [Document type 2 — e.g., system screenshot showing review]
- [Document type 3 — e.g., reconciliation with preparer sign-off]

TEST RESULTS:

| Sample # | Ref | Procedure 1 | Procedure 2 | Procedure 3 | Result | Exception? | Notes |
|----------|-----|-------------|-------------|-------------|--------|------------|-------|
| 1        |     | Pass/Fail   | Pass/Fail   | Pass/Fail   | Pass/Fail | Y/N    |       |
| 2        |     | Pass/Fail   | Pass/Fail   | Pass/Fail   | Pass/Fail | Y/N    |       |

EXCEPTIONS NOTED:
| Sample # | Exception Description | Root Cause | Compensating Control | Impact |
|----------|----------------------|------------|---------------------|--------|
|          |                      |            |                     |        |

CONCLUSION:
[ ] Effective — Control operated effectively with no exceptions
[ ] Effective with exceptions — Control operated effectively; exceptions are isolated
[ ] Deficiency — Control did not operate effectively
[ ] Significant Deficiency — Deficiency is more than inconsequential
[ ] Material Weakness — Reasonable possibility of material misstatement not prevented/detected

Tested by: ________________  Date: ________
Reviewed by: _______________  Date: ________
```

### 5. Provide Common Control Templates

Based on the control area, provide pre-built test step templates:

**Revenue Recognition:**
- Verify sales order approval and authorization
- Confirm delivery/performance evidence
- Test revenue recognition timing against contract terms
- Verify pricing accuracy to contract/price list
- Test credit memo approval and validity

**Procure to Pay:**
- Verify purchase order approval and authorization limits
- Confirm three-way match (PO, receipt, invoice)
- Test vendor master data change controls
- Verify payment approval and segregation of duties
- Test duplicate payment prevention controls

**Financial Close:**
- Verify account reconciliation completeness and timeliness
- Test journal entry approval and segregation of duties
- Verify management review of financial statements
- Test consolidation and elimination entries
- Verify disclosure checklist completion

**ITGC:**
- Test user access provisioning and de-provisioning
- Verify privileged access reviews
- Test change management approval and testing
- Verify batch job monitoring and exception handling
- Test backup and recovery procedures

### 6. Document Control Assessment

Classify any identified deficiencies:

**Deficiency:** A control does not allow management or employees to prevent or detect misstatements on a timely basis. Consider:
- Likelihood of misstatement
- Magnitude of potential misstatement
- Whether compensating controls exist

**Significant Deficiency:** A deficiency (or combination) that is less severe than a material weakness but important enough to merit attention by those responsible for oversight.

**Material Weakness:** A deficiency (or combination) such that there is a reasonable possibility that a material misstatement will not be prevented or detected on a timely basis.

### 7. Output

Provide:
1. Control matrix for the selected area
2. Sample selections with methodology documentation
3. Testing workpaper templates with pre-populated test steps
4. Results documentation template
5. Deficiency evaluation framework (if exceptions are identified)
6. Suggested remediation actions for any noted deficiencies
````

</details>
