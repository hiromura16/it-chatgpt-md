# 調査から知見をまとめる

[総合目次](../../../README.md) ｜ [プロダクト管理](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/skills/synthesize-research/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`product-management/skills/synthesize-research/SKILL.md`

## 定義情報

- 登録名　`synthesize-research`
- 用途　インタビュー、アンケート、フィードバックから構造化されたインサイトへのシンテサイズ ユーザー調査。インタビューノートの山積み、アンケート回答、または感性を上げるためのサポートチケット、テーマ抽出、頻度や影響による検索順位付け、またはロードマップの推奨事項に未加工フィードバックをオンにする必要があるときに使用します。
- 引数の例　"<research topic or question>"


# シンテサイズ研究

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

複数のソースから構成されたインサイトや推奨事項にユーザーリサーチを合成します。

## 使い方

``````text
/synthesize-research $ の費用
``````

## 作業の流れ

### 1. 収集研究の入力

任意の組み合わせから研究を受け入れる:
- **テキストを貼り付ける** : インタビューノート、トランスクリプト、アンケート回答、フィードバック
- **アップロードされたファイル** : 研究文書、スプレッドシート、記録集約
- **～ナレッジベース～**(接続されている場合):研究文書、インタビューノート、調査結果を検索
- **～ユーザーフィードバック～**(接続されている場合): 最近のサポートチケット、機能リクエスト、バグレポートをプルする
- **～製品分析～**(接続した場合):使用データ、ファネルメトリック、行動データを取り出す
- **～前回転写～**(接続した場合):インタビュー録画、会議要約、ディスカッションノートをプル

ユーザーが持っているものを尋ねる:
- どのような研究?(インタビュー、調査、ユーザビリティテスト、分析、サポートチケット、セールスコールノート)
- 参加者の何人かのソース
- 特定の質問や仮説は、彼らが調査していますか?
- この研究がどのような決定を通知しますか?

### 2. 研究の処理

各ソースの抽出物:
- **主な観察** ユーザーが何を言って、何をしたり、経験したりしたのですか?
- **見積り** : 重要なポイントを提示するVerbatim引用符
- **行動規範** : 実際に何をしたか(vs は、彼らが何をしていると言ったのか)
- **痛みのポイント** : 不満、回避策、および未測定の要求
- **正信号** : うまくいくもの、喜びの瞬間
- **背景** : ユーザーセグメント、ユースケース、体験レベル

### 3. テーマとパターンを特定する

テーマ分析を適用 — 下記の**総合研究機構**を参照してください。 テーマ分析、アフィニティマッピング、および三角化技術に関する詳細なガイダンス。

グループ観察をテーマにし、参加者の頻度をカウントし、インパクト重大性を評価する。矛盾や驚きに注意して下さい。

優先行列を作成する:
- **高周波+高い衝撃** : 優先順位の上位
- **低い頻度+高い影響** : 特定のセグメントの重要性
- **高周波+低い影響** : 生活の質向上
- **低い頻度 + 低い影響** : 注意点が優先する

### 4. 合成を生成

構造化された研究の統合を作り出して下さい:

#### 研究概要
- 方法論:どのような研究、参加者/ソースの何種類
- 研究課題: 学びに着目したこと
- 時間枠:研究が行われたとき

#### 主要ファインディング
各主要所見(5-8名)の場合
- **ステートメントの検索** : 洞察を記述する1つの明確な文章
- **証拠** : 見積、データポイント、または観察(ソースアトリビューション付き)をサポート
- **頻度:**: 参加者の何人か、またはソースがこの検索をサポートしているか
- **ソリューション** : ユーザーの体験やビジネスに大きく影響する
- **機密レベル** : 高(強力な証拠)、中(集約)、低(早期信号)

優先順位(頻度×影響)による結果の注文。

#### ユーザーセグメント/ペルソナ
研究が異なるユーザーセグメントを明らかにした場合:
- セグメント名と説明
- 主な特性と行動
- ユニークなニーズと痛みのポイント
- データが利用可能である場合のサイズ推定

#### 機会エリア
発見に基づいて、機会領域を特定します。
- ユーザーが必要とするものは何メートルか観察されないですか
- 現在のソリューションが不足している場所
- 新たな機能が価値をロック解除する
- 潜在的な影響によって優先される

#### おすすめ商品
具体的で実用的な推奨事項:
- ビルド、変更、または調査の新機能
- 特定の検索結果に戻る
- インパクトとフィージビリティを優先

#### 質問を開く
研究が答えなかったこと:
- 理解のギャップ
- さらなる調査が必要な地域
- フォローアップ研究方法を提案

### 5. 見直しおよび拡張

合成を発生させた後:
- どんな発見でもより多くの細部か別の組み立てを必要としたら尋ねて下さい
- 特定のアーティファクトを生成するオファー: 人文文書、機会マップ、研究発表
- オープンソースの研究開発計画を策定し、オープンな質問を
- 製品のインプリケーションを起草するオファー(どのようにしてロードマップに影響を与えるべきか)

## 総合研究機構

### テーマ分析
定性研究の合成のためのコアメソッド:

1. **家族の愛** : すべてのデータを読んでください。 何もコーディングする前に、全体的な風景の感じを得る。
2. **初期コーディング** : 体系的にデータを通過します。各観察、引用符、または記述コードでのデータポイントをタグ付けします。コードと寛大にしてください。後で分割するよりもマージするのは簡単です。
3. **テーマ開発** : 参加者テーマにグループ関連コードを組む。研究課題に関連して、データについて重要なものを捉えるテーマ。
4. **テーマレビュー** : テーマをデータからチェックします。各テーマは十分な証拠がありますか?テーマはそれぞれ異なるですか?彼らは、一貫性のある物語を伝えますか?
5. **テーマの改良** : 各テーマを明確に定義し、名前を付けます。各テーマがキャプチャする内容の1〜2文の説明を書きます。
6. **レポート** : 支援証拠を提示して、テーマを調べる

### アフィリエイトマッピング
観察をグループ化するための共同方法:

1. **キャプチャの観察** : それぞれ異なる観察、引用符、またはデータポイントを別注記として書き込む
2. **クラスター** : 類似性に基づいてグループ関連のメモをまとめました。事前に定義されていないカテゴリは、データから出現させます。
3. **ラベルクラスター** : 各クラスターに共通スレッドをキャプチャする記述名を付与
4. **集客員の整理** : パターンが出現するとクラスターを上位に整理する
5. **テーマを特定する** : クラスターとその関係は、重要なテーマを明らかにします

**親和なマッピングのヒント**:
- メモごとの1つの観察。複数のインサイトを組み合わせないでください。
- クラスター間でメモを自由に移動させる。最初のグループ化は、ほとんど最高のものではない。
- クラスターが大きすぎると、複数のテーマが含まれている可能性があります。それを分割します。
- アウトリエは興味深い。すべての観察をクラスターに強制しないでください。
- 集合のプロセスは、出力として価値があります。共有理解を構築します。

### トライアンジェレーション
複数のデータソースを組み合わせて、検索を強化:

- **方法論的三角化** : 同じ質問、異なるメソッド(インタビュー+アンケート+分析)
- **ソースの三角化** : 同じ方法、異なる参加者またはセグメント
- **一時的な三角化** : 異なる点で同じ観察

複数のソースとメソッドでサポートされている検索は、単一のソースによってサポートされているものよりもはるかに強くなります。 ソースが不一致すると、それは興味深いです。異なるユーザーセグメントやコンテキストを明らかにするかもしれません。

## インタビューノート分析

### インタビューノートからインサイトを抽出する
各インタビューでは、以下を識別します。

**展望室** 参加者が何をしたか、経験、感情を記述するのか
- 行動(何をするか)と態度(彼らが考える/感じているもの)を区別する
- 注意: いつ、どこ、誰と、どのくらいの頻度で
- フラグの回避策 — これらは偽装で必要

**直接引用符** : パワフルなポイントを記述するVerbatimステートメント
- よい引用は、一般的なものではなく、特異的で鮮やかなです
- 参加者型に属性をつけない名前:「エンタープライズ管理者、200人チーム」ではなく「サラ」
- 引用は証拠ではなく、発見です。 引用は、引用が意味するものの解釈です。

**行動対記載された好み** : 希望するSAYとは、どんな人が違うのか
- 行動観察は、指示された好みよりも強い証拠です
- 参加者が「私はXを機能させたい」と述べた場合、ワークフローは同様の機能を使用しないことを示しています。矛盾に注意しましょう
- 実際の行動を通して明らかにされた好みを探します

**強度の信号**: 参加者にどのくらいの参加をすれば良いですか?
- 感情的な言語: 不満、興奮、辞任
- 頻度:この問題に遭遇する頻度
- 回避策:問題の周りの作業を費やすどのくらいの努力
- 影響:物事が間違って行くときの結果は何ですか

### クロス・インタビュー解析
個別インタビューの処理後:
- パターンを探します。複数の参加者に観察が表示されるか?
- 注意:各テーマに何人の参加者が言及したか?
- セグメントを特定:異なる種類のユーザーが異なるパターンを持っているのですか?
- 表面矛盾:参加者が同意しない場所?これは、有意義なセグメントを明らかにすることが多い。
- 驚きを見つける:あなたの前の前提に挑戦する?

## 調査データ解釈

### 定量的調査分析
- **応答速度** : 代表者がサンプルをどのように代表しているか?低応答率はバイアスを導入する可能性がある。
- **分布** : 応答の形を調べるだけでなく、平均値。 二項分布(ロット1と5秒)は、通常の分布(ロット3秒)よりも異なる物語を語る。
- **セグメント** : ユーザーセグメントによる応答を破棄します。集計は重要な違いを隠すことができます。
- **統計的意義** : 小さなサンプルでは、小さめの差から結論を描き出すことに気付く。
- **Benchmarkの比較** : 業界ベンチマークや以前のアンケートに比べ、スコアはどのように比較しますか?

### エンドエンド調査対応分析
- インタビューノートのミニなど、オープンエンドの応答を扱います
- テーマごとに各応答をコードする
- 応答間でテーマの頻度をカウント
- 各テーマの代表的な引用を引っ張って下さい
- 未回答の反応に現れたテーマを探しますが、構造的な質問では見ません。これらは、あなたが尋ねていなかったものです

### 共通の調査の分析の間違い
- 分布なしで平均を報告する。 3.5の平均は、誰もがそれが暗闇や半分の愛であることを意味します。
- 不応答性偏差を無視する。反応しなかった人は、体系的に異なる可能性があります。
- 過熱小差を抑える。NPSの0.1ポイント変更は、信号ではなくノイズです。
- シンバートを間隔データとして扱います。 「強く同意する」と「同意する」の違いは、「同意する」と「ニュートラル」のどちらかと必ずしも同じではありません。
- 相互結紮における苛立ちとの相関を混乱させる。

## 定性的および定量的な洞察を結合する

### Qual-Quantフィードバックループ
- **予選第1位** : インタビューと観察は何が起こっているのか、WHYを明らかにします。彼らは仮説を生成します。
- **定量的検証** : 調査と分析では、HOW MUCHとWHOW MANYが明らかにされます。これらは、スケールで仮説をテストします。
- **定性深層** : 定量的な方法に戻り、予期しない量的結果を知ることができます。

### 統合戦略
- 量的データを使用して、定性的な検索を優先します。使用データが多くのユーザーに影響を与える場合に、インタビューからテーマがより重要です。
- 量的異常を記述するために定性データを使用します。保持の低下は数です;インタビューは、それは変更を打ち込む混乱のためにそれを示しています。
- 現時点では、調査対象の利用者がX(調査)で難しさを報告する「47%」と、インタビューではY(定性的発見)によるものだ。

### ソースが消えるとき
- 量的および定性的な源は別の物語を言うかもしれません。これは信号、間違いではないです。
- 異なる人口が測定されているため、意見が異なっているかどうかをチェックする
- 記載された設定(調査)が実際の動作とは異なるかどうかをチェックしてください(分析)
- 量的質問がキャプチャしたと思うものをキャプチャしたかどうかをチェック
- 相手を正直に報告し、ソースを選ぶのではなくさらに調べる

## 研究者のペルソナ開発

### 建物の証拠に基づくペルソナ
ペルソスは、想像力ではなく、研究データから出現するべきである:

1. **行動パターンを特定する** : 類似した行動、目標、および参加者の状況を把握する
2. **変数の区別を定義する** : 別のクラスターと異なる次元は?(例、会社規模、技術スキル、使用頻度、プライマリユースケース)
3. **ペルソナプロファイルを作成する** : 各行動クラスターの場合:
   - 名前と簡単な説明
   - 重要な行動と目標
   - 痛みのポイントとニーズ
   - コンテキスト(ロール、会社、ツール)
   - 代表的な引用
4. **データを検証する** : 量的データを使用して、各ペルソナセグメントをサイズできますか?

### ペルソナテンプレート
``````text
[ペルソナ名] — [1行目の説明]

誰がいるのか:
- 役割、会社のタイプ/サイズ、経験のレベル
- 製品の使い方/スタート

彼らが達成しようとしているもの:
- 第一次目標と仕事を遂行する
- 成功を測定する方法

それらはプロダクトを使用する方法:
- 利用頻度および深さ
- ワークフローと機能のキー
- ツールは、この製品と一緒に使用

主苦痛ポイント:
- トップ3の不満やアンメットのニーズ
- 開発してきたワークアラウンド

彼らが価値するもの:
- ソリューションの中で最も重要であるもの
- それらがスイッチかチューンをするか作るもの

代表的な引用:
- 2-3 このペルソナの視点を捉える動詞引用
``````

### 共通ペルソナ・ミズタケ
- 人口統計的パーソナ: 行動の代わりに age/gender/location で定義します。行動予測は、製品が人口統計よりも優れている必要があります。
- トーオは多くのペルソナ:3-5は甘い場所です。それ以上、彼らは実用的なものではありません。
- フィクショナルペルソナ:研究データではなく、前提に基づいて構成される。
- 静的ペルソナ:製品や市場が進化するにつれて更新されることはありません。
- 暗黙のないペルソナ:製品決定を変更しないペルソナは有用ではありません。

## 機会サイジング

### 機会のサイズを推定する
各研究の発見や機会エリアについては、見積り:

- **アドレス指定可能なユーザー**: 利用者がこのアドレスにどのように役立つか?製品分析、調査データ、市場データを見積もりに利用することができます。
- **頻度:**: 影響を受けたユーザーがこの問題に遭遇する頻度は?(毎日、週毎に1回)
- **重症度** : 問題が発生したときに、利用者に影響するのはどれくらいですか?(ブロッカー、大幅な摩擦、軽微な迷惑)
- **支払いの意思** : このドライブのアップグレード、保持、新規顧客獲得に対処しますか?

### 機会の規模
簡単な行列の機会をスコア:

- **ソリューション** : (影響を受けたユーザ) x(周波数) x(重度) = 衝撃スコア
- **証拠の強さ** : 発見に自信があるのは?(複数のソース > 単一ソース、行動データ > 設定)
- **戦略的アライメント** : 会社の戦略と製品ビジョンに合わせる機会はありますか?
- **フィージビリティ** : 実際に対処できますか?(技術的実現可能性、リソースの可用性、影響への時間)

### プレゼン機会サイジング
- 前提と自信の水準について透明にして下さい
- 数学:「サポートチケットのボリュームに基づいて、月1回あたりの約2,000人のユーザーがこの問題に遭遇しました。インタビューデータは60%を示唆しています。」
- 誤った精度ではなく範囲を使う:「これは1,500～2,500人のユーザー月」ではなく、「これは2,137人のユーザー月々に影響する」
- 互いに機会を比較して、相対的なランキングを作成するだけでなく、絶対的なスコア

## 出力形式

明確なヘッダーと構造化されたフォーマットを使用してください。各検索は、独自の上で立っているはずです。読者は、すべての単一の検索を読んで、残りの部分を読むことなく理解できるようにする必要があります。

## ヒント

- データを話しましょう。 事前に決定された物語に見つかりを強制しないでください。
- ユーザーが何を言うか、何をしているのかを区別します。行動データは、記載された好みよりも強いです。
- 引用は強力な証拠です。参加者タイプ(名前ではなく)に帰属して、寛大にそれらを含めます。
- 自信レベルについて明示的である。 2つのインタビューから見つけることは、結論ではなく仮説です。
- データの矛盾は、不便ではなく興味深いものです。 彼らはしばしば異なるユーザーセグメントを明らかにします。
- 推奨事項は、動作するのに十分である必要があります。 "オンボーディングの改善"は実行できません。 「セットアップフローに進捗インジケータを追加」はあります。
- あまりにも多くのテーマを合成するために、温度に抵抗します。 5-8の強力な発見は、20弱のものよりも優れています。

---

<details>
<summary>原文を開く</summary>

````text
---
name: synthesize-research
description: Synthesize user research from interviews, surveys, and feedback into structured insights. Use when you have a pile of interview notes, survey responses, or support tickets to make sense of, need to extract themes and rank findings by frequency and impact, or want to turn raw feedback into roadmap recommendations.
argument-hint: "<research topic or question>"
---

# Synthesize Research

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Synthesize user research from multiple sources into structured insights and recommendations.

## Usage

```
/synthesize-research $ARGUMENTS
```

## Workflow

### 1. Gather Research Inputs

Accept research from any combination of:
- **Pasted text**: Interview notes, transcripts, survey responses, feedback
- **Uploaded files**: Research documents, spreadsheets, recordings summaries
- **~~knowledge base** (if connected): Search for research documents, interview notes, survey results
- **~~user feedback** (if connected): Pull recent support tickets, feature requests, bug reports
- **~~product analytics** (if connected): Pull usage data, funnel metrics, behavioral data
- **~~meeting transcription** (if connected): Pull interview recordings, meeting summaries, and discussion notes

Ask the user what they have:
- What type of research? (interviews, surveys, usability tests, analytics, support tickets, sales call notes)
- How many sources / participants?
- Is there a specific question or hypothesis they are investigating?
- What decisions will this research inform?

### 2. Process the Research

For each source, extract:
- **Key observations**: What did users say, do, or experience?
- **Quotes**: Verbatim quotes that illustrate important points
- **Behaviors**: What users actually did (vs what they said they do)
- **Pain points**: Frustrations, workarounds, and unmet needs
- **Positive signals**: What works well, moments of delight
- **Context**: User segment, use case, experience level

### 3. Identify Themes and Patterns

Apply thematic analysis — see **Research Synthesis Methodology** below for detailed guidance on thematic analysis, affinity mapping, and triangulation techniques.

Group observations into themes, count frequency across participants, and assess impact severity. Note contradictions and surprises.

Create a priority matrix:
- **High frequency + High impact**: Top priority findings
- **Low frequency + High impact**: Important for specific segments
- **High frequency + Low impact**: Quality-of-life improvements
- **Low frequency + Low impact**: Note but deprioritize

### 4. Generate the Synthesis

Produce a structured research synthesis:

#### Research Overview
- Methodology: what types of research, how many participants/sources
- Research question(s): what we set out to learn
- Timeframe: when the research was conducted

#### Key Findings
For each major finding (aim for 5-8):
- **Finding statement**: One clear sentence describing the insight
- **Evidence**: Supporting quotes, data points, or observations (with source attribution)
- **Frequency**: How many participants/sources support this finding
- **Impact**: How significantly this affects the user experience or business
- **Confidence level**: High (strong evidence), Medium (suggestive), Low (early signal)

Order findings by priority (frequency x impact).

#### User Segments / Personas
If the research reveals distinct user segments:
- Segment name and description
- Key characteristics and behaviors
- Unique needs and pain points
- Size estimate if data is available

#### Opportunity Areas
Based on the findings, identify opportunity areas:
- What user needs are unmet or underserved
- Where do current solutions fall short
- What new capabilities would unlock value
- Prioritized by potential impact

#### Recommendations
Specific, actionable recommendations:
- What to build, change, or investigate further
- Tied back to specific findings
- Prioritized by impact and feasibility

#### Open Questions
What the research did not answer:
- Gaps in understanding
- Areas needing further investigation
- Suggested follow-up research methods

### 5. Review and Extend

After generating the synthesis:
- Ask if any findings need more detail or different framing
- Offer to generate specific artifacts: persona documents, opportunity maps, research presentations
- Offer to create follow-up research plans for open questions
- Offer to draft product implications (how findings should influence the roadmap)

## Research Synthesis Methodology

### Thematic Analysis
The core method for synthesizing qualitative research:

1. **Familiarization**: Read through all the data. Get a feel for the overall landscape before coding anything.
2. **Initial coding**: Go through the data systematically. Tag each observation, quote, or data point with descriptive codes. Be generous with codes — it is easier to merge than to split later.
3. **Theme development**: Group related codes into candidate themes. A theme captures something important about the data in relation to the research question.
4. **Theme review**: Check themes against the data. Does each theme have sufficient evidence? Are themes distinct from each other? Do they tell a coherent story?
5. **Theme refinement**: Define and name each theme clearly. Write a 1-2 sentence description of what each theme captures.
6. **Report**: Write up the themes as findings with supporting evidence.

### Affinity Mapping
A collaborative method for grouping observations:

1. **Capture observations**: Write each distinct observation, quote, or data point as a separate note
2. **Cluster**: Group related notes together based on similarity. Do not pre-define categories — let them emerge from the data.
3. **Label clusters**: Give each cluster a descriptive name that captures the common thread
4. **Organize clusters**: Arrange clusters into higher-level groups if patterns emerge
5. **Identify themes**: The clusters and their relationships reveal the key themes

**Tips for affinity mapping**:
- One observation per note. Do not combine multiple insights.
- Move notes between clusters freely. The first grouping is rarely the best.
- If a cluster gets too large, it probably contains multiple themes. Split it.
- Outliers are interesting. Do not force every observation into a cluster.
- The process of grouping is as valuable as the output. It builds shared understanding.

### Triangulation
Strengthen findings by combining multiple data sources:

- **Methodological triangulation**: Same question, different methods (interviews + survey + analytics)
- **Source triangulation**: Same method, different participants or segments
- **Temporal triangulation**: Same observation at different points in time

A finding supported by multiple sources and methods is much stronger than one supported by a single source. When sources disagree, that is interesting — it may reveal different user segments or contexts.

## Interview Note Analysis

### Extracting Insights from Interview Notes
For each interview, identify:

**Observations**: What did the participant describe doing, experiencing, or feeling?
- Distinguish between behaviors (what they do) and attitudes (what they think/feel)
- Note context: when, where, with whom, how often
- Flag workarounds — these are unmet needs in disguise

**Direct quotes**: Verbatim statements that powerfully illustrate a point
- Good quotes are specific and vivid, not generic
- Attribute to participant type, not name: "Enterprise admin, 200-person team" not "Sarah"
- A quote is evidence, not a finding. The finding is your interpretation of what the quote means.

**Behaviors vs stated preferences**: What people DO often differs from what they SAY they want
- Behavioral observations are stronger evidence than stated preferences
- If a participant says "I want feature X" but their workflow shows they never use similar features, note the contradiction
- Look for revealed preferences through actual behavior

**Signals of intensity**: How much does this matter to the participant?
- Emotional language: frustration, excitement, resignation
- Frequency: how often do they encounter this issue
- Workarounds: how much effort do they expend working around the problem
- Impact: what is the consequence when things go wrong

### Cross-Interview Analysis
After processing individual interviews:
- Look for patterns: which observations appear across multiple participants?
- Note frequency: how many participants mentioned each theme?
- Identify segments: do different types of users have different patterns?
- Surface contradictions: where do participants disagree? This often reveals meaningful segments.
- Find surprises: what challenged your prior assumptions?

## Survey Data Interpretation

### Quantitative Survey Analysis
- **Response rate**: How representative is the sample? Low response rates may introduce bias.
- **Distribution**: Look at the shape of responses, not just averages. A bimodal distribution (lots of 1s and 5s) tells a different story than a normal distribution (lots of 3s).
- **Segmentation**: Break down responses by user segment. Aggregates can mask important differences.
- **Statistical significance**: For small samples, be cautious about drawing conclusions from small differences.
- **Benchmark comparison**: How do scores compare to industry benchmarks or previous surveys?

### Open-Ended Survey Response Analysis
- Treat open-ended responses like mini interview notes
- Code each response with themes
- Count frequency of themes across responses
- Pull representative quotes for each theme
- Look for themes that appear in open-ended responses but not in structured questions — these are things you did not think to ask about

### Common Survey Analysis Mistakes
- Reporting averages without distributions. A 3.5 average could mean everyone is lukewarm or half love it and half hate it.
- Ignoring non-response bias. The people who did not respond may be systematically different.
- Over-interpreting small differences. A 0.1 point change in NPS is noise, not signal.
- Treating Likert scales as interval data. The difference between "Strongly Agree" and "Agree" is not necessarily the same as between "Agree" and "Neutral."
- Confusing correlation with causation in cross-tabulations.

## Combining Qualitative and Quantitative Insights

### The Qual-Quant Feedback Loop
- **Qualitative first**: Interviews and observation reveal WHAT is happening and WHY. They generate hypotheses.
- **Quantitative validation**: Surveys and analytics reveal HOW MUCH and HOW MANY. They test hypotheses at scale.
- **Qualitative deep-dive**: Return to qualitative methods to understand unexpected quantitative findings.

### Integration Strategies
- Use quantitative data to prioritize qualitative findings. A theme from interviews is more important if usage data shows it affects many users.
- Use qualitative data to explain quantitative anomalies. A drop in retention is a number; interviews reveal it is because of a confusing onboarding change.
- Present combined evidence: "47% of surveyed users report difficulty with X (survey), and interviews reveal this is because Y (qualitative finding)."

### When Sources Disagree
- Quantitative and qualitative sources may tell different stories. This is signal, not error.
- Check if the disagreement is due to different populations being measured
- Check if stated preferences (survey) differ from actual behavior (analytics)
- Check if the quantitative question captured what you think it captured
- Report the disagreement honestly and investigate further rather than choosing one source

## Persona Development from Research

### Building Evidence-Based Personas
Personas should emerge from research data, not imagination:

1. **Identify behavioral patterns**: Look for clusters of similar behaviors, goals, and contexts across participants
2. **Define distinguishing variables**: What dimensions differentiate one cluster from another? (e.g., company size, technical skill, usage frequency, primary use case)
3. **Create persona profiles**: For each behavioral cluster:
   - Name and brief description
   - Key behaviors and goals
   - Pain points and needs
   - Context (role, company, tools used)
   - Representative quotes
4. **Validate with data**: Can you size each persona segment using quantitative data?

### Persona Template
```
[Persona Name] — [One-line description]

Who they are:
- Role, company type/size, experience level
- How they found/started using the product

What they are trying to accomplish:
- Primary goals and jobs to be done
- How they measure success

How they use the product:
- Frequency and depth of usage
- Key workflows and features used
- Tools they use alongside this product

Key pain points:
- Top 3 frustrations or unmet needs
- Workarounds they have developed

What they value:
- What matters most in a solution
- What would make them switch or churn

Representative quotes:
- 2-3 verbatim quotes that capture this persona's perspective
```

### Common Persona Mistakes
- Demographic personas: defining by age/gender/location instead of behavior. Behavior predicts product needs better than demographics.
- Too many personas: 3-5 is the sweet spot. More than that and they are not actionable.
- Fictional personas: made up based on assumptions rather than research data.
- Static personas: never updated as the product and market evolve.
- Personas without implications: a persona that does not change any product decisions is not useful.

## Opportunity Sizing

### Estimating Opportunity Size
For each research finding or opportunity area, estimate:

- **Addressable users**: How many users could benefit from addressing this? Use product analytics, survey data, or market data to estimate.
- **Frequency**: How often do affected users encounter this issue? (Daily, weekly, monthly, one-time)
- **Severity**: How much does this issue impact users when it occurs? (Blocker, significant friction, minor annoyance)
- **Willingness to pay**: Would addressing this drive upgrades, retention, or new customer acquisition?

### Opportunity Scoring
Score opportunities on a simple matrix:

- **Impact**: (Users affected) x (Frequency) x (Severity) = impact score
- **Evidence strength**: How confident are we in the finding? (Multiple sources > single source, behavioral data > stated preferences)
- **Strategic alignment**: Does this opportunity align with company strategy and product vision?
- **Feasibility**: Can we realistically address this? (Technical feasibility, resource availability, time to impact)

### Presenting Opportunity Sizing
- Be transparent about assumptions and confidence levels
- Show the math: "Based on support ticket volume, approximately 2,000 users per month encounter this issue. Interview data suggests 60% of them consider it a significant blocker."
- Use ranges rather than false precision: "This affects 1,500-2,500 users monthly" not "This affects 2,137 users monthly"
- Compare opportunities against each other to create a relative ranking, not just absolute scores

## Output Format

Use clear headers and structured formatting. Each finding should stand on its own — a reader should be able to read any single finding and understand it without reading the rest.

## Tips

- Let the data speak. Do not force findings into a predetermined narrative.
- Distinguish between what users say and what they do. Behavioral data is stronger than stated preferences.
- Quotes are powerful evidence. Include them generously, with attribution to participant type (not name).
- Be explicit about confidence levels. A finding from 2 interviews is a hypothesis, not a conclusion.
- Contradictions in the data are interesting, not inconvenient. They often reveal distinct user segments.
- Recommendations should be specific enough to act on. "Improve onboarding" is not actionable. "Add a progress indicator to the setup flow" is.
- Resist the temptation to synthesize too many themes. 5-8 strong findings are better than 20 weak ones.
````

</details>
