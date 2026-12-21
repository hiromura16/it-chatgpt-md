# 実装担当にデザインを引き継ぐ

[総合目次](../../../README.md) ｜ [デザイン](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/design/skills/design-handoff/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`design/skills/design-handoff/SKILL.md`

## 定義情報

- 登録名　`design-handoff`
- 用途　開発者の手渡仕様を設計から生成します。設計がエンジニアリングの準備ができ、スペックシートカバーレイアウト、デザイントークン、コンポーネントのプロップ、インタラクションステート、レスポンシブポイント、エッジケース、アニメーションの詳細が必要な場合に使用できます。
- 引数の例　"<Figma URL or design description>"


# /design-handoff

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

設計から包括的な開発者向けハンドオフ文書を生成します。

## 使い方

``````text
/design-handoff $ の費用
``````

ハンドオフの仕様を生成します。: @$1

Figma URL が提供されている場合は、Figma からデザインをプルします。それ以外の場合は、提供された説明やスクリーンショットから作業してください。

## 含まれているもの

### ビジュアル仕様
- 正確な測定(パディング、マージン、幅)
- デザイントークン参照(色、タイポグラフィ、間隔)
- 応答的なブレークポイントと行動
- コンポーネントのバリアントと状態

### 相互作用の指定
- クリック/タップの動作
- フーバー状態
- トランジションとアニメーション(デュレーション、リース)
- ゲスチャーサポート(スワイプ、ピンチ、ロングプレス)

### コンテンツ仕様
- キャラクターの制限
- トラncation の動作
- 空の状態
- ローディングの状態
- エラー状態

### エッジケース
- 最小限/最大コンテンツ
- 国際テキスト(長文字列)
- 接続速度を下げる
- データの欠如

### アクセシビリティ
- 焦点の順序
- ARIA ラベルとロール
- キーボードの相互作用
- スクリーンリーダー発表

## 経営理念

1. **想定しない** — 未指定の場合、開発者は推測します。すべてを指定します。
2. **トークンを使用して、値ではなく** — リファレンス `spacing-md` ではない `16px` .
3. **すべての状態を表示** — デフォルト、ホバー、アクティブ、無効、読み込み、エラー、空の。
4. **理由を記述する** — 「主に片手を使うため、モバイル上ではこの崩壊」は開発者が判断をうまく行えるのに役立ちます。

## 出力

``````text
## ハンドオフ仕様: [特徴/画面名]

### 概要
[この画面/フィード、ユーザーコンテキストとは]

### レイアウト
[システム、ブレークポイント、応答行動をグリッド化]

### 使用される設計トークン
| トークン | バリュー | 使い方 |
|-------|-------|-------|
| `color-primary` | #[ヘックス] | CTAボタン、リンク |
| `spacing-md` | [X]px(X) の | セクション間 |
| `font-heading-lg` | [size/weight/family] | ページのタイトル |

### コンポーネント
| コンポーネント | バリアント | フィードバック | 補足 |
|-----------|---------|-------|-------|
| [コンポーネント] | [変数] | [プロップ] | [特別行動] |

### 国家と相互作用
| エレメント | ステート | ビーキャビター |
|---------|-------|----------|
| [CTAボタン] | フーバー | [背景が濃く10%] |
| [CTAボタン] | ローディング | [ディナー・障害者] |
| [フォーム] | エラー | [赤い境界線、下のエラーメッセージ] |

### 責任ある行動
| ブレイクポイント | 変更点 |
|------------|---------|
| デスクトップ(>1024px) | [デフォルトレイアウト] |
| タブレット(768-1024px) | 【変更内容】 |
| モバイル (<768px) | 【変更内容】 |

### エッジケース
- **空室状況** : [データがないときの表示]
- **長いテキスト** : [運営ルール]
- **ローディング** : [スケルトンまたはスピナー]
- **エラー** : [エラー状態の外観]

### アニメーション/モーション
| エレメント | トリガー | アニメーション | 期間 | イーシング |
|---------|---------|-----------|----------|--------|
| [要素] | [トリガー] | [説明] | [ms] の | [その他] |

### アクセシビリティ・ノート
- [フォーカスオーダー]
- [ARIAラベルが必要]
- [キーボードのやり取り]
``````

## コネクターが利用できる場合

**～デザインツール** が接続されている場合:
- Figma から正確な測定、トークン、コンポーネントのスペックをプル
- アセットをエクスポートし、完全なスペックシートを生成する

**～プロジェクトトラッカー** が接続されている場合:
- 実装チケットにハンドオフをリンク
- 仕様の各セクションごとにサブタスクを作成します。

## ヒント

1. **図間リンクを共有する** — 正確な測定、トークン、コンポーネント情報を引き出すことができます。
2. **面出の端の場合** — 「100項目で何が起こるか?」と、私には限界条件を推測するのに役立ちます。
3. **techスタックを指定する** — "React + Tailwind" は、適切な実装ノートを提供するのに役立ちます。

---

<details>
<summary>原文を開く</summary>

````text
---
name: design-handoff
description: Generate developer handoff specs from a design. Use when a design is ready for engineering and needs a spec sheet covering layout, design tokens, component props, interaction states, responsive breakpoints, edge cases, and animation details.
argument-hint: "<Figma URL or design description>"
---

# /design-handoff

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Generate comprehensive developer handoff documentation from a design.

## Usage

```
/design-handoff $ARGUMENTS
```

Generate handoff specs for: @$1

If a Figma URL is provided, pull the design from Figma. Otherwise, work from the provided description or screenshot.

## What to Include

### Visual Specifications
- Exact measurements (padding, margins, widths)
- Design token references (colors, typography, spacing)
- Responsive breakpoints and behavior
- Component variants and states

### Interaction Specifications
- Click/tap behavior
- Hover states
- Transitions and animations (duration, easing)
- Gesture support (swipe, pinch, long-press)

### Content Specifications
- Character limits
- Truncation behavior
- Empty states
- Loading states
- Error states

### Edge Cases
- Minimum/maximum content
- International text (longer strings)
- Slow connections
- Missing data

### Accessibility
- Focus order
- ARIA labels and roles
- Keyboard interactions
- Screen reader announcements

## Principles

1. **Don't assume** — If it's not specified, the developer will guess. Specify everything.
2. **Use tokens, not values** — Reference `spacing-md` not `16px`.
3. **Show all states** — Default, hover, active, disabled, loading, error, empty.
4. **Describe the why** — "This collapses on mobile because users primarily use one-handed" helps developers make good judgment calls.

## Output

```markdown
## Handoff Spec: [Feature/Screen Name]

### Overview
[What this screen/feature does, user context]

### Layout
[Grid system, breakpoints, responsive behavior]

### Design Tokens Used
| Token | Value | Usage |
|-------|-------|-------|
| `color-primary` | #[hex] | CTA buttons, links |
| `spacing-md` | [X]px | Between sections |
| `font-heading-lg` | [size/weight/family] | Page title |

### Components
| Component | Variant | Props | Notes |
|-----------|---------|-------|-------|
| [Component] | [Variant] | [Props] | [Special behavior] |

### States and Interactions
| Element | State | Behavior |
|---------|-------|----------|
| [CTA Button] | Hover | [Background darken 10%] |
| [CTA Button] | Loading | [Spinner, disabled] |
| [Form] | Error | [Red border, error message below] |

### Responsive Behavior
| Breakpoint | Changes |
|------------|---------|
| Desktop (>1024px) | [Default layout] |
| Tablet (768-1024px) | [What changes] |
| Mobile (<768px) | [What changes] |

### Edge Cases
- **Empty state**: [What to show when no data]
- **Long text**: [Truncation rules]
- **Loading**: [Skeleton or spinner]
- **Error**: [Error state appearance]

### Animation / Motion
| Element | Trigger | Animation | Duration | Easing |
|---------|---------|-----------|----------|--------|
| [Element] | [Trigger] | [Description] | [ms] | [easing] |

### Accessibility Notes
- [Focus order]
- [ARIA labels needed]
- [Keyboard interactions]
```

## If Connectors Available

If **~~design tool** is connected:
- Pull exact measurements, tokens, and component specs from Figma
- Export assets and generate a complete spec sheet

If **~~project tracker** is connected:
- Link the handoff to the implementation ticket
- Create sub-tasks for each section of the spec

## Tips

1. **Share the Figma link** — I can pull exact measurements, tokens, and component info.
2. **Mention edge cases** — "What happens with 100 items?" helps me spec boundary conditions.
3. **Specify the tech stack** — "We use React + Tailwind" helps me give relevant implementation notes.
````

</details>
