# 例: 不在な連絡先でコールをログアウト

[総合目次](../../../../../README.md) ｜ [小規模事業の実務](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/crm-autopilot/reference/examples/log-call-happy-path.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/crm-autopilot/reference/examples/log-call-happy-path.md`

# 例: 不在な連絡先でコールをログアウト

コールパスの作業シナリオ — カレンダーイベントには3名が参加しており、そのうち1つはハブスポットにはまだありません。

## 設定

- ユーザーは、30分Googleミートが10時00分に「アメ — テクニカルディープダイブ」と題した。
- カレンダーの参加者は招待します: ユーザ, `sarah.lin@acme.com` , `ben.rivera@acme.com`
- Sarah Linは、既存の HubSpot のコンタクトを「Acme Q2 拡張」取引に提供しています。
- ベン・リベラは HubSpot では使用できません
- アクメQ2拡張契約は、サラの唯一のオープン取引です

## ユーザは言う

> 「この呼び出しをログアウト」

## スキルの行動

**ステップ1 — 意図を特定します。**
コールパス。特定のイベント名は、最終24時間で最新の完了した会議に戻ります。

**ステップ2 — コンテキストを収集します。**
10:00～「アメ・テクニカル・ディープ・ダイビング」イベントをご覧いただけます。 進行前に、ユーザー確認をしてください。

> *「午前10時～午前10時～正解」から「アメ―技術深層潜水」の呼び出しをログに記録する*

ユーザが確認する。

イベント情報: 外部参加者30分 `sarah.lin@acme.com` とりあえず `ben.rivera@acme.com` . イベントの記述無し。

**ステップ3 — コンタクト+取引を解決します。**
- 見栄え `sarah.lin@acme.com` → 存在(アメQ2拡張のサラリン)。
- 見栄え `ben.rivera@acme.com` → 存在しない。
- コンタクト作成を発表:

> ※「Ben Rivera(ben.rivera@acme.com)は、HubSpotにはありません。連絡先の作成とAcme Q2拡張契約への関連付け」*

連絡をとって作成する `email` , `firstname: Ben` , `lastname: Rivera` , `company: Acme` (メールドメインから委託)。 取引に関連する。

取引の解像度:サラの唯一のオープン取引は、Acme Q2拡張です。 - 比類のないマッチ。

**ステップ4 — 実行します。**
コールアクティビティをAcme Q2拡張に書き込む:
- `hs_call_title` : アッメ — 深層ダイビング
- `hs_call_body` : 「会議開催、メモ追加」 (カレンダーイベントの説明なし、プレースホルダーはユーザーに対して詳細を追加するために知っている)
- `hs_call_duration` : 30分
- `hs_timestamp` お電話にてのご予約は、お電話にて承ります。
- 弁護士・弁理士等: サラ・リン、ベン・リバ
- 関連する取引: アカムQ2拡張

**ステップ5 — 承認ゲート。**
書面による連絡作成前に通知書を発行しました。ユーザの明示的な「この呼び出しをログ」リクエストごとにアクティビティ書き込みがインライン化されます。

**ステップ6 — レポート。**

> コールアクティビティをAcme Q2拡張にログオン:
> ※「アメ — テクニカルディープ・ダイビング」(30分、10:00am)*
> 新規連絡先: Ben Rivera(ben.rivera@acme.com) — 取引に関連する。
> コールボディはプレースホルダーです。注文時にメモを追加してください。
> [HubSpot:Acme Q2拡張]

## この例が示すもの

- ユーザーがイベントを指定しないときに最も頻繁に表示される
- 不当な状況を操作する前に確認
- 電子メールドメインから不当な会社との連絡
- ミーティングノートが存在しないときに、ユーザー通知でプレースホルダー本体
- 複数の連絡先(既存の+新しく作成)を同じ活動に関連付ける

---

<details>
<summary>原文を開く</summary>

````text
# Example: log a call with a missing contact

Worked scenario for the call path — calendar event has three attendees, one of them isn't in HubSpot yet.

## Setup

- User just finished a 30-minute Google Meet titled "Acme — technical deep dive" at 10:00am
- Attendees on the calendar invite: the user, `sarah.lin@acme.com`, `ben.rivera@acme.com`
- Sarah Lin is an existing HubSpot contact on the "Acme Q2 Expansion" deal
- Ben Rivera is NOT in HubSpot
- The Acme Q2 Expansion deal is the only open deal for Sarah

## User says

> "Log this call."

## Skill behavior

**Step 1 — Identify intent.**
Call path. No specific event named — falls back to the most recent completed meeting in the last 24 hours.

**Step 2 — Gather context.**
Finds the "Acme — technical deep dive" event from 10:00am. Confirms with the user before proceeding:

> *"Logging the 'Acme — technical deep dive' call from 10:00am this morning — correct?"*

User confirms.

Reads event details: 30 minutes, external attendees `sarah.lin@acme.com` and `ben.rivera@acme.com`. No description on the event.

**Step 3 — Resolve contact + deal.**
- Looks up `sarah.lin@acme.com` → exists (Sarah Lin, on Acme Q2 Expansion).
- Looks up `ben.rivera@acme.com` → does not exist.
- Announces contact creation:

> *"Ben Rivera (ben.rivera@acme.com) isn't in HubSpot. Creating the contact and associating to the Acme Q2 Expansion deal."*

Creates the contact with `email`, `firstname: Ben`, `lastname: Rivera`, `company: Acme` (inferred from email domain). Associates to the deal.

Deal resolution: Sarah's only open deal is Acme Q2 Expansion — unambiguous match.

**Step 4 — Execute.**
Writes a call activity on Acme Q2 Expansion:
- `hs_call_title`: Acme — technical deep dive
- `hs_call_body`: "Meeting held; notes to be added." (No description on the calendar event; placeholder surfaced to user so they know to add detail.)
- `hs_call_duration`: 30 min
- `hs_timestamp`: 10:00am today
- Associated contacts: Sarah Lin, Ben Rivera
- Associated deal: Acme Q2 Expansion

**Step 5 — Approval gate.**
Announced the contact creation before writing. Activity write is inline per the user's explicit "log this call" request.

**Step 6 — Report.**

> Logged call activity to Acme Q2 Expansion:
> *"Acme — technical deep dive" (30 min, 10:00am)*
> Created new contact: Ben Rivera (ben.rivera@acme.com) — associated to the deal.
> Call body is a placeholder — add your notes if you want them on the deal timeline.
> [HubSpot: Acme Q2 Expansion]

## What this example demonstrates

- Fallback to most-recent-meeting when the user doesn't specify an event
- Confirmation before acting on inferred context
- Contact creation with inferred company from email domain
- Placeholder body with user notification when no meeting notes exist
- Associating multiple contacts (existing + newly created) to the same activity
````

</details>
