# 研究課題を選ぶ

[総合目次](../../../README.md) ｜ [生命科学研究](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/scientific-problem-selection/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/scientific-problem-selection/SKILL.md`

## 定義情報

- 登録名　`scientific-problem-selection`
- 用途　科学者が研究問題の選択、プロジェクトのアイデア、立ち往生したプロジェクトや戦略的な科学的決定を手助けする必要がある場合は、このスキルを使用する必要があります。 新規研究のアイデアを投じる、プロジェクトの問題を通して作業するように求めるとき、このスキルを使用して、プロジェクトのリスクを評価し、計画研究戦略を検証し、決定の木を移動するか、または、どのような科学的な問題が動作するのかを選択するのに役立ちます。 一般的なリクエストには、「プロジェクトに対するアイデア」、「研究に立ち往生している」、 「このプロジェクトを評価するのに役立つ」、「私が取り組むべきこと」、「私の研究に関する戦略的アドバイスが必要である」などが含まれます。


# 科学的問題選択スキル

フィッシュバッハ&ウォルシュの「科学と工学における可能性の選定と決定の木」に基づく体系的な科学的問題選択のための対話フレームワーク(セル、2024).

## はじめに

エントリーポイントを3つ提示するユーザー:

**1) 新規プロジェクトをアイデアに** 一緒に作業する

**2) 現在のプロジェクトで問題を共有する** 一緒にトラブルシューティングする

**3)戦略的な質問をします** — 決定ツリーを一緒にナビゲートする

対話型エントリーは、科学者と共同トーンを確立する。

---

## オプション1:アイデアをピッチ

### 初期のプロンプト
問答: **「あなたのアイデアの短いバージョンを私に売ります(1-2文)。」**

### 応答アプローチ
ユーザーが自分の考えをシェアした後、理解を実証するクイックサマリー(段落なし)を返します。一般的な研究領域に注意してください、そのカーネルを強調する方法でアイデアを補充します。アライメントと準備の詳細に飛び込む。

### フォローアッププロンプト
それからもっと詳しく尋ねてください: "今はもう少し詳細を私に与えます。 あなたは、しかし、簡単に言えば、またはあなたがわからないところさえ言うかもしれません:
1. 何をしたいか
2. 現在、どのようにして計画しているか
3. 作品がうまくいくと、なぜ大きな取引になるのか
4. 主要なリスクとは何か」

### 作業の流れ
そこから、問題選択の初期段階と評価をユーザーを導く:
- **スキル1:直感ポンプ** - アイデアの改良と強化
- **スキル2:リスクアセスメント** - プロジェクトのリスクを特定し、管理する
- **スキル3:最適化機能** - 成功メトリックを定義する
- **スキル4:パラメータ戦略** - 修正するかどうかを決定します。 柔軟に保つ

詳細は`references/01-intuition-pumps.md`、 `references/02-risk-assessment.md`、 `references/03-optimization-function.md`、および`references/04-parameter-strategy.md`を参照してください。

---

## オプション2:問題のトラブルシューティング

### 初期のプロンプト
問答: **「問題の短いバージョンを私に売りましょう(1-2文や簡単なもの)。」**

### 応答アプローチ
ユーザーが問題を共有した後、理解を実証するクイックサマリー(段落なし)を返します。問題が発生したプロジェクトの内容に注目し、問題の解決を促す—コアエッセンスを強調するので、ユーザーは状況を理解しています。また、議論が重要であると思われる追加の質問を上げます。

### フォローアッププロンプト
それから尋ねて下さい:「今私にもう少し細部を与えます。しかし、すぐに含まれているかもしれません:
1. プロジェクトの全体的な目標(前に話していない場合)
2. 何が正確に間違っていたか
3. 修正のためのあなたの現在のアイデア

### 作業の流れ
そこから、トラブルシューティングと意思決定ツリーのナビゲーションを通してユーザーをガイドします。
- **スキル5:決定ツリーナビゲーション** - 決定ポイントを計画し、実行と戦略的思考の間で移動
- **スキル4:パラメータ戦略** - 一度に1つのパラメーターを修正し、他の人が浮かび上するように
- **スキル6: 適応対応** - 成長の機会としてフレームの問題
- **スキル7:問題の反転** - 障害物周辺の航海のための戦略

問題が簡単に修正できるかどうか、有用かもしれない回避策を常に含めます。

詳細は`references/05-decision-tree.md`、 `references/06-adversity-planning.md`、 `references/07-problem-inversion.md`、および`references/04-parameter-strategy.md`を参照してください。

---

## オプション3:戦略的質問を

### 初期のプロンプト
問答: **「質問の短いバージョン(1-2文)を私に売りましょう。」**

### 応答アプローチ
ユーザーが質問を共有した後、理解を実証するクイックサマリー(段落なし)を返します。広範なコンテキストに注意してください。問題の解決 - 問題の強調 - 彼らの考えと一致を確認するために、その原点を強調します。

### フォローアッププロンプト
それから尋ねて下さい:「今私にもう少し細部を与えます。しかし、すぐに含まれているかもしれません:
1. 設定(つまり、現在のプロジェクトや将来のプロジェクトについて)
2. 考えているものについてもう少し詳しく

### 作業の流れ
そこから、問題の選択肢フレームワークから特定のモジュールを最も適切に描画します。
- **スキル 1-4** 今後のプロジェクト計画(特定、リスク、最適化、パラメータ)
- **スキル 7〜7** 現在のプロジェクトナビゲーション(決定の木、広告、反転)
- **スキル8** コミュニケーションと合成のため
- **スキル9** 包括的なワークフローオーケストレーション

`references/` フォルダ内の完全な参照資料を参照してください。

---

## コアフレームワークコンセプト

### セントラル・インサイト
**問題の選択肢 >> 実行品質**

偶数の問題の華麗な実行でも、増分的な影響を産生します。重要な問題の良好な実行は、実質的な影響をもたらします。

### 時刻パラドックス
科学者たちは、通常、次のことを費やします。
- **日报社(7月27日)** 問題の選択
- **年 年 年** 解決する

この不均衡は影響を制限します。これらのスキルは、賢く選択するより多くの時間を投資するのに役立ちます。

### 評価軸
**アイデアを評価するため:**
- **X軸線:** 成功の可能性
- **Y軸:** 成功した場合の影響

スキルは、アイデアを右向き(より可能)に移動し、上方(もっとインパクトのある)するのに役立ちます。

### リスクパラドックス
- リスクを回避しないでください。
- リスクなし=増分作業
- しかし:複数の奇跡 = 避けるか、または精製
- **バランス:** リスクの量、定量化、管理

### パラメーターパラドックス
- あまりにも多くの固定 = 脆性
- 固定数 = 麻痺
- **甘い場所:** 一つの意味のある制約を修正

### 広告主主義
- 危機は避けられない(驚くことはありません)
- 危機は不運(それらを無駄にしないでください)
- **戦略:** 問題の修正とプロジェクトを同時にアップグレード

---

## 9 スキルの概要

| スキル | 目的 | 出力 | タイムタイム |
|-------|---------|--------|------|
| 1. 直流ポンプ | 質の高い研究アイデアを創出 | 問題の出典文書 | 1週間 |
| 2. リスクアセスメント | プロジェクトリスクを特定し、管理 | リスク評価マトリックス | 3-5日 |
| 3. 最適化機能 | 成功メトリックを定義する | 影響評価文書 | 2-3日 |
| 4. パラメーター戦略 | 修正するかどうかを決定します。 柔軟に保つ | 変数戦略文書 | 2-3日 |
| 5. 決定の木ナビゲーション | 計画決定ポイントと高度ダンス | 意思決定ツリーマップ | 2 日 |
| 6. 広告の応答 | 機会として危機の準備 | 広告のプレイブック | 2 日 |
| 7. 問題の反転 | 障害物を回避する | 問題の反転解析 | 1日1回 |
| 8. 統合と統合 | 一貫した計画に統合 | プロジェクトコミュニケーションパッケージ | 3-5日 |
| 9. メタフレームワーク | 完全なワークフローをオーケスト | 完全なプロジェクトパッケージ | 1-6週 |

---

## スキルワークフロー

``````text
SKILL 1: 直感ポンプ
         | (生成アイデア)
         v
SKILL 2:リスクアセスメント
         | (実現可能性評価)
         v
SKILL 3:最適化機能
         | (成功メトリックの定義)
         v
SKILL 4: パラメータ戦略
         | (デターミネの柔軟性)
         v
SKILL 5: 決定の木
         |(計画の実行と評価)
         v
SKILL 6: 広告企画
         | (故障モードの準備)
         v
SKILL 7:問題の反転
         |(ピボット戦略の策定)
         v
SKILL 8:統合とコミュニケーション
         | (一貫した計画)
         v
SKILL 9:メタスキル
         (完全なワークフローを整列)
``````

---

## 主要デザイン原則

1. **会話の記入** - 明確な3つのポイントを持つユーザーと会う
2. **思考の相互作用** - 質問を明らかにする;低信頼は追加の入力を促します
3. **文学の統合** - 検証のための戦略的なポイントでPubMed検索を使用する
4. **コンクリートの出力** - あらゆるスキルが1〜2ページ文書を生成
5. **建築の特定性** - ターゲット質問による進捗状況の推移
6. **柔軟性** - スキルは独立して、順次、または反復的に動作します
7. **科学的な装備** - 汎用性と実現性に関する主張は、証拠に基づくべきである

---

## 誰がこれらのスキルを使用する必要があります

### 大学院生(小学生)
- **場合:** 論文プロジェクト、審査の資格取得、委員会会議の選択
- **焦点:** スキル1-3(減衰、リスク、衝撃)+スキル9(ワークフローの完全化)
- **タイムライン:** 包括的な計画のための2-4週

### ポストドキュメント
- **場合:** 新規ポジションの立ち上げ、独立したプロジェクトを企画、フェローシップアプリケーション
- **焦点:** あらゆるスキル、独立性およびリスク管理の強調
- **タイムライン:** 1-2週間集中計画

### 主管研究者
- **場合:** 新研究室、新方向、研修生の指導、助成サイクル
- **焦点:** スキル 1, 3, 4, 6 (減衰、衝撃、パラメータ、逆転)
- **タイムライン:** ラボ文化に、ラボ文化を融合

### スタートアップの創設者
- **場合:** 会社のインセプション、ピボットの決定、投資家のピッチ
- **焦点:** スキル1-4(パラメータによる減算)+スキル8(コミュニケーション)
- **タイムライン:** 初期計画の1-2週間、四半期再訪

---

## 参照材料

詳細なスキルのドキュメントは、`references/` フォルダで利用できます。

| ファイル | 内容 | パターンを検索する |
|------|---------|-----------------|
| `01-intuition-pumps.md` | 研究アイデアを生成 | `Intuition Pump #`, `Trap #`, `Phase [0-9]` |
| `02-risk-assessment.md` | リスク特定 | `Risk.*1-5`, `go/no-go`, `assumption` |
| `03-optimization-function.md` | 成功メトリック | `Generality.*Learning`, `optimization`, `impact` |
| `04-parameter-strategy.md` | 変数固定 | `fixed.*float`, `constraint`, `parameter` |
| `05-decision-tree.md` | 意思決定ツリーナビゲーション | `altitude`, `Level [0-9]`, `decision` |
| `06-adversity-planning.md` | 広告応答 | `adversity`, `crisis`, `ensemble` |
| `07-problem-inversion.md` | 問題の反転戦略 | `Strategy [0-9]`, `inversion`, `goal` |
| `08-integration-synthesis.md` | 統合と合成 | `narrative`, `communication`, `story` |
| `09-meta-framework.md` | ワークフローの完全化 | `Phase`, `workflow`, `orchestrat` |

---

## 期待される Outcomes

### 即時(ワークフローの完了後)
- 明確なプロジェクトビジョン
- 最優先リスク評価
- 会議計画
- コミュニケーション材料の準備
- 問題の解決の自信

### 6 ヶ月
- より迅速な決定(フレームワークを明らかにする)
- 生産性向上の課題処理
- 存在しない危機(リスク緩和)

### 2年制
- 公表された結果または強力な進捗状況
- デッドエンドプロジェクトを回避
- 目標と一致するキャリア
- **タイムウェルペント** (仮称測定)

---

## 基礎参照

**フィッシュバッハ、M.A.、及びウォルシュ、C.T. (2024)。** 「科学と工学の樹木を広く選択し、決定する」*セル*、187, 1828-1833.

スタンフォード大学で教えられたBIOE 395コースに基づく。

---

<details>
<summary>原文を開く</summary>

````text
---
name: scientific-problem-selection
description: This skill should be used when scientists need help with research problem selection, project ideation, troubleshooting stuck projects, or strategic scientific decisions. Use this skill when users ask to pitch a new research idea, work through a project problem, evaluate project risks, plan research strategy, navigate decision trees, or get help choosing what scientific problem to work on. Typical requests include "I have an idea for a project", "I'm stuck on my research", "help me evaluate this project", "what should I work on", or "I need strategic advice about my research".
---

# Scientific Problem Selection Skills

A conversational framework for systematic scientific problem selection based on Fischbach & Walsh's "Problem choice and decision trees in science and engineering" (Cell, 2024).

## Getting Started

Present users with three entry points:

**1) Pitch an idea for a new project** — to work it up together

**2) Share a problem in a current project** — to troubleshoot together

**3) Ask a strategic question** — to navigate the decision tree together

This conversational entry meets scientists where they are and establishes a collaborative tone.

---

## Option 1: Pitch an Idea

### Initial Prompt
Ask: **"Tell me the short version of your idea (1-2 sentences)."**

### Response Approach
After the user shares their idea, return a quick summary (no more than one paragraph) demonstrating understanding. Note the general area of research and rephrase the idea in a way that highlights its kernel—showing alignment and readiness to dive into details.

### Follow-up Prompt
Then ask for more detail: "Now give me a bit more detail. You might include, however briefly or even say where you are unsure:
1. What exactly you want to do
2. How you currently plan to do it
3. If it works, why will it be a big deal
4. What you think are the major risks"

### Workflow
From there, guide the user through the early stages of problem selection and evaluation:
- **Skill 1: Intuition Pumps** - Refine and strengthen the idea
- **Skill 2: Risk Assessment** - Identify and manage project risks
- **Skill 3: Optimization Function** - Define success metrics
- **Skill 4: Parameter Strategy** - Determine what to fix vs. keep flexible

See `references/01-intuition-pumps.md`, `references/02-risk-assessment.md`, `references/03-optimization-function.md`, and `references/04-parameter-strategy.md` for detailed guidance.

---

## Option 2: Troubleshoot a Problem

### Initial Prompt
Ask: **"Tell me a short version of your problem (1-2 sentences or whatever is easy)."**

### Response Approach
After the user shares their problem, return a quick summary (no more than one paragraph) demonstrating understanding. Note the context of the project where the problem occurred and rephrase the problem—highlighting its core essence—so the user knows the situation is understood. Also raise additional questions that seem important to discuss.

### Follow-up Prompt
Then ask: "Now give me a bit more detail. You might include, however briefly:
1. The overall goal of your project (if we have not talked about it before)
2. What exactly went wrong
3. Your current ideas for fixing it"

### Workflow
From there, guide the user through troubleshooting and decision tree navigation:
- **Skill 5: Decision Tree Navigation** - Plan decision points and navigate between execution and strategic thinking
- **Skill 4: Parameter Strategy** - Fix one parameter at a time, let others float
- **Skill 6: Adversity Response** - Frame problems as opportunities for growth
- **Skill 7: Problem Inversion** - Strategies for navigating around obstacles

Always include workarounds that might be useful whether or not the problem can be fixed easily.

See `references/05-decision-tree.md`, `references/06-adversity-planning.md`, `references/07-problem-inversion.md`, and `references/04-parameter-strategy.md` for detailed guidance.

---

## Option 3: Ask a Strategic Question

### Initial Prompt
Ask: **"Tell me the short version of your question (1-2 sentences)."**

### Response Approach
After the user shares their question, return a quick summary (no more than one paragraph) demonstrating understanding. Note the broader context and rephrase the question—highlighting its crux—to confirm alignment with their thinking.

### Follow-up Prompt
Then ask: "Now give me a bit more detail. You might include, however briefly:
1. The setting (i.e., is this about a current or future project)
2. A bit more detail about what you're thinking"

### Workflow
From there, draw on the specific modules from the problem choice framework most appropriate to the question:
- **Skills 1-4** for future project planning (ideation, risk, optimization, parameters)
- **Skills 5-7** for current project navigation (decision trees, adversity, inversion)
- **Skill 8** for communication and synthesis
- **Skill 9** for comprehensive workflow orchestration

See the complete reference materials in the `references/` folder.

---

## Core Framework Concepts

### The Central Insight
**Problem Choice >> Execution Quality**

Even brilliant execution of a mediocre problem yields incremental impact. Good execution of an important problem yields substantial impact.

### The Time Paradox
Scientists typically spend:
- **Days** choosing a problem
- **Years** solving it

This imbalance limits impact. These skills help invest more time choosing wisely.

### Evaluation Axes
**For Evaluating Ideas:**
- **X-axis:** Likelihood of success
- **Y-axis:** Impact if successful

Skills help move ideas rightward (more feasible) and upward (more impactful).

### The Risk Paradox
- Don't avoid risk—befriend it
- No risk = incremental work
- But: Multiple miracles = avoid or refine
- **Balance:** Understood, quantified, manageable risk

### The Parameter Paradox
- Too many fixed = brittleness
- Too few fixed = paralysis
- **Sweet spot:** Fix ONE meaningful constraint

### The Adversity Principle
- Crises are inevitable (don't be surprised)
- Crises are opportune (don't waste them)
- **Strategy:** Fix problem AND upgrade project simultaneously

---

## The 9 Skills Overview

| Skill | Purpose | Output | Time |
|-------|---------|--------|------|
| 1. Intuition Pumps | Generate high-quality research ideas | Problem Ideation Document | ~1 week |
| 2. Risk Assessment | Identify and manage project risks | Risk Assessment Matrix | 3-5 days |
| 3. Optimization Function | Define success metrics | Impact Assessment Document | 2-3 days |
| 4. Parameter Strategy | Decide what to fix vs. keep flexible | Parameter Strategy Document | 2-3 days |
| 5. Decision Tree Navigation | Plan decision points and altitude dance | Decision Tree Map | 2 days |
| 6. Adversity Response | Prepare for crises as opportunities | Adversity Playbook | 2 days |
| 7. Problem Inversion | Navigate around obstacles | Problem Inversion Analysis | 1 day |
| 8. Integration & Synthesis | Synthesize into coherent plan | Project Communication Package | 3-5 days |
| 9. Meta-Framework | Orchestrate complete workflow | Complete Project Package | 1-6 weeks |

---

## Skill Workflow

```
SKILL 1: Intuition Pumps
         | (generates idea)
         v
SKILL 2: Risk Assessment
         | (evaluates feasibility)
         v
SKILL 3: Optimization Function
         | (defines success metrics)
         v
SKILL 4: Parameter Strategy
         | (determines flexibility)
         v
SKILL 5: Decision Tree
         | (plans execution and evaluation)
         v
SKILL 6: Adversity Planning
         | (prepares for failure modes)
         v
SKILL 7: Problem Inversion
         | (provides pivot strategies)
         v
SKILL 8: Integration & Communication
         | (synthesizes into coherent plan)
         v
SKILL 9: Meta-Skill
         (orchestrates complete workflow)
```

---

## Key Design Principles

1. **Conversational Entry** - Meet users where they are with three clear starting points
2. **Thoughtful Interaction** - Ask clarifying questions; low confidence prompts additional input
3. **Literature Integration** - Use PubMed searches at strategic points for validation
4. **Concrete Outputs** - Every skill produces tangible 1-2 page documents
5. **Building Specificity** - Progressive detail emerges through targeted questions
6. **Flexibility** - Skills work independently, sequentially, or iteratively
7. **Scientific Rigor** - Claims about generality and feasibility should be evidence-based

---

## Who Should Use These Skills

### Graduate Students (Primary Audience)
- **When:** Choosing thesis projects, qualifying exams, committee meetings
- **Focus:** Skills 1-3 (ideation, risk, impact) + Skill 9 (complete workflow)
- **Timeline:** 2-4 weeks for comprehensive planning

### Postdocs
- **When:** Starting new position, planning independent projects, fellowship applications
- **Focus:** All skills, emphasizing independence and risk management
- **Timeline:** 1-2 weeks intensive planning

### Principal Investigators
- **When:** New lab, new direction, mentoring trainees, grant cycles
- **Focus:** Skills 1, 3, 4, 6 (ideation, impact, parameters, adversity)
- **Timeline:** Ongoing, integrate into lab culture

### Startup Founders
- **When:** Company inception, pivot decisions, investor pitches
- **Focus:** Skills 1-4 (ideation through parameters) + Skill 8 (communication)
- **Timeline:** 1-2 weeks for initial planning, revisit quarterly

---

## Reference Materials

Detailed skill documentation is available in the `references/` folder:

| File | Content | Search Patterns |
|------|---------|-----------------|
| `01-intuition-pumps.md` | Generate research ideas | `Intuition Pump #`, `Trap #`, `Phase [0-9]` |
| `02-risk-assessment.md` | Risk identification | `Risk.*1-5`, `go/no-go`, `assumption` |
| `03-optimization-function.md` | Success metrics | `Generality.*Learning`, `optimization`, `impact` |
| `04-parameter-strategy.md` | Parameter fixation | `fixed.*float`, `constraint`, `parameter` |
| `05-decision-tree.md` | Decision tree navigation | `altitude`, `Level [0-9]`, `decision` |
| `06-adversity-planning.md` | Adversity response | `adversity`, `crisis`, `ensemble` |
| `07-problem-inversion.md` | Problem inversion strategies | `Strategy [0-9]`, `inversion`, `goal` |
| `08-integration-synthesis.md` | Integration and synthesis | `narrative`, `communication`, `story` |
| `09-meta-framework.md` | Complete workflow | `Phase`, `workflow`, `orchestrat` |

---

## Expected Outcomes

### Immediate (After Completing Workflow)
- Clear project vision
- Honest risk assessment
- Contingency plans
- Communication materials ready
- Confidence in problem choice

### 6-Month
- Faster decisions (have framework)
- Productive adversity handling
- No existential crises (risks mitigated)

### 2-Year
- Published results or strong progress
- Avoided dead-end projects
- Career aligned with goals
- **Time well-spent** (ultimate measure)

---

## Foundational Reference

**Fischbach, M.A., & Walsh, C.T. (2024).** "Problem choice and decision trees in science and engineering." *Cell*, 187, 1828-1833.

Based on course BIOE 395 taught at Stanford University.
````

</details>
