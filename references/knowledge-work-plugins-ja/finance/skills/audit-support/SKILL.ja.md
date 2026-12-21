# 監査への対応を支援する

[総合目次](../../../README.md) ｜ [経理・財務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/audit-support/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`finance/skills/audit-support/SKILL.md`

## 定義情報

- 登録名　`audit-support`
- 用途　SOX 404 は、制御テスト方法論、サンプル選択、および文書の基準に準拠しています。 テストワークペーパーを生成したり、監査サンプルを選択したり、制御不足を分類したり、内部または外部監査の準備をするときに使用します。
- 利用者による呼び出し　`false`


# 監査サポート

**重要** : このスキルは、SOX コンプライアンスのワークフローを支援しますが、監査や法的アドバイスを提供していません。 試験論文や評価は、資格のある財務専門家によって審査されるべきです。 「重要性」と「材料性」は、監査人によって最終的に評価されるコンテキスト固有の概念ですが、このスキルは、専門家が効果的な内部制御の作成と評価および監査のための文書を支援することを目的としています。

SOX 404制御試験方法論、サンプル選択アプローチ、テスト文書の基準、制御欠乏分類、および一般的な制御タイプ。

## SOX 404 制御試験方法論

### 概要

SOX セクション 404 は、財務報告(ICFR)に対する内部制御の有効性を評価するための管理が必要です。 これには、

1. **スコープ:** 重要なアカウントと関連するアサーションを特定する
2. **リスク評価:** 重要アカウントごとに材料の誤りのリスクを評価する
3. **制御同一証明:** 各リスクに対応する制御を文書化
4. **試験:** キー制御の設計と動作の有効性をテスト
5. **評価:** 欠陥が存在し、その重症度が生じたかどうかを判断する
6. **レポート:** 審査および材料の弱点を文書化

### 重要なアカウントのスキャッピング

素材(個人的または総計)である誤った状態を含むことができるリモートの不在がある場合、アカウントは重要です。

**量的要因:**
- 口座残高は、材料のしきい値(典型的に3〜5%のキーベンチマーク)を超える
- トランザクションのボリュームが高まり、エラーのリスクが増えます
- 会計は、重要な見積りや判断の対象となります。

**定性的要因:**
- 口座には、複雑な会計(受入認識、派生、年金)が含まれている。
- 不正(キャッシュ、収益、関連取引)にアカウントが影響する
- 口座は、事前の誤りや監査調整があった
- 会計は、重要な経営判断または見積もりを含みます
- 新規アカウントまたは大幅に変更されたプロセス

### 口座タイプによる関連するアサーション

| 口座タイプ | 主の証明 |
|-------------|---------------|
| 返品について | Occurrence, Completeness, Accuracy, Cut-off |
| 受取可能なアカウント | 存在、評価(許容)、権利 |
| 導入事例 | Existence, Valuation, Completeness |
| 固定資産 | Existence, Valuation, Completeness, Rights |
| 支払可能なアカウント | Completeness, Accuracy, Existence |
| 事故の責任 | Completeness, Valuation, Accuracy |
| エクイティ | Completeness, Accuracy, Presentation |
| 決算短信/報告書 | Presentation, Accuracy, Completeness |

### 効果的な設計と運用効果

**設計効果:** 関連する主張の材料の誤りを防止または検出するために適切に制御は設計されていますか?
- ウォークスルー(プロセスを通したトランザクションのエンドツーエンドをトレースする)による評価
- 制御がプロセスの正しい位置に置かれることを確認します
- 特定リスクのコントロールアドレスを確認する
- 少なくとも毎年実行されるか、プロセスが変更するとき

**作動の有効期間:** 試験期間中に実際に制御を動作させたの?
- 試験(検査・観察・再演・お問い合わせ)による評価
- 結論をサポートする十分なサンプルサイズが必要です
- 完全期間の信頼性をカバーする必要があります

## サンプル選択のアプローチ

### ランダム選択

**利用する場合:** トランザクションレベルの制御のデフォルトメソッドは、大規模な人口で行います。

**方法:**
1. 人口を定義する(期間の制御対象の全ての取引)
2. 個数 個 個数 個 個数 個数 個 個
3. サンプル項目を選択するために、ランダムな番号ジェネレータを使用する
4. 選択の偏差を確かめないで下さい(すべての項目に等しい確率があります)

**利点:** 統計的に有効、防御可能、選択バイアスなし
**欠点:** 高リスク項目を見逃すと、完全な人口の一覧が必要です

### 対象(Judgmental)選定

**利用する場合:** リスクベースのテストのランダムな選択を補う。人口が小さくても多様な場合の主な方法。

**方法:**
1. 特定のリスク特性で項目を識別します。
   - ドル額(定義されたしきい値を持つ)
   - 異常または非標準取引
   - 取引期間(締切りリスク)
   - 関連当事者取引
   - マニュアルまたはオーバーライド取引
   - 新規ベンダー/顧客取引
2. リスク基準に合った項目を選択
3. 対象となる各選択の文書の合理化

**利点:** リスクの高い項目、試験の効率的な使用に重点を置きます
**欠点:** 統計的代表者ではない、特定のリスクを上回る可能性がある

### ハパハザード選定

**利用する場合:** ランダムな選択が非現実的(連数の人口リストなし)であり、人口は比較的均質であるとき。

**方法:**
1. 特定のパターンやバイアスなしでアイテムを選択
2. 選択が全人口の期間にわたって広がることを確実にする
3. 意識の不意な偏差を避けてください(常にトップ、ラウンド番号などでアイテムを選ぶことはありません)

**利点:** シンプルで、必要な技術なし
**欠点:** 統計的に有効でない、意識しない偏見に敏感

### 体系的選択

**利用する場合:** 人口が急激で、期間を経た範囲でも欲しい場合

**方法:**
1. 見本抽出間隔を計算して下さい: 人口のサイズ/サンプル サイズ
2. 初回の間隔でランダム開始点を選択します。
3. 開始点から全てのNth項目を選択します。

**事例:** 人口1,000,サンプル25 → 40の間隔. ランダム開始:項目17. 項目を選択 17, 57, 97, 137, ...

**利点:** 人口の多いカバレッジでも、簡単に実行できます
**欠点:** 人口の周期的なパターンは結果に偏りがち

### サンプル サイズ 指導

| 制御頻度 | 期待される人口 | リスクの低いサンプル | リスクサンプルのモデレート | 高いリスクサンプル |
|------------------|--------------------|-----------------|--------------------|-----------------|
| 年間実績 | 1 | 1 | 1 | 1 |
| 四半期報告書 | 4 | 2 | 2 | 3 |
| 月刊 月刊 | 12 | 2 | 3 | 4 |
| 週刊 | 52 | 5 | 8 | 15 |
| 日报社(7月1日) | ~250 | 20 | 30 | 40 |
| 透過率(小ポップ) | &lt; 250 | 20 | 30 | 40 |
| パートランザクション(大画面) | 250+ | 25 | 40 | 60 |

**サンプル サイズを増加する要因:**
- 口座/プロセスにおけるリスクが高い
- コントロールは、重要なリスクに対処する唯一の制御です(冗長性なし)
- 特定される前の期間制御の不足分
- 新規制御(事前の期間でテストされていない)
- 外部監査役の経営テストの信頼性

## ドキュメントの規格のテスト

### ワークペーパーの要件

コントロールテストは、以下のとおりに文書化する必要があります。

1. **制御同一証明:**
   - 制御番号/ID
   - 制御説明(何を、誰によって、どのくらいの頻度で行われるか)
   - 制御タイプ(マニュアル、自動、IT独立マニュアル)
   - 制御頻度
   - リスクとアサーションアドレス

2. **試験設計:**
   - 試験目的(決定しようとしているもの)
   - 試験手順(ステップバイステップの指示)
   - 期待される証拠(コントロールが有効であるかどうかを調べる)
   - サンプル選択方法論と合理

3. **試験の実行:**
   - 人口の説明とサイズ
   - サンプル選択の細部(方法、選ぶ項目)
   - 各サンプル項目の検索結果(審査対象証拠を含むパス/ファイル)
   - 例外は完全な説明で指摘しました

4. **結論:**
   - 全体評価(効果的/欠乏/有意な欠乏/材料の弱さ)
   - 結論のためのバシス
   - あらゆる例外に対する影響評価
   - 補償制御(該当する場合)

5. **サインアップ:**
   - テスター名と日付
   - 投稿者名と日付

### 証拠規格

**十分な証拠は下記のものを含んでいます:**
- システム強化制御を示すスクリーンショット
- 署名/初期承認文書
- 識別可能な承認と日付の電子メールの承認
- 行動を行なったシステム監査ログといつ
- マッチング結果で再構成された計算
- 観察ノート(日付、場所、オブザーバー付き)

**十分な証拠:**
- ヴェルバル確認だけで(腐食しない)
- 未定の書類
- 識別可能なパフォーマー/承認のない証拠
- 汎用システムレポート(日付/時刻スタンプなし)
- 文書を腐食することなく「名前」と議論する

### ワーキングペーパー組織

制御領域でテストファイルを整理:

``````text
SOXテスト/
├── [年]/
│ ├── スコープとリスクアセスメント
│ ├── 収益サイクル/
│ ├── 制御マトリックス
│ ├── ドキュメントの読み方
│ ├── 作業用紙(制御1本)のテスト
│ │ └── 支援する証拠
│ ├── 支払いの手続き
│ ├── 給与/
│ ├── 金融クローズ/
│ ├── トレスリー/
│ ├──固定資産/
│ ├── IT全般の制御/
│ ├── エンティティティ・レベル・コントロールズ/
│ └── 概要と結論/
│ ├── 欠損評価
│ └── 経営評価
``````

## 制御の欠乏の分類

### スタッフ

制御の設計または操作が管理や従業員を許さないとき、その割り当てられた機能を実行する通常のコースでは、誤った状態をタイムリーに防止または検出するために内部制御の欠乏が存在します。

**評価要因:**
- 制御障害が誤った状態に陥る可能性がある可能性は?
- 潜在的な誤差のの大きさは何ですか?
- 欠乏を緩和する補償制御はありますか?

### 重要な欠乏

欠乏、または不足の組み合わせ, それは、材料の弱さよりも少ないが、ガバナンスに請求した人による注意を満足させるために十分な重要な.

**インジケータ:**
- 欠乏症は、不連続性が材料よりも少ない誤った状態に陥る可能性があります
- 遠隔(ただし合理的に不可能)以上の材料の誤りの可能性
- 制御はキー制御であり、欠乏は完全に制御を償うことによって軽減されません
- ひとつの少数の不足を組み合わせて、大きな懸念を共に表します。

### 素材の弱さ

財務諸表の材料の誤りがタイムリーに防止または検出されない可能性があるため、欠乏症の欠如、または組み合わせ。

**インジケータ:**
- シニアマネジメントによる不正の特定(いかなる大きさ)
- 以前に発行された財務諸表の修正をした材料エラー
- 会社の制御によって検出されていない材料の流産の監査人による同一証明
- 監査委員会による財務報告の不当な監督
- 複数のプロセスに影響を与える、多重的制御(エンティティレベル、IT全般管理)の欠乏

### 欠損の緩和

個別に重要でない個々の欠乏は、組み合わせて重要な可能性があります。

1. 同一プロセスのすべての欠陥を識別するか、同じアサーションに影響を与える
2. 結合効果が材料の誤りにつながる可能性があるかどうかを評価します
3. 補償制御の欠乏が他の不足分を悪化させるかどうかを考慮する
4. 集計分析と結論書を文書化

### 再会

それぞれの特定欠損について:

1. **根本原因分析:** コントロールが失敗したのはなぜですか?(設計ギャップ、実行障害、スタッフのトレーニング、システムの問題)
2. **修正計画:** 制御を修正する具体的なアクション(再設計、追加トレーニング、システムの強化、追加レビュー)
3. **タイムライン:** 再会完了の対象日
4. **オーナー:** 是正を実施する責任
5. **検証:** 再修正された制御が有効性を確認する方法とタイミング

## 共通制御タイプ

### IT全般制御(ITGC)

アプリケーションの制御と自動化されたプロセスの信頼性のある機能をサポートするIT環境をコントロールします。

**アクセス制御:**
- ユーザアクセスのプロビジョニング(新規アクセスリクエストは承認が必要です)
- ユーザアクセスの非プロビジョニング(タイムリーに削除されたユーザー)
- 特権アクセス管理(管理者/スーパーユーザーアクセス制限および監視)
- 定期的なアクセスレビュー(ユーザーが定義されたスケジュールで認証されたアクセス)
- パスワードポリシー(複雑、回転、ロックアウト)
- 職務執行の委任(禁止アクセス防止)

**変更管理:**
- 実装前に文書化および承認された要求を変更
- プロモーション前の非生産環境でテストされた変更
- 開発環境・生産環境の分離
- 緊急時変更手続(文書化、承認後導入)
- レビューとポスト導入検証の変更

**ITオペレーション:**
- バッチジョブの監視と例外処理
- バックアップおよび回復手順(定期的なバックアップ、テスト済み復元)
- システム可用性とパフォーマンス監視
- 経営・エスカレーションの仕組み
- 災害復旧計画・試験

### 手動制御

判断で行う人による制御、通常はレビューや承認を関与する。

**例**
- 財務諸表および主要な指標の管理レビュー
- 閾値上にあるジャーナルエントリの監督承認
- 3方向マッチ検証(PO、レシート、インボイス)
- 口座の調整の準備と見直し
- 物理的な目録の観察および計算
- ベンダーマスターデータ変更承認
- 顧客信用の承認

**試験のキー属性:**
- 正しい人(プロパー権限)が行なったのは、コントロールだったのか?
- タイムリーに(必須のタイムフレーム内)やったのですか?
- レビュー(署名、初期値、電子メール、システムログ)の証拠はありますか?
- 審査官は、効果的なレビューを行うための十分な情報を持っていますか?
- 特定され、適切に対処された例外は?

### 自動制御

人介入なしにITシステムによって強制される制御。

**例**
- システム強化承認ワークフロー(必須の承認なしには進めません)
- 3方向マッチオートメーション(システムブロック決済の場合) PO/receipt/invoice マッチしない)
- 重複した決済検出(システムフラグまたは重複請求書をブロック)
- クレジット限度執行(システムにより、クレジット限度を超える注文が防止されます)
- 自動計算(減価償却、償却、利息、税)
- 業務の体制強化(禁止事項)
- 入力検証制御(必須項目、フォーマットチェック、範囲チェック)
- 自動再調整マッチング

**テストのアプローチ:**
- 設計をテストして下さい:システム構成が意図したように制御を強制する確認して下さい
- 動作の有効性をテスト: 自動制御の場合、システム構成が変更されていない場合は、制御のテストは通常期間に十分です(変更管理のITGCテストによって供給)
- 変更管理を検証するITGCは有効です(システムが変更された場合、制御を再テストして下さい)

### IT の費用負担管理

システム生成された情報の完全性と正確性に依存する手動制御。

**例**
- システムの生成例外報告書の管理レビュー
- システム生成された老化レポートのスーパーバイザーレビューで、リザーブを評価する
- システム生成された試用バランスデータを用いた調整
- システムの生成ワークフローで特定された取引の承認

**テストのアプローチ:**
- 手動制御をテストして下さい(例外の見直し、承認、フォローアップ)
- 基礎報告書/データの完全性と正確性(IPE — エンティティが生み出す情報)をテストします。
- IPEテストでは、レビュー担当者が確実にデータを確認し、正確

### エンティレベルコントロール

組織レベルで動作し、複数のプロセスに影響を及ぼす広範な制御。

**例**
- トーネトップ/行動規範
- リスク評価プロセス
- 監査役は、財務報告の監督を歴任
- 内部監査機能と活動
- 不正リスク評価と詐欺防止プログラム
- ウィストルブラウワー/倫理ホットライン
- 制御の有効性の管理監視
- 財務報告能力(スタッフ、トレーニング、資格)
- 定期決算報告プロセス(クローズド手順、GAAP準拠レビュー)

**重要性:**
- エンティティレベルコントロールは、移行できますが、通常はプロセスレベルの制御を置き換えることはできません。
- 効果的な組織レベルの制御(特に監査委員会は、上を監督し、トーン)は、材料の弱点の強力な指標です
- 効果的なエンティティティレベル制御は、プロセスレベルの制御に必要なテストの程度を減らすことができます

---

<details>
<summary>原文を開く</summary>

````text
---
name: audit-support
description: Support SOX 404 compliance with control testing methodology, sample selection, and documentation standards. Use when generating testing workpapers, selecting audit samples, classifying control deficiencies, or preparing for internal or external audits.
user-invocable: false
---

# Audit Support

**Important**: This skill assists with SOX compliance workflows but does not provide audit or legal advice. All testing workpapers and assessments should be reviewed by qualified financial professionals. While "significance" and "materiality" are context-specific concepts that are ultimately assessed by auditors, this skill is intended to assist professionals in the creation and evaluation of effective internal controls and documentation for audits.

SOX 404 control testing methodology, sample selection approaches, testing documentation standards, control deficiency classification, and common control types.

## SOX 404 Control Testing Methodology

### Overview

SOX Section 404 requires management to assess the effectiveness of internal controls over financial reporting (ICFR). This involves:

1. **Scoping:** Identify significant accounts and relevant assertions
2. **Risk assessment:** Evaluate the risk of material misstatement for each significant account
3. **Control identification:** Document the controls that address each risk
4. **Testing:** Test the design and operating effectiveness of key controls
5. **Evaluation:** Assess whether any deficiencies exist and their severity
6. **Reporting:** Document the assessment and any material weaknesses

### Scoping Significant Accounts

An account is significant if there is more than a remote likelihood that it could contain a misstatement that is material (individually or in aggregate).

**Quantitative factors:**
- Account balance exceeds materiality threshold (typically 3-5% of a key benchmark)
- Transaction volume is high, increasing the risk of error
- Account is subject to significant estimates or judgment

**Qualitative factors:**
- Account involves complex accounting (revenue recognition, derivatives, pensions)
- Account is susceptible to fraud (cash, revenue, related-party transactions)
- Account has had prior misstatements or audit adjustments
- Account involves significant management judgment or estimates
- New account or significantly changed process

### Relevant Assertions by Account Type

| Account Type | Key Assertions |
|-------------|---------------|
| Revenue | Occurrence, Completeness, Accuracy, Cut-off |
| Accounts Receivable | Existence, Valuation (allowance), Rights |
| Inventory | Existence, Valuation, Completeness |
| Fixed Assets | Existence, Valuation, Completeness, Rights |
| Accounts Payable | Completeness, Accuracy, Existence |
| Accrued Liabilities | Completeness, Valuation, Accuracy |
| Equity | Completeness, Accuracy, Presentation |
| Financial Close/Reporting | Presentation, Accuracy, Completeness |

### Design Effectiveness vs Operating Effectiveness

**Design effectiveness:** Is the control properly designed to prevent or detect a material misstatement in the relevant assertion?
- Evaluated through walkthroughs (trace a transaction end-to-end through the process)
- Confirm the control is placed at the right point in the process
- Confirm the control addresses the identified risk
- Performed at least annually, or when processes change

**Operating effectiveness:** Did the control actually operate as designed throughout the testing period?
- Evaluated through testing (inspection, observation, re-performance, inquiry)
- Requires sufficient sample sizes to support a conclusion
- Must cover the full period of reliance

## Sample Selection Approaches

### Random Selection

**When to use:** Default method for transaction-level controls with large populations.

**Method:**
1. Define the population (all transactions subject to the control during the period)
2. Number each item in the population sequentially
3. Use a random number generator to select sample items
4. Ensure no bias in selection (all items have equal probability)

**Advantages:** Statistically valid, defensible, no selection bias
**Disadvantages:** May miss high-risk items, requires complete population listing

### Targeted (Judgmental) Selection

**When to use:** Supplement to random selection for risk-based testing; primary method when population is small or highly varied.

**Method:**
1. Identify items with specific risk characteristics:
   - High dollar amount (above a defined threshold)
   - Unusual or non-standard transactions
   - Period-end transactions (cut-off risk)
   - Related-party transactions
   - Manual or override transactions
   - New vendor/customer transactions
2. Select items matching risk criteria
3. Document rationale for each targeted selection

**Advantages:** Focuses on highest-risk items, efficient use of testing effort
**Disadvantages:** Not statistically representative, may over-represent certain risks

### Haphazard Selection

**When to use:** When random selection is impractical (no sequential population listing) and population is relatively homogeneous.

**Method:**
1. Select items without any specific pattern or bias
2. Ensure selections are spread across the full population period
3. Avoid unconscious bias (don't always pick items at the top, round numbers, etc.)

**Advantages:** Simple, no technology required
**Disadvantages:** Not statistically valid, susceptible to unconscious bias

### Systematic Selection

**When to use:** When population is sequential and you want even coverage across the period.

**Method:**
1. Calculate the sampling interval: Population size / Sample size
2. Select a random starting point within the first interval
3. Select every Nth item from the starting point

**Example:** Population of 1,000, sample of 25 → interval of 40. Random start: item 17. Select items 17, 57, 97, 137, ...

**Advantages:** Even coverage across population, simple to execute
**Disadvantages:** Periodic patterns in the population could bias results

### Sample Size Guidance

| Control Frequency | Expected Population | Low Risk Sample | Moderate Risk Sample | High Risk Sample |
|------------------|--------------------|-----------------|--------------------|-----------------|
| Annual | 1 | 1 | 1 | 1 |
| Quarterly | 4 | 2 | 2 | 3 |
| Monthly | 12 | 2 | 3 | 4 |
| Weekly | 52 | 5 | 8 | 15 |
| Daily | ~250 | 20 | 30 | 40 |
| Per-transaction (small pop.) | < 250 | 20 | 30 | 40 |
| Per-transaction (large pop.) | 250+ | 25 | 40 | 60 |

**Factors increasing sample size:**
- Higher inherent risk in the account/process
- Control is the sole control addressing a significant risk (no redundancy)
- Prior period control deficiency identified
- New control (not tested in prior periods)
- External auditor reliance on management testing

## Testing Documentation Standards

### Workpaper Requirements

Every control test should be documented with:

1. **Control identification:**
   - Control number/ID
   - Control description (what is done, by whom, how often)
   - Control type (manual, automated, IT-dependent manual)
   - Control frequency
   - Risk and assertion addressed

2. **Test design:**
   - Test objective (what you are trying to determine)
   - Test procedures (step-by-step instructions)
   - Expected evidence (what you expect to see if the control is effective)
   - Sample selection methodology and rationale

3. **Test execution:**
   - Population description and size
   - Sample selection details (method, items selected)
   - Results for each sample item (pass/fail with specific evidence examined)
   - Exceptions noted with full description

4. **Conclusion:**
   - Overall assessment (effective / deficiency / significant deficiency / material weakness)
   - Basis for conclusion
   - Impact assessment for any exceptions
   - Compensating controls considered (if applicable)

5. **Sign-off:**
   - Tester name and date
   - Reviewer name and date

### Evidence Standards

**Sufficient evidence includes:**
- Screenshots showing system-enforced controls
- Signed/initialed approval documents
- Email approvals with identifiable approver and date
- System audit logs showing who performed the action and when
- Re-performed calculations with matching results
- Observation notes (with date, location, observer)

**Insufficient evidence:**
- Verbal confirmations alone (must be corroborated)
- Undated documents
- Evidence without identifiable performer/approver
- Generic system reports without date/time stamps
- "Per discussion with [name]" without corroborating documentation

### Working Paper Organization

Organize testing files by control area:

```
SOX Testing/
├── [Year]/
│   ├── Scoping and Risk Assessment/
│   ├── Revenue Cycle/
│   │   ├── Control Matrix
│   │   ├── Walkthrough Documentation
│   │   ├── Test Workpapers (one per control)
│   │   └── Supporting Evidence
│   ├── Procure to Pay/
│   ├── Payroll/
│   ├── Financial Close/
│   ├── Treasury/
│   ├── Fixed Assets/
│   ├── IT General Controls/
│   ├── Entity Level Controls/
│   └── Summary and Conclusions/
│       ├── Deficiency Evaluation
│       └── Management Assessment
```

## Control Deficiency Classification

### Deficiency

A deficiency in internal control exists when the design or operation of a control does not allow management or employees, in the normal course of performing their assigned functions, to prevent or detect misstatements on a timely basis.

**Evaluation factors:**
- What is the likelihood that the control failure could result in a misstatement?
- What is the magnitude of the potential misstatement?
- Is there a compensating control that mitigates the deficiency?

### Significant Deficiency

A deficiency, or combination of deficiencies, that is less severe than a material weakness yet important enough to merit attention by those charged with governance.

**Indicators:**
- The deficiency could result in a misstatement that is more than inconsequential but less than material
- There is more than a remote (but less than reasonably possible) likelihood of a material misstatement
- The control is a key control and the deficiency is not fully mitigated by compensating controls
- Combination of individually minor deficiencies that together represent a significant concern

### Material Weakness

A deficiency, or combination of deficiencies, such that there is a reasonable possibility that a material misstatement of the financial statements will not be prevented or detected on a timely basis.

**Indicators:**
- Identification of fraud by senior management (any magnitude)
- Restatement of previously issued financial statements to correct a material error
- Identification by the auditor of a material misstatement that would not have been detected by the company's controls
- Ineffective oversight of financial reporting by the audit committee
- Deficiency in a pervasive control (entity-level, IT general control) affecting multiple processes

### Deficiency Aggregation

Individual deficiencies that are not significant individually may be significant in combination:

1. Identify all deficiencies in the same process or affecting the same assertion
2. Evaluate whether the combined effect could result in a material misstatement
3. Consider whether deficiencies in compensating controls exacerbate other deficiencies
4. Document the aggregation analysis and conclusion

### Remediation

For each identified deficiency:

1. **Root cause analysis:** Why did the control fail? (design gap, execution failure, staffing, training, system issue)
2. **Remediation plan:** Specific actions to fix the control (redesign, additional training, system enhancement, added review)
3. **Timeline:** Target date for remediation completion
4. **Owner:** Person responsible for implementing the remediation
5. **Validation:** How and when the remediated control will be re-tested to confirm effectiveness

## Common Control Types

### IT General Controls (ITGCs)

Controls over the IT environment that support the reliable functioning of application controls and automated processes.

**Access Controls:**
- User access provisioning (new access requests require approval)
- User access de-provisioning (terminated users removed timely)
- Privileged access management (admin/superuser access restricted and monitored)
- Periodic access reviews (user access recertified on a defined schedule)
- Password policies (complexity, rotation, lockout)
- Segregation of duties enforcement (conflicting access prevented)

**Change Management:**
- Change requests documented and approved before implementation
- Changes tested in a non-production environment before promotion
- Separation of development and production environments
- Emergency change procedures (documented, approved post-implementation)
- Change review and post-implementation validation

**IT Operations:**
- Batch job monitoring and exception handling
- Backup and recovery procedures (regular backups, tested restores)
- System availability and performance monitoring
- Incident management and escalation procedures
- Disaster recovery planning and testing

### Manual Controls

Controls performed by people using judgment, typically involving review and approval.

**Examples:**
- Management review of financial statements and key metrics
- Supervisory approval of journal entries above a threshold
- Three-way match verification (PO, receipt, invoice)
- Account reconciliation preparation and review
- Physical inventory observation and count
- Vendor master data change approval
- Customer credit approval

**Key attributes to test:**
- Was the control performed by the right person (proper authority)?
- Was it performed timely (within the required timeframe)?
- Is there evidence of the review (signature, initials, email, system log)?
- Did the reviewer have sufficient information to perform an effective review?
- Were exceptions identified and appropriately addressed?

### Automated Controls

Controls enforced by IT systems without human intervention.

**Examples:**
- System-enforced approval workflows (cannot proceed without required approvals)
- Three-way match automation (system blocks payment if PO/receipt/invoice don't match)
- Duplicate payment detection (system flags or blocks duplicate invoices)
- Credit limit enforcement (system prevents orders exceeding credit limit)
- Automated calculations (depreciation, amortization, interest, tax)
- System-enforced segregation of duties (conflicting roles prevented)
- Input validation controls (required fields, format checks, range checks)
- Automated reconciliation matching

**Testing approach:**
- Test design: Confirm the system configuration enforces the control as intended
- Test operating effectiveness: For automated controls, if the system configuration has not changed, one test of the control is typically sufficient for the period (supplemented by ITGC testing of change management)
- Verify change management ITGCs are effective (if system changed, re-test the control)

### IT-Dependent Manual Controls

Manual controls that rely on the completeness and accuracy of system-generated information.

**Examples:**
- Management review of a system-generated exception report
- Supervisor review of a system-generated aging report to assess reserves
- Reconciliation using system-generated trial balance data
- Approval of transactions identified by a system-generated workflow

**Testing approach:**
- Test the manual control (review, approval, follow-up on exceptions)
- AND test the completeness and accuracy of the underlying report/data (IPE — Information Produced by the Entity)
- IPE testing confirms the data the reviewer relied on was complete and accurate

### Entity-Level Controls

Broad controls that operate at the organizational level and affect multiple processes.

**Examples:**
- Tone at the top / code of conduct
- Risk assessment process
- Audit committee oversight of financial reporting
- Internal audit function and activities
- Fraud risk assessment and anti-fraud programs
- Whistleblower/ethics hotline
- Management monitoring of control effectiveness
- Financial reporting competence (staffing, training, qualifications)
- Period-end financial reporting process (close procedures, GAAP compliance reviews)

**Significance:**
- Entity-level controls can mitigate but typically cannot replace process-level controls
- Ineffective entity-level controls (especially audit committee oversight and tone at the top) are strong indicators of a material weakness
- Effective entity-level controls may reduce the extent of testing needed for process-level controls
````

</details>
