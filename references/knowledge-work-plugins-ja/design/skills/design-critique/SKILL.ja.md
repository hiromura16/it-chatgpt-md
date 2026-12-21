# デザインを講評する

[総合目次](../../../README.md) ｜ [デザイン](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/design/skills/design-critique/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`design/skills/design-critique/SKILL.md`

## 定義情報

- 登録名　`design-critique`
- 用途　ユーザビリティ、階層、一貫性に関する構造設計フィードバックを取得します。 「このデザインを見直します」とトリガー、「このモックアップを批判する」、またはこの画面について考えるものは何ですか?、またはFimaリンクやスクリーンショットを共有するときに、探査から最終的な研磨まであらゆる段階でフィードバックします。
- 引数の例　"<Figma URL, screenshot, or description>"


# /design-critique

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

複数の次元を横断して構造設計フィードバックを得て下さい。

## 使い方

``````text
/design-critique $ の費用
``````

デザインレビュー:@$1

Figma URL が提供されている場合は、Figma からデザインをプルします。ファイルを参照している場合は、それを読み込みます。それ以外の場合は、ユーザにその設計を記述または共有するように依頼してください。

## あなたから必要なもの

- **デザイン** : 図マ URL、スクリーンショット、または詳細な説明
- **背景** : 誰がそれですか? どの段階(探査、精製、最終)?
- **フォーカス**(オプション):「モバイル上のフォーカス」または「オンボーディングフローの焦点」

## クリティー・フレームワーク

### 1. ファーストインプレッション(2秒)
- 目を引くものは?正しいですか?
- 感情的な反応は何ですか?
- 目的はすぐに明確ですか。

### 2. ユーザビリティ
- ユーザーが目標を達成できますか?
- ナビゲーションは直感的ですか?
- インタラクティブな要素は明らかですか?
- 不要な手順はありますか?

### 3. 視覚階層
- 読書の注文はありますか?
- 正しい要素は強調されていますか?
- 空白は有効に使用されますか?
- 正しい階層を作成するタイポグラフィですか?

### 4. 一貫性
- デザインシステムに従えばいいですか?
- 間隔、色、およびタイポグラフィは一貫していますか?
- 同様の要素は同様に動作しますか?

### 5. アクセシビリティ
- 色の対照の比率
- タッチターゲットサイズ
- テキストの読みやすさ
- 画像を代替テキスト

## フィードバックを贈る方法

- **具体的に** : 「CTAはナビゲーションと競合する」ではなく「レイアウトが混在している」
- **理由を説明** : フィードバックを設計原則またはユーザーのニーズにつなげる
- **代替を提案する** : 問題を特定し、解決を提案するだけではありません
- **作品紹介** : 良好なフィードバックには、正の観察が含まれています
- **ステージを合わせる**: 初期調査は最終的な磨くより異なったフィードバックを得ます

## 出力

``````text
## デザイン・クリティー: [デザイン名]

### 全体的印象
[1-2 文の最初の反応 — どのような作品、最大の機会」

### ユーザビリティ
| 探す | 重症度 | おすすめ商品 |
|---------|----------|----------------|
| [ いすえ ] | ∟ 批判的/ モデレート/ 閣僚 | [修正] |

### ビジュアル階層
- **目を引くものは何が最初に** : [要素] — [この正しいですか?]
- **読書の流れ** : [レイアウトを移動させる方法は?]
- **従業員** : [正しいことを強調したか?]

### コンサルティング
| エレメント | 問題 | おすすめ商品 |
|---------|-------|----------------|
| [Typography/spacing/color] | 【参加申込】 | [修正] |

### アクセシビリティ
- **色の対照** : [キーテキストのパス/失敗]
- **タッチターゲット** : [サイズを装備しますか?]
- **テキストの読みやすさ** : [フォントサイズ、線高さ]

### どんな作品がうまくいくのか
- [ポジティブ観察1]
- [ポジティブ観察2]

### 優先提言
1. **【最もインパクトのある変化】** — [なぜ、どのようにしてよいか]
2. **[2次優先]** — [なぜ、どのようにしてよいか]
3. **[3つの優先順位]** — [なぜ、どのようにしてよいか]
``````

## コネクターが利用できる場合

**～デザインツール** が接続されている場合:
- 図間から直接設計を引っ張り、コンポーネント、トークン、レイヤーを検査
- 既存の設計システムと比較し、一貫性を保ちます

**～ユーザーフィードバック～** が接続されている場合:
- 最近のユーザーフィードバックとサポートチケットによるクロスリファレンス設計決定

## ヒント

1. **コンテキストを共有する** — 「B2B SaaSのチェックアウトフロー」は、関連するフィードバックを付与するのに役立ちます。
2. **ステージを指定する** — 初期調査は、最終的な研磨よりも異なるフィードバックを取得します。
3. **私に焦点を合わせるために私に尋ねて下さい** — 「ナビゲーションを調べる」と、一面に深さが増します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: design-critique
description: Get structured design feedback on usability, hierarchy, and consistency. Trigger with "review this design", "critique this mockup", "what do you think of this screen?", or when sharing a Figma link or screenshot for feedback at any stage from exploration to final polish.
argument-hint: "<Figma URL, screenshot, or description>"
---

# /design-critique

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Get structured design feedback across multiple dimensions.

## Usage

```
/design-critique $ARGUMENTS
```

Review the design: @$1

If a Figma URL is provided, pull the design from Figma. If a file is referenced, read it. Otherwise, ask the user to describe or share their design.

## What I Need From You

- **The design**: Figma URL, screenshot, or detailed description
- **Context**: What is this? Who is it for? What stage (exploration, refinement, final)?
- **Focus** (optional): "Focus on mobile" or "Focus on the onboarding flow"

## Critique Framework

### 1. First Impression (2 seconds)
- What draws the eye first? Is that correct?
- What's the emotional reaction?
- Is the purpose immediately clear?

### 2. Usability
- Can the user accomplish their goal?
- Is the navigation intuitive?
- Are interactive elements obvious?
- Are there unnecessary steps?

### 3. Visual Hierarchy
- Is there a clear reading order?
- Are the right elements emphasized?
- Is whitespace used effectively?
- Is typography creating the right hierarchy?

### 4. Consistency
- Does it follow the design system?
- Are spacing, colors, and typography consistent?
- Do similar elements behave similarly?

### 5. Accessibility
- Color contrast ratios
- Touch target sizes
- Text readability
- Alternative text for images

## How to Give Feedback

- **Be specific**: "The CTA competes with the navigation" not "the layout is confusing"
- **Explain why**: Connect feedback to design principles or user needs
- **Suggest alternatives**: Don't just identify problems, propose solutions
- **Acknowledge what works**: Good feedback includes positive observations
- **Match the stage**: Early exploration gets different feedback than final polish

## Output

```markdown
## Design Critique: [Design Name]

### Overall Impression
[1-2 sentence first reaction — what works, what's the biggest opportunity]

### Usability
| Finding | Severity | Recommendation |
|---------|----------|----------------|
| [Issue] | 🔴 Critical / 🟡 Moderate / 🟢 Minor | [Fix] |

### Visual Hierarchy
- **What draws the eye first**: [Element] — [Is this correct?]
- **Reading flow**: [How does the eye move through the layout?]
- **Emphasis**: [Are the right things emphasized?]

### Consistency
| Element | Issue | Recommendation |
|---------|-------|----------------|
| [Typography/spacing/color] | [Inconsistency] | [Fix] |

### Accessibility
- **Color contrast**: [Pass/fail for key text]
- **Touch targets**: [Adequate size?]
- **Text readability**: [Font size, line height]

### What Works Well
- [Positive observation 1]
- [Positive observation 2]

### Priority Recommendations
1. **[Most impactful change]** — [Why and how]
2. **[Second priority]** — [Why and how]
3. **[Third priority]** — [Why and how]
```

## If Connectors Available

If **~~design tool** is connected:
- Pull the design directly from Figma and inspect components, tokens, and layers
- Compare against the existing design system for consistency

If **~~user feedback** is connected:
- Cross-reference design decisions with recent user feedback and support tickets

## Tips

1. **Share the context** — "This is a checkout flow for a B2B SaaS" helps me give relevant feedback.
2. **Specify your stage** — Early exploration gets different feedback than final polish.
3. **Ask me to focus** — "Just look at the navigation" gives you more depth on one area.
````

</details>
