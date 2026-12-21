# 人事評価をまとめる

[総合目次](../../../README.md) ｜ [人事・採用](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/human-resources/skills/performance-review/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`human-resources/skills/performance-review/SKILL.md`

## 定義情報

- 登録名　`performance-review`
- 用途　自己評価、管理者テンプレート、校正準備のパフォーマンスレビューを構成します。 レビューシーズンがキックオフに使用し、セルフアセットテンプレートを必要とし、直接レポートのマネージャーレビューを書く、評価分布のプリッピング、および特定の行動例へのバグフィードバックのオンにするときに使用します。
- 引数の例　"<employee name or review cycle>"


# /performance-review

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

パフォーマンスレビューテンプレートを生成し、フィードバックを構造化するのに役立ちます。

## 使い方

``````text
/performance-review $ の費用
``````

## モード

``````text
/performance-review 自己評価 # 自己評価テンプレートを生成
/performance-review 管理者 [employee] # 管理者は、特定の人のためのテンプレートを見直します
/performance-review 校正 # 校正準備書類
``````

モードを指定しない場合は、必要なレビューの種類を尋ねます。

## 出力 — 自己評価テンプレート

``````text
## 自己評価:【レビュー期間】

### 主要な伴奏
【この期間の達成度は、最上位3～5位を選ばせます。それぞれの状況や貢献度、影響について説明してください。】

1. **[実績]**
   - 状況: [コンテキスト]
   - 貢献: [あなたがしたもの]
   - 影響: [測定結果]

### ゴールズレビュー
| ゴール | 状態 | 証拠 |
|------|--------|----------|
| [最終期間からゴール] | め / 抜粋 / ミス | 【お知り合いのポイント】 |

### 成長区域
[成長したのは、成長したのか?新しいスキル、拡大されたスコープ、リーダーシップの瞬間。]

### チャレンジ
【硬いものって?どう違うの?】

### 次回のゴール
1. [ゴール — 特定および測定可能]
2. [ゴール]
3. [ゴール]

### マネージャーのためのフィードバック
[管理者がサポートするのはどうすればよいですか?]
``````

## 出力 — マネージャーレビュー

``````text
## パフォーマンスレビュー: [従業員名]
**期間:** [日時範囲] | **マネージャー:** [お名前]

### 総合評価: [出典/ミート/期待値の下]

### パフォーマンス概要
[2-3 文全体評価]

### 主力強さ
- [具体的な例で強度を]
- [具体的な例で強度を]

### 開発分野
- [特定、行動指針のあるエリア]
- [特定、行動指針のあるエリア]

### 目標達成
| ゴール | リクルート | 投稿ナビゲーション |
|------|--------|----------|
| [ゴール] | [リング] | [特定観測] |

### インパクトと貢献
【チーム/組織の貢献と影響について】

### 開発計画
| スキル | 流れの | ターゲット | アクション |
|-------|---------|--------|---------|
| [スキール] | [レベル] | [レベル] | [アクセス方法] |

### 報酬の提言
[プロモーション/エクイティリフレッシュ/調整/変更なし]
``````

## 出力 — 校正

``````text
## 校正準備:[レビューサイクル]
**マネージャー:** [お名前] | **チーム:** [チーム] | **期間:** [日時範囲]

### チーム概要
| 社員雇用 | 役割 | レベル | テニュア | 提案された評価 | 補足 |
|----------|------|-------|--------|-----------------|-------|
| [お名前] | [ロール] | [レベル] | [X年] | [リング] | [キーコンテキスト] |

### 格付分布
| リクルート | カウント数 | チームメンバーの% | 会社のターゲット |
|--------|-------|-----------|----------------|
| 期待を超える | [X] | [X]% | ~15-20% |
| 期待に応える | [X] | [X]% | ~60-70% |
| 期待の下 | [X] | [X]% | ~10-15% |

### 校正ディスカッションポイント
1. **[社員]** — [この評価が議論を必要とする場合があるのはなぜ,例えば, ボーダーライン, レベルの最初のレビュー, 最近のロール変更]
2. **[社員]** — [注意点]

### プロモーションの候補者
| 社員雇用 | 現在のレベル | 提案されたレベル | 正式化 |
|----------|-------------|----------------|---------------|
| [お名前] | [カレント] | [提案] | [次のレベルのパフォーマンスの証拠] |

### 報酬アクション
| 社員雇用 | 対応 | 正式化 |
|----------|--------|---------------|
| [お名前] | 【プロモーション/エクイティリフレッシュ/市場調整/保持】 | [なぜか] |

### マネージャーノート
[校正グループを記述する — チームの変更、orgシフト、プロジェクトへの影響を知るべきだ]
``````

## コネクターが利用できる場合

**日中～日** が接続されている場合:
- 事前レビュー履歴と目標追跡データを引き寄せる
- 従業員の詳細情報と現在の役割情報をプリポジュレーション

**～プロジェクトトラッカー** が接続されている場合:
- 完成した作品と審査期間の貢献を引っ張る
- 特定のチケットとプロジェクトマイルストーンを証拠として参照

## ヒント

1. **具体的に** — 「素晴らしい仕事」はフィードバックではありません。「新しいCIパイプラインを実装することで、デプロイ時間を40%削減できます。」
2. **正・建設的なバランス** — どちらも必須です。 どちらも驚きでなければなりません。
3. **人格ではなく行動に焦点を合わせる** — 「あなたの文書は不完全だった」と「気にしない」。
4. **開発の実用的な** 「コミュニケーションの改善」が漠然としている。「次のチームでプレゼントする」がアクションできる。

---

<details>
<summary>原文を開く</summary>

````text
---
name: performance-review
description: Structure a performance review with self-assessment, manager template, and calibration prep. Use when review season kicks off and you need a self-assessment template, writing a manager review for a direct report, prepping rating distributions and promotion cases for calibration, or turning vague feedback into specific behavioral examples.
argument-hint: "<employee name or review cycle>"
---

# /performance-review

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Generate performance review templates and help structure feedback.

## Usage

```
/performance-review $ARGUMENTS
```

## Modes

```
/performance-review self-assessment       # Generate self-assessment template
/performance-review manager [employee]    # Manager review template for a specific person
/performance-review calibration           # Calibration prep document
```

If no mode is specified, ask what type of review they need.

## Output — Self-Assessment Template

```markdown
## Self-Assessment: [Review Period]

### Key Accomplishments
[List your top 3-5 accomplishments this period. For each, describe the situation, your contribution, and the impact.]

1. **[Accomplishment]**
   - Situation: [Context]
   - Contribution: [What you did]
   - Impact: [Measurable result]

### Goals Review
| Goal | Status | Evidence |
|------|--------|----------|
| [Goal from last period] | Met / Exceeded / Missed | [How you know] |

### Growth Areas
[Where did you grow? New skills, expanded scope, leadership moments.]

### Challenges
[What was hard? What would you do differently?]

### Goals for Next Period
1. [Goal — specific and measurable]
2. [Goal]
3. [Goal]

### Feedback for Manager
[How can your manager better support you?]
```

## Output — Manager Review

```markdown
## Performance Review: [Employee Name]
**Period:** [Date range] | **Manager:** [Your name]

### Overall Rating: [Exceeds / Meets / Below Expectations]

### Performance Summary
[2-3 sentence overall assessment]

### Key Strengths
- [Strength with specific example]
- [Strength with specific example]

### Areas for Development
- [Area with specific, actionable guidance]
- [Area with specific, actionable guidance]

### Goal Achievement
| Goal | Rating | Comments |
|------|--------|----------|
| [Goal] | [Rating] | [Specific observations] |

### Impact and Contributions
[Describe their biggest contributions and impact on the team/org]

### Development Plan
| Skill | Current | Target | Actions |
|-------|---------|--------|---------|
| [Skill] | [Level] | [Level] | [How to get there] |

### Compensation Recommendation
[Promotion / Equity refresh / Adjustment / No change — with justification]
```

## Output — Calibration

```markdown
## Calibration Prep: [Review Cycle]
**Manager:** [Your name] | **Team:** [Team] | **Period:** [Date range]

### Team Overview
| Employee | Role | Level | Tenure | Proposed Rating | Notes |
|----------|------|-------|--------|-----------------|-------|
| [Name] | [Role] | [Level] | [X years] | [Rating] | [Key context] |

### Rating Distribution
| Rating | Count | % of Team | Company Target |
|--------|-------|-----------|----------------|
| Exceeds Expectations | [X] | [X]% | ~15-20% |
| Meets Expectations | [X] | [X]% | ~60-70% |
| Below Expectations | [X] | [X]% | ~10-15% |

### Calibration Discussion Points
1. **[Employee]** — [Why this rating may need discussion, e.g., borderline, first review at level, recent role change]
2. **[Employee]** — [Discussion point]

### Promotion Candidates
| Employee | Current Level | Proposed Level | Justification |
|----------|-------------|----------------|---------------|
| [Name] | [Current] | [Proposed] | [Evidence of next-level performance] |

### Compensation Actions
| Employee | Action | Justification |
|----------|--------|---------------|
| [Name] | [Promotion / Equity refresh / Market adjustment / Retention] | [Why] |

### Manager Notes
[Context the calibration group should know — team changes, org shifts, project impacts]
```

## If Connectors Available

If **~~HRIS** is connected:
- Pull prior review history and goal tracking data
- Pre-populate employee details and current role information

If **~~project tracker** is connected:
- Pull completed work and contributions for the review period
- Reference specific tickets and project milestones as evidence

## Tips

1. **Be specific** — "Great job" isn't feedback. "You reduced deploy time 40% by implementing the new CI pipeline" is.
2. **Balance positive and constructive** — Both are essential. Neither should be a surprise.
3. **Focus on behaviors, not personality** — "Your documentation has been incomplete" vs. "You're careless."
4. **Make development actionable** — "Improve communication" is vague. "Present at the next team all-hands" is actionable.
````

</details>
