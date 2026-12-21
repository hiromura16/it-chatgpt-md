# 週初めの販促を準備する

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/marketing-monday/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/marketing-monday/SKILL.md`

## 定義情報

- 登録名　`marketing-monday`
- 用途　成長エンジンが機能しているかどうか、顧客が公私で言うもの、競合他社は実際に変化し、今週を取る価値のある3つの成長行動を、一元的に読むようにまとめた週刊成長ブリーフィングを実現します。 月曜日の短い成長の双子, 成長パルスとレビュー評判をチェーンし、ウェブネイティブの競合他社スキャンを追加, 3つのレポートではなく単一のページに統合. 週1回のコースで実行し、Yes上で設定します。 所有者が再発または一オフ成長チェックを望んでいるときは、この時間を使用してください。, 「どのようにマーケティングのやって、」などのフレーズを含む「週の成長チェック,」 "私は私の月曜日の成長の短い順を導きます,"私は今週の成長について何をすべきか,"我々はそこに勝ちましたか、失う"または毎週のマーケティングの更新を設定します。」と所有者が、それがその請求書を支払う方法ではなく、ビジネスが成長している方法を尋ねるとき、それのためにリーチ.


週次成長を2つのスキルをチェーンすることで促進 `growth-pulse` エンジンが機能しているかどうか `review-reputation` 顧客が何を言っているのかのために — その後、Webネイティブの競合スキャンを追加します。 3つの部分は1つの統合報告書をフィードします。 これは3つのレポートが一緒に宣言されていません。

コネクタ: PayPal、Shopify、または HubSpotのいずれかが実行するのに十分です。 Apollo、Clay、Mailchimp、Square、Stripe、TikTok Adsの各レイヤーを追加します。 TikTok広告は、成長パルスを介してステップ1に支払ったレイヤーに貢献します。 先週の支出、結果、売上高トレンドに加えて、プラットフォームのCRMのリードカウントの横にある独自のクレームとして報告された、ブレンドしない( `../growth-pulse/reference/data_sources.md`)。 Mailchimpは、メールチャネルをステップ1(その1)に提供しました。 `get_capabilities` コールニーズ `user_request` と `category` ; `../../shared/connector-call-shapes.md` ) — 収益アトリビューションとオーディエンスの成長数値によるキャンペーン分析。 この簡単な方法では、読み取り専用です。ここには何も書き出しや送信されず、その属性の収益は、プラットフォームとCRM番号の横にある電子メールチャネルの独自の主張として報告され、一つにブレンドされていません。 それらのどれも、CSVエクスポートと過去のレビューが入っていて、競合他社のスキャンは、コネクタなしでWebネイティブを実行します。

デフォルトウィンドウ: パルスの最後の7日間、レビューの最後の90日、競合他社ウォッチリストの最後の実行以来。

## ステップ1 — エンジンは機能しています(成長パルス)

`growth-pulse` のスキルワークフローをトリガーします。 1 つの並列バッチですべてのコネクターをプルします。 シリアルランは、誰も2 回を通して座る待機しません。

**で:** 接続されているか、エクスポートします。 **アウト:** チャンネルの傾向, 漏斗変換, キャンペーンのリターン, 製品の性能, 感情 - 各ステータス, 何も無声に低下ではなく「n/a」マークが欠けている.

**ハンドオフ:** 期間を説明する単一の文を転送します。, 漏斗と全体の傾向を運ぶ任意の製品で最大のドロップオフ. 合併報告書にフル5ビューダッシュボードを持っていません。.

**門限はございません。** コマンドは呼び出され、実行します。データの読み込みは承認値のアクションではありません。

## ステップ2 - 顧客が何を言っているか(レビュー評判)

`review-reputation` のスキルワークフローをトリガーします。

**で:** パブリックレビュー、PayPalの紛争、HubSpotチケット、苦情の言語メールスレッド、および、直接それらを読み取らないときに過去またはエクスポートされたレビュー。 **アウト:** 動詞引用符で3〜5つのテーマ、回答が必要なレビュー、そして静かに行っている顧客。

**ハンドオフ:** テーマと評価の方向を前進させます。 草案された返信を別の承認キューとして運ぶ、簡潔な内容ではありません。

**ゲート:** 所有者が最初にそれを読んでいない投稿は、一度に1つのレビュー。 このゲートはチェーンの不当を生き延びます。合併された報告書は、所有者の代わりに返信するために毛布承認になりません。

静かでカスタムリストが機能する価値がある場合、この短い間に勝つバックドラフトを始めるのではなく`/reactivate`にポイントを置きます。

## ステップ3 — 競合他社が何をしたか(ウェブリサーチ)

この脚のインラインを実行 — コネクタを必要としません。 競合他社の所有者の保存されたウォッチリストをチェックしてください(または、最初の3つまたは4つの名前を尋ねて、それらを保存します) そして、パブリックソースをスキャン:サイトと価格設定ページ、社会的および広告活動、ジョブ投稿、および任意のプレス。 HubSpotが接続されている場合、HubSpotのウィンロスノートを追加します。

**アウト:** 変更された事実と、個別にラベル付けされた推論と日付のすべて。観察として不当を提示しないでください。

**ハンドオフ:** 資料変更のみを転送します。静かな週は、静かな週として報告されます - 3行、パディングなし。その正直なところ、毎週の何かが実質的に地に硬く起こることです。

**ゲート:** 何もインテルに作用しません。価格の推移やキャンペーンは、所有者の決定です。

## ステップ4 - 1つの簡単なものにマージ

コマンドを持たせるステップなので、ショートカットしない。

出力は、 **このページの先頭へ** で、3 つのセクションがそのままに渡って渡されます。 3 つの入力を一緒に読み、互いに説明する場所を見つけます。 通常関係:

- 収益が保持される間、セニメントスライディングは、2ヶ月の収入で現れる早期警告です。
- 競合者の価格は、マージンが既に薄くなっている製品に対して、注意ではなく決定されます。
- 強固なリードボリュームで勝率を下げる、応答時間に関する苦情を見直し、二度に1つの話です。
- 新たな競合他社の拠点とともに成長する静かで顧客リストは、名前付き原因で焼く。

構造:

1. **ヘッドライン** — 今週の重要なこと、文章の中で
2. **成長の実行方法** — 数字、それぞれが比較
3. **顧客が言ったこと** — 言葉の引用符でテーマ
4. **あなたの周りに何が変更されたか** — 競合他社が移動、観察、日付
5. **今週の3つのこと** — 正確に3、衝撃の大きさでランク付け

あらゆるアクションは、それが価値があるということを正当化し、大まかにその数から行う必要があります。 影響によるランク、簡単にではなく、レイ・オクオンコは何が簡単であるかを判断することができます。 簡単なだけで、彼は大きなものであることを彼に言うことができます。

正直な答えが変化する必要がないと、そのことを言う。毎週3つのアクションを製造する簡単なことは、所有者がすべてのものを無視するために訓練します。

## ステップ5 - 一度、アカデミーを申し出る

今週の実行を申し出てください。一度に尋ねます。 はい、スケジュールを設定し、日と時刻を確認します。 いいえまたはノー回答で、移動して同じ実行で再び尋ねないでください。

各スケジュールされた実行は、前の1と比べるとベースラインが前方に移動するので、ベースラインに何かだけ変更するからです。

## 承認ゲート(必須ホールド)

- 審査結果の承認なしに、公開レビュー応答投稿はありません。
- ウィンバックメッセージがこのコマンドから送信されることはありません。これは `/reactivate`です。
- 競合他社のインテルで価格設定やキャンペーンアクションが取られません。 推奨事項と停止.
- 年は明示的にのみ設定されます。 はい。
- コネクターが失敗したら、ソース・ラインに名前をつけて続行します。 名前付きギャップは情報です。サイレントなものでも良いニュースのように見えます。

## 何をすべきか

- **一緒に3つのレポートをステープルしないでください。** 端の3つのアクションで1つのマージされた簡略化が実行可能です。出力が成長セクションとして読み込まれると、レビューセクションは、それらの間に結合的な文を持たない競合セクションが失敗しました。
- **静かな週を漕ぐことはしない。** 「材料が変更された」は、その週の信頼性を保護します。
- **帰属または競合他社の動きを発明しないでください。** どちらの人が他の人々に繰り返されるか。
- **収益としてCRMの予測値を報告しないでください。** 取引値が希望であり、請求書は事実です。
- **スケジュールを一度以上お尋ねください。**
- **3つのアクションを上回らない** 対決リストは誰の作品も4つあります。
- **QuickBooks P&Lの要約から費用や余白を読んではいけない。** その `totalExpenses` は、実際の行に対してゼロにすることができます。 行または `monthlyBreakdown` ( `../../shared/quickbooks-report-traps.md` 、 トラプ 2) の合計。

## 出力

チャットの1ページ、最後の3つのアクションで。ファイルとして保存したり、Slackに投稿したりすると、リクエストを中止したりできます。

また、所有者の保存された出力設定ごとにマージされた簡略化を配信 — マークダウンファイルへのデフォルトは決してありません。 `## Business context`ブロックのチェック`Output preference` (共有スタイルのガイドルール、 `../../shared/artifact-style.md`):

- **ビジュアルアーティファクト(デフォルト):** 家のスタイルで HTML ページとして簡略化します。 1 ページ、マージをミラーリング: 見出し番号のための成長統計タイル、動詞引用符付きの感情テーマパネル、競合他社の数字とラベル付けされた観察対比、および最後の3つのアクションパネル。 チャット要約は、アーティファクトは添加剤であり、コピーだけではありません。
- **docx / md / ノニオン / キャンバスの好み:** 同じ内容の形式 — DOCX またはマークダウンファイル、コネクター(名前付き宛先、上書きなし)で作成されるノクションページ、または Canva コネクタを介して作成したカンバ ドキュメント (日付に示されている新しいデザイン、テーブルがリストになる)。Notion や Canva が接続されていない場合は視覚的アーティファクトに戻り、理由は言う。
- **スキルのベスト:** ビジュアルアーティファクトを使用 — 週の簡単な方法はスキャンされず、ファイルされていない。

## 定休日 定休

配信されたものの1行で終了 — 週の見出しと3つのアクション。 それから、その厳密なトリガーフレーズで、通常「静かな顧客を戻す」(1 `/reactivate`)、静的な顧客リストが機能する価値があるとき、単一の最も関連性の高い次のステップを提供します。 「何を宣伝すべきか」など、ルータの表から描かれた他の2つで提供してください。 `content-strategy` ) または "私は電話するべきか?" ( `lead-triage` ). オーナーがすでにこのセッションを辞退したことがない、最大3つが提供され、再発することはありません。

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: marketing-monday
description: Delivers the weekly growth briefing as one merged read — whether the growth engine is working, what customers are saying in public and private, what competitors actually changed, and the three growth actions worth taking this week. The growth twin of the Monday brief, chaining growth-pulse and review-reputation and adding a web-native competitor scan, merged into a single page rather than three reports. Offers to run on a weekly cadence once, and sets it up on a yes. Use this whenever the owner wants a recurring or one-off growth check, including phrasings like "how's marketing doing," "growth check for the week," "give me my Monday growth brief," "what should I be doing about growth this week," "are we winning or losing out there," or "set up a weekly marketing update." Reach for it when the owner asks how the business is growing rather than how it is paying its bills.
---

Run the weekly growth briefing by chaining two skills — `growth-pulse` for whether the engine is working and `review-reputation` for what customers are saying — then adding a web-native competitor scan. The three parts feed one merged brief; this is not three reports stapled together.

Connectors: any one of PayPal, Shopify, or HubSpot is enough to run. Apollo, Clay, Mailchimp, Square, Stripe, and TikTok Ads each add a layer. TikTok Ads contributes the paid layer to Step 1 through growth-pulse: last week's spend, results, and cost per result beside the sales trend, reported as the platform's own claim next to the CRM's lead count, never blended (`../growth-pulse/reference/data_sources.md`). Mailchimp contributes the email channel to Step 1 (its `get_capabilities` call needs `user_request` and a `category`; `../../shared/connector-call-shapes.md`) — campaign analytics with revenue attribution and audience-growth numbers. It is read-only in this brief: nothing is drafted or sent from here, and its attributed revenue is reported as the email channel's own claim beside the platform and CRM numbers, never blended into one figure. With none of them, CSV exports and pasted reviews go in, and the competitor scan runs web-native with no connector at all.

Default window: the last 7 days for the pulse, the last 90 days for reviews, and since the last run for the competitor watchlist.

## Step 1 — Is the engine working (growth-pulse)

Trigger the `growth-pulse` skill workflow. Pull every connector in one parallel batch; a serial run is a wait nobody sits through twice.

**In:** whatever is connected, or exports. **Out:** channel trend, funnel conversion, campaign return, product performance, and sentiment — each with a status, and anything missing marked "n/a" rather than silently dropped.

**Handoff:** carry forward the single sentence that explains the period, plus the biggest drop-off in the funnel and any product carrying the whole trend. Do not carry the full five-view dashboard into the merged brief.

**No gate here.** The command was invoked; run it. Reading data is not an approval-worthy action.

## Step 2 — What customers are saying (review-reputation)

Trigger the `review-reputation` skill workflow.

**In:** public reviews, PayPal disputes, HubSpot tickets, complaint-language email threads, and pasted or exported reviews when nothing reads them directly. **Out:** three to five themes with verbatim quotes, reviews needing a reply, and customers who have gone quiet.

**Handoff:** carry forward the themes and the rating direction. Carry the drafted replies as a separate approval queue, not as brief content.

**Gate:** nothing posts publicly without the owner reading it first, one review at a time. This gate survives the chain intact — a merged brief does not become blanket approval to reply on the owner's behalf.

If the quiet-customer list is worth working, point at `/reactivate` rather than starting win-back drafts inside this brief.

## Step 3 — What competitors did (web research)

Run this leg inline — it needs no connector. Check the owner's saved watchlist of competitors (or ask for three or four names the first time, then save them) and scan public sources: their site and pricing pages, social and ad activity, job postings, and any press. Add HubSpot win-loss notes when HubSpot is connected.

**Out:** what changed, with observed facts and inferences labeled separately and everything dated. Never present an inference as an observation.

**Handoff:** carry forward only material changes. A quiet week is reported as a quiet week — three lines, no padding. That honesty is what makes the week something real happens land hard.

**Gate:** nothing acts on the intel. A price move or a campaign is the owner's decision.

## Step 4 — Merge into one brief

This is the step that makes the command worth having, so do not shortcut it.

The output is **one page**, not three sections handed over intact. Read the three inputs together and find where they explain each other. The connections that usually matter:

- Sentiment sliding while revenue holds is the early warning that shows up in revenue two months out.
- A competitor's price move against a product whose margin is already thin is a decision, not a note.
- Falling win rate with strong lead volume, plus review complaints about response time, is one story told twice.
- A quiet-customer list growing alongside a new competitor location is churn with a named cause.

Structure:

1. **Headline** — the one thing that matters this week, in a sentence
2. **How growth performed** — the numbers, each with its comparison
3. **What customers said** — themes with verbatim quotes
4. **What changed around you** — competitor moves, observed and dated
5. **Do these three things this week** — exactly three, ranked by size of impact

Every action needs what to do, the number from this brief that justifies it, and roughly what it is worth. Rank by impact, not by ease — Ray Okonkwo can judge what is easy; only the brief can tell him what is big.

If the honest answer is that nothing needs to change, say that. A brief that manufactures three actions every week trains the owner to ignore all of them.

## Step 5 — Offer the cadence, once

Offer to run this weekly. Ask once. On a yes, set the schedule and confirm the day and time. On a no or no answer, move on and do not ask again in the same run.

Each scheduled run compares against the previous one and rolls the baseline forward, because change only means anything against a baseline.

## Approval gates (must hold)

- No public review response posts without per-review approval.
- No win-back message sends from this command — that is `/reactivate`.
- No pricing or campaign action is taken on competitor intel. Recommend and stop.
- The cadence is set only on an explicit yes.
- If a connector fails, name it in the sources line and continue. A named gap is information; a silent one looks like good news.

## What not to do

- **Do not staple three reports together.** One merged brief with three actions at the end is the deliverable. If the output reads as a growth section, then a review section, then a competitor section with no connective sentence between them, it failed.
- **Do not pad a quiet week.** "Nothing material changed" protects the credibility of the week something did.
- **Do not invent attribution or a competitor move.** Both get repeated to other people.
- **Do not report CRM forecast value as revenue.** Deal values are hopes; invoices are facts.
- **Do not ask about the schedule more than once.**
- **Do not exceed three actions.** Four is a to-do list nobody works.
- **Do not read expenses or margin from the QuickBooks P&L summary.** Its `totalExpenses` can be zero against real rows; total the rows or `monthlyBreakdown` (`../../shared/quickbooks-report-traps.md`, Trap 2).

## Output

One page in chat, with the three actions last. Offer once to save it as a file or post it to Slack, then stop asking.

Also deliver the merged brief per the owner's stored output preference — never default to a markdown file. Check the `## Business context` block's `Output preference` (shared style guide rule, `../../shared/artifact-style.md`):

- **Visual artifact (the default):** render the brief as an HTML page in the house style. One page, mirroring the merge: growth stat tiles for the headline numbers, a sentiment-themes panel with verbatim quotes, the competitor-changes list dated and labeled observed vs. inferred, and a three-actions panel last. The chat summary stays — the artifact is additive, never the only copy.
- **docx / md / notion / canva preference:** deliver the same content in that form — a DOCX or markdown file, a Notion page created via the connector (named destination, never overwriting), or a Canva Doc created via the Canva connector (a new design each run, named with the date; tables become lists); fall back to the visual artifact if Notion or Canva is not connected — and say that is why.
- **Best for skill:** use the visual artifact — a weekly brief is scanned, not filed.

## Closing offer

End with one line on what was delivered — the week's headline and the three actions. Then offer the single most relevant next step with its exact trigger phrase, usually "win back quiet customers" (`/reactivate`) when the quiet-customer list is worth working. Offer at most two others drawn from the router's table, such as "what should I promote?" (`content-strategy`) or "who should I call?" (`lead-triage`). Three offers maximum, and never re-offer something the owner already declined this session.

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
