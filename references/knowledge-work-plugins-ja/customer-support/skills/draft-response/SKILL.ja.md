# 返信の下書きを作る

[総合目次](../../../README.md) ｜ [顧客サポート](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/skills/draft-response/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`customer-support/skills/draft-response/SKILL.md`

## 定義情報

- 登録名　`draft-response`
- 用途　状況や関係に合わせて、プロの顧客対応の応答をドラフトします。製品質問に答えたり、エスカレーションやアウトアッジに反応したり、遅延などの悪いニュースを配信したり、修正したり、機能リクエストを解除したり、請求の問題に返信したりするときに使用します。
- 引数の例　"<situation description>"


# /draft-response

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

状況、顧客関係、コミュニケーションのコンテキストに合わせて、プロフェッショナルで顧客の対応を徹底します。

## 使い方

``````text
/draft-response <context about the customer question, issue, or request>
``````

例
- `/draft-response 新規ダッシュボード機能が出荷されるとAcme Corpは要求しています`
- `/draft-response 顧客エスカレーション — 統合は2日間ダウンしました`
- `/draft-response 機能リクエストに対応して、構築しません`
- `/draft-response 顧客が請求エラーを打って、解像度を ASAP にしたい`

## 作業の流れ

### 1. コンテキストを理解する

ユーザーの入力をパースして、次の設定を行います。

- **顧客サービス** : 誰がコミュニケーションをしているのか? 利用可能な場合はアカウントのコンテキストを調べる。
- **状況のタイプ** : 質問、問題、エスカレーション、発表、交渉、悪いニュース、良いニュース、フォローアップ
- **緊急事態** : 今回、感心しているの? お客様が待ち受ける時間は?
- **チャンネル** : メール、サポートチケット、チャット、その他(それに応じて正式な形式)
- **関係ステージ** : 新規顧客、設立、不満/エスカレーション
- **ステークホルダーレベル** : エンドユーザー、マネージャー、エグゼクティブ、テクニカル、ビジネス

### 2. 研究コンテキスト

利用可能なソースから関連する背景を収集:

**電子メール:**
- このページでは、このトピックに関するこの顧客との事前の対応について
- 以前に共有した約束やタイムライン
- 既存の糸のトーンとスタイル

**チャット:**
- 顧客やトピックに関する社内の議論
- 製品、エンジニアリング、またはリーダーシップからのあらゆる指導
- 同様の状況とどのように処理されたか

**～～CRM(接続した場合):**
- 口座の詳細とプランレベル
- コンタクト情報と主要利害関係者
- 前のエスカレーションや機密の問題

**~~サポート プラットフォーム(接続されている場合):**
- 関連チケットとその解像度
- 既知の問題や回避策
- SLAステータスと応答時間コミットメント

**～ナレッジベース:**
- 公正な文書や記事の参考にするためのヘルプ
- 製品のロードマップ情報(共有可能)
- 政策・プロセス文書

### 3. ドラフトを生成

状況に合わせた対応を制作:

``````text
## ドラフト応答

**に:** [顧客連絡先名]
**再:** [サブジェクト/トピック]
**チャネル:** [メール/チケット/チャット]
**トーン:** [エメパシーティック / プロフェッショナル / テクニカル / お祝い / キャンディード]

---

[原稿対応テキスト]

---

### あなたのためのノート(内部 — 送信しません)
- **なぜこのアプローチなのか:** [トーンとコンテンツの選択肢のためのレンタル]
- **確認するべきこと:** [送信前に確認する任意の事実や約束]
- **リスク要因:** [この応答について、機密性を付与する]
- **フォローアップが必要:** [送信後取るべき行為]
- **エスカレーションノート:** [その他、最初に審査を行なうべき場合]
``````

### 4. 質の点検を実行して下さい

草案を提示する前に、次の確認を行います。

- [ ] トーンは状況と関係にマッチします
- [ ] 認定されたものを超えて約束なし
- [ ] 外部に共有しない製品ロードマップの詳細はいません
- [ ] 以前の会話への正確な参照
- [ ] 次のステップと所有権をクリアする
- [ ] ステークホルダーレベル(役員の技術的すぎではなく、エンジニアにとって漠然とした)に適格
- [ ] チャンネル(チャットの短縮、メールの送信)には長さが適切です。

### 5. 提供の反復

草案を提示した後:
- 「トーンを調整したいですか?(より正式で、よりカジュアルで、より直接的な)」
- 「特定のポイントを追加または削除する」
- 「この短い時間/長くしたいですか?」
- 「異なるステークホルダーのバージョンを起草したの?」
- 「内部のエスカレーションノートを書こうとしたらいいですか?」
- 「応答がない場合、私は[X日]後に送信するためにフォローアップメッセージを準備するの?」

---

## 顧客コミュニケーションベストプラクティス

### コア原則

1. **共感でリード** : ソリューションにジャンプする前に、顧客の状況を把握
2. **直接に** : ポイントをゲット — お客様が忙しい時。 最下線上り。
3. **正直に** : 決して約束しなくて、誤解を起こさない。決して悪意のあるニュースを秘めない
4. **具体的に** : 具体的な詳細、タイムライン、名前を使用して、漠然とした言語を避けます
5. **それを所有** : 適切であれば、責任を負いましょう。 「システム」や「プロセス」ではなく、「当社」は、
6. **ループを閉じる** : 応答には、次のステップまたはアクションへの呼び出しが明確である必要があります。
7. **自分のエネルギーをマッチ** : 不満を抱いたら、まず第一に共感的である。彼らが興奮しているなら、熱心である。

### 応答構造

ほとんどの顧客コミュニケーションのために、この構造に続いて下さい:

``````text
1. アクノレッジメント/コンテキスト(1-2文)
   - 彼らが言ったことを理解, 尋ね, または経験
   - 状況を把握する

2. コアメッセージ(1-3段落)
   - 主要情報、回答、更新を配信
   - 具体的で、コンクリート
   - 必要な関連情報を含める

3. 次のステップ(1-3弾丸)
   - いつ、いつ、
   - 何かが必要 (もしあれば)
   - 次回からお聞きする

4. 閉会(1文)
   - 暖かいが、専門の印のオフ
   - 必要に応じて利用可能な補強
``````

### 長期間のガイドライン

- **Chat/IM** : 1-4 文。すぐにポイントをゲットしよう。
- **サポートチケットの応答** : 1-3 段落。構造化およびスキャン可能。
- **電子メール** : 3-5段落最大。受信トレイを調べる。
- **エスカレーション応答** : 徹底的に必要とされている限り、ヘッダでよく構造化されています。
- **エグゼクティブコミュニケーション** : 短縮が良好です。2段落最大。データ駆動。

## トーンとスタイルガイドライン

### トーンスペクトラム

| サイチュエーション | トーン | 仕様 |
|-----------|------|----------------|
| グッドニュース/勝利 | お祝い事 | Enthusiastic, warm, congratulatory, forward-looking |
| ルーチン更新 | プロフェッショナル | Clear, concise, informative, friendly |
| 技術的な応答 | 精密加工 | Accurate, detailed, structured, patient |
| 遅延配送 | 会計処理 | Honest, apologetic, action-oriented, specific |
| 悪いニュース | キャンディー | Direct, empathetic, solution-oriented, respectful |
| 課題・アウトダッジ | 緊急事態 | Immediate, transparent, actionable, reassuring |
| エスカレーション | エグゼクティブ | Composed, ownership-taking, plan-presenting, confident |
| 請求・アカウント | 精密加工 | Clear, factual, empathetic, resolution-focused |

### 関係段階によるトーン調整

**新規顧客(0-3ヶ月):**
- よりフォーマルで、専門
- 余分文と説明(知識を想定しない)
- 積極的にヘルプとリソースを提供
- 信頼性と応答性を貫く信頼を築く

**顧客(3+か月)の確立:**
- 温暖で協調性のある
- 共有履歴と以前の会話を参照できます
- より直接的かつ効率的なコミュニケーション
- 目標や優先順位の認識を表示

**不満またはエスカレートされた顧客:**
- 余分共感と認識
- 応答時間における緊急性
- 具体的な約束と具体的な行動計画
- 短いフィードバックループ

### スタイルルールを書く

**で:**
- アクティブボイス(「調査する」ではなく、「調査する」)を使用
- チームコミットメントの「I」と「We」を使ってください。
- 行動を割り当てる際の特定人(当社のエンジニアリングチームからサラ...)
- 顧客の用語集を使用して下さい、あなたの内部のジャーゴンではなく
- 特定の日付と時刻を、相対的な言葉ではなく(「1月24日金曜日」ではなく「数日間」)含める
- ヘッダーまたは箇条書きで長い応答を破棄

**ドント:**
- 企業ジャーゴンやバズワード(「シナジー」「レヴァージ」「パラダイムシフト」)を使う
- 他のチーム、システム、プロセスに不具合を解消
- 受動音声を使用して所有権を回避(「取入口」)
- 不必要な洞窟や、自信を損なうヘッジを含める
- CC の人必然的に — 会話に必要な人だけを含ま
- 除外マークを過度に使用してください(いずれかの場合、最大1メール)

## 状況特定アプローチ

**製品に関する質問に答える:**
- 直接回答をリード
- 関連するドキュメントリンクを提供
- 必要に応じて、適切なリソースに接続できるようにする
- もし、答えがわからないなら、正直に言っても、見つけ出そうとしましょう。タイムラインをつけましょう。

**問題やバグへの対応:**
- 自分の仕事に影響を認める
- 問題とそのステータスについて知っておくべきこと
- 利用可能な場合の回避を提供
- 解像度タイムラインの期待値を設定する
- 定期的な間隔で更新をコミット

**エスカレーションの処理:**
- 重症と不満を認める
- 所有権を取る(決定または排他なし)
- タイムラインで明確なアクションプランを提供
- 解像度のためにアカウント可能であることを識別する
- 重度の適度に適切な場合は、会議や電話を提供

**悪いニュース(成熟した日没、遅延、修正できません):**
- 直接に — ニュースを埋めない
- 正直に推論を言う
- それらを具体的に影響を認める
- 代替品または緩和を提供
- クリアパスを先に提供

**グッドニュースを共有(成熟起動、マイルストーン、認識):**
- 肯定的な結果をもたらす
- 特定の目標につなげたり、ユースケース
- 次回のステップをご提案して、良いニュースにまとめましょう
- 本物の熱意を表現した

**リクエストの決定(成熟、割引、例外)**
- リクエストとその推論を承認
- 決定について正直に
- 従順なものがない理由を説明
- 可能であれば代替品を提供
- 今後の会話のためにドアを開けたまま

## 一般的なシナリオのための応答テンプレート

### バグ報告の承認

``````text
お名前(名)

報告いただきありがとうございます — 私はどのように[特定の影響]が表示されるかを確認できます
チームを応援する

問題を確認し、エンジニアリングチームにエスカレーションしました。
【優先レベル】。ここまで知っておくべきことは次のとおりです。
- 【何が起きているのか】
- 【知られるなら、何が起こっているのか】
- 【勤務時間・利用可能】

解像度のタイムラインで[特定の日付/時刻]から更新します。
その間に、【該当する場合の回避策の詳細】。

ご質問や、この問題があなたに影響を与えているかどうかを私に知らせてください。
ほかに、私は知っておくべき道。

おすすめ
[お名前]
``````

### 請求またはアカウントの問題を知る

``````text
お名前(名)

こんなことにお越しいただきありがとうございます — 請求の問題を理解しています
プロンプトの注意が必要で、これが解決されるようにしたい
すぐに。

自分のアカウントに見つから、私が見たことは次のとおりです。
- 【何が起こったのか～明らかに実際の説明】
- [アカウントの有効利用、料金、アクセス等]

これを修正するためにやっているのはここにあります。
- [アクション1 — タイムラインで]
- [アクション2 — 該当する場合]

[もし、決議が即時の場合:「これは修正され、あなたは正しい
[timeframe] 内で反映された変更を参照してください。
【調査ニーズ:「請求チームにこれをエスケーラする」
[特定の日付] で更新を行います。]

大変申し訳ございません。ご迷惑をおかけしますが、お詫び申し上げます。
口座について

おすすめ
[お名前]
``````

### ビルドしない機能リクエストに対応

``````text
お名前(名)

今回のリクエストを共有していただきありがとうございます — 私はなぜ[キャパビリティ]がなぜかを見ることができます
[使用例] に貴重である。

弊社製品チームと話し合い、それが私たちが抱くことではありません。
近傍の用語で構築する計画。主な理由は[正直に、
敬意を表する説明 — など、狭いユースケースを扱い、それは競合します
建築の方向など。

とはいえ、目標を達成できるか確かめたい。ここにあります
いくつかの選択肢:
- [代替アプローチ1]
- [代替アプローチ2]
- [該当する場合の統合または回避]

フィードバックシステムでリクエストを文書化し、当社のフィードバックシステムに要求を要求しました。
方向変更、分かります。

これらの選択肢は、あなたのチームのために働くのか? 掘り下げるのを幸せに
どんなものにも深くなります。

おすすめ
[お名前]
``````

### コミュニケーションの不足やインシデント

``````text
お名前(名)

直接手を差し伸べて、問題に影響を及ぼすのを知らせたい
チームを信頼しているかわからない【サービス/フィーチャ】

**何が起こったのか:** [クリア、非技術的な説明]
**影響:** [具体的にどのように影響するか]
**ステータス:** [現在の状態 — 調査/特定/修正/解決]
**ETAの解像度:** [既知の場合には、または「X時間ごとに更新されます」と表示します。]

[該当する場合:「その間に、あなたは[回避]することができます。」]

これを個人的に追跡して、すぐに更新します。
リアルタイムの更新については、 [status page URL] もチェックできます。

チームワークの混乱を申し訳ない。真剣に受け止めてもらいたい
と [既知の場合には再発を防ぐために何をしているか]。

[お名前]
``````

### 沈黙の後のフォローアップ

``````text
お名前(名)

確認したい — [date] に [送信したもの] を上回って送信し、
シャッフルで迷ったことがなかったことを確かめたい。

[自分が必要とするものや、あなたが提供しているもののBriefリマインダー]

いったん良い時間でなければ、心配はありません。いつか知らせてください
より良く、再接続して満足しています。

おすすめ
[お名前]
``````

## フォローアップとエスカレーションガイド

### フォローアップキャデンス

| サイチュエーション | フォローアップタイミング |
|-----------|-----------------|
| 未回答の質問 | 2-3営業日 |
| サポートの問題を開く | 重要な、2-3日標準で解決するまで毎日 |
| 後処理アクション項目 | 24時間以内(ノートを送らせていただきます)、期限を過ぎて確認 |
| 総合チェックイン | 継続的な問題のために必要な場合 |
| 悪いニュースを配信した後 | インパクトと感情をチェックする1週間 |

### Escalate のとき

**マネージャーにエスカレートする:**
- 顧客の脅威は、キャンセルまたは大幅にダウンセルを脅かす
- 顧客からのリクエストは、許可できないポリシーに例外を要求します
- SLA よりも長い問題が解決されていない
- 顧客からのリクエストは、リーダーシップに直接連絡します
- 解決する上級関与を必要とするエラーをしました

**製品の/エンジニアリングにエスカレートするとき:**
- バグは、顧客のビジネスをブロックし、重要である
- 特徴ギャップは競争の損失を引き起こします
- 顧客には、標準サポートを超えて独自の技術的要求があります
- 統合の問題は、エンジニアリング調査が必要です

**エスカレーション形式:**
``````text
会員資格: [顧客名] — [1行まとめ]

緊急: [気候/高/中]
顧客影響: [それらのために壊れるもの]
歴史: [Briefの背景 — 2-3文]
試してみたところ:【これまでの活動】
必要なもの: [具体的なヘルプや決定が必要]
締め切り: [この解決が必要時]
``````

---

<details>
<summary>原文を開く</summary>

````text
---
name: draft-response
description: Draft a professional customer-facing response tailored to the situation and relationship. Use when answering a product question, responding to an escalation or outage, delivering bad news like a delay or won't-fix, declining a feature request, or replying to a billing issue.
argument-hint: "<situation description>"
---

# /draft-response

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Draft a professional, customer-facing response tailored to the situation, customer relationship, and communication context.

## Usage

```
/draft-response <context about the customer question, issue, or request>
```

Examples:
- `/draft-response Acme Corp is asking when the new dashboard feature will ship`
- `/draft-response Customer escalation — their integration has been down for 2 days`
- `/draft-response Responding to a feature request we won't be building`
- `/draft-response Customer hit a billing error and wants a resolution ASAP`

## Workflow

### 1. Understand the Context

Parse the user's input to determine:

- **Customer**: Who is the communication for? Look up account context if available.
- **Situation type**: Question, issue, escalation, announcement, negotiation, bad news, good news, follow-up
- **Urgency**: Is this time-sensitive? How long has the customer been waiting?
- **Channel**: Email, support ticket, chat, or other (adjust formality accordingly)
- **Relationship stage**: New customer, established, frustrated/escalated
- **Stakeholder level**: End user, manager, executive, technical, business

### 2. Research Context

Gather relevant background from available sources:

**~~email:**
- Previous correspondence with this customer on this topic
- Any commitments or timelines previously shared
- Tone and style of the existing thread

**~~chat:**
- Internal discussions about this customer or topic
- Any guidance from product, engineering, or leadership
- Similar situations and how they were handled

**~~CRM (if connected):**
- Account details and plan level
- Contact information and key stakeholders
- Previous escalations or sensitive issues

**~~support platform (if connected):**
- Related tickets and their resolution
- Known issues or workarounds
- SLA status and response time commitments

**~~knowledge base:**
- Official documentation or help articles to reference
- Product roadmap information (if shareable)
- Policy or process documentation

### 3. Generate the Draft

Produce a response tailored to the situation:

```
## Draft Response

**To:** [Customer contact name]
**Re:** [Subject/topic]
**Channel:** [Email / Ticket / Chat]
**Tone:** [Empathetic / Professional / Technical / Celebratory / Candid]

---

[Draft response text]

---

### Notes for You (internal — do not send)
- **Why this approach:** [Rationale for tone and content choices]
- **Things to verify:** [Any facts or commitments to confirm before sending]
- **Risk factors:** [Anything sensitive about this response]
- **Follow-up needed:** [Actions to take after sending]
- **Escalation note:** [If this should be reviewed by someone else first]
```

### 4. Run Quality Checks

Before presenting the draft, verify:

- [ ] Tone matches the situation and relationship
- [ ] No commitments beyond what's authorized
- [ ] No product roadmap details that shouldn't be shared externally
- [ ] Accurate references to previous conversations
- [ ] Clear next steps and ownership
- [ ] Appropriate for the stakeholder level (not too technical for executives, not too vague for engineers)
- [ ] Length is appropriate for the channel (shorter for chat, fuller for email)

### 5. Offer Iterations

After presenting the draft:
- "Want me to adjust the tone? (more formal, more casual, more empathetic, more direct)"
- "Should I add or remove any specific points?"
- "Want me to make this shorter/longer?"
- "Should I draft a version for a different stakeholder?"
- "Want me to draft the internal escalation note as well?"
- "Should I prepare a follow-up message to send after [X days] if no response?"

---

## Customer Communication Best Practices

### Core Principles

1. **Lead with empathy**: Acknowledge the customer's situation before jumping to solutions
2. **Be direct**: Get to the point — customers are busy. Bottom-line-up-front.
3. **Be honest**: Never overpromise, never mislead, never hide bad news in jargon
4. **Be specific**: Use concrete details, timelines, and names — avoid vague language
5. **Own it**: Take responsibility when appropriate. "We" not "the system" or "the process"
6. **Close the loop**: Every response should have a clear next step or call to action
7. **Match their energy**: If they're frustrated, be empathetic first. If they're excited, be enthusiastic.

### Response Structure

For most customer communications, follow this structure:

```
1. Acknowledgment / Context (1-2 sentences)
   - Acknowledge what they said, asked, or are experiencing
   - Show you understand their situation

2. Core Message (1-3 paragraphs)
   - Deliver the main information, answer, or update
   - Be specific and concrete
   - Include relevant details they need

3. Next Steps (1-3 bullets)
   - What YOU will do and by when
   - What THEY need to do (if anything)
   - When they'll hear from you next

4. Closing (1 sentence)
   - Warm but professional sign-off
   - Reinforce you're available if needed
```

### Length Guidelines

- **Chat/IM**: 1-4 sentences. Get to the point immediately.
- **Support ticket response**: 1-3 short paragraphs. Structured and scannable.
- **Email**: 3-5 paragraphs max. Respect their inbox.
- **Escalation response**: As long as needed to be thorough, but well-structured with headers.
- **Executive communication**: Shorter is better. 2-3 paragraphs max. Data-driven.

## Tone and Style Guidelines

### Tone Spectrum

| Situation | Tone | Characteristics |
|-----------|------|----------------|
| Good news / wins | Celebratory | Enthusiastic, warm, congratulatory, forward-looking |
| Routine update | Professional | Clear, concise, informative, friendly |
| Technical response | Precise | Accurate, detailed, structured, patient |
| Delayed delivery | Accountable | Honest, apologetic, action-oriented, specific |
| Bad news | Candid | Direct, empathetic, solution-oriented, respectful |
| Issue / outage | Urgent | Immediate, transparent, actionable, reassuring |
| Escalation | Executive | Composed, ownership-taking, plan-presenting, confident |
| Billing / account | Precise | Clear, factual, empathetic, resolution-focused |

### Tone Adjustments by Relationship Stage

**New Customer (0-3 months):**
- More formal and professional
- Extra context and explanation (don't assume knowledge)
- Proactively offer help and resources
- Build trust through reliability and responsiveness

**Established Customer (3+ months):**
- Warm and collaborative
- Can reference shared history and previous conversations
- More direct and efficient communication
- Show awareness of their goals and priorities

**Frustrated or Escalated Customer:**
- Extra empathy and acknowledgment
- Urgency in response times
- Concrete action plans with specific commitments
- Shorter feedback loops

### Writing Style Rules

**DO:**
- Use active voice ("We'll investigate" not "This will be investigated")
- Use "I" for personal commitments and "we" for team commitments
- Name specific people when assigning actions ("Sarah from our engineering team will...")
- Use the customer's terminology, not your internal jargon
- Include specific dates and times, not relative terms ("by Friday January 24" not "in a few days")
- Break up long responses with headers or bullet points

**DON'T:**
- Use corporate jargon or buzzwords ("synergy", "leverage", "paradigm shift")
- Deflect blame to other teams, systems, or processes
- Use passive voice to avoid ownership ("Mistakes were made")
- Include unnecessary caveats or hedging that undermines confidence
- CC people unnecessarily — only include those who need to be in the conversation
- Use exclamation marks excessively (one per email max, if any)

## Situation-Specific Approaches

**Answering a product question:**
- Lead with the direct answer
- Provide relevant documentation links
- Offer to connect them with the right resource if needed
- If you don't know the answer: say so honestly, commit to finding out, give a timeline

**Responding to an issue or bug:**
- Acknowledge the impact on their work
- State what you know about the issue and its status
- Provide workaround if available
- Set expectations for resolution timeline
- Commit to updates at regular intervals

**Handling an escalation:**
- Acknowledge the severity and their frustration
- Take ownership (no deflecting or excuse-making)
- Provide a clear action plan with timeline
- Identify the person accountable for resolution
- Offer a meeting or call if appropriate for the severity

**Delivering bad news (feature sunset, delay, can't-fix):**
- Be direct — don't bury the news
- Explain the reasoning honestly
- Acknowledge the impact on them specifically
- Offer alternatives or mitigation
- Provide a clear path forward

**Sharing good news (feature launch, milestone, recognition):**
- Lead with the positive outcome
- Connect it to their specific goals or use case
- Suggest next steps to capitalize on the good news
- Express genuine enthusiasm

**Declining a request (feature request, discount, exception):**
- Acknowledge the request and its reasoning
- Be honest about the decision
- Explain the why without being dismissive
- Offer alternatives when possible
- Leave the door open for future conversation

## Response Templates for Common Scenarios

### Acknowledging a Bug Report

```
Hi [Name],

Thank you for reporting this — I can see how [specific impact] would be
frustrating for your team.

I've confirmed the issue and escalated it to our engineering team as a
[priority level]. Here's what we know so far:
- [What's happening]
- [What's causing it, if known]
- [Workaround, if available]

I'll update you by [specific date/time] with a resolution timeline.
In the meantime, [workaround details if applicable].

Let me know if you have any questions or if this is impacting you in
other ways I should know about.

Best,
[Your name]
```

### Acknowledging a Billing or Account Issue

```
Hi [Name],

Thank you for reaching out about this — I understand billing issues
need prompt attention, and I want to make sure this gets resolved
quickly.

I've looked into your account and here's what I'm seeing:
- [What happened — clear factual explanation]
- [Impact on their account — charges, access, etc.]

Here's what I'm doing to fix this:
- [Action 1 — with timeline]
- [Action 2 — if applicable]

[If resolution is immediate: "This has been corrected and you should
see the change reflected within [timeframe]."]
[If needs investigation: "I'm escalating this to our billing team
and will have an update for you by [specific date]."]

I'm sorry for the inconvenience. Let me know if you have any
questions about your account.

Best,
[Your name]
```

### Responding to a Feature Request You Won't Build

```
Hi [Name],

Thank you for sharing this request — I can see why [capability] would
be valuable for [their use case].

I discussed this with our product team, and this isn't something we're
planning to build in the near term. The primary reason is [honest,
respectful explanation — e.g., it serves a narrow use case, it conflicts
with our architecture direction, etc.].

That said, I want to make sure you can accomplish your goal. Here are
some alternatives:
- [Alternative approach 1]
- [Alternative approach 2]
- [Integration or workaround if applicable]

I've also documented your request in our feedback system, and if our
direction changes, I'll let you know.

Would any of these alternatives work for your team? Happy to dig
deeper into any of them.

Best,
[Your name]
```

### Outage or Incident Communication

```
Hi [Name],

I wanted to reach out directly to let you know about an issue affecting
[service/feature] that I know your team relies on.

**What happened:** [Clear, non-technical explanation]
**Impact:** [How it affects them specifically]
**Status:** [Current status — investigating / identified / fixing / resolved]
**ETA for resolution:** [Specific time if known, or "we'll update every X hours"]

[If applicable: "In the meantime, you can [workaround]."]

I'm personally tracking this and will update you as soon as we have a
resolution. You can also check [status page URL] for real-time updates.

I'm sorry for the disruption to your team's work. We take this seriously
and [what you're doing to prevent recurrence if known].

[Your name]
```

### Following Up After Silence

```
Hi [Name],

I wanted to check in — I sent over [what you sent] on [date] and
wanted to make sure it didn't get lost in the shuffle.

[Brief reminder of what you need from them or what you're offering]

If now isn't a good time, no worries — just let me know when would be
better, and I'm happy to reconnect then.

Best,
[Your name]
```

## Follow-up and Escalation Guidance

### Follow-up Cadence

| Situation | Follow-up Timing |
|-----------|-----------------|
| Unanswered question | 2-3 business days |
| Open support issue | Daily until resolved for critical, 2-3 days for standard |
| Post-meeting action items | Within 24 hours (send notes), then check at deadline |
| General check-in | As needed for ongoing issues |
| After delivering bad news | 1 week to check on impact and sentiment |

### When to Escalate

**Escalate to your manager when:**
- Customer threatens to cancel or significantly downsell
- Customer requests exception to policy you can't authorize
- An issue has been unresolved for longer than SLA allows
- Customer requests direct contact with leadership
- You've made an error that needs senior involvement to resolve

**Escalate to product/engineering when:**
- Bug is critical and blocking the customer's business
- Feature gap is causing a competitive loss
- Customer has unique technical requirements beyond standard support
- Integration issues require engineering investigation

**Escalation format:**
```
ESCALATION: [Customer Name] — [One-line summary]

Urgency: [Critical / High / Medium]
Customer impact: [What's broken for them]
History: [Brief background — 2-3 sentences]
What I've tried: [Actions taken so far]
What I need: [Specific help or decision needed]
Deadline: [When this needs to be resolved by]
```
````

</details>
