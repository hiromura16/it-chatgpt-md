# 関係者に進捗を伝える

[総合目次](../../../README.md) ｜ [プロダクト管理](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/skills/stakeholder-update/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`product-management/skills/stakeholder-update/SKILL.md`

## 定義情報

- 登録名　`stakeholder-update`
- 用途　オーディエンスと年々に合わせたステークホルダーのアップデートを生成します。毎週または毎月のステータスを記述するときに、起動を解除し、リスクやブロッカーをエスケープしたり、exec-brief、エンジニアリング・デリテー、顧客向けバージョンへの同じ進捗を翻訳したりします。
- 引数の例　"<update type and audience>"


# ステークホルダーアップデート

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

オーディエンスと年々に合わせたステークホルダーのアップデートを生成します。

## 使い方

``````text
/stakeholder-update $ の費用
``````

## 作業の流れ

### 1.更新タイプを決定する

どのような更新をユーザーに尋ねます。
- **週刊** : 進捗、ブロッカー、次のステップで定期的な年数の更新
- **月刊 月刊** : トレンド、マイルストーン、戦略的アライメントによる高レベルサマリー
- **リリース** : 機能や製品発売の通知と衝撃
- **アドホック** : 特定の状況(エスカレーション、ピボット、主要な決定)のワンオフ更新

### 2. オーディエンスを決定

更新が誰であるかを尋ねます:
- **エグゼクティブ/リーダーシップ** : レベル、結果重視、戦略的フラミング、簡略化
- **エンジニアリングチーム** : 技術的詳細、実装コンテキスト、ブロッカー、決定が必要
- **機能的なパートナー** : コンテキスト適切な詳細, 共有目標と依存関係に焦点を当てます
- **顧客/外部** : 利点重視、明確なタイムライン、内部のジャーゴンなし
- **ボード** : メトリック駆動、戦略的、リスク重視、非常に簡潔

### 3. 接続されたツールからコンテキストをプルする

**～プロジェクトトラッカー** が接続されている場合:
- ロードマップアイテムとマイルストーンのステータスをプルする
- 更新後、完成した項目を識別
- 危険物やブロックされる表面項目
- プリントや反復の進行を引っ張る

**~~chat** が接続されている場合:
- チームディスカッションや決定の検索
- チャネルで発生したブロッカーや問題を見つける
- 重要な決定を非同期的に特定

**～前回転写～** が接続されている場合:
- 最近の会議のメモとディスカッションの要約を引き出します
- 関連する会議から決定や行動項目を見つける

**～ナレッジベース～** が接続されている場合:
- 最近の会議ノートを検索
- 決定文書やデザインレビューを検索する

ツールが接続されていない場合は、ユーザーに提供してください。
- 最終更新以来の達成されたもの
- 現在のブロッカーまたはリスク
- 必要な決定または決定
- 来場予定のもの

### 4. アップデートを生成

下記のテンプレートやフレームワークを使ってターゲットオーディエンスの更新を構成します。

**役員の皆さまへ** : TL;DR, ステータスカラー ( G/Y/R ), 目標に縛られたキーの進捗, 決定された, 緩和とリスク, 特定の要求, 次のマイルストーン. 下にそれを保存 300 言葉.

**エンジニアリング** : 発送(リンクあり)、進捗状況(所有者と)、ブロッカー、決定が必要(オプションと推奨事項あり)、次に何が来るか。

**機能的なパートナーのために** : それらに影響を及ぼすと、自分が必要とするもの(期限付き)、チームに影響を与える決定、そして入力のために領域が開いたことは何ですか。

**顧客のために** : 新たな(恩恵として扱われる)、近日来ているもの、回避策に関する既知の問題、およびフィードバックの提供方法。内部のジャーゴンはありません。

**発表の発表のため** : 何が始まりました, それが重要な詳細 (スコープ, 可用性, 制限), 成功メトリック, ロールアウト計画, そして、フィードバックチャネル.

### 5. 見直し・納品

更新を生成した後:
- ユーザーがトーン、詳細レベル、または強調を調整したいかどうかを尋ねる
- 配信チャネル(メール、チャットポスト、ドキュメント、スライド)のフォーマットを提供
- **~~chat**が接続されている場合は、送信用のメッセージの草案を提出してください。

## オーディエンスによるテンプレートの更新

### エグゼクティブ/リーダーシップ・アップデート
エグゼクティブは、戦略的なコンテキスト、目標に対する進捗、ヘルプを必要とするリスク、その入力が必要な決定を望む。

**形式**:
``````text
状態: [緑/黄色/赤]

TL;DR: [1つの文 — 知っておくべき最も重要なこと]

進捗状況:
- [アウトカム達成、目標/OKRに結び付け]
- [衝撃で到達したミレストン]
- [キーメトリックの動き]

リスク:
- [リスク]:[マイテーションプラン]。 [必要に応じてマスク]。

必要とされる決定:
- [決定]: [推奨事項のあるオプション]. 必要 [日付].

次のマイルストーン:
- [山石] — [日]
``````

**役員のアップデートのヒント**:
- 結論を出すと、旅ではなく。エグゼクティブは「Xを出荷し、Yメトリックを移動させた」という欲求が「14のスタンドアップを持って23枚のチケットを解決しました。」
- 200語で続けてください。もっと欲しいとしたら、そのほうがいいでしょう。
- ステータスカラーは、あなたが聞きたいと思っているものではなく、あなたの本物評価を反映しるべきです。黄色は失敗ではありません - それは良いリスク管理です。
- 助けを求めるリスクのみを含みます。 知っておく必要がある場合を除き、既に処理しているリスクをリストしないでください。
- 依頼は「金曜日までにXの決定」ではなく「サポートが必要」と明記してください。

### エンジニアリングチームアップデート
エンジニアは、明確な優先順位、技術的なコンテキスト、ブロッカーが解決し、その作業に影響を与える決定を要求します。

**形式**:
``````text
出荷される:
- [特集/修正] — [PR/ticketへのリンク]. [注目すべき場合のインパクト].

進行中:
- [アイテム] — [所有者]. [執行完了]. [ブロッカーがなければ].

決定:
- [決定]:[Rationale]。 [ADRへのリンク]
- [決定が必要]: [コンテキスト]. [オプション]. [推奨事項].

優先順位の変更:
- 【なぜ変化するのか】

最新記事:
- [次の項目] — [次へ、なぜこんなにコンテキストを記述する]
``````

**エンジニアリングのアップデートのヒント**:
- 特定のチケット、PR、文書へのリンク。 エンジニアは詳細をクリックしたいです。
- 優先順位が変更されると、理由を説明してください。 エンジニアは理由を理解したときに買います。
- ブロックされているものや、ブロック解除をするために何をしているのかについて明示的にしてください。
- 自分の作品に影響を与えない情報で時間を無駄にしないでください。

### クロスファンクションパートナーアップデート
パートナー(設計、マーケティング、販売、サポート):それらに影響を及ぼすもの、準備が必要なもの、入力を与える方法。

**形式**:
``````text
何が来るか:
- [特集/公開] — [日付]. [チームにどのような意味があるか]

あなたから必要なもの:
- [特定依頼] — [Context]. [date] で。

意思決定:
- [決定] — [チームにどのように影響するか]

入力のために開けて下さい:
- [フィードバックが大好き] — [提供方法]
``````

### 顧客/外部の更新
顧客:新しいもの、何が来るのか、それがどのように役立つか、どのように始めるか。

**形式**:
``````text
新着情報:
- [特集] — [顧客条件のメリット]。 [使い方/リンク]

近日公開:
- [特集] — [予想されるタイミング]。 [なぜ、あなたにとって重要なのか]

既知の問題:
- [Issue] — [Status]. [利用可能な場合の回避].

フィードバック:
- 【フィードバックやリクエスト機能の共有方法】
``````

**顧客更新のためのヒント**:
- 内部のjargonはありません。 チケット番号はありません。 技術的な実装の詳細はありません。
- お客様が現在できることを条件にすべてフレーム化します。
- タイムラインについて正直に思いますが、過小評価をしないでください。 「この四半期を遅らせる」は、見逃すかもしれない日付よりも優れています。
- 顧客満足度が高いと、解決計画があれば、既知の問題だけを言及します。

## ステータスレポートフレームワーク

### 緑/黄色/赤の状態

**緑が広がる**(トラックの場合):
- 計画通りの進捗
- 重要なリスクやブロッカーはありません
- 約束と期限を満たすためのトラックで
- 物事が本物的にうまくいくときにグリーンを使用する - デフォルトではありません

**イエロー**(リスク):
- 進捗が計画よりも遅くなるか、リスクが材料化されている
- 移行は進行中ですが、結果は未確認です
- 介入やスコープ調整なしで約束を逃すかもしれない
- 黄色を積極的に使用 — リスクの初期化、あなたが持っているオプション

**レッド** (オフトラック):
- 計画の背後にある
- 明確な緩和なしでの主要なブロッカーか危険
- 重要な介入なしに約束を逃します(スコープカット、リソースの追加、タイムライン延長)
- 助けを借りて、本当に必要なときに赤を使用してください。遅すぎるまで待つしないでください。

### ステータス変更時
- 危険のFIRST記号で黄色に移動します。, あなたが物事が悪いことを確信しているときではなく、
- 自分のオプションを疲れさせ、エスカレーションが必要なときに赤に移動します
- リスクが本物的に解決されると、ただパユースされていないときにのみグリーンに戻ります
- ステータス変更時に変更した文書 — 「[リーソン] で黄色に修正」

## リスクコミュニケーション

### リスクマネジメントのためのROAMフレームワーク
- **解決する** : リスクはもはや懸念しない。解決方法の文書化。
- **所有する** : リスクが認められ、誰かが積極的に管理しています。所有者と緩和計画を述べています。
- **受付中** : リスクは知られるが、緩和をせずに進むことを選ぶ。 合理を文書化する。
- **みつぼみ** : 行動は許容レベルにリスクを低減しました。 何をしたかを文書化します。

### リスクを効果的に伝達する
1. **リスクを明らかにする** : 「[地域]が起こる危険性がある」
2. **衝撃を定量化** : 「これが起きた場合、結果は[影響]」です。
3. **可能性を秘める** : 「これは[ likely/possible/unlikely ] なので [証拠]」
4. **緩和を提示** : 「この操作は、この操作を管理しています」
5. **依頼する** : 「このリスクをさらに減らすために、【特定ヘルプ】が必要」

### リスクコミュニケーションにおける共通の間違い
- リスクを悪用するニュース。重要なときにリスクを負います。
- 漠然とした: 「遅延が起きる」 — 何、どのくらいの時間、そしてなぜかを指定してください。
- 緩和のないリスクを提示する。すべてのリスクは計画に来るべきです。
- 待ち時間も長く。リスクは早期に伝えられるのが計画入力です。遅刻のリスクは消防訓練です。

## 決定文書(ADR)

### 建築決定書の記録形式
将来の参照のための重要な決定を文書化:

``````text
# [決定書]

## 状態
[ADR-XXX による提案・承認・非推奨/Supersededed]

## 背景
決定が必要な状況は何ですか?どのような力が再生されますか?

## デコレーション
決定したのは?決定を明確かつ直接伝えます。

## 結果について
この決定の意義は何ですか?
- 肯定的な結果
- 負の結果または取引受理
- 未来を可能とする、または防止する

## 考慮される代替品
他のオプションの評価は?
それぞれ:それが何だったのか、なぜ拒否されたのか?
``````

### ADR を書くとき
- 戦略的製品決定(ターゲットに市場セグメントを分割する、サポートするプラットフォーム)
- 重要な技術的決定(設計選択、ベンダー選定、ビルド対購入)
- 人々が解散した議論論争決定(将来の参照のための合理的文書)
- 将来のオプションを制約する決定(技術の選択、パートナーシップの締結)
- 後で質問する人々を期待する決定 (それが新鮮である間、コンテキストをキャプチャ)

### 決定文書のヒント
- 決定がなされたとき、数週間後に ADRs を閉じる
- 決定に関与した人を含め、最終的な呼び出しをした人
- 文脈を寛大に文書化 — 将来の読者は今日の文脈を持っていません
- 視力に誤った判断を文書化するのは大丈夫です。 「superseded by」リンクを追加します
- 要する。1ページは5つ以上です。

## 会議の施設

### スタンドアップ/デイリーシンク
**目的** : 表面遮断器、作業を調整し、運動量を維持する。
**形式** : 株式の発行:
- 最後の同期以来、彼らが達成したもの
- これからの仕事をしている
- ブロックする

**受診のヒント**:
- ディスカッションが起きたら、オフラインで行って下さい。
- 遮断器に焦点を合わせる — これはスタンドアップの最高値の部分です
- ブロックを追跡し、解像度でフォローアップ
- 同期しなくてもスタンドアップをキャンセル。人の時間を尊重する。

### プリント/反復計画
**目的** : 次回のスプリントの作業をコミットします。優先順位とスコープに合わせます。
**形式**:
1. レビュー: 最後のスプリントを出荷したもの、何が運ばれたのか、何をカットしたか
2. 優先順位:このスプリントを達成する最も重要なことは何ですか
3. 定員:チームがどの位で取れる(PTO、オンコール、会議のアカウント)
4. コミットメント:容量と優先度に合ったバックログからアイテムを選択します
5. 依存関係: 任意のクロスチームまたは外部の依存関係をフラグ

**受診のヒント**:
- 提案された優先注文を是非お越し下さい。チームにスクラッチから優先順位付けを依頼しないでください。
- 過剰コミットをバックアップします。 それほどコミットして確実に配信することをお勧めします。
- あらゆる項目に明確な所有者および明確な受諾の基準があることを保障して下さい。
- 視線を下回っているか、隠されている複雑さを持っているフラグ項目。

### レトロスペクティブ
**目的** : 何がうまく行ったのか、何もなかったのか、変化するのかを反映します。
**形式**:
1. 舞台を置きます:目標のチームを思い出させ、心理的な安全を作成します
2. データの収集:何がうまく行ったのか、何がうまくいかないのか、混乱していたもの
3. 洞察を生成:パターンと根本原因を特定する
4. 決定アクション: 1-3 特定の改善を選択して、次のスプリントを試す
5. 閉じる: 正直なフィードバックのために人々に感謝

**受診のヒント**:
- 心理的安全を創造する。人は、正直に安心と感じなければならない。
- 個人ではなく、システムやプロセスに焦点を合わせます。
- 1-3アクションアイテムに制限します。それ以上、変更はありません。
- 以前のレトロアクションアイテムをフォローアップ。フォローしていないと、人がやり取りを停止します。
- 時折、階段を防止するためにレトロなフォーマットをVary。

### ステークホルダーレビュー/デモ
**目的** : 進行状況を表示し、フィードバックを収集し、アライメントを構築します。
**形式**:
1. コンテキスト:目標の利害関係者と、最後に見たこと
2. デモ: ビルドされたものを表示します。実際の製品を使用して、スライドしません。
3. メトリック:初期データやフィードバックを共有
4. フィードバック:質問および入力のための構造された時間
5. 次の手順: 何が次と次のレビューがいつ来るか

**受診のヒント**:
- いつでも、リアルタイムで製品をデモします。スライドはデモではありません。
- フレームフィードバックコレクション:「Xで何をしたのか?」が「Any thinks」よりも優れているの?
- フィードバックを視覚的にキャプチャし、それを対処するためにコミット(または理由を説明する)
- この段階でどのようなフィードバックが有効であるかについての期待を設定します

## 出力形式

更新をスキャン可能に保って下さい。キーポイント、リストのための弾丸のために大胆を使用して下さい。エグゼクティブの更新は300の言葉の下にあるべきです。工学更新はより長くである場合もありますが、スキーミングのためにまだ構造化されなければなりません。

## ヒント

- ステークホルダーのアップデートで最も一般的な間違いは、リードを埋めます。最も重要なことから始まります。
- ステータスカラー( Green/Yellow/Red)は、現実を反映しるべきではなく、最適化すべきである。黄色は失敗ではない。それは良いリスクコミュニケーションである。
- 具体的な行動をとりたい。「助けが必要」は問いません。「金曜日までにXの決定が必要です」。
- 役員は、すべての成果と目標の観点から、活動やタスクを組み立てます。
- 悪いニュースがある場合、それでリードします。良いニュースの後にそれを隠すしないでください。
- 視聴者の注意に長さを合わせます。エグゼクティブはいくつかの弾丸を得ます。エンジニアリングは、彼らが必要とする詳細を取得します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: stakeholder-update
description: Generate a stakeholder update tailored to audience and cadence. Use when writing a weekly or monthly status for leadership, announcing a launch, escalating a risk or blocker, or translating the same progress into exec-brief, engineering-detail, or customer-facing versions.
argument-hint: "<update type and audience>"
---

# Stakeholder Update

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Generate a stakeholder update tailored to the audience and cadence.

## Usage

```
/stakeholder-update $ARGUMENTS
```

## Workflow

### 1. Determine Update Type

Ask the user what kind of update:
- **Weekly**: Regular cadence update on progress, blockers, and next steps
- **Monthly**: Higher-level summary with trends, milestones, and strategic alignment
- **Launch**: Announcement of a feature or product launch with details and impact
- **Ad-hoc**: One-off update for a specific situation (escalation, pivot, major decision)

### 2. Determine Audience

Ask who the update is for:
- **Executives / leadership**: High-level, outcome-focused, strategic framing, brief
- **Engineering team**: Technical detail, implementation context, blockers, decisions needed
- **Cross-functional partners**: Context-appropriate detail, focus on shared goals and dependencies
- **Customers / external**: Benefits-focused, clear timelines, no internal jargon
- **Board**: Metrics-driven, strategic, risk-focused, very concise

### 3. Pull Context from Connected Tools

If **~~project tracker** is connected:
- Pull status of roadmap items and milestones
- Identify completed items since last update
- Surface items that are at risk or blocked
- Pull sprint or iteration progress

If **~~chat** is connected:
- Search for relevant team discussions and decisions
- Find blockers or issues raised in channels
- Identify key decisions made asynchronously

If **~~meeting transcription** is connected:
- Pull recent meeting notes and discussion summaries
- Find decisions and action items from relevant meetings

If **~~knowledge base** is connected:
- Search for recent meeting notes
- Find decision documents or design reviews

If no tools are connected, ask the user to provide:
- What was accomplished since the last update
- Current blockers or risks
- Key decisions made or needed
- What is coming next

### 4. Generate the Update

Structure the update for the target audience using the templates and frameworks below.

**For executives**: TL;DR, status color (G/Y/R), key progress tied to goals, decisions made, risks with mitigation, specific asks, and next milestones. Keep it under 300 words.

**For engineering**: What shipped (with links), what is in progress (with owners), blockers, decisions needed (with options and recommendation), and what is coming next.

**For cross-functional partners**: What is coming that affects them, what you need from them (with deadlines), decisions that impact their team, and areas open for input.

**For customers**: What is new (framed as benefits), what is coming soon, known issues with workarounds, and how to provide feedback. No internal jargon.

**For launch announcements**: What launched, why it matters, key details (scope, availability, limitations), success metrics, rollout plan, and feedback channels.

### 5. Review and Deliver

After generating the update:
- Ask if the user wants to adjust tone, detail level, or emphasis
- Offer to format for the delivery channel (email, chat post, doc, slides)
- If **~~chat** is connected, offer to draft the message for sending

## Update Templates by Audience

### Executive / Leadership Update
Executives want: strategic context, progress against goals, risks that need their help, decisions that need their input.

**Format**:
```
Status: [Green / Yellow / Red]

TL;DR: [One sentence — the most important thing to know]

Progress:
- [Outcome achieved, tied to goal/OKR]
- [Milestone reached, with impact]
- [Key metric movement]

Risks:
- [Risk]: [Mitigation plan]. [Ask if needed].

Decisions needed:
- [Decision]: [Options with recommendation]. Need by [date].

Next milestones:
- [Milestone] — [Date]
```

**Tips for executive updates**:
- Lead with the conclusion, not the journey. Executives want "we shipped X and it moved Y metric" not "we had 14 standups and resolved 23 tickets."
- Keep it under 200 words. If they want more, they will ask.
- Status color should reflect YOUR genuine assessment, not what you think they want to hear. Yellow is not a failure — it is good risk management.
- Only include risks you want help with. Do not list risks you are already handling unless they need to know.
- Asks must be specific: "Decision on X by Friday" not "support needed."

### Engineering Team Update
Engineers want: clear priorities, technical context, blockers resolved, decisions that affect their work.

**Format**:
```
Shipped:
- [Feature/fix] — [Link to PR/ticket]. [Impact if notable].

In progress:
- [Item] — [Owner]. [Expected completion]. [Blockers if any].

Decisions:
- [Decision made]: [Rationale]. [Link to ADR if exists].
- [Decision needed]: [Context]. [Options]. [Recommendation].

Priority changes:
- [What changed and why]

Coming up:
- [Next items] — [Context on why these are next]
```

**Tips for engineering updates**:
- Link to specific tickets, PRs, and documents. Engineers want to click through for details.
- When priorities change, explain why. Engineers are more bought in when they understand the reason.
- Be explicit about what is blocking them and what you are doing to unblock it.
- Do not waste their time with information that does not affect their work.

### Cross-Functional Partner Update
Partners (design, marketing, sales, support) want: what is coming that affects them, what they need to prepare for, how to give input.

**Format**:
```
What's coming:
- [Feature/launch] — [Date]. [What this means for your team].

What we need from you:
- [Specific ask] — [Context]. By [date].

Decisions made:
- [Decision] — [How it affects your team].

Open for input:
- [Topic we'd love feedback on] — [How to provide it].
```

### Customer / External Update
Customers want: what is new, what is coming, how it benefits them, how to get started.

**Format**:
```
What's new:
- [Feature] — [Benefit in customer terms]. [How to use it / link].

Coming soon:
- [Feature] — [Expected timing]. [Why it matters to you].

Known issues:
- [Issue] — [Status]. [Workaround if available].

Feedback:
- [How to share feedback or request features]
```

**Tips for customer updates**:
- No internal jargon. No ticket numbers. No technical implementation details.
- Frame everything in terms of what the customer can now DO, not what you built.
- Be honest about timelines but do not overcommit. "Later this quarter" is better than a date you might miss.
- Only mention known issues if they are customer-impacting and you have a resolution plan.

## Status Reporting Framework

### Green / Yellow / Red Status

**Green** (On Track):
- Progressing as planned
- No significant risks or blockers
- On track to meet commitments and deadlines
- Use Green when things are genuinely going well — not as a default

**Yellow** (At Risk):
- Progress is slower than planned, or a risk has materialized
- Mitigation is underway but outcome is uncertain
- May miss commitments without intervention or scope adjustment
- Use Yellow proactively — the earlier you flag risk, the more options you have

**Red** (Off Track):
- Significantly behind plan
- Major blocker or risk without clear mitigation
- Will miss commitments without significant intervention (scope cut, resource addition, timeline extension)
- Use Red when you genuinely need help. Do not wait until it is too late.

### When to Change Status
- Move to Yellow at the FIRST sign of risk, not when you are sure things are bad
- Move to Red when you have exhausted your own options and need escalation
- Move back to Green only when the risk is genuinely resolved, not just paused
- Document what changed when you change status — "Moved to Yellow because [reason]"

## Risk Communication

### ROAM Framework for Risk Management
- **Resolved**: Risk is no longer a concern. Document how it was resolved.
- **Owned**: Risk is acknowledged and someone is actively managing it. State the owner and the mitigation plan.
- **Accepted**: Risk is known but we are choosing to proceed without mitigation. Document the rationale.
- **Mitigated**: Actions have reduced the risk to an acceptable level. Document what was done.

### Communicating Risks Effectively
1. **State the risk clearly**: "There is a risk that [thing] happens because [reason]"
2. **Quantify the impact**: "If this happens, the consequence is [impact]"
3. **State the likelihood**: "This is [likely/possible/unlikely] because [evidence]"
4. **Present the mitigation**: "We are managing this by [actions]"
5. **Make the ask**: "We need [specific help] to further reduce this risk"

### Common Mistakes in Risk Communication
- Burying risks in good news. Lead with risks when they are important.
- Being vague: "There might be some delays" — specify what, how long, and why.
- Presenting risks without mitigations. Every risk should come with a plan.
- Waiting too long. A risk communicated early is a planning input. A risk communicated late is a fire drill.

## Decision Documentation (ADRs)

### Architecture Decision Record Format
Document important decisions for future reference:

```
# [Decision Title]

## Status
[Proposed / Accepted / Deprecated / Superseded by ADR-XXX]

## Context
What is the situation that requires a decision? What forces are at play?

## Decision
What did we decide? State the decision clearly and directly.

## Consequences
What are the implications of this decision?
- Positive consequences
- Negative consequences or tradeoffs accepted
- What this enables or prevents in the future

## Alternatives Considered
What other options were evaluated?
For each: what was it, why was it rejected?
```

### When to Write an ADR
- Strategic product decisions (which market segment to target, which platform to support)
- Significant technical decisions (architecture choices, vendor selection, build vs buy)
- Controversial decisions where people disagreed (document the rationale for future reference)
- Decisions that constrain future options (choosing a technology, signing a partnership)
- Decisions you expect people to question later (capture the context while it is fresh)

### Tips for Decision Documentation
- Write ADRs close to when the decision is made, not weeks later
- Include who was involved in the decision and who made the final call
- Document the context generously — future readers will not have today's context
- It is okay to document decisions that were wrong in hindsight — add a "superseded by" link
- Keep them short. One page is better than five.

## Meeting Facilitation

### Stand-up / Daily Sync
**Purpose**: Surface blockers, coordinate work, maintain momentum.
**Format**: Each person shares:
- What they accomplished since last sync
- What they are working on next
- What is blocking them

**Facilitation tips**:
- Keep it to 15 minutes. If discussions emerge, take them offline.
- Focus on blockers — this is the highest-value part of standup
- Track blockers and follow up on resolution
- Cancel standup if there is nothing to sync on. Respect people's time.

### Sprint / Iteration Planning
**Purpose**: Commit to work for the next sprint. Align on priorities and scope.
**Format**:
1. Review: what shipped last sprint, what carried over, what was cut
2. Priorities: what are the most important things to accomplish this sprint
3. Capacity: how much can the team take on (account for PTO, on-call, meetings)
4. Commitment: select items from the backlog that fit capacity and priorities
5. Dependencies: flag any cross-team or external dependencies

**Facilitation tips**:
- Come with a proposed priority order. Do not ask the team to prioritize from scratch.
- Push back on overcommitment. It is better to commit to less and deliver reliably.
- Ensure every item has a clear owner and clear acceptance criteria.
- Flag items that are underscoped or have hidden complexity.

### Retrospective
**Purpose**: Reflect on what went well, what did not, and what to change.
**Format**:
1. Set the stage: remind the team of the goal and create psychological safety
2. Gather data: what went well, what did not go well, what was confusing
3. Generate insights: identify patterns and root causes
4. Decide actions: pick 1-3 specific improvements to try next sprint
5. Close: thank people for honest feedback

**Facilitation tips**:
- Create psychological safety. People must feel safe to be honest.
- Focus on systems and processes, not individuals.
- Limit to 1-3 action items. More than that and nothing changes.
- Follow up on previous retro action items. If you never follow up, people stop engaging.
- Vary the retro format occasionally to prevent staleness.

### Stakeholder Review / Demo
**Purpose**: Show progress, gather feedback, build alignment.
**Format**:
1. Context: remind stakeholders of the goal and what they saw last time
2. Demo: show what was built. Use real product, not slides.
3. Metrics: share any early data or feedback
4. Feedback: structured time for questions and input
5. Next steps: what is coming next and when the next review will be

**Facilitation tips**:
- Demo the real product whenever possible. Slides are not demos.
- Frame feedback collection: "What feedback do you have on X?" is better than "Any thoughts?"
- Capture feedback visibly and commit to addressing it (or explaining why not)
- Set expectations about what kind of feedback is actionable at this stage

## Output Format

Keep updates scannable. Use bold for key points, bullets for lists. Executive updates should be under 300 words. Engineering updates can be longer but should still be structured for skimming.

## Tips

- The most common mistake in stakeholder updates is burying the lead. Start with the most important thing.
- Status colors (Green/Yellow/Red) should reflect reality, not optimism. Yellow is not a failure — it is good risk communication.
- Asks should be specific and actionable. "We need help" is not an ask. "We need a decision on X by Friday" is.
- For executives, frame everything in terms of outcomes and goals, not activities and tasks.
- If there is bad news, lead with it. Do not hide it after good news.
- Match the length to the audience's attention. Executives get a few bullets. Engineering gets the details they need.
````

</details>
