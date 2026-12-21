# 法令・規程への適合を確認する

[総合目次](../../../README.md) ｜ [法務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/legal/skills/compliance-check/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`legal/skills/compliance-check/SKILL.md`

## 定義情報

- 登録名　`compliance-check`
- 用途　提案された行動、製品機能、またはビジネスイニシアチブに関するコンプライアンスチェックを実行し、適用規則をサーフィンしたり、必要な承認やリスク領域を要求します。マーケティングや製品が規制上の影響を何かを提案するとき、または進行する前にどの承認および管轄条件が適用されるかを知る必要があるとき、個人データに触れる機能を起動するときに使用します。
- 引数の例　"<action or initiative to check>"


# /compliance-check -- Compliance Review

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

提案された行動、製品機能、マーケティングキャンペーン、またはビジネスイニシアチブに関するコンプライアンスチェックを実行します。

**重要** : このコマンドは、法的ワークフローを支援しますが、法律上のアドバイスを提供していません。 コンプライアンス評価は、適格な法的な専門家によって検討する必要があります。 規制要件は頻繁に変化します。 常に認証情報源で現在の要件を検証します。

## 使い方

``````text
/compliance-check $ の費用
``````

## あなたから必要なもの

計画しているものを記述します。例:
- 「キャッシュリワードで紹介プログラムを立ち上げたい」
- 「モバイルアプリに生体認証を追加しています」
- 「米国データセンターでEUの顧客データを処理する必要があります」
- 「広告で顧客の声を売りたい」

## 出力

``````text
## コンプライアンスチェック: [開始]

### 要点
【迅速な評価: 条件を提示/条件を提示/さらなる見直しが必要】

### 適用される規制とポリシー
| Regulation/Policy | 関連する | 主な要件 |
|-------------------|-----------|-----------------|
| [ GDPR / CCPA / HIPAA / 等 ] | 【適用方法】 | 【何をすべきか】 |

### 条件:
| # | 条件 | 状態 | アクションが必要 |
|---|-------------|--------|---------------|
| 1 | [お問い合わせ] | [メット/未知] | [何をすべきか] |

### リスクエリア
| リスク | 重症度 | ミッション |
|------|----------|------------|
| [リスク] | [High/Med/Low] | [住所] |

### おすすめのアクション
1. [重要なアクションの一番]
2. [2次優先]
3. [3つの優先順位]

### 要求される承認
| リリース | おすすめの理由 | 状態 |
|----------|-----|--------|
| [チーム/チーム] | [理由] | [終了] |

### さらなるレビュー推奨
【外部の相談や専門家による審査がアドバイスされるエリア】
``````

## プライバシーに関する規制の概要

### GDPR(一般データ保護規則)

**範囲** : 処理組織がどこにいても、EU/EEAの個人個人データの処理に適用されます。

**社内法務チームへの主な義務**:
- **適法な基礎** : 各処理活動(契約、正当な利益、法的義務、重要な利益、公共タスク)の適法な根拠を識別し、文書化します。
- **データ主体の権利** : 30日以内にアクセス、修正、消去、ポータビリティ、制限、および異議要求への対応(複雑なリクエストの60日間)
- **データ保護の影響評価(DPIAs)** : 人に対して高いリスクを及ぼす可能性のある処理が必要
- **ブリーチ通知** : 個人データ侵害の認識に向ける72時間以内に監督当局に通知する。高リスクを伴わない被った個人に通知する
- **加工実績** : 処理活動の記録30件を保持する
- **国際送金** : EEA(SCC、妥当性決定、BCR)の外部への転送に適切な保護策を確実にする
- **DPOの要求** : 必要に応じてデータ保護責任者(公共機関、特殊部門の大規模処理、大規模な系統監視)を任命

**共通社内の法的タッチポイント**:
- GDPR準拠のベンダーDPAのレビュー
- 設計要件によるプライバシーに関する製品チームをアドバイス
- 監督当局からのお問い合わせへの対応
- 国境を超えたデータ転送メカニズムの管理
- 同意メカニズムとプライバシー通知の見直し

### CCPA/CPRA(カリフォルニアコンシューマープライバシー法/カリフォルニア州プライバシー権法)

**範囲** : カリフォルニアの住民の個人情報収集及び収入、データ量、またはデータ販売のしきい値を満たす事業者に適用されます。

**主な義務**:
- **知る権利** : 消費者は、収集、使用、共有された個人情報の開示を要求することができます
- **削除する権利** : 消費者は、お客様の個人情報の削除を要求することができます
- **オプトアウトの権利** : 消費者は、個人情報の販売または共有をオプトアウトすることができます
- **正しい正しい** : 消費者は、不正確な個人情報(CPRA追加)の訂正を要求することができます。
- **機密性の高い個人情報の使用を制限する権利** : 消費者は、特定の目的のために敏感なPIの使用を制限することができます (CPRAの追加)
- **非差別化** : 権利を行使する消費者に対して差別化できない
- **個人情報保護方針** : 収集したPIのカテゴリを記述するコレクションの前または前に、プライバシー通知を提供する必要があります
- **サービスプロバイダの合意** : サービスのプロバイダとの契約は、PI の使用を所定の業務目的に制限しなければなりません

**応答のタイムライン**:
- 10営業日以内に承認
- 暦45日以内に実質的に対応(通知付き45日間)

### モニターへのその他のキー規制

| 規制規則 | ジュリシディクト | 主差別化 |
|---|---|---|
| **LGPD** (ブラジル) | ブラジル | GDPRと同様に、DPOの任命が必要です。国家データ保護局(ANPD)の執行 |
| **POPIA** (南アフリカ) | 南アフリカ | 情報レギュレータの監督;処理の必須登録 |
| **PIPEDA** (カナダ) | カナダ(連邦) | 一貫したフレームワーク; OPCの監督;近代化されていること |
| **PDPA** (シンガポール) | シンガポール | レジストリを呼び出しないでください。 必須の違反通知; PDPCの執行 |
| **個人情報保護法** (オーストラリア) | オーストラリア | オーストラリアのプライバシー原則(APP)。 通知可能なデータ侵害スキーム |
| **PIPL** (中国) | 中国の中国 | 厳格なクロスボーダー転送ルール; データローカリゼーション要件; CACオーバーサイト |
| **英国GDPR** | イギリス | 英国版のBrexit、ICOは監督を上回っています。 英国固有の妥当性を持つEU GDPRに類似した |

## DPAレビューチェックリスト

データ処理契約またはデータ処理のAddendumを見直した場合、次の事項を確認してください。

### 必須要素(GDPR第28条)

- [ ] **主題と期間** : 明確に定義されたスコープと処理の期間
- [ ] **自然と目的** : 処理が起こることとなぜ具体的に説明
- [ ] **個人データの種類** : 処理中の個人データのカテゴリ
- [ ] **データの対象のカテゴリー** : 個人データが処理されるのは誰ですか?
- [ ] **管理者の義務と権利** : 管理者の指示と監督の権利

### プロセッサの義務

- [ ] **文書化された指示だけを処理する** : プロセッサは、コントローラの指示のみを処理するためにコミットします(法的要件を除いて)
- [ ] **機密性** : プロセスが守秘義務にコミットした権限を持つ人材
- [ ] **保安対策** : 技術的・組織的施策(第32条)の適切性
- [ ] **サブプロセッサ要件**:
  - [ ] 書面による許可要件(一般または特定の)
  - [ ] 一般的な許可がある場合: オブジェクトへの機会と変更の通知
  - [ ] 書面による合意により、同一の義務を拘束するサブプロセッサ
  - [ ] プロセッサは副プロセッサの性能のために責任を残します
- [ ] **データ主体の権利の援助** : プロセッサは、データ主体の要求に対応するコントローラを支援します
- [ ] **セキュリティと侵害の援助** : プロセッサは、セキュリティの義務、侵害通知、DPIAs、および事前協議を支援します
- [ ] **退去または返却** : 終了後、個人データ(管理者の選択)をすべて削除または返し、法的保持が要求されていない既存のコピーを削除
- [ ] **監査権** : 管理者は、監査および検査を実施する権利を有します(または第三者の監査報告を受け入れる)
- [ ] **ブリーチ通知** : プロセッサは、遅延なく個人データの侵害のコントローラーを通知します(特に24-48時間以内に、コントローラが72時間の規制期限を満たしている必要があります)

### 国際送金

- [ ] **移転メカニズムの特定** : SCC、妥当性決定、BCR、その他の有効なメカニズム
- [ ] **SCCsバージョン** : 該当する場合、現在のEU SCC(2021年6月版)の使用
- [ ] **正しいモジュール** : 選択したSCCモジュール(C2P、C2C、P2P、P2C)を適切
- [ ] **衝撃評価の転送** : 不適切な決定なしに国に移転する場合に完了
- [ ] **補足措置** : 移転影響評価で特定されたギャップに対応する技術、組織的、または契約上の対策
- [ ] **英国アドオン** : 英国が保有する個人データがスコープにあれば、英国国際データ転送アドオンも含まれます。

### 実践的検討

- [ ] **責任ある** : DPA 責任規定は、主要なサービス契約(または競合しない)と整列する
- [ ] **終了の直線** : DPA 用語は、サービス契約と整列
- [ ] **データの場所** : 指定された処理場所と許容
- [ ] **セキュリティ基準** : 特定保安基準または必要な認証(SOC 2, ISO 27001 等)
- [ ] **保険保険** : データの処理活動の保険加入

### 一般的な DPA の問題

| 問題 | リスク | 標準的な位置 |
|---|---|---|
| 通知なしで空白のサブプロセッサの承認 | 加工チェーンの制御損失 | オブジェクトへの通知を要求する |
| ブリーチ通知タイムライン > 72時間 | 適時規制通知を防止する | 通知を48時間以内に要求して下さい 24時間以内に |
| 第三者報告書による監査権(または監査権限)なし | コンプライアンスを検証できません | SOC 2 Type II + 適切な監査を承認する |
| データ削除のタイムラインは指定しません | 不定意に保持されるデータ | 終了30-90日以内に削除を要求します |
| 指定されたデータ処理場所は指定されていません | どこでもデータを処理できる | 加工場所の開示 |
| 外部SCC | 無効な転送メカニズム | 現在のEU SCC(2021バージョン)が必要です |

## データ主体の要求処理

### リクエストインテーク

データの要求が受けられた場合:

1. **リクエストタイプを識別する**:
   - アクセス(個人情報のコピー)
   - 修正(不正確なデータの訂正)
   - 消去・削除(「忘れる権利」)
   - 加工の制限
   - データポータビリティ(構造化、機械読み取り可能なフォーマット)
   - 処理する目的
   - 販売・販売代理店(CCPA/CPRA)のオプトアウト
   - 機密性の高い個人情報(CPRA)の使用を制限する

2. **適用される規制を識別する**:
   - 対象のデータはどこにありますか?
   - 組織のプレゼンスや活動に基づいて適用される法律は?
   - 特定の要件と適時性は何ですか?

3. **身元確認**:
   - リクエストを確認すると、要求が要求される人
   - データの感度に比例した妥当な検証対策
   - 過度な文書の必要はしない

4. **リクエストをログに記録する**:
   - 受取日
   - リクエストタイプ
   - リクエストID
   - 適当な規則
   - 対応期限
   - 割り当てられたハンドラ

### 応答のタイムライン

| 規制規則 | 初期のアクノレッジ | 実質的な応答 | エクステンション |
|---|---|---|---|
| GDPR | 特定されない(ベストプラクティス:速やかに) | 30日 | +60日(通知付き) |
| CCPA/CPRA | 10営業日 | 45 カレンダーの日 | +45日(通知付き) |
| 英国GDPR | 特定されない(ベストプラクティス:速やかに) | 30日 | +60日(通知付き) |
| LGPD | 指定なし | 15 日 | 限定エクステンション |

### 免除と例外

リクエストの達成前に、免除が適用されるかどうかを確認してください。

**規制の横断的な一般的な免除**:
- 法的クレームの防衛または確立
- 保持を必要とする法的義務
- 公共の利益または公式の権限
- 表現と情報の無料化(消去リクエスト)
- 公益または科学的/歴史的研究に与える

**組織固有の検討**:
- 訴訟保有:法的保有者によるデータ削除はできません
- 規制保持: 財務記録、雇用記録、その他のカテゴリには、必須保持期間がある
- 第三者の権利:要求を満たすことは、他人の権利に悪影響を及ぼす可能性がある

### 応答プロセス

1. システム全体でリクエスト者のすべての個人データを収集
2. 免除および文書をベースに適用して下さい
3. 対応準備:リクエストを履行するか、なぜ(全体または一部)満たさないのかを説明するか
4. 否定(全体または一部):拒否のための特定の法的根拠を引用して下さい
5. 監督当局に苦情を申し立てる権利の要求者を通知する
6. 応答を文書化し、要求と応答のレコードを保持

## 規制監視基本

### モニターの

開発の意識を以下に維持する:
- **規制ガイド** : 監督当局(ICO、CNIL、FTC、州AGなど)からの新規または更新されたガイダンス
- **強制アクション** : シグナル規制優先事項の罰金、注文、および決済
- **立法的な変更**: 新規プライバシー法、既存の法令の改正、規則の実施
- **業界標準** : ISO27001、SOC2、NISTフレームワーク、およびセクター固有の要件の更新
- **クロスボーダートランスファー開発** : 適切な決定、SCCの更新、データローカリゼーション要件

### モニタリングアプローチ

1. **規制当局の通信を購読する** (ニュースレター、RSSフィード、公式発表)
2. **関連する法的出版物を追跡する** 新規開発の分析
3. **業界団体の最新情報をレビュー** セクター固有のガイダンスのため
4. **規制カレンダーを維持** 既定の期限、有効日、およびコンプライアンスマイルストーン
5. **法務チームを短くする** 組織の処理活動に影響を及ぼす材料開発

### エスカレーション・クリテリア

規制のシニア・カウンセラーやリーダーシップへの発展を加速:
- 組織のコア事業活動に直接影響を及ぼす新しい規制やガイダンス
- 組織のセクター信号における執行行動は、規制のスルチニを強調した
- コンプライアンスの期限は、組織的な変更を必要とするアプローチです
- 組織が直面するデータ転送機構は、チャレンジまたは無効化されます
- 規制当局は、組織に関わる照会または調査を開始

## ヒント

1. **具体的に** 「全てのユーザーをメールしたい」というのは「マーケティングキャンペーン」よりも優れている。
2. **地理を含ま** — 法令により異なる場合
3. **データのメンション** — どのような個人データが関与しているのか? これは、ほとんどのコンプライアンス要件を駆動します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: compliance-check
description: Run a compliance check on a proposed action, product feature, or business initiative, surfacing applicable regulations, required approvals, and risk areas. Use when launching a feature that touches personal data, when marketing or product proposes something with regulatory implications, or when you need to know which approvals and jurisdictional requirements apply before proceeding.
argument-hint: "<action or initiative to check>"
---

# /compliance-check -- Compliance Review

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Run a compliance check on a proposed action, product feature, marketing campaign, or business initiative.

**Important**: This command assists with legal workflows but does not provide legal advice. Compliance assessments should be reviewed by qualified legal professionals. Regulatory requirements change frequently; always verify current requirements with authoritative sources.

## Usage

```
/compliance-check $ARGUMENTS
```

## What I Need From You

Describe what you're planning to do. Examples:
- "We want to launch a referral program with cash rewards"
- "We're adding biometric authentication to our mobile app"
- "We need to process EU customer data in our US data center"
- "Marketing wants to use customer testimonials in ads"

## Output

```markdown
## Compliance Check: [Initiative]

### Summary
[Quick assessment: Proceed / Proceed with conditions / Requires further review]

### Applicable Regulations and Policies
| Regulation/Policy | Relevance | Key Requirements |
|-------------------|-----------|-----------------|
| [GDPR / CCPA / HIPAA / etc.] | [How it applies] | [What you need to do] |

### Requirements
| # | Requirement | Status | Action Needed |
|---|-------------|--------|---------------|
| 1 | [Requirement] | [Met / Not Met / Unknown] | [What to do] |

### Risk Areas
| Risk | Severity | Mitigation |
|------|----------|------------|
| [Risk] | [High/Med/Low] | [How to address] |

### Recommended Actions
1. [Most important action]
2. [Second priority]
3. [Third priority]

### Approvals Needed
| Approver | Why | Status |
|----------|-----|--------|
| [Person/Team] | [Reason] | [Pending] |

### Further Review Recommended
[Areas where outside counsel or specialist review is advised]
```

## Privacy Regulation Overview

### GDPR (General Data Protection Regulation)

**Scope**: Applies to processing of personal data of individuals in the EU/EEA, regardless of where the processing organization is located.

**Key Obligations for In-House Legal Teams**:
- **Lawful basis**: Identify and document lawful basis for each processing activity (consent, contract, legitimate interest, legal obligation, vital interest, public task)
- **Data subject rights**: Respond to access, rectification, erasure, portability, restriction, and objection requests within 30 days (extendable by 60 days for complex requests)
- **Data protection impact assessments (DPIAs)**: Required for processing likely to result in high risk to individuals
- **Breach notification**: Notify supervisory authority within 72 hours of becoming aware of a personal data breach; notify affected individuals without undue delay if high risk
- **Records of processing**: Maintain Article 30 records of processing activities
- **International transfers**: Ensure appropriate safeguards for transfers outside EEA (SCCs, adequacy decisions, BCRs)
- **DPO requirement**: Appoint a Data Protection Officer if required (public authority, large-scale processing of special categories, large-scale systematic monitoring)

**Common In-House Legal Touchpoints**:
- Reviewing vendor DPAs for GDPR compliance
- Advising product teams on privacy by design requirements
- Responding to supervisory authority inquiries
- Managing cross-border data transfer mechanisms
- Reviewing consent mechanisms and privacy notices

### CCPA / CPRA (California Consumer Privacy Act / California Privacy Rights Act)

**Scope**: Applies to businesses that collect personal information of California residents and meet revenue, data volume, or data sale thresholds.

**Key Obligations**:
- **Right to know**: Consumers can request disclosure of personal information collected, used, and shared
- **Right to delete**: Consumers can request deletion of their personal information
- **Right to opt-out**: Consumers can opt out of the sale or sharing of personal information
- **Right to correct**: Consumers can request correction of inaccurate personal information (CPRA addition)
- **Right to limit use of sensitive personal information**: Consumers can limit use of sensitive PI to specific purposes (CPRA addition)
- **Non-discrimination**: Cannot discriminate against consumers who exercise their rights
- **Privacy notice**: Must provide a privacy notice at or before collection describing categories of PI collected and purposes
- **Service provider agreements**: Contracts with service providers must restrict use of PI to the specified business purpose

**Response Timelines**:
- Acknowledge receipt within 10 business days
- Respond substantively within 45 calendar days (extendable by 45 days with notice)

### Other Key Regulations to Monitor

| Regulation | Jurisdiction | Key Differentiators |
|---|---|---|
| **LGPD** (Brazil) | Brazil | Similar to GDPR; requires DPO appointment; National Data Protection Authority (ANPD) enforcement |
| **POPIA** (South Africa) | South Africa | Information Regulator oversight; required registration of processing |
| **PIPEDA** (Canada) | Canada (federal) | Consent-based framework; OPC oversight; being modernized |
| **PDPA** (Singapore) | Singapore | Do Not Call registry; mandatory breach notification; PDPC enforcement |
| **Privacy Act** (Australia) | Australia | Australian Privacy Principles (APPs); notifiable data breaches scheme |
| **PIPL** (China) | China | Strict cross-border transfer rules; data localization requirements; CAC oversight |
| **UK GDPR** | United Kingdom | Post-Brexit UK version; ICO oversight; similar to EU GDPR with UK-specific adequacy |

## DPA Review Checklist

When reviewing a Data Processing Agreement or Data Processing Addendum, verify the following:

### Required Elements (GDPR Article 28)

- [ ] **Subject matter and duration**: Clearly defined scope and term of processing
- [ ] **Nature and purpose**: Specific description of what processing will occur and why
- [ ] **Type of personal data**: Categories of personal data being processed
- [ ] **Categories of data subjects**: Whose personal data is being processed
- [ ] **Controller obligations and rights**: Controller's instructions and oversight rights

### Processor Obligations

- [ ] **Process only on documented instructions**: Processor commits to process only per controller's instructions (with exception for legal requirements)
- [ ] **Confidentiality**: Personnel authorized to process have committed to confidentiality
- [ ] **Security measures**: Appropriate technical and organizational measures described (Article 32 reference)
- [ ] **Sub-processor requirements**:
  - [ ] Written authorization requirement (general or specific)
  - [ ] If general authorization: notification of changes with opportunity to object
  - [ ] Sub-processors bound by same obligations via written agreement
  - [ ] Processor remains liable for sub-processor performance
- [ ] **Data subject rights assistance**: Processor will assist controller in responding to data subject requests
- [ ] **Security and breach assistance**: Processor will assist with security obligations, breach notification, DPIAs, and prior consultation
- [ ] **Deletion or return**: On termination, delete or return all personal data (at controller's choice) and delete existing copies unless legal retention required
- [ ] **Audit rights**: Controller has right to conduct audits and inspections (or accept third-party audit reports)
- [ ] **Breach notification**: Processor will notify controller of personal data breaches without undue delay (ideally within 24-48 hours; must enable controller to meet 72-hour regulatory deadline)

### International Transfers

- [ ] **Transfer mechanism identified**: SCCs, adequacy decision, BCRs, or other valid mechanism
- [ ] **SCCs version**: Using current EU SCCs (June 2021 version) if applicable
- [ ] **Correct module**: Appropriate SCC module selected (C2P, C2C, P2P, P2C)
- [ ] **Transfer impact assessment**: Completed if transferring to countries without adequacy decisions
- [ ] **Supplementary measures**: Technical, organizational, or contractual measures to address gaps identified in transfer impact assessment
- [ ] **UK addendum**: If UK personal data is in scope, UK International Data Transfer Addendum included

### Practical Considerations

- [ ] **Liability**: DPA liability provisions align with (or don't conflict with) the main services agreement
- [ ] **Termination alignment**: DPA term aligns with the services agreement
- [ ] **Data locations**: Processing locations specified and acceptable
- [ ] **Security standards**: Specific security standards or certifications required (SOC 2, ISO 27001, etc.)
- [ ] **Insurance**: Adequate insurance coverage for data processing activities

### Common DPA Issues

| Issue | Risk | Standard Position |
|---|---|---|
| Blanket sub-processor authorization without notification | Loss of control over processing chain | Require notification with right to object |
| Breach notification timeline > 72 hours | May prevent timely regulatory notification | Require notification within 24-48 hours |
| No audit rights (or audit rights only via third-party reports) | Cannot verify compliance | Accept SOC 2 Type II + right to audit upon cause |
| Data deletion timeline not specified | Data retained indefinitely | Require deletion within 30-90 days of termination |
| No data processing locations specified | Data could be processed anywhere | Require disclosure of processing locations |
| Outdated SCCs | Invalid transfer mechanism | Require current EU SCCs (2021 version) |

## Data Subject Request Handling

### Request Intake

When a data subject request is received:

1. **Identify the request type**:
   - Access (copy of personal data)
   - Rectification (correction of inaccurate data)
   - Erasure / deletion ("right to be forgotten")
   - Restriction of processing
   - Data portability (structured, machine-readable format)
   - Objection to processing
   - Opt-out of sale/sharing (CCPA/CPRA)
   - Limit use of sensitive personal information (CPRA)

2. **Identify applicable regulation(s)**:
   - Where is the data subject located?
   - Which laws apply based on your organization's presence and activities?
   - What are the specific requirements and timelines?

3. **Verify identity**:
   - Confirm the requester is who they claim to be
   - Use reasonable verification measures proportionate to the sensitivity of the data
   - Do not require excessive documentation

4. **Log the request**:
   - Date received
   - Request type
   - Requester identity
   - Applicable regulation
   - Response deadline
   - Assigned handler

### Response Timelines

| Regulation | Initial Acknowledgment | Substantive Response | Extension |
|---|---|---|---|
| GDPR | Not specified (best practice: promptly) | 30 days | +60 days (with notice) |
| CCPA/CPRA | 10 business days | 45 calendar days | +45 days (with notice) |
| UK GDPR | Not specified (best practice: promptly) | 30 days | +60 days (with notice) |
| LGPD | Not specified | 15 days | Limited extensions |

### Exemptions and Exceptions

Before fulfilling a request, check whether any exemptions apply:

**Common exemptions across regulations**:
- Legal claims defense or establishment
- Legal obligations requiring retention
- Public interest or official authority
- Freedom of expression and information (for erasure requests)
- Archiving in the public interest or scientific/historical research

**Organization-specific considerations**:
- Litigation hold: Data subject to a legal hold cannot be deleted
- Regulatory retention: Financial records, employment records, and other categories may have mandatory retention periods
- Third-party rights: Fulfilling the request might adversely affect the rights of others

### Response Process

1. Gather all personal data of the requester across systems
2. Apply any exemptions and document the basis
3. Prepare response: fulfill the request or explain why (in whole or part) it cannot be fulfilled
4. If denying (in whole or part): cite the specific legal basis for denial
5. Inform the requester of their right to lodge a complaint with the supervisory authority
6. Document the response and retain records of the request and response

## Regulatory Monitoring Basics

### What to Monitor

Maintain awareness of developments in:
- **Regulatory guidance**: New or updated guidance from supervisory authorities (ICO, CNIL, FTC, state AGs, etc.)
- **Enforcement actions**: Fines, orders, and settlements that signal regulatory priorities
- **Legislative changes**: New privacy laws, amendments to existing laws, implementing regulations
- **Industry standards**: Updates to ISO 27001, SOC 2, NIST frameworks, and sector-specific requirements
- **Cross-border transfer developments**: Adequacy decisions, SCC updates, data localization requirements

### Monitoring Approach

1. **Subscribe to regulatory authority communications** (newsletters, RSS feeds, official announcements)
2. **Track relevant legal publications** for analysis of new developments
3. **Review industry association updates** for sector-specific guidance
4. **Maintain a regulatory calendar** of known upcoming deadlines, effective dates, and compliance milestones
5. **Brief the legal team** on material developments that affect the organization's processing activities

### Escalation Criteria

Escalate regulatory developments to senior counsel or leadership when:
- A new regulation or guidance directly affects the organization's core business activities
- An enforcement action in the organization's sector signals heightened regulatory scrutiny
- A compliance deadline is approaching that requires organizational changes
- A data transfer mechanism the organization relies on is challenged or invalidated
- A regulatory authority initiates an inquiry or investigation involving the organization

## Tips

1. **Be specific** — "We want to email all our users" is better than "marketing campaign."
2. **Include the geography** — Compliance requirements vary by jurisdiction.
3. **Mention the data** — What personal data is involved? This drives most compliance requirements.
````

</details>
