# ブランドの特徴を探る

[総合目次](../../../../README.md) ｜ [ブランドの表現方針](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/brand-voice/skills/discover-brand/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/brand-voice/skills/discover-brand/SKILL.md`

## 定義情報

- 登録名　`discover-brand`
用途
  社内にブランドの素材を自動で発見する技術が、
  プラットフォーム(Notion、Confluence、Google Drive、Box、SharePoint、Figma、Gong、Granola、Slack)。
  ユーザーが「ブランド素材をディスカバー」に依頼したときに使用すべきです。
  「ブランド文書の検索」、「ブランドガイドラインの検索」、「オーディオブランドコンテンツ」、
  「ブランド素材が持つもの」、「スタイルガイド」、「ブランドドキュメント」の検索、
  「スタイルガイド」、「ブランドボイスを隠す」、「ブランドコンテンツ監査」
  または「ブランド資産」を検索します。


# ブランドディスカバリー

企業プラットフォーム全体でブランドの素材の自律的な発見をオーケストします。このスキルは、発見ブランドエージェントが接続されたプラットフォーム(Notion、Confluence、Google Drive、Box、Microsoft 365、Figma、Gong、Granola、Slack)、トリエージソースを調整し、オープンな質問で構造化されたディスカバリーレポートを作成します。

## ディスカバリーワークフロー

### 0. ユーザがオリエントする

開始する前に、ユーザーが何を期待するのかを分かりやすく説明します。

「ブランド発見の仕組み」

1. **おすすめ商品** — スタイルガイド、ピッチデッキ、テンプレート、トランスクリプトなど、ブランド関連資料のコネクテッドプラットフォーム(Notion、Google Drive、Slackなど)を検索します。
2. **アナレイズ** — 私は見つけたものを分類し、ランク付けし、最高のソースを引っ張り、私が見つけたもの、どんな矛盾、そして質問を開くと発見レポートを生成します。
3. **ガイドラインの生成** — レポートを見直したら、結果から構造化されたブランドボイスガイドラインのドキュメントを生成できます。
4. **保存する** — ガイドラインは保存されます `.claude/brand-voice-guidelines.md` 作業フォルダに承認したら、そのステップまで何も書かれていません。

プラットフォームが接続されているかに応じて、検索は通常数分かかります。 準備は開始しますか?

続行する前に確認するユーザを待ってください。もし、プロセスに関する質問がある場合は、まず回答してください。

### 1. 設定をチェック

存在する場合は、`.claude/brand-voice.local.md` をお読みください。 抽出:
- 社名
- どのプラットフォームが有効になっているか(ノクション、コンフルエンス、Googleドライブ、ボックス、マイクロソフト365、フィグマ、ゴン、グラノーラ、Slack)
- 深さの好みを捜して下さい(標準的か深く)
- 最高の源の限界
- 「金ブランド素材」に登録された、既知のブランド素材の産地

設定ファイルが存在しない場合は、接続されたプラットフォームと標準検索深さを全て使用してください。

### 2. プラットホームの適用範囲を検証して下さい

スコープを確認する前に、どのプラットフォームが実際に接続されているかを確認し、それらを分類します。

**ドキュメントプラットフォーム**(ブランドガイドライン、スタイルガイド、テンプレート、デッキのライブ)
- ノクション、コンフルエンス、Googleドライブ、ボックス、Microsoft 365(SharePoint/OneDrive)

**補足プラットフォーム**(パターンは、ブランドドキュメントが保存されていない場合)
- Slack, Gong, Granola, Figma

ルールを適用します。

1. **ゼロのドキュメントプラットフォームが接続されている場合** : **ストップ。** ユーザに伝えます: 「あなたは、接続されている任意の文書ストレージプラットフォームを持っていません (Googleドライブ, シェアポイント, ノーション, 機密性, またはボックス). ブランドガイドラインやスタイルガイドは、ほとんどこれらのいずれかに住んでいるほぼ常に. 発見を実行する前に少なくとも1つを接続してください. Gong/Granola/Slack トランスクリプトは、貴重なサプリメントですが、正式なブランド文書を含むには違います。」

2. **Googleドライブなし、Microsoft 365なしのボックス** : **ウォーン** (しかし、続行): "Googleドライブ、SharePoint、Box) は接続されています。ブランド文書は頻繁にこれらのプラットフォームに住んでいます。ディスカバリーは [接続されたプラットフォーム] で進行しますが、結果は重要なギャップを持つ可能性があります。 Google Drive または SharePoint を接続することを検討してください。

3. **1つのプラットフォームの合計が接続されている場合** : **ウォーン** (しかし、続行): "唯一の[プラットフォーム]が接続されています。 ディスカバリーは、2 +プラットフォームでクロスソース検証のために最善を尽くします。 1つのプラットフォームからの結果は、自信のスコアが低下します。"

### 3. 利用者のスコープの確認

発見を開始する前に、以下を確認してください。
- 検索するプラットフォーム(デフォルト:すべての接続)
- 会話トランスクリプト(Gong、Granola)や文書だけを含むかどうか
- 既知の拠点を優先的に

アンケートではなく、この簡単な質問をしてください。

### 4. 発見ブランドエージェントへの委任

タスクツールで発見ブランドエージェントを起動します。以下を提供します:
- 会社名(設定・ユーザ入力から)
- プラットフォームの有効化
- 深さの検索
- 既知のURLや場所を最初に確認する

エージェントは4相検出アルゴリズムを自律的に実行します。
1. **広域ディスカバリー** — プラットフォーム間で並列検索
2. **ソーストリエージ** — ソースを分類し、ランク付けする
3. **ディープフェッチ** — ソースから取得および抽出
4. **ディスカバリーレポート** — オープンソースのオープンな質問で構造化

### 5. プレゼンレポート

エージェントが返ったら、レポートをユーザにまとめて表示します。
- 見つかった総情報と分析
- 発見された主ブランドの要素
- ソース間の競合
- チーム入力が必要な質問を開く

### 6. 次のステップを提供して下さい

報告書を提示した後、提供:
1. **ガイドラインを生成します。** — チェーン to `/brand-voice:generate-guidelines` 発見レポートを入力として使用
2. **まずはオープンな質問を解決する** — 生成前の高優先度質問による作業
3. **レポートの保存** — 発見レポートをノクションまたはローカルファイルとして保存する
4. **拡大検索** — 追加のプラットフォームやカバレッジが低い場合のより深いものを検索

## 質問を開く

発見エージェントが解明できない曖昧さに遭遇したときに質問を開く:
- 機密文書(例、2023スタイルガイド対2024ブランドアップデート)
- 重要なセクション(ソーシャルメディアガイドラインがなかったなど)を見逃す
- プラットフォーム全体で一貫した用語

開いた質問にはエージェントの推奨事項が含まれています。 デッドエンドではなく、「確認またはオーバーライド」という質問を提示してください。

## 他のスキルとの統合

- **ガイドラインの生成** : 発見レポートは、タスクツールを介して発見ブランドエージェントによって返されます。 ガイドライン生成技術に直接渡して、ユーザーが手動でソースを収集する必要性を交換します。
- **ブランドボイス強化** : 発見からガイドラインが生成されると、自動的に強制的に利用します。

## エラー処理

- ゼロプラットフォームが接続されている場合は、プラグインがサポートするプラットフォームと接続方法をユーザーに知らせます。
- 空の結果を検索すると、発見を「低カバレッジ」としてフラグ付けし、ユーザーが手動で文書を提供したり、プラットフォーム接続をチェックしたりするのを提案します。
- プラットフォームが接続されているが、権限エラーを返す場合、ギャップに注意して他のプラットフォームを続行してください。

## 参照ファイル

詳細な発見パターンとアルゴリズムについては、以下を参照してください。

- **`references/search-strategies.md`** — プラットフォーム固有の検索クエリ、プラットフォームによるクエリパターン、および発見カバレッジの最大化のヒント
- **`references/source-ranking.md`** — ソースカテゴリの定義、アルゴリズムの重みをランキングし、決定基準を試行する

---

<details>
<summary>原文を開く</summary>

````text
---
name: discover-brand
description: >
  This skill orchestrates autonomous discovery of brand materials across enterprise
  platforms (Notion, Confluence, Google Drive, Box, SharePoint, Figma, Gong, Granola, Slack).
  It should be used when the user asks to "discover brand materials",
  "find brand documents", "search for brand guidelines", "audit brand content",
  "what brand materials do we have", "find our style guide", "where are our brand docs",
  "do we have a style guide", "discover brand voice", "brand content audit",
  or "find brand assets".
---

# Brand Discovery

Orchestrate autonomous discovery of brand materials across enterprise platforms. This skill coordinates the discover-brand agent to search connected platforms (Notion, Confluence, Google Drive, Box, Microsoft 365, Figma, Gong, Granola, Slack), triage sources, and produce a structured discovery report with open questions.

## Discovery Workflow

### 0. Orient the User

Before starting, briefly explain what's about to happen so the user knows what to expect:

"Here's how brand discovery works:

1. **Search** — I'll search your connected platforms (Notion, Google Drive, Slack, etc.) for brand-related materials: style guides, pitch decks, templates, transcripts, and more.
2. **Analyze** — I'll categorize and rank what I find, pull the best sources, and produce a discovery report with what I found, any conflicts, and open questions.
3. **Generate guidelines** — Once you've reviewed the report, I can generate a structured brand voice guideline document from the results.
4. **Save** — Guidelines are saved to `.claude/brand-voice-guidelines.md` in your working folder once you approve them. Nothing is written until that step.

The search usually takes a few minutes depending on how many platforms are connected. Ready to get started?"

Wait for the user to confirm before proceeding. If they have questions about the process, answer them first.

### 1. Check Settings

Read `.claude/brand-voice.local.md` if it exists. Extract:
- Company name
- Which platforms are enabled (notion, confluence, google-drive, box, microsoft-365, figma, gong, granola, slack)
- Search depth preference (standard or deep)
- Max sources limit
- Any known brand material locations listed under "Known Brand Materials"

If no settings file exists, proceed with all connected platforms and standard search depth.

### 2. Validate Platform Coverage

Before confirming scope, check which platforms are actually connected and classify them:

**Document platforms** (where brand guidelines, style guides, templates, and decks live):
- Notion, Confluence, Google Drive, Box, Microsoft 365 (SharePoint/OneDrive)

**Supplementary platforms** (valuable for patterns, but not where brand docs are stored):
- Slack, Gong, Granola, Figma

Apply these rules:

1. **If zero document platforms are connected**: **Stop.** Tell the user: "You don't have any document storage platforms connected (Google Drive, SharePoint, Notion, Confluence, or Box). Brand guidelines and style guides almost always live on one of these. Please connect at least one before running discovery. Gong/Granola/Slack transcripts are valuable supplements but unlikely to contain formal brand documents."

2. **If no Google Drive AND no Microsoft 365 AND no Box**: **Warn** (but proceed): "None of your primary file storage platforms (Google Drive, SharePoint, Box) are connected. Brand documents frequently live on these platforms. Discovery will proceed with [connected platforms], but results may have significant gaps. Consider connecting Google Drive or SharePoint."

3. **If only one platform total is connected**: **Warn** (but proceed): "Only [platform] is connected. Discovery works best with 2+ platforms for cross-source validation. Results from a single platform will have lower confidence scores."

### 3. Confirm Scope with User

Before launching discovery, confirm:
- Which platforms to search (default: all connected)
- Whether to include conversation transcripts (Gong, Granola) or just documents
- Any known locations to prioritize

Keep this brief — one question, not a questionnaire.

### 4. Delegate to Discover-Brand Agent

Launch the discover-brand agent via the Task tool. Provide:
- Company name (from settings or user input)
- Enabled platforms
- Search depth
- Any known URLs or locations to check first

The agent executes the 4-phase discovery algorithm autonomously:
1. **Broad Discovery** — parallel searches across platforms
2. **Source Triage** — categorize and rank sources
3. **Deep Fetch** — retrieve and extract from top sources
4. **Discovery Report** — structured output with open questions

### 5. Present Discovery Report

When the agent returns, present the report to the user with a summary:
- Total sources found and analyzed
- Key brand elements discovered
- Any conflicts between sources
- Open questions requiring team input

### 6. Offer Next Steps

After presenting the report, offer:
1. **Generate guidelines now** — chain to `/brand-voice:generate-guidelines` using discovery report as input
2. **Resolve open questions first** — work through high-priority questions before generating
3. **Save report** — store the discovery report to Notion or as a local file
4. **Expand search** — search additional platforms or deeper if coverage is low

## Open Questions

Open questions arise when the discovery agent encounters ambiguity it cannot resolve:
- Conflicting documents (e.g., 2023 style guide vs. 2024 brand update)
- Missing critical sections (e.g., no social media guidelines found)
- Inconsistent terminology across platforms

Every open question includes an agent recommendation. Present questions as "confirm or override" — not dead ends.

## Integration with Other Skills

- **Guideline Generation**: The discovery report is returned by the discover-brand agent via the Task tool. Pass it directly to the guideline-generation skill as structured input, replacing the need for users to manually gather sources.
- **Brand Voice Enforcement**: Once guidelines are generated from discovery, enforcement uses them automatically.

## Error Handling

- If zero platforms are connected, inform the user which platforms the plugin supports and how to connect them.
- If all searches return empty results, flag the discovery as "low coverage" and suggest the user provide documents manually or check platform connections.
- If a platform is connected but returns permission errors, note the gap and continue with other platforms.

## Reference Files

For detailed discovery patterns and algorithms, consult:

- **`references/search-strategies.md`** — Platform-specific search queries, query patterns by platform, and tips for maximizing discovery coverage
- **`references/source-ranking.md`** — Source category definitions, ranking algorithm weights, and triage decision criteria
````

</details>
