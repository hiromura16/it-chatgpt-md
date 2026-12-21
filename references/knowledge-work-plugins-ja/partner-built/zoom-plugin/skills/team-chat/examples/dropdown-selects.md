# ドロップダウンセレクト(チャットボットAPI)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/examples/dropdown-selects.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/examples/dropdown-selects.md`

# ドロップダウンセレクト(チャットボットAPI)

ドロップダウンは、次の場合に使用できます。

- チャンネルを選ぶ
- ユーザを選択
- 固定リストから選択する

## パターン

1. 選択/ドロップダウン要素でカードを送信します。
2. ユーザはオプションを選択し、送信(またはアクションをトリガー)。
3. Webhook および更新の状態によるハンドルの選択。

---

<details>
<summary>原文を開く</summary>

````text
# Dropdown Selects (Chatbot API)

Dropdowns can be used for:

- picking a channel
- selecting a user
- selecting from a fixed list

## Pattern

1. Send a card with a select/dropdown element.
2. User selects an option and submits (or triggers an action).
3. Handle selection via webhook and update state.

````

</details>
