# 出力フォーマット

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/tax-season-organizer/reference/output-formats.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/tax-season-organizer/reference/output-formats.md`

# 出力フォーマット

二つのパスの各パスのドキュメント構造。両方とも、ノタックス・デバイス・ラインで開く
ヘッダー自体では、チャットだけでなく。

---

## パス1 — 四半期毎の推定税サマリー

注文でセクション:

1. **ヘッダー** — H2 の読み込み "見積り税サマリー", 四半期, と **税 年** .
   サブライン:準備された日付、年は料金表から来た、「あなたのレビューのために
   会計士。

2. **YTD スナップショット** — YTD 純利益をその日付範囲で表示する Bold 行、推定
   YTD、想定される事業種別(総称:YTD)の年々の純利益を年間に取得し、同定した事業種別(総称:Sole proprietor)
   S-corp等。想定通りの業務タイプをフラッグし、確認しない。

3. **自己雇用税** —SE税計算 **年間単位** 純利益:時
   92.35%、15.3%、および控除可能なSEの半分。

4. **連邦所得税の見積もり** — 修正された純利益、想定ブラケット(デフォルト22%)
   会計士と確認するメモで)、連邦の見積もり。

5. **年間総計の責任** — SE 税と連邦所得税。

6. **四半期の支払い** — すでに行われた総責任マイナスの支払い、分割された
   四半期は、まだ先を行く, ドルの額のデュースと期限. 任意の逃された四半期
   キャッチアップラインを受け取り、次の支払いから分離します。

7. **安全な港のノート** 所有者は、全額の支払いが100%満たすことを確認するために送金
   年額の税額が110%を超えた場合、または110%を上限に値下げした場合。

8. **前提条件** — あらゆる前提条件を弾丸:ブラケット率、事業構造、状態
   税金は除かれ、控除されたSEの半分を含んでいて、控除は適用されません(家屋、
   QBI、非推奨)。

---

## パス2 — 1099のプレップパッケージ

注文でセクション:

1. **ヘッダー** — H2 読書 "1099 準備日" と 納税年. サブライン: 準備日,
   「会計士による審査のため」と「税務相談」

2. **要点** — 弾丸カウント: 支払った総請負業者、1099-NEC を必要とする番号(または
   上記サービスの場合、サービスが600円を超える場合、1月31日(火)までにW-9を欠落させる番号
   通知され、レビューのためにフラグが付けられた数の近接値。

3. **1099-NEC候補テーブル** — 列: ペイ名、支払済、データソース、W-9
   ステータス(ファイル、欠落、不明)、およびメモ。 PayPalまたはStripeで支払われたペイパーをフラグする
   プラットフォームは1099-Kを発行する可能性があることに留意して.

4. **W-9 アクションリストの欠損** — W-9 を 提供する必要のある契約者数の一覧
   提出する前に、支払額とフォームを要求するリマインダーで。

5. **近距離テーブル** — ペイリーは、会計審査のためにフラグを立てて、USD 400からUSD 599に支払われました。
   追加の支払いが見逃せないことを確認し、注意して。

6. **支払プロセッサのノート** PayPalとStripeが1099-Kを発行することを説明
   フォーム、会計士は1099-NECが要求されるかどうか確認する必要があります
   請負業者は、これらのプラットフォームを通じてのみ支払われます。

7. **次のステップチェックリスト** — 会計士の行動項目: 欠落したW-9を収集します。
   不明なことを確認し、身近な受取人のレビュー、法人の免除の確認、確認
   1099-K 重複処理、1月31日(金)までにファイルを取り扱う。

---

<details>
<summary>原文を開く</summary>

````text
# Output Formats

The document structure for each of the two paths. Both open with the not-tax-advice line
in the header itself, not just in chat.

---

## Path 1 — Quarterly estimated tax summary

Sections in this order:

1. **Header** — H2 reading "Estimated tax summary", the quarter, and the **tax year**.
   Subline: prepared date, the year the rate tables came from, and "For review by your
   accountant."

2. **YTD snapshot** — Bold lines showing YTD net profit with its date range, estimated
   annual net profit annualized from YTD, and the assumed business type (sole proprietor,
   S-corp, and so on). Flag the business type as assumed, not confirmed.

3. **Self-employment tax** — The SE tax calculation on **annualized** net profit: times
   92.35%, times 15.3%, and the deductible SE half.

4. **Federal income tax estimate** — Adjusted net income, the assumed bracket (default 22%,
   with a note to confirm with the accountant), and the federal estimate.

5. **Total estimated annual liability** — SE tax plus federal income tax.

6. **Quarterly payment** — Total liability minus payments already made, divided by the
   quarters still ahead, with the dollar amount due and the due date. Any missed quarter
   gets its own catch-up line, separate from the next payment.

7. **Safe harbor note** — Remind the owner to ensure total payments meet 100% of
   prior-year tax, or 110% if AGI exceeded USD 150k.

8. **Assumptions** — Bullet every assumption: bracket rate, business structure, state
   taxes excluded, deductible SE half included, and deductions not applied (home office,
   QBI, depreciation).

---

## Path 2 — 1099 prep package

Sections in this order:

1. **Header** — H2 reading "1099 prep list" and the tax year. Subline: prepared date,
   "For review by your accountant," and "Not tax advice."

2. **Summary** — Bullet counts: total contractors paid, number requiring a 1099-NEC (at or
   above USD 600 for services), number missing a W-9 with the January 31 filing deadline
   noted, and number near-threshold flagged for review.

3. **1099-NEC candidates table** — Columns: payee name, total paid, data sources, W-9
   status (on file, missing, unknown), and notes. Flag any payee paid via PayPal or Stripe
   with a note that the platform may issue its own 1099-K.

4. **Missing W-9 action list** — Numbered list of contractors who need to provide a W-9
   before filing, with amounts paid and a reminder to request the form.

5. **Near-threshold table** — Payees paid USD 400 to USD 599, flagged for accountant review,
   with a note to verify no additional payments were missed.

6. **Payment processor note** — Explain that PayPal and Stripe issue their own 1099-K
   forms, and the accountant should confirm whether a 1099-NEC is also needed for
   contractors paid exclusively through those platforms.

7. **Next steps checklist** — Action items for the accountant: collect missing W-9s,
   confirm unknowns, review near-threshold payees, verify corporation exemptions, confirm
   1099-K overlap handling, and file by January 31.
````

</details>
