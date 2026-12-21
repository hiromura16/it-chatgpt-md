# 法務回答の案を作る

[総合目次](../../../README.md) ｜ [法務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/legal/skills/legal-response/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`legal/skills/legal-response/SKILL.md`

## 定義情報

- 登録名　`legal-response`
- 用途　テンプレート化された応答を使用しない状況のための組み込みのエスカレーションチェックで、設定されたテンプレートを使用して一般的な法的問い合わせに対する応答を生成します。データ主体の要求、訴訟の把握通知、ベンダーの法的質問、ビジネスチームからのNDAリクエスト、またはサブポエナに応答するときに使用します。
- 引数の例　「お問い合わせタイプ」


# /legal-response　テンプレートから回答を作成する

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

設定されたテンプレートを使用して一般的な法的問い合わせに対する応答を生成します。特定の詳細でレスポンスをカスタマイズし、テンプレートされた応答を使用しない状況に対してエスカレーショントリガーを含みます。

**重要** : このコマンドは、法的ワークフローを支援しますが、法律上のアドバイスを提供していません。 生成された応答は、特に規制された通信のために、送信される前に、資格のある法的専門家によって検討する必要があります。

## 招聘人数

``````text
/legal-response [お問い合わせタイプ]
``````

共通の照会のタイプ:
- `dsr` または `data-subject-request` -- データ主体 access/deletion/correction リクエスト
- `hold` または `discovery-hold` -- 訴訟通知を保持します。
- `vendor` または `vendor-question` -- ベンダー法的質問
- `nda` または `nda-request` -- 営業チームからの NDA 要求
- `privacy` または `privacy-inquiry` - プライバシーに関する質問
- `subpoena` -- サブポエナまたは法的プロセス応答
- `insurance` -- 保険請求通知
- `custom` -- カスタムテンプレートを使用する

問い合わせ型が提供されていない場合は、その対応の種類をユーザーに尋ねて、利用可能なカテゴリを表示してください。

## 作業の流れ

### ステップ1:問い合わせタイプを特定する

ユーザから問い合わせタイプを受け付けます。もし、タイプがあいまいでしたら、利用可能なカテゴリを表示し、明確に依頼してください。

### ステップ2:テンプレートをロードする

ローカル設定(例、`legal.local.md`、またはテンプレートディレクトリ)のテンプレートを探します。

**テンプレートが構成されている場合:**
- 問い合わせ型に適切なテンプレートをロードする
- 必要な変数を識別します(受信名、日付、特定の詳細)

**テンプレートが構成されていない場合:**
- この問い合わせタイプにテンプレートが見つからなかったユーザを入力
- テンプレートの作成を支援するためのオファー(以下、テンプレート作成ガイドを参照してください)
- 問い合わせタイプに基づいて、合理的なデフォルト応答構造を提供

### ステップ3:エスカレーション・トリガーをチェック

応答を生成する前に、この状況がテンプレートされた応答を使用しない特性を持っているかどうかを評価します。

#### ユニバーサルエスカレーショントリガー(すべてのカテゴリーに適用)
- 問題は潜在的な訴訟または規制調査を含みます
- 問い合わせは、規制当局、政府機関、または法執行機関から
- 応答は、拘束力のある法的コミットメントまたは権利放棄を作成することができます
- 問題は潜在的な犯罪責任を含みます
- メディアの注意が関与しているか、または可能性が高い
- 状況は未曾有(チームによる事前の取り扱いなし)
- 複数の管轄区域は、競合する要件に関与しています
- 役員のリーダーシップや役員の関与

#### データ主体の要求エスカレーション・トリガー
- 未成年者のデータを含む、または未成年者を代用する
- 要求は規制当局(個人ではない)からのものです
- リクエストは、訴訟のホールドに基づくデータを含む
- 要求は、アクティブな紛争や人事の問題を持つ現在のまたは元従業員です
- リクエストスコープは、珍しい範囲で、釣りの遠征であるように見える
- 要求は、管轄区域で処理されたデータを一意の条件と伴います
- リクエストは、特別なカテゴリデータ(健康、生体認証、遺伝)を含む

#### ディスカバリーホールドエスカレーショントライガー
- 問題は潜在的な犯罪責任を含みます
- 保存範囲は不明、紛争、または潜在的に過渡される
- 特定のデータがスコープ内にあるかどうかについて質問があります。
- 同一または関連性のある場合の優先保持
- 保有者は、継続的な事業運営に著しく影響を及ぼす可能性があります
- 規制解除要件と競合を保持する
- ホールドスコープのクラストオブジェクト

#### ベンダーの質問エスカレーショントリガー
- 問題は、紛争または潜在的な違反を含みます
- ベンダーは、訴訟や終了を脅かす
- 質問は規制遵守(契約条件ではありません)を含みます
- 応答は、結合約束や波動を作成することができます
- 応答は進行中の交渉に影響を与えることができます

#### NDA リクエストエスカレーショントリガー
- カウンターパーティーは競合他社です
- NDAは、政府の分類情報を含む
- 業務コンテキストは、NDAが潜在的なM&Aトランザクションの対象であることを示唆しています
- 異常な主題(AIの訓練データ、生物測定データ、等)を要求することを含む

#### サブポエナ/法的プロセスエスカレーショントリガー
- **ALWAYSは、カウンセリングレビューが必要です**(開始点のみ)
- 特定された特権問題
- サードパーティのデータを関与
- 国境を越えての生産問題
- 不当なタイムライン

**エスカレーショントリガーが検出されると:**
1. **ストップ** : テンプレートの応答を生成しない
2. **アラート** :エスカレーショントリガーが検出されたユーザを入力
3. **説明** トリガーが検出されたことを記述し、なぜ重要なのか
4. **おすすめ** : 適切なエスカレーションパス(シニアカウンセリング、外部相談、特定のチームメンバー)を提案
5. **オファー** : 最終回答ではなく、カウンセリングレビュー(「DRAFT - FOR COUNSEL REVIEW ONLY」と明確にマーク)のドラフトを提供

### ステップ4: 収集する特定の詳細

応答をカスタマイズするために必要な詳細のユーザーをプロンプト:

**データ主体の要求:**
- リクエスト名と連絡先情報
- リクエストの種類(アクセス、削除、訂正、ポータビリティ、オプトアウト)
- どのようなデータが関与しているか
- 準拠法(GDPR、CCPA、CPRA等)
- 対応期限

**発見のホールド:**
- マット名と参照番号
- カルソディアン(保存が必要な時)
- 保存範囲(日付範囲、データの種類、システム)
- 外部の相談窓口
- 有効日

**ベンダーの質問:**
- ベンダー名
- 参照契約(該当する場合)
- 特定の質問が対処される
- 関連する契約条項

**NDA の要求:**
- 営業チームへのお問い合わせ
- カウンターパーティー名
- NDAの目的
- 相互または一方的
- 特別な条件

### ステップ5:応答を生成します

テンプレートを収集した詳細で表示します。 応答を確認します。
- 適切なトーン(ビジネスオーディエンスの法的性が高まらない、プロフェッショナルで明確に)
- 応答タイプに必要なすべての法的要素が含まれています
- 特定の日付、期限、および義務の参照
- 受取人のための次のステップを明確にして下さい
- 適切な免責条項または洞窟が含まれています

送信前にレビューをユーザーに受け止めてもらうためのドラフト応答を提示します。

#### カスタマイズガイドライン

**必須のカスタマイズ** — テンプレート化されたレスポンスは、次のものをカスタマイズする必要があります。
- 正しい名前、日付、および参照番号
- 状況の特定の事実
- 準拠法および規制
- 問い合わせが受けられたときに基づく正しい応答期限
- 署名ブロックを適切に取得し、情報に連絡する

**トーン調整** — トーンを以下のように調整します。
- **想定読者** : 外部、事業対法、個人対規制当局
- **関係性** : 新規のカウンターパーティー対既存のパートナー対逆パーティー
- **感度:** : ルーチンのお問い合わせ対コンテンツの問題対規制調査
- **緊急事態** : 標準タイムライン対. 必要な迅速な対応

**判断固有の調整:**
- 要求者の管轄区域のために引用された規則が正しいことであることを確認して下さい
- 適法に合わせるタイムラインを調整する
- 管轄権固有の権利情報を含める
- 管轄権適用法的な用語を使用する

### ステップ6:テンプレート作成(テンプレートの主張がない場合)

ユーザーが新しいテンプレートを作成する場合は、テンプレート作成ガイド(以下を参照)を歩き、完成したテンプレートをレビューに提示してください。 ユーザーは承認されたテンプレートを将来の使用のために保存することを提案します。

## 応答カテゴリ

### 1. データ主体の要求(DSRs)

**サブカテゴリー**:
- 領収書の承認
- 本人確認の要求
- 充填対応(アクセス、削除、修正)
- 部分的な解説付きで拒否
- 説明付きのフルデニアル
- 延長通知

**主要なテンプレート要素**:
- 準拠法(GDPR、CCPA等)
- 応答のための特定のタイムライン
- アイデンティティの検証要件
- データの主体の権利(監督当局に苦情を申し立てる権利を含みます)
- フォローアップのための連絡先情報

**テンプレート構造例**:
``````text
件名: あなたのデータ [ Access/Deletion/Correction ] リクエスト - リファレンス {{request_id}}

ディール {{requester_name}}

ご希望をお受けしております。 {{request_date}} に [ access/delete/correct ] [適用可能な規則] の下のあなたの個人データ。

[承認・確認・依頼・履行詳細・拒否]

弊社では、実質的に対応いたします。 {{response_deadline}} .

【連絡先情報】
[アクセス情報]
``````

### 2. ディスカバリーホールド(リシグエーションホールド)

**サブカテゴリー**:
- 初期のカストディアンへの通知を保持
- 思い出をつかみ、定期的な再確認
- ホールド変更(スコープ変更)
- リリースを把握

**主要なテンプレート要素**:
- マット名と参照番号
- 保存義務のクリア
- 保存範囲(日付範囲、データの種類、システム、通信タイプ)
- 政治の禁止
- 質問へのお問い合わせ
- 承認要件

**テンプレート構造例**:
``````text
主題: 法的隠された通知 - {{matter_name}} - 必要なアクション

広報・コンサルティング
アトトレット・クリエント・コミュニケーションズ

ディール {{custodian_name}}

上記事項に関連した文書、通信、データ等が含まれている可能性があるため、この通知を受けています。

事前調整のOBLIGATION:
直ちに有効にして下さい、すべての文書および電子的に貯えられた情報(ESI)を関連した保存しなければなりません:
- 主題: {{hold_scope}}
- 開催期間: {{start_date}}
- ドキュメントの種類: {{document_types}}

潜在的な関連資料を削除、破壊、変更、または破棄しないでください。

[システム、メール、チャット、ローカルファイルに関する具体的な手順]

通知書の受領を承諾してください {{acknowledgment_deadline}} .

コンタクト {{legal_contact}} ご質問は、お気軽にお問い合わせ下さい。
``````

### 3. 個人情報に関するお問い合わせ

**サブカテゴリー**:
- Cookie/追跡のお問い合わせ対応
- 個人情報保護方針
- データ共有練習の問い合わせ
- お子様のデータ問い合わせ
- クロスボーダートランスファーの質問

**主要なテンプレート要素**:
- 組織のプライバシー通知への参照
- 現在の慣行に基づく特定の回答
- 関連するプライバシー文書へのリンク
- プライバシーチームへのお問い合わせ

### 4. ベンダーの法的質問

**サブカテゴリー**:
- 契約状況 問い合わせ対応
- 修正依頼の応答
- コンプライアンス認定要求
- 監査対応リクエスト
- 保険証の要求

**主要なテンプレート要素**:
- 該当する合意書への参照
- ベンダーの質問に対する特定の応答
- 必要な洞窟や制限
- 次のステップとタイムライン

### 5. NDA の要求

**サブカテゴリー**:
- 組織の規格書をNDAに送付
- カウンターパーティのNDA(マークアップ付き)受入
- NDAリクエストの記述を解説
- NDAの更新または拡張

**主要なテンプレート要素**:
- NDAの目的
- 標準的な言葉の概略
- 実行手順
- タイムラインの期待

### 6. サブポエナ/法的プロセス

**サブカテゴリー**:
- 領収書の承認
- オブジェクトレター
- 延長リクエスト
- コンプライアンスカバーレター

**主要なテンプレート要素**:
- ケースの参照と管轄
- 特定の異議(もしあれば)
- 保存確認
- コンプライアンスのタイムライン
- プリビレッジログ参照(該当する場合)

**重要なノート** : サブポエナの応答は、ほぼ常に個別化されたカウンセリングレビューを必要とします。テンプレートは、最終的な反応ではなく、フレームワークを始めとする機能を提供します。

### 7. 保険通知

**サブカテゴリー**:
- 初期クレーム通知
- 補足情報
- 権利の応答の予約

**主要なテンプレート要素**:
- 政策番号とカバレッジ期間
- 問題または事件の説明
- イベントのタイムライン
- 取材依頼の確認

## テンプレート管理方法論

### テンプレート組織

テンプレートは、チーム内のローカル設定でカテゴリ別に整理され、維持されるべきです。各テンプレートには以下が含まれます:

1. **分類** : テンプレートアドレスの問い合わせの種類
2. **テンプレート名** : 記述識別子
3. **ユースケース** : このテンプレートが適切である場合
4. **Escalation トリガー** : このテンプレートが使用しないとき
5. **必須変数** : 各用途にカスタマイズしなければならない情報
6. **テンプレートボディ** : 変数プレースホルダを持つ応答テキスト
7. **フォローアップアクション** : 応答を送った後の標準手順
8. **最終審査日** : テンプレートが最後に検証されたとき

### テンプレートのライフサイクル

1. **制作実績** : 最適な慣行とチーム入力に基づくドラフトテンプレート
2. **インタビュー** : テンプレートコンテンツの法的チームレビューと承認
3. **出版論文** : メタデータでテンプレートライブラリに追加
4. **利用条件** : テンプレートを使って応答を生成
5. **フィードバック** : テンプレートが変更される際の追跡で、改善機会を識別
6. **更新情報** : 法令、方針、または慣行が変化する際のテンプレートを改訂
7. **再婚** : もはや適用されないテンプレートのアーカイブ

## テンプレート作成ガイド

ユーザーが新しいテンプレートを作成するのを支援する際に:

### 1. 使用事例を定義する
- 問い合わせのどのタイプがこのアドレスにしますか。
- どのくらいの頻度でこの上がってくるか?
- 典型的な聴衆は誰ですか?
- 典型的な緊急レベルは何ですか?

### 2. 必要な要素を特定する
- 回答に含まれている情報は?
- 規制要件はどのようなものがありますか?
- 組織ポリシーは、このタイプの応答を管理していますか?

### 3. 変数を定義する
- 各使用内容の変更点は?(名前、日付、特定)
- 同じ滞在するものは何ですか?(法的要件、標準言語)
- 明確な変数名を使用して下さい: `{{requester_name}}`、 `{{response_deadline}}`、 `{{matter_reference}}`

### 4. テンプレートのドラフト
- 明確で、専門的言語で書く
- ビジネスオーディエンスの不要な法的ジャーゴンを避けてください
- 法的に要求される要素をすべて含んで下さい
- すべての変数コンテンツのプレースホルダーを追加します。
- メール使用の場合は、件名行テンプレートを含める

### 5.エスカレーション・トリガーを定義する
- このテンプレートを使用すべきことは何ですか?
- 問題が個別化した注意を必要とする特徴は何ですか?
- 具体的に: vague トリガーは有用ではないです

### 6.メタデータの追加
- テンプレート名とカテゴリ
- バージョン番号と最終レビュー日
- 著者とアプリオーバー
- フォローアップアクションチェックリスト

### テンプレート形式

``````text
## テンプレート: {{template_name}}
**分類**: {{category}}
**バージョン**: {{version}} | **最終審査**: {{date}}
**承認されるによって**: {{approver}}

### いつ使うか
- [条件1]
- [条件2]

### いつ(エスカレーショントリガー)使用しないでください
- [トリガー1]
- [トリガー2]

### 変数
| 変数 | 説明 | 例 |
|---|---|---|
| {{var1}} | [それが何であるか] | [例値] |
| {{var2}} | [それが何であるか] | [例値] |

### 演題ライン
[テンプレートをサブジェクトする] {{variables}} ]

### ボディ
{{variables}} でレスポンスボディを ]

### フォローアップアクション
1. [アクション1]
2. [アクション2]

### 補足
【このテンプレートのユーザに特別な指示が有ります】
``````

## 出力形式

``````text
## 生成された応答: [お問い合わせタイプ]

**にほんご** : [受取人]
**参加資格** : [ラインをサブジェクト]

---

[レスポンスボディ]

---

### エスカレーションチェック
[エスカレーショントリガーが検出されていないか、推奨事項でトリガーをフラグしたかの確認]

### フォローアップアクション
1. [投稿アクション]
2. [カレンダーリマインダーの設定]
3. [追跡またはログの要件]
``````

## 補足

- 送信される前に、ユーザーのレビューに対する草案の応答を常に提示する
- MCP 経由でメールに接続すると、応答でメールをドラフトするようになります。
- 応答期限を追跡し、カレンダーリマインダーを設定するためのオファー
- 規制対応(DSR、サブポエナ)については、常に適用される期限と規制要件に注意する
- テンプレートは、テンプレートの応答を変更したときに更新を示唆するので、テンプレートは時間とともに改善することができます

---

<details>
<summary>原文を開く</summary>

````text
---
name: legal-response
description: Generate a response to a common legal inquiry using configured templates, with built-in escalation checks for situations that shouldn't use a templated reply. Use when responding to data subject requests, litigation hold notices, vendor legal questions, NDA requests from business teams, or subpoenas.
argument-hint: "[inquiry-type]"
---

# /legal-response -- Generate Response from Templates

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Generate a response to a common legal inquiry using configured templates. Customizes the response with specific details and includes escalation triggers for situations that should not use a templated response.

**Important**: This command assists with legal workflows but does not provide legal advice. Generated responses should be reviewed by qualified legal professionals before being sent, especially for regulated communications.

## Invocation

```
/legal-response [inquiry-type]
```

Common inquiry types:
- `dsr` or `data-subject-request` -- Data subject access/deletion/correction requests
- `hold` or `discovery-hold` -- Litigation hold notices
- `vendor` or `vendor-question` -- Vendor legal questions
- `nda` or `nda-request` -- NDA requests from business teams
- `privacy` or `privacy-inquiry` -- Privacy-related questions
- `subpoena` -- Subpoena or legal process responses
- `insurance` -- Insurance claim notifications
- `custom` -- Use a custom template

If no inquiry type is provided, ask the user what type of response they need and show available categories.

## Workflow

### Step 1: Identify Inquiry Type

Accept the inquiry type from the user. If the type is ambiguous, show available categories and ask for clarification.

### Step 2: Load Template

Look for templates in local settings (e.g., `legal.local.md` or a templates directory).

**If templates are configured:**
- Load the appropriate template for the inquiry type
- Identify required variables (recipient name, dates, specific details)

**If no templates are configured:**
- Inform the user that no templates were found for this inquiry type
- Offer to help create a template (see Template Creation Guide below)
- Provide a reasonable default response structure based on the inquiry type

### Step 3: Check Escalation Triggers

Before generating any response, evaluate whether this situation has characteristics that should NOT use a templated response.

#### Universal Escalation Triggers (Apply to All Categories)
- The matter involves potential litigation or regulatory investigation
- The inquiry is from a regulator, government agency, or law enforcement
- The response could create a binding legal commitment or waiver
- The matter involves potential criminal liability
- Media attention is involved or likely
- The situation is unprecedented (no prior handling by the team)
- Multiple jurisdictions are involved with conflicting requirements
- The matter involves executive leadership or board members

#### Data Subject Request Escalation Triggers
- Request involves a minor's data, or is from/on behalf of a minor
- Request is from a regulatory authority (not an individual)
- Request involves data that is subject to a litigation hold
- Requester is a current or former employee with an active dispute or HR matter
- Request scope is unusually broad or appears to be a fishing expedition
- Request involves data processed in a jurisdiction with unique requirements
- Request involves special category data (health, biometric, genetic)

#### Discovery Hold Escalation Triggers
- The matter involves potential criminal liability
- The preservation scope is unclear, disputed, or potentially overbroad
- There are questions about whether certain data is within scope
- Prior holds for the same or related matter exist
- The hold may affect ongoing business operations significantly
- Hold conflicts with regulatory deletion requirements
- Custodian objects to the hold scope

#### Vendor Question Escalation Triggers
- The question involves a dispute or potential breach
- The vendor is threatening litigation or termination
- The question involves regulatory compliance (not just contract terms)
- The response could create a binding commitment or waiver
- Response could affect ongoing negotiation

#### NDA Request Escalation Triggers
- The counterparty is a competitor
- The NDA involves government classified information
- The business context suggests the NDA is for a potential M&A transaction
- The request involves unusual subject matter (AI training data, biometric data, etc.)

#### Subpoena / Legal Process Escalation Triggers
- **ALWAYS requires counsel review** (templates are starting points only)
- Privilege issues identified
- Third-party data involved
- Cross-border production issues
- Unreasonable timeline

**When an escalation trigger is detected:**
1. **Stop**: Do not generate a templated response
2. **Alert**: Inform the user that an escalation trigger has been detected
3. **Explain**: Describe which trigger was detected and why it matters
4. **Recommend**: Suggest the appropriate escalation path (senior counsel, outside counsel, specific team member)
5. **Offer**: Provide a draft for counsel review (clearly marked as "DRAFT - FOR COUNSEL REVIEW ONLY") rather than a final response

### Step 4: Gather Specific Details

Prompt the user for the details needed to customize the response:

**Data Subject Request:**
- Requester name and contact information
- Type of request (access, deletion, correction, portability, opt-out)
- What data is involved
- Applicable regulation (GDPR, CCPA, CPRA, other)
- Response deadline

**Discovery Hold:**
- Matter name and reference number
- Custodians (who needs to preserve)
- Scope of preservation (date range, data types, systems)
- Outside counsel contact
- Effective date

**Vendor Question:**
- Vendor name
- Reference agreement (if applicable)
- Specific question being addressed
- Relevant contract provisions

**NDA Request:**
- Requesting business team and contact
- Counterparty name
- Purpose of the NDA
- Mutual or unilateral
- Any special requirements

### Step 5: Generate Response

Populate the template with the gathered details. Ensure the response:
- Uses appropriate tone (professional, clear, not overly legalistic for business audiences)
- Includes all required legal elements for the response type
- References specific dates, deadlines, and obligations
- Provides clear next steps for the recipient
- Includes appropriate disclaimers or caveats

Present the draft response to the user for review before sending.

#### Customization Guidelines

**Required customization** — Every templated response MUST be customized with:
- Correct names, dates, and reference numbers
- Specific facts of the situation
- Applicable jurisdiction and regulation
- Correct response deadlines based on when the inquiry was received
- Appropriate signature block and contact information

**Tone adjustment** — Adjust tone based on:
- **Audience**: Internal vs. external, business vs. legal, individual vs. regulatory authority
- **Relationship**: New counterparty vs. existing partner vs. adversarial party
- **Sensitivity**: Routine inquiry vs. contentious matter vs. regulatory investigation
- **Urgency**: Standard timeline vs. expedited response needed

**Jurisdiction-specific adjustments:**
- Verify that cited regulations are correct for the requester's jurisdiction
- Adjust timelines to match applicable law
- Include jurisdiction-specific rights information
- Use jurisdiction-appropriate legal terminology

### Step 6: Template Creation (If No Template Exists)

If the user wants to create a new template, walk through the Template Creation Guide (see below) and present the finished template for review. Suggest the user save the approved template to their local settings for future use.

## Response Categories

### 1. Data Subject Requests (DSRs)

**Sub-categories**:
- Acknowledgment of receipt
- Identity verification request
- Fulfillment response (access, deletion, correction)
- Partial denial with explanation
- Full denial with explanation
- Extension notification

**Key template elements**:
- Reference to applicable regulation (GDPR, CCPA, etc.)
- Specific timeline for response
- Identity verification requirements
- Rights of the data subject (including right to complain to supervisory authority)
- Contact information for follow-up

**Example template structure**:
```
Subject: Your Data [Access/Deletion/Correction] Request - Reference {{request_id}}

Dear {{requester_name}},

We have received your request dated {{request_date}} to [access/delete/correct] your personal data under [applicable regulation].

[Acknowledgment / verification request / fulfillment details / denial basis]

We will respond substantively by {{response_deadline}}.

[Contact information]
[Rights information]
```

### 2. Discovery Holds (Litigation Holds)

**Sub-categories**:
- Initial hold notice to custodians
- Hold reminder / periodic reaffirmation
- Hold modification (scope change)
- Hold release

**Key template elements**:
- Matter name and reference number
- Clear preservation obligations
- Scope of preservation (date range, data types, systems, communication types)
- Prohibition on spoliation
- Contact for questions
- Acknowledgment requirement

**Example template structure**:
```
Subject: LEGAL HOLD NOTICE - {{matter_name}} - Action Required

PRIVILEGED AND CONFIDENTIAL
ATTORNEY-CLIENT COMMUNICATION

Dear {{custodian_name}},

You are receiving this notice because you may possess documents, communications, or data relevant to the matter referenced above.

PRESERVATION OBLIGATION:
Effective immediately, you must preserve all documents and electronically stored information (ESI) related to:
- Subject matter: {{hold_scope}}
- Date range: {{start_date}} to present
- Document types: {{document_types}}

DO NOT delete, destroy, modify, or discard any potentially relevant materials.

[Specific instructions for systems, email, chat, local files]

Please acknowledge receipt of this notice by {{acknowledgment_deadline}}.

Contact {{legal_contact}} with any questions.
```

### 3. Privacy Inquiries

**Sub-categories**:
- Cookie/tracking inquiry responses
- Privacy policy questions
- Data sharing practice inquiries
- Children's data inquiries
- Cross-border transfer questions

**Key template elements**:
- Reference to the organization's privacy notice
- Specific answers based on current practices
- Links to relevant privacy documentation
- Contact information for the privacy team

### 4. Vendor Legal Questions

**Sub-categories**:
- Contract status inquiry response
- Amendment request response
- Compliance certification requests
- Audit request responses
- Insurance certificate requests

**Key template elements**:
- Reference to the applicable agreement
- Specific response to the vendor's question
- Any required caveats or limitations
- Next steps and timeline

### 5. NDA Requests

**Sub-categories**:
- Sending the organization's standard form NDA
- Accepting a counterparty's NDA (with markup)
- Declining an NDA request with explanation
- NDA renewal or extension

**Key template elements**:
- Purpose of the NDA
- Standard terms summary
- Execution instructions
- Timeline expectations

### 6. Subpoena / Legal Process

**Sub-categories**:
- Acknowledgment of receipt
- Objection letter
- Request for extension
- Compliance cover letter

**Key template elements**:
- Case reference and jurisdiction
- Specific objections (if any)
- Preservation confirmation
- Timeline for compliance
- Privilege log reference (if applicable)

**Critical note**: Subpoena responses almost always require individualized counsel review. Templates serve as starting frameworks, not final responses.

### 7. Insurance Notifications

**Sub-categories**:
- Initial claim notification
- Supplemental information
- Reservation of rights response

**Key template elements**:
- Policy number and coverage period
- Description of the matter or incident
- Timeline of events
- Requested coverage confirmation

## Template Management Methodology

### Template Organization

Templates should be organized by category and maintained in the team's local settings. Each template should include:

1. **Category**: The type of inquiry the template addresses
2. **Template name**: A descriptive identifier
3. **Use case**: When this template is appropriate
4. **Escalation triggers**: When this template should NOT be used
5. **Required variables**: Information that must be customized for each use
6. **Template body**: The response text with variable placeholders
7. **Follow-up actions**: Standard steps after sending the response
8. **Last reviewed date**: When the template was last verified for accuracy

### Template Lifecycle

1. **Creation**: Draft template based on best practices and team input
2. **Review**: Legal team review and approval of template content
3. **Publication**: Add to template library with metadata
4. **Use**: Generate responses using the template
5. **Feedback**: Track when templates are modified during use to identify improvement opportunities
6. **Update**: Revise templates when laws, policies, or best practices change
7. **Retirement**: Archive templates that are no longer applicable

## Template Creation Guide

When helping users create new templates:

### 1. Define the Use Case
- What type of inquiry does this address?
- How frequently does this come up?
- Who is the typical audience?
- What is the typical urgency level?

### 2. Identify Required Elements
- What information must be included in every response?
- What regulatory requirements apply?
- What organizational policies govern this type of response?

### 3. Define Variables
- What changes with each use? (names, dates, specifics)
- What stays the same? (legal requirements, standard language)
- Use clear variable names: `{{requester_name}}`, `{{response_deadline}}`, `{{matter_reference}}`

### 4. Draft the Template
- Write in clear, professional language
- Avoid unnecessary legal jargon for business audiences
- Include all legally required elements
- Add placeholders for all variable content
- Include a subject line template if for email use

### 5. Define Escalation Triggers
- What situations should NOT use this template?
- What characteristics indicate the matter needs individualized attention?
- Be specific: vague triggers are not useful

### 6. Add Metadata
- Template name and category
- Version number and last reviewed date
- Author and approver
- Follow-up actions checklist

### Template Format

```markdown
## Template: {{template_name}}
**Category**: {{category}}
**Version**: {{version}} | **Last Reviewed**: {{date}}
**Approved By**: {{approver}}

### Use When
- [Condition 1]
- [Condition 2]

### Do NOT Use When (Escalation Triggers)
- [Trigger 1]
- [Trigger 2]

### Variables
| Variable | Description | Example |
|---|---|---|
| {{var1}} | [what it is] | [example value] |
| {{var2}} | [what it is] | [example value] |

### Subject Line
[Subject template with {{variables}}]

### Body
[Response body with {{variables}}]

### Follow-Up Actions
1. [Action 1]
2. [Action 2]

### Notes
[Any special instructions for users of this template]
```

## Output Format

```
## Generated Response: [Inquiry Type]

**To**: [recipient]
**Subject**: [subject line]

---

[Response body]

---

### Escalation Check
[Confirmation that no escalation triggers were detected, OR flagged triggers with recommendations]

### Follow-Up Actions
1. [Post-send actions]
2. [Calendar reminders to set]
3. [Tracking or logging requirements]
```

## Notes

- Always present the draft response for user review before suggesting it be sent
- If connected to email via MCP, offer to create a draft email with the response
- Track response deadlines and offer to set calendar reminders
- For regulated responses (DSRs, subpoenas), always note the applicable deadline and regulatory requirements
- Templates should be living documents; suggest updates when the user modifies a templated response, so the template can be improved over time
````

</details>
