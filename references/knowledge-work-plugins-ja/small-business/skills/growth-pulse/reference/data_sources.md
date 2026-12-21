# データの出典

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/growth-pulse/reference/data_sources.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/growth-pulse/reference/data_sources.md`

# データの出典

どのコネクタがパルスのどの部分に反応するか。 1つの平行バッチで引きます。

---

## HubSpot — 漏斗

このスキルの背骨。それなしで、漏斗変換は利用できず、代わりに収益トレンドのパルスリーン。

| プロフィール | 引っ張るもの |
|---|---|
| 漏斗変換 | ステージでお得な情報、作成とクローズの日付 |
| リードボリューム | ソースプロパティーで、期間内に作成される連絡先 |
| 鉛の源の組合せ | 元のソースによってグループ化された連絡先 |
| ウィンレート | 取引の解決によって分かれたクローズドウォンを取引 |
| サイクルタイム | 作成からクローズまでメディアの日, のみ取引を獲得 |
| お得な情報 | 14日以上で活動しない、または過去のクローズデーとまだ開いている |
| 応答速度 | コンタクト作成から最初の記録されたアクティビティへの時間 |

**取引価値に十分配慮しています。** 予測ではなく、収益です。 決して獲得したお金として重みのあるパイプラインを提示しません。

**フォールバック:** CSV と同じ漏斗ビューを与えるCRM の取引エクスポート.

---

## 収益源

| 出典 | 最安値 |
|---|---|
| QuickBooks | 収益の確保 — 本に結びつく数字 |
| ストライプ, PayPal | 決済タイミング、手数料、返金、サブスクリプション収益 |
| スクエア | 人的・パーロケーションの収益 |
| ショップ | 注文カウント、SKUレベルの収益、購入率を繰り返す |

**パルス当たりの収益源として1つを選び、そのことを言う。** QuickBooksが接続されると、プロセッサーとストアフロントが起動し、チャネルと製品が分割されます。 複数の倍数で一括して分割します。

**それからその1つの源の中の二重カウントに対して監視して下さい。** QuickBooks は、顧客によるサマリーを発し、サブオーダーやジョブが存在する場合、同じ顧客に対して別の合計行を生成します。 同じ量を運ぶと、レポートのトップ・カスタム・リストには両方が含まれています。 メタデータ型が顧客やコンピューティングの集中をランキングする前に合計としてマークするフィルタ行。そうしないと、1つの顧客は2つのスロットをランクに占め、濃度の数字が膨らんでいます。

---

## アドプラットフォーム

| 出典 | 引っ張るもの |
|---|---|
| TikTok 広告 | ネイティブコネクター `report_integrated_get` キャンペーンレベルは、過去7日間と前7:支出、インプレッション、クリック、結果、結果、結果ごとのコスト。 `advertiser_info_get` 最初にアカウントを確認します。同じ読み取りとトラップをそのまま `ad-manager` ( `../../ad-manager/SKILL.md` ;最初の呼び出しの前にそこに読みなさい |
| Googleの広告 | このスキルに配線されていない — CSV エクスポートを要求します。 コネクタ自体は、 `ad-manager` |

**誠実さを、** 広告プラットフォームは、主張するコンバージョンを報告します。CRMレポートは、受け取ったリードです。これらはほとんど合意せず、ギャップはバグではありません。フラットターリングのどちらかを選ぶのではなく、両方のギャップを報告し、名前を付けます。

---

## メールヒント — チャンネルとしてメール

| プロフィール | 引っ張るもの |
|---|---|
| キャンペーンのリターン | キャンペーン分析と収益アトリビューションによるキャンペーンの展開、クリック、およびキャンペーンごとの収益の属性化 |
| チャネルの傾向 | E-コマース分析、収益のEメールが付与されたスライス |
| リードボリューム | オーディエンスの成長分析 — 加入者が期間に追加および失われた |

**同じアトリビューションの正直性は適用します。** Mailchimpの属性の収益はMailchimpのクレームです。
広告プラットフォームの主張とCRMの記録に横に座って. 電子メールとしてそれを報告
チャンネルの数字を、ギャップを名前付けます。単一のブレンドされた数字にそれを折ります。

**Mailchimpは、このプラグインでのみ読み書きされます。** ここには送るパスがない
キャンペーンプランナーは、単価のリクエストを拒否します。マルチチャネルプランを生成します
のみ。実際に電話がなければ、視聴者リスト自体をエクスポートのために利用できないように扱います
返します。

**auth または login エラーは、 コネクタのヘルスで、データが見つからない場合です。** Mailchimp 呼び出しが失敗した場合
期限切れのログインまたは承認エラーで、付録線は「Mailchimp」と言わなければならない。
接続は再承認される必要があります。コネクタと再実行で再接続します。
電子メールデータ。」 修正の名前をつけて下さい、そして電子メールの見本なしで脈拍を続けます。 前に
行を書き、プラグインの登録からエラーが来ていないことを確認してください
( `small-business:intuit-mailchimp` , マニフェスト キー) 所有者のMailchimpエントリがライブ中 — 所有者の
エントリー作品は、それを使用し、再接続について何も言わない
( `../../../shared/connector-neutrality.md` ,「1つのコネクター,2つの登録」)

---

## センティメント

| 出典 | 引っ張るもの |
|---|---|
| パブリックレビュー | 最近のGoogle、YELP、およびWebリサーチによる業界サイトのレビュー |
| PayPal、ストライプ | 争訟とチャージバック数と理由 |
| Gmail または Microsoft 365 の | 不満、キャンセルの要求、払い戻しは尋ねます |
| HubSpot | チケットのボリュームとテーマ, サポートがCRMを介して実行した場合 |

センチメントは、このパルスのリーディングインジケータです。 それは、収益がなくなる前に動きます。これはまさにそれを含む価値をもたらすものです。

---

## アップロードされたファイルパス

第一級モードは、劣化したものではなく、このセグメントの多くの所有者は、すべての成長面にクリーンなコネクタはありません。

平文で、何を尋ねる:

- 「CRMから取引をエクスポート」 — 漏斗変換
- 「月間営業報告をエクスポート」 — チャンネルと製品性能
- 「広告マネージャーからキャンペーンのパフォーマンスCSVをダウンロード」 — キャンペーンのリターン
- 「最近のレビューで貼り付ける」 — 感情

ヘッダー行を読み、列をマップし、同じパルスを作成します。必要な列が不在の場合、名前を付けます。つまり「ソース列がないので、チャンネルでリードアウトを破れない」というわけではありません。

---

## 並列プルルール

あらゆる呼び出しは1つのバッチで出ます。このパルスは、ルーチンに5つまたは6つのシステムに触れます。

レコードの失敗を内部で記録し、付録に一度それらをリストします。 決して短いの途中でコネクターのエラーを表面しません — 所有者は、統合についてではなく、成長について尋ねました。

---

<details>
<summary>原文を開く</summary>

````text
# Data Sources

Which connector answers which part of the pulse. Pull in one parallel batch.

---

## HubSpot — the funnel

The spine of this skill. Without it, funnel conversion is unavailable and the pulse leans on revenue trend instead.

| View | What to pull |
|---|---|
| Funnel conversion | Deals by stage, with create and close dates |
| Lead volume | Contacts created in period, with source property |
| Lead source mix | Contacts grouped by original source |
| Win rate | Deals closed-won divided by deals resolved |
| Cycle time | Median days from create to close, won deals only |
| Stalled deals | Deals with no activity in 14+ days, or close date in the past and still open |
| Response speed | Time from contact creation to first logged activity |

**Careful with deal value.** It is a forecast, not revenue. Never present weighted pipeline as money earned.

**Fallback:** a CRM deal export as CSV gives the same funnel views.

---

## Revenue sources

| Source | Best for |
|---|---|
| QuickBooks | Realized revenue — the number that ties to the books |
| Stripe, PayPal | Settlement timing, fees, refunds, subscription revenue |
| Square | In-person and per-location revenue |
| Shopify | Order counts, SKU-level revenue, repeat purchase rate |

**Pick one as the revenue source per pulse and say which.** When QuickBooks is connected, it wins — processors and storefronts then supply channel and product splits only. Summing across them double-counts, sometimes by more than double.

**Then guard against double-counting inside that one source.** The QuickBooks sales-by-customer summary emits a parent summary row and a separate total row for the same customer whenever sub-customers or jobs exist. Both carry the same amount, and the report's own top-customer list contains both. Filter rows whose metadata type marks them as a total before ranking customers or computing concentration; otherwise one customer occupies two slots in the ranking and the concentration figure is inflated.

---

## Ad platforms

| Source | What to pull |
|---|---|
| TikTok Ads | Native connector. `report_integrated_get` at campaign level for the last 7 days and the prior 7: spend, impressions, clicks, results, cost per result. `advertiser_info_get` first to confirm the account. Same reads and traps as `ad-manager` (`../../ad-manager/SKILL.md`); read there before the first call |
| Google Ads | Not wired into this skill — ask for a CSV export. The connector itself lives on `ad-manager` |

**Attribution honesty.** Ad platforms report conversions they claim. The CRM reports leads it received. These rarely agree, and the gap is not a bug. Report both and name the gap rather than picking the flattering one.

---

## Mailchimp — email as a channel

| View | What to pull |
|---|---|
| Campaign return | Campaign analytics with revenue attribution — opens, clicks, and attributed revenue per campaign |
| Channel trend | E-commerce analytics, for the email-attributed slice of revenue |
| Lead volume | Audience-growth analytics — subscribers added and lost in the period |

**Same attribution honesty applies.** Mailchimp's attributed revenue is Mailchimp's claim,
sitting next to the ad platform's claim and the CRM's record. Report it as the email
channel's own number and name the gap. Never fold it into a single blended figure.

**Mailchimp is read-and-draft only in this plugin.** It has no send path here, and its
campaign planner will refuse a single-campaign request — it produces multi-channel plans
only. Treat the audience list itself as unavailable for export unless a call actually
returns it.

**An auth or login error is connector health, not missing data.** If Mailchimp calls fail
with an expired login or authorization error, the appendix line should say "Mailchimp:
connection needs to be re-authorized — reconnect it in Connectors and rerun," not "no
email data." Name the fix, then continue the pulse without the email views. Before
writing that line, check the error did not come from the plugin's own registration
(`small-business:intuit-mailchimp`, the manifest key) while the owner's Mailchimp entry is live — if the owner's
entry works, use it and say nothing about reconnecting
(`../../../shared/connector-neutrality.md`, "One connector, two registrations").

---

## Sentiment

| Source | What to pull |
|---|---|
| Public reviews | Recent Google, Yelp, and industry-site reviews via web research |
| PayPal, Stripe | Dispute and chargeback counts and reasons |
| Gmail or Microsoft 365 | Inbound complaints, cancellation requests, refund asks |
| HubSpot | Ticket volume and themes, if support runs through the CRM |

Sentiment is the leading indicator in this pulse. It moves before revenue does, which is exactly what makes it worth including.

---

## The uploaded-file path

A first-class mode, not a degraded one. Many owners in this segment have no clean connector on the growth side at all.

What to ask for, in plain language:

- "Export your deals from the CRM" — funnel conversion
- "Export your sales report for the month" — channel and product performance
- "Download the campaign performance CSV from Ads Manager" — campaign return
- "Paste in your recent reviews" — sentiment

Read the header row, map the columns, and build the identical pulse. If a needed column is absent, name it — "there's no source column, so I can't break leads out by channel" — rather than quietly dropping the view.

---

## Parallel-pull rule

Every call goes out in one batch. This pulse routinely touches five or six systems.

Record failures internally and list them once in the appendix. Never surface a connector error in the middle of the brief — the owner asked about growth, not about integrations.
````

</details>
