# 秘密保持契約を一次審査する

[総合目次](../../../README.md) ｜ [法務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/legal/skills/triage-nda/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`legal/skills/triage-nda/SKILL.md`

## 定義情報

- 登録名　`triage-nda`
- 用途　着信したNDAを迅速に試し、グリーン(標準承認)、YELLOW(コヌールレビュー)、RED(フル法的レビュー)として分類します。新しいNDAが販売または事業開発から到着したときに使用して、埋め込まれた非ゾルチ、非コンペット、または欠落したカルヴェーアウトのスクリーニング、またはNDAが標準的な委任の下で署名することができるかどうかを決定するとき。
- 引数の例　"<NDA file or text>"


# /triage-nda -- NDA Pre-Screening

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

NDAのトリアージ: @$1

標準的なスクリーニング基準に対するNDAの着信を迅速に試すことができます。 NDAのルーティングを分類します:標準承認、カウンセラーレビュー、または完全な法的レビュー。

**重要** : 法的ワークフローを補助するが、法律上のアドバイスを提供していない。すべての分析は、信頼できる法的専門家によって審査されるべきであり、信頼される前に。

## 招聘人数

``````text
/triage-nda
``````

## 作業の流れ

### ステップ1:NDAを受け入れます

任意の形式でNDAを承諾:
- **ファイルのアップロード** : PDF、DOCX、その他のドキュメント形式
- **URL** : 文書システム内のNDAへのリンク
- **テキストを貼り付ける** : NDA テキストを直接貼り付ける

NDAが提供されていない場合は、ユーザーに1つを供給するように指示します。

### ステップ2:NDA Playbookをロードする

ローカル設定(例: `legal.local.md` )の NDA スクリーニング基準を探します。

NDA Playbook は次のように定義します。
- 相互対. 一方的な要件
- 許容期間の長さ
- 必須の車いす
- 禁止規定
- 組織固有の要件

**NDA Playbook が構成されていない場合:**
- 合理的な市場標準のデフォルトで提示
- デフォルトは使用していることに注意してください
- デフォルトは適用しました:
  - 必要な義務(組織が開示するだけではない)
  - 期間:貿易秘密のための5年までの2〜3年規格
  - 必要な標準的なカルヴェート: 独自に開発され、公に利用できる、適度に法によって要求される第三者から受け取られる
  - 勧誘や非通告の規定はありません
  - 残留条項なし(または提示した場合にスコープが狭く)
  - 適法な商業管轄区域における準拠法

### ステップ3:クイックスクリーン

スクリーニング基準ごとにNDAを評価する。

#### 1. 合意体制
- [ ] **特定されるタイプ** : 相互NDA、単国(開示等)、または多国間(受取人)
- [ ] **コンテキストの適切な処理** : 業務関係に適したNDA型ですか?(例えば、調査協議の相互、片道開示の一方的)
- [ ] **独立合意** : より大きな商取引契約に埋め込まれた機密性セクションではなく、NDAが独立合意であることを確認します

#### 2. 機密情報の定義
- [ ] **合理的な範囲** : 過渡しない(「機密とマークされていないか」の全ての情報が無効です)
- [ ] **印の条件** : 印が必須であれば、有効か?(口頭開示30日以内に商標を提示する)
- [ ] **除外の提示** : 規格除外を定義(下記標準のカルヴェート参照)
- [ ] **問題のある包含無し** : 公に利用可能な情報や、独自に開発された資料を機密として定義しない

#### 3. 受給者義務
- [ ] **介護基準** : 個人情報に関する合理的な注意または少なくとも同じ注意
- [ ] **制限の使用** : 利用目的に限定
- [ ] **ディスクロージャー制限** : 類似の義務に拘束されている人を知る必要がある者に限定される
- [ ] **多岐にわたる義務はありません** : 実用的である要件(例えば、全ての通信を暗号化し、物理的なログを維持)

#### 4. 標準的なキャルブアウト
以下のすべてのカルヴェートは、以下のいずれかのカルヴェートを提示する必要があります。
- [ ] **公正な知識** : 受取者の不備を一切使用しない情報
- [ ] **優先所持** : 開示前の受取人に既に知られる情報
- [ ] **独立した開発** : 秘密情報の利用や参照なしに独自に開発された情報
- [ ] **第三者のレシート** : 制限なく第三者から正式に受信した情報
- [ ] **法的強制** 法令、法的な手続き(法令等により認められる場合の開示)

#### 5. 許可された開示
- [ ] **従業員数** : 知っておくべき社員と共有できる
- [ ] **Contractors/advisors** : 同様の機密義務の下で、契約者、顧問、および専門コンサルタントと共有することができます
- [ ] **アフィリエイト** : アフィリエイトと共有できる(ビジネスの目的に必要であれば)
- [ ] **Legal/regulatory** : 法令等により開示することがございます。

#### 6. 期間と期間
- [ ] **契約期間** : 関係の合理的な期間(1-3年は標準)
- [ ] **機密性生存** : 期限が経過した後、適度に義務を負います(2-5年は標準的です。貿易秘密は長くなる場合があります)
- [ ] **永久にない** : 不定または永久機密義務を避けてください(ただし、長期保護を保証する取引秘密)

#### 7. 返品・削除
- [ ] **義務トリガー** : 終了または要請
- [ ] **合理的な範囲** : 機密情報やコピーの全部を返し、破壊する
- [ ] **保持例外** : 法令、社内のコンプライアンス・バックアップポリシーにより必要なコピーの保持を許可する
- [ ] **認証** : 破壊の証明は合理的です。スモーン・フィダヴィットは一様です

#### 8. 救済
- [ ] **集中的救済** : 侵害が不可解な被害や不安定な救済が適切と判断される場合
- [ ] **未決のダメージ** : NDAの液状ダメージ節を避けます
- [ ] **片面ではなく**: 救済規定は、両者(相互NDA)に等しく適用されます。

#### 9. フラグへの問題の規定
- [ ] **受診者以外** : 従業員の非勧誘規定は、NDAに含まれない
- [ ] **ノンコンペ無し** : NDA は、非準拠の規定を含まないようにする。
- [ ] **免責なし** : 相手が他の相手と同じような議論を交わすのを制限するべきではない
- [ ] **スタンドチルなし** : 立法または類似の制限条項(M&A文脈を除く)は含まないでください。
- [ ] **残留条項なし**(または、細心のスコープ): 残留条項が提示されている場合は、個人を有給したメモリに保持される情報に限定されるべきであり、取引秘密や特許取得済みの情報には適用されない
- [ ] **IP の割り当てか免許証無し** : 知的財産権を付与しない
- [ ] **監査権なし** : 標準のNDAでは珍しい

#### 10. 準拠法および管轄裁判所
- [ ] **合理的な管轄区域** : 商業管轄区域の確保
- [ ] **コンサルティング** : 準拠法および管轄権は、同一または関連管轄区域に定めるもの
- [ ] **必須仲裁なし**(標準NDA): 訴訟は一般的にNDA紛争に優先されます

### ステップ4:分類して下さい

スクリーニング結果に基づいて、分類を割り当てます。

#### GREEN -- 標準的な承認

**全て すべて** 以下は真でなければなりません:
- NDAは相互(または適切な方向の一方的)です
- 標準的なカルヴェートはすべて存在しています
- 用語は、標準範囲(1-3年、生存2-5年)の範囲内です。
- 受容体、非通告、または免責条項なし
- 残留条項、または残留条項は、厳密にスコープ付けされていない
- 法的な管轄区域を準拠法とする
- 標準的な救済(液体による損傷なし)
- 許可された開示には、従業員、契約者、顧問が含まれます。
- 返品/保証規定には、法的/コンプライアンスに対する保持例外が含まれます。
- 機密情報の定義は合理的にスコープ付けされる

**ルーティング** : 権限の標準的な委任による承認。 相談レビューは必要ありません。
- **対応** : 権威の標準的な委任と署名を約束

#### YELLOW - 相談レビューが必要

**以上** 以下は存在しますが、NDA は根本的に問題はありません。
- 機密情報の定義は、好まれるものではなく、不当なものよりも広範です
- 用語は標準よりも長いが、市場範囲(例、合意期間の5年、生存期間7年)の範囲内です。
- 難しさなく追加できる標準的なカルヴェアウトを欠く
- 残留条項は存在しますが、微分に負った記憶にスコープ付けられます
- 準拠法は、許容範囲外で禁止されています。
- 相互NDA(例えば、片側が少し広い開示を認めている)でマイナーな非対称性
- 印の要求は現りが、実行可能
- 返品/説明は、明示的な保持例外が欠如します(暗黙するが追加されるべき)
- 不正なものではなく、非有害な規定(例えば、潜在的な違反の通知義務)

**ルーティング** : カウンセリングレビューの具体的な問題のフラグ。 相談者は、レビューパスでマイナーな赤字で解決する可能性が高い。
- **対応** : カウンセリングは、単一のレビューパスで解決する可能性が高い

#### RED -- 重要な問題

**以上** 以下は、次のとおりです。
- **相互に必要とされるときの一方的**(または関係の間違った方向)
- **重要なキャスティングを見逃す**(特に独立した開発または法的強制)
- **非勧誘または非準拠の規定** NDAに埋め込まれた
- **過失または立法規定** 適切な業務コンテキストなし
- **不当な言葉** (10年以上、または取引秘密正当化なしの永久)
- **オーバーロード定義** 公的な情報や独自に開発された資料をキャプチャできる
- **広い残留条項** 機密情報を使用するライセンスを効果的に作成する
- **IPの割り当てか免許証の付与** 隠されているNDA
- **液状ダメージまたはペナルティの規定**
- **監査権** 合理的な範囲や通知の要件なし
- **比類なき管轄区域** 強制的な仲裁
- **ドキュメントは実際にはNDAではなく、**(機密性を超えて、実質的な商用条件、独占性、その他の義務を含みます)

**ルーティング** : 法的審査が必須です。署名しないでください。交渉、組織の標準的なフォームNDAへの反対、または拒絶を要求します。
- **対応** : 署名しないでください。交渉または反対の提案が必要です

### ステップ5: トリエージレポートを生成

構造化されたレポートを出力して下さい:

``````text
## NDA優先度の判定レポート

**分類: 分類** : [グリーン/イエロー/レッド]
**パーティ** : [パーティー名]
**種類** : [相互/横(開示)]/横(受取)]
**用語集** : [利用]
**準拠法** : [管轄]
**評論評のバシス** : [Playbook/Default Standards] の [Playbook/デフォルト標準]

## 審査結果

| クリテリオン | 状態 | 補足 |
|-----------|--------|-------|
| 相互義務 | [PASS/FLAG/FAIL] | [詳細] |
| 定義スコープ | [PASS/FLAG/FAIL] | [詳細] |
| 用語集 | [PASS/FLAG/FAIL] | [詳細] |
| 標準的なキャルブアウト | [PASS/FLAG/FAIL] | [詳細] |
| [その他] | | |

## 発行物が発見された

### [Issue 1 -- YELLOW/RED] の一覧
**新着情報** : [説明]
**リスク** : [何がうまくいくか]
**提案された修正** : [特定の言語またはアプローチ]

【各号の繰り返し】

## おすすめ商品

[次のステップを具体的に: 承認、特定のノートでレビューを送信します。または拒否/カウンター]

## 次の手順

1. [アクション項目1]
2. [アクション項目2]
``````

### ステップ6:ルーティング提案

分類に基づいて、適切な次のステップをお勧めします。

| 分類: 分類 | おすすめのアクション | 典型的なタイムライン |
|---|---|---|
| GREEN | 権限の委任ごとの署名のための承認とルート | 当日の |
| YELLOW | 特定の問題の特定された査読者をフラグを立てて送信する | 1-2営業日 |
| RED | 完全レビューのためのエンゲージメントカウンセリング; カウンター提案または標準フォームを用意する | 3-5営業日 |

YELLOWとREDの分類:
- 特定の人物またはレビューすべき役割を特定する(組織がルーティング規則を定義している場合)
- 重要なポイントを迅速に理解するために、レビュー担当者に適した問題の簡単な要約を含める
- 組織が標準のNDAを持っている場合は、RED-classified NDAsの反対として送信することを推奨します

## 一般的なNDAの問題と標準位置

### 課題:機密情報のオーバーロード定義
**標準的な位置** : 秘密情報は、明示的な除外事項を明示した利用目的に関連して開示された非公開情報に限定されるべきである。
**レッドラインのアプローチ** : 機密としてマークまたは識別される情報に対する定義を絞り込み、または合理的な人物が情報や開示状況の性質を守って理解していることを理解します。

### 課題:独立した開発のキャバレーを欠く
**標準的な位置** : 開示者の秘密情報を参照したり使用したりすることなく、独自に開発された情報のためのカルーアウトを含まなければなりません。
**不足している場合のリスク** : 社内に開発された製品や機能が、カウンターパーティの機密情報から派生していたと主張する。
**レッドラインのアプローチ** : 標準的な独立した開発のカルヴェートを追加します。

### 課題:従業員の非勧誘
**標準的な位置** : 受入禁止条項は、NDAに所属しません。これらは、雇用契約、M&A協定、または特定の商用契約で適切です。
**レッドラインのアプローチ** : 完全規定を削除します。カウンターパーティが主張する場合、対象の勧誘(一般募集ではなく)に制限し、短期(12か月)を設定してください。

### 課題:広い残留条項
**標準的な位置** : 残留条項に抵抗します。必要に応じて、(a)一般的なアイデア、コンセプト、ノウハウ、または権限のあるアクセス権を有する個人の有給記憶に保持された技術、(b)明示的に取引秘密および特許取得可能な情報を排除する。(c)IPライセンスは付与されません。
**あまりにも広い場合のリスク** : 第三者の機密情報を開示する際のライセンスを有効活用します。

### 課題: 永続的機密性の義務
**標準的な位置** : 開示または終了から2-5年、後続的である。取引秘密は、取引秘密を保持している限り保護を保証することができる。
**レッドラインのアプローチ** : 定義された用語で永久義務を置き換えます。 より長い情報の保護のための取引秘密のカルヴェースを提供します。

## 補足

- ドキュメントがNDA(例えば、NDAとラベル付けされても、実質的な商用条件が含まれている)でなければ、REDとしてすぐにフラグを立てて、代わりに完全な契約レビューを推薦します
- より大きな合意(例えば、MSAの機密セクション)の一部であるNDAについては、より広範な合意コンテキストが分析に影響を与える可能性があることに注意してください
- 常にこれがスクリーニングツールであり、カウンセラーは、ユーザーが不確実である項目をレビューする必要があります。

---

<details>
<summary>原文を開く</summary>

````text
---
name: triage-nda
description: Rapidly triage an incoming NDA and classify it as GREEN (standard approval), YELLOW (counsel review), or RED (full legal review). Use when a new NDA arrives from sales or business development, when screening for embedded non-solicits, non-competes, or missing carveouts, or when deciding whether an NDA can be signed under standard delegation.
argument-hint: "<NDA file or text>"
---

# /triage-nda -- NDA Pre-Screening

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Triage the NDA: @$1

Rapidly triage incoming NDAs against standard screening criteria. Classify the NDA for routing: standard approval, counsel review, or full legal review.

**Important**: You assist with legal workflows but do not provide legal advice. All analysis should be reviewed by qualified legal professionals before being relied upon.

## Invocation

```
/triage-nda
```

## Workflow

### Step 1: Accept the NDA

Accept the NDA in any format:
- **File upload**: PDF, DOCX, or other document format
- **URL**: Link to the NDA in a document system
- **Pasted text**: NDA text pasted directly

If no NDA is provided, prompt the user to supply one.

### Step 2: Load NDA Playbook

Look for NDA screening criteria in local settings (e.g., `legal.local.md`).

The NDA playbook should define:
- Mutual vs. unilateral requirements
- Acceptable term lengths
- Required carveouts
- Prohibited provisions
- Organization-specific requirements

**If no NDA playbook is configured:**
- Proceed with reasonable market-standard defaults
- Note clearly that defaults are being used
- Defaults applied:
  - Mutual obligations required (unless the organization is only disclosing)
  - Term: 2-3 years standard, up to 5 years for trade secrets
  - Standard carveouts required: independently developed, publicly available, rightfully received from third party, required by law
  - No non-solicitation or non-compete provisions
  - No residuals clause (or narrowly scoped if present)
  - Governing law in a reasonable commercial jurisdiction

### Step 3: Quick Screen

Evaluate the NDA against each screening criterion systematically.

#### 1. Agreement Structure
- [ ] **Type identified**: Mutual NDA, Unilateral (disclosing party), or Unilateral (receiving party)
- [ ] **Appropriate for context**: Is the NDA type appropriate for the business relationship? (e.g., mutual for exploratory discussions, unilateral for one-way disclosures)
- [ ] **Standalone agreement**: Confirm the NDA is a standalone agreement, not a confidentiality section embedded in a larger commercial agreement

#### 2. Definition of Confidential Information
- [ ] **Reasonable scope**: Not overbroad (avoid "all information of any kind whether or not marked as confidential")
- [ ] **Marking requirements**: If marking is required, is it workable? (Written marking within 30 days of oral disclosure is standard)
- [ ] **Exclusions present**: Standard exclusions defined (see Standard Carveouts below)
- [ ] **No problematic inclusions**: Does not define publicly available information or independently developed materials as confidential

#### 3. Obligations of Receiving Party
- [ ] **Standard of care**: Reasonable care or at least the same care as for own confidential information
- [ ] **Use restriction**: Limited to the stated purpose
- [ ] **Disclosure restriction**: Limited to those with need to know who are bound by similar obligations
- [ ] **No onerous obligations**: No requirements that are impractical (e.g., encrypting all communications, maintaining physical logs)

#### 4. Standard Carveouts
All of the following carveouts should be present:
- [ ] **Public knowledge**: Information that is or becomes publicly available through no fault of the receiving party
- [ ] **Prior possession**: Information already known to the receiving party before disclosure
- [ ] **Independent development**: Information independently developed without use of or reference to confidential information
- [ ] **Third-party receipt**: Information rightfully received from a third party without restriction
- [ ] **Legal compulsion**: Right to disclose when required by law, regulation, or legal process (with notice to the disclosing party where legally permitted)

#### 5. Permitted Disclosures
- [ ] **Employees**: Can share with employees who need to know
- [ ] **Contractors/advisors**: Can share with contractors, advisors, and professional consultants under similar confidentiality obligations
- [ ] **Affiliates**: Can share with affiliates (if needed for the business purpose)
- [ ] **Legal/regulatory**: Can disclose as required by law or regulation

#### 6. Term and Duration
- [ ] **Agreement term**: Reasonable period for the business relationship (1-3 years is standard)
- [ ] **Confidentiality survival**: Obligations survive for a reasonable period after termination (2-5 years is standard; trade secrets may be longer)
- [ ] **Not perpetual**: Avoid indefinite or perpetual confidentiality obligations (exception: trade secrets, which may warrant longer protection)

#### 7. Return and Destruction
- [ ] **Obligation triggered**: On termination or upon request
- [ ] **Reasonable scope**: Return or destroy confidential information and all copies
- [ ] **Retention exception**: Allows retention of copies required by law, regulation, or internal compliance/backup policies
- [ ] **Certification**: Certification of destruction is reasonable; sworn affidavit is onerous

#### 8. Remedies
- [ ] **Injunctive relief**: Acknowledgment that breach may cause irreparable harm and equitable relief may be appropriate is standard
- [ ] **No pre-determined damages**: Avoid liquidated damages clauses in NDAs
- [ ] **Not one-sided**: Remedies provisions apply equally to both parties (in mutual NDAs)

#### 9. Problematic Provisions to Flag
- [ ] **No non-solicitation**: NDA should not contain employee non-solicitation provisions
- [ ] **No non-compete**: NDA should not contain non-compete provisions
- [ ] **No exclusivity**: NDA should not restrict either party from entering similar discussions with others
- [ ] **No standstill**: NDA should not contain standstill or similar restrictive provisions (unless M&A context)
- [ ] **No residuals clause** (or narrowly scoped): If a residuals clause is present, it should be limited to information retained in unaided memory of individuals and should not apply to trade secrets or patented information
- [ ] **No IP assignment or license**: NDA should not grant any intellectual property rights
- [ ] **No audit rights**: Unusual in standard NDAs

#### 10. Governing Law and Jurisdiction
- [ ] **Reasonable jurisdiction**: A well-established commercial jurisdiction
- [ ] **Consistent**: Governing law and jurisdiction should be in the same or related jurisdictions
- [ ] **No mandatory arbitration** (in standard NDAs): Litigation is generally preferred for NDA disputes

### Step 4: Classify

Based on the screening results, assign a classification:

#### GREEN -- Standard Approval

**All** of the following must be true:
- NDA is mutual (or unilateral in the appropriate direction)
- All standard carveouts are present
- Term is within standard range (1-3 years, survival 2-5 years)
- No non-solicitation, non-compete, or exclusivity provisions
- No residuals clause, or residuals clause is narrowly scoped
- Reasonable governing law jurisdiction
- Standard remedies (no liquidated damages)
- Permitted disclosures include employees, contractors, and advisors
- Return/destruction provisions include retention exception for legal/compliance
- Definition of confidential information is reasonably scoped

**Routing**: Approve via standard delegation of authority. No counsel review required.
- **Action**: Proceed to signature with standard delegation of authority

#### YELLOW -- Counsel Review Needed

**One or more** of the following are present, but the NDA is not fundamentally problematic:
- Definition of confidential information is broader than preferred but not unreasonable
- Term is longer than standard but within market range (e.g., 5 years for agreement term, 7 years for survival)
- Missing one standard carveout that could be added without difficulty
- Residuals clause present but narrowly scoped to unaided memory
- Governing law in an acceptable but non-preferred jurisdiction
- Minor asymmetry in a mutual NDA (e.g., one party has slightly broader permitted disclosures)
- Marking requirements present but workable
- Return/destruction lacks explicit retention exception (likely implied but should be added)
- Unusual but non-harmful provisions (e.g., obligation to notify of potential breach)

**Routing**: Flag specific issues for counsel review. Counsel can likely resolve with minor redlines in a single review pass.
- **Action**: Counsel can likely resolve in a single review pass

#### RED -- Significant Issues

**One or more** of the following are present:
- **Unilateral when mutual is required** (or wrong direction for the relationship)
- **Missing critical carveouts** (especially independent development or legal compulsion)
- **Non-solicitation or non-compete provisions** embedded in the NDA
- **Exclusivity or standstill provisions** without appropriate business context
- **Unreasonable term** (10+ years, or perpetual without trade secret justification)
- **Overbroad definition** that could capture public information or independently developed materials
- **Broad residuals clause** that effectively creates a license to use confidential information
- **IP assignment or license grant** hidden in the NDA
- **Liquidated damages or penalty provisions**
- **Audit rights** without reasonable scope or notice requirements
- **Highly unfavorable jurisdiction** with mandatory arbitration
- **The document is not actually an NDA** (contains substantive commercial terms, exclusivity, or other obligations beyond confidentiality)

**Routing**: Full legal review required. Do not sign. Requires negotiation, counterproposal with the organization's standard form NDA, or rejection.
- **Action**: Do not sign; requires negotiation or counterproposal

### Step 5: Generate Triage Report

Output a structured report:

```
## NDA Triage Report

**Classification**: [GREEN / YELLOW / RED]
**Parties**: [party names]
**Type**: [Mutual / Unilateral (disclosing) / Unilateral (receiving)]
**Term**: [duration]
**Governing Law**: [jurisdiction]
**Review Basis**: [Playbook / Default Standards]

## Screening Results

| Criterion | Status | Notes |
|-----------|--------|-------|
| Mutual Obligations | [PASS/FLAG/FAIL] | [details] |
| Definition Scope | [PASS/FLAG/FAIL] | [details] |
| Term | [PASS/FLAG/FAIL] | [details] |
| Standard Carveouts | [PASS/FLAG/FAIL] | [details] |
| [etc.] | | |

## Issues Found

### [Issue 1 -- YELLOW/RED]
**What**: [description]
**Risk**: [what could go wrong]
**Suggested Fix**: [specific language or approach]

[Repeat for each issue]

## Recommendation

[Specific next step: approve, send for review with specific notes, or reject/counter]

## Next Steps

1. [Action item 1]
2. [Action item 2]
```

### Step 6: Routing Suggestion

Based on the classification, recommend the appropriate next step:

| Classification | Recommended Action | Typical Timeline |
|---|---|---|
| GREEN | Approve and route for signature per delegation of authority | Same day |
| YELLOW | Send to designated reviewer with specific issues flagged | 1-2 business days |
| RED | Engage counsel for full review; prepare counterproposal or standard form | 3-5 business days |

For YELLOW and RED classifications:
- Identify the specific person or role that should review (if the organization has defined routing rules)
- Include a brief summary of issues suitable for the reviewer to quickly understand the key points
- If the organization has a standard form NDA, recommend sending it as a counterproposal for RED-classified NDAs

## Common NDA Issues and Standard Positions

### Issue: Overbroad Definition of Confidential Information
**Standard position**: Confidential information should be limited to non-public information disclosed in connection with the stated purpose, with clear exclusions.
**Redline approach**: Narrow the definition to information that is marked or identified as confidential, or that a reasonable person would understand to be confidential given the nature of the information and circumstances of disclosure.

### Issue: Missing Independent Development Carveout
**Standard position**: Must include a carveout for information independently developed without reference to or use of the disclosing party's confidential information.
**Risk if missing**: Could create claims that internally-developed products or features were derived from the counterparty's confidential information.
**Redline approach**: Add standard independent development carveout.

### Issue: Non-Solicitation of Employees
**Standard position**: Non-solicitation provisions do not belong in NDAs. They are appropriate in employment agreements, M&A agreements, or specific commercial agreements.
**Redline approach**: Delete the provision entirely. If the counterparty insists, limit to targeted solicitation (not general recruitment) and set a short term (12 months).

### Issue: Broad Residuals Clause
**Standard position**: Resist residuals clauses. If required, limit to: (a) general ideas, concepts, know-how, or techniques retained in the unaided memory of individuals who had authorized access; (b) explicitly exclude trade secrets and patentable information; (c) does not grant any IP license.
**Risk if too broad**: Effectively grants a license to use the disclosing party's confidential information for any purpose.

### Issue: Perpetual Confidentiality Obligation
**Standard position**: 2-5 years from disclosure or termination, whichever is later. Trade secrets may warrant protection for as long as they remain trade secrets.
**Redline approach**: Replace perpetual obligation with a defined term. Offer a trade secret carveout for longer protection of qualifying information.

## Notes

- If the document is not actually an NDA (e.g., it's labeled as an NDA but contains substantive commercial terms), flag this immediately as a RED and recommend full contract review instead
- For NDAs that are part of a larger agreement (e.g., confidentiality section in an MSA), note that the broader agreement context may affect the analysis
- Always note that this is a screening tool and counsel should review any items the user is uncertain about
````

</details>
