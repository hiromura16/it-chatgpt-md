# Zoom会議SDK Web - エラーコード

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/web/troubleshooting/error-codes.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/web/troubleshooting/error-codes.md`

# Zoom会議SDK Web - エラーコード

Zoom会議SDKがWeb用に返したすべてのエラーコードの包括的な参照。

## クイックルックアップ

| コード レンジ | 分類 |
|------------|----------|
| 0-2 | General/Success |
| 3000-3999 | 会議の検証 |
| 4000-4999 | 接続状況 |
| 6000+ | System/Service |
| 10000+ | SDKバージョン |
| 13000+ | シンマルティブ |

## 一般的なエラー (0-2)

| コード | 名称 | 説明 | 解決方法 |
|------|------|-------------|----------|
| `0` | SUCCESS | 機能 首尾よく呼び出される | N/A |
| `1` | FAIL | 一般的な機能エラー | パラメータとSDKの状態をチェック |
| `2` | MEETING_NOT_INIT | 初期化されていない会議 | コール `init()` 前へ `join()` |

## 会議検証エラー(3000-3999)

### 認証エラー

| コード | 名称 | 説明 | 解決方法 |
|------|------|-------------|----------|
| `3704` | API_KEY_INVALID | SDK キー/クライアント ID が無効です | MarketplaceでSDK認証情報を確認する |
| `3705` | SIGNATURE_EXPIRED | JWT 署名が期限切れになりました | 有効な新しい署名を生成します `exp` |
| `3708` | ROLE_ERROR | 署名の誤った役割 | 役割 0 (参加者) または 1 (ホスト) を使う |
| `3710` | API_KEY_DISABLED | SDKキーが非アクティブ化 | マーケットプレイスで再有効化したり、新しいアプリを作成したりできます。 |
| `3712` | SIGNATURE_INVALID | 署名検証が失敗しました | SDK の秘密をチェックし、署名生成を検証 |
| `3265` | TOKEN_ERROR | トークン検証が失敗しました | ZAK/OBFトークンフォーマットと有効期限をチェック |
| `3623` | TOKEN_ERROR_ALT | トークンエラー(代替) | 3265と同じ |
| `3713` | NO_PERMISSION | 不十分な権限 | 口座の許可とスコープを検証する |

### 会議エラー

| コード | 名称 | 説明 | 解決方法 |
|------|------|-------------|----------|
| `3001` | ERROR_NOT_EXIST | 会議は存在しない | 会議番号の確認 |
| `3003` | ERROR_NOT_HOST | ホストがミーティングしていない | ホストのZAKトークンを使用して開始します |
| `3004` | WRONG_MEETING_PASSWORD | パスワードが間違っている | Verify `passWord`(クライアントビュー)または`password`(コンポーネントビュー) |
| `3005` | ANOTHER_MEETING_RUNNING | 別の会議ですでに | ミーティングを第一に残します |
| `3008` | MEETING_NOT_START | 会議が始まりません | ホストの待ち合わせや「ホストの前に」をご使用ください。 |
| `3009` | BE_REMOVED | ミーティングから削除されたユーザー | 再結合できません。ホストに連絡 |
| `3610` | MEETING_NOT_EXIST_ALT | 会議は存在しません(alt) | 3001 と同じ |

### 会員登録・ログイン

| コード | 名称 | 説明 | 解決方法 |
|------|------|-------------|----------|
| `3000` | EMAIL_REQUIRED | ウェビナーに必要なメール | 参加するパラムで `userEmail` を提供 |
| `3099` | REGISTRATION_REQUIRED | 会議は、登録が必要です | おすすめ `tk` 会員登録APIからトークンを発行 |
| `3100` | LOGIN_REQUIRED | Zoomログインが必要です | 認証された参加のためのZAKトークンを提供 |
| `3624` | HOST_EMAIL_REQUIRED | ウェビナーに必要なホスト/アルトホスト | ホスト認証を使用して開始 |

### ホストエラー

| コード | 名称 | 説明 | 解決方法 |
|------|------|-------------|----------|
| `3625` | HOST_INACTIVE | ミーティングホストは非アクティブです | ホストに連絡してアカウントをアクティブに |
| `3702` | HOST_NOT_FOUND | ホストが存在しません | ホストアカウントの確認 |
| `3709` | HOST_NOT_FOUND | ホストが見つかりません(alt) | 同じとして 3702 |
| `3711` | CANT_HOST_CONCURRENT | 複数のミーティングをホストできません | 他社会議を初めて終了 |

### プラットフォームの制限

| コード | 名称 | 説明 | 解決方法 |
|------|------|-------------|----------|
| `3603` | NOT_SUPPORT_WEBCLIENT | Web 参加不可 | 管理者は、Webクライアントを有効にする必要があります |
| `3608` | TSP_NOT_SUPPORT | ウェブではサポートされていないTSPオーディオ | コンピュータの音声か電話を使用して下さい |
| `3611` | USE_DESKTOP_OR_MOBILE | ブラウザの参加は無効になっています | Zoomデスクトップ/モバイルアプリを使用する |
| `3620` | EMAIL_BLOCKED | 管理者がブロックするメール | 管理者に連絡する |
| `3621` | NO_RESPONSE_FROM_WEB | サーバータイムアウト | 再試行リクエスト |

## 接続エラー(4000-4999)

| コード | 名称 | 説明 | 解決方法 |
|------|------|-------------|----------|
| `4000` | RE_CONNECTING | 会議への再接続 | 再接続を待ちます |
| `4001` | DISCONNECT | 会議から切断 | ネットワークをチェックし、再結合を試みて下さい |
| `4003` | INVALID_PARAMETER | Invalid 参加パラメータ | 必要なフィールドをすべてチェック |
| `4004` | MEETING_ENDED | 会議終了 | ミーティングに参加できません |
| `4005` | MEETING_CAPACITY_REACHED | 会議は満員 | ホストは容量を増やす必要があります |
| `4006` | MEETING_LOCKED | 会議はロックされます | ホストは参加を許可するためにアンロックを解除する必要があります |
| `4007` | REJECT_BARRIERS | 情報障壁の拒絶 | 政策に関する管理者に連絡する |
| `4008` | PARTICIPANT_EXIST | 参加者を既に準備する | 会議や出発のすでに |
| `4009` | SERVER_ERROR | 内部サーバのエラー | 再試行リクエスト |
| `4011` | NOT_ALLOW_CROSS_JOIN | クロスアカウント ブロックされた参加 | マーケットプレースでアプリを公開する(6.1 ToS参照) |

## OBF/匿名のエラーを結合 ( 3月 2026+)

> **IMPORTANT** : 開始 **2026年3月2日** 外部会議への匿名参加がブロックされます。有効なOBFまたはZAKトークンを提示する必要があります。

| コード | 名称 | 説明 | 解決方法 |
|------|------|-------------|----------|
| `4012` | NOT_ALLOW_ANONYMOUS_JOIN | 匿名参加は許可されていません | 有効なOBFかZAKトークンを提供して下さい |
| `4013` | USER_LEVEL_TOKEN_NOT_HAVE_HOST_ZAK_OBF | OBF/ZAKトークン無効または欠落 | トークンが期限切れまたはマーカ対象外であることを確認 |

### 4012 エラー応答

``````text
{
  "meetingStatus": 3,
  "errorCode": 4012,
  "errorMessage": "Anonymous joins are not allowed for this SDK app. Authenticate the Zoom user and provide a ZAK or OBF token."
}
``````

**4012 のための解決:**
1. ZoomAPIでOBFトークンを生成
2. または、ユーザの ZAK トークンを経由して取得する `/users/me/zak`
3. `obfToken` または `zak` 参加パラメータでトークンを渡す

### 4013 エラー応答

``````text
{
  "meetingStatus": 3,
  "errorCode": 4013,
  "errorMessage": "The OBF or ZAK token is not provided or invalid. Make sure it's not expired or malformed."
}
``````

**4013 のソリューション:**
1. トークンの有効期限(OBFトークンが期限切れ)をチェック
2. トークンの形式を正しく確認する
3. 有効期限が切れた場合トークンを再生する

## システムエラー(6000以上)

| コード | 名称 | 説明 | 解決方法 |
|------|------|-------------|----------|
| `6603` | BLOCKED_BY_HOST_ADMIN | ホストの管理者によってブロックされるSDKのキー | ホストの管理者に連絡してホワイトリストに問い合わせる |

## SDK バージョンエラー(10000以上)

| コード | 名称 | 説明 | 解決方法 |
|------|------|-------------|----------|
| `10000` | SDK_VERSION_UNSUPPORTED | SDKバージョンがサポートされていない | 最新バージョンのSDKバージョンアップ |

## 同時誤差(13000+)

| コード | 名称 | 説明 | 解決方法 |
|------|------|-------------|----------|
| `13208` | UNABLE_JOIN_ENDED_SIMULIVE | シムリブウェビナー終了 | 参加できません。 |

## エラー処理パターン

### クライアントビュー

``````text
ZoomMtg.join({
  // ...オプション
  success: (res) => {
    console.log('Joined successfully');
  },
  error: (err) => {
    console.error('Join failed:', err);
    
    switch (err.errorCode) {
      case 3004:
        alert('Incorrect meeting password');
        break;
      case 3712:
        console.error('Signature invalid - check SDK secret');
        break;
      case 4012:
        console.error('OBF token required for external meetings');
        break;
      default:
        console.error(`Error ${err.errorCode}: ${err.errorMessage}`);
    }
  }
});
``````

### コンポーネントビュー

``````text
try {
  await client.join({
    // ...オプション
  });
} catch (error) {
  console.error('Join failed:', error);
  
  // error.reason はエラーコードを含んだ
  // error.message には、説明が含まれています
  
  if (error.reason === 'WRONG_MEETING_PASSWORD') {
    alert('Incorrect password');
  }
}
``````

### 接続変更を聴く

``````text
// クライアントビュー
ZoomMtg.inMeetingServiceListener('onMeetingStatus', (data) => {
  // 状態: 1=接続、2=接続、3=切断、4 =再接続
  if (data.status === 3) {
    console.error('Disconnected:', data.errorCode);
  }
});

// コンポーネントビュー
client.on('connection-change', (payload) => {
  if (payload.state === 'Closed') {
    console.error('Connection closed:', payload.reason);
  }
});
``````

## 一般的なエラーシナリオ

### 「記号は無効」 (3712)

**原因:**
1. SDKシークレットはSDKキーと一致しません
2. 間違ったアルゴリズムで生成されたシグネチャ(HS256 の場合)
3. サーバーとZoomの時計は、
4. ミスや誤り `appKey` 署名のフィールド

**デバッグステップ:**
1. マーケットプレイスでSDKキーとシークレットを検証
2. 署名生成コードをチェック
3. サーバの時刻が正確であることを確認してください(NTP sync)
4. 公式テスト [auth-endpoint-sample](https://github.com/zoom/meetingsdk-auth-endpoint-sample)

### 「商談は存在しない」 (3001/3610)

**原因:**
1. 会議番号のタイポ
2. 会議が削除されました
3. 会議IDと会議番号の混乱

**注意:** 会議ID(API)とミーティング番号(クライアントで表示)は同じです。

### 「匿名参加不可」 (4012)

**原因:**
1. 許可なく、アカウント外でのミーティングに参加
2. OBFやZAKトークンが提供されていません

**ソリューション:**
1. ボットの場合: App Privilege Token (OBF) を使用してください。
2. ユーザ: ZAKトークンを取得する
3. 同じアカウントミーティングの場合:トークンは必要ありません

### 「クロスアカウント参加ブロック」(4011)

**原因:** マーケットプレイスでアプリが公開されていないため、アカウントの外部にミーティングに参加しようとしています。

**ソリューション:**
1. Zoomマーケットプレースでアプリを公開
2. または、アカウント内でミーティングに参加する
3. または認証のためにOBFトークンを使用する

## OBFトークンタイムライン

| 日 時 | 人材雇用 |
|------|-------------|
| **2026年2月7日** | OBFが提供した場合は、有効(期限切れ/期限切れ) |
| **2026年3月2日** | 有効なOBF/ZAKなしで外部会議に参加できません |

## 補足資料

- [OBFのよくある質問](https://developers.zoom.us/docs/meeting-sdk/obf-faq/)
- [署名生成](https://developers.zoom.us/docs/meeting-sdk/auth/)
- [ZAKトークンAPI](https://developers.zoom.us/docs/api/users/#tag/users/get/users/me/zak)

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Meeting SDK Web - Error Codes

Comprehensive reference for all error codes returned by the Zoom Meeting SDK for Web.

## Quick Lookup

| Code Range | Category |
|------------|----------|
| 0-2 | General/Success |
| 3000-3999 | Meeting Validation |
| 4000-4999 | Connection Status |
| 6000+ | System/Service |
| 10000+ | SDK Version |
| 13000+ | Simulive |

## General Errors (0-2)

| Code | Name | Description | Solution |
|------|------|-------------|----------|
| `0` | SUCCESS | Function invoked successfully | N/A |
| `1` | FAIL | General function error | Check parameters and SDK state |
| `2` | MEETING_NOT_INIT | Meeting not initialized | Call `init()` before `join()` |

## Meeting Validation Errors (3000-3999)

### Authentication Errors

| Code | Name | Description | Solution |
|------|------|-------------|----------|
| `3704` | API_KEY_INVALID | SDK Key/Client ID is invalid | Verify SDK credentials in Marketplace |
| `3705` | SIGNATURE_EXPIRED | JWT signature has expired | Generate new signature with valid `exp` |
| `3708` | ROLE_ERROR | Incorrect role in signature | Use role 0 (participant) or 1 (host) |
| `3710` | API_KEY_DISABLED | SDK Key is deactivated | Re-enable in Marketplace or create new app |
| `3712` | SIGNATURE_INVALID | Signature verification failed | Check SDK secret, verify signature generation |
| `3265` | TOKEN_ERROR | Token validation failed | Check ZAK/OBF token format and expiry |
| `3623` | TOKEN_ERROR_ALT | Token error (alternate) | Same as 3265 |
| `3713` | NO_PERMISSION | Insufficient permissions | Verify account permissions and scopes |

### Meeting Errors

| Code | Name | Description | Solution |
|------|------|-------------|----------|
| `3001` | ERROR_NOT_EXIST | Meeting does not exist | Verify meeting number |
| `3003` | ERROR_NOT_HOST | Not meeting host | Use host's ZAK token to start |
| `3004` | WRONG_MEETING_PASSWORD | Incorrect password | Verify `passWord` (Client View) or `password` (Component View) |
| `3005` | ANOTHER_MEETING_RUNNING | Already in another meeting | Leave current meeting first |
| `3008` | MEETING_NOT_START | Meeting hasn't started | Wait for host or use "join before host" |
| `3009` | BE_REMOVED | User was removed from meeting | Cannot rejoin; contact host |
| `3610` | MEETING_NOT_EXIST_ALT | Meeting does not exist (alt) | Same as 3001 |

### Registration & Login

| Code | Name | Description | Solution |
|------|------|-------------|----------|
| `3000` | EMAIL_REQUIRED | Email required for webinar | Provide `userEmail` in join params |
| `3099` | REGISTRATION_REQUIRED | Meeting requires registration | Get `tk` token from registration API |
| `3100` | LOGIN_REQUIRED | Zoom login required | Provide ZAK token for authenticated join |
| `3624` | HOST_EMAIL_REQUIRED | Host/alt host needed for webinar | Use host credentials to start |

### Host Errors

| Code | Name | Description | Solution |
|------|------|-------------|----------|
| `3625` | HOST_INACTIVE | Meeting host is inactive | Contact host to activate account |
| `3702` | HOST_NOT_FOUND | Host does not exist | Verify host account |
| `3709` | HOST_NOT_FOUND | Host not found (alt) | Same as 3702 |
| `3711` | CANT_HOST_CONCURRENT | Can't host multiple meetings | End other meeting first |

### Platform Restrictions

| Code | Name | Description | Solution |
|------|------|-------------|----------|
| `3603` | NOT_SUPPORT_WEBCLIENT | Web join not allowed | Admin must enable web client |
| `3608` | TSP_NOT_SUPPORT | TSP audio not supported on web | Use computer audio or phone |
| `3611` | USE_DESKTOP_OR_MOBILE | Browser join disabled | Use Zoom desktop/mobile app |
| `3620` | EMAIL_BLOCKED | Email blocked by admin | Contact account administrator |
| `3621` | NO_RESPONSE_FROM_WEB | Server timeout | Retry request |

## Connection Errors (4000-4999)

| Code | Name | Description | Solution |
|------|------|-------------|----------|
| `4000` | RE_CONNECTING | Reconnecting to meeting | Wait for reconnection |
| `4001` | DISCONNECT | Disconnected from meeting | Check network, try rejoining |
| `4003` | INVALID_PARAMETER | Invalid join parameter | Check all required fields |
| `4004` | MEETING_ENDED | Meeting has ended | Cannot join ended meeting |
| `4005` | MEETING_CAPACITY_REACHED | Meeting is full | Host needs to increase capacity |
| `4006` | MEETING_LOCKED | Meeting is locked | Host must unlock to allow joins |
| `4007` | REJECT_BARRIERS | Information barriers rejection | Contact admin about policies |
| `4008` | PARTICIPANT_EXIST | Already a participant | Already in meeting or leave first |
| `4009` | SERVER_ERROR | Internal server error | Retry request |
| `4011` | NOT_ALLOW_CROSS_JOIN | Cross-account join blocked | Publish app on Marketplace (see 6.1 ToS) |

## OBF/Anonymous Join Errors (March 2026+)

> **IMPORTANT**: Starting **March 2, 2026**, anonymous joins to external meetings are blocked. You must provide a valid OBF or ZAK token.

| Code | Name | Description | Solution |
|------|------|-------------|----------|
| `4012` | NOT_ALLOW_ANONYMOUS_JOIN | Anonymous join not allowed | Provide valid OBF or ZAK token |
| `4013` | USER_LEVEL_TOKEN_NOT_HAVE_HOST_ZAK_OBF | OBF/ZAK token invalid or missing | Verify token is not expired or malformed |

### 4012 Error Response

```json
{
  "meetingStatus": 3,
  "errorCode": 4012,
  "errorMessage": "Anonymous joins are not allowed for this SDK app. Authenticate the Zoom user and provide a ZAK or OBF token."
}
```

**Solutions for 4012:**
1. Generate OBF token via Zoom API
2. Or get user's ZAK token via `/users/me/zak`
3. Pass token in `obfToken` or `zak` join parameter

### 4013 Error Response

```json
{
  "meetingStatus": 3,
  "errorCode": 4013,
  "errorMessage": "The OBF or ZAK token is not provided or invalid. Make sure it's not expired or malformed."
}
```

**Solutions for 4013:**
1. Check token expiration (OBF tokens expire)
2. Verify token format is correct
3. Regenerate token if expired

## System Errors (6000+)

| Code | Name | Description | Solution |
|------|------|-------------|----------|
| `6603` | BLOCKED_BY_HOST_ADMIN | SDK Key blocked by host's admin | Contact host's admin to whitelist |

## SDK Version Errors (10000+)

| Code | Name | Description | Solution |
|------|------|-------------|----------|
| `10000` | SDK_VERSION_UNSUPPORTED | SDK version no longer supported | Upgrade to latest SDK version |

## Simulive Errors (13000+)

| Code | Name | Description | Solution |
|------|------|-------------|----------|
| `13208` | UNABLE_JOIN_ENDED_SIMULIVE | Simulive webinar has ended | Cannot join ended simulive |

## Error Handling Patterns

### Client View

```javascript
ZoomMtg.join({
  // ... options
  success: (res) => {
    console.log('Joined successfully');
  },
  error: (err) => {
    console.error('Join failed:', err);
    
    switch (err.errorCode) {
      case 3004:
        alert('Incorrect meeting password');
        break;
      case 3712:
        console.error('Signature invalid - check SDK secret');
        break;
      case 4012:
        console.error('OBF token required for external meetings');
        break;
      default:
        console.error(`Error ${err.errorCode}: ${err.errorMessage}`);
    }
  }
});
```

### Component View

```javascript
try {
  await client.join({
    // ... options
  });
} catch (error) {
  console.error('Join failed:', error);
  
  // error.reason contains error code
  // error.message contains description
  
  if (error.reason === 'WRONG_MEETING_PASSWORD') {
    alert('Incorrect password');
  }
}
```

### Listen for Connection Changes

```javascript
// Client View
ZoomMtg.inMeetingServiceListener('onMeetingStatus', (data) => {
  // status: 1=connecting, 2=connected, 3=disconnected, 4=reconnecting
  if (data.status === 3) {
    console.error('Disconnected:', data.errorCode);
  }
});

// Component View
client.on('connection-change', (payload) => {
  if (payload.state === 'Closed') {
    console.error('Connection closed:', payload.reason);
  }
});
```

## Common Error Scenarios

### "Signature is invalid" (3712)

**Causes:**
1. SDK Secret doesn't match SDK Key
2. Signature generated with wrong algorithm (must be HS256)
3. Clock skew between server and Zoom
4. Missing or incorrect `appKey` field in signature

**Debug Steps:**
1. Verify SDK Key and Secret in Marketplace
2. Check signature generation code
3. Ensure server time is accurate (NTP sync)
4. Test with official [auth-endpoint-sample](https://github.com/zoom/meetingsdk-auth-endpoint-sample)

### "Meeting does not exist" (3001/3610)

**Causes:**
1. Typo in meeting number
2. Meeting was deleted
3. Meeting ID vs Meeting Number confusion

**Note:** Meeting ID (from API) and Meeting Number (shown in client) are the same.

### "Anonymous join not allowed" (4012)

**Causes:**
1. Joining meeting outside your account without authorization
2. No OBF or ZAK token provided

**Solutions:**
1. For bots: Use App Privilege Token (OBF)
2. For users: Get their ZAK token
3. For same-account meetings: No token needed

### "Cross-account join blocked" (4011)

**Cause:** Your app isn't published on Marketplace and is trying to join meetings outside your account.

**Solutions:**
1. Publish your app on Zoom Marketplace
2. Or only join meetings within your account
3. Or use OBF token for authorization

## OBF Token Timeline

| Date | Enforcement |
|------|-------------|
| **February 7, 2026** | If OBF provided, must be valid (not expired/malformed) |
| **March 2, 2026** | Cannot join external meetings without valid OBF/ZAK |

## Additional Resources

- [OBF FAQ](https://developers.zoom.us/docs/meeting-sdk/obf-faq/)
- [Signature Generation](https://developers.zoom.us/docs/meeting-sdk/auth/)
- [ZAK Token API](https://developers.zoom.us/docs/api/users/#tag/users/get/users/me/zak)
````

</details>
