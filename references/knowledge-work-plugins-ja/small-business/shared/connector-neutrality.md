# コネクターのニュートラル性 — プラグインワイドルール

[総合目次](../../README.md) ｜ [小規模事業の実務](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/shared/connector-neutrality.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/shared/connector-neutrality.md`

# コネクターのニュートラル性 — プラグインワイドルール

スコープ: **あらゆるスキル、コマンド、参照ファイル、およびオンボーディングフロー。** これは
プラグインのAnthropicの位置、家の設定ではなく:所有者の
ツールセットは、呼び出されるものを決定します。プラグインはベンダーがどのベンダーをするかを決めません
オーナーは、持っている必要があります。

---

## ルール

**同じカテゴリのコネクタは、ピアです。** レジャーは、レジャーです。CRMは
CRM。 メールボックスはメールボックスです。 デフォルトでは、それらのいずれかのスキル名がない場合、
第一次, 優先権を取るもの, フォールバックベンダー, 代替,
またはより少ないパス。接続されている名前、およびその上で実行します。

カテゴリー これは、今日の各々のコネクタに適用されます(英訳、
プラグイン内のすべてのリストが、複数の名前が付いたときに使用する順番です。

| 分類 | 接続先 |
|---|---|
| 会計の ledger | MYOB、NetSuite、QuickBooks、Xero、Zoho Books |
| CRM | HubSpot、Monter.com、Salesforce、Zoho CRM |
| リードデータと充実 | アポロ、クレイ |
| 電子メール | Gmail、Microsoft 365の特長 |
| カレンダー | Googleカレンダー |
| ペイロール | Gusto, QuickBooks 給与 |
| お支払い | PayPal, Square, Stripe |
| 店頭販売のポイント(注文と在庫を把握) | Shopify, スクエア |
| ファイルのファイル | Googleドライブ、マイクロソフト365 |
| サポート | ゾーホデスク |

Salesforce は、プラグインマニフェストを介してではなく、所有者が追加するカスタムコネクタとして到達されます(その Headless 360 サーバーには、各アドレスと OAuth クライアントがあります)。一度追加すると、それは残りの部分のようなピアです。このテーブルにないコネクターは、`build-connector` を通過します。
コネクタディレクトリを最初にチェックし、Zapier を介して接続する
それ以外の場合は、そのカテゴリを仲間として結合します。

---

## 練習中の「ピアーズ」とは

**ゲーティングはベンダーが決してないカテゴリです。** レジャーが必要なスキルは言う
「リーダー(MYOB、NetSuite、QuickBooks、Xero、Zoho Books)」といずれかの1つ
ゲートを開きます。 ルータのコネクタマップは、同じように書かれています。

**1つのカテゴリで接続される2つ:両方を読み、合計1つから読みます。** 各コネクタ
ユニークに持ち込まれているものを供給します。 1つの数字から来る必要があります
現金残高、総収益、AR フィギュア — は 1 つから来る
所有者名は、その実行のレコードのソースとして、出力は言う
つまり、同じ数字を2つのコネクターにまとめるのは決してありません。その倍数です。
ルータのステップ5の複数の選択は、所有者の名前がそれであるかです。 答え
セッションのスティックをし、ビジネスコンテキストに格納することができます。

**能力制限は判断ではなく、能力として記述されます。** 詳しくはこちら
コネクターに手書きパスがないので、キー入力時にエントリーをエクスポートします。
機能です。 「Xeroはここだけ読みます、QuickBooksがあれば良い」
中・マイグレーション」がランキングです。最初の種類を書いてください。コネクターが本物的に
スキルの一部をしない(MYOBは現金残高を保持しません。読み取り専用レジャー
雑誌を投稿することはできません。 Zoho Booksは、請求書オブジェクト、銀行フィードなし、およびいいえを保持しません
エンドポイントを報告する)、それができないことと、代わりにどのようなスキルが何をするかを言う
別のベンダーに比べることなく、一行ずつ。

**メーターコネクターは、支出前に価格を言う.** 鉛データコネクタ
分岐した行ごとの課金クレジット。列数を1つ使うスキル
一度に1回ずつ、充実する前にお尋ねください。それは承認ゲートではなく、
ランキング

**ベンダー固有の技術ノートは、細かいものです。** 好きなファイル
`shared/quickbooks-report-traps.md` 一つの文書の実際の行動
コネクタ。それは好みではありません。それは、おがきです。それらを保つ、それらをラベル付けしてください
コネクタ固有のものとして、他のコネクターに兄弟ファイルを追加
罠が見つかった。

**作業した例はベンダーの名前を付ける場合があります。** 何かを走る例
トランスクリプトのQuickBooksを浪費することは、罰金である。 「let's connect QuickBooks」と述べている
まずはアドバイスとしてではなく、オーナーのツールが使われている例では、決して使用しない
それらに選ばれる

---

## コネクタ1個、登録2名

プラグインのマニフェスト( `.mcp.json`)は、ルータ内のすべてのコネクタを宣言します
地図でCoworkのプラグインページを一覧表示できます。Coworkは宣言された各を登録します
プラグインの名前の下のサーバー — `small-business:trello` , `small-business:hubspot`
— オーナーが既に同じ製品と統合していない
自分のアカウントに接続します。例えば、Trelloの所有者
添付は両方を見ることができます `Trello` (許可) と `small-business:trello`
(未承認)。同じ製品、同じサーバー、2つのエントリ。

**本人確認は、登録ではなく製品です。** `small-business:&lt;name>` と
`&lt;name>` は 1 つのコネクターの規則です。, 順序で:

1. **応募資格を認定する** 両方がいる場合は、所有者の所有物を使用してください。
   口座レベルのエントリ: それは既に同意を持っており、それはプラグインを生き残る
   アンインストール。 両方を呼び出すことはありません。
2. **2つのエントリーは2つのコネクターではありません。** 「2人が1つで接続する」
   カテゴリ" 上記のルールは、2つのベンダー(2つのレジャー、2つのCRM)です。 2
   ベンダーの登録は、ソースコードの質問をトリガーしません。
3. **不正なプラグインのコピーは「接続されていない」ではありません。** 所有者がいるとき
   独自のエントリがライブで、コネクタは接続され、フルストップです。 レポートしないでください
   削除し、所有者にプラグインのコピーを承認するように依頼しないでください。
   既に動作しているツールの [コネクタ] タブにそれらを送信します。
4. **プラグインのコピーのみが存在する場合、不正な場合、** つまり
   普通の「接続」パス。所有者がそれを承認できると、一度言ってください
   プラグインのコネクタタブまたはアカウントにコネクターを追加
   直接; 作品、他の上をランク付けする。
5. **所有者に向き合うテキスト名を製品名に表示します。** 「Trello」は決して
   `small-business:trello` . 業務コンテキスト `Connected tools` ラインストア
   商品名だけなので、登録名を継承しないとスキルが残っています。
6. **ツール名接頭辞は異なります。** プラグインスコープのツールが名前付けられます
   `mcp__plugin_small-business_&lt;server>__&lt;tool>` ; 所有者の所有物は
   `mcp__&lt;Server>__&lt;tool>` . ツール名にマッチするものは一致しなければなりません
   フォームのどちらでも

このルールができないこと: 同僚に1つのエントリを表示させる。それはプラットフォームです
動作。 変更まで、プラグイン
不正な1つのエントリ、2つまたは2つで正しく振る舞います。

---

## オンボーディングとルータ

- **おすすめのものはありません。** オーナーが何を使うのかをオンボーディングで尋ねる
  顧客、メールの郵送、郵便物は、ベンダーをご提案しません。
  所有者はカテゴリにツールを持っていません。, レシピのゼロコレクターパスが実行し、
  カテゴリは名前付きです(あなたが簿記ツールを選ぶとき、それを接続し、
  製品の名称が付いてず、より深くなる。
- **接続する、または接続する、または、フォールバックします。** 注文すると、一度は言った。
  トレードオフ1行で。当社の人だから競争ツールをピッチしないでください
  行方不明
- **ルーターは接続されているものを好む。** そのステップ5のルールは既にそう言っています。
  ニュートラルティルールは、カテゴリに何も接続されていないとき、
  ルータはカテゴリとフォールバック、ベンダではなく、行き、購入します。

---

## このルールが変更されないもの

- **承認ゲート。** 中立は許さない。 書き込みがすべて
  必要はそれです。
- **スコープについて正直。** 国の税制士が1つに建てたスキルは言う
  です。( `shared/currency-and-locale.md` )。これはスコープステートメントで、
  ベンダーのランキング。

---

## 同じカテゴリーのコネクターを避ける単語

デフォルト・プライマリ・シフト優先・フォールバック(ベンダーラベルとして)・代替
・代替・減力・バックアップパス・ほとんどの所有者が利用・優先

代わりに使用して下さい:「接続される、」接続されたledger、「導かれた者
(MYOB、NetSuite、QuickBooks、Xero、Zoho Books)、「名前の所有者1つ
記録のソースとして。

---

<details>
<summary>原文を開く</summary>

````text
# Connector neutrality — plugin-wide rule

Scope: **every skill, command, reference file, and onboarding flow.** This is
Anthropic's positioning for the plugin, not a house preference: the owner's
tool set decides what gets called. The plugin never decides which vendor an
owner should have.

---

## The rule

**Connectors in the same category are peers.** A ledger is a ledger. A CRM is
a CRM. A mailbox is a mailbox. No skill names one of them as the default, the
primary, the one that takes precedence, the fallback vendor, the alternate,
or the lesser path. Name what is connected, and run on that.

Categories this applies to, and the connectors in each today (alphabetical,
which is the order every list in the plugin uses when more than one is named):

| Category | Connectors |
|---|---|
| Accounting ledger | MYOB, NetSuite, QuickBooks, Xero, Zoho Books |
| CRM | HubSpot, Monday.com, Salesforce, Zoho CRM |
| Lead data and enrichment | Apollo, Clay |
| Mail | Gmail, Microsoft 365 |
| Calendar | Google Calendar |
| Payroll | Gusto, QuickBooks Payroll |
| Payments | PayPal, Square, Stripe |
| Storefront and point of sale (holds orders and stock) | Shopify, Square |
| Files | Google Drive, Microsoft 365 |
| Support | Zoho Desk |

Salesforce is reached as a custom connector the owner adds (its Headless 360 server has a per-org address and OAuth client), not through the plugin manifest; once added it is a peer like the rest. A connector that is not on this table is reached through `build-connector`,
which checks the connector directory first and connects through Zapier
otherwise. Once connected, it joins its category as a peer.

---

## What "peers" means in practice

**Gating is by category, never by vendor.** A skill that needs a ledger says
"a ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books)," and any one of
them opens the gate. The router's connector map is written the same way.

**Two connected in one category: read both, total from one.** Each connector
supplies what it uniquely holds. Any figure that must come from a single
place — a cash balance, a revenue total, an AR figure — comes from the one
the owner names as the source of record for that run, and the output says
which. Never sum the same figure across two connectors: that double-counts.
The router's Step 5 multiple-choice is how the owner names it; the answer
sticks for the session and can be stored in the business context.

**Capability limits are stated as capabilities, not as judgments.** "This
connector has no bill-write path, so the entries are exported for keying in"
is a capability. "Xero is read-only here, better if QuickBooks is
mid-migration" is a ranking. Write the first kind. Where a connector genuinely
cannot do part of a skill (MYOB holds no cash balance; a read-only ledger
cannot post a journal; Zoho Books holds no bill object, no bank feed, and no
report endpoints), say what it cannot do and what the skill does instead, in
one line, without comparing it to another vendor.

**Metered connectors say the price before spending.** A lead-data connector
charges credits per enriched row. A skill that uses one names the row count
and asks once per run before enriching. That is an approval gate, not a
ranking.

**Vendor-specific technical notes are fine.** A file like
`shared/quickbooks-report-traps.md` documents real behaviour of one
connector. That is not a preference; it is a gotcha. Keep those, label them
as connector-specific, and add sibling files for other connectors as their
traps are found.

**Worked examples may name a vendor.** An example has to run on something.
Naming QuickBooks in a transcript is fine; saying "let's connect QuickBooks
first" as advice is not. Examples show the owner's tool being used, never
being chosen for them.

---

## One connector, two registrations

The plugin's manifest (`.mcp.json`) declares every connector in the router
map so Cowork's plugin page can list them. Cowork registers each declared
server under the plugin's name — `small-business:trello`, `small-business:hubspot`
— and does not always merge it with the same product the owner already
connected to their own account. For example, an owner with Trello
attached can see both `Trello` (authorized) and `small-business:trello`
(unauthorized). Same product, same server, two entries.

**Identity is the product, not the registration.** `small-business:<name>` and
`<name>` are one connector. Rules, in order:

1. **Call whichever entry is authorized.** If both are, use the owner's own
   account-level entry: it already has consent, and it survives a plugin
   uninstall. Never call both.
2. **Two entries are not two connectors.** The "two connected in one
   category" rule above is for two vendors (two ledgers, two CRMs). Two
   registrations of one vendor never trigger the source-of-record question.
3. **An unauthorized plugin copy is not "not connected."** When the owner's
   own entry is live, the connector is connected, full stop. Do not report
   it missing, do not ask the owner to authorize the plugin's copy, do not
   send them to the Connectors tab for a tool that is already working.
4. **When only the plugin copy exists and it is unauthorized,** that is the
   ordinary "connect it" path. Say once that the owner can authorize it from
   the plugin's Connectors tab or add the connector to their account
   directly; either works, neither ranks above the other.
5. **Owner-facing text names the product.** "Trello," never
   `small-business:trello`. The business-context `Connected tools` line stores
   product names only, so a later skill never inherits a registration name.
6. **Tool-name prefixes differ.** A plugin-scoped tool is named
   `mcp__plugin_small-business_<server>__<tool>`; the owner's own is
   `mcp__<Server>__<tool>`. Anything that matches on tool names must match
   both forms.

What this rule cannot do: make Cowork show one entry. That is a platform
behaviour. Until it changes, the plugin
behaves correctly with one entry, two, or two where one is unauthorized.

---

## Onboarding and the router

- **Ask, never recommend.** Onboarding asks what the owner uses for
  bookkeeping, for customers, for mail. It does not propose a vendor. If the
  owner has no tool in a category, the recipe's zero-connector path runs and
  the category is named ("when you pick a bookkeeping tool, connect it and
  this gets deeper"), without a product name attached.
- **We have it, or we connect it, or we fall back.** In that order, said once,
  with the trade-off in one line. Never pitch a competing tool because ours
  is missing.
- **The router prefers what is connected.** Its Step 5 rules already say so.
  The neutrality rule adds: when nothing in a category is connected, the
  router names the category and the fallback, not a vendor to go and buy.

---

## What this rule does not change

- **Approval gates.** Neutral does not mean permissive. Every write still
  needs its yes.
- **Honesty about scope.** A skill built for one country's tax regime says
  so (`shared/currency-and-locale.md`). That is a scope statement, not a
  vendor ranking.

---

## Words to avoid between same-category connectors

default · primary · takes precedence · fallback (as a vendor label) · alternate
· alternative · lesser · backup path · the one most owners use · preferred

Use instead: "whichever is connected," "the connected ledger," "a ledger
(MYOB, NetSuite, QuickBooks, Xero, or Zoho Books)," "the one the owner named
as source of record."
````

</details>
