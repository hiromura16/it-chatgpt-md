# コンテンツ戦略を立てる

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/content-strategy/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/content-strategy/SKILL.md`

## 定義情報

- 登録名　`content-strategy`
用途
  PayPalとQuickBooksから販売データを分析し、トップパフォーマーを見つけます。
  スロー・ムーバー、季節感の層、30日優先の演出
  コンテンツの簡単な:プッシュする、実行するオファー、保持するもの。 戦略的
  出力のみ — カレンダーやアセットなし。ユーザーが投稿するものを要求するときに使用してください。
  コンテンツプランをしたい、販売しているものや、今月のプロモーションをお願いする。


# コンテンツ戦略

## クイックスタート

SMBの所有者が「今月投稿すべきこと」や「私のコンテンツプランとは何か?」と尋ねるとき、このスキル:

1. **売上データを引き出す** QuickBooks または PayPal (transaction History, products/service) から
2. **パターンを特定する** — 売れる商品、スローブロッカー、季節トレンド
3. **コンテキスト内のレイヤー** — 季節性(ユーザー認証または業界ベンチマーク)、過去のパフォーマンス
4. **30日分の短い時間で制作** — プッシュするもの、保持するもの、考慮すべきもののランク付けされた推奨事項
5. **所有者の承認を得る** 資産生成のための簡単なフィードの前に `social-content-engine`

出力は戦略的です。カレンダーのスケジューリング、クリエイティブアセットなし。

---

## 作業の流れ

### ステップ1: 事前フライトチェック(QuickBooksのみ)

QuickBooks を使用する場合、ビジネスプロファイルが設定されていることを確認します。

1. コール `company-info` チェックをするために、 `Industry` がポップアップされているかどうかをチェックします。
2. 行方不明または「未知」の場合:
   - 質問:「正しい季節性ベンチマークを引くために、ビジネスカテゴリが必要です。業界はどのような業種ですか?」 (例えば、小売、サービス、SaaS)
   - コールセンター `quickbooks-profile-info-update` ユーザーの業界と
   - 確認:「更新履歴書。売上データを引き出す準備ができました」
3. プロフィールが設定されている場合は、ステップ2に進みます。

**注意:** PayPalとSquareはプロファイルのセットアップを必要としません。

### ステップ2:優先度とメトリックの明確化

トリガーされたら、ユーザに尋ねます。

- **「演者を「トップ」に測定したいのはどうすればいいですか?**
  - 収益総額
  - 利益率で?
  - 営業速度(販売スピードが速い)で?
  - 上記の組み合わせ?

- **「季節感のあるパターンを心に置くか?」**
  - もしそうなら「彼らについて私を売る」(ユーザーの既知の季節性をキャプチャ)
  - いない場合:「カテゴリの業界ベンチマークを使用する」

### ステップ3:販売データを引き、分析する

認証されたコネクタ(QuickBooks、PayPal、またはSquare、ユーザーの選択)からデータをフェッチする:

- **日付範囲:** 過去90日間(または90日間以上)
- **エキス:** 商品名、販売日、売上、数量

**コネクター固有のノート:**

- **クイックブック:** 請求書のライン項目を `profit_loss_quickbooks_account` (前フライトセット業界コンテキスト) で取得します。行または `monthlyBreakdown` を読みます。応答の `totalExpenses` は 0 を実際の行に対して報告しますので、要約フィールドは読みません
- **ペイパル:** 商取引を経由して取得する `list_transactions` . *レート制限:* レート制限を打たれたら、30秒を一時停止し、一度再試行してください。まだブロックされていない場合は、「PayPalは料金が限られています。代わりにQuickBooksまたはSquareに切り替えたいですか、またはすでに引き抜かれた履歴データを続けることができますか?
- **スクエア:** 位置IDを最初に要求します。 `make_api_request(service="locations", method="list")` で利用可能な場所を発見し、各場所の注文を取得します。

**コネクターは全くありませんか。** これはまだ実行され、それはサポートされているパスです。 劣化したものではなく。 所有者に販売履歴をエクスポートし、それをアップロードするように依頼してください。 ラベルでエクスポートすると、実際にアプリで表示されます。

- **QuickBooks** — レポート、その後、「製品/サービス詳細による販売」レポート、最後の90日間に設定し、ExcelまたはCSVにエクスポート
- **PayPal** — 活動、ダウンロード、90日間にセットされた「完了した取引」をCSVとして設定
- **スクエア** — レポート、アイテム販売、90日間にセットされ、CSVとしてエクスポート

これらのいずれかの1つは、製品名、日付、収益、および通常はすべてのステップ3ニーズである数量を運ぶ。 過去に販売されたもののリストと大まかに動作する - つまり、読みが粗く、それを実行していると言う。

**フォールバック:** &lt;3ヶ月のデータの場合、SMBのカテゴリ(小売、サービス、電子商取引など)の業界向け季節性ベンチマークを使用する

識別:
- **トップ3～5名** (ユーザーが選択したメトリックにより)
- **ボトム3〜5スローブロッカー**(コンサイダー保持・リポジショニング)
- **トレンドアップ**(30日前の運動時間)
- **トレンドダウン**(閉塞)

### ステップ4:季節性における層

- **ユーザー認証:** 季節的なパターンを分かち合った場合、それらに対する体重の推奨事項
- **業界ベンチマーク:** 強固なユーザーデータのないカテゴリ(例:「Q1は税務サービスに強い」)
- **タイミング:** 季節パターンをベースとした30日以内にランプアップ/ダウンさせるべき旗製品

### ステップ5:30日間の簡単なビルド

構造:
- **エグゼクティブ・サマリー** (1～2 文:「ベストセラーは X と Y. 季節シフトから Z が始まる」)
- **硬いプッシュ**(トップ2〜3製品+推奨コンテンツアングル、例えば「ROIに関するケーススタディ」、「ビデオへの方法」)
- **着実に握って下さい**(中小演者、可視性を維持し、重力上昇しない)
- **転置または一時停止**(スロー・ムーバー、割引、バウンディング、またはパユース)
- **季節ごとの機会**(今月の予定は?)
- **おすすめのオファー**(データに基づくバンドル、割引、またはフリートライアル戦略)

試料長さ: **200〜400 単語** (長・長・長)

### ステップ6:所有者の承認と反復

オーナーに簡単な説明を提示してください。
- 「この試合をあなたの腸にしますか?」
- 「調整するのは?」
- 「資産生成のための社会的なコンテンツエンジンにこれを供給する準備は?」

必要に応じて反復;承認されると、構造化されたJSON(下流ツールの既読)として最終的な簡略化を戻します。

---

## より多くの情報源、および直接呼び出し

マッピングの`reference/v2_sources.md`を読みます。

- **ショップ** — SKU速度、変異性能、およびアセット生成下流に直流する製品イメージ
- **ストライプ** — サブスクリプションおよび収益の再調達、関連する場所

### 直接呼び出し

オーナーが売り上げを簡略に依頼したら、これを実行して、簡単な操作を戻します。どこにもルートしないでください。

## ゴッチャ&エッジケース

共通する落とし穴は [`reference/gotchas.md`](reference/gotchas.md) を参照してください。

---

## 使用例

作業事例(SaaS、小売、サービス)については、 [`reference/examples/`](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/content-strategy/reference/examples)を参照してください。

---

## 出力

**所有者の保存された出力設定ごとに30日間の簡単な説明を配信 — マークダウンファイルへのデフォルトは決してありません。** チェック `## Business context` ブロックの`Output preference` (共有スタイルのガイドルール, `../../shared/artifact-style.md` ):

- **ビジュアルアーティファクト(デフォルト):** 家のスタイルでHTMLページとして簡略化 — リードとして宣伝するもの, それぞれのピックの背後にある理由は、表数字で, そして、チャネルごとのプッシュ. 下流ツールのための構造化されたJSONは変更に沿って乗ります; それは他のスキルへの入力です, 第二の成果物ではありません.
- **docx / md / ノニオン / キャンバスの好み:** 同じ内容の形式 — DOCX またはマークダウンファイル、コネクター(名前付き宛先、上書きなし)で作成されるノクションページ、または Canva コネクタを介して作成したカンバ ドキュメント (日付に示されている新しいデザイン、テーブルがリストになる)。Notion や Canva が接続されていない場合は視覚的アーティファクトに戻り、理由は言う。
- **スキルのベスト:** ビジュアルアーティファクトを使用する — この出力は、偽りなく決定ページです。

## 簡単な後

30日分の簡単な説明は承認され、演技の準備が整います。 自然次のステップは「コンテンツを作る」です。 `social-content-engine` は、カレンダーと投稿の短い時間になります。 また、近所:この短い短い短い短い短いから1ショットのキャンペーンビルドで「この簡単な操作」( `canva-creator` )を実行し、「私のマーケティング作業」( `growth-pulse` )は、先月のプッシュが支払われるかどうかをチェックします。 ほとんどの3つでオファーを行い、すでにこのセッションを辞退したオーナーがオファーをスキップします。

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: content-strategy
description: >
  Analyzes sales data from PayPal and QuickBooks to find top performers and
  slow movers, layers in seasonality, and produces a prioritized 30-day
  content brief: what to push, what offers to run, what to hold. Strategic
  output only — no calendars or assets. Use when the user asks what to post,
  wants a content plan, asks what's selling, or what to promote this month.
---

# Content Strategy

## Quick start

When an SMB owner asks "what should I post this month?" or "what's my content plan?", this skill:

1. **Pulls sales data** from QuickBooks or PayPal (transaction history, product/service revenue by date)
2. **Identifies patterns** — top-selling products, slow movers, seasonal trends
3. **Layers in context** — seasonality (user-provided or industry benchmarks), past performance
4. **Produces a 30-day brief** — ranked recommendations of what to push, what to hold, what offers to consider
5. **Gets owner approval** before the brief feeds into `social-content-engine` for asset generation

The output is strategic only — no calendar scheduling, no creative assets.

---

## Workflow

### Step 1: Pre-flight check (QuickBooks only)

If using QuickBooks, verify the business profile is set up:

1. Call `company-info` to check if `Industry` is populated
2. If missing or "Unknown":
   - Ask: "I need your business category to pull the right seasonality benchmarks. What industry are you in?" (e.g., retail, services, SaaS)
   - Call `quickbooks-profile-info-update` with the user's industry
   - Confirm: "Profile updated. Ready to pull your sales data."
3. If profile is set, proceed to Step 2

**Note:** PayPal and Square do not require profile setup.

### Step 2: Clarify priorities & metrics

When triggered, ask the user:

- **"How do you want me to measure 'top performers'?"**
  - By total revenue?
  - By profit margin?
  - By sales velocity (how fast they're selling)?
  - Combination of the above?

- **"Do you have seasonality patterns in mind?"**
  - If yes: "Tell me about them" (capture user's known seasonality)
  - If no: "I'll use industry benchmarks for your category"

### Step 3: Pull and analyze sales data

Fetch data from the authenticated connector (QuickBooks, PayPal, or Square, user's choice):

- **Date range:** Last 90 days (or full history if <90 days available)
- **Extract:** Product/service name, date sold, revenue, quantity

**Connector-specific notes:**

- **QuickBooks:** Fetch invoice line items via `profit_loss_quickbooks_account` (pre-flight sets industry context). Read the rows or `monthlyBreakdown`; the response's `totalExpenses` reports 0 against real rows, so never read the summary fields
- **PayPal:** Fetch merchant transactions via `list_transactions`. *Rate-limiting:* If you hit rate limits, pause 30 seconds and retry once. If still blocked, gracefully offer: "PayPal is rate-limited. Would you like to switch to QuickBooks or Square instead, or I can continue with historical data I already pulled?"
- **Square:** Requires location ID first. Call `make_api_request(service="locations", method="list")` to discover available locations, then fetch orders for each location.

**No connectors at all?** This still runs, and it is a supported path — not a degraded one. Ask the owner to export their sales history and upload it. Name the export by the label they will actually see in the app:

- **QuickBooks** — Reports, then the "Sales by Product/Service Detail" report, set to the last 90 days, exported to Excel or CSV
- **PayPal** — Activity, then Download, set to the last 90 days, "Completed transactions" as CSV
- **Square** — Reports, then Item Sales, set to the last 90 days, exported as CSV

Any one of those carries product name, date, revenue, and usually quantity, which is everything Step 3 needs. A pasted list of what sold and roughly when also works — say plainly that the read is rougher, and run it.

**Fallback:** If <3 months of data, use industry seasonality benchmarks for the SMB's category (e.g., retail, services, e-commerce)

Identify:
- **Top 3–5 performers** (by user's chosen metric)
- **Bottom 3–5 slow movers** (consider holding or repositioning)
- **Trending up** (gaining momentum in last 30 days)
- **Trending down** (losing momentum)

### Step 4: Layer in seasonality

- **User-provided:** If they shared seasonal patterns, weight recommendations against them
- **Industry benchmarks:** For categories without strong user data (e.g., "Q1 is strong for tax services")
- **Timing:** Flag products that should ramp up/down in the next 30 days based on seasonal patterns

### Step 5: Build the 30-day brief

Structure:
- **Executive summary** (1–2 sentences: "Your best sellers are X and Y. Seasonal shift to Z is starting.")
- **Push hard** (Top 2–3 products + recommended content angle, e.g., "Case study on ROI", "How-to video")
- **Hold steady** (Middle performers; maintain visibility but no heavy lift)
- **Reposition or pause** (Slow movers; consider discounting, bundling, or pausing)
- **Seasonal opportunities** (What's coming next month that you should position for now)
- **Recommended offers** (Bundle, discount, or free-trial strategy based on data)

Example length: **200–400 words** (brief and actionable, not essay-length).

### Step 6: Owner approval & iteration

Present the brief to the owner. Ask:
- "Does this match your gut?"
- "Anything to adjust?"
- "Ready to feed this to social-content-engine for asset generation?"

Iterate if needed; once approved, return the final brief as structured JSON (ready for downstream tools).

---

## More sources, and direct invocation

Read `reference/v2_sources.md` for the mapping:

- **Shopify** — per-SKU velocity, variant performance, and product images that flow straight into asset generation downstream
- **Stripe** — subscription and recurring revenue, where relevant

### Direct invocation

If the owner asks for a sales brief, run this and return the brief. Don't route them anywhere.

## Gotchas & edge cases

See [`reference/gotchas.md`](reference/gotchas.md) for common pitfalls.

---

## Examples

See [`reference/examples/`](reference/examples/) for worked examples (SaaS, retail, services).

---

## Output

**Deliver the 30-day brief per the owner's stored output preference — never default to a markdown file.** Check the `## Business context` block's `Output preference` (shared style guide rule, `../../shared/artifact-style.md`):

- **Visual artifact (the default):** render the brief as an HTML page in the house style — what to promote as the lead, the why behind each pick with its numbers in tabular-nums, and the channel call per push. The structured JSON for downstream tools rides along unchanged; it is an input to other skills, not a second deliverable.
- **docx / md / notion / canva preference:** deliver the same content in that form — a DOCX or markdown file, a Notion page created via the connector (named destination, never overwriting), or a Canva Doc created via the Canva connector (a new design each run, named with the date; tables become lists); fall back to the visual artifact if Notion or Canva is not connected — and say that is why.
- **Best for skill:** use the visual artifact — this output is a decision page, not prose.

## After the brief

The 30-day brief is approved and ready to act on. The natural next step is "make the content" — `social-content-engine` turns the brief into the standing calendar and the posts. Also nearby: "run this brief" (`canva-creator`) for a one-shot campaign build from this exact brief, and "is my marketing working" (`growth-pulse`) to check whether last month's push paid off. Offer at most three, and skip any offer the owner already declined this session.

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
