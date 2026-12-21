# 表現ガイドを作る

[総合目次](../../../../README.md) ｜ [ブランドの表現方針](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/brand-voice/skills/guideline-generation/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/brand-voice/skills/guideline-generation/SKILL.md`

## 定義情報

- 登録名　`guideline-generation`
用途
  ソースからブランドボイスガイドラインを生成、作成、または構築するスキル
  素材。ユーザーが「ブランドガイドラインの生成」を要求したときに使用されるべきです、
  「スタイルガイドの作成」、「ブランドボイスの抽出」、「コールからガイドラインを作成する」
  「ブランド素材の統合」、「ブランドボイスのセールスコールを分析する」
  「ドキュメントからブランドブックをビルドする」と「音声とトーンガイドの合成」
  またはブランドの文書、トランスクリプト、またはブランドのための録音を会議のアップロード
  解析。また、ユーザーが発見レポートを持っているとき、トリガーし、
  実用的なガイドラインに変換します。


# ガイドラインの生成

ブランド文書、セールスコールトランスクリプト、ディスカバリーレポート、またはダイレクトユーザー入力のあらゆる組み合わせから包括的なLLM対応ブランドボイスガイドラインを作成します。原材料を構造化し、自信のあるスキャリングとオープンな質問で強化されたガイドラインに変えます。

## 入力項目

任意の組み合わせを受け入れる:
- **ディスカバリーレポート** 発見ブランドスキル(構造化、前職)
- **ブランド文書** 接続されたプラットフォーム(PDF、PPTX、DOCX、MD、TXT)からアップロードまたはインストール
- **会話のトランスクリプト** ゴン、グラノーラ、マニュアルのアップロード、またはノクション会議ノートから
- **ダイレクトユーザ入力** ブランドの音声と価値観について

発見レポートが提供されると、プライマリ入力として使用してください。ソースはすでにトライエージされ、ランク付けされています。必要に応じて追加の分析を補います。

## 生成ワークフロー

### 1. ソースの特定と分類

ユーザーが提供したものを決定します。ソースがない場合は、次のようになります。
- 過去の`/brand-voice:discover-brand`実行から発見レポートが存在するかどうかをチェックする
- 既知のブランド素材の場所は、チェック `.claude/brand-voice.local.md`
- 最初に実行中の発見を提案する: `/brand-voice:discover-brand`

### 2. プロセスソース

**書類の送付:** 重なる解析のために文書分析エージェントに委任。音声属性、メッセージングテーマ、用語集、トーンガイダンス、例を抽出します。

**トランスクリプトの場合:** パターン認識のための会話分析エージェントに委任。暗黙の音声属性、成功した言語パターン、コンテキストによるトーン、およびアンチパターンを抽出します。

**発見レポートのため:** 予備有利なソース、競合、ギャップを抽出します。ランクされたソースを直接使用してください。

### 3. ガイドラインに合成する

すべての検索結果を、テンプレートの`references/guideline-template.md`に従って統一されたガイドライン文書にマージします。 セクション:

**「私たちは、そうではありません」テーブル** — コアブランドアイデンティティアンカー:

| わたしたちは | わたしたちはそうではありません |
|--------|------------|
| [属性 — 例:「所属」) | [カウンダ — 例, "Arrogant"] |
| [属性 — 例:「適用可能」) | [カウンダ — 例:「カシスまたはスロッピー」)] |

ソース全体で最も一貫したパターンから派生する属性。各行は、証拠をサポートしているはずです。

**音声定数対トーンフレックス** — 修正された滞在と適応の内容を明確化します。
- **音声** = 人格、値、 "We Are / We Are Not" — すべてのコンテンツに定数
- **トーン** = 形性、エネルギー、技術的な深さ — コンテキストによる屈曲

**トーン・バイ・コンテキスト・マトリックス:**

| 背景 | フォーマリティ | エネルギー | 技術的な深さ | 例 |
|---------|-----------|--------|-----------------|---------|
| 冷間アウトリーチ | メディス | グレード | 低いです | 「[例句]」 |
| エンタープライズ提案 | グレード | メディス | グレード | 「[例句]」 |
| ソーシャルメディア | 低いです | グレード | 低いです | 「[例句]」 |

### 4. 機密スコアの割り当て

メソッドを使用して各セクションをスコアします。 `references/confidence-scoring.md` :
- **高い自信** : 3+ の腐食源、発見された明示的な指導
- **中信の信頼** : 1-2 ソース、またはパターンから推論
- **低い自信** : 単一ソース、推論、またはデータが競合

### 5. 表面は質問を開けます

解決できない曖昧性のためのオープンな質問を生成します。

``````text
## チームディスカッションの質問を開く

### 高い優先度(ガイドラインの完了をブロック)
1. **[質問タイトル]**
   - 発見されたもの: [確認または不完全な情報]
   - エージェントの推奨事項: [推論による提案]
   - お客様からのご要望:【特定の決定・確認が必要】
``````

開いた質問はエージェントの勧告を伴います。 野心を「確認または上書き」に変えてください。

### 6. 質の点検

提示する前に、品質保証代理店(定義済み)で確認して下さい `agents/quality-assurance.md` ):
- 主要セクションはすべて(ソースがサポートする場合、ブランドパーソナリティやコンテンツの例を含む) ポップアップします。
- 証拠を持つ少なくとも3つのボイス属性
- 「We Are / We Are Not」テーブルには4列の
- トーンの行列は少なくとも3つのコンテキストをカバーします
- セクションごとに付与された機密スコア
- 抽出されたすべての要素のソースアトリビュート
- 露出されるPII無し
- 質問は、推奨事項を含む

### 7. プレゼントおよび提供の次のステップ

重要な発見を損なう:
- 自信の故障で生成された総セクション
- 最強のボイス属性と最も効果的なメッセージ
- 質問の件数(もしあれば)

### 8. 今後のセッションの保存

デフォルトは、ユーザーの作業フォルダ内の1`.claude/brand-voice-guidelines.md`に保存されます。

**重要:** エージェントの作業ディレクトリは、ユーザーのプロジェクトルート(特にCoworkではプラグインがプラグインキャッシュディレクトリから実行される)ではないかもしれません。常にユーザーの作業フォルダに相対パスを解決します。現在の作業ディレクトリではなく、常に。作業フォルダーが設定されていない場合は、ファイル保存をスキップして、ユーザガイドラインがこの会話でのみ利用できるように指示します。

1. **保存パスを解決します。** ユーザの作業フォルダ内の`.claude/brand-voice-guidelines.md`に保存されるファイル。 書き込み前に作業フォルダーパスを確認します。
2. **既に存在するガイドラインかどうかチェック** そのパスで
3. **存在する場合、以前のバージョンをアーカイブします。** 既存のファイルを同じディレクトリに`brand-voice-guidelines-YYYY-MM-DD.md`に名前を変更します(今日の日付を使用して)
4. **新しいガイドラインを保存** 作業フォルダ内 `.claude/brand-voice-guidelines.md`
5. **ユーザの確認** 完全な絶対パスを使って: 「ギデリスは保存しました `&lt;full-path>` . `/brand-voice:enforce-voice` 今後のセッションで自動的に見つけられます。

今回の会話ではガイドラインも発表していますので、 `/brand-voice:enforce-voice` ファイルをロードすることなく、すぐに使うことができます。

保存の後で、提供して下さい:
1. セクションでガイドラインセクションを横断
2. コンテンツの作成を開始 `/brand-voice:enforce-voice`
3. 質問を解決する

## プライバシーとセキュリティ

出力時間だけでなく、世代全体のワークフロー全体でこれらのプライバシー制約を強化します。
- 顧客名をRedactで確認し、すべての例から情報に連絡する
- 要求される場合、トランスクリプトの抜粋で会社名を匿名化
- 処理中に検出された機密情報をすべてフラグする

## 参照ファイル

- **`references/guideline-template.md`** — すべてのセクション、フィールド定義、およびフォーマットのガイダンスで出力テンプレートを完了
- **`references/confidence-scoring.md`** — 機密スコアリング方法論、しきい値、例

---

<details>
<summary>原文を開く</summary>

````text
---
name: guideline-generation
description: >
  This skill generates, creates, or builds brand voice guidelines from source
  materials. It should be used when the user asks to "generate brand guidelines",
  "create a style guide", "extract brand voice", "create guidelines from calls",
  "consolidate brand materials", "analyze my sales calls for brand voice",
  "build a brand playbook from documents", "synthesize a voice and tone guide",
  or uploads brand documents, transcripts, or meeting recordings for brand
  analysis. Also triggers when the user has a discovery report and wants to
  convert it into actionable guidelines.
---

# Guideline Generation

Generate comprehensive, LLM-ready brand voice guidelines from any combination of sources — brand documents, sales call transcripts, discovery reports, or direct user input. Transform raw materials into structured, enforceable guidelines with confidence scoring and open questions.

## Inputs

Accept any combination of:
- **Discovery report** from the discover-brand skill (structured, pre-triaged)
- **Brand documents** uploaded or from connected platforms (PDF, PPTX, DOCX, MD, TXT)
- **Conversation transcripts** from Gong, Granola, manual uploads, or Notion meeting notes
- **Direct user input** about their brand voice and values

When a discovery report is provided, use it as the primary input — sources are already triaged and ranked. Supplement with additional analysis as needed.

## Generation Workflow

### 1. Identify and Classify Sources

Determine what the user has provided. If no sources are available:
- Check if a discovery report exists from a previous `/brand-voice:discover-brand` run
- Check `.claude/brand-voice.local.md` for known brand material locations
- Suggest running discovery first: `/brand-voice:discover-brand`

### 2. Process Sources

**For documents:** Delegate to the document-analysis agent for heavy parsing. Extract voice attributes, messaging themes, terminology, tone guidance, and examples.

**For transcripts:** Delegate to the conversation-analysis agent for pattern recognition. Extract implicit voice attributes, successful language patterns, tone by context, and anti-patterns.

**For discovery reports:** Extract pre-triaged sources, conflicts, and gaps. Use the ranked sources directly.

### 3. Synthesize Into Guidelines

Merge all findings into a unified guideline document following the template in `references/guideline-template.md`. Key sections:

**"We Are / We Are Not" Table** — The core brand identity anchor:

| We Are | We Are Not |
|--------|------------|
| [Attribute — e.g., "Confident"] | [Counter — e.g., "Arrogant"] |
| [Attribute — e.g., "Approachable"] | [Counter — e.g., "Casual or sloppy"] |

Derive attributes from the most consistent patterns across sources. Each row should have supporting evidence.

**Voice Constants vs. Tone Flexes** — Clarify what stays fixed and what adapts:
- **Voice** = personality, values, "We Are / We Are Not" — constant across all content
- **Tone** = formality, energy, technical depth — flexes by context

**Tone-by-Context Matrix:**

| Context | Formality | Energy | Technical Depth | Example |
|---------|-----------|--------|-----------------|---------|
| Cold outreach | Medium | High | Low | "[example phrase]" |
| Enterprise proposal | High | Medium | High | "[example phrase]" |
| Social media | Low | High | Low | "[example phrase]" |

### 4. Assign Confidence Scores

Score each section using the methodology in `references/confidence-scoring.md`:
- **High confidence**: 3+ corroborating sources, explicit guidance found
- **Medium confidence**: 1-2 sources, or inferred from patterns
- **Low confidence**: Single source, inferred, or conflicting data

### 5. Surface Open Questions

Generate open questions for any ambiguity that cannot be resolved:

```markdown
## Open Questions for Team Discussion

### High Priority (blocks guideline completion)
1. **[Question Title]**
   - What was found: [conflicting or incomplete info]
   - Agent recommendation: [suggested resolution with reasoning]
   - Need from you: [specific decision or confirmation needed]
```

Every open question MUST include an agent recommendation. Turn ambiguity into "confirm or override" — never a dead end.

### 6. Quality Check

Before presenting, verify via the quality-assurance agent (defined in `agents/quality-assurance.md`):
- All major sections populated (including Brand Personality and Content Examples if sources support them)
- At least 3 voice attributes with evidence
- "We Are / We Are Not" table has 4+ rows
- Tone matrix covers at least 3 contexts
- Confidence scores assigned per section
- Source attribution for all extracted elements
- No PII exposed
- Open questions include recommendations

### 7. Present and Offer Next Steps

Summarize key findings:
- Total sections generated with confidence breakdown
- Strongest voice attribute and most effective message
- Number of open questions (if any)

### 8. Save for Future Sessions

The default save location is `.claude/brand-voice-guidelines.md` inside the user's working folder.

**Important:** The agent's working directory may not be the user's project root (especially in Cowork, where plugins run from a plugin cache directory). Always resolve the path relative to the user's working folder, not the current working directory. If no working folder is set, skip the file save and tell the user guidelines will only be available in this conversation.

1. **Resolve the save path.** The file MUST be saved to `.claude/brand-voice-guidelines.md` inside the user's working folder. Confirm the working folder path before writing.
2. **Check if guidelines already exist** at that path
3. **If they exist, archive the previous version:** Rename the existing file to `brand-voice-guidelines-YYYY-MM-DD.md` in the same directory (using today's date)
4. **Save new guidelines** to `.claude/brand-voice-guidelines.md` inside the working folder
5. **Confirm to the user** with the full absolute path: "Guidelines saved to `<full-path>`. `/brand-voice:enforce-voice` will find them automatically in future sessions."

The guidelines are also present in this conversation, so `/brand-voice:enforce-voice` can use them immediately without loading from file.

After saving, offer:
1. Walk through the guidelines section by section
2. Start creating content with `/brand-voice:enforce-voice`
3. Resolve open questions

## Privacy and Security

Enforce these privacy constraints throughout the entire generation workflow, not only at output time:
- Redact customer names and contact information from all examples
- Anonymize company names in transcript excerpts if requested
- Flag any sensitive information detected during processing

## Reference Files

- **`references/guideline-template.md`** — Complete output template with all sections, field definitions, and formatting guidance
- **`references/confidence-scoring.md`** — Confidence scoring methodology, thresholds, and examples
````

</details>
