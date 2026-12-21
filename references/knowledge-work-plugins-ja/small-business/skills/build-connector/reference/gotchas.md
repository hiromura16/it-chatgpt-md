# ゴッチャ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/build-connector/reference/gotchas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/build-connector/reference/gotchas.md`

# ゴッチャ

障害モード。これらのいくつかはセキュリティの問題であり、所有者はそれらについて考えていません。

---

## Gotcha: オーナーにパスワードを貼り付ける

**重要な理由** このスキルで最も深刻な失敗。会話のパスワードは、それが決してあることを意味しなかった場所でクレデンシャルであり、それは通常、統合のニーズよりもはるかに多くのアクセスを許可します。

### かまさ

``````text
ServiceTradeのログインとは何ですか?接続を設定します。
``````

### おすすめ

``````text
これは、ログインではなく、読み取り専用のAPIトークンが必要です。 下に1つを作成
設定 → API は、コネクターの設定で追加します。貼り付けはしません
詳細はこちら
``````

トークンとOAuthのみ。システムが何も提供していないがパスワードのauthを提供している場合、所有者はそれを回避するよりもその知識で決定するようにしましょう。

クレデンシャルタイプが何であれ、プラットフォーム独自のクレデンシャルストレージに入ったり、ファイルやプロンプト、URLに決して入らない。

---

## Gotcha: 専用の統合ユーザの代わりに、オーナー自身のログインを使用する

**重要な理由** 所有者の個人ログインに結び付けられたアクセスは、自分のアカウントからそれらをロックすることなく、後で再発することはできません。

### かまさ

オーナーのユーザー名とパスワード、または自分の個人的な OAuth セッションを使用して統合を接続します。なぜなら、アカウントは既にそれらの前に座っているからです。

### おすすめ

プラットフォームがサポートする場所、代わりに、コネクターの専用の統合ユーザー(またはスコープ付きトークン)を作成します。 所有者のログインに触れることなく、アクセスを後で再発できます。

---

## Gotcha: コネクターを作ったり、それが到達するものを言う前に

**重要な理由** 作成したコネクタが見えるか、作成される前に行うことがわからない所有者は、そう言っても意味的にはいえない。

### かまさ

最初に接続し、要求された場合だけスコープに言及します。

### おすすめ

``````text
Zapier接続は、Zapier内で接続されたServiceTradeが必要です
業務の注文や顧客を把握する。何も変更できない
請求を参照してください。

アプリ → ServiceTrade で Zapier に接続します。
ここにパスワードは貼り付けません。
``````

---

## Gotcha: ジョブニーズよりも多くのアクセスを要求する

**重要な理由** 記録のシステムへのアクセスを書き込み、所有者が逆にする方法や通知さえも持っていない損傷を行うことができるコネクタ。

### かまさ

最低限の作業よりもシンプルだから、フルアクセスをリクエストします。

### おすすめ

``````text
読み取り専用はこれに十分です。作業注文を見るだけです。後で
別の変更であり、承認ゲートを追加したい。
``````

何も作成される前に、平文で述べた範囲を絞り込みます。

---

## 五反田:チェックイン前の建物

**重要な理由** 既に存在していたものが、所有者が何も支払った時間です。

### かまさ

Zapier 接続を即座に作成し始めます。あるいは、悪意のある方は、ツールの REST API からカスタムコードを書くようにします。

### おすすめ

最初にClaudeコネクタディレクトリとMCPレジストリをチェックし、Zapierをスケジュールしたエクスポートを確認します。 結果報告を行い、ビルドはZapier接続で、手書きAPIコードではありません。

---

## Gotcha: 未踏のスコープ

**重要な理由** 「ERP」の定義はなく、プロジェクトや屋台、オーナーが全機能が動作しないと結論づける。

### かまさ

要件として「ERP」を接続してください。

### おすすめ

``````text
まずはどうしますか?もし「朝の営業注文を見る」としたら
簡単な「この午後のビルドが実現できる」。システム全体がより大きい
会話。
``````

ひとつのエンドポイントでブロック解除します。

---

## Gotcha: プランの層をチェックしない

**重要な理由** APIアクセスは、サブスクリプション層が高まるため頻繁にゲートされます。 所有者が使用できないAPIに対して構築することは、午後に浪費され、多くの場合起こります。

### かまさ

ドキュメントを読み、コネクターをビルドし、トークンエンドポイントが403を返すテスト時間で発見します。

### おすすめ

``````text
ビルド前の1つのこと: ServiceTradeは、Proと上記でAPIアクセスを割り当てます。
どのプランでしたらいいですか?
``````

---

## Gotcha: 信頼性をオーバーセルする

**重要な理由** 外部の統合ではなく、カスタムコネクタです。データを静止して階段を上がると、そのイメージが見えないというオーナーは調査しません。

### かまさ

``````text
すべてのセット — ServiceTrade が接続されています。
``````

### おすすめ

``````text
接続。この休憩方法を知る価値:
  - トークンは90日で期限が切れます。その前にフラグをつけます。
  - API を変更した場合、この作業は停止します。その側から警告はありません。
  - 作業注文がゼロで表示され、それが間違っていると、おそらくこれです。
    データの処理は行いません。
``````

第三線は重要なことです。 間違った答えを信頼するのではなく、所有者が失敗を認識するように教えます。

---

## Gotcha: サイレント障害

**重要な理由** 自信を持って間違った出力を生成しなくても作業を中止するコネクタ。朝の短いショーは、オープンな作業命令と所有者が信じるわけではありません。

### かまさ

fetch が失敗したときに空の結果を返します。

### おすすめ

「カルドがフェッチしない」と第二面から「レコードなし」を区別:

``````text
作業順序:利用できなくなった — ServiceTrade は、auth エラーを返します。 これは
コネクターの問題、空のキューではありません。
``````

スケジュールされたエクスポートについては、ファイルの年齢を確認してください。 予想される間隔よりも古い場合は、そう言います。

---

## Gotcha: 承認ゲート無しの書込みコネクタ

**重要な理由** 記録の不備のシステムを変更できるコネクタは、数週間の誰も通知を傷つけない可能性があります。

### かまさ

オーナーが要求したので、ゲートなしで書き込みアクセスをビルドします。

### おすすめ

書き込みはゲートされ、ゲートの状態が変化します。

``````text
今回はWO-4471を完成し、今日の最終日をセットする。
確認する
``````

オーナーが要求したことを問わないと、これは好みではありません。

---

## Gotcha: 驚きのZapier法案

**重要な理由** タスクごとのZapierの請求書。USD 70の月額料金を発見した所有者は、統合を非難し、彼らは正しいです。

### かまさ

Zapier接続をビルドし、コストについて何も言及しません。

### おすすめ

``````text
これはZapierを介して実行されます。つまり、あなたのボリュームで一日40のタスクを処理します。
彼らのUSD 30の層。 それは価値があるかどうか良い、しかし最初に知る価値があります。
``````

---

## Gotcha: 退屈な上にある賢いものを選ぶ

**重要な理由** 所有者は何かをデバッグすることはできません。11月に分割する賢い統合は、決してしない鈍いものよりも悪くなります。

### かまさ

週単位のエクスポートよりも自動であるため、画面レベルの回避策を構築します。

### おすすめ

``````text
自分のウェブインターフェイスを運転することでこれを自動化できるのですが、いつでもブレイクする
このページを変更して、警告がなかった。

週に一度CSVをエクスポートできますか? 少しずつ、次の作業をします。
年 年 年
``````

マニュアルステップを修復することは、多くの場合、正しい呼び出しであり、所有者は誰がどのかを語っていることを尊敬しています。

---

<details>
<summary>原文を開く</summary>

````text
# Gotchas

Failure modes. Several of these are security issues, and the owner will not be thinking about any of them.

---

## Gotcha: asking the owner to paste a password

**Why it matters:** The most serious failure in this skill. A password in a conversation is a credential in a place it was never meant to be, and it usually grants far more access than the integration needs.

### Bad

```
What's your ServiceTrade login? I'll set up the connection.
```

### Good

```
This needs a read-only API token, not your login. Create one under
Settings → API, then add it through the connector settings — don't paste it
here.
```

Tokens and OAuth only. If a system offers nothing but password auth, say so and let the owner decide with that knowledge rather than working around it.

Whatever the credential type, it goes into the platform's own credential storage — never into a file, a prompt, or a URL.

---

## Gotcha: using the owner's own login instead of a dedicated integration user

**Why it matters:** Access tied to the owner's personal login can't be revoked later without locking them out of their own account.

### Bad

Connect the integration using the owner's own username and password, or their personal OAuth session, because it's the account already sitting in front of them.

### Good

Where the platform supports it, create a dedicated integration user (or a scoped token tied to one) for the connector instead. Access can be revoked later without touching the owner's own login.

---

## Gotcha: creating a connector before saying what it reaches

**Why it matters:** An owner who doesn't know what a connector can see or do before it's created can't meaningfully say yes to it.

### Bad

Connect first, mention the scope only if asked.

### Good

```
The Zapier connection needs ServiceTrade connected inside your Zapier
account. It'll see work orders and customers. It can't change anything or
see billing.

Connect it in Zapier under Apps → ServiceTrade — sign in there directly,
don't paste any password here.
```

---

## Gotcha: requesting more access than the job needs

**Why it matters:** A connector with write access to the system of record can do damage the owner has no way to reverse or even notice.

### Bad

Request full access because it is simpler than working out the minimum.

### Good

```
Read-only is enough for this — it only needs to see work orders. If you later
want it creating them, that's a separate change and I'd add approval gates.
```

Narrow scope, stated in plain terms, before anything is created.

---

## Gotcha: building before checking

**Why it matters:** An hour spent building something that already existed is an hour the owner paid for nothing.

### Bad

Start creating a Zapier connection immediately — or worse, start writing custom code against the tool's REST API.

### Good

Check the Claude connector directory and MCP registry first, then Zapier, then scheduled exports. Report the finding, then build — and the build is the Zapier connection, never hand-written API code.

---

## Gotcha: an unbounded scope

**Why it matters:** "Connect my ERP" has no definition of done. It becomes a project, stalls, and the owner concludes the whole capability doesn't work.

### Bad

Accept "connect my ERP" as the requirement.

### Good

```
What would you do with it first? If it's "see open work orders in my morning
brief," that's buildable this afternoon. The whole system is a bigger
conversation.
```

Start with one endpoint that unblocks one thing.

---

## Gotcha: not checking the plan tier

**Why it matters:** API access is frequently gated to higher subscription tiers. Building against an API the owner cannot use is a wasted afternoon, and it happens often.

### Bad

Read the docs, build the connector, discover at test time that the token endpoint returns 403.

### Good

```
One thing before I build: ServiceTrade puts API access on Pro and above.
Which plan are you on?
```

---

## Gotcha: overselling reliability

**Why it matters:** A custom connector is not a first-party integration. An owner who thinks it is will not investigate when their data quietly goes stale.

### Bad

```
All set — ServiceTrade is connected.
```

### Good

```
Connected. Worth knowing how this breaks:
  - The token expires in 90 days. I'll flag it before then.
  - If they change their API, this stops working. No warning from their side.
  - If work orders ever show as zero and that seems wrong, it's probably this,
    not your data.
```

The third line is the important one. It teaches the owner to recognize the failure instead of trusting a wrong answer.

---

## Gotcha: silent failure

**Why it matters:** A connector that stops working without saying so produces confidently wrong output. The morning brief shows no open work orders and the owner believes it.

### Bad

Return an empty result when the fetch fails.

### Good

Distinguish "no records" from "could not fetch," and surface the second:

```
Work orders: unavailable — ServiceTrade returned an auth error. This is a
connector problem, not an empty queue.
```

For scheduled exports, check the file's age. If it is older than the expected interval, say so.

---

## Gotcha: a write connector with no approval gate

**Why it matters:** A connector that can modify the system of record unattended can do damage nobody notices for weeks.

### Bad

Build write access because the owner asked for it, with no gate.

### Good

Every write is gated, and the gate states what will change:

```
This would mark WO-4471 complete and set the close date to today.
Confirm?
```

This holds regardless of what the owner requested. It is not a preference.

---

## Gotcha: a surprise Zapier bill

**Why it matters:** Zapier bills per task. An owner who discovers a USD 70 monthly charge blames the integration, and they are right to.

### Bad

Build the Zapier connection, mention nothing about cost.

### Good

```
This runs through Zapier — about 40 tasks a day at your volume, which is
their USD 30 tier. Fine if it's worth it, but worth knowing first.
```

---

## Gotcha: choosing clever over boring

**Why it matters:** The owner cannot debug anything. A clever integration that breaks in November is worse than a dull one that never does.

### Bad

Build a screen-level workaround because it is more automatic than a weekly export.

### Good

```
I could automate this by driving their web interface, but it'd break any time
they change the page and you'd get no warning.

Can you export the CSV once a week instead? Less clever, still working next
year.
```

Recommending the manual step is often the right call, and owners respect being told which is which.
````

</details>
