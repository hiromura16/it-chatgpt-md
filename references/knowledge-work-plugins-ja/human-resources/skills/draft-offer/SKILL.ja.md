# 採用条件の提示案を作る

[総合目次](../../../README.md) ｜ [人事・採用](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/human-resources/skills/draft-offer/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`human-resources/skills/draft-offer/SKILL.md`

## 定義情報

- 登録名　`draft-offer`
- 用途　オファーレターを、コンプリートの詳細と条件で書きます。候補がオファーの準備ができたら、コンプリートパッケージ(ベース、エクイティ、署名ボーナス)を組み立てて、オファーレターテキスト自体を書いて、または採用管理者のための交渉ガイダンスを準備するときに使用します。
- 引数の例　"<role and level>"


# /draft-offer

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

新規採用のオファーレターを完成させる。

## 使い方

``````text
/draft-offer $ の費用
``````

## あなたから必要なもの

- **役割とタイトル** : どのような位置?
- **レベル** : ジュニア、中、シニア、スタッフ等
- **所在地:東京都** : どこに拠点を置いているのか?(コンフィックスとメリット)
- **報酬** : 基本給、株式、署名ボーナス(該当する場合)
- **開始日** : いつから始まりますか?
- **採用マネージャー** 誰が報告するのか

全部詳細がない場合は、自分で考えてもらえると思います。

## 出力

``````text
## 提供レタードラフト: [ロール] — [レベル]

### 補償パッケージ
| コンポーネント | 詳細 |
|-----------|---------|
| **基礎給与** | $[X]/年 |
| **エクイティ** | [X株/単位]、[株式スケジュール] |
| **ボーナスの署名** | $[X] (該当する場合) |
| **ターゲットボーナス** | [X] 基底の% (該当する場合) |
| **総合初年度補正** | $[X] |

### 会員規約
- **開始日** : [日時]
- **レポート** : [マネージャー]
- **所在地:東京都** : [オフィス・リモート・ハイブリッド]
- **雇用形態** : [フルタイム、期限]

### 利点 概要
[主給は、候補者に関連したハイライト]

### 手紙のテキストを提供して下さい

親愛なる [候補者名],

弊社では、【会社】の「定番」をお客様にお申し出頂き、誠に有難うございます。

[提供文字のテキストを完成]

### 採用担当者の注意
- 【必要に応じて交渉ガイダンス】
- [コンプバンドのコンテキスト]
- [任意のフラグや考慮事項]
``````

## コネクターが利用できる場合

**日中～日** が接続されている場合:
- レベル/ロールのコンプバンドデータをプル
- ヘッドアカウントの承認を確認する
- オートポップスチャールの利点の詳細

**ツイート** が接続されている場合:
- 応募者からの候補者の詳細情報を引っ張って下さい
- パイプラインでオファーステータスを更新する

## ヒント

1. **トータルコンプリートを同梱** — 基本ではなく、総報酬を比較できる。
2. **株式について具体的に** — 共有カウント、現在の評価方法、ベスティングスケジュール。
3. **パーソナライズ** — インタビュープロセスから、温かみのあるものに言及する。

---

<details>
<summary>原文を開く</summary>

````text
---
name: draft-offer
description: Draft an offer letter with comp details and terms. Use when a candidate is ready for an offer, assembling a total comp package (base, equity, signing bonus), writing the offer letter text itself, or prepping negotiation guidance for the hiring manager.
argument-hint: "<role and level>"
---

# /draft-offer

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Draft a complete offer letter for a new hire.

## Usage

```
/draft-offer $ARGUMENTS
```

## What I Need From You

- **Role and title**: What position?
- **Level**: Junior, Mid, Senior, Staff, etc.
- **Location**: Where will they be based? (affects comp and benefits)
- **Compensation**: Base salary, equity, signing bonus (if applicable)
- **Start date**: When should they start?
- **Hiring manager**: Who will they report to?

If you don't have all details, I'll help you think through them.

## Output

```markdown
## Offer Letter Draft: [Role] — [Level]

### Compensation Package
| Component | Details |
|-----------|---------|
| **Base Salary** | $[X]/year |
| **Equity** | [X shares/units], [vesting schedule] |
| **Signing Bonus** | $[X] (if applicable) |
| **Target Bonus** | [X]% of base (if applicable) |
| **Total First-Year Comp** | $[X] |

### Terms
- **Start Date**: [Date]
- **Reports To**: [Manager]
- **Location**: [Office / Remote / Hybrid]
- **Employment Type**: [Full-time, Exempt]

### Benefits Summary
[Key benefits highlights relevant to the candidate]

### Offer Letter Text

Dear [Candidate Name],

We are pleased to offer you the position of [Title] at [Company]...

[Complete offer letter text]

### Notes for Hiring Manager
- [Negotiation guidance if needed]
- [Comp band context]
- [Any flags or considerations]
```

## If Connectors Available

If **~~HRIS** is connected:
- Pull comp band data for the level/role
- Verify headcount approval
- Auto-populate benefits details

If **~~ATS** is connected:
- Pull candidate details from the application
- Update offer status in the pipeline

## Tips

1. **Include total comp** — Candidates compare total compensation, not just base.
2. **Be specific about equity** — Share count, current valuation method, vesting schedule.
3. **Personalize** — Reference something from the interview process to make it warm.
````

</details>
