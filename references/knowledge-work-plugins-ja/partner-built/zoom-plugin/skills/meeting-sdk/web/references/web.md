# 会議SDK - Web

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/web/references/web.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/web/references/web.md`

# 会議SDK - Web

WebアプリケーションでZoom会議を埋め込む。

## 概要

Web用のZoom Meeting SDKは、コンポーネントビューとクライアントビューの2つのビューオプションを使用して、Webアプリケーションに完全なZoom会議体験を埋め込む。

## フォーラム・デリバリー・ホットスポット

- シェアドアレイ・バッファ/ギャラリービュー: [シェアハウス - アパート - - - - -](sharedarraybuffer-gallery-view.md)
- 会議タイムアウト/ブラウザ制限に参加する: [webタイムアウトブラウザ制限.md](web-timeout-browser-restriction.md)
- 性能/CPUの指導: [web パフォーマンス cpu.md](web-performance-cpu.md)
- コンポーネント ビュー UI カスタマイズ: [コンポーネントビューui-customization.md](component-view-ui-customization.md)
- コンポーネント ビューのブレイクアウトルーム: [コンポーネントビューブレイクアウトルーム.md](component-view-breakout-rooms.md)

## 前提条件

- SDK の認証を [マーケットプレイス](https://marketplace.zoom.us/) から会議(必須)
- SDKキーとシークレット
- モダンブラウザ(Chrome、Firefox、Safari、Edge)

## オプションを見る

| プロフィール | 説明 | ユースケース |
|------|-------------|----------|
| **コンポーネントビュー** | 柔軟で埋め込まれたUIコンポーネント | カスタムレイアウト、React/Vue の統合 |
| **クライアントビュー** | フルページZoom会議体験 | クイック統合、標準ZoomUI |

## 実装アプローチ

| アプローチ | テクノロジー | ポートレート | プロフィール | 最もよいのための |
|----------|-----------|------|------|----------|
| **コンポーネント** | 反応 + TypeScript + Vite | 3000 | コンポーネント | モダンで柔軟な統合 |
| **ローカル** | 反応 + Webpack + NPM | 9999 | クライアント | 従来のnpmベースのセットアップ |
| **CDN** | バニラJS + CDN | 9999 | クライアント | シンプルなビルドツールはありません |

## インストール

### コンポーネントビュー(推奨)

``````text
npm install @zoom/meetingsdk
``````

### クライアントビュー(CDN)

``````text
<script src="https://source.zoom.us/3.1.6/lib/vendor/react.min.js"></script>
<script src="https://source.zoom.us/3.1.6/lib/vendor/react-dom.min.js"></script>
<script src="https://source.zoom.us/3.1.6/lib/vendor/redux.min.js"></script>
<script src="https://source.zoom.us/3.1.6/lib/vendor/redux-thunk.min.js"></script>
<script src="https://source.zoom.us/3.1.6/lib/vendor/lodash.min.js"></script>
<script src="https://source.zoom.us/3.1.6/zoom-meeting-3.1.6.min.js"></script>
``````

> **注意:** CDNは`ZoomMtg`(クリアンビュー)を提供します。`ZoomMtgEmbedded`(コンポーネントビュー)はnpmを使用します。

### Authエンドポイント (必須)

ミーティングSDKは認証バックエンドから署名が必要です。

``````text
# Zoomのauthエンドポイントのサンプルをクローンする
git clone https://github.com/zoom/meetingsdk-auth-endpoint-sample --depth 1
cd meetingsdk-auth-endpoint-sample
cp .env.example .env
# SDK の認証情報で .env を編集
npm install && npm run start
``````

## クイックスタート(コンポーネントビュー)

``````text
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

const client = ZoomMtgEmbedded.createClient();

await client.init({
  zoomAppRoot: document.getElementById('meetingSDKElement'),
  language: 'en-US',
});

await client.join({
  sdkKey: SDK_KEY,
  signature: signature,
  meetingNumber: meetingNumber,
  userName: 'User',
  password: password,
});
``````

## WebRTCの最適化

ミーティングSDK Webでは、WebRTCを使用して、最適化でリアルタイム通信を行います。
- HDビデオ(720p / 1080p)
- 低レイテンシブオーディオ
- 適応ビットレート

### Codec サポート
- H.264 ビデオ用
- VP8 はフォールバックとして
- オーディオ用Opus

## HDビデオ

### システム要件の確認

``````text
// ブラウザの互換性をチェックする
const compatibility = client.checkSystemRequirements();
console.log('Video supported:', compatibility.video);
console.log('Audio supported:', compatibility.audio);
console.log('Screen share supported:', compatibility.screen);
``````

### 共有トレイバッファ (HD の必須)

``````text
// SharedArrayBufferは720p、ギャラリービュー、バーチャル背景に必須です
const sabAvailable = typeof SharedArrayBuffer === 'function';

if (!sabAvailable) {
  console.warn('HD features require SharedArrayBuffer');
  console.warn('Enable COOP/COEP headers on your server');
}
``````

### InitでHDを有効に

``````text
await client.init({
  zoomAppRoot: document.getElementById('meetingSDKElement'),
  language: 'en-US',
  
  // 720p を有効にします(SDK >= 2.8.0 ではデフォルトでtrue)
  enableHD: true,
  
  // ウェビナー参加者(SDK >= 2.9.0)の1080pを有効にします。
  enableFullHD: true,
});
``````

### HDの要求

720pを有効にするには:
1. Zoomサポートに連絡して、アカウントを有効にしてください
2. Zoomプロファイルの設定で「グループHD」を有効にします
3. SharedArrayBuffer は、(COOP/COEP ヘッダ) で使用可能でなければなりません。
4. 固体インターネット接続とCPU使用率が低い

**決断の層:**
- 1:1 呼び出し: 最大 1080p
- 少人数(2-4):最大720p
- 大規模な会議:適応

**主限界:** 第3回参加者がビデオオンにした場合、品質は標準定義に戻ります。

## SharedArrayBuffer

最適なパフォーマンスのために、これらのヘッダーを設定します。

``````text
クロスオリジン・オーナイザー・ポリー: 同じオリジン
クロスオリジンエンブレッドダー - ポーシー: 必須
``````

## イベントの処理

### コンポーネントビューイベント

``````text
client.on('connection-change', (payload) => {
  console.log('Connection state:', payload.state);
});

client.on('user-added', (payload) => {
  console.log('User joined:', payload);
});

client.on('user-removed', (payload) => {
  console.log('User left:', payload);
});
``````

### クライアントビュー イン・メット・リスナー

``````text
// ユーザイベント
ZoomMtg.inMeetingServiceListener('onUserJoin', (data) => {
  console.log('User joined:', data);
});

ZoomMtg.inMeetingServiceListener('onUserLeave', (data) => {
  console.log('User left:', data);
});

// 待合室
ZoomMtg.inMeetingServiceListener('onUserIsInWaitingRoom', (data) => {
  console.log('User in waiting room:', data);
});

// 会議状況変更
ZoomMtg.inMeetingServiceListener('onMeetingStatus', (data) => {
  console.log('Meeting status:', data);
});
``````

## 共通タスク

### ミーティングに参加する
``````text
await client.join({
  sdkKey: SDK_KEY,
  signature: signature,
  meetingNumber: meetingNumber,
  userName: 'User',
});
``````

### 会議を休止する
``````text
client.leaveMeeting();
``````

## クライアントビューフル例

``````text
import { ZoomMtg } from '@zoom/meetingsdk';

// システム要件の確認
console.log(ZoomMtg.checkSystemRequirements());

// より速い入口のためのWebAssemblyを積みます
ZoomMtg.preLoadWasm();
ZoomMtg.prepareWebSDK();

// 初期化と参加
ZoomMtg.init({
  leaveUrl: '/meeting-ended',
  disableCORP: !window.crossOriginIsolated, // COOP/COEPがない場合の無効
  success: () => {
    ZoomMtg.join({
      meetingNumber: '123456789',
      userName: 'User Name',
      signature: signature, // authエンドポイントから
      userEmail: 'user@example.com',
      passWord: 'meeting-password',
      success: (res) => {
        console.log('Joined meeting');
        ZoomMtg.getAttendeeslist({});
        ZoomMtg.getCurrentUser({
          success: (res) => console.log('Current user:', res.result.currentUser)
        });
      },
      error: (err) => console.error('Join error:', err)
    });
  },
  error: (err) => console.error('Init error:', err)
});
``````

## 中国の CDN

中国にいるユーザーのために、中国固有のCDNを使用します。

``````text
// 前のセットLoadWasm()
ZoomMtg.setZoomJSLib('https://jssdk.zoomus.cn/{VERSION}/lib', '/av');
``````

## 政府向けZoom(ZFG)

政府の申請にはSDK認証を申請します [ZFGマーケットプレイス](https://marketplace.zoomgov.com/) .

### オプション1:ZFG固有のNPMパッケージ

``````text
{
  "dependencies": {
    "@zoom/meetingsdk": "3.11.2-zfg"
  }
}
``````

### オプション2:ZFGエンドポイントの設定

**クライアントビュー:**
``````text
ZoomMtg.setZoomJSLib('https://source.zoomgov.com/{VERSION}/lib', '/av');
ZoomMtg.init({
  webEndpoint: 'www.zoomgov.com',
});
``````

**コンポーネントビュー:**
``````text
const client = ZoomMtgEmbedded.createClient();
client.init({
  assetPath: 'https://source.zoomgov.com/{VERSION}/lib/av',
  webEndpoint: 'www.zoomgov.com'
});
``````

## 参考資料

- **公式ドキュメント**: https://developers.zoom.us/docs/meeting-sdk/web/
- **コンポーネント ビューのサンプル**: https://github.com/zoom/meetingsdk-web-sample
- **クライアントビューサンプル**: https://github.com/zoom/meetingsdk-sample-signature-node.js

---

<details>
<summary>原文を開く</summary>

````text
# Meeting SDK - Web

Embed Zoom meetings in web applications.

## Overview

The Zoom Meeting SDK for Web embeds the full Zoom meeting experience into your web application with two view options: Component View and Client View.

## Forum-Derived Hotspots

- SharedArrayBuffer / gallery view: [sharedarraybuffer-gallery-view.md](sharedarraybuffer-gallery-view.md)
- Joining meeting timeout / browser restriction: [web-timeout-browser-restriction.md](web-timeout-browser-restriction.md)
- Performance/CPU guidance: [web-performance-cpu.md](web-performance-cpu.md)
- Component View UI customization: [component-view-ui-customization.md](component-view-ui-customization.md)
- Component View breakout rooms: [component-view-breakout-rooms.md](component-view-breakout-rooms.md)

## Prerequisites

- Meeting SDK credentials from [Marketplace](https://marketplace.zoom.us/) (sign-in required)
- SDK Key and Secret
- Modern browser (Chrome, Firefox, Safari, Edge)

## View Options

| View | Description | Use Case |
|------|-------------|----------|
| **Component View** | Flexible, embeddable UI components | Custom layouts, React/Vue integration |
| **Client View** | Full-page Zoom meeting experience | Quick integration, standard Zoom UI |

## Implementation Approaches

| Approach | Technology | Port | View | Best For |
|----------|-----------|------|------|----------|
| **Components** | React + TypeScript + Vite | 3000 | Component | Modern, flexible integration |
| **Local** | React + Webpack + NPM | 9999 | Client | Traditional npm-based setup |
| **CDN** | Vanilla JS + CDN | 9999 | Client | Simple, no build tools |

## Installation

### Component View (Recommended)

```bash
npm install @zoom/meetingsdk
```

### Client View (CDN)

```html
<script src="https://source.zoom.us/3.1.6/lib/vendor/react.min.js"></script>
<script src="https://source.zoom.us/3.1.6/lib/vendor/react-dom.min.js"></script>
<script src="https://source.zoom.us/3.1.6/lib/vendor/redux.min.js"></script>
<script src="https://source.zoom.us/3.1.6/lib/vendor/redux-thunk.min.js"></script>
<script src="https://source.zoom.us/3.1.6/lib/vendor/lodash.min.js"></script>
<script src="https://source.zoom.us/3.1.6/zoom-meeting-3.1.6.min.js"></script>
```

> **Note:** CDN provides `ZoomMtg` (Client View). For `ZoomMtgEmbedded` (Component View), use npm.

### Auth Endpoint (Required)

The Meeting SDK requires a signature from an authentication backend:

```bash
# Clone Zoom's auth endpoint sample
git clone https://github.com/zoom/meetingsdk-auth-endpoint-sample --depth 1
cd meetingsdk-auth-endpoint-sample
cp .env.example .env
# Edit .env with your SDK credentials
npm install && npm run start
```

## Quick Start (Component View)

```javascript
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

const client = ZoomMtgEmbedded.createClient();

await client.init({
  zoomAppRoot: document.getElementById('meetingSDKElement'),
  language: 'en-US',
});

await client.join({
  sdkKey: SDK_KEY,
  signature: signature,
  meetingNumber: meetingNumber,
  userName: 'User',
  password: password,
});
```

## WebRTC Optimizations

Meeting SDK Web uses WebRTC for real-time communication with optimizations for:
- HD video (720p/1080p)
- Low latency audio
- Adaptive bitrate

### Codec Support
- H.264 for video
- VP8 as fallback
- Opus for audio

## HD Video

### Check System Requirements

```javascript
// Check browser compatibility
const compatibility = client.checkSystemRequirements();
console.log('Video supported:', compatibility.video);
console.log('Audio supported:', compatibility.audio);
console.log('Screen share supported:', compatibility.screen);
```

### Check SharedArrayBuffer (Required for HD)

```javascript
// SharedArrayBuffer is REQUIRED for 720p, gallery view, virtual background
const sabAvailable = typeof SharedArrayBuffer === 'function';

if (!sabAvailable) {
  console.warn('HD features require SharedArrayBuffer');
  console.warn('Enable COOP/COEP headers on your server');
}
```

### Enable HD in Init

```javascript
await client.init({
  zoomAppRoot: document.getElementById('meetingSDKElement'),
  language: 'en-US',
  
  // Enable 720p (default true for SDK >= 2.8.0)
  enableHD: true,
  
  // Enable 1080p for webinar attendees (SDK >= 2.9.0)
  enableFullHD: true,
});
```

### HD Requirements

To enable 720p:
1. Contact Zoom Support to enable on your account
2. Enable "Group HD" in Zoom profile settings
3. SharedArrayBuffer must be available (COOP/COEP headers)
4. Solid internet connection and low CPU usage

**Resolution tiers:**
- 1:1 calls: Up to 1080p
- Small groups (2-4): Up to 720p
- Larger meetings: Adaptive

**Key limitation:** If a 3rd participant turns video on, quality reverts to standard definition.

## SharedArrayBuffer

For optimal performance, configure these headers:

```
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Embedder-Policy: require-corp
```

## Event Handling

### Component View Events

```javascript
client.on('connection-change', (payload) => {
  console.log('Connection state:', payload.state);
});

client.on('user-added', (payload) => {
  console.log('User joined:', payload);
});

client.on('user-removed', (payload) => {
  console.log('User left:', payload);
});
```

### Client View In-Meeting Listeners

```javascript
// User events
ZoomMtg.inMeetingServiceListener('onUserJoin', (data) => {
  console.log('User joined:', data);
});

ZoomMtg.inMeetingServiceListener('onUserLeave', (data) => {
  console.log('User left:', data);
});

// Waiting room
ZoomMtg.inMeetingServiceListener('onUserIsInWaitingRoom', (data) => {
  console.log('User in waiting room:', data);
});

// Meeting status changes
ZoomMtg.inMeetingServiceListener('onMeetingStatus', (data) => {
  console.log('Meeting status:', data);
});
```

## Common Tasks

### Join Meeting
```javascript
await client.join({
  sdkKey: SDK_KEY,
  signature: signature,
  meetingNumber: meetingNumber,
  userName: 'User',
});
```

### Leave Meeting
```javascript
client.leaveMeeting();
```

## Client View Full Example

```javascript
import { ZoomMtg } from '@zoom/meetingsdk';

// Check system requirements
console.log(ZoomMtg.checkSystemRequirements());

// Preload WebAssembly for faster init
ZoomMtg.preLoadWasm();
ZoomMtg.prepareWebSDK();

// Initialize and join
ZoomMtg.init({
  leaveUrl: '/meeting-ended',
  disableCORP: !window.crossOriginIsolated, // Disable if no COOP/COEP
  success: () => {
    ZoomMtg.join({
      meetingNumber: '123456789',
      userName: 'User Name',
      signature: signature, // From auth endpoint
      userEmail: 'user@example.com',
      passWord: 'meeting-password',
      success: (res) => {
        console.log('Joined meeting');
        ZoomMtg.getAttendeeslist({});
        ZoomMtg.getCurrentUser({
          success: (res) => console.log('Current user:', res.result.currentUser)
        });
      },
      error: (err) => console.error('Join error:', err)
    });
  },
  error: (err) => console.error('Init error:', err)
});
```

## China CDN

For users in China, use the China-specific CDN:

```javascript
// Set before preLoadWasm()
ZoomMtg.setZoomJSLib('https://jssdk.zoomus.cn/{VERSION}/lib', '/av');
```

## Zoom for Government (ZFG)

For government applications, apply for SDK credentials at [ZFG Marketplace](https://marketplace.zoomgov.com/).

### Option 1: ZFG-specific NPM Package

```json
{
  "dependencies": {
    "@zoom/meetingsdk": "3.11.2-zfg"
  }
}
```

### Option 2: Configure ZFG Endpoints

**Client View:**
```javascript
ZoomMtg.setZoomJSLib('https://source.zoomgov.com/{VERSION}/lib', '/av');
ZoomMtg.init({
  webEndpoint: 'www.zoomgov.com',
});
```

**Component View:**
```javascript
const client = ZoomMtgEmbedded.createClient();
client.init({
  assetPath: 'https://source.zoomgov.com/{VERSION}/lib/av',
  webEndpoint: 'www.zoomgov.com'
});
```

## Resources

- **Official docs**: https://developers.zoom.us/docs/meeting-sdk/web/
- **Component View sample**: https://github.com/zoom/meetingsdk-web-sample
- **Client View sample**: https://github.com/zoom/meetingsdk-sample-signature-node.js
````

</details>
