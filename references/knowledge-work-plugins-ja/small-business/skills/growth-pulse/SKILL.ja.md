# 成長状況を確認する

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/growth-pulse/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/growth-pulse/SKILL.md`

## 定義情報

- 登録名　`growth-pulse`
用途
  SMBオーナーの質問に答える - 成長エンジンは実際に機能していますか?
  チャネル、漏斗の転換、キャンペーンのリターン、ベストおよびによる販売の傾向を引っ張って下さい
  どんなものからでも、最も悪い実行製品や顧客からの感情が接続されている、
  今週の3つの成長アクションで終わる。 成長面
  金融面を覆うビジネスパルスのツイン。いつでもこれを使用してください
  キャンペーンが支払われるかどうか、マーケティングや販売がどのように行われるかを所有者に尋ねます。
  パイプラインが停滞している理由、なぜ、リードが来る場所、製品
  移動、または「私のマーケティングの仕事をしている」、「成長チェック」など、何かを言う
  「ファネルの考え方」や「来月はお金を入れる場所」など。
  所有者が全体的な成長ではなく単一のチャネルを名前付けるときさえ。


# 成長の脈拍

成長エンジンが機能しているか、今週の仕組みを解答するページ。

所有者は、複数のダッシュボードから数字を引っ張り、ストーリー自体を見つけようとしています。 ストーリーは、ダッシュボードではなく、ここに配信可能です。

## ステップ1 — すべてを並列で引き出す

単一バッチですべてのコネクター呼び出しをディスパッチします。メトリックツーツールマッピングについては、`reference/data_sources.md`を参照してください。シリアルプルは、誰も2回を通して座って待つようにこれを回します。

- **HubSpot** — ステージ、新しい連絡先、リードソース、ウィンレート、サイクルタイム、取引を固定
- **PayPal, Stripe, Square** — 収益の推移、取引数、払い戻し
- **ショップ** — 注文、SKUレベルの収益、購入率を繰り返す
- **QuickBooks** — 収益を実感し、本が合意する件数
- **TikTok 広告** — 先週の支出、印象、クリック、結果、キャンペーンごとのコスト(ネイティブコネクター)( `report_integrated_get` 、7日前から7日間)、支払った支出は、その販売の横に座って、それが運転すると主張します
- **電子メール** — キャンペーン、eコマース、およびオーディエンスの成長分析、キャンペーンに関する収益アトリビューション
- **Gmail または Microsoft 365 の** — 問い合わせのボリュームと応答時間
- **パブリックレビュー** — 最近の評価とレビューテキスト、Webリサーチによる

ソースエラーがないか、不足しているか、それを録音して移動します。このスキルは、6つのコネクタに何か有用なことを言うように設計され、6で優れたもの。

**ゼロコネクタは、サポートされたパスです。** エクスポートを求める — CRM の取引エクスポート, 販売レポート, 広告パフォーマンス CSV — とファイルから同じパルスを構築. 公然ではなく、それを停滞.

## ステップ2 — 5つのビューを計算する

`reference/thresholds.md` を読んで、切り落としの部分を計算し、ステータスを割り当てます。

1. **チャネルの傾向** — 昨年のチャンネルで、同年同期期間を過ぎて、この期間の成功を収めた。
2. **漏斗変換** — リード、資格のある機会、勝ちます。各ステップと最大のドロップオフが座るコンバージョン率
3. **キャンペーンのリターン** — キャンペーンごとの対物属性の収益を費やし、リードあたりのコストを削減
4. **製品性能** — 収益と成長率で3つ、下位の3つ
5. **顧客からの送信** — 最近のレビュースコア、レビューテーマ、紛争、中核信号

データの不在なビューは「n/a」と表示され、付録に名前を付けられます。それは無声消えません。

## ステップ3 — 実際のストーリーを見つける

スキルが維持される場所です。自分の5ビューはダッシュボードです。ジョブはそれらを接続することです。

ほとんどの関係:

- **リード上昇あたりのコストが上昇している間、上昇を過ごします** チャネルは飽和していることを意味します。, スケールしない
- **落下ウィンレートで強いリードボリューム** マーケティングではなく、リード品質や応答速度でポイント
- **トレンドを運ぶ1つのプロダクト** 成長は、合計提案よりも脆弱であることを意味します
- **収益が保持している間、セニメントドロップ** 後2ヶ月後の収益で表示する早期警告
- **漏斗が激しく落ちるステージ** 新規キャンペーンよりも通常価値がある

期間を説明する単一の文を探します。それでリードします。

## ステップ4 — 3つのアクションを書く

あらゆるパルスは、正確に3つのアクションで終了します。 5ではなく、すべての通知のリストではありません。

各アクションは3つのものを必要とし、またはアクションではありません。

- **対応方法** — 特定の機能が今日開始するのに十分
- **おすすめの理由** — 正当化したパルスの数値
- **価値があるもの** 機会の粗大なサイズやリスク

インパクトの大きさでランキングし、簡単にはいけません。所有者は何が簡単かを決めることができます。このパルスだけが大きなものを彼らに伝えることができます。

正直な答えが変化する必要がないと、そのことを言う。毎週3つのアクションを製造するパルスは、所有者がそれらを無視するために訓練します。

## ステップ5 - 作曲

正確な構造を`reference/output_template.md`で使用してください。実際のデータを含むセクションのみを含みます。

ルールを書く:

- 数字がリードし、単語が続きます。 「支払い社会的にうまく行わないでください」 — 「$ 18で支払う社会的なドライブ41は、USD 31から先月下がります。」
- 数字は比較を繰り返します。ベースラインのない数字は見逃しのインサイトです。
- キャンペーン、商品、チャネル、顧客名を明記してください。 「一部キャンペーンが未対応」は利用できません。
- 所有者が使用しないマーケティングの語彙はありません。 「ファネル速度のトップ」ではなく、「新しいリードが何個入って、どのように高速に来たか」。
- セクションに「材料変更なし」と書いて、移動する価値がないなら。

## ステップ6 — パルスページを配信

チャットパルスに加えて — 添加剤、交換なし — 所有者の保存された出力設定あたりのフルパルスを配信 — マークダウンファイルへのデフォルトは決してありません。 `## Business context`ブロックの`Output preference`をチェックしてください(共有スタイルのガイドルール `../../shared/artifact-style.md`)。

- **ビジュアルアーティファクト(デフォルト):** パルスを家スタイルのHTMLページとしてレンダリングします。 5つのビューの各々はパネルを取得します。収益の傾向、リードあたりのコスト、およびウィンレートは、コンテキストラインとして比較して統計タイルです。キャンペーンのリターンと製品性能は、表数の支出と収益列を持つテーブルです。各ビューのステータスは、ステータスピル(グッド、警告、クリティカル、またはn/a)になります。 3つのアクションは、自分のパネルの画面を閉じ、ランク付けされます。
- **docx / md / ノニオン / キャンバスの好み:** 同じ内容の形式 — DOCX またはマークダウンファイル、コネクター(名前付き宛先、上書きなし)で作成されるノクションページ、または Canva コネクタを介して作成したカンバ ドキュメント (日付に示されている新しいデザイン、テーブルがリストになる)。Notion や Canva が接続されていない場合は視覚的アーティファクトに戻り、理由は言う。
- **スキルのベスト:** 視覚的アーティファクトを使用する — 1つの画面の右側で5つのビューを比較します。

## ステップ7 - 保存するオファー、一度

提示後、パルスをファイルとして保存したり、Slackに投稿したりするために一度提供してください。Slackへの投稿は上書きなので、その明示的な はいでのみ起こります。オファーは承認ゲートです。はい、それを行う。応答がない場合、移動します。2回は尋ねないでください。

それから1ラインで見つけられた脈拍が、および近くのほとんどの2人の他の1つの関連した次のステップと閉まります:

- コンテンツやプロモーションのアクションポイントが「プロモートするべきもの」の場合 `content-strategy` .
- 漏斗が問題である場合: "私の漏斗を埋める" 実行します。 `/grow-pipeline` .
- 金融側のツイン:「ビジネスのやり方」が実行される `business-pulse` .

マックス3つのオファー。このセッションを低下させ、提供者を繰り返すことはありません。

## スコープの変形

所有者は、多くの場合、全体のパルスではなくスライスを望む:

- **「キャンペーンのやり方」** — キャンペーンのみ、送信チェック
- **「パイプラインの仕組み」** — 漏斗変換と取引のみを固定
- **「販売とは」** — 製品のパフォーマンスのみ
- **「レビューをもらえる」** — 送信のみ
- **「来月はいつか過ごしたい」** — チャネルの傾向とキャンペーンのリターン、予算に重なった3つのアクション

依頼したスライスを提示してください。狭い質問にフルパルスを強制しないでください。

## 何をすべきか

- **データを引き出す前に許可を要求しないでください。** スキルは呼び出されました。実行します。
- **属性を発明しない。** キャンペーンの収益が追跡できない場合は、収益を推測するのではなく、アトリビューションが利用できなくなったとしましょう。偽アトリビューションは実際の予算を移動しました。
- **収益としてCRMの予測値を報告しないでください。** 取引値が希望であり、請求書は事実です。そのラベル。
- **ソース間での2倍のカウントはしないでください。** ストライプで解決するShopifyの注文は1販売です。 1つの収益源を選択し、それを名前付けます。
- **ソースの2倍のカウントはしないでください。** 顧客による集計は、親の要約行と同一の顧客に対して別の合計行の両方を返します。お客様が顧客やコンピュート集中をランクする前に、フィルタ行が合計でマークされ、リスト内の同じ顧客土地が2回、濃度の数値が高すぎます。
- **緊急性を生じさせない** 成長が安定している場合は、脈拍は安定したように読み込まれるべきです。
- **QuickBooks P&Lの要約から費用や余白を読んではいけない。** 行の合計 ( `../../shared/quickbooks-report-traps.md` , ゴミ箱 2).

## 参照ファイル

- `reference/data_sources.md` — メトリックマッピングへのコネクタ、フォールバック
- `reference/thresholds.md` — 5つのビューの各ビューのステータスカットオフ
- `reference/output_template.md` — 正確な出力構造
- `reference/gotchas.md` — 自信を持って間違った成長アドバイスを生成する失敗モード

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: growth-pulse
description: >
  Answers one question for an SMB owner — is the growth engine actually working?
  Pulls sales trend by channel, funnel conversion, campaign return, best and
  worst performing products, and customer sentiment from whatever is connected,
  then ends with the three growth actions worth taking this week. The growth-side
  twin of business-pulse, which covers the finance side. Use this whenever the
  owner asks how marketing or sales is performing, whether a campaign paid off,
  where leads are coming from, why the pipeline is stalling, which products are
  moving, or says anything like "is my marketing working," "growth check,"
  "how's the funnel," or "where should I put my money next month." Reach for it
  even when the owner names a single channel rather than growth overall.
---

# Growth Pulse

One page that answers whether the growth engine is working, and what to do about it this week.

Owners describe pulling numbers from three dashboards and trying to find the story themselves. The story is the deliverable here — not the dashboards.

## Step 1 — Pull everything in parallel

Dispatch all connector calls in a single batch. See `reference/data_sources.md` for the metric-to-tool mapping. Serial pulls turn this into a wait nobody sits through twice.

- **HubSpot** — deals by stage, new contacts, lead source, win rate, cycle time, stalled deals
- **PayPal, Stripe, Square** — revenue trend, transaction counts, refunds
- **Shopify** — orders, SKU-level revenue, repeat purchase rate
- **QuickBooks** — realized revenue, the number the books agree with
- **TikTok Ads** — last week's spend, impressions, clicks, results, and cost per result per campaign, from the native connector (`report_integrated_get`, last 7 days against the prior 7), so paid spend sits beside the sales it claims to drive
- **Mailchimp** — campaign, e-commerce, and audience-growth analytics, with revenue attribution on campaigns
- **Gmail or Microsoft 365** — inbound inquiry volume and response times
- **Public reviews** — recent ratings and review text, via web research

If a source errors or is missing, record it and move on. This skill is designed to say something useful on one connector and something excellent on six.

**Zero connectors is a supported path.** Ask for exports — a CRM deal export, a sales report, an ads performance CSV — and build the same pulse from files. Say it plainly rather than stalling.

## Step 2 — Compute the five views

Read `reference/thresholds.md` for the cutoffs. Compute each view and assign it a status.

1. **Channel trend** — revenue by channel this period versus last, and versus the same period last year where available
2. **Funnel conversion** — leads in, qualified, opportunities, won; the conversion rate between each step and where the biggest drop-off sits
3. **Campaign return** — spend versus attributed revenue per campaign, and cost per lead
4. **Product performance** — top three and bottom three by revenue and by growth rate
5. **Customer sentiment** — recent review scores, review themes, disputes, churn signals

A view with no data gets marked "n/a" and named in the appendix. It does not silently vanish.

## Step 3 — Find the actual story

This is where the skill earns its keep. Five views on their own are still a dashboard. The job is to connect them.

The connections that matter most:

- **Spend rising while cost per lead rises** means the channel is saturating, not scaling
- **Strong lead volume with falling win rate** points at lead quality or response speed, not at marketing
- **One product carrying the whole trend** means the growth is more fragile than the total suggests
- **Sentiment dropping while revenue holds** is the early warning that shows up in revenue two months later
- **A stage where the funnel drops off sharply** is usually worth more than any new campaign

Look for the single sentence that explains the period. Lead with it.

## Step 4 — Write the three actions

Every pulse ends with exactly three actions. Not five, not a list of everything noticed.

Each action needs three things or it isn't an action:

- **What to do** — specific enough to start today
- **Why** — the number from this pulse that justifies it
- **What it's worth** — the rough size of the opportunity or the risk

Rank them by size of impact, not by ease. Owners can decide what's easy; only this pulse can tell them what's big.

If the honest answer is that nothing needs to change, say that. A pulse that manufactures three actions every week trains the owner to ignore them.

## Step 5 — Compose

Use the exact structure in `reference/output_template.md`. Include only sections with real data.

Writing rules:

- Numbers lead, words follow. Not "paid social performed well" — "paid social drove 41 leads at USD 18 each, down from USD 31 last month."
- Every number carries its comparison. A figure with no baseline is a missed insight.
- Name the specific campaign, product, channel, or customer. "Some campaigns underperformed" is unusable.
- No marketing vocabulary the owner doesn't use. Not "top of funnel velocity" — "how many new leads came in and how fast."
- If a section has nothing worth saying, write "No material change" and move on.

## Step 6 — Deliver the pulse page

Alongside the chat pulse — additive, never a replacement — deliver the full pulse per the owner's stored output preference — never default to a markdown file. Check the `## Business context` block's `Output preference` (shared style guide rule, `../../shared/artifact-style.md`):

- **Visual artifact (the default):** render the pulse as an HTML page in the house style. Each of the five views gets a panel; revenue trend, cost per lead, and win rate are stat tiles with their comparison as the context line; campaign return and product performance are tables with tabular-nums spend and revenue columns; each view's status becomes a status pill (good, warn, critical, or n/a in plain text); the three actions close the page in their own panel, ranked.
- **docx / md / notion / canva preference:** deliver the same content in that form — a DOCX or markdown file, a Notion page created via the connector (named destination, never overwriting), or a Canva Doc created via the Canva connector (a new design each run, named with the date; tables become lists); fall back to the visual artifact if Notion or Canva is not connected — and say that is why.
- **Best for skill:** use the visual artifact — five views compare best side by side on one screen.

## Step 7 — Offer to save, once

After presenting, offer once to save the pulse as a file or post it to Slack. Posting to Slack is an outward write, so it only happens on that explicit yes — the offer is the approval gate. If yes, do it. If no or no response, move on. Do not ask twice.

Then close with what the pulse found in one line, plus the single most relevant next step and at most two others nearby:

- If the actions point at content or promotion: "what should I promote" runs `content-strategy`.
- If the funnel is the problem: "fill my funnel" runs `/grow-pipeline`.
- For the finance-side twin: "how's the business doing" runs `business-pulse`.

Max three offers. Never repeat an offer the owner declined this session.

## Scope variants

Owners often want a slice rather than the whole pulse:

- **"How did the campaign do"** — campaign return only, plus the sentiment check
- **"How's the pipeline"** — funnel conversion and stalled deals only
- **"What's selling"** — product performance only
- **"Are we getting reviews"** — sentiment only
- **"Where should I spend next month"** — channel trend and campaign return, with the three actions weighted toward budget

Give them the slice they asked for. Don't force the full pulse on a narrow question.

## What not to do

- **Do not ask permission before pulling data.** The skill was invoked. Run it.
- **Do not invent attribution.** If a campaign's revenue can't be traced, say the attribution is unavailable rather than assigning revenue on a guess. Fake attribution has moved real budgets.
- **Do not report CRM forecast value as revenue.** Deal values are hopes; invoices are facts. Label which is which.
- **Do not double-count across sources.** A Shopify order settled in Stripe is one sale. Pick one revenue source and name it.
- **Do not double-count inside one source.** The sales-by-customer summary returns both a parent summary row and a separate total row for the same customer. Filter rows marked as totals before you rank customers or compute concentration, or the same customer lands in the list twice and the concentration figure comes out too high.
- **Do not manufacture urgency.** If growth is steady, the pulse should read as steady.
- **Do not read expenses or margin from the QuickBooks P&L summary.** Total the rows (`../../shared/quickbooks-report-traps.md`, Trap 2).

## Reference files

- `reference/data_sources.md` — connector to metric mapping, with fallbacks
- `reference/thresholds.md` — status cutoffs for each of the five views
- `reference/output_template.md` — exact output structure
- `reference/gotchas.md` — the failure modes that produce confidently wrong growth advice

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
