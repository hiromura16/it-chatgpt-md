# クリーンアップチェックリスト

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/crm-autopilot/reference/cleanup-checklist.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/crm-autopilot/reference/cleanup-checklist.md`

# クリーンアップチェックリスト

フィールド `crm-autopilot` トランザクションのクリーンアップ中にスキルチェック、各フラグを付けるために必要な証拠。この実行は、「ハブスポットをクリーンアップ」と「Salesforceをクリーンアップ」というユーザーが特定の取引にスコープ付けされたときに実行されます。

あらゆる項目を通した作業。レビューリストとして見つかり、ユーザーが承認したものだけを書きます。

**フィールド名は、HubSpotのフィールド名です。** Salesforce で同じチェックがこれらのフィールドをオンに `Opportunity` , 発見 → 説明 → dispatch_readonly 流れで `salesforce-fields.md` :

| チェック | HubSpot | Salesforce |
|---|---|---|
| 1. 最終アクティビティ | `notes_last_updated` | `LastActivityDate` (null = ログオンしたことはありません) |
| 2. 次のステップ | `hs_next_step` | `NextStep` |
| 3. ステージ | `dealstage` | `StageName` — フラグのみ、決して書きません |
| 4. 定休日 | `closedate` | `CloseDate` |
| 5. 株式について | `amount` | `Amount` — フラグのみ、決して書きません |
| 6. 関連する連絡先 | 取引関連団体 | `OpportunityContactRoles` サブクエリ; 欠落した人は、ロールが提案される前に `Contact` (または既存の未変換 `Lead` として報告) として作成されます |
| 7. 補足 | 取引上のメモ | `Task` と `Event` 機会に対するレコード; 明確にしているノートは新しいです `Task` と `Status` = 完了, 決して編集しません |

## 1. 最終活動日

**チェック:** 取引は `notes_last_updated` 関連する連絡先を関与する最新の実質の相互作用(電子メールまたは会議)よりも古い?

**フラグへの証拠:** 取引の連絡先の1つで、最後の14日でメールスレッドまたはカレンダーイベント、より新しい `notes_last_updated` .

**提案された行為:** 不足しているアクティビティをログにするためのオファー。 取引自体をマークしないでください。 アクティビティの更新をログに記録します。 `notes_last_updated` 自動的に.

## 2. 次のステップフィールド ( `hs_next_step` )

**チェック:** 現行の `hs_next_step` は、最新のメールや会議で合意されたものを反映していますか?

**フラグへの証拠:** フィールドは「価格設定をセンシング」と、その後のメールショーの価格が送られたと述べています。 または、フィールドは空白で、最近のミーティングは明示的に次のアクションを設定しています。

**提案された行為:** 新規値(または空白)を提示します。現在の → 提案されたサイドバイサイドを表示してください。

## 3. ディールステージ(Deal Stage) `dealstage` )

**チェック:** 最近のやり取りは、取引がステージに移動したことを示唆しています。例えば、提案が送信され、契約が署名されたか、競合他社に失ったのか?

**フラグへの証拠:** 「転送先を移動している」と「署名」のようなメール/ミーティングノートで言語を「competitor」に行き、会議の10年の変更。

**提案された行為:** **フラグだけ — ステージを自動的に変更しません。** 証拠を表面化し、ユーザーが決定する。

## 4. 定休日( `closedate` )

**チェック:** 最新メール/ミーティングでは、現在の競合と競合する更新されたタイムラインが参照されました `closedate` ?

**フラグへの証拠:** 「Q3へ進む」とか「月末までに署名する」とか、次の四半期まで遅れる」とか。

**提案された行為:** 更新日を調べる。現在の → 提案する。

## 5. 金額 ( `amount` )

**チェック:** 最近のメール/ミーティングには、異なる取引サイズが記載されていますか?

**フラグへの証拠:** 顧客による価格変更、会議の拡大範囲、または受理されたスコープの縮小

**提案された行為:** 更新された金額を調べる。現在の → 提案する。

## 6. 関連する連絡先

**チェック:** 最近のメールや取引に関連しない連絡先とのミーティングは、あるのでしょうか?

**フラグへの証拠:** ドメインが既存の取引連絡先のドメインと一致している、またはそのドメインが取引に合致していない場合、CCまたは会議の出席者を電子メールで送信します。

**提案された行為:** 取引に欠落した連絡先(s)を追加している。まだ存在していない場合は、最初にCRMで連絡先を作成します(セールスフォース:a `Contact`、その後 `OpportunityContactRole`;書き込み前に発表)。

## 7. ノート衛生

**チェック:** 現状を明らかにする90日以上経過したメモや活動はありますか?

**フラグへの証拠:** 未開演段階の取引で「顧客が失われた」と述べているか、または委託契約額を提示したメモ。

**提案された行為:** 現行のステートを明らかにする新しいメモを追加 — **編集や削除は絶対に行わない** 古いノート。 履歴を書き換えないでください。

## 出力形式

数値リストとして、各項目を表示している。
- フラグが付けられたもの
- 証拠(電子メールの件名+日付、またはタイトル+日付)
- 段階変更のための提案されたアクション(または「フラグのみ」)

承認項目を-itemかバルク承認によって要求して下さい。承認されるものだけを書きなさい。

---

<details>
<summary>原文を開く</summary>

````text
# Cleanup checklist

The fields the `crm-autopilot` skill checks during a deal cleanup, plus the evidence needed to flag each. This runs when the user says "clean up HubSpot," "clean up Salesforce," or "is this deal up to date" scoped to a specific deal.

Work through every item. Present findings as a review list; write only what the user approves.

**Field names below are HubSpot's.** On Salesforce the same checks read these fields on `Opportunity`, through the discover → describe → dispatch_readonly flow in `salesforce-fields.md`:

| Check | HubSpot | Salesforce |
|---|---|---|
| 1. Last activity | `notes_last_updated` | `LastActivityDate` (null = nothing ever logged) |
| 2. Next step | `hs_next_step` | `NextStep` |
| 3. Stage | `dealstage` | `StageName` — flag only, never written |
| 4. Close date | `closedate` | `CloseDate` |
| 5. Amount | `amount` | `Amount` — flag only, never written |
| 6. Associated contacts | deal associations | `OpportunityContactRoles` subquery; a missing person is created as a `Contact` (or reported as an existing unconverted `Lead`) before a role is proposed |
| 7. Notes | notes on the deal | `Task` and `Event` records against the opportunity; a clarifying note is a new `Task` with `Status` = Completed, never an edit |

## 1. Last activity date

**Check:** Is the deal's `notes_last_updated` older than the most recent real interaction (email or meeting) involving its associated contacts?

**Evidence to flag:** An email thread or calendar event in the last 14 days with one of the deal's contacts, newer than `notes_last_updated`.

**Proposed action:** Offer to log the missing activity. Don't mark the deal itself; logging the activity updates `notes_last_updated` automatically.

## 2. Next-step field (`hs_next_step`)

**Check:** Does the current `hs_next_step` still reflect what was agreed in the latest email or meeting?

**Evidence to flag:** The field says "send pricing" and a subsequent email shows pricing was sent. Or the field is blank and a recent meeting explicitly set a next action.

**Proposed action:** Propose a new value (or blank if the step is completed). Show current → proposed side-by-side.

## 3. Deal stage (`dealstage`)

**Check:** Do recent interactions suggest the deal has moved stage — e.g., proposal sent, contract signed, lost to a competitor?

**Evidence to flag:** Explicit language in email/meeting notes like "we're moving forward," "we signed," "we went with [competitor]," or a change in meeting cadence.

**Proposed action:** **Flag only — never change stage automatically.** Surface the evidence and let the user decide.

## 4. Close date (`closedate`)

**Check:** Has the latest email/meeting referenced a revised timeline that conflicts with the current `closedate`?

**Evidence to flag:** Phrases like "pushing to Q3," "we'll sign by end of month," or "delayed until next quarter."

**Proposed action:** Propose an updated date. Show current → proposed.

## 5. Amount (`amount`)

**Check:** Has the latest email/meeting mentioned a different deal size?

**Evidence to flag:** Explicit revised pricing in a pricing email, expanded scope in a meeting, or reduced scope the customer accepted.

**Proposed action:** Propose an updated amount. Show current → proposed.

## 6. Associated contacts

**Check:** Are there people on recent emails or meetings with the deal's contacts who aren't themselves associated to the deal?

**Evidence to flag:** An email CC or meeting attendee whose domain matches an existing deal contact's domain but who isn't on the deal.

**Proposed action:** Propose adding the missing contact(s) to the deal. Create the contact in the CRM first if they don't exist yet (Salesforce: a `Contact`, then an `OpportunityContactRole`; both announced before writing).

## 7. Notes hygiene

**Check:** Are there notes or activities older than 90 days that explicitly contradict the current deal state?

**Evidence to flag:** A note saying "customer is lost" on a deal still in an open stage, or a note with an outdated contract amount.

**Proposed action:** Add a new note clarifying the current state — **never edit or delete** the old note. Append, don't rewrite history.

## Output format

Present findings as a numbered list, each item showing:
- What was flagged
- The evidence (email subject + date, or meeting title + date)
- The proposed action (or "flag only" for stage changes)

Then ask for approval item-by-item or bulk-approve. Write only what's approved.
````

</details>
