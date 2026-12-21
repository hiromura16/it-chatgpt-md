# より多くのソース

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/business-pulse/reference/v2_sources.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/business-pulse/reference/v2_sources.md`

# より多くのソース

同じパルスに2足以上足を踏み入れます。 脈拍は、接続されているものから構築され、優雅に劣化します。

---

## ショップ

商取引事業では、その日とないものを説明するパルスの違いです。

| プルーン | フィードをセクションする |
|---|---|
| 注文と収益、今日、7日間追跡 | 収益・販売 |
| 充填ステータス | 時計リスト — 過去のSLAは、パルスの中で最も実用的なもの |
| 払い戻しと返品 | 時計リスト |
| 移動プロダクトの低価格の警報 | 時計リスト |

約束されたウィンドウを過ぎた未完成の注文は、トップ付近にあります。 彼らは時間感度で、彼らは不満に変わります、そして他のセクションはそれらを表さない。

---

## レジャー — MYOB、NetSuite、QuickBooks、Xero、または Zoho Books

どの接続が接続されているかは、キャッシュ、収益、ARのレコードのシステムであり、パルスは所有者のブックキーパーまたはコントローラが参照する番号を報告します。 Ledgersはピア( `../../../shared/connector-neutrality.md`)です。 誰も別のものに対して優先されます。 同じメトリック、同じセクション; ツール名だけが変更 ( `data_sources.md` ).

**接続されている2つのレジャー:両方を読みます, 合計 1から.** レコードのソースである、アベンディックスで、その1つから現金、収益、AR合計を取っていると言います。他の製品は、それがユニークに保持しているものだけを供給します。

---

## 二重口座ルール

パルスは、潜在的な4つの場所の収益を見ます:レジャー、プロセッサ、ストアフロント、POS。

**収益源を1つ選び、その旨をお伝えします。** それらを膨らませる, 時々、倍以上で, そして、全体のパルスを信頼を停止するスポット.

注文:最初にレジャー(どちらが接続されています。2つの場合、所有者の名前のレコードのソース)、その後、プロセッサ、ストアフロント。選択したソースの下のすべてが詳細を提供します。チャネル分割、製品分割、決済タイミング - 合計ではありません。

``````text
収益 — AUD 43,200 MTD (ソース: Xero; 製品ミックスに使用されるShopify)
``````

### ソースの2倍のカウントも

単一ソースを選ぶことは十分ではありません。QuickBooksは、販売ごとに顧客を要約する2列を返します。サブクライアントやジョブが下にある場合は、その下に2行目が表示されます。親の要約列と、同じ数字を運ぶ別の合計行。レポートの組み込みのトップカスタムリストには、両方が含まれます。

そのため、顧客はこれらの列をまっすぐに構築されたすべてのランキングで2回表示されます。名前の下の1回、その名前の「合計」として、そしてそれらから計算されるすべての濃度図はオーバースタットされています。

メタデータ型がランキングや集計前に合計としてマークする行をドロップします。親のサマリー行をキープしてください。これは、取引の中での仕事やサブ顧客を使用する任意の本で保証されたエラーです。

---

## スケジュールされたプリセット

| プリセット | いつか | 形状: |
|---|---|---|
| 月曜日(祝日) | 週始発 | 完全な脈拍、先を向ける。何が来る、何の必要性の注意 |
| 金曜日 | 週末まで | 要約。何が動かされたか、閉まるもの、スリップしたものが |

同じスキル、異なるフラミング。

**二つのものは、本物に異なる文書です。** 月曜日は、週の約束と行動する最も重要なことにつながるはずです。金曜日は、実際に何が期待していたのかに反して起こったことを導きます。月曜日の報告書のように読み込まれる金曜日の要約は、間違った日に送信された月曜日の短いです。

一度に10年を経ち、その人が有益であると感じた。2回は依頼しないでください。

---

<details>
<summary>原文を開く</summary>

````text
# More sources

Two more legs into the same pulse. The pulse still builds from whatever is connected and degrades gracefully.

---

## Shopify

For a commerce business this is the difference between a pulse that describes their day and one that doesn't.

| Pull | Section it feeds |
|---|---|
| Orders and revenue, today and trailing 7 days | Revenue & Sales |
| Fulfillment status | Watch List — unfulfilled past SLA is the most actionable thing in the pulse |
| Refunds and returns | Watch List |
| Low-stock alerts on moving products | Watch List |

Unfulfilled orders past their promised window belong near the top. They are time-sensitive, they turn into complaints, and no other section surfaces them.

---

## The ledger — MYOB, NetSuite, QuickBooks, Xero, or Zoho Books

Whichever is connected is the system of record for cash, revenue, and AR, and the pulse reports the number the owner's bookkeeper or controller sees. Ledgers are peers (`../../../shared/connector-neutrality.md`): none takes precedence over another. Same metrics, same sections; only the tool names change (`data_sources.md`).

**Two ledgers connected: read both, total from one.** Ask which is the source of record, say which in the Appendix, and take cash, revenue, and AR totals from that one. The other supplies only what it uniquely holds.

---

## The double-count rule

The pulse potentially sees revenue in four places: the ledger, a processor, a storefront, and a POS.

**Pick one revenue source and say which.** Summing them inflates the number, sometimes by more than double, and an owner who spots that stops trusting the whole pulse.

Order: the ledger first (whichever is connected; if two, the owner's named source of record), then the processor, then the storefront. Everything below the chosen source supplies detail — channel splits, product splits, settlement timing — not totals.

```
Revenue — AUD 43,200 MTD (source: Xero; Shopify used for product mix)
```

### One source double-counts too

Picking a single source is not enough. QuickBooks own sales-by-customer summary returns two rows for any customer that has sub-customers or jobs beneath it: a summary row for the parent, and a separate total row carrying the identical figure. The report's built-in top-customer list includes both.

So a customer appears twice in any ranking built straight off those rows — once under its own name, once as "Total for" that name — and every concentration figure computed from them is overstated.

Drop rows whose metadata type marks them as a total before ranking or summing. Keep the parent summary row. This is a guaranteed error on any book that uses jobs or sub-customers, which in the trades is most of them.

---

## Scheduled presets

| Preset | When | Shape |
|---|---|---|
| Monday | Start of week | Full pulse, forward-looking. What's coming, what needs attention |
| Friday | End of week | Recap. What moved, what closed, what slipped |

Same skill, different framing.

**The two are genuinely different documents.** Monday should lead with the week's commitments and the single most important thing to act on. Friday should lead with what actually happened against what was expected. A Friday recap that reads like a Monday brief is a Monday brief sent on the wrong day.

Offer a cadence once, after a pulse the owner found useful. Don't ask twice.
````

</details>
