# 例: 既存の取引にメールをログアウト (happy path)

[総合目次](../../../../../README.md) ｜ [小規模事業の実務](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/crm-autopilot/reference/examples/log-email-happy-path.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/crm-autopilot/reference/examples/log-email-happy-path.md`

# 例: 既存の取引にメールをログアウト (happy path)

電子メールパスの作業シナリオ — 連絡先が存在し、取引は不当に解決します。アクティビティはきれいにログを記録します。

## 設定

- ユーザーは、件名「Acme Q2 価格フォローアップ」でメールスレッドを表示しています。
- スレッドは、ユーザと`sarah.lin@acme.com`の3つのメッセージが最後の2日間に渡されます。
- `sarah.lin@acme.com` は HubSpot の既存の連絡先です。
- 彼女は正確に1つのオープン取引に関連しています:「アクメQ2拡張」(プロポサル送信、USD 18K、クローズド日付5月15日)

## ユーザは言う

> 「この糸を取引に追加」

## スキルの行動

**ステップ1 — 意図を特定します。**
電子メールパス(ユーザーは「このスレッド」と述べた。)

**ステップ2 — コンテキストを収集します。**
スレッドを読みます。 件名:「Acme Q2の価格はフォローアップ」。 Sarahの最新のメッセージ(昨日、4:12pm):*「確認済み、USD 360 /シートで50席。 署名されたSOW金曜日を送信する」* 主な外部連絡先:`sarah.lin@acme.com`。

**ステップ3 — コンタクト+取引を解決します。**
見栄え `sarah.lin@acme.com` → コンタクトは(サラ・リン、アカム株式会社)。彼女に関連したオープン取引を見つけます:まさに「アクメQ2拡張」。マッチは無縁です。

**ステップ4 — 実行します。**
アクメQ2拡張に関するメールアクティビティを書く:
- `hs_email_subject` : アクメQ2価格設定フォローアップ
- `hs_email_text` : 「サラはUSD 360/seat(USD 18K)で50席確認しました。金曜日にSOWのサインをしました」
- `hs_timestamp` : 昨日, 4:12pm
- 担当:サラ・リン
- 関連する取引: アカムQ2拡張

**ステップ5 — 承認ゲート。**
既に存在している連絡先、作成の通知は必要ありません。 アクティビティの書き込みはインラインで行われます。 ユーザーが明示的に尋ねたため、別のゲートはありません。

**ステップ6 — レポート。**

> ログオンしたメールアクティビティをAcme Q2拡張に:
> ※「サラは、USD 360/シート(USD 18K)で50席確認済み。金曜日にSOWのサイン入り」*
> 昨日のタイムスタンプ 4:12PM. 連絡なし作成 — Sarah は既に契約上だった.
> [HubSpot:Acme Q2拡張]

## 幸せの道をつくる

- 単一の非包囲的な取引の関連付け — 必要な不審なマッチ無し
- 既に存在している連絡先 — 作成フローなし
- スレッドの主題は記述的です。 - 活動タイトルの使用可能なアスイズ
- 概要は、完全なスレッドのトランスクリプトではなく、決定と数字に焦点を当てます

---

<details>
<summary>原文を開く</summary>

````text
# Example: log email to an existing deal (happy path)

A worked scenario for the email path — contact exists, deal resolves unambiguously, activity logs cleanly.

## Setup

- User is viewing an email thread with subject "Acme Q2 pricing follow-up"
- Thread has three messages between the user and `sarah.lin@acme.com` over the last two days
- `sarah.lin@acme.com` is an existing contact in HubSpot
- She is associated to exactly one open deal: "Acme Q2 Expansion" (proposal sent, USD 18K, close date May 15)

## User says

> "Add this thread to the deal."

## Skill behavior

**Step 1 — Identify intent.**
Email path (user said "this thread").

**Step 2 — Gather context.**
Reads the thread. Subject: "Acme Q2 pricing follow-up." Latest message (yesterday, 4:12pm) from Sarah: *"Confirmed, 50 seats at USD 360/seat works. Sending the signed SOW Friday."* Primary external contact: `sarah.lin@acme.com`.

**Step 3 — Resolve contact + deal.**
Looks up `sarah.lin@acme.com` → contact exists (Sarah Lin, Acme Corp). Finds open deals associated to her: exactly one, "Acme Q2 Expansion." Match is unambiguous.

**Step 4 — Execute.**
Writes an email activity on Acme Q2 Expansion:
- `hs_email_subject`: Acme Q2 pricing follow-up
- `hs_email_text`: "Sarah confirmed 50 seats at USD 360/seat (USD 18K). Signed SOW coming Friday."
- `hs_timestamp`: yesterday, 4:12pm
- Associated contact: Sarah Lin
- Associated deal: Acme Q2 Expansion

**Step 5 — Approval gate.**
Contact already existed, no creation announcement needed. Activity write happens inline — no separate gate because the user explicitly asked.

**Step 6 — Report.**

> Logged email activity to Acme Q2 Expansion:
> *"Sarah confirmed 50 seats at USD 360/seat (USD 18K). Signed SOW coming Friday."*
> Timestamped yesterday 4:12pm. No contact created — Sarah was already on the deal.
> [HubSpot: Acme Q2 Expansion]

## What makes this the happy path

- Single unambiguous deal association — no fuzzy match needed
- Contact already existed — no creation flow
- Thread subject is descriptive — usable as-is for activity title
- Summary focuses on decisions and numbers, not full thread transcript
````

</details>
