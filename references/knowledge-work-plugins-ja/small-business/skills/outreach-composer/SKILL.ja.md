# 連絡文を作る

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/outreach-composer/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/outreach-composer/SKILL.md`

## 定義情報

- 登録名　`outreach-composer`
用途
  見込み客のアウトリーチとフォローアップシーケンスを、所有者のように聞こえる
  それを書いた。AIがやったようなものではない。オーナーのボイスプロフィールを自分で学ぶ
  送信メール, その見通しについて特定の何かにすべてのメッセージを接地,
  フォローアップシーケンスをビルドし、承認のためにすべての送信をキューに入れ、
  CRMに各タッチをログします。メールコネクタがない場合、ドラフトのみを実行します
  コピーはどこでも貼り付けることが出来ます。オーナーがいつでも使う
  見込み客や顧客に到達する必要があります。 - フレーズなど
  「このコールドメールを書いて」「フォローアップを案化」、「これらのリードに手を差し伸べる」
  「何を言っても、その人には「このリストのシーケンスが必要」と判断する
  誰が返信しなかったか」または「書きたいけれどロボットのように聞こえない」と伝えます。
  コピーをアウトリーチするたびに、メッセージの1つでも、配信可能になります。


# アウトリーチコンポーザー

オーナーが実際に自分の名前で送信するかどうかを記述します。

シングルの最も繰り返し条件所有者セットは、「ボットのように聞こえずに」バージョンです。所有者はそれらを恥ずかしがらせるコピーを送信しません、従って生成されたメッセージは、それがどのようにうまく構造化しても価値がないです。音声忠実度は、仕上げのタッチではなく、ここで製品です。

## ステップ1 — 何かを書く前に声を学んでください

[共有ボイスプロファイル](../../shared/voice-profile.md) 最初に読みます。すでにプロフィールが存在している場合は、それを使用してステップ2にスキップしてください。所有者の忍耐を無駄にし、漂流を生成するたびに再構築します。

プロファイルがない場合、証拠から1つをビルドします。

- **Gmail または Microsoft 365 の** — 所有者の送信されたメッセージを顧客や見込み客に15〜30件引きます。これは、広いマージンによる最高のソースです。メールボックスが最初に( `../../shared/tenant-scope.md`)所有者であることを確認してください。別のテナントの送信メールは間違ったボイスを教えるでしょう。
- **HubSpot** — ログメールとメモ
- **彼らのウェブサイトと公開された文章** — 弱いが、現実
- **過去の事例** — 満足していただける3つのメールをお願い

それから、特定の、模擬的な特性を抽出します。文長、挨拶と署名習慣、契約、彼らは排除マークを使用するかどうか、尋ねる指示、彼らが自分の製品、地域主義、そしてそれらが決して行わないものを呼びます。後で実行するのでプロフィールを保存してください。

**どんなサンプルもなければ、そう言って3つを尋ねて下さい。** 推測された声で書くと、所有者が避けようとしている一般的なコピーを正確に生成します。

## ステップ2 — メッセージをひとつひとつひとつにまとめて、

パーソナライズされたメールは、会社名がテンプレートに統合されていないものではありません。その人だけに送信できるものです。

各見通しについては、特定のホックを見つけます。 強度の順:

1. から購入信号 `lead-finder` — 提出された許可, 場所が開いた, 役割は掲示されます
2. 共有接続または顧客
3. オーナーが真摯に話し合うことができる、そのビジネスの具体的な何か
4. 同様の顧客のために生産された所有者が関連する結果

決してホクがカテゴリのフィットを超えて存在しない場合は、より短い、明白なコールドメッセージを書き、それが風邪であると言う。偽造ワームオープナーは、メールが合併し、最初の行で信頼性を破壊するので、正直な風邪よりも悪くなります。

**接続時にApolloまたはClayは、接触および会社の細部に埋めることができます。** — ロール、テンチュア、企業規模、技術スタック — 一般的なメッセージからメッセージを読み続ける特定の種類。 独自の方法では、データの充実が期待できます。

## ステップ3 — シーケンスを書く

読み込み `reference/sequence_patterns.md` シナリオによる構造用. デフォルト:

- **冷間アウトリーチ** — 3週間以上4メッセージ
- **暖かいか、または紹介して下さい** — 2週間以上 3 件
- **後方追従を待たせて** — 10 日を超える 2 つのメッセージ
- **静かでお客様を安心・快適に** — 4週間以上 3 件のメッセージ

順序の各メッセージは、新しいものを追加しなければなりません。 コンテンツ全体が「ちょうどこのバンプ」であるフォローアップは、送信者を無視する人々を訓練します。 さまざまな角度、関連する結果、本物的に有用な情報、またはきれいなクローズアウトの新鮮な理由をすべて触れてください。

長則: 120 語以下の最初のメッセージ。このセグメントの所有者は、ジョブ間で自分の携帯電話で読む人々に販売します。

## ステップ4 — slopテストからセルフチェック

何かを示す前に、すべてのドラフトを`reference/slop_test.md`に実行します。 これは、コピーを機械書きとして読み込む特定のパターンをキャッチします。

最速チェック:

- オーナーは、この文を大声で言うの? そうでなければ、書き直します。
- 変更した2つの単語で他の会社にこのメッセージが送信されるか? もしそうなら、それは個人化されません。
- 見込み客の事業に関するコンプライアンスで開きますか?それを削除します。誰もがこれと誰もがそれを認識しています。
- オーナーが自分の人生で使用したことがないというフレーズはありますか? それを切ってください。

このステップはオプションではなく、正式ではありません。 送信されたコピーと手作業で書き込まれるコピーの違いです。これは、防止するスキルが存在する結果です。

## ステップ5 - 承認の提示

キューが何かの前のフルシーケンスを表示します。 `reference/output_template.md` に従ってください。

現行メッセージは、その残りの部分を、サブジェクトラインと各角度で満たします。所有者は最初の1を密接に読み、残りの形状をスキムしたいです。

**所有者の保存された出力設定ごとに配信 — マークダウンファイルへのデフォルトは決してありません。** チェック `## Business context` ブロックの`Output preference` (共有スタイルのガイドルール, `../../shared/artifact-style.md` ):

- **ビジュアルアーティファクト(デフォルト):** 家のスタイルでHTMLページ — 1つのカードの見込み客やシーケンス, 各メッセージはコピーブロックとして、任意の単一のメッセージは、手でコピーして送信することができます.
- **docx / md / ノニオン / キャンバスの好み:** 同じ内容の形式 — DOCX またはマークダウンファイル、コネクター(名前付き宛先、上書きなし)で作成されるノクションページ、または Canva コネクタを介して作成したカンバ ドキュメント (日付に示されている新しいデザイン、テーブルがリストになる)。Notion や Canva が接続されていない場合は視覚的アーティファクトに戻り、理由は言う。
- **スキルのベスト:** ビジュアルアーティファクトを使用する。コピーブロックはポイントです。

チャットは、すべてのケースで、リキャップと承認の質問を保ちます。

それから変更を依頼してください。 期待する編集 - 最初のパスは、配信ではなく提案です。 一度行われた修正が再び行わなければならないので、すべての編集をボイスプロファイルに戻します。

## ステップ6 — キューは、承認、一度に1つのゲートで送信

所有者の名の下にメールを送ることは、このスキルで最高レベルのアクションです。

- **明示的なはいなくても送らない** 特定のバッチ
- **何が起こるか正確に状態** 質問の前に:どのアカウントから、どのようなスケジュールで、メッセージがいくつあるか
- **連絡を「守らないでください」とマークされた連絡に送らない** 別にフラグを立てずに。所有者の送信ドメインを月間ダメージし、そのダメージが実際の顧客メールに到達する
- **メッセージを承認する場合には、その順序は承認されません。** フォローアップを個別に確認するか、オーナーが各リリースを解除できるように設定する

**Mailchimpは、送信ルートではなく、ドラフト先です。** 接続時に、承認される
所有者がスケジュールするキャンペーンコンテンツとしてMailchimpに保存することができます。
これを3つにまとめる。

- **送信できません。** メーキンプに入ったこのスキルは、自分で出ます。所有者はメーキンプで送信します。
- **プランナーはキャンペーンを一元化し、キャンペーンを一元化します。** Mailchimpのキャンペーンプランナーは、マルチチャネルプランのみを生成します。メールプラスSMSプラスソーシャル。 ワンオフメールがここに書かれています。 所有者の声で、コンテンツとして保存されます。 プランナーを介して単一のメッセージをルートし、失敗として拒否を報告しないでください。
- **オーディエンスリストを読んでも構いません。** 実際に電話が返さない限り、連絡先リストを利用できなくなったままにします。今日のように、CRMまたは所有者のファイルから受信者リストを作成してください。

**メールコネクターがなければ、ドラフトのみを実行します。** どこでも貼り付けるフォーマットのコピーを生成します。これは完全な結果です、劣化したものではなく、所有者の多くは、自分のクライアントからとにかく送信することを好む。

## ステップ7 - それをログに

接続時に HubSpot にすべてのタッチをログに記録します。送信されたもの、いつ、誰に、そしてそれがシーケンスの中にいる場所。CRM なしで、ファイル内のレコードを保持して、次の実行は既に連絡を取られた人を知っている。

同じオープナで2回接触すると、見やすく、回避可能な間違いです。

## 何をすべきか

- **声を習う前に書きかないでください。** ダウンストリームはすべてそれに依存します。
- **平坦な業務を行わない。** 一番クリアな話です。
- **「チェックイン」というフォローアップを送らないでください。** タッチポイントは、その場を貯める。
- **会社の名をテンプレートにマージし、パーソナライズされた呼び出しはしないでください。**
- **明示的な承認なしに、そのバッチを送らないでください。**
- **所有者が実際に生産されていない結果を主張しないでください。** アウトリーチの発明されたケーススタディは、過言ではなく深刻な問題です。

## 送信後

順序は承認され、キューに入れられたり、または書き下がり、すべてのタッチが記録されます。自然な次のステップは「CRMを更新する」です。 `crm-autopilot` 返信が来るように、次のステップのキュー電流を保ちます。また、近くに:「リードは風邪を行く」( `speed-to-lead`)応答を高速にキャッチし、「私に顧客を見つける」( `lead-finder` )このリストが乾燥を実行するとき。ほとんどの3でオファーを提供し、所有者がすでにこのセッションを拒否したことをスキップします。

## 参照ファイル

- [`../../shared/voice-profile.md`](../../shared/voice-profile.md) 所有者の声、その名の書いているすべてのスキルによって共有される
- `reference/sequence_patterns.md` — シナリオによる構造と年
- `reference/slop_test.md` — マシン・書かれたコピーをキャッチするチェックリスト
- `reference/output_template.md` — 承認のためにシーケンスが提示される方法
- `reference/gotchas.md` — 所有者がこれを使用して停止する失敗モード

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: outreach-composer
description: >
  Writes prospect outreach and follow-up sequences that sound like the owner
  wrote them, not like an AI did. Learns a voice profile from the owner's own
  sent mail, grounds every message in something specific about that prospect,
  builds the follow-up sequence behind it, queues every send for approval, and
  logs each touch to the CRM. Runs draft-only when no mail connector is
  available, so the copy can be pasted anywhere. Use this whenever the owner
  needs to reach out to prospects or customers — including phrasings like
  "write this cold email," "draft a follow-up," "reach out to these leads,"
  "what do I say to them," "I need a sequence for this list," "nudge the people
  who didn't reply," or "write it but don't make it sound like a robot." Reach
  for it whenever outreach copy is the deliverable, even for a single message.
---

# Outreach Composer

Write outreach the owner would actually send under their own name.

The single most repeated condition owners set is some version of "without sounding like a bot." Owners will not send copy that embarrasses them, so a message that reads as generated is worth nothing regardless of how well structured it is. Voice fidelity is the product here, not a finishing touch.

## Step 1 — Learn the voice before writing anything

Read [the shared voice profile](../../shared/voice-profile.md) first. If a profile already exists there, use it and skip to Step 2 — rebuilding it every time wastes the owner's patience and produces drift.

If there is no profile, build one from evidence:

- **Gmail or Microsoft 365** — pull 15 to 30 of the owner's own sent messages to customers and prospects. This is the best source by a wide margin. Confirm the mailbox is the owner's first (`../../shared/tenant-scope.md`); another tenant's sent mail would teach the wrong voice.
- **HubSpot** — logged emails and notes
- **Their website and any published writing** — weaker, but real
- **Pasted examples** — ask for three emails they were happy with

Then extract the specific, imitable traits: sentence length, greeting and sign-off habits, contractions, whether they use exclamation marks, how direct the ask is, what they call their own product, regionalisms, and the things they never do. Save the profile so every later run inherits it.

**Without any sample, say so and ask for three.** Writing in a guessed voice produces exactly the generic copy the owner is trying to avoid.

## Step 2 — Ground each message in something real

A personalized email is not one with the company name merged into a template. It is one that could only have been sent to that person.

For each prospect, find the specific hook. In order of strength:

1. The buying signal from `lead-finder` — a permit filed, a location opened, a role posted
2. A shared connection or customer
3. Something specific about their business the owner can genuinely speak to
4. A relevant result the owner produced for a similar customer

If no hook exists beyond category fit, write a shorter, plainly cold message and say it is cold. A fake-warm opener is worse than an honest cold one, because it reads as a mail merge and destroys credibility in the first line.

**Apollo or Clay, when connected, can fill in the contact and company detail that makes a thin hook usable** — role, tenure, company size, tech stack — the kind of specific that keeps a message from reading as generic. Enrichment data, not a hook on its own.

## Step 3 — Write the sequence

Read `reference/sequence_patterns.md` for structure by scenario. Defaults:

- **Cold outreach** — 4 messages over 3 weeks
- **Warm or referral** — 3 messages over 2 weeks
- **Post-meeting follow-up** — 2 messages over 10 days
- **Re-engagement of a quiet customer** — 3 messages over 4 weeks

Each message in a sequence must add something new. A follow-up whose entire content is "just bumping this" trains people to ignore the sender. Give every touch a fresh reason to exist: a different angle, a relevant result, a genuinely useful piece of information, or a clean close-out.

Length rule: first message under 120 words. Owners in this segment sell to people who read on their phone between jobs.

## Step 4 — Self-check against the slop test

Before showing anything, run every draft against `reference/slop_test.md`. It catches the specific patterns that make copy read as machine-written.

The fastest checks:

- Would the owner say this sentence out loud? If not, rewrite it.
- Could this message be sent to any other company with two words changed? If yes, it is not personalized.
- Does it open with a compliment about the prospect's business? Delete it — everyone does this and everyone recognizes it.
- Is there a phrase here the owner has never used in their life? Cut it.

This step is not optional and it is not a formality. It is the difference between copy that gets sent and copy that gets rewritten by hand, which is the outcome the skill exists to prevent.

## Step 5 — Present for approval

Show the full sequence before anything queues. Follow `reference/output_template.md`.

Present message one in full, then the rest of the sequence with subject lines and the angle each takes. Owners want to read the first one closely and skim the shape of the rest.

**Deliver per the owner's stored output preference — never default to a markdown file.** Check the `## Business context` block's `Output preference` (shared style guide rule, `../../shared/artifact-style.md`):

- **Visual artifact (the default):** an HTML page in the house style — one card per prospect or sequence, each message as a copy block so any single message can be copied and sent by hand.
- **docx / md / notion / canva preference:** deliver the same content in that form — a DOCX or markdown file, a Notion page created via the connector (named destination, never overwriting), or a Canva Doc created via the Canva connector (a new design each run, named with the date; tables become lists); fall back to the visual artifact if Notion or Canva is not connected — and say that is why.
- **Best for skill:** use the visual artifact — the copy blocks are the point.

Chat keeps the recap and the approval question in every case.

Then ask what to change. Expect edits — the first pass is a proposal, not a delivery. Fold every edit back into the voice profile, because a correction made once should not have to be made again.

## Step 6 — Queue sends, with approval, one gate at a time

Sending email under the owner's name is the highest-consequence action in this skill.

- **Never send without an explicit yes** for that specific batch
- **State exactly what will happen** before asking: how many messages, to whom, on what schedule, from which account
- **Never send to a contact marked "inferred"** without flagging it separately. Bounces at volume damage the owner's sending domain for months, and that damage reaches their real customer mail
- **Approval for message one is not approval for the sequence.** Confirm the follow-ups separately, or set them to draft and let the owner release each

**Mailchimp is a drafting destination, not a send route.** When it is connected, an approved
sequence can be saved into Mailchimp as campaign content for the owner to schedule there.
Three things govern that:

- **It cannot send.** Nothing this skill puts into Mailchimp goes out on its own. The owner presses send in Mailchimp.
- **Its planner refuses single campaigns.** Mailchimp's campaign planner only produces multi-channel plans — email plus SMS plus social. A one-off email is written here, in the owner's voice, and saved as content. Do not route a single message through the planner and do not report a refusal as a failure.
- **Do not assume you can read the audience list.** Treat the contact list as unavailable unless a call actually returns it. Build the recipient list from the CRM or the owner's own file, as today.

**Without a mail connector, run draft-only.** Produce the copy formatted to paste anywhere. This is a complete outcome, not a degraded one — plenty of owners prefer to send from their own client anyway.

## Step 7 — Log it

Log every touch to HubSpot when connected: what was sent, when, to whom, and where it sits in the sequence. Without a CRM, keep the record in a file so the next run knows who has already been contacted.

Contacting someone twice with the same opener is a visible, avoidable mistake.

## What not to do

- **Do not write before learning the voice.** Everything downstream depends on it.
- **Do not open with flattery about their business.** It is the single clearest tell.
- **Do not send a follow-up that says only "checking in."** Every touch earns its place.
- **Do not merge a company name into a template and call it personalized.**
- **Do not send anything without an explicit approval for that batch.**
- **Do not claim results the owner has not actually produced.** Invented case studies in outreach are a serious problem, not an exaggeration.

## After the send

The sequence is approved, queued or drafted, and every touch is logged. The natural next step is "update the CRM" — `crm-autopilot` keeps the next-step queue current as replies come in. Also nearby: "leads are going cold" (`speed-to-lead`) to catch the responses fast, and "find me customers" (`lead-finder`) when this list runs dry. Offer at most three, and skip any offer the owner already declined this session.

## Reference files

- [`../../shared/voice-profile.md`](../../shared/voice-profile.md) — the owner's voice, shared by every skill that writes in their name
- `reference/sequence_patterns.md` — structure and cadence by scenario
- `reference/slop_test.md` — the checklist that catches machine-written copy
- `reference/output_template.md` — how sequences are presented for approval
- `reference/gotchas.md` — the failure modes that get owners to stop using this

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
