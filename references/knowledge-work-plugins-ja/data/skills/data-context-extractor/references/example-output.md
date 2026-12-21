# 例: 生成スキル

[総合目次](../../../../README.md) ｜ [データ分析](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/data-context-extractor/references/example-output.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`data/skills/data-context-extractor/references/example-output.md`

# 例: 生成スキル

ブートストラップのプロセスを経って、生成されたスキルが見える例です。この例は、Snowflakeを使って「ShopCo」というフィクション電子商取引会社です。

---

## SKILL.mdの例

``````text
---
名前: shopco-data-analyst
説明:「SnowflakeのためのShopCoデータ分析スキル。顧客、注文、および製品分析を含むeコマースデータをクエリするためのコンテキストを提供します。 ShopCoデータを分析する際に使用します。(1) 収益とオーダーメトリック、(2) 顧客の行動と保持、(3) 製品性能、またはShopCo固有のコンテキストを必要とするデータ質問」
---

# ShopCo データ分析

## SQL のDialect: Snowflake

- **テーブルの参照** : `SHOPCO_DW.SCHEMA.TABLE` またはケースに敏感な引用符で: `"Column_Name"`
- **安全部門** : `DIV0(a, b)` 0 を返す, `DIV0NULL(a, b)` NULL を返す
- **日数関数**:
  - `DATE_TRUNC('MONTH', date_col)`
  - `DATEADD(DAY, -1, date_col)`
  - `DATEDIFF(DAY, start_date, end_date)`
- **コラムの除外**: `SELECT * EXCLUDE (column_to_exclude)`

---

## コミュニティの議論

**「顧客」は意味できます:**
- **ユーザー** : アイテムを閲覧・保存できるログインアカウント ( CORE.DIM_USERS : user_id )
- **顧客サービス** : 最低1回の購入をしたユーザ ( CORE.DIM_CUSTOMERS : customer_id )
- **アカウント** : 請求機関, B2B に複数のユーザーを持つことができます。 ( CORE.DIM_ACCOUNTS : account_id )

**関係:**
- ユーザ → 顧客: 1:1 ( customer_id = user_id) 購入者の場合
- 口座 → ユーザー: 1:many (参加) account_id )

---

## 業務用語集

| 用語集 | 定義定義 | 補足 |
|------|------------|-------|
| GMV | 総商品価値 - 返品/割引前の合計注文値 | オンラインでのレポートの使用 |
| NMV | 純商品価値 - GMVマイナスリターンと割引 | 実際の収益に利用 |
| AOV | 平均注文値 - NMV / 注文数 | 除外 $0 注文 |
| LTV | ライフタイムバリュー - 顧客ごとの合計NMVを第一次注文以来 | 日替わりで毎日更新 |
| CAC | 顧客獲得コスト - マーケティング支出/新規顧客 | 月間コホート |

---

## 標準的なフィルター

明示的にそうでなければ、必ずこれらのフィルタを適用してください。

``````
--テストおよび内部の発注を除外して下さい
WHERE order_status != 'TEST' の検索結果
  と customer_type !=「内部」
  と is_employee_order = 偽物

-- 収益メトリックのキャンセル注文を除外
  と order_status で ('canCELLED', 'FRAUDULENT')
``````text

---

## 主メトリック

### 総商品価値(GMV)
- **定義定義** : 注文したすべての合計値
- **フォーミュラ**: `SUM(order_total_gross)`
- **出典**: `CORE.FCT_ORDERS.order_total_gross`
- **タイムグレイン** : 日替わり、週単位/月単位に集計
- **洞窟** : キャンセルまたは返品の可否を申し受ける場合がございます。

### 純利益
- **定義定義** : 返品・割引後の実際の収益
- **フォーミュラ**: `SUM(order_total_gross - return_amount - discount_amount)`
- **出典**: `CORE.FCT_ORDERS`
- **洞窟** : 返品は90日間まで可能です。 settled_revenue 最終数字の

---

## 知識ベースナビゲーション

| ドメイン | 参照ファイル | 用途 用 |
|--------|----------------|---------|
| 注文 | `references/orders.md` | 注文テーブル、GMV/NMV計算 |
| 顧客サービス | `references/customers.md` | ユーザー/顧客企業、LTVのcohorts |
| 取扱製品 | `references/products.md` | Catalog, inventory, categories |

---

## 一般的なクエリパターン

### チャネルによる毎日のGMV
``````
SELECT
    DATE_TRUNC ('DAY', order_timestamp ) として order_date ,
    チャンネル,
    SUM( order_total_gross ) は gmv で、
    COUNT(DISTINCT order_id ) として order_count
から SHOPCO_DW.CORE.FCT_ORDERS
WHERE order_status ない('test'、'cancelled'、'FRAUDULENT')
  と order_timestamp >= デイトアドド(日、-30、 CURRENT_DATE)
グループ別 1、2
1 DESC、3 DESCによる注文
``````text

### 顧客コホート保持
``````
コルツAS(コホーツ)
    SELECT
        customer_id,
        DATE_TRUNC ('モンス', first_order_date ) AS cohort_month
    から SHOPCO_DW.CORE.DIM_CUSTOMERS
)
SELECT
    c.cohort_month,
    DATEDIFF(MONTH, c.cohort_month , DATE_TRUNC ('MONTH', o.order_timestamp )) AS months_since_first ,
    COUNT(DISTINCT c.customer_id ) として active_customers
コルツから c
ジン SHOPCO_DW.CORE.FCT_ORDERS o オン c.customer_id = o.customer_id
WHERE o.order_status で ('test','cancelled')
グループ別 1、2
注文 1、2
``````text
``````

---

## 参照/orders.md の例

``````text
# 注文テーブル

ShopCo.の注文と取引データ

---

## 主要テーブル

### FCT_ORDERS
**所在地:東京都**: `SHOPCO_DW.CORE.FCT_ORDERS`
**説明** : 注文書の事実表。1行ずつ。
**主キー**: `order_id`
**更新頻度** : 所要時間(15分遅れ)
**参加条件**: `order_date`

| コラム | 種類 | 説明 | 補足 |
|--------|------|-------------|-------|
| **order_id** | VARCHAR | ユニークな注文識別子 | |
| **customer_id** | VARCHAR | FK へ DIM_CUSTOMERS | ゲストチェックアウトのNULL |
| **order_timestamp** | TIMESTAMP_NTZ | 注文が置かれたとき | UTC |
| **order_date** | DATE | 開催日 order_timestamp | パーティションカラム |
| **order_status** | VARCHAR | 現在のステータス | PENDING, SHIPPED, DELIVERED, CANCELLED, RETURNED |
| **チャンネル** | VARCHAR | 取得チャネル | WEB, APP, MARKETPLACE |
| **order_total_gross** | デコイマル(12,2) | 事前割引合計 | |
| **discount_amount** | デコイマル(12,2) | 適用される総割引 | |
| **return_amount** | デコイマル(12,2) | 返品された商品の価値 | async を更新する |

**関係性**:
- 参加する `DIM_CUSTOMERS` 上へ `customer_id`
- 両親の `FCT_ORDER_ITEMS` ビア `order_id`

---

## サンプルクエリ

### 返品率の注文
``````
SELECT
    DATE_TRUNC ('WEEK', order_date ) 週に、
    COUNT(*) として total_orders ,
    サム(ケース・ヘブン return_amount > 0 THEN 1 ELSE 0 END) AS orders_with_returns
    DIV0(SUM(CASE WHEN return_amount > 0 THEN 1 ELSE 0 END), COUNT(*)) AS return_rate
から SHOPCO_DW.CORE.FCT_ORDERS
WHERE order_status で ('test','cancelled')
  と order_date >= デーツ(月、-3、 CURRENT_DATE)
グループ別 1
注文 1
``````text
``````

---

この例は、次の例を示します。
- 説明をトリガーする完全なフロントマッター
- ダイアレクト固有のSQLノート
- 明確なエンティティティの解明
- 用語集用語集
- コピーペーストSQLとして標準フィルタ
- 式によるメトリック定義
- 参照ファイルへのナビゲーション
- 実際の、実行可能なクエリ例

---

<details>
<summary>原文を開く</summary>

````text
# Example: Generated Skill

This is an example of what a generated skill looks like after the bootstrap process. This example is for a fictional e-commerce company called "ShopCo" using Snowflake.

---

## Example SKILL.md

```markdown
---
name: shopco-data-analyst
description: "ShopCo data analysis skill for Snowflake. Provides context for querying e-commerce data including customer, order, and product analytics. Use when analyzing ShopCo data for: (1) Revenue and order metrics, (2) Customer behavior and retention, (3) Product performance, or any data questions requiring ShopCo-specific context."
---

# ShopCo Data Analysis

## SQL Dialect: Snowflake

- **Table references**: `SHOPCO_DW.SCHEMA.TABLE` or with quotes for case-sensitive: `"Column_Name"`
- **Safe division**: `DIV0(a, b)` returns 0, `DIV0NULL(a, b)` returns NULL
- **Date functions**:
  - `DATE_TRUNC('MONTH', date_col)`
  - `DATEADD(DAY, -1, date_col)`
  - `DATEDIFF(DAY, start_date, end_date)`
- **Column exclusion**: `SELECT * EXCLUDE (column_to_exclude)`

---

## Entity Disambiguation

**"Customer" can mean:**
- **User**: A login account that can browse and save items (CORE.DIM_USERS: user_id)
- **Customer**: A user who has made at least one purchase (CORE.DIM_CUSTOMERS: customer_id)
- **Account**: A billing entity, can have multiple users in B2B (CORE.DIM_ACCOUNTS: account_id)

**Relationships:**
- User → Customer: 1:1 (customer_id = user_id for purchasers)
- Account → User: 1:many (join on account_id)

---

## Business Terminology

| Term | Definition | Notes |
|------|------------|-------|
| GMV | Gross Merchandise Value - total order value before returns/discounts | Use for top-line reporting |
| NMV | Net Merchandise Value - GMV minus returns and discounts | Use for actual revenue |
| AOV | Average Order Value - NMV / order count | Exclude $0 orders |
| LTV | Lifetime Value - total NMV per customer since first order | Rolling calc, updates daily |
| CAC | Customer Acquisition Cost - marketing spend / new customers | By cohort month |

---

## Standard Filters

Always apply these filters unless explicitly told otherwise:

```sql
-- Exclude test and internal orders
WHERE order_status != 'TEST'
  AND customer_type != 'INTERNAL'
  AND is_employee_order = FALSE

-- Exclude cancelled orders for revenue metrics
  AND order_status NOT IN ('CANCELLED', 'FRAUDULENT')
```

---

## Key Metrics

### Gross Merchandise Value (GMV)
- **Definition**: Total value of all orders placed
- **Formula**: `SUM(order_total_gross)`
- **Source**: `CORE.FCT_ORDERS.order_total_gross`
- **Time grain**: Daily, aggregated to weekly/monthly
- **Caveats**: Includes orders that may later be cancelled or returned

### Net Revenue
- **Definition**: Actual revenue after returns and discounts
- **Formula**: `SUM(order_total_gross - return_amount - discount_amount)`
- **Source**: `CORE.FCT_ORDERS`
- **Caveats**: Returns can occur up to 90 days post-order; use settled_revenue for finalized numbers

---

## Knowledge Base Navigation

| Domain | Reference File | Use For |
|--------|----------------|---------|
| Orders | `references/orders.md` | Order tables, GMV/NMV calculations |
| Customers | `references/customers.md` | User/customer entities, LTV, cohorts |
| Products | `references/products.md` | Catalog, inventory, categories |

---

## Common Query Patterns

### Daily GMV by Channel
```sql
SELECT
    DATE_TRUNC('DAY', order_timestamp) AS order_date,
    channel,
    SUM(order_total_gross) AS gmv,
    COUNT(DISTINCT order_id) AS order_count
FROM SHOPCO_DW.CORE.FCT_ORDERS
WHERE order_status NOT IN ('TEST', 'CANCELLED', 'FRAUDULENT')
  AND order_timestamp >= DATEADD(DAY, -30, CURRENT_DATE())
GROUP BY 1, 2
ORDER BY 1 DESC, 3 DESC
```

### Customer Cohort Retention
```sql
WITH cohorts AS (
    SELECT
        customer_id,
        DATE_TRUNC('MONTH', first_order_date) AS cohort_month
    FROM SHOPCO_DW.CORE.DIM_CUSTOMERS
)
SELECT
    c.cohort_month,
    DATEDIFF(MONTH, c.cohort_month, DATE_TRUNC('MONTH', o.order_timestamp)) AS months_since_first,
    COUNT(DISTINCT c.customer_id) AS active_customers
FROM cohorts c
JOIN SHOPCO_DW.CORE.FCT_ORDERS o ON c.customer_id = o.customer_id
WHERE o.order_status NOT IN ('TEST', 'CANCELLED')
GROUP BY 1, 2
ORDER BY 1, 2
```
```

---

## Example references/orders.md

```markdown
# Orders Tables

Order and transaction data for ShopCo.

---

## Key Tables

### FCT_ORDERS
**Location**: `SHOPCO_DW.CORE.FCT_ORDERS`
**Description**: Fact table of all orders. One row per order.
**Primary Key**: `order_id`
**Update Frequency**: Hourly (15 min lag)
**Partitioned By**: `order_date`

| Column | Type | Description | Notes |
|--------|------|-------------|-------|
| **order_id** | VARCHAR | Unique order identifier | |
| **customer_id** | VARCHAR | FK to DIM_CUSTOMERS | NULL for guest checkout |
| **order_timestamp** | TIMESTAMP_NTZ | When order was placed | UTC |
| **order_date** | DATE | Date portion of order_timestamp | Partition column |
| **order_status** | VARCHAR | Current status | PENDING, SHIPPED, DELIVERED, CANCELLED, RETURNED |
| **channel** | VARCHAR | Acquisition channel | WEB, APP, MARKETPLACE |
| **order_total_gross** | DECIMAL(12,2) | Pre-discount total | |
| **discount_amount** | DECIMAL(12,2) | Total discounts applied | |
| **return_amount** | DECIMAL(12,2) | Value of returned items | Updates async |

**Relationships**:
- Joins to `DIM_CUSTOMERS` on `customer_id`
- Parent of `FCT_ORDER_ITEMS` via `order_id`

---

## Sample Queries

### Orders with Returns Rate
```sql
SELECT
    DATE_TRUNC('WEEK', order_date) AS week,
    COUNT(*) AS total_orders,
    SUM(CASE WHEN return_amount > 0 THEN 1 ELSE 0 END) AS orders_with_returns,
    DIV0(SUM(CASE WHEN return_amount > 0 THEN 1 ELSE 0 END), COUNT(*)) AS return_rate
FROM SHOPCO_DW.CORE.FCT_ORDERS
WHERE order_status NOT IN ('TEST', 'CANCELLED')
  AND order_date >= DATEADD(MONTH, -3, CURRENT_DATE())
GROUP BY 1
ORDER BY 1
```
```

---

This example demonstrates:
- Complete frontmatter with triggering description
- Dialect-specific SQL notes
- Clear entity disambiguation
- Terminology glossary
- Standard filters as copy-paste SQL
- Metric definitions with formulas
- Navigation to reference files
- Real, runnable query examples
````

</details>
