# より多くのソース

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/invoice-chase/reference/v2_sources.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/invoice-chase/reference/v2_sources.md`

# より多くのソース

スコープ内のより多くの請求書。同じトーンマッチング、同じ承認ゲート。

---

## AR ソース

Ledgers はピア ( `../../../shared/connector-neutrality.md`) です。接続されているのは AR ソースです。 2 つが接続されている場合、そのインボイスを保持し、名前を付けてください。

| 出典 | 補足 |
|---|---|
| MYOB | 顧客ごとの顕著なバランスは、リスクのフラグと標準的な支払条件をフラグします。 読み取り専用、3つの財務年の歴史 |
| NetSuite | レポートとSITEQLによるARエイジング |
| QuickBooks | 請求書の日付、期限、発行日に関するARエージングレポート |
| サインイン | 請求書の詳細は連絡先( `get_aged_receivables`)による高齢者受取可能 |
| 蔵書・書籍 | `list_invoices` とりあえず `status=overdue` によってソート `due_date` ):各列は運びます `due_days` , `balance` , `customer_name` , `email` , `reminders_sent` , `last_reminder_sent_date` ホストされている `invoice_url` 思い出に置くために。 `list_contacts` とりあえず `filter_by=Invoice.OverDue` 顧客合計を与えます。送信リマインダーの用具無し:マイオーブのために郵便コネクターにまたはコピーとして戻ってくるリマインダーのルート |
| PayPal | 請求書と決済タイミング |
| ストライプ | 過剰な請求書と期限切れのサブスクリプション料金。接続されるたびに引きます |
| エアウォールエクスプレス | `list_billing_invoices` とりあえず `status: FINALIZED` とりあえず `payment_status: UNPAID` . 各行は `amount_due` , `currency` , `due_at` , `days_until_due` , `billing_customer_id` , `hosted_url` をリマインダーに置くためのペイページを運びます。 Airwallexは独自のものを割り当てます `number` ( `INV-XXXX-0002` ) レジャーで何もマッチしない — レジャーの請求書番号で一致 `metadata` お客様が請求書を1つ、他者と作成したとき() `retrieve_billing_customer` にほんご `billing_customer_id` お名前とEメールの)プラス金額プラス期限 `VOIDED` 請求書はまだ報告します `UNPAID`; ステータスフィルタはそれらをドロップします。 `hosted_url`は、 `CHARGE_ON_CHECKOUT` 請求書のみに提示されます。 `OUT_OF_BAND` (銀行振り込み) 請求書は、のみを運ぶことができます。 `pdf_url`. 送信リマインダーツールなし:本体のペイリンクでメールコネクターへのリマインダールートをリマインダーしない |

**接続されたソースから引き出すと、重複して削除します。** 同じ請求書は、レジャーとプロセッサの両方に表示することができます。顧客プラスの金額と日付で一致し、レジャーのバージョンを好む - それは所有者の本が言うものです。

**MYOBは、お客様とお取引の残高をお客様に与え、その人ではなく、お客様のご利益をあげます。** 顧客名と、そのオウジがメールアドレスや電話番号を添付しない状態に戻ります。各名前をGmail、Microsoft 365、またはCRMで連絡先にマッチし、ドラフトする前に、その名前が「リストの3人の顧客はファイルに関する電子メールがない」という理由で、静かに実行をドロップするのではなく、その名前が残っていると言います。

MYOBは送信できないARソースです。 MYOBがソースしたリマインダーのルートをメールコネクターに転送するか、コピーとして返します。

---

## 支払済-イン-ザ-ラスト-14日チェック

接続されたプロセッサーをPayPalでしかチェックしません。

金曜日にストライプを通し、月曜日にQuickBooks主導のリマインダーを手に入れる顧客は、このスキルで最もダメージを与える問題の1つです。 それは恥ずかしいです、それは無注意であり、確実に支払いを顧客に上陸させます。

何かを草案する前に、PayPal、Stripe、Square、Shopifyの決済を確認してください。 それらのどれが最近の支払いを示すならば、 フラグは「合理的に支払われる - 確認」ではなく、書き出し.

ウィンドウ: PayPal以外のすべてのソースの14日間、それは7日(3レート制限リトリー)以上を絞られます。より広いウィンドウは429をトリガーするので。 短いウィンドウでPayPalが実行したときに要約で言う。

マッチングキー:レジャーとプロセッサとストアフロントの両方が1を公開するメール。そうしないと、テーブルで「名前の一致だけ - 確認」マーク。プロセッサの顧客記録と同じ人のためのレジャーの顧客レコードは、名前の形式にルーチン異なる;電子メールは安定したキーです。

Airwallexのチェックは、請求書の独自です `payment_status` : 読み込まれたAirwallexの請求書 `PAID` レジャーが残高を運ぶ間は「正当に支払われる — 検証」です。 1つのリストコール、日付ウィンドウはありません。

---

## 送信する

| ルート案内 | いつか |
|---|---|
| PayPal | PayPalで発祥の請求書。直接、承認書を送付 |
| ストライプ | 承認を得て、ストライプのリマインダー |
| Airwallex | 送信ツール(Airwallex Billing は、請求書をメールに送信する API がない) メモ帳は、ホストページがない場合、請求書の`hosted_url`とメールコネクター(またはコピー)を介して、または`pdf_url`を経由して行きます。 レジャー専用の請求書では、所有者はリンクを求めることができます: `create_payment_link` と `title` , `amount` , `currency` , `reference` と `metadata` は、レジャーの請求書番号に設定します。, いいえ `shopper_email` . バッチ承認の中で最小限に抑え、自社ではございません。 |
| Gmail または Microsoft 365 の | オーナーのメールボックスに実際の草案をキューに入れる |
| ドラフトのみ | メールコネクタなし。 コピーフォーマットで貼り付ける |

オーナーの実際のメールクライアントにキューイングするのは、バックテキストを渡す上で意味のある改善です。すでに作業している草案フォルダに埋め込まれ、スレッド履歴がそのまま保持されます。

---

## 音声

所有者の名前の下に退会します。 読む [共有ボイスプロファイル](../../../shared/voice-profile.md) 草案前に.

二つの別々の事柄は、仕事と両方の問題です。

- `tone-matching.md` 決定する **事務所について** メッセージは、支払い履歴から
- 音声プロファイルは、 **音の響き** を決定します。

オーナーがまだ手作業で書き換えるのではなく、正しくしっかりリマインダーをつけて、その技術は防ぎに存在する。

---

## 変更しない

- 明示的な承認なしに、一度に1つのバッチを送信しない
- ARレポートで誰にもリマインダーはありません。 メモリから決して
- よい支払人は穏やか、繰り返し支払った受取り人がしっかりし、スコアリングは変更されません
- コネクタは、まだ機能しません。AR CSVの、リマインダーを起草

---

<details>
<summary>原文を開く</summary>

````text
# More sources

More invoices in scope. Same tone-matching, same approval gates.

---

## AR sources

Ledgers are peers (`../../../shared/connector-neutrality.md`): whichever is connected is the AR source. If two are connected, ask which holds the invoices and name it.

| Source | Notes |
|---|---|
| MYOB | Per-customer outstanding balances with at-risk flags, plus standard payment terms. Read-only, three financial years of history |
| NetSuite | AR aging via reports and SuiteQL |
| QuickBooks | AR aging report with invoice dates, due dates, and days outstanding |
| Xero | Aged receivables by contact (`get_aged_receivables`) with invoice detail |
| Zoho Books | `list_invoices` with `status=overdue` (sort by `due_date`): each row carries `due_days`, `balance`, `customer_name`, `email`, `reminders_sent`, `last_reminder_sent_date`, and the hosted `invoice_url` to put in the reminder. `list_contacts` with `filter_by=Invoice.OverDue` gives the per-customer total. No send-reminder tool: reminders route to the mail connector or come back as copy, as for MYOB |
| PayPal | Invoices and settlement timing |
| Stripe | Overdue invoices and failed subscription charges. Pull it whenever it's connected |
| Airwallex | `list_billing_invoices` with `status: FINALIZED` and `payment_status: UNPAID`. Each row carries `amount_due`, `currency`, `due_at`, `days_until_due`, `billing_customer_id`, and the `hosted_url` pay page to put in the reminder. Airwallex assigns its own `number` (`INV-XXXX-0002`) that matches nothing in the ledger — match by the ledger invoice number in `metadata` when the invoice was created with one, else by customer (`retrieve_billing_customer` on `billing_customer_id` for the name and email) plus amount plus due date. `VOIDED` invoices still report `UNPAID`; the status filter drops them. `hosted_url` is present only for `CHARGE_ON_CHECKOUT` invoices; an `OUT_OF_BAND` (bank transfer) invoice may carry only `pdf_url`. No send-reminder tool: reminders route to the mail connector with the pay link in the body |

**Pull from every connected source, then deduplicate.** The same invoice can appear in both the ledger and the processor. Match on customer plus amount plus date, and prefer the ledger's version — it is what the owner's books say.

**MYOB gives you the balance and not the person.** It returns customer names and what they owe, with no email address or phone number attached. Match each name to a contact in Gmail, Microsoft 365, or the CRM before drafting, and when no match exists say so by name — "three customers on the list have no email on file" — rather than dropping them out of the run quietly.

MYOB is also the one AR source that cannot send. Every MYOB-sourced reminder routes to the mail connector or comes back as copy.

---

## The paid-in-the-last-14-days check

This check runs across every connected processor, not just PayPal.

A customer who paid through Stripe on Friday and gets a QuickBooks-driven reminder on Monday is the single most damaging failure in this skill. It is embarrassing, it looks careless, and it lands on the customers who pay reliably.

Check PayPal, Stripe, Square, and Shopify settlements before drafting anything. If any of them shows a recent payment, flag as "possibly paid — verify" rather than drafting.

Window: 14 days for every source except PayPal, which is queried over 7 days (3 on a rate-limit retry) because wider windows trigger its 429s. Say in the summary when PayPal ran on the short window.

Matching key: email where both the ledger and the processor or storefront expose one; otherwise name, marked "name match only — verify" in the table. A processor's customer record and a ledger's customer record for the same person routinely differ in name form; the email is the stable key.

Airwallex's check is the invoice's own `payment_status`: an Airwallex invoice that reads `PAID` while the ledger still carries the balance is "possibly paid — verify." One list call, no date window.

---

## Sending

| Route | When |
|---|---|
| PayPal | The invoice originated in PayPal. Sends directly, with approval |
| Stripe | Stripe's own reminder, with approval |
| Airwallex | No send tool (Airwallex Billing has no API to email an invoice). The reminder goes out through the mail connector (or as copy) with the invoice's `hosted_url` as the pay link, or `pdf_url` when there is no hosted page. For a ledger-only invoice the owner can ask for a link: `create_payment_link` with `title`, `amount`, `currency`, `reference` and `metadata` set to the ledger invoice number, no `shopper_email`. Minted inside the batch approval, never on its own |
| Gmail or Microsoft 365 | Everything else — queues a real draft in the owner's mailbox |
| Draft only | No mail connector. Copy formatted to paste |

Queuing into the owner's actual mail client is a meaningful improvement over handing back text. It lands in their drafts folder where they already work, and it keeps the thread history intact.

---

## Voice

Reminders go out under the owner's name. Read [the shared voice profile](../../../shared/voice-profile.md) before drafting.

Two separate things are at work and both matter:

- `tone-matching.md` decides **how firm** the message is, from payment history
- The voice profile decides **how it sounds**

A correctly firm reminder that doesn't sound like the owner still gets rewritten by hand, which is the outcome the skill exists to prevent.

---

## What doesn't change

- Nothing sends without explicit approval, one batch at a time
- No reminder to anyone not in an AR report. Never from memory
- Good payers get gentle, repeat-late payers get firm, and the scoring is unchanged
- No connector at all still works: an AR CSV in, drafted reminders out
````

</details>
