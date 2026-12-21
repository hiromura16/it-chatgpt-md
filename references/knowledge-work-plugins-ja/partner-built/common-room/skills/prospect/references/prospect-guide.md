# 共通ルームのプロスペクター — 利用ガイド

[総合目次](../../../../../README.md) ｜ [Common Roomによる顧客調査](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/common-room/skills/prospect/references/prospect-guide.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/common-room/skills/prospect/references/prospect-guide.md`

# 共通ルームのプロスペクター — 利用ガイド

## 二つのオブジェクトタイプ(Critical)

これらを混同しないでください。異なるフィールドとフィルタセットがあります。

| | `ProspectorCompany` (Net-New) | `Organization` (CRの既に) |
|---|---|---|
| **出典** | 共通ルームの外部データグラフ | CRワークスペース(フルプロファイル+信号履歴) |
| **利用可能なフィールド** | 社名、ドメイン、規模、業界、資本調達、収益、所在地 | すべてが — シグナル、スコア、CRMデータ、RoomieAI、コミュニティ活動 |
| **利用可能なフィルタ** | 唯一の理工学と技術 | あらゆる固形プラス信号ベース、スコアベース、セグメントベースの、CRMフィルタ |
| **用途・用途** | テリトリー計画、トップオブファネルリストビル | 温暖なアカウント、拡張候補、意図的なシグナルの優先順位付け |

## どのオブジェクトタイプを使うかを決める

| ユーザは言う... | 同様にオブジェクトタイプ |
|-------------|-------------------|
| 「自分のアカウントのハッシュは売買シグナルを提示しているのか?」 | `Organization` |
| 「ロンドンのフィンテック企業は話せません」 | `ProspectorCompany` |
| 「ICPマッチング新会社を立ち上げる」 | `ProspectorCompany` |
| 「90日で従事していないアカウントを表示」 | `Organization` |
| あいまい — 両方に適用できます | 「ネット・ニューの企業をお探しですか、または既にワークスペースにアカウントをフィルタリングする」と尋ねます。 |

## 反復的精製

- ユーザーの初期基準からスタート
- 結果が大きい(50+)の場合、最初にカウントを返します。 「500件見つかりました。 サイズや技術スタックで絞りたいですか?」
- フォローアップの洗練をフィルター調整として受け入れる — 新鮮な検索ではなく
- 結果が5よりも少ない場合は、リラックスした基準を提案する

## 注意点

- **オブジェクトタイプを閉じる** — 決して、ProspectorCompanyと組織が同じリストで結果的に結果をミックスしません。
- **「私のセグメント」に対処しない** — 組織レコードをクエリするとき、デフォルトでユーザーのセグメントにスコープします。
- **オーバーフィルタリング** — 5 件未満の場合、1 件をリラックスさせるようにしてください。

---

<details>
<summary>原文を開く</summary>

````text
# Common Room Prospector — Usage Guide

## The Two Object Types (Critical)

Never conflate these — they have different fields and filter sets.

| | `ProspectorCompany` (Net-New) | `Organization` (Already in CR) |
|---|---|---|
| **Source** | Common Room's external data graph | CR workspace (full profile + signal history) |
| **Available fields** | Company name, domain, size, industry, capital raised, revenue, location | Everything — signals, scores, CRM data, RoomieAI, community activity |
| **Available filters** | Firmographic and technographic only | All firmographic plus signal-based, score-based, segment-based, and CRM filters |
| **Use for** | Territory planning, top-of-funnel list building | Prioritizing warm accounts, expansion candidates, intent signals |

## Deciding Which Object Type to Use

| User says... | Likely object type |
|-------------|-------------------|
| "Which of my accounts are showing buying signals?" | `Organization` |
| "Find fintech companies in London I haven't talked to" | `ProspectorCompany` |
| "Find new companies matching our ICP" | `ProspectorCompany` |
| "Show accounts that haven't engaged in 90 days" | `Organization` |
| Ambiguous — could apply to both | Ask: "Are you looking for net-new companies, or filtering accounts already in your workspace?" |

## Iterative Refinement

- Start with the user's initial criteria
- For large results (50+), return count first: "I found 500 results. Want to narrow by size or tech stack?"
- Accept follow-up refinements as filter adjustments — not a fresh search
- Suggest relaxing criteria if results are fewer than 5

## Common Pitfalls

- **Conflating object types** — Never mix ProspectorCompany and Organization results in the same list.
- **Not scoping to "My Segments"** — When querying Organization records, scope to the user's segments by default.
- **Over-filtering** — If under 5 results, suggest relaxing one criterion.
````

</details>
