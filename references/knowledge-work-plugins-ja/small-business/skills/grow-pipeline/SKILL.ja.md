# 営業案件を増やす

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/grow-pipeline/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/grow-pipeline/SKILL.md`

## 定義情報

- 登録名　`grow-pipeline`
- 用途　所有者がそれをベビーシッターすることなく、ファネルの端を埋めます。 コンテキストのための市場と競争を読み、各々に添付された理由で名前付き見通しのランクリストを構築し、所有者の自分の声でパーソナライズされたアウトリーチを書き、CRMにすべてのタッチを記録します。 チェーンリードファインダー、アウトリーチコンポーザー、およびウェブネイティブ市場からの crm-autopilot の後ろに、すべてのハンドオフで所有者の承認を認めています。 所有者が「私はより多くのリードを必要とし、」のようなフレーズを含む、その1つの特定の部分ではなく、よりパイプラインを望むときにこれを使用してください "私の漏斗を埋めます" 「私が電話して何をすべきか、私は言うべきか」 "私の最高のもののように、そして到達する私に顧客を見つける" "私は見込み客リストを構築し、電子メールを書き出す"または "セールスは静かに行ってきました、何か移動を取得します。" 所有者が所有者が所有者がいつそれをリラクチする リストや単一のメールを求めるのではなく、一般的に新しいビジネスを望むことを記述します。


パイプライン構築チェーンを実行します。: コンテキストのために読み込まれるWebネイティブ市場, その後 `lead-finder` リストのために, `outreach-composer` コピー用, と `crm-autopilot` レコードの. 各スキルは、独自のゲートを保持します, このコマンドは、それらのどれも緩めません.

コネクタ: Apollo (または Clay) と HubSpot は、フルパスです。 メール(Gmail、Microsoft 365)が送信する Zoom は、記録された発見と売上の呼び出しをステップ 4 のロギングに追加します。読み取り専用で、所有者がホストまたは出席したミーティングのみ、録画リストは 1 か月あたりのウィンドウをカバーしているため、スイープは月間ではなく、範囲が返すことはできません。 どれも、Webリサーチとアップロードされた顧客CSVが入っていて、ランクリストやドラフトアウトリーチは所有者が手元で送信し、ログはスプレッドシートに住んでいます。 つまり、実際の実行です。

## ステップ1 — 市場コンテキストを最初に(Webリサーチ)

この脚をインラインで実行し、ターゲットを絞る情報にスコープ付けしてください。週刊の短い時間ではありません。所有者の競合他社とその市場に関するパブリックソースをスキャンします:サイトと価格設定、広告や社会的活動、求人投稿、プレス。

**で:** 競合他社のウォッチリストが存在すれば、パブリックソース。接続時に HubSpot からデータをWin-loss し、利用可能な最も鋭い信号であり、公開されていない。

**アウト:** 市場で変化した競合他社が失われた取引で表示され、需要が移動している場所。 個別にラベル付けされた事実と推論を観察し、常に。

**ゲート:** 所有者に読み出しを見せ、誰がターゲットにするかを尋ねます。 1つの質問。 何も変更されていない場合は、3行で移動します。静かな市場は有効な答えであり、チェーンを固定しません。

## ステップ2 — リスト(リードファインダー)を作成する

トリガー `lead-finder` スキルワークフロー、ステップ1のコンテキストをターゲティング入力として実行します。

**で:** 所有者の実際の顧客ベースは、QuickBooks、HubSpot、またはアップロードされたCSV、および市場読み取りから。理想的な顧客プロファイルは、実際に支払う人から派生し、抽象的なものを求めません。

**アウト:** 40名から60名にランクされた企業、呼びかけの理由、それぞれにフィットした署名機能のスコア。 推論的連絡先は、推論的とマークされています。

**ゲート:** 所有者は、リストが構築される前にプロファイルに1つの補正パスを取得します。 「はい、10人の従業員の下には」、より豊かさの価値があります。 その後、任意のコピーが書かれている前に、リストを承認します。

**ゲート:** HubSpot にリストを書くと、連絡先や会社が記載した数のそれ自身がはいなくてはなりません。Declining は良いでしょう。XLSX は、配信可能です。

## ステップ3 — アウトリーチを書く(アウトリーチコンポーサー)

承認リストに対して `outreach-composer` のスキルワークフローをトリガーします。

**で:** 自分の理由でランクされた見通し, プラス共有ボイスプロファイル. プロフィールが存在しない場合, それはから構築されます 15 宛先 30 所有者の送信されたメッセージの単語が書かれている前に.

**アウト:** 見通しごとの接地シーケンス — 120 ワード未満の最初のメッセージ, 存在する新鮮な理由を運ぶすべてのタッチ, 所有者がそれを見る前に、スロップテストから実行.

**ゲート:** 所有者は、メッセージをフルに読み、残りの形状をスキムし、編集します。 期待する編集。 すべての補正は、音声プロファイルに戻り、それが2回作らなくても済みます。

**ゲート:** 送信には、その特定のバッチに対して明示的な必要があり、どのアカウントから、何のメッセージが、誰に、どのようなスケジュールであれ、どのようにして、誰にするかを記します。 メッセージの承認はフォローアップのための承認ではありません。これらは、別々に確認するか、または草案としてそれらを残す。

**ゲート:** 確認したよりも、メールアドレスが不確定な見込み客は、自社グループとしてフラグを立てて承認される。 所有者の送信ドメインを毎月被害し、そのダメージが実際の顧客メールに達する。

郵送コネクターなしでは、全事柄がドラフトのみで実行され、どこでも貼り付けるフォーマットです。

## ステップ4 — ログに (crm-autopilot)

ログモードで`crm-autopilot`のスキルワークフローをトリガーします。

**で:** 送信または草案されたすべてのタッチ、誰、いつ、そしてそれがシーケンスに座る場所。

**アウト:** 右コンタクトと取引に対して記録されたアクティビティ、各開行の日付で次のステップ、そして次のパスのために表される静的なもの。

**ゲート:** CRMの書き込みは承認されます。 連絡作成は、それが起こる前に発表されます。 ディールステージと金額が提案され、決して書かれていません。 何も削除されません。

CRMがなければ、ログは軽量スプレッドシートに行きますので、次の実行は既に連絡していた人を知っている。 同じオープナで2回誰かに連絡することは可視され、回避可能な間違いです。

## 承認ゲート(必須ホールド)

- アウトリーチは、明示的なバッチ承認なしに送信しません。その後までドラフトします。
- 不当な連絡先は、検証済み連絡先とは別にフラグを立てて承認されます。
- いいえCRMは、はいせずに書き込み, 取引は、未完成を作成していません.
- 製造されたメールアドレス、電話番号、または競合他社の事実は、任意のステップでチェーンに入りません。
- コネクターが失敗した場合 — Apollo, HubSpot, メールコネクタ — 名前をつけ、再試行するか、ファイルに戻り、停止するか尋ねます。

## 何をすべきか

- **市場をスキップしてリストにすばやく取得しないでください。** 遺伝子の代わりに各行固有の理由を生成します。
- **リストをパッドを入れないでください。** フォティは、レイ・オクンクオが実際に5億のスクラップを打破したと呼びます。
- **会社の名をテンプレートにマージし、パーソナライズされた呼び出しはしないでください。** 変更した2つの単語で誰にでもメッセージが進むことができれば、準備は整えません。
- **チェーンの承認として1つの承認を扱いません。** リスト、コピー、送信、CRM書き込みは4つの別々の決定です。
- **検証されたアドレスと同じバッチで、不確定なアドレスに送らないでください。**
- **ブロックとして欠落したApolloを扱いません。** Webリサーチと顧客の輸出は、設計パスです。

## 出力

**所有者の保存された出力設定ごとにパイプラインパッケージを渡す — マークダウンファイルへのデフォルトは決してありません。** チェック `## Business context` ブロックの`Output preference` (共有スタイルのガイドルール, `../../shared/artifact-style.md` ):

- **ビジュアルアーティファクト(デフォルト):** 家のスタイルでHTMLページとして実行をレンダリング — 見込み客が発見し、起草し、統計タイルとして送信, 各行の理由で行としてリスト, 1つの適用場所劣った接触丸. **それぞれのドラフトメッセージはコピーブロックです** 所有者はそれをコピーして手で送ることができます.
- **docx / md / ノニオン / キャンバスの好み:** 同じ内容の形式 — DOCX またはマークダウンファイル、コネクター(名前付き宛先、上書きなし)で作成されるノクションページ、または Canva コネクタを介して作成したカンバ ドキュメント (日付に示されている新しいデザイン、テーブルがリストになる)。Notion や Canva が接続されていない場合は視覚的アーティファクトに戻り、理由は言う。
- **スキルのベスト:** ビジュアルアーティファクトを使用する — この出力は、所有者が偽りなく作品のリストです。

ワンパラグラフの要約で終わります:市場が言ったこと、リストとどのように構築されたか、メッセージが送信され、誰に、CRMに書かれていたのか、そして所有者が必要とするものだったか。

それから1つの短いクローズ:漏斗が満たされ、すべての接触は記録されます。 自然次のステップは「鉛が風邪を行く」です。 `speed-to-lead` は、その反応をキャッチし、このアウトリーチが冷やす前に生成します。 近隣:「静かなお客様を支えて」 `/reactivate` ) 既に失ったお客様、そして「私のマーケティング作業」の `growth-pulse` ) パイプラインのプッシュが数字で表示されているかどうかを確認します。 ほとんどの3つでオファーを行い、すでにこのセッションを辞退したオーナーがオファーをスキップします。

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: grow-pipeline
description: Fills the funnel end to end without the owner babysitting it — reads the market and the competition for context, builds a ranked list of named prospects with a reason attached to each, writes personalized outreach in the owner's own voice, and logs every touch to the CRM. Chains lead-finder, outreach-composer, and crm-autopilot behind a web-native market read, with an owner approval at every handoff. Use this whenever the owner wants more pipeline rather than one specific piece of it, including phrasings like "I need more leads," "fill my funnel," "who should I be calling and what do I say," "find me customers like my best ones and reach out," "build me a prospect list and write the emails," or "sales has gone quiet, get something moving." Reach for it when the owner describes wanting new business generally rather than asking for a list or a single email.
---

Run the pipeline-building chain: a web-native market read for context, then `lead-finder` for the list, `outreach-composer` for the copy, and `crm-autopilot` for the record. Each skill keeps its own gates, and this command does not loosen any of them.

Connectors: Apollo (or Clay) plus HubSpot is the full path. Mail (Gmail or Microsoft 365) adds sending. Zoom adds recorded discovery and sales calls to Step 4's logging — read-only, only meetings the owner hosted or attended, and its recordings list covers a one-month window per call, so a sweep asks month by month rather than for a range it cannot return. With none of them, web research plus an uploaded customer CSV goes in, a ranked list and drafted outreach come out for the owner to send by hand, and the log lives in a spreadsheet. That is a real run.

## Step 1 — Market context first (web research)

Run this leg inline and keep it scoped to what informs targeting — not a full weekly brief. Scan public sources on the owner's competitors and their market: sites and pricing, ad and social activity, job postings, and press.

**In:** the competitor watchlist if one exists, plus public sources. Win-loss data from HubSpot when connected, which is the sharpest signal available and is not public.

**Out:** what changed in the market, which competitors show up in lost deals, and where demand is moving. Observed facts and inferences labeled separately, always.

**Gate:** show the owner the read and ask whether it changes who to target. One question. If nothing material changed, say so in three lines and move on — a quiet market is a valid answer and does not stall the chain.

## Step 2 — Build the list (lead-finder)

Trigger the `lead-finder` skill workflow, carrying Step 1's context in as targeting input.

**In:** the owner's real customer base from QuickBooks, HubSpot, or an uploaded CSV, plus the market read. The ideal customer profile is derived from who actually pays, never asked for in the abstract.

**Out:** 40 to 60 ranked companies with a named person, a reason to call, and a fit-signal-reachability score on each. Inferred contacts marked as inferred.

**Gate:** the owner gets one correction pass on the profile before the list is built — "yes, but not the ones under 10 employees" is worth more than any enrichment. Then they approve the list before any copy is written.

**Gate:** writing the list into HubSpot needs its own yes, with the count of contacts and companies stated. Declining is fine; the XLSX is the deliverable.

## Step 3 — Write the outreach (outreach-composer)

Trigger the `outreach-composer` skill workflow against the approved list.

**In:** the ranked prospects with their reasons, plus the shared voice profile. If no profile exists, it gets built from 15 to 30 of the owner's own sent messages before a word is written.

**Out:** a grounded sequence per prospect — first message under 120 words, every touch carrying a fresh reason to exist, run against the slop test before the owner sees it.

**Gate:** the owner reads message one in full and skims the shape of the rest, then edits. Expect edits. Every correction folds back into the voice profile so it does not have to be made twice.

**Gate:** sending needs an explicit yes for that specific batch, stating how many messages, to whom, on what schedule, from which account. Approval for message one is not approval for the follow-ups — confirm those separately or leave them as drafts.

**Gate:** prospects whose email address was inferred rather than verified are flagged and approved as their own group. Bounces at volume damage the owner's sending domain for months, and that damage reaches their real customer mail.

Without a mail connector the whole thing runs draft-only, formatted to paste anywhere.

## Step 4 — Log it (crm-autopilot)

Trigger the `crm-autopilot` skill workflow in log mode.

**In:** every touch that was sent or drafted, with who, when, and where it sits in the sequence.

**Out:** activity logged against the right contact and deal, a next step with a date on every open row, and the quiet ones surfaced for the next pass.

**Gate:** CRM writes are approved. Contact creation is announced before it happens. Deal stage and amount are proposed, never written. Nothing is ever deleted.

Without a CRM, the log goes to the lightweight spreadsheet so the next run knows who was already contacted. Contacting someone twice with the same opener is a visible, avoidable mistake.

## Approval gates (must hold)

- No outreach sends without an explicit batch approval — drafts until then.
- Inferred contacts are flagged and approved separately from verified ones.
- No CRM write without a yes, and no deal created unprompted.
- No fabricated email address, phone number, or competitor fact enters the chain at any step.
- If a connector fails — Apollo, HubSpot, the mail connector — name it, and ask whether to retry, fall back to files, or stop.

## What not to do

- **Do not skip the market step to get to the list faster.** It is what makes the reasons on each row specific instead of generic.
- **Do not pad the list.** Forty researched rows Ray Okonkwo will actually call beat five hundred scraped ones he bounces off.
- **Do not merge a company name into a template and call it personalized.** If the message could go to anyone with two words changed, it is not ready.
- **Do not treat one approval as approval for the chain.** The list, the copy, the send, and the CRM write are four separate decisions.
- **Do not send to inferred addresses in the same batch as verified ones.**
- **Do not treat missing Apollo as a blocker.** Web research plus a customer export is a designed path.

## Output

**Deliver the pipeline package per the owner's stored output preference — never default to a markdown file.** Check the `## Business context` block's `Output preference` (shared style guide rule, `../../shared/artifact-style.md`):

- **Visual artifact (the default):** render the run as an HTML page in the house style — prospects found, drafted, and sent as stat tiles, the list as rows with each row's reason, and an inferred-contact pill where one applies. **Each drafted message is a copy block** so the owner can copy it and send it by hand.
- **docx / md / notion / canva preference:** deliver the same content in that form — a DOCX or markdown file, a Notion page created via the connector (named destination, never overwriting), or a Canva Doc created via the Canva connector (a new design each run, named with the date; tables become lists); fall back to the visual artifact if Notion or Canva is not connected — and say that is why.
- **Best for skill:** use the visual artifact — this output is a list the owner works from, not prose.

End with a one-paragraph recap: what the market read said, how many prospects made the list and how it was built, how many messages were drafted versus sent and to whom, what was written to the CRM, and what still needs the owner.

Then one short close: the funnel is filled and every touch is logged. The natural next step is "leads are going cold" — `speed-to-lead` catches the replies and new inbound this outreach generates before they cool. Also nearby: "win back quiet customers" (`/reactivate`) for the customers already lost, and "is my marketing working" (`growth-pulse`) to see whether the pipeline push shows up in the numbers. Offer at most three, and skip any offer the owner already declined this session.

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
