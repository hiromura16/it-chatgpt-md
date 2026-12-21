# デザインシステムを整える

[総合目次](../../../README.md) ｜ [デザイン](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/design/skills/design-system/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`design/skills/design-system/SKILL.md`

## 定義情報

- 登録名　`design-system`
- 用途　監査、文書化、または設計システムを拡張します。コンポーネント間での一貫性やハードコードされた値の名前変更をチェックするときに使用し、コンポーネントのバリアント、状態、アクセシビリティノートのドキュメントを書くか、既存のシステムに合った新しいパターンを設計します。
- 引数の例　「[監査人] | 文書 | 拡張者] `<component or system>`」


# /design-system

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

設計システムの管理 — 一貫性、文書のコンポーネントの監査、または新しいパターンの設計

## 使い方

``````text
/design-system 監査#フルシステム監査
/design-system ドキュメント [component] # コンポーネントを文書化
/design-system 拡張 [パターン] # 新しいコンポーネントやパターンをデザインする
``````

## デザインシステムの部品

### デザイントークン
視覚言語を定義する原子値:
- 色(ブランド、皮脂性、中立)
- タイポグラフィ(スケール、重量、ラインの高さ)
- 間隔(スケール、部品パッド)
- ボーダー(半径、幅)
- シャドー(高度レベル)
- モーション(デューサーレーション、リース)

### コンポーネント
定義された再使用可能なUI要素:
- バリアント(プライマリー、セカンダリ、ゴースト)
- デフォルト、ホバー、アクティブ、無効、読み込み、エラー)
- サイズ(sm、md、lg)
- 行動(インタラクション、アニメーション)
- アクセシビリティ(ARIA、キーボード)

### パターン
コンポーネントを組み合わせる一般的なUIソリューション:
- フォーム(入力グループ、検証、提出)
- ナビゲーション(サイドバー、タブ、パン粉)
- データ表示(テーブル、カード、リスト)
- フィードバック(トースト、モダル、インラインメッセージ)

## 経営理念

1. **創造性に強い一貫性** — システムは存在しているため、チームはホイールを再発明しない
2. **制約内の柔軟性** — コンポーネントは、硬くない
3. **すべてを文書化** — 文書化されていない場合、存在しない
4. **バージョンと移行** — 変更を破るには、移行パスが必要です

## 出力 — 監査

``````text
## 設計システム監査

### 要点
**検討される部品:** [X] | **見つかった問題:** [X] | **スコア:** [X/100]

### ナンシング・コンシスタンス
| 問題 | コンポーネント | おすすめ商品 |
|-------|------------|----------------|
| [ 共 研 ] | [一覧] | 【採用基準】 |

### トークンカバレッジ
| 分類 | 定義された | 堅固な価値が見つけられる |
|----------|---------|----------------------|
| 彩色彩色 | [X] | [X] 硬質六角のインスタンス |
| スパッシング | [X] | [X] 任意の値のインスタンス |
| ティポグラフィ | [X] | [X] カスタムフォント/サイズのインスタンス |

### コンポーネントの完全性
| コンポーネント | 日米 | バリアント | ドキュメント | スコア |
|-----------|--------|----------|------|-------|
| ボタン | ✅ | ✅ | ⚠️ | 8/10 |
| 入力 | ✅ | ⚠️ | ❌ | 5/10 |

### 優先行動
1. 【最もインパクトのある改善】
2. [2次優先]
3. [3つの優先順位]
``````

## 出力 — ドキュメント

``````text
## コンポーネント: [名前]

### 説明
【このコンポーネントがいつ使うのか】

### バリアント
| バリアント | いつ使うか |
|---------|----------|
| [主な発表] | [主な行動] |
| [二次] | [対応アクション] |

### プロパティ / プロパティ
| プロパティ | 種類 | 既定値 | 説明 |
|----------|------|---------|-------------|
| [prop] | [タイプ] | [デフォルト] | [説明] |

### 日米
| ステート | ビジュアル | ビーキャビター |
|-------|--------|----------|
| 既定値 | [説明] | — |
| フーバー | [説明] | [インタラクション] |
| アクティブ | [説明] | [インタラクション] |
| 障害者用 | [説明] | 非インタラクティブ |
| ローディング | [説明] | [アニメーション] |

### アクセシビリティ
- **役割** : [ARIAの役割]
- **キーボード** : [タブ, 入る, エスケープ動作]
- **スクリーンの読者** : [...]

### ドッツとドンッツ
| ✅ やる | ・・・ しない |
|------|---------|
| [ベストプラクティス] | 【防食剤】 |

### コード例
[Framework-appropriateコードスニペット]
``````

## 出力 — 拡張

``````text
## 新規構成: [名前]

### 問題
[このコンポーネントのアドレスをユーザが必要とするか、ギャップを埋める]

### 既存のパターン
| 関連コンポーネント | 類似性 | なぜそれが徹底していない |
|-------------------|-----------|---------------------|
| [コンポーネント] | [共有するもの] | [欠落のあるもの] |

### 提案された設計

#### API/プロップス
| プロパティ | 種類 | 既定値 | 説明 |
|----------|------|---------|-------------|
| [prop] | [タイプ] | [デフォルト] | [説明] |

#### バリアント
| バリアント | いつ使うか | ビジュアル |
|---------|----------|--------|
| [変数] | [シナリオ] | [説明] |

#### 日米
| ステート | ビーキャビター | 補足 |
|-------|----------|-------|
| 既定値 | [説明] | — |
| フーバー | [説明] | [インタラクション] |
| 障害者用 | [説明] | 非インタラクティブ |
| ローディング | [説明] | [アニメーション] |

#### 使用されるトークン
- 色: [トークンを発行する]
- 間隔: [トークンをハッシュ]
- ティポグラフィ: [トークンをハッシュ]

### アクセシビリティ
- **役割** : [ARIAの役割]
- **キーボード** : [期待されるインタラクション]
- **スクリーンの読者** : [...]

### 質問を開く
- 【設計検討が必要な決定】
- [解決するべき場合を掘り下げて下さい]
``````

## コネクターが利用できる場合

**～デザインツール** が接続されている場合:
- Figma で直接監査コンポーネント — ネーミング、バリアント、トークンの使用状況をチェック
- コンポーネントのプロパティとレイヤー構造をドキュメントに引き込む

**～ナレッジベース～** が接続されている場合:
- 既存のコンポーネントのドキュメントと使用ガイドラインを検索
- 更新されたドキュメントをwikiに公開する

## ヒント

1. **監査から始める** — どこへ行くかを判断する前に、どこにいるのかを知る。
2. **ドキュメントをビルドする** — 設計中にコンポーネントを文書化するのは簡単です。
3. **パーフェクト以上のカバレッジを優先** — 80% のコンポーネントは 10 個のコンポーネントを 100% に打ち勝つ。

---

<details>
<summary>原文を開く</summary>

````text
---
name: design-system
description: Audit, document, or extend your design system. Use when checking for naming inconsistencies or hardcoded values across components, writing documentation for a component's variants, states, and accessibility notes, or designing a new pattern that fits the existing system.
argument-hint: "[audit | document | extend] <component or system>"
---

# /design-system

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Manage your design system — audit for consistency, document components, or design new patterns.

## Usage

```
/design-system audit                    # Full system audit
/design-system document [component]     # Document a component
/design-system extend [pattern]         # Design a new component or pattern
```

## Components of a Design System

### Design Tokens
Atomic values that define the visual language:
- Colors (brand, semantic, neutral)
- Typography (scale, weights, line heights)
- Spacing (scale, component padding)
- Borders (radius, width)
- Shadows (elevation levels)
- Motion (durations, easings)

### Components
Reusable UI elements with defined:
- Variants (primary, secondary, ghost)
- States (default, hover, active, disabled, loading, error)
- Sizes (sm, md, lg)
- Behavior (interactions, animations)
- Accessibility (ARIA, keyboard)

### Patterns
Common UI solutions combining components:
- Forms (input groups, validation, submission)
- Navigation (sidebar, tabs, breadcrumbs)
- Data display (tables, cards, lists)
- Feedback (toasts, modals, inline messages)

## Principles

1. **Consistency over creativity** — The system exists so teams don't reinvent the wheel
2. **Flexibility within constraints** — Components should be composable, not rigid
3. **Document everything** — If it's not documented, it doesn't exist
4. **Version and migrate** — Breaking changes need migration paths

## Output — Audit

```markdown
## Design System Audit

### Summary
**Components reviewed:** [X] | **Issues found:** [X] | **Score:** [X/100]

### Naming Consistency
| Issue | Components | Recommendation |
|-------|------------|----------------|
| [Inconsistent naming] | [List] | [Standard to adopt] |

### Token Coverage
| Category | Defined | Hardcoded Values Found |
|----------|---------|----------------------|
| Colors | [X] | [X] instances of hardcoded hex |
| Spacing | [X] | [X] instances of arbitrary values |
| Typography | [X] | [X] instances of custom fonts/sizes |

### Component Completeness
| Component | States | Variants | Docs | Score |
|-----------|--------|----------|------|-------|
| Button | ✅ | ✅ | ⚠️ | 8/10 |
| Input | ✅ | ⚠️ | ❌ | 5/10 |

### Priority Actions
1. [Most impactful improvement]
2. [Second priority]
3. [Third priority]
```

## Output — Document

```markdown
## Component: [Name]

### Description
[What this component is and when to use it]

### Variants
| Variant | Use When |
|---------|----------|
| [Primary] | [Main actions] |
| [Secondary] | [Supporting actions] |

### Props / Properties
| Property | Type | Default | Description |
|----------|------|---------|-------------|
| [prop] | [type] | [default] | [description] |

### States
| State | Visual | Behavior |
|-------|--------|----------|
| Default | [description] | — |
| Hover | [description] | [interaction] |
| Active | [description] | [interaction] |
| Disabled | [description] | Non-interactive |
| Loading | [description] | [animation] |

### Accessibility
- **Role**: [ARIA role]
- **Keyboard**: [Tab, Enter, Escape behavior]
- **Screen reader**: [Announced as...]

### Do's and Don'ts
| ✅ Do | ❌ Don't |
|------|---------|
| [Best practice] | [Anti-pattern] |

### Code Example
[Framework-appropriate code snippet]
```

## Output — Extend

```markdown
## New Component: [Name]

### Problem
[What user need or gap this component addresses]

### Existing Patterns
| Related Component | Similarity | Why It's Not Enough |
|-------------------|-----------|---------------------|
| [Component] | [What's shared] | [What's missing] |

### Proposed Design

#### API / Props
| Property | Type | Default | Description |
|----------|------|---------|-------------|
| [prop] | [type] | [default] | [description] |

#### Variants
| Variant | Use When | Visual |
|---------|----------|--------|
| [Variant] | [Scenario] | [Description] |

#### States
| State | Behavior | Notes |
|-------|----------|-------|
| Default | [Description] | — |
| Hover | [Description] | [Interaction] |
| Disabled | [Description] | Non-interactive |
| Loading | [Description] | [Animation] |

#### Tokens Used
- Colors: [Which tokens]
- Spacing: [Which tokens]
- Typography: [Which tokens]

### Accessibility
- **Role**: [ARIA role]
- **Keyboard**: [Expected interactions]
- **Screen reader**: [Announced as...]

### Open Questions
- [Decision that needs design review]
- [Edge case to resolve]
```

## If Connectors Available

If **~~design tool** is connected:
- Audit components directly in Figma — check naming, variants, and token usage
- Pull component properties and layer structure for documentation

If **~~knowledge base** is connected:
- Search for existing component documentation and usage guidelines
- Publish updated documentation to your wiki

## Tips

1. **Start with an audit** — Know where you are before deciding where to go.
2. **Document as you build** — It's easier to document a component while designing it.
3. **Prioritize coverage over perfection** — 80% of components documented beats 100% of 10 components.
````

</details>
