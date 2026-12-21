# エージェントを作成する

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/build-agent/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/build-agent/SKILL.md`

## 定義情報

- 登録名　`build-agent`
用途
  所有者が名前付きに手作業を続け、再使用可能なスキルをオンにします
  名前でトリガーしたり、スケジュールを置きます。一度にそれらを時計するか、または聞いてください
  それらにそれを記述するために、何が変化するか、そして固定する滞在を働かせて下さい、書きます
  適切な場所にある承認チェックポイントでスキルを習得し、それを登録します。
  ルーター、チームと共有します。これはビジネスがワークフローを取得する方法です
  誰がそれらを出荷しません。 所有者が何かを説明するとき、このを使用してください
  彼らが望む反復は、自動だった - 「私はこれを行う」などのフレーズを含む
  毎週、「これを行う方法を記憶できる」 「このことをできるだけにしよう
  「エージェントをビルド」と「これを自動化する」を尋ねます。
  ワークフロー、"私は毎週月曜日にこれを実現したい"。
  自動化を求めることなく、ルーチンを記述します。


# エージェントの構築

オーナーが毎週、名前で尋ねる何かに何かを回します。

これは、すべての業界のワークフローを出荷するプラグインを維持することです。 カタログは、無菌業者の許可ルーチンまたは保険代理店のキャリアコミッションの調整をカバーすることはできません。 それらの所有者はそれらを構築することができます。

## ステップ1 — 起こることを見るか、説明する聞いてください

スタートポイントは2点、先頭がもっと良くなる。

**ベスト: 彼らはただこの会話でそれをした。** 所有者があなたとタスクを歩いた場合 — ファイルを取り、決定を下さった場合は、そのトランスクリプトが仕様である2回修正しました。 それらを再解釈するのではなく、それを抽出します。 彼らが作った修正は最も貴重な部分です。なぜなら、彼らは所有者が状態に考えたことがないと判断を符号化しているためです。

**それ以外の場合: それを記述します。** 彼らがそれをした最後の時間を通過するためにそれらを尋ねます, 具体的に. 実際の特異は、抽象的な説明を毎回打つ — 「先週火曜日私はキャリアファイルを引っ張りました, 我々は予約したものと一致しました, そして6つの矛盾を追いました」より多くのあなたに言う "私は、手数料を調整します。"

読みます `reference/capture.md` 原因不明な点なしで完全な画像を取得する方法.

## ステップ2 - 固定されたものとは異なるものを分離

先週の火曜日の特定をハードコードするスキルは、最終火曜日にのみ機能します。

タスクの各部分について、決定します。

- **固定式** — 順序、ソース、出力形式、ルール
- **クーポン** — 顧客、日付、名前、量、
- **ジュデグメント** 所有者が決定する部品、承認ゲートになる

所有者が歩き回っている間、通常は判断ポイントをマークします。誰かが「いいえ、その1ではなく、ルールであるUSD 50で何かをスキップ」と言います。彼らは承認ゲートである「hmm、依存」と言うとき。

## ステップ3 - 承認ゲートを見つける

送信、支出、出版、削除の各ステップはゲートを必要とします。だから、所有者が躊躇するすべてのステップを行います。

すべてをゲートしないでください。許可9回を尋ねるスキルは、手でそれを行うことよりも悪くなります。 結果とあいまいをゲートし、残りの実行を許可します。

ゲートが所属する場所とそれらをフレーズする方法については、 `reference/skill_authoring.md` をお読みください。

## ステップ4 — それを書きます

このプラグインの他のすべてのものと同じ形状で実際のスキルを生成します。: `SKILL.md` 前面と番号付きステップで、さらに、`reference/`フォルダに詳細が保証されます。

出荷されるすべてのスキルと同じ、それが満たさなければならない要件:

- 名前とフォルダのマッチ、ハイフン付きの小文字
- 説明は、トリガーするときに1 **とりあえず**が何をするかを、3人目の人で言う
- コネクターが欠落しているときの実際のフォールバック
- あらゆる条件の承認ゲート
- 決して数を発明しない。 欠落したデータは、不足していると報告される

**一般的なビジネス言語ではなく、所有者の用語でそれを書きます。** 彼らが「キャリアファイル」と呼び出すと、そのスキルはキャリアファイルが言う。非派手な語彙のフルスキルは、彼らは無人を実行するために信頼しない1つです。

## ステップ5 — 実際のケースでテストし、それに依存する前に

所有者がすでに答えを知っているケースに対して新しいスキルを実行します。 — 理想的には、彼らが歩く正確なもの。 彼らが手元に持っているものの横に出力を表示します。

スキルが使われるかどうかを判断するステップです。既知の結果を再現したオーナーはスケジュールします。手動で実行し、毎回チェックしない人なら何も保存しません。

マッチしない場合は、スキルを固定して再び実行してください。所有者に近法の承諾を求める必要はありません。

## ステップ6 — cadenceを登録して設定する

`smb-router` に追加して、プレーン・イングリッシュのリクエストが到達し、実際に使用しているトリガーフレーズを録音します。

再帰タスクである場合, それをスケジュールするために提供. シュドリンは、変換するもの “私が実行できるスキル” 私なしで起こる何か,” 彼らは望む結果です.

## ステップ7 - 承認を得て、それを共有

チームと共有するオファー。共有手段を言う:誰がそれを取得するか、それが到達できるデータ、そしてそれが無人でできること。

**スキルが送信、支出、書き込み時に特定のリスクを負います。** お客さまがメールを作ったり、それをビルドしなかったり、その前提を知らなかったりする技術は、実際の危険性です。何かを送った共有スキルのみのドラフトを推薦します。

## 何をすべきか

- **歩いているタスクについて再インタビューしないでください。** トランスクリプトは、仕様です。
- **たとえばハードコードしないでください。** 氏名、日付、金額は異なります。
- **門限は各ステップで行わない。** 本人の承認が悪くなること。
- **試行をスキップしないでください。** 未検査のスキルは、決して保存しない、手動でチェックされます。
- **一般的なビジネス言語では書きません。** 自分の言葉は、信頼しない。
- **承認ゲートなしで送信または支出する何かを構築しないでください。** オーナーが何を尋ねても、常に。

## ビルド後

オーナーは、トリガーやスケジュールできるスキルを名前付けました。 新しいスキルが接続されていないツールに当たると、「ERPに接続」(1 `build-connector`)は、次のステップです。それは、不足しているシステムが作業元に変わります。 また、近傍: 毎週1回にスキルを給餌する必要がある場合は、「私を賄う」と、新しい出力を毎日画像に折りたむ「月曜日の簡単な」。 ほとんどの3つでオファーを行い、すでにこのセッションを辞退したオーナーがオファーをスキップします。

## 参照ファイル

- `reference/capture.md` — タスクの完全画像を取得するには、
- `reference/skill_authoring.md` — 構造、前面、承認ゲートが所属する場所
- `reference/gotchas.md` 誰も使用しないスキルを生成する失敗モード

---

<details>
<summary>原文を開く</summary>

````text
---
name: build-agent
description: >
  Turns a task the owner keeps doing by hand into a named, reusable skill they
  can trigger by name or put on a schedule. Watches them do it once or listens
  to them describe it, works out what varies and what stays fixed, writes the
  skill with approval checkpoints in the right places, registers it with the
  router, and shares it with the team. This is how a business gets a workflow
  nobody shipped for them. Use this whenever the owner describes something
  repetitive they wish were automatic — including phrasings like "I do this
  every week," "can you remember how to do this," "make this a thing I can just
  ask for," "build me an agent," "automate this for me," "turn this into a
  workflow," or "I want this to happen every Monday." Reach for it when they
  describe a routine, even without asking for automation.
---

# Build Agent

Turn something the owner does every week into something they ask for by name.

This is what keeps the plugin from having to ship every industry's workflow. No catalog can cover a septic contractor's permit routine or an insurance agency's carrier commission reconciliation. Those owners can build them.

## Step 1 — Watch it happen, or hear it described

Two starting points, and the first is much better.

**Best: they just did it in this conversation.** If the owner has walked through the task with you — pulled the files, made the decisions, corrected you twice — that transcript is the specification. Extract it rather than re-interviewing them. The corrections they made are the most valuable part, because they encode judgment the owner would never have thought to state.

**Otherwise: they describe it.** Ask them to walk through the last time they did it, concretely. Real specifics beat an abstract description every time — "last Tuesday I pulled the carrier file, matched it against what we'd booked, and chased six discrepancies" tells you more than "I reconcile commissions."

Read `reference/capture.md` for how to get a complete picture without an interrogation.

## Step 2 — Separate what varies from what stays fixed

This is the whole craft of the step. A skill that hardcodes last Tuesday's specifics only works on last Tuesday.

For each part of the task, decide:

- **Fixed** — the sequence, the sources, the output format, the rules
- **Varies** — dates, names, amounts, which file, which customer
- **Judgment** — the parts where the owner decides, which become approval gates

The corrections the owner made while walking through it usually mark the judgment points. When someone says "no, not that one — we skip anything under USD 50," that is a rule. When they say "hmm, depends," that is an approval gate.

## Step 3 — Find the approval gates

Every step that sends, spends, publishes, or deletes needs a gate. So does every step where the owner hesitated.

Do not gate everything — a skill that asks permission nine times is worse than doing it by hand. Gate the consequential and the ambiguous, and let the rest run.

Read `reference/skill_authoring.md` for where gates belong and how to phrase them.

## Step 4 — Write it

Produce a real skill in the same shape as everything else in this plugin: a `SKILL.md` with frontmatter and numbered steps, plus a `reference/` folder if the detail warrants it.

Requirements it must meet, same as every shipped skill:

- Name and folder match, lowercase with hyphens
- Description says what it does **and** when to trigger, in third person
- A real fallback for when a connector is missing
- Approval gates on anything consequential
- Never invents a number; missing data is reported as missing

**Write it in the owner's terms, not in generic business language.** If they call it "the carrier file," the skill says carrier file. A skill full of unfamiliar vocabulary is one they will not trust to run unattended.

## Step 5 — Test it on a real case, before they rely on it

Run the new skill against a case the owner already knows the answer to — ideally the exact one they walked through. Show the output next to what they got by hand.

This is the step that determines whether the skill gets used. An owner who has seen it reproduce a known-good result will schedule it. One who hasn't will run it manually and check it every time, which saves nothing.

If it doesn't match, fix the skill and run it again. Do not ask the owner to accept a near-miss.

## Step 6 — Register and set the cadence

Add it to `smb-router` so plain-English requests reach it, and record the trigger phrases the owner actually uses.

If it is a recurring task, offer to schedule it. Scheduling is what converts "a skill I could run" into "something that happens without me," which is the outcome they wanted.

## Step 7 — Share it, with approval

Offer to share with the team. Say what sharing means: who gets it, what data it can reach, and what it can do unattended.

**Be specific about the risk when a skill sends, spends, or writes.** A skill that emails customers, running for someone who did not build it and does not know its assumptions, is a real hazard. Recommend draft-only for shared skills that send anything.

## What not to do

- **Do not re-interview about a task they just walked through.** The transcript is the spec.
- **Do not hardcode the example.** Names, dates, and amounts vary; the sequence does not.
- **Do not gate every step.** Nine approvals is worse than doing it by hand.
- **Do not skip the test run.** An untested skill gets checked manually forever, which saves nothing.
- **Do not write it in generic business language.** Their words, or they won't trust it.
- **Do not build something that sends or spends without approval gates.** Ever, regardless of what the owner asks for.

## After the build

The owner now has a named skill they can trigger or schedule. If the new skill hit a tool that isn't connected, "connect to my ERP" (`build-connector`) is the natural next step — it turns the missing system into a working source. Also nearby: "brief me" to fold the new output into the daily picture, and "Monday brief" if the skill should feed the weekly one. Offer at most three, and skip any offer the owner already declined this session.

## Reference files

- `reference/capture.md` — getting a complete picture of the task without an interrogation
- `reference/skill_authoring.md` — the structure, frontmatter, and where approval gates belong
- `reference/gotchas.md` — the failure modes that produce a skill nobody uses
````

</details>
