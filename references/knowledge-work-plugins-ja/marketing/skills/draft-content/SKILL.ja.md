# 原稿の下書きを作る

[総合目次](../../../README.md) ｜ [マーケティング](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/marketing/skills/draft-content/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`marketing/skills/draft-content/SKILL.md`

## 定義情報

- 登録名　`draft-content`
- 用途　ドラフトブログ投稿、ソーシャルメディア、電子メールニュースレター、ランディングページ、プレスリリース、およびチャンネル固有のフォーマットとSEOの推奨事項に関するケーススタディ。 見出しまたはサブラインオプションが必要な場合、または特定のプラットフォーム、オーディエンス、ブランドボイスのためのメッセージを調整するときに、マーケティングコンテンツを書くときに使用します。
- 引数の例　"<content type and topic>"


# ドラフトコンテンツ

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

特定のコンテンツタイプ、オーディエンス、ブランドボイスに合わせてマーケティングコンテンツの草案を生成します。

## トリガー

ユーザが実行する `/draft-content` マーケティングコンテンツの草案、書き出し、作成を依頼する。

## 入力項目

利用者から次のものを収集します。提供されていない方は、事前にお問い合わせください。

1. **コンテンツタイプ** — の 1 つ:
   - ブログ投稿
   - ソーシャルメディア投稿(プラットフォームの特定:LinkedIn、Twitter/X、Instagram、Facebook)
   - メールマガジン
   - ランドスページコピー
   - プレスリリース
   - 事例紹介

2. **トピック** — コンテンツの主題またはテーマ

3. **ターゲットオーディエンス** — 誰がこのコンテンツが(ルール、業界、シニア、痛みのポイント)

4. **重要なメッセージ** — 2-4 の主なポイントまたは通信のテイクアウト

5. **トーン** — 例、権威ある会話、インスピレーション、技術、ウィティ(ブランドボイスの設定の場合)

6. **長谷 正** — ターゲットワードカウントまたはフォーマット制約(例:「1000単語」、「280文字」、「3段落」)

## ブランドボイス

- ローカル設定ファイルでユーザーがブランドボイスを設定している場合、自動的に適用します。ブランドボイスの設定が適用されるユーザーを入力します。
- ブランドボイスが設定されていない場合は、「あなたが私に従うためにあなたが望むブランドボイスガイドラインを持っているか? そうでない場合は、私はニュートラルプロフェッショナルトーンを使用します。」
- 指定されたトーンを、草案全体で一貫して適用します。

## 型別コンテンツ生成

### ブログ投稿
- 見出しの入力(2-3オプション)
- ホック(探求、統計的、大胆な声明、または物語)の紹介
- 3-5 は記述的なサブヘッディングとセクションを整理しました
- 各セクションでポイント、例、データ参照をサポート
- 行動への明確な呼び出しによる結論
- SEOの考慮事項: プライマリキーワードを提案し、見出しと最初の段落に含める、サブヘッディングで関連するキーワードを使用する

### ソーシャルメディア投稿
- プラットフォームの適切な形式と長さ
- 第一線のホック
- ハッシュタグの提案(3-5関連ハッシュタグ)
- アクションまたはエンゲージメントプロンプトへのコール
- キャラクターの使い方は、ブランドやプラットフォームに適しています。
- LinkedIn: プロフェッショナルなフラミング、読みやすくするための段落が破綻します
- Twitter/X: 簡潔でパンチング、キャラクターの制限
- Instagramの場合:ビジュアルファースト言語、ストーリー主導、ハッシュタグブロック

### メールマガジン
- 対象線(2-3オプションを2～3種類追加)
- テキストのプレビュー
- ご挨拶
- クリア階層のボディセクション
- アクションボタンテキストへの呼び出し
- サインオフ
- メモのリマインダーを購読解除

### ページのコピーを埋め込む
- 見出しとサブヘッドライン
- ヒーローセクションコピー
- 価値提案(有益主導の弾丸またはセクション)
- 社会的証拠プレースホルダ(仮説または統計配置)
- プライマリおよび二次CTA
- よくある質問 セクションの提案
- SEO:メタタイトルとメタ説明の提案

### プレスリリース
- プレスリリース規約のフォローをフォローするヘッドライン
- 日程表と場所
- リード段落(誰、いつ、なぜ)
- 支持の引用符(provideプレースホルダーの指導)
- 会社のボイラープレートのプレースホルダー
- メディアコンタクトプレースホルダー
- 標準プレスリリースフォーマット

### 事例紹介
- タイトルは結果の強調
- 顧客概要(業界、規模、課題)
- チャレンジセクション
- ソリューションセクション(実装されたもの)
- メトリックを持つ結果セクション(データに対するユーザのプロンプト)
- 顧客の引用のプレースホルダー
- 行動を呼び出す

## SEOの検討(Webコンテンツ用)

ブログ投稿、ランディングページ、その他のウェブ・ファーシングコンテンツの場合:
- トピックに基づいてプライマリキーワードを提案する
- キーワード配置を推奨:見出し、最初の段落、サブヘッディング、メタの説明
- 社内外のリンク機会を提案
- メタの説明を返し(160文字未満)
- テキストの機会をaltイメージ

## 出力

明確なフォーマットで草案を提示します。 草案の後、以下が含まれます:
- ブランドの声とトーンが適用されることに関する簡単なメモ
- SEOの推奨事項(Webコンテンツ)
- 次のステップ(例:「チームにレビュー」、「顧客引用の追加」、「視覚でペア」)の提案

質問:「セクションを見直し、トーンを調整したり、異なるチャネルのバリエーションを作成したいですか?」

---

<details>
<summary>原文を開く</summary>

````text
---
name: draft-content
description: Draft blog posts, social media, email newsletters, landing pages, press releases, and case studies with channel-specific formatting and SEO recommendations. Use when writing any marketing content, when you need headline or subject line options, or when adapting a message for a specific platform, audience, and brand voice.
argument-hint: "<content type and topic>"
---

# Draft Content

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Generate marketing content drafts tailored to a specific content type, audience, and brand voice.

## Trigger

User runs `/draft-content` or asks to draft, write, or create marketing content.

## Inputs

Gather the following from the user. If not provided, ask before proceeding:

1. **Content type** — one of:
   - Blog post
   - Social media post (specify platform: LinkedIn, Twitter/X, Instagram, Facebook)
   - Email newsletter
   - Landing page copy
   - Press release
   - Case study

2. **Topic** — the subject or theme of the content

3. **Target audience** — who this content is for (role, industry, seniority, pain points)

4. **Key messages** — 2-4 main points or takeaways to communicate

5. **Tone** — e.g., authoritative, conversational, inspirational, technical, witty (optional if brand voice is configured)

6. **Length** — target word count or format constraint (e.g., "1000 words", "280 characters", "3 paragraphs")

## Brand Voice

- If the user has a brand voice configured in their local settings file, apply it automatically. Inform the user that brand voice settings are being applied.
- If no brand voice is configured, ask: "Do you have brand voice guidelines you'd like me to follow? If not, I'll use a neutral professional tone."
- Apply the specified or default tone consistently throughout the draft.

## Content Generation by Type

### Blog Post
- Engaging headline (provide 2-3 options)
- Introduction with a hook (question, statistic, bold statement, or story)
- 3-5 organized sections with descriptive subheadings
- Supporting points, examples, or data references in each section
- Conclusion with a clear call to action
- SEO considerations: suggest a primary keyword, include it in the headline and first paragraph, use related keywords in subheadings

### Social Media Post
- Platform-appropriate format and length
- Hook in the first line
- Hashtag suggestions (3-5 relevant hashtags)
- Call to action or engagement prompt
- Emoji usage appropriate to brand and platform
- If LinkedIn: professional framing, paragraph breaks for readability
- If Twitter/X: concise, punchy, within character limit
- If Instagram: visual-first language, story-driven, hashtag block

### Email Newsletter
- Subject line (provide 2-3 options with open-rate considerations)
- Preview text
- Greeting
- Body sections with clear hierarchy
- Call to action button text
- Sign-off
- Unsubscribe note reminder

### Landing Page Copy
- Headline and subheadline
- Hero section copy
- Value propositions (3-4 benefit-driven bullets or sections)
- Social proof placeholder (suggest testimonial or stat placement)
- Primary and secondary CTAs
- FAQ section suggestions
- SEO: meta title and meta description suggestions

### Press Release
- Headline following press release conventions
- Dateline and location
- Lead paragraph (who, what, when, where, why)
- Supporting quotes (provide placeholder guidance)
- Company boilerplate placeholder
- Media contact placeholder
- Standard press release formatting

### Case Study
- Title emphasizing the result
- Customer overview (industry, size, challenge)
- Challenge section
- Solution section (what was implemented)
- Results section with metrics (prompt user for data)
- Customer quote placeholder
- Call to action

## SEO Considerations (for web content)

For blog posts, landing pages, and other web-facing content:
- Suggest a primary keyword based on the topic
- Recommend keyword placement: headline, first paragraph, subheadings, meta description
- Suggest internal and external linking opportunities
- Recommend a meta description (under 160 characters)
- Note image alt text opportunities

## Output

Present the draft with clear formatting. After the draft, include:
- A brief note on what brand voice and tone were applied
- Any SEO recommendations (for web content)
- Suggestions for next steps (e.g., "Review with your team", "Add customer quotes", "Pair with a visual")

Ask: "Would you like me to revise any section, adjust the tone, or create a variation for a different channel?"
````

</details>
