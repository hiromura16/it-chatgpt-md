# 機密スキャリング方法論

[総合目次](../../../../../README.md) ｜ [ブランドの表現方針](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/brand-voice/skills/guideline-generation/references/confidence-scoring.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/brand-voice/skills/guideline-generation/references/confidence-scoring.md`

# 機密スキャリング方法論

生成されたブランドガイドラインの自信点を割り当て、解釈する方法。

## スコアリングレベル

### 高い自信
ガイドラインセクションは、よくサポートされ、実行可能です。

**基準(少なくとも3)を満たしている必要があります。**
- 3 + 腐食源
- 最低1つのAUTHORITATIVEソースに見られる明示的なガイダンス
- 文書と会話の分析を一貫して管理
- 具体的で実用的な指示(単なる漠然とした原則ではありません)
- 未解決の競合はありません

**事例:** 音声属性「機密性ではなく、傲慢」は公式のスタイルガイドに表示され、メールテンプレートで実証され、トップパフォーマー呼び出しのパターンと一致します。

### 中堅固な自信
セクションは合理的ですが、より多くのデータやチームの確認から利益を得ることができます。

**基準(少なくとも2を満たしている必要があります):**
- 1-2 腐食源
- 明示的な指示ではなくパターンから推論
- 不整合性が回復または権限によって解決される
- 実用的な通訳が必須だった
- 未解決の紛争が1つあるかもしれない

**事例:** SNSのメールテンプレートとSlackスレッドから推論したトーンが、公式ソーシャルメディアガイドラインは存在しません。

### 低い機密性
セクションは、最高の努力の推奨事項です。 チームレビュー強くお勧めします。

**基準(少なくとも2を満たしている必要があります):**
- 単一ソースのみ
- 間接的な証拠から主に推論
- 重要な通訳が必要です
- ソース間の未解決の競合
- 限定の特異性

**事例:** 競合他社が議論した単一の販売コールから派生する競争的位置決め、支持文書なし。

## セクションレベルのスキャリングガイド

### 音声属性
- **グレード** : 属性は公式ブランドガイドに表示され、テンプレートや呼び出しで実証されています
- **メディス** : 複数の会話から、属性は1つの文書タイプのみで表示され、または複数の会話から推論される
- **低いです** : 単一のソースまたは間接的な証拠から不敬の属性

### メッセージを送信するフレームワーク
- **グレード** : 公正な資料に文書化した価値提案と、販売会話において一貫して使用
- **メディス** : 文書化が、実践的に観察されていない、ORは観察されたが、文書化されていない
- **低いです** : シングルピッチデッキまたはシングルコールから抽出

### トーン・マトリックス
- **グレード** : 観察された行動と一致するために、明示的なトーンガイダンスが存在します
- **メディス** : コンテンツの3+例をそのコンテキストで継承するトーン
- **低いです** : 1-2例から推測されるトーン、または同様のコンテキストから補う

### 用語集
- **グレード** : スタイルガイドや用語集に明示的に記載された条件
- **メディス** : テンプレートや呼び出しで一貫して使用した用語(パターンベース)
- **低いです** : 単一文書で観察される条件、またはブランド人格から推論

### 言語パターン(トランスクリプトから)
- **グレード** : 複数のスピーカー間で5+の呼び出しで観察されたパターン
- **メディス** : 3-4呼び出しまたは1つのトップパフォーマーから観察されるパターン
- **低いです** : 1-2呼び出しで観察されるパターンのみ

### トランスクリプトプライマリシナリオ

主に会話ソースからガイドラインが生成される場合(AUTHORITATIVE文書は使用できません)。
- 5+のトランスクリプト = **メディス** から派生したボイス属性(低)
- 5 +コールの一貫したパターンからのメッセージングフレームワーク = **メディス**
- 語学パターンは、集計計算で10%から20%に増加(ボイスアトリビュートから10%を差し引いた)

ガイドラインのメタデータ:「会話ソースから主に生成されるガイドライン — チームレビューは正式に推奨されます。」

## 集合住宅

セクションスコアの重み付き平均として全体的なガイドラインの自信を計算します。

| セクション | カートン |
|---------|--------|
| 音声属性 | 30% |
| メッセージを送信するフレームワーク | 25% |
| トーン・マトリックス | 20% |
| 用語集 | 15% |
| 言語パターン | 10% |

変換スコア: 高 = 1.0, 中 = 0.6, 低 = 0.3

**事例:**
- 音声属性: 高い(1.0 x 0.30 = 0.30)
- 媒体:中型(0.6 x 0.25 = 0.15)
- トーン:中(0.6×0.20=0.12)
- 用語集:高(1.0 x 0.15 = 0.15)
- 最低:(0.3 x 0.10 = 0.03)
- **全体:0.75 = 中高信頼**

**スコアのしきい値を集計:**
- 0.85-1.0=高
- 0.60–0.84 = 中
- 以下 0.60 = 低い

## プレゼンテーション

各セクションヘッダと現在の自信:

``````text
## 音声属性(関連:高)
[内容]

## トーン・マトリックス(Confidence:媒体)
[内容 — 注目:公式ソーシャルメディアガイドラインが見つかりません。メールパターンから推論されるトーン)
``````

中低信頼区間では、自信が制限されている理由と、それを高める理由を説明する簡単なメモが含まれています。

## 質問を開く関係

低い自信のセクションは、対応するオープンな質問を生成する必要があります。

- **低い自信+紛争** = 高優先度オープン質問
- **低い自信+ギャップ** = 中優先オープン質問
- **中信条+未成年者不整合** = 優先度が低い質問

開いている質問には、確認したとおり、セクションの自信スコアを上げるという推奨事項が含まれています。

---

<details>
<summary>原文を開く</summary>

````text
# Confidence Scoring Methodology

How to assign and interpret confidence scores for generated brand guidelines.

## Scoring Levels

### High Confidence
The guideline section is well-supported and actionable.

**Criteria (must meet at least 3):**
- 3+ corroborating sources
- Explicit guidance found in at least one AUTHORITATIVE source
- Consistent across document and conversation analysis
- Specific, actionable instructions (not just vague principles)
- No unresolved conflicts

**Example:** Voice attribute "Confident but not arrogant" appears in the official style guide, is demonstrated in email templates, and matches patterns in top performer calls.

### Medium Confidence
The section is reasonable but could benefit from more data or team confirmation.

**Criteria (must meet at least 2):**
- 1-2 corroborating sources
- Inferred from patterns rather than explicit instruction
- Minor inconsistencies resolved via recency or authority
- Actionable but some interpretation was required
- May have one unresolved conflict

**Example:** Tone for social media inferred from email templates and one Slack thread, but no official social media guidelines exist.

### Low Confidence
The section is a best-effort recommendation. Team review strongly recommended.

**Criteria (must meet at least 2):**
- Single source only
- Primarily inferred from indirect evidence
- Significant interpretation required
- Unresolved conflicts between sources
- Limited specificity

**Example:** Competitive positioning derived from a single sales call where a competitor was discussed, with no supporting documentation.

## Section-Level Scoring Guide

### Voice Attributes
- **High**: Attributes appear in official brand guide AND are demonstrated in templates or calls
- **Medium**: Attributes appear in one document type only, or are inferred from multiple conversations
- **Low**: Attributes inferred from a single source or from indirect evidence

### Messaging Framework
- **High**: Value propositions documented in official materials AND used consistently in sales conversations
- **Medium**: Documented but not observed in practice, OR observed but not documented
- **Low**: Extracted from a single pitch deck or single call

### Tone Matrix
- **High**: Explicit tone guidance exists for the context AND matches observed behavior
- **Medium**: Tone inferred from 3+ examples of content in that context
- **Low**: Tone inferred from 1-2 examples, or extrapolated from similar contexts

### Terminology
- **High**: Terms explicitly listed in a style guide or glossary
- **Medium**: Terms consistently used in templates and calls (pattern-based)
- **Low**: Terms observed in a single document or inferred from brand personality

### Language Patterns (from transcripts)
- **High**: Pattern observed in 5+ calls across multiple speakers
- **Medium**: Pattern observed in 3-4 calls or from a single top performer
- **Low**: Pattern observed in 1-2 calls only

### Transcript-Primary Scenarios

When guidelines are generated primarily from conversational sources (no AUTHORITATIVE documents available):
- Voice Attributes derived from 5+ transcripts = **Medium** (not Low)
- Messaging Framework from consistent patterns across 5+ calls = **Medium**
- Language Patterns weight increases from 10% to 20% in aggregate calculation (subtract 10% from Voice Attributes)

Note this in the guideline metadata: "Guidelines generated primarily from conversational sources — team review recommended to formalize."

## Aggregate Confidence

Calculate overall guideline confidence as the weighted average of section scores:

| Section | Weight |
|---------|--------|
| Voice Attributes | 30% |
| Messaging Framework | 25% |
| Tone Matrix | 20% |
| Terminology | 15% |
| Language Patterns | 10% |

Convert scores: High = 1.0, Medium = 0.6, Low = 0.3

**Example:**
- Voice Attributes: High (1.0 x 0.30 = 0.30)
- Messaging: Medium (0.6 x 0.25 = 0.15)
- Tone: Medium (0.6 x 0.20 = 0.12)
- Terminology: High (1.0 x 0.15 = 0.15)
- Language: Low (0.3 x 0.10 = 0.03)
- **Overall: 0.75 = Medium-High confidence**

**Aggregate score thresholds:**
- 0.85–1.0 = High
- 0.60–0.84 = Medium
- Below 0.60 = Low

## Presentation

Present confidence alongside each section header:

```markdown
## Voice Attributes (Confidence: High)
[content]

## Tone Matrix (Confidence: Medium)
[content — note: no official social media guidelines found, tone inferred from email patterns]
```

For Medium and Low confidence sections, include a brief note explaining why confidence is limited and what would raise it.

## Relationship to Open Questions

Low confidence sections should generate corresponding open questions:

- **Low confidence + conflict** = High Priority open question
- **Low confidence + gap** = Medium Priority open question
- **Medium confidence + minor inconsistency** = Low Priority open question

Every open question includes a recommendation that, if confirmed, would raise the section's confidence score.
````

</details>
