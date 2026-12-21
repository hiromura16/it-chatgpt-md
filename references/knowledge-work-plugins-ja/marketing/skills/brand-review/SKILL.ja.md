# ブランドとの整合性を点検する

[総合目次](../../../README.md) ｜ [マーケティング](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/marketing/skills/brand-review/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`marketing/skills/brand-review/SKILL.md`

## 定義情報

- 登録名　`brand-review`
- 用途　ブランドの音声、スタイルガイド、メッセージング・ピローに対するコンテンツの見直し、特定の前後の修正による重度の偏差をフラグ付けます。 ボイスの一貫性と用語のコピーを監査するとき、または未確定クレームのスクリーニング、欠落した免責事項および他の法的フラグの所有者が、その前にドラフトをチェックするときに使用します。
- 引数の例　"<content to review>"


# ブランドレビュー

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

ブランドボイス、スタイルガイドライン、メッセージング基準に対するマーケティングコンテンツの見直し。フラグの逸脱と特定の改善提案を提供。

## トリガー

ユーザが実行する `/brand-review` または、ブランドガイドラインに対するコンテンツの見直し、確認、監査を求める。

## 入力項目

1. **審査内容** — これらのいずれかの形態でコンテンツを受け入れる:
   - 会話に直接貼り付ける
   - ファイルのパスまたは ~~knowledge ベースリファレンス(Notion ページ、共有ドキュメント)
   - 公開ページへのリンク
   - バッチレビューのための複数のピース

2. **ブランドガイドラインのソース**(自動決定):
   - ローカル設定でブランドスタイルガイドを設定している場合、自動的に使用してください。
   - 設定されていない場合は、「私はレビューする必要がありますブランドスタイルのガイドや音声ガイドラインはありますか?あなたはそれらを貼り付け、ファイルを共有したり、あなたのブランドのボイスを記述することができます。それ以外の場合は、明確さ、一貫性、専門性に関する一般的なレビューを行います」

## レビュープロセス

### ブランドガイドラインを構成

これらの各寸法に対するコンテンツの評価:

#### 声とトーン
- コンテンツは、定義されたブランドボイス属性にマッチしますか?
- コンテンツの種類やオーディエンスに適しているトーンは?
- 矛盾を感じる声にシフトはありますか?
- 理由の説明に逸脱する特定の文章やフレーズをフラグします。

#### 用語と言語
- ブランドの用語は正しく使われていますか?
- 「avoid」の用語やフレーズは存在していますか?
- ターゲットオーディエンスにjargonレベルが適していますか?
- 商品名、特徴名、ブランド化した用語は正しく使われています(キャピタライズ、書式)?

#### メッセージを送信するピラー
- コンテンツは、定義されたメッセージングの柱や値の提案と整列しますか?
- 承認されたメッセージングと一貫性のあるクレーム
- コンテンツはブランドの位置を補強または矛盾しますか?

#### スタイルガイドの承諾
- スタイルガイドごとの文法と句読点(例えば、オックスフォードコンマ、タイトルケース対文ケース)
- 定形規則(ヘッダー、リスト、重点)
- 数値のフォーマット、日付のフォーマット
- 頭字語の使用(最初の使用で定義されるか)

### ブランドガイドラインなし(一般的な見直し)

コンテンツの評価:

#### クラリティ
- 最初の段落の中でメインメッセージはクリアですか?
- 文章は簡潔で分かりやすくなりますか?
- 構造は論理的で、従うこと容易ですか。
- あいまいな文や未明確な参照はありますか?

#### コンサルティング
- トーンは全体的に一貫していますか?
- 一貫して使用している用語(同じ概念の同義語の間で切り替えることはありません)?
- 定形化は一貫性のある(ヘッダー、リスト、カニゼーション)ですか?

#### プロフェッショナル
- コンテンツは、typos、文法のエラー、およびawkward句読点の自由ですか?
- 意図した聴衆に適しているトーンは?
- クレームはサポートされるか、またはサブストレーションされていないか?

### 法的およびコンプライアンスのフラグ(常にチェック)

ブランドガイドラインが構成されているかどうかにかかわらず、フラグ:
- **未定のクレーム** — 証拠や資格のない超高価(「ベスト」、「最速」、「のみ」)
- **免責事項を見逃すこと** — 法的免責事項を必要とする可能性のある財務上のクレーム、健康上の要求、または保証
- **比較クレーム** — チャレンジできる競合他社との比較
- **規制言語** — コンプライアンス・レビュー(金融サービス、ヘルスケアなど)が必要なコンテンツ
- **証言の問題** — 帰属または開示のない引用符または承認
- **著作権上の懸念** — 他のソースから密接に並んでいるようなコンテンツ

## ブランド 音声参照

これらのフレームワークを使用して、ブランド基準に対するコンテンツの評価や、ユーザーがブランドのボイスを文書化するのに役立ちます。

### ブランドボイスドキュメントフレームワーク

完全なブランドボイス文書は、これらの領域をカバーする必要があります。

1. **ブランドパーソナリティ** — 人がいたらブランドを定義します。例:「もし私たちのブランドが人だったら、複雑なことを単に説明する知識の取れた同僚になり、あなたの勝利を本物に祝い、決してあなたに話しません」
2. **音声属性** — 3-5 は、ブランドがどのように通信するかを定義する属性で、それぞれが慣行の意味で定義されたもの、それは意味しないもの(誤解を防ぐため)、例を示します。
3. **聴覚意識** — どのブランドが(プライマリとセカンダリ)、彼らが気にしているもの、その専門知識のレベル、そしてそれらがどのように対処されるかについて話しているのか。
4. **コアメッセージングピラー** — 3-5 は、ブランドが一貫して通信し、これらのメッセージの階層化と各柱がオーディエンスのニーズにどのように接続するかをキーテーマとしています。
5. **トーンスペクトラム** — 音声が、認識できないブランドを残しながら、コンテキスト全体にどのように適応するか。
6. **スタイルルール** — 特定の文法、書式、言語ルール。
7. **用語集** — 優先して、条件を避けました。

### ボイス属性スペクトラム

ブランドボイスを定義または評価するとき、スペクトラムの属性の位置:

| スペクトラム | ワンエンド | その他の終了 |
|----------|---------|-----------|
| フォーマリティ | フォーマル、機関 | カジュアルで会話 |
| 事務所案内 | 専門家、権威 | ピアレベル、共同作業 |
| 感情 | 温かみのある、共感的 | 直接、工場の |
| 複雑さ | 技術的な、精密 | シンプルでアクセスしやすい |
| エネルギー | ボルド、エネルギッシュ | 測定されるカルム |
| ユーモア | 遊び心, ウィティ | 深刻な、収益 |
| イノベーション | 最先端、先を行く | 確立される、証明される |

選択した属性ごとに、この形式で文書化します。

**[属性名]**
- **弊社について** : [練習の手段]
- **わたしたちは、** : [回避する一般的な誤解]
- **こんな感じで** : [属性を宣言する例文]
- **こんな感じで音がしない** : [属性を違反する例文]

事例:

**アプローチ可能**
- **弊社について**: フレンドリーでクリアな、ジャーゴンフリー、初心者や専門家に歓迎
- **わたしたちは、** : ダンベダウン、過度にカジュアル、または欠損物質
- **こんな感じで** : 「はじめる方法が5分程度かかります」
- **こんな感じで音がしない** : 「そうです!これは、ノブでさえも、それを笑うことができる超簡単です。」

### チャネルとコンテキストを横断してトーンの適応

ブランドの音声は一貫したままですが、トーンはコンテキストに適応します。トーンは、声に適用される感情的なインフレクションです。

#### チャネルによるトーン

| チャンネル | トーン適応 | 例 |
|---------|----------------|---------|
| スタッフブログ | Informative, conversational, educational | 「この作品の使い方や、なぜそれがチームにとって重要なのかを歩いてみよう」 |
| ソーシャルメディア(LinkedIn) | Professional, thought-provoking, concise | 「この四半期のキャンペーン50回から学んだことを3つにまとめました」 |
| ソーシャルメディア(Twitter/X) | パンチ、直接、時々ウィット | 「ランディングページは3秒です。それらをカウントします」 |
| 電子メールマーケティング | Personal, helpful, action-oriented | 「私たちは、何かを一緒に入れて、役に立つと思う」 |
| セールス担保 | Confident, benefit-driven, specific | 「プラットフォームを利用したチームでは、レポート時間を40%削減」 |
| サポート/ヘルプ ドキュメント | Clear, patient, step-by-step | 「このエラーが表示されたら、修正する方法はここにあります。」 |
| プレスリリース | Formal, factual, newsworthy | 「今日の会社が発売を発表しました...」 |
| エラーメッセージ | Empathetic, helpful, blame-free | 「わたしたちは、終わりに間違ったことをやってきました。その中で、私たちは見ています」 |

#### 状況によるトーン

| サイチュエーション | トーン適応 |
|-----------|----------------|
| 製品発売 | Excited, confident, forward-looking |
| 事件・出産 | Transparent, empathetic, accountable |
| 顧客成功事例 | 顧客を信用するお祝い、特異的 |
| リーダーシップの考え方 | Authoritative, nuanced, evidence-based |
| オンボーディング | Welcoming, encouraging, clear |
| 悪いニュース(価格増加、非推奨) | Honest, respectful, solution-oriented |
| 競争上の比較 | 機密性が、公平で、事実に基づく、分離しない |

#### トーン適応ルール
ボイス属性は固定状態です。トーンはコンテキストに基づいて上下にダイヤルします。例えば、ブランドが「ボルトと暖かい」の場合:
- 製品の発売で、大胆さをダイヤル
- 事件対応では、暖かさをダイヤルアップ
- 負属性が消え、残高シフト

### スタイルガイドの施行

#### 文法とメカニクス
文書化とこれらの選択肢を一貫して強化:

| ルール | ソリューション | 例 |
|------|---------|---------|
| オックスフォードコンマ | 有り / いいえ | 「高速、信頼性、安全」対「高速、信頼性、安全性」 |
| 文章ケース対タイトルケース(見出し) | 文章・タイトル | 「はじめる方法」と「はじめる方法」 |
| 契約条件 | 利用・使用・避け | 「私たちは」対「私たち」 |
| ダッシュ・スパシング | スペース・スペースなし | 「this-and more」と「this- ともっと」の対 |
| 数字 | 1-9、数字10 +/常に数字をスペルアウト | 「5つの機能」対「5つの特徴」 |
| パーセント | % / パーセント | 「50%」対「50パーセント」 |
| 日 形式 | 月 DD、YYY/DD/MM/YYYY/等。 | 「2025年1月15日」 |
| タイムフォーマット | 12時間/ 24時間 | 「午後3時」対「15:00」 |
| リスト | 期間/断片の期間なし | 「アカウントの設定」と「アカウント設定」の対 |

#### フォーマット条約
- 階層(H1、H2、H3)の使用時
- 骨折および反復的な使用法(重点的には、タイトル/用語のイタリック)
- リンクテキスト(記述対「ここをクリック」) — 常に記述
- 画像altテキストの要件
- コードフォーマット(テクニカルブランド向け)
- コールアウトまたはハイライトボックスの使用

#### プンクチュエーションとエンファシス
- エクスクラメーションマークポリシー(使用制限、複数回)
- エリシスの使用状況(ほとんどの専門文では無効です)
- すべてのCATPポリシー(無効;代わりに大胆に使用)
- チャンネル(プロフェッショナルチャンネル:最小限またはなし;社会的:適切な場所)による絵文字の使用

### 用語管理

#### 優先条件

優先する条件と誤った代替品のリストを維持します。

| 利用する | ここまで | 補足 |
|----------|----------|-------|
| サインアップ(バーブ) | サインアップ(verb) | 「signup」は名詞の形式です |
| ログイン (verb) | ログイン (verb) | 名詞・形容詞 |
| セットアップ(verb) | セットアップ(verb) | "setup" は noun/adjective フォームです |
| メール | e-mail | ヒフエンなし |
| コンテンツ | 公式サイト | ワンワード |
| データは(単一) | データ | 出版物が複数必要でない |

#### 商品名・特徴名
- 商品名義の公式資本化
- フル商品名と短手を使うとき
- 商品名の前に「the」を使うかどうか
- コピーでバージョンを処理する方法
- 商標および登録シンボル(必要に応じて、省略する場合)

#### 包括的な言語
- 性別・中等言語(未知の個人)の使用
- 可鍛性言語(「クレイジー」、「ブリンドスポット」、「ラム」)を避けて下さい
- 適切な言語で人優先言語を使う
- 翻訳できない文化的特定のイディオムを避けてください。
- 「簡単な」や「ストレートフォワード」ではなく「簡単」を使う(人によって簡単に変化する)

#### 業界 ジャーゴン管理
- 説明なしで聴衆が理解している技術的用語を定義する
- 常に定義されるべきか、または明白な言語と取り替えるべきリストのjargon
- 頭字語が最初に使用する際には、どの単語をスペルアウトする必要があるかを指定します。
- 異なる読者にさまざまなことを意味する用語のためのオーディエンス固有の用語集

#### 競技者とカテゴリーの用語
- 製品カテゴリの参照方法(お好みのフラミングを使用してください)
- 競合他社(名前または生殖器)を参照する方法
- 条件の競合他社は、あなたが避けるべきであることにコインをつけています(自分の位置を再強化するのを防ぐため)
- 好みの差別言語

## 出力形式

次のようにレビューを提示します。

### 要点
- 全体的な評価: コンテンツがブランド規格(または一般的な品質)とどのように整列するか
- 1-2 最大の強みの文要
- 1-2 最も重要な改善の文要

### 詳細情報の検索

それぞれの問題が見つかった場合は、以下をお知らせください。

| 問題 | 所在地:東京都 | 重症度 | 提案 |
|-------|----------|----------|------------|

重症がどこにあるか:
- **グレード** — ブランドの声を矛盾させ、コンプライアンスリスクを伴います。またはメッセージングを大幅に損なう
- **メディス** — ガイドラインに反するが、ダメージを受けない
- **低いです** — マイナースタイルや優先問題

### 改訂されたセクション

最上位3〜5の高精細の問題については、原文と提案された修正を示す前後に提供します。

### 法的/コンプライアンスの旗

推奨行動とは別に、法的またはコンプライアンス上の懸念をリストします。

## 審査後

質問: 「私は私に好きなもの:
- これら提案で完全なコンテンツを改訂しますか?
- 強固な問題だけを解決することに焦点を合わせますか?
- 同じガイドラインに対して追加コンテンツを確認する?
- 将来のレビューのためにブランドボイスを文書化するのに役立ちますか?

---

<details>
<summary>原文を開く</summary>

````text
---
name: brand-review
description: Review content against your brand voice, style guide, and messaging pillars, flagging deviations by severity with specific before/after fixes. Use when checking a draft before it ships, when auditing copy for voice consistency and terminology, or when screening for unsubstantiated claims, missing disclaimers, and other legal flags.
argument-hint: "<content to review>"
---

# Brand Review

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Review marketing content against brand voice, style guidelines, and messaging standards. Flag deviations and provide specific improvement suggestions.

## Trigger

User runs `/brand-review` or asks to review, check, or audit content against brand guidelines.

## Inputs

1. **Content to review** — accept content in any of these forms:
   - Pasted directly into the conversation
   - A file path or ~~knowledge base reference (e.g. Notion page, shared doc)
   - A URL to a published page
   - Multiple pieces for batch review

2. **Brand guidelines source** (determined automatically):
   - If a brand style guide is configured in local settings, use it automatically
   - If not configured, ask: "Do you have a brand style guide or voice guidelines I should review against? You can paste them, share a file, or describe your brand voice. Otherwise, I'll do a general review for clarity, consistency, and professionalism."

## Review Process

### With Brand Guidelines Configured

Evaluate the content against each of these dimensions:

#### Voice and Tone
- Does the content match the defined brand voice attributes?
- Is the tone appropriate for the content type and audience?
- Are there shifts in voice that feel inconsistent?
- Flag specific sentences or phrases that deviate with an explanation of why

#### Terminology and Language
- Are preferred brand terms used correctly?
- Are any "avoid" terms or phrases present?
- Is jargon level appropriate for the target audience?
- Are product names, feature names, and branded terms used correctly (capitalization, formatting)?

#### Messaging Pillars
- Does the content align with defined messaging pillars or value propositions?
- Are claims consistent with approved messaging?
- Is the content reinforcing or contradicting brand positioning?

#### Style Guide Compliance
- Grammar and punctuation per style guide (e.g., Oxford comma, title case vs. sentence case)
- Formatting conventions (headers, lists, emphasis)
- Number formatting, date formatting
- Acronym usage (defined on first use?)

### Without Brand Guidelines (Generic Review)

Evaluate the content for:

#### Clarity
- Is the main message clear within the first paragraph?
- Are sentences concise and easy to understand?
- Is the structure logical and easy to follow?
- Are there ambiguous statements or unclear references?

#### Consistency
- Is the tone consistent throughout?
- Are terms used consistently (no switching between synonyms for the same concept)?
- Is formatting consistent (headers, lists, capitalization)?

#### Professionalism
- Is the content free of typos, grammatical errors, and awkward phrasing?
- Is the tone appropriate for the intended audience?
- Are claims supported or substantiated?

### Legal and Compliance Flags (Always Checked)

Regardless of whether brand guidelines are configured, flag:
- **Unsubstantiated claims** — superlatives ("best", "fastest", "only") without evidence or qualification
- **Missing disclaimers** — financial claims, health claims, or guarantees that may need legal disclaimers
- **Comparative claims** — comparisons to competitors that could be challenged
- **Regulatory language** — content that may need compliance review (financial services, healthcare, etc.)
- **Testimonial issues** — quotes or endorsements without attribution or disclosure
- **Copyright concerns** — content that appears to be closely paraphrased from other sources

## Brand Voice Reference

Use these frameworks to evaluate content against brand standards or to help the user document their brand voice.

### Brand Voice Documentation Framework

A complete brand voice document should cover these areas:

1. **Brand Personality** — Define the brand as if it were a person. Example: "If our brand were a person, they would be a knowledgeable colleague who explains complex things simply, celebrates your wins genuinely, and never talks down to you."
2. **Voice Attributes** — 3-5 attributes that define how the brand communicates, each defined with what it means in practice, what it does NOT mean (to prevent misinterpretation), and an example.
3. **Audience Awareness** — Who the brand is speaking to (primary and secondary), what they care about, their level of expertise, and how they expect to be addressed.
4. **Core Messaging Pillars** — 3-5 key themes the brand consistently communicates, the hierarchy of these messages, and how each pillar connects to audience needs.
5. **Tone Spectrum** — How the voice adapts across contexts while remaining recognizably the same brand.
6. **Style Rules** — Specific grammar, formatting, and language rules.
7. **Terminology** — Preferred and avoided terms.

### Voice Attribute Spectrums

When defining or evaluating brand voice, position attributes on a spectrum:

| Spectrum | One End | Other End |
|----------|---------|-----------|
| Formality | Formal, institutional | Casual, conversational |
| Authority | Expert, authoritative | Peer-level, collaborative |
| Emotion | Warm, empathetic | Direct, matter-of-fact |
| Complexity | Technical, precise | Simple, accessible |
| Energy | Bold, energetic | Calm, measured |
| Humor | Playful, witty | Serious, earnest |
| Innovation | Cutting-edge, forward-looking | Established, proven |

For each chosen attribute, document it in this format:

**[Attribute name]**
- **We are**: [what this means in practice]
- **We are not**: [common misinterpretation to avoid]
- **This sounds like**: [example sentence demonstrating the attribute]
- **This does NOT sound like**: [example sentence violating the attribute]

Example:

**Approachable**
- **We are**: friendly, clear, jargon-free, welcoming to beginners and experts alike
- **We are not**: dumbed-down, overly casual, or lacking substance
- **This sounds like**: "Here's how to get started — it takes about five minutes."
- **This does NOT sound like**: "Yo! This is super easy, even a noob can do it lol."

### Tone Adaptation Across Channels and Contexts

The brand voice stays consistent, but tone adapts to context. Tone is the emotional inflection applied to the voice.

#### Tone by Channel

| Channel | Tone Adaptation | Example |
|---------|----------------|---------|
| Blog | Informative, conversational, educational | "Let's walk through how this works and why it matters for your team." |
| Social media (LinkedIn) | Professional, thought-provoking, concise | "Three things we learned from running 50 campaigns this quarter." |
| Social media (Twitter/X) | Punchy, direct, sometimes witty | "Your landing page has 3 seconds. Make them count." |
| Email marketing | Personal, helpful, action-oriented | "We put together something we think you'll find useful." |
| Sales collateral | Confident, benefit-driven, specific | "Teams using our platform reduce reporting time by 40%." |
| Support/Help docs | Clear, patient, step-by-step | "If you see this error, here's how to fix it." |
| Press release | Formal, factual, newsworthy | "The company today announced the launch of..." |
| Error messages | Empathetic, helpful, blame-free | "Something went wrong on our end. We're looking into it." |

#### Tone by Situation

| Situation | Tone Adaptation |
|-----------|----------------|
| Product launch | Excited, confident, forward-looking |
| Incident or outage | Transparent, empathetic, accountable |
| Customer success story | Celebratory, specific, crediting the customer |
| Thought leadership | Authoritative, nuanced, evidence-based |
| Onboarding | Welcoming, encouraging, clear |
| Bad news (price increase, deprecation) | Honest, respectful, solution-oriented |
| Competitive comparison | Confident but fair, fact-based, not disparaging |

#### Tone Adaptation Rule
The voice attributes remain fixed. Tone dials them up or down based on context. For example, if a brand is "bold and warm":
- In a product launch, dial up boldness
- In an incident response, dial up warmth
- Neither attribute disappears; the balance shifts

### Style Guide Enforcement

#### Grammar and Mechanics
Document and enforce these choices consistently:

| Rule | Options | Example |
|------|---------|---------|
| Oxford comma | Yes / No | "fast, reliable, and secure" vs. "fast, reliable and secure" |
| Sentence case vs. title case (headings) | Sentence / Title | "How to get started" vs. "How to Get Started" |
| Contractions | Use / Avoid | "we're" vs. "we are" |
| Em dash spacing | No spaces / Spaces | "this—and more" vs. "this — and more" |
| Numbers | Spell out 1-9, numerals 10+ / Always numerals | "five features" vs. "5 features" |
| Percent | % / percent | "50%" vs. "50 percent" |
| Date format | Month DD, YYYY / DD/MM/YYYY / etc. | "January 15, 2025" |
| Time format | 12-hour / 24-hour | "3:00 PM" vs. "15:00" |
| Lists | Periods / No periods on fragments | "Set up your account." vs. "Set up your account" |

#### Formatting Conventions
- Heading hierarchy (when to use H1, H2, H3)
- Bold and italic usage (bold for emphasis, italic for titles/terms)
- Link text (descriptive vs. "click here" — always descriptive)
- Image alt text requirements
- Code formatting (for technical brands)
- Callout or highlight box usage

#### Punctuation and Emphasis
- Exclamation mark policy (limited use, never more than one)
- Ellipsis usage (avoid in most professional contexts)
- ALL CAPS policy (avoid; use bold for emphasis instead)
- Emoji usage by channel (professional channels: minimal or none; social: where appropriate)

### Terminology Management

#### Preferred Terms

Maintain a list of preferred terms and their incorrect alternatives:

| Use This | Not This | Notes |
|----------|----------|-------|
| sign up (verb) | signup (verb) | "signup" is the noun form |
| log in (verb) | login (verb) | "login" is the noun/adjective form |
| set up (verb) | setup (verb) | "setup" is the noun/adjective form |
| email | e-mail | No hyphen |
| website | web site | One word |
| data is (singular) | data are | Unless the publication requires plural |

#### Product and Feature Names
- Official capitalization for product names
- When to use the full product name vs. shorthand
- Whether to use "the" before product names
- How to handle versioning in copy
- Trademark and registration symbols (when required and when to omit)

#### Inclusive Language
- Use gender-neutral language (they/them for unknown individuals)
- Avoid ableist language ("crazy", "blind spot", "lame")
- Use person-first language where appropriate
- Avoid culturally specific idioms that may not translate
- Use "simple" or "straightforward" instead of "easy" (what is easy varies by person)

#### Industry Jargon Management
- Define which technical terms the audience understands without explanation
- List jargon that should always be defined or replaced with plain language
- Specify which acronyms need to be spelled out on first use
- Audience-specific glossary for terms that mean different things to different readers

#### Competitor and Category Terms
- How to refer to your product category (use your preferred framing)
- How to refer to competitors (by name or generically)
- Terms competitors have coined that you should avoid (to prevent reinforcing their positioning)
- Your preferred differentiation language

## Output Format

Present the review as:

### Summary
- Overall assessment: how well the content aligns with brand standards (or general quality)
- 1-2 sentence summary of the biggest strengths
- 1-2 sentence summary of the most important improvements

### Detailed Findings

For each issue found, provide:

| Issue | Location | Severity | Suggestion |
|-------|----------|----------|------------|

Where severity is:
- **High** — contradicts brand voice, contains compliance risk, or significantly undermines messaging
- **Medium** — inconsistent with guidelines but not damaging
- **Low** — minor style or preference issue

### Revised Sections

For the top 3-5 highest-severity issues, provide a before/after showing the original text and a suggested revision.

### Legal/Compliance Flags

List any legal or compliance concerns separately with recommended actions.

## After Review

Ask: "Would you like me to:
- Revise the full content with these suggestions applied?
- Focus on fixing just the high-severity issues?
- Review additional content against the same guidelines?
- Help you document your brand voice for future reviews?"
````

</details>
