# 検索エンジン最適化を点検する

[総合目次](../../../README.md) ｜ [マーケティング](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/marketing/skills/seo-audit/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`marketing/skills/seo-audit/SKILL.md`

## 定義情報

- 登録名　`seo-audit`
- 用途　包括的なSEO監査を実行 — キーワード調査、オンページ分析、コンテンツギャップ、技術的なチェック、競合他社の比較。 キーワード機会やコンテンツのギャップを自分で見つけたときにサイトのSEOの状態を評価するとき、または優先アクションプランが必要な場合は、短期間で効果を得られる施策と戦略的な投資に分割します。
- 引数の例　「 `<url or topic>` [監査タイプ]」


# /seo-audit

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

ウェブサイトのSEOの状態、研究キーワード機会を監査し、コンテンツギャップを特定し、競合他社とのベンチマークを識別します。 優先アクションプランをマーケターがすぐに実行できます。

## トリガー

ユーザーは`/seo-audit`を実行するか、SEO監査、キーワード調査、コンテンツギャップ分析、技術的なSEOチェック、または競合他社のSEO比較を求める。

## 入力項目

利用者から次のものを収集します。提供されていない方は、事前にお問い合わせください。

1. **URL またはドメイン** — キーワードリサーチモードで実行する場合、サイトを監査する、またはトピック/キーワード

2. **監査タイプ** — の 1 つ:
   - **完全なサイト監査** — 下記のすべてのセクションをカバーするエンドツーエンドのSEOレビュー
   - **キーワード研究** — トピックやドメインのキーワード機会を特定する
   - **コンテンツギャップ解析** — 競合他社がランクを探し、そうしない
   - **技術的なSEOチェック** — 這い、スピード、構造データ、インフラの問題
   - **競合他社SEOの比較** — 特定の競合他社に対してヘッドツーヘッドSEOのベンチマーキング

   指定しない場合は、デフォルトは**完全なサイト監査**になります。

3. **ターゲットキーワードやトピック**(オプション) — 特定のキーワードは、既にターゲットを絞っているか、ランク付けしたい

4. **競技者**(オプション) — ドメインまたは企業と対比比較します。提供されていない場合、監査タイプは競合データを必要としますが、Web検索を使用して、ユーザーのドメインおよびキーワードスペースに基づいて2-3の競合者を特定できます。

## プロセス

### 1. キーワード研究

ユーザーのドメイン、トピック、またはターゲットキーワードに関する研究キーワード。

**~~SEO ツールが接続されている場合:**
- キーワードデータ、検索ボリューム、キーワード難易度スコア、ランキング位置を自動的に引きます
- キーワードを識別する 現在、サイトのランクとそれが地面を獲得または失う場所

**〜~~~製品分析が接続されている場合:**
- 実際の有機トラフィックデータを使用して、クロスリファレンスキーワードターゲットをターゲットにし、どのキーワードが訪問や変換を駆動しているか検証します。

**ツールが接続されていない場合:**
- キーワードの風景を研究するためにウェブ検索を使用して
- 注:「より正確なボリュームと難易度データについては、AhrefsやSemrushなどのSEOツールをMCP経由で接続します。 監査は、ランキングデータを自動で入力します。」

各キーワードの機会について、評価して下さい:
- **プライマリキーワード** — ユーザーの製品やサービスに直接結び付けられた、高い意図的な用語
- **二次キーワード** — 用語集とバリエーションの支持
- **ボリューム信号を検索** — 利用可能なデータに基づく相対的な要求(高、中低)
- **キーワードの難易度** — 用語の競争がいかに(簡単で、中程度、硬い)
- **ロングテールの機会** — 明確な意図で、特定の、低競争のフレーズ
- **質問ベースのキーワード** — 「how to」、「what is」、 「why do」の質問をミラーリングする 人 また結果を求める
- **意図的な分類** — 情報、ナビゲーション、コマーシャル、取引

### 2. オンページSEO監査

各主要ページ(ホームページ、トップランディングページ、最近のブログ投稿)については、以下のとおりです。

- **タイトルタグ** — 50-60文字以内に、現在、ユニークで、対象キーワードを含む
- **メタの説明** — 150-160 文字以内に、現在、説得力のある行動を呼びます。
- **H1タグ** — ページの1つに、プライマリキーワードが含まれている
- **H2/H3構造** — 論理階層は、自然が持つ二次キーワードを使用します。
- **キーワードの使用方法** — 第一次キーワードは、自然に全体的に使用し、過延化されていない最初の100語で表示されます。
- **内部リンク** — 関連するコンテンツ、特定された孤児のページへのリンク、アンカーテキストは記述的です
- **画像altテキスト** — すべての画像は、関連する場所を含む記述的alt属性、キーワードを持っています
- **URL構造** — きれいで読みやすく、キーワード、過度なパラメーターや深さは含まれません。

### 3. コンテンツギャップ分析

ユーザーのコンテンツ戦略から欠落しているものを識別します。

- **競合他社のトピックカバレッジ** — トピックとキーワードの競合他社が、ユーザーのサイトがカバーされていないことについてランク付け
- **コンテンツの新鮮さ** — 12ヶ月以上更新されていないページ、ランキングが敗れている可能性があります。
- **コンテンツの縮小** — ランクに不十分な深さを持つページ (情報クエリの300ワード未満、物質を欠く)
- **コンテンツタイプを欠損** — 競合他社が使用しない(ガイド、比較ページ、用語集、ツール、テンプレート)
- **漏斗のギャップ** — 特定のバイヤーの旅行ステージで欠落したコンテンツ(意識、考察、決定)
- **トピッククラスター** — コンテンツをサポートして柱ページを作成する機会

### 4. 技術的なSEOのチェックリスト

クロルアビリティとランキングに影響を及ぼす技術的基盤を評価します。

- **ページの速度** — 遅いページを特定し、原因(画像の大きい、レンダリングブロックスクリプト、過度のリダイレクト)
- **モバイルフレンドリー** — レスポンシブデザイン、ターゲットをタップし、フォントサイズ、ビューポート設定
- **構造データ** — スキーマのマークアップ(FAQ、HowTo、製品、記事、組織、パン粉)の機会
- **引火性** — robots.txt の設定、XMLサイトマップのプレゼンスと精度、キャノンタグ、noindex/nofollow の使用
- **壊れたリンク** — 社内外404s、リダイレクトチェーン
- **HTTPS** — 安全な接続、混在するコンテンツの問題
- **コアWebバイタル信号** — LCP、FID/INP、CLS インジケーターは、保存可能なページ動作に基づいて
- **インデックス** — インデックス化すべきページではなく、コンテンツリスクを複製する

### 5. 競争SEOの比較

各競合他社に比べ、比較します。

- **キーワードの重複** — キーワードは、サイトがランク付けする場所と各サイトが上位にランク付けされる場所
- **キーワードギャップ** — 競合者がそのユーザーに対してランク付けされていないこと
- **ドメイン権限信号** — バックリンクプロファイル、参照ドメイン、コンテンツの深さに基づいて相対的なサイト強度
- **コンテンツの深さ** — 平均コンテンツの長さ、トピックカバレッジの繁殖、出版頻度
- **バックリンクプロファイルの観察** — 競合他社にリンクするサイトの種類、リンク価値のあるコンテンツ
- **SERP 機能所有権** — 注目のスニペット、人また尋ねる、イメージ パック、またはナレッジ パネルで表示される競合他社
- **技術的な利点** — サイトの速度の違い、モバイル体験、構造データ利用

## 出力

### エグゼクティブ・サマリー

全体的にSEOの状態の3-5文要と開きます。ハイライト:
- 現場の最大の強み
- 一番インパクトのある3つの優先順位
- 全体的な評価:強力な基盤、仕事、または重要な問題を必要とします

### キーワードの機会テーブル

| キーワード | ファースト. 難易度 | 機会スコア | 最新ランキング | おすすめ | 推奨コンテンツタイプ |
|---------|----------------|-------------------|-----------------|--------|--------------------------|

意見スコア:検索の需要、難しさ、およびユーザーのビジネスへの関連性の組み合わせに基づいて、高、中、または低。

機会スコアでソートされた15-25キーワードの機会を含める。

### オンページの問題表

| ページの先頭へ | 問題 | 重症度 | 推奨の修正 |
|------|-------|----------|-----------------|

重症度レベル:
- **重要なポイント** — ランキングを直接傷つけたり、インデックスの防止
- **グレード** — SEO のパフォーマンスに大きな影響
- **メディス** — 最善の慣行違反、適度な影響
- **低いです** — マイナーな最適化機会

### コンテンツギャップの推奨事項

特定した各コンテンツのギャップについては、以下を提供します。
- **トピックまたはキーワード** ターゲットへ
- **重要な理由** — 検索の需要, 競合のカバレッジ, 漏斗の段階
- **推奨フォーマット** — ブログ投稿、ランディングページ、ガイド、比較ページなど
- **優先度** — 高、中、低
- **想定される努力** — 短期間で効果を得られる施策(1-2時間)、適度な(半日)、相当(複数日)

### 技術的なSEOチェックリスト

| チェック | 状態 | 詳細 |
|-------|--------|---------|

ステータス: パス、失敗、または警告。

### 比較比較の概要

| 寸法: | サイトについて | 競争者 A | 競争者B | 受賞作品 |
|-----------|-----------|--------------|--------------|--------|

キーワードカウント、コンテンツの深さ、出版頻度、バックリンク信号、テクニカルスコア、SERP機能の存在のための行を含める。

### 優先アクションプラン

推奨事項を2つのカテゴリに分割します。

**短期間で効果を得られる施策ズ(今週の):**
- 2時間以内に服用し、即時の影響を受ける行動
- 例: タイトルタグを修正し、メタの説明を追加し、壊れたリンクを修正し、altテキストを追加します。

**戦略的投資(この四半期の計画):**
- さらなる努力が必要な行動が長期成長を促す
- 例:トピッククラスターの構築、柱ページの作成、リンク構築キャンペーンの立ち上げ、オーバーホールサイト構造の確立

各アクション項目には、以下が含まれます。
- 何をするか(特異的およびコンクリート)
- 期待される影響(高い、中型、低い)
- 努力の見積もり
- 依存関係(もしあれば)

## フォローアップ

オーディションを提示した後、次の質問にしてください。

「こんな感じでいいの?」
- コンテンツのドラフトは、トップキーワードの機会のための簡単なこと?
- キーワードタグとメタの記述を最適化して、キーページを作成できますか?
- ギャップ分析に基づいてコンテンツカレンダーを作成できますか?
- 監査の特定のセクションに深くダイブしますか?
- 異なる競合他社やドメインの分析を同じか実行しますか?

---

<details>
<summary>原文を開く</summary>

````text
---
name: seo-audit
description: Run a comprehensive SEO audit — keyword research, on-page analysis, content gaps, technical checks, and competitor comparison. Use when assessing a site's SEO health, when finding keyword opportunities and content gaps competitors own, or when you need a prioritized action plan split into quick wins and strategic investments.
argument-hint: "<url or topic> [audit type]"
---

# /seo-audit

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Audit a website's SEO health, research keyword opportunities, identify content gaps, and benchmark against competitors. Produces a prioritized action plan a marketer can execute immediately.

## Trigger

User runs `/seo-audit` or asks for an SEO audit, keyword research, content gap analysis, technical SEO check, or competitor SEO comparison.

## Inputs

Gather the following from the user. If not provided, ask before proceeding:

1. **URL or domain** — the site to audit, or a topic/keyword if running in keyword research mode

2. **Audit type** — one of:
   - **Full site audit** — end-to-end SEO review covering all sections below
   - **Keyword research** — identify keyword opportunities for a topic or domain
   - **Content gap analysis** — find topics competitors rank for that you don't
   - **Technical SEO check** — crawlability, speed, structured data, and infrastructure issues
   - **Competitor SEO comparison** — head-to-head SEO benchmarking against specific competitors

   If not specified, default to **full site audit**.

3. **Target keywords or topics** (optional) — specific keywords the user is already targeting or wants to rank for

4. **Competitors** (optional) — domains or companies to compare against. If not provided and the audit type requires competitor data, use web search to identify 2-3 likely competitors based on the user's domain and keyword space.

## Process

### 1. Keyword Research

Research keywords related to the user's domain, topic, or target keywords.

**If ~~SEO tools are connected:**
- Pull keyword data, search volume, keyword difficulty scores, and ranking positions automatically
- Identify keywords the site currently ranks for and where it's gaining or losing ground

**If ~~product analytics are connected:**
- Cross-reference keyword targets with actual organic traffic data to validate which keywords are driving visits and conversions

**If tools are not connected:**
- Use web search to research the keyword landscape
- Note: "For more precise volume and difficulty data, connect an SEO tool like Ahrefs or Semrush via MCP. The audit will auto-populate with ranking data."

For each keyword opportunity, assess:
- **Primary keywords** — high-intent terms directly tied to the user's product or service
- **Secondary keywords** — supporting terms and variations
- **Search volume signals** — relative demand (high, medium, low) based on available data
- **Keyword difficulty** — how competitive the term is (easy, moderate, hard)
- **Long-tail opportunities** — specific, lower-competition phrases with clear intent
- **Question-based keywords** — "how to", "what is", "why does" queries that mirror People Also Ask results
- **Intent classification** — informational, navigational, commercial, or transactional

### 2. On-Page SEO Audit

For each key page (homepage, top landing pages, recent blog posts), evaluate:

- **Title tags** — present, unique, within 50-60 characters, includes target keyword
- **Meta descriptions** — present, compelling, within 150-160 characters, includes a call to action
- **H1 tags** — exactly one per page, includes primary keyword
- **H2/H3 structure** — logical hierarchy, uses secondary keywords where natural
- **Keyword usage** — primary keyword appears in the first 100 words, used naturally throughout, not over-stuffed
- **Internal linking** — pages link to related content, orphan pages identified, anchor text is descriptive
- **Image alt text** — all images have descriptive alt attributes, keywords included where relevant
- **URL structure** — clean, readable, includes keywords, no excessive parameters or depth

### 3. Content Gap Analysis

Identify what's missing from the user's content strategy:

- **Competitor topic coverage** — topics and keywords competitors rank for that the user's site does not cover
- **Content freshness** — pages that haven't been updated in 12+ months and may be losing rankings
- **Thin content** — pages with insufficient depth to rank (under 300 words for informational queries, lacking substance)
- **Missing content types** — formats competitors use that the user doesn't (guides, comparison pages, glossaries, tools, templates)
- **Funnel gaps** — missing content at specific buyer journey stages (awareness, consideration, decision)
- **Topic clusters** — opportunities to build pillar pages with supporting content

### 4. Technical SEO Checklist

Evaluate technical foundations that affect crawlability and rankings:

- **Page speed** — identify slow-loading pages and likely causes (large images, render-blocking scripts, excessive redirects)
- **Mobile-friendliness** — responsive design, tap targets, font sizes, viewport configuration
- **Structured data** — opportunities for schema markup (FAQ, HowTo, Product, Article, Organization, Breadcrumb)
- **Crawlability** — robots.txt configuration, XML sitemap presence and accuracy, canonical tags, noindex/nofollow usage
- **Broken links** — internal and external 404s, redirect chains
- **HTTPS** — secure connection, mixed content issues
- **Core Web Vitals signals** — LCP, FID/INP, CLS indicators based on observable page behavior
- **Indexation** — pages that should be indexed but may not be, duplicate content risks

### 5. Competitor SEO Comparison

For each competitor, compare:

- **Keyword overlap** — keywords both sites rank for, and where each site ranks higher
- **Keyword gaps** — terms the competitor ranks for that the user does not
- **Domain authority signals** — relative site strength based on backlink profiles, referring domains, and content depth
- **Content depth** — average content length, topic coverage breadth, publishing frequency
- **Backlink profile observations** — types of sites linking to competitors, link-worthy content they've produced
- **SERP feature ownership** — which competitor appears in featured snippets, People Also Ask, image packs, or knowledge panels
- **Technical advantages** — site speed differences, mobile experience, structured data usage

## Output

### Executive Summary

Open with a 3-5 sentence summary of overall SEO health. Highlight:
- The site's biggest strength
- The top 3 priorities that will have the most impact
- An overall assessment: strong foundation, needs work, or critical issues

### Keyword Opportunity Table

| Keyword | Est. Difficulty | Opportunity Score | Current Ranking | Intent | Recommended Content Type |
|---------|----------------|-------------------|-----------------|--------|--------------------------|

Opportunity score: high, medium, or low — based on the combination of search demand, difficulty, and relevance to the user's business.

Include 15-25 keyword opportunities, sorted by opportunity score.

### On-Page Issues Table

| Page | Issue | Severity | Recommended Fix |
|------|-------|----------|-----------------|

Severity levels:
- **Critical** — directly hurting rankings or preventing indexation
- **High** — significant impact on SEO performance
- **Medium** — best practice violation, moderate impact
- **Low** — minor optimization opportunity

### Content Gap Recommendations

For each content gap identified, provide:
- **Topic or keyword** to target
- **Why it matters** — search demand, competitor coverage, funnel stage
- **Recommended format** — blog post, landing page, guide, comparison page, etc.
- **Priority** — high, medium, or low
- **Estimated effort** — quick win (1-2 hours), moderate (half day), substantial (multi-day)

### Technical SEO Checklist

| Check | Status | Details |
|-------|--------|---------|

Status: Pass, Fail, or Warning.

### Competitor Comparison Summary

| Dimension | Your Site | Competitor A | Competitor B | Winner |
|-----------|-----------|--------------|--------------|--------|

Include rows for: keyword count, content depth, publishing frequency, backlink signals, technical score, SERP feature presence.

### Prioritized Action Plan

Split recommendations into two categories:

**Quick Wins (do this week):**
- Actions that take under 2 hours and have immediate impact
- Examples: fix title tags, add meta descriptions, fix broken links, add alt text

**Strategic Investments (plan for this quarter):**
- Actions that require more effort but drive long-term growth
- Examples: build a topic cluster, create a pillar page, launch a link-building campaign, overhaul site structure

For each action item, include:
- What to do (specific and concrete)
- Expected impact (high, medium, low)
- Effort estimate
- Dependencies (if any)

## Follow-Up

After presenting the audit, ask:

"Would you like me to:
- Draft content briefs for the top keyword opportunities?
- Create optimized title tags and meta descriptions for your key pages?
- Build a content calendar based on the gap analysis?
- Dive deeper into any specific section of the audit?
- Run this same analysis for a different competitor or domain?"
````

</details>
