# アクセシビリティを点検する

[総合目次](../../../README.md) ｜ [デザイン](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/design/skills/accessibility-review/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`design/skills/accessibility-review/SKILL.md`

## 定義情報

- 登録名　`accessibility-review`
- 用途　設計またはページでWCAG 2.1 AAアクセシビリティ監査を実行します。 「オーディオアクセシビリティ」、 "チェック a11y"、または色コントラスト、キーボードナビゲーション、タッチターゲットサイズ、または手元前の画面リーダーの動作のためのデザインを検討するとき。
- 引数の例　"<Figma URL, URL, or description>"


# /accessibility-review

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

WCAG 2.1 AAアクセス対応のブラウザの設計またはページを監査します。

## 使い方

``````text
/accessibility-review $ の費用
``````

アクセシビリティの監査: @$1

## WCAG 2.1 AA クイックリファレンス

### 浸透可能
- **1.1.1** テキスト以外のコンテンツは、altテキストを持っています
- **1.3.1** 情報と構造が密集的に伝えられた
- **1.4.3** コントラスト比 >=4.5:1(通常テキスト)、>=3:1(大きいテキスト)
- **1.4.11** ノンテキストコントラスト >= 3:1 (UIコンポーネント、グラフィック)

### オペラブル
- **2.1.1** キーボードで利用可能なすべての機能
- **2.4.3** 論理的フォーカスオーダー
- **2.4.7** 可視焦点インジケータ
- **2.5.5** タッチターゲット >= 44x44 CSSピクセル

### よくある質問
- **3.2.1** 焦点を合わせることは予測可能(予期しない変更無し)
- **3.3.1** エラー識別(エラーを記述)
- **3.3.2** 入力ラベルまたは指示

### ブラス
- **4.1.2** すべてのUIコンポーネントの名前、ロール、値

## よくある問題

1. 不十分な色の対照
2. フォームラベルを欠く
3. インタラクティブな要素へのキーボードアクセスなし
4. 意味のある画像にaltテキストを欠く
5. モーダルの焦点トラップ
6. ARIAのランドマークを見逃す
7. 制御なしで自動再生媒体
8. 延長オプションなしで制限時間

## 試験アプローチ

1. 自動スキャン(問題のカット〜30%)
2. キーボードのみのナビゲーション
3. スクリーンリーダーテスト(VoiceOver、NVDA)
4. 色の対照の証明
5. 200%にZoom - レイアウトは壊れますか?

## 出力

``````text
## アクセシビリティ監査: [デザイン/ページ名]
**スタンダード:** WCAG 2.1 AA | **日程:** [日程]

### 要点
**見つかった問題:** [X] | **重要な:** [X] | **メジャー:** [X] | **マイナー:** [X]

### 探知

#### 浸透可能
| # | 問題 | WCAGのクレーター | 重症度 | おすすめ商品 |
|---|-------|---------------|----------|----------------|
| 1 | [ いすえ ] | [1.4.3 コントラスト] | ∟ クリティカル | [修正] |

#### オペラブル
| # | 問題 | WCAGのクレーター | 重症度 | おすすめ商品 |
|---|-------|---------------|----------|----------------|
| 1 | [ いすえ ] | [2.1.1 キーボード] | 🟡 Major | [修正] |

#### よくある質問
| # | 問題 | WCAGのクレーター | 重症度 | おすすめ商品 |
|---|-------|---------------|----------|----------------|
| 1 | [ いすえ ] | [3.3.2 ラベル] | マイナー | [修正] |

#### ブラス
| # | 問題 | WCAGのクレーター | 重症度 | おすすめ商品 |
|---|-------|---------------|----------|----------------|
| 1 | [ いすえ ] | [4.1.2 名称、役割、値] | 🟡 Major | [修正] |

### 色の対照の点検
| エレメント | フォアグラウンド | 背景: | 比率 | 必須 | パス? |
|---------|-----------|------------|-------|----------|-------|
| [本文] | [色] | [色] | [X]:1 | 4.5:1 | ✅/❌ |

### キーボードの運行
| エレメント | タブの注文 | Enter/Space | エスケープ | 矢印キー |
|---------|-----------|-------------|--------|------------|
| [要素] | [注文] | [行動] | [行動] | [行動] |

### スクリーンの読者
| エレメント | 発表者として | 問題 |
|---------|-------------|-------|
| [要素] | [SR が言うこと] | 【もしあれば可能】 |

### 優先順位の修正
1. **[ 直流修正 ]** — 影響 [who] とブロック [what]
2. **[主な修正]** — [who] の [what] を改善します。
3. **[マイナー修正]** — ニースが持っている
``````

## コネクターが利用できる場合

**～デザインツール** が接続されている場合:
- 色の値、フォントサイズ、タッチターゲットを図形から直接検査
- コンポーネントARIAロールとキーボードの動作を設計仕様でチェック

**～プロジェクトトラッカー** が接続されている場合:
- 重症とWCAGの基準で各アクセシビリティを見つけるためのチケットを作成します。
- 既存のアクセシビリティの是正エピックへの検索リンク

## ヒント

1. **コントラストとキーボードで始める** — これらは、最もよくある問題と影響力のある問題のキャッチ。
2. **実際の支援技術でテスト** — 私の監査は素晴らしいスタートですが、VoiceOver/NVDA による手動テストではできないことをキャッチします。
3. **衝撃による優先順位付け** — ユーザーのブロックを最初に修正し、後で研磨します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: accessibility-review
description: Run a WCAG 2.1 AA accessibility audit on a design or page. Trigger with "audit accessibility", "check a11y", "is this accessible?", or when reviewing a design for color contrast, keyboard navigation, touch target size, or screen reader behavior before handoff.
argument-hint: "<Figma URL, URL, or description>"
---

# /accessibility-review

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Audit a design or page for WCAG 2.1 AA accessibility compliance.

## Usage

```
/accessibility-review $ARGUMENTS
```

Audit for accessibility: @$1

## WCAG 2.1 AA Quick Reference

### Perceivable
- **1.1.1** Non-text content has alt text
- **1.3.1** Info and structure conveyed semantically
- **1.4.3** Contrast ratio >= 4.5:1 (normal text), >= 3:1 (large text)
- **1.4.11** Non-text contrast >= 3:1 (UI components, graphics)

### Operable
- **2.1.1** All functionality available via keyboard
- **2.4.3** Logical focus order
- **2.4.7** Visible focus indicator
- **2.5.5** Touch target >= 44x44 CSS pixels

### Understandable
- **3.2.1** Predictable on focus (no unexpected changes)
- **3.3.1** Error identification (describe the error)
- **3.3.2** Labels or instructions for inputs

### Robust
- **4.1.2** Name, role, value for all UI components

## Common Issues

1. Insufficient color contrast
2. Missing form labels
3. No keyboard access to interactive elements
4. Missing alt text on meaningful images
5. Focus traps in modals
6. Missing ARIA landmarks
7. Auto-playing media without controls
8. Time limits without extension options

## Testing Approach

1. Automated scan (catches ~30% of issues)
2. Keyboard-only navigation
3. Screen reader testing (VoiceOver, NVDA)
4. Color contrast verification
5. Zoom to 200% — does layout break?

## Output

```markdown
## Accessibility Audit: [Design/Page Name]
**Standard:** WCAG 2.1 AA | **Date:** [Date]

### Summary
**Issues found:** [X] | **Critical:** [X] | **Major:** [X] | **Minor:** [X]

### Findings

#### Perceivable
| # | Issue | WCAG Criterion | Severity | Recommendation |
|---|-------|---------------|----------|----------------|
| 1 | [Issue] | [1.4.3 Contrast] | 🔴 Critical | [Fix] |

#### Operable
| # | Issue | WCAG Criterion | Severity | Recommendation |
|---|-------|---------------|----------|----------------|
| 1 | [Issue] | [2.1.1 Keyboard] | 🟡 Major | [Fix] |

#### Understandable
| # | Issue | WCAG Criterion | Severity | Recommendation |
|---|-------|---------------|----------|----------------|
| 1 | [Issue] | [3.3.2 Labels] | 🟢 Minor | [Fix] |

#### Robust
| # | Issue | WCAG Criterion | Severity | Recommendation |
|---|-------|---------------|----------|----------------|
| 1 | [Issue] | [4.1.2 Name, Role, Value] | 🟡 Major | [Fix] |

### Color Contrast Check
| Element | Foreground | Background | Ratio | Required | Pass? |
|---------|-----------|------------|-------|----------|-------|
| [Body text] | [color] | [color] | [X]:1 | 4.5:1 | ✅/❌ |

### Keyboard Navigation
| Element | Tab Order | Enter/Space | Escape | Arrow Keys |
|---------|-----------|-------------|--------|------------|
| [Element] | [Order] | [Behavior] | [Behavior] | [Behavior] |

### Screen Reader
| Element | Announced As | Issue |
|---------|-------------|-------|
| [Element] | [What SR says] | [Problem if any] |

### Priority Fixes
1. **[Critical fix]** — Affects [who] and blocks [what]
2. **[Major fix]** — Improves [what] for [who]
3. **[Minor fix]** — Nice to have
```

## If Connectors Available

If **~~design tool** is connected:
- Inspect color values, font sizes, and touch targets directly from Figma
- Check component ARIA roles and keyboard behavior in the design spec

If **~~project tracker** is connected:
- Create tickets for each accessibility finding with severity and WCAG criterion
- Link findings to existing accessibility remediation epics

## Tips

1. **Start with contrast and keyboard** — These catch the most common and impactful issues.
2. **Test with real assistive technology** — My audit is a great start, but manual testing with VoiceOver/NVDA catches things I can't.
3. **Prioritize by impact** — Fix issues that block users first, polish later.
````

</details>
