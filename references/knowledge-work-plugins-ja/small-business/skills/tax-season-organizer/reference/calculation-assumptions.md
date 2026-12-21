# 税計算の前提 — 数字は2025年の納税年

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/tax-season-organizer/reference/calculation-assumptions.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/tax-season-organizer/reference/calculation-assumptions.md`

# 税計算の前提 — 数字は2025年の納税年

このファイルは四半期に計算された税金計算で使用される数学と仮定を文書化します。
常に出力中の仮定を表面にし、経理者は調節できます。

> **上記各レート、ブラケット、賃金ベース、および期限は2025図です。** 数学
> は、ストールを行わない。番号は行ない。このファイルから任意の数を使用する前に、それをチェック
> 納税年を経って、オーナーが実際に尋ねている。
>
> **質問の納税年が2025でない場合:** これらの数字を静かに再利用してはならない。
> 置換を発明しないでください。 出力でそう言って、所有者の単語:
>
> > 「使用したブラケット、賃金ベース、および期限が2025数字で、あなたが尋ねている
> > 約 `&lt;year>` . 毎年変化します。 いずれかの現在の数字を与えるか、
> > 下のすべてを粗い形として扱い、あなたの会計士が実質を置くことを許可して下さい
> > 数字で。
>
> 現年図が権威あるソース(IRS.gov または a)から取得できる場合
> 公開されたIRS収益手順)、それを使用して、そこから来た場所と日付
> 取得。 それ以外の場合は、フォールバックは所有者に尋ねる、推測しません。ブラケットテーブル
> メモリから発明されたページは、実際のページのように見えます。

---

## 自己雇用(SE)税

SE 税は、単独のプロピリエーター、シングルメンバー LLC、およびパートナーに適用されます。 **なし** が適用されます
自社W-2賃金にS-corpオーナー様へ(配布のみ、その一部が異なります)。

**方式:**
``````text
SE税ベース=純利益×92.35%
                  (雇用主控除の7.65%削減口座)
SE税 = SE税ベース × 15.3%
                  (12.4% 社会保障 + 2.9% メディケア)
                  注意: 社会保障のみ賃金ベース(USD 176,100 2025)に適用されます
控除可能な半分=SE税÷ 2 ← 課税所得を削減
``````

**事例:**
``````text
売上高:USD 80,000
SE税ベース:USD 80,000 × 92.35% = USD 73,880
消費税:米ドル73,880 × 15.3% = USD 11,304
引き込み式の半分:USD 11,304 ÷ 2 = USD 5,652
``````

---

## 連邦所得税の見積もり

### 業務の種類と税金の考え方

| 業務用タイプ | 所得税の支払い | SE税は適用されますか? |
|--------------|---------------------|-----------------|
| ソールプロピリエーター/シングルメンバーLLC | スケジュールC → 個人1040 | はい |
| パートナーシップ/マルチメンバー合同会社 | スケジュール K-1 → 個人 1040 | はい(収入が当たる) |
| S-corporation(スコープ) | W-2 賃金 + K-1 分配 → 1040 | 賃金のみ |
| C-corporation(C)の設立 | 別々の企業リターン | なし(代わりに納税) |

デフォルト仮定: **ソールプロピュータ** ユーザがそうでなければ。常にこれを状態にします。

### 連邦所得税ブラケット(2025年、単一ファイル)

| 税所得税 | レート |
|---------------|------|
| USD 0 - 米ドル 11,925 | 10% |
| USD 11,926 - 米ドル 48,475 | 12% |
| 米ドル 48,476 – USD 103,350 | 22% |
| 米ドル 103,351 – USD 197,300 | 24% |
| 米ドル 197,301 - USD 250,525 | 32% |
| 米ドル 250,526 – USD 626,350 | 35% |
| USD 626,350 以上 | 37% |

**荒い見積もりのために** , 単一の有効なレートを適用します。. ほとんどのSMBのデフォルトとして22%を使用してください
ユーザがより多くの情報を与えない限り、所有者。 明示的にこの仮定に注意してください。

**調整された純利益**(税金計算のため)
``````text
調整された純 = 純利益 − (SE税÷ 2) − QBI控除(該当する場合)
``````
QBIの控除(有資格所得の20%まで)は、多くのSMBにとって重要なことです。
ベース見積りに含まれていないこと、会計士は適用すべきであることに注意してください。

---

## YTDネット利益対年純利益

これらは2つの異なる数字であり、それらを混合することは最も簡単な方法です。
所有者は間違った図です。各行が使用する1つのことを明示してください。

- **YTDネット利益** — 1月1日から最終日までに実際に本が表示されるもの
  最後の完成した四半期。 事実。
- **年間売上高** — YTD 純利益は、年中にわたって計画されています。
  見積り、お見積もりのみ。

``````text
annualized_net = YTD_net ÷ months_elapsed × 12
``````

**税数学は、毎年実施された数値で実行されます** , SE 税,ブラケット,
賃金ベースはすべて所得のフル年に適用されます。SE税と連邦所得税をオンに実行
年毎のネットを分割し、四半期全体で結果の年間責任を分別します。

**ラベル付けされる数字を両方表示して下さい** ですから、オーナーは何を映し出すかを予測できるんです
です。:

``````text
YTD純利益(Jan 1 – 6月30日): 実際の米ドル64,000本から
年間売上高:USD 128,000、YTD÷ 6ヶ月×12
``````

直線的な年配は、今年の残りがすでに部分のように見えると仮定します
銀行口座。単純に間違っている季節営業のため。 **一度に相談**年
均等に実行し、そうでなければ、所有者の実感をフルイヤーとラベル使用してください
YTDからプロジェクトをしない「所有者見積」

---

## 四半期決算期(2025年)

| クォーター | 期間のカバー | 支払期限 |
|---------|---------------|-------------|
| Q1 | 1月1日～3月31日 | 2025年4月15日 |
| Q2 | 4月1日～5月31日 | 2025年6月16日 |
| Q3 | 6月1日～8月31日 | 2025年9月15日 |
| Q4 | 9月1日〜12月31日 | 2026年1月15日 |

土日祝日前後の1日2回、当日のシフトを予定しております。
今年のお越しの時期ではなく、

---

## すでに四半期が見逃されたとき

当日は、支払ったものの無い期限を過ぎてもよい。
残りの部分に静かに四半期を逃した - 遅くなるので、それは大声で言う
支払いは、次のものではなく、独自の期限から利益とペナルティをaccrues。

3つの部分でそれを扱います:

1. **名 名 名** 「Q2は6月16日(金)の期限が過ぎて、支払いが見つからなかった」
   警告が漠然とない。
2. **順にキャスティング番号から別々に表示します。** 行の1行
   遅くなると、次の予定された支払いのための1行。 2つの決定、2つの数字。
3. **ペンダントにペナルティの質問を送信します。** 過払いの罰則と利益
   フォーム2210の四半期ごとに計算され、このスキルを事前に数値化します
   ありません。適用するフラグ、その金額を推定しません。

残り部分は、前回四半期のみをカバーします。 残っているもののない場合、
残高が返還と期限を記すと、残高が確定していると言えます。

---

## 安全な港の規則

支払いの罰を避けるため、合計の見積りは少なくとも以下のものでなければなりません。
- **100%** 年税制上の責任(または) **110%** 先年AGIがUSD 150,000を超えた場合
- **90%** 現年度の税制上の責任

常に出力に注意してください。ユーザーの会計士は、前年税額の数値を確認する必要があります。

---

## 見積もりが含まれていないもの

常にこれらの除外をすべての出力にリストします。
- 州税・地方税
- QBIの控除(セクション199A - まで20%の連邦税を減らすことができます)
- 事務所案内
- 車両の誘導
- 減価償却/セクション179
- 退職金(SEP-IRA、ソロ401k) — SEの税制ベースを大幅に削減できます
- 自己雇用のための健康保険の控除
- 年中純営業損失キャリーフォワード

これらは、最終的な番号を意味的に減らすことができます。それらにフラグを付けて、会計士がそれらを適用します。

---

<details>
<summary>原文を開く</summary>

````text
# Tax Calculation Assumptions — figures are for the 2025 tax year

This file documents the math and assumptions used in quarterly estimated tax calculations.
Always surface these assumptions in the output so the accountant can adjust.

> **Every rate, bracket, wage base, and due date below is a 2025 figure.** The math
> does not go stale; the numbers do. Before using any number from this file, check it
> against the tax year the owner is actually asking about.
>
> **If the tax year in question is not 2025:** do not quietly reuse these figures and
> do not invent replacements. Say so in the output, in the owner's own words:
>
> > "The bracket, wage base, and due dates I used are 2025 figures and you're asking
> > about <year>. Those change every year. Either give me the current numbers, or
> > treat everything below as a rough shape and let your accountant put the real
> > figures in."
>
> If a current-year figure can be fetched from an authoritative source (IRS.gov or a
> published IRS revenue procedure), use it and cite where it came from and the date
> fetched. Otherwise the fallback is asking the owner, never guessing. A bracket table
> invented from memory looks exactly like a real one on the page.

---

## Self-employment (SE) tax

SE tax applies to sole proprietors, single-member LLCs, and partners. It does **not** apply
to S-corp owners on their W-2 wages (only on distributions — and even that varies).

**Formula:**
```
SE tax base     = net profit × 92.35%
                  (the 7.65% reduction accounts for the employer-equivalent deduction)
SE tax          = SE tax base × 15.3%
                  (12.4% Social Security + 2.9% Medicare)
                  Note: Social Security only applies up to the wage base (USD 176,100 for 2025)
Deductible half = SE tax ÷ 2   ← reduces taxable income
```

**Example:**
```
Net profit:      USD 80,000
SE tax base:     USD 80,000 × 92.35% = USD 73,880
SE tax:          USD 73,880 × 15.3%  = USD 11,304
Deductible half: USD 11,304 ÷ 2      = USD 5,652
```

---

## Federal income tax estimate

### Business types and how they're taxed

| Business type | How income is taxed | SE tax applies? |
|--------------|---------------------|-----------------|
| Sole proprietor / single-member LLC | Schedule C → personal 1040 | Yes |
| Partnership / multi-member LLC | Schedule K-1 → personal 1040 | Yes (on earned income) |
| S-corporation | W-2 wages + K-1 distributions → 1040 | On wages only |
| C-corporation | Separate corporate return | No (payroll taxes instead) |

Default assumption: **sole proprietor** unless the user specifies otherwise. Always state this.

### Federal income tax brackets (2025 tax year, single filer)

| Taxable income | Rate |
|---------------|------|
| USD 0 – USD 11,925 | 10% |
| USD 11,926 – USD 48,475 | 12% |
| USD 48,476 – USD 103,350 | 22% |
| USD 103,351 – USD 197,300 | 24% |
| USD 197,301 – USD 250,525 | 32% |
| USD 250,526 – USD 626,350 | 35% |
| Over USD 626,350 | 37% |

**For a rough estimate**, apply a single effective rate. Use 22% as the default for most SMB
owners unless the user gives you more info. Note this assumption explicitly.

**Adjusted net income** (for tax calculation):
```
Adjusted net = net profit − (SE tax ÷ 2) − QBI deduction (if applicable)
```
The QBI deduction (up to 20% of qualified business income) is significant for many SMBs —
note that it's not included in the base estimate and the accountant should apply it.

---

## YTD net profit vs. annualized net profit

These are two different numbers and mixing them up is the easiest way to hand an
owner a wrong figure. Be explicit about which one each line uses.

- **YTD net profit** — what the books actually show from January 1 through the end
  of the last completed quarter. A fact.
- **Annualized net profit** — YTD net profit projected across the full year. An
  estimate, and only ever an estimate.

```
annualized_net = YTD_net ÷ months_elapsed × 12
```

**The tax math runs on the annualized figure**, because SE tax, the bracket, and the
wage base all apply to a full year of income. Run SE tax and federal income tax on
annualized net, then divide the resulting annual liability across quarters.

**Show both numbers, always labeled**, so the owner can see the projection for what
it is:

```
YTD net profit (Jan 1 – Jun 30):   USD 64,000   actual, from the books
Annualized net profit:            USD 128,000   projected, YTD ÷ 6 months × 12
```

Straight-line annualizing assumes the rest of the year looks like the part already
banked. For a seasonal business that is simply wrong. **Ask once** whether the year
runs evenly, and if it does not, use the owner's own sense of the full year and label
it "owner estimate, not projected from YTD."

---

## Quarterly due dates (2025 tax year)

| Quarter | Period covered | Payment due |
|---------|---------------|-------------|
| Q1 | Jan 1 – Mar 31 | April 15, 2025 |
| Q2 | Apr 1 – May 31 | June 16, 2025 |
| Q3 | Jun 1 – Aug 31 | September 15, 2025 |
| Q4 | Sep 1 – Dec 31 | January 15, 2026 |

Dates shift by a day or two each year around weekends and holidays. Confirm the
current year's dates rather than carrying these forward.

---

## When a quarter has already been missed

Today's date can land past a due date with nothing paid against it. Do not fold a
missed quarter silently into the remaining ones — say it out loud, because a late
payment accrues interest and penalty from its own due date, not from the next one.

Handle it in three parts:

1. **Name what was missed.** "Q2 was due June 16 and I don't see a payment against
   it." Amount and date, not a vague warning.
2. **Show the catch-up separately from the going-forward number.** One line for what
   is late, one line for the next scheduled payment. Two decisions, two figures.
3. **Send the penalty question to the accountant.** Underpayment penalty and interest
   are computed per quarter on Form 2210 and depend on prior-year figures this skill
   does not have. Flag that it applies; never estimate the amount.

The remaining-quarters division only covers quarters still ahead. If none are left,
say the balance is due with the return and note the filing deadline.

---

## Safe harbor rule

To avoid underpayment penalties, total estimated payments must be at least the lesser of:
- **100%** of prior year tax liability (or **110%** if prior year AGI exceeded USD 150,000)
- **90%** of current year tax liability

Always note this in output. The user's accountant should confirm prior-year tax figures.

---

## What the estimate does NOT include

Always list these exclusions in every output:
- State and local income taxes
- QBI deduction (Section 199A — can reduce federal tax by up to 20%)
- Home office deduction
- Vehicle deductions
- Depreciation / Section 179
- Retirement contributions (SEP-IRA, Solo 401k) — can significantly reduce SE tax base
- Health insurance deduction for self-employed
- Prior-year net operating loss carryforward

These can meaningfully reduce the final number. Flag them so the accountant applies them.
````

</details>
