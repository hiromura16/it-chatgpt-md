# 画面の文言を書く

[総合目次](../../../README.md) ｜ [デザイン](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/design/skills/ux-copy/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`design/skills/ux-copy/SKILL.md`

## 定義情報

- 登録名　`ux-copy`
- 用途　UXコピーを記述またはレビューする — コピー、エラーメッセージ、空の状態、CTA。 「書き込みコピー」でトリガーし、「このボタンが言うべきことは何ですか?」、またはCTAをネーミングするとき、確認ダイアログを単語化して空の状態を埋めたり、テキストをオンボーディングしたりします。
- 引数の例　"<context or copy to review>"


# /ux-copy

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

任意のインターフェイスコンテキスト用のUXコピーを書き込みまたはレビューします。

## 使い方

``````text
/ux-copy $ の費用
``````

## あなたから必要なもの

- **背景** : 画面、フロー、機能の点は?
- **ユーザーの状態** : ユーザが何をしようとしているのか? どんな感じですか?
- **トーン** : フォーマル、フレンドリーで遊び心のある、安心ですか?
- **制約** : キャラクターの制限、プラットフォームのガイドライン?

## 経営理念

1. **クリア** : まさにどういう意味かを言う。気道なし、曖昧さはない。
2. **簡体中文** : 意味を伝える最少の単語を使用してください。
3. **コンサルティング** : どこでも同じことの用語と同じです。
4. **おすすめ** : それぞれの単語は、ユーザーが目標を達成するのに役立つはずです。
5. **ヒューマン** : ロボットではなく、親切な人のように書きます。

## コピーパターン

### CTAs
- 動詞から始める:「無料トライアルを開始」、「変更を保存」、 「レポートのダウンロード」
- 具体的には「アカウントの作成」ではなく「登録」
- ラベルへの結果の一致

### エラーメッセージ
構造:何が起こったのか + なぜ+修正する方法
- 「決済が拒否されました。カードは銀行によって低下しました。別のカードを試したり、銀行に連絡してください」

### 空室状況
構造:これが何であるか+なぜそれが空ですか+開始する方法
- 「プロジェクトはまだありません。まず、チームとコラボしてスタートするプロジェクトを立ち上げましょう」

### 確認ダイアログ
- アクションをクリア: "3ファイルを削除しますか?" ではなく "あなたは確かに?
- 結果の記述: 「これは元に戻すことができません」
- アクションでラベルボタン: "ファイルを削除します"/ "Keep files" は "OK"/ "Cancel" ではありません

### ツールチップ
- 簡潔で、有用で、決して明らかではありません

### ローディングの国
- 期待を置き、不安を減らして下さい

### オンボーディング
- 進歩的な開示、一度に1つのコンセプト

## 声とトーン

コンテキストにトーンを適応させる:
- **成功事例** : 祝いが上を上回らない
- **エラー** : 共感的で親切
- **警告** : クリアで実用的な
- **ネチュラル** : 情報と簡潔

## 出力

``````text
## UX コピー: [コンテキスト]

### 推奨コピー
**[要素]** : [コピー]

### 代替案
| 選択オプション | コピー | トーン | 最もよいのための |
|--------|------|------|----------|
| A | [コピー] | [トン] | 【利用時】 |
| B | [コピー] | [トン] | 【利用時】 |
| C | [コピー] | [トン] | 【利用時】 |

### ライエーター
[このコピーがなぜ機能するのか — ユーザのコンテキスト、明快さ、アクション指向性]

### 局部化ノート
[翻訳者が知っておくべきこと — 避けたい、キャラクターの拡張、文化的なコンテキスト)
``````

## コネクターが利用できる場合

**～ナレッジベース～** が接続されている場合:
- ブランドボイスガイドラインとコンテンツスタイルガイドを引き出します
- 既存のコピーパターンと用語基準をチェック

**～デザインツール** が接続されている場合:
- Figma の画面コンテキストを表示して、フルユーザフローを把握
- キャラクターの制限とレイアウト制約をデザインからチェック

## ヒント

1. **コンテキストについて具体的に** — 「支払いが失敗したときにエラーメッセージ」は「エラーメッセージ」よりも優れています。
2. **ブランドボイスをシェアする** — 「私たちは、プロで暖かい」と、あなたのトーンにマッチするのを助けます。
3. **ユーザーの感情的な状態を考慮してください。** — エラーメッセージは共感が必要です。成功メッセージは祝うことができます。

---

<details>
<summary>原文を開く</summary>

````text
---
name: ux-copy
description: Write or review UX copy — microcopy, error messages, empty states, CTAs. Trigger with "write copy for", "what should this button say?", "review this error message", or when naming a CTA, wording a confirmation dialog, filling an empty state, or writing onboarding text.
argument-hint: "<context or copy to review>"
---

# /ux-copy

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Write or review UX copy for any interface context.

## Usage

```
/ux-copy $ARGUMENTS
```

## What I Need From You

- **Context**: What screen, flow, or feature?
- **User state**: What is the user trying to do? How are they feeling?
- **Tone**: Formal, friendly, playful, reassuring?
- **Constraints**: Character limits, platform guidelines?

## Principles

1. **Clear**: Say exactly what you mean. No jargon, no ambiguity.
2. **Concise**: Use the fewest words that convey the full meaning.
3. **Consistent**: Same terms for the same things everywhere.
4. **Useful**: Every word should help the user accomplish their goal.
5. **Human**: Write like a helpful person, not a robot.

## Copy Patterns

### CTAs
- Start with a verb: "Start free trial", "Save changes", "Download report"
- Be specific: "Create account" not "Submit"
- Match the outcome to the label

### Error Messages
Structure: What happened + Why + How to fix
- "Payment declined. Your card was declined by your bank. Try a different card or contact your bank."

### Empty States
Structure: What this is + Why it's empty + How to start
- "No projects yet. Create your first project to start collaborating with your team."

### Confirmation Dialogs
- Make the action clear: "Delete 3 files?" not "Are you sure?"
- Describe consequences: "This can't be undone"
- Label buttons with the action: "Delete files" / "Keep files" not "OK" / "Cancel"

### Tooltips
- Concise, helpful, never obvious

### Loading States
- Set expectations, reduce anxiety

### Onboarding
- Progressive disclosure, one concept at a time

## Voice and Tone

Adapt tone to context:
- **Success**: Celebratory but not over the top
- **Error**: Empathetic and helpful
- **Warning**: Clear and actionable
- **Neutral**: Informative and concise

## Output

```markdown
## UX Copy: [Context]

### Recommended Copy
**[Element]**: [Copy]

### Alternatives
| Option | Copy | Tone | Best For |
|--------|------|------|----------|
| A | [Copy] | [Tone] | [When to use] |
| B | [Copy] | [Tone] | [When to use] |
| C | [Copy] | [Tone] | [When to use] |

### Rationale
[Why this copy works — user context, clarity, action-orientation]

### Localization Notes
[Anything translators should know — idioms to avoid, character expansion, cultural context]
```

## If Connectors Available

If **~~knowledge base** is connected:
- Pull your brand voice guidelines and content style guide
- Check for existing copy patterns and terminology standards

If **~~design tool** is connected:
- View the screen context in Figma to understand the full user flow
- Check character limits and layout constraints from the design

## Tips

1. **Be specific about context** — "Error message when payment fails" is better than "error message."
2. **Share your brand voice** — "We're professional but warm" helps me match your tone.
3. **Consider the user's emotional state** — Error messages need empathy. Success messages can celebrate.
````

</details>
