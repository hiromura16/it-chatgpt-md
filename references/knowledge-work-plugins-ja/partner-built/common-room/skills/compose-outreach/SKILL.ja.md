# 初回連絡文を作る

[総合目次](../../../../README.md) ｜ [Common Roomによる顧客調査](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/common-room/skills/compose-outreach/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/common-room/skills/compose-outreach/SKILL.md`

## 定義情報

- 登録名　`compose-outreach`
- 用途　「Common Room シグナルを使用してパーソナライズされた受信メッセージを生成し、売り手が送信したいときに順番に連絡先を登録します。 「接近」のトリガー、 「名前にメールを書き込み」、「[連絡先]のメッセージ、 [続行]の「メール」の「メッセージ」、 「続行」の「これ」の末、 「シーケンスに追加」または「アウトリーチドラフトリクエスト」の「追加」


# 作曲 アウトリーチ

**会社の文脈** とは、ユーザーが販売している会社と、それが(その ICP) に売る人を意味します。ステップがそれを使用したときにのみそれをロードします(フィット、ICP または位置決め)、単なる検索ではありません。 `Me.company` 会社の名前、ドメイン、および要約を与えます。 それが空の場合、組織として会社を調べて、Webを検索します。 どちらのヘルプも、セッションごとに一度ユーザーを尋ねます。

## アウトリーチプロセス

### ステップ1: ターゲットを調べる

対象となる会社や連絡先をCommon Roomから取得:最近の製品活動とエンゲージメント、コミュニティ活動、サードパーティのインテントシグナル(ジョブ投稿、ニュース、資金調達)および関係履歴(プライオコンタクト、会議、メールが開きます)。

ユーザーが人の名前をつけた場合、連絡先を調べます。会社が与えられた場合、タイトル、エンゲージメント、役割による最良の接触を選択します。

オプトアウトした連絡先は、退去されるので、調査、草案作成、または登録することはできません。

### ステップ2:外部のホックのためのWeb検索(CR信号が薄い場合)

Common Room が強い信号を返すとき、それらを使用して Web 検索をスキップします。それらが薄い場合、またはユーザーは外部のホック、検索を求める:
- `"[company name]" funding OR acquisition OR launch OR announcement` — 最後の 30 日間
- `"[contact full name]" "[company name]"` — 最近の記事、インタビュー、投稿、またはトーク

公共および信号変更(成長、新しい役割、新製品、新しい市場)である2週の古い下の好意のホック。

### ステップ3:スパーク(利用可能な場合)

ペルソナ、背景、影響力のある信号の連絡先のスパークサマリー(`sparkSummary`)を読んで、トーンと角度を設定するために使用します。

### ステップ4: 最高のホックを識別して下さい

住民(7〜14日)、特異性(コミュニティの質問や新しい雇用波など、特定の特定の「顧客であることを気付いた」ではなく、「業界動向」ではなく、コミュニティの質問や新しい雇用の波で、そのユーザーの製品がどのようなものにもたらすかに、最も強いホックを1–3選んでください。

### ステップ5:すべての3つのフォーマットを生成します

電子メール、コールスクリプト、およびLinkedInメッセージを最強のホックから書き、明確にラベル付けされた`references/outreach-formats-guide.md` 。インバウンドやコミュニティ信号の温かみのある会話;風邪または執行アウトリーチのより正式。会社コンテキストでは、ユーザーの製品と位置における値橋を接地します。

### ステップ6:あなたの選択を注釈付け

ドラフトの後、2〜4文を追加します。どの信号が使用され、なぜ、任意の仮定と代替角度。

それから提供:「この角度で順番に[名前]を入力したいですか?」

### ステップ7:エンロール(売り手が送信したいとき)

売り手が送信または登録を依頼する場合のみ。未登録は絶対にありません。

1. **連絡が取れる状態をチェックします。** 共通ルームの連絡先IDが必要です。ウェブ検索やプロスペクターからターゲットが来た場合は、まずcommonroom_create_objectで保存してください。
2. **順序を選ぶ。** 参加先リストと commonroom_list_action_destinations (アクション) enroll_in_sequence )。 名前または手順がステップ4からホックに合うものをお勧めします。 プロバイダーが必要とするときにメールボックスを送信するために尋ねてください。 Zoomエンゲージは、デフォルトで売り手として送信します。 シーケンスカテゴリが無効になっている場合は、作業スペース管理者が許可することができます。
3. **メッセージのやり取り** 宛先がRoomieAIプロンプトを使用する場合は、連絡先の草案をcommonroom_get_message_draftsで取得します(通話あたり10までの連絡先)。 それぞれの草案をホックで比較します。 管理者のプロンプトと音声を維持しながら、ホックを動作させる編集を行います。 最後のスニペットを表示し、シーケンスの独自のテンプレート(メール全体ではなく)にRoomieAIスロットを埋めると、その編集は連絡先に滞在し、後方への登録にも使用されます。 宛先に RoomieAI プロンプトがない場合、シーケンスの既存のコンテンツが送信されると、ここで書き出されたメールではなく、このメッセージは送信されます。
4. **参加資格** 1つの承認は、連絡先、シーケンス、送信者、最終スニペットをカバーしています。 commonroom_enroll_in_sequence に contactIds と編集されたメッセージがコールします。 これは、シーケンスのスケジュールで実際のアウトリーチを送ることを言います。
5. **チェック** runId で commonroom_list_action_logs を読み、連絡先の結果を報告します。成功、失敗 (理由あり) または終了。自動再試行しないでください: 繰り返しは新しい実行を開始し、連絡先を 2 回登録できます。売り手が同意した後に、失敗した連絡先のみを再実行するオファー。

10以上の連絡先、または名前の代わりにフィルタ:接触アクションに手を離します。

## 出力形式

``````text
## [氏名・会社名] 到着

### 電子メール

**演題:** [サブジェクトライン]

[メール本文 — 3–5 文]

---

### UX コールスクリプト

**オープニング:**
[線を開く — 会話, 1–2 文]

**価値橋:**
[なぜ今、なぜ電話しているのか—2–3の文章が信号に結び付けられているのか]

**問い合わせ:**
[シングル、低摩擦の質問 — 例、15分 呼び出し、特定の質問]

---

### LinkedIn メッセージ

[300文字未満 暖かみのある、個人的、ピッチなし]

---

### 信号のノート
[2–4 文: シグナルが使用される、なぜ、任意の代替角度]
``````

入学後(ステップ7)、追加:

``````text
### エントリー
**順序:** [name] ([provider])・ **送信者:** [mailbox]
**なぜこのシーケンス:** [1つの文をホックに縛ら]

| コンタクト | パーカー・フィールド | 最終メッセージ | 編集? |
|---|---|---|---|

**結果:** [理由/終了に失敗した] 連絡ごとに
``````

## シグナルデータがスパースの場合

Common Room がターゲット(アクティビティなし、スコアなし、Sparkなし)に少し返しても、Web Search はパーソナライゼーションソースになります。もしも、少しでも戻ってくると、ドラフトはありません: 発見されたものだけを表示し、何が欠けているのかを言うと、事前に会話のコンテキストや今到達する理由についてユーザーに尋ねます。Common Room または Web search が返さなかったシグナルを参照し、実際のホックなしで登録を提供していません。

## 参照ファイル

- **`references/outreach-formats-guide.md`** — 各チャネルの詳細な形式ルール、例、トーンガイドライン

---

<details>
<summary>原文を開く</summary>

````text
---
name: compose-outreach
description: "Generate personalized outreach messages using Common Room signals, and enroll the contact in a sequence when the seller wants to send. Triggers on 'draft outreach to [person]', 'write an email to [name]', 'compose a message for [contact]', 'enroll [person] in [sequence]', 'send this', 'add them to a sequence', or any outreach drafting request."
---

# Compose Outreach

**Company context** means what the user's company sells and who it sells to (its ICP). Load it only when a step uses it (fit, ICP or positioning), not for plain lookups. `Me.company` gives the company's name, domains and a summary; if that's empty, look the company up as an Organization, then search the web; if neither helps, ask the user once per session.

## Outreach Process

### Step 1: Look Up the Target

Retrieve the target company and/or contact from Common Room: recent product activity and engagement, community activity, third-party intent signals (job postings, news, funding) and relationship history (prior contact, meetings, email opens).

If the user named a person, research that contact. If only a company was given, pick the best contact by title, engagement and role.

Contacts who have opted out are left out, so they can't be researched, drafted for or enrolled here.

### Step 2: Web Search for External Hooks (If CR Signals Are Thin)

When Common Room returned strong signals, use them and skip web search. When they're thin, or the user asks for external hooks, search:
- `"[company name]" funding OR acquisition OR launch OR announcement` — last 30 days
- `"[contact full name]" "[company name]"` — recent articles, interviews, posts or talks

Prefer hooks under two weeks old that are public and signal change (growth, new role, new product, new market).

### Step 3: Spark (If Available)

Read the contact's Spark summary (`sparkSummary`) for persona, background and influence signals, and use it to set tone and angle.

### Step 4: Identify the Best Hooks

Pick the 1–3 strongest hooks, ranked by recency (last 7–14 days), specificity (a concrete action they took, such as a community question or a new hire wave, not "I noticed you're a customer" or an industry trend) and relevance to what the user's product delivers.

### Step 5: Generate All Three Formats

Write an email, a call script and a LinkedIn message from the strongest hooks, clearly labeled, following `references/outreach-formats-guide.md`. Warm and conversational for inbound or community signals; more formal for cold or executive outreach. With company context, ground the value bridge in the user's product and positioning.

### Step 6: Annotate Your Choices

After the drafts, add 2–4 sentences: which signals were used and why, any assumptions, and alternative angles.

Then offer: "Want me to enroll [Name] in a sequence with this angle?"

### Step 7: Enroll (When the Seller Wants to Send)

Only when the seller asks to send or enroll. Never enroll unasked.

1. **Check the contact is saved.** Enrollment needs a Common Room contact ID. If the target came from web search or Prospector, offer to save them with commonroom_create_object first.
2. **Pick the sequence.** List enrollment destinations with commonroom_list_action_destinations (action enroll_in_sequence). Recommend the one whose name or steps fit the hook from Step 4, and say why. Ask for the sending mailbox when the provider needs one; Zoom Engage sends as the seller by default. If the Sequences category is disabled, stop and say a workspace admin can allow it.
3. **Reconcile the messages.** If the destination uses RoomieAI prompts, get each contact's draft with commonroom_get_message_drafts (up to 10 contacts per call). Compare each draft with the hook. Propose edits that work the hook in while keeping the admin's prompt and voice. Show the final snippets, and say that they fill RoomieAI slots in the sequence's own template (not the whole email), and that edits stay on the contact and are used in later enrollments too. If the destination has no RoomieAI prompts, say the sequence's existing content is sent, not the email drafted here.
4. **Enroll.** One approval covers the contacts, sequence, sender and final snippets. Call commonroom_enroll_in_sequence with contactIds and the edited messages. Say that this sends real outreach on the sequence's schedule.
5. **Check.** Read commonroom_list_action_logs with the runId and report each contact's outcome: succeeded, failed (with the reason) or pending. Don't retry automatically: a repeat starts a new run and can enroll contacts twice. Offer to rerun only the failed contacts, after the seller agrees.

More than 10 contacts, or a filter instead of names: hand off to contact-actions.

## Output Format

```
## Outreach for [Name / Company]

### 📧 Email

**Subject:** [Subject line]

[Email body — 3–5 sentences]

---

### 📞 Call Script

**Opening:**
[Opening line — conversational, 1–2 sentences]

**Value Bridge:**
[Why you're calling and why now — 2–3 sentences tied to a signal]

**Ask:**
[Single, low-friction ask — e.g., 15-minute call, specific question]

---

### 💼 LinkedIn Message

[Under 300 characters. Warm, personal, no pitch.]

---

### Signal Notes
[2–4 sentences: which signals were used, why, and any alternative angles]
```

After enrollment (Step 7), add:

```
### Enrollment
**Sequence:** [name] ([provider]) · **Sender:** [mailbox]
**Why this sequence:** [one sentence tied to the hook]

| Contact | RoomieAI field | Final message | Edited? |
|---|---|---|---|

**Result:** [succeeded / failed with reason / pending] per contact
```

## When Signal Data Is Sparse

If Common Room returns little on the target (no activity, no scores, no Spark), web search becomes the personalization source. If that also returns little, don't draft: show only what was found, say what's missing, and ask the user for prior-conversation context or a reason to reach out now. Never reference a signal that Common Room or web search didn't return, and don't offer enrollment without a real hook.

## Reference Files

- **`references/outreach-formats-guide.md`** — detailed format rules, examples, and tone guidelines for each channel
````

</details>
