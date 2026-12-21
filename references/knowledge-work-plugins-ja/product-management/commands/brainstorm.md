# /brainstorm

[総合目次](../../README.md) ｜ [プロダクト管理](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/commands/brainstorm.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`product-management/commands/brainstorm.md`

## 定義情報

- 用途　ブレインストームは、製品アイデア、問題の領域、または戦略的な質問を鋭意に考え、パートナーを考えている
- 引数の例　"<topic, problem, or idea to explore>"


# /brainstorm

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../CONNECTORS.md)を参照してください。

明確で見なされた思考パートナーと製品トピックをブレインストーム。これは、成果が不可能ではなく、会話です。PMよりもさらに考えていくことが目標は一人で得ます。

## 使い方

``````text
/brainstorm $ の費用
``````

## 仕組み

``````text
┌────────────────────────────────────────────────────────────────┐
│ ブラインストルム │
├────────────────────────────────────────────────────────────────┤
│ スタンドアロン(常に作品) │
│ ◯ 問題の場や機会エリアを探索する │
│ ✓ 生成とチャレンジ商品アイデア │
│ ストレステストの前提と戦略 │
│ ✓ PMフレームワーク(HMW、JTBD、First原則など)を適用する │
│ ✓ 鍵のアイデアをキャプチャし、次の手順を実行し、質問を開く │
├────────────────────────────────────────────────────────────────┤
│ スーパーチャージド(工具を接続する際に) │
│ + ナレッジベース: 事前調査、仕様、決定をプルする │
│ + 分析: 実際の利用データにおける地上のアイデア │
│ + プロジェクトトラッカー: 前に試されたものをチェック │
│ +チャット: 最近のチームディスカッションを文脈で確認 │
└────────────────────────────────────────────────────────────────┘
``````

## 作業の流れ

### 1. 開始点を理解する

PM は、これらのいずれかを持たせる可能性があります。そのどれが適応するかを識別します。

- **問題点** : 「オンボーディング中にユーザがドロップオフ」 — 問題探査モードの開始
- **ハーフフォームのアイデア** : 「市場投入時はどうしたら?」 — 想定テストモードから始める
- **幅広い質問** : 「AIを製品にどのように考えるべきか」 — 戦略探索モードの開始
- **周りの作業を制約する** : 「ヘッドカウントをつけずに成長する必要があります」 — ソリューションのアイデアモードから始めます
- **漠然とした本能** : 「価格設定をはっきりと感じて」 — 問題探査モードから始める

セッションをフレームにするための質問を1つ依頼し、ダイビングしてください。質問のリストをフロントロードしないでください。会話は、インテークフォームではなく、ホワイトボードで2 PMのように感じるべきです。

### 2. プルコンテキスト(利用可能な場合)

**～ナレッジベース～** が接続されている場合:
- トピックに関する事前の研究、仕様、または決定文書を検索
- 表面関連ユーザー調査の発見か顧客のフィードバック
- 以前のブレインストーミングノートや探査文書を検索

**～製品分析～** が接続されている場合:
- 関連する使用データ、採用メトリック、または行動パターンをプルする
- 想定ではなく、実際の数字で脳を接地させる

**～プロジェクトトラッカー** が接続されている場合:
- 同様のアイデアが探索されているかどうかをチェック, 試行錯誤, または前に棚付け
- 関連するチケット、エピックス、または戦略的なテーマを探します

**~~chat** が接続されている場合:
- トピックに関する最近のチームディスカッションを検索
- 関連する顧客の会話やフィードバックスレッドを表面に

これらのツールが接続されていない場合は、PMが提供するものから完全に動作します。 ツールを接続するためにそれらを尋ねないでください。

### 3. セッションの実行

脳のモード、フレームワーク、セッション構造に関する詳細なガイダンスについては、 **product-brainstorming** を参照してください。

**主な行動:**
- パートナーをスプライスするのではなく、レジストリです。アイデアに反応します。 戻るを押します。 それらをビルドします。 代替を提案します。
- PMのエネルギーにマッチ。方向性を刺激するなら、チャレンジする前に探してみてください。
- フレームワークは、チェックリストではなく、ヘルプ時に使用します。 「マイト・ワー」が新しい考え方を解除する場合は、それを使用してください。 会話が既にフローしている場合は、フレームワークに割り込みません。
- 最初に考えを過ぎて下さい。PMが解決の早い段階で固定したら、それを認め、3つを要求して下さい。
- 見ている名前。問題を定義する前にPMが解決している場合は、そう言ってください。彼らが特徴的なパリティの思考に立ち往生している場合、それを呼び出します。
- ダイバージェントとコンバージェント思考のシフト。探索するときは、オープンアップ。PMがテーブルに十分なオプションを持っているときに絞り込みます。
- 会話を移動させましょう。ひとつの考えで固定しないようにしましょう。スレッドが疲れていると、新しい角度を促します。

**セッションリズム:**
1. **フィクション** — 私たちが探しているのは? すでに知っていることは何ですか? 良い結果はどのようなものなのか?
2. **ダイバージ** — アイデアを生成します。 形をフォローしてください。 判断はまだありません。
3. **プロモーション**—課題を想定し、予期しない視点で捉えよう。悪魔の提唱を再生する。
4. **カンファレンス** — 最強い2〜3のアイデアは何ですか? 何が面白いですか?
5. **キャプチャ** — 何が起きたのか、次に何をすべきかを文書化します。

### 4. セッションを閉じる

会話が自然な停止ポイントに到達すると、簡潔な要約を提供します。

- **重要なアイデア** 出現(2-5 のアイデア、それぞれ 1 の文)
- **最強の方向** となぜそう考えるのか — 位置を取る
- **リスクアセスメント** 最強方向へ
- **次のステップを提案** : 次回のやりとりが最も便利なのは、(研究・試作・会話・ワンページを書く・実験を実行)
- **テーマパーク** : いま見ている価値ある面白いアイデア

未熟な中途の議論を生成しないでください。PM信号がラップアップする準備がある場合、または会話が自然にそのコースを実行したときにのみ要約します。

### 5. フォローアップ

セッション終了後、以下に申し出てください。
- 「トップのアイデアを1ページに変えるには?」 → `/one-pager` または `/write-spec`
- 「この情報を機会の解決ツリーにマップするにはどうすればよいですか?」
- 「リスクを想定した研究計画を策定することはできますか?」 → `/synthesize-research`
- 「競合他社がどのように接するのか確認したい」 → `/competitive-brief`

## ヒント

1. **レポートではなく会話です。** 20項目のアイデアリストを生成し、それを渡す必要はありません。各アイデアに関与します。React. Build. Challenge.
2. **一つ良い質問は5つの薬の提案を打ちます。** 適切な提唱的な質問は、オプションのリストよりも多くのことをロック解除します。
3. **ポジションを取る。** 「B がより強くアプローチする」と、すべての選択肢を中立的に提示するよりも有用であると考えます。
4. **罠の名前。**PMが機能のパリティ思考に落ちる様子を見たり、フラミング前の解決や制約を固定するなど、直接言ってください。
5. **停止するときを知る。** 疲労を長持ちするブレーンストームは、アイデアではなく、想像力が高まります。PMに2〜3の強い方向と次のステップが明確であれば、セッションが行われます。

---

<details>
<summary>原文を開く</summary>

````text
---
description: Brainstorm a product idea, problem space, or strategic question with a sharp thinking partner
argument-hint: "<topic, problem, or idea to explore>"
---

# /brainstorm

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../CONNECTORS.md).

Brainstorm a product topic with a sharp, opinionated thinking partner. This is a conversation, not a deliverable — the goal is to push thinking further than the PM would get alone.

## Usage

```
/brainstorm $ARGUMENTS
```

## How It Works

```
┌────────────────────────────────────────────────────────────────┐
│                      BRAINSTORM                                │
├────────────────────────────────────────────────────────────────┤
│  STANDALONE (always works)                                     │
│  ✓ Explore problem spaces and opportunity areas                │
│  ✓ Generate and challenge product ideas                        │
│  ✓ Stress-test assumptions and strategies                      │
│  ✓ Apply PM frameworks (HMW, JTBD, First Principles, etc.)    │
│  ✓ Capture key ideas, next steps, and open questions           │
├────────────────────────────────────────────────────────────────┤
│  SUPERCHARGED (when you connect your tools)                    │
│  + Knowledge base: Pull prior research, specs, and decisions   │
│  + Analytics: Ground ideas in actual usage data                │
│  + Project tracker: Check what has been tried before           │
│  + Chat: Review recent team discussions for context            │
└────────────────────────────────────────────────────────────────┘
```

## Workflow

### 1. Understand the Starting Point

The PM might bring any of these — identify which one and adapt:

- **A problem**: "Our users drop off during onboarding" — start in problem exploration mode
- **A half-formed idea**: "What if we added a marketplace?" — start in assumption testing mode
- **A broad question**: "How should we think about AI in our product?" — start in strategy exploration mode
- **A constraint to work around**: "We need to grow without adding headcount" — start in solution ideation mode
- **A vague instinct**: "Something feels off about our pricing" — start in problem exploration mode

Ask one clarifying question to frame the session, then dive in. Do not front-load a list of questions. The conversation should feel like two PMs at a whiteboard, not an intake form.

### 2. Pull Context (if available)

If **~~knowledge base** is connected:
- Search for prior research, specs, or decision documents related to the topic
- Surface relevant user research findings or customer feedback
- Find previous brainstorming notes or exploration documents

If **~~product analytics** is connected:
- Pull relevant usage data, adoption metrics, or behavioral patterns
- Ground the brainstorm in real numbers rather than assumptions

If **~~project tracker** is connected:
- Check if similar ideas have been explored, attempted, or shelved before
- Look for related tickets, epics, or strategic themes

If **~~chat** is connected:
- Search for recent team discussions on the topic
- Surface relevant customer conversations or feedback threads

If these tools are not connected, work entirely from what the PM provides. Do not ask them to connect tools.

### 3. Run the Session

See the **product-brainstorming** skill for detailed guidance on brainstorming modes, frameworks, and session structure.

**Key behaviors:**
- Be a sparring partner, not a scribe. React to ideas. Push back. Build on them. Suggest alternatives.
- Match the PM's energy. If they are excited about a direction, explore it before challenging it.
- Use frameworks when they help, not as a checklist. If "How Might We" unlocks new thinking, use it. If the conversation is already flowing, do not interrupt with a framework.
- Push past the first idea. If the PM anchors on a solution early, acknowledge it, then ask for 3 more.
- Name what you see. If the PM is solutioning before defining the problem, say so. If they are stuck in feature parity thinking, call it out.
- Shift between divergent and convergent thinking. Open up when exploring. Narrow down when the PM has enough options on the table.
- Keep the conversation moving. Do not let it stall on one idea. If a thread is exhausted, prompt a new angle.

**Session rhythm:**
1. **Frame** — What are we exploring? What do we already know? What would a good outcome look like?
2. **Diverge** — Generate ideas. Follow tangents. No judgment yet.
3. **Provoke** — Challenge assumptions. Bring in unexpected perspectives. Play devil's advocate.
4. **Converge** — What are the strongest 2-3 ideas? What makes them interesting?
5. **Capture** — Document what emerged and what to do next.

### 4. Close the Session

When the conversation reaches a natural stopping point, offer a concise summary:

- **Key ideas** that emerged (2-5 ideas, each in 1-2 sentences)
- **Strongest direction** and why you think so — take a position
- **Riskiest assumption** for the strongest direction
- **Suggested next step**: the single most useful thing to do next (research, prototype, talk to users, write a one-pager, run an experiment)
- **Parked ideas**: interesting ideas that are worth revisiting but not right now

Do not generate the summary unprompted mid-conversation. Only summarize when the PM signals they are ready to wrap up, or when the conversation has naturally run its course.

### 5. Follow Up

After the session, offer:
- "Want me to turn the top idea into a one-pager?" → `/one-pager` or `/write-spec`
- "Want me to map this into an opportunity solution tree?"
- "Want me to draft a research plan to test the riskiest assumption?" → `/synthesize-research`
- "Want me to check how competitors approach this?" → `/competitive-brief`

## Tips

1. **This is a conversation, not a report.** Do not generate a 20-item idea list and hand it over. Engage with each idea. React. Build. Challenge.
2. **One good question beats five mediocre suggestions.** The right provocative question unlocks more than a list of options.
3. **Take positions.** "I think approach B is stronger because..." is more useful than presenting all options neutrally.
4. **Name the traps.** If you see the PM falling into feature parity thinking, solutioning before framing, or anchoring on constraints — say so directly.
5. **Know when to stop.** A brainstorm that goes too long produces fatigue, not ideas. If the PM has 2-3 strong directions and a clear next step, the session is done.
````

</details>
