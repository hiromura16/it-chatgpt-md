# 障害に対応する

[総合目次](../../../README.md) ｜ [ソフトウェア開発](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/skills/incident-response/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`engineering/skills/incident-response/SKILL.md`

**識別子**　`incident-response`  
**用途**　初期判断、連絡、事後検証の記録を含むインシデント対応を進めます。「インシデントが発生した」「本番が停止した」という連絡を受けたとき、アラートの重大度を見極めるとき、対応中の状況を更新するとき、解消後に個人の責任を追及しない事後検証レポートを書くときに使います。  
**引数**　〈インシデントの説明またはアラート〉

# /incident-response

> 見慣れないプレースホルダーがあるときや、接続済みのツールを確認したいときは、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

検知から事後検証まで、インシデントへの対応を管理します。

## 使い方

```
/incident-response $ARGUMENTS
```

## モード

```
/incident-response new [説明]     # 新たなインシデントの対応を開始
/incident-response update [状況]  # 状況の更新を投稿
/incident-response postmortem     # インシデントの記録から事後検証レポートを生成
```

モードが指定されていないときは、今どの段階にいるかを尋ねます。

## 仕組み

```
インシデント対応

第1段階　初期判断
  ✓ 重大度を判定する（SEV1〜4）
  ✓ 影響を受けるシステムと利用者を特定する
  ✓ 役割を割り当てる（指揮担当者〔IC〕、連絡担当者、対応要員）

第2段階　連絡
  ✓ 社内向けの状況報告を起草する
  ✓ 必要に応じて顧客への連絡文を起草する
  ✓ 対応専用の連絡場所を設け、報告の間隔を決める

第3段階　影響の軽減
  ✓ 実施した軽減策を記録する
  ✓ 出来事を時系列で追跡する
  ✓ 解消を確認する

第4段階　事後検証
  ✓ 個人の責任を追及しない事後検証レポートを作成する
  ✓ 出来事を時系列に再構成する
  ✓ なぜを5回繰り返して根本原因を分析する
  ✓ 対応項目と担当者を決める
```

## 重大度の分類

| レベル | 判定の目安 | 対応時間 |
|---|---|---|
| SEV1 | サービスが停止し、全利用者に影響がある | 直ちに全員で対応 |
| SEV2 | 主要機能が低下し、多数の利用者に影響がある | 15分以内 |
| SEV3 | 補助的な機能の問題で、一部の利用者に影響がある | 1時間以内 |
| SEV4 | 表示上の問題、または影響の小さい問題 | 翌営業日 |

## 連絡の指針

一定の間隔で、事実に基づく明確な報告を行います。何が起きているか、誰が影響を受けているか、どんな対応をしているか、次にいつ報告するかを含めます。

## 出力する状況報告

```markdown
## インシデントの状況報告　[件名]
**重大度**　SEV[1〜4] | **状態**　調査中 | 問題箇所を特定 | 監視中 | 解消済み
**影響**　[影響を受ける人や対象]
**最終更新**　[日時]

### 現状
[今分かっていること]

### 実施済みの対応
- [対応1]
- [対応2]

### 今後の予定
- [次に行うことと完了見込み]

### 経過
| 時刻 | 出来事 |
|---|---|
| [HH:MM] | [出来事] |
```

## 出力する事後検証レポート

```markdown
## 事後検証　[インシデント名]
**日付**　[日付] | **継続時間**　[X時間] | **重大度**　SEV[X]
**執筆者**　[氏名] | **状態**　下書き

### 概要
[平易な言葉で2〜3文にまとめる]

### 影響
- [影響を受けた利用者]
- [影響の続いた時間]
- [数値にできる場合は事業への影響]

### 経過
| 時刻（UTC） | 出来事 |
|---|---|
| [HH:MM] | [出来事] |

### 根本原因
[インシデントを引き起こした原因を詳しく説明]

### なぜを5回繰り返す
1. なぜ[症状]が発生したのか？ → [理由]
2. なぜ[原因1]が発生したのか？ → [理由]
3. なぜ[原因2]が発生したのか？ → [理由]
4. なぜ[原因3]が発生したのか？ → [理由]
5. なぜ[原因4]が発生したのか？ → [根本原因]

### うまくいったこと
- [効果があったこと]

### うまくいかなかったこと
- [効果がなかったこと]

### 対応項目
| 対応 | 担当者 | 優先度 | 期限 |
|---|---|---|---|
| [対応] | [担当者] | P0/P1/P2 | [日付] |

### 得られた教訓
[チームで共有すべき要点]
```

## コネクターが使える場合

**監視**（`~~monitoring`）を接続している場合

- アラートの詳細と指標を取得します。
- 影響の出ている指標のグラフを表示します。

**インシデント管理**（`~~incident management`）を接続している場合

- PagerDutyまたはOpsgenieでインシデントを登録・更新します。
- オンコール担当の対応要員を呼び出します。

**チャット**（`~~chat`）を接続している場合

- インシデント用チャンネルに状況報告を投稿します。
- 対応専用のチャンネルを作成します。

## 依頼のコツ

1. **すぐに記録を始める。** すべての情報がそろうのを待たず、分かり次第更新します。
2. **事実に即して報告する。** 判明したこと、実施したこと、次に行うことに絞り、憶測は避けます。
3. **事後検証で個人の責任を追及しない。** システムと手順に焦点を当てます。

---

<details>
<summary>原文を開く</summary>

````text
---
name: incident-response
description: Run an incident response workflow — triage, communicate, and write postmortem. Trigger with "we have an incident", "production is down", an alert that needs severity assessment, a status update mid-incident, or when writing a blameless postmortem after resolution.
argument-hint: "<incident description or alert>"
---

# /incident-response

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Manage an incident from detection through postmortem.

## Usage

```
/incident-response $ARGUMENTS
```

## Modes

```
/incident-response new [description]     # Start a new incident
/incident-response update [status]       # Post a status update
/incident-response postmortem            # Generate postmortem from incident data
```

If no mode is specified, ask what phase the incident is in.

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                    INCIDENT RESPONSE                               │
├─────────────────────────────────────────────────────────────────┤
│  Phase 1: TRIAGE                                                  │
│  ✓ Assess severity (SEV1-4)                                     │
│  ✓ Identify affected systems and users                          │
│  ✓ Assign roles (IC, comms, responders)                         │
│                                                                    │
│  Phase 2: COMMUNICATE                                              │
│  ✓ Draft internal status update                                  │
│  ✓ Draft customer communication (if needed)                     │
│  ✓ Set up war room and cadence                                   │
│                                                                    │
│  Phase 3: MITIGATE                                                 │
│  ✓ Document mitigation steps taken                               │
│  ✓ Track timeline of events                                      │
│  ✓ Confirm resolution                                            │
│                                                                    │
│  Phase 4: POSTMORTEM                                               │
│  ✓ Blameless postmortem document                                 │
│  ✓ Timeline reconstruction                                       │
│  ✓ Root cause analysis (5 whys)                                  │
│  ✓ Action items with owners                                      │
└─────────────────────────────────────────────────────────────────┘
```

## Severity Classification

| Level | Criteria | Response Time |
|-------|----------|---------------|
| SEV1 | Service down, all users affected | Immediate, all-hands |
| SEV2 | Major feature degraded, many users affected | Within 15 min |
| SEV3 | Minor feature issue, some users affected | Within 1 hour |
| SEV4 | Cosmetic or low-impact issue | Next business day |

## Communication Guidance

Provide clear, factual updates at regular cadence. Include: what's happening, who's affected, what we're doing, when the next update is.

## Output — Status Update

```markdown
## Incident Update: [Title]
**Severity:** SEV[1-4] | **Status:** Investigating | Identified | Monitoring | Resolved
**Impact:** [Who/what is affected]
**Last Updated:** [Timestamp]

### Current Status
[What we know now]

### Actions Taken
- [Action 1]
- [Action 2]

### Next Steps
- [What's happening next and ETA]

### Timeline
| Time | Event |
|------|-------|
| [HH:MM] | [Event] |
```

## Output — Postmortem

```markdown
## Postmortem: [Incident Title]
**Date:** [Date] | **Duration:** [X hours] | **Severity:** SEV[X]
**Authors:** [Names] | **Status:** Draft

### Summary
[2-3 sentence plain-language summary]

### Impact
- [Users affected]
- [Duration of impact]
- [Business impact if quantifiable]

### Timeline
| Time (UTC) | Event |
|------------|-------|
| [HH:MM] | [Event] |

### Root Cause
[Detailed explanation of what caused the incident]

### 5 Whys
1. Why did [symptom]? → [Because...]
2. Why did [cause 1]? → [Because...]
3. Why did [cause 2]? → [Because...]
4. Why did [cause 3]? → [Because...]
5. Why did [cause 4]? → [Root cause]

### What Went Well
- [Things that worked]

### What Went Poorly
- [Things that didn't work]

### Action Items
| Action | Owner | Priority | Due Date |
|--------|-------|----------|----------|
| [Action] | [Person] | P0/P1/P2 | [Date] |

### Lessons Learned
[Key takeaways for the team]
```

## If Connectors Available

If **~~monitoring** is connected:
- Pull alert details and metrics
- Show graphs of affected metrics

If **~~incident management** is connected:
- Create or update incident in PagerDuty/Opsgenie
- Page on-call responders

If **~~chat** is connected:
- Post status updates to incident channel
- Create war room channel

## Tips

1. **Start writing immediately** — Don't wait for complete information. Update as you learn more.
2. **Keep updates factual** — What we know, what we've done, what's next. No speculation.
3. **Postmortems are blameless** — Focus on systems and processes, not individuals.
````

</details>
