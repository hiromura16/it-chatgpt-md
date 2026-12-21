# 作業例:年末1099準備

[総合目次](../../../../../README.md) ｜ [小規模事業の実務](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/tax-season-organizer/reference/examples/year-end-1099.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/tax-season-organizer/reference/examples/year-end-1099.md`

# 作業例:年末1099準備

**シナリオ:** マーカスは、デジタルマーケティング機関を所有しています。 彼は尋ねます: 「私は送信する必要があります
1099年代の自分達が誰に必要としているのかを一緒に引き寄せることはできますか?

---

## ステップ1:すべてのソースから契約者支払いを引き出します

**QuickBooks** (ヤン1〜12月31日2024):

| ベンダー | 支払総額 | 1099 資格がありますか? | ファイルの EIN/SSN は? |
|--------|-----------|----------------|-----------------|
| ジェナ・トーレス(コピーライター) | 米ドル 8,400 | はい | はい |
| Apex Webソリューション | 米ドル 15,200 | はい | はい |
| ボブ・グエン | 米ドル 550 | いいえ | いいえ |
| FedEx | USD 320からの料金 | いいえ | いいえ |
| スパークデジタル株式会社 | 米ドル 6,000 | はい | はい |

**PayPal** (商品・サービス代金の支払い、2024)

| スタッフ | 送信された合計 | 補足 |
|-----------|-----------|-------|
| jenna.torres@email.com からのメール | 米ドル 1,200 | QuickBooksベンダーと同じくらい |
| デザイナー: designbymike@gmail.com | 米ドル 2,100 | QuickBooks ではない場合 |
| ボブ・グエン | 米ドル 480 | |

**ストライプ** (接続されていない — スキップ)

---

## ステップ2: 集計と重複排除

クイックブックとペイパルのクロスレフェレンス:

| ペイ | QuickBooks | PayPal | 総合TOP | 補足 |
|-------|-----------|--------|-------|-------|
| ジェナ・トーレス | 米ドル 8,400 | 米ドル 1,200 | **米ドル 9,600** | 同じ人 - メールマッチ |
| Apex Webソリューション | 米ドル 15,200 | — | **米ドル 15,200** | |
| スパークデジタル株式会社 | 米ドル 6,000 | — | **米ドル 6,000** | |
| ノースウィンドデザイン(所有者不明) | — | 米ドル 2,100 | **米ドル 2,100** | QuickBooks ではなく、未知のペイリー名 |
| ボブ・グエン | 米ドル 550 | 米ドル 480 | **米ドル 1,030** | 結合 > USD 600; フラグが付けられる |
| FedEx | USD 320からの料金 | — | USD 320からの料金 | しきい値の下; 商品/出荷 - 免除 |

---

## ステップ3:USD 600のしきい値とW-9チェックを適用

- ジェナ・トーレス:USD 9,600 ✅ → **1099-NEC 必須** · W-9 ファイル (QBで記録されたEIN)
- Apex Web Solutions:USD 15,200 ✅ → **1099-NEC 候補** · W-9 ファイル ・ ノート: corp (confirm) になる場合があります。
- シュパークデジタル株式会社:USD 6,000 ✅ → **1099-NEC 候補**・W-9 ファイル・「Inc」 — おそらく、同梱(確認)
- ノースウィンドデザイン:USD 2,100 ✅ → **1099-NEC 必須** · W-9 ファイルではなく — 収集する必要があります
- ボブ・グエン:USD 1,030 ✅ → **1099-NEC 必須** · W-9 ファイルではなく — 収集する必要があります
- FedEx:USD 320 → しきい値の下; 商品/出荷 — 必須ではありません

---

## ステップ4:マーカスに配信された出力

``````text
## 1099 件の投稿リスト — 2024
準備 1月 10, 2025 · 会計士によるレビューのために · 税務アドバイス

### 要点
- 請負業者の支払: 5 人の候補者は識別しました
- 要求して下さい 1099-NEC (サービスのための≥USD 600): 5
- W-9:2 - 1月31日までのアクション
- 法人の免除検討が必要:2(Apex、Spark)
- PayPal オーバーラップ: 2 請負業者 (Jenna Torres, Northwind Design) — 以下を参照してください。

### 1099-NEC 候補

| ペイ | 支払総額 | ソース(s) | W-9 ステータス | 補足 |
|-------|-----------|-----------|------------|-------|
| ジェナ・トーレス | 米ドル 9,600 | QB + PayPal(ペイパル) | ✅ ファイル上でのEIN | PayPalも有料のUSD 1,200 — 1099-Kの取り扱いを確認します |
| Apex Webソリューション | 米ドル 15,200 | QuickBooks | ✅ ファイル上でのEIN | 「ソリューション」 — 法人になる場合があります。会計士の免除を確認してください |
| スパークデジタル株式会社 | 米ドル 6,000 | QuickBooks | ✅ ファイル上でのEIN | 「Inc.」 — おそらく、法人化されていない;会計士に確認 |
| ノースウィンドデザイン | 米ドル 2,100 | PayPalのみ | ✨ ミスW-9 | 氏名が不明 — 出願前に取得 |
| ボブ・グエン | 米ドル 1,030 | QB + PayPal(ペイパル) | ✨ ミスW-9 | 合併QB(USD 550)+ PayPal(USD 480)=USD 1,030 |

### W-9 アクションリストの欠損
これらの請負業者は、W-9 を提出する前に必ず提供しなければなりません。

1. **ノースウィンドデザイン** — PayPal経由で2,100米ドルを支払った。完全な法的名とW-9を取得。
   IRS W-9 フォーム: https://www.irs.gov/pub/irs-pdf/fw9.pdf
2. **ボブ・グエン** — 支払ったUSD 1,030(QB + PayPal)。 W-9は、ソースのファイルには含まれていません。

### 決済処理プロセッサーノート(PayPal)
ジャンナ・トーレスとノースウィンド・デザインは、ペイパルを通じて支払いを受けました。 PayPalは、独自の問題に対処します
商品の≥USD 600を受け取る業者に1099-Kおよびサービス支払い。あなたの会計士
これらの2つに対して1099-NECを発行する必要があるかどうか、または
PayPalの1099-Kは、報告義務をカバーしています。

### 会計士の次のステップ
- [ ] ノースウィンドデザインからW-9を収集(最初に必要なフル法的名)
- [ ] ボブ・グエンからW-9を収集
- [ ] Apex Web Solutions の法人免除を確認する
- [ ] 特定商取引に関する法律に基づく表記
- [ ] ジェナ・トーレスとノースウィンド・デザイン(PayPal)の1099-K重複処理を確認します。
- [ ] ファイル 1099-NEC による 1月 31, 2025
- [ ] ファイル 1096 の IRS と 2025 年 1 月 31 日 によって送信
``````

---

<details>
<summary>原文を開く</summary>

````text
# Worked Example: Year-End 1099 Prep

**Scenario:** Marcus owns a digital marketing agency. He asks: "I need to send out
my 1099s — can you pull together a list of who needs one?"

---

## Step 1: Pull contractor payments from all sources

**QuickBooks** (Jan 1 – Dec 31, 2024):

| Vendor | Total paid | 1099 eligible? | EIN/SSN on file? |
|--------|-----------|----------------|-----------------|
| Jenna Torres (copywriter) | USD 8,400 | Yes | Yes |
| Apex Web Solutions | USD 15,200 | Yes | Yes |
| Bob Nguyen | USD 550 | No | No |
| FedEx | USD 320 | No | No |
| Spark Digital Inc. | USD 6,000 | Yes | Yes |

**PayPal** (goods & services payments sent, 2024):

| Recipient | Total sent | Notes |
|-----------|-----------|-------|
| jenna.torres@email.com | USD 1,200 | Likely same as QuickBooks vendor |
| designbymike@gmail.com | USD 2,100 | Not in QuickBooks |
| Bob Nguyen | USD 480 | |

**Stripe** (not connected — skipped)

---

## Step 2: Aggregate and deduplicate

Cross-referencing QuickBooks and PayPal:

| Payee | QuickBooks | PayPal | Total | Notes |
|-------|-----------|--------|-------|-------|
| Jenna Torres | USD 8,400 | USD 1,200 | **USD 9,600** | Same person — email match |
| Apex Web Solutions | USD 15,200 | — | **USD 15,200** | |
| Spark Digital Inc. | USD 6,000 | — | **USD 6,000** | |
| Northwind Design (owner unknown) | — | USD 2,100 | **USD 2,100** | Not in QuickBooks; payee name unknown |
| Bob Nguyen | USD 550 | USD 480 | **USD 1,030** | Combined > USD 600; flagged |
| FedEx | USD 320 | — | USD 320 | Below threshold; goods/shipping — exempt |

---

## Step 3: Apply USD 600 threshold and W-9 check

- Jenna Torres: USD 9,600 ✅ → **1099-NEC required** · W-9 on file (EIN recorded in QB)
- Apex Web Solutions: USD 15,200 ✅ → **1099-NEC candidate** · W-9 on file · Note: may be a corp (confirm)
- Spark Digital Inc.: USD 6,000 ✅ → **1099-NEC candidate** · W-9 on file · "Inc." — likely corp exempt (confirm)
- Northwind Design: USD 2,100 ✅ → **1099-NEC required** · W-9 not on file — must collect
- Bob Nguyen: USD 1,030 ✅ → **1099-NEC required** · W-9 not on file — must collect
- FedEx: USD 320 → below threshold; goods/shipping — not required

---

## Step 4: Output delivered to Marcus

```
## 1099 prep list — 2024
Prepared January 10, 2025 · For review by your accountant · Not tax advice

### Summary
- Contractors paying: 5 candidates identified
- Require 1099-NEC (≥USD 600 for services): 5
- Missing W-9: 2 — action required before January 31
- Corporation exemption review needed: 2 (Apex, Spark)
- PayPal overlap: 2 contractors (Jenna Torres, Northwind Design) — see note below

### 1099-NEC candidates

| Payee | Total paid | Source(s) | W-9 status | Notes |
|-------|-----------|-----------|------------|-------|
| Jenna Torres | USD 9,600 | QB + PayPal | ✅ EIN on file | PayPal also paid USD 1,200 — confirm 1099-K handling |
| Apex Web Solutions | USD 15,200 | QuickBooks | ✅ EIN on file | "Solutions" — may be corp; confirm exemption with accountant |
| Spark Digital Inc. | USD 6,000 | QuickBooks | ✅ EIN on file | "Inc." — likely corp-exempt; confirm with accountant |
| Northwind Design | USD 2,100 | PayPal only | ⚠️ Missing W-9 | Full name unknown — obtain before filing |
| Bob Nguyen | USD 1,030 | QB + PayPal | ⚠️ Missing W-9 | Combined QB (USD 550) + PayPal (USD 480) = USD 1,030 |

### Missing W-9 action list
These contractors must provide a W-9 before you can file:

1. **Northwind Design** — paid USD 2,100 via PayPal. Obtain full legal name and W-9.
   IRS W-9 form: https://www.irs.gov/pub/irs-pdf/fw9.pdf
2. **Bob Nguyen** — paid USD 1,030 (QB + PayPal). W-9 not on file for either source.

### Payment processor note (PayPal)
Jenna Torres and Northwind Design received payments via PayPal. PayPal issues its own
1099-K to contractors receiving ≥USD 600 in goods & services payments. Your accountant
should confirm whether you still need to issue a 1099-NEC for these two, or whether
PayPal's 1099-K covers the reporting obligation.

### Next steps for your accountant
- [ ] Collect W-9 from Northwind Design (full legal name needed first)
- [ ] Collect W-9 from Bob Nguyen
- [ ] Confirm corporation exemption for Apex Web Solutions
- [ ] Confirm corporation exemption for Spark Digital Inc.
- [ ] Confirm 1099-K overlap handling for Jenna Torres and Northwind Design (PayPal)
- [ ] File 1099-NECs by January 31, 2025
- [ ] File 1096 transmittal with IRS by January 31, 2025
```
````

</details>
