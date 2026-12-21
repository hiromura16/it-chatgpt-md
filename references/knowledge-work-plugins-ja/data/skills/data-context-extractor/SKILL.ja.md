# データの意味と利用条件を抽出する

[総合目次](../../../README.md) ｜ [データ分析](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/data-context-extractor/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`data/skills/data-context-extractor/SKILL.md`

## 定義情報

- 登録名　`data-context-extractor`
用途
  アナリストから部族の知識を抽出し、企業固有のデータ分析スキルを生成または改善します。

  BOOTSTRAP MODE - トリガ:「データコンテキストスキルを作成する」、 「倉庫のデータ分析の設定」
  「データベースのスキルを身につける」と「【会社】のデータスキルを生む」
  → スキーマを発見し、重要な質問を聞き、参照ファイルで初期のスキルを生成します

  電化モード - トリガー:「[ドメイン]に関するコンテキストを追加」、スキルは[トピック]についての詳細情報を必要とします。
  「metrics/tables/terminologyでデータスキルを更新」、「[ドメイン]参照を改善します」
  → 既存のスキルをロードし、対象の質問を尋ね、参照ファイルを追加/更新

  データのアナリストが、Claude を望むときに使用して、自社の特定のデータ倉庫を理解します。
  用語集、メトリック定義、一般的なクエリパターン。


# データコンテキスト抽出器

アナリストから企業固有のデータ知識を抽出し、データ分析スキルを生成するメタスキル。

## 仕組み

このスキルは2つのモードを持っています。

1. **ブーツストラップモード** : ゼロから新しいデータ解析スキルを生成
2. **反復モード** : ドメイン固有の参照ファイルを追加することで既存のスキルを向上

---

## ブーツストラップモード

いつ使う: 倉庫の新しいデータコンテキストスキルを作成したい。

### フェーズ1:データベース接続とディスカバリー

**ステップ1:データベースタイプを特定する**

「データ倉庫が利用しているの?」と尋ねる

一般的なオプション:
- **BigQuery**
- **雪の結晶**
- **PostgreSQL/Redshift**
- **データブリック**

接続するには、`~~data warehouse`ツール(クエリとスキーマ)を使用します。不明な場合は、現在のセッションで利用可能なMCPツールを確認してください。

**ステップ2:スキーマを探索する**

利用条件 `~~data warehouse` スキーマツール:
1. 利用可能なデータセット/シュマをリスト
2. 最も重要なテーブルを識別します(ask user: "3-5テーブルが最も頻繁にクエリを分析しますか?")
3. スキーマのキーテーブルをプルする

ダイアレクトによるサンプル抽出クエリ:
``````text
-- BigQuery: リストデータセット
SELECT schema_name FROM INFORMATION_SCHEMA.SCHEMATA

-- BigQuery: データセットのリストテーブル
SELECT table_name FROM `project.dataset.INFORMATION_SCHEMA.TABLES`

-- Snowflake:リストスキーマ
SHOW SCHEMAS IN DATABASE my_database

-- 雪片:表表
SHOW TABLES IN SCHEMA my_schema
``````

### フェーズ2:コアの質問(これらを攻撃)

スキーマの発見後、会話を聞いてください(一度にすべてではありません):

**エンティティティ・ディフェンス(Critical)**
> 「ユーザーや顧客」と言うとき、どういう意味ですか? 違うタイプはありますか?

聴く:
- 複数のエンティティタイプ(ユーザー対アカウントと組織)
- それら間の関係 (1:1, 1:マニー, 多く:マニー)
- どのIDフィールドが連携するか

**第一次識別子**
> 「[ customer/user/account]の主な識別子は何ですか?同じエンティティティティティティティに対して複数のIDはありますか?

聴く:
- 主キーとビジネスキー
- UUID と整数 ID
- レガシーIDシステム

**主メトリック**
> 「2〜3メトリックの人は、最も多く尋ねるのか?それぞれが計算されたのか」

聴く:
- 正確な式(ARR = monthly_revenue × 12)
- 各メトリックにどのテーブル/カラムが供給するか
- 期間の規則(7日、カレンダー月など)

**データの衛生**
> 「ALWAYSがクエリから除外すべきこと?(テストデータ、不正、内部ユーザーなど)」

聴く:
- 常に含める標準的なWHERE句
- 除外を示すフラグ列 ( is_test , is_internal , is_fraud )
- 除外する特定の値(status = 'deleted')

**普通のゴッチャ**
> 「このデータで新しいアナリストが通常どのようにして行っているのか」

聴く:
- カラム名を混在させる
- タイムゾーンの問題
- NULLの処理のquirks
- 歴史対現在の州テーブル

### フェーズ3:スキルを生成

この構造でスキルを作成する:

``````text
[会社]-データアナリスト/
├── SKILL.md(スキルムド)
└──参考文献/
    ├──エンティティティの定義と関係
    ├── metrics.md # KPI 計算
    ├── ドメインごとの1つのファイル
    │ ├── [domain1].md
    │ └── [domain2].md
    └──ダッシュボード.json # オプション:既存のダッシュボードのカタログ
``````

**SKILL.mdテンプレート** : 参照 `references/skill-template.md`

**SQL のセクションをダイアレクト** : 参照 `references/sql-dialects.md` 適切な文字盤のノートを含んだ.

**参照ファイルテンプレート** : 参照 `references/domain-template.md`

### フェーズ4:パッケージおよび配達

1. スキルディレクトリ内のすべてのファイルを作成する
2. zipファイルとしてパッケージ
3. キャプチャされたもののまとめでユーザーを提示

---

## 反復モード

いつ使う: ユーザーは既存のスキルを持っていますが、より多くのコンテキストを追加する必要があります。

### ステップ1:既存のスキルをロードする

既存のスキル(zipまたはフォルダー)をアップロードするか、セッション中に既にあるか確認します。

既に文書化されているものを理解するために、現在のSKILL.mdと参照ファイルを読みます。

### ステップ2:ギャップを特定する

質問:「ドメインやトピックがよりコンテキストを必要とするのか?誤った結果の生成に失敗しているのか」

共通のギャップ:
- 新規データドメイン(マーケティング、ファイナンス、製品など)
- メトリック定義の欠損
- 文書化されていないテーブルの関係
- 用語集

### ステップ3:ターゲットを絞った発見

特定ドメインの場合:

1. **関連するテーブルを探索する** : 利用する `~~data warehouse` スキーマツール そのドメインのテーブルを見つける
2. **ドメイン固有の質問を**:
   - 「[ドメイン]解析に使われるテーブルは?」
   - 「[ドメイン]のキーメトリックとは?」
   - 「[ドメイン]データに対して、特別なフィルタやハッシュが使えますか?

3. **新規参照ファイルを生成する** : ドメインテンプレートを使用して作成する `references/[domain].md`

### ステップ4:更新とリパッケージ

1. 新しい参照ファイルを追加する
2. SKILL.mdの「ナレッジベースナビゲーション」セクションを更新し、新しいドメインを含む
3. スキルを回復する
4. 更新されたスキルをユーザーに提示する

---

## 参照ファイル規格

各参照ファイルには、以下が含まれます。

### 表文書のドキュメント
- **所在地:東京都** : 完全なテーブルパス
- **説明** : このテーブルが含まれているもの、使用するとき
- **主キー** : 行を一意に識別する方法
- **更新頻度** : データの更新頻度
- **主要コラム** : 列名、種類、説明、メモ付きの表
- **関係性** : このテーブルが他の人にどのように参加するか
- **サンプルクエリ** : 2-3 共通クエリパターン

### メトリックのドキュメント
- **メトリック名** : 人体名読み
- **定義定義** : 平野英語説明
- **フォーミュラ** : カラム参照による正確な計算
- **ソーステーブル(s)** : データがどこから来るか
- **洞窟** : エッジケース、エクスクルージョン、ゴッチャ

### Entity ドキュメント
- **お名前(必須)** : 呼ばれるもの
- **定義定義** : 業務における代表的なもの
- **プライマリテーブル** : この団体の所在地
- **郵便番号** : 特定する方法
- **関係性** : 他の団体にどのように関連しているか
- **共通フィルター** : 標準除外(内部、テストなど)

---

## 品質管理チェックリスト

生成されたスキルを渡す前に、次の手順を実行してください。

- [ ] SKILL.mdは、フロントマッター(名前、説明)を完成させました。
- [ ] エンティティティの解明セクションは明確です
- [ ] 主用語は定義されます
- [ ] 標準フィルタ/除外を文書化
- [ ] 少なくとも2〜3サンプルクエリをドメインごとにサンプル化
- [ ] SQL は正しい方言の構文を使用します
- [ ] 参照ファイルは、SKILL.mdナビゲーションセクションからリンクされています

---

<details>
<summary>原文を開く</summary>

````text
---
name: data-context-extractor
description: >
  Generate or improve a company-specific data analysis skill by extracting tribal knowledge from analysts.

  BOOTSTRAP MODE - Triggers: "Create a data context skill", "Set up data analysis for our warehouse",
  "Help me create a skill for our database", "Generate a data skill for [company]"
  → Discovers schemas, asks key questions, generates initial skill with reference files

  ITERATION MODE - Triggers: "Add context about [domain]", "The skill needs more info about [topic]",
  "Update the data skill with [metrics/tables/terminology]", "Improve the [domain] reference"
  → Loads existing skill, asks targeted questions, appends/updates reference files

  Use when data analysts want Claude to understand their company's specific data warehouse,
  terminology, metrics definitions, and common query patterns.
---

# Data Context Extractor

A meta-skill that extracts company-specific data knowledge from analysts and generates tailored data analysis skills.

## How It Works

This skill has two modes:

1. **Bootstrap Mode**: Create a new data analysis skill from scratch
2. **Iteration Mode**: Improve an existing skill by adding domain-specific reference files

---

## Bootstrap Mode

Use when: User wants to create a new data context skill for their warehouse.

### Phase 1: Database Connection & Discovery

**Step 1: Identify the database type**

Ask: "What data warehouse are you using?"

Common options:
- **BigQuery**
- **Snowflake**
- **PostgreSQL/Redshift**
- **Databricks**

Use `~~data warehouse` tools (query and schema) to connect. If unclear, check available MCP tools in the current session.

**Step 2: Explore the schema**

Use `~~data warehouse` schema tools to:
1. List available datasets/schemas
2. Identify the most important tables (ask user: "Which 3-5 tables do analysts query most often?")
3. Pull schema details for those key tables

Sample exploration queries by dialect:
```sql
-- BigQuery: List datasets
SELECT schema_name FROM INFORMATION_SCHEMA.SCHEMATA

-- BigQuery: List tables in a dataset
SELECT table_name FROM `project.dataset.INFORMATION_SCHEMA.TABLES`

-- Snowflake: List schemas
SHOW SCHEMAS IN DATABASE my_database

-- Snowflake: List tables
SHOW TABLES IN SCHEMA my_schema
```

### Phase 2: Core Questions (Ask These)

After schema discovery, ask these questions conversationally (not all at once):

**Entity Disambiguation (Critical)**
> "When people here say 'user' or 'customer', what exactly do they mean? Are there different types?"

Listen for:
- Multiple entity types (user vs account vs organization)
- Relationships between them (1:1, 1:many, many:many)
- Which ID fields link them together

**Primary Identifiers**
> "What's the main identifier for a [customer/user/account]? Are there multiple IDs for the same entity?"

Listen for:
- Primary keys vs business keys
- UUID vs integer IDs
- Legacy ID systems

**Key Metrics**
> "What are the 2-3 metrics people ask about most? How is each one calculated?"

Listen for:
- Exact formulas (ARR = monthly_revenue × 12)
- Which tables/columns feed each metric
- Time period conventions (trailing 7 days, calendar month, etc.)

**Data Hygiene**
> "What should ALWAYS be filtered out of queries? (test data, fraud, internal users, etc.)"

Listen for:
- Standard WHERE clauses to always include
- Flag columns that indicate exclusions (is_test, is_internal, is_fraud)
- Specific values to exclude (status = 'deleted')

**Common Gotchas**
> "What mistakes do new analysts typically make with this data?"

Listen for:
- Confusing column names
- Timezone issues
- NULL handling quirks
- Historical vs current state tables

### Phase 3: Generate the Skill

Create a skill with this structure:

```
[company]-data-analyst/
├── SKILL.md
└── references/
    ├── entities.md          # Entity definitions and relationships
    ├── metrics.md           # KPI calculations
    ├── tables/              # One file per domain
    │   ├── [domain1].md
    │   └── [domain2].md
    └── dashboards.json      # Optional: existing dashboards catalog
```

**SKILL.md Template**: See `references/skill-template.md`

**SQL Dialect Section**: See `references/sql-dialects.md` and include the appropriate dialect notes.

**Reference File Template**: See `references/domain-template.md`

### Phase 4: Package and Deliver

1. Create all files in the skill directory
2. Package as a zip file
3. Present to user with summary of what was captured

---

## Iteration Mode

Use when: User has an existing skill but needs to add more context.

### Step 1: Load Existing Skill

Ask user to upload their existing skill (zip or folder), or locate it if already in the session.

Read the current SKILL.md and reference files to understand what's already documented.

### Step 2: Identify the Gap

Ask: "What domain or topic needs more context? What queries are failing or producing wrong results?"

Common gaps:
- A new data domain (marketing, finance, product, etc.)
- Missing metric definitions
- Undocumented table relationships
- New terminology

### Step 3: Targeted Discovery

For the identified domain:

1. **Explore relevant tables**: Use `~~data warehouse` schema tools to find tables in that domain
2. **Ask domain-specific questions**:
   - "What tables are used for [domain] analysis?"
   - "What are the key metrics for [domain]?"
   - "Any special filters or gotchas for [domain] data?"

3. **Generate new reference file**: Create `references/[domain].md` using the domain template

### Step 4: Update and Repackage

1. Add the new reference file
2. Update SKILL.md's "Knowledge Base Navigation" section to include the new domain
3. Repackage the skill
4. Present the updated skill to user

---

## Reference File Standards

Each reference file should include:

### For Table Documentation
- **Location**: Full table path
- **Description**: What this table contains, when to use it
- **Primary Key**: How to uniquely identify rows
- **Update Frequency**: How often data refreshes
- **Key Columns**: Table with column name, type, description, notes
- **Relationships**: How this table joins to others
- **Sample Queries**: 2-3 common query patterns

### For Metrics Documentation
- **Metric Name**: Human-readable name
- **Definition**: Plain English explanation
- **Formula**: Exact calculation with column references
- **Source Table(s)**: Where the data comes from
- **Caveats**: Edge cases, exclusions, gotchas

### For Entity Documentation
- **Entity Name**: What it's called
- **Definition**: What it represents in the business
- **Primary Table**: Where to find this entity
- **ID Field(s)**: How to identify it
- **Relationships**: How it relates to other entities
- **Common Filters**: Standard exclusions (internal, test, etc.)

---

## Quality Checklist

Before delivering a generated skill, verify:

- [ ] SKILL.md has complete frontmatter (name, description)
- [ ] Entity disambiguation section is clear
- [ ] Key terminology is defined
- [ ] Standard filters/exclusions are documented
- [ ] At least 2-3 sample queries per domain
- [ ] SQL uses correct dialect syntax
- [ ] Reference files are linked from SKILL.md navigation section
````

</details>
