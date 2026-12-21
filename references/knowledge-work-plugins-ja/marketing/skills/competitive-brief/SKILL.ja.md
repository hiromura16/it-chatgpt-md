# 競合の動きをまとめる

[総合目次](../../../README.md) ｜ [マーケティング](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/marketing/skills/competitive-brief/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`marketing/skills/competitive-brief/SKILL.md`

## 定義情報

- 登録名　`competitive-brief`
- 用途　競合他社を調査し、コンテンツギャップ、機会、脅威との位置決めとメッセージング比較を生成します。 セールスの戦闘カードの構築時に、ギャップの位置やメッセージングの角度の競合他社が主張していないか、競合者が移動して影響を評価する必要があるときに使用します。
- 引数の例　"<competitor or market segment>"


# 競争力のある短い

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

競合他社を調査し、位置を比較する構造化された競争分析を生成します。, メッセージング, コンテンツ戦略, 市場の存在.

## トリガー

ユーザが実行する `/competitive-brief` または競争分析、競合調査、市場比較を求める。

## 入力項目

ユーザから次のものを収集します。

1. **競技者名(s)** — 分析する競合他社(必須)

2. **貴社・製品に関するコンテキスト**(オプションが推奨されます)
   - 売る人や誰に
   - ポジションや価値の提案
   - ハイライトしたいキーの差別化

3. **焦点区域** (オプション — 未指定の場合、すべてカバー):
   - メッセージをし、位置を置いて下さい
   - 製品および機能比較
   - コンテンツと思考のリーダーシップ戦略
   - 最近の発表とニュース
   - 料金・パッケージ(公共料金)
   - 市場プレゼンスとオーディエンス

## リサーチプロセス

各競合他社では、Web検索を使用しての研究:

1. **営業拠点** — ホームページのメッセージング、製品ページ、ページ、価格設定ページ
2. **最近のニュース** — プレスリリース、資金調達発表、製品発売、パートナーシップ(過去6か月)
3. **コンテンツ戦略** — ブログのトピック、リソースタイプ、ソーシャルメディアの存在下、ウェビナー、ポッドキャスト
4. **サイトと比較のレビュー** — サードパーティの比較、アナリストの言及、顧客のレビューテーマ
5. **求人投稿** — 戦略的な方向を示す信号の採用(オプション)

### リサーチソース

これらのソースのカテゴリからインテリジェンスを収集:

#### 第一次ソース(コンピターから直接)
- **コンテンツ** :ホームページ、商品ページ、価格設定、ページ、キャリアについて
- **ブログとリソースセンター** : コンテンツテーマ、出版頻度、深さ
- **ソーシャルメディアのプロファイル** : メッセージング、エンゲージメント、コンテンツ戦略
- **製品デモと無料トライアル** : UX、機能、オンボーディング体験
- **ウェビナーとイベント** : トピック、スピーカー、オーディエンスエンゲージメント
- **プレスリリースとニュースルーム** : 発表、パートナーシップ、マイルストーン
- **求人投稿** : 戦略的優先順位を明らかにする信号の採用(例、新製品ラインや市場への採用)

#### 二次出典(第3部)
- **サイトレビュー** : G2、カプター、TrustRadius、プロダクトハント — 顧客感情テーマ
- **アナリストレポート** : ガートナー、フォレスター、IDC — 市場位置とカテゴリ配置
- **ニュース** : テック・クランチ、業界出版物 — 資金調達、パートナーシップ、物語
- **ソーシャルリスニング** : 社会的プラットフォーム間での声の言及、感情、共有
- **SEOツール** : キーワードランキング、有機交通見積り、コンテンツギャップ
- **金融関連** : 収益、成長率、投資エリア(公共企業向け)
- **コミュニティフォーラム** : コミュニティフォーラム(Reddit、Discourseなど)、業界チャットグループ(Slackコミュニティなど) — ユーザー送信

### リサーチ・キャデンス
- **深い競争の分析** :四半期毎(全情報源全体で完全な研究)
- **競争監視** : 月(新規発表、内容、メッセージ変更のスキャン)
- **リアルタイムアラート** : 進行中(競合他社ブランドの言及、プレス、求人投稿のアラートを設定)

## 競争力のある短い構造

### 1. 役員概要
- 2-3 競争の激しい風景の文章概要
- 主要なテイクアウト:あなたの最大の機会と最大の脅威

### 2. 競争のプロフィール

各競合他社の場合:

#### 会社の概略
- 彼らが何をするか(一流位置)
- ターゲットオーディエンス
- 会社の規模・段階の指標(資金調達、従業員数)
- 主な最近の開発

#### 経理分析
- 第一次タペストリーまたはヘッドライン
- コアバリュー提案
- 重要なメッセージングテーマ(3-5)
- トーンと音声のキャラクター化
- 彼らが解決する問題を説明する方法

#### 製品・ソリューションのポジショニング
- 製品を分類する方法
- 重要な特徴
- クレーム差別化
- 価格設定方法(一般に公開されている場合)

#### コンテンツ戦略
- ブログの頻度とトピック
- コンテンツの種類(電子ブック、ウェビナー、ケーススタディ、ツール)
- ソーシャルメディアの存在とエンゲージメントのアプローチ
- リーダーシップテーマの思考
- SEO戦略の観察(ターゲットに表示される用語)

#### 強み
- 彼らがよく何をするか
- 自分のメッセージングが共鳴する場所
- 競争上の優位性

#### ウェラクネス
- 自分のメッセージングや位置決めでギャップを占有
- 脆弱な地域
- 顧客の苦情や批判的テーマ(レビューから)

### 3. 経理の比較のマトリックス

| 寸法: | 御社について | 競争者 A | 競争者B |
|-----------|-------------|--------------|--------------|
| プライマリタグライン | ... | ... | ... |
| ターゲット買い手 | ... | ... | ... |
| 主差別化 | ... | ... | ... |
| Tone/voice | ... | ... | ... |
| コア値プロップ | ... | ... | ... |

(位置情報文を提示した場合のみ、ユーザーの会社を含める)

### 4. コンテンツギャップ分析
- 競合他社カバーをトピックにしない(またはその逆)
- 採用できるコンテンツフォーマット
- キーワードやテーマは、彼らが見逃している機会を保有しています

### 5. 機会
- 悪用できる位置決めギャップ
- 競合他社のメッセージング角度が主張されていない
- 彼らが観察している聴衆セグメント
- コンテンツまたはチャネルの機会

### 6. 脅威
- 競合他社が強いエリアと、脆弱なエリア
- 自分の位置を好む傾向
- 市場をシフトできる最近の動き

### 7. 推奨行動
- 3-5 分析に基づく特定の、実用的な推奨事項
- 短期間で効果を得られる施策ズ(今週の行動をすることができるもの)
- 戦略的移動(長期的位置決めまたはコンテンツ投資)

## 解析フレームワーク

### 比較フレームワークのメッセージング

#### 価値提案の比較

各競合者のために、文書:
- **約束** : 顧客が達成する約束をするもの
- **証拠** : 約束(データ、証言、デモ)を証明する方法
- **メカニズム** : 自社製品が約束にどのように届けるのか(「どのように機能するか」)
- **ユニークネス** : 彼らができる限り主張する

#### ナレーション分析

各競合者の物語アークを特定:
- **ヴィライン** : 問題や敵が反対に位置する(状態のquo、レガシーツール、複雑さ)
- **ヒーロー** : 主人公の物語(顧客?製品?チーム?)
- **トランスフォーメーション** : 約束前後の約束は?
- **ステーキ** : 演技がない場合はどうなりますか?

戦略と感情的な魅力を位置づけることが明らかです。

#### 強度と脆弱性のメッセージング

各競合者のメッセージングについては、評価します。
- **クラリティ** : 初めての訪問者が5秒で何をしているか理解できますか?
- **差別化** : それぞれが異なるか、または一般的なか?
- **証拠の証拠** : 証拠を主張してもらうか?
- **コンサルティング** : チャネル全体で一貫したメッセージングは?
- **共鳴** : 自分のメッセージングアドレスの実際の顧客の痛みは?

### コンテンツギャップ分析方法論

#### コンテンツ監査の比較

競合他社のコンテンツをマップ:

| Topic/Theme | コンテンツ | 競争者 A | 競争者B | ギャップ? |
|-------------|-------------|--------------|--------------|------|
| [トピック1] | ブログ投稿、電子ブック | ブログシリーズ、ウェビナー | なし | Bの機会 |
| 【トピック2】 | なし | ホワイトペーパー | ブログ投稿、ビデオ | あなたのためのギャップ |
| 【トピック3】 | 事例紹介 | なし | 事例紹介 | パーティー |

#### コンテンツタイプ 適用範囲

| コンテンツ形式 | あなたへ | コンパイル A | コンプライアンス | コアコンプ |
|----------------|-----|--------|--------|--------|
| ブログ投稿 | Y | Y | Y | Y |
| 事例紹介 | Y | Y | N | Y |
| Ebooks/Whitepapers | N | Y | Y | N |
| ウェビナー | Y | Y | Y | N |
| Podcastの | N | N | Y | N |
| ビデオコンテンツ | N | Y | Y | Y |
| インタラクティブツール | N | N | N | Y |
| Templates/Resources | Y | N | Y | N |

#### コンテンツの機会を識別する
1. **彼らがカバーするトピックは、あなたがしない** : コンテンツ戦略の潜在的なギャップ
2. **彼らがしないことをカバーするトピック** : 増幅する潜在的差別化者
3. **フォーマット 彼らが使用しない** : 新たな聴衆に達することができるギャップをフォーマット
4. **オーディエンスセグメントは、あなたがそうでないアドレスを** : 未使用の観客
5. **彼らがあなたがそうしないためにランク付けする用語を検索** : SEO コンテンツのギャップ

#### コンテンツ品質評価
- 深さ: 表面レベルか広範囲か。
- 鮮度:定期的に更新または屋台?
- 投稿のコメント、株式、リンクは?
- 生産値:テキストのみまたはマルチメディア?
- リーダーシップ:オリジナルの洞察やコンテンツの再確立?

### ポジション戦略

#### 位置情報ステートメントフレームワーク

貴社と各競合他社に対して、(またはリバースエンジニアリング)のポジションステートメントを定義します。

> [対象者] は、[製品/会社] は [利益/差分] の [キー メリット/分岐器] です。

事例:
> ミッドマーケットSaaSマーケティングチームにとって、Acmeはツールの断片を解消する単一のデータモデル上に構築されているため、1つのワークスペースで計画と実行を統一するキャンペーン管理プラットフォームです。

#### 位置マップ

市場の最も重要な寸法を使用して2x2行列のプロット競合:

共通の軸線の組:
- **価格対能力** (低コスト・基本対プレミアム・フル機能)
- **使用の容易さ対力** (シンプル/限定/複雑/柔軟)
- **SMBフォーカス対エンタープライズフォーカス** (セルフサービス/個人対セールス&チーム)
- **ポイントソリューション対プラットフォーム** (よくあること、対を多くする)
- **革新的な対. 設立** (新しいアプローチと実績のあるトラックレコード)

検疫が守られているか、差分が最も強いのかを識別します。

#### カテゴリー戦略
- **新規カテゴリを作成する** : 何かを本物に異なり、定義し、カテゴリを所有している場合(高いリスク、高い報酬)
- **既存のカテゴリーをリフレーム** : 買い手があなたの強みを好むためにカテゴリを評価する方法を変更
- **既存のカテゴリに勝つ** : 認定基準とアウト・アクキュートに直接競争
- **ニッチカテゴリ内** : 特定のセグメントを所有し、ケースを使用するか、またはオーディエンスを使用することができます

#### 避けるピッタフォールの位置
- 顧客の必要性ではなく競争相手に対して位置付け
- あまりにも多くの差別化者を主張する(最も重要である1-2を選んで下さい)
- 顧客を使用しないカテゴリの瓶gon を使用して
- 結果ではなく機能のポジショニング
- ポジション変更が頻繁に行える(市場を混乱させる)

### バトルカード作成

競争の戦闘カードは販売およびマーケティングのチームのための1ページ参照です。下記のものを含んでいます:

#### ヘッダー
- 競技者名とロゴ
- 最終更新日
- 競争の勝率(追跡される場合)

#### クイック・エクステンション
- 彼らが何をするか(一文)
- ターゲットの顧客
- プライシングモデルの概要
- 主な最近の開発

#### 彼らのピッチ
- 自分自身を表現する方法
- プライマリタグライン
- 彼らのトップ3は差別化を主張しました

#### 強み(正直)
- 本当によく競争する場所
- どのようなお客様も、それらについて(レビューから)
- 彼らがリードする機能または機能

#### ウェラクネス
- 一貫した顧客からの苦情(レビューから)
- 技術的な制限
- 彼らの提供のギャップ
- お客さまが不満を報告するエリア

#### 差別化
- 3-5 特定の方法あなたのプロダクトかアプローチは別のです
- それぞれ:差別化者、それが顧客と重要である理由および証拠

#### オブジェクト処理
| 見込み客が言うと... | 対応する... |
|------------------------|----------------|
| 「[コンピューター] も X も」 | 「私たちのアプローチが異なるのは、なぜか・・・」 |
| 「[競争者]は安い」 | 「価格差があなたにかかっているのは、その価格差が...」 |
| 「私は[競争相手]について良いことを聞いています」 | 「Xでは、その人が強い。 どこに違うのか...」 |

#### ランドミンズをセットする
あなたの利点を強調する早期に見込み客に尋ねる質問:
- 「現在、競合他社が弱っている領域はどのように対処しているのか」
- 「どうしても重要なのは、(その欠けている可能性)?」
- 「商品がミジルを犯す」とお考えですか?

#### 防衛へのランドミン
質問の競合他社は、準備された応答で、あなたに尋ねる見込み客を奨励するかもしれません。

#### ウィン/ロステーマ
- 一般的な理由は、この競争相手に対して勝ちます
- 一般的な理由は、この競合他社に損失されます
- 見込み客のどのような種類がそれらに好ましいか対. あなたは

#### バトルカードのメンテナンス
- 四半期ごとの最低限の見直しと更新
- 主要な競合他社の発表直後に更新
- セールスチームからウィン/ロスのフィードバックを組み込む
- どの異議処理の応答が最も有効であるかを追跡します

## 出力

明確なフォーマットで完全な競争の簡単な提示。 調査の日付に注意してください、ユーザーはデータの鮮度を知っています。

簡単な後、次の質問をしてください。

「こんな感じでいいの?」
- セールスチームにこの分析に基づいてバトルカードを作成できますか?
- 識別された位置ギャップを悪用する不正メッセージング?
- 特定の競合他社に深く潜入する?
- 競争監視計画を立てる?

---

<details>
<summary>原文を開く</summary>

````text
---
name: competitive-brief
description: Research competitors and generate a positioning and messaging comparison with content gaps, opportunities, and threats. Use when building sales battlecards, when finding positioning gaps and messaging angles competitors haven't claimed, or when a competitor makes a move and you need to assess the impact.
argument-hint: "<competitor or market segment>"
---

# Competitive Brief

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Research competitors and generate a structured competitive analysis comparing positioning, messaging, content strategy, and market presence.

## Trigger

User runs `/competitive-brief` or asks for a competitive analysis, competitor research, or market comparison.

## Inputs

Gather the following from the user:

1. **Competitor name(s)** — one or more competitors to analyze (required)

2. **Your company/product context** (optional but recommended):
   - What you sell and to whom
   - Your positioning or value proposition
   - Key differentiators you want to highlight

3. **Focus areas** (optional — if not specified, cover all):
   - Messaging and positioning
   - Product and feature comparison
   - Content and thought leadership strategy
   - Recent announcements and news
   - Pricing and packaging (if publicly available)
   - Market presence and audience

## Research Process

For each competitor, research using web search:

1. **Company website** — homepage messaging, product pages, about page, pricing page
2. **Recent news** — press releases, funding announcements, product launches, partnerships (last 6 months)
3. **Content strategy** — blog topics, resource types, social media presence, webinars, podcasts
4. **Review sites and comparisons** — third-party comparisons, analyst mentions, customer review themes
5. **Job postings** — hiring signals that indicate strategic direction (optional)

### Research Sources

Gather intelligence from these categories of sources:

#### Primary Sources (Direct from Competitor)
- **Website**: homepage, product pages, pricing, about page, careers
- **Blog and resource center**: content themes, publishing frequency, depth
- **Social media profiles**: messaging, engagement, content strategy
- **Product demos and free trials**: UX, features, onboarding experience
- **Webinars and events**: topics, speakers, audience engagement
- **Press releases and newsroom**: announcements, partnerships, milestones
- **Job postings**: hiring signals that reveal strategic priorities (e.g., hiring for a new product line or market)

#### Secondary Sources (Third-Party)
- **Review sites**: G2, Capterra, TrustRadius, Product Hunt — customer sentiment themes
- **Analyst reports**: Gartner, Forrester, IDC — market positioning and category placement
- **News coverage**: TechCrunch, industry publications — funding, partnerships, narrative
- **Social listening**: mentions, sentiment, share of voice across social platforms
- **SEO tools**: keyword rankings, organic traffic estimates, content gaps
- **Financial filings**: revenue, growth rate, investment areas (for public companies)
- **Community forums**: community forums (e.g. Reddit, Discourse), industry chat groups (e.g. Slack communities) — user sentiment

### Research Cadence
- **Deep competitive analysis**: quarterly (full research across all sources)
- **Competitive monitoring**: monthly (scan for new announcements, content, messaging changes)
- **Real-time alerts**: ongoing (set up alerts for competitor brand mentions, press, job postings)

## Competitive Brief Structure

### 1. Executive Summary
- 2-3 sentence overview of the competitive landscape
- Key takeaway: your biggest opportunity and biggest threat

### 2. Competitor Profiles

For each competitor:

#### Company Overview
- What they do (one-sentence positioning)
- Target audience
- Company size/stage indicators (funding, employee count if available)
- Key recent developments

#### Messaging Analysis
- Primary tagline or headline
- Core value proposition
- Key messaging themes (3-5)
- Tone and voice characterization
- How they describe the problem they solve

#### Product/Solution Positioning
- How they categorize their product
- Key features they emphasize
- Claimed differentiators
- Pricing approach (if publicly available)

#### Content Strategy
- Blog frequency and topics
- Content types produced (ebooks, webinars, case studies, tools)
- Social media presence and engagement approach
- Thought leadership themes
- SEO strategy observations (what terms they appear to target)

#### Strengths
- What they do well
- Where their messaging resonates
- Competitive advantages

#### Weaknesses
- Gaps in their messaging or positioning
- Areas where they are vulnerable
- Customer complaints or criticism themes (from reviews)

### 3. Messaging Comparison Matrix

| Dimension | Your Company | Competitor A | Competitor B |
|-----------|-------------|--------------|--------------|
| Primary tagline | ... | ... | ... |
| Target buyer | ... | ... | ... |
| Key differentiator | ... | ... | ... |
| Tone/voice | ... | ... | ... |
| Core value prop | ... | ... | ... |

(Include user's company only if they provided their positioning context)

### 4. Content Gap Analysis
- Topics your competitors cover that you do not (or vice versa)
- Content formats they use that you could adopt
- Keywords or themes they own vs. opportunities they have missed

### 5. Opportunities
- Positioning gaps you can exploit
- Messaging angles your competitors have not claimed
- Audience segments they are underserving
- Content or channel opportunities

### 6. Threats
- Areas where competitors are strong and you are vulnerable
- Trends that favor their positioning
- Recent moves that could shift the market

### 7. Recommended Actions
- 3-5 specific, actionable recommendations based on the analysis
- Quick wins (things you can act on this week)
- Strategic moves (longer-term positioning or content investments)

## Analysis Frameworks

### Messaging Comparison Frameworks

#### Value Proposition Comparison

For each competitor, document:
- **Promise**: what they promise the customer will achieve
- **Evidence**: how they prove the promise (data, testimonials, demos)
- **Mechanism**: how their product delivers on the promise (the "how it works")
- **Uniqueness**: what they claim only they can do

#### Narrative Analysis

Identify each competitor's story arc:
- **Villain**: what problem or enemy they position against (status quo, legacy tools, complexity)
- **Hero**: who is the hero in their story (the customer? the product? the team?)
- **Transformation**: what before/after do they promise?
- **Stakes**: what happens if you do not act?

This reveals positioning strategy and emotional appeals.

#### Messaging Strengths and Vulnerabilities

For each competitor's messaging, assess:
- **Clarity**: can a first-time visitor understand what they do in 5 seconds?
- **Differentiation**: is their positioning distinct or generic?
- **Proof**: do they back up claims with evidence?
- **Consistency**: is messaging consistent across channels?
- **Resonance**: does their messaging address real customer pain points?

### Content Gap Analysis Methodology

#### Content Audit Comparison

Map content across competitors by:

| Topic/Theme | Your Content | Competitor A | Competitor B | Gap? |
|-------------|-------------|--------------|--------------|------|
| [Topic 1] | Blog post, ebook | Blog series, webinar | Nothing | Opportunity for B |
| [Topic 2] | Nothing | Whitepaper | Blog post, video | Gap for you |
| [Topic 3] | Case study | Nothing | Case study | Parity |

#### Content Type Coverage

| Content Format | You | Comp A | Comp B | Comp C |
|----------------|-----|--------|--------|--------|
| Blog posts | Y | Y | Y | Y |
| Case studies | Y | Y | N | Y |
| Ebooks/Whitepapers | N | Y | Y | N |
| Webinars | Y | Y | Y | N |
| Podcast | N | N | Y | N |
| Video content | N | Y | Y | Y |
| Interactive tools | N | N | N | Y |
| Templates/Resources | Y | N | Y | N |

#### Identifying Content Opportunities
1. **Topics they cover that you do not**: potential gaps in your content strategy
2. **Topics you cover that they do not**: potential differentiators to amplify
3. **Formats they use that you do not**: format gaps that could reach new audiences
4. **Audience segments they address that you do not**: underserved audiences
5. **Search terms they rank for that you do not**: SEO content gaps

#### Content Quality Assessment
- Depth: surface-level or comprehensive?
- Freshness: regularly updated or stale?
- Engagement: do posts get comments, shares, links?
- Production value: text-only or multimedia?
- Thought leadership: original insights or rehashed content?

### Positioning Strategy

#### Positioning Statement Framework

For your company and each competitor, define (or reverse-engineer) their positioning statement:

> For [target audience], [product/company] is the [category] that [key benefit/differentiator] because [reason to believe].

Example:
> For mid-market SaaS marketing teams, Acme is the campaign management platform that unifies planning and execution in one workspace because it is built on a single data model that eliminates tool fragmentation.

#### Positioning Map

Plot competitors on a 2x2 matrix using the two most important dimensions for your market:

Common axis pairs:
- **Price vs. Capability** (low cost / basic vs. premium / full-featured)
- **Ease of Use vs. Power** (simple / limited vs. complex / flexible)
- **SMB Focus vs. Enterprise Focus** (self-serve / individual vs. sales-led / team)
- **Point Solution vs. Platform** (does one thing well vs. does many things)
- **Innovative vs. Established** (new approach vs. proven track record)

Identify which quadrant is underserved or where your differentiation is strongest.

#### Category Strategy
- **Create a new category**: if you do something genuinely different, define and own the category (high risk, high reward)
- **Reframe the existing category**: change how buyers evaluate the category to favor your strengths
- **Win the existing category**: compete directly on recognized criteria and out-execute
- **Niche within the category**: own a specific segment, use case, or audience

#### Positioning Pitfalls to Avoid
- Positioning against a competitor rather than for a customer need
- Claiming too many differentiators (pick 1-2 that matter most)
- Using category jargon the customer does not use
- Positioning on features rather than outcomes
- Changing positioning too frequently (confuses the market)

### Battlecard Creation

A competitive battlecard is a one-page reference for sales and marketing teams. Include:

#### Header
- Competitor name and logo
- Last updated date
- Competitive win rate (if tracked)

#### Quick Overview
- What they do (one sentence)
- Their target customer
- Pricing model summary
- Key recent developments

#### Their Pitch
- How they describe themselves
- Their primary tagline
- Their top 3 claimed differentiators

#### Strengths (Be Honest)
- Where they genuinely compete well
- What customers like about them (from reviews)
- Features or capabilities where they lead

#### Weaknesses
- Consistent customer complaints (from reviews)
- Technical limitations
- Gaps in their offering
- Areas where customers report dissatisfaction

#### Our Differentiators
- 3-5 specific ways your product or approach is different
- For each: the differentiator, why it matters to the customer, and proof

#### Objection Handling
| If the prospect says... | Respond with... |
|------------------------|----------------|
| "[Competitor] does X too" | "Here is how our approach differs..." |
| "[Competitor] is cheaper" | "Here is what that price difference gets you..." |
| "I've heard good things about [Competitor]" | "They are strong at X. Where we differ is..." |

#### Landmines to Set
Questions to ask prospects early that highlight your advantages:
- "How do you currently handle [area where competitor is weak]?"
- "How important is [capability you have that they lack]?"
- "Have you considered [risk that your product mitigates]?"

#### Landmines to Defuse
Questions competitors might encourage prospects to ask you, with prepared responses.

#### Win/Loss Themes
- Common reasons deals are won against this competitor
- Common reasons deals are lost to this competitor
- What types of prospects favor them vs. you

#### Battlecard Maintenance
- Review and update quarterly at minimum
- Update immediately after major competitor announcements
- Incorporate win/loss feedback from sales team
- Track which objection-handling responses are most effective

## Output

Present the full competitive brief with clear formatting. Note the date of the research so the user knows the freshness of the data.

After the brief, ask:

"Would you like me to:
- Create a battlecard for your sales team based on this analysis?
- Draft messaging that exploits the positioning gaps identified?
- Dive deeper into any specific competitor?
- Set up a competitive monitoring plan?"
````

</details>
