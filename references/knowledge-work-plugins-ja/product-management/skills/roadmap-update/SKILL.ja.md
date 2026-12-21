# ロードマップを更新する

[総合目次](../../../README.md) ｜ [プロダクト管理](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/skills/roadmap-update/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`product-management/skills/roadmap-update/SKILL.md`

## 定義情報

- 登録名　`roadmap-update`
- 用途　製品ロードマップの更新、作成、または再優先します。新しい取り組みを追加し、部屋を作るためにどのような動きを決定するときに使用して、新しい情報が入って来る後の優先順位をシフトし、依存のスリップによるタイムラインの移動、またはスクラッチからNow/Next/Laterビューを構築します。
- 引数の例　"<update description>"


# ロードマップの更新

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

製品ロードマップの更新、作成、または再優先化。

## 使い方

``````text
/roadmap-update $ の費用
``````

## 作業の流れ

### 1. 現在の状態を理解する

**～プロジェクトトラッカー** が接続されている場合:
- ステータス、割り当て、日付で現在のロードマップアイテムをプル
- 過剰な、リスク、または最近完了している項目を識別する
- 明確な所有者または日付なしで項目を表面して下さい

プロジェクト管理ツールが接続されていない場合:
- 現在のロードマップやペースト/アップロードを記述するユーザに尋ねる
- 任意の形式を受け入れる:リスト、テーブル、スプレッドシート、スクリーンショット、またはプロスの説明

### 2. 操作を決定

ユーザーが何をしたいか尋ねます:

**アイテムを追加** : 道路マップに新機能、イニシアチブ、または作業項目を追加しました
- 収集:名前、説明、優先順位、推定努力、ターゲットタイムフレーム、所有者、依存関係
- 現状の優先度と容量に基づいて適合する場所を提案

**更新状況** : 既存項目のステータス変更
- 選択:開始されなかった、進行中、危険で、妨げられる、完了しました、切口
- 「リスク」や「ブロック」の場合:ブロッカーとミディネーションプランをお願い

**おすすめ商品** : 注文または優先項目の変更
- 変更された内容(新しい情報、戦略シフト、リソース変更、顧客フィードバック)を尋ねる
- 役立つ場合は優先フレームワークを適用します。 **優先フレームワーク** RICE、MoSCoW、ICE、バリューvs-effort の以下の手順
- 前後の比較表示

**タイムラインの移動** : シフト日
- スコープ変更、依存性スリップ、リソース制約などについて尋ねる
- 依存する項目に対するダウンストリームの影響を特定
- 過去のハード期限を移動するフラグアイテム

**新しいロードマップを作成する** : ゼロからロードマップをビルドする
- 時間枠について(年中)
- フォーマットの好みを尋ねて下さい( Now/Next/Later , 四半期列, OKR 整列) — 参照 **ロードマップフレームワーク** 以下は、
- 取り組みの一覧を収集する

### 3. ロードマップのまとめを生成

ロードマップビューを以下で生成します。

#### ステータス概要
クイックサマリー: X アイテムの進捗状況、Y はこの期間、Z をリスクで完了しました。

#### ロードマップのアイテム
各項目について、ショー:
- 名前と1行の説明
- ステータスインジケータ(追跡/リスク/ブロック/完了/開始しない)
- ターゲットタイムフレームまたは日付
- 担当者
- 主依存関係

グループ項目:
- 時間枠(Now / Next / later)または四半期、フォーマットに応じて
- または、ユーザーが好む場合はテーマ/ゴール

#### リスクと依存関係
- ブロックされているものやリスクのあるもの、詳細
- チーム間の依存関係とステータス
- 硬い期限に近づいている項目

#### アップデートの変更
既存のロードマップへのアップデートの場合、変更されたものをまとめます。
- アイテムの追加、削除、または再優先化
- タイムラインシフト
- ステータス変更

### 4. フォローアップ

ロードマップを生成した後:
- 特定のオーディエンス(エグゼクティブサマリー、エンジニアリングディテール、顧客面)のフォーマットを提供
- ロードマップ変更に関する通信の草案を提供
- プロジェクト管理ツールが接続されている場合は、チケットステータスの更新

## ロードマップフレームワーク

### 次回/次へ/後
最もシンプルで、最も効果的なロードマップフォーマット:

- **とりあえず**(現在のスプリント/月): 作業をコミット。範囲とタイムラインの自信が高い。これらは、チームが積極的に構築しているものです。
- **とりあえず**(次1-3ヶ月): 計画された作業。 正確には自信が低い。 スコープと優先順位付けがまだ開始されていない。
- **後続**(3-6ヶ月以上): 方向性。これらは、私たちが追求する戦略的賭けと機会ですが、スコープとタイミングは柔軟です。

使用するとき:ほとんどのチーム、ほとんどの場合。特に、日付で偽の精度を避けるため、外部またはリーダーシップにコミュニケーションをとるのは良いです。

### 四半期テーマ
四半期ごとの2〜3テーマの周りのロードマップを整理します。

- 各テーマは、投資戦略領域(例えば、「エンタープライズの信頼性」、「活動の改善」、「プラットフォーム拡張性」)を表しています。
- 各テーマで、予定されている特定の取り組みを一覧表示します。
- テーマは、会社やチームOKRsにマップする必要があります
- 建物のWHYを分かりやすく説明するフォーマットです。

利用時:戦略的アライメント表示が必要な場合。会議や役員のコミュニケーションを計画するのに適しています。

### OKR-Aligned Roadmap(ロードマップ)
直接、目的と主要結果にロードマップ項目をマップ:

- チームOKRからスタート
- 各キーの結果で、そのメトリックを動かす取り組みを一覧表示します。
- 主結果に対する各取り組みの予想される影響を含まて下さい
- ビルドと測定のやりとりをクリアな説明性が生まれます。

いつ使うか:OKRで実行する組織。すべての取り組みを確実にするためには、測定可能な結果に結び付けられた明確な「なぜ」を持っているのが良い。

### タイムライン/ガントビュー
タイムライン上のアイテムを持つカレンダーベースのビュー:

- 開始日、終了日、および期間を表示
- 並列性とシーケンシングを視覚化
- リソースの競合を特定するのに良い
- アイテム間の依存関係を表示

利用する場合:エンジニアリングによる実行計画。スケジューリングの競合を特定する。外部からのコミュニケーションがうまくいかない場合(誤った精度の期待を生成)。

## 優先フレームワーク

### ライススコア
それぞれの取り組みを4次元で得、その後のRICE =(Reach x Impact x Confidence)/Effortを計算する

- **リーチ** : 特定の期間に、何人のユーザー/顧客がこの影響を受けるか?具体的な数字(例:「1四半期あたりの500人のユーザー」)を使用してください。
- **ソリューション** : 一人の針が到達したのはどのくらいですか? スケールでスコア: 3 = 巨大、2 = 高、1 = 中、0.5 = 低、0.25 = 最小。
- **自信の秘境** : 到達と衝撃の推定に自信があるか? 100% = 高信頼(データが返された)、80% = 中(いくつかの証拠)、50% = 低(ギャップ感)。
- **活動内容** : 作業の頻度は、どれくらいですか?エンジニアリング、設計、その他の機能を含みます。

いつ使うか:定量的、防御可能な優先順位付けが必要であるとき。大きな取り組みのバックログを比較するのが良い。影響が推定にくくない場合、戦略的な賭けにはあまり良い。

### MoSCoW
アイテムをしなければならない、持っているべき、持っていて、持っていない、持っていません:

- **必要とされている** : ロードマップは、これらなしで失敗です。非交渉可能な約束。
- **必要とすべき** : 重要で予想されるが、配送はそのまま有効です。
- **ありがたい** : 望ましいが、明確に優先順位を下げる。容量が許せばだけ含めて下さい。
- **いざない** : 対象範囲外で明示的に表示します。明確にリストすることが重要です。

利用する場合:リリースまたは四半期をスコープ付けます。 どのような適合について利害関係者と交渉します。優先順位付けの会話を強制的に良好です。

### 氷点スコア
RICEよりもシンプル。各項目を3次元で1〜10点にスコアします。

- **ソリューション** : 対象となるメトリックを移動する時間はどのくらいですか?
- **自信の秘境** : インパクトの推定に自信があるのは?
- **イース** : 実装が容易ですか?(労力の逆に=より簡単)

ICEスコア = インパクト x 自信 x 消去

使用する際:機能のバックログの迅速な優先順位付け。初期段階の製品や、RICEのデータが不足している場合には便利です。

### 価値対努力のマトリックス
2x2 行列のプロットイニシアチブ:

- **価値の高い、低い努力**(短期間で効果を得られる施策ズ): まずは、これを行います。
- **価値の高い、努力**(ビッグベット):これらを慎重に計画してください。投資の価値は、適切なスキャッピングが必要です。
- **低い価値、低い努力**(Fill-ins): 予備容量があるときこれらをして下さい。
- **価値の低い、高い努力**(マネーピット):これらは行わない。バックログから削除する。

利用する場合:チーム計画セッションにおける視覚優先順位付け。トレードオフの共有理解の構築に適しています。

## 依存性マッピング

### 依存関係を識別する
これらのカテゴリの依存関係を探します。

- **技術的な依存関係** : 機能Bは、機能Aからインフラ作業を要求します
- **チーム依存関係** : 機能には、別のチーム(設計、プラットフォーム、データ)から作業が必要です。
- **外部の依存関係** : ベンダー、パートナー、またはサードパーティの統合を待ちます
- **知識の依存関係** : 調査結果や調査結果が始まり始める前に必要
- **順次依存関係** : 機能B開始前に、特集Aを出荷する必要があります(共有コード、ユーザーフロー)

### 依存関係の管理
- ロードマップで明示的にすべての依存関係をリスト
- オーナーを各依存関係に割り当てる(解決の責任は誰ですか)
- 日付で「need」を設定: 依存項目がこの解決を必要とするとき
- 依存関係の周りのバッファをビルド — どのロードマップでも最も高いリスク項目です
- チーム境界を早期に横断するフラグ依存関係 — これらは、調整が必要
- 連帯計画:依存性スリップが何か?

### 依存関係の低減
- 依存症を避けるシンプルなバージョンを作成できますか?
- インターフェイス契約やモックを使って並列化できますか?
- 依存関係を先に動かすために、異なる順序を並べることができますか?
- チームにワークを吸収して、クロスチームのコーディネートを解除できますか?

## 能力計画

### 推定容量
- エンジニア数と期間の開始
- サブトラクトは、会議、オンコールの回転、インタビュー、休日、PTO
- 一般的な親指: エンジニアは計画された機能の仕事に60-70%時間を費やす
- チームメンバーのためのチームランプの時間内の要因

### 収容能力
ほとんどの製品チームのための健康配分:

- **70%の計画的な特徴** : 戦略的目標を先立たせるロードマップ項目
- **20% 技術的な健康** : テック・デベロッシ、信頼性、性能、開発者体験
- **予定なしの10%** : 緊急事態、急速勝、その他のチームからの要請に備えて

チームコンテキストに基づいて比率を調整します。
- 新製品:より多くの機能仕事、より少ない技術の債務
- 成熟した製品:より多くの技術債務と信頼性投資
- ポストインシデント:より多くの信頼性、より少ない特徴
- 急速な成長:よりスケーラビリティおよび性能

### 能力対能力
- ロードマップのコミットメントが容量を超えた場合、何かを与える必要があります
- 人参を優先して能力の問題は解決しません。 - スコープの切断によって解決して下さい
- ロードマップに追加する際には、必ず「何が起きているのか」と尋ねてください。
- 少ないものにコミットし、過剰な約束や失望よりも確実に配信する

## ロードマップの変更の通信

### ロードマップが変更されるとき
ロードマップの変更のための一般的なトリガー:
- リーダーシップからの新しい戦略的優先
- 顧客からのフィードバックや優先度の変化を調査
- 見積りを変える技術発見
- 別のチームからの依存のスリップ
- 資源変化(チームの成長や縮小、キーパーソンの葉)
- 応答を必要とする競争的な動き

### 変更を伝達する方法
1. **変化を認める** : 変化と理由について直接お問い合わせください
2. **理由を記述する** : 新着情報がこの決定を下したのは?
3. **トレードオフを表示する** : 部屋を作るために何の特権化? それとも、スリップしているのか?
4. **新規プランを表示** : 変更に伴いロードマップを更新
5. **アクノレッジの影響** : 誰が影響を受けているのか? 特権化したアイテムを期待していたステークホルダーは、直接聞いておく必要があります。

### ロードマップの鞭打ちを回避
- 更新情報ごとにロードマップを変更しないでください。変更のしきい値があります。
- 何かが本当に緊急である場合を除き、自然科学者(月例、四半期)でバッチロードマップの更新。
- 「ロードマップ変更」(戦略的再優先化)と「スコープ調整」(通常の実行拒否)の区別。
- ロードマップの変更頻度を追跡します。頻繁な変更は、不明確な戦略に信号を伝達するかもしれませんが、良い応答性ではありません。

## 出力形式

クリアでスキャン可能なフォーマットを使用します。テーブルはロードマップ項目によく動作します。テキストステータスラベルを使用してください。 **ドネ** , **オントラック** , **リスクについて** , **ブロック** , **はじめに** .

## ヒント

- ロードマップは、プロジェクト計画ではなくコミュニケーションツールです。タスクではなく、テーマと結果が正しい高度に保つ。
- 再優先するときは、常に変更を要求します。優先シフトは、新しい情報によって駆動されるべきではありません。
- 初期の旗容量の問題。ロードマップがチームよりも多くの作業を持っている場合は、そう言う。
- 依存関係はロードマップのリスクが最も大きい。それらを明示的に表します。
- ユーザーが何かを追加するように要求した場合、常に何かが消えるか、または移動するかを尋ねます。ロードマップは容量に対してゼロサムです。

---

<details>
<summary>原文を開く</summary>

````text
---
name: roadmap-update
description: Update, create, or reprioritize your product roadmap. Use when adding a new initiative and deciding what moves to make room, shifting priorities after new information comes in, moving timelines due to a dependency slip, or building a Now/Next/Later view from scratch.
argument-hint: "<update description>"
---

# Roadmap Update

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Update, create, or reprioritize a product roadmap.

## Usage

```
/roadmap-update $ARGUMENTS
```

## Workflow

### 1. Understand Current State

If **~~project tracker** is connected:
- Pull current roadmap items with their statuses, assignees, and dates
- Identify items that are overdue, at risk, or recently completed
- Surface any items without clear owners or dates

If no project management tool is connected:
- Ask the user to describe their current roadmap or paste/upload it
- Accept any format: list, table, spreadsheet, screenshot, or prose description

### 2. Determine the Operation

Ask what the user wants to do:

**Add item**: New feature, initiative, or work item to the roadmap
- Gather: name, description, priority, estimated effort, target timeframe, owner, dependencies
- Suggest where it fits based on current priorities and capacity

**Update status**: Change status of existing items
- Options: not started, in progress, at risk, blocked, completed, cut
- For "at risk" or "blocked": ask for the blocker and mitigation plan

**Reprioritize**: Change the order or priority of items
- Ask what changed (new information, strategy shift, resource change, customer feedback)
- Apply a prioritization framework if helpful — see **Prioritization Frameworks** below for RICE, MoSCoW, ICE, and value-vs-effort
- Show before/after comparison

**Move timeline**: Shift dates for items
- Ask why (scope change, dependency slip, resource constraint)
- Identify downstream impacts on dependent items
- Flag items that move past hard deadlines

**Create new roadmap**: Build a roadmap from scratch
- Ask about timeframe (quarter, half, year)
- Ask about format preference (Now/Next/Later, quarterly columns, OKR-aligned) — see **Roadmap Frameworks** below
- Gather the list of initiatives to include

### 3. Generate Roadmap Summary

Produce a roadmap view with:

#### Status Overview
Quick summary: X items in progress, Y completed this period, Z at risk.

#### Roadmap Items
For each item, show:
- Name and one-line description
- Status indicator (on track / at risk / blocked / completed / not started)
- Target timeframe or date
- Owner
- Key dependencies

Group items by:
- Timeframe (Now / Next / Later) or quarter, depending on format
- Or by theme/goal if the user prefers

#### Risks and Dependencies
- Items that are blocked or at risk, with details
- Cross-team dependencies and their status
- Items approaching hard deadlines

#### Changes This Update
If this is an update to an existing roadmap, summarize what changed:
- Items added, removed, or reprioritized
- Timeline shifts
- Status changes

### 4. Follow Up

After generating the roadmap:
- Offer to format for a specific audience (executive summary, engineering detail, customer-facing)
- Offer to draft communication about roadmap changes
- If project management tool is connected, offer to update ticket statuses

## Roadmap Frameworks

### Now / Next / Later
The simplest and often most effective roadmap format:

- **Now** (current sprint/month): Committed work. High confidence in scope and timeline. These are the things the team is actively building.
- **Next** (next 1-3 months): Planned work. Good confidence in what, less confidence in exactly when. Scoped and prioritized but not yet started.
- **Later** (3-6+ months): Directional. These are strategic bets and opportunities we intend to pursue, but scope and timing are flexible.

When to use: Most teams, most of the time. Especially good for communicating externally or to leadership because it avoids false precision on dates.

### Quarterly Themes
Organize the roadmap around 2-3 themes per quarter:

- Each theme represents a strategic area of investment (e.g., "Enterprise readiness", "Activation improvements", "Platform extensibility")
- Under each theme, list the specific initiatives planned
- Themes should map to company or team OKRs
- This format makes it easy to explain WHY you are building what you are building

When to use: When you need to show strategic alignment. Good for planning meetings and executive communication.

### OKR-Aligned Roadmap
Map roadmap items directly to Objectives and Key Results:

- Start with the team's OKRs for the period
- Under each Key Result, list the initiatives that will move that metric
- Include the expected impact of each initiative on the Key Result
- This creates clear accountability between what you build and what you measure

When to use: Organizations that run on OKRs. Good for ensuring every initiative has a clear "why" tied to measurable outcomes.

### Timeline / Gantt View
Calendar-based view with items on a timeline:

- Shows start dates, end dates, and durations
- Visualizes parallelism and sequencing
- Good for identifying resource conflicts
- Shows dependencies between items

When to use: Execution planning with engineering. Identifying scheduling conflicts. NOT good for communicating externally (creates false precision expectations).

## Prioritization Frameworks

### RICE Score
Score each initiative on four dimensions, then calculate RICE = (Reach x Impact x Confidence) / Effort

- **Reach**: How many users/customers will this affect in a given time period? Use concrete numbers (e.g., "500 users per quarter").
- **Impact**: How much will this move the needle for each person reached? Score on a scale: 3 = massive, 2 = high, 1 = medium, 0.5 = low, 0.25 = minimal.
- **Confidence**: How confident are we in the reach and impact estimates? 100% = high confidence (backed by data), 80% = medium (some evidence), 50% = low (gut feel).
- **Effort**: How many person-months of work? Include engineering, design, and any other functions.

When to use: When you need a quantitative, defensible prioritization. Good for comparing a large backlog of initiatives. Less good for strategic bets where impact is hard to estimate.

### MoSCoW
Categorize items into Must have, Should have, Could have, Won't have:

- **Must have**: The roadmap is a failure without these. Non-negotiable commitments.
- **Should have**: Important and expected, but delivery is viable without them.
- **Could have**: Desirable but clearly lower priority. Include only if capacity allows.
- **Won't have**: Explicitly out of scope for this period. Important to list for clarity.

When to use: Scoping a release or quarter. Negotiating with stakeholders about what fits. Good for forcing prioritization conversations.

### ICE Score
Simpler than RICE. Score each item 1-10 on three dimensions:

- **Impact**: How much will this move the target metric?
- **Confidence**: How confident are we in the impact estimate?
- **Ease**: How easy is this to implement? (Inverse of effort — higher = easier)

ICE Score = Impact x Confidence x Ease

When to use: Quick prioritization of a feature backlog. Good for early-stage products or when you do not have enough data for RICE.

### Value vs Effort Matrix
Plot initiatives on a 2x2 matrix:

- **High value, Low effort** (Quick wins): Do these first.
- **High value, High effort** (Big bets): Plan these carefully. Worth the investment but need proper scoping.
- **Low value, Low effort** (Fill-ins): Do these when you have spare capacity.
- **Low value, High effort** (Money pits): Do not do these. Remove from the backlog.

When to use: Visual prioritization in team planning sessions. Good for building shared understanding of tradeoffs.

## Dependency Mapping

### Identifying Dependencies
Look for dependencies across these categories:

- **Technical dependencies**: Feature B requires infrastructure work from Feature A
- **Team dependencies**: Feature requires work from another team (design, platform, data)
- **External dependencies**: Waiting on a vendor, partner, or third-party integration
- **Knowledge dependencies**: Need research or investigation results before starting
- **Sequential dependencies**: Must ship Feature A before starting Feature B (shared code, user flow)

### Managing Dependencies
- List all dependencies explicitly in the roadmap
- Assign an owner to each dependency (who is responsible for resolving it)
- Set a "need by" date: when does the depending item need this resolved
- Build buffer around dependencies — they are the highest-risk items on any roadmap
- Flag dependencies that cross team boundaries early — these require coordination
- Have a contingency plan: what do you do if the dependency slips?

### Reducing Dependencies
- Can you build a simpler version that avoids the dependency?
- Can you parallelize by using an interface contract or mock?
- Can you sequence differently to move the dependency earlier?
- Can you absorb the work into your team to remove the cross-team coordination?

## Capacity Planning

### Estimating Capacity
- Start with the number of engineers and the time period
- Subtract known overhead: meetings, on-call rotations, interviews, holidays, PTO
- A common rule of thumb: engineers spend 60-70% of time on planned feature work
- Factor in team ramp time for new members

### Allocating Capacity
A healthy allocation for most product teams:

- **70% planned features**: Roadmap items that advance strategic goals
- **20% technical health**: Tech debt, reliability, performance, developer experience
- **10% unplanned**: Buffer for urgent issues, quick wins, and requests from other teams

Adjust ratios based on team context:
- New product: more feature work, less tech debt
- Mature product: more tech debt and reliability investment
- Post-incident: more reliability, less features
- Rapid growth: more scalability and performance

### Capacity vs Ambition
- If roadmap commitments exceed capacity, something must give
- Do not solve capacity problems by pretending people can do more — solve by cutting scope
- When adding to the roadmap, always ask: "What comes off?"
- Better to commit to fewer things and deliver reliably than to overcommit and disappoint

## Communicating Roadmap Changes

### When the Roadmap Changes
Common triggers for roadmap changes:
- New strategic priority from leadership
- Customer feedback or research that changes priorities
- Technical discovery that changes estimates
- Dependency slip from another team
- Resource change (team grows or shrinks, key person leaves)
- Competitive move that requires response

### How to Communicate Changes
1. **Acknowledge the change**: Be direct about what is changing and why
2. **Explain the reason**: What new information drove this decision?
3. **Show the tradeoff**: What was deprioritized to make room? Or what is slipping?
4. **Show the new plan**: Updated roadmap with the changes reflected
5. **Acknowledge impact**: Who is affected and how? Stakeholders who were expecting deprioritized items need to hear it directly.

### Avoiding Roadmap Whiplash
- Do not change the roadmap for every piece of new information. Have a threshold for change.
- Batch roadmap updates at natural cadences (monthly, quarterly) unless something is truly urgent.
- Distinguish between "roadmap change" (strategic reprioritization) and "scope adjustment" (normal execution refinement).
- Track how often the roadmap changes. Frequent changes may signal unclear strategy, not good responsiveness.

## Output Format

Use a clear, scannable format. Tables work well for roadmap items. Use text status labels: **Done**, **On Track**, **At Risk**, **Blocked**, **Not Started**.

## Tips

- A roadmap is a communication tool, not a project plan. Keep it at the right altitude — themes and outcomes, not tasks.
- When reprioritizing, always ask what changed. Priority shifts should be driven by new information, not whim.
- Flag capacity issues early. If the roadmap has more work than the team can handle, say so.
- Dependencies are the biggest risk to roadmaps. Surface them explicitly.
- If the user asks to add something, always ask what comes off or moves. Roadmaps are zero-sum against capacity.
````

</details>
