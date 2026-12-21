# オンボードチェックリスト

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/smb-onboard/reference/onboard-checklist.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/smb-onboard/reference/onboard-checklist.md`

# オンボードチェックリスト

## インタビュー7問

一度に1つを尋ねます。 移動する前に、完全な回答を待ってください。 答えが漠然としている場合は、1つのフォローアップは良いです。 ドリルしないでください。

1. **業界・ビジネスタイプ** 「どんな事業を運営していますか? ワンライナーを教えてください」
2. **チーム サイズ。** 「自分を含めて、何人の人が一緒に働くのか」
3. **頭痛の3つをトップに。** 「今は3大頭痛のことです。その時を食べるか、夜に起き続けること」
4. **既に使用中のツール。** 「ツールが日々使用しているのは? ブックキー作成ソフトウェア, メール, オンラインストアや販売のポイント, CRM, チームチャット...」カテゴリー別に尋ねる, 決して製品名で. 所有者はベンダーの名前.
5. **プレファード・アカデミー** 「毎日、週、またはあなたが尋ねるときだけ、チェックインしたいですか?」
6. **ウェブサイトとブランドをイメージ。** 実行する `brand-style` 熟練したウェブサイトのリンクは、自動パルスロゴ、色、タグラインをリンクします。サイトがないと、プレーンワードの説明(「森林緑とクリーム」)が色に翻訳されます。コード、ピッカー、またはアップロードを決して解約しないでください。ライブプレビューとしてステップ6倍のウェルカムページ。
7. **出力形式。** 実行する `brand-style` ステップ4 — 6ウェイの複数の選択:視覚的アーティファクト(デフォルト)/ワード文書/マークダウン/ノーションページ/ Canva Docs/スキルに最適な。 答えを1つとして保存します。 `visual artifacts` , `docx` , `md` , `notion` , `canva` , `best for skill` .

所有者が時間に短い場合、質問1、3、4に圧縮してください。これらの3つは最も下流スキルを養います。スキップされた質問はデフォルトを維持します(出力のビジュアルページ)。

---

## コネクターの優先行列

オーナーの指示された頭痛を最初にリンクするためのツールの2 **コンテンツ**にマップします。プラグインは、カテゴリ内のベンダーをお勧めしません( `../../../shared/connector-neutrality.md`):所有者が既に使用しているものを求め、それを接続します。

| 第一次頭痛 | ファーストカテゴリー | 第2カテゴリー | 価値あるレシピ |
|---|---|---|---|
| キャッシュフロー/請求書作成 | 会計の ledger | お支払いまたは販売ポイント | `cash-flow-snapshot` |
| 顧客フォローアップ | CRM | 電子メール | `lead-triage` — 成長の速勝、最初に電話をかける順位 |
| 採用・求人投稿 | 電子メール | カレンダー | `job-post-builder` |
| 組織の滞在 | デスクトップ(フォルダ設定) | 電子メール | デスクトップフォルダ構造デモ |
| シュッダリング積み過ぎ | カレンダー | 電子メール | `business-pulse` |
| オンライン・在庫販売 | 店頭または販売ポイント(注文と在庫を把握) | 会計の ledger | `inventory-planner` |
| 概要/不明 | 電子メール | 会計の ledger | `cash-flow-snapshot` |

顧客フォローアップ行のオプション3分の1: **リードデータと充実**、CRMのリードが会社の記録を運ぶとき、会社のサイズと業界に記入します。 これはメーターで計上されます(列ごとにクレジット)、だから、最初に尋ねることはありませんし、ここにベンダーによって名前付けられません - 所有者がすでに1つを持っている場合は、CRMの後に接続して、`lead-triage`それを使用します。 そうでなければ、レシピはそれなしで実行されます。

**カテゴリを埋める方法。** 所有者がそれのために使用しているものを尋ねる: *「簿記に使用することは何ですか?」* 3つのうちの1つは、この順序で、一度に1つの行でトレードオフと言いました。

1. **コネクターがあります** (カテゴリ表を参照してください。 `../../../shared/connector-neutrality.md` ) — 接続を案内します。
2. **わたしたちは、** — 提供 `build-connector` コネクタディレクトリをチェックし、Zapierを介して接続する。接続のロック解除とセットアップ時間にそれらがかかることを言う。
3. **Zapier 接続を望まない、またはそのカテゴリにツールがない** — レシピのゼロコレクターパス(CSV、貼り付けテキスト)を実行し、次のカテゴリに移動します。カテゴリの名前は、製品ではなく、それが深くなると言います。

所有者がサポートするツールに切り替えるのをお勧めしません。 「誰が手に入れるべきか?」と尋ねると、それは明示的な招待状です。カテゴリの各コネクタがアンロックされたもの、それぞれ同じ数の言葉で、アルファベット順に説明し、それらに選択を残します。

---

## レシピの選定

**初めて**コネクターがライブの直後に、既定値のレシピを実行します。2番目のコネクタは待機しません。セッション開始時に既にコネクターが有効になっている場合は、インタビューを開始する前に所有者の主ヘッドチップのマッチングされたレシピを実行してください。カテゴリによってキーをつけ、どのコネクタもそれを埋めます:

1. 任意の会計帳、または任意の支払い/POSTコネクタ → `cash-flow-snapshot`
2. すべてのCRM → `lead-triage` (オープンリードをランク, 今日のコールバックを推奨します。 — 何も書かれていません)
3. 注文と在庫を保有する店頭または店頭のコネクター → `inventory-planner` (株式データのない決済専用コネクタは、ラング1に所属していません)
4. どのメールコネクタ→未読請求書関連のメール、表面トップ3を検索
5. カレンダー → `business-pulse`
6. デスクトップのみ→デスクトップフォルダのセットアップを歩く、推奨構造を作成する

### コネクター固有のセットアップノート

これらは、そのレシピが実行できる前に、技術的なステップ1つのコネクタのニーズです。 彼らは優先順位ではありません。

- **QuickBooks `profile_info_required`:** QuickBooksがこのステータスを返す場合(従う) business_name または企業)、使用して下さい `quickbooks-profile-info-update` 面接質問1からオーナーの商号を持つツールが実行前に `cash-flow-snapshot` . レシピをスキップしないでください。 — 欠落した情報を最初に収集します。
- **HubSpotポータルの信頼性:** 実行前に `lead-triage` レシピとして, 1 つの連絡先をカウントします。 `search_crm_objects` コール (limit 1; 読みます `total`). ゼロは、レシピが空のリストをランク付けすることを意味します。1行で`manage_onboarding`(action `SET_GOAL`)を1行に示して、HubSpotの独自のセットアップを開始し、レシピを一度だけ使用して、所有者が好む場合は、貼り付けられたリードリスト上に存在します。 `get_user_details` も、 `onboarded` フラグを返します。HubSpot のガイド付きセットアップに関するヒントとして扱います。ただし、数百の連絡先を持つポータルは引き続き報告できます。 `onboarded: false` 一つだけのコネクタの技術的に信頼性のステップです。

### カントリー、通貨、および金融年 — 最初にレジャーから読み、その後、ストアフロント

最初のレジャーコネクタがライブしたら、レシピが実行し、要求せずにプロファイルの3つのローカフィールドを埋める前に組織レコードを読みます:QuickBooks `company_info`; ゼロ `get_organisation_info` と `get_organisation_financial_year` マイオーブ `myob_get_financial_year_dates` ; NetSuite `ns_getSubsidiaries`(国通貨と通貨;コネクタがそれを露出していない場合は、年末を尋ねてください。) 蔵書・書籍 `get_organization` ( `country_code` , `currency_code` と `fiscal_year_start_month` ,ゼロベースの月インデックス — 年末は、その月の最後の日です). コネクターの露出を取って下さい。

レジャーが接続されていないが、ストアフロントまたはPOSコネクタがない場合、代わりにショップレコードを読みます。 Shopify `get-shop-info`(国と通貨); 商店のレコードを`make_api_request`(`country`、`currency`)で囲む。 財政年末を持たせているので、面接中に1つのフィールドだけを尋ねてください。*「財政年が終わるとき?」* - 再アスクの国や通貨はしません。 ストアフロントは、どこにいてもピア( `../../../shared/connector-neutrality.md`)です。どの位が接続されているかを読んでください。

レジャーやストアフロントが接続されていない、またはレコードがフィールドを欠落している場合でも、インタビュー中に1つの質問をしてください。 *「どの国がビジネスで、どの通貨で請求書を請求しますか?」* 所有者が確認した後にのみ国の一般的な慣習に金融年がデフォルトを終了します。 規則とフィールドのフォーマットは、 `../../../shared/currency-and-locale.md` .

---

## 所有者プロファイル — ストレージ形式

見出しの下の `## Business context` にある [コワークセッションメモリ] ディレクトリにこのブロックを記述します。他のすべてのスキルは、マッチを見出してこのセクションを読みます。見出しの名前を変更したり、フィールド名を変更したりしないでください。

``````text
## 業務内容

- **業務内容:** `<one-liner — industry, product/service>`
- **サイズ:** `<number of people, including owner>`
- **トップ頭痛:** `<headache 1>` · `<headache 2>` · `<headache 3>`
- **接続されたツール:** `<comma-separated list of active connectors, by product name — "Trello", never a registration name like "small-business:trello">`
- **カントリー:** `<ISO 3166 two-letter code, e.g. GB, AU, NZ, US, CA>`
- **通貨:** `<ISO 4217 code the business invoices in, e.g. GBP, AUD, USD>`
- **年度末:** `<day and month, e.g. 30 June, 31 March, 31 December>`
- **週刊学年:** `<trigger phrase and day, e.g. "weekly check-in every Monday">`
- **ウェブサイト:** `<URL, if any>`
- **ブランド色:** `<primary and secondary colors, from the website or the owner's plain-words description, if any>`
- **ロゴ:** `<logo image URL pulled from the website, if any>`
- **出力設定:** <「ビジュアルアーティファクト」(デフォルト)、 "docx", "md", "notion", "canva", または "スキルのベスト">
- **ノクションの宛先:** `<the parent page or database the owner named for skill output, if the preference is "notion"; asked once, the first time a skill needs it>`
- **Canvaのブランドのキット:** `<the name and id of the Canva brand kit the owner chose for skill output, or "none", if the preference is "canva"; asked once, by brand-style Step 4 or the first time a skill needs it>`
- **オンボード:** `<YYYY-MM-DD>`
``````

メモリファイルが既に存在している場合は、`## Business context`セクションのみを承認または更新します。他のコンテンツには触れないでください。

**以前のプロフィールでセッションを返します。** ブロックが存在しても、国や通貨、または金融年末の線がない場合(これらのフィールドが存在する前に書かれたプロファイル)、接続されている場合は、レジャーからそれらを読みます。それ以外の場合は、局所的な質問を尋ね、それら3つのフィールドだけを更新してください。 再インタビューしないでください。

---

<details>
<summary>原文を開く</summary>

````text
# Onboard checklist

## The seven interview questions

Ask one at a time. Wait for the full answer before moving on. One follow-up is fine if an answer is vague; do not drill further.

1. **Industry and business type.** "What kind of business do you run? Give me the one-liner."
2. **Team size.** "How many people work with you, including yourself?"
3. **Top three headaches.** "What are your three biggest headaches right now — the things that eat your time or keep you up at night?"
4. **Tools already in use.** "Which tools do you already use day-to-day? Your bookkeeping software, email, online store or point of sale, a CRM, team chat…" Ask by category, never by product name. The owner names the vendors.
5. **Preferred cadence.** "How would you like me to check in — daily, weekly, or only when you ask?"
6. **Website and brand look.** Run the `brand-style` skill's capture-and-preview flow (Steps 2–3 there): a pasted website link auto-pulls logo, colors, and tagline; with no site, a plain-words description ("forest green and cream") is translated to colors. Never hex codes, pickers, or uploads. The welcome page in Step 6 doubles as the live preview.
7. **Output format.** Run `brand-style` Step 4 — the six-way multiple choice: visual artifacts (default) / Word docs / markdown / Notion pages / Canva Docs / best for the skill. Store the answer verbatim as one of: `visual artifacts`, `docx`, `md`, `notion`, `canva`, `best for skill`.

If the owner is short on time, compress to questions 1, 3, and 4 — those three feed the most downstream skills. Skipped questions keep their defaults (visual pages for output).

---

## Connector priority matrix

Map the owner's stated headache to the two **categories** of tool to link first. The plugin never recommends a vendor inside a category (`../../../shared/connector-neutrality.md`): it asks what the owner already uses, and connects that.

| Primary headache | First category | Second category | Prove-value recipe |
|---|---|---|---|
| Cash flow / invoicing | Accounting ledger | Payments or point of sale | `cash-flow-snapshot` |
| Customer follow-up | CRM | Mail | `lead-triage` — the growth quick-win, ranks who to call back first |
| Hiring / job posts | Mail | Calendar | `job-post-builder` |
| Staying organized | Desktop (folder setup) | Mail | Desktop folder structure demo |
| Scheduling overload | Calendar | Mail | `business-pulse` |
| Selling online / stock | Storefront or point of sale (holds orders and stock) | Accounting ledger | `inventory-planner` |
| General / unsure | Mail | Accounting ledger | `cash-flow-snapshot` |

One optional third category for the customer follow-up row: **lead data and enrichment**, which fills in company size and industry when the CRM's leads carry no company record. It is metered (credits per row), so it is never the first ask and never named by vendor here — if the owner already has one, connect it after the CRM and `lead-triage` uses it; if not, the recipe runs without it.

**How to fill a category.** Ask what the owner uses for it: *"What do you use for bookkeeping?"* Then one of three, in this order, said once with the trade-off in one line:

1. **We have the connector** (see the category table in `../../../shared/connector-neutrality.md`) — guide the connection.
2. **We do not** — offer `build-connector`, which checks the connector directory and connects through Zapier otherwise. Say what the connection unlocks and what it costs them in setup time.
3. **They do not want the Zapier connection, or have no tool in that category** — run the recipe's zero-connector path (CSV, pasted text) and move to the next category. Name the category, not a product, when saying what would make it deeper.

Never suggest the owner switch to a tool we support. If they ask "which one should I get?", that is an explicit invitation: describe what each connector in the category unlocks, in the same number of words each, alphabetically, and leave the choice with them.

---

## Recipe selection

Run the prove-value recipe immediately after the **first** connector is live — do not wait for the second. If connectors are already active at session start, run the matched recipe for the owner's primary headache before beginning the interview. Keyed by category, whichever connector fills it:

1. Any accounting ledger, or any payments / point-of-sale connector → `cash-flow-snapshot`
2. Any CRM → `lead-triage` (rank the open leads, recommend today's callbacks — nothing is written back)
3. Any storefront or point-of-sale connector that holds orders and stock → `inventory-planner` (a payments-only connector with no stock data belongs under rung 1)
4. Any mail connector → search for unread invoice-related emails, surface top 3
5. Calendar → `business-pulse`
6. Desktop only → walk Desktop folder setup, create recommended structure

### Connector-specific setup notes

These are technical steps one connector needs before its recipe can run. They are not preferences.

- **QuickBooks `profile_info_required`:** if QuickBooks returns this status (missing business_name or industry), use the `quickbooks-profile-info-update` tool with the owner's business name from interview question 1 before running `cash-flow-snapshot`. Do not skip the recipe — collect the missing info first.
- **HubSpot portal readiness:** before running `lead-triage` as the recipe, count contacts with one `search_crm_objects` call (limit 1; read `total`). Zero means the recipe would rank an empty list: say so in one line, offer `manage_onboarding` (action `SET_GOAL`) to start HubSpot's own setup, and run the recipe only once contacts exist — or on a pasted lead list if the owner prefers. `get_user_details` also returns an `onboarded` flag; treat it as a hint about HubSpot's guided setup, not as the test, because a portal with hundreds of contacts can still report `onboarded: false`. This is a technical readiness step for one connector, not a preference.

### Country, currency, and financial year — read from the ledger first, then the storefront

Once the first ledger connector is live, read the organisation record before the recipe runs and fill the three locale fields in the profile without asking: QuickBooks `company_info`; Xero `get_organisation_info` and `get_organisation_financial_year`; MYOB `myob_get_financial_year_dates`; NetSuite `ns_getSubsidiaries` (country and currency; ask for the year end if the connector does not expose it); Zoho Books `get_organization` (`country_code`, `currency_code`, and `fiscal_year_start_month`, a zero-based month index — the year end is the last day of the month before it). Take what the connector exposes.

If no ledger is connected but a storefront or point-of-sale connector is, read its shop record instead — Shopify `get-shop-info` (country and currency); Square the merchant record via `make_api_request` (`country`, `currency`). Neither holds a financial year end, so ask that one field alone during the interview: *"When does your financial year end?"* — do not re-ask country or currency. Storefronts are peers here as everywhere (`../../../shared/connector-neutrality.md`): read whichever is connected.

If neither a ledger nor a storefront is connected, or the record is missing a field, ask one question during the interview: *"Which country is the business in, and what currency do you invoice in?"* Financial year end defaults to the country's common convention only after the owner confirms it. The rule and the field formats are in `../../../shared/currency-and-locale.md`.

---

## Owner profile — storage format

Write this block to the Cowork session memory directory under the heading `## Business context`. Every other skill reads this section by heading match. Do not rename the heading or change the field names.

```markdown
## Business context

- **Business:** <one-liner — industry, product/service>
- **Size:** <number of people, including owner>
- **Top headaches:** <headache 1> · <headache 2> · <headache 3>
- **Connected tools:** <comma-separated list of active connectors, by product name — "Trello", never a registration name like "small-business:trello">
- **Country:** <ISO 3166 two-letter code, e.g. GB, AU, NZ, US, CA>
- **Currency:** <ISO 4217 code the business invoices in, e.g. GBP, AUD, USD>
- **Financial year end:** <day and month, e.g. 30 June, 31 March, 31 December>
- **Weekly cadence:** <trigger phrase and day, e.g. "weekly check-in every Monday">
- **Website:** <URL, if any>
- **Brand colors:** <primary and secondary colors, from the website or the owner's plain-words description, if any>
- **Logo:** <logo image URL pulled from the website, if any>
- **Output preference:** <"visual artifacts" (default), "docx", "md", "notion", "canva", or "best for skill">
- **Notion destination:** <the parent page or database the owner named for skill output, if the preference is "notion"; asked once, the first time a skill needs it>
- **Canva brand kit:** <the name and id of the Canva brand kit the owner chose for skill output, or "none", if the preference is "canva"; asked once, by brand-style Step 4 or the first time a skill needs it>
- **Onboarded:** <YYYY-MM-DD>
```

If a memory file already exists, append or update only the `## Business context` section. Do not touch other content.

**Return sessions with an older profile.** If the block exists but has no Country, Currency, or Financial year end line (profiles written before these fields existed), read them from the ledger if one is connected, otherwise ask the one locale question, and update only those three fields. Do not re-interview.
````

</details>
