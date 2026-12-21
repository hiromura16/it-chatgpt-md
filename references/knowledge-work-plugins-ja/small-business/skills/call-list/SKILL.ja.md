# 連絡先リストを作る

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/call-list/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/call-list/SKILL.md`

## 定義情報

- 登録名　`call-list`
- 用途　今日のコールリストを作成。 リードトリアージを実行してトップ-5をランク付けすると、最も価値のある呼び出し、メール履歴からポイントを話せる供給、カレンダーのブロック時間、フォローアップメッセージの草案が作成されます。 「コールリスト」のトリガー、「今日電話する時、」「今日の通話時間」または「通話時間ブロック」の5つを呼び出します。 リードを獲得したいオーナーや、直接鉛トリアージにカレンダーブロックルートなしでランク付けします。 任意カウントと日付引数を受け付けます。


リード優先順位を実行します。パイプラインをスキャンし、緊急性と機会によってランク付けし、関連する電子メールのコンテキストをプルし、所有者がコールを作る準備を整いました。

引数をパース:
- `--n` (デフォルト: `5` ) — 表面へのリード数 (1～10)
- `--date` (デフォルト:今日) — コールリストを作成する日付 ( `YYYY-MM-DD` )

## ステップ1 — パイプラインスキャン(鉛トリアージ)

プルとスコアリングのための `lead-triage` のスキルワークフローを実行します。 — HubSpot フィールドリスト、四次元モデル、ノート ボディ 緊急フェッチ、フラット スコアガード、および濃縮脚 (Apollo または Clay 接続付き、会社がファイルにないリードに適合する - メーターで計り、鉛トリアージはクレジットコストについて一度尋ねます。 それを答えるのではなく、所有者にその質問を渡してください)。 ここには、そのいずれかを再構築しないでください。 その後、会話ポイントのメールからメールを呼び出して、各生存リード(連絡先ごとの3メール)に引きます。

## ステップ2 — ランクとトップNを選択

リードトリアージのランキングを受け取り、トップを選択します `--n` — 常に正確に `--n` パイプラインサイズに関係なく、多くのリードが存在するとき。 関係のために、無修正インバウンド信号でリードを好む。 鉛トリジがフラットスコアを報告する場合、代わりにCRMファクト梯子の注文を提示し、そう言う。

選択した各リードに対して、コールカードを生成します。

``````text
お名前(必須)
取引:{通貨コード} {amount} | ステージ: {ステージ} | 最終連絡先: {X日前}
信号:{最新アクティビティ}

タルキングポイント
•電子メール/deal コンテキストから {point}
•電子メール/deal コンテキストから {point}
• 質問への質問を開く

ゴールフォー・ザ・ブック・カルチャー:{one text — 次のステージへ/再エンゲージメント/クローズ}
``````

## ステップ3 — カレンダーブロック

リストの各リードについては、対象日の所有者のカレンダーに20分ブロックするオファー。

提案されたカレンダーエントリを表示する:
``````text
{time slot} — コール: {連絡先名} ({会社})
``````

所有者がカレンダーイベントを作成する前にブロックする呼び出しを確認するのを待ちます。

## ステップ4 - ドラフトフォローアップ

3日以上経っていなかったメールがいる任意のリードについては、簡単なフォローアップを書記します。
``````text
演題: 再: {thread Subject}

お名前(姓)

{会話前の文を参照する1つの文}. {次のステップまたは質問で1つの文}.

サインオフ
``````

## コネクターの失敗

HubSpotが到達不能である場合, 停止し、所有者に指示 - リードスコアリングはCRMデータを必要とします. Mailが到達不能である場合は、ステップ1とステップ4のフォローアップドラフトでメールコンテキストプルをスキップし、「メールが接続されていない - 電子メールのコンテキストとフォローアップドラフトがスキップ」と出力に注意してください。 ステップ3でブロックするカレンダーは実行されます。 Googleカレンダーが到達不能な場合は、カレンダーブロックをスキップしてメモします。 リードデータコネクターが到達不能であるか、所有者が濃縮費を低下させると、会社はファイル上の会社なしで鉛のために平らにとどまります。つまり、注文をフィットランク付けとして提示するのではなく、出力でそう言ってください。

## 承認ゲート

- **電子メールを自動的に送信しないでください。** 所有者承認の提示草案のみ。
- **所有者確認なしでカレンダーブロックを作成しないでください** — 提案されたリストを最初に表示します。
- **HubSpot の取引ステージを自動的に更新しないでください。**

## 出力

ランクされたコールリストをトークトラックで提示します。その後、提案されたカレンダーブロックを表示し、確認を求めます。その後、フォローアップドラフトを表示し、送信するかどうかを尋ねます。

チャットの要約に沿って — 決してそれを置き換えることはありません。リストを CALL SHEET のアーティファクトとして表示します。ハウススタイル ( `../../shared/artifact-style.md`): 所有者が印刷し、ダイヤルしながら動作します。プリントフレンドリーな行、1 リード、1 つ、それぞれにコールゴールと 2 つまたは 3 つの短い話ポイント、さらには空白のアウトカムのアウトラインがスクリブルに。これはワークシートです。ダッシュボードではなく、スタットタイルなし、チャートはありません。

## 定休日 定休

ビルドしたものの1行で閉じると、そのトリガーフレーズで一番関連性の高い次のステップが1つあります。通常、コールではなくメールを必要とするリードに対して「このアウトリーチ」( `outreach-composer`)を書いています。 他の人2つまで: "私のファネルを満たす"( `/grow-pipeline` )または「CRMを更新する」( `crm-autopilot` )。 最高の3つ、所有者がこのセッションを前に低下させるものをスキップします。

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: call-list
description: Builds today's call list. Runs lead-triage to rank the top-5 leads most worth calling, supplies talking points from email history, blocks time on the calendar, and drafts follow-up messages. Trigger on "call list," "who am I calling today," "top five to call today," or "block time for calls." An owner who wants leads scored or ranked with no calendar blocks routes to lead-triage directly. Accepts optional count and date arguments.
---

Run the lead prioritization. Scan the pipeline, rank by urgency and opportunity, pull relevant email context, and get the owner ready to make calls.

Parse arguments:
- `--n` (default: `5`) — number of leads to surface (1–10)
- `--date` (default: today) — date to build the call list for (`YYYY-MM-DD`)

## Step 1 — Pipeline scan (lead-triage)

Run the `lead-triage` skill workflow for the pull and the scoring — it owns the HubSpot field list, the four-dimension model, the note-body urgency fetch, the flat-score guard, and the enrichment leg (with Apollo or Clay connected, company fit for leads that have no company on file — metered, so lead-triage asks once about the credit cost; pass that question through to the owner rather than answering it). Do not rebuild any of that here. Then pull email threads from Mail for each surviving lead (last 3 emails per contact) for the talking points.

## Step 2 — Rank and select top N

Take lead-triage's ranking and select the top `--n` — always exactly `--n` when that many leads exist, regardless of pipeline size. For ties, prefer leads with unanswered inbound signals. If lead-triage reports flat scores, present its CRM-fact ladder order instead and say so.

For each selected lead, produce a call card:

```
{Rank}. {Contact Name} — {Company}
Deal: {currency code} {amount} | Stage: {stage} | Last contact: {X days ago}
Signal: {most recent activity}

TALKING POINTS
• {point from email/deal context}
• {point from email/deal context}
• {open question to ask}

GOAL FOR THIS CALL: {one sentence — advance to next stage / re-engage / close}
```

## Step 3 — Calendar block

For each lead on the list, offer to block 20 minutes on the owner's calendar for the target date.

Show the proposed calendar entries:
```
{time slot} — Call: {Contact Name} ({Company})
```

Wait for owner to confirm which calls to block before creating calendar events.

## Step 4 — Draft follow-ups

For any lead that has an unanswered email older than 3 days, draft a brief follow-up:
```
Subject: Re: {thread subject}

Hi {first name},

{One sentence referencing prior conversation}. {One sentence with a clear next step or question}.

{Sign-off}
```

## Connector failures

If HubSpot is unreachable, stop and tell the owner — lead scoring requires CRM data. If Mail is unreachable, skip the email-context pull in Step 1 and the follow-up drafts in Step 4, and note "Mail not connected — email context and follow-up drafts skipped" in output; calendar blocking in Step 3 still runs. If Google Calendar is unreachable, skip calendar blocking and note it. If the lead-data connector is unreachable or the owner declines the enrichment spend, company fit stays flat for leads with no company on file — say so in the output rather than presenting the order as fit-ranked.

## Approval gates

- **Never send emails automatically.** Present drafts for owner approval only.
- **Never create calendar blocks without owner confirmation** — show the proposed list first.
- **Never update HubSpot deal stages automatically.**

## Output

Present the ranked call list with talk tracks. Then show proposed calendar blocks and ask for confirmation. Then show follow-up drafts and ask which to send.

Alongside the chat summary — never replacing it — render the list as a CALL SHEET artifact using the house style (`../../shared/artifact-style.md`): something the owner prints and works from while dialing. Print-friendly rows, one per lead, each with the call goal and two or three short talking points, plus a blank outcome line to scribble on. This is a work sheet, not a dashboard — no stat tiles, no charts.

## Closing offer

Close with one line on what got built, then the single most relevant next step with its trigger phrase — usually "write this outreach" (`outreach-composer`) for the leads that need email instead of a call. Up to two others: "fill my funnel" (`/grow-pipeline`) or "update the CRM" (`crm-autopilot`). Max three, and skip anything the owner declined earlier this session.

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
