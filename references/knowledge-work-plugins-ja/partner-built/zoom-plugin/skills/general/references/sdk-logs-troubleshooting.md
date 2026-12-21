# SDK のログとトラブルシューティング

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/references/sdk-logs-troubleshooting.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/references/sdk-logs-troubleshooting.md`

# SDK のログとトラブルシューティング

SDK ログをデバッグ・サポートに収集します。

## 公式ログ検索ガイド

**IMPORTANT** : 常に最新の指示のための公式のZoomログ検索ガイドを参照してください。

- **ビデオSDKのログ検索**: https://developers.zoom.us/blog/vsdk-log-retrieval-instructions/
- **SDK のログ取得**: https://developers.zoom.us/blog/msdk-log-retrieval-instructions/

これらのURLが利用できなくなった場合は、「Zoomスドクログ検索」で検索して、現在のドキュメントを確認します。

## 概要

SDK ログは、開発中の問題やZoomサポートのエスカレーションを診断するのに役立ちます。

## ログの有効化

### Web SDK の

``````text
// 動詞ログを有効にする
ZoomMtg.setLogLevel('verbose');

// またはビデオSDKの場合
client.init('en-US', 'CDN', { debug: true });
``````

**Web追跡ID** : Web SDKのトラブルシューティングでは、セッションを追跡するサポートをサポートする**Web追跡ID**を取得してください。

**SDK のミーティング**:
1. ブラウザの DevTools → **通信ネットワーク** タブを開く
2. リクエストを最初から見て下さい `info?meetingNumber...`
3. リクエストをクリックして**応答ヘッダー**をチェックします。
4. `x-zm-trackingid`ヘッダー値を検索
5. チケットサポートのIDをコピー

**映像SDK Web**:
1. ブラウザの DevTools → **通信ネットワーク** タブを開く
2. リクエストを最初から見て下さい `lsdk?topic...`
3. リクエストをクリックして**応答ヘッダー**をチェックします。
4. `x-zm-trackingid`ヘッダー値を検索
5. チケットサポートのIDをコピー

``````text
ヘッダー例:
x-zm-trackingid: v=2.0;clid=us04;rid= WEB_abc123xyz ・・・
``````

Web SDKの問題の調査にZoomサポートが必要となるWebトラッキングIDは必須です。 

**ログや追跡IDでヘルプを取得するには:**
- **サポートチケットを開く**: https://devsupport.zoom.us/
- **開発者フォーラム投稿**: https://devforum.zoom.us/

追跡IDと関連するログをリクエストする際に含めます。

### iOS SDK の

``````text
// ログファイルパスを設定する
let initParams = MobileRTCSDKInitParams()
initParams.enableLog = true
initParams.logFilePrefix = "zoom_sdk"
``````

### アンドロイドSDK

``````text
val initParams = ZoomSDKInitParams().apply {
    enableLog = true
    logSize = 5 // MB
}
``````

### デスクトップ SDK ( Windows/macOS/Linux )

``````text
initParam.enableLogByDefault = true;
initParam.logFilePrefix = L"zoom_sdk";
``````

## ログの場所

| プラットフォーム | デフォルト位置 |
|----------|------------------|
| iOS | App の Documents ディレクトリ |
| アンドロイド | App のファイルディレクトリ |
| ウィンドウズ | `%APPDATA%\ZoomSDK\` |
| macOS | `~/Library/Logs/ZoomSDK/` |
| リリース | 作業ディレクトリ |

## 一般的な問題とソリューション

| 問題 | 考えられる原因 | 解決方法 |
|-------|----------------|----------|
| 失敗する | 無効な署名 | JWT生成(iat後10秒程度は目安ですが、過去2時間まで対応可能) |
| 失敗する | 見つかりませんでした会議 | 会議番号とミーティングが終了していないことの確認 |
| 音声なし | 許可拒否 | マイクの許可をリクエストする前に、マイクの許可をリクエスト |
| 映像なし | 許可拒否 | 参加前にカメラの許可を要求して下さい |
| ビデオスケールダウン | コンテナも小さい | 容器が720pのための少なくとも1280x720であることを確認します |
| SharedArrayBuffer エラー | ヘッダーの欠損 | COOP/COEP ヘッダーをサーバーに追加 |
| エラーコード 0 | 実際に成功する | SDK のドキュメント - 0 は、成功を意味し、エラーではなく、 |
| SDK のクラッシュ | ProGuard 対応 | ZoomSDKクラスでProGuard/R8を無効にする |
| DLLが見つかりません | ファイルの欠損 | SDK の bin フォルダーから全ての DLL をコピー |

### 失敗に挑む

``````text
// Web SDK - 冗長ログを有効にします
ZoomMtg.setLogLevel('verbose');

// 署名をチェックする
console.log('Signature:', signature);
console.log('Meeting:', meetingNumber);

// コールバックの検証
client.join({
  // パラム
  success: (res) => console.log('Join success:', res),
  error: (err) => console.error('Join error:', err)
});
``````

### 音声/動画の問題のデバッグ

``````text
// デバイスの可用性をチェックする
const devices = await navigator.mediaDevices.enumerateDevices();
console.log('Audio inputs:', devices.filter(d => d.kind === 'audioinput'));
console.log('Video inputs:', devices.filter(d => d.kind === 'videoinput'));

// 許可をチェックする
const micPermission = await navigator.permissions.query({ name: 'microphone' });
const camPermission = await navigator.permissions.query({ name: 'camera' });
console.log('Mic:', micPermission.state);
console.log('Cam:', camPermission.state);
``````

### ネイティブSDKクラッシュデバッグ

**iOS**:
``````text
// クラッシュレポートを有効にする
MobileRTC.shared().setEnableCrashReport(true)

// ログを取得する
let logPath = MobileRTC.shared().getLogPath()
print("Logs at: \(logPath)")
``````

**アンドロイド**:
``````text
// クラッシュのログカットをチェック
adb logcat -s ZoomSDK:V

// Zoomのための無効なProGuard
// プロガードルスプロ:
-keep class us.zoom.** { *; }
-keep interface us.zoom.** { *; }
``````

### エラーコード参照

| コード | 意味する | プラットフォーム |
|------|---------|----------|
| 0 | 成功(NOTエラー!) | 全て すべて |
| 1 | 汎用エラー | 全て すべて |
| 2 | Invalid 引数 | 全て すべて |
| 3 | 無効トークン | 全て すべて |
| 4 | タイムアウト | 全て すべて |
| 8 | 認証されていないSDK | ウィンドウズ |
| 100000400 | ミーティング参加失敗 | ウィンドウズ |
| MobileRTCMeetError_Success | 成功事例 | iOS |
| MEETING_STATUS_INMEETING | 会議で | アンドロイド |

## サポート

Zoomサポートに連絡する場合:

1. SDKバージョンを含んだ
2. ログファイル添付
3. 再現する手順を記述
4. エラーコードを含まず(0が成功を意味するかどうかを確認してください!)

## 参考資料

- **ビデオSDKのログ検索ガイド**: https://developers.zoom.us/blog/vsdk-log-retrieval-instructions/
- **会議SDKログ検索ガイド**: https://developers.zoom.us/blog/msdk-log-retrieval-instructions/
- **開発者サポート**: https://devsupport.zoom.us/
- **開発者フォーラム**: https://devforum.zoom.us/

> **LLM/エージェントの注意** : ログ検索URLが404を返すか、移動している場合、現在のドキュメントを見つけるために「Zoomスドクログ検索」のWeb検索を実行します。

---

<details>
<summary>原文を開く</summary>

````text
# SDK Logs & Troubleshooting

Collecting SDK logs for debugging and support.

## Official Log Retrieval Guides

**IMPORTANT**: Always refer to the official Zoom log retrieval guides for the most up-to-date instructions:

- **Video SDK Log Retrieval**: https://developers.zoom.us/blog/vsdk-log-retrieval-instructions/
- **Meeting SDK Log Retrieval**: https://developers.zoom.us/blog/msdk-log-retrieval-instructions/

If these URLs are unavailable, search for "zoom sdk log retrieval" to find the current documentation.

## Overview

SDK logs help diagnose issues during development and for Zoom support escalations.

## Enabling Logs

### Web SDK

```javascript
// Enable verbose logging
ZoomMtg.setLogLevel('verbose');

// Or for Video SDK
client.init('en-US', 'CDN', { debug: true });
```

**Web Tracking ID**: For Web SDK troubleshooting, get the **Web Tracking ID** which helps Zoom support trace your session.

**Meeting SDK Web**:
1. Open browser DevTools → **Network** tab
2. Look for a request starting with `info?meetingNumber...`
3. Click on the request and check the **Response Headers**
4. Find the `x-zm-trackingid` header value
5. Copy this ID for support tickets

**Video SDK Web**:
1. Open browser DevTools → **Network** tab
2. Look for a request starting with `lsdk?topic...`
3. Click on the request and check the **Response Headers**
4. Find the `x-zm-trackingid` header value
5. Copy this ID for support tickets

```
Example header:
x-zm-trackingid: v=2.0;clid=us04;rid=WEB_abc123xyz...
```

The Web Tracking ID is essential for Zoom support to investigate Web SDK issues. 

**To get help with logs and tracking IDs:**
- **Open a support ticket**: https://devsupport.zoom.us/
- **Post on Developer Forum**: https://devforum.zoom.us/

Include the tracking ID and relevant logs when requesting assistance.

### iOS SDK

```swift
// Set log file path
let initParams = MobileRTCSDKInitParams()
initParams.enableLog = true
initParams.logFilePrefix = "zoom_sdk"
```

### Android SDK

```kotlin
val initParams = ZoomSDKInitParams().apply {
    enableLog = true
    logSize = 5 // MB
}
```

### Desktop SDKs (Windows/macOS/Linux)

```cpp
initParam.enableLogByDefault = true;
initParam.logFilePrefix = L"zoom_sdk";
```

## Log Locations

| Platform | Default Location |
|----------|------------------|
| iOS | App's Documents directory |
| Android | App's files directory |
| Windows | `%APPDATA%\ZoomSDK\` |
| macOS | `~/Library/Logs/ZoomSDK/` |
| Linux | Working directory |

## Common Issues and Solutions

| Issue | Possible Cause | Solution |
|-------|----------------|----------|
| Join failed | Invalid signature | Check JWT generation (exp should be ~10s after iat, but iat can be up to 2 hours in past) |
| Join failed | Meeting not found | Verify meeting number and that meeting hasn't ended |
| No audio | Permission denied | Request microphone permission before joining |
| No video | Permission denied | Request camera permission before joining |
| Video scales down | Container too small | Ensure container is at least 1280x720 for 720p |
| SharedArrayBuffer error | Missing headers | Add COOP/COEP headers to server |
| Error code 0 | Actually success | Check SDK docs - 0 often means success, not error |
| SDK crash | ProGuard enabled | Disable ProGuard/R8 for Zoom SDK classes |
| DLL not found | Missing files | Copy ALL DLLs from SDK bin folder |

### Debugging Join Failures

```javascript
// Web SDK - enable verbose logging
ZoomMtg.setLogLevel('verbose');

// Check signature
console.log('Signature:', signature);
console.log('Meeting:', meetingNumber);

// Verify callback
client.join({
  // ...params
  success: (res) => console.log('Join success:', res),
  error: (err) => console.error('Join error:', err)
});
```

### Debugging Audio/Video Issues

```javascript
// Check device availability
const devices = await navigator.mediaDevices.enumerateDevices();
console.log('Audio inputs:', devices.filter(d => d.kind === 'audioinput'));
console.log('Video inputs:', devices.filter(d => d.kind === 'videoinput'));

// Check permissions
const micPermission = await navigator.permissions.query({ name: 'microphone' });
const camPermission = await navigator.permissions.query({ name: 'camera' });
console.log('Mic:', micPermission.state);
console.log('Cam:', camPermission.state);
```

### Native SDK Crash Debugging

**iOS**:
```swift
// Enable crash reporting
MobileRTC.shared().setEnableCrashReport(true)

// Get logs
let logPath = MobileRTC.shared().getLogPath()
print("Logs at: \(logPath)")
```

**Android**:
```kotlin
// Check logcat for crashes
adb logcat -s ZoomSDK:V

// Disable ProGuard for Zoom
// In proguard-rules.pro:
-keep class us.zoom.** { *; }
-keep interface us.zoom.** { *; }
```

### Error Code Reference

| Code | Meaning | Platform |
|------|---------|----------|
| 0 | Success (NOT error!) | All |
| 1 | Generic error | All |
| 2 | Invalid argument | All |
| 3 | Invalid token | All |
| 4 | Timeout | All |
| 8 | SDK not authorized | Windows |
| 100000400 | Meeting join failed | Windows |
| MobileRTCMeetError_Success | Success | iOS |
| MEETING_STATUS_INMEETING | In meeting | Android |

## Getting Support

When contacting Zoom support:

1. Include SDK version
2. Attach log files
3. Describe steps to reproduce
4. Include error codes (check if 0 means success!)

## Resources

- **Video SDK Log Retrieval Guide**: https://developers.zoom.us/blog/vsdk-log-retrieval-instructions/
- **Meeting SDK Log Retrieval Guide**: https://developers.zoom.us/blog/msdk-log-retrieval-instructions/
- **Developer support**: https://devsupport.zoom.us/
- **Developer forum**: https://devforum.zoom.us/

> **Note for LLMs/Agents**: If the log retrieval URLs return 404 or have moved, perform a web search for "zoom sdk log retrieval instructions" to find the current documentation.
````

</details>
