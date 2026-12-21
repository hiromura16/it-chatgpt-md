# ゴッチャ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/invoice-chase/reference/gotchas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/invoice-chase/reference/gotchas.md`

# ゴッチャ

請求書チェス用の既知の失敗モード。

---

**銀行振込または銀行振り込みでお支払いいただいたお客様は、PayPalでは表示されません。**

PayPalのクロスリファレンスは、PayPalの支払いをキャッチするだけです。 チェックまたはACHで支払った顧客は、ARで過剰なものとして表示されます。 要約:「PayPal履歴のみ - 確認/チェックアウトされた支払い」。 所有者が送信する前に確認してみましょう。

---

**QuickBooks ARには、内部またはテストアカウントが含まれます。**

一部のセットアップには、AR の内部課金アカウントまたはテストレコードが含まれます。メールドメインが所有者のドメインに一致する顧客を草案化する前に、"Test,"Internal," または "Demo" を含む任意の顧客名をフラグします。

---

**複数のオーバーデュー請求書を同一の顧客から送信する — 1 つのメールのみを送信します。**

同じ顧客に対して2つの独立したリマインダーを1つのバッチで作成しないでください。すべてのオーバーデュー請求書を合計金額とインボイス番号のリストで1つのメールにまとめます。 1つのバッチの同じ人への2つのメールは組織化され、スパムフィルタを引き起こす可能性があります。

---

**PayPal のリマインダーは、PayPal アカウントなしで顧客に失敗します。**

PayPalは、顧客がアクティブなPayPalアカウントを持っている場合にのみ機能します。 PayPalが送信エラーを返すと、メールのドラフトをキューし、フォールバックを報告するために戻ります:「PayPalは[顧客]のために失敗しました - [メールアプリ]ドラフトとしてキュー」。 黙ってリマインダーをドロップしないでください。

---

**ストライプとQuickBooksは、同じ請求書を運ぶことができます。**

Stripe が有効化され、顧客は QuickBooks AR と Stripe のオーバーデューの両方に表示されている場合、2 つのシステムで同じインボイスになります。最初のインボイス番号にマッチします。番号が一致しない場合は、金額 + 期限にマッチします。不確実な場合は、所有者にフラグを付けて、代わりに 1 つのリマインダーを 2 つだけ送信してください。

---

**PayPal API は 429 レートの制限エラーを返します。**

要求された日付ウィンドウが広い場合、PayPalのMCPコネクタは積極的に速度-limits。最も一般的な原因は、単一の呼び出しで14〜30日取引をクエリしています。

*Fix:* 常に`transaction_status: S`(のみをセット)と**7日間ウィンドウ**で問い合わせます。これはワークフローのデフォルトです。

*リトリーパターン:* 7日クエリが429を返す場合、すぐに再試行してください。 **3日ウィンドウ** . より狭いウィンドウは応答のペイロードを減らし、通常成功します。

*Fallback:* 3日間のリトライも429を返す場合、この実行のためのPayPalのクロスリファレンスを完全にスキップしてください。 バッチ内のすべての顧客を「PayPalが利用できなくなった - 手動で確認」としてまとめ表で強調表示します。 QuickBooksのみのスコアリングで確認します。 サイレントに洞窟をドロップしないでください - 所有者は、送信を承認する前にクロスリフェクションがスキップされたことを知る必要があります。

---

**Airwallexの請求書番号は、レジャーで何もマッチしません。**

Airwallexは、その請求書自体(`INV-XXXX-0002`スタイル)を番号付けます。 その数字は、各請求書の`metadata`に格納されたレジャーインボイス番号が、レジャーインボイスと一致しません。 最初にマッチする`metadata`。 請求書がない場合 `metadata` (サブスクリプション生成された請求書はしばしばない)、解決 `billing_customer_id` とりあえず `retrieve_billing_customer` 顧客プラスの金額と納期に合わせます。 Airwallexの数字を、請求書番号としてリマインダーに置かないでください。顧客のコピーはレジャー番号を運ぶ。

---

**Airwallex は、請求書を無効化しても、`payment_status: UNPAID` が報告されています。**

不正な請求書は、 `payment_status: UNPAID` つまり、支払い状況をフィルタリングしたリストには、誰も誰もいない請求書が含まれています。常にパスします `status: FINALIZED` 余りに(またはある列を落として下さい `status` は、 `VOIDED` ).

---

**エアウォールエクスプレスの口座名は、商号に一致しない場合があります。**

`get_account_details` 所有者のビジネスにマッチしない、アカウントのニックネームが合わない法的名を返すことができます。間違ったアカウントとして扱う前に、ニックネームまたは識別子でアカウントを確認してください。法律名だけでは実行を停止しないでください。

---

**Airwallexはリマインダーを送信できません。**

請求書に送信通知またはツールを通知しません。 Airwallex独自の請求スキルは、同じ(「直接請求書をメールする API なし」)と言います。 エアウォールエクスプレスのリマインダーは、所有者のメールコネクターを介して出ているか、またはコピーとして戻ってくるか、請求書の`hosted_url`をペイリンクとして。 `hosted_url` `collection_method`が`CHARGE_ON_CHECKOUT`の場合のみ存在します。 `OUT_OF_BAND`請求書は`pdf_url`しか持たない場合があります。そのリンクを解除して、所有者に銀行振り込みで支払うことを伝えます。 `create_payment_link` は、Airwallexのリンクをメールする `shopper_email` ここに使用しないでください。リマインダーは所有者のメッセージ、所有者のメールボックスから、所有者のボイスです。

---

**2つのAirwallexのコネクターは存在します;所有者は生産1を望んでいます。**

以下は2つあります。 **エアウォール** (制作アカウント) `mcp.airwallex.com/mcp` ) と **airwallex-developer** (sandbox と docs). プラグインは、生産を宣言します。 Airwallexの独自のガイダンスは、接続されたサーバーのツールリストからツール名を取ることです。そうすると、最初に使用しているのは`list_billing_invoices`、`retrieve_billing_customer`、および`create_payment_link`が名前で存在し、プロダクションサーバの名前が異なる場合に適応します。 所有者が誤って開発者のコネクターを接続した場合、すべての図はサンドボックスのデータです。そう言って停止します。

---

<details>
<summary>原文を開く</summary>

````text
# Gotchas

Known failure modes for invoice-chase.

---

**Customer paid via check or bank transfer — not visible in PayPal.**

The PayPal cross-reference only catches PayPal payments. A customer who paid by check or ACH may still appear as overdue in AR. Note this in the summary: "PayPal history only — check/ACH payments not verified." Let the owner confirm before sending.

---

**QuickBooks AR includes internal or test accounts.**

Some setups include internal billing accounts or test records in AR. Before drafting, filter out customers whose email domain matches the owner's domain, and flag any customer name containing "Test," "Internal," or "Demo."

---

**Multiple overdue invoices from the same customer — send one email only.**

Never draft two separate reminders to the same customer in one batch. Consolidate all overdue invoices into one email with a total amount and a list of invoice numbers. Two emails to the same person in one batch looks disorganized and may trigger a spam filter.

---

**PayPal reminder send fails for customers without a PayPal account.**

PayPal reminders only work if the customer has an active PayPal account. If PayPal returns a send error, fall back to queuing a mail draft and report the fallback: "PayPal send failed for [customer] — queued as [mail app] draft instead." Do not silently drop the reminder.

---

**Stripe and QuickBooks may both carry the same invoice.**

If Stripe is enabled and a customer appears in both QuickBooks AR and Stripe overdue, it may be the same invoice in two systems. Match on invoice number first; if no number match, match on amount + due date. When uncertain, flag to the owner and send only one reminder rather than two.

---

**PayPal API returns 429 rate limit errors.**

PayPal's MCP connector rate-limits aggressively when the requested date window is wide. The most common cause is querying 14–30 days of transactions in a single call.

*Fix:* Always query with `transaction_status: S` (settled only) and a **7-day window** ending today. This is the default in the workflow.

*Retry pattern:* If a 7-day query returns 429, retry immediately with a **3-day window**. A narrower window reduces the response payload and usually succeeds.

*Fallback:* If the 3-day retry also returns 429, skip the PayPal cross-reference for this run entirely. Flag every customer in the batch as "PayPal unavailable — verify manually" in the summary table. Proceed with QuickBooks-only scoring. Do not silently drop the caveat — the owner needs to know the cross-reference was skipped before approving any sends.

---

**Airwallex invoice numbers match nothing in the ledger.**

Airwallex numbers its invoices itself (`INV-XXXX-0002` style). Its numbers do not match a ledger invoice, while the ledger invoice number stored in each invoice's `metadata` does. Match on `metadata` first. When an invoice has no `metadata` (subscription-generated invoices often do not), resolve `billing_customer_id` with `retrieve_billing_customer` and match on customer plus amount plus due date. Never put Airwallex's own number in a reminder as the invoice number; the customer's copy carries the ledger number.

---

**Airwallex voided invoices still report `payment_status: UNPAID`.**

A voided invoice keeps `payment_status: UNPAID`, so a list filtered on payment status alone includes invoices nobody owes. Always pass `status: FINALIZED` too (or drop any row whose `status` is `VOIDED`).

---

**Airwallex account name may not match the business name.**

`get_account_details` can return a legal name that does not match the owner's business while the account nickname does. Confirm the account by the nickname or identifiers before treating it as the wrong account; do not stop the run on the legal name alone.

---

**Airwallex cannot send a reminder.**

There is no send-reminder or notify tool on an invoice; Airwallex's own billing skill says the same ("no API to email invoices directly"). Every Airwallex-sourced reminder goes out through the owner's mail connector, or comes back as copy, with the invoice's `hosted_url` as the pay link. `hosted_url` only exists when `collection_method` is `CHARGE_ON_CHECKOUT`; an `OUT_OF_BAND` invoice may have only `pdf_url` — link that and tell the owner the customer will pay by bank transfer. `create_payment_link` does take a `shopper_email` that emails the link from Airwallex — do not use it here; the reminder is the owner's message, in the owner's voice, from the owner's mailbox.

---

**Two Airwallex connectors exist; the owner wants the production one.**

There are two: **airwallex** (production account, `mcp.airwallex.com/mcp`) and **airwallex-developer** (sandbox plus docs). The plugin declares the production one. Airwallex's own guidance is to take tool names from the connected server's tool list rather than assume them, so on first use confirm `list_billing_invoices`, `retrieve_billing_customer`, and `create_payment_link` exist by name and adapt if the production server names them differently. If the owner connected the developer connector by mistake, every figure is sandbox data: say so and stop.
````

</details>
