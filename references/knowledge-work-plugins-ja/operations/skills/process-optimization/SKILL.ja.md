# 業務プロセスを改善する

[総合目次](../../../README.md) ｜ [業務運用](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/skills/process-optimization/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`operations/skills/process-optimization/SKILL.md`

**スキル名**　`process-optimization`

**用途**　業務手順を分析し、改善します。「この業務は時間がかかる」「どう改善できるか」「この作業の流れを簡素化したい」「手順が多すぎる」「ボトルネック」といった言葉が出たとき、または改善したい非効率な業務について利用者が説明したときに使います。

# 業務プロセスの最適化

現在の業務手順を分析して改善策を提案します。

## 分析の進め方

### 1. 現状を図にする

- すべての工程、判断箇所、引継ぎを記録する。
- 誰が何を担当し、各工程に何分かかるかを把握する。
- 手作業、承認、待ち時間を記す。

### 2. 無駄を見つける

- **待ち時間**　処理の順番や承認を待つ時間。
- **やり直し**　失敗して再度行う工程。
- **引継ぎ**　引継ぎのたびにミスや遅延が生じる可能性がある。
- **過剰な処理**　価値を生まない工程。
- **手作業**　自動化できる仕事。

### 3. 改善後の流れを設計する

- 不要な工程をなくす。
- 可能な部分を自動化する。
- 引継ぎを減らす。
- 互いに独立した工程を並行して進める。
- 作業を止める関門を増やさず、途中で確認する箇所を設ける。

### 4. 効果を測る

- 1回あたりの短縮時間
- エラー率の低下
- 費用の削減額
- 従業員満足度の向上

## 出力

改善前と改善後の業務の流れを比較し、具体的な改善案、予想される効果、実施計画を提示します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: process-optimization
description: Analyze and improve business processes. Trigger with "this process is slow", "how can we improve", "streamline this workflow", "too many steps", "bottleneck", or when the user describes an inefficient process they want to fix.
---

# Process Optimization

Analyze existing processes and recommend improvements.

## Analysis Framework

### 1. Map Current State
- Document every step, decision point, and handoff
- Identify who does what and how long each step takes
- Note manual steps, approvals, and waiting times

### 2. Identify Waste
- **Waiting**: Time spent in queues or waiting for approvals
- **Rework**: Steps that fail and need to be redone
- **Handoffs**: Each handoff is a potential point of failure or delay
- **Over-processing**: Steps that add no value
- **Manual work**: Tasks that could be automated

### 3. Design Future State
- Eliminate unnecessary steps
- Automate where possible
- Reduce handoffs
- Parallelize independent steps
- Add checkpoints (not gates)

### 4. Measure Impact
- Time saved per cycle
- Error rate reduction
- Cost savings
- Employee satisfaction improvement

## Output

Produce a before/after process comparison with specific improvement recommendations, estimated impact, and an implementation plan.
````

</details>
