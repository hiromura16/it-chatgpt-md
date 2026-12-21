# 認証

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/references/authentication.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/references/authentication.md`

# 認証

ZoomAPIやSDKの認証方法

## 概要

Zoomは、使用例に応じて複数の認証方法をサポートしています。

| メソッド | ユースケース |
|--------|----------|
| **OAuth 2.0 の特長** | ユーザ権限取得(ユーザーを代用) |
| **サーバー・ツー・サーバー OAuth** | サーバ側自動化(ユーザインタラクションなし) |
| **SDK JWT(SDK)の特長** | SDKとビデオSDK認証のミーティング |

## OAuth 2.0 の特長

ユーザーの代わりに行動するアプリ

### フローリング

``````text
1. ユーザーが「Zoomで接続」をクリック
2. Zoom認証URLへのリダイレクト
3. 利用者は、許可を付与します
4. Zoomは、authコードで戻ってリダイレクトします
5. アクセストークンの交換コード
6. トークンを使用してAPIを呼び出す
``````

### 認証URL

``````text
https://zoom.us/oauth/authorize?response_type=code&client_id={clientId}&redirect_uri={redirectUri}
``````

### トークン交換

``````text
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic {base64(clientId:clientSecret)}" \
  -d "grant_type=authorization_code&code={authCode}&redirect_uri={redirectUri}"
``````

## サーバー・ツー・サーバー OAuth

ユーザのやり取りなしでサーバー側のオートメーションのため。

### アクセストークンの取得

``````text
curl -X POST "https://zoom.us/oauth/token?grant_type=account_credentials&account_id={accountId}" \
  -H "Authorization: Basic {base64(clientId:clientSecret)}"
``````

### 応答

``````text
{
  "access_token": "eyJ...",
  "token_type": "bearer",
  "expires_in": 3600
}
``````

## SDK JWT 署名

SDK とビデオ SDK の認証をミーティングするには、以下を参照してください。
- [会議SDKの承認](../../meeting-sdk/references/authorization.md)
- [ビデオSDKの承認](../../video-sdk/references/authorization.md)

### 推奨事項

| トレーニング | おすすめ商品 |
|----------|----------------|
| **有効期限 (`exp`)** | 生成後10秒〜10秒 |
| **で発行 (`iat`)** | 過去に2時間セット(もしあれば) `exp - iat >= 2 hours` 必須) |
| **サーバ側を生成** | クライアントコードで秘密を露出しない |

## 参考資料

- **OAuth ドキュメント**: https://developers.zoom.us/docs/integrations/oauth/
- **S2S OAuth ドキュメント**: https://developers.zoom.us/docs/internal-apps/s2s-oauth/

---

<details>
<summary>原文を開く</summary>

````text
# Authentication

Authentication methods for Zoom APIs and SDKs.

## Overview

Zoom supports multiple authentication methods depending on your use case:

| Method | Use Case |
|--------|----------|
| **OAuth 2.0** | User-authorized access (on behalf of user) |
| **Server-to-Server OAuth** | Server-side automation (no user interaction) |
| **SDK JWT** | Meeting SDK and Video SDK authentication |

## OAuth 2.0

For apps that act on behalf of users.

### Flow

```
1. User clicks "Connect with Zoom"
2. Redirect to Zoom authorization URL
3. User grants permission
4. Zoom redirects back with auth code
5. Exchange code for access token
6. Use token to call APIs
```

### Authorization URL

```
https://zoom.us/oauth/authorize?response_type=code&client_id={clientId}&redirect_uri={redirectUri}
```

### Token Exchange

```bash
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic {base64(clientId:clientSecret)}" \
  -d "grant_type=authorization_code&code={authCode}&redirect_uri={redirectUri}"
```

## Server-to-Server OAuth

For server-side automation without user interaction.

### Get Access Token

```bash
curl -X POST "https://zoom.us/oauth/token?grant_type=account_credentials&account_id={accountId}" \
  -H "Authorization: Basic {base64(clientId:clientSecret)}"
```

### Response

```json
{
  "access_token": "eyJ...",
  "token_type": "bearer",
  "expires_in": 3600
}
```

## SDK JWT Signatures

For Meeting SDK and Video SDK authentication. See:
- [Meeting SDK Authorization](../../meeting-sdk/references/authorization.md)
- [Video SDK Authorization](../../video-sdk/references/authorization.md)

### Best Practices

| Practice | Recommendation |
|----------|----------------|
| **Expiry (`exp`)** | Set ~10 seconds after generation |
| **Issued At (`iat`)** | Set 2 hours in the past (if `exp - iat >= 2 hours` required) |
| **Generate server-side** | Never expose secrets in client code |

## Resources

- **OAuth docs**: https://developers.zoom.us/docs/integrations/oauth/
- **S2S OAuth docs**: https://developers.zoom.us/docs/internal-apps/s2s-oauth/
````

</details>
