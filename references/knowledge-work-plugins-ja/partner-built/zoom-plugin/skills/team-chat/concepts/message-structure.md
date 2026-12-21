# メッセージカード構成(チャットボットAPI)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/concepts/message-structure.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/concepts/message-structure.md`

# メッセージカード構成(チャットボットAPI)

チャットボットメッセージは、カードのようなJSON構造(多くの場合、「メッセージカード」と呼ばれます)を使用します。

## 高レベル形状

- `content.head` : タイトル + オプションのサブヘッド
- `content.body` : ブロックの配列
  - `message` テキストのブロック
  - `fields` キー/値行のブロック
  - `actions` ボタンのブロック
  - `attachments` ブロック画像/リンク

## どこを眺める

- コンポーネントの参照: `../references/message-cards.md`

## 注意点

- ボタンには、インタラクションのWebhookを受け取るときにルーティングできる`value`が含まれています。
- 「Zoomがカードをレンダリングしなかった」というような問題は、JSON の無効な形だけなので、送金前にペイロードを検証します。

---

<details>
<summary>原文を開く</summary>

````text
# Message Card Structure (Chatbot API)

Chatbot messages use a card-like JSON structure (often called "message cards").

## High-Level Shape

- `content.head`: title + optional subhead
- `content.body`: array of blocks
  - `message` blocks for text
  - `fields` blocks for key/value rows
  - `actions` blocks for buttons
  - `attachments` blocks for images/links

## Where To Look

- Component reference: `../references/message-cards.md`

## Common Pitfalls

- Buttons must include a `value` you can route on when you receive an interaction webhook.
- Many issues that look like "Zoom didn't render my card" are just invalid JSON shape; validate your payload before sending.

````

</details>
