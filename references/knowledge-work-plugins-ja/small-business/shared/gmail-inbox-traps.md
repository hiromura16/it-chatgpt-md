# Gmailの受信トレイト

[総合目次](../../README.md) ｜ [小規模事業の実務](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/shared/gmail-inbox-traps.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/shared/gmail-inbox-traps.md`

# Gmailの受信トレイト

電子メールで読まれたスキルレポートを自信をもって誤ったものにする3つのこと
何か漏れないようにしてください。

---

## ゴミ箱1 — IDによるラベルのクエリは無事に何も返さない

Gmail コネクタの独自のドキュメントでは、ラベル検索がラベルをとっている **IDs** ,
名を表示しない、そして`list_labels`でポイントを当てる。
指示は空の結果を返します。

同じ受信トレイ、同じ瞬間:

| クエリ | 返される糸 |
|---|---|
| `label:Label_2`(「リード」のID) | **0** |
| `label:Leads`(表示名) | **201** |

`list_labels` ラベルは219メッセージを保持しているので、ラベルは本物であり、
ポップアップした。 ID フォームは何もマッチするだけで、可能な限り最悪の失敗です
方法: エラーなし、警告なし、空のラベルのように正確に読み込まれる空のリスト。
文書化されたことをやっているスキルは、リードがないと述べています。

**ルール。** クエリラベルを**表示名**から`label:Leads`、`label:AP`、
`label:Support` . 使用 `list_labels` ラベルが存在するか、その多くを確認する
保持するメッセージ、名前で検索します。複数の単語名は引用符を取ります:
`label:"Client work"`.

**空の結果を常に交差チェックします。** ラベル検索が何も返さないと
`list_labels` ラベルにメッセージが書かれていると、クエリは間違っているので、受信トレイではなく、メッセージが返される。
空のラベル検索の強さで「メッセージなし」を報告しないでください。

## ゴミ箱2 — 受信トレイは、主に2層の機械です

明らかな店主の送信機は十分ではありません。 1つの受信トレイでは、
201 インバウンドスレッドの14日間:

- **レイヤー1** — ストアフロントとプロセッサメール: 注文、支払い
  、支払済の、出された払い戻し受け取られた
- **レイヤー2** — レイヤーをフィルタリングした後に残ったすべてのものが *still* ノイズ:
  SaaS のオンボーディング ドリップ、製品ニュースレター、広告クレジットプロモーション、サインイン
  通知、ワンタイムパスワードメール

ヒューマン対応は、そのウィンドウにゼロでした。実際の問い合わせは、すべて座っていました
のりば `Leads` ラベルは、箱で緩めません。

**ルール。** 人体メールとして何かをカウントする前に、両方のレイヤーをフィルタリング:
ストアフロントとプロセッサの送信者、その後バルクおよびトランザクション送信者 -
`no-reply` , `noreply` , `notifications@` , `store+` , `learn@` , `ads-` と と の
つまり、何も生き残らないと、正直な答えはゼロで、無事に報告した。
問い合わせの容積として未加工糸の計算を現して下さい。

## 罠3 — 認証コードを再現しない

ライブ受信トレイには認証資料が含まれている。例えば:

> ※「次のワンタイムパスワード(OTP)でZohoアカウントにログインしてください。
> 有効時間は15分～0000000(*)*となります。

ダイジェスト、朝のブリーフと三味の要約引用対象とスニペット。 どれも
それらは保存されたチャットのトランスクリプトに、受信トレイからそのコードを運ぶだろう
Slack チャンネルの読み込みを行なうこともできます。共有された 1 つのタイム コード
チャンネルは、通知する人のために待っているアカウントの買収です。

**ルール。** 認証材料は、受信トレイを離れません。このカバー
パスワード、認証、セキュリティコード、パスワードリセットリンク、
マジックサインインリンク、APIキー、トークン、マルチファクタプロンプト。

これらを処理し、それらをカウントするように分類します。 決して引用しません、引用符を引用しません
ニペットは、身体を含まない、リンクをフォローまたは再現しない。 1つ
名は、カテゴリーだけで名前を付けて、名前をつけなければなりません。

``````text
取り扱い (14) — 6 ニュースレター、5 プラットフォーム通知、3 サインインおよびセキュリティ コード
``````

**出力旅行としてこのハードン。** チャットのコードが悪く、コードは
Slack 投稿や保存されたドキュメントが悪くなり、会話を発信する
決してその中でなかった人々に到達する。 外側の書き込みは、最も厳格に取得します
このルールの読み込み。

関連: 同じ本能は、支払い詳細変更メールに適用される, これは、
ワイヤー詐欺の箱は別に扱われます `inbox-manager` — 1 つの表面
大きく、それを抑制するのではなく、引きずりません。違いは、
不正なワイヤ要求は、所有者が*see*でなければなりません。 OTPは何か
誰もいないが、所有者は見るべきです。 ルードは、両方の非審美的サイレントを対立します。

---

<details>
<summary>原文を開く</summary>

````text
# Gmail inbox traps

Three things that will make a mail-reading skill report confidently wrong — or
leak something it should not.

---

## Trap 1 — a label query by ID silently returns nothing

The Gmail connector's own documentation says label search takes label **IDs**,
not display names, and points at `list_labels` to fetch them. Following that
instruction returns an empty result.

Same inbox, same moment:

| Query | Threads returned |
|---|---|
| `label:Label_2` (the ID for "Leads") | **0** |
| `label:Leads` (the display name) | **201** |

`list_labels` reports the label holds 219 messages, so the label is real and
populated. The ID form just matches nothing, and it fails the worst possible
way: no error, no warning, an empty list that reads exactly like an empty label.
A skill doing the documented thing concludes there are no leads and says so.

**The rule.** Query labels by **display name** — `label:Leads`, `label:AP`,
`label:Support`. Use `list_labels` to confirm the label exists and how many
messages it holds, then search by its name. Multi-word names take quotes:
`label:"Client work"`.

**Always cross-check an empty result.** If a label search returns nothing but
`list_labels` says the label has messages, the query is wrong, not the inbox.
Never report "no messages" on the strength of a single empty label search.

## Trap 2 — the inbox is mostly machines, in two layers

Excluding the obvious storefront sender is not enough. In one inbox, of
201 inbound threads in fourteen days:

- **layer one** — storefront and processor mail: order placed, payment
  received, payout sent, refund issued
- **layer two** — everything left after filtering layer one was *still* noise:
  SaaS onboarding drips, product newsletters, ad-credit promotions, sign-in
  notifications, one-time password mail

Human correspondence was zero in that window. The real inquiries were all sitting
under the `Leads` label, not loose in the inbox.

**The rule.** Filter both layers before counting anything as inbound human mail:
storefront and processor senders, then bulk and transactional senders —
`no-reply`, `noreply`, `notifications@`, `store+`, `learn@`, `ads-`, and the
like. If nothing survives, the honest answer is zero, reported plainly. Never
present a raw thread count as inquiry volume.

## Trap 3 — never reproduce an authentication code

A live inbox contains authentication material. For example:

> *"Use the following one-time password (OTP) to sign in to your Zoho account.
> This OTP will be valid for 15 minutes… 0000000"*

Digests, morning briefs and triage summaries quote subjects and snippets. Any of
them would carry that code out of the inbox — into a chat transcript, a saved
file, or a Slack channel other people can read. A one-time code in a shared
channel is an account takeover waiting for someone to notice.

**The rule.** Authentication material never leaves the inbox. This covers
one-time passwords, verification and security codes, password-reset links,
magic sign-in links, API keys and tokens, and multi-factor prompts.

Classify these as handled and count them. Never quote the subject, never quote
the snippet, never include the body, never follow or reproduce the link. If one
must be named at all, name it by category alone:

```
Handled (14) — 6 newsletters, 5 platform notices, 3 sign-in and security codes
```

**This hardens as the output travels.** A code in the chat is bad; a code in a
Slack post or a saved document is worse, because it outlives the conversation
and reaches people who were never in it. Outward writes get the strictest
reading of this rule.

Related: the same instinct applies to a payment-detail change email, which is
the wire-fraud case handled separately in `inbox-manager` — surface that one
loudly, undrafted, rather than suppressing it. The difference is that a
fraudulent wire request is something the owner must *see*; an OTP is something
nobody but the owner should see. Loud versus silent, both deliberate.
````

</details>
