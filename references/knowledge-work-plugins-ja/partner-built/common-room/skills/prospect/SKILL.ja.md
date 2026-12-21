# 見込み客を探す

[総合目次](../../../../README.md) ｜ [Common Roomによる顧客調査](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/common-room/skills/prospect/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/common-room/skills/prospect/SKILL.md`

## 定義情報

- 登録名　`prospect`
- 用途　「Common RoomのProspectorを使用してターゲットを絞ったアカウントまたは連絡先リストを作成して、Common Roomとセグメントに合ったものを保存します。 「基準」にマッチする企業を見つける」のトリガー、「見込み客リストをビルドする」、 「会社の種類で連絡先を検索」、 「会社を雇う会社を表示する」、 「これらをCommon Roomに保存」、 「セグメントでこれらを入力」、 「この出席者リストを修飾する」、 「これらのドメインをコア」、 「これらのリードは、当社のICP'、または任意のリスト構築リクエストに適合する」。


# 提案

**会社の文脈** とは、ユーザーが販売している会社と、それが(その ICP) に売る人を意味します。ステップがそれを使用したときにのみそれをロードします(フィット、ICP または位置決め)、単なる検索ではありません。 `Me.company` 会社の名前、ドメイン、および要約を与えます。 それが空の場合、組織として会社を調べて、Webを検索します。 どちらのヘルプも、セッションごとに一度ユーザーを尋ねます。

## 重要な分岐:2つのオブジェクトタイプ

クエリを実行する前に、どの人がプレイしているかをセットします。

- **`ProspectorCompany`** — 企業 **和室は、** . 理工学的および技術的フィルタとフィールドのみ (産業、サイズ、地理学、資金調達、収益、技術スタック)。 信号、スコアまたは活動なし。 ネットの新しいリスト、領土計画、およびトップ・オブ・ファンネルの拡張に使用する。
- **`Organization`** — 企業 **既にワークスペースに** . シグナル、スコア、セグメント、CRM、カスタムフィールドフィルタを追加します。既存のパイプライン内で暖かいアカウントの優先順位付け、拡張候補および意図の使用。

リクエストが「今月AIエンジニアを雇う企業を表示」と判断できる場合は、以下の手順でお問い合わせください。
> 「Common Roomではなく、ネットニュー企業を探し、既にワークスペースにアカウントをフィルタリングする」

## ステップ0:ユーザーコンテキスト(Me)をロードする

ユーザーのセグメントを取得するには、`Me` オブジェクトを取得します。`Organization` レコード(CR のアカウント既に)を調べる場合は、ユーザーはより広範な検索を求める場合を除き、「マイ セグメント」内でフィルタリングするデフォルトです。

## ステップ1: 基準をターゲットとするギャザー

条件が既に提供されている場合は、続行します。それ以外の場合は、会社規模、業界、職歴、地域、製品活動などの信号、または最近の資金調達や求人投稿などの意図を尋ねてください。

オブジェクトタイプごとにフィルタのcommonroom_get_catalogをチェックします。

**一見検索:** ユーザーが「[X]のような企業を見つける」と尋ねた場合、まず、Common Roomの参照会社を調べます。 そこにいなければ、それをプロスペクターで見つけて下さい( `ProspectorCompany` とりあえず `groupWebsite` `eq` ドメイン(正確なマッチ) `like` 不関連企業を返す)、要求 `description` , `employees` , `revenueRange` , `subIndustry` , `technologies` とりあえず `location` )、Web検索は何も返さない場合にのみ使用します。 業界、従業員の範囲、技術スタック、資金調達段階、地理を抽出し、フィルタ基準として提案し、検索を実行する前にどの問題が確認されているかを確認します。

## ステップ2: 精製

50以上の結果で、フィルタをまとめて絞り込みます。 5よりも少ない5つで、クレーターをリラックスさせます。 それぞれのフォローアップを現在のフィルターに変更として適用し、新しい検索ではありません。

## ステップ3: クエリと現在の結果を実行します

シグナル強度でソートするか、アルファベットではなく利用可能なスコアに収まる。クエリが返されたものだけを表示("-" フィールドを欠落させる)、そして 1 つのリストで`ProspectorCompany`と`Organization`のフィールドを混合してはならない。

**「プロスペクター企業」の業績について**

| 営業品目 | ドメイン | 業界トップ | 寸法: | 資本調達 | 返品について | 所在地:東京都 |
|---------|--------|----------|------|---------------|---------|----------|

**組織の「(CR)」結果について:**

| 営業品目 | 業界トップ | 寸法: | トップ信号 | 信号の日付 | スコア | CRMステージ |
|---------|----------|------|-----------|-------------|-------|-----------|

データの薄い、または最新の信号が90日以上ある場合、任意の結果にフラグを付けます。

## ステップ3.5:ネット新規の結果を記入

のために `ProspectorCompany` 結果、要求 `primaryWebsite` , `employees` , `revenueRange` , `subIndustry` , `technologies` , `raised` とりあえず `location` クエリ自体(デフォルトはのみです) `id` とりあえず `name` )、つまり2番目の呼び出しは必要ありません。

それから、最近のニュースのためにトップ3〜5で迅速なWeb検索を実行します。資金、製品起動、リーダーシップの変更 - プロスペクターがカバーしません。各会社の隣に簡単な注釈として発見を含める。

## ステップ4:次のステップを提供

結果を Common Room とセグメント (Step 5) に保存し、上 3～5 のアウトリーチをドラフトして、それらのどれかについて完全なアカウントの簡単な説明を実行し、基準を絞り込み、または CSV としてリストをフォーマットします。

## ステップ5:リストを保存(売主が尋ねるとき)

売り手の承認なしに保存またはセグメント化されていない。 レコード、フィールド、セグメントのいずれかが表示されます。

1. **ドウディプ。** ドメイン別新規会社( commonroom_list_objects)で各ネットニュー会社をチェックしてください。各結果が新しいか、既にコモンズルームにマークします。既存の企業は、所有者とセグメントを表示します。
2. **フィットチェック** それぞれの新しい結果については、販売者の基準と会社のコンテキストから ICP を満たしているか、決定したフィールドの名前を命じるかどうかを言います。保存またはスキップをお勧めします。
3. **保存します。** 承認された企業を作成し、連絡をとります commonroom_create_object , 客観者を通過する会社IDまたは探査者連絡先ID名、ドメイン、タイトル、およびしっかりした写真が記入します。
4. **セグメント。** 既存のセグメントを使用するか、または作成するかどうかを尋ねます。
   - 基準が Common Room フィルターにマップされた場合、それらのフィルターから構成されるセグメントを commonroom_create_segment つまり、企業がマッチングを開始したり、マッチングを中止したりするという流れにとどまる。
   - それ以外の場合は、フィルタなしでセグメントを作成し、保存されたレコードをcommonroom_update_objectで追加します。
   - チームセグメントでは、どのチームに対しても、そのフィールドがレコードとレコードを返すか、各割り当てのホームにピン留めするか、そして「マイセグメント」にピン留めするかを尋ねます。(このツールは両方の回答を必要とします)。 PersonaIds、代入、addToHome および addToMySegments を設定します。
5. **レポート** 保存、既に存在し、セグメントに追加、スキップ、失敗。

## リストモード: 売り手が持ち込むリストを修飾する

売り手がメールを貼り付けたり、メールを添付したりする場合、LinkedIn URLまたはドメイン - イベント参加者、ウェビナー登録者、インバウンドドメイン - ではなく、基準:

1. **リストを読んでください。** 1行ごとに1つの識別子を見つけます:メール、LinkedIn URLまたはドメイン。 レポート列は1つなしで、電子メールやドメインが名前から推測しません。
2. **新しく知られるスプリット。** 各行をcommonroom_list_objectsでチェック(メール、ドメインによる組織)。既知のレコードはスコア、所有者、セグメント、シグナルを保持します。
3. **新たな視点を調べる** ドメイン: `ProspectorCompany` with `groupWebsite` `eq` ドメイン(正確な一致) `like` 不関連企業を返す)、要求 `description` , `employees` , `revenueRange` , `subIndustry` , `technologies` とりあえず `location` 、プラス `primaryWebsite` クエリごとの最大25ドメインがクエリとして `or` グループ `eq` 句;マッチの結果は列にバック `primaryWebsite` . 人: `ProspectorContact` によって `fullName` と `companyDomain` 行が両方あるとき; 検査官はメールやLinkedIn URLだけで検索できないので、それらの行を「見ていない」とラベル付けます。 ノリードの行を、ラベルを付けたままにしてください。
4. **スコアの適合** 会社のコンテキストや売り手の基準からICPに対して:強く、可鍛性、または不明な点は、決定した1つまたは2つのフィールドに命名します。会社名だけでは得ません。
5. **プレゼン** 最初に強い, カウント付き:
   | お名前・会社名 | 識別子 | CR?? | フィット | おすすめの理由 | 提案された行動 |
6. **保存する** ステップ5で承認された行は、ステップ3が1つ見つかったときに、独自のメール、LinkedIn URLまたはドメインまたはそのプロスペクターIDからそれぞれ作成し、強力な連絡先を登録したり、コールリスト(連絡先)に追加したりすることができます。

大型リスト: 25のバッチで作業し、進捗を報告する。

## 参照ファイル

- **`references/prospect-guide.md`** — フィルタの種類、信号ベースのソート、オブジェクト型差別、リスト構築戦略

---

<details>
<summary>原文を開く</summary>

````text
---
name: prospect
description: "Build targeted account or contact lists using Common Room's Prospector, and save the ones that fit to Common Room and a segment. Triggers on 'find companies that match [criteria]', 'build a prospect list', 'find contacts at [type of company]', 'show me companies hiring [role]', 'save these to Common Room', 'put these in a segment', 'qualify this attendee list', 'score these domains', 'which of these leads fit our ICP', or any list-building request."
---

# Prospecting

**Company context** means what the user's company sells and who it sells to (its ICP). Load it only when a step uses it (fit, ICP or positioning), not for plain lookups. `Me.company` gives the company's name, domains and a summary; if that's empty, look the company up as an Organization, then search the web; if neither helps, ask the user once per session.

## Critical Distinction: Two Object Types

Settle which one is in play before running a query:

- **`ProspectorCompany`** — companies **not yet in Common Room**. Firmographic and technographic filters and fields only (industry, size, geography, funding, revenue, tech stack); no signals, scores or activity. Use for net-new lists, territory planning and top-of-funnel expansion.
- **`Organization`** — companies **already in the workspace**. Adds signal, score, segment, CRM and custom-field filters. Use for prioritizing warm accounts, expansion candidates and intent within existing pipeline.

When a request could mean either ("Show companies hiring AI engineers this month"), ask:
> "Are you looking for net-new companies not yet in Common Room, or filtering accounts already in your workspace?"

## Step 0: Load User Context (Me)

Fetch the `Me` object to get the user's segments. When prospecting against `Organization` records (accounts already in CR), default to filtering within "My Segments" unless the user asks for a broader search.

## Step 1: Gather Targeting Criteria

If criteria are already provided, proceed. Otherwise ask what they're looking for: company size, industry, job titles, region, signals such as product activity, or intent such as recent funding or job postings.

Check commonroom_get_catalog for the filters each object type has.

**Lookalike search:** If the user asks to "find companies like [X]", first look up the reference company in Common Room. If it isn't there, find it in Prospector (`ProspectorCompany` with `groupWebsite` `eq` the domain (exact match; `like` returns unrelated companies), requesting `description`, `employees`, `revenueRange`, `subIndustry`, `technologies` and `location`), and use web search only if that returns nothing. Extract its industry, employee range, tech stack, funding stage and geography, propose those as filter criteria, and have the user confirm which matter before running the search.

## Step 2: Refine

With 50 or more results, summarize and suggest a filter to narrow by; with fewer than 5, name the criterion to relax. Apply each follow-up as a change to the current filter, not a new search.

## Step 3: Run the Query and Present Results

Sort by signal strength or fit score where available, not alphabetically. Show only what the query returned ("—" for missing fields), and never mix `ProspectorCompany` and `Organization` fields in one list.

**For `ProspectorCompany` (net-new) results:**

| Company | Domain | Industry | Size | Capital Raised | Revenue | Location |
|---------|--------|----------|------|---------------|---------|----------|

**For `Organization` (in CR) results:**

| Company | Industry | Size | Top Signal | Signal Date | Score | CRM Stage |
|---------|----------|------|-----------|-------------|-------|-----------|

Flag any results where data is thin or the most recent signal is older than 90 days.

## Step 3.5: Fill In Net-New Results

For `ProspectorCompany` results, request `primaryWebsite`, `employees`, `revenueRange`, `subIndustry`, `technologies`, `raised` and `location` in the query itself (defaults are only `id` and `name`), so no second call is needed.

Then run a quick web search on the top 3–5 for recent news — funding, product launches, leadership changes — which Prospector doesn't cover. Include findings as brief annotations next to each company.

## Step 4: Offer Next Steps

Offer to save the results to Common Room and a segment (Step 5), draft outreach for the top 3–5, run a full account brief on any of them, refine the criteria, or format the list as CSV.

## Step 5: Save the List (When the Seller Asks)

Nothing is saved or segmented without the seller's approval. Show what will be written: the records, the fields and the segment.

1. **Dedupe.** Check each net-new company by domain with commonroom_list_objects. Mark each result as new or already in Common Room; for existing ones, show the owner and segments.
2. **Check fit.** For each new result, say whether it meets the seller's criteria and the ICP from the company context, naming the fields that decided it. Recommend save or skip.
3. **Save.** Create the approved companies and contacts with commonroom_create_object, passing prospectorCompanyId or prospectorContactId so name, domain, title and firmographics fill in.
4. **Segment.** Ask whether to use an existing segment or create one.
   - If the criteria map to Common Room filters, offer a segment built from those filters with commonroom_create_segment, so it stays current as companies start or stop matching.
   - Otherwise create a segment with no filter and add the saved records with commonroom_update_object, up to 100 per call.
   - For a team segment, ask which teams it's for and which owner field matches records to reps, and whether to pin it to each assignee's Home and to their "My segments" (the tool needs both answers). Set personaIds, assignment, addToHome and addToMySegments.
5. **Report.** Saved, already existed, added to segment, skipped, failed.

## List Mode: Qualify a List the Seller Brings

When the seller pastes or attaches emails, LinkedIn URLs or domains — event attendees, webinar registrants, inbound domains — instead of criteria:

1. **Read the list.** Find one identifier per row: email, LinkedIn URL or domain. Report rows without one; never guess an email or domain from a name.
2. **Split known from new.** Check each row with commonroom_list_objects (contacts by email, organizations by domain). Known records keep their scores, owner, segments and signals.
3. **Look up the new ones in Prospector.** Domains: `ProspectorCompany` with `groupWebsite` `eq` the domain (exact match; `like` returns unrelated companies), requesting `description`, `employees`, `revenueRange`, `subIndustry`, `technologies` and `location`, plus `primaryWebsite`, with up to 25 domains per query as an `or` group of `eq` clauses; match results back to rows by `primaryWebsite`. People: `ProspectorContact` by `fullName` and `companyDomain` when the row has both; Prospector can't be searched by email or LinkedIn URL alone, so label those rows "not looked up". Keep not-found rows, labeled.
4. **Score fit** against the ICP from the company context or the seller's criteria: Strong, Possible, Poor or Unknown, naming the one or two fields that decided it. Never score from a company name alone.
5. **Present** Strong first, with counts:
   | Name / Company | Identifier | In CR? | Fit | Why | Proposed action |
6. **Save** the approved rows with Step 5, creating each from its own email, LinkedIn URL or domain or its Prospector ID when step 3 found one, and offer to enroll the Strong-fit contacts or add them to a call list (contact-actions).

Large lists: work in batches of 25 and report progress.

## Reference Files

- **`references/prospect-guide.md`** — filter types, signal-based sorting, object type distinctions, and list-building strategies
````

</details>
