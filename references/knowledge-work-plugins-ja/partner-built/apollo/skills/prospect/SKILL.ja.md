# 見込み客を探す

[総合目次](../../../../README.md) ｜ [Apolloによる営業支援](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/apollo/skills/prospect/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/apollo/skills/prospect/SKILL.md`

## 定義情報

- 登録名　`prospect`
- 用途　「完全な ICP から鉛パイプライン。 普通の英語であなたの理想的な顧客を記述し、豊富な意思決定者が電子メールと電話番号をリードするランクテーブルを得る」
- 利用者による呼び出し　`true`
- 引数の例　「【お客様を理想に記述する】」


# プロフィール

ICP 説明から、一枚のショットでランク付けされた、濃縮されたリードリストに行きます。ユーザーは「$ARGUMENTS」を通じて理想的な顧客を説明します。

## 使用例

- `/apollo:prospect 米国B+SaaS社、200-1000社のエンジニアリング担当副社長`
- `/apollo:prospect 欧州におけるEC企業でのマーケティングの頭`
- `/apollo:prospect フィンテックのスタートアップ、50-500人、ニューヨークでCTOs`
- `/apollo:prospect 1000人以上の従業員を持つ製造会社で調達マネージャー`
- `/apollo:prospect SalesforceとOutreachを使用して、SDRのリーダー`

## ステップ1 — ICP を解析する

"$ARGUMENTS" の自然言語記述から構造化されたフィルターを抽出します。

**会社のフィルター:**
- 業界/垂直キーワード → `q_organization_keyword_tags`
- 従業員数のレンジ → `organization_num_employees_ranges`
- 会社の所在地 → `organization_locations`
- 特定のドメイン → `q_organization_domains_list`

**人フィルター:**
- 役職 → `person_titles`
- シニアレベル → `person_seniorities`
- 人の位置 → `person_locations`

ICPが漠然としている場合は、先に進む前に1-2の明確化質問をしてください。 最小限に、タイトル/ルールと業界や企業規模が必要です。

## ステップ2 - 企業を検索

会社のフィルターで`mcp__claude_ai_Apollo_MCP__apollo_mixed_companies_search`を使用します。
- `q_organization_keyword_tags` 業界/垂直向け
- `organization_num_employees_ranges` サイズのため
- `organization_locations` 地理学のため
- 設定 `per_page`～25

## ステップ3 - 豊富なトップ企業

利用条件 `mcp__claude_ai_Apollo_MCP__apollo_organizations_bulk_enrich` 上位10の実績からドメインを持つ。これは、収益、資金調達、ヘッドカウント、およびランク企業を支援するための固形データを示しています。

## ステップ4 - 意思決定メーカーを探す

で使用 `mcp__claude_ai_Apollo_MCP__apollo_mixed_people_api_search`:
- `person_titles` と `person_seniorities` ICP から
- `q_organization_domains_list` 豊かな企業ドメインの範囲
- `per_page` 設定は 25

## ステップ5 - Enrichトップリード

> **クレジット警告** : 進行前に、利用者が何クレジットを消費するかを正確に伝えます。

利用条件 `mcp__claude_ai_Apollo_MCP__apollo_people_bulk_match` コールあたり10リードまでを豊かにするには:
- `first_name` , `last_name` , `domain` 各人
- `reveal_personal_emails` 設定する `true`

10 を超えるリードが 1 つ以上ある場合は、複数の呼び出しにバッチを呼び出します。

## ステップ6 — リードテーブルを提示

ランクテーブルで結果を表示します。

### リードマッチング: [ICPサマリー]

| # | 名称 | 件名 | 営業品目 | 従業員数 | 返品について | 電子メール | 電話 | ICP 適合 |
|---|---|---|---|---|---|---|---|---|

**ICP 適合** スコア:
- **強い力** — タイトル、シニア、会社規模、業界全試合
- **おすすめ** — 3 の 4 基準マッチ
- **パーティクル** — 4 の基準マッチの 2

**要点** : Y社を横断してX社がリード。Zクレジット消費

## ステップ7 - 次のアクションを提供

ユーザに尋ねる:

1. **Apollo に保存する** — 一括作成コンタクトは、各リードの`mcp__claude_ai_Apollo_MCP__apollo_contacts_create`から`run_dedupe: true`まで
2. **順序に荷を積む** — どのシーケンスを尋ね、これらの連絡先のシーケンス・ロード・フローを実行します
3. **深層化した会社** — 実行 `/apollo:company-intel` リストから任意の会社に
4. **絞り込み検索** — フィルターと再実行を調節
5. **輸出入** — フォーマットはCSVスタイルのテーブルとして簡単にコピーペースト

---

<details>
<summary>原文を開く</summary>

````text
---
name: prospect
description: "Full ICP-to-leads pipeline. Describe your ideal customer in plain English and get a ranked table of enriched decision-maker leads with emails and phone numbers."
user-invocable: true
argument-hint: "[describe your ideal customer]"
---

# Prospect

Go from an ICP description to a ranked, enriched lead list in one shot. The user describes their ideal customer via "$ARGUMENTS".

## Examples

- `/apollo:prospect VP of Engineering at Series B+ SaaS companies in the US, 200-1000 employees`
- `/apollo:prospect heads of marketing at e-commerce companies in Europe`
- `/apollo:prospect CTOs at fintech startups, 50-500 employees, New York`
- `/apollo:prospect procurement managers at manufacturing companies with 1000+ employees`
- `/apollo:prospect SDR leaders at companies using Salesforce and Outreach`

## Step 1 — Parse the ICP

Extract structured filters from the natural language description in "$ARGUMENTS":

**Company filters:**
- Industry/vertical keywords → `q_organization_keyword_tags`
- Employee count ranges → `organization_num_employees_ranges`
- Company locations → `organization_locations`
- Specific domains → `q_organization_domains_list`

**Person filters:**
- Job titles → `person_titles`
- Seniority levels → `person_seniorities`
- Person locations → `person_locations`

If the ICP is vague, ask 1-2 clarifying questions before proceeding. At minimum, you need a title/role and an industry or company size.

## Step 2 — Search for Companies

Use `mcp__claude_ai_Apollo_MCP__apollo_mixed_companies_search` with the company filters:
- `q_organization_keyword_tags` for industry/vertical
- `organization_num_employees_ranges` for size
- `organization_locations` for geography
- Set `per_page` to 25

## Step 3 — Enrich Top Companies

Use `mcp__claude_ai_Apollo_MCP__apollo_organizations_bulk_enrich` with the domains from the top 10 results. This reveals revenue, funding, headcount, and firmographic data to help rank companies.

## Step 4 — Find Decision Makers

Use `mcp__claude_ai_Apollo_MCP__apollo_mixed_people_api_search` with:
- `person_titles` and `person_seniorities` from the ICP
- `q_organization_domains_list` scoped to the enriched company domains
- `per_page` set to 25

## Step 5 — Enrich Top Leads

> **Credit warning**: Tell the user exactly how many credits will be consumed before proceeding.

Use `mcp__claude_ai_Apollo_MCP__apollo_people_bulk_match` to enrich up to 10 leads per call with:
- `first_name`, `last_name`, `domain` for each person
- `reveal_personal_emails` set to `true`

If more than 10 leads, batch into multiple calls.

## Step 6 — Present the Lead Table

Show results in a ranked table:

### Leads matching: [ICP Summary]

| # | Name | Title | Company | Employees | Revenue | Email | Phone | ICP Fit |
|---|---|---|---|---|---|---|---|---|

**ICP Fit** scoring:
- **Strong** — title, seniority, company size, and industry all match
- **Good** — 3 of 4 criteria match
- **Partial** — 2 of 4 criteria match

**Summary**: Found X leads across Y companies. Z credits consumed.

## Step 7 — Offer Next Actions

Ask the user:

1. **Save all to Apollo** — Bulk-create contacts via `mcp__claude_ai_Apollo_MCP__apollo_contacts_create` with `run_dedupe: true` for each lead
2. **Load into a sequence** — Ask which sequence and run the sequence-load flow for these contacts
3. **Deep-dive a company** — Run `/apollo:company-intel` on any company from the list
4. **Refine the search** — Adjust filters and re-run
5. **Export** — Format leads as a CSV-style table for easy copy-paste
````

</details>
