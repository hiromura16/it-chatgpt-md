# 出力ひな型

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/business-pulse/reference/output_template.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/business-pulse/reference/output_template.md`

# 出力ひな型

これは、すべてのパルスが従わなければならない正確な構造です。 セクションを並べ替えないでください。 コネクタがデータなしで返さない場合のみセクションを省略します。空のヘッダーは決して残しません。

変数は `{{double braces}}` のプレースホルダーで、計算された値に置き換えられます。矢印の慣例: ▲ 上、▼下、 连续フラット(&lt;1% 変化)。矢印の後に常にデルタ値を示します。

`{{CCY}}` 企業のISO通貨コードは、 `## Business context` ブロック (block) `../../../shared/currency-and-locale.md` ) — `AUD` , `GBP` , `USD` . 決してベアを放つ `$` .

---

``````text
# ビジネスパルス — {{Day, Month Date, Year}}

**全体: {{ __ }} {{one-line status, "現金健康, 1つの過剰摂取は注意を必要とします。"}}}**

## TL;DR

- {{Most important number-backed fact, e.g. "Cash balance USD 84k, down USD 6k WoW — two large vendor payments cleared."}}
- {{Second most important, e.g. "USD 3,400 from Acme Corp is 47 days overdue — no response since Mar 12."}}
- {{Third, e.g. "Pipeline USD 128k weighted; two deals gone cold this week."}}

---

## マネー&ファイナンス — {{🟢|🟡|🔴}}

- **現金残高** : {{CCY}} {{BALANCE}} ( {{▲|▼|▬}} {{CCY}} {{DELTA}} ウィズ・ワイ
- **MTD 収益** : {{CCY}} {{MTD}} 対. {{CCY}} {{PRIOR_MTD}} 先月(先月) {{▲|▼|▬}} {{PCT}} %)
- **優れたAR** : {{CCY}} {{AR_TOTAL}} 全体で {{N}} 請求書を開く

**AR エイジング**
- 0～30日: {{CCY}} {{AR_0_30}}
- 31～60日: {{CCY}} {{AR_31_60}} {{🟡 if nonzero}}
- 61日以上: {{CCY}} {{AR_61}} {{🔴 if nonzero}}

**超過30日**
- {{customer}} — {{CCY}} {{amount}} ( {{days}} 日経オーバーデュー
- {{customer}} — {{CCY}} {{amount}} ( {{days}} 日 時

---

## ̇ 返品・交換 - {{🟢|🟡|🔴}}

- **7日間の決済** : {{CCY}} {{SETTLEMENTS}} ( {{▲|▼|▬}} {{PCT}} % 対. 7 日前)
- **PayPal**: {{CCY}} {{PAYPAL_TOTAL}} | **スクエア**: {{CCY}} {{SQUARE_TOTAL}} {{omit if not connected}}

**不正取引**
- {{amount}} — {{counterparty}} — {{status: failed/pending/large}}
- {{or "No unusual transactions this week."}}

---

## パイプライン {{🟢|🟡|🔴}}

- **重くされたパイプライン** : {{CCY}} {{WEIGHTED}} ( {{▲|▼|▬}} {{CCY}} {{DELTA}} ウィズ・ワイ
- **適用範囲対ターゲット** : {{RATIO}} x 月間目標 {{🟢|🟡|🔴}}
- **今週の休館日** : {{CCY}} {{CW}} 全体で {{N}} 取引条件
- **新規取引が作成されました**: {{N}} ({{CCY}} {{TOTAL}})

**注意が必要なお得な情報**
- {{deal name}} — {{stage}} — {{why: gone cold / slipped / stalled}}
- {{or "No deals flagged this week."}}

---

## 今週の日程

- {{Meeting/deadline — external party, why it matters}}
- {{Meeting/deadline}}
- {{Meeting/deadline}}
{{3–5 items max. Omit internal-only calendar noise.}}

---

## ◀️ 時計リスト

- {{sender / source}} — {{one-line summary of what needs attention}}
- {{sender / source}} — {{summary}}
{{Or: "No urgent threads detected." — include this explicitly so the owner knows the check ran.}}

---

## ✨1 優先順位

お名前、ご担当者、ご担当者様、ご担当者様、ご担当者様、お見積りを承っております。
「キャッシュフローの見直し」とは、Acme社のUSD 4,200請求書は23日間です。
電話でのお問い合わせは、お電話で承っております。

---

## エクステンション

**ウィンドウ**: {{date range}}

**引く源**: {{list of connectors that returned data}}

**ソースが利用できなくなった**: {{list with reason, e.g. "Gmail — auth error" or "Zoho Desk — not connected"}}

**使用される境界**: {{note any TODO thresholds that are still defaults}}
``````

---

## ルールのフォーマット

1. **株式について** : 通貨コード、数字 — `AUD 43k` 数千, `GBP 1.2m` 数百万。 不要な小数、決して大麦のシンボルはありません。
2. **パーセンテージ** : トレンド(「▲ 8.3%」など)の1つの小数。
3. **日程表** : 偽物で人間が読める, 所有者の国の慣習(14 4月) 米国のためのほとんどの国, 「Apr 14」 — `../../../shared/currency-and-locale.md`; メタデータにおけるISO (「2026-04-14」).
4. **矢印の間隔** : `▲ USD 2k` なし `▲USD 2k`
5. **長谷 正** : 1ページ目指す。最大2ページ。セクションバルーンの場合、予報を締めます。

---

<details>
<summary>原文を開く</summary>

````text
# Output Template

This is the exact structure every pulse must follow. Do not reorder sections. Omit a section only if its connector returned no data — never leave an empty header.

Variables in `{{double braces}}` are placeholders — replace with computed values. Arrow convention: ▲ up, ▼ down, ▬ flat (<1% change). Always show the delta value after the arrow.

`{{CCY}}` is the business's ISO currency code from the `## Business context` block (`../../../shared/currency-and-locale.md`) — `AUD`, `GBP`, `USD`. Never emit a bare `$`.

---

```markdown
# Business Pulse — {{Day, Month Date, Year}}

**Overall: {{🟢|🟡|🔴}} {{one-line status, e.g. "Cash healthy, one overdue invoice needs attention."}}}**

## TL;DR

- {{Most important number-backed fact, e.g. "Cash balance USD 84k, down USD 6k WoW — two large vendor payments cleared."}}
- {{Second most important, e.g. "USD 3,400 from Acme Corp is 47 days overdue — no response since Mar 12."}}
- {{Third, e.g. "Pipeline USD 128k weighted; two deals gone cold this week."}}

---

## 💰 Cash & Finance — {{🟢|🟡|🔴}}

- **Cash balance**: {{CCY}} {{BALANCE}} ({{▲|▼|▬}} {{CCY}} {{DELTA}} WoW)
- **MTD revenue**: {{CCY}} {{MTD}} vs. {{CCY}} {{PRIOR_MTD}} last month ({{▲|▼|▬}} {{PCT}}%)
- **Outstanding AR**: {{CCY}} {{AR_TOTAL}} across {{N}} open invoices

**AR aging**
- 0–30 days: {{CCY}} {{AR_0_30}}
- 31–60 days: {{CCY}} {{AR_31_60}} {{🟡 if nonzero}}
- 61+ days: {{CCY}} {{AR_61}} {{🔴 if nonzero}}

**Overdue > 30 days**
- {{customer}} — {{CCY}} {{amount}} ({{days}} days overdue)
- {{customer}} — {{CCY}} {{amount}} ({{days}} days)

---

## 📈 Revenue & Sales — {{🟢|🟡|🔴}}

- **7-day settlements**: {{CCY}} {{SETTLEMENTS}} ({{▲|▼|▬}} {{PCT}}% vs. prior 7 days)
- **PayPal**: {{CCY}} {{PAYPAL_TOTAL}} | **Square**: {{CCY}} {{SQUARE_TOTAL}} {{omit if not connected}}

**Unusual transactions**
- {{amount}} — {{counterparty}} — {{status: failed/pending/large}}
- {{or "No unusual transactions this week."}}

---

## 🔮 Pipeline — {{🟢|🟡|🔴}}

- **Weighted pipeline**: {{CCY}} {{WEIGHTED}} ({{▲|▼|▬}} {{CCY}} {{DELTA}} WoW)
- **Coverage vs. target**: {{RATIO}}x monthly target {{🟢|🟡|🔴}}
- **Closed-won this week**: {{CCY}} {{CW}} across {{N}} deals
- **New deals created**: {{N}} ({{CCY}} {{TOTAL}})

**Deals needing attention**
- {{deal name}} — {{stage}} — {{why: gone cold / slipped / stalled}}
- {{or "No deals flagged this week."}}

---

## 📅 This Week

- {{Meeting/deadline — external party, why it matters}}
- {{Meeting/deadline}}
- {{Meeting/deadline}}
{{3–5 items max. Omit internal-only calendar noise.}}

---

## ✉️ Watch List

- {{sender / source}} — {{one-line summary of what needs attention}}
- {{sender / source}} — {{summary}}
{{Or: "No urgent threads detected." — include this explicitly so the owner knows the check ran.}}

---

## ⚠️ #1 Priority

{{One specific thing to act on today. Name amounts, people, deadlines.
Not "review cash flow" — say "The USD 4,200 invoice from Acme Corp is 23 days
overdue. Call Sarah Chen at 415-555-0192 today."}}

---

## Appendix

**Window**: {{date range}}

**Sources pulled**: {{list of connectors that returned data}}

**Sources unavailable**: {{list with reason, e.g. "Gmail — auth error" or "Zoho Desk — not connected"}}

**Thresholds used**: {{note any TODO thresholds that are still defaults}}
```

---

## Formatting rules

1. **Amounts**: the business's currency code, then the figure — `AUD 43k` for thousands, `GBP 1.2m` for millions. No unnecessary decimals, never a bare symbol.
2. **Percentages**: one decimal for trends (e.g. "▲ 8.3%"), integers elsewhere.
3. **Dates**: human-readable in prose, in the owner's country convention ("14 Apr" for most countries, "Apr 14" for the US — `../../../shared/currency-and-locale.md`); ISO in metadata ("2026-04-14").
4. **Arrow spacing**: `▲ USD 2k` not `▲USD 2k`.
5. **Length**: aim for one page. Two pages max. If a section balloons, tighten prose.
````

</details>
