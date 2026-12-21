# OAuthを設定する

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/setup-zoom-oauth/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/setup-zoom-oauth/SKILL.md`

## 定義情報

- 登録名　`setup-zoom-oauth`
- 用途　Zoom認証を正しく実装します。アプリの認証設定、OAuth付与の選択、スコープのリクエスト、トークンの更新処理、またはauthの失敗のデバッグ時に使用します。


# /setup-zoom-oauth

auth がブロッカーであるか、またはauth の選択肢が統合全体を形作るときにこのスキルを使用します。

## 範囲

- アプリの種類選択
- OAuth の付与選択
- スコープ計画
- トークン交換とリフレッシュ
- Auth デバッグと環境の仮定

## 作業の流れ

1. アプリモデルを決定し、誰が承認しているかを判断します。
2. 正しい付与フローを選択します。
3. ユーザフローのスコープを最小限に特定します。
4. トークンの保存とリフレッシュの動作を定義します。
5. 上記がクリアされた後のみ、最も深い関連リファレンスのドキュメントへのルート。

## 第一次参照

- [oauth(オウス)](../oauth/SKILL.ja.md)
- [総合案内](../general/SKILL.ja.md)
- [rest-api](../rest-api/SKILL.ja.md)

## よくある間違い

- 俳優とテナントモデルを明らかにする前に、助成金を選ぶ
- 正確なワークフローを確認する前に、広範なスコープを求める
- リフレッシュトークンの動作とトークンのライフサイクル処理を促す
- 新しく返されたものを格納する代わりに、成功したリフレッシュ後の古いリフレッシュトークンを再利用
- auth の失敗を、アプリの設定を最初にチェックせずに API の失敗として扱います

---

<details>
<summary>原文を開く</summary>

````text
---
name: setup-zoom-oauth
description: Implement Zoom authentication correctly. Use when setting up app credentials, choosing an OAuth grant, requesting scopes, handling token refresh, or debugging auth failures.
---

# /setup-zoom-oauth

Use this skill when auth is the blocker or when auth choices will shape the entire integration.

## Scope

- App type selection
- OAuth grant selection
- Scope planning
- Token exchange and refresh
- Auth debugging and environment assumptions

## Workflow

1. Determine the app model and who is authorizing whom.
2. Choose the correct grant flow.
3. Identify minimum scopes for the user flow.
4. Define token storage and refresh behavior.
5. Route into the deepest relevant reference docs only after the above is clear.

## Primary References

- [oauth](../oauth/SKILL.md)
- [general](../general/SKILL.md)
- [rest-api](../rest-api/SKILL.md)

## Common Mistakes

- Picking a grant before clarifying the actor and tenant model
- Asking for broad scopes before confirming the exact workflow
- Forgetting refresh-token behavior and token lifecycle handling
- Reusing an old refresh token after a successful refresh instead of storing the newly returned one
- Treating auth failures as API failures without checking app configuration first
````

</details>
