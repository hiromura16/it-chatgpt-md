# トークン管理(チームチャットAPI)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/examples/token-management.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/examples/token-management.md`

# トークン管理(チームチャットAPI)

## ストレージ

ユーザごとの店:

- `access_token`
- `refresh_token`
- `expires_at` (絶対タイムスタンプ)

## 戦略をリフレッシュ

- API 呼び出しがトークンの有効期限に失敗したときに「just-in-time」をリフレッシュするか、
- いつ `now >= expires_at - 60s` を .

## ピットフォールズ

- トークンをリフレッシュするか、または再発することができます(ユーザーはアプリを削除し、管理者ブロックアプリ)。
- スコープを変更すると、既存のユーザーは再認証が必要になる場合があります。

---

<details>
<summary>原文を開く</summary>

````text
# Token Management (Team Chat API)

## Storage

Store per-user:

- `access_token`
- `refresh_token`
- `expires_at` (absolute timestamp)

## Refresh Strategy

- Refresh "just-in-time" when an API call fails with token expiry, or
- Refresh proactively when `now >= expires_at - 60s`.

## Pitfalls

- Refresh tokens can expire or be revoked (user removes app, admin blocks app).
- When you change scopes, existing users may need to reauthorize.

````

</details>
