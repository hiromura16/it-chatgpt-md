# OAuth の問題(チームチャット API)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/troubleshooting/oauth-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/troubleshooting/oauth-issues.md`

# OAuth の問題(チームチャット API)

## 「無効リダイレクト」/ミスマッチをリダイレクト

- トークン交換のリダイレクトURLは、マーケットプレイスで設定されているものと正確に一致しなければなりません。
- エンドポイントの分割を正しく保って下さい:
  - 作者: `https://zoom.us/oauth/authorize`
  - トークン交換: `https://zoom.us/oauth/token`

## 「アクセストークンが無効な状態で、スコープは含まません」

- マーケットプレイスのスコープを追加します。
- スコープ変更後にユーザを再承認することを確認します。
- チームチャット API 呼び出しのユーザートークンを使用することを確認してください。

## トークン有効期限

- リフレッシュトークンを使用してアクセストークンをリフレッシュします。
- リフレッシュが失敗した場合は、ユーザは再承認する必要があります。

## コールバックは成功していますが、アプリはまだトークンがない

- コールバックのルートを実際に交換する`code`サーバー側で確認します。
- Verify `state` は検証済みで、期限が切れません。
- トークンを検証すると、UIが期待する場所(session/database/localのストレージをデモ用に)永続化されます。

---

<details>
<summary>原文を開く</summary>

````text
# OAuth Issues (Team Chat API)

## "Invalid redirect" / redirect mismatch

- The redirect URL in the token exchange must exactly match what's configured in Marketplace.
- Keep endpoint split correct:
  - authorize: `https://zoom.us/oauth/authorize`
  - token exchange: `https://zoom.us/oauth/token`

## "Invalid access token, does not contain scopes"

- Add the scope in Marketplace.
- Ensure the user re-authorizes after scope changes.
- Confirm you're using the user token for Team Chat API calls.

## Token Expired

- Refresh access tokens using the refresh token.
- If refresh fails, the user likely needs to reauthorize.

## Callback succeeds but app still has no token

- Verify callback route actually exchanges `code` server-side.
- Verify `state` is validated and not expired.
- Verify token is persisted where your UI expects it (session/database/local storage for demo).
````

</details>
