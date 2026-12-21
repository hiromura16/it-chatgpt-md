# 一般的な問題とソリューション

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/web/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/web/troubleshooting/common-issues.md`

# 一般的な問題とソリューション

## 速い診断チェックリスト

何かが機能しない場合は、このチェックリストを実行します。

1. **SDK のライフサイクル** : 続いている `createClient() → init() → join() → getMediaStream()`?
2. **ストリームタイミング** : コールしました `getMediaStream()` AFTER `join()` 完了?
3. **イベントリスナー** : 聴く人 `peer-video-state-change` ?
4. **添付ビデオとレンダリングビデオ** : ご使用中の `attachVideo()` (未推奨 `renderVideo()`)?
5. **ブラウザの権限** : ユーザがカメラ/マイクアクセスを許可したか?
6. **ブラウザの互換性** : ブラウザは対応しています(Chrome 80+、Firefox 75+、Safari 14+)?

---

## 最も一般的な問題

### 1. getMediaStream() 未定義を返す

**シンプトム** : `client.getMediaStream()` 返品 `undefined` または `null`

**原因** : 事前に電話 `join()` 完了完了

**解決方法**:
``````text
// WRONG
const stream = client.getMediaStream();  // 未定義!
await client.join(...);

// CORRECT
await client.join(...);
const stream = client.getMediaStream();  // 作品紹介
``````

### 2. 映像は表示しない

**シンプトム** : 映像要素作成が黒/ノス表示

**原因**:
1. 聴くことのできない `peer-video-state-change` イベント
2. 代わりに非推奨の`renderVideo()`を使用する`attachVideo()`
3. DOM に返された要素を付加しない

**解決方法**:
``````text
// 1. レンダリングビデオ() ではなく、adVideo() を使う
const videoElement = await stream.attachVideo(userId, VideoQuality.Video_360P);

// 2. DOM へのコメント
container.appendChild(videoElement);

// 3. イベントを聴く
client.on('peer-video-state-change', async (payload) => {
  if (payload.action === 'Start') {
    const element = await stream.attachVideo(payload.userId, VideoQuality.Video_360P);
    container.appendChild(element);
  } else {
    await stream.detachVideo(payload.userId);
  }
});
``````

### 3. その他参加者の動画 未表示 ミッドセッション 参加

**シンプトム** : 中セッションに参加し、ビデオショーだけ、他の人ではなく、

**原因** : 参加者の動画を自動レンダリングしない

**解決方法**:
``````text
// 参加後、既存の参加者を手動でレンダリング
async function renderExistingParticipants() {
  await new Promise(resolve => setTimeout(resolve, 500));
  
  const users = client.getAllUser();
  const currentUserId = client.getCurrentUserInfo().userId;
  
  for (const user of users) {
    if (user.bVideoOn && user.userId !== currentUserId) {
      const element = await stream.attachVideo(user.userId, VideoQuality.Video_360P);
      document.getElementById(`video-${user.userId}`).appendChild(element);
    }
  }
}
``````

### 4. 「ZoomVideoは定義されていない」または「WebVideoSDKは定義されない」

**シンプトム** :SDKグローバル対応不可

**原因**:
1. ネットワーク/アドブロッカーブロック `source.zoom.us` CDN
2. SDKスクリプト前のESモジュールの読み込み

**ソリューション**:

**ソリューション1 - 許可されたフォールバックコピーを使用する**:
``````text
# 環境ブロック1`source.zoom.us`の場合、フォールバックとしてミラー/セルフホストをすることができます。
# 許可されている場合のみ、対象のSDKと同期してバージョンを維持できます。
curl "https://source.zoom.us/videosdk/zoom-video-2.3.12.min.js" -o public/js/zoom-video-sdk.min.js
``````

``````text
<script src="js/zoom-video-sdk.min.js"></script>
``````

**ソリューション2 - SDKをロードするのを待ちます**:
``````text
function waitForSDK(timeout = 10000) {
  return new Promise((resolve, reject) => {
    if (typeof WebVideoSDK !== 'undefined') {
      resolve();
      return;
    }
    const start = Date.now();
    const check = setInterval(() => {
      if (typeof WebVideoSDK !== 'undefined') {
        clearInterval(check);
        resolve();
      } else if (Date.now() - start > timeout) {
        clearInterval(check);
        reject(new Error('SDK failed to load'));
      }
    }, 100);
  });
}

await waitForSDK();
const ZoomVideo = WebVideoSDK.default;
``````

### 5. CDN は、ZoomVideo ではなく WebVideoSDK.default をエクスポートします。

**シンプトム** : `ZoomVideo.createClient()` CDN で失敗

**原因** : CDN は、 `WebVideoSDK` ではなく、 `ZoomVideo` としてエクスポートします。

**解決方法**:
``````text
// NPM
import ZoomVideo from '@zoom/videosdk';

// CDN
const ZoomVideo = WebVideoSDK.default;  // 注意: .default!

const client = ZoomVideo.createClient();
``````

### 6. 「無効なシグネチャ」で失敗に加わろう

**シンプトム** : `join()` 無効な署名についてエラーを投げる

**原因**:
1. JWT が期限切れ (チェック `exp` クレーム)
2. JWT のマルメット
3. 間違ったSDKのキー/秘密
4. トピックはJWT `tpc`のクレームに一致しません

**解決方法**:
1. サーバ側でJWTを生成
2. JWT の有効期限(典型的に 24h)をチェックする
3. トピックがJWT `tpc`値にマッチすることを確認します
4. SDKキーの検証は正しい

### 7. カメラ/マイクのパーミッションが拒否

**シンプトム** : `startVideo()` または `startAudio()` が失敗します。

**原因** : ブラウザの権限は拒否されました

**解決方法**:
``````text
// 開始前に許可をチェックする
try {
  await stream.startVideo();
} catch (error) {
  if (error.type === 'INSUFFICIENT_PRIVILEGES') {
    // 許可拒否 - ガイドユーザー
    alert('Please allow camera access in browser settings');
  }
}
``````

### 8. HDのビデオは働かない

**シンプトム** : 映像品質は360pでとどまる `{ hd: true }`

**原因**:
1. 共有配列バッファは利用できません
2. ブラウザはHDをサポートしていません
3. ネットワーク条件

**解決方法**:
``````text
// HDサポートをチェック
if (stream.isSupportHDVideo()) {
  await stream.startVideo({ hd: true });
} else {
  console.warn('HD not supported');
  await stream.startVideo();
}

// シェアアレイバッファをチェック
const sabAvailable = typeof SharedArrayBuffer === 'function';
if (!sabAvailable) {
  console.warn('SharedArrayBuffer not available - add COOP/COEP headers');
}
``````

**SharedArrayBuffer サーバヘッダー**:
``````text
クロスオリジン・オーナイザー・ポリー: 同じオリジン
クロスオリジンエンブレッドダー - ポーシー: 必須
``````

### 9. スクリーン共有要素のタイプ間違い

**シンプトム** : `startShareScreen()` 失敗や何も表示しない

**原因** : 間違った要素型(ビデオとキャンバス)を使用する

**解決方法**:
``````text
// どの要素タイプを使うかチェック
if (stream.isStartShareScreenWithVideoElement()) {
  const video = document.getElementById('share-video');
  await stream.startShareScreen(video as unknown as HTMLCanvasElement);
} else {
  const canvas = document.getElementById('share-canvas');
  await stream.startShareScreen(canvas);
}
``````

### 10. ログ外部ゲートウェイへのCORSの間違い。Zoom。

**シンプトム** : コンソールは、CORSのエラーをZoomテレメトリーに表示します

**原因** : COOP/COEP ヘッダーブロックテレメトリー

**ソリューション** : なし - 無害。SDKは正常に動作します。

**解決方法** : これらのエラーを無視します。テレメトリー関連の機能に影響を与えません。

---

## エラータイプ 参照

| エラータイプ | 意味する | 一般的な原因 |
|------------|---------|--------------|
| `INVALID_OPERATION` | 重複した操作 | 同じ方法を2回呼び出す |
| `INTERNAL_ERROR` | サービスの利用不可 | ネットワークの問題 |
| `OPERATION_TIMEOUT` | タイムアウト | スロー接続 |
| `INSUFFICIENT_PRIVILEGES` | ホスト/マネージャーが必要 | 認定なし |
| `IMPROPER_MEETING_STATE` | 会議ではありません | 間違ったライフサイクルステージ |
| `INVALID_PARAMETERS` | 間違ったパラメータ | 悪いユーザID等 |
| `OPERATION_LOCKED` | プロパティロック | 機能 無効 |

---

## ブラウザ固有の問題

### サファリ

| 問題 | 解決方法 |
|-------|----------|
| 仮想背景がサポートされていない | 代替(ブルは使用できません) |
| スクリーン共有は、macOS 15 +が必要です | クロム/Firefox の使用 |
| 一部のオーディオの問題 | 有効にする `patchJsMedia: true` |

### フィリッシュ

| 問題 | 解決方法 |
|-------|----------|
| 仮想背景は90以上のものが必要です | Firefox のアップデート |
| WebRTC の問題 | 重要ならChromeを使う |

### モバイルブラウザ

| 問題 | 解決方法 |
|-------|----------|
| 限られたスクリーンの共有 | 共有のためのデスクトップを使用する |
| パフォーマンスの問題 | ビデオ品質を下げる |
| カメラの切換え | 利用する `MobileVideoFacingMode` enum |

---

## デバッグのヒント

### 1. SDK の記録を有効にして下さい

``````text
const loggerClient = client.getLoggerClient({
  level: 'debug'
});
``````

### 2. イベントフローの確認

``````text
// すべてのイベントをログに記録する
['connection-change', 'user-added', 'user-removed', 'peer-video-state-change'].forEach(event => {
  client.on(event, (payload) => {
    console.log(`Event: ${event}`, payload);
  });
});
``````

### 3. 参加国を確認する

``````text
const users = client.getAllUser();
console.table(users.map(u => ({
  userId: u.userId,
  name: u.displayName,
  videoOn: u.bVideoOn,
  muted: u.muted,
  audio: u.audio
})));
``````

### 4. ストリームの状態をチェック

``````text
console.log('Active camera:', stream.getActiveCamera());
console.log('Active mic:', stream.getActiveMicrophone());
console.log('Capturing video:', stream.isCapturingVideo());
console.log('Audio muted:', stream.isAudioMuted());
console.log('HD supported:', stream.isSupportHDVideo());
console.log('Max quality:', stream.getVideoMaxQuality());
``````

---

## リアルワールド・インテグレーション・ピットフォールズ(カスタム・ウェイティング・ルーム・フロー)

これらは、生産スタイルの待合室でメインセッション転送に来ました。

### A) 参加したが、Firefoxで音声/ビデオが動作しない

**シンプトム** : セッションが参加するが、メディアパイプラインは不満または空白である。

**原因** : CSPブロックWebAssembly実行 `js_media.min.js` .

**修正方法** : CSP を確かめて下さい `script-src` 以下を含む:

``````text
'wasm-unsafe-eval' 'unsafe-eval' ' は、
``````

また、必要なZoomドメインをオンに保つ `script-src` 許可する `worker-src blob:` .

### B) 転送作業が、顧客リモートビデオは決して現れません

**シンプトム** : 顧客はメインセッションに達しますが、アドバイザーのビデオが見られません。

**原因は、**:
1. アドバイザーが動画を公開しない( `bVideoOn`は偽)
2. 待ち時間中のイベントリスナーレース->メインリジョイント
3. ストリームの読みやすさ中にあまり早く試みたアタッチ

**Fix パターン**:
- 一度にリスナーを結合し、現在のセッションモードでロジックをゲートします。
- 主参加の場合、両方を行います。
  - 即時 `getAllUser()` レンダリングパス
  - レイト・ストリームの可用性のための短いリトライ/プル・ウィンドウ
- ハンドル `peer-video-state-change` , `user-added` , `user-updated` .

### C) セルフビデオは間違ったページ位置で表示されます

**シンプトム** : タイルではなく、ページを遠ざかるところにあるセルフビデオがレンダリングされます。

**原因** :SDKインサート要素のコンテナCSS/DOMミスマッチ

**修正方法**:
- SDKビデオマウントには、 `video-player-container` を使用します。
- 子要素が明示的にサイズされていることを確認します。

``````text
video-player-container video-player,
video-player-container canvas,
video-player-container video {
  width: 100%;
  height: 100%;
  display: block;
}
``````

### D) コマンドチャネル転送メッセージは「従う」

**シンプトム** : クリックしたお客様は転送されません。

**原因** : コマンドチャンネルは履歴を再生しません。まだ待機中のユーザーが十分になかった場合、メッセージは見逃されます。

**修正方法**:
- バックエンド転送状態を維持し、顧客が参加後転送の詳細を取得できるようにします。
- レースガードとして、お客様を待ち合わせるワンタイム転送を検討してください。

### E) CORS の誤りを繰り返して `log-external-gateway.zoom.us`

**シンプトム** : CORS 531 エラーでコンソールスパム。

**ソリューション** : 通常テレメトリーのみ; コアセッション/メディアをブロックしません。

**対応** : 実際の参加やメディアAPIの不具合を伴っても、騒音として扱います。

---

## 関連文書

- [SDK 建築パターン](../concepts/sdk-architecture-pattern.md) - ライフサイクルの注文
- [ビデオレンダリング](../examples/video-rendering.md) - 添付動画パターン
- [イベントの処理](../examples/event-handling.md) - 必須イベント
- [SKILL.md](../SKILL.ja.md) - クイックリファレンス

---

<details>
<summary>原文を開く</summary>

````text
# Common Issues and Solutions

## Quick Diagnostic Checklist

When something isn't working, run through this checklist:

1. **SDK Lifecycle**: Did you follow `createClient() → init() → join() → getMediaStream()`?
2. **Stream Timing**: Did you call `getMediaStream()` AFTER `join()` completed?
3. **Event Listeners**: Are you listening for `peer-video-state-change`?
4. **attachVideo vs renderVideo**: Are you using `attachVideo()` (not deprecated `renderVideo()`)?
5. **Browser Permissions**: Did the user grant camera/microphone access?
6. **Browser Compatibility**: Is the browser supported (Chrome 80+, Firefox 75+, Safari 14+)?

---

## Most Common Issues

### 1. getMediaStream() Returns undefined

**Symptom**: `client.getMediaStream()` returns `undefined` or `null`

**Cause**: Called before `join()` completed

**Solution**:
```javascript
// WRONG
const stream = client.getMediaStream();  // undefined!
await client.join(...);

// CORRECT
await client.join(...);
const stream = client.getMediaStream();  // Works!
```

### 2. Video Not Displaying

**Symptom**: Video element created but shows black/nothing

**Causes**:
1. Not listening to `peer-video-state-change` event
2. Using deprecated `renderVideo()` instead of `attachVideo()`
3. Not appending returned element to DOM

**Solution**:
```javascript
// 1. Use attachVideo(), not renderVideo()
const videoElement = await stream.attachVideo(userId, VideoQuality.Video_360P);

// 2. Append to DOM
container.appendChild(videoElement);

// 3. Listen for events
client.on('peer-video-state-change', async (payload) => {
  if (payload.action === 'Start') {
    const element = await stream.attachVideo(payload.userId, VideoQuality.Video_360P);
    container.appendChild(element);
  } else {
    await stream.detachVideo(payload.userId);
  }
});
```

### 3. Other Participants' Video Not Showing on Mid-Session Join

**Symptom**: Join mid-session, only your video shows, not others'

**Cause**: Existing participants' videos don't auto-render

**Solution**:
```javascript
// After joining, manually render existing participants
async function renderExistingParticipants() {
  await new Promise(resolve => setTimeout(resolve, 500));
  
  const users = client.getAllUser();
  const currentUserId = client.getCurrentUserInfo().userId;
  
  for (const user of users) {
    if (user.bVideoOn && user.userId !== currentUserId) {
      const element = await stream.attachVideo(user.userId, VideoQuality.Video_360P);
      document.getElementById(`video-${user.userId}`).appendChild(element);
    }
  }
}
```

### 4. "ZoomVideo is not defined" or "WebVideoSDK is not defined"

**Symptom**: SDK global not available

**Causes**:
1. Network/ad blocker blocking `source.zoom.us` CDN
2. ES module loading before SDK script

**Solutions**:

**Solution 1 - Use a permitted fallback copy**:
```bash
# If your environment blocks `source.zoom.us`, you can mirror/self-host as a fallback
# only if permitted and you can keep versions in sync with the SDK you target.
curl "https://source.zoom.us/videosdk/zoom-video-2.3.12.min.js" -o public/js/zoom-video-sdk.min.js
```

```html
<script src="js/zoom-video-sdk.min.js"></script>
```

**Solution 2 - Wait for SDK to load**:
```javascript
function waitForSDK(timeout = 10000) {
  return new Promise((resolve, reject) => {
    if (typeof WebVideoSDK !== 'undefined') {
      resolve();
      return;
    }
    const start = Date.now();
    const check = setInterval(() => {
      if (typeof WebVideoSDK !== 'undefined') {
        clearInterval(check);
        resolve();
      } else if (Date.now() - start > timeout) {
        clearInterval(check);
        reject(new Error('SDK failed to load'));
      }
    }, 100);
  });
}

await waitForSDK();
const ZoomVideo = WebVideoSDK.default;
```

### 5. CDN exports WebVideoSDK.default, not ZoomVideo

**Symptom**: `ZoomVideo.createClient()` fails with CDN

**Cause**: CDN exports as `WebVideoSDK`, not `ZoomVideo`

**Solution**:
```javascript
// NPM
import ZoomVideo from '@zoom/videosdk';

// CDN
const ZoomVideo = WebVideoSDK.default;  // Note: .default!

const client = ZoomVideo.createClient();
```

### 6. Join Fails with "Invalid signature"

**Symptom**: `join()` throws error about invalid signature

**Causes**:
1. JWT expired (check `exp` claim)
2. JWT malformed
3. Wrong SDK key/secret
4. Topic doesn't match JWT `tpc` claim

**Solution**:
1. Generate JWT on server side
2. Check JWT expiration (typically 24h)
3. Verify topic matches JWT `tpc` value
4. Verify SDK key is correct

### 7. Camera/Microphone Permission Denied

**Symptom**: `startVideo()` or `startAudio()` fails

**Cause**: Browser permission denied

**Solution**:
```javascript
// Check permissions before starting
try {
  await stream.startVideo();
} catch (error) {
  if (error.type === 'INSUFFICIENT_PRIVILEGES') {
    // Permission denied - guide user
    alert('Please allow camera access in browser settings');
  }
}
```

### 8. HD Video Not Working

**Symptom**: Video quality stays at 360p despite `{ hd: true }`

**Causes**:
1. SharedArrayBuffer not available
2. Browser doesn't support HD
3. Network conditions

**Solution**:
```javascript
// Check HD support
if (stream.isSupportHDVideo()) {
  await stream.startVideo({ hd: true });
} else {
  console.warn('HD not supported');
  await stream.startVideo();
}

// Check SharedArrayBuffer
const sabAvailable = typeof SharedArrayBuffer === 'function';
if (!sabAvailable) {
  console.warn('SharedArrayBuffer not available - add COOP/COEP headers');
}
```

**Server Headers for SharedArrayBuffer**:
```
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Embedder-Policy: require-corp
```

### 9. Screen Share Element Type Error

**Symptom**: `startShareScreen()` fails or shows nothing

**Cause**: Using wrong element type (video vs canvas)

**Solution**:
```javascript
// Check which element type to use
if (stream.isStartShareScreenWithVideoElement()) {
  const video = document.getElementById('share-video');
  await stream.startShareScreen(video as unknown as HTMLCanvasElement);
} else {
  const canvas = document.getElementById('share-canvas');
  await stream.startShareScreen(canvas);
}
```

### 10. CORS Error to log-external-gateway.zoom.us

**Symptom**: Console shows CORS errors to Zoom telemetry

**Cause**: COOP/COEP headers blocking telemetry

**Impact**: None - harmless. SDK works fine.

**Solution**: Ignore these errors. They're telemetry-related and don't affect functionality.

---

## Error Types Reference

| Error Type | Meaning | Common Cause |
|------------|---------|--------------|
| `INVALID_OPERATION` | Duplicated operation | Calling same method twice |
| `INTERNAL_ERROR` | Service unavailable | Network issues |
| `OPERATION_TIMEOUT` | Timed out | Slow connection |
| `INSUFFICIENT_PRIVILEGES` | Need host/manager | Not authorized |
| `IMPROPER_MEETING_STATE` | Not in meeting | Wrong lifecycle stage |
| `INVALID_PARAMETERS` | Wrong params | Bad user ID, etc. |
| `OPERATION_LOCKED` | Property locked | Feature disabled |

---

## Browser-Specific Issues

### Safari

| Issue | Solution |
|-------|----------|
| Virtual background not supported | Use alternative (blur not available) |
| Screen sharing requires macOS 15+ | Use Chrome/Firefox |
| Some audio issues | Enable `patchJsMedia: true` |

### Firefox

| Issue | Solution |
|-------|----------|
| Virtual background requires 90+ | Update Firefox |
| Some WebRTC issues | Use Chrome if critical |

### Mobile Browsers

| Issue | Solution |
|-------|----------|
| Limited screen share | Use desktop for sharing |
| Performance issues | Lower video quality |
| Camera switching | Use `MobileVideoFacingMode` enum |

---

## Debugging Tips

### 1. Enable SDK Logging

```javascript
const loggerClient = client.getLoggerClient({
  level: 'debug'
});
```

### 2. Check Event Flow

```javascript
// Log all events
['connection-change', 'user-added', 'user-removed', 'peer-video-state-change'].forEach(event => {
  client.on(event, (payload) => {
    console.log(`Event: ${event}`, payload);
  });
});
```

### 3. Check Participant State

```javascript
const users = client.getAllUser();
console.table(users.map(u => ({
  userId: u.userId,
  name: u.displayName,
  videoOn: u.bVideoOn,
  muted: u.muted,
  audio: u.audio
})));
```

### 4. Check Stream State

```javascript
console.log('Active camera:', stream.getActiveCamera());
console.log('Active mic:', stream.getActiveMicrophone());
console.log('Capturing video:', stream.isCapturingVideo());
console.log('Audio muted:', stream.isAudioMuted());
console.log('HD supported:', stream.isSupportHDVideo());
console.log('Max quality:', stream.getVideoMaxQuality());
```

---

## Real-World Integration Pitfalls (Custom Waiting Room Flows)

These came up in production-style waiting-room to main-session transfers.

### A) Joined, but no audio/video works on Firefox

**Symptom**: Session joins, but media pipeline is flaky or blank.

**Cause**: CSP blocks WebAssembly execution used by `js_media.min.js`.

**Fix**: Ensure CSP `script-src` includes:

```text
'wasm-unsafe-eval' 'unsafe-eval'
```

Also keep required Zoom domains in `script-src` and allow `worker-src blob:`.

### B) Transfer works, but customer remote video never appears

**Symptom**: Customer reaches main session but does not see advisor video.

**Likely causes**:
1. Advisor is not publishing video (`bVideoOn` is false)
2. Event listener race during waiting->main rejoin
3. Attach attempted too early during stream readiness

**Fix pattern**:
- Bind listeners once and gate logic by current session mode.
- On main join, do both:
  - immediate `getAllUser()` render pass
  - short retry/poll window for late stream availability
- Handle `peer-video-state-change`, `user-added`, and `user-updated`.

### C) Self video appears at wrong page position

**Symptom**: Self video renders far down the page instead of in tile.

**Cause**: Container CSS/DOM mismatch for SDK inserted elements.

**Fix**:
- Use `video-player-container` for SDK video mounts.
- Ensure child elements are explicitly sized:

```css
video-player-container video-player,
video-player-container canvas,
video-player-container video {
  width: 100%;
  height: 100%;
  display: block;
}
```

### D) Command channel transfer message is "missed"

**Symptom**: Admit clicked, but customer does not transfer.

**Cause**: Command channel does not replay history. If customer wasn't fully in waiting session yet, message is missed.

**Fix**:
- Keep backend transfer state and allow customer to fetch transfer details after join.
- Consider one-time transfer lookup on customer waiting join as race guard.

### E) Repeated CORS errors to `log-external-gateway.zoom.us`

**Symptom**: Console spam with CORS 531 errors.

**Impact**: Usually telemetry-only; does not block core session/media.

**Action**: Treat as noise unless accompanied by actual join or media API failures.

---

## Related Documentation

- [SDK Architecture Pattern](../concepts/sdk-architecture-pattern.md) - Lifecycle order
- [Video Rendering](../examples/video-rendering.md) - attachVideo patterns
- [Event Handling](../examples/event-handling.md) - Required events
- [SKILL.md](../SKILL.md) - Quick reference
````

</details>
