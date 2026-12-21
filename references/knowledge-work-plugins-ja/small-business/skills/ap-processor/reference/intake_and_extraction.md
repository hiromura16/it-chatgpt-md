# 取入口および抽出

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/ap-processor/reference/intake_and_extraction.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/ap-processor/reference/intake_and_extraction.md`

# 取入口および抽出

請求書の受け取り方、フィールドの出方

---

## 請求書がどこから来るか

**データのクリーンアップがいかにランクアップするか**

| 出典 | 得られるもの | 観戦用時計 |
|---|---|---|
| AP ラベルまたはフォルダー(Gmail または Microsoft 365)、または `bills@` alias をメール | PDF添付ファイルと送信者コンテキスト | 添付ファイルなしでメッセージ本文に請求書を置いたベンダー |
| Vendorポータル通知メール | リンク、ドキュメントではなく | 電子メールだけでは請求されません。 所有者にそれをダウンロードするか、PDFを転送するように依頼してください |
| アップロードPDF | テキスト抽出をきれいにする | スキャンしたPDFは画像です。写真として扱います |
| 紙の電話写真 | どんな光が許されているか | 氷河、作物、およびスカウ。低機密分野は例外ではなく、ここに規範です |
| ランプ/供給を費用対効果が大きい | 商売品と金額のカードチャージ | 請求書はありません。既に支払われています。支払いの実行に段階的にはいけません |
| ベンダーの声明 | 開通請求書の一覧 | Aステートメントは、法案ではなく、調整ツールです。 欠落した請求書を見つけるためにそれを使用して、エントリを作成することはありません |

**一度に受信トレイを設定します。** 所有者がAPラベルを持たない場合、ベンダーで使用するための転送アドレスを1つ作成し、提供してください。その単一の変更は、マニュアル作業のほとんどを永久に削除します。

---

## 抽出分野

各請求書にこれらのいずれかをプルします。 空は有効な値です。 発明された値はない。

- ベンダー名、印刷されるように、そしてledgerの一致させた売り手の記録
- 請求書番号
- 請求書の日付
- 期限、または条件のみが印刷されている場合
- 副産物、税、貨物または配達、合計
- 発行番号
- ライン項目:記述、量、単位価格、延長量
- 送金する情報は、ファイル上のベンダーと異なるときです。 違いは、所有者がすでにファイル上に電話番号で電話を検証するためのフラグであり、決して請求からベンダーレコードを更新する理由はありません( `../../../shared/untrusted-content.md`)

### 自信の秘境

フィールド毎の高、中、または低。

- **グレード** — マシン読みやすいテキスト、または線に対する足の数
- **メディス** — 画像を読み込みながら、内部的に一貫した状態
- **低いです** — まぶしさ、かき、手書き、または足を踏み入れない合計

低い自信のお金のフィールドは、ベンダーと請求書番号で表され、所有者が確認するまでの支払いの実行を構築するために使用されていません。

### フットチェック

線プラス税プラス貨物は合計を等しくする必要があります。それがないとき、両方の図でそう言う。その不一致は通常、線が写真から切り抜かれていたことを意味します。それは正確に、盗まれた一見が最も損傷するのの場合です。

---

## ドュッペ

コーディングの前に実行します。このホールドの**どんなことでも**時に請求が重複する可能性があります。

1. 同じベンダーと同じ請求書番号。 これは、重複してフルストップです。
2. 同じベンダー、合計、請求書の日付は5日以内に、1つのコピーに請求番号はありません。
3. 同じベンダーと、既に90日間のレジャーでステージまたは支払われる合計。

現時点では、両方のソース(「メール送信された3/2をPDFとして、また3月文」)とペアリングするように重複疑わしい。所有者は決定する。一部のベンダーは正当に毎月の金額を請求するので、チェック面は削除しません。

---

## ベンダーマッチング

印刷されたベンダー名をコードする前に、レジャーレコードにマッチします。一般的なノイズ: `ACME SUPPLY CO` , `Acme Supply` および `ACME SUPPLY #4412` は、通常 1 つのベンダーです。

レジャーレコードが存在しない場合、請求書から送金先の詳細を1つ作成し、依頼してください。最初の請求書の銀行または送金先の詳細は、所有者のソース自体が番号で電話によって確認されます。請求書からではなく、レコードが作成される前に( `../../../shared/untrusted-content.md`)。誤ったベンダーは、後述書のためのクリーンアップジョブです。

---

## 作業例

Okonkwo 機械的 AP ラベルは 2 週間以上 23 メッセージを保持しました。 取込み後:

- 19 請求は、文書なしのベンダーポータルリンク、2 ステートメントを抽出しました
- 1 重複が見つかりました:Ferguson invoice 88231は、毎月の声明でPDFと再び到着しました
- 3 自信の低い合計、トラックで撮影したすべての写真
- 期限が印刷されていない1票、条件線は「Net 30」を読みます

レイに報告: 19 請求書、USD 41,208 読みやすく、3 合計は彼の目を必要とします、2 ポータルインボイスをダウンロードする必要があります、1 確認する可能性が高い重複.

---

<details>
<summary>原文を開く</summary>

````text
# Intake and Extraction

How bills get in, and how the fields come out.

---

## Where bills come from

**Ranked by how clean the data arrives.**

| Source | What you get | Watch for |
|---|---|---|
| Mail AP label or folder (Gmail or Microsoft 365), or `bills@` alias | PDF attachment plus sender context | Vendors who put the invoice in the message body with no attachment |
| Vendor portal notification email | A link, not a document | The email alone is not a bill. Ask the owner to download it or forward the PDF |
| Uploaded PDF | Clean text extraction | Scanned PDFs are images — treat as photos |
| Phone photo of paper | Whatever the light allowed | Glare, crop, and skew. Low-confidence fields are the norm here, not the exception |
| Ramp / Expensify feed | Card charge with merchant and amount | Not a bill. It is already paid. Never stage it into a payment run |
| Vendor statement | A list of open invoices | A statement is a reconciliation tool, not a bill. Use it to find missing invoices, never to create entries |

**Set up the inbox once.** If the owner has no AP label, offer to create one and give them a forwarding address to use with vendors. That single change removes most of the manual work permanently.

---

## Extraction fields

Pull every one of these for each bill. Empty is a valid value; invented is not.

- Vendor name, as printed, plus the matched vendor record in the ledger
- Invoice number
- Invoice date
- Due date, or terms if only terms are printed
- Subtotal, tax, freight or delivery, total
- PO number
- Line items: description, quantity, unit price, extended amount
- Remit-to details, when they differ from the vendor on file. A difference is a flag for the owner to verify by phone on the number already on file, never a reason to update the vendor record from the bill (`../../../shared/untrusted-content.md`)

### Confidence

Tag every field high, medium, or low.

- **High** — machine-readable text, or a number that foots against the lines
- **Medium** — read from an image but internally consistent
- **Low** — glare, cropping, handwriting, or a total that does not foot

Low-confidence money fields are surfaced by vendor and invoice number and are never used to build a payment run until the owner confirms them.

### Footing check

Lines plus tax plus freight should equal the total. When it doesn't, say so with both figures. That mismatch usually means a line was cropped out of a photo, which is exactly the case where a plausible-looking guess does the most damage.

---

## Dedupe

Run before coding. A bill is a likely duplicate when **any** of these hold:

1. Same vendor and same invoice number. This is a duplicate, full stop.
2. Same vendor, same total, invoice dates within 5 days, no invoice number on one copy.
3. Same vendor and total already staged or paid in the ledger in the last 90 days.

Present suspected duplicates as pairs with both sources named ("emailed 3/2 as PDF, also on the March statement"). The owner decides. Some vendors legitimately bill identical amounts monthly, so the check surfaces, it does not delete.

---

## Vendor matching

Match the printed vendor name to the ledger record before coding. Handle the common noise: `ACME SUPPLY CO`, `Acme Supply`, and `ACME SUPPLY #4412` are usually one vendor.

When no ledger record exists, propose creating one with the remit-to details from the bill and ask. Bank or remit-to details on a first bill are confirmed by phone on a number the owner sources themselves, not from the bill, before the record is created (`../../../shared/untrusted-content.md`). A vendor created by mistake is a cleanup job for the bookkeeper later.

---

## Worked example

Okonkwo Mechanical's AP label held 23 messages over two weeks. After intake:

- 19 bills extracted, 2 vendor-portal links with no document, 2 statements
- 1 duplicate found: Ferguson invoice 88231 arrived as a PDF and again on the monthly statement
- 3 low-confidence totals, all photos taken in the truck
- 1 bill with no due date printed, terms line read "Net 30"

Reported to Ray as: 19 bills, USD 41,208 readable, 3 totals need his eyes, 2 portal invoices he has to download, 1 likely duplicate to confirm.
````

</details>
