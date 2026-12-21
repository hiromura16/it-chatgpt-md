# セールスフォースオブジェクト、フィールド、アクティビティタイプ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/crm-autopilot/reference/salesforce-fields.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/crm-autopilot/reference/salesforce-fields.md`

# セールスフォースオブジェクト、フィールド、アクティビティタイプ

Salesforceオブジェクトとフィールド `crm-autopilot` スキルが読み書きされ、
それらに到達する方法。ここにリストされているフィールドだけスコープ、すべて
オルガの他の部分は、単独で残っています。

**これらの名前の由来** 標準オブジェクトのAPI名、およびヘッドレス360
ツール契約 Salesforce が公開されました。 任意の操作名 `discover` リターンは
このファイルの上に真実.

---

## コネクターの仕組み

オーナーが追加する、Headless 360サーバーを介してSalesforceが到達
カスタムコネクタ(それは、各アドレスと独自のOAuthクライアントを持っているので、
プラグインマニフェストではない。4つのツールを露出し、すべてのステップを
このスキルは同じ3ビートフローです。

1. `discover` — 普通の単語で必要なもの(メールによる連絡先を見つける)
   「最近の活動無しで機会を開く」と「完了した呼び出しをログ化」。
   ランクされた操作を返します。
2. `describe` — 選択するもの。パラメーターと注文した手順を読んでください
   呼び出しの前に。これをスキップしないでください:パラメータ名は操作のことです、
   このファイルではない。
3. `dispatch_readonly` 読み方のために; `dispatch` 一つだけ書いて
   所有者は承認しました。 `dispatch` は、そのユーザーと署名されたユーザーとして実行されます
   アクセス、削除操作はなく、このスキルにマッチする
   第一ゲート。

形状のノートは `../../../shared/connector-call-shapes.md` にあります。

---

## コンタクト — 書き込み ( `Contact` )

| 項目 | 使い方 |
|---|---|
| `Email` | 一見と重複のためのプライマリ識別子。常に作成にセットします。 |
| `FirstName` | 電子メールの署名またはカレンダーから、利用可能な場合は招待します。 |
| `LastName` | Salesforce で必須。署名や招待状から、不明な場合は、作成前に依頼してください。 |
| `AccountId` | 会社は非曖昧な(既存のアカウントがメールドメインにマッチする)場合にのみ設定します。そうしないと空白のままにして言う。 |

他の連絡先フィールドは記述しないでください。 `OwnerId` 、 `LeadSource` 、および任意のカスタム
フィールドはユーザ管理です。

## 連絡先 — 読みます (検索用)

| 項目 | 使い方 |
|---|---|
| `Email` | キーワードを検索します。 Salesforceメールマッチングは、ケースインセンティブです。 |
| `FirstName` · `LastName` · `Account.Name` | 周囲の解像度で所有者に表示します。 |
| `Id` | とりあえず `WhoId` 人に対して記録された活動について |

人は、 `Contact` (未変換) ではなく `Lead` として存在することができます。検索
電子メールによる、 `IsConverted = false` リード側 — 変換されたリード
行は、主張し、そうでなければ、それがなった連絡先の横に一致します。 マッチ
未変換の `Lead` は鉛として報告され、活動が
と記録される `WhoId` = リードの `Id` **と なし 'WhatId`** — Salesforce
リードとオポチュニティを一緒に名前付ける活動を拒否します。 言う
リードが変換されると、そのリードがアンセットされ、そのリードが変換されます。

## 機会 — 読みます (すべてのクリーンアップと解像度パス)

| 項目 | 使い方 |
|---|---|
| `Name` | 所有者に表示;電子メールの主題または会合のタイトルに対して不審な一致 |
| `StageName` | クリーンアップ中に読み取り専用 — フラグの矛盾、変更なし |
| `Amount` | クリーンアップ中に読みます。最近のメールやミーティングが変更を及ぼす場合はフラグ |
| `CloseDate` | クリーンアップ中に読みます。 開いた機会に過去にフラグをつけてください |
| `NextStep` | クリーンアップ中の更新を読んで提案する |
| `OwnerId` → `Owner.Name` | 所有者に表示され、変更されることはありません |
| `IsClosed` | パイプライン フィルターを開く |
| `LastActivityDate` | スタトル・ディール検出。タスクとイベントを完成させ、 **記録に null がログオンし、ログオンしたアクティビティがない** — ネズミを最も静かな取引として扱います。 |
| `OpportunityContactRoles` (サブクエリ) | 参加者が機会にメールやミーティングの参加者がいるかどうか。子オブジェクトは、列ではなく: `SELECT Id, (SELECT ContactId, Role FROM OpportunityContactRoles) FROM Opportunity WHERE Id = ...` |

## 機会 — 書き込み (クリーンアップパスのみ、承認)

| 項目 | ルール |
|---|---|
| `NextStep` | 抽出された次のステップから提案される;承認だけに書かれている |
| `CloseDate` | 証拠が日付の名前を付けるとき、提案;承認書にのみ書かれている |
| `StageName`, `Amount` | **決してこのスキルで書かれていません。** 旗を差し引くと、ステージは、所有者が他の人々に報告する予測を促進 |

決して、不敬意を生じさせない。 決して閉じる。

## 活動 — 書き込み

| 活動内容 | オブジェクト | フィールド |
|---|---|---|
| コールセンター | `Task` | `Subject` , `Description` (要約, トランスクリプトなし), `ActivityDate` (実際の日付), `Status` = 完了, `TaskSubtype` = コール, `WhoId` (連絡先またはリード), `WhatId` (機会) |
| 電子メール | `Task` | 同じ, `TaskSubtype` = メール |
| 会議 | `Event` | `Subject` , `Description` , `StartDateTime` , `EndDateTime` (リアルタイム), `WhoId` , `WhatId` |

`WhoId` 連絡またはリードをとります `Id`; `WhatId` 意見やアカウントを取ります
`Id` . 単独で立ち向かう: 取引のみのアクティビティ ( `WhatId` セット, なし `WhoId` ) は
有効で、連絡先のみの1つです。 単一の制約は、リード
`WhoId` 空の必要 `WhatId` . 不定の行為と
取引から見えない; 取引が解決できない場合は、
取引が未設定であるという連絡先と言い表します。

## 協会規則

- コンタクトは機会を通し、機会に参加します `OpportunityContactRole` ;提案して下さい
  電子メールや会議にない参加者を追加
  機会は、無声に追加しません。
- コンタクトの会社が `AccountId` です。メールドメインが正確に1つマッチする場合
  口座は、提案する。もしも、どれもマッチしていなければ、空白のままにして言う
  です。

---

## Salesforce パスがここにできないもの

- **削除。** 運営が存在しない。そのスキルは、誰も望んでいたことはない。
- **任意の 1 つの読み取りで参加します。.** SOQLカバー 親子用ルックアップ(コンタクト→
  口座、機会→アカウント)と1つのレベルの子供サブクエリ(アン
  機会の連絡先の役割。 より広いものは2つの読み取りであり、レポート
  と言う。
- **ユーザーのアクセスをバイパスします。** `dispatch` 署名付き所有者として実行します。
  Salesforceで編集できないフィールドは、ここから編集できません。
  プラグインの失敗ではなく、エラーが報告されます。

---

<details>
<summary>原文を開く</summary>

````text
# Salesforce objects, fields, and activity types

The Salesforce objects and fields the `crm-autopilot` skill reads and writes,
and how it reaches them. Only the fields listed here are in scope; everything
else in the org is left alone.

**Source of these names.** Standard-object API names, plus the Headless 360
tool contract Salesforce published. Any operation name `discover` returns is
the truth over this file.

---

## How the connector works

Salesforce is reached through the Headless 360 server, which the owner adds
as a custom connector (it has a per-org address and its own OAuth client, so
it is not in the plugin manifest). It exposes four tools, and every step in
this skill is the same three-beat flow:

1. `discover` — say what you need in plain words ("find a contact by email",
   "open opportunities with no recent activity", "log a completed call").
   It returns ranked operations.
2. `describe` — the one you pick. Read its parameters and any ordered steps
   before calling. Never skip this: parameter names are the operation's,
   not this file's.
3. `dispatch_readonly` for any read; `dispatch` only for the one write the
   owner approved. `dispatch` runs as the signed-in user with that user's
   access, and there is no delete operation, which matches this skill's
   first gate.

Shape notes are in `../../../shared/connector-call-shapes.md`.

---

## Contacts — write (`Contact`)

| Field | Usage |
|---|---|
| `Email` | Primary identifier for lookup and dedupe. Always set on creation. |
| `FirstName` | From the email signature or calendar invite if available. |
| `LastName` | Required by Salesforce. From the signature or invite; if unknown, ask before creating — do not invent one. |
| `AccountId` | Set only when the company is unambiguous (an existing Account matching the email domain). Otherwise leave blank and say so. |

Do not write any other contact field. `OwnerId`, `LeadSource`, and any custom
field are user-managed.

## Contacts — read (for lookup)

| Field | Usage |
|---|---|
| `Email` | Search key. Salesforce email matching is case-insensitive. |
| `FirstName` · `LastName` · `Account.Name` | Shown to the owner during ambiguity resolution. |
| `Id` | The `WhoId` on any activity logged against this person. |

A person may exist as a `Lead` rather than a `Contact` (unconverted). Search
both by email, with `IsConverted = false` on the Lead side — a converted lead's
row persists and would otherwise match beside the Contact it became. A match
on an unconverted `Lead` is reported as a lead, and the activity is
logged with `WhoId` = the lead's `Id` **and no `WhatId`** — Salesforce
rejects an activity that names a Lead and an Opportunity together. Say the
deal is unset and that it attaches once the lead is converted.

## Opportunities — read (all cleanup and resolution paths)

| Field | Usage |
|---|---|
| `Name` | Shown to the owner; fuzzy-matched against the email subject or meeting title |
| `StageName` | Read-only during cleanup — flag discrepancies, never change |
| `Amount` | Read during cleanup; flag if a recent email or meeting implies a change |
| `CloseDate` | Read during cleanup; flag if in the past on an open opportunity |
| `NextStep` | Read, and propose updates during cleanup |
| `OwnerId` → `Owner.Name` | Shown to the owner; never changed |
| `IsClosed` | Open-pipeline filter |
| `LastActivityDate` | Stale-deal detection. Set by completed Tasks and Events; **null on a record with no logged activity ever** — treat null as the quietest deal, not as "no data" |
| `OpportunityContactRoles` (subquery) | Whether the email or meeting participants are on the opportunity. A child object, not a column: `SELECT Id, (SELECT ContactId, Role FROM OpportunityContactRoles) FROM Opportunity WHERE Id = ...` |

## Opportunities — write (cleanup path only, with approval)

| Field | Rule |
|---|---|
| `NextStep` | Proposed from the extracted next step; written only on approval |
| `CloseDate` | Proposed when the evidence names a date; written only on approval |
| `StageName`, `Amount` | **Never written by this skill.** Flag and defer; stage drives the forecast the owner reports to other people |

Never create an Opportunity unprompted. Never close one.

## Activities — write

| Activity | Object | Fields |
|---|---|---|
| Call | `Task` | `Subject`, `Description` (the summary, never the transcript), `ActivityDate` (the real date), `Status` = Completed, `TaskSubtype` = Call, `WhoId` (contact or lead), `WhatId` (opportunity) |
| Email | `Task` | Same, `TaskSubtype` = Email |
| Meeting | `Event` | `Subject`, `Description`, `StartDateTime` and `EndDateTime` (the real times), `WhoId`, `WhatId` |

`WhoId` takes a Contact or Lead `Id`; `WhatId` takes an Opportunity or Account
`Id`. Either may stand alone: a deal-only activity (`WhatId` set, no `WhoId`) is
valid, and so is a contact-only one. The single constraint is that a Lead
`WhoId` requires an empty `WhatId`. An activity with neither is orphaned and
invisible from the deal; if the deal cannot be resolved, log against the
contact and say the deal is unset.

## Association rules

- A contact joins an opportunity through `OpportunityContactRole`; propose
  adding a participant who is on the email or meeting but not on the
  opportunity, never add silently.
- A contact's company is `AccountId`. If the email domain matches exactly one
  Account, propose it; if it matches none or several, leave it blank and say
  so.

---

## What the Salesforce path cannot do here

- **Delete.** No operation exists; the skill never wanted one.
- **Arbitrary joins in one read.** SOQL covers parent lookups (contact →
  account, opportunity → account) and one level of child subquery (an
  opportunity's contact roles); anything wider is two reads, and the report
  says so.
- **Bypass the user's own access.** `dispatch` runs as the signed-in owner.
  A field they cannot edit in Salesforce cannot be edited from here either,
  and the error is reported as that, not as a plugin failure.
````

</details>
