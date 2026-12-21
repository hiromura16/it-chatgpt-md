# よくある問題

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/troubleshooting/common-issues.md`

# よくある問題

ZoomアプリSDKの問題のための迅速な診断。

## 診断テーブル

| 問題 | 原因 | 解決方法 |
|-------|-------|----------|
| アプリは空白パネルを示しています | ドメインが許可されていない | Marketplace > 特徴 > Add Allow List > ドメインを追加 |
| `zoomSdk is not defined` | SDKスクリプトがロードされていない | 追加された `&lt;script src="https://appssdk.zoom.us/sdk.js">&lt;/script>` |
| `SyntaxError: redeclaration of non-configurable global property` | 宣言 `let zoomSdk` | 代わりに`let sdk = window.zoomSdk`を使用する |
| `config()` エラーを投げる | Zoomクライアントで動作しない | 試/キャッシュでラップし、ブラウザのフォールバックUIを表示します |
| `config()` 永遠に吊るす | SDK は初期化されません | 3秒のタイムアウトフォールバックを追加 |
| API 呼び出しは、サイレントに失敗します | OAuth スコープの欠損 | Marketplace > Scopesタブで必要なスコープを追加します。 |
| `authorize()` は動作しません | OAuth が間違っている | 入出力 OAuth: `authorize()` + `onAuthorized` |
| `postMessage` 受取なし | 接続されていないインスタンス | コール `connect()` 最初に, 待ちます `onConnect` |
| `runRenderingContext` 失敗 | ミス機能 | Add `'runRenderingContext'` config() 機能に |
| アプリの動作が止まり | トンネルURL変更( ngrok/cloudflared/etc. ) | トンネルドメイン(ホームページ、URLのリダイレクトなど)でポイントを付与するすべてのマーケットプレイスURLを更新します。 |
| CORSの間違い | バックエンドURLの不一致 | 同じorigin からフロントエンドのフェッチを確かめるか、または CORS を構成して下さい |
| クッキーは主張しない | クッキーの設定が間違っている | セット `sameSite: 'none', secure: true` |
| OAuthトークン交換 400 | 間違ったリダイレクトURI | URI をマーケットプレイスとコードで正確にリダイレクトすることを確認します。 |
| ZoomREST API から 403 | トークンが期限切れ | トークンをリフレッシュする `refresh_token` |
| ブラウザにアプリが読み込まれるがZoomではない場合 | CSPヘッダーが間違っています | 追加された `frame-ancestors 'self' zoom.us *.zoom.us` |
| `unsupportedApis` API の含ま | 古いZoomクライアント | ユーザーはZoomクライアントを更新する必要があります |
| 連携/レイヤ API が欠落している | ホストの権限またはクライアント/バージョンの不一致 | チェック `unsupportedApis` + `clientVersion`; 市場において有効な機能が確保されていること。必要な会議ホストとしてテストする |
| 描画カメラモードに失敗する | CEF は準備が整っていない | 応答性バックオフで再試行を追加(カメラモードの例を参照) |

## エラーコード

一般的なSDKエラーコードから `config()` と API 呼び出し:

| コード | 意味する | 修正方法 |
|------|---------|-----|
| `INVALID_PARAMETERS` | 間違った引数のフォーマット | 正しいパラメータ形状のAPIドキュメントをチェック |
| `NOT_SUPPORTED` | このコンテキストで利用できないAPI | 実行中のコンテキストとサポートされていないApisをチェックする |
| `PERMISSION_DENIED` | 能力やスコープの欠損 | config() 機能とマーケットプレイススコープに追加 |
| `INTERNAL_ERROR` | SDK内部の故障 | 再試行、Zoomクライアントバージョンをチェック |
| `NOT_CONFIGURED` | config() はまだ呼び出されない | 他の SDK メソッドの前に、config() を呼び出す |

## 迅速な診断ワークフロー

``````text
アプリが機能しませんか?
    │
    ─├ 空白パネル、エラーなし
    │ └─ ドメインの許可リスト。マーケットプレイス > 機能 > 許可リストを追加
    │
    ─├ コンソールで JavaScript エラー?
    │ ├─ 「再宣言」 → 利用 `let sdk = window.zoomSdk`
    │ ├─ 「定義されていない」 → SDKスクリプトが読み込まれていない
    │ └─ 「設定されていない」 → コールコンフィグ() 最初に
    │
    ─├ config() は失敗しますか?
    │ ├─ ブラウザで → 期待。Zoomでは走らない
    │ └─ Zoom → チェック機能のマッチスコープ
    │
    ─├ APIコールはエラーを返すか?
    │ ├─ PERMISSION_DENIED → マーケットプレイスのスコープの追加
    │ ├─ NOT_SUPPORTED → 間違った実行コンテキスト
    │ └─ INVALID_PARAMETERS → 引数のチェック
    │
    └─ ローカルで動作し、デプロイ後に失敗しますか?
            ─├ ドメインの許可リストを更新しますか?
            ─├ HTTPS の設定
            └─ クッキー:同じサイト=なし、Secure=true?
``````

## SDK デバッグログ作成を有効にする

``````text
// 実行時にサポートする API をチェック
const { supportedApis } = await zoomSdk.getSupportedJsApis();
console.log('Supported APIs:', supportedApis);

// 設定後にサポートされていないものをチェック
const config = await zoomSdk.config({...});
console.log('Unsupported:', config.unsupportedApis);
console.log('Client version:', config.clientVersion);
console.log('Running context:', config.runningContext);
``````

## 参考資料

- **デバッグガイド**: [debugging.md](debugging.md)
- **移行ガイド**: [migration.md](migration.md)

---

<details>
<summary>原文を開く</summary>

````text
# Common Issues

Quick diagnostics for Zoom Apps SDK problems.

## Diagnostic Table

| Issue | Cause | Solution |
|-------|-------|----------|
| App shows blank panel | Domain not in allowlist | Marketplace > Feature > Add Allow List > add your domain |
| `zoomSdk is not defined` | SDK script not loaded | Add `<script src="https://appssdk.zoom.us/sdk.js"></script>` |
| `SyntaxError: redeclaration of non-configurable global property` | Declared `let zoomSdk` | Use `let sdk = window.zoomSdk` instead |
| `config()` throws error | Not running in Zoom client | Wrap in try/catch, show browser fallback UI |
| `config()` hangs forever | SDK not initialized | Add 3-second timeout fallback |
| API call fails silently | Missing OAuth scope | Add required scopes in Marketplace > Scopes tab |
| `authorize()` doesn't work | Wrong OAuth flow | Use In-Client OAuth: `authorize()` + `onAuthorized` |
| `postMessage` not received | Instances not connected | Call `connect()` first, wait for `onConnect` |
| `runRenderingContext` fails | Missing capability | Add `'runRenderingContext'` to config() capabilities |
| App works then stops | Tunnel URL changed (ngrok/cloudflared/etc.) | Update every Marketplace URL that points at your tunnel domain (home page, redirect URLs, etc.) |
| CORS errors | Backend URL mismatch | Ensure frontend fetches from same-origin or configure CORS |
| Cookies not persisting | Wrong cookie settings | Set `sameSite: 'none', secure: true` |
| OAuth token exchange 400 | Wrong redirect URI | Ensure redirect URI matches exactly in Marketplace and code |
| 403 from Zoom REST API | Token expired | Implement token refresh with `refresh_token` |
| App loads in browser but not in Zoom | CSP headers wrong | Add `frame-ancestors 'self' zoom.us *.zoom.us` |
| `unsupportedApis` contains your API | Old Zoom client | User needs to update Zoom client |
| Collaborate/Layers APIs missing | Host privileges or client/version mismatch | Check `unsupportedApis` + `clientVersion`; ensure required features enabled in Marketplace; test as meeting host where required |
| drawImage fails in camera mode | CEF not ready | Add retry with exponential backoff (see camera-mode example) |

## Error Codes

Common SDK error codes from `config()` and API calls:

| Code | Meaning | Fix |
|------|---------|-----|
| `INVALID_PARAMETERS` | Wrong argument format | Check API docs for correct parameter shape |
| `NOT_SUPPORTED` | API not available in this context | Check running context and unsupportedApis |
| `PERMISSION_DENIED` | Missing capability or scope | Add to config() capabilities AND Marketplace scopes |
| `INTERNAL_ERROR` | SDK internal failure | Retry, check Zoom client version |
| `NOT_CONFIGURED` | config() not called yet | Call config() before any other SDK method |

## Quick Diagnostic Workflow

```
App doesn't work?
    │
    ├─ Blank panel, no errors?
    │       └─ Domain allowlist. Check Marketplace > Feature > Add Allow List
    │
    ├─ JavaScript error in console?
    │       ├─ "redeclaration" → Use `let sdk = window.zoomSdk`
    │       ├─ "not defined" → SDK script not loaded
    │       └─ "not configured" → Call config() first
    │
    ├─ config() fails?
    │       ├─ In browser → Expected. Not running in Zoom.
    │       └─ In Zoom → Check capabilities match scopes
    │
    ├─ API call returns error?
    │       ├─ PERMISSION_DENIED → Add scope in Marketplace
    │       ├─ NOT_SUPPORTED → Wrong running context
    │       └─ INVALID_PARAMETERS → Check argument format
    │
    └─ Works locally, fails after deploy?
            ├─ Domain allowlist updated?
            ├─ HTTPS configured?
            └─ Cookies: SameSite=None, Secure=true?
```

## Enable SDK Debug Logging

```javascript
// Check supported APIs at runtime
const { supportedApis } = await zoomSdk.getSupportedJsApis();
console.log('Supported APIs:', supportedApis);

// Check what was unsupported after config
const config = await zoomSdk.config({...});
console.log('Unsupported:', config.unsupportedApis);
console.log('Client version:', config.clientVersion);
console.log('Running context:', config.runningContext);
```

## Resources

- **Debugging guide**: [debugging.md](debugging.md)
- **Migration guide**: [migration.md](migration.md)
````

</details>
