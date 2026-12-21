# 通貨、国、金融年 — プラグイン全体のルール

[総合目次](../../README.md) ｜ [小規模事業の実務](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/shared/currency-and-locale.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/shared/currency-and-locale.md`

# 通貨、国、金融年 — プラグイン全体のルール

スコープ: 量、発動日、または期間を出す*あらゆるスキル
(「この四半期」は「日付」)** プラグインはグローバルです。 何も出ません
米ドル、年金事業、または米国税法を問わないものとします。
営業面は、米国に事業が含まれていると述べています。

---

## 値がどこから来るか

3つのフィールド `## Business context` ブロック、によって捕獲される `smb-onboard`
(`skills/smb-onboard/reference/onboard-checklist.md`の形式)

``````text
- **カントリー:** `<ISO 3166 two-letter code, e.g. GB, AU, NZ, US, CA>`
- **通貨:** `<ISO 4217 code the business invoices in, e.g. GBP, AUD, USD>`
- **年度末:** `<day and month, e.g. 30 June, 31 March, 31 December>`
``````

**依頼の前に、レジャーから読みます。** レジャーコネクタが
ライブ、組織の記録は3つすべてを実行します:QuickBooks `company_info` 、
. `get_organisation_info` と `get_organisation_financial_year` , MYOB
`myob_get_financial_year_dates` , NetSuite `ns_getSubsidiaries` (the)
子会社の記録は国通貨と基底通貨を運ぶ;金融年末
会計・優先設定から来ているので、コネクターがない場合は、
それを調べる)、 Zoho Books `get_organization` ( `country_code` , `currency_code` ,
と `fiscal_year_start_month` ゼロベース月インデックスとして — `0` は 1 月,
そのため、そのインデックスの前の月の最終日です。フィールド名
コネクターごとに異なる。コネクタが露出しているものを引っ張り、何を尋ねる
ありません。

**スキルが動くと、彼らが不在であるならば、** 一度に、ひとつの質問で尋ねてください。*"Which"
国のビジネスは、どの通貨で請求書を請求しますか?* ストア
ブロック内では、再び尋ねられません。 配信可能をブロックしないでください
それに: 所有者が中盤の場合、このセッションの回答で実行し、
あとは、保存してみると良い。

**ベンダーから国を推測してはならない。** Xero org は自動的にありません
オーストラリア;QuickBooksの会社はアメリカに自動的にではないです。 読みます
記録か尋ねて下さい。

---

## 株式について

- **ISOコード接頭辞、常に。** `GBP 1,240` , `AUD 18,400` , `USD 0.50` . 決して a
  bare `$` , `£` , または `€` は、どんなスキルが発光する: ベアシンボルはあいまいです
  4ドルの通貨を渡って、モノ列で誤ったレンダリングを行います。
- **通貨は保存された通貨です。** スキルが発する度に、
  ビジネスの `Currency` . 他の通貨で解決するプロセッサ (a)
  ストライプペイアウトのEURをGBPビジネスに)、独自の通貨で表示
  決済通貨は、無事に変換されません。
- **スプレッドシート番号の形式は、記号ではなくコードを使用します。** `"GBP "#,##0.00`
  `$#,##0.00` . 赤の負の値が適用されます。
- **省略はコードを保持します。** `GBP 43k`, `AUD 1.2m`.

---

## 悲しみ

スキルは、丸みと注意のしきい値(「差をオーバーラグ」)を運ぶ
0.50、「受領なし25を超える費用」「ベンダー600以上」

- **保存された通貨の数字として閾値を書きます。** 米ドルの数字ではありません。
  `0.50` , `25` , `200` はプラグインの丸みと注意のカットオフです。
  どの事業の請求書でも。 それらは、法的ではない、判断線です、
  変換を必要としない。
- **法的なしきい値の名前はその法律です。** 1099-NEC 600ラインは米国連邦
  法律。それを使用するスキルは、そう言うとおり、そのときだけ適用される `Country` アメリカ
  一般的な「コントラクターのしきい値」はありません。番号は政令に属しています。

---

## カントリースコープフロー

日本でのルールを1つに組み込まれているスキルはあります。
それ以外の場合:

- **国の特定のパスを実行する前に `Country` をチェックします。** いない場合
  道が造られた国は、その1行で言うように、スキルを言う
  それでも、国固有の数学を止めて、その国を止めることができます。例: *「四半期ごとに
  見積もりと1099パスは、米国連邦の税金のために建てられています。 あなたの本は、
  英国、だから私は米国ではなく、あなたの会計士のクローズドブックスパケットを渡すだろう
  見積り*
- **米国以外の事業で米国を計算し、それをラベル化することは絶対に行わない
  見積もり** 自信のあるラベルを持つ間違った税務番号は、これが失敗です
  ルールは、予防のために存在します。
- **流れは今日のこの方法にスコープ付けされます:** `tax-season-organizer` と `/tax-prep`
  (米国連邦の推定値と1099秒)、 `grant-rfp-writer` の機会
  ソース(米国連邦および州のポータル)、 `hiring-screener` 's のオンボーディング
  書類選考(USフォーム), `job-post-builder` 書式(US)
  雇用条件、既に管轄区域の免責条項を保有しています。

---

## 期間と日付

- **「この四半期」は「年～日付」「FYTD」は「最終年度」の決議
  に `Financial year end` ,** 所有者がなければ、カレンダー年ではなく
  カレンダーを言う。 実行して再使用して、財政的な年日を一度解決する
  これら。 「Q1」を求める年6月30日は7月から9月を意味します。
- **賛同の日付は、所有者の国の慣習に従う**(平成29年3月14日)
  世界で最も多く、「米国のための3月14日」。ファイル名の日付はISOを維持します
  `YYYY-MM-DD` どこでも。
- **締め切りは、政令に帰属します。** 「デュー15 9月」は米国連邦
  推定税日。米国パスのみ表示されます。

---

## 参照ファイルで作業例

プラグインの参照ファイルは、何百ものイラストの数字を書かれています
として `USD 1,240` . それらは、形状とトーンの出力ではなく、例です。 彼らはかもしれない
上記ルールは、実際のビジネスのためにどのようなスキルが出るかを管理します。
参照ファイルが図形として表示されているものではない。新しい例は、任意の
通貨; プラグインを渡るミックスは、罰金と軽度に好ましいです。

---

<details>
<summary>原文を開く</summary>

````text
# Currency, country, and financial year — plugin-wide rule

Scope: **every skill that emits an amount, a date in prose, or a period
("this quarter," "year to date").** The plugin is global. Nothing it emits
assumes US dollars, a calendar-year business, or US tax law unless the
business context says the business is in the US.

---

## Where the values come from

Three fields in the `## Business context` block, captured by `smb-onboard`
(format in `skills/smb-onboard/reference/onboard-checklist.md`):

```
- **Country:** <ISO 3166 two-letter code, e.g. GB, AU, NZ, US, CA>
- **Currency:** <ISO 4217 code the business invoices in, e.g. GBP, AUD, USD>
- **Financial year end:** <day and month, e.g. 30 June, 31 March, 31 December>
```

**Read them from the ledger before asking.** When a ledger connector is
live, the organisation record carries all three: QuickBooks `company_info`,
Xero `get_organisation_info` and `get_organisation_financial_year`, MYOB
`myob_get_financial_year_dates`, NetSuite `ns_getSubsidiaries` (the
subsidiary record carries country and base currency; the financial year end
comes from the accounting-period setup, so ask if the connector does not
expose it), Zoho Books `get_organization` (`country_code`, `currency_code`,
and `fiscal_year_start_month` as a zero-based month index — `0` is January,
so the year end is the last day of the month before that index). Field names
differ per connector; pull what the connector exposes and ask only for what
it does not.

**If they are absent when a skill runs,** ask once, in one question: *"Which
country is the business in, and what currency do you invoice in?"* Store the
answer in the block so it is never asked again. Do not block the deliverable
on it: run with the answer for this session if the owner is mid-task and
would rather store it later.

**Never guess a country from a vendor.** A Xero org is not automatically
Australian; a QuickBooks company is not automatically American. Read the
record or ask.

---

## Amounts

- **ISO code prefix, always.** `GBP 1,240`, `AUD 18,400`, `USD 0.50`. Never a
  bare `$`, `£`, or `€` in anything a skill emits: a bare symbol is ambiguous
  across four dollar currencies and renders wrong in a mono column.
- **The currency is the stored one.** Every amount a skill emits is in the
  business's `Currency`. A processor that settles in another currency (a
  Stripe payout in EUR to a GBP business) is shown in its own currency with
  the settlement currency named, never silently converted.
- **Spreadsheet number formats use the code, not a symbol.** `"GBP "#,##0.00`
  in place of `$#,##0.00`. Negative values in red still applies.
- **Abbreviations keep the code.** `GBP 43k`, `AUD 1.2m`.

---

## Thresholds

Skills carry rounding and attention thresholds ("flag a difference over
0.50," "expenses over 25 with no receipt," "vendors paid 600 or more").

- **Write thresholds as numbers in the stored currency,** not as USD figures.
  `0.50`, `25`, and `200` are the plugin's rounding and attention cut-offs in
  whatever the business invoices in. They are judgment lines, not legal ones,
  and they do not need converting.
- **A legal threshold names its law.** The 1099-NEC 600 line is US federal
  law. A skill that uses it says so, and applies it only when `Country` is US.
  There is no generic "contractor threshold"; the number belongs to a regime.

---

## Country-scoped flows

Some skills are built for one country's rules today. They do not pretend
otherwise:

- **Check `Country` before running the country-specific path.** If it is not
  the country the path was built for, say so in one line, say what the skill
  can still do, and stop the country-specific math. Example: *"The quarterly
  estimate and 1099 paths are built for US federal tax. Your books are in the
  UK, so I'll hand your accountant the closed-books packet instead of a US
  estimate."*
- **Never run a US calculation on a non-US business and label it an
  estimate.** A wrong tax number with a confident label is the failure this
  rule exists to prevent.
- **Flows scoped this way today:** `tax-season-organizer` and `/tax-prep`
  (US federal estimates and 1099s), `grant-rfp-writer`'s opportunity
  sources (US federal and state portals), `hiring-screener`'s onboarding
  paperwork list (US forms), `job-post-builder`'s offer letter (US
  employment terms, already carrying a jurisdiction disclaimer).

---

## Periods and dates

- **"This quarter," "year to date," "FYTD," "last financial year" resolve
  against `Financial year end`,** not the calendar year, unless the owner
  says calendar. Resolve the financial-year dates once per run and reuse
  them. A 30 June year-end business asking for "Q1" means July to September.
- **Dates in prose follow the owner's country convention** ("14 March" for
  most of the world, "March 14" for the US). Dates in filenames stay ISO
  `YYYY-MM-DD` everywhere.
- **Deadlines belong to a regime.** "Due 15 September" is a US federal
  estimated-tax date. It appears only on the US path.

---

## Worked examples in reference files

The plugin's reference files carry hundreds of illustrative figures written
as `USD 1,240`. They are examples of shape and tone, not output. They may
stay in USD. The rule above governs what a skill emits for a real business,
not what a reference file shows as an illustration. New examples may use any
currency; a mix across the plugin is fine and mildly preferable.
````

</details>
