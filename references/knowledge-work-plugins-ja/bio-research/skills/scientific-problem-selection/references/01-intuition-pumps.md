# SKILL:科学的問題点の検出ポンプ

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/scientific-problem-selection/references/01-intuition-pumps.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/scientific-problem-selection/references/01-intuition-pumps.md`

# SKILL:科学的問題点の検出ポンプ

## 概要
この技術は、科学者が体系的なプロンプト(「直感ポンプ」)を提供し、共通の発想トラップを特定することによって、高品質の研究アイデアを生成するのに役立ちます。ほとんどの生物学的および化学的科学プロジェクトが関与するフレームワークに基づいて **システムを解析し、測定し、データを分析する** , このスキルは、彼らがキャリアの年を費やす方法に著しく影響することができる構造化された考えを介してユーザーを導きます.

## コアフレームワーク

### 科学的作業の3つの柱
研究は、一般的にこれらのカテゴリの一つに落ちる, 各2つの次元:

**PERTURBATION**
- *Logic*: 生物系を操作するためのノベルな方法(例えば、CRISPRを使用してディープ・ミューテーション・スキャン)
- *Technology*: 操作のための新しいツール(ベースエディタの開発、全ゲノムCRISPRライブラリの作成など)

**MEASUREMENT**  
- ※Logic*: 既存の測定ツールのノベル適用(例、肝臓線維症を研究するためにクリアーする組織)
- ※技術*:新測定機能(組織クリアリング技術、超解像顕微鏡)を開発

**THEORY/COMPUTATION**
- *Logic*: 発見をするために計算ツールを使用して(例えば、AlphaFoldを適用してタンパク質関数を識別)
- ※技術*:新しいアルゴリズムやモデルの構築(例えば、生物的データのための機械学習アーキテクチャの開発)

ユーザーがどの象がそのニッチやガイドの提案を識別するのに役立つかを理解する。

## スキルワークフロー

### フェーズ1:初期の発見質問(5-10分)

直感ポンプに潜入する前に、Claudeはユーザーを尋ねてコンテキストを集めるべきです。

1. **ユーザーの一般研究領域やフィールドとは?**(例:免疫学、合成生物学、神経科学、タンパク質工学)

2. **科学について最もユーザーに最も刺激するものは何ですか?**
   - 新規ツール・技術の構築
   - 基本原則を発見する?
   - 実用的な問題の解決?
   - 動的プロセスを理解する?

3. **ユーザーの既存の強みは何ですか?**(全ての適用を選択)
   - 特定の技術(リスト)
   - 計算スキル
   - 独自のシステム/モデルへのアクセス
   - 特定の領域におけるドメインの専門知識

4. **現在の制約:**
   - 今回のプロジェクトでは、時間枠が異なりますか?(月/年)
   - リソースは利用できますか?
   - 既存の作品に接続したり、新しい作業を始めることができますか?

5. **1-5のスケールでは、現在のアイデアをユーザーに評価する方法は?**
   - 成功の可能性: 1 (非常に危険) へ 5 (非常に可能)
   - 潜在的な影響: 1 (増分) から 5 (伝達)

### フェーズ2:直感ポンプを適用

ユーザーの応答に基づいて、Claudeは、このリストから関連する直観ポンプを通してそれらを導く必要があります。

#### 直感ポンプ#1:システム的に作る
**プロンプト:** 任意の一オフのパーチャレーションや測定を取り、それを系統的にします。

**例**
- 1つの酵素を突然変異させる代わりに、全酵素家族を渡る運動パラメータを測定して下さい
- 1つのCRISPRの変異剤の代わりに→トランスクリプト読み出しが付いているgenome-wideスクリーン
- 数千の条件を越える1つの条件→の高いスループットのイメージ投射の代り

**ユーザーのためのプロンプト:** フィールドで実験を1回オフすると、系統的な調査が得られるのは?

#### 直感ポンプ #2:技術の限界を特定する
**プロンプト:** 使用する技術の基本的な制限は何ですか?これらの制限は機会です。

**例**
- 分裂限界→超解像顕微鏡を超えてマイクロコピーは解決できません
- DNA合成は、完全なゲノムを作ることができません → アセンブリ方法を開発
- 遺伝子スクリーンは、正確な入力が、非推奨出力→高次元の読み出しを開発している
- 遺伝子のコズをひとつに行ないますが、ネットワークは複雑ですが、コンバイマトリアルなパーチャネーション方法を開発

**ユーザーのためのプロンプト:** テクノロジーの制限が最も不満ですか?その制限を機会に変える方法は?

#### 直感ポンプ #3:「想像できない」テスト
**プロンプト:** 未来を想像できないのは、○○__が存在しないけれど、まだ存在しない。

**例**
- 弊社のような高効率な酵素を設計する能力は、他のタンパク質を設計します
- 生体編集ペイロードを任意のセルタイプに送る能力
- 分子分解能で生細胞の3Dトーモグラフィイメージング
- RNA-seqのスループットによるプロテオムスケールシーケンシング

**ユーザーのためのプロンプト:** 自分のフィールドにまだ存在していないが、どのような機能が不快に見えるの?

#### 直感ポンプ #4:静的対動的理解
**プロンプト:** 生物的「部分リスト」を理解し、動的プロセスをほとんど理解しません。

**主要な洞察:** ほとんどの観察は、単一タイムポイント、単価フォーマットです。しかし、生物学的システムは、グランドセントラルステーションや金融システムを介してお金の流れのような動的です。

**例**
- 車のエンジンでキーを回すことを理解しているような成長因子の信号を理解する
- タイムレゾル化セルは、開発全体を通してラインアレイトを伴います
- リアルタイムの経路を通した代謝フラックス

**ユーザーのためのプロンプト:** フィールドの動的処理は、静的なスナップショットとして観察しますか? 完全な気質または空間的動体をキャプチャする方法

#### 直感ポンプ #5: 新しい軸を選ぶ
**プロンプト:** ダイナミックなプロセスのx軸として、ほぼ常に時間を使用します。他の座標はどのようなものを使うことができますか?

**事例:** 時間の代わりに、「感染進行」マーカーを使用して、非同期セルを監視できるようにします

**ユーザーのためのプロンプト:** どのような非一時的な座標がシステムの新しい生物学を明らかにできますか?

#### 直感ポンプ #6:技術プラットフォームを作成する
**プロンプト:** 質問に答える代わりに、多くの質問を可能にするプラットフォームを構築できますか?

**例**
- 細胞内ターゲットの抗体(細胞外だけではありません)
- 望ましくないセル状態に到達するために必要な知覚を予測するAI
- 普遍的なgenome配達車

**ユーザーのためのプロンプト:** フィールドが質問をしているか、どのようなプラットフォームが変化しますか?

#### 直感ポンプ #7: 吠えていない犬
**プロンプト:** 何かが存在したり、起こることがないのはなぜですか? 存在として、アッセンスが有益なものになるでしょう。

**例**
- なぜヒト皮膚にグラムネガティブ細菌が存在しないのですか?
- なぜ、触媒活性酵素が進化を経つと、なぜですか?
- なぜ特定の組織に特定の細胞タイプが存在しないのですか?

**ユーザーのためのプロンプト:** フィールドに不在のパズルは?

### フェーズ3:一般的なトラップを回避する

アイデアを生成した後、それらを批判的に評価しなければなりません。最も一般的なトラップは次のとおりです。

#### 罠#1:トリュフハウンド
**警告:** 生物学的輸入の質問に失敗したシステムや技術でとても良いことはありません。

**悪い:** 「翼開発におけるp190ロガプの役割とは?」 
**より良い:** 「翼開発を制御するための経路とシトケルトン座標のシグナル伝達方法は?」

**セルフチェック:** 生物学的好奇心や、ユーザーが技術的に利用できるものによって、問題は?

#### ゴミ箱 #2:既存ツールを新システムに適用
**警告:** 「自分の生物の中でCRISPRを使う」は、混雑や増分リズムが重要である。

**動作する時:** ユーザーがこの機能を必要とするフィールドを有効にします。
**失敗するとき:** 既に広く適用されているツール。コントリビューションは増分される

**セルフチェック:** このツールアプリケーションは、新しい生物学的質問を開くか、既存の観察を拡張するのか? Claudeは、ユーザーがこの正直に評価するのに役立ちます。

#### 罠#3:最初のアイデアにジャンプ
**警告:** 懐疑主義ではなく、反復でアイデアを扱います。 確認のバイアスはすぐに設定します。

**より良いアプローチ:** ユーザーは、自分の時間を盗むためにしようとするリーチのような新しいアイデアを扱います。 ワーツを探してください。 並列して比較店でいくつかのアイデアを開発します。

**セルフチェック:** ユーザーは、少なくとも3-5の代替アプローチで批判的に評価されていますか?

#### 罠#4: Too多くの固定パラメータ
**警告:** プリセットで多すぎるパラメータを修正すると、技術の適用が悪い。

**オーバーコントレインの事例:** 「腫瘍微環境における抗原表現細胞とT細胞相互作用を研究するために、空間的トランスクリプトを使用します。」
- この修正: テクニック(空間トランスクリプト)、セルタイプ、コンテキスト
- いかなる仮定も失敗した場合、プロジェクトは失敗します

**セルフチェック:** 開始前に2つのパラメータをユーザが固定しているか?

#### 罠#5:Tooの欠陥は変数を修理しました
**警告:** 「細胞工学にインパクトのある仕事をしたい」 → 麻痺

**決断:** エンダーの創造性を制約します。 1つのパラメータを一度に固定し、創造性の流れを聞かせてください。

**セルフチェック:** ユーザーは、少なくとも1つのコンクリート制約を操作して作業していますか?

### フェーズ4:文学の統合

アイデアが適切なスコープを持っていることを確実にするために、徹底的に探求されていないことを保証するために、Claudeは次のように尋ねるべきです。

1. **2-3の重要な質問や、アイデアアドレスをギャップにするのか?**

2. **PubMed で検索すべきこと:**
   - フィールドの現在の状態を把握する?
   - 関連するアプローチを特定する?
   - アプローチを知らせることができる隣接ドメインから、気まぐれな知識を見つけますか?

クラウデは、次の目的でパブメッドを使用する必要があります:
- 問題の一般的な/特化方法を評価する
- 関連する方法論的進歩を特定する
- アナログシステムやアプローチを他の分野で見つけよう
- 競争の程度を決定

### フェーズ5:アイデアの改良および出力

直感ポンプで作業した後、トラップを避け、文献を見直し、Claudeはユーザーを助けるべきです。

1. **アイデアを結晶化:**
   - 生物的疑問
   - 技術的なアプローチ ( perturbation/measurement/theory : ロジック対テクノロジー
   - こんな角度から新しいものは何ですか?

2. **固定対. 浮遊変数を連結して下さい:**
   - アプローチで常に一定しているのは?
   - 障害が生じた場合は、何が柔軟にできますか?

3. **重要な仮定を識別して下さい:**
   - そのためには、何が真でなければなりませんか?
   - 生物学と技術能力についてどのような前提がありますか?

4. **スケッチの代わりとなるパス:**
   - プライマリアプローチが失敗すると、Plan Bは?
   - 成果に関係なくプロジェクトを成功させるように設計できますか?

## 出力 渡る

このスキルの最後に、クラウデは以下を含む**2-ページ問題の出典文書**を生成する必要があります。

### ページ1:コアアイデア
- **タイトル:** 簡潔なプロジェクト名
- **質問:** 生物的疑問が聞かれているのは?
- **アプローチ:** 回答方法は?(仕様) perturbation/measurement/computation : ロジック対テクノロジー
- **ノベルは何ですか。** 独特な角度
- **なぜそれはマター:** 潜在的な影響(生殖×学習、技術開発)
- **使用される直流ポンプ:** このアイデアを促した

### ページ2:クリティカル分析
- **固定対。浮遊変数:**
  - 固定:定数を維持しなければならないもの
  - 浮遊: 何が適応できます

- **主な仮定とリスク評価:**
  - 生物学的仮定(リスクレベル1-5)
  - 技術的な仮定(リスクレベル1-5)

- **トラプスは避けました:** 周囲にどの落が移動されたのか?

- **代替アプローチ:** B&BプランC

- **文学のコンテキスト:**
  - 3-5 本作品に通知または関連した重要な論文
  - 競争の程度 ( low/medium/high)
  - ユーザーのエッジ/アドバンテージ

- **次のステップ:** 第3回コンクリート実験・解析

## 重要な原則を覚えておく

1. **極性反転:** 懐疑主義、反復ではなく、アイデアを扱います。恋に落ちる前に欠陥を探してください。

2. **比較ショッピング:** 並列で複数のアイデアを開発する。比較の行為は意思決定を改善します。

3. **一度に1つの変数を固定して下さい:** エンダーの創造性を制約するが、それを防ぐ多くの制約。

4. **組み立てで考える:** ユーザは、一つのパスではなく、可能なプロジェクトを家族に迎えます。柔軟性は不可欠です。

5. **バランスの論理および技術:** ノベル生物学は、既存のツールの新規ツールや巧妙なアプリケーションから来ることができます。

6. **オンオフに全身:** 高スループットと系統的アプローチは、単一の観察よりも多く明らかにします。

7. **静的な上の動的:** 生物系は動的です。スナップショットではなく、どのように処理できるのでしょうか?

## はじめに

ユーザーが準備ができたら、Claudeは、系統的な発想プロセスを開始するフェーズ1の質問を案内する必要があります。 キーメッセージ:問題の選択に余分時間を費やすことは科学における最高の平均活性です。 適切に機能する問題は、誤って実行された問題よりも多くの影響を持っています。

---

※このスキルは、マイケル・A・フィッシュバッハとクリストファー・T・ウォルシュが開発した問題選択フレームワークに基づいています。 「科学と工学における可能性の選定と決定の木」 (セル、2024) で説明しています。*

---

<details>
<summary>原文を開く</summary>

````text
# SKILL: Intuition Pumps for Scientific Problem Ideation

## Overview
This skill helps scientists generate high-quality research ideas by providing systematic prompts ("intuition pumps") and identifying common ideation traps. Based on the framework that most biological and chemical science projects involve **perturbing a system, measuring it, and analyzing the data**, this skill guides users through structured ideation that can significantly impact how they spend years of their career.

## Core Framework

### The Three Pillars of Scientific Work
Research advances generally fall into one of these categories, each with two dimensions:

**PERTURBATION**
- *Logic*: Novel ways to manipulate biological systems (e.g., using CRISPR for deep mutational scanning)
- *Technology*: New tools for manipulation (e.g., developing base editors, creating whole-genome CRISPR libraries)

**MEASUREMENT**  
- *Logic*: Novel applications of existing measurement tools (e.g., using tissue clearing to study liver fibrosis)
- *Technology*: New measurement capabilities (e.g., developing tissue-clearing techniques, super-resolution microscopy)

**THEORY/COMPUTATION**
- *Logic*: Using computational tools to make discoveries (e.g., applying AlphaFold to identify protein functions)
- *Technology*: Building new algorithms or models (e.g., developing machine learning architectures for biological data)

Understanding which quadrant resonates with the user can help identify their niche and guide ideation.

## The Skill Workflow

### Phase 1: Initial Discovery Questions (5-10 minutes)

Before diving into intuition pumps, Claude should gather context by asking the user:

1. **What is the user's general research area or field?** (e.g., immunology, synthetic biology, neuroscience, protein engineering)

2. **What excites the user most about science?**
   - Building new tools/technologies?
   - Discovering fundamental principles?
   - Solving practical problems?
   - Understanding dynamic processes?

3. **What are the user's existing strengths?** (Select all that apply)
   - Specific techniques (please list)
   - Computational skills
   - Access to unique systems/models
   - Domain expertise in a particular area

4. **Current constraints:**
   - Time horizon for this project? (months/years)
   - Resources available?
   - Must it connect to existing work, or can the user start fresh?

5. **On a scale of 1-5, how would the user rate their current idea?**
   - Likelihood of success: 1 (very risky) to 5 (highly feasible)
   - Potential impact: 1 (incremental) to 5 (transformative)

### Phase 2: Applying Intuition Pumps

Based on the user's responses, Claude should guide them through relevant intuition pumps from this list:

#### Intuition Pump #1: Make It Systematic
**Prompt:** Take any one-off perturbation or measurement and make it systematic.

**Examples:**
- Instead of mutating one enzyme, measure kinetic parameters across an entire enzyme family
- Instead of one CRISPR mutant → genome-wide screen with transcriptomic readout
- Instead of imaging one condition → high-throughput imaging across thousands of conditions

**Prompt for User:** What one-off experiment in your field could become a systematic survey?

#### Intuition Pump #2: Identify Technology Limitations
**Prompt:** What are the fundamental limitations of technologies you use? These limitations are opportunities.

**Examples:**
- Microscopy can't resolve beyond diffraction limit → super-resolution microscopy
- DNA synthesis can't make complete genomes → develop assembly methods
- Genetic screens have precise input but imprecise output → develop high-dimensional readouts
- We do single gene KOs but networks are complex → develop combinatorial perturbation methods

**Prompt for User:** What technology limitation frustrates you most? How might you turn that limitation into an opportunity?

#### Intuition Pump #3: The "I Can't Imagine" Test
**Prompt:** I can't imagine a future in which we don't have ____, but it doesn't exist yet.

**Examples:**
- The ability to design highly efficient enzymes like we design other proteins
- The ability to deliver genome editing payloads to any cell type in vivo
- 3D tomographic imaging of live cells at molecular resolution
- Proteome-scale sequencing with the throughput of RNA-seq

**Prompt for User:** What capability seems inevitable but doesn't exist yet in your field?

#### Intuition Pump #4: Static vs. Dynamic Understanding
**Prompt:** We understand biological "parts lists" but rarely understand dynamic processes.

**Key Insight:** Most observations are single-timepoint, single-perturbation format. But biological systems are dynamic—like humans flowing through Grand Central Station or money through financial systems.

**Examples:**
- Understanding growth factor signaling like we understand turning a key in a car engine
- Time-resolved cell atlases with lineage tracing through entire development
- Following metabolite flux through pathways in real-time

**Prompt for User:** What dynamic process in your field do we observe as static snapshots? How might you capture the full temporal or spatial dynamics?

#### Intuition Pump #5: Pick a New Axis
**Prompt:** We almost always use time as the x-axis for dynamic processes. What other coordinate could you use?

**Example:** Instead of time, use "infection progression" markers to enable monitoring asynchronous cells

**Prompt for User:** What non-temporal coordinate could reveal new biology in your system?

#### Intuition Pump #6: Create a Technology Platform
**Prompt:** Instead of answering one question, could you build a platform that enables many questions?

**Examples:**
- Antibodies for intracellular targets (not just extracellular)
- AI that predicts perturbations needed to reach desired cell states
- Universal genome delivery vehicles

**Prompt for User:** What platform would transform how your field asks questions?

#### Intuition Pump #7: Dogs That Don't Bark
**Prompt:** Why doesn't something exist or occur? Absence can be as informative as presence.

**Examples:**
- Why are there no Gram-negative bacteria on human skin?
- Why do some catalytically inactive enzymes persist through evolution?
- Why don't certain cell types exist in certain tissues?

**Prompt for User:** What absence puzzles you in your field?

### Phase 3: Avoiding Common Traps

After generating ideas, we must evaluate them critically. Here are the most common traps:

#### Trap #1: The Truffle Hound
**Warning:** Don't become so good at one system or technique that you fail to ask questions of biological import.

**Bad:** "What is the role of p190 RhoGAP in wing development?"  
**Better:** "How do signaling pathways and cytoskeleton coordinate to control wing development?"

**Self-Check:** Is the question driven by biological curiosity or by what the user is technically capable of?

#### Trap #2: Applying Existing Tool to New System
**Warning:** "Let's use CRISPR in my organism" can be valuable but risks crowding and incrementalism.

**When It Works:** The user is enabling a field that truly needs this capability
**When It Fails:** The tool is already widely applied; the contribution will be incremental

**Self-Check:** Will this tool application open new biological questions, or just extend existing observations? Claude should help the user evaluate this honestly.

#### Trap #3: Jumping on the First Idea
**Warning:** Treating ideas with reverence instead of skepticism. Confirmation bias sets in quickly.

**Better Approach:** Users should treat new ideas like leeches trying to steal their time. Look for the warts. Develop several ideas in parallel and comparison shop.

**Self-Check:** Has the user critically evaluated at least 3-5 alternative approaches?

#### Trap #4: Too Many Fixed Parameters
**Warning:** Fixing too many parameters at the outset creates a poor technique-application match.

**Example of Over-Constraining:** "I will use spatial transcriptomics to study antigen-presenting cell and T cell interactions in the tumor microenvironment."
- This fixes: technique (spatial transcriptomics), cell types, and context
- If any assumption fails, the project fails

**Self-Check:** Has the user fixed more than 2 parameters before starting?

#### Trap #5: Too Few Fixed Parameters
**Warning:** "I want to do impactful work in cell engineering" → paralysis

**Resolution:** Constraints engender creativity. Fix ONE parameter at a time and let creativity flow.

**Self-Check:** Does the user have at least one concrete constraint to work with?

### Phase 4: Literature Integration

To ensure the idea has appropriate scope and hasn't been thoroughly explored, Claude should ask:

1. **What are 2-3 key questions or gaps the idea addresses?**

2. **What should be searched in PubMed to:**
   - Understand the current state of the field?
   - Identify related approaches?
   - Find empirical knowledge from adjacent domains that could inform the approach?

Claude should use PubMed to:
- Assess how general/specific the problem is
- Identify relevant methodological advances
- Find analogous systems or approaches in other fields
- Determine the degree of competition

### Phase 5: Idea Refinement and Output

After working through intuition pumps, avoiding traps, and reviewing literature, Claude should help the user:

1. **Crystallize the Idea:**
   - Biological question
   - Technical approach (perturbation/measurement/theory: logic vs. technology)
   - What's novel about this angle?

2. **Articulate Fixed vs. Floating Parameters:**
   - What MUST remain constant in the approach?
   - What can be flexible if obstacles arise?

3. **Identify Key Assumptions:**
   - What must be true for this to work?
   - Which assumptions are about biology vs. technology capabilities?

4. **Sketch Alternative Paths:**
   - If the primary approach fails, what's Plan B?
   - Can the project be designed to succeed regardless of outcome?

## Output Deliverable

At the end of this skill, Claude should produce a **2-page Problem Ideation Document** containing:

### Page 1: Core Idea
- **Title:** Concise project name
- **The Question:** What biological question is being asked?
- **The Approach:** How will it be answered? (Specify perturbation/measurement/computation: logic vs. technology)
- **What's Novel:** The unique angle
- **Why It Matters:** Potential impact (generality × learning, or technology development)
- **Intuition Pump(s) Used:** Which prompted this idea

### Page 2: Critical Analysis
- **Fixed vs. Floating Parameters:**
  - Fixed: What must stay constant
  - Floating: What can adapt

- **Key Assumptions & Risk Assessment:**
  - Biological assumptions (risk level 1-5)
  - Technical assumptions (risk level 1-5)

- **Traps Avoided:** Which pitfalls were navigated around?

- **Alternative Approaches:** Plan B and Plan C

- **Literature Context:**
  - 3-5 key papers that inform or relate to this work
  - Degree of competition (low/medium/high)
  - The user's edge/advantage

- **Next Steps:** First 3 concrete experiments or analyses

## Key Principles to Remember

1. **Reversal of Polarity:** Treat ideas with skepticism, not reverence. Look for flaws before falling in love.

2. **Comparison Shopping:** Develop multiple ideas in parallel. The act of comparison improves decision-making.

3. **Fix One Parameter at a Time:** Constraints engender creativity, but too many constraints prevent it.

4. **Think in Ensembles:** The user is picking a family of possible projects, not a singular path. Flexibility is essential.

5. **Balance Logic and Technology:** Novel biology can come from new tools OR clever application of existing tools.

6. **Systematic Over One-Off:** High-throughput and systematic approaches often reveal more than single observations.

7. **Dynamic Over Static:** Biological systems are dynamic. How can process be captured rather than snapshot?

## Getting Started

When the user is ready, Claude should guide them through the Phase 1 questions to begin the systematic ideation process. The key message: spending extra time on problem choice is the highest-leverage activity in science. A well-chosen problem executed reasonably well will have more impact than a mediocre problem executed brilliantly.

---

*This skill is based on the problem choice framework developed by Michael A. Fischbach and Christopher T. Walsh, as described in "Problem choice and decision trees in science and engineering" (Cell, 2024).*
````

</details>
