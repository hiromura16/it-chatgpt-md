# 作業例 — キャッシュフロースナップショット

[総合目次](../../../../../README.md) ｜ [小規模事業の実務](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/cash-flow-snapshot/reference/examples/worked-example.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/cash-flow-snapshot/reference/examples/worked-example.md`

# 作業例 — キャッシュフロースナップショット

**シナリオ:** 小規模なサービス事業。QuickBooks + PayPal接続。 3
アクティブのお客様、月払い、家賃の事務

---

## 入力データ(コネクターから脈動)

**AR の老化(QuickBooks):**

| 顧客サービス | 請求書 | 株式について | 期限日 | 日 顕著 |
|----------------|---------|----------|------------|------------------|
| アシム株式会社 | INV-112 | 米ドル 8,400 | 4月10日 | 12               |
| BlueSky LLC(ブルースカイ) | INV-108 | 米ドル 14,200 | 4月22日 | 0                |
| クレストウッド株式会社 | INV-115 | 米ドル 6,000 | 5月5日 | —                |

**歴史ある決済遅延(PayPal決済から):**

| 顧客サービス | 平均ラグ | スタッド・デベロッパー | 記録の支払い |
|----------------|----------|---------|--------------------|
| アシム株式会社 | 18 日 | 4 日 | 11                 |
| BlueSky LLC(ブルースカイ) | 7 日 | 2 日 | 8                  |
| クレストウッド株式会社 | 12 日 | 5 日 | 6                  |

**固定コスト(APの再発QuickBooks):**
- 給与:USD 22,000 — 4月15日
- 家賃:USD 3,200 — 5月1日
- ソフトウェアサブスクリプション:USD 480 — 5月1日ヒット

---

## ステップ3出力 — 調整された流入日

| 顧客サービス | 請求書の金額 | アドジ. 受信日 | 補足 |
|----------------|---------------|-------------------|-----------------------------------|
| アシム株式会社 | 米ドル 8,400 | 4月28日 | 期限: 4月10日(火)+ 18日(金) |
| BlueSky LLC(ブルースカイ) | 米ドル 14,200 | 4月29日 | デュー・エプロン・フォー 22 + 7日平均ラグ |
| クレストウッド株式会社 | 米ドル 6,000 | 5月17日 | 期限 5月5日+ 12日平均ラグ |

---

## ステップ4出力 — 30/60/90 予測

機密バンド計算:
- 重くされたavg stddev:3.6日
- 重くされたavgの平均ラグ: 12.7 日
- band_pct = 3.6 / 12.7 = **28.3%**

| ウィンドウ | 期待される流入 | 期待されるアウトフロー | ネットショップ | 低い(-28%) | 高(+28%) |
|---------|-----------------|-------------------|----------|------------|-------------|
| 0–30d   | 米ドル 22,600 | 米ドル 22,000 | +USD 600 ドル | 普通預金 5,928 | +USD 7,128 |
| 31–60d  | 米ドル 6,000 | 米ドル 3,680 | +USD 2,320 | +USD 1,670円 | +USD 2,970(税抜) |
| 61–90d  | 米ドル 0 | 米ドル 0 | 米ドル 0 | —          | —           |

---

## ステップ5出力 — リスクフラグ

1. **ペイロールのパンチ:** ペイロール (USD 22,000) が 4月15日に登場します。 低帯域の流入を通る
   4月14日:USD 0(ARレシートが4月28日～29日下落)。 ショートフォールリスク:最大USD 22,000。
   ※おすすめ:4月14日の前日のアメとブルースカイで受取可能時刻をご確認ください。*

2. **授受リスク:** アメ株式会社が18日遅れて、その米ドル 8,400
   請求書(4月10日以降)は、4月28日(金)に振り替えます。

---

## ステップ6出力 — チャットサマリー

``````text
キャッシュフロースナップショット — 4月23日 → 7月21日 2026
ソース:QuickBooks、PayPal

              期待される低い高い
30日分:+USD 600 −USD 5,928 +USD 7,128
60 日分: +USD 2,320 +USD 1,670 +USD 2,970
90日ネット:USD 0 — —

⚠ 2 リスクをフラグ付け:
  • ペイロールのパンチ:米ドル22Kの給与は4月15日に当たる;ARのレシートはまでクリアしません
    4月28日～29日 低帯域の不足リスク:最大USD 22,000
  • レイト・ペイヤ: アカム株式会社(明治18年～翌朝)が、米ドル8,400ドルの過去の給与計算日をシフト

機密帯:±28%(3つの顧客を横断した歴史的支払の分散に基づく)。

今回の予想は、QuickBooks AR/AP および PayPal 決済履歴に基づくものです。
会計のアドバイスの代用ではありません。あなたのブックキーパーで確認
資金調達の決定を行う前に.
``````

**XLSX: カスタマイズ** `cash-flow-snapshot-2026-04-23.xlsx` — 概要 / 詳細 / リスクシート。

---

<details>
<summary>原文を開く</summary>

````text
# Worked example — cash-flow-snapshot

**Scenario:** Small services business. QuickBooks + PayPal connected. Three
active customers, monthly payroll, office rent.

---

## Input data (pulled from connectors)

**AR aging (QuickBooks):**

| Customer       | Invoice | Amount   | Due Date   | Days Outstanding |
|----------------|---------|----------|------------|------------------|
| Acme Corp      | INV-112 | USD 8,400   | Apr 10     | 12               |
| BlueSky LLC    | INV-108 | USD 14,200  | Apr 22     | 0                |
| Crestwood Inc  | INV-115 | USD 6,000   | May 5      | —                |

**Historical payment lag (from PayPal settlements):**

| Customer       | Mean Lag | Std Dev | Payments on Record |
|----------------|----------|---------|--------------------|
| Acme Corp      | 18 days  | 4 days  | 11                 |
| BlueSky LLC    | 7 days   | 2 days  | 8                  |
| Crestwood Inc  | 12 days  | 5 days  | 6                  |

**Fixed costs (QuickBooks recurring AP):**
- Payroll: USD 22,000 — hits April 15
- Rent: USD 3,200 — hits May 1
- Software subscriptions: USD 480 — hits May 1

---

## Step 3 output — adjusted inflow dates

| Customer       | Invoice Amount | Adj. Receipt Date | Notes                             |
|----------------|---------------|-------------------|-----------------------------------|
| Acme Corp      | USD 8,400        | Apr 28            | Due Apr 10 + 18-day mean lag      |
| BlueSky LLC    | USD 14,200       | Apr 29            | Due Apr 22 + 7-day mean lag       |
| Crestwood Inc  | USD 6,000        | May 17            | Due May 5 + 12-day mean lag       |

---

## Step 4 output — 30/60/90 forecast

Confidence band calculation:
- Weighted avg stddev: 3.6 days
- Weighted avg mean lag: 12.7 days
- band_pct = 3.6 / 12.7 = **28.3%**

| Window  | Expected Inflows | Expected Outflows | Net      | Low (−28%) | High (+28%) |
|---------|-----------------|-------------------|----------|------------|-------------|
| 0–30d   | USD 22,600         | USD 22,000           | +USD 600    | −USD 5,928    | +USD 7,128     |
| 31–60d  | USD 6,000          | USD 3,680            | +USD 2,320  | +USD 1,670    | +USD 2,970     |
| 61–90d  | USD 0              | USD 0                | USD 0       | —          | —           |

---

## Step 5 output — risks flagged

1. **Payroll crunch:** Payroll (USD 22,000) hits April 15. Low-band inflows through
   April 14: USD 0 (both AR receipts fall April 28–29). Shortfall risk: up to USD 22,000.
   *Recommend: confirm receivables timing with Acme and BlueSky before April 14.*

2. **Late-payer risk:** Acme Corp historically pays 18 days late. Their USD 8,400
   invoice (due Apr 10) shifts to April 28 — after payroll.

---

## Step 6 output — chat summary

```
Cash Flow Snapshot — Apr 23 → Jul 21, 2026
Sources: QuickBooks, PayPal

              Expected    Low        High
30-day net:   +USD 600      −USD 5,928    +USD 7,128
60-day net:   +USD 2,320    +USD 1,670    +USD 2,970
90-day net:   USD 0         —          —

⚠ 2 risks flagged:
  • Payroll crunch: USD 22K payroll hits Apr 15; AR receipts don't clear until
    Apr 28–29. Low-band shortfall risk: up to USD 22,000.
  • Late-payer: Acme Corp (mean 18-day lag) shifts USD 8,400 past payroll date.

Confidence band: ±28% (based on historical payment variance across 3 customers).

This forecast is based on QuickBooks AR/AP and PayPal settlement history.
It is not a substitute for accounting advice — verify with your bookkeeper
before making financing decisions.
```

**XLSX:** `cash-flow-snapshot-2026-04-23.xlsx` — Summary / Detail / Risks sheets.
````

</details>
