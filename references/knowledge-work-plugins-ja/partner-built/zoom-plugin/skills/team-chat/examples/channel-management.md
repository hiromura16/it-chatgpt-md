# チャネル管理(チームチャットAPI)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/examples/channel-management.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/examples/channel-management.md`

# チャネル管理(チームチャットAPI)

典型的な使用例:

- ユーザーが表示できるチャンネルを一覧表示(宛先を選ばせる)。
- チャネルの作成(APIとアカウントポリシーでサポートされる場所)

## ピットフォールズ

- たくさんの「チャンネルをリストできない」問題が欠落しています `chat_channel:read` .
- 管理者ポリシーは、チャネル作成を防止する場合があります。

---

<details>
<summary>原文を開く</summary>

````text
# Channel Management (Team Chat API)

Typical use cases:

- List channels a user can see (to let them pick a destination).
- Create channels (where supported by the API and account policy).

## Pitfalls

- Many "can't list channels" issues are missing `chat_channel:read`.
- Admin policies may prevent channel creation.

````

</details>
