# 取引先を調べる

[総合目次](../../../../README.md) ｜ [Common Roomによる顧客調査](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/common-room/skills/account-research/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/common-room/skills/account-research/SKILL.md`

## 定義情報

- 登録名　`account-research`
- 用途　「Common Roomデータを使用して会社を調べる。企業は、まだあなたのワークスペースにとどまらず。 'research [company]'のトリガー、'[domain]'について、'[アカウント]の信号を出力する'、'[会社]で何が起こっているのか、'、'[ドメイン]でテックスタックとは何ですか?'、購入委員会の[会社]で「誰が我々を欠落しているかしている」、または任意のアカウントで[会社]


# 会計研究

会社の共通ルームにないときは、停止ではなく、プロスペクターで見て下さい。

**会社の文脈** とは、ユーザーが販売している会社と、それが(その ICP) に売る人を意味します。ステップがそれを使用したときにのみそれをロードします(フィット、ICP または位置決め)、単なる検索ではありません。 `Me.company` 会社の名前、ドメイン、および要約を与えます。 それが空の場合、組織として会社を調べて、Webを検索します。 どちらのヘルプも、セッションごとに一度ユーザーを尋ねます。

## ステップ0:ユーザーコンテキスト(Me)をロードする

ユーザーのタイトル、ロール、パーソナ、セグメントの`Me`オブジェクトを取得します。 デフォルトでは、より広いビューを求める場合を除き、ユーザーの独自のセグメント(「マイセグメント」)のすべてのクエリをデフォルトで取得します。

## ステップ1:インタラクションパターンを特定する

- **パターン1 — 完全な概要**(「Datadogについて教えてください」):フルプロパティセットを取得し、ステップ6でブリーフィングを行います。
- **パターン2 — 対象の質問**(「雪片アカウントを所有しているの?」):関連するプロパティだけを取得し、1〜3文で回答する。
- **パターン3 — スペーサーや欠落したデータ:** 共通部屋が何を持っているかと言う. レコードなし → 客観 (ステップ3.5); 限られたデータ → ウェブ検索 (ステップ4).
- **パターン4 — 組み合わせた推論**(「良いフィット感を剥いでいますか?」):データを取得し、その上での理由(ステップ5)。
- **パターン5 - 購入委員会**(acme.ioで欠落しているのは?): ステップ5.5。

## ステップ2:アカウントを調べる

ドメイン( `companyWebsite`)または名前( `companyName` )で組織を全ワークスペース全体で見つけます。Myセグメントではなく、Myセグメントに指定されていない場合は、そうとします。 最初にマッチします。 何もしない場合は、部分的な一致を試して、進行する前にユーザーと確認してください。

それでもマッチしない場合、当社はワークスペースにはありません。そのドメインでステップ3.5に移動します。ユーザーが名前だけを与えられた場合は、ドメインを尋ねます。

## ステップ3:適切なプロパティをフェッチする

コール commonroom_get_catalog このワークスペースの組織特性のために、次に commonroom_list_objects のみ `properties` 質問は必要です。

- `leadScores` — `{scoreId, score, percentile}` 構成されたスコアごとに。 生のスコアまたはパーセンシーを報告し、ラベルを決して報告しません。
- `researchResults` — パーカーAIの研究回答, その2でそれぞれ `promptName`; `isPrimaryPrompt` は、プライマリアカウントの要約をマークします.
- `topContacts` — スコアがない場合、タイトルと5名まで、残り残っている人をリストできます。 クイック「誰がそこにいる」と、ランク付けされた連絡先リストではなく、出発チェックとして使用してください。

**口座の連絡先:** 秒数 commonroom_list_objects 連絡方法 連絡方法 `companyWebsite` `eq` ドメイン、連絡先のリードスコアでソート() `ls_*` ; 組織のスコアも表示されているので、リードスコアリストをチェックしてください)ワークスペースが1つある降下(その他 `latest_activity` )、要求する5～10を限って下さい `title` , `leadScores` , `jobChangeDate` , `previousCompany` とりあえず `recentActivities` . 誰にでもフラグを立てる `jobChangeDate` 最近の(新しい到着)。 このクエリは、現在の従業員のみを返し、出発のフェッチのために `currentCompany` あらゆることのために `topContacts` エントリーは戻りませんでした。別の会社に残っている人は、特に元チャンピオンのフラグをつけます。

**最近の活動はアカウントで** (全概観): commonroom_list_objects 活動について `organizationId` , ソート `activityTime` 降下、15を制限します。 `EmploymentStarted` エントリーは、新しい役割をとっている連絡先を表示します。この会社で前のロールがない場合、 `finishedAt` , 出発ではなく、サイドロールになる可能性があるので、データが示していると言います。
- `profiles` — 連携したCRMレコード; `cf_*` CRMやその他のカスタムフィールド(所有者、ステージ、ARR)。 自分のIDをObjectType `CustomField`で検索します。
- `about`, `employees`, `subIndustry`, `location`, `technologies`, `revenueRangeMin`, `revenueRangeMax`
- `recentNews`, `recentJobOpenings`, `surgingTopics`

| ユーザークエリタイプ | リクエスト |
|-----------------|---------|
| 完全なアカウントの概要 | 上記、および連絡および活動の問い合わせとすべて |
| 「このアカウントを所有しているの?」 | `profiles` 所有者 `cf_*` フィールド |
| 「会社が良いフィットですか?」 | `about`, `employees`, `subIndustry`, `technologies`, `leadScores` |
| 「このアカウントが表示されるシグナルとは? | `leadScores`, `researchResults`, `surgingTopics`, `recentNews`, `recentJobOpenings` |
| 「連絡は誰ですか?」 | コンタクトクエリ |
| 「部屋愛とは何か」 | `researchResults` |
| 「このアカウントでエンジニアを雇う」 | コンタクト `companyWebsite` `eq` ドメインとドメイン `title` フィルター; ワークスペースでない人々のために、 `ProspectorContact` とりあえず `companyDomain` とりあえず `title` |

## ステップ3.5: 一般的な部屋ではなく、企業を調べる

職場にないとき(ステップ2)、それをプロスペクターで見つけて下さい: `ProspectorCompany` とりあえず `groupWebsite` `eq` ドメイン(正確なマッチ) `like` 不関連企業を返す)、要求 `description` , `employees` , `revenueRange` , `subIndustry` , `technologies` とりあえず `location` . 審査官は、ワークスペースにない企業のみを保持します。 読書は、ワークスペースに何も追加しません。

ラベルのプロスペクターとしてフィールド, 別々に Common Room データ. 検分者は、信号を持っていません, スコアや活動 — いかなる推論もしません.

## ステップ4:Web検索(データを分離するだけ)

Common Room が豊富なデータを返すときに Web 検索をスキップします。 sparse (few プロパティ、アクティビティなし、スコアなし) の場合、またはユーザーはニュースや外部のコンテキストを要求し、検索します。`"[company name]" news` 最後の 30 日間: 資金調達、取得、起動、執行変更。

## ステップ5: 合理的な理由を適用します。 (パターン4)

会社のコンテキストからIDCにアカウントのサイズ、業界、技術スタック、および採用を比較し、タイミングシグナル(資金調達、試行状況、アクティビティスピーク)をメモします。各結論が残ります値を返すかを言います。

## ステップ5.5: 購入委員会(パターン 5)

1. **既知の連絡先をリスト** 口座に commonroom_list_objects (組織のフィルタリング):タイトル、スパークペルソナ、スコア、最近の活動。
2. **地図ロール:** チャンピオン、経済バイヤー、テクニカル評価者、エンドユーザーまたはGatekeeper。現時点ではSparkペルソナを使用してください。そうしないとタイトルや活動に反して、それが劣っていると言う。
3. **ギャップを名前付ける** 取引ニーズのロールに対して、会社のコンテキストから、またはユーザーを尋ねます。会社を離れるチャンピオンにフラグを付けます。
4. **候補者を探す** 管理者がアカウントのドメインで、タイトルとシニアによるフィルタリングされた、プロスペクターコンタクトのギャップごとにそれぞれ1つまたは3つ表示します。
5. **選択したものを保存** と commonroom_create_object (prospectorContactId) 、ユーザーが名前を承認したら、セグメントに追加します (下の保存を参照してください). その後、アウトリーチを提供します (コンポーズアウトリーチ).

出力:ロールマップ表(ロール | お問い合わせ | タイトル | エンゲージメント | 役割の源 | ギャップと候補者の続編

## ステップ6:出力を生成して下さい

あらゆる事実は、ツールコールから来なければなりません。Common Room が返したデータのみをセクションに含めてください。残りの部分を省略します。

``````text
## [会社名] — 口座概要

**スナップショット**
[2–3 文: 何をするか、計画/段階、関係状況」

**主要情報**
[従業員数、業界、所在地、ドメイン、収益]

**CRM & 所有権** [CRMフィールドが返された場合]
[Owner, oppステージ, ARR]

**スコア** [スコアが返された場合]
[生の値やパーセンタイルとして利用可能なすべてのスコア]

**信号のハイライト** [活動・署名が生じた場合]
[3～5日で最も重要な信号]

**コンタクトトップ** [連絡先が返された場合]
[名前 | タイトル | スコア | 最新活動 — 連絡先の問い合わせから5番目、新しい到着と左の人達をフラグする]

**パーソアイ・リサーチ** [`researchResults` が返された場合]
【主な概要・その他の研究テーマ名】

**次のステップをおすすめ**
[2–3 具体的に、信号処理のアクション]
``````

**データをスパッセまたは欠落させる:** 返されたものだけを表示し、何が欠けているのか(または「ワークスペースにない」)をリストします。テンプレートを埋めないでください。 独自のラベルの下に、プロスペクターフィールドとWeb検索を追加します。 当社がCommon Roomにない場合は、「[Company]をCommon Roomに保存する」と尋ねてください。ユーザーが同意した場合、Prospectorが見つけたときに、見込み客をcommonroom_create_objectで組織を作成してください。

**保存。** 書き込みの前に、レコード、フィールド、値、および任意のセグメントの記述と表示を尋ねます。連絡先や組織は、既に更新されているものを保存します。セグメントを作成する前に、既存のものを探してください commonroom_list_objects 。保存されたものと拒否されたもの、理由で報告します。

## 参照ファイル

- **`references/signals-guide.md`** — 信号タイプ 税法と通訳ガイド

---

<details>
<summary>原文を開く</summary>

````text
---
name: account-research
description: "Research a company using Common Room data, including companies not yet in your workspace. Triggers on 'research [company]', 'tell me about [domain]', 'pull up signals for [account]', 'what's going on with [company]', 'what's the tech stack at [domain]', 'who's on the buying committee at [company]', 'who are we missing at [company]', or any account-level question."
---

# Account Research

When a company isn't in Common Room, look it up in Prospector instead of stopping.

**Company context** means what the user's company sells and who it sells to (its ICP). Load it only when a step uses it (fit, ICP or positioning), not for plain lookups. `Me.company` gives the company's name, domains and a summary; if that's empty, look the company up as an Organization, then search the web; if neither helps, ask the user once per session.

## Step 0: Load User Context (Me)

Fetch the `Me` object for the user's title, role, personas and segments. Default all queries to the user's own segments ("My Segments") unless they ask for a broader view.

## Step 1: Identify the Interaction Pattern

- **Pattern 1 — Full overview** ("Tell me about Datadog"): fetch the full property set and produce the briefing in Step 6.
- **Pattern 2 — Targeted question** ("Who owns the Snowflake account?"): fetch only the relevant properties and answer in 1–3 sentences, not a brief.
- **Pattern 3 — Sparse or missing data:** say what Common Room has. No record → Prospector (Step 3.5); limited data → web search (Step 4).
- **Pattern 4 — Combined reasoning** ("Is Stripe a good fit?"): fetch the data, then reason over it (Step 5).
- **Pattern 5 — Buying committee** ("Who are we missing at acme.io?"): Step 5.5.

## Step 2: Look Up the Account

Find the Organization by domain (`companyWebsite`) or name (`companyName`) across the whole workspace, not just My Segments; if it isn't in My Segments, say so. Exact match first; if nothing, try a partial match and confirm with the user before proceeding.

If there's still no match, the company isn't in the workspace. Go to Step 3.5 with its domain; if the user gave only a name, ask for the domain.

## Step 3: Fetch the Right Properties

Call commonroom_get_catalog for the Organization properties this workspace has, then commonroom_list_objects with only the `properties` the question needs:

- `leadScores` — `{scoreId, score, percentile}` per configured score. Report the raw score or percentile, never a label.
- `researchResults` — RoomieAI research answers, each with its `promptName`; `isPrimaryPrompt` marks the primary account summary.
- `topContacts` — up to 5 names and titles, with no scores, and it can still list people who have left. Use it for a quick "who's there" and as the departure check below, not as the ranked contact list.

**Contacts at the account:** a second commonroom_list_objects call on Contact with `companyWebsite` `eq` the domain, sorted by a contact lead score (`ls_*`; check the LeadScore list, since organization scores also appear) descending where the workspace has one (otherwise `latest_activity`), limit 5–10, requesting `title`, `leadScores`, `jobChangeDate`, `previousCompany` and `recentActivities`. Flag anyone whose `jobChangeDate` is recent (a new arrival). This query only returns current employees, so for departures fetch `currentCompany` for any `topContacts` entry it didn't return; anyone now at another company has left — flag them, especially a former champion.

**Recent activity at the account** (full overview): commonroom_list_objects on Activity with `organizationId`, sort `activityTime` descending, limit 15. `EmploymentStarted` entries show contacts taking new roles; when the previous role at this company has no `finishedAt`, it may be a side role rather than a departure, so say which the data shows.
- `profiles` — linked CRM records; `cf_*` — CRM and other custom fields (owner, stage, ARR). Find their IDs with objectType `CustomField`.
- `about`, `employees`, `subIndustry`, `location`, `technologies`, `revenueRangeMin`, `revenueRangeMax`
- `recentNews`, `recentJobOpenings`, `surgingTopics`

| User query type | Request |
|-----------------|---------|
| Full account overview | All of the above, plus the contact and activity queries |
| "Who owns this account?" | `profiles` and the owner `cf_*` field |
| "Is this company a good fit?" | `about`, `employees`, `subIndustry`, `technologies`, `leadScores` |
| "What signals is this account showing?" | `leadScores`, `researchResults`, `surgingTopics`, `recentNews`, `recentJobOpenings` |
| "Who are the top contacts?" | The contact query |
| "What does RoomieAI say about them?" | `researchResults` |
| "Find engineers at this account" | Contacts with `companyWebsite` `eq` the domain and a `title` filter; for people not in the workspace, `ProspectorContact` with `companyDomain` and `title` |

## Step 3.5: Look Up Companies Not in Common Room

When the company isn't in the workspace (Step 2), find it in Prospector: `ProspectorCompany` with `groupWebsite` `eq` the domain (exact match; `like` returns unrelated companies), requesting `description`, `employees`, `revenueRange`, `subIndustry`, `technologies` and `location`. Prospector holds only companies that aren't in your workspace. Reading it adds nothing to the workspace.

Label Prospector fields as Prospector, separate from Common Room data. Prospector has no signals, scores or activity — don't infer any.

## Step 4: Web Search (Sparse Data Only)

Skip web search when Common Room returns rich data. When it's sparse (few properties, no activity, no scores), or the user asks for news or external context, search `"[company name]" news` for the last 30 days: funding, acquisitions, launches, executive changes.

## Step 5: Apply Reasoning (Pattern 4)

Compare the account's size, industry, tech stack and hiring to the ICP from the company context, and note timing signals (funding, trial status, an activity spike). Say which returned values each conclusion rests on.

## Step 5.5: Buying Committee (Pattern 5)

1. **List known contacts** at the account with commonroom_list_objects (contacts filtered by the organization): title, Spark persona, scores and recent activity.
2. **Map roles:** Champion, Economic Buyer, Technical Evaluator, End User or Gatekeeper. Use the Spark persona when present; otherwise infer from title and activity, and say it's inferred.
3. **Name the gaps** against the roles the deal needs, from the company context, or ask the user. Flag a champion who has left the company.
4. **Find candidates** for each gap among Prospector contacts at the account's domain, filtered by title and seniority. Show two or three per gap with title and why they fit.
5. **Save the chosen ones** with commonroom_create_object (prospectorContactId) and add them to a segment if asked, once the user approves the names (see Saving below). Then offer outreach (compose-outreach).

Output: a role map table (Role | Contact | Title | Engagement | Source of role) followed by Gaps and Candidates.

## Step 6: Produce Output

Every fact must come from a tool call. Include only sections Common Room returned data for; omit the rest.

```
## [Company Name] — Account Overview

**Snapshot**
[2–3 sentences: what they do, plan/stage, relationship status]

**Key Details**
[Employee count, industry, location, domain, revenue]

**CRM & Ownership** [If CRM fields returned]
[Owner, opp stage, ARR]

**Scores** [If scores returned]
[All available scores as raw values or percentiles]

**Signal Highlights** [If activity/signals exist]
[3–5 most important signals with dates]

**Top Contacts** [If contacts returned]
[Name | Title | Score | Latest activity — top 5 from the contact query; flag new arrivals and anyone who left]

**RoomieAI Research** [If `researchResults` returned]
[Primary summary; names of the other research topics]

**Recommended Next Steps**
[2–3 specific, signal-backed actions]
```

**Sparse or missing data:** show only what was returned and list what's missing (or "Not in your workspace"); don't fill the template. Add Prospector fields and web findings under their own labels. If the company isn't in Common Room, ask "Want me to save [Company] to Common Room?" and, if the user agrees, create the organization with commonroom_create_object, passing prospectorCompanyId when Prospector found it, otherwise the domain.

**Saving.** Ask before every write and show what will be written: the records, the fields and values, and any segment. Contacts and organizations upsert, so saving one that already exists updates it. Before creating a segment, look for an existing one with commonroom_list_objects. Report what was saved and anything rejected, with the reason.

## Reference Files

- **`references/signals-guide.md`** — signal type taxonomy and interpretation guide
````

</details>
