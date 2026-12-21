# データベースの統合(ステートフルボット)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/examples/database-integration.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/examples/database-integration.md`

# データベースの統合(ステートフルボット)

必要なときに状態を保存します。

- 複数のステップワークフロー
- 承認の承認
- Zoomユーザーを社内システムユーザーにリンクする

## 提案されたテーブル

- `installations` (account_id, bot_jid, created_at)
- `users` (zoom_jid, internal_user_id)
- `workflows` ( workflow_id , ステータス, payload_json )

---

<details>
<summary>原文を開く</summary>

````text
# Database Integration (Stateful Bots)

Store state when you need:

- multi-step workflows
- approvals
- linking Zoom users to internal system users

## Suggested Tables

- `installations` (account_id, bot_jid, created_at)
- `users` (zoom_jid, internal_user_id)
- `workflows` (workflow_id, status, payload_json)

````

</details>
