# Zoom会議SDK Web対応ブラウザ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/web/concepts/browser-support.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/web/concepts/browser-support.md`

# Zoom会議SDK Web対応ブラウザ

Zoom会議SDKは、現在のリリースの**2つのバージョン**以内にブラウザをサポートしています。このドキュメントでは、ブラウザによる機能のサポートが提供されます。

## 機能サポート マトリックス

| 機能 | クロム染料 | フィリッシュ | サファリ | エッジ | iOS/iPadOS | アンドロイド |
|---------|--------|---------|--------|------|------------|---------|
| **映像ビデオ** |
| 720p ビデオ(受取) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 720p ビデオ (送ります) | ✅¹ | ✅¹ | ✅¹ | ✅¹ | ✅¹ | ✅¹ |
| 1080p(ウェビナー参加者) | ✅¹ | ✅¹ | ✅¹ | ✅¹ | ✅¹ | ✅¹ |
| ギャラリービュー (25 ビデオ) | ✅ | ✅ | ✅² | ✅ | ✅ | ✅ |
| バーチャルの背景 | ✅ | ✅ | ❌ | ✅ | ❌ | ❌ |
| WebRTC動画 | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ |
| **オーディオ** |
| 音声(受取) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| オーディオ(送信) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 背景ノイズ抑制 | ✅¹ | ✅¹ | ✅¹ | ✅¹ | ✅¹ | ✅¹ |
| タブオーディオを共有する | ✅¹ | ❌ | ❌ | ✅¹ | ❌ | ❌ |
| コールイン(PSTN) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| コールアウト(PSTN) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| **スクリーン共有** |
| スクリーンシェア(受取) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| スクリーン共有(送信) | ✅ | ✅ | ✅³ | ✅ | ❌ | ❌ |
| リモートコントロール(give) | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ |
| リモートコントロール | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| **会議の特徴** |
| ブレイクアウトルーム | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 待合室 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| チャット | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| チャット - ファイルを送信する | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| クラウド録画 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 閉鎖したキャプション | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| ライブトランスクリプション | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| ライブ翻訳 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| RTMPライブストリーミング | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| ウェビナーQ&A | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| **ホワイトボード** |
| ホワイトボード(ビュー) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| ホワイトボード(編集) | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ |
| **詳しくはこちら** |
| 滞在する Awake(コンポーネントビュー) | ✅⁴ | ❌ | ✅⁴ | ✅⁴ | ❌ | ❌ |
| 暗号化(TLS1.2+AES-GCM) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| エンドツーエンド暗号化(E2EE) | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

### フットノート

1. **共有配列バッファが必要です** - COOP/COEP ヘッダを有効にする必要があります。 [sharedarraybuffer.md](sharedarraybuffer.md) を参照してください。
2. **サファリギャラリービュー** - Safari 17.0 +、macOS Sonoma、SDK v2.18.0+ が必要です。
3. **Safari Screen シェア** - コンポーネントビューがサポートされています。クライアントビューは、macOS 14 Sonoma +でSafari 17 +が必要です。
4. **ステイ・アワケ** - クロム116 +、エッジ90 +、サファリ16.4 +。 使用 [WakeLock API の使い方](https://developer.mozilla.org/en-US/docs/Web/API/WakeLock) .

## バージョンサポートポリシー

Zoomは、現在のブラウザバージョンと2つの以前のバージョンをサポートしています。

| 現在のバージョンが | 対応バージョン |
|-----------------------|-------------------|
| クロム 140 | 138, 139, 140 |
| Firefoxの130 | 128, 129, 130 |
| サファリ 18 | 16, 17, 18 |
| エッジ130 | 128, 129, 130 |

## モバイルとタブレットブラウザのサポート

### iOSとiPadOSの

iOS/iPadOS のすべてのブラウザは、同じ WebKit エンジン (iOS 上での Chrome と Firefox を含む) を使用します。機能は、ブラウザバージョンではなく、**iOS版** によって決定されます。

| iOS版 | 主な機能 |
|-------------|------------------|
| iOS 15.2以降 | 共有アレイバッファのサポート |
| iOS 16.4+ | 720p 風景モード、WakeLock |
| iOS 17 + | WebRTC のパフォーマンス向上 |

### アンドロイド

ほとんどのAndroidブラウザはChromiumベースです。機能は**Android OSバージョン**と**クロム版**に依存します。

| アンドロイド版 | 補足 |
|-----------------|-------|
| アンドロイド 10+ | 完全なサポート |
| クロム 112+ | 720p の風景モード |

**重要** : Android Firefox はサポートされていません (GeckoView エンジンを使用)。

### サムスンインターネット

サムスンインターネットは、その次の [独自のバージョンアップスキーム](https://en.wikipedia.org/wiki/Samsung_Internet#History) クロムベース:

| サムスンインターネット | クロムベース |
|------------------|---------------|
| 20.0 | クロム106 |
| 21.0 | クロム 111 |
| 22.0 | クロム 118 |

### タブレット

| デバイスの種類 | ブラウザのサポート |
|-------------|-----------------|
| iPad | iOS Safariと同じ |
| Androidタブレット | Androidブラウザと同じ |
| マイクロソフトの表面 | Windowsデスクトップブラウザと同じ |
| クロームブック | クロム デスクトップと同じ |

## WebRTC サポート情報

WebRTC のビデオは、次の機能をサポートしています。

- **クロム染料** : Windows、macOS、Android、iOS、ChromeOS
- **エッジ** : ウィンドウズ
- **サファリ** : macOS、iOS(WebKitベースのブラウザ)

一部のAndroidデバイスモデルは、ハードウェアのバリエーションにより特定の制限があります。

## コンテンツセキュリティポリシー(CSP)

コンテンツセキュリティポリシーヘッダーを使用する場合は、Zoom SDK を許可するように設定します。

``````text
コンテンツセキュリティポリシー: 
  デフォルト src 'self';
  ベース・リウ「自分」;
  ワーカー・スラク・ブロブ:;
  style-src 'self' 'unsafe-inline'; は、
  script-src 'self' 'unsafe-inline' 'unsafe-eval' https://zoom.us *.zoom.us dmogdx0jrul3u.cloudfront.net blob:;
  接続スルー「セルフ」 https://zoom.us https://*.zoom.us ws://*.zoom.us;
  img-src 'self' https:; と
  メディア src 'self' https:;
  フォント・スルーの「セルフ」 https:;
``````

### CSP エラー: WebAssembly.instantiate()

このエラーが表示された場合:

``````text
CompileError: WebAssembly.instantiate(): コンパイルに再利用...
``````

`'unsafe-eval'` または `'wasm-unsafe-eval'` を `script-src` ディレクティブに追加します。

## 既知の制限

### すべてのブラウザ
- **E2EE はサポートしていません** 任意のWebブラウザで
- **リモートコントロールできない** (ブラウザはサポートしていません)

### サファリ
- 仮想背景サポートなし
- macOS SonomaでSafari 17+に制限されている画面共有(送信)
- タブオーディオ共有なし

### フィリッシュ
- WebRTC動画なし(異なる実装を使用)
- タブオーディオ共有なし
- ノーステイ・アウェイクの特徴

### モバイル(iOS/Android)
- 画面共有送信なし
- 仮想背景がない
- ホワイトボード編集なし
- ノーステイ・アウェイクの特徴
- リモートコントロールなし

## ブラウザの互換性をチェックする

### 申請書の提出

``````text
// クライアントビュー
const requirements = ZoomMtg.checkSystemRequirements();
console.log('Browser compatible:', requirements.browserInfo);

// コンポーネントビュー
const requirements = client.checkSystemRequirements();
console.log('Video supported:', requirements.video);
console.log('Audio supported:', requirements.audio);
console.log('Screen share supported:', requirements.screen);
``````

### 機能検出

``````text
// チェック SharedArrayBuffer HD機能用
const hasHD = typeof SharedArrayBuffer === 'function';

// 画面キャプチャサポートをチェック
const hasScreenShare = navigator.mediaDevices && 
                       typeof navigator.mediaDevices.getDisplayMedia === 'function';

// WebRTC のサポート
const hasWebRTC = !!(window.RTCPeerConnection || 
                     window.webkitRTCPeerConnection || 
                     window.mozRTCPeerConnection);

// WakeLockサポート(Stay Awake)をチェック
const hasWakeLock = 'wakeLock' in navigator;
``````

## おすすめ商品

### 最大互換性
1. デスクトップでChromeまたはEdgeを使用する
2. 共有ArrayBufferヘッダーをHD機能に有効化
3. iOS Safariでモバイルユーザーをテスト
4. 支持されていない機能のためのフォールバックメッセージングを提供

### バーチャルの背景のため
- クロム、端、またはFirefox(デスクトップのみ)
- SharedArrayBufferが有効になっていることを確認してください
- Safari のユーザーは、この機能がインストールされていない

### スクリーン共有のため
- デスクトップブラウザのみ
- Safari ユーザーは、クライアントビューの MacOS ソノマ + Safari 17 + が必要です
- コンポーネント ビューは、以前のバージョンでSafariで動作します

## オフィシャル・リソース

- [Zoomウェブクライアント機能](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0064261)
- [Zoomプラットフォームの比較](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0065520)

---

<details>
<summary>原文を開く</summary>

````text
# Browser Support for Zoom Meeting SDK Web

The Zoom Meeting SDK for Web supports browsers within **two versions** of their current release. This document details feature support by browser.

## Feature Support Matrix

| Feature | Chrome | Firefox | Safari | Edge | iOS/iPadOS | Android |
|---------|--------|---------|--------|------|------------|---------|
| **Video** |
| 720p Video (receive) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 720p Video (send) | ✅¹ | ✅¹ | ✅¹ | ✅¹ | ✅¹ | ✅¹ |
| 1080p (webinar attendees) | ✅¹ | ✅¹ | ✅¹ | ✅¹ | ✅¹ | ✅¹ |
| Gallery View (25 videos) | ✅ | ✅ | ✅² | ✅ | ✅ | ✅ |
| Virtual Background | ✅ | ✅ | ❌ | ✅ | ❌ | ❌ |
| WebRTC Video | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ |
| **Audio** |
| Audio (receive) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Audio (send) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Background Noise Suppression | ✅¹ | ✅¹ | ✅¹ | ✅¹ | ✅¹ | ✅¹ |
| Share Tab Audio | ✅¹ | ❌ | ❌ | ✅¹ | ❌ | ❌ |
| Call In (PSTN) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Call Out (PSTN) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Screen Sharing** |
| Screen Share (receive) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Screen Share (send) | ✅ | ✅ | ✅³ | ✅ | ❌ | ❌ |
| Remote Control (give) | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ |
| Be Remote Controlled | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| **Meeting Features** |
| Breakout Rooms | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Waiting Room | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| In-Meeting Chat | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Chat - Send File | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Cloud Recording | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Closed Captioning | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Live Transcription | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Live Translation | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| RTMP Live Streaming | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Webinar Q&A | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Whiteboard** |
| Whiteboard (view) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Whiteboard (edit) | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ |
| **Other** |
| Stay Awake (Component View) | ✅⁴ | ❌ | ✅⁴ | ✅⁴ | ❌ | ❌ |
| Encryption (TLS 1.2 + AES-GCM) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| End-to-End Encryption (E2EE) | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

### Footnotes

1. **Requires SharedArrayBuffer** - Must enable COOP/COEP headers. See [sharedarraybuffer.md](sharedarraybuffer.md).
2. **Safari Gallery View** - Requires Safari 17.0+, macOS Sonoma, and SDK v2.18.0+.
3. **Safari Screen Share** - Component View supported. Client View requires Safari 17+ with macOS 14 Sonoma+.
4. **Stay Awake** - Chrome 116+, Edge 90+, Safari 16.4+. Uses [WakeLock API](https://developer.mozilla.org/en-US/docs/Web/API/WakeLock).

## Version Support Policy

Zoom supports the current browser version plus two previous versions:

| If Current Version Is | Supported Versions |
|-----------------------|-------------------|
| Chrome 140 | 138, 139, 140 |
| Firefox 130 | 128, 129, 130 |
| Safari 18 | 16, 17, 18 |
| Edge 130 | 128, 129, 130 |

## Mobile and Tablet Browser Support

### iOS and iPadOS

All browsers on iOS/iPadOS use the same WebKit engine (including Chrome and Firefox on iOS). Features are determined by **iOS version**, not browser version.

| iOS Version | Key Capabilities |
|-------------|------------------|
| iOS 15.2+ | SharedArrayBuffer support |
| iOS 16.4+ | 720p in landscape mode, WakeLock |
| iOS 17+ | Improved WebRTC performance |

### Android

Most Android browsers are Chromium-based. Features depend on **Android OS version** and **Chrome version**.

| Android Version | Notes |
|-----------------|-------|
| Android 10+ | Full support |
| Chrome 112+ | 720p in landscape mode |

**Important**: Android Firefox is NOT supported (uses GeckoView engine).

### Samsung Internet

Samsung Internet follows its [own versioning scheme](https://en.wikipedia.org/wiki/Samsung_Internet#History) but is Chromium-based:

| Samsung Internet | Chromium Base |
|------------------|---------------|
| 20.0 | Chromium 106 |
| 21.0 | Chromium 111 |
| 22.0 | Chromium 118 |

### Tablets

| Device Type | Browser Support |
|-------------|-----------------|
| iPad | Same as iOS Safari |
| Android Tablets | Same as Android browsers |
| Microsoft Surface | Same as Windows desktop browsers |
| Chromebooks | Same as Chrome desktop |

## WebRTC Support Details

WebRTC video is supported on:

- **Chrome**: Windows, macOS, Android, iOS, ChromeOS
- **Edge**: Windows
- **Safari**: macOS, iOS (WebKit-based browsers)

Some Android device models have specific limitations due to hardware variations.

## Content Security Policy (CSP)

If you use Content Security Policy headers, configure them to allow Zoom SDK:

```
Content-Security-Policy: 
  default-src 'self';
  base-uri 'self';
  worker-src blob:;
  style-src 'self' 'unsafe-inline';
  script-src 'self' 'unsafe-inline' 'unsafe-eval' https://zoom.us *.zoom.us dmogdx0jrul3u.cloudfront.net blob:;
  connect-src 'self' https://zoom.us https://*.zoom.us wss://*.zoom.us;
  img-src 'self' https:;
  media-src 'self' https:;
  font-src 'self' https:;
```

### CSP Error: WebAssembly.instantiate()

If you see this error:

```
CompileError: WebAssembly.instantiate(): Refused to compile...
```

Add `'unsafe-eval'` or `'wasm-unsafe-eval'` (if browser supports it) to your `script-src` directive.

## Known Limitations

### All Browsers
- **E2EE not supported** on any web browser
- **Cannot be remote-controlled** (browsers don't support this)

### Safari
- No virtual background support
- Screen share (send) limited to Safari 17+ on macOS Sonoma
- No tab audio sharing

### Firefox
- No WebRTC video (uses different implementation)
- No tab audio sharing
- No Stay Awake feature

### Mobile (iOS/Android)
- No screen share sending
- No virtual backgrounds
- No whiteboard editing
- No Stay Awake feature
- No remote control

## Checking Browser Compatibility

### In Your Application

```javascript
// Client View
const requirements = ZoomMtg.checkSystemRequirements();
console.log('Browser compatible:', requirements.browserInfo);

// Component View
const requirements = client.checkSystemRequirements();
console.log('Video supported:', requirements.video);
console.log('Audio supported:', requirements.audio);
console.log('Screen share supported:', requirements.screen);
```

### Feature Detection

```javascript
// Check SharedArrayBuffer for HD features
const hasHD = typeof SharedArrayBuffer === 'function';

// Check screen capture support
const hasScreenShare = navigator.mediaDevices && 
                       typeof navigator.mediaDevices.getDisplayMedia === 'function';

// Check WebRTC support
const hasWebRTC = !!(window.RTCPeerConnection || 
                     window.webkitRTCPeerConnection || 
                     window.mozRTCPeerConnection);

// Check WakeLock support (Stay Awake)
const hasWakeLock = 'wakeLock' in navigator;
```

## Recommendations

### For Maximum Compatibility
1. Use Chrome or Edge on desktop
2. Enable SharedArrayBuffer headers for HD features
3. Test on iOS Safari for mobile users
4. Provide fallback messaging for unsupported features

### For Virtual Backgrounds
- Require Chrome, Edge, or Firefox (desktop only)
- Ensure SharedArrayBuffer is enabled
- Safari users won't have this feature

### For Screen Sharing
- Desktop browsers only
- Safari users need macOS Sonoma + Safari 17+ for Client View
- Component View works on Safari with earlier versions

## Official Resources

- [Zoom Web Client Features](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0064261)
- [Zoom Platform Comparison](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0065520)
````

</details>
