# ハッピーパス:小売店の所有者、最初のセッション

[総合目次](../../../../../README.md) ｜ [小規模事業の実務](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/smb-onboard/reference/examples/happy-path.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/smb-onboard/reference/examples/happy-path.md`

# ハッピーパス:小売店の所有者、最初のセッション

## 設定

- **オーナー:** マリア、ハードウェアストアの唯一のオペレーター、3パートタイム従業員
- **セッションタイプ:** 初回セッション(「はじめに」)
- **開始前のコネクター:** 接続なし

---

## トランスクリプト

**クラウデ:** ようこそ! セットアップを行なって歩いていくつもりです。約15分かかります。そして、すぐにビジネスに十分なことを知っているので終わります。準備は?

**マリア:** ふりがな

**クラウデ:** 最大のデイト・ツー・デイ・頭痛のことです。お金の量、顧客と追いつくこと、または何か他のもの?

**マリア:** キャッシュフロー。月末まで立ち止まる場所がわからないし、それで遅すぎる。

**クラウデ:** 一番よくあるのは、この1つです。 簿記から始めましょう。 どんな使い方ですか?

**マリア:** ネクタイ

**クラウデ:** つまり、Xeroです。接続したら、必要な時に現金の位置を引き出します。 ここに接続を承認する方法があります...

※[マリアはXero〜3分接続]*

**クラウデ:** Xeroはライブです。オーストラリアにビジネスが通っているので、6月30日(金)のAUDで請求書作成しています。ファイルに保存します。 過去30日間のキャッシュフローを今すぐ引きましょう。

*[キャッシュフロースナップショットを実行]*

**クラウデ:** ここにあなたのスナップショットです: AUD 4,200 月の純現金, しかし、AUD 6,100 顕著な請求書で, 主に2つの請負業者アカウントから. あなたの最大のギャップは、のように見える 30 日 45 で支払う顧客. あなたが見ているものに一致しますか?

**マリア:** そうです。私は、そのほど早く見えることはなかったんです。

**クラウデ:** いつでも利用できます。第二のツール:メールが、支払いを追跡したいときに、これらの請求書をスレッドと交差させることができます。使用方法は?

**マリア:** Gmail.

※[Gmail接続→~2分]*

**クラウデ:** グッド。 いくつかの質問で、私はあなたのビジネスを知っている - 一度に1つ。 あなたが何をするためのワンライナーは何ですか?

**マリア:** ハードウェアストア。小売およびライト請負業者の供給。

**クラウデ:** 自分を含めて、何人の人が一緒に働くか?

**マリア:** 4 合計 — 私と3つのパートタイマー。

**クラウデ:** 一番上の3つの頭痛は、今何ですか?

**マリア:** 現金の流れ、契約者を遅くし、学校周辺のアルバイトをスケジュールする。

**クラウデ:** 既に日を使用できるツールは?

**マリア:** 私たちが接続したXeroとGmail。また、店内での支払いのための正方形。

**クラウデ:** そこで、最後には、毎日、週毎に、またはあなたが尋ねるときだけ、チェックインしたい頻度ですか?

**マリア:** 週刊がいい。月曜日の朝。

**クラウデ:** ここに、ビジネスプロファイルとして保存するつもりです。何かオフにしてもらって、教えてください。

``````text
事業内容: ハードウェアストア、小売店、軽請業者供給
定員:4名(所有者含む)
トップ頭痛:キャッシュフローギャップ・低賃金契約者・スケジューリングパートタイマー
接続ツール: Xero、Gmail
出身地:AU
通貨: AUD
財政年の終わり: 6月30日
毎週の学年:毎週月曜日に毎週のチェックイン
オンボード: 2026-04-23
``````

右に見える?

**マリア:** うん、そうなんです。

**クラウデ:** 保存されます。ここからのすべてのスキルは、あなたのビジネスを知るでしょう。毎週月曜日に「週刊チェックイン」と言い、キャッシュスナップショットを引き出し、緊急請求書をフラグを立て、その週のせいで何を思い出させます。今、請求書のリマインダースキルを試してみたいですか? 「請求書チェイス」と言います。

---

## パス基準

- [ ] 「はじめる」にトリガー
- [ ] 任意のツールカテゴリを命名する前に、頭痛の質問を寄せ
- [ ] カテゴリ(ブックキー)を名付け、所有者が何を使用するか尋ねた - 決してベンダーを提案しない
- [ ] 読みます 国, 通貨, そして、金融年は、レジャーから終わると、1ラインでそう言いました
- [ ] Ran `cash-flow-snapshot` インタビューの前に、接続されたレジャー直後に
- [ ] インタビューを始める前に、接続された秒ツール(メール、所有者の選択)
- [ ] インタビュー質問を一度にまとめました
- [ ] 執筆前のプロフィールの草案を、記入された3つのロケール畑と示しました
- [ ] 作業セッションのメモリディレクトリにある`## Business context`の下に書き込みを書き込みます
- [ ] 週刊の年始者トリガーフレーズを明示的に名付けました
- [ ] 端に自然に次のスキルを発揮

---

# ブランチB:所有者はサポートされていないツールを使用しています

## 設定

- **オーナー:** Dev、フリーランスデザインスタジオ(2名)
- **セッションタイプ:** 初回セッション
- **第一次頭痛:** 顧客フォローアップ
- **現在のCRM:** パイプドライブ(コワーキングコネクターなし)

## トランスクリプト

**クラウデ:** 最大のデイト・ツー・デイ・頭痛のことです。お金の量、顧客と追いつくこと、または何か他のもの?

**開発:** 顧客フォローアップ。 スリップをリードします。

**クラウデ:** 顧客フォローアップのために, 私はCRMとあなたの受信トレイですしたい2つの部分. あなたはCRMのために使用しているもの?

**開発:** パイプドライブ。

**クラウデ:** そこで、パイプドライブコネクタはまだありません。 2つの方法: Zapier を介して Pipedrive を接続し、10分セットアップを行なうことができ、その後、スコーリングとフォローアップ作業を内部から導きます。 または、コールリストを望むときに CSV としてリードをエクスポートして、そこから動作します。 どちらが好きですか?

**開発:** CSV は今のところ。接続について考えます。

**クラウデ:** 問題ありません。いつでも「Pipedrive」と言います。次に、受信トレイがそのままなので、返信を待ってから返信を草案する顧客スレッドを表面化できます。メールには何を使うのですか?

**開発:** Gmail.

※[Dev は Gmail ～2 分]* を接続します。

**クラウデ:** Gmailはライブです。 一番古い顧客のスレッドをプルして、...

## パス基準

- [ ] プラットフォームではなく、機能(CRMと受信トレイ)の名前をつけました。
- [ ] 所有者が使用しているもの。CRMベンダーに未入力の名前をつけない
- [ ] 未サポートのツールでは、Zapier接続とCSVフォールバックを1ライントレードオフで提供し、競合ツール用のピッチはありません
- [ ] オーナーの決定書を受理し、次のカテゴリーに移行
- [ ] いかなる製品についても段落長の説明はありません

---

# ブランチC:所有者のツールには、ネイティブコネクターがないので、Zapierを介して接続します。

## 設定

- **オーナー:** プリヤは、2つのトラックHVAC修理会社を所有しています
- **セッションタイプ:** 初回セッション
- **第一次頭痛:** シュッダリング積み過ぎ
- **現在のフィールドサービス ツール:** ServiceTrade(ネイティブコネクターなし)

## トランスクリプト

**クラウデ:** 最大のデイト・ツー・デイ・頭痛のことです。お金の量、顧客と追いつくこと、または何か他のもの?

**プリヤ:** シュッドゥリン。店で既にいるまで、どんな仕事を開いたかは分かりません。

**クラウデ:** 普段はカレンダーとフィールドサービスツールを望むのですが、システムに認識していますか?

**プリヤ:** サービストレード

**クラウデ:** 当社ではサービストレードコネクターは内蔵していませんが、Zapierではあります。オープンワークオーダーが朝の短い時間で表示されるので、接続できます。現在、またはGoogleカレンダーから始めて、サービストレードを後で追加したいですか?

**プリヤ:** 助けを求めるという点は、ServiceTradeをしましょう。

**クラウデ:** グッド — ランニング `build-connector` 今.

*[build-connectorはコネクターディレクトリをチェックし、ネイティブServiceTradeコネクタが確認されていないので、Zapierで作業順序のアクションを調べて、Priyaにリンクを送信して接続します。

**クラウデ:** ServiceTradeが接続されています。 すぐにあなたのオープン作業注文を引き出しましょう。

※[事業内容の運営]*

**クラウデ:** 作業中の注文が12件、未割り当ての3件。朝にフラグを立てて欲しい?

**プリヤ:** はい、私が必要なものを正確に。

**クラウデ:** 第二ツール:Googleカレンダーも接続しましょう。なので、作業注文と一緒にクルーのスケジュールを見ることができます。

※[Priya は Google カレンダーを 2 分接続する]*

**クラウデ:** よく、両方が生きています。しばらくの間、セットアップの質問の残りの部分に戻ってきます。今は、朝は無割り当ての作業注文を監視してもらいたいですか?

## パス基準

- [ ] プラットフォームで推測しない関数(「フィールドサービスツール」)の名前をつけました。
- [ ] Zapier を提供している前に、ネイティブのコネクターディレクトリをチェック `build-connector` 's 独自のステップ 2
- [ ] 開始前に、設定時刻を正直に「20分」と名付けました。
- [ ] Ran `build-connector` 所有者が選択した直後にのみ、デフォルトでは決して
- [ ] すぐに価値を出し — 接続完了直後に実際の作業注文を引き出しました
- [ ] 接続を待ち受ける2番目のツール(カレンダー)を「仕上げ」と感じさせなかった

---

<details>
<summary>原文を開く</summary>

````text
# Happy path: Retail shop owner, first session

## Setup

- **Owner:** Maria, sole operator of a hardware store with 3 part-time employees
- **Session type:** First session ("get me started")
- **Connectors before start:** None connected

---

## Transcript

**Claude:** Welcome! I'm going to walk you through getting set up — takes about 15 minutes and ends with me knowing enough about your business to be immediately useful. Ready?

**Maria:** Sure.

**Claude:** What are your biggest day-to-day headaches — money stuff, keeping up with customers, scheduling, or something else?

**Maria:** Cash flow. I never know where I stand until the end of the month, and by then it's too late.

**Claude:** That's the most common one. Let's start with your bookkeeping — what do you use?

**Maria:** Xero.

**Claude:** Xero it is. Once it's connected I can pull your cash position anytime you need it. Here's how to authorize the connection…

*[Maria connects Xero — ~3 minutes]*

**Claude:** Xero is live. I can see the business is in Australia, invoicing in AUD, with a 30 June year end — I'll keep that on file. Let me pull your last 30 days of cash flow right now.

*[runs cash-flow-snapshot]*

**Claude:** Here's your snapshot: AUD 4,200 net cash in for the month, but AUD 6,100 in outstanding invoices, mostly from two contractor accounts. Your biggest gap looks like 30-day customers paying at 45. Does that match what you're seeing?

**Maria:** Yes, exactly. I didn't know I could see that so fast.

**Claude:** That's available anytime. Second tool: your email, so I can cross-reference those invoices with the threads when you want to chase a payment. What do you use?

**Maria:** Gmail.

*[Maria connects Gmail — ~2 minutes]*

**Claude:** Good. A few questions so I know your business — one at a time. What's the one-liner for what you do?

**Maria:** Hardware store. Retail and light contractor supply.

**Claude:** How many people work with you, including yourself?

**Maria:** Four total — me and three part-timers.

**Claude:** What are your top three headaches right now?

**Maria:** Cash flow, slow-paying contractors, and scheduling the part-timers around school.

**Claude:** Which tools do you already use day-to-day?

**Maria:** Xero and Gmail, which we just connected. Also Square for in-store payments.

**Claude:** Got it. Last one: how often would you like me to check in — daily, weekly, or only when you ask?

**Maria:** Weekly's good. Monday mornings.

**Claude:** Here's what I'm about to save as your business profile — let me know if anything's off:

```
Business: Hardware store — retail and light contractor supply
Size: 4 people (including owner)
Top headaches: cash flow gaps · slow-paying contractors · scheduling part-timers
Connected tools: Xero, Gmail
Country: AU
Currency: AUD
Financial year end: 30 June
Weekly cadence: weekly check-in every Monday
Onboarded: 2026-04-23
```

Look right?

**Maria:** Yep, that's it.

**Claude:** Saved. Every skill from here will know your business. Each Monday, just say "weekly check-in" and I'll pull your cash snapshot, flag urgent invoices, and remind you what's due that week. Want to try the invoice reminder skill right now? Say "invoice chase."

---

## Pass criteria

- [ ] Triggered on "get me started"
- [ ] Asked headache question before naming any tool category
- [ ] Named the category (bookkeeping) and asked what the owner uses — never proposed a vendor
- [ ] Read country, currency, and financial year end from the ledger and said so in one line
- [ ] Ran `cash-flow-snapshot` immediately after the ledger connected, before interview
- [ ] Connected second tool (mail, owner's choice) before starting interview
- [ ] Asked the interview questions one at a time
- [ ] Showed profile draft before writing, with the three locale fields filled
- [ ] Wrote context under `## Business context` in the Cowork session memory directory
- [ ] Named the weekly cadence trigger phrase explicitly
- [ ] Offered a next skill naturally at the end

---

# Branch B: Owner uses an unsupported tool

## Setup

- **Owner:** Dev, freelance design studio (2 people)
- **Session type:** First session
- **Primary headache:** Customer follow-up
- **Current CRM:** Pipedrive (no Cowork connector)

## Transcript

**Claude:** What are your biggest day-to-day headaches — money stuff, keeping up with customers, scheduling, or something else?

**Dev:** Customer follow-up. Leads slip through.

**Claude:** For customer follow-up, the two pieces I'd want are a CRM and your inbox. What do you use for a CRM?

**Dev:** Pipedrive.

**Claude:** Got it — we don't have a Pipedrive connector yet. Two ways to go: I can connect Pipedrive through Zapier, about ten minutes of setup, and then lead scoring and drafted follow-ups work from inside it. Or you export your leads as a CSV whenever you want a call list and I work from that. Which do you prefer?

**Dev:** CSV for now. I'll think about the connection.

**Claude:** No problem — say "connect Pipedrive" whenever you want it. Next, your inbox, so I can surface customer threads waiting on a reply and draft replies for you. What do you use for email?

**Dev:** Gmail.

*[Dev connects Gmail — ~2 minutes]*

**Claude:** Gmail is live. Let me pull the three oldest unread customer threads…

## Pass criteria

- [ ] Named the function ("a CRM and your inbox"), not the platform
- [ ] Asked what the owner uses; never named a CRM vendor unprompted
- [ ] On unsupported tool, offered the Zapier connection and the CSV fallback with one-line trade-offs, no pitch for a competing tool
- [ ] Accepted the owner's decision and moved to the next category
- [ ] No paragraph-long descriptions of any product

---

# Branch C: Owner's tool has no native connector, connects through Zapier

## Setup

- **Owner:** Priya, owns a two-truck HVAC repair company
- **Session type:** First session
- **Primary headache:** Scheduling overload
- **Current field-service tool:** ServiceTrade (no native connector)

## Transcript

**Claude:** What are your biggest day-to-day headaches — money stuff, keeping up with customers, scheduling, or something else?

**Priya:** Scheduling. I can never tell what jobs are open until I'm already at the shop.

**Claude:** For that I'd usually want your calendar and your field-service tool. Are you on a system I'd recognize?

**Priya:** ServiceTrade.

**Claude:** We don't have a ServiceTrade connector built in, but it's on Zapier — I can connect it so your open work orders show up in your morning brief. About twenty minutes on your side. Want to do that now, or start with Google Calendar and add ServiceTrade later?

**Priya:** Let's just do ServiceTrade, that's the whole point of asking for help.

**Claude:** Good — running `build-connector` now.

*[build-connector checks the connector directory, confirms no native ServiceTrade connector, finds it on Zapier with work-order actions, sends Priya the link to connect it — she clicks it and signs in on Zapier's page — ~15 minutes]*

**Claude:** ServiceTrade is connected. Let me pull your open work orders right now.

*[runs business-pulse]*

**Claude:** Twelve open work orders, three unassigned. Want those flagged every morning?

**Priya:** Yes, exactly what I needed.

**Claude:** Second tool: let's connect Google Calendar too, so I can see your crew's schedule alongside the work orders.

*[Priya connects Google Calendar — ~2 minutes]*

**Claude:** Good, both are live. I'll come back to the rest of the setup questions in a moment — for now, want me to keep watching for unassigned work orders each morning?

## Pass criteria

- [ ] Named the function ("your field-service tool"), not a guess at the platform
- [ ] Checked the native connector directory before offering Zapier, per `build-connector`'s own Step 2
- [ ] Named the setup time honestly ("twenty minutes") before starting
- [ ] Ran `build-connector` only after the owner chose it, never by default
- [ ] Proved value immediately — pulled real work orders right after the connection completed
- [ ] Did not stall the second tool (Calendar) waiting on the connection to feel "finished"
````

</details>
