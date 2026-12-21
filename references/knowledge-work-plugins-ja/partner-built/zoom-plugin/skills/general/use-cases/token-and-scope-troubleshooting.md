# トークンとスコープのトラブルシューティング(最も効率的なパターン)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/token-and-scope-troubleshooting.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/token-and-scope-troubleshooting.md`

# トークンとスコープのトラブルシューティング(最も効率的なパターン)

これは、Zoom REST API の統合と SDK バックエンド間で最も一般的な障害モードです。

- `Invalid access token`
- `Access token is expired`　（アクセストークンの有効期限が切れています）
- `does not contain scopes:[...]`
- 「他のユーザーやアカウントでではなく、私のための作品」

## 必要なスキル

| 注文注文 | スキル | 目的 |
|------:|------|---------|
| 1 | **zoom-oauth** | 使用する付与の種類と理由を把握 |
| 2 | **zoom-rest-api** | 必要なスコープとアプリタイプに失敗したエンドポイントを結びます |
| 3 | **zoom-webhooks** (オプション) | Webhook リクエストを正しく検証する |

## トライアージチェックリスト

### 1. 使用するトークンを特定する

問い合わせ:

- どのアプリタイプ: **サーバー・ツー・サーバー OAuth** , **一般アプリ(ユーザー OAuth)** , **チャットボット** , **会議SDK** , **映像SDK** ?
- どのトークン: ユーザー OAuth アクセストークン、S2S OAuth アクセストークン、ボットトークン、SDK JWT?

親指のルール:

- REST 呼び出しは、一般的に **OAuthアクセストークン** (エンドポイントに応じて S2S またはユーザーベース) が必要です。
- SDK の参加フローは、必要です **SDK JWT/署名** プラス製品固有のトークン(場合によっては)。

### 2. 正確なエンドポイントと操作を確認します

トークンスコープのエラーはエンドポイント固有のものです。キャプチャ:

- HTTP メソッド + パス (例: `GET /v2/users/me/token?type=zak` )
- Zoomからの完全なエラー応答ボディ
- トークンの`scope`文字列(トークン応答に存在する場合)

### 3. 地図エンドポイント → 必須スコープ

スコープは推測しません。

- エンドポイントの`zoom-rest-api`参照を使用します。
- 利用条件 `general/references/authorization-patterns.md` RBAC およびスコープ検証戦略

### 4. スコープ変更は再同意が必要です(ユーザー OAuth)

既にインストール/承認済み後にスコープを追加する場合:

- 既存のユーザーは新しいスコープが付与されるように再承認する必要がある

### 5. 「私のアカウントで働く」通常は、これらの1を意味します

- 異なるアカウントプラン/フィーチャが有効
- 管理者権限の欠落 / 特権
- endpoint は `:admin`スコープが必要ですが、トークンはユーザースコープのみです。
- 間違った使用して `me` アプリタイプのためのセマンティクス

## 一般的な修正パターン

- 行方不明のスコープを追加し、ユーザ(ユーザー OAuth)を再認証します。
- ユーザーの代理で行動する際のユーザ OAuth は、正しい付与(S2S がアカウント全体でバックエンドの自動化のために使用していることを確認してください。)を使用していることを確認してください。
- エンドポイントは実際にアプリタイプ(トークンの種類によっては、エンドポイントが使用できない)をサポートすることを検証します。

## リンク集

- `../references/authorization-patterns.md`
- `../../rest-api/troubleshooting/token-scope-playbook.md`
- `../../oauth/SKILL.md`

---

<details>
<summary>原文を開く</summary>

````text
# Token and Scope Troubleshooting (Highest-Frequency Pattern)

This is the most common failure mode across Zoom REST API integrations and SDK backends:

- `Invalid access token`
- `Access token is expired`
- `does not contain scopes:[...]`
- "works for me but not for other users/accounts"

## Skills Needed

| Order | Skill | Purpose |
|------:|------|---------|
| 1 | **zoom-oauth** | Understand which grant type you are using and why |
| 2 | **zoom-rest-api** | Tie the failing endpoint to required scopes and app type |
| 3 | **zoom-webhooks** (optional) | Verify you are validating webhook requests correctly |

## Triage Checklist

### 1. Identify Which Token You Are Using

Ask:

- Which app type: **Server-to-Server OAuth**, **General App (User OAuth)**, **Chatbot**, **Meeting SDK**, **Video SDK**?
- Which token: user OAuth access token, S2S OAuth access token, bot token, SDK JWT?

Rule of thumb:

- REST calls generally require **OAuth access tokens** (S2S or user-based depending on endpoint).
- SDK join flows require **SDK JWT/signature** plus product-specific tokens (for some cases).

### 2. Confirm the Exact Endpoint and Operation

Token scope errors are endpoint-specific. Capture:

- HTTP method + path (example: `GET /v2/users/me/token?type=zak`)
- full error response body from Zoom
- the token’s `scope` string (if present in token response)

### 3. Map Endpoint -> Required Scopes

Do not guess scopes.

- Use `zoom-rest-api` references for the endpoint.
- Use `general/references/authorization-patterns.md` for RBAC and scope validation strategies.

### 4. Scope Changes Require Re-Consent (User OAuth)

If you add scopes after users already installed/authorized:

- existing users may need to reauthorize so the new scopes are granted

### 5. “Works on My Account” Usually Means One of These

- different account plan/features enabled
- missing admin role / privilege
- endpoint requires `:admin` scope but token only has user scope
- using the wrong `me` semantics for the app type

## Common Fix Patterns

- Add missing scopes, then reauthorize users (User OAuth).
- Ensure you are using the correct grant (S2S for backend automation across an account; User OAuth when acting on behalf of users).
- Validate that the endpoint actually supports your app type (some endpoints are not usable with some token types).

## Links

- `../references/authorization-patterns.md`
- `../../rest-api/troubleshooting/token-scope-playbook.md`
- `../../oauth/SKILL.md`

````

</details>
