# SKILL 2:リスクアセスメントとアッセンシャル分析

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/scientific-problem-selection/references/02-risk-assessment.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/scientific-problem-selection/references/02-risk-assessment.md`

# SKILL 2:リスクアセスメントとアッセンシャル分析

## 概要
このスキルは、科学者が組織的に特定し、定量化し、厳格な仮定分析を通じてプロジェクトリスクを管理するのに役立ちます。 目標はリスクを排除するものではありません。リスクフリープロジェクトは増分される傾向にありますが、それの名前を付け、それを定量化し、その時点でチップを離すために着実に機能します。 このスキルは、スキル1からの問題点文書に直接構築されています。

## コア原則

**「リスクを回避しない。それを冷やす」**

問題の選択肢の中で最も重要な概念は、2軸評価です。
- **X軸線:** 成功の可能性
- **Y軸:** 成功した場合の影響

このスキルは、X軸に焦点を合わせ、システムリスク分析でユーザーを右方向に移動させるのを支援します。

## なぜこのマター

>2年を読んでいない高リスクの前提を持つプロジェクトは問題です。 成功するために複数の奇跡を必要とする1つは、避けるか、または洗練されるべきです。 人間の傾向は、安全なローカルスペースにとどまり、後で働かせ、そしてオストリッチが砂の中頭を埋めるような存在的な危険に直面していることです。 このスキルは、ユーザーはリスクヘッドオンに直面するのに役立ちます。

## スキルワークフロー

### フェーズ1:プロジェクトを抽出する(10-15分)

まず、Claude は、スキル1からユーザープロジェクトに関する情報を収集します。

1. **プロジェクト概要**(スキル1から)
   - 生物的疑問
   - 技術的なアプローチ
   - 新着情報

2. **プロジェクト Horizon:**
   - どの位このプロジェクトが受ける予定?(月/年)
   - ユーザーの役割は何ですか?(学生、ポストドック、PI、スタートアップファウンダー)

3. **初期リスクセンス:**
   - 夜にこのプロジェクトについて、ユーザーを一晩に追いつくことは?
   - 怖い仮定は何ですか?

### フェーズ2:包括的な仮定リスト

クラウデは、プロジェクトが開始から終了まで続くことを仮定して、ユーザーと作業する必要があります。 前提は、2つのカテゴリに分類されます:

#### A: 生物的リアリティについて仮定
これらは、どちらかが真であるか、または真実ではない世界についての事実です。彼らはプロジェクト中に変更しません。

**例**
- 既知のものを超えて新しいセルタイプが存在します
- 特定の遺伝子は、研究されているプロセスを調節します
- 物理的に相互作用する2つのタンパク質
- 関心の生物における経路関数
- 生物学的効果サイズは検出可能

#### B型:技術機能の前提
これらは、技術が何が必要かを判断できるかどうかです。この方法は、プロジェクト中に変更できます。

**例**
- 特定のセルタイプを分離することができます
- 順序は、高品質のデータを生成する
- 試金には十分なスループットがあります
- 計算解析はノイズから信号を区別できます
- Gene編集はシステムで動作します

**クラウデは尋ねるべきです:**
1. そのためには、この生物学について何が真実でなければなりませんか?
2. テクノロジーができることは?
3. 実験的な設計について - どのような前提が組み込まれていますか?
4. 分析について - 必要なものを届けることができますか?
5. すべてが機能する場合、検索結果が検証できますか?
6. 結果は解釈可能で意味のあるものか?

### フェーズ3:リスクスキャリング(仮定分析表)

各仮定のために、Claudeは2つのスコアを割り当てるのを助けるべきです:

#### リスクレベル(1-5スケール):
- **1** = 本当/仕事(>90%の自信)になる可能性が高い
- **2** = 同様に(70-90%の自信)
- **3**=不確実性(40-70%自信)
- **4**= 違い (10-40% 自信)
- **5** = 非常に異なって (&lt;10%の自信)

#### 試験時間(月):
ユーザーがこの仮定が有効かどうかを把握する時間は何時ですか?

**重要な規則:**
1. 確かに正直である。正しいではなく、WRONGであることを自分自身を説得しよう
2. 生物学的対技術的な仮定との間の区別
3. 技術的な仮定が時間をかけて改善する可能性があるかどうかを考慮する
4. 想定される前提は、初期の仮定により成功する

### フェーズ4:リスクプロファイル評価

完全なテーブルが準備ができたら、Claudeはリスクプロファイルを分析する必要があります。

#### 識別する赤いフラグ:
1. **レイト・ハイリスクの問題:** リスクレベル4～4の仮定で、最大で18か月までは読み出されない
2. **複数の奇跡:** リスクレベル4～4で2〜3件以上を想定
3. **依存チェーン:** 配列で積み重ねられた高リスクの仮定
4. **オストリッヒパターン:** 高リスクテストを避けながら低リスクワークで始まります

#### 緑のライト:
1. **初期のGo/No-Go:** 推定値が最大6か月でテスト可能
2. **多数の候補者:** 複数の異なる結果でプロジェクトが成功する
3. **優雅な低下:** 想定Xが失敗した場合、Yは代替パスを提供
4. **リスク配分:** タイムライン全体でバランスの取れた高リスクの仮定

**親指のルール:** リスクレベル5を3年以内に仮定した場合、別のプロジェクトを選択します。

### フェーズ5:リスク緩和戦略

リスクの高い仮定(レベル4-5)ごとに、Claudeは緩和戦略を開発するのに役立ちます。

#### 戦略1:高リスクテストイヤーを移動
**質問:** より速く、残酷なテストは、必要なものの大部分に答えるように設計されていますか?

**事例:** 新規セルタイプを検証するために2年連続したのではなく、次のことを検討してください。
- 既存のマーカーをプロキシとして使用
- よりシンプルなモデルシステムでテストする
- 計算予測を使用して自信を高める

#### 戦略2:複数の候補者のアプローチ
**質問:** 複数の候補を並列でテストして、成功の可能性を高めることができますか?

**事例:** 代わりに:
- 1枚のキナーゼを検査→10枚のキナーゼのパネルをテストする
- 一つの設計した生物の構築 → ライブラリの構築とテスト
- 治療対象を1つ追求 → 補佐3の関連ターゲット

#### 戦略3:質問をリフレームする
**質問:** インパクトを維持しながら、プロジェクトスコープを調整して重要な仮定を減らすことができますか?

**講義例:**
- **原物:** 新入腸細胞タイプ(リスクが高い:存在しない)を特定する
- **再構成される:** KNOWN を特徴づけるが、細胞の不完全性(リスク)

#### 戦略4:システムの変更
**質問:** 科学的値が異なる生物学的システムがあるが、技術的なリスクを下げるのか?

**講義例:**
- **原物:** 腸内エピテルリウム(遺伝子を操作する硬質)
- **代替:** 肝臓(エイシー・ジェネラル・マニピュレーション・オプションが存在する)

#### 戦略5:補完的なアプローチを追加する
**質問:** 並列的なアプローチは、メインの仮定を欠くことを追加できますか?

**講義例:**
- 空間トランスクリプトをscRNA-seqに追加
- バイオジェグラフィックコンテキストを提供し、前回はセル型の存在を検証します。

### 第6期:Go/No-Go実験設計

上位3の最高リスクを想定したClaudeは、重要なGo/no-go実験の設計を支援すべきである:

**それぞれに、指定します:**
1. **質問:** 試験とは?
2. **実験:** ほとんどの直接テストが可能(原発の場合も)
3. **成功基準:** 「go」とはどういう意味ですか?
4. **失敗の応答:** 「ピボット」または「停止」とはどういう意味ですか?
5. **タイムライン:** すぐに実行できるのは?
6. **リソース:** 必要事項

**主原則:** 重要なgo/no-go実験に右を切ります。簡単なことから始めるのは、リスクポイントが消えません。

### フェーズ7:文学検証

クラウデは、リスク評価をキャリブレーションするのに役立つ PubMed を検索する必要があります。

**探す:**
1. **先行:** 誰が似ているのか?(技術的リスクを削減する)
2. **生物的証拠:** システムについてよく知られるもの(生物的リスクを知ら)
3. **技術的な Benchmarks:** 練習の方法はよくある?
4. **有利な成功:** 解決する問題はありますか?

**利用者に尋ねる質問:**
- 特定の検索はリスクを較正するのに役立ちますか?
- 想定した論文はありますか?
- 技術的なベンチマークは見上げる?

### 第8期:計画計画を見直し

リスク分析に基づき、Claudeは変更された計画を作成するのに役立つはずです。

#### オプションA: 現在の計画を解読する
- 高リスクを早期にテストする実験を注文
- 補完的なアプローチを追加する
- 複数候補戦略の設計

#### オプションB:プロジェクトを再構成する
- 衝撃を維持しながらスコープを調整する
- 生物システムの変更
- 技術的なアプローチを修正

#### オプションC:異なるプロジェクトを選ぶ
時には正直な答えは「これはあまりにも多くの奇跡を持っています」。 それはBEFOREの投資年を知ることは価値があります。

## 出力 渡る

クラウデは農産物をしなければなりません **2-ページリスク評価文書** :

### ページ1: 想定分析表

| 想定される | 型式* | リスク・リスク | タイム | 補足 |
|------------|-------|-------|-------|-------|
| [仮定1] | Bio/Tech | 1-5 | ツイッター | [スコアのライエーター] |
| [2件目] | Bio/Tech | 1-5 | ツイッター | [スコアのライエーター] |
| ... | ... | ... | ... | ... |

*Bio = 生物学的現実、技術=技術的能力 
†リスク:1=可能性が高い5 =非常に異様 
*2 月間テスト時間

#### リスクプロファイルの概要:
- **トータルアッセンシャル:** X
- **高いリスク(4-5):** X の仮定
- **レイトリスク(>18mo):** X の仮定
- **重要な道:** [依存症のチェーンを特定する]
- **全体的な評価:** [ Green/Yellow/Red 説明付き光]

### ページ2:リスク緩和計画

#### トップ3の高リスク仮定:
それぞれのため:
1. **前提:** [明確に表示]
2. **現在のリスクレベルとタイムライン:** Yヵ月でX(リスク)
3. **なぜこのリスクは、次のような理由で発生します。** [解説]
4. **移行戦略:** [上記1～5]
5. **ゴー・ノー・ゴー実験:**
   - 実験設計
   - 成功基準
   - タイムライン
   - 失敗するとどうなるか

#### 改訂されたプロジェクトタイムライン:
``````text
月 0-6: [早期の実験/無地実験]
6月12日: [Go/no-go結果に基づく]
月12-18: [...]
月 18+: [...]
``````

#### 条件の計画:
- **仮定Xが失敗した場合:** [B]
- **想定される Y が失敗した場合:** [プランC]
- **複数の成功パス:** [プロジェクトが異なる方法で成功する方法]

#### 決定ポイント:
- **月 X:** 評価 [A, B] → Go/Pivot/Stop 決定
- **月 Y:** 評価 [C, Dの仮定] → Go/Pivot/Stop 決定

## 実用事例

### 例1: ScRNA-Seq の Enteroendocrine セル

**高度リスクは識別される仮定します:**
1. 「実験的に新しいセルタイプを検証できる」(リスク5、24ヶ月)
2. 「ノックアウトは、生物学的に関連した現象型を産生する」(リスク5、30ヶ月)

**問題:** 24ヶ月以上で2つのリスク-5の仮定 = RED FLAG

**応用緩和:**
- 既知のが貧弱に特徴付けられた細胞を研究する改造(リスク5→3)
- 腸の代わりに肝臓に切り替える(検証タイムラインの改善: 30→18ヶ月)
- 空間トランスクリプトの追加(16か月前の検証チェックポイントを付与)

### 例2:慢性腎疾患の細菌療法

**高リスクの仮定は識別しました:**
「効果につながる主要な尿素毒物は決定することができます」 (リスク4、未知のタイムライン)

**問題:** 決断への未クリアな道との重大な仮定

**応用緩和:**
- 既知のリード毒素(ISとPCS)を新しいものを発見するよりもむしろ焦点を合わせる
- 並列トラックを追加:複数の毒素候補をテストする
- 毒素のアイデンティティを学習する設計研究は結果(複数の成功パス)である

## 重要な原則を覚えておく

1. **自分を説得しよう:** 目標は、決定的な評価ではなく、決定的です。

2. **リスクポイントを無視する:** 簡単なタスクで気をつけないでください。リスクの高い前提は消えません。

3. **初期と多くの場合:** 初期の実行可能時間に、デザイン・ゴー/ノー・ゴー実験をします。

4. **リスクについてカンジドされる:** アイデアを提示する際には、リスクを認識することで、より説得力が低いケースになります。

5. **リスクなし、興味はありません。** 目標は、リスクゼロではありません。理解、定量化、管理可能なリスクです。

6. **リスクは変更できます:** 技術的な前提は、方法が進んでいくように改善する場合があります。計画にこれを構築してください。

7. **リスクプロファイルを比較:** リスクプロファイルを比較し、より良い選択肢を作るために、複数のプロジェクトを並列的に評価します。

8. **Ostrich パターンを観てください。** 怖い実験を避けているの?人間性だが、重大な障害モードである。

## 警告サイン

**警告の印は下記のものを含んでいます:**
- リスクレベル5の前提 >2年
- リスクレベル4〜4で3以上の仮定
- タイムラインのENDで最高リスクを想定
- リスクの高い想定が「うまくいく」となる理由を合理的に
- リスクテストを避けながら「簡単なものから始める」を計画
- クリアなゴシップ/ノーゴ基準を合成することができない

**よい形のインジケータ:**
- リスクの高いテストは6ヶ月で行われる
- 成功への複数のパスが存在する
- キーの仮定が失敗した場合の何をすべきかを明確にする計画
- リスクはタイムライン全体で分散
- 希望を確かめないテストの仮定、

## はじめに

注意して、フェーズ1で開始する必要があります。
1. スキル1のプロジェクト概要
2. プロジェクトタイムラインの期待
3. このプロジェクトについて、ユーザーを最も懸念する

一緒に、Claudeとユーザーは、過酷な障害を持つプロジェクトで数年作業を回避することで、成功の可能性を大幅に向上させる厳格なリスク評価を構築します。

---

※再開:リスク分析の時間を制限することは、科学者が作ることができる最も価値のある投資です。 よく根本的なリスクプロファイルは、信頼性や明快さへのピボットで前進することができます。

---

<details>
<summary>原文を開く</summary>

````text
# SKILL 2: Risk Assessment and Assumption Analysis

## Overview
This skill helps scientists systematically identify, quantify, and manage project risk through rigorous assumption analysis. The goal is not to eliminate risk—risk-free projects tend to be incremental—but to name it, quantify it, and work steadily to chip away at it. This skill builds directly on the Problem Ideation Document from Skill 1.

## Core Principle

**"Don't avoid risk; befriend it."**

The most important concept in problem choice is the two-axis evaluation:
- **X-axis:** Likelihood of success
- **Y-axis:** Impact if successful

This skill focuses on the X-axis, helping users move their project rightward through systematic risk analysis.

## Why This Matters

A project with a high-risk assumption that won't read out for >2 years is problematic. One that requires multiple miracles to succeed should be avoided or refined. The human tendency is to stay in a safe local space, work laterally, and put off facing existential risks—like an ostrich burying its head in the sand. This skill helps users face risk head-on.

## The Skill Workflow

### Phase 1: Extract Project Assumptions (10-15 minutes)

First, Claude should gather information about the user's project from Skill 1:

1. **Project Summary** (from Skill 1):
   - The biological question
   - The technical approach
   - What's novel about it

2. **Project Horizon:**
   - How long is this project expected to take? (months/years)
   - What is the user's role? (graduate student, postdoc, PI, startup founder)

3. **Initial Risk Sense:**
   - What keeps the user up at night about this project?
   - What's the scariest assumption?

### Phase 2: Comprehensive Assumption Listing

Claude should work with the user to list EVERY assumption the project makes from inception through conclusion. Assumptions fall into two categories:

#### Type A: Assumptions About Biological Reality
These are facts about the world that either are or aren't true. They won't change during the project.

**Examples:**
- New cell types exist beyond what's currently known
- A particular gene regulates the process being studied
- Two proteins physically interact
- A pathway functions in the organism of interest
- The biological effect size is detectable

#### Type B: Assumptions About Technical Capability
These are about whether technology can do what's needed. These CAN change during the project as methods improve.

**Examples:**
- A specific cell type can be isolated
- Sequencing will generate high-quality data
- An assay has sufficient throughput
- Computational analysis can distinguish signal from noise
- Gene editing will work in the system

**Claude should ask:**
1. What must be true about the biology for this to work?
2. What must the technology be able to do?
3. What about the experimental design—what assumptions are built in?
4. What about the analysis—can it deliver what's needed?
5. If everything works, can the findings be validated?
6. Will the findings be interpretable and meaningful?

### Phase 3: Risk Scoring (The Assumption Analysis Table)

For each assumption, Claude should help the user assign two scores:

#### Risk Level (1-5 scale):
- **1** = Very likely to be true/work (>90% confidence)
- **2** = Likely (70-90% confidence)
- **3** = Uncertain (40-70% confidence)
- **4** = Unlikely (10-40% confidence)
- **5** = Very unlikely (<10% confidence)

#### Time to Test (months):
How long before the user will know if this assumption is valid?

**Critical Rules:**
1. Be brutally honest—try to convince oneself of being WRONG, not right
2. Distinguish between biological vs. technical assumptions
3. Consider whether technical assumptions might improve over time
4. Note which assumptions depend on earlier assumptions succeeding

### Phase 4: Risk Profile Evaluation

Once the complete table is ready, Claude should analyze the risk profile:

#### Red Flags to Identify:
1. **The Late High-Risk Problem:** Risk level 4-5 assumption that won't read out until >18 months
2. **The Multiple Miracles:** More than 2-3 assumptions with risk level 4-5
3. **The Dependency Chain:** High-risk assumptions stacked in sequence
4. **The Ostrich Pattern:** Starting with low-risk work while avoiding the high-risk tests

#### Green Lights:
1. **Early Go/No-Go:** Highest-risk assumption testable in <6 months
2. **Multiple Candidates:** Project can succeed with several different outcomes
3. **Graceful Degradation:** If assumption X fails, assumption Y provides alternative path
4. **Risk Distribution:** High-risk assumptions balanced across timeline

**Rule of Thumb:** If you have a risk level 5 assumption three years out, pick another project.

### Phase 5: Risk Mitigation Strategies

For each high-risk assumption (level 4-5), Claude should help develop mitigation strategies:

#### Strategy 1: Move High-Risk Tests Earlier
**Question:** Can a quicker, cruder test be designed that answers most of what's needed?

**Example:** Instead of waiting 2 years to validate a new cell type exists, consider:
- Using existing markers as a proxy
- Testing in a simpler model system first
- Using computational predictions to increase confidence

#### Strategy 2: Multiple Candidates Approach
**Question:** Can multiple candidates be tested in parallel to increase likelihood of success?

**Example:** Instead of:
- Testing one kinase → Test a panel of 10 kinases
- Building one engineered organism → Build and test a library
- Pursuing one therapeutic target → Pursue 3 related targets

#### Strategy 3: Reframe the Question
**Question:** Can the project scope be adjusted to reduce critical assumptions while maintaining impact?

**Example from lecture:**
- **Original:** Identify NEW enteroendocrine cell types (high risk: they may not exist)
- **Reframed:** Better characterize KNOWN but incompletely understood cell types (lower risk)

#### Strategy 4: Change the System
**Question:** Is there a different biological system with similar scientific value but lower technical risk?

**Example from lecture:**
- **Original:** Intestinal epithelium (hard to manipulate genetically)
- **Alternative:** Liver (easier genetic manipulation options exist)

#### Strategy 5: Add Complementary Approaches
**Question:** Can a parallel approach be added that de-risks the main assumption?

**Example from lecture:**
- Add spatial transcriptomics to scRNA-seq
- This provides biogeographic context and validates cell type existence earlier

### Phase 6: Go/No-Go Experiment Design

For the top 3 highest-risk assumptions, Claude should help design the critical go/no-go experiments:

**For each, specify:**
1. **The Question:** Exactly what is being tested?
2. **The Experiment:** Most direct test possible (even if crude)
3. **Success Criteria:** What result means "go"?
4. **Failure Response:** What result means "pivot" or "stop"?
5. **Timeline:** How soon can this be run?
6. **Resources:** What is needed?

**Key Principle:** Cut right to the critical go/no-go experiment. Don't just start with easy stuff—the risk points aren't going away.

### Phase 7: Literature Validation

Claude should search PubMed to help calibrate risk assessments:

**Search for:**
1. **Precedents:** Has anyone done something similar? (Reduces technical risk)
2. **Biological Evidence:** What's known about the system? (Informs biological risk)
3. **Technical Benchmarks:** How well do the methods work in practice?
4. **Adjacent Successes:** Has anyone solved related problems?

**Questions to ask the user:**
- What specific searches would help calibrate risk?
- Are there particular papers that informed the assumptions?
- Are there technical benchmarks to look up?

### Phase 8: Revised Project Plan

Based on the risk analysis, Claude should help create a revised plan:

#### Option A: De-Risk the Current Plan
- Reorder experiments to test high-risk assumptions early
- Add complementary approaches
- Design multiple-candidate strategies

#### Option B: Reframe the Project
- Adjust scope while maintaining impact
- Change biological system
- Modify technical approach

#### Option C: Pick a Different Project
Sometimes the honest answer is: "This has too many miracles." That's valuable to know BEFORE investing years.

## Output Deliverable

Claude should produce a **2-page Risk Assessment Document**:

### Page 1: Assumption Analysis Table

| Assumption | Type* | Risk† | Time‡ | Notes |
|------------|-------|-------|-------|-------|
| [Assumption 1] | Bio/Tech | 1-5 | X mo | [Rationale for score] |
| [Assumption 2] | Bio/Tech | 1-5 | X mo | [Rationale for score] |
| ... | ... | ... | ... | ... |

*Bio = Biological reality, Tech = Technical capability  
†Risk: 1=very likely to 5=very unlikely  
‡Time to test in months

#### Risk Profile Summary:
- **Total Assumptions:** X
- **High Risk (4-5):** X assumptions
- **Late High Risk (>18mo):** X assumptions
- **Critical Path:** [Identify the chain of dependent assumptions]
- **Overall Assessment:** [Green/Yellow/Red light with explanation]

### Page 2: Risk Mitigation Plan

#### Top 3 High-Risk Assumptions:
For each:
1. **The Assumption:** [Stated clearly]
2. **Current Risk Level & Timeline:** X (risk) at Y months
3. **Why This Risk Exists:** [Explanation]
4. **Mitigation Strategy:** [From Strategies 1-5 above]
5. **Go/No-Go Experiment:**
   - Experiment design
   - Success criteria
   - Timeline
   - What you'll do if it fails

#### Revised Project Timeline:
```
Month 0-6:   [Early go/no-go experiments]
Month 6-12:  [Based on go/no-go results]
Month 12-18: [...]
Month 18+:   [...]
```

#### Contingency Plans:
- **If assumption X fails:** [Plan B]
- **If assumption Y fails:** [Plan C]
- **Multiple success paths:** [How project can succeed different ways]

#### Decision Points:
- **Month X:** Evaluate [assumptions A, B] → Go/Pivot/Stop decision
- **Month Y:** Evaluate [assumptions C, D] → Go/Pivot/Stop decision

## Practical Examples

### Example 1: ScRNA-Seq for Enteroendocrine Cells

**High-Risk Assumptions Identified:**
1. "New cell types can be validated experimentally" (Risk 5, 24 months)
2. "Knockout will yield biologically relevant phenotype" (Risk 5, 30 months)

**Problem:** Two risk-5 assumptions at 24+ months = RED FLAG

**Mitigation Applied:**
- Reframe to study known but poorly characterized cells (reduces Risk 5→3)
- Switch to liver instead of intestine (improves validation timeline: 30→18 months)
- Add spatial transcriptomics (provides earlier validation checkpoint at 16 months)

### Example 2: Bacterial Therapy for Chronic Kidney Disease

**High-Risk Assumption Identified:**
"Key uremic toxins leading to effects can be determined" (Risk 4, unknown timeline)

**Problem:** Critical assumption with unclear path to resolution

**Mitigation Applied:**
- Focus on known lead toxins (IS and PCS) rather than discovering new ones
- Add parallel track: test multiple toxin candidates
- Design study where learning toxin identity IS the outcome (multiple success paths)

## Key Principles to Remember

1. **Try to Convince Yourself You're Wrong:** The goal is critical evaluation, not confirmation bias.

2. **Ignore Everything But Key Risk Points:** Don't get distracted by easy tasks. The high-risk assumptions aren't going away.

3. **Early and Often:** Design go/no-go experiments at the earliest feasible moment.

4. **Be Candid About Risk:** When presenting ideas, acknowledging risk makes your case MORE convincing, not less.

5. **No Risk, No Interest:** The goal isn't zero risk—it's understood, quantified, manageable risk.

6. **Risk Can Change:** Technical assumptions may improve as methods advance. Build this into your planning.

7. **Compare Risk Profiles:** Evaluate multiple projects in parallel to compare risk profiles and make better choices.

8. **Watch for the Ostrich Pattern:** Are you avoiding the scary experiment? That's human nature, but a critical failure mode.

## Warning Signs

**Warning signs include:**
- Risk level 5 assumptions >2 years out
- More than 3 assumptions at risk level 4-5
- Highest-risk assumptions at the END of the timeline
- Rationalizing why high-risk assumptions will "probably work out"
- Planning to "start with the easy stuff" while avoiding risk tests
- Inability to articulate clear go/no-go criteria

**Good shape indicators:**
- Highest-risk tests happen in first 6 months
- Multiple paths to success exist
- Clear plans for what to do if key assumptions fail
- Risk is distributed across the timeline
- Testing assumptions, not confirming hopes

## Getting Started

Claude should begin with Phase 1 by asking for:
1. The project summary from Skill 1
2. Project timeline expectations
3. What concerns the user most about this project

Together, Claude and the user will build a rigorous risk assessment that dramatically improves the likelihood of success by helping avoid years of work on projects with insurmountable obstacles.

---

*Remember: Spending time on risk analysis is the most valuable investment a scientist can make. A well-understood risk profile enables moving forward with confidence or pivoting with clarity—both are valuable outcomes.*
````

</details>
