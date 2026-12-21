# スキルの作者

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/build-agent/reference/skill_authoring.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/build-agent/reference/skill_authoring.md`

# スキルの作者

ビルドされたスキルは、このプラグインの他のすべてのように動作するように従わなければならない構造。

---

## 形状:

``````text
スキル/ `<name>`
  SKILL.md 必須 — フロントマッターと数段
  リファレンス/オプション — 要求にロードする詳細
    `<topic>` .mdの
``````

No `tests/` ディレクトリ。このプラグインは使用せず、存在しないリンクが壊れている参照です。

---

## フロントマッター

``````text
---
name: <matches the folder exactly — lowercase, hyphens, no underscores>
description: >
  <What it does, then when to trigger it. Third person. One paragraph.>
allowed-tools: Read, WebFetch
---
``````

`allowed-tools` ツールを事前承認する。新しいツールは付与されません。スキルのステップが使用しているものだけを宣言します。 `Read, WebFetch` ファイルの読み込みとページをフェッチするスキルをカバーしています。 [`Bash` をシェルコマンドを実行しないスキルに追加しないでください。

これらのフィールドのみが安全です: `name` , `description` , `allowed-tools` , `license` , `metadata` , `compatibility` , `version` . それ以外の危険は、パーサーを拒否します。

**2つのパターンは、コワークのYAMLパーサを破ります。** 両方を避ける:

- 正方形ブラケットとパイプの両方を含む説明。代わりに、偽物の使用を書きます。
- 太字な組込みプレースホルダー — 四角形の単語の周りに二重のアスタリスク — 特にフェンスされたコードブロック内。代わりにプレースホルダー用のプレーンアングルブラケットを使用してください。

---

## 説明はトリガーです

スキルが火を発するかどうかを決める唯一のことです。その人は、体内で何かを正しく取ります。

それは両方半分を必要とします:

- **何ができるのか** — コンクリート、三人目
- **トリガーするタイミング** — オーナーが使う実際のフレーズ

所有者の本当の言葉を使用してください。 「キャリアファイル」と言えば、説明はキャリアファイルです。 一般的なフレーズとは、所有者がタスクを手作業で実行している間、スキルが未使用に座っていることを意味します。

過度な苦難に向けるリーン。1つの文を要さないと火を発するスキル。昼過ぎの所有者に負担をかけたときに静かに滞在するスキルは、そのすべてが機能しないと結論づけています。

``````text
悪い: 手数料データを交換します。

グッド:月間キャリアコミッションファイルを、どのものから予約したかにマッチします
      CRMは、より多くのUSD 5で何かをフラグし、追跡メールをドラフト
      キャリアごとに。所有者が手数料、キャリアを言及するときに使用してください
      ファイルが、彼らが借りたものを再確認するか、または月文を言う
      に来た。
``````

---

## ボディ構造

数値化された手順、プラグインの残りの部分に一致:

``````text
# <Skill Name>

<One or two lines on what this is for and why it matters.>

## ステップ1 - `<verb phrase>`

<What to do. Explain why where the reason isn't obvious.>

## ステップ2 - `<verb phrase>`

...

## 何をすべきか

- **<The mistake>** — `<why it matters>`

## 参照ファイル

- `reference/<file>.md` — <what's in it and when to read it>
``````

約125行。 必要なときにのみ読み込まれる`reference/`に詳細が入ります。

**推論を記述する。** 「常にXをチェック」と書かれたスキルは、文字通り続いてエッジケースにブレイクします。 言うのは「Xをチェックする」ということで、状況が若干異なるときに感激的に処理されます。

---

## 承認ゲートが所属する場所

何かをゲート:

- **送信する** — 電子メール、メッセージ、請求書、第三者が確認する
- **おすすめ** — 注文、支払い、広告予算
- **出版者** — 投稿、リスト、公開コンテンツ
- **削除または上書き** — 回復できないもの
- **コミット** — 日程、価格、範囲

読み出し、計算、ドラフト、または内部ファイルの作成をゲートしないでください。

ゲートは、要求する前に起こることを示します。

``````text
良い: 6 つの追跡の電子メール、キャリアごとの 1 つは、discrepancies の USD 2,340 を合計します、
      アドレスから送信してください。

悪い: 続行する準備は?
``````

悪いバージョンは、所有者に彼らが見えないものを承認するように要求します。 それは同意しない、それはゴム製のスタンプであり、最初に、プラグイン内のすべてのゲートを信頼停止する問題が間違っています。

**スキルの3～5ゲートは健康です。** ニンは、タスクを手作業でやり直すことよりも悪くなっていることを意味します。

---

## フォールバックは必須です

あらゆるスキルはゼロコネクターで動作します。これは、ハードデザイン要件であり、見栄えのないものです。このオーディエンスは、他のものに対してあまりにも多くのツールスプロールを持っています。

フォールバックは通常、次の1つです。

- CSV または XLSX をアップロードする
- テキストを貼り付ける
- 電子メールの転送
- Webリサーチ
- 所有者が手動で送信するためにファイルを生成

つまり、黙って言うよりも、無数に表現する:

``````text
キャリアポータルのコネクターは不要。月次メールを転送
残りは同じ出力で、もう1つのステップをします。
``````

---

## ビルドされたスキルが継承するルール

**決して数を発明しません。** データの欠損は、名前で欠落しています。所有者はこれらの出力を銀行や会計士に転送します。

**オーナーの語彙に書いてください。** 会計・マーケティング登録は行いません。

**エスケープハッチと、ひとつの好まれたパス。** 3つのオプションは提供しないでください。

**特定のレコード名をつけて下さい。** 「一部矛盾」は利用できません。 「Continentalファイルで412ドル、34行」は有効です。

**オーナーの声にマッチして、それらをドラフトするとき。** ビルドしたスキルが所有者の名前に何かを草案化した場合 — メール、投稿、返信、手紙 — そのドラフトステップは、最初に読む必要があります。 [共有ボイスプロファイル](../../../shared/voice-profile.md) SKILL.md から2レベルのアップパスとして書かれています `shared/voice-profile.md` 。 そのファイルのリーダーテーブルに新しいスキルを追加して、所有者がどこにいても保持されるように修正します。

---

## 会員登録

スキルを`smb-router`に「ルーティングテーブルをトリガーで追加して、実際に使用している所有者と必要なコネクタをフレーズにします。 ルーターは、必要なコネクターが接続されていないスキルにルートを拒否し、そのフィールドの問題が起こります。

再帰すればスケジュールを提供。スケジューリングは「私が実行できるスキル」を「私には起こらない何か」に変えるものです。

---

<details>
<summary>原文を開く</summary>

````text
# Skill Authoring

The structure a built skill has to follow to work like everything else in this plugin.

---

## Shape

```
skills/<name>/
  SKILL.md              required — frontmatter plus numbered steps
  reference/            optional — detail that loads on demand
    <topic>.md
```

No `tests/` directory. This plugin doesn't use them, and a link to one that doesn't exist is a broken reference.

---

## Frontmatter

```yaml
---
name: <matches the folder exactly — lowercase, hyphens, no underscores>
description: >
  <What it does, then when to trigger it. Third person. One paragraph.>
allowed-tools: Read, WebFetch
---
```

`allowed-tools` pre-approves tools; it does not grant new ones. Declare only what the skill's steps use — `Read, WebFetch` covers a skill that reads files and fetches pages. Never add `Bash` to a skill that does not run a shell command.

Only these fields are safe: `name`, `description`, `allowed-tools`, `license`, `metadata`, `compatibility`, `version`. Anything else risks the parser rejecting it.

**Two patterns break Cowork's YAML parser.** Avoid both:

- A description containing both square brackets and pipes. Write usage in prose instead.
- A bold-wrapped placeholder — double asterisks around a square-bracketed word — especially inside a fenced code block. Use plain angle brackets for placeholders instead.

---

## The description is the trigger

This is the only thing that decides whether the skill fires. Getting it right matters more than anything in the body.

It needs both halves:

- **What it does** — concrete, third person
- **When to trigger** — the actual phrases the owner uses

Use the owner's real words. If they say "the carrier file," the description says carrier file. Generic phrasing means the skill sits there unused while the owner does the task by hand.

Lean toward over-triggering. A skill that fires when it wasn't needed costs one sentence. A skill that stays silent when it was needed costs the owner their afternoon, and they conclude the whole thing doesn't work.

```
Bad:  Reconciles commission data.

Good: Matches the monthly carrier commission file against what's booked in
      the CRM, flags anything off by more than USD 5, and drafts a chase email
      per carrier. Use whenever the owner mentions commissions, the carrier
      file, reconciling what they're owed, or says the monthly statement
      came in.
```

---

## Body structure

Numbered steps, matching the rest of the plugin:

```markdown
# <Skill Name>

<One or two lines on what this is for and why it matters.>

## Step 1 — <verb phrase>

<What to do. Explain why where the reason isn't obvious.>

## Step 2 — <verb phrase>

...

## What not to do

- **<The mistake>** — <why it matters>

## Reference files

- `reference/<file>.md` — <what's in it and when to read it>
```

Under about 125 lines. Detail goes into `reference/`, which loads only when needed.

**Explain the reasoning.** A skill that says "always check X" gets followed literally and breaks on the edge case. One that says "check X, because Y happens otherwise" gets handled sensibly when the situation is slightly different.

---

## Where approval gates belong

Gate anything that:

- **Sends** — email, message, invoice, anything a third party sees
- **Spends** — orders, payments, ad budget
- **Publishes** — posts, listings, public content
- **Deletes or overwrites** — anything not recoverable
- **Commits** — dates, prices, scope

Do not gate reading, computing, drafting, or internal file creation.

A gate states what will happen before asking:

```
Good: 6 chase emails, one per carrier, totaling USD 2,340 in discrepancies,
      from your address. Send them?

Bad:  Ready to proceed?
```

The bad version asks the owner to approve something they can't see. That is not consent, it is a rubber stamp, and the first time it goes wrong they stop trusting every gate in the plugin.

**Three to five gates in a skill is healthy.** Nine means it is worse than doing the task by hand.

---

## The fallback is mandatory

Every skill works with zero connectors. This is a hard design requirement, not a nice-to-have — this audience has too much tool sprawl for anything else.

The fallback is usually one of:

- Upload a CSV or XLSX
- Paste the text
- Forward the email
- Web research
- Produce files for the owner to send manually

State it plainly rather than apologetically:

```
No connector for your carrier portal. Forward me the monthly statement email
and I'll do the rest — same output, one extra step for you.
```

---

## Rules every built skill inherits

**Never invent a number.** Missing data is reported as missing, by name. Owners forward these outputs to banks and accountants.

**Write in the owner's vocabulary.** Not accounting or marketing register.

**One preferred path, plus an escape hatch.** Do not offer three options.

**Name the specific record.** "Some discrepancies" is unusable. "USD 412 on the Continental file, line 34" is actionable.

**Match the owner's voice when drafting for them.** If the built skill drafts anything in the owner's name — email, post, reply, letter — its draft step must read [the shared voice profile](../../../shared/voice-profile.md) first, written from a SKILL.md as the two-levels-up path to `shared/voice-profile.md`. Add the new skill to that file's reader table so a correction the owner makes once holds everywhere.

---

## Registering it

Add the skill to `smb-router`'s routing table with the trigger phrases the owner actually uses, and any connector it requires. The router refuses to route to a skill whose required connector isn't connected, so that field matters.

Then offer a schedule if it recurs. Scheduling is what turns "a skill I could run" into "something that happens without me."
````

</details>
