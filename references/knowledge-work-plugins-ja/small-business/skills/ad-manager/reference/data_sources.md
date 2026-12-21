# データの出典

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/ad-manager/reference/data_sources.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/ad-manager/reference/data_sources.md`

# データの出典

数字がどこから来るか、コネクターなしでそれらを取得する方法、そして彼らが言う2つの物語を再構成する方法。

---

## 接続先

| 出典 | 状態 | 引っ張るもの |
|---|---|---|
| キャンヴァ | 利用できる | クリエイティブアセット生成(簡略化) |
| TikTok 広告 | ネイティブ接続パス(TikTok MCP) | キャンペーン、広告グループ、広告レベルにおける、クリック、結果、コストを削減 |
| Googleの広告 | ネイティブコネクターなし — Zapier 接続を介してビルドされた `build-connector` 、所有者がそこに広告を動かすとき一度提供されて | 接続されたZapierアクションが露出しているのは何でも。CSVエクスポートは、接続が存在しない場合でも動作します |
| HubSpot | オプションで高い値 | ソースによるリード、ソースによってクローズされた取引 — プラットフォームのクレームに関する真実チェック |
| QuickBooks, Shopify, Square | 任意 | 実際に収集した期間に回収 |

**想定される前にチェックしてください。** TikTok コールまたは Zapier アクションが失敗した場合は、ループに再試行せず、スタッリングしません。パスが利用できない場合は、エクスポートパスに切り替えて、移動します。ネイティブコネクターなしでプラットフォームを直接呼び出しないでください。ビルドされた Zapier 接続または CSV を実行します。

---

## CSV の輸出パス

これは一般的なパスです。 デフォルトとして扱う、フォールバックではなく。

### オーナーの言葉で、何を尋ねるのか

- **Googleの広告:** 「Google広告でキャンペーンに移動し、30日間に日付範囲を設定し、ダウンロードアイコンをクリックし、CSVを選択します。」
- **ティクトーク:** 「広告主、キャンペーンタブ、エクスポート、30日間」

月ではなくトレンドについて質問が90日も聞かれます。その理由は「30日間は私たちがどこにいるかを教えてくれ、90は移動する方法を私たちに伝えます」と言います。

### ファイルの読み込み

ヘッダー名はプラットフォームとエクスポート設定により異なります。マップは想定しておりません。

| 必要なもの | 一般的な列名 |
|---|---|
| おすすめ | `Amount spent (USD)`, `Cost`, `Total spent` |
| 印象的 | `Impressions`, `Impr.` |
| クリック | `Clicks (all)`, `Link clicks`, `Clicks` |
| 結果発表 | `Results`, `Conversions`, `Leads`, `Purchases` |
| 結果ごとのコスト | `Cost per result` , `Cost / conv.` - またはそれを計算する |
| リーチと周波数 | `Reach`, `Frequency` |
| 日 時 分 | 通常はテーブルの上のヘッダ行では、列ではなく |

**実際のエクスポートで2つのトラップ。** まず、 `Results` キャンペーンごとに異なることを意味することができます。 1行の結果は鉛の形式であり、別のものはページビューです。 [`Result type`列が存在している場合はチェックします。 そうでない場合は、結果はキャンペーン間で比較できません。 第二に、通貨のシンボルと数千の分離者はテキストとして到着します。 演算前にそれらをストリップ.

必要な列が不在の場合、名前を付けてください。 「このエクスポートは支出し、変換列をクリックしません。そのため、トラフィックのコストと生成されたものについて何も伝えることができます」。 次に、それを含んだエクスポート設定を提供します。

---

## CRMに対するプラットフォーム番号の調整

ギャップは、エラーではなく、情報です。

**なぜプラットフォームが報告するのか:**

- 変換をビュースルー — 誰かが広告を見た、クリックしなかった、後で購入
- CRMのクロスデバイスアトリビューションが見えない
- クリック後7日とビューの1日後には、属性ウィンドウが
- 各プラットフォームは、顧客が複数の広告に触れたときに同じ変換を主張します

**なぜCRMは少数報告します:**

- ソースフィールドは、手によって作成されたレコードに空白です
- 電話電話とウォークインは、デジタルソースをまったく持ちません
- フォームはCRMレコードになったことがないと記入します

### メソッド

1. キャンペーンごとのプラットフォーム報告結果を引き出す
2. プルCRMは、そのソースと取引をリードし、クローズ, 同じ日に
3. 両側で、それらが報告した人によってラベル付けられて表示して下さい
4. 所有者に1つの番号を盗むように — CRMからクローズドジョブあたりのコスト - そして、最適化された境界としてプラットフォームの数字をラベル付け

### こんな感じでレポートする

``````text
有料ソーシャル — Spring TuneUp
  配当 USD 1,840
  プラットフォームは34の変換、USD 54それぞれを言います
  CRMは、19はそれにタグ付けされたリードを言います, 6 ジョブが現れました
  実際の仕事ごとの費用 USD 307
  プラットフォームは広告を見た人や呼び出された人をカウントします
                             後で。 CRMは、タグ付けされたものだけをカウントします。.
                             実際の数字は2つの間にあります。
                             CRMの近傍。
``````

決して1つのブレンドされた図を公開しません。所有者は、パートナーや貸し手にこれらの数字を転送します。

---

## トラッキングが全くない場合

小さなアカウントの多岐に渡り、ピクセルなしで広告を実行し、コンバージョンイベントはありません。クリックするだけでは、唯一の信号です。

「このアカウントにコンバージョントラッキングがないので、誰もいないから、プラットフォームではなく、これらの広告が生成したことを知らせることができます。キャンペーン全体でクリックあたりのコストを比較することができます。これは、クリエイティブが注目を集めるという点で、それがあなたに言うものです」

それから、予算の変更の先で最初の勧告として修正を提供します。最適化の前に追跡;それ以外の場合は、すべての後で推奨事項は何も残りません。

---

<details>
<summary>原文を開く</summary>

````text
# Data Sources

Where the numbers come from, how to get them without a connector, and how to reconcile the two stories they tell.

---

## Connectors

| Source | Status | What to pull |
|---|---|---|
| Canva | Available | Creative asset generation from a written brief |
| TikTok Ads | The native connected path (TikTok MCP) | Spend, impressions, clicks, results, cost per result — at campaign, ad group, and ad level |
| Google Ads | No native connector — reached through a Zapier connection built with `build-connector`, offered once when the owner runs ads there | Whatever the connected Zapier actions expose. CSV export still works when no connection exists |
| HubSpot | Optional but high value | Leads by source, deals closed by source — the truth check on platform claims |
| QuickBooks, Shopify, Square | Optional | Revenue actually collected in the period |

**Check before assuming.** If a TikTok call or a Zapier action fails, do not retry in a loop and do not stall. Say the path is not available, switch to the export path, and keep going. Never call a platform with no native connector directly — it runs through a built Zapier connection or a CSV.

---

## The CSV export path

This is the common path. Treat it as the default, not the fallback.

### What to ask for, in the owner's words

- **Google Ads:** "In Google Ads, go to Campaigns, set the date range to last 30 days, click the download icon, choose CSV."
- **TikTok:** "Ads Manager, Campaign tab, Export, last 30 days."

Ask for 90 days too when the question is about trend rather than this month. Say why: "30 days tells us where we are, 90 tells us which way it's moving."

### Reading the file

Header names differ by platform and by export settings. Map, do not assume.

| What you need | Common column names |
|---|---|
| Spend | `Amount spent (USD)`, `Cost`, `Total spent` |
| Impressions | `Impressions`, `Impr.` |
| Clicks | `Clicks (all)`, `Link clicks`, `Clicks` |
| Results | `Results`, `Conversions`, `Leads`, `Purchases` |
| Cost per result | `Cost per result`, `Cost / conv.` — or compute it |
| Reach and frequency | `Reach`, `Frequency` |
| Date range | Usually in a header row above the table, not a column |

**Two traps in real exports.** First, `Results` can mean different things per campaign — one row's result is a lead form, another's is a page view. Check the `Result type` column if it exists; if it does not, say the results are not comparable across campaigns rather than summing them. Second, currency symbols and thousands separators arrive as text. Strip them before arithmetic.

If a column you need is absent, name it: "This export has spend and clicks but no conversion column, so I can tell you what traffic cost and nothing about what it produced." Then offer the export setting that would include it.

---

## Reconciling platform numbers against the CRM

The two will never match. The gap is information, not an error.

**Why platforms report more:**

- View-through conversions — someone saw the ad, did not click, bought later
- Cross-device attribution the CRM cannot see
- Attribution windows, often 7 days after a click and 1 day after a view
- Each platform claims the same conversion when a customer touched several ads

**Why the CRM reports fewer:**

- The source field is blank on records created by hand
- Phone calls and walk-ins carry no digital source at all
- Form fills that never became a CRM record

### The method

1. Pull platform-reported results per campaign
2. Pull CRM leads and closed deals with that source, over the same dates
3. Show both, side by side, labeled by who reported them
4. Give the owner one number to steer by — cost per closed job from the CRM — and label the platform figure as the optimistic bound

### Report it like this

```
Paid social — Spring Tune-Up
  Spend                      USD 1,840
  Platform says              34 conversions, USD 54 each
  CRM says                   19 leads tagged to it, 6 became jobs
  Cost per real job          USD 307
  The gap                    The platform counts people who saw the ad and called
                             later. The CRM only counts what got tagged.
                             Real number is probably between the two,
                             closer to the CRM.
```

Never publish one blended figure. Owners forward these numbers to partners and lenders.

---

## When there is no tracking at all

Plenty of small accounts run ads with no pixel and no conversion event. Clicks are the only signal.

Say it plainly: "There's no conversion tracking on this account, so nobody — not me, not the platform — can tell you what these ads produced. We can compare cost per click across campaigns, which tells you which creative got attention, and that is all it tells you."

Then offer the fix as the first recommendation, ahead of any budget change. Tracking before optimization; otherwise every later recommendation rests on nothing.
````

</details>
