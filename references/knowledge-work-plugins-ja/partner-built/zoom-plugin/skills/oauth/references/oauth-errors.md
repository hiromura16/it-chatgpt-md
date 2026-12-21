# OAuth エラーメッセージ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/oauth/references/oauth-errors.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/oauth/references/oauth-errors.md`

# OAuth エラーメッセージ

> 出典 https://developers.zoom.us/docs/integrations/oauth/

この表は、OAuth エラーメッセージ、原因、および推奨マイテーションをリストします。

| エラーコード | エラーメッセージ | 説明 | ガイド |
|------------|---------------|-------------|----------|
| 4700 | *(空)* | API により、原因が異なります。 | 追跡IDを使用して、ログの追加情報を検索し、Zoom機能に問い合わせて、さらなるサポートを行います。 |
| 4700 | トークンは空にすることはできません。 | トークンが不足しています。 | トークンがヘッダに存在し、その値が正しいか確認します。 |
| 4700 | 例外メッセージ | 予期しないエラーを全てキャッチします。 | エラーコードをZoomに報告して、さらなるサポートをします。 |
| 4702, 4704 | 無効なクライアント。/無効なクライアントの秘密。 | クライアント ID は認証されたクライアントと一致しません。クライアント ID またはクライアントシークレットが正しく入力されていない、または関連するアプリが存在しません。 | クライアント ID とクライアントシークレットがヘッダーに正しく入力されていることを確認します。 正しい場合は、Zoom に連絡してさらなるサポートをします。 |
| 4705 | トークンエンドポイントから付与されたタイプはサポートされません。 | トークンエンドポイントでは、付与タイプはサポートされていません。 | 有効な付与タイプを`https://zoom.us/oauth/token`(例 `authorization_code`、 `refresh_token`、 `account_credentials`、 `client_credentials`、 `urn:ietf:params:oauth:grant-type:device_code`)に使用します。 |
| 4706 | クライアントIDまたはクライアントシークレットが欠落しています。 | クライアント ID とクライアントシークレットは、ヘッダまたはリクエストパラメーターで欠落しています。 | クライアント ID とクライアントシークレットがヘッダーまたはリクエストパラメーターに正しく入力されていることを確認します。 |
| 4706 | 助成金の種類を欠損する。 | OAuth は付与タイプを要求し、ヘッダに欠落しています。 | ヘッダーに付与タイプが入力されていることを確認します。 |
| 4709 | URIの不一致をリダイレクトします。 | redirect_uri が欠落しているか、値が null であるか、誤りがある。 | redirect_uri が正しく入力されていることを確認します。 |
| 4711 | トークンを無効化します。 | トークンスコープはクライアントスコープと一致しません。 | トークンのスコープとクライアントのスコープの間に不一致がないことを確認。 |
| 4717 | アプリが無効になっています | アプリが無効になっています。 | アプリを有効にするためにZoomサポートにお問い合わせください。 |
| 4724 | 例外エラーメッセージ。 | ヘッダーに無効なJWTトークンが渡されます。 | JWTトークンが正しく署名され、ヘッダに渡されたトークンが有効であることを確認します。 |
| 4732 | 認証コードエラーを作成します。 | バックアップサービスがダウンする場合があります。ELKログは通常`/lookup/v1/indexes ポスト 5005`内部サーバーエラーをスローします。 | DNS の検索サービスプロバイダに連絡して、サーバーの状態を確認したり、Zoom に問い合わせてサポートをします。 |
| 4733 | コードが期限切れになります | 認証コードは5分経過時間です。 | 認証コードを再生します。 |
| 4734 | 無効な認可コード。 | 認証コードが無効です。 | 認証コードを再生します。 |
| 4735 | トークンの所有者は存在しません。 | トークンのユーザ ID は存在しません。これは、アカウントから削除されたユーザーに対してリフレッシュトークンが発行された場合に発生することがあります。ユーザー ID はトークンの`uid`フィールドに保存されます。 | トークンの`uid`を有効化し、正しく入力します。 |
| 4737 | アクセストークンの認証は見つかりません。 | DynamoDB のテーブルにリフレッシュトークンが見つかりません。 | Zoom機能に触れ、アプリを再承認するリクエスト |
| 4738 | トークンは管理者によって無効になっています。 | 管理者は、アカウントの下のユーザーのための関連アプリの事前承認をオフにしました。 | Zoom機能でサポートをお待ちしています。 |
| 4740 | トークンIDはトークン許容範囲から出ています。 | 更新トークンが使用できるようにする回数は上限です。バージョン7トークンで許容誤差が発生します。バージョン8以降は許容メカニズムを使用しません。 | 許容範囲を再構成するのを助けるためのZoomレンズに連絡して下さい。 |
| 4741 | トークンは再発されました。 | 複数の承認を行なうと、これは起こります。複数の認可で発行された最後のトークンは有効であり、以前のものが無効です。 | 最新かつ有効な認証トークンを使用することを確認してください。 |

## 共通課題クイックリファレンス

| シンプトム | チェック |
|---------|-------|
| 空のエラー (4700) | ログに追跡IDをチェックする |
| 無効なクライアント (4702/4704) | クライアント ID とクライアントシークレットの検証 |
| 助成対象型エラー (4705) | 用途: `refresh_token` , `authorization_code` , `device_auth` , `account_credentials` |
| 資格情報不足 (4706) | ヘッダーまたはパラムでクライアント ID/Secret を認証 |
| 再方向の不一致 (4709) | Verify redirect_uri はアプリの設定にマッチします |
| トークンスコープの不一致 (4711) | トークンスコープとクライアントスコープを比較する |
| コードが期限切れ (4733) | 認証コードが5分に期限切れ |
| 無効なコード (4734) | 認証コードの再生 |
| トークン回収 (4741) | 最新の認証から最新のトークンを使用する |

---

<details>
<summary>原文を開く</summary>

````text
# OAuth Error Messages

> Source: https://developers.zoom.us/docs/integrations/oauth/

This table lists OAuth error messages, possible causes, and recommended mitigations.

| Error Code | Error Message | Description | Guidance |
|------------|---------------|-------------|----------|
| 4700 | *(empty)* | The cause can vary depending on the API. | Use the tracking ID to find additional information in the logs and contact Zoom for further assistance. |
| 4700 | Token cannot be empty. | The token is missing. | Verify that the token is present in the header and that its value is correct. |
| 4700 | Exception message | This is a catch all for unexpected errors. | Report the error code to Zoom for further assistance. |
| 4702, 4704 | Invalid client. / Invalid client secret. | Client ID does not match authenticated client. The client ID or client secret isn't entered correctly, or the related app doesn't exist. | Verify that the client ID and client secret are entered in the header correctly. If they are correct then contact Zoom for further assistance. |
| 4705 | Grant type is not supported from token endpoint. | The grant type is not supported by the token endpoint. | Use a valid grant type against `https://zoom.us/oauth/token` (for example `authorization_code`, `refresh_token`, `account_credentials`, `client_credentials`, `urn:ietf:params:oauth:grant-type:device_code`). |
| 4706 | Client ID or client secret is missing. | The client ID and client secret are missing either in the header or in the request parameter. | Verify that the client ID and client secret are entered correctly in the header or request parameter. |
| 4706 | Missing grant type. | OAuth requires the grant type, and it is missing in the header. | Verify that the grant type is entered in the header. |
| 4709 | Redirect URI mismatch. | The redirect_uri is missing or the value is null or is incorrect. | Verify that the redirect_uri is entered correctly. |
| 4711 | Refresh token invalid. | The token scopes do not match with the client scopes. | Verify that there isn't a mismatch between the token's scopes and the client's scopes. |
| 4717 | The app has been disabled | The app has been disabled. | Contact Zoom support to enable the app. |
| 4724 | Exception error message. | An invalid JWT token is passed in the header. | Verify that the JWT token is correctly signed and that the token passed in the header is valid. |
| 4732 | Creating authorization code error. | The lookup service may be down. ELK logs usually throw a `/lookup/v1/indexes POST 5005` Internal Server error. | Contact your DNS lookup service provider to verify the server status, or contact Zoom for further support. |
| 4733 | Code is expired | Authorization codes have an expiration time of 5 minutes. | Regenerate the authorization code. |
| 4734 | Invalid authorization code. | The authorization code is invalid. | Regenerate the authorization code. |
| 4735 | The owner of the token does not exist. | The user ID of the token doesn't exist. This might happen if the refresh token was issued for a user who has since been removed from an account. The user ID is stored in the `uid` field of a token. | Verify the `uid` for the token is valid and entered correctly. |
| 4737 | Can not find the authentication for the access token. | The refresh token isn't found in the DynamoDB table. | Contact Zoom and request to reauthorize the app. |
| 4738 | The token is disabled by admin. | An admin turned off pre-approval for the related app for users under an account. | Contact Zoom for further support. |
| 4740 | The token ID is out of the token tolerance range. | The maximum number of times a refresh token is allowed to be used has been surpassed. Tolerance errors happen with version 7 tokens. Version 8 and later tokens do not use the tolerance mechanism. | Contact Zoom for assistance with reconfiguring the tolerance range. |
| 4741 | The token has been revoked. | This happens when you perform multiple authorizations. With multiple authorizations, the last token issued is considered valid, and the previous ones are invalidated. | Make sure you are using the latest and valid authorization token. |

## Common Issues Quick Reference

| Symptom | Check |
|---------|-------|
| Empty error (4700) | Check tracking ID in logs |
| Invalid client (4702/4704) | Verify Client ID and Client Secret |
| Grant type error (4705) | Use: `refresh_token`, `authorization_code`, `device_auth`, `account_credentials` |
| Missing credentials (4706) | Ensure Client ID/Secret in header or request params |
| Redirect mismatch (4709) | Verify redirect_uri matches app configuration |
| Token scope mismatch (4711) | Compare token scopes vs client scopes |
| Code expired (4733) | Authorization codes expire in 5 minutes |
| Invalid code (4734) | Regenerate authorization code |
| Token revoked (4741) | Use the most recent token from latest authorization |
````

</details>
