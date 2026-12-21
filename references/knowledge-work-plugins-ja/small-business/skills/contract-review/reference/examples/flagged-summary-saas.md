# 例:SaaSベンダー契約の旗付けサマリー

[総合目次](../../../../../README.md) ｜ [小規模事業の実務](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/contract-review/reference/examples/flagged-summary-saas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/contract-review/reference/examples/flagged-summary-saas.md`

# 例:SaaSベンダー契約の旗付けサマリー

コントラクト・レビューの出力例。契約:中規模のソフトウェアベンダーからSaaSサブスクリプション契約。

---

## 入力

> 「サイン前のSaaS契約を見直し、12人相談窓口です。」

契約: 18 ページ SaaS サブスクリプション契約、ベンダーテンプレート、法律を準拠法: カリフォルニア.

---

## 出力

### 受託契約要約

12か月のSaaSサブスクリプション、年間自動更新。 Vendorはプロジェクト管理ソフトウェアを提供します。 月額$ 2,400 /年課金されます。 Vendorはデータをホストします。 あなたはあなたのデータを所有していますが、ベンダーは「製品改善」のためにそれを使用する広範なライセンスを付与します。 あなたは30日間の通知で終了することができますが、契約期間の最後に手数料を借ります。

---

### ∟ レッドフラグ(署名前のプッシュバック)

**1. 未処理責任**

> ※「イベントでは、お客様による不正行為を発症したベンダーの責任は、その3か月間、クレームを事前に受け止めたことはありません」*

**問題:** 手数料の3か月=USD 600。ベンダーのデータ侵害がクライアントデータを露出した場合、実際の損害に関係なく、回復はUSD 600で行われます。コンサルティング会社がクライアント情報を処理する場合、これは不十分です。

**問い合わせ:** 有料12か月の料金(USD 2,400)、またはデータセキュリティインシデントのUSD 50,000の固定床でキャップ。 推奨言語:

> ※「本投資法人の総責任は、請求前12か月以内に支払った(a)手数料が上回らないものとし、データセキュリティ事件によるクレームに対して5万ドルを請求する」*

---

**2. 60日間のオプトアウトウィンドウで自動更新**

> ※「本契約は、第三者が非更新の通知を提示しない限り、成功的な1年条件のために自動的に更新されなければならない(60日以上) 後期終了前の」*

**問題:** 60日ウィンドウを選択した。それを忘れて、別の年にコミットしています。 USD 2,400/年契約で、見やすくなります。

**問い合わせ:** 30日オプトアウトに短縮したり、ベンダーからリマインダーの義務を追加したりします。また、オプトアウト期限を今(2027-04-01 署名が5月1日の場合は、2026)にカレンダーを付けます。

---

### 黄色の旗(できれば交渉して下さい)

**3. 広範なデータ・ライセンス**

> ※「顧客は、ベンダーの商品やサービスを改善するために、顧客データの使用、処理、分析を行うための非独占的、世界的なライセンスを付与します。」*

**免責事項** Vendorは、クライアントプロジェクトデータを含むお客様のデータを使用することができます。そのデータを訓練するために、お客様の製品に秘密保持義務を争う可能性があります。

**問い合わせ:** 集計、匿名化使用のみに制限します。 推奨言語:

> *「...お客様やプロジェクトを識別する顧客データを除く、集計、特定されたデータを限定し、明示的に制限される」*

---

**4. 治療期間の終了なし**

> ※「お客さまが素材に反する際、直ちに本契約を解除できるベンダー」*

**免責事項** Vendorは、修正する機会がない「材料の侵害」のためにすぐにアクセスを断ち切ることができます。 「材料」の定義はありません。 あなたのデータ中プロジェクトへのアクセスを失うことができます。

**問い合わせ:** 15日の治療期間。 提案: *「...午後の書面による通知と15日以内にそのような違反を治す顧客の失敗」*

---

### 注意する重要な条件

- **支払:** 毎月、自動チャージ。クレジットカードの電流やサービスがすぐに停止します。
- **データポータビリティ:** データをいつでも30日間ポストターミネーションでエクスポートできます。キャンセル前にエクスポートを計画してください。
- **準拠法:** カリフォルニア. 紛争は、サンタクララカウンティコートに行く.
- **稼働時間SLA:** 月99.5%。口座クレジットとして発行されたクレジットは現金ではなく、

---

### ▷ 交渉の Playbook

| フラッグシップ | おすすめ | フラミング |
|------|-----|---------|
| 責任のキャップ | セキュリティーインシデントの12か月(USD 2,400)またはUSD 50Kに昇格 | 「クライアントデータを処理する — 実際のリスクを反映するために責任のキャップが必要」 |
| 自動更新ウィンドウ | 30日以内に減少 | 「60日は少人数でタイトなチームです。30日はより代表的」 |
| データライセンス | 匿名化/集計の制限 | 「クライアント契約は、プロジェクトデータを共有する方法を制限する」 |
| 終了の治療法 | 15日間の治療期間を追加 | 「アクセスが切り離される前に問題の修正をする必要がある」 |

---

※これは法的アドバイスではありません。 決定書の締結については、弁護士に相談してください。*

---

## ドックス・レッドライン

これらが示す変更をトラックされた変更のフォーマットでマークした赤色のDOCXは、以下にエクスポートされました: `contract-review-redline-2026-05-01.docx`

---

<details>
<summary>原文を開く</summary>

````text
# Example: SaaS vendor agreement flagged summary

A worked example of contract-review output. Contract: a SaaS subscription agreement from a mid-size software vendor.

---

## Input

> "Review this SaaS agreement before I sign. We're a 12-person consulting firm."

Contract: 18-page SaaS Subscription Agreement, vendor template, governing law: California.

---

## Output

### 📋 Contract summary

12-month SaaS subscription, auto-renewing annually. Vendor provides project management software. You pay USD 2,400/year billed monthly. Vendor hosts data; you own your data but grant vendor a broad license to use it for "product improvement." You can terminate with 30 days notice but owe fees through end of the contract term.

---

### 🔴 Red flags (push back before signing)

**1. Uncapped liability**

> *"IN NO EVENT SHALL VENDOR'S LIABILITY EXCEED THE AMOUNTS ACTUALLY PAID BY CUSTOMER IN THE THREE (3) MONTHS PRECEDING THE CLAIM."*

**Problem:** Three months of fees = USD 600. If a vendor data breach exposes your client data, your recovery is capped at USD 600 — regardless of actual damages. For a consulting firm handling client information, this is inadequate.

**Ask for:** Cap at 12 months of fees paid (USD 2,400), or at a fixed floor of USD 50,000 for data security incidents. Suggested language:

> *"Vendor's total liability shall not exceed the greater of (a) fees paid in the twelve (12) months preceding the claim or (b) USD 50,000 for claims arising from data security incidents."*

---

**2. Auto-renewal with 60-day opt-out window**

> *"This Agreement shall automatically renew for successive one-year terms unless either party provides written notice of non-renewal no less than sixty (60) days prior to the end of the then-current term."*

**Problem:** You have a 60-day window to opt out. Miss it and you're committed to another year. With a USD 2,400/year contract, that's easy to overlook.

**Ask for:** Reduce to 30-day opt-out, or add a reminder obligation from vendor. Alternatively, calendar the opt-out deadline now (2027-04-01 if signing May 1, 2026).

---

### 🟡 Yellow flags (negotiate if possible)

**3. Broad data license**

> *"Customer grants Vendor a non-exclusive, worldwide license to use, process, and analyze Customer Data to improve Vendor's products and services."*

**Concern:** Vendor can use your data — including client project data — to train their product. This may conflict with your client confidentiality obligations.

**Ask for:** Restrict to aggregated, anonymized usage only. Suggested language:

> *"...limited to aggregated, de-identified data and expressly excluding any Customer Data that identifies Customer's clients or projects."*

---

**4. No termination for cause cure period**

> *"Vendor may terminate this Agreement immediately upon Customer's material breach."*

**Concern:** Vendor can cut off access immediately for any "material breach" with no chance to fix it. No definition of "material." You could lose access to your data mid-project.

**Ask for:** 15-day cure period. Suggested: *"...upon written notice and Customer's failure to cure such breach within fifteen (15) days."*

---

### 🟢 Key terms to note

- **Payment:** Monthly, auto-charged. Keep credit card current or service suspends immediately.
- **Data portability:** You can export your data at any time and for 30 days post-termination. Plan export before cancellation.
- **Governing law:** California. Any disputes go to Santa Clara County courts.
- **Uptime SLA:** 99.5% monthly. Credits issued as account credits, not cash.

---

### 💡 Negotiation playbook

| Flag | Ask | Framing |
|------|-----|---------|
| Liability cap | Raise to 12 months (USD 2,400) or USD 50K for security incidents | "We handle client data — we need the liability cap to reflect actual risk" |
| Auto-renewal window | Reduce to 30 days | "60 days is tight for a small team — 30 is more typical" |
| Data license | Restrict to anonymized/aggregated | "Our client agreements restrict how we share their project data" |
| Termination cure | Add 15-day cure period | "We need a chance to fix issues before access is cut off" |

---

*This is not legal advice. For binding decisions, consult an attorney.*

---

## Redline DOCX

A redlined DOCX with these suggested changes marked in tracked-changes format was exported to: `contract-review-redline-2026-05-01.docx`
````

</details>
