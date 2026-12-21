# 見込み客の情報を補う

[総合目次](../../../../README.md) ｜ [Apolloによる営業支援](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/apollo/skills/enrich-lead/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/apollo/skills/enrich-lead/SKILL.md`

## 定義情報

- 登録名　`enrich-lead`
- 用途　「リードエンリッチメントの設置。名前、会社、LinkedIn URL、または電子メールをドロップし、メール、電話、タイトル、社内インテル、および次の操作でフルコンタクトカードを入手してください。」
- 利用者による呼び出し　`true`
- 引数の例　「[名前、会社名、LinkedIn URL、またはメール]」


# エンリッチ・リード

識別子を完全な連絡先のdosierに変えます。ユーザーは「$ARGUMENTS」で識別情報を提供します。

## 使用例

- `/apollo:enrich-lead ティム・チェン(Apollo)`
- `/apollo:enrich-lead https://www.linkedin.com/in/timzheng`
- `/apollo:enrich-lead sarah@stripe.com からのツイート`
- `/apollo:enrich-lead ジェーン・スミス、VPエンジニアリング、ノクション`
- `/apollo:enrich-lead フィグマのCEO`

## ステップ1 — パース入力

"$ARGUMENTS" から、利用可能なすべての識別子を抽出します。
- 姓名、名名
- 会社名またはドメイン
- リンク集
- メールアドレス
- 求人タイトル(マッチングヒントとして使う)

入出力があいまい(例:「フィグマのCEO」)の場合、まず最初に使用してください。 `mcp__claude_ai_Apollo_MCP__apollo_mixed_people_api_search` 関連するタイトルとドメインフィルタを使用して、人を特定し、その後、濃縮に進みます。

## ステップ2 — 人を引き締める

> **クレジット警告** : 呼び出し前に、ユーザのエンリッチメントが1 Apolloクレジットを消費する旨を伝えます。

利用可能なすべての識別子で`mcp__claude_ai_Apollo_MCP__apollo_people_match`を使用します。
- `first_name` , `last_name` 名前が知られている場合
- `domain` または `organization_name` 会社の知られる場合
- `linkedin_url` LinkedIn が提供されている場合
- `email` 電子メールが提供されている場合
- 設定 `reveal_personal_emails` に へ へ `true`

マッチが失敗した場合は、フィルターを緩めると`mcp__claude_ai_Apollo_MCP__apollo_mixed_people_api_search`を試して、3つの候補を提示してください。 ユーザーが1つを選ぶように依頼し、再エンリッチにしてください。

## ステップ3 - 自社の会社を充実させる

人企業ドメインで `mcp__claude_ai_Apollo_MCP__apollo_organizations_enrich` を使用して、しっかりしたコンテキストをプルします。

## ステップ4 - コンタクトカードを提示

出力を正確にこのようにフォーマットします。

---

**[氏名]** | [タイトル]
[会社名]・[業界別]・[従業員数]

| 項目 | 詳細情報 |
|---|---|
| メール(作品) | ... |
| メール(個人) | ...(明らかにした場合) |
| お電話(直接) | ... |
| 電話(携帯電話) | ... |
| お電話(法人) | ... |
| 所在地:東京都 | City, State, Country |
| LinkedIn | URL |
| 会社のドメイン | ... |
| 会社の収益 | レンジ |
| 会社の資金調達 | 調達総額 |
| 会社のHQ | 所在地:東京都 |

---

## ステップ5 - 次のアクションを提供

アクションを実行するユーザに尋ねる:

1. **Apolloに保存** — コンタクトとしてこの人物を`mcp__claude_ai_Apollo_MCP__apollo_contacts_create`から`run_dedupe: true`で作成します。
2. **配列に追加** — どのシーケンスを尋ね、シーケンス・ロード・フローを実行します
3. **同僚を探す** — 同じ会社でより多くの人を検索 `mcp__claude_ai_Apollo_MCP__apollo_mixed_people_api_search` とりあえず `q_organization_domains_list` 弊社に定める
4. **類似の人々を見つける** — 他の企業で同じタイトル/シニアを相手に探し出す

---

<details>
<summary>原文を開く</summary>

````text
---
name: enrich-lead
description: "Instant lead enrichment. Drop a name, company, LinkedIn URL, or email and get the full contact card with email, phone, title, company intel, and next actions."
user-invocable: true
argument-hint: "[name, company, LinkedIn URL, or email]"
---

# Enrich Lead

Turn any identifier into a full contact dossier. The user provides identifying info via "$ARGUMENTS".

## Examples

- `/apollo:enrich-lead Tim Zheng at Apollo`
- `/apollo:enrich-lead https://www.linkedin.com/in/timzheng`
- `/apollo:enrich-lead sarah@stripe.com`
- `/apollo:enrich-lead Jane Smith, VP Engineering, Notion`
- `/apollo:enrich-lead CEO of Figma`

## Step 1 — Parse Input

From "$ARGUMENTS", extract every identifier available:
- First name, last name
- Company name or domain
- LinkedIn URL
- Email address
- Job title (use as a matching hint)

If the input is ambiguous (e.g. just "CEO of Figma"), first use `mcp__claude_ai_Apollo_MCP__apollo_mixed_people_api_search` with relevant title and domain filters to identify the person, then proceed to enrichment.

## Step 2 — Enrich the Person

> **Credit warning**: Tell the user enrichment consumes 1 Apollo credit before calling.

Use `mcp__claude_ai_Apollo_MCP__apollo_people_match` with all available identifiers:
- `first_name`, `last_name` if name is known
- `domain` or `organization_name` if company is known
- `linkedin_url` if LinkedIn is provided
- `email` if email is provided
- Set `reveal_personal_emails` to `true`

If the match fails, try `mcp__claude_ai_Apollo_MCP__apollo_mixed_people_api_search` with looser filters and present the top 3 candidates. Ask the user to pick one, then re-enrich.

## Step 3 — Enrich Their Company

Use `mcp__claude_ai_Apollo_MCP__apollo_organizations_enrich` with the person's company domain to pull firmographic context.

## Step 4 — Present the Contact Card

Format the output exactly like this:

---

**[Full Name]** | [Title]
[Company Name] · [Industry] · [Employee Count] employees

| Field | Detail |
|---|---|
| Email (work) | ... |
| Email (personal) | ... (if revealed) |
| Phone (direct) | ... |
| Phone (mobile) | ... |
| Phone (corporate) | ... |
| Location | City, State, Country |
| LinkedIn | URL |
| Company Domain | ... |
| Company Revenue | Range |
| Company Funding | Total raised |
| Company HQ | Location |

---

## Step 5 — Offer Next Actions

Ask the user which action to take:

1. **Save to Apollo** — Create this person as a contact via `mcp__claude_ai_Apollo_MCP__apollo_contacts_create` with `run_dedupe: true`
2. **Add to a sequence** — Ask which sequence, then run the sequence-load flow
3. **Find colleagues** — Search for more people at the same company using `mcp__claude_ai_Apollo_MCP__apollo_mixed_people_api_search` with `q_organization_domains_list` set to this company
4. **Find similar people** — Search for people with the same title/seniority at other companies
````

</details>
