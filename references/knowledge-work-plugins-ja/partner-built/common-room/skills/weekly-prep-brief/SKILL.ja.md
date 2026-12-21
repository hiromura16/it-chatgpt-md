# 週次の準備資料を作る

[総合目次](../../../../README.md) ｜ [Common Roomによる顧客調査](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/common-room/skills/weekly-prep-brief/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/common-room/skills/weekly-prep-brief/SKILL.md`

## 定義情報

- 登録名　`weekly-prep-brief`
- 用途　「次の7日間のすべての外部呼び出しのための包括的な週単位のブリーフ作成を行います。 毎週のプレップ・ブリーフのトリガー、'今週のプレペア"、'この週に何を電話するか'、'月曜日のプリプ'、または毎週の計画リクエスト。」


# 週刊プレップ・ブリーフ

## プロセスの迅速化

### ステップ1: 週の外部会議を入手する

**オプション A — 接続されたカレンダー:**
`~~calendar` コネクタを使用して、次の 7 日間(またはユーザー指定の範囲)でスケジュールされたすべての会議を受け取ります。フィルターは外部のミーティングだけを保持します。参加者が組織外から参加する人々。社内会議を破棄し、同僚と対面で一対一化し、内部同期を再発します。

外部ミーティングでは、会社名、日時、外部参加者名、Eメールなどに注意しましょう。

**オプションB — カレンダーが接続されていない:**
ユーザに「週単位の事前準備を簡略化するには、今後の外部呼び出しが必要です。会社名、日付/時刻、および出席者名など、これらをリストしてください」

### ステップ2:会議リストの確認

調査前に、発見された会議(会社、日、時間、出席者)を表示し、何かが欠落しているか否かを尋ねる。

### ステップ3:各会議のリサーチ

確認された会議ごとに、可能な場所を並列で:
1. **会計研究** — 口座検索スキルを使ってアカウントスナップショットを
2. **コンタクトリサーチ** — コンタクトリサーチスキルを使って、外部の参加者のプロファイル

それから、会社ごとにレジデンシシーチェック、Common Roomデータへのセカンダリ:過去7日間検索1 `"[company name]" news`、エグゼクティブ参加者のために、最近の投稿やインタビューの名前。注目すべき結果(資金調達、リーダーシップ変更、主要なプレス)のみが含まれています。

高度優先アカウント(大規模、オープン機会、更新リスク)をフルディビジョンで研究し、優先度が低いかショートミーティング3～4弾をそれぞれ提供します。

### ステップ4:週刊報告書の合成

ミーティング日時と時刻によってソートされたドキュメントを1つコンパイルします。 緊急信号(リスク、試行期限の拡大、拡張機会)でアカウントをフラグする週の概要、特別な準備や執行の関与を必要とする会議、および推定時間のある外部呼び出しカウント。

## 出力形式

``````text
# 週刊プレプ・ブリーフ — 週刊 [日付]

## 週の概観
[2–4 弾丸:重要なテーマ、優先順位のフラグ、コールカウント]

---

## 【月・火・祝】

### [会社名] — [時間]
**参加者:** [名前とタイトル]
**会議のタイプ:** [Discovery / QBR / 更新・拡張/ 等 — 推論した場合)]

**会社のスナップショット**
[4～5弾:アカウントのステータス、トップシグナル、最近の活動]

**参加者プロフィール**
- **[お名前]**([タイトル]): [2–3 自分の信号、ペルソナ、会話角度の弾丸]
- [参加者1名につきまして]

**今週のトップシグナル**
[2–3 特定の呼び出しの最も関連性の高い信号]

**今週のニュース** [お知らせがなかった場合]
【本物注目すべき発見のみ】資金調達、リーダーシップ変更、メジャープレス

**推奨目的**
[1–2 文:この会議で達成するもの]

---

[日時によりソートされたミーティングあたりの回答]
``````

**サーフェスのデータ:** ミーティングのアカウントや参加者が、Common Room が少し返ってくると、"限られたデータ" を満たすマークが現れ、どんな Web 発見でも返されたものだけを示し、そのメールがコールの前に確認できるように、何が欠落しているかを言う。テンプレートに記入しないでください。すべての事実はツールコールから来なければなりません。

## 参照ファイル

- **`references/briefing-guide.md`** — ブリーフィング、優先化ロジックの策定、およびエッジケースの処理方法(キャンセルされたミーティング、データのない新規アカウントなど)のガイドライン

---

<details>
<summary>原文を開く</summary>

````text
---
name: weekly-prep-brief
description: "Generate a comprehensive weekly briefing for all external calls in the next 7 days. Triggers on 'weekly prep brief', 'prepare my week', 'what calls do I have this week', 'Monday prep', or any weekly planning request."
---

# Weekly Prep Brief

## Briefing Process

### Step 1: Get the Week's External Meetings

**Option A — Calendar connected:**
Use the `~~calendar` connector to fetch all meetings scheduled in the next 7 days (or a user-specified range). Filter to keep only external meetings — those with attendees from outside your organization. Discard internal-only meetings, one-on-ones with colleagues, and recurring internal syncs.

For each external meeting, note the company, the date and time, and the external attendees' names and emails.

**Option B — No calendar connected:**
Ask the user: "To build your weekly prep brief, I'll need your upcoming external calls. Please list them: company name, date/time, and attendee names."

### Step 2: Confirm the Meeting List

Before researching, show the meetings found (company, day, time, attendees) and ask whether anything is missing or should be excluded.

### Step 3: Research Each Meeting

For each confirmed meeting, in parallel where possible:
1. **Account research** — account snapshot using the account-research skill
2. **Contact research** — profile for each external attendee using the contact-research skill

Then a recency check per company, secondary to the Common Room data: search `"[company name]" news` for the last 7 days and, for executive attendees, their name for recent posts or interviews. Include only noteworthy findings (funding, leadership changes, major press).

Research high-priority accounts (large, open opportunity, renewal risk) at full depth; give lower-priority or short meetings 3–4 bullets each.

### Step 4: Synthesize the Weekly Brief

Compile one document sorted by meeting date and time. Open with a week overview that flags accounts with urgent signals (at risk, trial expiring, expansion opportunity), meetings needing special preparation or executive involvement, and the external call count with estimated time.

## Output Format

```
# Weekly Prep Brief — Week of [Date]

## Week Overview
[2–4 bullets: key themes, flagged priorities, call count]

---

## [Monday / Tuesday / etc.]

### [Company Name] — [Time]
**Attendees:** [Names and titles]
**Meeting type:** [Discovery / QBR / Renewal / Expansion / etc. — say if inferred]

**Company Snapshot**
[4–5 bullets: account status, top signals, recent activity]

**Attendee Profiles**
- **[Name]** ([Title]): [2–3 bullets on their signals, persona, conversation angle]
- [Repeat per attendee]

**Top Signals This Week**
[2–3 most relevant signals for this specific call]

**This Week's News** [If notable news found]
[Only genuinely noteworthy findings — funding, leadership changes, major press]

**Recommended Objectives**
[1–2 sentences: what to accomplish in this meeting]

---

[Repeat per meeting, sorted by date/time]
```

**Sparse data:** when Common Room returns little for a meeting's account or attendees, mark that meeting "Limited Data", show only what was returned plus any web findings, and say what's missing so the rep can check before the call. Don't fill the template; every fact must come from a tool call.

## Reference Files

- **`references/briefing-guide.md`** — guidelines for structuring briefings, prioritization logic, and how to handle edge cases (cancelled meetings, new accounts with no data, etc.)
````

</details>
