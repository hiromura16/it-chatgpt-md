# 注目先の動向を追う

[総合目次](../../../../README.md) ｜ [Common Roomによる顧客調査](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/common-room/skills/watchlist/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/common-room/skills/watchlist/SKILL.md`

## 定義情報

- 登録名　`watchlist`
- 用途　「最終チェックから変更されたものの売り手のアカウントとチャンピオンを監視します。意図的でウェブ訪問、スコアジャンプ、新しい人々に従事し、雇用やニュース、機会の変更、左買い手、新しい会社に入社したチャンピオン - ニーズの行動をランク付けし、フォローアップをオフにします。 スケジュールされた実行として動作します。 今週のアカウントで変更されたもの、この週に新しいアカウントを「自分のチャンピオンがジョブを変えた」と、これらのアカウントを監視する「私のチャンピオンを追跡する」というトリガーは、「今日で動作するべきこと」です。


# ウォッチリスト

スケジュールされたタスクのプロンプト名がウィンドウに表示されると、毎週月曜日の朝のように、スケジュールされた実行に適しています。

**会社の文脈** とは、ユーザーが販売している会社と、それが(その ICP) に売る人を意味します。ステップがそれを使用したときにのみそれをロードします(フィット、ICP または位置決め)、単なる検索ではありません。 `Me.company` 会社の名前、ドメイン、および要約を与えます。 それが空の場合、組織として会社を調べて、Webを検索します。 どちらのヘルプも、セッションごとに一度ユーザーを尋ねます。

## ステップ 0: Watchlistを定義する

`Me` オブジェクトを取得します。 watchlist は、アカウント、チャンピオン、または両方です。
- **口座:** デフォルトは「マイセグメンテーション」または、売り手が所有するアカウント。または、名前のドメインのセグメントまたはリスト。
- **セグメント:** セグメント `Me.segments` コンタクトや組織を保持します。 スコープアカウントの問い合わせは `groupSegmentId` です。 それらのアカウントの連絡先については、組織グループをネスト(ネスト) `target` 「組織」と「組織」 `groupSegmentId` コンタクトフィルタで; `memberSegmentId` チャンピオンリストなどの連絡先を保持するセグメントのみにマッチします。 1 つが空に戻ったら、変更を報告しない前にセグメントの `entityCount` を確認してください。
- **鉛のスコア:** 売主がアカウントで利用するスコアをソートします。 スコアを objectType LeadScore にリストします。 明らかでないと一度尋ね、再使用してください。
- **チャンピオン:** ワークスペースが持つものを提案:「チャンピオン」または類似する連絡先(commonroom_list_objects、ObjectTypeタグでタグを探します)。 チャンピオンまたは経済バイヤースパークペルザ; クローズドウォンの機会に連絡先を連絡します。 Salesforceの機会がマッピングされている場合、セールスフォースの使用状況によるパワーユーザー、または販売者名をセグメント化します。

リストがフィルターによって定義されている場合は、commonroom_create_segment でセグメントとして保存するように申し出ます。これにより、現在の状態のままにし、その後から開始(売り手の承認を得て)を実行します。保存された watchlist セグメントを 1 つが存在するときに再利用します。

Window: 売り手が開始日を与えない限り、最後の7日間。見出しのウィンドウを言う。最後の実行が起こったときにレコードは何もない。スケジュールされた実行のために、スケジュールされたタスクのプロンプトは、そのウィンドウ(例えば「最後の月曜日」または「最後の7日」)の名前を付ける必要があります。それがどれだけ頻繁に実行するかに一致します。

## ステップ1:アカウントの変更

チェック commonroom_get_catalog 作業スペースが持っているフィールドのために; それらを推測しません. 一度にアカウントを調べないでください. 1つのクエリを実行します。 commonroom_list_objects 変化の1種類あたりクエリ, 全体の監視リストにスコープ付け (そのセグメントは、 `groupSegmentId` または `memberSegmentId` , または `companyWebsite` を持つドメイン) ウィンドウ:

| 変更点 | クエリ |
|---|---|
| 高度に意図したページ(優先順位、文書、セキュリティ、統合)にアクセス | ウィンドウの`groupWebVisitLastSeen`で組織し、それらページのために`groupWebVisitPagesViewed`によってフィルタリングされます。結果は訪問日を運ぶので、日付ではなく「ウィンドウ内の[ページ]を指示」としてこれらを報告します |
| 新規連絡先、特にシニアタイトルまたはアカウントが不足している購入ロール | ウォッチリストアカウントの連絡先(ネストされた組織グループと `groupSegmentId` または `companyWebsite` ) と `memberLastActivity` または `memberWebVisitLastSeen` 窓に、要求する `recentActivities` 開催予定のアクティビティ。お問い合わせの結果は、訪問日を一切持たず、Webサイトを「窓に映し出」と報告する。 |
| チャンピオンまたは買い手が去る、または新しい会社に加わって | ステップ0からセットされたチャンピオンの連絡先(そのタグは付いて) `memberLabelId` 、または現在の会社によって定義されていない連絡先セグメント `memberSegmentId` ) と `memberJobChangedAt` 最後の90日で、要求する `currentCompany` , `previousCompany` とりあえず `jobChangeDate` プロパティ(デフォルトでは返されない) 監視されたアカウントでこれをスコープアップしてはならない:古い会社にマッチしない連絡先。 チャンピオンセット無しで、出発が見つかりません。そう言う。 Step2 再利用する |
| 採用・資金調達・ニュース | **招聘人数:** ネストした組織〔`"JobOpening"`グループ(`jobOpeningFirstSeen`)、ステップ0のリードスコアでソート リクエストを要求しないでください `recentJobOpenings`; それは完全な仕事の説明を運びます。 トップ10アカウントでは、JoyOpeningクエリ(`organizationId` `eq`)で投稿を読んで、説明を出す`firstSeenAt`の降下、制限5]によってソートされます。 **ニュース** ネストされた組織 `"NewsItem"` グループ ( `newsPublishedAt` ウィンドウ)、同じリードスコアでソート。要求しない `recentNews` 口座数が多い(アカウントごとに約5KB) トップ10アカウントで、NewsItemクエリで記事を読みます() `organizationId` `eq` ソートされたアカウント `publishedAt` 降下、限界 5)。 「窓に抱える」か「窓のニュースで」と名付けて上位10を超えるマッチングアカウントをリストし、何枚も詳しく見ていないかを言う |
| スコアまたはインテントジャンプ。機会ステージまたは金額の変更 | ウィンドウ内の日付アクティビティやシグナルが表示される場所だけ |

`"recordCount"` を、合計のクエリのプロパティに追加し、最も上位 50 行で取得します。, ステップ 0 からリードスコアによってソートされます。; 組織は日付でソートできません。 スコアがなければ、行はランクされていないと言います。 マッチすると、時計リスト(一セグメント、または売主のみ)を狭くするために、いくつもの残っているか、オファーが表示されると言います。 上記の詳細は、アカウントのトップアカウントを1つのクエリに決して落ちません。

レポートは、データショーの変更のみ, その日付でそれぞれ. スコアとCRMフィールドは、歴史のない現在の値として戻ってきます, そう、古いように1を提示しません → 新; ウィンドウに日付アクティビティや信号がそれを表示するときだけ変更を呼び出す, そして、それ以外の場合は、コンテキストとして現在の値が表示されます.

## ステップ2:チャンピオンが移動

1. **移動を見つける** で `memberJobChangedAt` ステップ1からの結果; `previousCompany` と `currentCompany` 古い、新しい会社を贈る。 名称、旧会社、新会社、ドメイン、新タイトル、および`jobChangeDate`を保ちましょう。 つまり、移動が検出されたときではなく、新しいロールが開始された月です。 検出は数週間後から来ることが多いため、クエリは90日後に戻ってきます。 毎月「月・YYY」として、最新号を「月・祝」として、新規または一部を呼びかけないと報告します。 スケジュールされたタスクのプロンプトは、すでに報告されている動きをリストできます。それで、後でそれらをスキップします。 タイトルだけでは、決して動かない。
2. **新規会社を調べる** 共通ルーム:所有者、セグメント、顧客ステータス、およびオープン機会。 共通部屋ではない: それをプロスペクターで見つけて下さい( `ProspectorCompany` , `groupWebsite` `eq` ドメインから `currentCompany` 、要求する `description` , `employees` , `revenueRange` , `subIndustry` , `technologies` とりあえず `location` ). レートは、会社コンテキストと新しいタイトルのシニア性に強く、可搬または貧しい、それを決めたフィールドを命名する。

## ステップ3:ランクとプレゼント

レジテンシー、信号強度、適合および取引段階によってランク付けされる行為の価値がある3から5つの変更の最もと導きます。

``````text
## ウォッチリスト — [ウィンドウ]

### これらを操作する
| # | 口座・連絡先 | 変更内容 | いつか | 重要な理由 | 次のステップ |
|---|---|---|---|---|---|

### チャンピオンの動き
| コンタクト | から | にほんご | タイトル | 役割が始まりました | フィット | 次のステップ |
|---|---|---|---|---|---|---|

### 変更も
[1 行ずつ小切替えで1 行ずつ変更]

**変更無し:** [N] のアカウント、 [N] のチャンピオン(50 列のキャップにどのクエリがヒットしたら省略)。 カウントはその後動作できません)
``````

次の手順:
- **意図的または関与のスパイク:** 会計(アカウントリサーチ)を調べたり、従事者へのアウトリーチを起草(コンポーズアウトリーチ)
- **買い手または王者左:** 口座に注意してください。購入委員会のチェック (アカウントリサーチ)
- **チャンピオンは、顧客ではなく、強い適合動かしました:** 保存して、新しい会社で、チャンピオン・モッド・シーケンス(コンタクト・アクション)に加入
- **チャンピオンは、顧客や口座にオープン機会を移動しました。** 所有者に指示する。それらなしでシーケンスなし
- **チャンピオンが動かされて、可能な適合:** 保存して「チャンピオン — 移動」セクションに追加してレビュー
- **同じ信号を示す複数の連絡先:** それらを登録するか、コールリストにプッシュする(連絡先アクション)

## ステップ4: 承認されたものを書きなさい

売り手が選ぶ行だけを書き、その後に書かれているものを確認し、その理由で何が拒否されたのかを報告してください。
- 移動したチャンピオンのタイトルと会社を一緒に更新する commonroom_update_object またはそれらを一緒に作成するか commonroom_create_object ; 共有部屋にないと新しい会社を節約して下さい。
- commonroom_update_object で連絡先やアカウントをセグメントに追加します。必要に応じて、commonroom_create_segment でセグメントを作成します。
- チャンピオンを失ったアカウントにメモを追加 commonroom_create_object (objectType Note, OrganizationId) は、データが何であるかを日付とともに示している。

シーケンス、コールリスト、CRMエクスポートは、連絡先アクションを介して行きます。

---

<details>
<summary>原文を開く</summary>

````text
---
name: watchlist
description: "Monitor the seller's accounts and champions for what changed since the last check — intent and web visits, score jumps, new people engaging, hiring and news, opportunity changes, buyers who left, champions who joined a new company — rank what needs action, and hand off the follow-up. Works as a scheduled run. Triggers on 'what changed on my accounts', 'anything new on my accounts this week', 'which of our champions changed jobs', 'watch these accounts', 'track my champions', 'what should I work on today'."
---

# Watchlist

It suits a scheduled run, for example every Monday morning, when the scheduled task's prompt names the window.

**Company context** means what the user's company sells and who it sells to (its ICP). Load it only when a step uses it (fit, ICP or positioning), not for plain lookups. `Me.company` gives the company's name, domains and a summary; if that's empty, look the company up as an Organization, then search the web; if neither helps, ask the user once per session.

## Step 0: Define the Watchlist

Fetch the `Me` object. The watchlist is accounts, champions, or both:
- **Accounts:** default to "My Segments" or the accounts the seller owns; or a segment or list of domains they name.
- **Segments:** a segment in `Me.segments` holds contacts or organizations. Scope account queries with `groupSegmentId`. For contacts at those accounts, nest an Organization group (`target` "Organization") with `groupSegmentId` in the Contact filter; `memberSegmentId` only matches a segment that holds contacts, such as a champion list; if one comes back empty, check the segment's `entityCount` before reporting no changes.
- **Lead score:** sort by the score the seller uses for accounts. List the scores with objectType LeadScore; ask once if it isn't obvious, and reuse it.
- **Champions:** propose what the workspace has: contacts tagged "Champion" or similar (look up tags with commonroom_list_objects, objectType Tag); a Champion or Economic Buyer Spark persona; contacts on closed-won opportunities, if Salesforce opportunities are mapped; power users by product usage; or a segment the seller names.

If the list is defined by filters, offer to save it as a segment with commonroom_create_segment so it stays current and later runs start from it (with the seller's approval). Reuse a saved watchlist segment when one exists.

Window: the last 7 days, unless the seller gives a start date. Say the window in the heading. Nothing records when the last run happened. For a scheduled run, the scheduled task's prompt should name its window (for example "since last Monday" or "the last 7 days"), matching how often it runs.

## Step 1: Account Changes

Check commonroom_get_catalog for the fields the workspace has; never guess them. Don't look accounts up one at a time. Run one commonroom_list_objects query per kind of change, scoped to the whole watchlist (its segment with `groupSegmentId` or `memberSegmentId`, or its domains with `companyWebsite`) and to the window:

| Change | Query |
|---|---|
| Visits to high-intent pages (pricing, docs, security, integrations) | Organizations with `groupWebVisitLastSeen` in the window, filtered by `groupWebVisitPagesViewed` for those pages. The result carries no visit date, so report these as "visited [pages] in the window" rather than with a date |
| New contacts engaging, especially senior titles or a buying role the account lacked | Contacts at watchlist accounts (a nested Organization group with `groupSegmentId` or `companyWebsite`) with `memberLastActivity` or `memberWebVisitLastSeen` in the window, requesting `recentActivities` for dated activity. Contact results carry no visit date, so report a web visit as "visited in the window" |
| A champion or buyer leaving, or joining a new company | Contacts in the champion set from Step 0 (its tag with `memberLabelId`, or a contact segment that isn't defined by current company, with `memberSegmentId`) with `memberJobChangedAt` in the last 90 days, requesting `currentCompany`, `previousCompany` and `jobChangeDate` in properties (they aren't returned by default). Never scope this by the watched accounts: a contact who left no longer matches their old company. With no champion set, departures can't be found; say so. Step 2 reuses this |
| Hiring, funding and news | **Hiring:** Organizations with a nested `"JobOpening"` group (`jobOpeningFirstSeen` in the window), sorted by the lead score from Step 0. Don't request `recentJobOpenings`; it carries full job descriptions. For the top 10 accounts, read postings with a JobOpening query (`organizationId` `eq` that account, sorted by `firstSeenAt` descending, limit 5), which leaves descriptions out. **News:** Organizations with a nested `"NewsItem"` group (`newsPublishedAt` in the window), sorted by the same lead score; don't request `recentNews` across many accounts (about 5KB per account). For the top 10 accounts, read articles with a NewsItem query (`organizationId` `eq` that account, sorted by `publishedAt` descending, limit 5). List matching accounts beyond the top 10 by name as "hiring in the window" or "in the news in the window", and say how many weren't read in detail |
| Score or intent jumps; opportunity stage or amount changes | Only where a dated activity or signal in the window shows them |

Add `"recordCount"` to each query's properties for the total, and fetch at most the top 50 rows, sorted by the lead score from Step 0; Organization can't sort by date. Without a score, say the rows aren't ranked. When more match, say how many were left out and offer to narrow the watchlist (one segment, or only the accounts the seller owns). Beyond those detail lookups for the top accounts, never fall back to one query per account.

Only report changes the data shows, each with its date. Scores and CRM fields come back as current values with no history, so never present one as old → new; call it a change only when a dated activity or signal in the window shows it, and otherwise show the current value as context.

## Step 2: Champion Moves

1. **Find the moves** in the `memberJobChangedAt` results from Step 1; `previousCompany` and `currentCompany` give the old and new company. Keep name, previous company, new company and domain, new title, and `jobChangeDate`. That is the month the new role started, not when the move was detected; detection often comes weeks or months later, which is why the query looks back 90 days. Report every move as "role started [Month YYYY]", newest first, and never call one new or recent. A scheduled task's prompt can list moves already reported so later runs skip them. Never infer a move from a title alone.
2. **Check the new company.** In Common Room: owner, segments, customer status and any open opportunity. Not in Common Room: find it in Prospector (`ProspectorCompany`, `groupWebsite` `eq` its domain from `currentCompany`, requesting `description`, `employees`, `revenueRange`, `subIndustry`, `technologies` and `location`). Rate fit Strong, Possible or Poor against the company context and the seniority of the new title, naming the fields that decided it.

## Step 3: Rank and Present

Lead with the three to five changes most worth acting on, ranked by recency, signal strength, fit and deal stage.

```
## Watchlist — [window]

### Act on these
| # | Account / Contact | What changed | When | Why it matters | Next step |
|---|---|---|---|---|---|

### Champion moves
| Contact | From | To | New title | Role started | Fit | Next step |
|---|---|---|---|---|---|---|

### Also changed
[One line per account with a smaller change]

**No change:** [N] accounts, [N] champions (omit when any query hit the 50-row cap; the count can't be worked out then)
```

Next steps:
- **Intent or engagement spike:** research the account (account-research) or draft outreach to the person engaging (compose-outreach)
- **A buyer or champion left:** a note on the account and a buying committee check (account-research)
- **Champion moved, Strong fit, not a customer:** save them and the new company, then enroll in a champion-moved sequence (contact-actions)
- **Champion moved to a customer or an account with an open opportunity:** tell the owner; no sequence without them
- **Champion moved, Possible fit:** save and add to a "Champions — moved" segment for review
- **Several contacts showing the same signal:** enroll them or push them to a call list (contact-actions)

## Step 4: Write What's Approved

Write only the rows the seller picks, after they approve what will be written, and report what was written and anything rejected, with the reason:
- Update a moved champion's title and company with commonroom_update_object, or create them with commonroom_create_object; save the new company if it isn't in Common Room.
- Add contacts or accounts to a segment with commonroom_update_object; create the segment with commonroom_create_segment if needed.
- Add a note on an account that lost a champion with commonroom_create_object (objectType Note, organizationId), saying only what the data shows, with dates.

Sequences, call lists and CRM exports go through contact-actions.
````

</details>
