# OAuth 5 分プレライト ブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/oauth/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/oauth/RUNBOOK.md`

# OAuth 5 分プレライト ブック

ディープデバッグの前にこれを使用してください。一般的なOAuthの失敗を高速にキャッチします。

## スキル Doc 標準ノート

- エージェントスキル標準のエントリーポイントは`SKILL.md`です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- `SKILL.md` より大きなスキルのドキュメントのナビゲーション・コンベンションです。

## 1) 正しい流れを選ぶか確認して下さい

- S2S( `account_credentials`) は、自分のアカウントでバックエンドの自動化のために使用します。
- ユーザの OAuth ( `authorization_code` ) は、ユーザを代わって行動する。
- ブラウザレス機器のデバイスフロー
- チャットボットのみのシナリオのクライアント資格情報。

間違ったフロー選択は、スコープとトークンエラーを後で発生させます。

## 2)エンドポイントの分割を確認

- URL の承認: `https://zoom.us/oauth/authorize`
- トークン URL: `https://zoom.us/oauth/token`

トークンリクエストが404/HTMLを返す場合、呼び出していないことを確認してください`/oauth/token`。

## 3) 確認して下さい再指示のURIの実効的なマッチを

- `redirect_uri` トークン交換では、マーケットプレースの設定に正確にマッチする必要があります。
- マッチスキーム、ホスト、パス、スラッシュの追跡。

### 状態変数ガードレール

- ユーザ OAuth フローの生成と検証は、常に `state` を生成し、認証します。
- 状態を早く満たし、一度消費して下さい。
- コールバックが `code` の場合、状態が欠落/無効な場合、auth を reject および restart します。

## 4) スコープとアプリの種類を識別する

- 必要なスコープをアプリに追加することを確認します。
- スコープ変更後の再承認
- アプリタイプが要求された動作をサポートしていることを確認してください。

## 5) トークンのライフサイクルの処理を確認します

- アクセストークンは1時間〜1時間有効です。
- 更新後に最新のリフレッシュトークンを保存します。
- 再ユースフォールバックでリフレッシュ障害を処理します。

### 回転リマインダーを新たに更新

- トークンを回転資格情報として扱う。
- リフレッシュ応答で返された新しいリフレッシュトークンを持続させます。
- ストールリフレッシュトークンを使用して、断続的なauthの失敗を後で引き起こします。

## 6) 速い調査

- トークンエンドポイントは、JSON を `access_token` で返します。
- API 呼び出し `/v2/users/me` ベアトークンで成功。
- コールバックをリダイレクトする `code` と `state` が有効になります。

### コピー/ペースト検証コマンド

これらを使用して、OAuth を 1 分未満で配管確認します。

``````text
# 1) S2Sトークンリクエスト
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic $(printf '%s:%s' "$ZOOM_CLIENT_ID" "$ZOOM_CLIENT_SECRET" | base64)" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=account_credentials&account_id=$ZOOM_ACCOUNT_ID"

# 2) ユーザ認証コード交換
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic $(printf '%s:%s' "$ZOOM_CLIENT_ID" "$ZOOM_CLIENT_SECRET" | base64)" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=authorization_code&code=$ZOOM_AUTH_CODE&redirect_uri=$ZOOM_REDIRECT_URI"

# 3) トークン健康チェック
curl -X GET "https://api.zoom.us/v2/users/me" \
  -H "Authorization: Bearer $ZOOM_ACCESS_TOKEN"
``````

## 7) 速い決定の木

- **4709 ミスマッチをリダイレクト** -> 正確なリダイレクトURIを修正します。
- **4702/4704 無効なクライアント** -> 間違ったクライアントの資格情報またはアプリ。
- **4733/4734 コードエラー** -> auth コードの有効期限切れ/無効化、同意フローを再起動します。
- **スコープが欠落** -> スコープ + 再承認を追加します。

## 8) 流れに-適用タイプガードレール

- ご利用の場合 `account_credentials` , アプリはS2Sフローをサポートする必要があります.
- ご利用の場合 `authorization_code` 、アプリとリダイレクト設定は、ユーザー同意をサポートする必要があります。
- authが有効であるが、APIが失敗した場合は、アプリの種類、スコープレベル、およびアカウントの所有権の仮定を確認します。

---

<details>
<summary>原文を開く</summary>

````text
# OAuth 5-Minute Preflight Runbook

Use this before deep debugging. It catches common OAuth failures fast.

## Skill Doc Standard Note

- Agent-skill standard entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- `SKILL.md` is also a navigation convention for larger skill docs.

## 1) Confirm You Chose the Right Flow

- S2S (`account_credentials`) for backend automation on your own account.
- User OAuth (`authorization_code`) for acting on behalf of users.
- Device flow for browserless devices.
- Client credentials for chatbot-only scenarios.

Wrong flow choice causes scope and token errors later.

## 2) Confirm Endpoint Split

- Authorize URL: `https://zoom.us/oauth/authorize`
- Token URL: `https://zoom.us/oauth/token`

If token requests return 404/HTML, verify you are not calling `/oauth/token`.

## 3) Confirm Redirect URI Exact Match

- `redirect_uri` in token exchange must exactly match Marketplace config.
- Match scheme, host, path, and trailing slash.

### State Parameter Guardrail

- Always generate and verify `state` for user OAuth flows.
- Expire state quickly and consume once.
- If callback has `code` but state is missing/invalid, reject and restart auth.

## 4) Confirm Scope and App Type Alignment

- Verify required scopes are added to app.
- Re-authorize after scope changes.
- Ensure app type supports requested behavior.

## 5) Confirm Token Lifecycle Handling

- Access token expires ~1 hour.
- Store latest refresh token after each refresh.
- Handle refresh failure with re-auth fallback.

### Refresh Rotation Reminder

- Treat refresh tokens as rotating credentials.
- Persist new refresh token returned by refresh response.
- Using stale refresh tokens causes intermittent auth failures later.

## 6) Quick Probes

- Token endpoint returns JSON with `access_token`.
- API call to `/v2/users/me` succeeds with bearer token.
- Redirect callback receives `code` and valid `state`.

### Copy/Paste Validation Commands

Use these to verify OAuth plumbing in under a minute.

```bash
# 1) S2S token request
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic $(printf '%s:%s' "$ZOOM_CLIENT_ID" "$ZOOM_CLIENT_SECRET" | base64)" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=account_credentials&account_id=$ZOOM_ACCOUNT_ID"

# 2) User auth-code exchange
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic $(printf '%s:%s' "$ZOOM_CLIENT_ID" "$ZOOM_CLIENT_SECRET" | base64)" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=authorization_code&code=$ZOOM_AUTH_CODE&redirect_uri=$ZOOM_REDIRECT_URI"

# 3) Token health check
curl -X GET "https://api.zoom.us/v2/users/me" \
  -H "Authorization: Bearer $ZOOM_ACCESS_TOKEN"
```

## 7) Fast Decision Tree

- **4709 redirect mismatch** -> fix exact redirect URI.
- **4702/4704 invalid client** -> wrong client credentials or app.
- **4733/4734 code errors** -> auth code expired/invalid, restart consent flow.
- **Scopes missing** -> add scopes + re-authorize.

## 8) Flow-to-App-Type Guardrail

- If using `account_credentials`, app must support S2S flow.
- If using `authorization_code`, app and redirect configuration must support user consent.
- If auth appears valid but API fails, verify app type, scope level, and account ownership assumptions.
````

</details>
