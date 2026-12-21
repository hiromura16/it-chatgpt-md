# 採用の進捗を管理する

[総合目次](../../../README.md) ｜ [人事・採用](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/human-resources/skills/recruiting-pipeline/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`human-resources/skills/recruiting-pipeline/SKILL.md`

## 定義情報

- 登録名　`recruiting-pipeline`
- 用途　採用パイプラインの段階を追跡し、管理します。 「募集更新」、「候補者パイプライン」、「候補者数」、「採用状況」、またはユーザーが調達、スクリーニング、インタビュー、またはオファーを拡張することについて議論するときにトリガー。


# パイプラインの採用

調達パイプラインを調達から提供受入を通じて管理するのに役立ちます。

## パイプラインステージ

| ステージ | 説明 | 重要なアクション |
|-------|-------------|-------------|
| ソース | 識別され、達された | パーソナライズされたアウトリーチ |
| 画面の一覧 | 電話/ビデオ画面 | 基本フィットの評価 |
| インタビュー | 現場やパネルインタビュー | 構造評価 |
| デリフ | チーム決定 | 校正フィードバック |
| オファー | オファーの拡張 | 無料のパッケージ、交渉 |
| 受付中 | 受付可 | オンボーディングへの移行 |

## メトリックからトラック

- **パイプライン速度** : ステージごとの日
- **変換率** : ステージツーステージドロップオフ
- **ソースの有効性** : どのチャネルが雇用を産生するのか
- **受入率のオファー** : 提供の延長対受
- **記入する時間**: 備考から予約受付まで

## ATSが接続されている場合

候補データを自動で引き、ステータスを更新し、パイプラインメトリックをリアルタイムに追跡します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: recruiting-pipeline
description: Track and manage recruiting pipeline stages. Trigger with "recruiting update", "candidate pipeline", "how many candidates", "hiring status", or when the user discusses sourcing, screening, interviewing, or extending offers.
---

# Recruiting Pipeline

Help manage the recruiting pipeline from sourcing through offer acceptance.

## Pipeline Stages

| Stage | Description | Key Actions |
|-------|-------------|-------------|
| Sourced | Identified and reached out | Personalized outreach |
| Screen | Phone/video screen | Evaluate basic fit |
| Interview | On-site or panel interviews | Structured evaluation |
| Debrief | Team decision | Calibrate feedback |
| Offer | Extending offer | Comp package, negotiation |
| Accepted | Offer accepted | Transition to onboarding |

## Metrics to Track

- **Pipeline velocity**: Days per stage
- **Conversion rates**: Stage-to-stage drop-off
- **Source effectiveness**: Which channels produce hires
- **Offer acceptance rate**: Offers extended vs. accepted
- **Time to fill**: Days from req open to offer accepted

## If ATS Connected

Pull candidate data automatically, update statuses, and track pipeline metrics in real time.
````

</details>
