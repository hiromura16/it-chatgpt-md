# ユーザー管理(ユーザー管理) Create/List/Update )

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/examples/user-management.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/examples/user-management.md`

# ユーザー管理(ユーザー管理) Create/List/Update )

このドキュメントは、一般的な「ユーザーをリスト/ユーザー/検索ユーザーを作成する」フォーラムクラスターを対象としています。

## 共通タスク

- ユーザをページネーションで一覧表示
- ユーザー作成(custCreate/SSO ユーザはアカウント設定により異なります)
- ユーザタイプ/ライセンスの更新
- ユーザを非アクティブ化/削除する

## ピットフォールズ

- ページサイズとプランの制限。
- ユーザ操作に必要な範囲だけを管理します。
- 「名前で検索」は、直接フィルタとして常にサポートされていません。ページやフィルターのクライアント側が必要な場合があります。

---

<details>
<summary>原文を開く</summary>

````text
# User Management (Create/List/Update)

This doc targets the common "how do I list users / create users / search users" forum clusters.

## Common Tasks

- List users with pagination
- Create user (custCreate / SSO users vary by account settings)
- Update user type/license
- Deactivate/delete users

## Pitfalls

- Page size vs plan limits.
- Admin-only scopes needed for many user operations.
- "Search by first name" is not always supported as a direct filter; you may need to page and filter client-side.

````

</details>
