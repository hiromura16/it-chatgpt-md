# ゴッチャ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/crm-autopilot/reference/gotchas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/crm-autopilot/reference/gotchas.md`

# ゴッチャ

`crm-autopilot` スキルが悪いCRMデータを生成する可能性が高いエッジケース。各エントリは、グッド/悪いパターンを使用します。

---

## Gotcha: 別のケースの下に、メールがすでに HubSpot に存在するときに重複した連絡先を作成する

**重要な理由** HubSpotは、正確なメールマッチで決まった。 `Sarah.Lin@acme.com` と `sarah.lin@acme.com` は明確に扱われますが、すでに作成したオーナーはサイレント重複が現れます。 これにより、所有者の信頼をスキルで破壊します。

### ✗ Bad

> HubSpot for `Sarah.Lin@acme.com` の検索結果は一致しません。新しい連絡先: Sarah Lin (Sarah.Lin@acme.com) の作成。

新規連絡先が作成されます。オーナーの既存の`sarah.lin@acme.com`の連絡先は重複しています。

### ✓ グッド

> HubSpot for `sarah.lin@acme.com` (ケース・インセンティブ) — マッチなし。新しい連絡先を作成する: Sarah Lin (sarah.lin@acme.com)。書き込み前に説明する。

常に確認する前に、メールアドレスを下へ正規化します。作成を発表して、所有者は見逃せません。

---

## Gotcha: アクティビティボディとしてフルメールスレッドを書く

**重要な理由** HubSpot は、トランスクリプト アーカイブではなく高速スキャン用の信号面です。アクティビティボディに貼り付けられた 12 個のメッセージスレッドが役に立ちます。合意された3つの文章の要約は、実行可能です。

### ✗ Bad

> **活動体:**
> *発:サラ・リン — Thu 4月 9日(木)*
> *こんにちは! お電話にて、弊社でご相談いただいた仕様はこちら...*
> *[1,200 文字以上]*

所有者は毎回それをコピーします。

### ✓ グッド

> **活動体:** SarahはQ2拡張のスコープを確定 — 50席、USD 18K ACV、開始日 6月1日。 金曜日までに署名されたSOWを送信してください。 質問はありません。

決定、数字、および次のステップを要約します。

---

## Gotcha: 正しいものが解決できないときに取引を自動処理する

**重要な理由** 重複取引は HubSpot でアンコールするのは非常に困難です。それらはアクティビティ履歴を分割し、報告を混乱させ、所有者は通常、予報が間違っていると数週間後に通知します。

### ✗ Bad

> ライナ・リンがアメで発見されたオープンな取引はありません。新しい取引を「アクメ — 新しい機会」に作成し、それを呼び出します。

今度は2つのAcmeの取引があり、所有者は1つは本当である考えを持っていません。

### ✓ グッド

> サラ・リンがAcmeで開いている取引は見つかりません。この取引は?オプション: (1) アメQ2拡張(クローズドウォン2月)、(2) アメリニューアル2027(オープン)。または今ログをスキップしたいですか?

依頼。所有者の代わって取引をしないようにしてください。

---

## Gotcha: 空のポータルから解決する

**重要な理由** 新規の HubSpot ポータルは、ゼロコンタクトとゼロ取引を返し、すべての解像度ステップで「fails」をデータ問題のように読みます。このスキルは連絡先を提案し、ログオンにするための連絡先を作成し、取引を開始し、所有者は自分のセットアップではなく、ログランによって確認されたCRMで終わる。

### ✗ Bad

> sarah@acme.com の連絡先が見つかりません。連絡先の作成。オープン契約が見つからない場合、この取引をログアウトする必要がありますか?(誰もリストされている)

ポータルには何もない。ピックの契約はありません。

### ✓ グッド

> あなたのCRMは、まだ連絡先や取引はありません - それは新しいブランドを見て. 私はそれがポップアップされるまでスプレッドシートCRMでこのコールログを維持することができます (HubSpot, 私はまた、独自のセットアップを開始することができます). どの?

最初にカウントをチェックしてください(ステップ3)。空のポータルは、解像度の問題ではなく、セットアップの質問です。`get_user_details` ' `onboarded` フラグをテストとして使用しないでください:連絡先の完全なポータルはまだレポートすることができます `onboarded: false`。フラグは、HubSpotのガイドされたセットアップが実行されているかどうか、データがあるかどうかを言います。

---

## Gotcha:メール言語に基づく取引段階の変更を提案

**重要な理由** 「私たちは前進しています」というメールでは、「クローズドウォンへの前方」とは必ずしも意味しません。お客様は、評価を進んでいるときや調達ステップで進むと言います。所有者はスキルが無くなる状況です。自動進行段階はパイプラインに破壊されます。

### ✗ Bad

> サラからのメールは「前進して来た」と言います。`dealstage`を提案する→Wonを閉じました。今すぐ書いてください。

### ✓ グッド

> フラッグシップ:サラから4月18日(「人類学的評価を前進させている」)のメールがステージの動きを示すかもしれません。現在のステージは「プロポーズ・セント」です。事前に進めたいですか?明示的なゴアヘッドなしでステージを変更しません。

証拠を表面にし、書き込みを保持します。

---

## Gotcha: クリーンアップ時にオーナーセットを次のステップに上書き

**重要な理由** 所有者は、文脈を反映した次のステップを設定しているかもしれません。電話、Slackスレッド、プライベートノート。最近のメールが何か異なる消去を実際の作業に示唆するので、それを上書きします。

### ✗ Bad

> `hs_next_step` 現在、「法的レビューを待ってください」と述べています。 Sarah の最新のメールは「予約スケジュール価格設定レビュー」と言います。 更新 `hs_next_step` 「スケジュール価格設定レビュー」へ

### ✓ グッド

> `hs_next_step` 現在、「法的レビューを待っています」(3日前までに設定)。 Sarahからの4月19メールは、価格見直しも必要とされています。 申し立てや交換? 現在の → 提案:「法的レビューを待ちます。その後、料金見直しをスケジュールします。」承認?

現在の値を表示し、明示的に変更を提案し、承認を待ちます。

---

<details>
<summary>原文を開く</summary>

````text
# Gotchas

Edge cases where the `crm-autopilot` skill is most likely to produce bad CRM data. Each entry uses the Good / Bad pattern.

---

## Gotcha: Creating a duplicate contact when the email is already in HubSpot under a different case

**Why it matters:** HubSpot dedupes on exact email match. `Sarah.Lin@acme.com` and `sarah.lin@acme.com` are treated as distinct, but an owner who already created one will see a silent duplicate appear. That destroys the owner's trust in the skill.

### ✗ Bad

> Searched HubSpot for `Sarah.Lin@acme.com` — no match. Creating new contact: Sarah Lin (Sarah.Lin@acme.com).

New contact is created; owner's existing `sarah.lin@acme.com` contact now has a duplicate.

### ✓ Good

> Searched HubSpot for `sarah.lin@acme.com` (case-insensitive) — no match. Creating new contact: Sarah Lin (sarah.lin@acme.com). Announcing before write.

Always normalize email to lowercase before lookup. Announce the creation so the owner can catch misses.

---

## Gotcha: Writing the full email thread as the activity body

**Why it matters:** HubSpot activities are signal surfaces for fast scanning, not a transcript archive. A 12-message thread pasted into the activity body is useless; a three-sentence summary of what was agreed is actionable.

### ✗ Bad

> **Activity body:**
> *From: Sarah Lin — Thu Apr 9…*
> *Hi! Following up on our call, here are the specs we discussed…*
> *[1,200 more words]*

Owner scrolls past it every time.

### ✓ Good

> **Activity body:** Sarah confirmed scope for Q2 expansion — 50 seats, USD 18K ACV, start date June 1. She'll send the signed SOW by Friday. No open questions.

Summary names the decisions, the numbers, and the next step.

---

## Gotcha: Auto-creating a deal when the right one can't be resolved

**Why it matters:** Duplicate deals are very hard to untangle in HubSpot — they split activity history, confuse reporting, and the owner usually notices weeks later when a forecast looks wrong.

### ✗ Bad

> No open deal found for Sarah Lin at Acme. Creating new deal: "Acme — new opportunity" and logging the call to it.

Now there are two Acme deals and the owner has no idea which one is real.

### ✓ Good

> No open deal found for Sarah Lin at Acme. Which deal should I log this to? Options: (1) Acme Q2 Expansion (closed-won Feb), (2) Acme Renewal 2027 (open). Or do you want to skip logging for now?

Ask. Never create a deal on behalf of the owner.

---

## Gotcha: Resolving against an empty portal

**Why it matters:** A brand-new HubSpot portal returns zero contacts and zero deals, and every resolution step then "fails" in a way that reads like a data problem. The skill starts proposing contacts to create and deals to log against, and the owner ends up with a CRM seeded by a logging run instead of by their own setup.

### ✗ Bad

> No contact found for sarah@acme.com. Creating contact. No open deal found — which deal should I log this to? (none listed)

The portal has nothing in it. There is no deal to pick.

### ✓ Good

> Your CRM has no contacts or deals yet — it looks brand new. I can keep this call log in the spreadsheet CRM until it is populated (on HubSpot, I can also start its own setup). Which?

Check the counts first (Step 3). An empty portal is a setup question, not a resolution problem. Do not use `get_user_details`' `onboarded` flag as the test: a portal full of contacts can still report `onboarded: false`. The flag says whether HubSpot's guided setup ran, not whether there is data.

---

## Gotcha: Proposing a deal stage change based on email language

**Why it matters:** "We're moving forward" in an email doesn't always mean "advance to closed-won." Customers say it when they're moving forward with evaluation, or with a procurement step. Owners have context the skill doesn't. Auto-advancing stage is destructive to the pipeline.

### ✗ Bad

> Email from Sarah says "we're moving forward." Proposing `dealstage` → Closed Won. Writing now.

### ✓ Good

> Flagging: the Apr 18 email from Sarah ("we're moving forward with the Anthropic evaluation") may indicate stage movement. Current stage is "Proposal Sent." Do you want to advance it? I won't change stage without your explicit go-ahead.

Surface the evidence, hold the write.

---

## Gotcha: Overwriting an owner-set next-step during cleanup

**Why it matters:** The owner may have set a next step that reflects context the skill can't see — a phone call, a Slack thread, a private note. Overwriting it because a recent email suggests something different erases real work.

### ✗ Bad

> `hs_next_step` currently says "wait for legal review." Latest email from Sarah says "let's schedule pricing review." Updating `hs_next_step` to "schedule pricing review."

### ✓ Good

> `hs_next_step` currently reads "wait for legal review" (set by you 3 days ago). The Apr 19 email from Sarah suggests a pricing review is also needed. Propose appending or replacing? Current → Proposed: "wait for legal review" → "wait for legal review; then schedule pricing review." Approve?

Show the current value, propose the change explicitly, wait for approval.
````

</details>
