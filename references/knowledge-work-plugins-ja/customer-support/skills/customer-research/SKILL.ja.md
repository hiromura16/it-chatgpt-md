# 顧客の状況を調べる

[総合目次](../../../README.md) ｜ [顧客サポート](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/skills/customer-research/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`customer-support/skills/customer-research/SKILL.md`

## 定義情報

- 登録名　`customer-research`
- 用途　顧客質問や情報源のアトリビューションでトピックに関するマルチソースの研究。 顧客が、バグが以前に報告されているかどうかを調べる必要がある何かを尋ねるときに使用し、以前に特定のアカウントに何を伝えたか、応答を草案する前に背景を収集する。
- 引数の例　"<question or topic>"


# /customer-research

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

顧客質問、製品トピック、またはアカウント関連の問い合わせに関する多元的研究。 明確なアトリビューションと自信のスコアリングで利用可能なすべてのソースから検索を合成します。

## 使い方

``````text
/customer-research <question or topic>
``````

## 作業の流れ

### 1. 調査依頼を申し込む

どのような研究が必要かを特定します。
- **顧客質問** : 回答が必要なお客様(例えば「オクタ社と商品サポートサービス」)
- **課題調査** : 報告された問題の背景(例:「このバグは前に報告されているのか?既知の回避策とは?」)
- **口座のコンテキスト** : 特定の顧客との履歴(例えば、「この質問をしたのは、アッメ株式会社に通じたの?」)
- **トピック研究** : 支援業務に関する全般的トピック(例:「Webhookの試行ロジックのベストプラクティス」)

検索する前に、実際に見つけようとしているものを明らかにします。
- 正解でこの事実上の質問ですか?
- 複数の視点が必要なコンテキスト質問ですか?
- スコープがまだ定義されているという、この探索的な質問ですか?
- 回答(社内チーム、顧客、リーダーシップ)のオーディエンスは誰ですか?

### 2. 利用可能なソースを検索する

ソース層を下から体系的に検索し、接続されているものに対応します。最初の結果では停止しないでください。ソース全体でクロスリファレンスします。

**層 1 — 正式の内部ソース(最も自信が高い):**
- ~~knowledge ベース(接続されている場合):製品ドキュメント、ランブック、FAQ、ポリシー文書
- ~~cloud 保管:内部文書、仕様、ガイド、過去の研究
- 製品ロードマップ(内部面):機能のタイムライン、優先順位

**層2 — 組織的コンテキスト:**
- ~~CRM メモ:アカウントのメモ、アクティビティ履歴、前の回答、機会の詳細
- ~~support プラットフォーム(接続されている場合):前の解像度、既知の問題、回避策
- 会議ノート:前の議論、決定、約束

**層 3 — チームコミュニケーション:**
- ~~chat : 関連するチャンネルのトピックを検索します。チームメイトが議論されているか、または前にこれを回答したかどうかを確認してください
- ~~email:このトピックに関する以前の対応を検索
- カレンダーノート:議題とポストミーティングノート

**層 4 — 外部ソース:**
- Web検索: 公式ドキュメント、ブログ投稿、コミュニティフォーラム
- 公共の知識ベース、ヘルプセンター、リリースノート
- サードパーティのドキュメント:統合パートナー、補完ツール

**層5 — 推論またはアナログ(直接ソースが応答を収まらないときの使用):**
- 同様の状況: 同様の質問が以前に処理された方法
- 類似顧客: 比較可能なアカウントのために働いたもの
- 一般的なベストプラクティス:業界標準と規範

### 3. シンテサイズ検索

構造化された研究の簡略化にコンパイル結果:

``````text
## 研究: [質問/トピック]

### 回答:
[質問に答えて、直接回答をクリアして、下線でリード]

**自信:** [ハイ/中/ロー]
[自信レベルを駆動するものを説明します]

### 主要ファインディング

**[ソース1]から:**
- [詳細を記入]
- [詳細を記入]

**[ソース2]から:**
- [詳細を記入]

### コンテキストとニュアンス
[重要な洞窟、エッジケース、または追加のコンテキスト]

### ソース
1. [ソース名/リンク] — [貢献したもの]
2. [ソース名/リンク] — [貢献したもの]
3. [ソース名/リンク] — [貢献したもの]

### ギャップと不明
- 【確認できないもの】
- 【被験者から検証が必要なのは何か】

### 次のステップをおすすめ
- 【回答がお客様へお越しになる場合のアクション】
- [さらなる研究が必要である場合のアクション]
- 【必要であれば検証相談窓口】
``````

### 4. ハンドルの不十分な源

接続されたソースの収穫結果がない場合:

- トピックに関するWebリサーチを実行します
- ユーザに内部のコンテキストを要求する:
  - 「接続されたソースでこれを見つけることができませんでした。このことについて内部のドキュメントや知識ベースの記事はありますか?
  - 「このトピックについて話し合ったチームですか? どの~~chatチャンネルでチェックすべきか?」
  - 「答えを知った問題の専門家はありますか?
- 制限について透明にして下さい:
  - 「この回答は、Webリサーチのみに基づいており、お客様と共有する前に社内の文書に反して確認してください。」
  - 「答えは、許さないが、権威ある内部ソースから確認できない」

### 5. 顧客対応の検討

調査が顧客の質問に答えることである場合:

- 回答が製品ロードマップ、価格設定、法的、またはレビューが必要なセキュリティトピックを含む場合のフラグ
- 以前に伝えられたものとは異なる場合に回答が異なる場合に注意
- 顧客対応の適切な洞窟を提案
- 顧客対応を草案化してもらえる「これらの結果をもとに、お客様に対する回答を草案化したい」

### 6. 知識の捕獲

調査が終わったら、知識を捕獲することを提案して下さい:

- 「将来的には、これらの発見をあなたの知識ベースに保存してほしい」
- 「この研究に基づいてFAQエントリを作成するために私を置くか?」
- 「これはドキュメントの価値があるかもしれません。ランブックのエントリを書かなければならないのか」

これにより、組織の知識を築き、チーム全体で重複した研究の努力を削減できます。

---

## ソース優先順位付けと自信

### ソース層による自信

| ティアー | ソースタイプ | 自信の秘境 | 補足 |
|------|-------------|------------|-------|
| 1 | 正式な内部文書、KB、ポリシー | **グレード** | 明確に発信されていない限りの信頼 - チェック日付 |
| 2 | CRM, サポートチケット, 会議ノート | **中高** | 主観的または不完全であるかもしれない |
| 3 | チャット、メール、カレンダーのメモ | **メディス** | 情報源は、コンテキストやスペクティブから抜け出す可能性があります。 |
| 4 | ウェブ、フォーラム、サードパーティのドキュメント | **低い媒体** | 特定の状況を反映しない |
| 5 | 推論、アナログ、ベストプラクティス | **低いです** | 明らかに、不本意のフラグ |

### 機密レベル

常に自信レベルを割り当て、伝達します。

**高い機密性:**
- 正式な文書や権限のソースで確認された回答
- 複数のソースは同じ答えを腐食させます
- 情報は現在の(合理的な時間枠内で検証)
- 「これは[ソース]に基づいて正確であると確信しています。」

**中型の一貫性:**
- 情報源(チャット、メール)で見つかった回答が公式のドキュメントではなく
- 腐食のない単一ソース
- 情報は少し古いが、それでも有効である可能性があります
- 「[source] に基づいて、このケースはそのままに見えますが、[team/person] で確認することをお勧めします。」

**低い機密:**
- 回答は関連情報から不当に受けられます
- ソースは、または潜在的な信頼できない
- 情報源を横断する矛盾
- 「私は決定的な答えを見つけることができませんでした。 [コンテキスト] に基づいて、私の最高の評価は [answer] ですが、これは顧客と共有する前に検証する必要があります。」

**決定できない:**
- いかなる情報も、その情報源に見つかりません。
- 質問は、ソースで使用できない専門知識を必要としています
- 「これについて情報が見つからなかった。 決定的な答えのために[提案された専門家/チーム]に手を差し伸べるのがおすすめです」

### 取引の矛盾

ソースが不一致するとき:
1. 矛盾が明示的に注目してください
2. どのソースがより権威的であるか、またはより最近あるかを識別します
3. コンテキストで両方の視点を提示
4. 矛盾を解決する方法を推薦して下さい
5. お客様がお越しの場合:最も保守的/慎重な回答を解決するまで使用してください。

## Escalate対. 直接応答する時

### 回答は、直接次の場合に応答します。
- 公式の文書は、質問を明らかにする
- 複数の信頼できるソースが答えを腐食させます
- 質問は事実上、非敏感です
- 回答は約束、タイムライン、または価格設定を含まない
- 確認済みの精度で同様の質問に答えました

### いつエスカレートするか、検証するか:
- 回答は、製品ロードマップの約束やタイムラインを含みます
- 契約条件、契約固有の質問
- 問題のセキュリティ、コンプライアンス、データ処理
- 回答は、優先的に設定したり、期待を生むことができます
- 情報源の矛盾情報を発見しました
- 質問は特定の顧客の注文の構成を伴います
- 回答には、あなたが持っていない専門的専門知識が必要です
- 顧客が危険で、間違った答えは状況を悪化させる可能性があります

### エスカレーション・パス:
1. **主題の専門家** : 技術的またはドメイン固有の質問
2. **取扱製品** : ロードマップ、機能、または機能に関する質問
3. **Legal/compliance** : 規約、プライバシー、セキュリティ、規制に関する質問
4. **Billing/finance** : 価格、請求書、または支払い関連の質問のため
5. **エンジニアリング** : カスタム設定、バグ、またはテクニカルルートの原因の場合
6. **リーダーシップ** : 戦略的決定、例外、または高い利息状況の場合

## チームナレッジベースに関する研究文書

研究開発を完成させ、未来の活用のための知識を捕獲して下さい。

### 文書のとき:
- 質問が来る前に、または、おそらく再び
- 研究は、コンパイルに大きな努力を払っていました
- 複数のソースを合成するために必要な回答
- 答えは、共通の誤解を修正します
- 答えは、間違った取得が容易であるニュアンスを含みます

### ドキュメントのフォーマット:
``````text
## [アンケート・トピック]

**最終確認:** [日時]
**自信:** [レベル]

### 回答:
[クリア、直接回答]

### 詳細
[詳細、文脈、ニュアンスのサポート]

### ソース
[この情報から来たのは、]

### 関連する質問
【その他ご質問は、回答にお答えする場合がございます。】

### レビューノート
[再検証を行うと、この回答を変更できる可能性があります]
``````

### 知識基礎衛生学:
- 日産スタンプ全エントリー
- 特定の製品バージョンや機能を参照するフラグエントリ
- 四半期ごとのエントリーのレビューと更新
- もはや関連しないアーカイブエントリ
- 検索性のためのタグエントリ(トピック、製品領域、顧客セグメント別)

---

<details>
<summary>原文を開く</summary>

````text
---
name: customer-research
description: Multi-source research on a customer question or topic with source attribution. Use when a customer asks something you need to look up, investigating whether a bug has been reported before, checking what was previously told to a specific account, or gathering background before drafting a response.
argument-hint: "<question or topic>"
---

# /customer-research

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Multi-source research on a customer question, product topic, or account-related inquiry. Synthesizes findings from all available sources with clear attribution and confidence scoring.

## Usage

```
/customer-research <question or topic>
```

## Workflow

### 1. Parse the Research Request

Identify what type of research is needed:
- **Customer question**: Something a customer has asked that needs an answer (e.g., "Does our product support SSO with Okta?")
- **Issue investigation**: Background on a reported problem (e.g., "Has this bug been reported before? What's the known workaround?")
- **Account context**: History with a specific customer (e.g., "What did we tell Acme Corp last time they asked about this?")
- **Topic research**: General topic relevant to support work (e.g., "Best practices for webhook retry logic")

Before searching, clarify what you're actually trying to find:
- Is this a factual question with a definitive answer?
- Is this a contextual question requiring multiple perspectives?
- Is this an exploratory question where the scope is still being defined?
- Who is the audience for the answer (internal team, customer, leadership)?

### 2. Search Available Sources

Search systematically through the source tiers below, adapting to what is connected. Don't stop at the first result — cross-reference across sources.

**Tier 1 — Official Internal Sources (highest confidence):**
- ~~knowledge base (if connected): product docs, runbooks, FAQs, policy documents
- ~~cloud storage: internal documents, specs, guides, past research
- Product roadmap (internal-facing): feature timelines, priorities

**Tier 2 — Organizational Context:**
- ~~CRM notes: account notes, activity history, previous answers, opportunity details
- ~~support platform (if connected): previous resolutions, known issues, workarounds
- Meeting notes: previous discussions, decisions, commitments

**Tier 3 — Team Communications:**
- ~~chat: search for the topic in relevant channels; check if teammates have discussed or answered this before
- ~~email: search for previous correspondence on this topic
- Calendar notes: meeting agendas and post-meeting notes

**Tier 4 — External Sources:**
- Web search: official documentation, blog posts, community forums
- Public knowledge bases, help centers, release notes
- Third-party documentation: integration partners, complementary tools

**Tier 5 — Inferred or Analogical (use when direct sources don't yield answers):**
- Similar situations: how similar questions were handled before
- Analogous customers: what worked for comparable accounts
- General best practices: industry standards and norms

### 3. Synthesize Findings

Compile results into a structured research brief:

```
## Research: [Question/Topic]

### Answer
[Clear, direct answer to the question — lead with the bottom line]

**Confidence:** [High / Medium / Low]
[Explain what drives the confidence level]

### Key Findings

**From [Source 1]:**
- [Finding with specific detail]
- [Finding with specific detail]

**From [Source 2]:**
- [Finding with specific detail]

### Context & Nuance
[Any caveats, edge cases, or additional context that matters]

### Sources
1. [Source name/link] — [what it contributed]
2. [Source name/link] — [what it contributed]
3. [Source name/link] — [what it contributed]

### Gaps & Unknowns
- [What couldn't be confirmed]
- [What might need verification from a subject matter expert]

### Recommended Next Steps
- [Action if the answer needs to go to a customer]
- [Action if further research is needed]
- [Who to consult for verification if needed]
```

### 4. Handle Insufficient Sources

If no connected sources yield results:

- Perform web research on the topic
- Ask the user for internal context:
  - "I couldn't find this in connected sources. Do you have internal docs or knowledge base articles about this?"
  - "Has your team discussed this topic before? Any ~~chat channels I should check?"
  - "Is there a subject matter expert who would know the answer?"
- Be transparent about limitations:
  - "This answer is based on web research only — please verify against your internal documentation before sharing with the customer."
  - "I found a possible answer but couldn't confirm it from an authoritative internal source."

### 5. Customer-Facing Considerations

If the research is to answer a customer question:

- Flag if the answer involves product roadmap, pricing, legal, or security topics that may need review
- Note if the answer differs from what may have been communicated previously
- Suggest appropriate caveats for the customer-facing response
- Offer to draft the customer response: "Want me to draft a response to the customer based on these findings?"

### 6. Knowledge Capture

After research is complete, suggest capturing the knowledge:

- "Should I save these findings to your knowledge base for future reference?"
- "Want me to create a FAQ entry based on this research?"
- "This might be worth documenting — should I draft a runbook entry?"

This helps build institutional knowledge and reduces duplicate research effort across the team.

---

## Source Prioritization and Confidence

### Confidence by Source Tier

| Tier | Source Type | Confidence | Notes |
|------|-------------|------------|-------|
| 1 | Official internal docs, KB, policies | **High** | Trust unless clearly outdated — check dates |
| 2 | CRM, support tickets, meeting notes | **Medium-High** | May be subjective or incomplete |
| 3 | Chat, email, calendar notes | **Medium** | Informal, may be out of context or speculative |
| 4 | Web, forums, third-party docs | **Low-Medium** | May not reflect your specific situation |
| 5 | Inference, analogies, best practices | **Low** | Clearly flag as inference, not fact |

### Confidence Levels

Always assign and communicate a confidence level:

**High Confidence:**
- Answer confirmed by official documentation or authoritative source
- Multiple sources corroborate the same answer
- Information is current (verified within a reasonable timeframe)
- "I'm confident this is accurate based on [source]."

**Medium Confidence:**
- Answer found in informal sources (chat, email) but not official docs
- Single source without corroboration
- Information may be slightly outdated but likely still valid
- "Based on [source], this appears to be the case, but I'd recommend confirming with [team/person]."

**Low Confidence:**
- Answer is inferred from related information
- Sources are outdated or potentially unreliable
- Contradictory information found across sources
- "I wasn't able to find a definitive answer. Based on [context], my best assessment is [answer], but this should be verified before sharing with the customer."

**Unable to Determine:**
- No relevant information found in any source
- Question requires specialized knowledge not available in sources
- "I couldn't find information about this. I recommend reaching out to [suggested expert/team] for a definitive answer."

### Handling Contradictions

When sources disagree:
1. Note the contradiction explicitly
2. Identify which source is more authoritative or more recent
3. Present both perspectives with context
4. Recommend how to resolve the discrepancy
5. If going to a customer: use the most conservative/cautious answer until resolved

## When to Escalate vs. Answer Directly

### Answer Directly When:
- Official documentation clearly addresses the question
- Multiple reliable sources corroborate the answer
- The question is factual and non-sensitive
- The answer doesn't involve commitments, timelines, or pricing
- You've answered similar questions before with confirmed accuracy

### Escalate or Verify When:
- The answer involves product roadmap commitments or timelines
- Pricing, legal terms, or contract-specific questions
- Security, compliance, or data handling questions
- The answer could set a precedent or create expectations
- You found contradictory information in sources
- The question involves a specific customer's custom configuration
- The answer requires specialized expertise you don't have
- The customer is at risk and the wrong answer could exacerbate the situation

### Escalation Path:
1. **Subject matter expert**: For technical or domain-specific questions
2. **Product team**: For roadmap, feature, or capability questions
3. **Legal/compliance**: For terms, privacy, security, or regulatory questions
4. **Billing/finance**: For pricing, invoice, or payment-related questions
5. **Engineering**: For custom configurations, bugs, or technical root causes
6. **Leadership**: For strategic decisions, exceptions, or high-stakes situations

## Research Documentation for Team Knowledge Base

After completing research, capture the knowledge for future use.

### When to Document:
- Question has come up before or likely will again
- Research took significant effort to compile
- Answer required synthesizing multiple sources
- Answer corrects a common misunderstanding
- Answer involves nuance that's easy to get wrong

### Documentation Format:
```
## [Question/Topic]

**Last Verified:** [date]
**Confidence:** [level]

### Answer
[Clear, direct answer]

### Details
[Supporting detail, context, and nuance]

### Sources
[Where this information came from]

### Related Questions
[Other questions this might help answer]

### Review Notes
[When to re-verify, what might change this answer]
```

### Knowledge Base Hygiene:
- Date-stamp all entries
- Flag entries that reference specific product versions or features
- Review and update entries quarterly
- Archive entries that are no longer relevant
- Tag entries for searchability (by topic, product area, customer segment)
````

</details>
