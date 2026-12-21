# ソースランキングアルゴリズム

[総合目次](../../../../../README.md) ｜ [ブランドの表現方針](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/brand-voice/skills/discover-brand/references/source-ranking.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/brand-voice/skills/discover-brand/references/source-ranking.md`

# ソースランキングアルゴリズム

発見されたブランドソースを分類し、ランク付けし、優先する方法。

## ソースカテゴリ

### AUTHORITATIVE
公認ブランド文書。最も高い信頼レベル。

**信号:**
- 公開様式のガイドかブランドの本
- C-suite またはマーケティングのリーダーシップの許可/承認
- 正式な「ブランド」フォルダまたはコンフルエンススペースでライブ
- バージョン番号または承認日が記載されている
- 「ブランドガイド」として他の文書で参照

**例**
- 「アメ株式会社ブランドガイドラインv3.2.pdf」
- 機密マーケティングスペースの「公式スタイルガイド」ページ
- 全国シェアでGoogleドライブのブランドブック
- 社内シェアでBoxのブランドブック
- シェアポイントマーケティングサイトにおける公式スタイルガイド

**信頼の重量:** 1.0 (ベースライン)

### OPERATIONAL
実践的適用されたブランド。 実際のコンテンツでガイドラインがどのように現れるかを示す。

**信号:**
- チームで積極的に使用されるテンプレート
- セールスの本をメッセージングガイダンスで販売
- 確立されたトーンでメールシーケンス
- ブランドメッセージングによるプレゼンテーションテンプレート

**例**
- 「冷たいメールテンプレートQ4 2024」
- 「エンタープライズセールス Playbook」
- 「顧客成功の応答テンプレート」
- Google Slideでデッキテンプレートをスライド
- Outlook のメールテンプレート
- シェアポイントでのセールスプレイブック

**信頼の重量:** 0.8

### CONVERSATIONAL
実際のコミュニケーションからブランドボイスを暗黙化。

**信号:**
- セールスコールトランスクリプト(特に成功したもの)
- 顧客向け言語でメモを会議
- 位置決めに関する社内協議
- ブランド決定に関するSlackスレッド

**例**
- 上位のパフォーマーコールのガン録画
- ブランド戦略セッションのミーティングノート
- 顧客成功は、トランスクリプトを呼び出します
- Slack #brand チャンネル トーンについて議論

**信頼の重量:** 0.6(パターン、記述しない値)

### CONTEXTUAL
ブランドを通知する背景情報ではなく、直接定義しない

**信号:**
- 明示的なブランドガイドラインのないデザインファイル
- 競争分析文書
- 業界レポート
- 製品ドキュメント

**例**
- Figmaコンポーネントライブラリ(ビジュアルのみ)
- 「競争的景観Q3 2024」
- 製品の特徴の指定

**信頼の重量:** 0.3

### STALE
新しくバージョンを上回るコンテンツを古い。

**信号:**
- 新規バージョンが存在する場合の旧バージョン
- 再ブランド後のプレブランド素材
- 文書は明示的に非推奨としてマークされています
- 更新なしで2歳以上のコンテンツ

**例**
- v3.2 が存在しているときの「ブランドガイドラインv1.0」
- 「2024年ブランドアップデート」の「2022スタイルガイド」が誕生
- 「アーカイブ」または「非推奨」フォルダ内の文書

**信頼の重量:** 0.1 (レビューのフラグ、頼りにしないでください)

## ランキングアルゴリズム

優先順位の順に、これらの5つのランク要素を適用します。

### 1. 入居者(定員:30%)

最近のソースは、現在のブランドの声を反映している可能性が高いです。

- **スコア 1.0** : 過去6ヶ月以内に更新
- **スコア 0.7** 昨年の1年以内に更新
- **スコア 0.4** : 最終2年以内に更新
- **スコア 0.1** : 2年未満

2つのソースが競合すると、古いソースが「公式」ガイドとして明示的にマークされていない限り、より最近の1つが勝ちます。

常に最新の文書バージョンを好む。複数のソースが同じトピックをカバーしているとき、最も新しいものの重量を重くします。発見レポートで12ヶ月以上前の非AUTHORITATIVEソースをフラグします。

### レイシアン・カットオフ

軟体レジデンシーのスコアリングに加えて、硬いカットオフを適用して、小胞の含有量が汚染された発見を防ぐ:

**AUTHORITATIVE ソース** : 難易度が高まりません。公式ブランドガイドは、新バージョンのスーパースピードを明示的に超越しない限り年齢に関係なく有効です。

**運用、管理、通信、通信** : 12ヶ月以上経過しても、別れのフェッチから除外します。カテゴリー内のゼロソースが12か月以内に落ちた場合、そのカテゴリから最新のソースを1つだけ含んだり、潜在的にはフラグを付けます。

**セール情報** : ディープフェッチから完全に除外します。参照のみの発見レポートに含めてください。

これらのカットオフは、ディープフェッチステージ(フェーズ3)で適用されます。すべてのソースは、幅広い発見(フェーズ1)とトライア(フェーズ2)の間にまだ収集されます。カットオフは、完全に取得し、分析されるものをフィルタします。

### 2. 利用量(重量:25%)

単なる実証するブランドボイスを明示的に定義するソース。

- **スコア 1.0** : 明示的なブランド指示(「私たちの声は...」)
- **スコア 0.7** : トーンガイドライン(「メールは...」)
- **スコア 0.4** : テンプレートや例のパターンを暗黙化
- **スコア 0.2** : 会話パターンから推論

### 3. 権限(重量:20%)

組織の高まりは、より信頼できるブランド定義を示します。

- **スコア 1.0** : オフィシャルブランドチームまたはC-suiteの作者
- **スコア 0.7** : マーケティングのリーダーシップの著者
- **スコア 0.4** : チームリードまたはシニアIC
- **スコア 0.2** : 個人的コントリビューターまたは未知の著者

### 4. 特定性(重量:15%)

詳しい、実用的なガイダンスは漠然とした原則をランク付けします。

- **スコア 1.0** : 具体的な例を記載したルール(「プラットフォーム」ではなく「ツール」)
- **スコア 0.7** : 詳細なガイドライン(「1つは暖かいが、専門的であるべき」)
- **スコア 0.4** : 原則全般(「本物」)
- **スコア 0.2** : 抽象的な価値観だけ(「イノベーションを信じる」)

### 5. 異物発生率(重量:10%)

複数のソースのランクを越えた要素が腐食します。

- **スコア 1.0** : 3+ 独立したソースに出現
- **スコア 0.7** : 2つの独立したソースに出現
- **スコア 0.4** : 1 ソースのみの出現
- **スコア 0.1** : 別のソースに矛盾

## 合成スコア計算

``````text
final_score = (recency × 0.30) + (explicitness × 0.25) + (authority × 0.20)
            + (特異×0.15) +(一貫性×0.10)
``````

カテゴリの信頼の重量によって多重:
``````text
ranked_score = final_score × category_trust_weight
``````

### 事例集

**出典:「ブランドボイスガイドラインv3.2」(3ヶ月前に影響)**
- 入居可能期間:1.0(3ヶ月)
- 搾取: 1.0 (明示的なブランド指示)
- 権限: 1.0 (販売VP の作者)
- 特異性:0.7(良いガイドライン、いくつかのギャップ)
- 一貫性:0.7(電子メールテンプレートによる腐食)
- カテゴリー: AUTHORITATIVE (1.0)
- **決勝: (1.0×0.30 + 1.0×0.25 + 1.0×0.20 + 0.7×0.15 + 0.7×0.10) × 1.0 = 0.925**

**出典:「トップパフォーマーコール — 企業間近」 (Gong, 2ヶ月前)**
- 頻度: 1.0
- 実用性: 0.2 (単純パターンだけ)
- 権限: 0.4 (上級AE)
- 特定:0.7(使用する特定の句)
- 一貫性: 0.4 (単一ソース)
- カテゴリー: 編集 (0.6)
- **決勝: (1.0×0.30 + 0.2×0.25 + 0.4×0.20 + 0.7×0.15 + 0.4×0.10) × 0.6 = 0.345**

## 適応性スコアリング: 権威的なソースなし

発見が**AUTHORITATIVE のゼロソース**を見つけた場合、スコアリングアルゴリズムは会話と運用ソースがプライマリブランドの証拠であることを反映するように適応します。

### 調整されたトラスト・ウェイト(許可源なし)

| 分類 | デフォルトの重量 | 適応重量 | ライエーター |
|----------|---------------|----------------|-----------|
| AUTHORITATIVE | 1.0 | 1.0 | (n/a — 見つかりませんでした) |
| OPERATIONAL | 0.8 | 0.9 | テンプレートは、プライマリ明示的な証拠になります |
| CONVERSATIONAL | 0.6 | 0.85 | トランスクリプトは、ブランドが実際にどのように通信するかに最適な信号です。 |
| CONTEXTUAL | 0.3 | 0.4 | 正式な文書なしでより価値のある設計および競争のコンテキスト |
| STALE | 0.1 | 0.2 | 現行のものがないときに、古い文書でも問題 |

### 調整された耐圧スキャリング(許可源なし)

権威あるソースが存在しない場合、会話パターンはより優先的な重みを運ぶ:

- **スコア 0.2 → 0.5** : 「対話パターンから推論」 — これらは、今のブランドの証拠である
- **スコア 0.4 → 0.6** : 「テンプレートや例のパターンを暗示する」
- その他の明示的なスコアは変更されません

### 例:適応によるトランスクリプトのスキャリング

**出典:「トップパフォーマーコール — 企業間近」 (Gong, 2ヶ月前)**
- 頻度: 1.0
- 搾取:0.5(0.2から適応) — パターンはプライマリ証拠です。
- 権限: 0.4 (上級AE)
- 特定:0.7(使用する特定の句)
- 一貫性: 0.4 (単一ソース)
- カテゴリー: 変換 (0.85 適応)
- **適応スコア:(1.0×0.30 + 0.5×0.25 + 0.4×0.20 + 0.7×0.15 + 0.4×0.10) × 0.85 = 0.552**

これにより、0.5の深さの閾値よりも転写がうまくいきます。会話ソースは、ガイドライン生成に著しく貢献します。

### 申し込み時

適応スコアをするときに適用して下さい:
- フェーズ2トリエージはゼロAUTHORITATIVEソースを生成します
- 発見報告の旗:「正式なブランドガイドラインが見つかりません。体重の会話と運用ソースに適応したスコアが高い」

## トリエージの決定書の基準

### ディープフェッチ(トップ5-15ソース)に含める
- ランクスコア > 0.5
- スコアに関係なく、すべてのAUTHORITATIVEソース
- 少なくとも1つのソース/カテゴリが利用可能な場合(これはスコアのしきい値を上書きします)
- 利用可能な場合、プラットフォームごとに少なくとも1つのソース

### レビューの旗
- 情報と競合のソース
- チームによってはまだ参照されるかもしれないSTALEの源
- 特異性が高いが低い権限を持つソース

### エクスクルード
- ランクスコア &lt; 0.1
- 明らかに関連性のある結果(例、製品名で使用される「ブランド」、ブランドガイドラインではない)
- 別のプラットフォームから既にキャプチャされたコンテンツを重複

---

<details>
<summary>原文を開く</summary>

````text
# Source Ranking Algorithm

How to categorize, rank, and prioritize discovered brand sources.

## Source Categories

### AUTHORITATIVE
Official, approved brand documentation. Highest trust level.

**Signals:**
- Published style guides or brand books
- C-suite or marketing leadership authored/approved
- Lives in an official "Brand" folder or Confluence space
- Has version numbers or approval dates
- Referenced by other documents as "the brand guide"

**Examples:**
- "Acme Corp Brand Guidelines v3.2.pdf"
- "Official Style Guide" page in Confluence Marketing space
- Brand book in Google Drive with company-wide sharing
- Brand book in Box with company-wide sharing
- Official Style Guide in SharePoint Marketing site

**Trust weight:** 1.0 (baseline)

### OPERATIONAL
Brand applied in practice. Shows how guidelines manifest in real content.

**Signals:**
- Templates actively used by teams
- Sales playbooks with messaging guidance
- Email sequences with established tone
- Presentation templates with brand messaging

**Examples:**
- "Cold Email Templates Q4 2024"
- "Enterprise Sales Playbook"
- "Customer Success Response Templates"
- Pitch deck templates in Google Slides
- Email templates in Outlook
- Sales playbook on SharePoint

**Trust weight:** 0.8

### CONVERSATIONAL
Implicit brand voice from actual communications.

**Signals:**
- Sales call transcripts (especially successful ones)
- Meeting notes with customer-facing language
- Internal discussions about positioning
- Slack threads discussing brand decisions

**Examples:**
- Gong recordings of top performer calls
- Meeting notes from brand strategy sessions
- Customer success call transcripts
- Slack #brand channel discussions about tone

**Trust weight:** 0.6 (valuable for patterns, not prescriptive)

### CONTEXTUAL
Background information that informs brand but doesn't define it directly.

**Signals:**
- Design files without explicit brand guidelines
- Competitor analysis documents
- Industry reports
- Product documentation

**Examples:**
- Figma component library (visual only)
- "Competitive Landscape Q3 2024"
- Product feature specifications

**Trust weight:** 0.3

### STALE
Outdated content superseded by newer versions.

**Signals:**
- Older version when a newer version exists
- Pre-rebrand materials after a rebrand
- Documents explicitly marked as deprecated
- Content more than 2 years old without updates

**Examples:**
- "Brand Guidelines v1.0" when v3.2 exists
- "2022 Style Guide" when "2024 Brand Update" exists
- Documents in an "Archive" or "Deprecated" folder

**Trust weight:** 0.1 (flag for review, do not rely on)

## Ranking Algorithm

Apply these five ranking factors in order of priority:

### 1. Recency (Weight: 30%)

More recent sources are more likely to reflect current brand voice.

- **Score 1.0**: Updated within last 6 months
- **Score 0.7**: Updated within last year
- **Score 0.4**: Updated within last 2 years
- **Score 0.1**: Older than 2 years

When two sources conflict, the more recent one wins unless the older source is explicitly marked as the "official" guide.

Always prefer the most recent version of any document. When multiple sources cover the same topic, weight the newest one heavily. Flag any non-AUTHORITATIVE source older than 12 months in the discovery report.

### Recency Cutoffs

In addition to soft recency scoring, apply hard cutoffs to prevent stale content from polluting discovery:

**AUTHORITATIVE sources**: No hard cutoff. Official brand guides remain valid regardless of age unless explicitly superseded by a newer version.

**OPERATIONAL, CONVERSATIONAL, CONTEXTUAL sources**: Exclude from deep fetch if older than 12 months, with one exception: if zero sources in a category fall within the 12-month window, include the single most recent source from that category and flag it as potentially stale.

**STALE sources**: Exclude entirely from deep fetch. Include in the discovery report for reference only.

These cutoffs apply at the deep-fetch stage (Phase 3). All sources are still collected during broad discovery (Phase 1) and triage (Phase 2) — the cutoffs filter what gets fully retrieved and analyzed.

### 2. Explicitness (Weight: 25%)

Sources that explicitly define brand voice outrank those that merely demonstrate it.

- **Score 1.0**: Explicit brand instructions ("Our voice is...")
- **Score 0.7**: Documented tone guidelines ("Emails should be...")
- **Score 0.4**: Implicit patterns in templates or examples
- **Score 0.2**: Inferred from conversational patterns

### 3. Authority (Weight: 20%)

Higher organizational authority indicates more trustworthy brand definitions.

- **Score 1.0**: Official brand team or C-suite authored
- **Score 0.7**: Marketing leadership authored
- **Score 0.4**: Team leads or senior ICs
- **Score 0.2**: Individual contributor or unknown author

### 4. Specificity (Weight: 15%)

Detailed, actionable guidance outranks vague principles.

- **Score 1.0**: Specific rules with examples ("Use 'platform' not 'tool'")
- **Score 0.7**: Detailed guidelines ("Tone should be warm but professional")
- **Score 0.4**: General principles ("Be authentic")
- **Score 0.2**: Abstract values only ("We believe in innovation")

### 5. Cross-Source Consistency (Weight: 10%)

Elements corroborated across multiple sources rank higher.

- **Score 1.0**: Appears in 3+ independent sources
- **Score 0.7**: Appears in 2 independent sources
- **Score 0.4**: Appears in 1 source only
- **Score 0.1**: Contradicted by another source

## Composite Score Calculation

```
final_score = (recency × 0.30) + (explicitness × 0.25) + (authority × 0.20)
            + (specificity × 0.15) + (consistency × 0.10)
```

Multiply by category trust weight:
```
ranked_score = final_score × category_trust_weight
```

### Example Scoring

**Source: "Brand Voice Guidelines v3.2" (Confluence, updated 3 months ago)**
- Recency: 1.0 (3 months old)
- Explicitness: 1.0 (explicit brand instructions)
- Authority: 1.0 (marketing VP authored)
- Specificity: 0.7 (good guidelines, some gaps)
- Consistency: 0.7 (corroborated by email templates)
- Category: AUTHORITATIVE (1.0)
- **Final: (1.0×0.30 + 1.0×0.25 + 1.0×0.20 + 0.7×0.15 + 0.7×0.10) × 1.0 = 0.925**

**Source: "Top Performer Call — Enterprise Close" (Gong, 2 months ago)**
- Recency: 1.0
- Explicitness: 0.2 (implicit patterns only)
- Authority: 0.4 (senior AE)
- Specificity: 0.7 (specific phrases used)
- Consistency: 0.4 (single source)
- Category: CONVERSATIONAL (0.6)
- **Final: (1.0×0.30 + 0.2×0.25 + 0.4×0.20 + 0.7×0.15 + 0.4×0.10) × 0.6 = 0.345**

## Adaptive Scoring: No Authoritative Sources

When discovery finds **zero AUTHORITATIVE sources**, the scoring algorithm adapts to reflect that conversational and operational sources are the primary brand evidence.

### Adjusted Trust Weights (No Authoritative Sources)

| Category | Default Weight | Adapted Weight | Rationale |
|----------|---------------|----------------|-----------|
| AUTHORITATIVE | 1.0 | 1.0 | (n/a — none found) |
| OPERATIONAL | 0.8 | 0.9 | Templates become primary explicit evidence |
| CONVERSATIONAL | 0.6 | 0.85 | Transcripts are the best signal for how the brand actually communicates |
| CONTEXTUAL | 0.3 | 0.4 | Design and competitive context more valuable without formal docs |
| STALE | 0.1 | 0.2 | Even old docs matter more when nothing current exists |

### Adjusted Explicitness Scoring (No Authoritative Sources)

When no authoritative sources exist, conversational patterns carry more prescriptive weight:

- **Score 0.2 → 0.5**: "Inferred from conversational patterns" — these ARE the brand evidence now
- **Score 0.4 → 0.6**: "Implicit patterns in templates or examples"
- Other explicitness scores unchanged

### Example: Transcript Scoring With Adaptation

**Source: "Top Performer Call — Enterprise Close" (Gong, 2 months ago)**
- Recency: 1.0
- Explicitness: 0.5 (adapted from 0.2 — patterns are primary evidence)
- Authority: 0.4 (senior AE)
- Specificity: 0.7 (specific phrases used)
- Consistency: 0.4 (single source)
- Category: CONVERSATIONAL (0.85 adapted)
- **Adapted score: (1.0×0.30 + 0.5×0.25 + 0.4×0.20 + 0.7×0.15 + 0.4×0.10) × 0.85 = 0.552**

This puts the transcript well above the 0.5 deep-fetch threshold, ensuring conversational sources meaningfully contribute to guideline generation.

### When to Apply

Apply adaptive scoring when:
- Phase 2 triage produces zero AUTHORITATIVE sources
- Flag in the discovery report: "No formal brand guidelines found — scoring adapted to weight conversational and operational sources higher"

## Triage Decision Criteria

### Include in Deep Fetch (Top 5-15 sources)
- Ranked score > 0.5
- All AUTHORITATIVE sources regardless of score
- At least one source per category if available (this overrides the score threshold)
- At least one source per platform if available

### Flag for Review
- Sources with conflicting information
- STALE sources that may still be referenced by teams
- Sources with high specificity but low authority

### Exclude
- Ranked score < 0.1
- Clearly irrelevant results (e.g., "brand" used in product name, not brand guidelines)
- Duplicate content already captured from another platform
````

</details>
