# HubSpot フィールドとアクティビティの種類

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/crm-autopilot/reference/hubspot-fields.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/crm-autopilot/reference/hubspot-fields.md`

# HubSpot フィールドとアクティビティの種類

HubSpot の特定オブジェクト、プロパティ、アクティビティの種類は `crm-autopilot` スキルから読み書きします。ここにリストされているフィールドのみがインスコープ内にあります。つまり、HubSpot 以外のすべてが非接触です。

## 連絡先 — 書き込み

| 項目 | 使い方 |
|---------------|----------------------------------------------------------------------------------------|
| `email`       | 一見+重複のための第一次識別子。作成に常に置きました。 |
| `firstname`   | 電子メールの署名またはカレンダーから設定できるかどうかを招待します。不明な場合は空白のままにしてください。 |
| `lastname`    | 電子メールの署名またはカレンダーから設定できるかどうかを招待します。不明な場合は空白のままにしてください。 |
| `company`     | 利用可能な場合は、電子メールの署名ドメインまたはカレンダー組織から設定します。 |

他の連絡先プロパティを記述しないでください。所有者、ライフサイクルステージ、およびリードソースはユーザー管理フィールドです。

## 連絡先 — 読みます (検索用)

| 項目 | 使い方 |
|---------------|--------------------------------------------------------------------|
| `email`       | キーワードを検索します。 ケースを感心させる正確なマッチ。 |
| `firstname` · `lastname` · `company` | 周囲の解像度でユーザーに表示します。 |
| `hs_object_id`| 取引や活動と関連して使用. |

## ディール — 読みます (すべてのクリーンアップ + 解像度パス)

| 項目 | 使い方 |
|-----------------------------|----------------------------------------------------------|
| `dealname`                  | ユーザーに表示;電子メール/ミーティングトピックに対するfuzzyマッチに使用されます |
| `dealstage`                 | クリーンアップ中に読み取り専用 — フラグの矛盾、変更なし |
| `amount`                    | クリーンアップ中に読みます。最近の電子メール/ミーティングが変更を意味する場合のフラグ |
| `closedate`                 | クリーンアップ中に読みます。 出金時にフラグ |
| `hs_next_step`              | 更新プログラムをクリーンアップ中に読む+提案する |
| `hubspot_owner_id`          | ユーザに表示された;変更しない |
| `notes_last_updated`        | 屋台取引を検出するために使用します。これは、契約オブジェクトの HubSpot の "Last Activity Date" です。 `hs_lastactivitydate` プロパティはありません。 |
| 関連する連絡先 | 最近のメール/ミーティング参加者が取引中にあるかどうかを判断するために使用される |

## 取引 — 書き込み (クリーンアップパスのみ、承認)

| 項目 | ルール |
|-----------------|------------------------------------------------------------------|
| `hs_next_step`  | 更新を提起;明示的なユーザー承認のみで書き込む |
| `closedate`     | 更新を提起;明示的なユーザー承認のみで書き込む |
| `amount`        | 更新を提起;明示的なユーザー承認のみで書き込む |
| コンタクトアソシックス | 不足している契約者を追加して提案する。承認書のみ |

**決して書きません** `dealstage` , `pipeline` , `hubspot_owner_id` , または清掃中に任意のカスタムプロパティ. これらは、所有者管理されています.

## 活動 — 書き込み

| 活動のタイプ | によって使用される | フィールドセット |
|--------------------------------|----------------|--------------------------------------------------------------------------|
| メールエンゲージメント (Eメールエンゲージメント) `EMAIL` ) | 電子メールパス | `hs_email_subject` (スレッドの件名), `hs_email_text` (全スレッドではなく、), `hs_timestamp` (最新のメッセージ時間), 関連する連絡先(s) + 取引 |
| コールエンゲージメント(Call Partnership) `CALL` ) | コールパス | `hs_call_title` (イベントタイトル), `hs_call_body` (公開), `hs_call_duration` (カレンダーから), `hs_timestamp` (イベント開始), 関連する連絡先(s) + 取引 |
| 注意 ( `NOTE` ) | クリーンアップパス | `hs_note_body`(フィールド更新に合わない将来のレビューのために何かをフラグを立てるとき) |

HubSpotの標準的なエンゲージメント語彙を使用します。カスタムアクティビティタイプを発明しないでください。

## 協会規則

- あらゆる活動は、少なくとも1つの連絡先に取引と関連付ける必要があります。
- 活動ログ中に連絡先が作成されると、同じ操作でその連絡先を関連付けて、応答は連絡先と取引のタイムラインの両方に表示されます。
- 連絡が実際にそのメールスレッドまたはミーティングで参加者である場合を除き、活動ログフロー中に連絡先を関連付けないでください。

---

<details>
<summary>原文を開く</summary>

````text
# HubSpot fields and activity types

The specific HubSpot objects, properties, and activity types the `crm-autopilot` skill reads from and writes to. Only the fields listed here are in-scope for this skill — everything else in HubSpot is untouched.

## Contacts — write

| Field         | Usage                                                                                  |
|---------------|----------------------------------------------------------------------------------------|
| `email`       | Primary identifier for lookup + dedupe. Always set on creation.                        |
| `firstname`   | Set from email signature or calendar invite if available. Leave blank if unknown.      |
| `lastname`    | Set from email signature or calendar invite if available. Leave blank if unknown.      |
| `company`     | Set from email signature domain or calendar organization if available.                 |

Do not write any other contact properties. Owner, lifecycle stage, and lead source are user-managed fields — never overwrite.

## Contacts — read (for lookup)

| Field         | Usage                                                              |
|---------------|--------------------------------------------------------------------|
| `email`       | Search key. Case-insensitive exact match.                          |
| `firstname` · `lastname` · `company` | Displayed to the user during ambiguity resolution. |
| `hs_object_id`| Used for association with deals and activities.                    |

## Deals — read (all cleanup + resolution paths)

| Field                       | Usage                                                    |
|-----------------------------|----------------------------------------------------------|
| `dealname`                  | Displayed to the user; used for fuzzy match against email/meeting topic |
| `dealstage`                 | Read-only during cleanup — flag discrepancies, never change |
| `amount`                    | Read during cleanup; flag if recent email/meeting implies change |
| `closedate`                 | Read during cleanup; flag if outdated                    |
| `hs_next_step`              | Read + propose updates during cleanup                    |
| `hubspot_owner_id`          | Displayed to the user; never changed                     |
| `notes_last_updated`        | Used to detect stale deals. This is HubSpot's "Last Activity Date" on the deal object. There is no `hs_lastactivitydate` property — do not look for one |
| Associated contacts         | Used to determine whether recent email/meeting participants are on the deal |

## Deals — write (cleanup path only, with approval)

| Field           | Rule                                                             |
|-----------------|------------------------------------------------------------------|
| `hs_next_step`  | Propose updates; write only with explicit user approval          |
| `closedate`     | Propose updates; write only with explicit user approval          |
| `amount`        | Propose updates; write only with explicit user approval          |
| Contact assoc.  | Propose adding missing deal participants; write only with approval |

**Never write** `dealstage`, `pipeline`, `hubspot_owner_id`, or any custom property during cleanup. Those are owner-managed.

## Activities — write

| Activity type                  | Used by        | Fields set                                                               |
|--------------------------------|----------------|--------------------------------------------------------------------------|
| Email engagement (`EMAIL`)     | Email path     | `hs_email_subject` (thread subject), `hs_email_text` (summary, not full thread), `hs_timestamp` (latest message time), associated contact(s) + deal |
| Call engagement (`CALL`)       | Call path      | `hs_call_title` (event title), `hs_call_body` (summary), `hs_call_duration` (from calendar), `hs_timestamp` (event start), associated contact(s) + deal |
| Note (`NOTE`)                  | Cleanup path   | `hs_note_body` (when flagging something for future review that doesn't fit a field update) |

Use HubSpot's standard engagement vocabulary. Do not invent custom activity types.

## Association rules

- Every activity must associate to the deal AND to at least one contact.
- If a contact is created on-the-fly during activity logging, associate it to the deal in the same operation so the activity shows up on both the contact and deal timelines.
- Do not associate a contact to a deal during an activity-logging flow unless the contact is actually a participant in that email thread or meeting.
````

</details>
