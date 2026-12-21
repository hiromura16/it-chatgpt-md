# 担当者を調べる

[総合目次](../../../../README.md) ｜ [Common Roomによる顧客調査](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/common-room/skills/contact-research/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/common-room/skills/contact-research/SKILL.md`

## 定義情報

- 登録名　`contact-research`
- 用途　「Common Room のデータを使用して特定の個人を調べます。ただし、ワークスペースにはまだない人を含みます。 'who のトリガーは [name]'、'look up [email]'、'research [contact]'、暖かいリード'、'what do'、または連絡先レベルの質問。」


# コンタクトリサーチ

人がCommon Roomにない場合、停止ではなく名前と会社によって客観的にそれらを見ます。

**会社の文脈** とは、ユーザーが販売している会社と、それが(その ICP) に売る人を意味します。ステップがそれを使用したときにのみそれをロードします(フィット、ICP または位置決め)、単なる検索ではありません。 `Me.company` 会社の名前、ドメイン、および要約を与えます。 それが空の場合、組織として会社を調べて、Webを検索します。 どちらのヘルプも、セッションごとに一度ユーザーを尋ねます。

## ステップ1:連絡先の検索

クエリ 問い合わせ 連絡する commonroom_list_objects :

| ユーザが与えるもの | フィルタ |
|---------------------|--------|
| メールアドレス | `memberEmail` `eq` 完全なアドレス(最も信頼性が高い) |
| お名前(名)+会社名 | `fullName` `like` 名称と `companyWebsite` `eq` 会社ドメイン; いくつかの場合は、マッチを表示します |
| お名前のみ | `fullName` `like` 名前; いくつかの試合の場合、簡単なリストを表示し、その名前を尋ねる |
| GitHub の Twitter/X や Twitter のハンドル | コンタクトフィルタはハンドルをとらえません。メール、または名前、会社に問い合わせてください。 |

マッチが見つからない場合、「Common Roomはこの人のためにレコードを持っていない」と言います。次に:
- **お名前と会社名:** 手順1.5に移動します。
- **電子メールのみ:** ドメインを会社として使用し、名前を尋ねてからステップ1.5に移動します。
- **GitHub の URL、Twitter/X または GitHub のハンドル、または名前のみ:** お名前、会社名を問いかけます。メールやプロフィールのURLで検索することはできません。

## ステップ1.5: 一般的な部屋ではなく、人々を調べる

おすすめ商品 `ProspectorContact` とりあえず `fullName` `like` お名前と名前 `companyDomain` `eq` 会社のドメイン要求 `title` , `companyName` , `seniority` とりあえず `linkedInHandle` . いくつかのマッチが現れると、それらを表示して、そのことを尋ねます。 Prospector の読み込みは、ワークスペースに何も追加しません。

発見されたと、自社がCommon Roomにない場合、次のことを見つける: `ProspectorCompany` とりあえず `groupWebsite` `eq` ドメイン(正確なマッチ) `like` 不関連企業を返す)、要求 `description` , `employees` , `revenueRange` , `subIndustry` , `technologies` とりあえず `location` . 次に、下の「Common Roomでない」出力を生成します。 検診者は、アクティビティ、スコア、またはSparkがない - ステップ2〜5をスキップします。

見つからない場合は、その名前と会社にWeb検索を送ってもらうようにしてください。

既にCommon Room, `jobChangeDate`, `previousCompany` にコンタクトを張って、ジョブの変更を表示 `currentCompany` 新規会社を運ぶ `domain` チャンピオンだったら、新しい会社を確認してください。Common Room with commonroom_list_objects (所有者、顧客ステータス、オープン機会)、その他プロスペクター() `ProspectorCompany` , `groupWebsite` `eq` ドメイン、リクエスト `description` , `employees` , `revenueRange` , `subIndustry` , `technologies` とりあえず `location` ). 会社のコンテキストに合わせる割合。 新規会社が顧客であるか、またはオープンな機会を持っている場合は、アウトリーチを提供する代わりに、その所有者に指示してください。 それ以外の場合は、演技に値する価値がある場合、アウトリーチ(作曲説)または入学(コンタクトアクション)を提供します。

## ステップ2:連絡先のプロパティをフェッチする

コール commonroom_get_catalog このワークスペースの連絡先プロパティには、commonroom_list_objects が、`properties` のみで対応します。

- `leadScores` — ラベルを使わずに、生のスコアやパーセンシーを報告します。
- `recentActivities` — 連絡先のアクティビティ、最初に最新で、チームの操作ではありません。セットウィンドウ(デフォルト:最後の60日)では、[アクティビティ]、`contactId`、`activityTime`、`activityIsUserInitiated`をクエリします。
- `recentWebVisitsNumber` と `recentWebPages` — 過去12週間の合計5ページとトップ5ページをご覧ください。
- `sparkSummary` — Spark. Request `recentSparkSummaries` と、ユーザーがエンゲージメントが時間とともに変化したかを尋ねるとき。
- `segments`, `tags`, `profiles`, `linkedInUrls`, `jobChangeDate`, `previousCompany`, `currentCompany`

## ステップ3: 読む火花(利用可能な場合)

Spark は、プロの背景、影響力のあるシグナルとペルソナを与えます。チャンピオン、経済バイヤー、テクニカル・エバレータ、エンドユーザーまたは Gatekeeper 。 `sparkSummary` が null の場合、実際の活動が存在します(最近の行動、ウェブサイト訪問)、そこからペルソナを侵入させ、それが推論的であると言います。どちらも、ペルソナは不明です。タイトルだけでは誰も推測しません。

## ステップ4:アカウントコンテキストを評価

コンタクトの会社のスナップショットを短くします。: 機会を開く、拡張またはチャル信号、他の連絡先がアクティブであるか、そしてこの人のエンゲージメントが自分のものにどのように比較するか。

## ステップ5:会話角度を特定する

自分の最近の活動、その信号評価、ジョブ変更または会社のニュース、スパークペルソナ、またはアクティブな取引における役割を訪れたページ。

## 出力形式

セクションデータのみが返された;残りを省略する。

``````text
## [お問い合わせ] — プロフィール

**概要**
[2 文: 誰が、自分の役割、関係状況」

**詳細**
- タイトル: [タイトル]
- 会社名: [会社]
- 電子メール: [email]
- リンゲイン: [URL]
- その他のプロファイル: [Twitter/X, GitHub, CRMリンク 利用可能な場合]

**スコア** [スコアが返された場合]
[生の値やパーセンタイルとしてすべてのスコア]

**最近の活動**(60日前) [活動が返された場合]
[3～5 日で弾丸、これに導き、30 日以上前の日付でフラグを付けます。]

**ウェブサイト訪問**(12週間経過) [データが存在する場合]
[訪問回数合計+訪問したページのリスト]

**Spark プロフィール** [スパークデータが非nullの場合]
[ペルソナタイプ、背景要約、影響信号]

**セグメント** [セグメントが返された場合]
[連絡先のセグメント名のリスト]

**口座のコンテキスト**
【1～2 社内の状況に関する文章】

**会話スターター**
[2–3 具体的に、信号を裏返したオープナー]
``````

**データをスパース** (例えば名前、タイトル、メール、タグのみ; `sparkSummary` null): 返されたものだけを表示し、何が欠けているのかをリストし、その名前と会社に任意のWeb検索を追加します。 テンプレートを埋めないでください。

**共用室(ステップ1.5):**

``````text
## [名前] — スペクター (ワークスペースにない)

**人:** [role, company — フィールドのみが返された]
**会社の:** [社員、産業、技術、場所、フィールドのみが返された]

**次のステップ:** 「共通部屋の連絡先として[名前]を保存したいですか?
``````

ユーザーが同意した場合、連絡先をcommonroom_create_objectに作成し、見込み客のContactIdを渡します。

会話スターター、ペルソナの推論とエンゲージメント評価は実際の信号を必要とします。 それらをスパサのデータやプロスペクターから生成しません。

**保存。** 書き込み前に、フィールドと値を表示してください。連絡先はアップサートします。そのため、既に更新しているものを節約できます。連絡先の詳細を発明しないでください。保存されたものや拒否されたものについては、理由で報告してください。

## 参照ファイル

- **`references/contact-signals-guide.md`** — フィールドの説明、スパークペルソナガイド、会話スターターの原則

---

<details>
<summary>原文を開く</summary>

````text
---
name: contact-research
description: "Research a specific person using Common Room data, including people not yet in your workspace. Triggers on 'who is [name]', 'look up [email]', 'research [contact]', 'is [name] a warm lead', 'what does [email] do', or any contact-level question."
---

# Contact Research

When the person isn't in Common Room, look them up in Prospector by name and company instead of stopping.

**Company context** means what the user's company sells and who it sells to (its ICP). Load it only when a step uses it (fit, ICP or positioning), not for plain lookups. `Me.company` gives the company's name, domains and a summary; if that's empty, look the company up as an Organization, then search the web; if neither helps, ask the user once per session.

## Step 1: Locate the Contact

Query Contact with commonroom_list_objects:

| What the user gives | Filter |
|---------------------|--------|
| Email address | `memberEmail` `eq` the full address (most reliable) |
| Name + company | `fullName` `like` the name and `companyWebsite` `eq` the company's domain; show the matches if several |
| Name only | `fullName` `like` the name; if several match, show a brief list and ask which |
| LinkedIn, Twitter/X or GitHub handle | No Contact filter takes a handle. Ask for an email, or a name and company |

If no match is found, say: "Common Room doesn't have a record for this person." Then:
- **Name and company given:** go to Step 1.5.
- **Email only:** use its domain as the company and ask for the name, then go to Step 1.5.
- **LinkedIn URL, Twitter/X or GitHub handle, or name only:** ask for the name and company. Prospector can't be searched by email or profile URL.

## Step 1.5: Look Up People Not in Common Room

Search `ProspectorContact` with `fullName` `like` the name and `companyDomain` `eq` the company's domain, requesting `title`, `companyName`, `seniority` and `linkedInHandle`. If several match, show them and ask which. Reading Prospector adds nothing to the workspace.

If found and their company isn't in Common Room, also find it: `ProspectorCompany` with `groupWebsite` `eq` the domain (exact match; `like` returns unrelated companies), requesting `description`, `employees`, `revenueRange`, `subIndustry`, `technologies` and `location`. Then produce the "Not in Common Room" output below. Prospector has no activity, scores or Spark — skip Steps 2–5.

If not found, say so and offer a web search on their name and company.

For a contact already in Common Room, `jobChangeDate` and `previousCompany` show a job change; `currentCompany` carries the new company's `domain`. If they were a champion, check the new company: in Common Room with commonroom_list_objects (owner, customer status, open opportunity), otherwise in Prospector (`ProspectorCompany`, `groupWebsite` `eq` its domain, requesting `description`, `employees`, `revenueRange`, `subIndustry`, `technologies` and `location`). Rate its fit against the company context. If the new company is a customer or has an open opportunity, tell its owner instead of offering outreach. Otherwise, if it's worth acting on, offer outreach (compose-outreach) or enrollment (contact-actions).

## Step 2: Fetch Contact Properties

Call commonroom_get_catalog for the Contact properties this workspace has, then commonroom_list_objects with only the `properties` the question needs:

- `leadScores` — report the raw score or percentile, never a label.
- `recentActivities` — the contact's own activities, newest first, not your team's. For a set window (default: last 60 days), query Activity with `contactId`, `activityTime` and `activityIsUserInitiated` true.
- `recentWebVisitsNumber` and `recentWebPages` — visit total and top 5 pages for the last 12 weeks.
- `sparkSummary` — Spark. Request `recentSparkSummaries` as well when the user asks how engagement has changed over time.
- `segments`, `tags`, `profiles`, `linkedInUrls`, `jobChangeDate`, `previousCompany`, `currentCompany`

## Step 3: Read Spark (If Available)

Spark gives professional background, influence signals and a persona: Champion, Economic Buyer, Technical Evaluator, End User or Gatekeeper. If `sparkSummary` is null but real activity exists (recent actions, website visits), infer a persona from it and say it's inferred. With neither, the persona is Unknown — never guess one from title alone.

## Step 4: Assess Account Context

Pull a short snapshot of the contact's company: open opportunities, expansion or churn signals, whether other contacts there are active, and how this person's engagement compares to theirs.

## Step 5: Identify Conversation Angles

Pick the 2–3 strongest hooks: a recent activity of their own, a page they visited that signals evaluation, a job change or company news, their Spark persona, or their role in an active deal.

## Output Format

Include only sections data was returned for; omit the rest.

```
## [Contact Name] — Profile

**Overview**
[2 sentences: who they are, their role, and relationship status]

**Details**
- Title: [title]
- Company: [company]
- Email: [email]
- LinkedIn: [URL]
- Other profiles: [Twitter/X, GitHub, CRM link if available]

**Scores** [If scores returned]
[All scores as raw values or percentiles]

**Recent Activity** (last 60 days) [If activity returned]
[3–5 bullets with dates; lead with this, and flag it when the newest is over 30 days old]

**Website Visits** (last 12 weeks) [If visit data exists]
[Total visit count + list of pages visited]

**Spark Profile** [If Spark data is non-null]
[Persona type, background summary, influence signals]

**Segments** [If segments returned]
[List of segment names this contact belongs to]

**Account Context**
[1–2 sentences on their company's status]

**Conversation Starters**
[2–3 specific, signal-backed openers]
```

**Sparse data** (for example only name, title, email and tags; `sparkSummary` null): show only what was returned, list what's missing, and add any web findings on their name and company. Don't fill the template.

**Not in Common Room (Step 1.5):**

```
## [Name] — Prospector (not in your workspace)

**Person:** [role, company — only fields returned]
**Company:** [employees, sub-industry, technologies, location — only fields returned]

**Next step:** "Want me to save [Name] as a contact in Common Room?"
```

If the user agrees, create the contact with commonroom_create_object, passing prospectorContactId.

Conversation starters, persona inferences and engagement assessments need real signals; don't produce them from sparse data or Prospector.

**Saving.** Ask before every write, and show the fields and values. Contacts upsert, so saving one that already exists updates it. Never invent contact details. Report what was saved and anything rejected, with the reason.

## Reference Files

- **`references/contact-signals-guide.md`** — full field descriptions, Spark persona guide, and conversation starter principles
````

</details>
