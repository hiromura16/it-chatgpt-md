# 作業例:四半期毎の見積り税

[総合目次](../../../../../README.md) ｜ [小規模事業の実務](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/tax-season-organizer/reference/examples/quarterly-estimate.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/tax-season-organizer/reference/examples/quarterly-estimate.md`

# 作業例:四半期毎の見積り税

**シナリオ:** サラはフリーランス・グラフィック・デザイン事業を単独のプロピタとして運営しています。
「Q2の税金はいくら払うべきか」と尋ねる

---

## ステップ1:QuickBooksからYTD P&Lを引っ張る

QuickBooks P&L — 1月1日〜3月31日 2025:
- 総所得:USD 48,000
- 運用費用:USD 12,500(ソフトウェア、機器、マーケティング)
- 純正所得: **米ドル 35,500**

---

## ステップ2:事前の支払いを依頼する

> 「今年は、お会計の見積りをしたのですが?」

サラ:「4月の2,000ドルをQ1で支払った」

---

## ステップ3:計算

``````text
YTD純利益(Q1):USD 35,500
年間売上高:USD 35,500 × 4 = USD 142,000 ← 荒年化

自己雇用税:
  SEベース:USD 142,000×92.35%=USD 131,137
  消費税:USD 131,137 × 15.3% = USD 20,064
  (Soc. Sec. キャップ USD 176,100 — ヒットしない、フルレートが適用されます)
  引き込み式の半分: = USD 10,032

連邦所得税:
  調整された網:米ドル142,000 − USD10,032 = USD131,968
  ブラケット:22%(推定;実際の世帯の所得と異なる場合があります)
  連邦税:米ドル 131,968 × 22% = USD 29,033

年間責任の合計:
  SE税 + 連邦 = USD 20,064 + USD 29,033 = USD 49,097

四半期別故障:
  年間責任:USD 49,097
  支払額(Q1): −USD 2,000
  残り:米ドル 47,097 ÷ 3 残りの四半期 = USD 15,699/四半期
  Q2 支払期限 6月 16日: ~USD 15,700
``````

---

## ステップ4:サラに渡される出力

``````text
## 見積り額のまとめ — Q2 2025
準備 4月 24, 2025 · 会計士によるレビューのために · 税務アドバイス

**YTD純利益(Jan 1 – 3月 31):** 米ドル 35,500
**毎年恒例の純利益を推定:** USD 142,000 (Q1 から認証)
**想定される事業種別:** ソールプロピュータ(会計士と同等)

### 自己雇用税
米ドル 142,000 × 92.35% × 15.3% = USD 20,064
控除SEハーフ:USD 10,032

### 連邦所得税の見積もり
調整された純利益:USD 131,968
想定ブラケット:22%(会計士と同等 — 世帯所得がこれに影響を及ぼす)
連邦所得税の見積もり:USD 29,033

### 年間総計の責任
USD 20,064 + USD 29,033 = **米ドル 49,097**

### Q2 支払
年間責任:USD 49,097
支払金額が少ない: −USD 2,000
残り:米ドル 47,097 ÷ 3 四半期 = **〜USD 15,700 による 6月 16, 2025**

### 安全な港のノート
過払いのペナルティを避けるため: 2024の合計2025の支払い≥100%を保障して下さい
税(または2024 AGIの場合110%>USD 150,000)。その数字の会計士に尋ねます。

### 前提 - あなたの会計士とのレビュー
- 連邦ブラケット:22%(有効な率は異なる場合があります)
- 業務体制:単独の推進者(要約)
- 年間化:Q1×4 — 所得は季節的になる
- 州税:含まれていません
- QBIの控除(20%まで):適用されません — 連邦税を大幅に削減できます
- 退職金、家屋、車輌:未適用
``````

---

<details>
<summary>原文を開く</summary>

````text
# Worked Example: Quarterly Estimated Tax

**Scenario:** Sarah runs a freelance graphic design business as a sole proprietor.
She asks: "How much should I pay in estimated taxes for Q2?"

---

## Step 1: Pull YTD P&L from QuickBooks

QuickBooks P&L — January 1 through March 31, 2025:
- Gross income: USD 48,000
- Operating expenses: USD 12,500 (software, equipment, marketing)
- Net ordinary income: **USD 35,500**

---

## Step 2: Ask about prior payments

> "Have you made any estimated tax payments so far this year?"

Sarah: "I paid USD 2,000 in April for Q1."

---

## Step 3: Calculate

```
YTD net profit (Q1):        USD 35,500
Annualized net profit:      USD 35,500 × 4 = USD 142,000  ← rough annualization

Self-employment tax:
  SE base:   USD 142,000 × 92.35%  = USD 131,137
  SE tax:    USD 131,137 × 15.3%   = USD 20,064
  (Soc. Sec. cap at USD 176,100 — not hit, full rate applies)
  Deductible half:              = USD 10,032

Federal income tax:
  Adjusted net: USD 142,000 − USD 10,032 = USD 131,968
  Bracket: 22% (estimated; actual may vary with household income)
  Federal tax:  USD 131,968 × 22%     = USD 29,033

Total estimated annual liability:
  SE tax + federal = USD 20,064 + USD 29,033 = USD 49,097

Quarterly breakdown:
  Annual liability:       USD 49,097
  Payments made (Q1):    −USD 2,000
  Remaining:              USD 47,097 ÷ 3 remaining quarters = USD 15,699 per quarter
  Q2 payment due June 16: ~USD 15,700
```

---

## Step 4: Output delivered to Sarah

```
## Estimated tax summary — Q2 2025
Prepared April 24, 2025 · For review by your accountant · Not tax advice

**YTD net profit (Jan 1 – Mar 31):** USD 35,500
**Estimated annual net profit:** USD 142,000 (annualized from Q1 actual)
**Business type assumed:** Sole proprietor (confirm with accountant)

### Self-employment tax
USD 142,000 × 92.35% × 15.3% = USD 20,064
Deductible SE half: USD 10,032

### Federal income tax estimate
Adjusted net income: USD 131,968
Assumed bracket: 22% (confirm with accountant — household income affects this)
Federal income tax estimate: USD 29,033

### Total estimated annual liability
USD 20,064 + USD 29,033 = **USD 49,097**

### Q2 payment
Annual liability:      USD 49,097
Less Q1 payment made: −USD 2,000
Remaining:             USD 47,097 ÷ 3 quarters = **~USD 15,700 due by June 16, 2025**

### Safe harbor note
To avoid underpayment penalty: ensure total 2025 payments ≥ 100% of your 2024
tax (or 110% if 2024 AGI > USD 150,000). Ask your accountant for that figure.

### Assumptions — review with your accountant
- Federal bracket: 22% (effective rate may differ)
- Business structure: sole proprietor (assumed)
- Annualization: Q1 × 4 — income may be seasonal
- State taxes: not included
- QBI deduction (up to 20%): not applied — could reduce federal tax significantly
- Retirement contributions, home office, vehicle: not applied
```
````

</details>
