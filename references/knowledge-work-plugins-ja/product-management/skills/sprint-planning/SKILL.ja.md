# スプリントを計画する

[総合目次](../../../README.md) ｜ [プロダクト管理](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/skills/sprint-planning/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`product-management/skills/sprint-planning/SKILL.md`

## 定義情報

- 登録名　`sprint-planning`
- 用途　スプリントを計画 — スコープの作業、推定能力、目標を設定し、スプリント計画を策定します。新しいスプリントをオフにキックするときに使用して、チーム可用性(PTOと会議のアカウント)に対するバックログをサイジングし、P0対ストレッチ、または最後のスプリントからキャリーオーバーを処理する。
- 引数の例　「[印刷名・日付範囲]」


# /sprint-planning

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

作業をスキャッピングし、能力を推定し、明確な目標を設定することでスプリントを計画する。

## 使い方

``````text
/sprint-planning $ の費用
``````

## 仕組み

``````text
┌─────────────────────────────────────────────────────────────────┐
│ プリントプランニング │
├─────────────────────────────────────────────────────────────────┤
│ スタンドアロン(常に作品) │
│ ✓ スプリントのゴールと成功基準を定義する │
│ ◯ チーム能力を推定(PTO、会議のアカウント) │
│ ✓ バックログ項目のスコープと優先順位付け │
│ ✓ 依存関係とリスクを特定する │
│ ✓ sprintプランのドキュメントを生成 │
├─────────────────────────────────────────────────────────────────┤
│ スーパーチャージド(工具を接続する際に) │
│ + プロジェクトトラッカー: バックログをプルし、スプリントを作成、アイテムを割り当てる │
│ + カレンダー: PTOのアカウントと容量での会議 │
│ +チャット:チームとスプリントプランをシェアする │
└─────────────────────────────────────────────────────────────────┘
``````

## あなたから必要なもの

- **チームメンバー** チームに誰がいるのか、その空き状況は?
- **プリント長さ** : 週数・週数
- **バックログ** : 優先順位付けとは?(トラッカー、ペースト、記述からプル)
- **キャリア** : 最後のスプリントから未完成品は?
- **依存関係** : 他のチームでブロックされていること

## 出力

``````text
## プリントプラン:[印刷名]
**日程:** [スタート] — [終了] | **チーム:** [X] エンジニア
**プリントゴール:** [成功の1つの明確な文が見えるもの]

### 容量:
| スタッフ | 利用可能な日 | 所在地: | 補足 |
|--------|---------------|------------|-------|
| [お名前] | [Y]の[X] | [X] ポイント/時間 | [PTO、オンコール等] |
| **総合TOP** | **[X]** | **[X] ポイント** | |

### プリントバックログ
| 優先度 | アイテム | 見積り | 担当者 | 依存関係 |
|----------|------|----------|-------|--------------|
| P0 | [船舶] | [X] PTs | [出演者] | [なし/Xでブロック] |
| P1 | 【船】 | [X] PTs | [出演者] | [なし] |
| P2 | [ストレッチ] | [X] PTs | [出演者] | [なし] |

### 計画された容量:[X]ポイント|スプリントロード:[X]ポイント([X]%の容量)

### リスク
| リスク | ソリューション | ミッション |
|------|--------|------------|
| [リスク] | 【何が起こるか】 | [何をすべきか] |

### Doneの意味
- [ ] コードレビューと合併
- [ ] 合格試験
- [ ] ドキュメントの更新(該当する場合)
- [ ] 製品看板オフ

### 主要日付
| 日 時 | イベント情報 |
|------|-------|
| [日程] | プリント開始 |
| [日程] | ミッドプリントチェックイン |
| [日程] | プリント終了/デモ |
| [日程] | レトロ |
``````

## ヒント

1. **バッファを離れる** — 70-80% の容量を計画します。中断します。
2. **クリアスプリントのゴール** — 1つの文にそれを記述できないと、スプリントは非焦点になります。
3. **ストレッチアイテムを識別** — 物事が期待よりも長くなら、何を切り取るかを知る。
4. **正直に追い越し** — 何かが出荷しなかった場合、なぜか再コミットする前に理解してください。

---

<details>
<summary>原文を開く</summary>

````text
---
name: sprint-planning
description: Plan a sprint — scope work, estimate capacity, set goals, and draft a sprint plan. Use when kicking off a new sprint, sizing a backlog against team availability (accounting for PTO and meetings), deciding what's P0 vs. stretch, or handling carryover from the last sprint.
argument-hint: "[sprint name or date range]"
---

# /sprint-planning

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Plan a sprint by scoping work, estimating capacity, and setting clear goals.

## Usage

```
/sprint-planning $ARGUMENTS
```

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                    SPRINT PLANNING                                 │
├─────────────────────────────────────────────────────────────────┤
│  STANDALONE (always works)                                       │
│  ✓ Define sprint goals and success criteria                     │
│  ✓ Estimate team capacity (accounting for PTO, meetings)        │
│  ✓ Scope and prioritize backlog items                           │
│  ✓ Identify dependencies and risks                              │
│  ✓ Generate sprint plan document                                │
├─────────────────────────────────────────────────────────────────┤
│  SUPERCHARGED (when you connect your tools)                      │
│  + Project tracker: Pull backlog, create sprint, assign items   │
│  + Calendar: Account for PTO and meetings in capacity           │
│  + Chat: Share sprint plan with the team                        │
└─────────────────────────────────────────────────────────────────┘
```

## What I Need From You

- **Team**: Who's on the team and their availability this sprint?
- **Sprint length**: How many days/weeks?
- **Backlog**: What's prioritized? (Pull from tracker, paste, or describe)
- **Carryover**: Anything unfinished from last sprint?
- **Dependencies**: Anything blocked on other teams?

## Output

```markdown
## Sprint Plan: [Sprint Name]
**Dates:** [Start] — [End] | **Team:** [X] engineers
**Sprint Goal:** [One clear sentence about what success looks like]

### Capacity
| Person | Available Days | Allocation | Notes |
|--------|---------------|------------|-------|
| [Name] | [X] of [Y] | [X] points/hours | [PTO, on-call, etc.] |
| **Total** | **[X]** | **[X] points** | |

### Sprint Backlog
| Priority | Item | Estimate | Owner | Dependencies |
|----------|------|----------|-------|--------------|
| P0 | [Must ship] | [X] pts | [Person] | [None / Blocked by X] |
| P1 | [Should ship] | [X] pts | [Person] | [None] |
| P2 | [Stretch] | [X] pts | [Person] | [None] |

### Planned Capacity: [X] points | Sprint Load: [X] points ([X]% of capacity)

### Risks
| Risk | Impact | Mitigation |
|------|--------|------------|
| [Risk] | [What happens] | [What to do] |

### Definition of Done
- [ ] Code reviewed and merged
- [ ] Tests passing
- [ ] Documentation updated (if applicable)
- [ ] Product sign-off

### Key Dates
| Date | Event |
|------|-------|
| [Date] | Sprint start |
| [Date] | Mid-sprint check-in |
| [Date] | Sprint end / Demo |
| [Date] | Retro |
```

## Tips

1. **Leave buffer** — Plan to 70-80% capacity. You will get interrupts.
2. **One clear sprint goal** — If you can't state it in one sentence, the sprint is unfocused.
3. **Identify stretch items** — Know what to cut if things take longer than expected.
4. **Carry over honestly** — If something didn't ship, understand why before re-committing.
````

</details>
