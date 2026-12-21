# 仕様書を書く

[総合目次](../../../README.md) ｜ [プロダクト管理](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/skills/write-spec/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`product-management/skills/write-spec/SKILL.md`

## 定義情報

- 登録名　`write-spec`
- 用途　問題文や機能のアイデアから、機能スペックやPRDを記述します。漠然としたアイデアやユーザー要求を構造化された文書に変えるときに使用し、成功指標と受諾基準を定義したり、フェーズド仕様に大きな依頼を破ったり、ゴールと非目標で機能を調整したりします。
- 引数の例　"<feature or problem statement>"


# スペックを書く

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

機能仕様書や製品要件文書(PRD)を記述します。

## 使い方

``````text
/write-spec $ の費用
``````

## 作業の流れ

### 1. 機能を理解する

ユーザーが仕様したいものを尋ねます。 いずれかの受け入れ:
- 機能名(「SSOサポート」)
- 問題文(「集中化したauthを求めるエンタープライズ顧客」)
- ユーザ(「CSVとしてデータをエクスポートしたい」というユーザ)
- 漠然としたアイデア(「転倒の行方について何か」)

### 2. ギャザーコンテキスト

以下にユーザーを尋ねます。会話で、すべての質問を一度にダンプしません。最も重要なものを試して、次の点にギャップを埋めてください。

- **ユーザーの問題** : 問題は解決するのか?誰が経験しているか?
- **ターゲットユーザー** : どのユーザセグメントがこの機能を果たしているか?
- **成功メトリック**:この作業をどうやって知りますか?
- **制約** : 技術的な制約、タイムライン、規制要件、依存関係
- **先行アート** : 以前は、この試みが進んでいますか?既存のソリューションはありますか?

### 3. 接続されたツールからコンテキストをプルする

**～プロジェクトトラッカー** が接続されている場合:
- 関連するチケット、Epics、または機能を検索
- 既存の要件または受諾基準を引き出します
- 他の作業項目の依存関係を特定する

**～ナレッジベース～** が接続されている場合:
- 関連する研究文書、事前の仕様、または設計文書を検索
- 関連するユーザー調査結果の引き
- 関連する会議ノートや決定レコードを検索

**~~design** が接続されている場合:
- 関連するモックアップ、ワイヤーフレーム、またはデザイン調査を引っ張る
- 機能に関連する設計システムコンポーネントを検索

これらのツールが接続されていない場合は、ユーザーが提供するものから完全に機能します。 ユーザーがツールを接続するように依頼しないでください。利用可能な情報と同じように進みます。

### 4. PRDを生成

これらのセクションで構造化されたPRDを生成します。各セクションに含まれているものについて詳細なガイダンスについては、下記**PRDの構造**を参照してください。

- **問題の声明** : 影響を受けたユーザー問題、解決しない影響(2-3文)
- **ゴール** : 3-5 特定の、ユーザーまたはビジネスメトリックに結びつく測定結果
- **ノンゴール** : 3-5 のものは、それぞれに短い合理的でスコープから明示的にアウトします
- **ユーザーストーリー** : 標準形式(「ユーザタイプ」として)、ペルソナグループで「[容量]を[利益]にする」としたい
- **条件:** : マスター・ヘブ(P0)、ニース・トゥ・ハヴェ(P1)、将来の検討(P2)として分類され、それぞれ受入基準
- **成功メトリック** : リードインジケータ(素早く変更)とラギングインジケータ(時間をかけて変更)、特定のターゲット
- **質問を開く** : 誰が答える必要があるとタグ付けされていない質問(設計、法律、データ)
- **タイムラインの検討** : 期限、依存関係、およびファッショニング

### 5. レビューとイテレータ

PRDを生成した後:
- セクションが調整を必要とする場合、ユーザーに尋ねる
- 特定のセクションで展開するオファー
- フォローアップアーティファクト(設計概要、エンジニアリングチケットの故障、ステークホルダーピッチ)の作成

## PRDの構造

### 問題の声明
- 2-3文でユーザー問題の記述
- 問題と頻度を経験する人
- 解決しない費用(ユーザー痛み、ビジネスへの影響、競争リスク)
- 証拠でこれを接地: ユーザー調査、サポートデータ、メトリック、または顧客のフィードバック

### ゴール
- 3-5 特定の、測定可能な結果はこの特徴を達成するべきです
- それぞれの目標は「この成功を知るにはどうすればよいですか?」と答えるべきです。
- ユーザーの目標(ユーザーが得たもの)とビジネスの目標(会社が何を手に入れるのか)を区別する
- 目標は、出力ではなく、(「wizardをオンボーディング」ではなく、「50%で最初の値に時間を削減」)結果になるべきである

### ノンゴール
- 3-5 は、この機能が明示的に行わないこと
- このバージョンのスコープから出ているアドジャセント機能
- それぞれの非目標では、スコープから抜ける理由(十分な影響がない場合、複雑すぎ、別の取り組み、早期)を簡潔に説明します。
- 導入時のスコープクリープを防ぎ、利害関係者との期待をセット

### ユーザーストーリー
標準的なフォーマットでユーザーストーリーを書く:「[ユーザタイプ]として、 [キャパビリティ] を [利点] にしたい」

ガイドライン:
- ユーザタイプは、意味のある(「エンタープライズ管理者」のみ「ユーザー」)であることが十分である必要があります。
- 能力は、自分が達成したいものを記述すべきです。
- 利点は「なぜ」を説明するべきだ。これはどのような価値が提供されているか
- エッジケースを含ま:エラー状態、空の状態、境界条件
- 機能が複数のペルソナを機能すれば別のユーザー タイプを含んで下さい
- 優先順位で注文する — 最も重要なストーリーは、最初に

事例:
- 「チーム管理者として、私は自分のチームメンバーが自分の企業資格情報でログインできるように、組織のSSOを設定したい」
- 「チームメンバーとして、別のパスワードを覚える必要がないので、会社のSSOログインに自動的にリダイレクトしたい」
- 「チーム管理者として、どのメンバーが SSO 経由でログインしているか確認して、ロールアウトが動作しているかを確認したい」

### 条件:

**必携の(P0)** : 機能がなければ出荷できません。これらは、機能の最小生存版を表します。 「これをカットしたら、機能はコアの問題を解決しますか?」と尋ねてください。 いいえ、P0です。

**すてきな-へ-ヘブ (P1)** : 経験が大幅に向上しますが、コアユースケースはそれらなしで動作します。これらは、起動後に高速フォローアップになります。

**今後の検討(P2)** : v1 のスコープから明示的には、後続サポートする方法で設計したい。これらの文書化は、後で困難に陥らせるような、誤った建築的決定を防止する。

各条件のため:
- 期待する行動の明確で非曖昧な記述を書く
- 受入条件を同梱(下記参照)
- 技術的な考慮事項や制約に注意
- 他のチームやシステムに依存関係をフラグする

### 質問を開く
- 導入前後の回答が必要な質問
- 回答すべき人それぞれをタグ付け(設計、法律的、データ、ステークホルダー)
- ブロック解除の質問(開始前の回答)と非ブロック(実行中に解決できます)の間の区別

### タイムラインの検討
- 期限切れ(契約上の約束、イベント、コンプライアンスの日付)
- 他のチームの仕事やリリースの依存関係
- 機能が1つのリリースのために大きすぎる場合は、提案されたファッス

## ユーザーストーリーの書き方

グッドユーザーストーリー:
- **独立系** : 自社で開発・配信可能
- **交渉可能** : 詳細は議論できるので、ストーリーは契約ではありません
- **価値ある** : ユーザに値を渡します(チームだけではありません)
- **見積もり可能** : チームが大幅な取り組みを推定できる
- **小さい** : プリント/通程で完了できます
- **試験可能な** : 作品の検証方法は明確に

### ユーザーストーリーの共通間違い
- Too vague: "ユーザーとして、私は製品がより速くなるようにしたい" - 具体的に高速にすべきこと?
- ソリューション記述: "ユーザーとして、ドロップダウンメニューをしたい" — UIウィジェットではなく、必要性を記述
- メリット:「ユーザーとして、ボタンをクリックしたい」という理由は?何を達成するのか?
- 大きいトーオ:「ユーザーとして、チームを管理したい」 — 特定の機能にこれを分割する
- 内部焦点:「エンジニアリングチームとして、データベースを再構築したい」というタスクは、ユーザーストーリーではなく

## 要件 分類

### MoSCoWフレームワーク
- **必要とされている** : これらがなければ、機能は実行できません。非交渉可能です。
- **必要とすべき** : 起動に重要なのではなく、重要ではありません。優先度が速いので、
- **ありがたい** : 時間の許せば望ましい。切口がなければ配達を遅らせません。
- **ない (今)** : スコープ外に明示的に。将来のバージョンで再訪する場合があります。

### 認定のためのヒント
- P0s について無事にしましょう。必携リストを締める、船の発送と学習が速くなります。
- P0 がすべてなら、P0 は何もありません。 必ずチャレンジしてください。「これなしでは、本当に出荷しませんか」
- P1sは、希望リストではなく、すぐにビルドする自信があるものでなければなりません。
- P2sは建築保険です。今では構築されていないけれども、設計決定を導きます。

## 成功メトリック定義

### リードインジケータ
起動直後に変化するメトリック(日〜週):
- **採用率** : 機能を試してみる対象となるユーザーの割合
- **活動率** : コアアクションを完了したユーザーの割合
- **タスク完了率** : 目標達成を成功させるユーザーの割合
- **完了までの時間** : コアワークフローの所要時間
- **エラー率**: エラーやデッドエンドの発生頻度
- **特徴の使用法の頻度** : ユーザーが機能を使用するのにどれくらいの頻度で戻ってくるか

### 遅延インジケーター
開発に時間がかかるメトリック(週から月):
- **保持衝撃** : この機能はユーザーの保持を改善しますか?
- **収益の影響** : このドライブは、アップグレード、拡張、または新規の収益を増加しますか?
- **NPS/満足度変化** : ユーザーが製品についてどのように感じているか改善します。
- **サポートチケットの減少** : サポート負荷を軽減しますか?
- **競争の勝率** : より多くの取引を獲得するのに役立つか?

### 設定対象
- 対象は特定すべきである:「30日以内に50%の採用」ではない「高い採用」
- 比較可能な機能、業界ベンチマーク、または明示的な仮説に基づくベースターゲット
- 「成功」のしきい値と「ストレッチ」ターゲットを設定する
- 測定方法を定義する:どのようなツール、クエリ、時間ウィンドウ
- 査定の日に指定します: 1週、1か月、1四半期のポスト昼食

## 受入資格基準

受諾基準をGiven/When/Then形式またはチェックリストとして記述します。

**Given/When/Then**:
- [事前条件またはコンテキスト] を付与
- [ユーザが取り込むアクション]
- それから [期待された結果]

事例:
- 管理者が組織のSSOを設定していると
- チームメンバーがログインページにアクセスする場合
- 組織のSSOプロバイダに自動的にリダイレクトされます

**チェックリスト形式**:
- [ ] アドミンは、組織設定でSSOプロバイダURLを入力することができます
- [ ] チームメンバーはログインページで「SSO」ボタンでログイン
- [ ] SSO ログインは、存在していない場合は新しいアカウントを作成します。
- [ ] SSO ログインは、メールがマッチする際の既存のアカウントへのリンクをリンクします。
- [ ] SSO が失敗したと、エラーメッセージが明確に表示

### 受容性基準のヒント
- 幸せなパス、エラーケース、およびエッジケースをカバー
- 想定される動作について具体的に、実装ではなく
- 何が起こるべきかを含んで下さい(負のテストの場合)
- 各基準は独立してテスト可能であるべきです
- あいまいな言葉を避けてください。 「高速」「ユーザーフレンドリー」「直感的」 — 具体的にどういう意味かを定義します。

## スコープ管理

### スコープクリープを認識
スコープのクリープは、次の場合に発生します:
- 仕様が承認された後に条件は追加され続けます
- 「小」の添加が大幅に大きいプロジェクトに蓄積
- チームには、ユーザーが「その中にいる」と尋ねる機能はありません。
- 起動日は明示的な再スコープなしで移動し続ける
- ステークホルダーは、何も削除することなく要件を追加します

### スコープクリープの防止
- あらゆるスペックで明示的な非ゴールを書く
- スコープの追加にはスコープ除去やタイムライン延長が付属している必要があります。
- 仕様の「v2」から「v1」を明確に分離
- オリジナルの問題文に対する仕様を見直し、すべてはそれを提供しますか?
- タイムボックス調査:「2日でXを把握できない場合は、カット」
- スコープにない良いアイデアを「駐車場」にする

## 出力形式

明確なヘッダーでマークダウンを使用してください。 ドキュメントをスキャン可能にしてください。忙しい利害関係者は、ヘッダーと太字のテキストだけを読んで、拳を得ることができるはずです。

## ヒント

- スコープについて意見を述べています。 広大な漠然としたバグよりも、タイトでよく定義された仕様を持っている方が良いでしょう。
- ユーザーのアイデアが1つの仕様に大きすぎる場合は、フェーズに分割して最初のフェーズを推測してください。
- 成功メトリックは、特定の測定値であり、曖昧ではなく、測定可能である(「ユーザーエクスペリエンスの改善」)。
- 目標は、非ゴールが重要である。実装中にスコープのクリープを防ぐ。
- 質問は、本物的に開いているはずです。コンテキストから回答できる質問は含まれていません。

---

<details>
<summary>原文を開く</summary>

````text
---
name: write-spec
description: Write a feature spec or PRD from a problem statement or feature idea. Use when turning a vague idea or user request into a structured document, scoping a feature with goals and non-goals, defining success metrics and acceptance criteria, or breaking a big ask into a phased spec.
argument-hint: "<feature or problem statement>"
---

# Write Spec

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Write a feature specification or product requirements document (PRD).

## Usage

```
/write-spec $ARGUMENTS
```

## Workflow

### 1. Understand the Feature

Ask the user what they want to spec. Accept any of:
- A feature name ("SSO support")
- A problem statement ("Enterprise customers keep asking for centralized auth")
- A user request ("Users want to export their data as CSV")
- A vague idea ("We should do something about onboarding drop-off")

### 2. Gather Context

Ask the user for the following. Be conversational — do not dump all questions at once. Ask the most important ones first and fill in gaps as you go:

- **User problem**: What problem does this solve? Who experiences it?
- **Target users**: Which user segment(s) does this serve?
- **Success metrics**: How will we know this worked?
- **Constraints**: Technical constraints, timeline, regulatory requirements, dependencies
- **Prior art**: Has this been attempted before? Are there existing solutions?

### 3. Pull Context from Connected Tools

If **~~project tracker** is connected:
- Search for related tickets, epics, or features
- Pull in any existing requirements or acceptance criteria
- Identify dependencies on other work items

If **~~knowledge base** is connected:
- Search for related research documents, prior specs, or design docs
- Pull in relevant user research findings
- Find related meeting notes or decision records

If **~~design** is connected:
- Pull related mockups, wireframes, or design explorations
- Search for design system components relevant to the feature

If these tools are not connected, work entirely from what the user provides. Do not ask the user to connect tools — just proceed with available information.

### 4. Generate the PRD

Produce a structured PRD with these sections. See **PRD Structure** below for detailed guidance on what each section should contain.

- **Problem Statement**: The user problem, who is affected, and impact of not solving it (2-3 sentences)
- **Goals**: 3-5 specific, measurable outcomes tied to user or business metrics
- **Non-Goals**: 3-5 things explicitly out of scope, with brief rationale for each
- **User Stories**: Standard format ("As a [user type], I want [capability] so that [benefit]"), grouped by persona
- **Requirements**: Categorized as Must-Have (P0), Nice-to-Have (P1), and Future Considerations (P2), each with acceptance criteria
- **Success Metrics**: Leading indicators (change quickly) and lagging indicators (change over time), with specific targets
- **Open Questions**: Unresolved questions tagged with who needs to answer (engineering, design, legal, data)
- **Timeline Considerations**: Hard deadlines, dependencies, and phasing

### 5. Review and Iterate

After generating the PRD:
- Ask the user if any sections need adjustment
- Offer to expand on specific sections
- Offer to create follow-up artifacts (design brief, engineering ticket breakdown, stakeholder pitch)

## PRD Structure

### Problem Statement
- Describe the user problem in 2-3 sentences
- Who experiences this problem and how often
- What is the cost of not solving it (user pain, business impact, competitive risk)
- Ground this in evidence: user research, support data, metrics, or customer feedback

### Goals
- 3-5 specific, measurable outcomes this feature should achieve
- Each goal should answer: "How will we know this succeeded?"
- Distinguish between user goals (what users get) and business goals (what the company gets)
- Goals should be outcomes, not outputs ("reduce time to first value by 50%" not "build onboarding wizard")

### Non-Goals
- 3-5 things this feature explicitly will NOT do
- Adjacent capabilities that are out of scope for this version
- For each non-goal, briefly explain why it is out of scope (not enough impact, too complex, separate initiative, premature)
- Non-goals prevent scope creep during implementation and set expectations with stakeholders

### User Stories
Write user stories in standard format: "As a [user type], I want [capability] so that [benefit]"

Guidelines:
- The user type should be specific enough to be meaningful ("enterprise admin" not just "user")
- The capability should describe what they want to accomplish, not how
- The benefit should explain the "why" — what value does this deliver
- Include edge cases: error states, empty states, boundary conditions
- Include different user types if the feature serves multiple personas
- Order by priority — most important stories first

Example:
- "As a team admin, I want to configure SSO for my organization so that my team members can log in with their corporate credentials"
- "As a team member, I want to be automatically redirected to my company's SSO login so that I do not need to remember a separate password"
- "As a team admin, I want to see which members have logged in via SSO so that I can verify the rollout is working"

### Requirements

**Must-Have (P0)**: The feature cannot ship without these. These represent the minimum viable version of the feature. Ask: "If we cut this, does the feature still solve the core problem?" If no, it is P0.

**Nice-to-Have (P1)**: Significantly improves the experience but the core use case works without them. These often become fast follow-ups after launch.

**Future Considerations (P2)**: Explicitly out of scope for v1 but we want to design in a way that supports them later. Documenting these prevents accidental architectural decisions that make them hard later.

For each requirement:
- Write a clear, unambiguous description of the expected behavior
- Include acceptance criteria (see below)
- Note any technical considerations or constraints
- Flag dependencies on other teams or systems

### Open Questions
- Questions that need answers before or during implementation
- Tag each with who should answer (engineering, design, legal, data, stakeholder)
- Distinguish between blocking questions (must answer before starting) and non-blocking (can resolve during implementation)

### Timeline Considerations
- Hard deadlines (contractual commitments, events, compliance dates)
- Dependencies on other teams' work or releases
- Suggested phasing if the feature is too large for one release

## User Story Writing

Good user stories are:
- **Independent**: Can be developed and delivered on their own
- **Negotiable**: Details can be discussed, the story is not a contract
- **Valuable**: Delivers value to the user (not just the team)
- **Estimable**: The team can roughly estimate the effort
- **Small**: Can be completed in one sprint/iteration
- **Testable**: There is a clear way to verify it works

### Common Mistakes in User Stories
- Too vague: "As a user, I want the product to be faster" — what specifically should be faster?
- Solution-prescriptive: "As a user, I want a dropdown menu" — describe the need, not the UI widget
- No benefit: "As a user, I want to click a button" — why? What does it accomplish?
- Too large: "As a user, I want to manage my team" — break this into specific capabilities
- Internal focus: "As the engineering team, we want to refactor the database" — this is a task, not a user story

## Requirements Categorization

### MoSCoW Framework
- **Must have**: Without these, the feature is not viable. Non-negotiable.
- **Should have**: Important but not critical for launch. High-priority fast follows.
- **Could have**: Desirable if time permits. Will not delay delivery if cut.
- **Won't have (this time)**: Explicitly out of scope. May revisit in future versions.

### Tips for Categorization
- Be ruthless about P0s. The tighter the must-have list, the faster you ship and learn.
- If everything is P0, nothing is P0. Challenge every must-have: "Would we really not ship without this?"
- P1s should be things you are confident you will build soon, not a wish list.
- P2s are architectural insurance — they guide design decisions even though you are not building them now.

## Success Metrics Definition

### Leading Indicators
Metrics that change quickly after launch (days to weeks):
- **Adoption rate**: % of eligible users who try the feature
- **Activation rate**: % of users who complete the core action
- **Task completion rate**: % of users who successfully accomplish their goal
- **Time to complete**: How long the core workflow takes
- **Error rate**: How often users encounter errors or dead ends
- **Feature usage frequency**: How often users return to use the feature

### Lagging Indicators
Metrics that take time to develop (weeks to months):
- **Retention impact**: Does this feature improve user retention?
- **Revenue impact**: Does this drive upgrades, expansion, or new revenue?
- **NPS / satisfaction change**: Does this improve how users feel about the product?
- **Support ticket reduction**: Does this reduce support load?
- **Competitive win rate**: Does this help win more deals?

### Setting Targets
- Targets should be specific: "50% adoption within 30 days" not "high adoption"
- Base targets on comparable features, industry benchmarks, or explicit hypotheses
- Set a "success" threshold and a "stretch" target
- Define the measurement method: what tool, what query, what time window
- Specify when you will evaluate: 1 week, 1 month, 1 quarter post-launch

## Acceptance Criteria

Write acceptance criteria in Given/When/Then format or as a checklist:

**Given/When/Then**:
- Given [precondition or context]
- When [action the user takes]
- Then [expected outcome]

Example:
- Given the admin has configured SSO for their organization
- When a team member visits the login page
- Then they are automatically redirected to the organization's SSO provider

**Checklist format**:
- [ ] Admin can enter SSO provider URL in organization settings
- [ ] Team members see "Log in with SSO" button on login page
- [ ] SSO login creates a new account if one does not exist
- [ ] SSO login links to existing account if email matches
- [ ] Failed SSO attempts show a clear error message

### Tips for Acceptance Criteria
- Cover the happy path, error cases, and edge cases
- Be specific about the expected behavior, not the implementation
- Include what should NOT happen (negative test cases)
- Each criterion should be independently testable
- Avoid ambiguous words: "fast", "user-friendly", "intuitive" — define what these mean concretely

## Scope Management

### Recognizing Scope Creep
Scope creep happens when:
- Requirements keep getting added after the spec is approved
- "Small" additions accumulate into a significantly larger project
- The team is building features no user asked for ("while we're at it...")
- The launch date keeps moving without explicit re-scoping
- Stakeholders add requirements without removing anything

### Preventing Scope Creep
- Write explicit non-goals in every spec
- Require that any scope addition comes with a scope removal or timeline extension
- Separate "v1" from "v2" clearly in the spec
- Review the spec against the original problem statement — does everything serve it?
- Time-box investigations: "If we cannot figure out X in 2 days, we cut it"
- Create a "parking lot" for good ideas that are not in scope

## Output Format

Use markdown with clear headers. Keep the document scannable — busy stakeholders should be able to read just the headers and bold text to get the gist.

## Tips

- Be opinionated about scope. It is better to have a tight, well-defined spec than an expansive vague one.
- If the user's idea is too big for one spec, suggest breaking it into phases and spec the first phase.
- Success metrics should be specific and measurable, not vague ("improve user experience").
- Non-goals are as important as goals. They prevent scope creep during implementation.
- Open questions should be genuinely open — do not include questions you can answer from context.
````

</details>
