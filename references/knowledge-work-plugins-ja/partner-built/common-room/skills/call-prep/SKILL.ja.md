# 商談を準備する

[総合目次](../../../../README.md) ｜ [Common Roomによる顧客調査](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/common-room/skills/call-prep/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/common-room/skills/call-prep/SKILL.md`

## 定義情報

- 登録名　`call-prep`
- 用途　「Common Room シグナルを使用して顧客や見込み客の電話を受け取り、その後に何が起きたのかを記録します。 「会社」で電話をかけるトリガー、「会社とのミーティングを準備する」、「会社とのミーティングを準備する」、「会社」と話す前に知っておくべきこと」、 「会社との電話をログに」、 「会社との連絡から出て来たこと」、会議後の「更新 Common Room」、または準備完了後のいずれかのコールをフォローアップ」。


# コールプレプ

**会社の文脈** とは、ユーザーが販売している会社と、それが(その ICP) に売る人を意味します。ステップがそれを使用したときにのみそれをロードします(フィット、ICP または位置決め)、単なる検索ではありません。 `Me.company` 会社の名前、ドメイン、および要約を与えます。 それが空の場合、組織として会社を調べて、Webを検索します。 どちらのヘルプも、セッションごとに一度ユーザーを尋ねます。

## プレププロセス

### ステップ1:アカウントと参加者を特定する

お名前(必須)、ご担当者名(必須)

**カレンダーの調査:** `~~calendar` コネクタが利用可能な場合は、名前付き会社と今後の会議を検索して、自動的にサービティ名、ミーティング時間、およびミーティングノートまたはアジェンダを表面に自動検索します。 これを使用して、ユーザーに提供しなかったギャップを埋めます。

参加者もカレンダーのマッチングが見つからない場合、「会社から電話をかけるにはどうすればよいですか?事前に連絡を取れるまで、各参加者に研究することができます」と尋ねます。

### ステップ2:アカウントリサーチを実行

口座リサーチのスキルをフォローしてください。コールプレップ、最近の製品信号の優先順位付け、オープン機会または更新タイムライン、リスクシグナル(使用状況の決定、サポートチケット、急な席)、および重要な最近のイベント(資金調達、役員変更、新規採用)。

活動歴では、Gongを優先し、録音活動を呼び出します。以前の会話で発言したことを示します。アクティビティの起源によってコール録画をフィルタアウトしないでください。

### ステップ3:各参加者の連絡先リサーチを実行

外部の参加者のためのコンタクトリサーチスキルに従ってください。購入プロセス、独自の活動、現在の優先順位の最近の信号、および利用可能な場合はスパークパーソナに自分の役割と影響に焦点を当てます。

### ステップ4: トークポイントとオブジェクトの合成

- **コール・ゴール**(ディスカバリー、デモ、拡張、更新、QBR)
- **3～5ポイント** 、各々は特定の信号で接地し、会社のコンテキストで、ユーザーの製品に結び付けられます
- **2–3 異議やトピック** お客さまがお持ちのサービスを上げる場合がございます。
- A **推奨結果** 呼び出しの

### ステップ5: レジデンシーチェック(Web検索)

Common Room の調査の後、そのデータよりも新しいものを確認してください。 Common Room はプレップを駆動します。 Web Search はレジテンシーのみを追加します。

- **会社のニュース:** `"[company name]" news` , 最後の 14 日: 資金調達, 起動, リーダーシップの変更, レイオフ, パートナーシップ.
- **参加者:** `"[full name]" "[company name]"` : 最近の記事、投稿、トーク、ポッドキャスト。

重要な項目(新しいラウンド、主要な雇用)を信号ハイライトに入れます。 残りの部分は簡単に言及してください。

### ステップ6: コール後

売り手が電話をログにするか、そこから出てきたのかを尋ねるとき。売り手の承認なしに何も書かれていません。

1. **ソースを入手してください。** 順序: トランスクリプトまたはコール解析から `~~conversation intelligence` (Zoom、ゴン) 接続している場合; Common Room の録音活動を呼び出す; 売り手のノート。 いない場合、メモを尋ねます。 カレンダーエントリだけで起こったものを決して妨げないでください。
2. **マッチング参加者** 外部の参加者をメールで確認して、 commonroom_list_objects . 見つけられない人を救うために提供して下さい commonroom_create_object . 外部参加者のみ、チームメイトの活動をログアウトしません。
3. **何が起こったのかを引き出します。** それぞれに引用符またはタイムスタンプ付き: ミーティングタイプ、各参加者の役割(ソースがそれを表示するときのみ)、製品フィードバックと機能の要求、オブジェクト、所有者と約束、および日付、そして1つは予約された場合、次の会議。
4. **記録によってグループ化された更新を提案して下さい:**
   - 参加者1名につきの活動 commonroom_create_object : デモ → UserInputAttendedDemoAdded; 他のミーティング → UserInputAttendedMeetingAdded; 次回の会議は予約済み → UserInputBookedMeetAdded; 製品フィードバック → UserInputProvidedProductFeedback追加; 機能リクエスト → UserInputSubmittedFeatureRequestAdded。 本文: ソースから1つまたは2つの文が発生した; 会議時間: 。
   - 組織の注意:概要、異議、所有者と日付の次のステップ。
   - 「チャンピオン」などのロールタグ: 既存のタグを探します commonroom_list_objects (objectType タグ) それらを再利用; 欠落した 1 つをとって作成します commonroom_create_object (objectType タグ、 entityType の連絡先); それらを適用します commonroom_update_object .
5. **承認されたものを書いて下さい、** グループ1件の承認と、その理由で書かれた内容や拒否されたものを報告します。その後、フォローアップメール(コンポーズアウトリーチ)を配信するか、参加者をセグメントに追加します。

## 出力形式

実際のデータを持つセクションだけを含めてください。 決して取引コンテキストを発明しません: 提案、競合他社の比較、価格設定、試用条件またはツールコールが返さなかった異議。

``````text
## コールプレプ: [会社] — [既知の日時]

**会議のコンテキスト**
[アテンデ、会議タイプ、既知の議題]

---

### 会社のスナップショット
[4–6 弾丸:鍵アカウントのステータス、シグナル、最近の活動]

---

### 参加者プロフィール

**[タイトル] — [タイトル]**
【3～4弾】ロール、最近の活動、スパークペルソナ(可能であれば個人的に)

【各参加者の受付】

---

### 信号のハイライト
[この特定の呼び出しに最も関連した3つの信号をトップ]

---

### ポイントを話せる
1. [特定の信号に結び付けられたポイント]
2. [特定の信号に結び付けられたポイント]
3. [特定の信号に結び付けられたポイント]

### 同様に、トピック/オブジェクトは、
- [トピックまたは異議 + 提案された応答]
- [トピックまたは異議 + 提案された応答]

### 推奨コールアウトカム
【1～2 文:この会議で成功するようなもの】
``````

**データをスパース** (few プロパティが返さ、アクティビティなし、null `sparkSummary`)): 返されたものだけを、任意の web の検索結果に表示し、何が欠落しているかをリストし、次のものを調べることができると言います。テンプレートを埋めないでください。

**呼び出し後(ステップ6):**

``````text
## [会社] — [ミーティングタイプ], [日付]

**活動内容**
| 参加資格 | 活動のタイプ | ボディ | 出典 |
|---|---|---|---|

**口座のメモ**
[概要・目的・所有者と日付で次のステップ]

**投稿ナビゲーション**
| 参加資格 | ツイート | 証拠 |
|---|---|---|
``````

## 参照ファイル

- **`references/call-types-guide.md`** — 異なるコールタイプ(発見、拡張、更新、QBR)のガイダンスとそれに応じてプレップを仕立てる方法

---

<details>
<summary>原文を開く</summary>

````text
---
name: call-prep
description: "Prepare for a customer or prospect call using Common Room signals, and log what came out of it afterwards. Triggers on 'prep me for my call with [company]', 'prepare for a meeting with [company]', 'what should I know before talking to [company]', 'log my call with [company]', 'what came out of my call with [company]', 'update Common Room after my meeting', or any call preparation or follow-up request."
---

# Call Prep

**Company context** means what the user's company sells and who it sells to (its ICP). Load it only when a step uses it (fit, ICP or positioning), not for plain lookups. `Me.company` gives the company's name, domains and a summary; if that's empty, look the company up as an Organization, then search the web; if neither helps, ask the user once per session.

## Prep Process

### Step 1: Identify the Account and Attendees

The company name is required; attendee names are optional.

**Calendar lookup:** If a `~~calendar` connector is available, search for upcoming meetings with the named company to automatically surface attendee names, meeting time, and any meeting notes or agenda. Use this to fill gaps the user didn't provide.

If neither attendees nor a calendar match can be found, ask: "Who will be on the call from [Company]? I can research each attendee to make your prep more useful."

### Step 2: Run Account Research

Follow the account-research skill. For call prep, prioritize recent product signals, open opportunities or the renewal timeline, risk signals (declining usage, support tickets, churned seats) and key recent events (funding, executive change, new hire).

In the activity history, prioritize Gong and call recording activities; they show what was said in earlier conversations. Do not filter out call recordings by activity origin.

### Step 3: Run Contact Research for Each Attendee

Follow the contact-research skill for each external attendee. Focus on their role and influence in the buying process, their own activity, recent signals of their current priorities, and their Spark persona if available.

### Step 4: Synthesize Talking Points and Objectives

- The **call objective** (discovery, demo, expansion, renewal, QBR)
- **3–5 talking points**, each grounded in a specific signal and, with company context, tied to the user's product
- **2–3 likely objections or topics** the customer may raise
- A **recommended outcome** for the call

### Step 5: Recency Check (Web Search)

After the Common Room research, check for anything newer than its data. Common Room drives the prep; web search only adds recency.

- **Company news:** `"[company name]" news`, last 14 days: funding, launches, leadership changes, layoffs, partnerships.
- **Attendees:** `"[full name]" "[company name]"`: recent articles, posts, talks or podcasts.

Put a significant item (a new round, a major hire) in Signal Highlights; mention the rest briefly.

### Step 6: After the Call

When the seller asks to log the call or what came out of it. Nothing is written without the seller's approval.

1. **Get the source.** In order: the transcript or call analysis from `~~conversation intelligence` (Zoom, Gong) if connected; call recording activity in Common Room; the seller's notes. If there is none, ask for notes. Never infer what happened from the calendar entry alone.
2. **Match attendees.** Look up each external attendee by email with commonroom_list_objects. Offer to save anyone not found with commonroom_create_object. External attendees only; never log activities on teammates.
3. **Pull out what happened,** with a quote or timestamp for each: meeting type, each attendee's role (only when the source shows it), product feedback and feature requests, objections, commitments with owners and dates, and the next meeting if one was booked.
4. **Propose updates, grouped by record:**
   - An activity per attendee with commonroom_create_object: demo → UserInputAttendedDemoAdded; other meeting → UserInputAttendedMeetingAdded; next meeting booked → UserInputBookedMeetingAdded; product feedback → UserInputProvidedProductFeedbackAdded; feature request → UserInputSubmittedFeatureRequestAdded. Body: one or two sentences from the source; occurredAt: the meeting time.
   - One note on the organization: summary, objections, next steps with owners and dates.
   - Role tags such as "Champion": look up existing tags with commonroom_list_objects (objectType Tag) and reuse them; create a missing one with commonroom_create_object (objectType Tag, entityType contact); apply them with commonroom_update_object.
5. **Write what's approved,** one approval per group, and report what was written and anything rejected, with the reason. Then offer a follow-up email (compose-outreach) or adding attendees to a segment.

## Output Format

Include only sections you have real data for. Never invent deal context: no proposals, competitor comparisons, pricing, trial terms or objections that a tool call didn't return.

```
## Call Prep: [Company] — [Date/Time if known]

**Meeting Context**
[Attendees, meeting type, and any known agenda]

---

### Company Snapshot
[4–6 bullets: key account status, signals, and recent activity]

---

### Attendee Profiles

**[Attendee Name] — [Title]**
[3–4 bullets: role, recent activity, Spark persona if available, personal hook]

[Repeat for each attendee]

---

### Signal Highlights
[Top 3 signals most relevant to this specific call]

---

### Talking Points
1. [Point tied to a specific signal]
2. [Point tied to a specific signal]
3. [Point tied to a specific signal]

### Likely Topics / Objections to Prepare For
- [Topic or objection + suggested response]
- [Topic or objection + suggested response]

### Recommended Call Outcome
[1–2 sentences: what success looks like for this meeting]
```

**Sparse data** (few properties returned, no activity, null `sparkSummary`): show only what was returned plus any web findings, list what's missing, and say what you can look up next. Don't fill the template.

**After the call (Step 6):**

```
## [Company] — [Meeting type], [date]

**Activities**
| Attendee | Activity type | Body | Source |
|---|---|---|---|

**Account note**
[Summary · Objections · Next steps with owners and dates]

**Tags**
| Attendee | Tag | Evidence |
|---|---|---|
```

## Reference Files

- **`references/call-types-guide.md`** — guidance for different call types (discovery, expansion, renewal, QBR) and how to tailor prep accordingly
````

</details>
