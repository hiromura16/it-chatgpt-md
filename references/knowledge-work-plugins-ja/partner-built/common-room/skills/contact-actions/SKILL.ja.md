# 連絡先の情報を扱う

[総合目次](../../../../README.md) ｜ [Common Roomによる顧客調査](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/common-room/skills/contact-actions/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/common-room/skills/contact-actions/SKILL.md`

## 定義情報

- 登録名　`contact-actions`
- 用途　「連絡先のセットで行動する - 連絡先、セグメント、フィルタ、またはシグナルを示すすべての人: オーディエンスをビルドしてクリーンアップし、それをプレビューし、シーケンスやSalesforceキャンペーンにそれらを登録し、コールリストに追加したり、CRMにエクスポートしたり、連絡先ごとに結果を報告します。 先ほどの走行方法も確認します。 コールリストに「署名者」を「署名者」と「連絡先」の「連絡先」を「入力」で「プッシュ [セグメント]、 「コールリストに「コールブリッツを実行」、 「エクスポート [連絡先]をSalesforceにエクスポート」、 「通過する」、 「失敗しました [コンタクト]」。」


# コンタクトアクション

オーディエンスをアクションに変えます。値がオーディエンスです。誰が、誰が左からなければならないのか、そしてアクションをシグナルに合わせる必要があります。アクション自体は1つのステップであり、すべての実行端は連絡先ごとに結果を持ちます。

パーソナライズされたメッセージで連絡先を名前付けた1〜10名の場合、最初に添付文書を作成して登録します。

**会社の文脈** とは、ユーザーが販売している会社と、それが(その ICP) に売る人を意味します。ステップがそれを使用したときにのみそれをロードします(フィット、ICP または位置決め)、単なる検索ではありません。 `Me.company` 会社の名前、ドメイン、および要約を与えます。 それが空の場合、組織として会社を調べて、Webを検索します。 どちらのヘルプも、セッションごとに一度ユーザーを尋ねます。

## ステップ0:Contextをロードする

ユーザーのセグメントの`Me`オブジェクトを取得します。 売り手がより広いものを求める場合を除き、オーディエンスを「マイ・セグメント」にデフォルトで表示します。

## ステップ1:オーディエンスを定義する

実行は、まさに1つを要します。
- **名称: コンタクト (1–50):** コンタクトIDは、commonroom_list_objects で確認します。Common Room にない人は、まずcommonroom_create_object で保存しなければなりません。ジョブを変更したチャンピオンは、時計リストで承認された売り手を動かします。連絡先の名前としてそれらを渡します。
- **セグメント、フィルタまたは信号(最大1,000):** コンタクトフィルタをビルドします。フィールド名と値のチェックは、commonroom_get_catalog でチェックしてください。

| 売主 言う | フィルター |
|-------------|-----------|
| 「今週の料金表を閲覧」 | 過去7日間のウェブサイト訪問/見込み客に連絡する |
| 「ハイインテント」 | リードスコアのパーセンシー、意図的なトピック、またはワークスペースの意図したスコア |
| 「エンタープライズセグメント」 | セグメント会員 |
| 「ウェビナーを添付」 | アクティビティの種類と日付、またはリストが保存されたセグメント |
| 「IPCアカウントで」 | 組織は、会社コンテキストからIPCのフィルタをフィルタリングします |

信号があいまい(「応急連絡」)の場合、コンクリートフィルターをご提案し、確認します。

## ステップ2:聴衆をきれいにする(フィルターラン)

売主がそうでなければ、これらの除外を追加し、追加したものをリストします。
- **顧客サービス** — ネットニューアウトリーチ
- **チームメイト**
- **不利な** — 目的地のメール(シーケンス)や電話(コールリスト)なしで連絡
- **最近シーケンス** — 最後の30日間に送られた連絡先、ワークスペースがフィルタとして露出する

このワークスペースのフィルタとして除外を表現できない場合は、その代わりに静かにそれをスキップすると言う。

オプトアウトした連絡先は、すべてのオーディエンスから残っているため、プレビューに表示されず、通話リストに追加またはエクスポートすることができません。

## ステップ3:プレビュー(フィルターラン)

実行 commonroom_list_objects 最後のフィルターと `"recordCount"` のプロパティで合計. カウントを表示, プレーン言語フィルタ要約, 除外, それぞれ修飾された信号で5〜10サンプル行. 以上 1,000 一致, それを絞ります; アクションは、実行を拒否します. 5 試合よりも少ない場合, それを拡張するために提供.

## ステップ4:アクション、目的地、および性別を選ぶ

| ゴール | 対応 | メッセージを送信する |
|------|--------|-----------------|
| シーケンス、アカデミア、フロー(アウトリーチ、セールスロフト、ハブスポット、ゴン、アポロ、グルーヴ、ノーク、スマートリード、Zoomエンゲージ) | enroll_in_sequence | はい、今とシーケンスのスケジュール |
| HubSpot ワークフロー | enroll_in_sequence | ワークフローの自動化(プロパティの更新、タスク、メール)を実行します。メール送信ではなく、それを次のように記述します |
| Salesloft AIメールタスク(RoomieAIがオーナーのレビューをメールで送信し、Salesloftから送信する) | enroll_in_sequence | いいえ。担当者が送信する |
| Salesforceキャンペーン | enroll_in_sequence | 顧客のオートメーションを始めることができます |
| ダイアラーコールリスト | add_to_call_list | いいえ |
| CRMで作成または更新 | export_to_crm | いいえ。既存のレコードにフィールドを上書きします |
| 人を追加 アウトリーチ 見通しとして, 順序なし | export_to_crm | いいえ |

commonroom_list_action_destinations で、そのアクション: `kind: provider` 接続されたプロバイダーをリスト (CRMエクスポート用, プロバイダ ID は宛先です)。 `kind: destination` プロバイダーのシーケンス、キャンペーン、コールリストのリストを一覧表示する。 `kind: sender` 送信できるリスト Apollo、HubSpot、Groove、Nooks、Outreach、Salesloft、Gong のエンロールメントは、送信者を必要とします。 Zoomエンゲージは、デフォルトで売り手として送信します。 Salesloft AI メールタスクには、キューが取得する Salesloft ユーザーが必要です。 HubSpot のワークフローは送信者を一切受けません。export_to_crm から Salesloft または Outreach には、セールスロフト ユーザーや Outreach メールボックスがユーザーを所有しています。 ゴン、ハブスポット、アウトリーチ、Zoomエンゲージは、宛先をリストするときに送信者を渡します。

一つの宛先を返し、なぜかと言う。アクションカテゴリが許可されていない場合、停止:ワークスペース管理者は設定> OAuthクライアント>許可された行動の下でそれを許可することができます。

## ステップ5:メッセージ(登録、連絡先を名前付け)

宛先がRoomieAIプロンプトを使用している場合は、まず最初にメッセージを確認するように提供 commonroom_get_message_drafts , コールごとの10の連絡先は、すべての名前付き連絡先が覆われているまで、販売者の編集を適用します。 編集は、連絡先に保存され、後で登録で再利用されます。 フィルターランは編集を運ぶことができません。 RoomieAIは、保存された編集なしで連絡先にメッセージを送信するときにメッセージを書き込みます。 そう。

Salesloft AI のメールタスクでは、ドラフトはプレビューのみです。実行からメッセージを省略し、送信する前に Salesloft でメールを編集するために売り手に指示します。

## ステップ6:確認して実行する

売り手の承認なしに実行しないでください。 承認は、オーディエンス(またはカウントとフィルタ)、アクション、目的地、送信者、および編集されたメッセージをカバーし、その宛先に何ができないかを説明します。シーケンス、経年、フローは、今やスケジュールで実際のアウトリーチを送信し、HubSpotワークフローは独自の自動化を実行し、独自の電子メールを送信することができます。 Salesloft AIメールタスクは、担当者がレビューとレビューのためのメールをキューに入れ、それを自分で電子メールに送ることができます。 送信, CRMエクスポートは、既存のレコード上のフィールドを上書き, 編集されたRoomieAIメッセージは、後で登録のための連絡先に滞在します, そして、RoomieAIは、送信時に保存された編集なしで任意のメッセージを書き込みます:

> "**価格の意図 — Q4**(アウトリーチ)の214連絡先を登録し、jane@acme.comから送信します。 これは、シーケンスのスケジュールに実際のメールを送ります。 先に進むか?

次に、 commonroom_enroll_in_sequence または commonroom_push_contacts を呼び出します。 runId と、フロントを拒絶する連絡先を報告します。 要求せずに2番目の実行をチェーンしないようにします。

## ステップ7:レポート結果

読みます commonroom_list_action_logs runId で, 続いて `nextCursor` `hasMore` 偽; 実行は最大を保持することができます 1,000 連絡先. アウトカムは、実行が開始された後に到着します。; ほとんどの場合、終了している場合, 言い、再び確認するために提供.

``````text
## [アクション] — 結果
**実行:** [runId]・[宛先]・[N]の連絡先
- 成功: [N]
- 失敗した: [N]
- 終了: [N]

| 失敗の理由 | コンタクト | 修正方法 |
|---|---|---|
``````

| 失敗 | 修正方法 |
|---------|-----|
| アクションカテゴリは許可されていません | ワークスペース管理者は、それを許可します |
| 電子メールや電話の欠如 | 連絡をスキップするか、または最初に詳細を見つけて保存します |
| 送信者不可 | 別の送信者を選ぶ 販売者は、使用する可能性があります |
| 提供者クォータは達しました | リセットを待ち、失敗した連絡先を再実行します |
| 許可拒否 | 売り手は管理者からの輸出許可を必要とします |

ログが示す理由だけを報告します。自動的に再試行しないでください:リピートは新しい実行を開始し、連絡先を2回登録することができます。原因が修正され、売り手が同意したら、失敗した連絡先のみを再実行するオファー。

## イヤーラーの実行をチェックする

今回の会話で起動した実行の外で「did を通る」か「why was [contact] が失敗した」については、読みます commonroom_list_action_logs によって `contactId` , によって `mine` または `workflowId` (名前でそれを見つける) commonroom_list_workflows )、同じ方法をまとめる。

---

<details>
<summary>原文を開く</summary>

````text
---
name: contact-actions
description: "Act on a set of contacts — named contacts, a segment, a filter, or everyone showing a signal: build and clean the audience, preview it, then enroll them in a sequence or Salesforce campaign, add them to a call list, or export them to the CRM, and report results for every contact. Also checks how earlier runs went. Triggers on 'put everyone who [signal] into [sequence]', 'enroll [contacts] in [sequence]', 'push [segment] to the call list', 'run a call blitz on [signal]', 'export [contacts] to Salesforce', 'did that go through', 'why did [contact] fail'."
---

# Contact Actions

Turn an audience into an action. The value is the audience — who qualifies, who must be left out — and matching the action to the signal. The action itself is one step, and every run ends with results per contact.

For one to ten named contacts with personalized messages, compose-outreach drafts first and then enrolls.

**Company context** means what the user's company sells and who it sells to (its ICP). Load it only when a step uses it (fit, ICP or positioning), not for plain lookups. `Me.company` gives the company's name, domains and a summary; if that's empty, look the company up as an Organization, then search the web; if neither helps, ask the user once per session.

## Step 0: Load Context

Fetch the `Me` object for the user's segments. Default the audience to "My Segments" unless the seller asks for a wider one.

## Step 1: Define the Audience

The run takes exactly one of:
- **Named contacts (1–50):** find their contact IDs with commonroom_list_objects. Anyone not in Common Room must be saved first with commonroom_create_object. Champions who changed jobs come from the moves the seller approved in watchlist; pass them as named contacts.
- **A segment, filter or signal (up to 1,000):** build a contact filter. Check field names and values with commonroom_get_catalog; never guess them.

| Seller says | Filter on |
|-------------|-----------|
| "visited the pricing page this week" | contact web visits to /pricing in the last 7 days |
| "high intent" | lead score percentile, intent topics, or the workspace's intent score |
| "in the Enterprise segment" | segment membership |
| "attended the webinar" | activity type and date, or the segment the list was saved to |
| "at ICP accounts" | organization filters for the ICP from the company context |

If the signal is ambiguous ("engaged contacts"), propose a concrete filter and confirm it.

## Step 2: Clean the Audience (Filter Runs)

Add these exclusions unless the seller says otherwise, and list the ones you added:
- **Customers** — for net-new outreach
- **Teammates**
- **Unreachable** — contacts without the email (sequences) or phone (call lists) the destination needs
- **Recently sequenced** — contacts sent to a sequence in the last 30 days, where the workspace exposes that as a filter

If an exclusion can't be expressed as a filter in this workspace, say so instead of skipping it silently.

Contacts who have opted out are left out of every audience, so they won't appear in previews and can't be enrolled, added to a call list or exported.

## Step 3: Preview (Filter Runs)

Run commonroom_list_objects with the final filter and `"recordCount"` in properties for the total. Show the count, a plain-language filter summary, the exclusions, and 5–10 sample rows with the signal that qualified each. If more than 1,000 match, narrow it; the action would refuse the run. If fewer than 5 match, offer to widen it.

## Step 4: Pick the Action, Destination and Sender

| Goal | Action | Sends messages? |
|------|--------|-----------------|
| Sequence, cadence or flow (Outreach, Salesloft, HubSpot, Gong, Apollo, Groove, Nooks, Smartlead, Zoom Engage) | enroll_in_sequence | Yes, now and on the sequence's schedule |
| HubSpot workflow | enroll_in_sequence | Runs the workflow's own automation (property updates, tasks, emails); describe it as that, not as an email send |
| Salesloft AI email task (a RoomieAI email the owner reviews and sends from Salesloft) | enroll_in_sequence | No; the rep sends it |
| Salesforce campaign | enroll_in_sequence | Can start the customer's own automation |
| Dialer call list | add_to_call_list | No |
| Create or update in the CRM | export_to_crm | No; overwrites fields on existing records |
| Add people to Outreach as prospects, without a sequence | export_to_crm | No |

With commonroom_list_action_destinations for that action: `kind: provider` lists connected providers (for a CRM export, the provider ID is the destination); `kind: destination` lists that provider's sequences, campaigns or call lists; `kind: sender` lists who can send. Enrollment in Apollo, HubSpot, Groove, Nooks, Outreach, Salesloft or Gong needs a sender; Zoom Engage sends as the seller by default; a Salesloft AI email task needs the Salesloft user whose queue gets it; HubSpot workflows take no sender; export_to_crm to Salesloft or Outreach needs the Salesloft user or Outreach mailbox who will own the people. For Gong, HubSpot, Outreach and Zoom Engage, pass the sender when listing destinations so personal flows and sequences show up.

Recommend one destination and say why. If the action category isn't allowed, stop: a workspace admin can allow it under Settings > OAuth clients > Allowed actions.

## Step 5: Messages (Enrollment, Named Contacts)

If the destination uses RoomieAI prompts, offer to review messages first with commonroom_get_message_drafts, 10 contacts per call until every named contact is covered, and apply the seller's edits. Edits are saved on the contact and reused in later enrollments. Filter runs can't carry edits; RoomieAI writes messages at send time for contacts without a saved edit. Say so.

For a Salesloft AI email task, drafts are a preview only: omit messages from the run, and tell the seller to edit the email in Salesloft before sending.

## Step 6: Confirm and Run

Never run without the seller's approval. One approval covers the audience (or count and filter), action, destination, sender and any edited messages, and says what can't be undone for that destination: a sequence, cadence or flow sends real outreach now and on its schedule, a HubSpot workflow runs its own automation and can send emails on its own, a Salesloft AI email task queues an email for the rep to review and send, a CRM export overwrites fields on existing records, edited RoomieAI messages stay on the contact for later enrollments, and RoomieAI writes any message without a saved edit at send time:

> "Enroll 214 contacts in **Pricing Intent — Q4** (Outreach), sending from jane@acme.com. This sends real emails on the sequence's schedule. Go ahead?"

Then call commonroom_enroll_in_sequence or commonroom_push_contacts. Report the runId and any contacts rejected up front. Never chain a second run without asking.

## Step 7: Report Results

Read commonroom_list_action_logs with the runId, following `nextCursor` until `hasMore` is false; a run can hold up to 1,000 contacts. Outcomes arrive after the run starts; if most are pending, say so and offer to check again.

```
## [Action] — Results
**Run:** [runId] · [destination] · [N] contacts
- Succeeded: [N]
- Failed: [N]
- Pending: [N]

| Failure reason | Contacts | Fix |
|---|---|---|
```

| Failure | Fix |
|---------|-----|
| Action category not allowed | A workspace admin allows it |
| Missing email or phone | Skip the contact, or find and save the detail first |
| Sender not allowed | Pick another sender the seller may use |
| Provider quota reached | Wait for the reset, then rerun the failed contacts |
| Permission denied | The seller needs export permission from an admin |

Only report reasons the log shows. Never retry automatically: a repeat starts a new run and can enroll contacts twice. Offer to rerun only the failed contacts once the cause is fixed and the seller agrees.

## Checking Earlier Runs

For "did that go through" or "why did [contact] fail" outside a run started in this conversation, read commonroom_list_action_logs by `contactId`, by `mine`, or by `workflowId` (find it by name with commonroom_list_workflows), and summarize the same way.
````

</details>
