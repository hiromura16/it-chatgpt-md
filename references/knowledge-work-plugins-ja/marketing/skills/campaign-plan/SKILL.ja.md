# キャンペーンを計画する

[総合目次](../../../README.md) ｜ [マーケティング](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/marketing/skills/campaign-plan/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`marketing/skills/campaign-plan/SKILL.md`

## 定義情報

- 登録名　`campaign-plan`
- 用途　目的、オーディエンス、メッセージング、チャネル戦略、コンテンツカレンダー、および成功指標で完全なキャンペーンの簡単な作成を行います。 毎週のコンテンツカレンダーを依存関係なく必要とする場合、またはマーケティング目標を構造化した実行計画に翻訳するとき、製品起動、リード・ジェネリック・プッシュ、または認知キャンペーンを計画する際に使用します。
- 引数の例　"<campaign objective or product>"


# キャンペーンプラン

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

目的、オーディエンス、メッセージング、チャネル戦略、コンテンツカレンダー、および成功指標で包括的なマーケティングキャンペーンを簡略化します。

## トリガー

ユーザが実行する `/campaign-plan` マーケティングキャンペーンの企画、設計、構築を依頼する

## 入力項目

利用者から次のものを収集します。提供されていない方は、事前にお問い合わせください。

1. **キャンペーンの目標** — 第一次目的(例えば、標識を駆動し、意識を高め、製品を起動し、リードを生成し、急に回復したユーザー)

2. **ターゲットオーディエンス** キャンペーンが目的とする者(デモグラフィ、役割、業界、痛みのポイント、購入段階)

3. **タイムライン** — キャンペーン期間および定日(ランチ・イベント日・季節限定)

4. **予算の範囲** — 予算や予算の入札(オプション; 提供されていない場合は、チャネルアグノーティックプランを生成し、予算配分が重要である場合)

5. **追加コンテキスト**(オプション):
   - プロモーションされる製品・サービス
   - 主差別化要因または価値の提案
   - キャンペーンのパフォーマンスや学習
   - ブランドガイドラインまたは制約
   - 地理的焦点

## キャンペーンの簡単な構造

キャンペーンの簡単な部分を以下のセクションで生成します。

### 1.キャンペーン概要
- キャンペーン名提案
- ワン・センテンスキャンペーン概要
- 特定の、測定可能な目標を持つ第一次目的
- 二次目的(該当する場合)

### 2. ターゲットオーディエンス
- 説明付きのプライマリオーディエンスセグメント
- 二次オーディエンスセグメント(該当する場合)
- 聴覚の痛みポイントとモチベーション
- 時間を費やす場所(チャンネル、コミュニティ、出版物)
- ステージアライメント(意識、検討、決定)の購入

### 3. 主メッセージ
- コアキャンペーンメッセージ(一文)
- 3-4 オーディエンスの痛み点に合わせたメッセージをサポート
- チャンネルによるメッセージのバリエーション(異なるトーンが必要な場合)
- 各メッセージをサポートする証拠ポイントまたは証拠

### 4. チャネル戦略
オーディエンスとゴールに基づいてチャネルを推薦します。各チャンネルには、以下が含まれます。
- このチャネルがオーディエンスと目的に合った理由
- コンテンツフォーマットの推奨事項
- 推定努力レベル(低・中・高)
- 予算配分提案(予算が提供された場合)

チャンネルを考慮:
- 所有:ブログ、メール、ウェブサイト、ソーシャルメディアプロファイル
- 獲得:PR、インフルエンサーのパートナーシップ、ゲスト投稿、コミュニティエンゲージメント
- 有料:広告、ソーシャル広告、表示、スポンサー付きコンテンツ、イベントを検索

### 5. コンテンツカレンダー
週単位(または日別キャンペーン)のコンテンツカレンダーを作成します。
- 毎週の制作内容
- 各ピースターゲットをチャネル化
- マイルストーンと期限
- 作品間の依存関係(例えば、「有料広告の起動前にページをライブする必要があります」など)

テーブルとしてフォーマット:

| 週刊 週刊 | コンテンツピース | チャンネル | Owner/Notes | 状態 |
|------|--------------|---------|-------------|--------|

### 6. 必要な内容部分
キャンペーンに必要なすべてのコンテンツアセットをリスト:
- 資産名と型(ブログ投稿、メール、ソーシャル投稿、広告クリエイティブ、ランディングページなど)
- 含まれているべきことの短い記述
- 優先度(必然的に対. うまくいく)
- 制作のタイムラインを提案

### 7. 成功のメートル
キャンペーンの目的に合わせたKPIを定義します。
- ターゲット番号を持つプライマリKPI
- 二次KPI(3-5)
- 各メトリックの追跡方法
- 年鑑の推薦報告

~~product 分析が接続されている場合は、利用可能な履歴性能基準を参照して、ターゲットを通知します。

### 8.予算配分(予算が提供される場合)
- チャネルまたは活動による故障
- 生産コスト対分布コスト
- 対応能力(通常10-15%)

### 9. リスクと緩和
- 2-3潜在的なリスク(タイムライン、オーディエンスの不一致、チャネルのアンダーパフォーマンス)
- 各々のミティグレーション戦略

### 10. 次のステップ
- キャンペーンをキックオフするアクションアイテムの即時化
- ステークホルダーの同意が必要
- 主要な決定ポイント

## 計画の参照

### キャンペーンフレームワーク: 目的、聴衆、メッセージ、チャネル、測定

キャンペーンは、この5つの部分フレームワークで構築する必要があります。

#### オブジェクト
何かを計画する前に、成功が見えるものを定義します。

- **意識の** : ブランドや製品可視性を高めます(リーチ、印象、音声共有による測定)
- **検討事例** : ドライブのエンゲージメントと教育(コンテンツのエンゲージメント、電子メールのサインアップ、ウェビナー出席による対策)
- **変換** : リードや販売(サインアップ、デモ、購入、パイプラインによる測定)
- **注意点** : 既存顧客を再エンゲージメント(中核削減、アップセル、NPSによる対策)
- **アドボカシー** : 顧客をプロモーターに変える(紹介、レビュー、UCCによる測定)

グッド目的は、SMART:特定、測定可能、達成可能、関連する、タイム・バウンドです。

例:「北米の中堅市場SaaS企業から200社のマーケティング有資格リードを6週間以内にキャンペーン開始」

#### 想定読者
メッセージングとチャネルの決定を導くために十分な特異性に達しようとしている人を定義します。

- **デモグラフィック** : 役職・上級・会社規模・業界
- **心理学** : 動機、痛みのポイント、目標、異議
- **行動** : コンテンツ、購入方法、以前に従事しているもの
- **購入ステージ** : 問題の気付くこと、解決策の研究、または購入の準備は?

キャンペーン計画の簡単なオーディエンスプロファイル(フルペルソナではありません)を作成します。
> [会社タイプ]で[特許ポイント]を抱き合わせ、[関連した結果]を探している[企業タイプ]で「[ロール]。通常は[チャンネル]を通して解決策を発見し、最も心配しています。

#### 新着情報
コアメッセージと聴衆に共鳴するポイントを支える技術。

- **コアメッセージ**: 聴衆が考える、感じ、または何をしたいかをキャプチャする1つの文
- **支援メッセージ** : 証拠、住所異議、または利点に関する精巧を提供する3-4ポイント
- **証拠ポイント** : それぞれのサポートメッセージのデータ、ケーススタディ、テスト、またはサードパーティの検証
- **差別化** : 代替品とは違うものをつくりあげる(何もしない)

メッセージ階層:
1. なぜ気にすべきか?(痛みのポイントや機会を考慮)
2. ソリューションとは?(あなたの提供を位置づける)
3. なぜあなたは?(代替品からの差別化)
4. どうすればよいですか?(行動を呼びます)

#### チャンネル
聴衆がどこにあるか、最も快適にしている場所ではなく、チャネルを選択します。 チャンネル選択ガイドを参照してください。

#### 測定値
キャンペーンの仕組みを定義します。以下のキャンペーンタイプで成功メトリックを参照してください。

### チャンネル選定ガイド

#### 所有チャネル

| チャンネル | 最もよいのための | 典型的なメトリック | 活動内容 |
|---------|----------|----------------|--------|
| Blog/Website | SEO、思考リーダーシップ、教育 | トラフィック、ページの時間、変換 | メディス |
| 電子メール | Nurture, retention, announcements | 開口率、CTR、変換 | 低い媒体 |
| 社会(組織) | 意識、コミュニティ、ブランド構築 | エンゲージメント、リーチ、フォロワー成長 | メディス |
| ウェビナー | 教育、リードゲン、製品デモ | Registrations, attendance, pipeline | グレード |
| Podcastの | リーダーシップ、ブランド認知を強調 | ダウンロード、加入者の成長 | グレード |

#### 獲得したチャネル

| チャンネル | 最もよいのための | 典型的なメトリック | 活動内容 |
|---------|----------|----------------|--------|
| PR/Media | Awareness, credibility, launches | 報道、音声共有、紹介トラフィック | グレード |
| ゲストコンテンツ | オーディエンス拡張、SEO、信頼性 | 紹介トラフィック、バックリンク | メディス |
| Influencer/Partner | オーディエンスの拡大、信頼 | リーチ、エンゲージメント、紹介変換 | 中高 |
| コミュニティ | Awareness, trust, feedback | メンション、エンゲージメント、紹介トラフィック | メディス |
| Reviews/Ratings | Credibility, SEO, consideration | レビューのボリューム、評価、変換リフト | 低い媒体 |

#### 有料チャンネル

| チャンネル | 最もよいのための | 典型的なメトリック | 活動内容 |
|---------|----------|----------------|--------|
| 広告を検索 (SEM) | 高インテントリードキャプチャ | CPC、CTR、変換率、CPA | メディス |
| ソーシャル広告 | 意識、リターゲティング、リードジェネレーション | CPM, CPC, CTR, CPA, ROAS | メディス |
| Display/Programmatic | 意識、リターゲティング | 印象、CPM、ビュースルー変換 | 低い媒体 |
| スポンサーコンテンツ | リーダーシップを考えた、リードジェネレーション | エンゲージメント、リード、リード当たりのコスト | メディス |
| Events/Sponsorships | 関係の建物, ブランド | 鉛、会議、影響されるパイプライン | グレード |

#### チャンネル選定基準
チャンネルを選択する場合、次のことを検討してください。
- ターゲットオーディエンスが時間を費やす場所は?
- ターゲティングしている購入段階は何ですか? (認知チャネル対変換チャネル)
- 予算は何ですか?(有料チャンネルは、支出を必要とします。所有/消去された時間が必要です)
- 既に存在するコンテンツアセットや、生成できるコンテンツアセットは?
- 過去にどのような仕事をしたの?(利用可能な場合、履歴データを参照)

### コンテンツカレンダー作成

#### カレンダープランニングプロセス
1. **マイルストーンで始める** : キャンペーンの開始、イベントの開催日、商品リリース、季節限定
2. **ワークバックワード** : いつ、生きるべきか?生産リードタイムとは?
3. **コンテンツのマッピングをファンネルステージに**: 意識、配慮、変換の徹底
4. **テーマ別バッチ** : 週刊や週刊テーマにグループ関連コンテンツの作品を制作
5. **バランスチャネル** : 複数のチャンネルにインデックスを上回らないため、タッチポイントでキャンペーンが表示されるようにします。
6. **柔軟性を築き上げる** : 再アクティブまたは不審なコンテンツのために開いているカレンダースロットの20%を離れる

#### コンテンツキャデンスガイドライン
- **スタッフブログ** : チームサイズと目標に応じて週1〜4投稿
- **メールマガジン** : 毎週、または週2回、ほとんどの聴衆に
- **ソーシャルメディア** : プラットフォームごとの週7〜7件の投稿(プラットフォームによる)
- **有料キャンペーン** : キャンペーンウィンドウ内での連続で、毎〜4週間ごとにリフレッシュ
- **ウェビナー** : 資源に応じて月・四半期

#### 生産のタイムラインのベンチマーク
- ブログ投稿:3-5営業日(研究、草案、レビュー、公開)
- 電子メールキャンペーン:2-3営業日(コピー、設計、テスト、送信)
- ソーシャルメディア投稿:1-2営業日(案、設計、スケジュール)
- リンク先ページ:5-7営業日(コピー、設計、開発、QA)
- ビデオコンテンツ:2-4週(スクリプト、制作、編集)
- Ebook/whitepaper:2-4週(オンライン、草案、設計、レビュー)

### 予算配分のアプローチ

#### 収益方法の割合
- 業界ベンチマーク:B2Bのマーケティングのための収益の5-15%は、通常10-15%で5-10%およびB2Cで
- スタートアップや成長ステージ企業は、マーケティングにおける収益の15〜25%を投資することが多い
- マーケティング予算内で、ブランド(長期)とパフォーマンス(短期)を横断する

#### チャネル配分フレームワーク
共通の開始フレームワーク(目標と履歴データに基づいて調整します):

| 分類 | 予算の割合 | 使用例 |
|----------|---------------------|----------|
| 有料取得 | 30-40% | 広告、ソーシャル広告、表示を検索 |
| コンテンツ制作 | 20-30% | Blog, video, design, ebooks |
| イベント・協賛 | 10-20% | Conferences, webinars, meetups |
| ツールと技術 | 10-15% | Analytics, automation, CRM |
| 試験・実験 | 5-10% | 新しいチャンネル, A / Bテスト, パイロット |

#### 予算最適化の原則
- 自信の取れたチャンネルで、60-70%の有料予算を割り当てる
- 新規チャネルまたは戦術をテストするための15-20%を予約
- パフォーマンスデータに基づいて毎月シフト予算(設定なし、忘れる)
- 制作費用のアカウント、メディアだけでは消費する
- 予期しない機会やオーバーランのための10-15%のコンテンシビリティを含める

### キャンペーンタイプで成功メトリック

#### 意識キャンペーン
| メトリック | どのような対策 |
|--------|-----------------|
| Reach/Impressions | キャンペーンを何人見ましたか |
| ブランド 言及の容積 | ブランド会話の増加 |
| 音声共有 | あなたの言及対. 競合他社 |
| 直接トラフィック | 未完成のサイトに来ている人 |
| 社会的なフォローアの成長 | オーディエンスビル |

#### リードジェネレーションキャンペーン
| メトリック | どのような対策 |
|--------|-----------------|
| トータルリード | 新規連絡先の件数 |
| マーケティングの有資格リード(MQL) | リード会議品質閾値 |
| リード当たりのコスト(CPL) | 消費の効率 |
| リードツーMQL変換レート | 生成されたリードの品質 |
| パイプラインの影響を受ける | 収益機会が誕生 |

#### 製品の発売キャンペーン
| メトリック | どのような対策 |
|--------|-----------------|
| サインアップまたはトライアル | 新製品の採用 |
| 活動率 | 重要な最初のアクションを完了したユーザー |
| メディア報道 | 獲得したメディアヒット |
| ソーシャルブズ | メンション、株式、エンゲージメントスピーク |
| 特徴の採用 | 特定の起動機能の使用 |

#### 保有・エンゲージメントキャンペーン
| メトリック | どのような対策 |
|--------|-----------------|
| 中央値変更 | 顧客保持の改善 |
| エンゲージメント率 | キャンペーンコンテンツとのインタラクション |
| NPS または CSAT の変更 | 満足度向上 |
| アップセル/クロスセルの収益 | 拡大収益 |
| 特徴の採用 | プロモーション機能の利用 |

#### イベント・セミナーキャンペーン
| メトリック | どのような対策 |
|--------|-----------------|
| 参加申し込み | 生成された利益 |
| 出席率 | 会員登録から変換 |
| イベント開催中のイベント | 質問、投票、チャット活動 |
| ポストエベント変換 | 参加者からのリードまたはパイプライン |
| コンテンツの再生範囲 | 録音から聴衆を下流 |

## 出力

明確な見出しとフォーマットで完全なキャンペーンの簡単な提示。 簡単な後、次の質問をしてください:

「こんな感じでいいの?」
- どのセクションにも深く飛び込むか?
- カレンダーから特定のコンテンツピースをドラフトしますか?
- メッセージングを通知するために競争分析を作成しますか?
- 予算やタイムラインのプランを調整しますか?

---

<details>
<summary>原文を開く</summary>

````text
---
name: campaign-plan
description: Generate a full campaign brief with objectives, audience, messaging, channel strategy, content calendar, and success metrics. Use when planning a product launch, lead-gen push, or awareness campaign, when you need a week-by-week content calendar with dependencies, or when translating a marketing goal into a structured, executable plan.
argument-hint: "<campaign objective or product>"
---

# Campaign Plan

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Generate a comprehensive marketing campaign brief with objectives, audience, messaging, channel strategy, content calendar, and success metrics.

## Trigger

User runs `/campaign-plan` or asks to plan, design, or build a marketing campaign.

## Inputs

Gather the following from the user. If not provided, ask before proceeding:

1. **Campaign goal** — the primary objective (e.g., drive signups, increase awareness, launch a product, generate leads, re-engage churned users)

2. **Target audience** — who the campaign is aimed at (demographics, roles, industries, pain points, buying stage)

3. **Timeline** — campaign duration and any fixed dates (launch date, event date, seasonal deadline)

4. **Budget range** — approximate budget or budget tier (optional; if not provided, generate a channel-agnostic plan and note where budget allocation would matter)

5. **Additional context** (optional):
   - Product or service being promoted
   - Key differentiators or value propositions
   - Previous campaign performance or learnings
   - Brand guidelines or constraints
   - Geographic focus

## Campaign Brief Structure

Generate a campaign brief with the following sections:

### 1. Campaign Overview
- Campaign name suggestion
- One-sentence campaign summary
- Primary objective with a specific, measurable goal
- Secondary objectives (if applicable)

### 2. Target Audience
- Primary audience segment with description
- Secondary audience segment (if applicable)
- Audience pain points and motivations
- Where they spend time (channels, communities, publications)
- Buying stage alignment (awareness, consideration, decision)

### 3. Key Messages
- Core campaign message (one sentence)
- 3-4 supporting messages tailored to audience pain points
- Message variations by channel (if different tones are needed)
- Proof points or evidence to support each message

### 4. Channel Strategy
Recommend channels based on audience and goal. For each channel, include:
- Why this channel fits the audience and objective
- Content format recommendations
- Estimated effort level (low, medium, high)
- Budget allocation suggestion (if budget was provided)

Consider channels from:
- Owned: blog, email, website, social media profiles
- Earned: PR, influencer partnerships, guest posts, community engagement
- Paid: search ads, social ads, display, sponsored content, events

### 5. Content Calendar
Create a week-by-week (or day-by-day for short campaigns) content calendar:
- What content to produce each week
- Which channel each piece targets
- Key milestones and deadlines
- Dependencies between pieces (e.g., "landing page must be live before paid ads launch")

Format as a table:

| Week | Content Piece | Channel | Owner/Notes | Status |
|------|--------------|---------|-------------|--------|

### 6. Content Pieces Needed
List every content asset required for the campaign:
- Asset name and type (blog post, email, social post, ad creative, landing page, etc.)
- Brief description of what it should contain
- Priority (must-have vs. nice-to-have)
- Suggested timeline for creation

### 7. Success Metrics
Define KPIs aligned to the campaign objective:
- Primary KPI with target number
- Secondary KPIs (3-5)
- How each metric will be tracked
- Reporting cadence recommendation

If ~~product analytics is connected, reference any available historical performance benchmarks to inform targets.

### 8. Budget Allocation (if budget provided)
- Breakdown by channel or activity
- Production costs vs. distribution costs
- Contingency recommendation (typically 10-15%)

### 9. Risks and Mitigations
- 2-3 potential risks (timeline, audience mismatch, channel underperformance)
- Mitigation strategy for each

### 10. Next Steps
- Immediate action items to kick off the campaign
- Stakeholder approvals needed
- Key decision points

## Planning Reference

### Campaign Framework: Objective, Audience, Message, Channel, Measure

Every campaign should be built on this five-part framework:

#### Objective
Define what success looks like before planning anything else.

- **Awareness**: increase brand or product visibility (measured by reach, impressions, share of voice)
- **Consideration**: drive engagement and education (measured by content engagement, email signups, webinar attendance)
- **Conversion**: generate leads or sales (measured by signups, demos, purchases, pipeline)
- **Retention**: re-engage existing customers (measured by churn reduction, upsell, NPS)
- **Advocacy**: turn customers into promoters (measured by referrals, reviews, UGC)

Good objectives are SMART: Specific, Measurable, Achievable, Relevant, Time-bound.

Example: "Generate 200 marketing qualified leads from mid-market SaaS companies in North America within 6 weeks of campaign launch."

#### Audience
Define who you are trying to reach with enough specificity to guide messaging and channel decisions.

- **Demographics**: role/title, seniority, company size, industry
- **Psychographics**: motivations, pain points, goals, objections
- **Behavioral**: where they consume content, how they buy, what they have engaged with before
- **Buying stage**: are they unaware of the problem, researching solutions, or ready to buy?

Create a brief audience profile (not a full persona) for campaign planning:
> "[Role] at [company type] who is struggling with [pain point] and looking for [desired outcome]. They typically discover solutions through [channels] and care most about [priorities]."

#### Message
Craft the core message and supporting points that will resonate with the audience.

- **Core message**: one sentence that captures what you want the audience to think, feel, or do
- **Supporting messages**: 3-4 points that provide evidence, address objections, or elaborate on benefits
- **Proof points**: data, case studies, testimonials, or third-party validation for each supporting message
- **Differentiation**: what makes your offering different from alternatives (including doing nothing)

Message hierarchy:
1. Why should I care? (addresses the pain point or opportunity)
2. What is the solution? (positions your offering)
3. Why you? (differentiates from alternatives)
4. What should I do? (call to action)

#### Channel
Select channels based on where your audience is, not where you are most comfortable. See the Channel Selection Guide below.

#### Measure
Define how you will know the campaign worked. See Success Metrics by Campaign Type below.

### Channel Selection Guide

#### Owned Channels

| Channel | Best For | Typical Metrics | Effort |
|---------|----------|----------------|--------|
| Blog/Website | SEO, thought leadership, education | Traffic, time on page, conversions | Medium |
| Email | Nurture, retention, announcements | Open rate, CTR, conversions | Low-Medium |
| Social (organic) | Awareness, community, brand building | Engagement, reach, follower growth | Medium |
| Webinars | Education, lead gen, product demos | Registrations, attendance, pipeline | High |
| Podcast | Thought leadership, brand awareness | Downloads, subscriber growth | High |

#### Earned Channels

| Channel | Best For | Typical Metrics | Effort |
|---------|----------|----------------|--------|
| PR/Media | Awareness, credibility, launches | Coverage, share of voice, referral traffic | High |
| Guest content | Audience expansion, SEO, credibility | Referral traffic, backlinks | Medium |
| Influencer/Partner | Audience expansion, trust | Reach, engagement, referral conversions | Medium-High |
| Community | Awareness, trust, feedback | Mentions, engagement, referral traffic | Medium |
| Reviews/Ratings | Credibility, SEO, consideration | Review volume, rating, conversion lift | Low-Medium |

#### Paid Channels

| Channel | Best For | Typical Metrics | Effort |
|---------|----------|----------------|--------|
| Search ads (SEM) | High-intent lead capture | CPC, CTR, conversion rate, CPA | Medium |
| Social ads | Awareness, retargeting, lead gen | CPM, CPC, CTR, CPA, ROAS | Medium |
| Display/Programmatic | Awareness, retargeting | Impressions, CPM, view-through conversions | Low-Medium |
| Sponsored content | Thought leadership, lead gen | Engagement, leads, cost per lead | Medium |
| Events/Sponsorships | Relationship building, brand | Leads, meetings, pipeline influenced | High |

#### Channel Selection Criteria
When choosing channels, consider:
- Where does your target audience spend time?
- What is the buying stage you are targeting? (awareness channels vs. conversion channels)
- What is your budget? (paid channels require spend; owned/earned require time)
- What content assets do you already have or can you produce?
- What has worked in the past? (reference historical data if available)

### Content Calendar Creation

#### Calendar Planning Process
1. **Start with milestones**: campaign launch, event dates, product releases, seasonal moments
2. **Work backward**: what needs to be live and when? What is the production lead time?
3. **Map content to funnel stages**: ensure coverage across awareness, consideration, and conversion
4. **Batch by theme**: group related content pieces into weekly or bi-weekly themes
5. **Balance channels**: do not over-index on one channel; ensure the audience sees the campaign across touchpoints
6. **Build in flexibility**: leave 20% of calendar slots open for reactive or opportunistic content

#### Content Cadence Guidelines
- **Blog**: 1-4 posts per week depending on team size and goals
- **Email newsletter**: weekly or bi-weekly for most audiences
- **Social media**: 3-7 posts per week per platform (varies by platform)
- **Paid campaigns**: continuous during campaign window with creative refreshes every 2-4 weeks
- **Webinars**: monthly or quarterly depending on resources

#### Production Timeline Benchmarks
- Blog post: 3-5 business days (research, draft, review, publish)
- Email campaign: 2-3 business days (copy, design, test, send)
- Social media posts: 1-2 business days (draft, design, schedule)
- Landing page: 5-7 business days (copy, design, development, QA)
- Video content: 2-4 weeks (script, production, editing)
- Ebook/whitepaper: 2-4 weeks (outline, draft, design, review)

### Budget Allocation Approaches

#### Percentage of Revenue Method
- Industry benchmark: 5-15% of revenue for marketing, with B2B typically at 5-10% and B2C at 10-15%
- Startups and growth-stage companies often invest 15-25% of revenue in marketing
- Within the marketing budget, allocate across brand (long-term) and performance (short-term)

#### Channel Allocation Framework
A common starting framework (adjust based on goals and historical data):

| Category | Percentage of Budget | Examples |
|----------|---------------------|----------|
| Paid acquisition | 30-40% | Search ads, social ads, display |
| Content production | 20-30% | Blog, video, design, ebooks |
| Events and sponsorships | 10-20% | Conferences, webinars, meetups |
| Tools and technology | 10-15% | Analytics, automation, CRM |
| Testing and experimentation | 5-10% | New channels, A/B tests, pilots |

#### Budget Optimization Principles
- Start with your highest-confidence channel and allocate 60-70% of paid budget there
- Reserve 15-20% for testing new channels or tactics
- Shift budget monthly based on performance data (do not set and forget)
- Account for production costs, not just media spend
- Include a 10-15% contingency for unexpected opportunities or overruns

### Success Metrics by Campaign Type

#### Awareness Campaign
| Metric | What It Measures |
|--------|-----------------|
| Reach/Impressions | How many people saw the campaign |
| Brand mention volume | Increase in brand conversations |
| Share of voice | Your mentions vs. competitors |
| Direct traffic | People coming to your site unprompted |
| Social follower growth | Audience building |

#### Lead Generation Campaign
| Metric | What It Measures |
|--------|-----------------|
| Total leads | Volume of new contacts |
| Marketing qualified leads (MQLs) | Leads meeting quality threshold |
| Cost per lead (CPL) | Efficiency of spend |
| Lead-to-MQL conversion rate | Quality of leads generated |
| Pipeline influenced | Revenue opportunity created |

#### Product Launch Campaign
| Metric | What It Measures |
|--------|-----------------|
| Signups or trials | Adoption of new product |
| Activation rate | Users who complete key first action |
| Media coverage | Earned media hits |
| Social buzz | Mentions, shares, engagement spike |
| Feature adoption | Usage of specific launched features |

#### Retention/Engagement Campaign
| Metric | What It Measures |
|--------|-----------------|
| Churn rate change | Customer retention improvement |
| Engagement rate | Interactions with campaign content |
| NPS or CSAT change | Satisfaction improvement |
| Upsell/cross-sell revenue | Expansion revenue |
| Feature adoption | Usage of promoted features |

#### Event/Webinar Campaign
| Metric | What It Measures |
|--------|-----------------|
| Registrations | Interest generated |
| Attendance rate | Conversion from registration |
| Engagement during event | Questions, polls, chat activity |
| Post-event conversions | Leads or pipeline from attendees |
| Content repurposing reach | Downstream audience from recordings |

## Output

Present the full campaign brief with clear headings and formatting. After the brief, ask:

"Would you like me to:
- Dive deeper into any section?
- Draft specific content pieces from the calendar?
- Create a competitive analysis to inform the messaging?
- Adjust the plan for a different budget or timeline?"
````

</details>
