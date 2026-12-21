# 見込み客を分類する

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/lead-triage/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/lead-triage/SKILL.md`

## 定義情報

- 登録名　`lead-triage`
- 版　`0.1.1`
用途
  スコアインバウンド HubSpot は、エンゲージメントシグナル、会社適合、緊急事態によってリードします
  マーカーは、今日の呼び出しに値する値をランク付けし、ポイントをドラフトします
  フォローアップ、オーナーが予約するカレンダーの時間をご提案。
  オーナーは、リードを優先、スコア、ランク付けするように依頼します。
  まず、" パイプラインについて尋ねます。ランクされたリードを望むように依頼します
  カレンダーのルートにブロックされた時間でコールリストに切り替える
  /call-list は、このスキルを最初に実行し、時間を本書する。


# リードトリアージ

## クイックスタート

HubSpotからインバウンドリードを引き出し、それらをスコアリングし、ポイントを話すとランク付けされたコールリストを表面にします。 フォローアップのDraftsとカレンダースロットを提案します。所有者の承認なしに、決して送ったり本をしたりしません。

``````text
ユーザ:「リードを優先する」
→ プルコンタクト:ライフサイクルステージリードまたはMQL、ステータス ¢ 未修飾
→ エンゲージメント、会社適合、緊急性、レジデンシーの各スコア
→ ランクリスト(サイズはボリュームに適応します)を話ポイントで返す
→フォローアップを草案化し、カレンダースロットを提案する
``````

## 作業の流れ

1. **HubSpot からリードをプルします。** 接触をフェッチする `lifecyclestage` = `Lead` または `MQL` および `hs_lead_status` の `Unqualified` . フィールドリストは[reference/hubspot-scoring.md](reference/hubspot-scoring.md)で使用します。 HubSpotが利用できなくなった場合 — インストールされていない、接続されていない、またはエラーが発生していない場合は、停止しないでください。 つまり、このファイルの下部にある「No HubSpot?」パスを実行してください。CSVエクスポートや粗い貼り付けリストを要求し、代わりにスコアをつけてください。
   - **空のポータルチェック。** プルがライフサイクルステージのゼロコンタクトを返すと、ポータルは空で、フィルタリングされていない。 ひとつのラインで、HubSpot 独自のセットアップを提供() `manage_onboarding` , アクション `SET_GOAL` )または「ハブスポットなし」パス、および何もポータル上のライフサイクルステージを診断しないでください。 カウントはテストです: `get_user_details` は `onboarded` フラグを返しますが、ポータルは `onboarded: false` を報告できます。また、数百の連絡先を保持している間、フラグだけはこの決定をしません。

2. **トリガーがあいまいかどうかを明確にします。** ユーザーが「パイプライン」のみを修飾子なしで言った場合は、次のように尋ねます。 「クイックパイプラインの概要(ディールステージ+合計値)または優先コールリスト?"* - その後、それに応じてルートします。 スコアは、ベア「パイプライン」につながりません。

3. **それぞれのリードをスコアします。** 四次元モデルを4次元モデルに適用する [reference/hubspot-scoring.md](reference/hubspot-scoring.md) :
   - **エンゲージメント** — 返信メール、開封、HubSpot のサイト訪問(30日前まで)
   - **会社の適合** — 業界と従業員のカウント対所有者の ICP (デフォルト:業界、従業員1〜50人)。 コンタクトレコードではなく、リードに関連付けられている会社からこれらを読んでください。スコアリングリファレンスを参照してください。 リードに関連した会社や鉛データコネクタ(ApolloまたはClay)が接続されていない場合、スコーリングリファレンスの濃縮脚は業界とリードのメールドメインからサイズを満たします。 メーターで計られる — 数行が濃くなり、クレジットのコストはいくらか、この実行のために所有者のはいだけに実行されると言います。 ここにCRMに書き戻すものはありません。
   - **緊急事態** — リード年齢、ステージの期間、 "緊急/ ASAP /期限/予算承認" を含むメモ。 キーワードチェックは、実際にコンタクト→ノート協会を介してノートボディを取得する必要があります。 スコアリング参照の「Fetch Note Body」セクションに従ってください。 ノートカウントだけではそれを消すことはできません。
   - **潜在刑事罰** — 最後のアクティビティが &lt;24 時間前 (今日の既読のタッチ) だったら、ポイントを差し引いた

   **スコアが実際に分離されているかどうかを確認します。** 最高で最低のコンポジットが10ポイント未満で異なる場合、CRMはランク上の信号はありません。 注文をランキングとして提示しないでください - スコアリング参照でフラットスコアパスを実行し、信号が空であることを言うと、代わりにCRM事実によって注文します。 偽のランキングは、所有者に間違った人を呼び出すように送信します。

4. **ランクリストを作成する。** 合成スコアで降下をソートします。リストのサイズをボリュームに適応します。
   - ≤10 鉛 → すべてを示す
   - 11～30 リード → ショートップ 5
   - >30 リード → ショートップ 8

   各リード名、会社名、スコア、一点の話ポイント、最後の活動要約。エンゲージメントシグナルがすべて>30日齢の場合、フラグ:*「エンゲージメントシグナルは主役で、冷間アウトリーチとしてアプローチ」*

5. **フォローアップドラフトを提供。** 回答: *「これらのいずれかのフォローアップをしたのか?」* もしそうなら、所有者のボイスに1つのメールを書いてください。 [共有ボイスプロファイル](../../shared/voice-profile.md) そのファイルがまだプロファイルを持っていない場合は、「サンプルがないとき」指示に従ってください - 所有者が満足していた3つのメールを尋ねます。 彼らが低下した場合、平原と中立を起草し、ドラフトは無声であると言う。 個性を発明してはならない。 草案を表示し、送信しないでください。 Mailが利用できなくなった場合、所有者が貼り付けるための件名と体としてチャットでドラフトを渡す - 完全な結果です。

6. **トリエージボードをアーティファクトとしてレンダリングします。** 短いチャット回答の後 — ではなく、ハウスアーティファクトスタイル( `../../shared/artifact-style.md`)を使用してHTMLページを構築します。各リードのコンポジットスコアを持つランクテーブル、列ごとの緊急ステータスピル(グッド/警告/クリティカル)、各リードの下にある会話ポイントライン。 フラットスコアパスが発射された場合、ページでそう言って、錠剤の色を中立にドロップします。

7. **カレンダースロットを提供します。** 回答: *「これらのいずれかのコールスロットを提示する」* はいの場合、次の2営業日で30分のウィンドウを開くためのカレンダーをチェックしてください(既存のイベントでスロットが無効になります。 リードあたり2つのオプションを調達します。 明示的な所有者承認なしにカレンダーイベントを作成しないでください。 カレンダーが利用できない場合は、所有者に2つまたは3つのウィンドウを提供して、発明時間ではなく使用することができることを尋ねてください。

## 承認ゲート

- **電子メールを送信しないでください。** ドラフトのみ; 所有者は、受信トレイから送信します。
- **ユーザーが承認するまでカレンダーイベントを作成しないでください。**
- **ライフサイクルステージを変更したり、リードを非修飾されないままに** 所有者が明示的に要求しない限り。
- **決して`Customer` か `Evangelist` のライフサイクルの接触を含んでいません** リードリストで。
- **ゼロリードがフィルタにマッチした場合** , なぜ説明し、使用しているライフサイクルの段階をチェックするために提供 — リストを製作しません。.

## 参考資料

- [reference/hubspot-scoring.md](reference/hubspot-scoring.md) — HubSpot フィールド名、スキャリングウェイト、ICP デフォルト
- [reference/gotchas.md](reference/gotchas.md) — エッジケース: スタットデータ、ゼロリード、パイプラインの妨害、顧客汚染
- [reference/examples/happy-path-triage.md](reference/examples/happy-path-triage.md) — ドラフトとスロット提案で7つのリードリストに出力

## 定休日 定休

トリアージが生成したものの1行で終了し、トリガーフレーズで最も関連性の高い次のステップ - 通常「コールリスト」( `/call-list`) )をランクの周りにカレンダーブロックを追加します。それらに合った2つまで: "このアウトリーチを書きます" ( `outreach-composer` ) または "CRMを更新する" ( `crm-autopilot` )。 3つ以上はなく、所有者がすでにこのセッションを拒否したことがない。

## HubSpot は、

リードリストを貼り付けたりアップロードしたりする - CSVエクスポートやラフリストの作品。 スコアリングと話すポイントは同じを実行します。 ランクされたコールリストは、CRMに書き込みの代わりにチャットプラスファイルとして戻ってきます。

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: lead-triage
version: 0.1.1
description: >
  Scores inbound HubSpot leads by engagement signals, company fit, and urgency
  markers, ranks the ones worth a call today with talking points, drafts the
  follow-ups, and proposes calendar times for the owner to book. Use when the
  owner asks to prioritize, score, or rank leads, asks "who should I call
  first," or asks about their pipeline. An ask that wants the ranked leads
  turned into a call list with time blocked on the calendar routes to
  /call-list, which runs this skill first and then books the time.
---

# Lead Triage

## Quick start

Pull inbound leads from HubSpot, score them, and surface a ranked call list with talking points. Drafts follow-ups and proposes calendar slots — never sends or books without owner approval.

```
User: "prioritize my leads"
→ Pull contacts: lifecycle stage Lead or MQL, status ≠ Unqualified
→ Score each across engagement, company fit, urgency, recency
→ Return ranked list (size adapts to volume) with talking points
→ Offer to draft follow-ups and propose calendar slots
```

## Workflow

1. **Pull leads from HubSpot.** Fetch contacts with `lifecyclestage` = `Lead` or `MQL` and `hs_lead_status` ≠ `Unqualified`. Use the field list in [reference/hubspot-scoring.md](reference/hubspot-scoring.md). If HubSpot is unavailable — not installed, not connected, or erroring — do not stop. Say so plainly and run the "No HubSpot?" path at the bottom of this file: ask for a CSV export or a rough pasted list, and score that instead.
   - **Empty portal check.** If the pull returns zero contacts of any lifecycle stage, the portal is empty, not filtered wrong. Say so in one line, offer HubSpot's own setup (`manage_onboarding`, action `SET_GOAL`) or the "No HubSpot?" path, and do not diagnose lifecycle stages on a portal with nothing in it. The count is the test: `get_user_details` returns an `onboarded` flag, but a portal can report `onboarded: false` while holding hundreds of contacts, so the flag alone never decides this.

2. **Clarify if trigger is ambiguous.** If the user said only "pipeline" without a qualifier, ask: *"Quick pipeline overview (deal stages + total value) or prioritized call list?"* — then route accordingly. Do not score leads on a bare "pipeline."

3. **Score each lead.** Apply the four-dimension model in [reference/hubspot-scoring.md](reference/hubspot-scoring.md):
   - **Engagement** — email replies, opens, site visits in HubSpot (last 30 days only)
   - **Company fit** — industry and employee count vs. owner's ICP (default: any industry, 1–50 employees). Read these from the company associated with the lead, not from the contact record — see the scoring reference. When leads have no associated company and a lead-data connector (Apollo or Clay) is connected, the enrichment leg in the scoring reference fills industry and size from the lead's email domain. It is metered — say how many rows it would enrich and what that costs in credits, and run it only on the owner's yes for this run. Nothing enriched is written back to the CRM from here.
   - **Urgency** — lead age, stage duration, notes containing "urgent / ASAP / deadline / budget approved". The keyword check requires actually fetching note bodies via the contact → notes association — follow the "Fetch note bodies" section of the scoring reference; the note count alone cannot fire it.
   - **Recency penalty** — subtract points if last activity was <24 hours ago (already touched today)

   **Then check whether the scores actually separated.** If the highest and lowest composite differ by less than 10 points, the CRM has no signal to rank on. Do not present the order as a ranking — run the flat-score path in the scoring reference, say plainly that the signals are empty, and order by CRM facts instead. A false ranking sends the owner to call the wrong person.

4. **Build the ranked list.** Sort descending by composite score. Adapt list size to volume:
   - ≤10 leads → show all
   - 11–30 leads → show top 5
   - >30 leads → show top 8

   For each lead: name, company, score, one-paragraph talking point, last activity summary. If engagement signals are all >30 days old, flag: *"Engagement signals are stale — approach as cold outreach."*

5. **Offer follow-up drafts.** Ask: *"Draft follow-ups for any of these?"* If yes, write one email per selected lead in the owner's voice per [the shared voice profile](../../shared/voice-profile.md). If that file has no profile yet, follow its "When there is no sample" instruction — ask for three emails the owner was happy with; if they decline, draft plain and neutral and say the drafts are un-voiced. Never invent a personality. Show drafts; do not send. If Mail is unavailable, hand the drafts over in chat as subject plus body for the owner to paste — that is a complete outcome.

6. **Render the triage board as an artifact.** After the short chat answer — never instead of it — build an HTML page using the house artifact style (`../../shared/artifact-style.md`): a ranked table with each lead's composite score in mono, an urgency status pill per row (good / warn / critical), and a talking-points line under each lead. If the flat-score path fired, say so on the page and drop the pill colors to neutral.

7. **Offer calendar slots.** Ask: *"Propose call slots for any of these?"* If yes, check Calendar for open 30-minute windows in the next two business days (avoid slots with existing events ±15 min). Propose two options per lead. Never create calendar events without explicit owner approval. If Calendar is unavailable, ask the owner for two or three windows they can offer and use those instead of inventing times.

## Approval gates

- **Never send an email.** Draft only; owner sends from their inbox.
- **Never create calendar events until approved by the user.**
- **Never change lifecycle stage or mark a lead Unqualified** unless the owner explicitly asks.
- **Never include `Customer` or `Evangelist` lifecycle contacts** in the lead list.
- **If zero leads match the filter**, explain why and offer to check what lifecycle stages are in use — do not fabricate a list.

## Reference

- [reference/hubspot-scoring.md](reference/hubspot-scoring.md) — HubSpot field names, scoring weights, ICP defaults
- [reference/gotchas.md](reference/gotchas.md) — edge cases: stale data, zero leads, pipeline disambiguation, customer contamination
- [reference/examples/happy-path-triage.md](reference/examples/happy-path-triage.md) — worked output for a 7-lead list with draft and slot proposal

## Closing offer

End with one line on what the triage produced, then the most relevant next step with its trigger phrase — usually "call list" (`/call-list`) to add calendar blocks around the ranking. Up to two others when they fit: "write this outreach" (`outreach-composer`) or "update the CRM" (`crm-autopilot`). Never more than three, and never re-offer something the owner already declined this session.

## No HubSpot?

Paste or upload the lead list — a CSV export or even a rough list works. Scoring and talking points run the same; the ranked call list comes back as chat plus a file instead of writing to the CRM.

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
