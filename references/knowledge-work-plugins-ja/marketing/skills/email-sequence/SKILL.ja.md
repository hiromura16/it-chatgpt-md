# 段階的に送るメールを設計する

[総合目次](../../../README.md) ｜ [マーケティング](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/marketing/skills/email-sequence/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`marketing/skills/email-sequence/SKILL.md`

## 定義情報

- 登録名　`email-sequence`
- 用途　完全なコピー、タイミング、分岐ロジック、終了条件、およびパフォーマンスベンチマークを備えたマルチメールシーケンスの設計と作成。 オンボーディング、リードnurture、再エンゲージメント、ウィンバック、または製品起動フローの構築時に、A/Bテスト提案で完全なドリップキャンペーンが必要な場合、またはフロー図でシーケンスエンドツーエンドをマッピングするときに使用します。
- 引数の例　「[シーケンスタイプ]」


# メールシーケンス

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

ライフサイクルやキャンペーンユースケースのコピー、タイミング、ブランチングロジック、パフォーマンスベンチマークをフルコピーして、完全なメールシーケンスの設計と作成。

## トリガー

ユーザが実行する `/email-sequence` または、電子メール シーケンス、ドリップキャンペーン、ニュルチャーフロー、またはオンボーディングシリーズを作成、設計、ビルド、または作成するように依頼します。

## 入力項目

利用者から次のものを収集します。提供されていない方は、事前にお問い合わせください。

1. **シーケンスタイプ** — の 1 つ:
   - オンボーディング
   - リードnurture
   - 再雇用
   - 製品発売
   - イベントフォローアップ
   - Upgrade/upsell
   - ウィンバック
   - 教育のドリップ

2. **ゴール** — どのようなシーケンスが達成すべきか(例えば、新しいユーザーをアクティブにし、顧客へのリードを変換し、チューンを減らし、イベントの出席をドライブし、より高い層に追いつく)

3. **想定読者** — このシーケンス、ステージ、および関連するセグメンテーションの詳細(ルール、業界、行動トリガー、ライフサイクルステージ)を受け取る人

4. **電子メールの数**(オプション) — 指定しない場合は、以下のシーケンスタイプテンプレートセクションのテンプレートを使用してシーケンスタイプに基づいてカウントをお勧めします。

5. **タイミング/年数の設定**(オプション) — 電子メール間での間隔を優先する (例えば、「3日ごとに」、週刊「攻撃的最初の週は、先週は消える」など)

6. **ブランドボイス** — ローカル設定で設定されている場合は、自動的に適用し、ユーザーに通知します。設定されていない場合は、「私はブランドボイスガイドラインに従うべきですか? そうでない場合は、明確で会話的なプロフェッショナルなトーンを使用します」と尋ねます。

7. **追加コンテキスト**(オプション):
   - 特定のオファー、割引、またはインセンティブを含める
   - CTA やリンク先ページへのリンク
   - コンテンツアセットが利用可能(ブログ投稿、ケーススタディ、ビデオ、ガイド)
   - 強調する製品の機能
   - 参照するコンピターの差別化者

## プロセス

### 1. シーケンス戦略

電子メールをドラフトする前に、全体的なシーケンスアーキテクチャを定義します。

- **ナレーションアーク** — このシーケンスがすべてのメールを通したのはどのような話ですか? 最初の電子メールから最後まで、感情的および論理的な進行は何ですか?
- **旅のマッピング** — 購入者またはユーザーの旅の段階に各メールをマップします(注意、検討、決定、活性化、拡張)
- **エスカレーションロジック** — 前のメールビルドの強度、緊急性、または値がどうなるか?
- **成功の定義** — 順序がそのジョブを行なったと、受信者が終了すべき特定のアクションシグナルは?

### 2. 個々の電子メールの設計

順序の各電子メールのために、農産物:

#### 演題ライン
- メールで2〜3つのオプションを提供
- 給与アプローチ:好奇心、利益主導、緊急性、パーソナライズ、質問ベースの
- 可能であれば50文字以下で保存してください。モバイルでのプレビュー動作に注意

#### プレビューテキスト
- 対象線を補完する40-90文字(繰り返さない)
- コンテキストや不利な状態を追加して、オープンの可能性を増加させる

#### メールの目的
- このメールがなぜ存在しているのか、そしてその受信者を向くかう1つの文

#### ボディコピー
- 完全な草案は使用する準備が整いました
- 明確な階層:ホック、ボディ、CTA
- ショート段落(最大2〜3文)
- 太いキーフレーズでスキャン可能なフォーマット
- 関連する個人化トークン(例、名前、会社名、製品使用)

#### プライマリCTA
- テキストと宛先をボタンで押下
- 電子メールごとの1つの第一次CTA(シーケンスステージのために適切ならば2番目のCTA)

#### タイミング
- トリガーイベントの翌日以降、または前のメールの後に
- 婚約に基づくタイミングを調整する(例えば、「開いているがクリックしなかったらすぐに終了」など)

#### セグメント/条件のメモ
- 誰がこのメールを受信するのか、それをスキップする人
- 任意の行動的または属性ベースの条件(例えば、「セットアップを完了していないユーザーにのみ送信」)

### 3. シーケンスロジック

順序のフロー制御を定義します。

- **ブランチング条件** — エンゲージメントに基づく代替パス。例えば:
  - 「メール2を開くとCTAをクリックしなかった場合は、メール3ではなくメール2b(softer re-ask)をメールで送信してください」
  - 「CTAをクリックしたら、メール1でメール2を飛ばし、3にメールを直接送信」
- **出口の条件** — 受信者が変換(目的のアクションを補完する)したとき、シーケンスから削除します。このシーケンスに対して「コンバージョン」の意味を定義します。
- **再入国規則** — 誰かがシーケンスを再入力できますか? どのような条件下で? (例えば、90日後にユーザーを抱えると、ウィンバックシーケンスを再エンターします)
- **抑制ルール** 受取人が別のアクティブな順番に既にある場合は、マーケティングから退会したり、最後の48時間でサポートを連絡したりしていない

### 4. 性能のベンチマーク

想定されるベンチマークをシーケンスタイプに基づいて提供することで、ユーザーはターゲットを設定できます。

| メトリック | オンボーディング | リード・ナウチャー | 再雇用 | ウィンバック |
|--------|-----------|--------------|---------------|----------|
| 営業料金 | 50-70% | 20-30% | 15-25% | 15-20% |
| クリックスルー率 | 10-20% | 3-7% | 2-5% | 2-4% |
| 転換率 | 15-30% | 2-5% | 3-8% | 1-3% |
| 退会率 | &lt;0.5% | &lt;0.5% | 1-2% | 1-3% |

ユーザーがそのコンテキストを提供したならば、業界やオーディエンスに基づいてベンチマークを調整します。

## シーケンス型テンプレート

フレームワークの開始としてこれらを使用します。ユーザーの目標とオーディエンスに基づいて長さとコンテンツを調整します。

**オンボーディング(5-7メール14-21日以上):**
歓迎と設定の期待 -- 価値を実証するためにクイック勝利 - コア機能深層ダイビング - 高度な機能または統合 - 社会的証拠とコミュニティ - チェックインとフィードバック要求 -- アップグレードプロンプトまたは次の手順

**リードNurture(3-4週を超える4-6メール):**
価値ファーストの教育内容 -- 痛み点識別 -- 証拠と位置付けるソリューション -- 社会的証拠と結果 -- ソフトCTA (trial、デモ、リソース) -- 直接CTA (buy、本、サインアップ)

**再エンゲージメント(10〜14日を超える3〜4メール):**
"我々はあなたを逃します" 返すための説得力のある理由で- 値リマインダーは、彼らが欠けているものを強調表示 - 集中的または排他的なオファー -- 明確な期限を持つ最後のチャンス

**ウィンバック(30日を超える3-5メール):**
何かが間違っていたことを尋ねるフレンドリーチェックイン - 彼らが残ったので、新しいもの - 特別なオファーやインセンティブ - フィードバックリクエスト(彼らが戻って来ていない場合でも) - ドアの開いたと最後の別

**製品の起動(4-6週を超えるメール):**
ティーザーまたは事前通知 -- 完全な詳細で発表を開始 - 特徴のスポットライトやユースケース - 社会的証拠と早期の結果 - 期間限定オファーまたはボーナス - 最後のチャンスまたはリマインダー

**イベントフォローアップ(7〜10日を超える3〜4メール)**
重要なテイクアウトや録音をありがとう -- イベントからリソースのラウンドアップ - 関連オファーまたは次のステップ - フィードバック調査

**アップグレード/アップセル(2-3週間以上3-5メール):**
使用法のマイルストーンか成功の祝祭 -- 彼らが当たる特徴のギャップか限界 -- 証拠が付いている改善の利点 -- 限られた時間のインセンティブ -- 計画の直接比較

**教育ドリップ(4-6週間以上5-8メール):**
導入と学習内容 -- レッスン1:基礎コンセプト- レッスン2:中級概念- レッスン3:上級概念- 実践的な応用や演習-リソースのラウンドアップ-卒業と次のステップ

## ツールの統合

### ~~email マーケティングが接続されている場合(例えば、クラビヨ、Mailchimp、customer.io)
- プラットフォーム内のフローまたは自動化としてシーケンスを設定する方法を参照
- プラットフォーム固有の機能(例えば、スマート送信時間、条件付き分割、A/Bテスト)
- ブランチングロジックをプラットフォームのビジュアルフロービルダーコンセプトにマップ

### ~~marketing 自動化または ~~CRM が接続されている場合 (例: HubSpot, Marketo)
- 参照のリードスコーリングデータは、セグメンテーションと終了条件を通知します
- ライフサイクルステージデータをセグメントごとにメッセージングを調整する
- CRM プロパティやリストメンバーシップに基づいて、登録トリガーを設定する方法に注意

### ツールが接続されていない場合
- コピーペーストリーのフォーマットですべてのメールコンテンツを配信
- セットアップチェックリストを含めると、ユーザーは任意のメールプラットフォームでフォローできます。
  1. 自動化またはフローを作成する
  2. 入学トリガーを設定する
  3. 指定した遅延で各メールを追加
  4. 分岐条件と出入口条件の設定
  5. 推奨メトリックの追跡設定

## 出力

次のセクションで完全なシーケンスを提示します。

### シーケンス 概要のテーブル

| # | 演題ライン | 目的 | タイミング | プライマリCTA | 条件: |
|---|-------------|---------|--------|-------------|-----------|

### 完全な電子メールのDrafts
対象となる行のオプション、プレビューテキスト、目的、ボディコピー、CTA、タイミング、セグメントノートの各メール。

### シーケンスフロー図
テキストベースの図は、メールフロー、分岐経路、出口点を示します。以下のような明確な形式を使用してください。

``````text
[トリガー] --> "Eメール1" (日 0)
                |
          開封? --はい--> メール2 (日 3)
                |              |
                クリックされていないCTA? --Yes--> [EXIT:変換]
                |              |
                v なし
          郵便番号 1b(日)
                |              v
                +--------> 電子メール3 (7日目)
                               |
                               v
                          電子メール4(日10)
                               |
                          [EXIT:シーケンス完了]
``````

### ブランチロジックノート
参照リスト内のすべての条件、終了、および抑制の概要。

### A/Bテスト提案
- 2-3 推奨A/Bテスト(行、CTAテキストを抽出し、時間、電子メールの長さを送信)
- 試験方法、分割方法、および勝者の測定方法

### メトリックからトラック
- 順序のための第一次変換メトリック
- 電子メールのメトリック: 開いている速度、CTR、退会率
- シーケンスレベルのメトリック:全体的な変換率、変換までの時間、ドロップオフポイント
- 推奨レビューの年(例えば、「最初の月、その後の月間、週単位でパフォーマンスを見直します」)

## シーケンスの後

質問: 「私は私に好きなもの:
- 特定の電子メールのコピーまたはトーンを改訂しますか?
- 特定のシナリオに分岐パスを追加しますか?
- 異なるオーディエンスセグメントのこのシーケンスのバリエーションを作成しますか?
- 被写体行のA/Bテストのバリアントをドラフトする?
- 仲間のシーケンスを構築(例えば、このリードニュールチャが変換した後のポストプルチャゼフォローアップ)?

---

<details>
<summary>原文を開く</summary>

````text
---
name: email-sequence
description: Design and draft multi-email sequences with full copy, timing, branching logic, exit conditions, and performance benchmarks. Use when building onboarding, lead nurture, re-engagement, win-back, or product launch flows, when you need a complete drip campaign with A/B test suggestions, or when mapping a sequence end-to-end with a flow diagram.
argument-hint: "[sequence type]"
---

# Email Sequence

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Design and draft complete email sequences with full copy, timing, branching logic, and performance benchmarks for any lifecycle or campaign use case.

## Trigger

User runs `/email-sequence` or asks to create, design, build, or draft an email sequence, drip campaign, nurture flow, or onboarding series.

## Inputs

Gather the following from the user. If not provided, ask before proceeding:

1. **Sequence type** — one of:
   - Onboarding
   - Lead nurture
   - Re-engagement
   - Product launch
   - Event follow-up
   - Upgrade/upsell
   - Win-back
   - Educational drip

2. **Goal** — what the sequence should achieve (e.g., activate new users, convert leads to customers, reduce churn, drive event attendance, upsell to a higher tier)

3. **Audience** — who receives this sequence, what stage they are at, and any relevant segmentation details (role, industry, behavior triggers, lifecycle stage)

4. **Number of emails** (optional) — if not specified, recommend a count based on the sequence type using the templates in the Sequence Type Templates section below

5. **Timing/cadence preferences** (optional) — desired spacing between emails (e.g., "every 3 days", "weekly", "aggressive first week then taper off")

6. **Brand voice** — if configured in local settings, apply automatically and inform the user. If not configured, ask: "Do you have brand voice guidelines I should follow? If not, I'll use a clear, conversational professional tone."

7. **Additional context** (optional):
   - Specific offers, discounts, or incentives to include
   - CTAs or landing pages to link to
   - Content assets available (blog posts, case studies, videos, guides)
   - Product features to highlight
   - Competitor differentiators to reference

## Process

### 1. Sequence Strategy

Before drafting any emails, define the overall sequence architecture:

- **Narrative arc** — what story does this sequence tell across all emails? What is the emotional and logical progression from first email to last?
- **Journey mapping** — map each email to a stage of the buyer or user journey (awareness, consideration, decision, activation, expansion)
- **Escalation logic** — how does the intensity, urgency, or value of each email build on the previous one?
- **Success definition** — what specific action signals that the sequence has done its job and the recipient should exit?

### 2. Individual Email Design

For each email in the sequence, produce:

#### Subject Line
- Provide 2-3 options per email
- Vary approaches: curiosity, benefit-driven, urgency, personalization, question-based
- Keep under 50 characters where possible; note preview behavior on mobile

#### Preview Text
- 40-90 characters that complement (not repeat) the subject line
- Should add context or intrigue that increases open likelihood

#### Email Purpose
- One sentence explaining why this email exists and what it moves the recipient toward

#### Body Copy
- Full draft ready to use
- Clear hierarchy: hook, body, CTA
- Short paragraphs (2-3 sentences max)
- Scannable formatting with bold key phrases where appropriate
- Personalization tokens where relevant (e.g., first name, company name, product used)

#### Primary CTA
- Button text and destination
- One primary CTA per email (secondary CTA only if appropriate for the sequence stage)

#### Timing
- Days after the trigger event or after the previous email
- Note if timing should adjust based on engagement (e.g., "send sooner if they opened but did not click")

#### Segment/Condition Notes
- Who receives this email vs. who skips it
- Any behavioral or attribute-based conditions (e.g., "only send to users who have not completed setup")

### 3. Sequence Logic

Define the flow control for the sequence:

- **Branching conditions** — alternate paths based on engagement. For example:
  - "If opened email 2 but did not click CTA, send email 2b (softer re-ask) instead of email 3"
  - "If clicked CTA in email 1, skip email 2 and go directly to email 3"
- **Exit conditions** — when a recipient converts (completes the desired action), remove them from the sequence. Define what "conversion" means for this sequence.
- **Re-entry rules** — can someone re-enter the sequence? Under what conditions? (e.g., "if a user churns again 90 days later, re-enter the win-back sequence")
- **Suppression rules** — do not send if the recipient is already in another active sequence, has unsubscribed from marketing, or has contacted support in the last 48 hours

### 4. Performance Benchmarks

Provide expected benchmarks based on the sequence type so the user can set targets:

| Metric | Onboarding | Lead Nurture | Re-engagement | Win-back |
|--------|-----------|--------------|---------------|----------|
| Open rate | 50-70% | 20-30% | 15-25% | 15-20% |
| Click-through rate | 10-20% | 3-7% | 2-5% | 2-4% |
| Conversion rate | 15-30% | 2-5% | 3-8% | 1-3% |
| Unsubscribe rate | <0.5% | <0.5% | 1-2% | 1-3% |

Adjust benchmarks based on industry and audience if the user has provided that context.

## Sequence Type Templates

Use these as starting frameworks. Adapt length and content based on the user's goal and audience.

**Onboarding (5-7 emails over 14-21 days):**
Welcome and set expectations -- Quick win to demonstrate value -- Core feature deep dive -- Advanced feature or integration -- Social proof and community -- Check-in and feedback request -- Upgrade prompt or next steps

**Lead Nurture (4-6 emails over 3-4 weeks):**
Value-first educational content -- Pain point identification -- Solution positioning with proof -- Social proof and results -- Soft CTA (trial, demo, resource) -- Direct CTA (buy, book, sign up)

**Re-engagement (3-4 emails over 10-14 days):**
"We miss you" with a compelling reason to return -- Value reminder highlighting what they are missing -- Incentive or exclusive offer -- Last chance with clear deadline

**Win-back (3-5 emails over 30 days):**
Friendly check-in asking what went wrong -- What is new since they left -- Special offer or incentive to return -- Feedback request (even if they do not come back) -- Final goodbye with door open

**Product Launch (4-6 emails over 2-3 weeks):**
Teaser or pre-announcement -- Launch announcement with full details -- Feature spotlight or use case -- Social proof and early results -- Limited-time offer or bonus -- Last chance or reminder

**Event Follow-up (3-4 emails over 7-10 days):**
Thank you with key takeaways or recordings -- Resource roundup from the event -- Related offer or next step -- Feedback survey

**Upgrade/Upsell (3-5 emails over 2-3 weeks):**
Usage milestone or success celebration -- Feature gap or limitation they are hitting -- Upgrade benefits with proof -- Limited-time incentive -- Direct comparison of plans

**Educational Drip (5-8 emails over 4-6 weeks):**
Introduction and what they will learn -- Lesson 1: foundational concept -- Lesson 2: intermediate concept -- Lesson 3: advanced concept -- Practical application or exercise -- Resource roundup -- Graduation and next steps

## Tool Integration

### If ~~email marketing is connected (e.g., Klaviyo, Mailchimp, Customer.io)
- Reference how to set up the sequence as a flow or automation in the platform
- Note any platform-specific features to use (e.g., smart send time, conditional splits, A/B testing)
- Map the branching logic to the platform's visual flow builder concepts

### If ~~marketing automation or ~~CRM is connected (e.g., HubSpot, Marketo)
- Reference lead scoring data to inform segmentation and exit conditions
- Use lifecycle stage data to tailor messaging per segment
- Note how to set enrollment triggers based on CRM properties or list membership

### If no tools are connected
- Deliver all email content in copy-paste-ready format
- Include a setup checklist the user can follow in any email platform:
  1. Create the automation or flow
  2. Set the enrollment trigger
  3. Add each email with the specified delays
  4. Configure branching and exit conditions
  5. Set up tracking for the recommended metrics

## Output

Present the complete sequence with the following sections:

### Sequence Overview Table

| # | Subject Line | Purpose | Timing | Primary CTA | Condition |
|---|-------------|---------|--------|-------------|-----------|

### Full Email Drafts
Each email with subject line options, preview text, purpose, body copy, CTA, timing, and segment notes.

### Sequence Flow Diagram
A text-based diagram showing the email flow, branching paths, and exit points. Use a clear format such as:

```
[Trigger] --> Email 1 (Day 0)
                |
          Opened? --Yes--> Email 2 (Day 3)
                |              |
                No        Clicked CTA? --Yes--> [EXIT: Converted]
                |              |
                v              No
          Email 1b (Day 2)     |
                |              v
                +--------> Email 3 (Day 7)
                               |
                               v
                          Email 4 (Day 10)
                               |
                          [EXIT: Sequence complete]
```

### Branching Logic Notes
Summary of all conditions, exits, and suppressions in a reference list.

### A/B Test Suggestions
- 2-3 recommended A/B tests (subject lines, CTA text, send time, email length)
- What to test, how to split, and how to measure the winner

### Metrics to Track
- Primary conversion metric for the sequence
- Per-email metrics: open rate, CTR, unsubscribe rate
- Sequence-level metrics: overall conversion rate, time to conversion, drop-off points
- Recommended review cadence (e.g., "Review performance weekly for the first month, then monthly")

## After the Sequence

Ask: "Would you like me to:
- Revise the copy or tone for any specific email?
- Add a branching path for a specific scenario?
- Create a variation of this sequence for a different audience segment?
- Draft the A/B test variants for the subject lines?
- Build a companion sequence (e.g., a post-purchase follow-up after this lead nurture converts)?"
````

</details>
