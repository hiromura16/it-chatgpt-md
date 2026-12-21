# 例: 階段の取り込みをクリーンアップ

[総合目次](../../../../../README.md) ｜ [小規模事業の実務](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/crm-autopilot/reference/examples/cleanup-deal.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/crm-autopilot/reference/examples/cleanup-deal.md`

# 例: 階段の取り込みをクリーンアップ

クリーンアップパスの作業シナリオ — ユーザーは、特定の取引を監査するスキルを要求します, スキルの表面の調査と承認の待ち時間.

## 設定

- 取引:「アクメQ2拡張」 — ステージ「提案送信」、米ドル18K、クローズデイト5月15日、次のステップ「価格設定を留まって下さい」 `notes_last_updated` 22日前
- ディールには2つの関連連絡先があります:サラ・リンとベン・リバ
- サラとメールの最後の14日間は、Sarahが価格設定を確認した4月18日スレッド「Re: Acmeプライシング」を含み、「法的レビューラップが6月中旬になる前に署名します」と述べた。
- 4月20日(金)に「Acme — 法的レビュー・ウォークスルー」というタイトルのカレンダーイベントが、新しい人、 `maria.chen@acme.com` 、HubSpot ではなく、取引に含まれていません。
- 契約がステージを移動したことを電子メール、会議、またはノートは提案しません

## ユーザは言う

> 「Acme Q2拡張対応のクリーンアップ」

## スキルの行動

**ステップ1 — 意図を特定します。**
クリーンアップパス、名前付き取引にスコープ付け。

**ステップ2 — コンテキストを収集します。**
取引記録を引き出します。 サラとベンを含む最後の14日間からのメールスレッドをプルします。 同じウィンドウからカレンダーイベントを引きます。

**ステップ3 — 解決します。**
明示的に名前付けされたディールは、必要な解像度なしです。最近の電子メール/ミーティングの連絡先:サラ(オン契約)、ベン(オン契約)、マリアチェン(契約上ではなく、HubSpotで)。

**ステップ4 — クリーンアップチェックリストを歩く。**

スキルは何も書きません。このレビューリストを生成します:

> **クリーンアップレビュー — アクメQ2拡張**
>
> **1. 最終活動日。** ディールは22日間で表示されます。新しいアクティビティが見つかりました: Sarah(Re: Acmeプライシング)、 Apr 20 ミーティング(Acme — 法的レビューのウォークスルー)からの4月18日メール。NeitherはHubSpotに記録されています。
> **→ 提案:** 4月18日メールと4月20日のミーティングをこの取引でログアウトします。
>
> **2. 次のステップ分野。** 現在「定価」を提示。4月18日メールの料金表が送信され、サラが確認されました。
> **→ 提案:** `hs_next_step` : 「料金を支払わ」 → 「法的審査の通知を待ちます。」
>
> **3. ディールステージ。** 現在「プロポーズ・セント」の舞台の動きの証拠なし — サラは、*after*法的レビューに署名すると言っています。ステージは現実と一致しています。
> **→ フラグのみ — 変更なし。**
>
> **4. 定休日** 現在は5月15日。サラのメールは「6月中旬に進む」と言います。
> **→ 提案:** `closedate` : 5月15日 → 6月15日
>
> **5. 量。** 現時点ではUSD 18K. Apr 18のメールはUSD 360 = USD 18Kで50席確認済みです。変更は必要ありません。
> **→ アクションなし**
>
> **6. 関連する連絡先。** マリア・チェン( `maria.chen@acme.com`)は4月20日法的な審査会に出席しました。 取引ではありません。 HubSpot.
> **→ 提案:** 連絡をとり、契約に関連付ける。
>
> **7. ノート衛生。** 過去90日間に発生した不正なメモは認められません。
> **→ アクションなし**
>
> アイテム1、2、4、6を書けば承認するか、またはどの項目を指定してください。

**ステップ5 — 承認ゲート。**
ユーザーの待ち合わせ。ユーザーは「*」を4を除くすべての人に返し、クローズデイトだけを残して、彼女は楽観的であるかもしれない」*

**ステップ6 — 承認されたアイテムを実行します。**
- 電子メールのアクティビティとして4月18日メールをログに記録します
- 参加者のサラ、ベン、(新しく作成)マリアとのコール活動として4月20日会議をログに記録
- アップデート `hs_next_step` に "法的レビューのサインアップを待って"
- 更新しない `closedate`
- マリア・チェンの連絡先を作成し、契約に関連付ける

**レポート**

> アクメQ2拡張への変更を阻止:
> - ログオンした4月18日メールと4月20日コール活動
> - 次回のステップを「法的レビューのサインオフを待ちます」に更新しました
> - マリアチェン(maria.chen@acme.com)に連絡先を作成し、契約に追加
> お電話で変更のない日付を閉じます。
> リアルステージは、現実と一貫した位置で、変化が不要でした。
> [HubSpot:Acme Q2拡張]

## この例が示すもの

- フィールドチェックから `../cleanup-checklist.md` 1つの契約に適用される
- サイドバイサイド電流 → 提案された変化のあらゆる面でフラミングを提案
- ステージ変更は、フラグのみとして正しく保持
- ユーザーが選択的にアイテムを承認する - スキルは、正確な選択を表彰します
- 同じ承認サイクルに折りたまれたコンタクト作成

---

<details>
<summary>原文を開く</summary>

````text
# Example: clean up a stale deal

Worked scenario for the cleanup path — user asks the skill to audit one specific deal, skill surfaces findings and waits for approval.

## Setup

- Deal: "Acme Q2 Expansion" — stage "Proposal Sent," amount USD 18K, close date May 15, next step "send pricing," `notes_last_updated` 22 days ago
- Deal has two associated contacts: Sarah Lin and Ben Rivera
- Last 14 days of email with Sarah include an Apr 18 thread titled "Re: Acme pricing" where Sarah confirmed the pricing and said "we'll sign once our legal review wraps, should be mid-June"
- A calendar event on Apr 20 titled "Acme — legal review walkthrough" included a new person, `maria.chen@acme.com`, who is not in HubSpot and not on the deal
- No email, meeting, or note suggests the deal has moved stage

## User says

> "Clean up the Acme Q2 Expansion deal."

## Skill behavior

**Step 1 — Identify intent.**
Cleanup path, scoped to one named deal.

**Step 2 — Gather context.**
Pulls the deal record. Pulls email threads from the last 14 days involving Sarah and Ben. Pulls calendar events from the same window.

**Step 3 — Resolve.**
Deal explicitly named — no resolution needed. Contacts on recent emails/meetings: Sarah (on deal), Ben (on deal), Maria Chen (not on deal, not in HubSpot).

**Step 4 — Walk the cleanup checklist.**

Skill does NOT write anything yet. Produces this review list:

> **Cleanup review — Acme Q2 Expansion**
>
> **1. Last activity date.** Deal shows 22 days old. Newer activity found: Apr 18 email from Sarah ("Re: Acme pricing"), Apr 20 meeting ("Acme — legal review walkthrough"). Neither is logged to HubSpot.
> **→ Propose:** Log the Apr 18 email and the Apr 20 meeting as activities on this deal.
>
> **2. Next-step field.** Currently "send pricing." The Apr 18 email shows pricing was sent and confirmed by Sarah.
> **→ Propose:** `hs_next_step`: "send pricing" → "wait for legal review sign-off."
>
> **3. Deal stage.** Currently "Proposal Sent." No evidence of stage movement — Sarah said they'll sign *after* legal review. Stage is consistent with reality.
> **→ Flag only — no change.**
>
> **4. Close date.** Currently May 15. Sarah's Apr 18 email says "should be mid-June."
> **→ Propose:** `closedate`: May 15 → June 15.
>
> **5. Amount.** Currently USD 18K. Apr 18 email confirms 50 seats at USD 360 = USD 18K. No change needed.
> **→ No action.**
>
> **6. Associated contacts.** Maria Chen (`maria.chen@acme.com`) attended the Apr 20 legal review meeting. Not on the deal, not in HubSpot.
> **→ Propose:** Create the contact and associate to the deal.
>
> **7. Notes hygiene.** No conflicting notes found in the last 90 days.
> **→ No action.**
>
> Approve items 1, 2, 4, 6 to write? Or specify which ones.

**Step 5 — Approval gate.**
Waits for the user. User replies: *"Yes to all except 4 — leave close date alone, she might be optimistic."*

**Step 6 — Execute approved items.**
- Logs the Apr 18 email as an email activity
- Logs the Apr 20 meeting as a call activity with attendees Sarah, Ben, and (newly created) Maria
- Updates `hs_next_step` to "wait for legal review sign-off"
- Does NOT update `closedate`
- Creates Maria Chen contact and associates to the deal

**Report.**

> Wrote changes to Acme Q2 Expansion:
> - Logged Apr 18 email and Apr 20 call activities
> - Updated next step to "wait for legal review sign-off"
> - Created contact Maria Chen (maria.chen@acme.com) and added to deal
> Close date unchanged per your call.
> Deal stage was flagged as consistent with reality — no change needed.
> [HubSpot: Acme Q2 Expansion]

## What this example demonstrates

- Every field check from `../cleanup-checklist.md` applied to one deal
- Side-by-side current → proposed framing for every proposed change
- Stage change correctly held as flag-only
- User selectively approves items — skill honors the exact selection
- Contact creation folded into the same approval cycle
````

</details>
