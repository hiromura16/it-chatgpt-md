# 個人データ — ソースシステムが残らないもの

[総合目次](../../README.md) ｜ [小規模事業の実務](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/shared/personal-data.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/shared/personal-data.md`

# 個人データ — ソースシステムが残らないもの

**プラグインを横断共有** 接続された給与、人事、税務、レジャー、支払い、
どんな成果物よりも、システムが人についてもっと返ってくる。
ルールは、すべてのスキルで同じです。作業を行うフィールドを使用しないでください
それを再現する。

---

## いかなる出力でも、再現してはならない

チャットではなく、HTMLアーティファクトではなく、NotionやCanvaページではなく、
スプレッドシート、CRMノートではなく、メールのドラフトではなく、ログラインにはありません。

- 社会保障番号、個人税ID、国番号。 A
  業務用EINは1099年に1つの設計されていた例外です。
- 生年月日
- 従業員や請負業者の住所。勤務地が細くなっています。
- 完全なカード番号、CVS、および有効期限。最後の4桁は識別します
  カード; これ以上必要はない。
- 銀行口座とルーティング番号、ビジネスや誰にとっても
  支払い。最後の4桁または銀行名は制限です。
- 政府のIDとパスポートの画像や数字、I-9から何か。

ツールの結果がこれらの1つを運ぶとき(GustoとQuickBooks Payroll)
従業員のペイロードはDOB、SSNの旗および家住所を運びます;ベンダーかカード レコードは十分に運びます
数値)、それを必要とするステップのために読み込まれて落とす。コピーされていない
作業ノートに、確認するために戻ってきていない、レンダリングされたまま
ページの先頭へ

---

## 出力にケプトして、必要な

- **お一人様のお支払い**(レート、時間、総数、ネット、控除)のみ表示
  給与計算と税金の出力 — `payroll-prep` , `plan-payroll` ,
  `tax-season-organizer` , ジャーナルラインで `month-end-prep` — 決して
  簡略で、パルス、採用出力、または顧客向きのドラフト。
- **医学、障害者手帳、退場、保護クラス詳細** で見られた
  履歴書、タイムオフリクエスト、またはチケットはいかなるスコアにも運ばれません。
  注意、出力。 `hiring-screener` の公正なスクリーニング規則が適用されます。
- **顧客連絡先の詳細** スキルのステップが送信される場所だけに行く:
  レコードのCRM, またはその顧客に対処されたドラフト. 決してに
  より広い聴衆のために意味される共有チャネルのポストかアーティファクト。

---

## オーナーがとにかくそれを尋ねるとき

このプラグインでフィールドが再現されていないと、ソースにそれらを指す
独自のアクセス制御のもとに座るシステム。1行、講義なし。

---

## スキルは、まず第一に支配します

`payroll-prep`, `plan-payroll`, `hiring-screener`, `tax-season-organizer`,
`ap-processor` , `ticket-deflector` , `month-end-prep` . それぞれ
他のスキルは、コネクタがフィールドの1つを返す瞬間に適用されます
上記。

---

<details>
<summary>原文を開く</summary>

````text
# Personal data — what never leaves the source system

**Shared across the plugin.** Connected payroll, HR, tax, ledger, payments,
and support systems return more about a person than any deliverable needs.
The rule is the same in every skill: use a field to do the work, never
reproduce it.

---

## Never reproduced, in any output

Not in chat, not in an HTML artifact, not in a Notion or Canva page, not in a
spreadsheet, not in a CRM note, not in a draft email, not in a log line:

- Social Security numbers, individual tax IDs, and national ID numbers. A
  business EIN on a 1099 is the one designed exception.
- Dates of birth.
- Home addresses of employees and contractors. A work location is fine.
- Full card numbers, CVVs, and expiry dates. The last four digits identify a
  card; nothing more is ever needed.
- Full bank account and routing numbers, for the business or for anyone it
  pays. The last four digits or the bank name is the limit.
- Government ID and passport images or numbers, and anything from an I-9.

When a tool result carries one of these (Gusto and QuickBooks Payroll
employee payloads carry DOB, SSN flags, and home addresses; a vendor or card record carries the full
number), it is read for the step that needs it and dropped. It is not copied
into working notes, not echoed back to confirm, and not left in a rendered
page.

---

## Kept to the output that needs it

- **Per-person pay** (rate, hours, gross, net, deductions) appears only in
  payroll and tax outputs — `payroll-prep`, `plan-payroll`,
  `tax-season-organizer`, and the journal lines in `month-end-prep` — never
  in a brief, a pulse, a hiring output, or a customer-facing draft.
- **Medical, disability, leave-reason, and protected-class details** seen in
  a resume, a time-off request, or a ticket are not carried into any score,
  note, or output. `hiring-screener`'s fair-screening rules apply.
- **Customer contact details** go only where the skill's step sends them:
  the CRM of record, or the draft addressed to that customer. Never into a
  shared channel post or an artifact meant for a wider audience.

---

## When the owner asks for it anyway

Say the field is not reproduced by this plugin and point them to the source
system, where it sits under its own access controls. One line, no lecture.

---

## Skills this governs first

`payroll-prep`, `plan-payroll`, `hiring-screener`, `tax-season-organizer`,
`ap-processor`, `ticket-deflector`, and `month-end-prep`. Every
other skill applies it the moment a connector returns one of the fields
above.
````

</details>
