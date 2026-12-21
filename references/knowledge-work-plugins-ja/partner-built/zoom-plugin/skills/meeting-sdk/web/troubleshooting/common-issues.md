# 共通課題 - Zoom会議SDK Web

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/web/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/web/troubleshooting/common-issues.md`

# 共通課題 - Zoom会議SDK Web

最も一般的な問題の迅速な診断とソリューション。

## 迅速な診断ワークフロー

``````text
1. エラーのブラウザコンソールをチェックする
2. 署名が有効で期限切れでないことを確認してください
3. HD機能のCOOP/COEPヘッダーをチェック
4. SDKバージョンの検証
5. 最初にChrome/Edgeのテスト(最も互換性がある)
``````

## 初期化の問題

### 「初期化しないミーティング」 (エラー 2)

**シンプトム** : 参加しようとするとSDKがエラーを投げる。

**原因** : `join()` は、 `init()` が完成する前に呼び出されます。

**解決方法**:
``````text
// WRONG
ZoomMtg.init({ leaveUrl: '...' });
ZoomMtg.join({ ... }); // 初旬!

// CORRECT
ZoomMtg.init({
  leaveUrl: '...',
  success: () => {
    ZoomMtg.join({ ... }); // 成功コールバックを待ってください
  }
});
``````

### SDK の読み込みができません(CDN)

**シンプトム**: `ZoomMtg is not defined`

**原因** : 正しい順序で読み込まれていないスクリプト。

**解決方法**:
``````text
<!-- Load in this exact order -->
<script src="https://source.zoom.us/{VERSION}/lib/vendor/react.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/react-dom.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/redux.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/redux-thunk.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/lodash.min.js"></script>
<script src="https://source.zoom.us/zoom-meeting-{VERSION}.min.js"></script>
``````

### 語学ローディングタイムアウト

**シンプトム** : SDK のハングや UI が間違った言語を示しています。

**原因** : `init()` 読み込まれる言語の前に呼び出される。

**解決方法**:
``````text
ZoomMtg.i18n.load('en-US');
ZoomMtg.i18n.onLoad(() => {
  // 読み込まれた言語の後にのみ init が
  ZoomMtg.init({ ... });
});
``````

## 認証の問題

### 「記号は無効」 (エラー3712)

**シンプトム** : 署名エラーで失敗する

**原因とソリューション**:

1. **間違ったSDKの秘密**
``````text
   # Zoomマーケットプレイスで確認 > アプリ > アプリ認証
``````

2. **署名期限切れ**
``````text
   // 署名の有効期限(デフォルト2時間)をチェックする
   // 必要に応じてシグネチャを再生する
``````

3. **appKey 接頭辞 (v5.0.0+)**
``````text
   // WRONG(pre-5.0形式)
   signature: "eyJhbGc..."
   
   // CORRECT(5.0+フォーマット)
   signature: "appKey:sdkKey.eyJhbGc..."
``````

4. **間違ったアルゴリズム**
``````text
   // HS256を使用する必要があります
   jwt.sign(payload, secret, { algorithm: 'HS256' });
``````

### 「APIキーが無効」 (エラー3704)

**シンプトム** :SDKキーの拒否

**原因**:
1. SDKキーのタイポ
2. SDK 異なるアプリタイプからキー
3. SDKキーが起動しない

**解決方法** : ZoomマーケットプレイスのSDKキーを正確に検証します。

### 「SDKキーが無効化」 (エラー3710)

**シンプトム** : 以前は作業キーが失敗しました。

**原因** : マーケットプレイスでアプリが非アクティブ化

**解決方法**: 
1. Zoomマーケットプレイスに行く > 管理 > アプリ
2. 再有効または新規アプリを作成する

## 課題を克服

### 「passWord」と「パスワード」のタイポ

**シンプトム** : 正しいパスワードでパスワードエラーで失敗します。

**原因** : 異なるビューのスペル

**解決方法**:
``````text
// クライアントビュー - 資本W
ZoomMtg.join({
  passWord: 'meeting123',  // 資本金W!
});

// コンポーネントビュー - 下部ケース
client.join({
  password: 'meeting123',  // ダウンケース!
});
``````

### 「ミーティングが存在しない」 (エラー3001/3610)

**シンプトム** : 有効なミーティング番号が拒否されました。

**原因とソリューション**:

1. **間違った会議番号**
   - typos のチェック
   - ミーティング ID ではなく、9-11 の数字で利用

2. **削除または期限切れの会議**
   - 新規ミーティングの作成

3. **会議はまだ始まりません**
   - ホストの待ち合わせや、ホストの前に「参加」を有効にします。

### 「間違ったミーティングパスワード」 (エラー3004)

**シンプトム** : パスワードを訂正します。

**原因**:
1. パスワードのスペース/エンコーディングの問題
2. パスワードが変更された後、
3. URL でエンコードされたパスワードを使用して直接

**解決方法**:
``````text
// 招待リンクからパスワードを正しく抽出する
const url = new URL(inviteLink);
const password = url.searchParams.get('pwd');
``````

### 「Another meeting run」(エラー3005)

**シンプトム** : 会議に参加できません。

**原因** : 既に他のSDKミーティングインスタンスでユーザがいます。

**解決方法**:
``````text
// ミーティングを第一に残します
ZoomMtg.leaveMeeting({});
// ミーティングに参加する
``````

## HDビデオの問題

### HDのビデオ/低品質無し

**シンプトム** : 解像度が低い映像で映像をスタック

**原因** : 共有ArrayBufferが利用できません。

**診断検査**:
``````text
console.log('Cross-origin isolated:', window.crossOriginIsolated);
console.log('SharedArrayBuffer:', typeof SharedArrayBuffer === 'function');
``````

**解決方法** : COOP/COEP ヘッダーを追加:
``````text
クロスオリジン・オーナイザー・ポリー: 同じオリジン
クロスオリジンエンブレッドダー - ポーシー: 必須
``````

詳しくは[concepts/sharedarraybuffer.md](../concepts/sharedarraybuffer.md)を参照してください。

### バーチャルの背景は働かない

**シンプトム** : 仮想背景オプションが欠けているか、グレーアウトします。

**原因**:
1. 共有配列バッファは利用できません
2. ブラウザがサポートされていない(サファリ、iOS、Android)
3. ハードウェアの制限

**解決方法**:
``````text
// まずはサポートをチェック
ZoomMtg.isSupportVirtualBackground({
  success: (data) => {
    if (data.result.isSupport) {
      // VB対応
    } else {
      console.log('VB not supported:', data.result.reason);
    }
  }
});
``````

## イベントリスナーの問題

### コールバックは燃えない

**シンプトム** : `inMeetingServiceListener` トリガーしないイベント

**原因とソリューション**:

1. **ご登録後も遅すぎる**
``````text
   // BEFORE や AFTER の init を登録しますが、SDK が準備されていることを確認してください。
   ZoomMtg.inMeetingServiceListener('onUserJoin', callback);
``````

2. **間違ったイベント名**
``````text
   // イベント名はケースに敏感です
   'onUserJoin'  // 修正しました
   'OnUserJoin'  // 間違った
   'on-user-join' // 間違った
``````

3. **完全参加しない会議**
``````text
   // イベントを期待する前に、成功に参加して待つ
   ZoomMtg.join({
     success: () => {
       // 火事の予定が始まる
     }
   });
``````

### コンポーネント ビュー イベント フィリングなし

**シンプトム** : `client.on()` コールバックはトリガーしません。

**解決方法**:
``````text
// Component Viewは、異なるイベント名を使用します。
client.on('connection-change', callback);  // 'onMeetingStatus' ではない
client.on('user-added', callback);          // 'onUserJoin' ではなく
client.on('user-removed', callback);        // 'onUserLeave' ではなく
``````

## ブラウザ固有の問題

### Safari Screen 共有 動作しない

**シンプトム** : Safari で欠落している画面共有オプション。

**原因** : クライアントビューのmacOS SonomaでSafari 17+を要求します。

**解決方法**: 
- コンポーネントビュー(以前のSafariで動作します)
- またはChrome/Edgeを使用するユーザーに指示します

### Firefox WebRTC の問題

**シンプトム** : Firefox の動画の問題

**原因** : Firefox は異なる WebRTC 実装を使用します。

**解決方法** : 最初にChromeでテストし、Firefoxに適応します。

### モバイルブラウザの制限

**シンプトム** : モバイルに欠落している機能

**リアルな** : モバイルブラウザではこれらの機能はサポートされていません。
- スクリーンシェア(送信)
- バーチャル背景
- ホワイトボード編集
- リモート・コントロール

**解決方法** : モバイルを検出し、UIを調節します。
``````text
const isMobile = /iPhone|iPad|iPod|Android/i.test(navigator.userAgent);
if (isMobile) {
  // サポートされていない機能ボタンを隠す
}
``````

## CORS の問題

### 「CORSポリシーでブロック」

**シンプトム** :SDKリソースブロック

**ソリューション1** : helper.html を使う
``````text
ZoomMtg.init({
  helper: './helper.html',
  // ...
});
``````

**ソリューション2** : CSPヘッダーの設定
``````text
コンテンツセキュリティポリシー: 
  script-src 'self' 'unsafe-inline' 'unsafe-eval' https://zoom.us *.zoom.us の空白:;
  接続スルー「セルフ」 https://zoom.us https://*.zoom.us ws://*.zoom.us;
``````

### WebAssembly CORS エラー

**シンプトム** : 「WebAssembly モジュールを読み込むことができません」

**原因** : CSP でブロックされる WASM ファイル

**解決方法** : スクリプトの src に [`wasm-unsafe-eval` または `unsafe-eval` を追加してください。
``````text
script-src 'self' 'wasm-unsafe-eval' は、...
``````

## React の統合の問題

### クライアントは、すべてのレンダリングで再作成

**シンプトム** : 複数のSDKインスタンス、メモリリーク。

**原因** : `createClient()` コンポーネント本体に.

**解決方法**:
``````text
// WRONG
function App() {
  const client = ZoomMtgEmbedded.createClient(); // レンダリングごとに作成!
}

// CORRECT
function App() {
  const clientRef = useRef<typeof client | null>(null);
  
  useEffect(() => {
    if (!clientRef.current) {
      clientRef.current = ZoomMtgEmbedded.createClient();
    }
  }, []);
}
``````

### コンテナの「null」のプロパティを読み込みません

**シンプトム** : コンポーネントビューの初期化時のエラー

**原因** : コンテナ要素は準備が整っていない。

**解決方法**:
``````text
// WRONG
await client.init({
  zoomAppRoot: document.getElementById('meeting'), // マウスはnull
});

// コールレック(反応)
const containerRef = useRef<HTMLDivElement>(null);

useEffect(() => {
  if (containerRef.current) {
    client.init({ zoomAppRoot: containerRef.current });
  }
}, []);

return <div ref={containerRef} />;
``````

## 業績課題

### スロー 参加時間

**原因とソリューション**:

1. **WASM をプリロードしない**
``````text
   // ユーザが参加をクリックする前に、早期に電話をかけます
   ZoomMtg.preLoadWasm();
   ZoomMtg.prepareWebSDK();
``````

2. **ネットワークレイテンシ**
   - 中国人向けCDNの利用
   - セルフホストアセットと `assetPath`

3. **大型バンドル**
   - コード分割を使用する
   - レイジーロードSDK

### 記憶漏出

**シンプトム** : ブラウザのメモリは時間とともに成長します。

**原因**:
1. 複数の SDK インスタンス
2. 未敷での清掃は行いません
3. イベントリスナーは削除されません

**解決方法**:
``````text
ZoomMtg.init({
  leaveOnPageUnload: true,  // 自動クリーンアップ
});
``````

## デバッグモード

### Debug のログを有効にします。

**クライアントビュー**:
``````text
ZoomMtg.init({
  debug: true,  // コンソールにログをオン
});
``````

**コンポーネントビュー**:
``````text
client.init({
  debug: true,
});
``````

### モバイルデバッギング

``````text
// モバイルデバッグ用のvConsoleを使う
if (/iPhone|iPad|iPod|Android/i.test(navigator.userAgent)) {
  const vConsole = new VConsole();
}
``````

## サポートの利用

1. **エラーコードをチェック**: [troubleshooting/error-codes.md](error-codes.md)
2. **公式ドキュメント**: https://developers.zoom.us/docs/meeting-sdk/web/
3. **開発者フォーラム**: https://devforum.zoom.us/
4. **GitHubの問題**: https://github.com/zoom/meetingsdk-web-sample/issues

---

<details>
<summary>原文を開く</summary>

````text
# Common Issues - Zoom Meeting SDK Web

Quick diagnostics and solutions for the most common issues.

## Quick Diagnostic Workflow

```
1. Check browser console for errors
2. Verify signature is valid and not expired
3. Check COOP/COEP headers for HD features
4. Verify SDK version is supported
5. Test in Chrome/Edge first (most compatible)
```

## Initialization Issues

### "Meeting not initialized" (Error 2)

**Symptom**: SDK throws error when trying to join.

**Cause**: `join()` called before `init()` completed.

**Solution**:
```javascript
// WRONG
ZoomMtg.init({ leaveUrl: '...' });
ZoomMtg.join({ ... }); // Too early!

// CORRECT
ZoomMtg.init({
  leaveUrl: '...',
  success: () => {
    ZoomMtg.join({ ... }); // Wait for success callback
  }
});
```

### SDK Not Loading (CDN)

**Symptom**: `ZoomMtg is not defined`

**Cause**: Scripts not loaded in correct order.

**Solution**:
```html
<!-- Load in this exact order -->
<script src="https://source.zoom.us/{VERSION}/lib/vendor/react.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/react-dom.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/redux.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/redux-thunk.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/lodash.min.js"></script>
<script src="https://source.zoom.us/zoom-meeting-{VERSION}.min.js"></script>
```

### Language Loading Timeout

**Symptom**: SDK hangs or UI shows wrong language.

**Cause**: `init()` called before language loaded.

**Solution**:
```javascript
ZoomMtg.i18n.load('en-US');
ZoomMtg.i18n.onLoad(() => {
  // ONLY init after language is loaded
  ZoomMtg.init({ ... });
});
```

## Authentication Issues

### "Signature is invalid" (Error 3712)

**Symptom**: Join fails with signature error.

**Causes & Solutions**:

1. **Wrong SDK Secret**
   ```bash
   # Verify in Zoom Marketplace > App > App Credentials
   ```

2. **Signature expired**
   ```javascript
   // Check signature expiration (default 2 hours)
   // Regenerate signature if needed
   ```

3. **Missing appKey prefix (v5.0.0+)**
   ```javascript
   // WRONG (pre-5.0 format)
   signature: "eyJhbGc..."
   
   // CORRECT (5.0+ format)
   signature: "appKey:sdkKey.eyJhbGc..."
   ```

4. **Wrong algorithm**
   ```javascript
   // MUST use HS256
   jwt.sign(payload, secret, { algorithm: 'HS256' });
   ```

### "API Key is invalid" (Error 3704)

**Symptom**: SDK Key rejected.

**Causes**:
1. Typo in SDK Key
2. SDK Key from different app type
3. SDK Key not activated

**Solution**: Verify SDK Key in Zoom Marketplace matches exactly.

### "SDK Key is disabled" (Error 3710)

**Symptom**: Previously working key now fails.

**Cause**: App deactivated in Marketplace.

**Solution**: 
1. Go to Zoom Marketplace > Manage > Your Apps
2. Re-enable or create new app

## Join Issues

### "passWord" vs "password" Typo

**Symptom**: Join fails with password error even with correct password.

**Cause**: Different spelling between views!

**Solution**:
```javascript
// Client View - capital W
ZoomMtg.join({
  passWord: 'meeting123',  // Capital W!
});

// Component View - lowercase
client.join({
  password: 'meeting123',  // lowercase!
});
```

### "Meeting does not exist" (Error 3001/3610)

**Symptom**: Valid meeting number rejected.

**Causes & Solutions**:

1. **Wrong meeting number**
   - Check for typos
   - Use the 9-11 digit number, not Meeting ID from API
   
2. **Meeting deleted or expired**
   - Create new meeting
   
3. **Meeting not started yet**
   - Wait for host or enable "join before host"

### "Wrong meeting password" (Error 3004)

**Symptom**: Correct password rejected.

**Causes**:
1. Space/encoding issues in password
2. Password changed after you got it
3. Using URL-encoded password directly

**Solution**:
```javascript
// Extract password correctly from invite link
const url = new URL(inviteLink);
const password = url.searchParams.get('pwd');
```

### "Another meeting running" (Error 3005)

**Symptom**: Can't join new meeting.

**Cause**: User already in another SDK meeting instance.

**Solution**:
```javascript
// Leave current meeting first
ZoomMtg.leaveMeeting({});
// Then join new meeting
```

## HD Video Issues

### No HD Video / Low Quality

**Symptom**: Video stuck at low resolution.

**Cause**: SharedArrayBuffer not available.

**Diagnostic**:
```javascript
console.log('Cross-origin isolated:', window.crossOriginIsolated);
console.log('SharedArrayBuffer:', typeof SharedArrayBuffer === 'function');
```

**Solution**: Add COOP/COEP headers:
```
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Embedder-Policy: require-corp
```

See [concepts/sharedarraybuffer.md](../concepts/sharedarraybuffer.md) for details.

### Virtual Background Not Working

**Symptom**: Virtual background option missing or grayed out.

**Causes**:
1. SharedArrayBuffer not available
2. Browser not supported (Safari, iOS, Android)
3. Hardware limitations

**Solution**:
```javascript
// Check support first
ZoomMtg.isSupportVirtualBackground({
  success: (data) => {
    if (data.result.isSupport) {
      // VB supported
    } else {
      console.log('VB not supported:', data.result.reason);
    }
  }
});
```

## Event Listener Issues

### Callbacks Not Firing

**Symptom**: `inMeetingServiceListener` events never trigger.

**Causes & Solutions**:

1. **Registered too late**
   ```javascript
   // Register BEFORE or AFTER init, but make sure SDK is ready
   ZoomMtg.inMeetingServiceListener('onUserJoin', callback);
   ```

2. **Wrong event name**
   ```javascript
   // Event names are case-sensitive
   'onUserJoin'  // Correct
   'OnUserJoin'  // Wrong
   'on-user-join' // Wrong
   ```

3. **Meeting not fully joined**
   ```javascript
   // Wait for join success before expecting events
   ZoomMtg.join({
     success: () => {
       // Now events will fire
     }
   });
   ```

### Component View Events Not Firing

**Symptom**: `client.on()` callbacks never trigger.

**Solution**:
```javascript
// Component View uses different event names
client.on('connection-change', callback);  // Not 'onMeetingStatus'
client.on('user-added', callback);          // Not 'onUserJoin'
client.on('user-removed', callback);        // Not 'onUserLeave'
```

## Browser-Specific Issues

### Safari Screen Share Not Working

**Symptom**: Screen share option missing on Safari.

**Cause**: Requires Safari 17+ with macOS Sonoma for Client View.

**Solution**: 
- Use Component View (works with earlier Safari)
- Or instruct users to use Chrome/Edge

### Firefox WebRTC Issues

**Symptom**: Video issues on Firefox.

**Cause**: Firefox uses different WebRTC implementation.

**Solution**: Test in Chrome first, then adapt for Firefox.

### Mobile Browser Limitations

**Symptom**: Features missing on mobile.

**Reality**: These features are NOT supported on mobile browsers:
- Screen share (send)
- Virtual backgrounds
- Whiteboard editing
- Remote control

**Solution**: Detect mobile and adjust UI accordingly:
```javascript
const isMobile = /iPhone|iPad|iPod|Android/i.test(navigator.userAgent);
if (isMobile) {
  // Hide unsupported feature buttons
}
```

## CORS Issues

### "Blocked by CORS policy"

**Symptom**: SDK resources blocked.

**Solution 1**: Use helper.html
```javascript
ZoomMtg.init({
  helper: './helper.html',
  // ...
});
```

**Solution 2**: Configure CSP headers
```
Content-Security-Policy: 
  script-src 'self' 'unsafe-inline' 'unsafe-eval' https://zoom.us *.zoom.us blob:;
  connect-src 'self' https://zoom.us https://*.zoom.us wss://*.zoom.us;
```

### WebAssembly CORS Error

**Symptom**: "Failed to load WebAssembly module"

**Cause**: WASM files blocked by CSP.

**Solution**: Add `wasm-unsafe-eval` or `unsafe-eval` to script-src:
```
script-src 'self' 'wasm-unsafe-eval' ...
```

## React Integration Issues

### Client Recreated on Every Render

**Symptom**: Multiple SDK instances, memory leaks.

**Cause**: `createClient()` in component body.

**Solution**:
```javascript
// WRONG
function App() {
  const client = ZoomMtgEmbedded.createClient(); // Created every render!
}

// CORRECT
function App() {
  const clientRef = useRef<typeof client | null>(null);
  
  useEffect(() => {
    if (!clientRef.current) {
      clientRef.current = ZoomMtgEmbedded.createClient();
    }
  }, []);
}
```

### "Cannot read property of null" on Container

**Symptom**: Error when initializing Component View.

**Cause**: Container element not ready.

**Solution**:
```javascript
// WRONG
await client.init({
  zoomAppRoot: document.getElementById('meeting'), // Might be null
});

// CORRECT (React)
const containerRef = useRef<HTMLDivElement>(null);

useEffect(() => {
  if (containerRef.current) {
    client.init({ zoomAppRoot: containerRef.current });
  }
}, []);

return <div ref={containerRef} />;
```

## Performance Issues

### Slow Join Time

**Causes & Solutions**:

1. **Not preloading WASM**
   ```javascript
   // Call early, before user clicks join
   ZoomMtg.preLoadWasm();
   ZoomMtg.prepareWebSDK();
   ```

2. **Network latency**
   - Use China CDN for China users
   - Self-host assets with `assetPath`

3. **Large bundle**
   - Use code splitting
   - Lazy load SDK

### Memory Leaks

**Symptom**: Browser memory grows over time.

**Causes**:
1. Multiple SDK instances
2. Not cleaning up on unmount
3. Event listeners not removed

**Solution**:
```javascript
ZoomMtg.init({
  leaveOnPageUnload: true,  // Auto cleanup
});
```

## Debug Mode

### Enable Debug Logging

**Client View**:
```javascript
ZoomMtg.init({
  debug: true,  // Logs to console
});
```

**Component View**:
```javascript
client.init({
  debug: true,
});
```

### Mobile Debugging

```javascript
// Use vConsole for mobile debugging
if (/iPhone|iPad|iPod|Android/i.test(navigator.userAgent)) {
  const vConsole = new VConsole();
}
```

## Getting Help

1. **Check error codes**: [troubleshooting/error-codes.md](error-codes.md)
2. **Official docs**: https://developers.zoom.us/docs/meeting-sdk/web/
3. **Developer forum**: https://devforum.zoom.us/
4. **GitHub issues**: https://github.com/zoom/meetingsdk-web-sample/issues
````

</details>
