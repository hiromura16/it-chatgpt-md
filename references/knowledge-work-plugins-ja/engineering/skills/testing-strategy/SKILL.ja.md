# テスト戦略を立てる

[総合目次](../../../README.md) ｜ [ソフトウェア開発](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/skills/testing-strategy/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`engineering/skills/testing-strategy/SKILL.md`

**識別子**　`testing-strategy`  
**用途**　テスト戦略とテスト計画を設計します。「どうテストすべき？」「〜のテスト戦略」「〜のテストを書いて」「テスト計画」「どんなテストが必要？」といった依頼や、テスト方法、網羅性、テスト全体の構成についての相談に使います。

# テスト戦略

網羅性、速度、保守負担のバランスを考え、効果的なテスト戦略を設計します。

## テストピラミッド

```
       /   E2E    \       少数、低速、動作への確信を得やすい
     /  結合テスト  \     適度な数、中程度の速度
   /    単体テスト    \   多数、高速、対象を限定
```

## 構成要素別の戦略

- **APIエンドポイント**　業務ロジックの単体テスト、HTTP層の結合テスト、API利用側との契約テスト。
- **データパイプライン**　入力の検証、変換の正しさ、繰り返し実行しても結果が変わらないこと（冪等性）のテスト。
- **フロントエンド**　コンポーネントテスト、操作のテスト、見た目の回帰テスト、アクセシビリティの確認。
- **インフラ**　スモークテスト、カオスエンジニアリング、負荷テスト。

## 何を対象にするか

業務上重要な処理経路、エラー処理、境界条件、セキュリティの境界、データの整合性を重点的に確認します。

単純なゲッターやセッター、フレームワーク自体のコード、一度しか使わないスクリプトは対象から外します。

## 出力

テスト対象、領域ごとのテストの種類、カバレッジ目標、テストケースの例を含む計画を作成します。既存のテストでカバーできていない部分を特定します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: testing-strategy
description: Design test strategies and test plans. Trigger with "how should we test", "test strategy for", "write tests for", "test plan", "what tests do we need", or when the user needs help with testing approaches, coverage, or test architecture.
---

# Testing Strategy

Design effective testing strategies balancing coverage, speed, and maintenance.

## Testing Pyramid

```
        /  E2E  \         Few, slow, high confidence
       / Integration \     Some, medium speed
      /    Unit Tests  \   Many, fast, focused
```

## Strategy by Component Type

- **API endpoints**: Unit tests for business logic, integration tests for HTTP layer, contract tests for consumers
- **Data pipelines**: Input validation, transformation correctness, idempotency tests
- **Frontend**: Component tests, interaction tests, visual regression, accessibility
- **Infrastructure**: Smoke tests, chaos engineering, load tests

## What to Cover

Focus on: business-critical paths, error handling, edge cases, security boundaries, data integrity.

Skip: trivial getters/setters, framework code, one-off scripts.

## Output

Produce a test plan with: what to test, test type for each area, coverage targets, and example test cases. Identify gaps in existing coverage.
````

</details>
