# トークン + スコープの Playbook (無効なアクセストークン/ミススコープ)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/troubleshooting/token-scope-playbook.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/troubleshooting/token-scope-playbook.md`

## 定義情報

タイトル:「トークン+スコープの Playbook (無効なアクセストークン/スコープを欠損する)」


# トークン + スコープの Playbook (無効なアクセストークン/ミススコープ)

これは最も一般的なREST APIフォーラムの失敗をカバーします。

- `401` / `403`
- `"Invalid access token"`
- `"does not contain scopes"`
- `"Access token is expired"`　（アクセストークンの有効期限が切れています）

## ステップ1: OAuth Appタイプを特定する

- **サーバー・ツー・サーバー OAuth** : バックエンドの自動化、ユーザー同意画面なし
- **ユーザー OAuth (authorization_code/PKCE)** : ユーザの行動、ユーザー同意

間違ったアプリタイプは「エンドポイントAではなくBをエンドポイントする」の1つの原因です。

## ステップ2:確認する `me` キーワード規則

- ユーザー OAuth: 利用 `users/me/...`
- S2S OAuth: 実行する **なし** 利用条件 `me` (必要な場合は、実際のuserId/emailを使用してください)

`users/{id}` 呼び出しで `1001 user does not exist` または “無効なアクセストークン” を取得すると、これは多くの場合理由です。

## ステップ3: スコープがエンドポイントにマッチすることを確認します

エラーがスコープを欠落させると、次のようになります。

1. アプリのマーケットプレイスでスコープを有効にします
2. **新規登録**トークンを取得する(トークンは、スコープを遡及的に取得しない)

## ステップ4:トークン有効期限とリフレッシュ

- S2S OAuthアクセストークンはすぐに期限が切れます。サーバーとキャッシュをバッファでリフレッシュします。
- ユーザー OAuth: トークンを更新し、再試行する `code=201` 「アクセストークンは期限切れです」

## ステップ5:トークンのアカウント/アプリを確認する

複数の環境( dev/stage/prod)やアカウントからトークンが作成されると、mixups が起こります。

問い合わせ:
- アプリの種類
- 口座ID(人手読み可)
- 呼ばれる正確なエンドポイント

---

<details>
<summary>原文を開く</summary>

````text
---
title: "Token + Scope Playbook (Invalid Access Token / Missing Scopes)"
---

# Token + Scope Playbook (Invalid Access Token / Missing Scopes)

This covers the most common REST API forum failures:

- `401` / `403`
- `"Invalid access token"`
- `"does not contain scopes"`
- `"Access token is expired"`

## Step 1: Identify the OAuth App Type

- **Server-to-Server OAuth**: backend automation, no user consent screen
- **User OAuth (authorization_code / PKCE)**: per-user actions, user consent

Wrong app type is the #1 cause of “token works for endpoint A but not endpoint B”.

## Step 2: Verify `me` Keyword Rules

- User OAuth: use `users/me/...`
- S2S OAuth: do **not** use `me` (use a real userId/email where required)

If they get `1001 user does not exist` or “invalid access token” on `users/{id}` calls, this is often the reason.

## Step 3: Confirm Scopes Match the Endpoint

If the error says missing scopes, you must:

1. enable the scopes in Marketplace for the app
2. obtain a **new** token (tokens won’t gain scopes retroactively)

## Step 4: Token Expiry and Refresh

- S2S OAuth access tokens expire quickly; refresh on the server and cache with a buffer.
- User OAuth: refresh tokens and retry on `code=201` “Access token is expired.”

## Step 5: Confirm the Token’s Account/App

If tokens are created from multiple environments (dev/stage/prod) or accounts, mixups happen.

Ask for:
- the app type
- the account id (human-readable)
- the exact endpoint being called

````

</details>
