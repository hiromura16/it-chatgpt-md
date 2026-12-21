# 理想の顧客プロファイルを付与する

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/lead-finder/reference/icp_method.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/lead-finder/reference/icp_method.md`

# 理想の顧客プロファイルを付与する

プロフィールは、所有者の説明からではなく、既に支払う顧客から来ます。所有者は、願望を説明しています。データが現実を記述し、2つは通常重要な方法で異なります。

---

## メソッド

**1. 付随する収益のあらゆる顧客を引っ張って下さい。**

QuickBooks:顧客名、総収益、最初の請求書の日付、平均日から支払います。 HubSpot:業界、規模、ソース、取引サイクルの長さ。アップロードされたCSVから:任意の列が存在します。

**2. 単独で収益ではなく、価値によってランク付け。**

顧客がよく支払う、時間通りに支払われ、滞在する価値がある。 3つすべてでランク付け:

``````text
値 = 合計収益 x 年数で保険料を削減し、低額の支払いを割引
``````

年間70日を要するUSD 40,000の顧客は12日間に支払うべき4人の年1月のUSD 22,000の顧客より前払いされ。

**3. 割れた上および底quartile。**

一番上の25%と最下25%を服用してください。 真ん中は何も言わない。

**4. それらを分けるものを見つけて下さい。**

あらゆる次元の上の比較は利用できます:

- 業界や取引
- 従業員、拠点、収益バンド
- 地理 — 所有者、都市または農村からの距離
- 彼らが到着する方法 — 紹介、検索、広告、ウォークイン
- 最初に買ったもの
- 到着した季節や月

有用な発見は、本物的に異なる2つのクォリティーが異なる次元です。 たとえクォリティーが業界を一層広げているのであれば、業界はプロファイルの一部ではありません。つまり、完成度のためにそれを含めて言う。

**5. 所有者の言語のプロファイルを状態にします。**

``````text
最高の顧客は好みを見ます:
  <industry or trade>, <size band>, <geography>
  通常は、経由して発見 `<channel>`
  最初に購入は、通常 `<product or service>`

一番の顧客は以下のようなものを見ています。
  <the counter-pattern, when it's clear>
``````

パターンがほぼ同じように、対人パターンが重要である。「年中10人の従業員の抱擁下に」と、任意のターゲティング基準よりも多くのお金を節約する。

---

## 作業例

HVACの建築業者の顧客の輸出、340列。

**共有されるトップのquartile:** 商用物件の管理者、3つ以上の建物、25マイル以内に、紹介で到着し、最初の仕事は修理ではなくメンテナンス契約でした。

**最下のquartileは共有しました:** 単一プロパティ住宅, 検索広告から到着, 最初の仕事は緊急修理だった.

**プロフィールは背部を書いていました:**

``````text
最高の顧客は好みを見ます:
  商業施設管理者は3つ以上の建物を持ち、25マイル以内に運営しています。
  通常、紹介で到着します。
  応急処置ではなく、メンテナンス契約を第一に行います。

一番の顧客は以下のようなものを見ています。
  緊急の修正を求める検索広告から単一プロパティ住宅。
  一度に支払い、戻って来てはいけない。
``````

オーナーの修正:「右、しかし、約15棟のプロパティマネージャーが大きな地域事務所に行く」

補正は、全体の濃縮ステップよりも価値があり、プロファイルバックを表示するときにのみ表面です。

---

## データのほとんどが少ないとき

一部の所有者は、顧客とCRMはありません。 方法はまだ機能します。, それは手によって実行されます — 読む 20, 彼らはクローンするであろう5を尋ねます, そして、それらの5つのシェアを見つける.

数少ない10人ほどの顧客で、正直な答えは統計的なパターンがまだ存在しないことです。そう言って、所有者の判断からプロファイルをビルドする代わりに。分析としてハンチをドレスアップしないでください。

---

## プロフィールに含まれていないもの

**所有者が行動できないもの。** 「強い内文化を持つ企業」は、ターゲティング基準ではありません。

**上下に同じに見える寸法。** プロフィールを徹底的に見て、検索が悪化させるようにする。

**5つの基準以上。** 結果が幾何学的に設定されるのを縮小するフィルタは、それぞれ追加します。通常5つで、見た目も見やすくなります。8つは誰も見つかりません。

---

<details>
<summary>原文を開く</summary>

````text
# Deriving the Ideal Customer Profile

The profile comes from customers who already pay, not from the owner's description. Owners describe aspiration; the data describes reality, and the two are usually different in an important way.

---

## The method

**1. Pull every customer with revenue attached.**

From QuickBooks: customer name, total revenue, first invoice date, average days to pay. From HubSpot: industry, size, source, deal cycle length. From an uploaded CSV: whatever columns exist.

**2. Rank by value, not by revenue alone.**

A customer worth having is one that pays well, pays on time, and stays. Rank on all three:

```
value = total revenue x tenure in years, discounted for slow payment
```

A USD 40,000 customer who takes 70 days to pay and left after a year is not better than a USD 22,000 customer in year four who pays in 12 days.

**3. Split top and bottom quartile.**

Take the top 25% and the bottom 25%. The middle tells you nothing.

**4. Find what separates them.**

Compare across every dimension available:

- Industry or trade
- Company size — employees, locations, revenue band
- Geography — distance from the owner, urban or rural
- How they arrived — referral, search, ads, walk-in
- What they bought first
- Season or month they arrived

The useful finding is a dimension where the two quartiles genuinely differ. If both quartiles are evenly spread across industries, industry is not part of the profile — say so rather than including it for completeness.

**5. State the profile in the owner's language.**

```
Best customers look like:
  <industry or trade>, <size band>, <geography>
  usually found via <channel>
  first purchase is typically <product or service>

Worst customers look like:
  <the counter-pattern, when it's clear>
```

The counter-pattern matters as much as the pattern. "Anyone under 10 employees churns inside a year" saves more money than any targeting criterion.

---

## Worked example

An HVAC contractor's customer export, 340 rows.

**Top quartile shared:** commercial property managers, 3 or more buildings, within 25 miles, arrived by referral, first job was a maintenance contract rather than a repair.

**Bottom quartile shared:** single-property residential, arrived from a search ad, first job was an emergency repair.

**Profile written back:**

```
Best customers look like:
  Commercial property managers with 3+ buildings, inside 25 miles.
  Usually arrive by referral.
  First job is a maintenance contract, not an emergency call.

Worst customers look like:
  Single-property residential from search ads calling for an emergency fix.
  They pay once and never come back.
```

The owner's correction: "Right, but property managers with more than about 15 buildings go to the big regional firms. Cap it."

That correction is worth more than the entire enrichment step, and it only surfaces when you show the profile back.

---

## When there's very little data

Some owners have twenty customers and no CRM. The method still works, it just runs by hand — read the twenty, ask which five they would clone, and find what those five share.

With fewer than about ten customers, the honest answer is that there is no statistical pattern yet. Say so, and build the profile from the owner's judgment instead. Do not dress up a hunch as analysis.

---

## What not to include in the profile

**Anything the owner can't act on.** "Companies with strong internal culture" is not a targeting criterion.

**Dimensions where top and bottom look the same.** Including them makes the profile look thorough and makes the search worse.

**More than five criteria.** Every additional filter shrinks the result set geometrically. Five is usually enough to find look-alikes; eight finds nobody.
````

</details>
