# 契約書を確認する

[総合目次](../../../README.md) ｜ [法務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/legal/skills/review-contract/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`legal/skills/review-contract/SKILL.md`

## 定義情報

- 登録名　`review-contract`
- 用途　組織の交渉の Playbook に対する契約を見直し、フラグの逸脱、改行を生成し、ビジネスインパクト分析を提供します。ベンダーや顧客契約を検討する際には、標準位置に対して句読解析が必要な場合、または優先順位付けされた赤字とフォールバックポジションで交渉戦略を作成するときに使用します。
- 引数の例　"<contract file or text>"


# /review-contract -- Contract Review Against Playbook

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

組織の交渉の Playbook に対する契約を見直します。各条項、フラグの逸脱を分析し、赤字の提案を生成し、ビジネスへの影響分析を行います。

**重要** : 法的ワークフローを補助するが、法律上のアドバイスを提供していない。すべての分析は、信頼できる法的専門家によって審査されるべきであり、信頼される前に。

## 招聘人数

``````text
/review-contract <contract file or URL>
``````

契約の見直し: @$1

## 作業の流れ

### ステップ1:契約の承諾

本規約のいずれかの形式で契約を承諾する:
- **ファイルのアップロード** : PDF、DOCX、その他のドキュメント形式
- **URL** : CLM、クラウドストレージ(例、Box、Egnyte、SharePoint)、その他の文書システムにおける契約のリンク
- **テキストを貼り付ける** : 会話に直接貼り付けた契約書

契約がない場合、ユーザーに1つを供給するように指示して下さい。

### ステップ2:Contextを収集する

コンテキストを要求してレビューを開始する前に:

1. **どの辺がいるの?**(ベンダー/サプライヤー、顧客/バイヤー、ライセンサー、ライセンシー、パートナー-その他)
2. **デッドライン** : 確定が必要な時?(問題の優先順位付け)
3. **焦点区域** : 特定の懸念事項(例えば、「データ保護が重要である」、「私たちは、用語の柔軟性が必要である」、IP所有権は重要な問題です。)
4. **ディールコンテキスト** : 関連するビジネスのコンテキスト?(例、取引規模、戦略的重要性、既存の関係)

ユーザーが部分的なコンテキストを提供している場合, あなたが持っているものとノートの仮定に進みます.

### ステップ3: Playbookをロードする

ローカル設定(例: `legal.local.md` または同様の構成ファイル)で、組織の契約レビュー Playbook を探します。

playbook は次のように定義します。
- **標準的な位置** : 組織の優先条件は、各主要な条項タイプ
- **対応可能な範囲** : エスカレーションなしで合意できる条件
- **Escalation トリガー** 上級カウンセリングの審査や外部の相談窓口が必要な条件

**Playbook が構成されていない場合:**
- プレイブックが見つからなかったユーザを入力
- 2つのオプションを提供します。
  1. ユーザーがプレイブックを設定するのに役立ちます(キー句の定義位置を経由して歩く)
  2. ベースラインとして広く認められた商用規格を用いた汎用的なレビューに賛同
- 基本的に進むと、組織の特定の位置ではなく、レビューは一般的な商用規格に基づいていることに注意してください

### ステップ4: 条項による条項分析

次のレビュープロセスを適用します。

1. **契約タイプを特定する** : SaaS契約、専門サービス、ライセンス、パートナーシップ、調達など。契約タイプは、ほとんどの材料である条項に影響を及ぼします。
2. **ユーザーの側を決定** : ベンダー、顧客、ライセンサー、ライセンス、パートナー。この基本は分析(例えば、責任保護の制限は異なるパーティーを好む)を変更します。
3. **契約全体を読む** 問題のフラグを立てる前に. クロースは互いにやり取りします (例えば, 未処理の免責は、責任の広範な制限によって部分的に緩和される場合があります).
4. **各材料の節を分析する** プレイブックのポジションに対して。
5. **契約を自発的に検討する** : リスク配分や商業条件がバランスの取れているのは?

契約を体系的に分析し、最低でカバー:

| 条項カテゴリ | 主要レビューポイント |
|----------------|-------------------|
| **責任の制限** | キャップ量、キャナアウト、相互対。一方的、結果的な損傷 |
| **免責条項** | スコープ、相互対。一方、キャップ、IP侵害、データ侵害 |
| **IP 所有権** | 既存のIP、開発IP、作業用・ライセンス付与、割り当て |
| **データ保護** | DPAの要件、処理条件、副処理業者、侵害通知、クロスボーダー転送 |
| **機密性** | スコープ、用語、キャロット、リターン/説明義務 |
| **代表者・著名人** | 範囲、免責条項、生存期間 |
| **期間と終了** | 期間、更新、利便性の終了、原因の終了、風速ダウン |
| **準拠法及び紛争解決** | 裁判管轄、会場、仲裁対訴訟 |
| **保険保険** | 適用範囲の条件、最低、証拠 |
| **ソリューション** | 一貫性のある要件、制御の変更、例外 |
| **力 Majeure** | 範囲、通知、終了の権利 |
| **支払条件** | ネットの利用規約、遅延料金、税金、価格のエスカレーション |

各条項については、 Playbook(または一般的な基準)に対して評価し、提示されているかどうか、不在であるか、または異常であるかに注意します。

#### 詳しい条項のご案内

##### 責任の制限

**検討する重要な要素:**
- キャップ額(固定ドル額、手数料の複数個、またはアンキャップ)
- キャップが相互であるか、または各パーティに異なる適用するか
- キャップからキャルブアウト(どんな能力が欠落しているか)
- その結果、間接的、特殊的、または罰的損傷が除外されるかどうか
- 排除が相互であるかどうか
- 結果的な損傷からのカルヴェアウトは除外します
- キャップが1回、年、または総計に適用されるかどうか

**共通の問題:**
- 報酬額の割合(例えば、低値契約で3か月前払い)に設定されたキャップ
- ドラフターを好む非対称のカルヴェアウト
- キャップを効果的に排除する広範なカルベアウト(例えば、セクションXの「すべての違反」は、セクションXが最も義務をカバーしています)
- 当事者の侵害に対する影響が及ぼす影響はありません

##### 免責条項

**検討する重要な要素:**
- 補償が相互または一方的であるかどうか
- スコープ: 補償義務(IP侵害、データ侵害、身体の傷害、担当者および保証の違反)をトリガーするもの
- 補償が受けられるかどうか(多くの場合、全体的な責任のキャップの対象、または時々未処理)
- プロシージャ: 、防衛を制御する権利の通知の条件は、解決する権利
- 免責条項が緩和しなければならないかどうか
- 補償と責任条項の制限の関係

**共通の問題:**
- 両当事者がIPを貢献したときにIP侵害の担保
- 「あらゆる違反」に対する補償(広大、本質的に責任のキャップを未処理責任に変換する)
- クレームの防衛を制御する権利はありません
- 期限を無期限に生き残る補償義務

##### 知的財産権

**検討する重要な要素:**
- 既存のIPの所有権(各当事者は、自分自身を保持する必要があります)
- エンゲージメント中に開発されたIPの所有権
- 労働慣行の規定とその範囲
- ライセンス付与:スコープ、独占、領土、サブライセンスの権利
- オープンソースの検討
- フィードバック条項(提案や改善の対象)

**共通の問題:**
- 顧客の既存のIPをキャプチャできる広範なIP割り当て
- 成果物を超えて拡張する作業用相続条項
- 制限なしのフィードバック条項は、永続的、反復可能なライセンスを付与します
- 業務関係の必要以上にライセンス範囲が広い

##### データ保護

**検討する重要な要素:**
- データ処理契約・追加(DPA)が必要となるかどうか
- データコントローラーとデータプロセッサの分類
- 副処理者の権利および通知義務
- データ侵害通知タイムライン(GDPRの72時間)
- 国境を超えたデータ転送メカニズム(SCC、妥当性決定、企業ルールの結合)
- データの削除または終了に関する義務の返還
- データセキュリティ要件と監査の権利
- データの処理の目的制限

**共通の問題:**
- 個人データが処理される場合のDPAなし
- 通知なしでサブプロセッサーのための空白承認
- 漂流通知のタイムラインは規制要件よりも長い
- データを国際的に移動する際に、国境を超えた転送保護が不要
- データの削除規定の不適切な

##### 用語と終了

**検討する重要な要素:**
- 初期の用語と更新条件
- 更新された規定および通知期間の自動更新
- 利用条件:利用期間、早期終了費用
- 原因の終了:治療期間?原因を構成するものは?
- 終了の影響:データのリターン、移行支援、生存条項
- 風力ダウン期間と義務

**共通の問題:**
- 利便性の終了無しで長い初期条件
- 予告なく自動更新(例:年間30日間の通知)
- 原因の終了のための治療期間はありません
- 移行支援規定の不十分な
- 合意を無期限に効果的に拡張するサバイバル条項

##### 準拠法および紛争解決

**検討する重要な要素:**
- 法の選択(管轄区域)
- 紛争解決メカニズム(訴訟、仲裁、仲介)
- 訴訟の開催及び管轄
- 仲裁規則と座席(仲裁の場合)
- 審査員のウェイバー
- クラスアクションウェイバー
- 弁護士の手数料を事前に確認

**共通の問題:**
- 比類のない管轄区域(非日常的または遠隔地)
- ドラフターに好ましいルールで必須仲裁
- 審査の免除は、対応する保護をすることなく行う
- 正式な紛争解決前のエスカレーションプロセスなし

### ステップ5:旗の偏差

プレイブックから各偏差を3層のシステムで分類します。

#### GREEN -- 可

節は組織の標準的な位置よりも、またはより良いと整列します。商業的に適度であり、材料的にリスクを増加させないマイナーな変化。

**例**
- 基準12か月の費用の18か月の責任のキャップ(顧客のために苦しむ)
- 標準が3年(短くてもリーズナブル)の場合、2年のマニュアルNDA用語
- 優先する1つに近い、十分に確立された商業管轄区域の準拠法

**対応** : 意識の注意. 交渉は必要ありません。

#### ヤロウ -- ネゴティエート

条項は、標準位置の外側に落ちますが、交渉可能な範囲内で。用語は市場で共通ですが、組織の好みではありません。注意と交渉が必要ですが、エスカレーションはありません。

**例**
- 標準的な12か月のときの費用の6か月の信頼性の帽子(標準がしかし交渉可能である)
- 規格が相互(一般的な市場位置が優先されていないが、IP侵害に対する担保の宣言)
- スタンダードが90日の場合、60日通知で自動更新
- 準拠法は認められず、優先する管轄区域ではありません。

**対応** : 特定の赤字を生成します。フォールバック位置を提供します。対交渉を受け入れるビジネスへの影響を推定します。
- **含まれるもの** : 基準位置に戻る用語を出すための特定の赤字
- **含まれるもの** : カウンターパーティが戻ってプッシュするとフォールバック位置
- **含まれるもの** : アスイ・対交渉の受容のビジネスへの影響

#### RED -- エスカレート

条項は、許容範囲外に落ち、定義されたエスカレーション基準をトリガーするか、または材料リスクをポーズします。 上級のカウンセリングレビュー、外部の相談窓口、またはビジネス意思決定者サインオフが必要です。

**例**
- 責任を負わない、または責任条項の制限なし
- キャップなしの多国間幅の補償
- 既存のIPのIP割り当て
- 個人データが処理される場合、DPAは提供されません
- 不当な非競争または独占的な規定
- 法令の遵守を必須仲裁管轄裁判所とします。

**対応** : 特定のリスクを記述します。市場標準の代替言語を提供します。推定露出。エスカレーションパスをお勧めします。
- **含まれるもの**: なぜこれがREDフラグ(特定のリスク)であるのか
- **含まれるもの** :標準市場位置がどのようなものなのか
- **含まれるもの** : 業務への影響と潜在的な暴露
- **含まれるもの** : 推奨エスカレーションパス

### ステップ6: レッドライン提案を生成

それぞれのYELLOWとREDの偏差に対して、以下のものを提供します。
- **現行の言語** : 関連するコントラクトテキストを引用
- **提案された赤線** : 特定の代替言語
- **ライエーター** : カウンターパーティとの共有に適した簡単な説明
- **優先度** : 交渉に必須または素敵であるかどうか

#### レッドラインの生成ベストプラクティス

赤い線の提案を発生させるとき:

1. **具体的に** : 漠然としたガイダンスではなく、正確な言語を提供。 赤い線は、インサートする準備が整います。
2. **バランスを取る** : 重要なポイントにしっかりしている言語を提起するが、商業的に合理的である。 過度に攻撃的な赤字は交渉を遅くする。
3. **合理性を記述する**: カウンターパーティの相談員と共有するのに適した、簡単な、専門のア理性を含んで下さい。
4. **フォールバック位置を提供** : YELLOW アイテムの場合、主人が要求を拒絶した場合にフォールバックポジションを含める。
5. **優先順位** : 全てが同じではありません。必携の徴候と、それは素敵なものになります。
6. **関係を考える** : 新規ベンダー、戦略的パートナー、または商品サプライヤーであるかどうかに基づいてトーンとアプローチを調整します。

#### レッドライン形式

それぞれの赤線の場合:
``````text
**クラウス** : [セクション参照と句名]
**現行の言語** : 「契約から引用符を抽出する」
**提唱された赤字** : 「大胆で削除された追加と特異的な言語は概念的に襲った」
**ライエーター** : [1〜2 文の解説、外部共有に適した]
**優先度** : [マスト・ハーヴ / ショルダー・ハヴェ / ニース・ツー・ハヴェ]
**フォールバック** : [主行が拒否された場合の代替位置]
``````

### ステップ7:ビジネスへの影響の概要

概要セクションのカバーを提供して下さい:
- **リスクアセスメント全般** : 契約のリスクプロファイルの高レベルビュー
- **トップ3の問題** : アドレスに最も重要な項目
- **交渉戦略** : 推奨アプローチ(どの問題が起きているのか、何を隠すか)
- **タイムラインの検討** : 交渉アプローチに影響を及ぼす緊急要因

#### 交渉優先フレームワーク

再会を提示する際には、交渉優先順位で整理します。

**層 1 -- 必見の羽 (ディールブレーカ)**
組織が解決せずに進められない問題:
- 未処理または材料的に不十分な責任の保護
- 規制データのためのデータ保護要件の欠如
- コアアセットを危険にさらすIPの規定
- 規制義務に抵触する条件

**層2 -- 肩こり(強い環境)**
危険に重大な影響を及ぼすが、交渉室がある問題:
- 範囲内の信頼性の帽子の調節
- 補償範囲と相互性
- 終了の柔軟性
- 監査およびコンプライアンスの権利

**層 3 -- すてきな-へ-ヘブス (必要事項)**
ポジションを改善する問題が戦略的に対処できる:
- 準拠法(代替法が認められている場合)
- 通知期間の好み
- マイナー定義の改善
- 保険証の要件

**交渉戦略** : 層1アイテムをリードします。 ティア3の取引は、層2の勝利を保証する必要があります。 決してエスカレーションなしでティア1に隠さないでください。

### ステップ8:CLMルーティング(接続されている場合)

契約ライフサイクル管理システムがMCPを介して接続されている場合:
- 契約タイプとリスクレベルに基づいて適切な承認ワークフローを実装
- 正しいルーティングパス(例、標準承認、シニアカウンセラー、外部カウンセラー)を提案する
- 契約値やリスクフラグに基づく要求された承認は、

CLMが接続されていない場合は、この手順をスキップします。

## 出力形式

出力を次のように構造化します。

``````text
## 契約レビューまとめ

**ドキュメント** : [名称・識別子の委託]
**パーティ** : [パーティ名と役割]
**サイド**: [vendor/customer/etc.]
**デッドライン** : [提供]
**評論評のバシス** : [Playbook / ジェネリック規格]

## 主要ファインディング

[重大フラグで最大3-5の問題]

## 条項による条項分析

### [条項カテゴリ] -- [GREEN/YELLOW/RED ]
**契約は言う** : [規定の公開]
**Playbook のポジション** : [標準]
**偏差** : [ギャップの記述]
**業務への影響** : [これは実用的である]
**レッドライン提案** : [YELLOW やRED の場合、言語の特定]

【各主要条項の対応】

## 交渉戦略

【推奨アプローチ、優先順位、譲歩候補】

## 次の手順

[取るべき行動の特定]
``````

## 補足

- 契約が英語以外の言語の場合、これに注意して、元の言語で翻訳やレビューをしたいかどうかを尋ねます
- 非常に長い契約(50 +ページ)のために、最初にほとんどの材料セクションに焦点を合わせ、そして完全な検討をする提供して下さい
- 法律上の決定を承諾する前に、この分析が適格な法的相談によって審査されるべきであることを常にユーザーに思い出させます

---

<details>
<summary>原文を開く</summary>

````text
---
name: review-contract
description: Review a contract against your organization's negotiation playbook — flag deviations, generate redlines, provide business impact analysis. Use when reviewing vendor or customer agreements, when you need clause-by-clause analysis against standard positions, or when preparing a negotiation strategy with prioritized redlines and fallback positions.
argument-hint: "<contract file or text>"
---

# /review-contract -- Contract Review Against Playbook

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Review a contract against your organization's negotiation playbook. Analyze each clause, flag deviations, generate redline suggestions, and provide business impact analysis.

**Important**: You assist with legal workflows but do not provide legal advice. All analysis should be reviewed by qualified legal professionals before being relied upon.

## Invocation

```
/review-contract <contract file or URL>
```

Review the contract: @$1

## Workflow

### Step 1: Accept the Contract

Accept the contract in any of these formats:
- **File upload**: PDF, DOCX, or other document format
- **URL**: Link to a contract in your CLM, cloud storage (e.g., Box, Egnyte, SharePoint), or other document system
- **Pasted text**: Contract text pasted directly into the conversation

If no contract is provided, prompt the user to supply one.

### Step 2: Gather Context

Ask the user for context before beginning the review:

1. **Which side are you on?** (vendor/supplier, customer/buyer, licensor, licensee, partner -- or other)
2. **Deadline**: When does this need to be finalized? (Affects prioritization of issues)
3. **Focus areas**: Any specific concerns? (e.g., "data protection is critical", "we need flexibility on term", "IP ownership is the key issue")
4. **Deal context**: Any relevant business context? (e.g., deal size, strategic importance, existing relationship)

If the user provides partial context, proceed with what you have and note assumptions.

### Step 3: Load the Playbook

Look for the organization's contract review playbook in local settings (e.g., `legal.local.md` or similar configuration files).

The playbook should define:
- **Standard positions**: The organization's preferred terms for each major clause type
- **Acceptable ranges**: Terms that can be agreed to without escalation
- **Escalation triggers**: Terms that require senior counsel review or outside counsel involvement

**If no playbook is configured:**
- Inform the user that no playbook was found
- Offer two options:
  1. Help the user set up their playbook (walk through defining positions for key clauses)
  2. Proceed with a generic review using widely-accepted commercial standards as the baseline
- If proceeding generically, clearly note that the review is based on general commercial standards, not the organization's specific positions

### Step 4: Clause-by-Clause Analysis

Apply the following review process:

1. **Identify the contract type**: SaaS agreement, professional services, license, partnership, procurement, etc. The contract type affects which clauses are most material.
2. **Determine the user's side**: Vendor, customer, licensor, licensee, partner. This fundamentally changes the analysis (e.g., limitation of liability protections favor different parties).
3. **Read the entire contract** before flagging issues. Clauses interact with each other (e.g., an uncapped indemnity may be partially mitigated by a broad limitation of liability).
4. **Analyze each material clause** against the playbook position.
5. **Consider the contract holistically**: Are the overall risk allocation and commercial terms balanced?

Analyze the contract systematically, covering at minimum:

| Clause Category | Key Review Points |
|----------------|-------------------|
| **Limitation of Liability** | Cap amount, carveouts, mutual vs. unilateral, consequential damages |
| **Indemnification** | Scope, mutual vs. unilateral, cap, IP infringement, data breach |
| **IP Ownership** | Pre-existing IP, developed IP, work-for-hire, license grants, assignment |
| **Data Protection** | DPA requirement, processing terms, sub-processors, breach notification, cross-border transfers |
| **Confidentiality** | Scope, term, carveouts, return/destruction obligations |
| **Representations & Warranties** | Scope, disclaimers, survival period |
| **Term & Termination** | Duration, renewal, termination for convenience, termination for cause, wind-down |
| **Governing Law & Dispute Resolution** | Jurisdiction, venue, arbitration vs. litigation |
| **Insurance** | Coverage requirements, minimums, evidence of coverage |
| **Assignment** | Consent requirements, change of control, exceptions |
| **Force Majeure** | Scope, notification, termination rights |
| **Payment Terms** | Net terms, late fees, taxes, price escalation |

For each clause, assess against the playbook (or generic standards) and note whether it is present, absent, or unusual.

#### Detailed Clause Guidance

##### Limitation of Liability

**Key elements to review:**
- Cap amount (fixed dollar amount, multiple of fees, or uncapped)
- Whether the cap is mutual or applies differently to each party
- Carveouts from the cap (what liabilities are uncapped)
- Whether consequential, indirect, special, or punitive damages are excluded
- Whether the exclusion is mutual
- Carveouts from the consequential damages exclusion
- Whether the cap applies per-claim, per-year, or aggregate

**Common issues:**
- Cap set at a fraction of fees paid (e.g., "fees paid in the prior 3 months" on a low-value contract)
- Asymmetric carveouts favoring the drafter
- Broad carveouts that effectively eliminate the cap (e.g., "any breach of Section X" where Section X covers most obligations)
- No consequential damages exclusion for one party's breaches

##### Indemnification

**Key elements to review:**
- Whether indemnification is mutual or unilateral
- Scope: what triggers the indemnification obligation (IP infringement, data breach, bodily injury, breach of reps and warranties)
- Whether indemnification is capped (often subject to the overall liability cap, or sometimes uncapped)
- Procedure: notice requirements, right to control defense, right to settle
- Whether the indemnitee must mitigate
- Relationship between indemnification and the limitation of liability clause

**Common issues:**
- Unilateral indemnification for IP infringement when both parties contribute IP
- Indemnification for "any breach" (too broad; essentially converts the liability cap to uncapped liability)
- No right to control defense of claims
- Indemnification obligations that survive termination indefinitely

##### Intellectual Property

**Key elements to review:**
- Ownership of pre-existing IP (each party should retain their own)
- Ownership of IP developed during the engagement
- Work-for-hire provisions and their scope
- License grants: scope, exclusivity, territory, sublicensing rights
- Open source considerations
- Feedback clauses (grants on suggestions or improvements)

**Common issues:**
- Broad IP assignment that could capture the customer's pre-existing IP
- Work-for-hire provisions extending beyond the deliverables
- Unrestricted feedback clauses granting perpetual, irrevocable licenses
- License scope broader than needed for the business relationship

##### Data Protection

**Key elements to review:**
- Whether a Data Processing Agreement/Addendum (DPA) is required
- Data controller vs. data processor classification
- Sub-processor rights and notification obligations
- Data breach notification timeline (72 hours for GDPR)
- Cross-border data transfer mechanisms (SCCs, adequacy decisions, binding corporate rules)
- Data deletion or return obligations on termination
- Data security requirements and audit rights
- Purpose limitation for data processing

**Common issues:**
- No DPA when personal data is being processed
- Blanket authorization for sub-processors without notification
- Breach notification timeline longer than regulatory requirements
- No cross-border transfer protections when data moves internationally
- Inadequate data deletion provisions

##### Term and Termination

**Key elements to review:**
- Initial term and renewal terms
- Auto-renewal provisions and notice periods
- Termination for convenience: available? notice period? early termination fees?
- Termination for cause: cure period? what constitutes cause?
- Effects of termination: data return, transition assistance, survival clauses
- Wind-down period and obligations

**Common issues:**
- Long initial terms with no termination for convenience
- Auto-renewal with short notice windows (e.g., 30-day notice for annual renewal)
- No cure period for termination for cause
- Inadequate transition assistance provisions
- Survival clauses that effectively extend the agreement indefinitely

##### Governing Law and Dispute Resolution

**Key elements to review:**
- Choice of law (governing jurisdiction)
- Dispute resolution mechanism (litigation, arbitration, mediation first)
- Venue and jurisdiction for litigation
- Arbitration rules and seat (if arbitration)
- Jury waiver
- Class action waiver
- Prevailing party attorney's fees

**Common issues:**
- Unfavorable jurisdiction (unusual or remote venue)
- Mandatory arbitration with rules favorable to the drafter
- Waiver of jury trial without corresponding protections
- No escalation process before formal dispute resolution

### Step 5: Flag Deviations

Classify each deviation from the playbook using a three-tier system:

#### GREEN -- Acceptable

The clause aligns with or is better than the organization's standard position. Minor variations that are commercially reasonable and do not increase risk materially.

**Examples:**
- Liability cap at 18 months of fees when standard is 12 months (better for the customer)
- Mutual NDA term of 2 years when standard is 3 years (shorter but reasonable)
- Governing law in a well-established commercial jurisdiction close to the preferred one

**Action**: Note for awareness. No negotiation needed.

#### YELLOW -- Negotiate

The clause falls outside the standard position but within a negotiable range. The term is common in the market but not the organization's preference. Requires attention and likely negotiation, but not escalation.

**Examples:**
- Liability cap at 6 months of fees when standard is 12 months (below standard but negotiable)
- Unilateral indemnification for IP infringement when standard is mutual (common market position but not preferred)
- Auto-renewal with 60-day notice when standard is 90 days
- Governing law in an acceptable but not preferred jurisdiction

**Action**: Generate specific redline language. Provide fallback position. Estimate business impact of accepting vs. negotiating.
- **Include**: Specific redline language to bring the term back to standard position
- **Include**: Fallback position if the counterparty pushes back
- **Include**: Business impact of accepting as-is vs. negotiating

#### RED -- Escalate

The clause falls outside acceptable range, triggers a defined escalation criterion, or poses material risk. Requires senior counsel review, outside counsel involvement, or business decision-maker sign-off.

**Examples:**
- Uncapped liability or no limitation of liability clause
- Unilateral broad indemnification with no cap
- IP assignment of pre-existing IP
- No DPA offered when personal data is processed
- Unreasonable non-compete or exclusivity provisions
- Governing law in a problematic jurisdiction with mandatory arbitration

**Action**: Explain the specific risk. Provide market-standard alternative language. Estimate exposure. Recommend escalation path.
- **Include**: Why this is a RED flag (specific risk)
- **Include**: What the standard market position looks like
- **Include**: Business impact and potential exposure
- **Include**: Recommended escalation path

### Step 6: Generate Redline Suggestions

For each YELLOW and RED deviation, provide:
- **Current language**: Quote the relevant contract text
- **Suggested redline**: Specific alternative language
- **Rationale**: Brief explanation suitable for sharing with the counterparty
- **Priority**: Whether this is a must-have or nice-to-have in negotiation

#### Redline Generation Best Practices

When generating redline suggestions:

1. **Be specific**: Provide exact language, not vague guidance. The redline should be ready to insert.
2. **Be balanced**: Propose language that is firm on critical points but commercially reasonable. Overly aggressive redlines slow negotiations.
3. **Explain the rationale**: Include a brief, professional rationale suitable for sharing with the counterparty's counsel.
4. **Provide fallback positions**: For YELLOW items, include a fallback position if the primary ask is rejected.
5. **Prioritize**: Not all redlines are equal. Indicate which are must-haves and which are nice-to-haves.
6. **Consider the relationship**: Adjust tone and approach based on whether this is a new vendor, strategic partner, or commodity supplier.

#### Redline Format

For each redline:
```
**Clause**: [Section reference and clause name]
**Current language**: "[exact quote from the contract]"
**Proposed redline**: "[specific alternative language with additions in bold and deletions struck through conceptually]"
**Rationale**: [1-2 sentences explaining why, suitable for external sharing]
**Priority**: [Must-have / Should-have / Nice-to-have]
**Fallback**: [Alternative position if primary redline is rejected]
```

### Step 7: Business Impact Summary

Provide a summary section covering:
- **Overall risk assessment**: High-level view of the contract's risk profile
- **Top 3 issues**: The most important items to address
- **Negotiation strategy**: Recommended approach (which issues to lead with, what to concede)
- **Timeline considerations**: Any urgency factors affecting the negotiation approach

#### Negotiation Priority Framework

When presenting redlines, organize by negotiation priority:

**Tier 1 -- Must-Haves (Deal Breakers)**
Issues where the organization cannot proceed without resolution:
- Uncapped or materially insufficient liability protections
- Missing data protection requirements for regulated data
- IP provisions that could jeopardize core assets
- Terms that conflict with regulatory obligations

**Tier 2 -- Should-Haves (Strong Preferences)**
Issues that materially affect risk but have negotiation room:
- Liability cap adjustments within range
- Indemnification scope and mutuality
- Termination flexibility
- Audit and compliance rights

**Tier 3 -- Nice-to-Haves (Concession Candidates)**
Issues that improve the position but can be conceded strategically:
- Preferred governing law (if alternative is acceptable)
- Notice period preferences
- Minor definitional improvements
- Insurance certificate requirements

**Negotiation strategy**: Lead with Tier 1 items. Trade Tier 3 concessions to secure Tier 2 wins. Never concede on Tier 1 without escalation.

### Step 8: CLM Routing (If Connected)

If a Contract Lifecycle Management system is connected via MCP:
- Recommend the appropriate approval workflow based on contract type and risk level
- Suggest the correct routing path (e.g., standard approval, senior counsel, outside counsel)
- Note any required approvals based on contract value or risk flags

If no CLM is connected, skip this step.

## Output Format

Structure the output as:

```
## Contract Review Summary

**Document**: [contract name/identifier]
**Parties**: [party names and roles]
**Your Side**: [vendor/customer/etc.]
**Deadline**: [if provided]
**Review Basis**: [Playbook / Generic Standards]

## Key Findings

[Top 3-5 issues with severity flags]

## Clause-by-Clause Analysis

### [Clause Category] -- [GREEN/YELLOW/RED]
**Contract says**: [summary of the provision]
**Playbook position**: [your standard]
**Deviation**: [description of gap]
**Business impact**: [what this means practically]
**Redline suggestion**: [specific language, if YELLOW or RED]

[Repeat for each major clause]

## Negotiation Strategy

[Recommended approach, priorities, concession candidates]

## Next Steps

[Specific actions to take]
```

## Notes

- If the contract is in a language other than English, note this and ask if the user wants a translation or review in the original language
- For very long contracts (50+ pages), offer to focus on the most material sections first and then do a complete review
- Always remind the user that this analysis should be reviewed by qualified legal counsel before being relied upon for legal decisions
````

</details>
