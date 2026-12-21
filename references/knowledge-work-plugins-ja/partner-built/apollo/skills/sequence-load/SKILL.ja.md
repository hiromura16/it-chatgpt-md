# 連絡の流れに対象者を登録する

[総合目次](../../../../README.md) ｜ [Apolloによる営業支援](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/apollo/skills/sequence-load/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/apollo/skills/sequence-load/SKILL.md`

## 定義情報

- 登録名　`sequence-load`
- 用途　「フィントはマッチング基準を導き、Apolloのアウトリーチシーケンスに一括追加します。 豊かな処理、コンタクト作成、重複排除、および1つのフローへの登録」
- 利用者による呼び出し　`true`
- 引数の例　「[対象基準+シーケンス名]」


# シーケンス負荷

コンタクトをアウトリーチシーケンスに探し、豊かにし、ロードします。エンドツーエンドです。ユーザーは「$ARGUMENTS」でターゲティング基準とシーケンス名を提供します。

## 使用例

- `/apollo:sequence-load SaaS企業で20 VP販売を「Q1 Outbound」のシーケンスに追加`
- `/apollo:sequence-load フィンテックのスタートアップでSDRマネージャー → Cold Outreach v2`
- `/apollo:sequence-load リストシーケンス` (全ての利用可能なシーケンスを表示)
- `/apollo:sequence-load エンジニアリングディレクター、500人以上の従業員、米国 → デモフォローアップ`
- `/apollo:sequence-load 再ロード15は「エンタープライズパイプライン」につながります`

## ステップ1 — パース入力

「$ARGUMENTS」から、抽出物:

**ターゲティング基準:**
- 役職 → `person_titles`
- シニアレベル → `person_seniorities`
- 業界キーワード → `q_organization_keyword_tags`
- 会社規模 → `organization_num_employees_ranges`
- 所在地 → `person_locations` または `organization_locations`

**順序情報:**
- 配列名(「to」「into」、または「→」の後にテキスト)
- ボリューム — どの連絡先を追加するか (デフォルト: 10 を指定しない場合)

ユーザーが「リストシーケンス」と表示したら、ステップ2にスキップして利用可能なすべてのシーケンスを表示します。

## ステップ2 — シーケンスを見つける

対象のシーケンスを見つけるには、 `mcp__claude_ai_Apollo_MCP__apollo_emailer_campaigns_search` を使用します。
- 入出力からシーケンス名に `q_name` を設定する

マッチや複数のマッチがない場合:
- 表に利用可能なすべてのシーケンスを表示: | 名前 | ID | ステータス |
- ユーザーが1つを選ぶように依頼する

## ステップ3 - メールアカウントを取得する

リンク先のメールアカウントをリストするためには、 `mcp__claude_ai_Apollo_MCP__apollo_email_accounts_index` を使用します。

- 1つのアカウントが一度に利用すれば自動的に使用して下さい
- 複数回の場合 → それらを表示し、送信するかどうかを尋ねる

## ステップ4 - マッチングの人々を見つける

ターゲティング基準で`mcp__claude_ai_Apollo_MCP__apollo_mixed_people_api_search`を使用します。
- 要求されたボリュームに`per_page`を設定(またはデフォルトで10)

プレビューテーブルで候補を提示します。

| # | 名称 | 件名 | 営業品目 | 所在地:東京都 |
|---|---|---|---|---|

問答: **「これらの[N]の連絡先を[Sequence Name]に追加しますか? これは[N] Apolloクレジットを消費し、豊かさのために消費します。」**

確認をお待ちください。

## ステップ5 - コンタクトをエンリッチして作成する

各承認された鉛のため:

1. **テリッヒ** — 利用する `mcp__claude_ai_Apollo_MCP__apollo_people_bulk_match` (コールあたり最大10個まで)
   - `first_name` , `last_name` , `domain` 各人
   - `reveal_personal_emails` 設定する `true`

2. **コンタクトを作成する** — 一人ひとりが豊かになる人のために、 `mcp__claude_ai_Apollo_MCP__apollo_contacts_create` と:
   - `first_name`, `last_name`, `email`, `title`, `organization_name`
   - `direct_phone` または `mobile_phone` 利用可能な場合
   - `run_dedupe` 設定する `true`

作成したすべての連絡先IDを収集します。

## ステップ6 — シーケンスに追加

で使用 `mcp__claude_ai_Apollo_MCP__apollo_emailer_campaigns_add_contact_ids`:
- `id` : 順序ID
- `emailer_campaign_id` : 同じシーケンス ID
- `contact_ids` : 作成した連絡先IDの配列
- `send_email_from_email_account_id` : 選択した電子メールアカウントID
- `sequence_active_in_other_campaigns` : `false` (安全デフォルト)

## ステップ7 — 入学確認

概要を表示:

---

**負荷されたシーケンスは首尾よく**

| 項目 | バリュー |
|---|---|
| 配列 | [お名前] |
| コンタクトを追加 | [アカウント] |
| 送信から | [メールアドレス] |
| クレジット使用 | [アカウント] |

**入会の連絡先:**

| 名称 | 件名 | 営業品目 | 電子メール |
|---|---|---|---|

---

## ステップ8 - 次のアクションを提供

ユーザに尋ねる:

1. **ロード** — 別のリードのバッチを見つけて追加
2. **レビューのシーケンス** — 順序の詳細と登録済み連絡先をすべて表示
3. **連絡を取り消す** — 利用する `mcp__claude_ai_Apollo_MCP__apollo_emailer_campaigns_remove_or_stop_contact_ids` 特定の連絡先を削除するために
4. **連絡をかける** — 再追加 `status: "paused"` と `auto_unpause_at` の日付

---

<details>
<summary>原文を開く</summary>

````text
---
name: sequence-load
description: "Find leads matching criteria and bulk-add them to an Apollo outreach sequence. Handles enrichment, contact creation, deduplication, and enrollment in one flow."
user-invocable: true
argument-hint: "[targeting criteria + sequence name]"
---

# Sequence Load

Find, enrich, and load contacts into an outreach sequence — end to end. The user provides targeting criteria and a sequence name via "$ARGUMENTS".

## Examples

- `/apollo:sequence-load add 20 VP Sales at SaaS companies to my "Q1 Outbound" sequence`
- `/apollo:sequence-load SDR managers at fintech startups → Cold Outreach v2`
- `/apollo:sequence-load list sequences` (shows all available sequences)
- `/apollo:sequence-load directors of engineering, 500+ employees, US → Demo Follow-up`
- `/apollo:sequence-load reload 15 more leads into "Enterprise Pipeline"`

## Step 1 — Parse Input

From "$ARGUMENTS", extract:

**Targeting criteria:**
- Job titles → `person_titles`
- Seniority levels → `person_seniorities`
- Industry keywords → `q_organization_keyword_tags`
- Company size → `organization_num_employees_ranges`
- Locations → `person_locations` or `organization_locations`

**Sequence info:**
- Sequence name (text after "to", "into", or "→")
- Volume — how many contacts to add (default: 10 if not specified)

If the user just says "list sequences", skip to Step 2 and show all available sequences.

## Step 2 — Find the Sequence

Use `mcp__claude_ai_Apollo_MCP__apollo_emailer_campaigns_search` to find the target sequence:
- Set `q_name` to the sequence name from input

If no match or multiple matches:
- Show all available sequences in a table: | Name | ID | Status |
- Ask the user to pick one

## Step 3 — Get Email Account

Use `mcp__claude_ai_Apollo_MCP__apollo_email_accounts_index` to list linked email accounts.

- If one account → use automatically
- If multiple → show them and ask which to send from

## Step 4 — Find Matching People

Use `mcp__claude_ai_Apollo_MCP__apollo_mixed_people_api_search` with the targeting criteria.
- Set `per_page` to the requested volume (or 10 by default)

Present the candidates in a preview table:

| # | Name | Title | Company | Location |
|---|---|---|---|---|

Ask: **"Add these [N] contacts to [Sequence Name]? This will consume [N] Apollo credits for enrichment."**

Wait for confirmation before proceeding.

## Step 5 — Enrich and Create Contacts

For each approved lead:

1. **Enrich** — Use `mcp__claude_ai_Apollo_MCP__apollo_people_bulk_match` (batch up to 10 per call) with:
   - `first_name`, `last_name`, `domain` for each person
   - `reveal_personal_emails` set to `true`

2. **Create contacts** — For each enriched person, use `mcp__claude_ai_Apollo_MCP__apollo_contacts_create` with:
   - `first_name`, `last_name`, `email`, `title`, `organization_name`
   - `direct_phone` or `mobile_phone` if available
   - `run_dedupe` set to `true`

Collect all created contact IDs.

## Step 6 — Add to Sequence

Use `mcp__claude_ai_Apollo_MCP__apollo_emailer_campaigns_add_contact_ids` with:
- `id`: the sequence ID
- `emailer_campaign_id`: same sequence ID
- `contact_ids`: array of created contact IDs
- `send_email_from_email_account_id`: the chosen email account ID
- `sequence_active_in_other_campaigns`: `false` (safe default)

## Step 7 — Confirm Enrollment

Show a summary:

---

**Sequence loaded successfully**

| Field | Value |
|---|---|
| Sequence | [Name] |
| Contacts added | [count] |
| Sending from | [email address] |
| Credits used | [count] |

**Contacts enrolled:**

| Name | Title | Company | Email |
|---|---|---|---|

---

## Step 8 — Offer Next Actions

Ask the user:

1. **Load more** — Find and add another batch of leads
2. **Review sequence** — Show sequence details and all enrolled contacts
3. **Remove a contact** — Use `mcp__claude_ai_Apollo_MCP__apollo_emailer_campaigns_remove_or_stop_contact_ids` to remove specific contacts
4. **Pause a contact** — Re-add with `status: "paused"` and an `auto_unpause_at` date
````

</details>
