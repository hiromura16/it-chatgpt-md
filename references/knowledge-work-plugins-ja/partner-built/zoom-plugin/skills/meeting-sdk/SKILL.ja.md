# 会議SDK

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/SKILL.md`

## 定義情報

- 登録名　`build-zoom-meeting-sdk-app`
- 用途　Zoom会議SDKのリファレンススキル。実際のZoomミーティングの参加、プラットフォーム固有のSDK動作、authとjoinフロー、待合室の問題、またはボットパターンを実装する際に、ミーティング埋め込まれたワークフローにルーティングした後に使用します。
呼び出しの例
  - 「会議を埋め込む」
  - 「埋め込まれたZoom会議」
  - 「統合会議」
  - 「Webアプリでのミーティング」
  - 「Webサイトへの参加」
  - 「サイトにZoomを追加」
  - 「食用スドク」
  - 「会議プログラムに参加する」
  - 「ビートボット」
  - 「ボットが会議に参加」
  - 「会議タイムアウトの合間に」
  - 「会議の参加失敗」
  - 「待合室」
  - 「秀打会情報」
  - 「ミーティングパスワードの非表示」


# /build-zoom-meeting-sdk-app

ウェブ、モバイル、デスクトップ、Linuxボット環境を横断した埋め込まれたZoom会議の背景参照。 優先順位`build-zoom-meeting-app`または`build-zoom-bot`は、プラットフォームの詳細については、ここでルートします。

# Zoom Meeting SDK

完全なZoom会議の経験をWeb、モバイル、デスクトップおよびヘッドレスの統合に埋め込んで下さい。

## 硬いルーティングガードレール(最初に読む)

- ユーザーがアプリUI内のミーティングを埋め込む/joinするように要求する場合、SDKの実装を会議するルート。
- ユーザーが明示的にミーティングリソース管理やブラウザ`join_url`リンクを要求しない限り、REST-onlyミーティングリンクフローに切り替えないでください。
- SDK の参加パスは、SDK 署名+ SDK の参加コールが必要です。REST `join_url` は、ミーティング SDK の参加ペイロードではありません。

## 前提条件

- ミーティングSDK認証によるZoomアプリ
- マーケットプレイスのSDKキーとシークレット
- プラットフォーム固有の開発環境(Web、Android、iOS、macOS、Unreal、Electron、Linux、またはWindows)

> **OAuth やシグネチャの助けが必要ですか?** 認証フローの [zoom-oauth](../oauth/SKILL.ja.md) スキルを参照してください。

> **事前にウェブ上で診断を行なう必要がありますか?** 利用条件 [probe-sdk](../probe-sdk/SKILL.ja.md) SDK の初期化/ゲートローレディスデバイス/ネットワークに隣接する。

> **トラブルシューティングを高速に開始:** ディープデバッグの前に [5分ランブック](RUNBOOK.md) を使用します。

## クイックスタート(Web - CDNによるクライアントビュー)

``````text
<script src="https://source.zoom.us/3.1.6/lib/vendor/react.min.js"></script>
<script src="https://source.zoom.us/3.1.6/lib/vendor/react-dom.min.js"></script>
<script src="https://source.zoom.us/3.1.6/lib/vendor/redux.min.js"></script>
<script src="https://source.zoom.us/3.1.6/lib/vendor/redux-thunk.min.js"></script>
<script src="https://source.zoom.us/3.1.6/lib/vendor/lodash.min.js"></script>
<script src="https://source.zoom.us/3.1.6/zoom-meeting-3.1.6.min.js"></script>

<script>
// CDNはZoomMtg(クライアントビュー - フルページ)を提供します
// ZoomMtgEmbedded (コンポーネントビュー) では、代わりに npm を使用します。

ZoomMtg.preLoadWasm();
ZoomMtg.prepareWebSDK();

ZoomMtg.init({
  leaveUrl: window.location.href,
  patchJsMedia: true,
  disableCORP: !window.crossOriginIsolated,
  success: function() {
    ZoomMtg.join({
      sdkKey: 'YOUR_SDK_KEY',
      signature: 'YOUR_SIGNATURE',  // サーバサイドを生成!
      meetingNumber: 'MEETING_NUMBER',
      userName: 'User Name',
      passWord: '',  // 注意: キャメルケースと資本W
      success: function(res) { console.log('Joined'); },
      error: function(err) { console.error(err); }
    });
  },
  error: function(err) { console.error(err); }
});
</script>
``````

## 重要なメモ(Web)

### 1. CDN 対 npm - 異なる API !

| 分布 | グローバルオブジェクト | 参照の種類 | API スタイル |
|--------------|---------------|-----------|-----------|
| CDN ( `zoom-meeting-{ver}.min.js` ) | `ZoomMtg` | クライアントビュー(フルページ) | コールバック |
| npm (`@zoom/meetingsdk`) | `ZoomMtgEmbedded` | コンポーネントビュー(埋め込み可能) | 約束 |

### 2. 生産のために要求される支持

**クライアントコードでSDKシークレットを露出しないでください。** 署名サーバー側を生成します。

``````text
// server.js (Node.js の例)
const KJUR = require('jsrsasign');

app.post('/api/signature', (req, res) => {
  const { meetingNumber, role } = req.body;
  const iat = Math.floor(Date.now() / 1000) - 30;
  const exp = iat + 60 * 60 * 2;
  
  const header = { alg: 'HS256', typ: 'JWT' };
  const payload = {
    sdkKey: process.env.ZOOM_SDK_KEY,
    mn: String(meetingNumber).replace(/\D/g, ''),
    role: parseInt(role, 10),
    iat, exp, tokenExp: exp
  };
  
  const signature = KJUR.jws.JWS.sign('HS256',
    JSON.stringify(header),
    JSON.stringify(payload),
    process.env.ZOOM_SDK_SECRET
  );
  
  res.json({ signature, sdkKey: process.env.ZOOM_SDK_KEY });
});
``````

### 3. CSS のコンフリクト - グローバルリセットを避けます

Global `* { margin: 0; }` は、Zoomの UI を破ります。スタイルをスコープ化します。

``````text
/* ビード */
* { margin: 0; padding: 0; }

/* グッド */
.your-app, .your-app * { box-sizing: border-box; }
``````

### 4. クライアントビューツールバークロップ修正

ツールバーが画面をオフにすると、ZoomUIをスケールダウンします。

``````text
#zmmtg-root {
  position: fixed !important;
  top: 0 !important;
  left: 0 !important;
  right: 0 !important;
  bottom: 0 !important;
  width: 100vw !important;
  height: 100vh !important;
  /* SPAs( React/Next/etc)のクリティカル:Zoom UIがアプリシェル/オーバーレイの背後にあることを確実にします。 */
  z-index: 9999 !important;
  transform: scale(0.95) !important;
  transform-origin: top center !important;
}
``````

### 5. ミーティングが始まるときにアプリを隠す

クライアントビューはフルページを上回ります。UIを非表示にします:

``````text
// ZoomMtg.init 成功コールバック:
document.documentElement.classList.add('meeting-active');
document.body.classList.add('meeting-active');
``````

``````text
body.meeting-active .your-app { display: none !important; }
body.meeting-active { background: #000 !important; }
``````

## UIオプション(Web)

ミーティングSDKは**カスタマイズオプションでZoomUI**を提供します。

| プロフィール | 説明 |
|------|-------------|
| **コンポーネントビュー** | 抽出可能でカスタマイズ可能なUI - div でのミーティングを埋め込む |
| **クライアントビュー** | フルページZoomUI体験 |

**注意:** : ゼロからUIをビルドするビデオSDKとは異なり、ミーティングSDKはZoomのUIをベースとして利用し、トップ上でカスタマイズします。

## 基本概念

| コンセプト | 説明 |
|---------|-------------|
| SDKキー/シークレット | マーケットプレイスからの資格 |
| 会員規約 | SDKシークレットで署名したJWT |
| コンポーネントビュー | 抽出可能でカスタマイズ可能なUI(Web) |
| クライアントビュー | フルページZoomUI(Web) |

## 詳細な参照

### プラットフォームガイド
- [android/SKILL.md](android/SKILL.ja.md) - Android SDK(デフォルト/カスタムUI、 join/start/authライフサイクル、モバイル統合)
- [android/references/android-reference-map.md](android/references/android-reference-map.md) - Android API 表面地図とドリフトのウォッチポイント
- [ios/SKILL.md](ios/SKILL.ja.md) - iOS SDK(デフォルト/カスタムUI、 join/start/authライフサイクル、モバイル統合)
- [ios/references/ios-reference-map.md](ios/references/ios-reference-map.md) - iOS API 表面地図とドリフトのウォッチポイント
- [macos/SKILL.md](macos/SKILL.ja.md) - macOS SDK(デスクトップのデフォルト/カスタムUI、サービスコントローラー、ホストフロー)
- [macos/references/macos-reference-map.md](macos/references/macos-reference-map.md) - macOS API 表面地図とドリフトのウォッチポイント
- [unreal/SKILL.md](unreal/SKILL.ja.md) - Unreal Engine のラッパー(C++/ブループリントのラッパーの動作とSDKマッピング)
- [unreal/references/unreal-reference-map.md](unreal/references/unreal-reference-map.md) - 未実のラッパーリファレンスマップとバージョン・ラグノート
- [references/android.md](references/android.md) - 広範な会議SDKクエリから高速ルーティングのためのAndroidポインタのdoc
- [references/ios.md](references/ios.md) - iOS のポインタは、広範なミーティング SDK クエリから高速ルーティングを行うためのドキュメント
- [references/macos.md](references/macos.md) - macOS ポインタのdocは、広範な会議SDKクエリから高速ルーティング
- [references/unreal.md](references/unreal.md) - 大規模なミーティングSDKクエリから高速ルーティングのための非現実のポインターのdoc
- [linux/SKILL.md](linux/SKILL.ja.md) - Linux SDK ヘッドレスボット スキル エントリーポイント
- [linux/linux.md](linux/linux.md) - Linux SDK(C++ヘッドレスボット、生媒体アクセス)
- [linux/references/linux-reference.md](linux/references/linux-reference.md) - Linux の依存関係、ドッカー、トラブルシューティング
- [react-native/SKILL.md](react-native/SKILL.ja.md) - React Native SDK(iOS/Android のラッパー、join/start フロー、ブリッジ設定)
- [react-native/SKILL.md](react-native/SKILL.ja.md) - ネイティブ・フル・ナビゲーションを React
- [electron/SKILL.md](electron/SKILL.ja.md) - 電子SDK(デスクトップラッパー、auth/joinフロー、モジュールコントローラ、生データ)
- [electron/SKILL.md](electron/SKILL.ja.md) - 電子式完全航行
- [windows/SKILL.md](windows/SKILL.ja.md) - Windows SDK(C++デスクトップアプリケーション、生媒体アクセス)
- [windows/references/windows-reference.md](windows/references/windows-reference.md) - Windowsの依存関係、ビジュアルスタジオのセットアップ、トラブルシューティング
- [web/references/web.md](web/references/web.md) - Web SDK(コンポーネント+クライアントビュー)
- [web/references/web-tracking-id.md](web/references/web-tracking-id.md) - ID の構成を追跡する

### 仕様
- [references/authorization.md](references/authorization.md) - SDK JWT 生成
- [references/bot-authentication.md](references/bot-authentication.md) - ZAKとOBF対JWTトークンボット
- [references/breakout-rooms.md](references/breakout-rooms.md) - プログラマティックブレイクアウトルーム管理
- [references/ai-companion.md](references/ai-companion.md) - 会議におけるAIコンパニオン制御
- [references/webinars.md](references/webinars.md) - Webinar SDKの機能
- [references/forum-top-questions.md](references/forum-top-questions.md) - 一般的なフォーラムの質問パターン(カバーするもの)
- [references/triage-intake.md](references/triage-intake.md) - まずは質問をすること(バグレポートを回答に返す)
- [references/signature-playbook.md](references/signature-playbook.md) - 署名/root-cause playbook
- [references/multiple-meetings.md](references/multiple-meetings.md) - 複数の会議/複数のインスタンスに参加する
- [references/troubleshooting.md](references/troubleshooting.md) - 一般的な問題とソリューション

## サンプルリポジトリ

### 公式(Zoom)

| 種類 | リポジトリ | 星の星 |
|------|------------|-------|
| Linux ヘッドレス | [meetingsdk-headless-linux-sample](https://github.com/zoom/meetingsdk-headless-linux-sample) | 4 |
| Linuxの未加工データ | [meetingsdk-linux-raw-recording-sample](https://github.com/zoom/meetingsdk-linux-raw-recording-sample) | 0 |
| コンテンツ | [meetingsdk-web-sample](https://github.com/zoom/meetingsdk-web-sample) | 643 |
| コンテンツ | [meetingsdk-web](https://github.com/zoom/meetingsdk-web) | 324 |
| 反応する | [meetingsdk-react-sample](https://github.com/zoom/meetingsdk-react-sample) | 177 |
| 認証 | [meetingsdk-auth-endpoint-sample](https://github.com/zoom/meetingsdk-auth-endpoint-sample) | 124 |
| アナギュラー | [meetingsdk-angular-sample](https://github.com/zoom/meetingsdk-angular-sample) | 60 |
| Vue.js | [meetingsdk-vuejs-sample](https://github.com/zoom/meetingsdk-vuejs-sample) | 42 |

**完全なリスト** : 参照 [general/references/community-repos.md](../general/references/community-repos.md)

## 参考資料

- **公式ドキュメント**: https://developers.zoom.us/docs/meeting-sdk/
- **開発者フォーラム**: https://devforum.zoom.us/

## 環境変数

- おすすめ [references/environment-variables.md](references/environment-variables.md) 標準化のため `.env` キーと各値のどこから検索するか

---

<details>
<summary>原文を開く</summary>

````text
---
name: build-zoom-meeting-sdk-app
description: Reference skill for Zoom Meeting SDK. Use after routing to a meeting-embed workflow when implementing real Zoom meeting joins, platform-specific SDK behavior, auth and join flows, waiting room issues, or meeting bot patterns.
triggers:
  - "embed meeting"
  - "embed zoom meeting"
  - "integrate meeting"
  - "meeting in web app"
  - "meeting in website"
  - "add zoom to website"
  - "meeting sdk"
  - "join meeting programmatically"
  - "meeting bot"
  - "bot joins meeting"
  - "joining meeting timeout"
  - "join meeting failed"
  - "waiting room"
  - "hide meeting info"
  - "hide meeting password"
---

# /build-zoom-meeting-sdk-app

Background reference for embedded Zoom meetings across web, mobile, desktop, and Linux bot environments. Prefer `build-zoom-meeting-app` or `build-zoom-bot` first, then route here for platform detail.

# Zoom Meeting SDK

Embed the full Zoom meeting experience into web, mobile, desktop, and headless integrations.

## Hard Routing Guardrail (Read First)

- If the user asks to embed/join meetings inside their app UI, route to Meeting SDK implementation.
- Do not switch to REST-only meeting link flow unless the user explicitly asks for meeting resource management or browser `join_url` links.
- Meeting SDK join path requires SDK signature + SDK join call; REST `join_url` is not a Meeting SDK join payload.

## Prerequisites

- Zoom app with Meeting SDK credentials
- SDK Key and Secret from Marketplace
- Platform-specific development environment (Web, Android, iOS, macOS, Unreal, Electron, Linux, or Windows)

> **Need help with OAuth or signatures?** See the **[zoom-oauth](../oauth/SKILL.md)** skill for authentication flows.

> **Need pre-join diagnostics on web?** Use **[probe-sdk](../probe-sdk/SKILL.md)** before Meeting SDK init/join to gate low-readiness devices/networks.

> **Start troubleshooting fast:** Use the **[5-Minute Runbook](RUNBOOK.md)** before deep debugging.

## Quick Start (Web - Client View via CDN)

```html
<script src="https://source.zoom.us/3.1.6/lib/vendor/react.min.js"></script>
<script src="https://source.zoom.us/3.1.6/lib/vendor/react-dom.min.js"></script>
<script src="https://source.zoom.us/3.1.6/lib/vendor/redux.min.js"></script>
<script src="https://source.zoom.us/3.1.6/lib/vendor/redux-thunk.min.js"></script>
<script src="https://source.zoom.us/3.1.6/lib/vendor/lodash.min.js"></script>
<script src="https://source.zoom.us/3.1.6/zoom-meeting-3.1.6.min.js"></script>

<script>
// CDN provides ZoomMtg (Client View - full page)
// For ZoomMtgEmbedded (Component View), use npm instead

ZoomMtg.preLoadWasm();
ZoomMtg.prepareWebSDK();

ZoomMtg.init({
  leaveUrl: window.location.href,
  patchJsMedia: true,
  disableCORP: !window.crossOriginIsolated,
  success: function() {
    ZoomMtg.join({
      sdkKey: 'YOUR_SDK_KEY',
      signature: 'YOUR_SIGNATURE',  // Generate server-side!
      meetingNumber: 'MEETING_NUMBER',
      userName: 'User Name',
      passWord: '',  // Note: camelCase with capital W
      success: function(res) { console.log('Joined'); },
      error: function(err) { console.error(err); }
    });
  },
  error: function(err) { console.error(err); }
});
</script>
```

## Critical Notes (Web)

### 1. CDN vs npm - Different APIs!

| Distribution | Global Object | View Type | API Style |
|--------------|---------------|-----------|-----------|
| CDN (`zoom-meeting-{ver}.min.js`) | `ZoomMtg` | Client View (full-page) | Callbacks |
| npm (`@zoom/meetingsdk`) | `ZoomMtgEmbedded` | Component View (embeddable) | Promises |

### 2. Backend Required for Production

**Never expose SDK Secret in client code.** Generate signatures server-side:

```javascript
// server.js (Node.js example)
const KJUR = require('jsrsasign');

app.post('/api/signature', (req, res) => {
  const { meetingNumber, role } = req.body;
  const iat = Math.floor(Date.now() / 1000) - 30;
  const exp = iat + 60 * 60 * 2;
  
  const header = { alg: 'HS256', typ: 'JWT' };
  const payload = {
    sdkKey: process.env.ZOOM_SDK_KEY,
    mn: String(meetingNumber).replace(/\D/g, ''),
    role: parseInt(role, 10),
    iat, exp, tokenExp: exp
  };
  
  const signature = KJUR.jws.JWS.sign('HS256',
    JSON.stringify(header),
    JSON.stringify(payload),
    process.env.ZOOM_SDK_SECRET
  );
  
  res.json({ signature, sdkKey: process.env.ZOOM_SDK_KEY });
});
```

### 3. CSS Conflicts - Avoid Global Resets

Global `* { margin: 0; }` breaks Zoom's UI. Scope your styles:

```css
/* BAD */
* { margin: 0; padding: 0; }

/* GOOD */
.your-app, .your-app * { box-sizing: border-box; }
```

### 4. Client View Toolbar Cropping Fix

If toolbar falls off screen, scale down the Zoom UI:

```css
#zmmtg-root {
  position: fixed !important;
  top: 0 !important;
  left: 0 !important;
  right: 0 !important;
  bottom: 0 !important;
  width: 100vw !important;
  height: 100vh !important;
  /* Critical for SPAs (React/Next/etc): ensure Zoom UI isn't behind your app shell/overlays. */
  z-index: 9999 !important;
  transform: scale(0.95) !important;
  transform-origin: top center !important;
}
```

### 5. Hide Your App When Meeting Starts

Client View takes over full page. Hide your UI:

```javascript
// In ZoomMtg.init success callback:
document.documentElement.classList.add('meeting-active');
document.body.classList.add('meeting-active');
```

```css
body.meeting-active .your-app { display: none !important; }
body.meeting-active { background: #000 !important; }
```

## UI Options (Web)

Meeting SDK provides **Zoom's UI with customization options**:

| View | Description |
|------|-------------|
| **Component View** | Extractable, customizable UI - embed meeting in a div |
| **Client View** | Full-page Zoom UI experience |

**Note**: Unlike Video SDK where you build the UI from scratch, Meeting SDK uses Zoom's UI as the base with customization on top.

## Key Concepts

| Concept | Description |
|---------|-------------|
| SDK Key/Secret | Credentials from Marketplace |
| Signature | JWT signed with SDK Secret |
| Component View | Extractable, customizable UI (Web) |
| Client View | Full-page Zoom UI (Web) |

## Detailed References

### Platform Guides
- **[android/SKILL.md](android/SKILL.md)** - Android SDK (default/custom UI, join/start/auth lifecycle, mobile integration)
- **[android/references/android-reference-map.md](android/references/android-reference-map.md)** - Android API surface map and drift watchpoints
- **[ios/SKILL.md](ios/SKILL.md)** - iOS SDK (default/custom UI, join/start/auth lifecycle, mobile integration)
- **[ios/references/ios-reference-map.md](ios/references/ios-reference-map.md)** - iOS API surface map and drift watchpoints
- **[macos/SKILL.md](macos/SKILL.md)** - macOS SDK (desktop default/custom UI, service controllers, host flows)
- **[macos/references/macos-reference-map.md](macos/references/macos-reference-map.md)** - macOS API surface map and drift watchpoints
- **[unreal/SKILL.md](unreal/SKILL.md)** - Unreal Engine wrapper (C++/Blueprint wrapper behavior and SDK mapping)
- **[unreal/references/unreal-reference-map.md](unreal/references/unreal-reference-map.md)** - Unreal wrapper reference map and version-lag notes
- **[references/android.md](references/android.md)** - Android pointer doc for fast routing from broad Meeting SDK queries
- **[references/ios.md](references/ios.md)** - iOS pointer doc for fast routing from broad Meeting SDK queries
- **[references/macos.md](references/macos.md)** - macOS pointer doc for fast routing from broad Meeting SDK queries
- **[references/unreal.md](references/unreal.md)** - Unreal pointer doc for fast routing from broad Meeting SDK queries
- **[linux/SKILL.md](linux/SKILL.md)** - Linux SDK headless bot skill entrypoint
- **[linux/linux.md](linux/linux.md)** - Linux SDK (C++ headless bots, raw media access)
- **[linux/references/linux-reference.md](linux/references/linux-reference.md)** - Linux dependencies, Docker, troubleshooting
- **[react-native/SKILL.md](react-native/SKILL.md)** - React Native SDK (iOS/Android wrapper, join/start flows, bridge setup)
- **[react-native/SKILL.md](react-native/SKILL.md)** - React Native complete navigation
- **[electron/SKILL.md](electron/SKILL.md)** - Electron SDK (desktop wrapper, auth/join flows, module controllers, raw data)
- **[electron/SKILL.md](electron/SKILL.md)** - Electron complete navigation
- **[windows/SKILL.md](windows/SKILL.md)** - Windows SDK (C++ desktop applications, raw media access)
- **[windows/references/windows-reference.md](windows/references/windows-reference.md)** - Windows dependencies, Visual Studio setup, troubleshooting
- **[web/references/web.md](web/references/web.md)** - Web SDK (Component + Client View)
- **[web/references/web-tracking-id.md](web/references/web-tracking-id.md)** - Tracking ID configuration

### Features
- **[references/authorization.md](references/authorization.md)** - SDK JWT generation
- **[references/bot-authentication.md](references/bot-authentication.md)** - ZAK vs OBF vs JWT tokens for bots
- **[references/breakout-rooms.md](references/breakout-rooms.md)** - Programmatic breakout room management
- **[references/ai-companion.md](references/ai-companion.md)** - AI Companion controls in meetings
- **[references/webinars.md](references/webinars.md)** - Webinar SDK features
- **[references/forum-top-questions.md](references/forum-top-questions.md)** - Common forum question patterns (what to cover)
- **[references/triage-intake.md](references/triage-intake.md)** - What to ask first (turn vague reports into answers)
- **[references/signature-playbook.md](references/signature-playbook.md)** - Signature/root-cause playbook
- **[references/multiple-meetings.md](references/multiple-meetings.md)** - Joining multiple meetings / multiple instances
- **[references/troubleshooting.md](references/troubleshooting.md)** - Common issues and solutions

## Sample Repositories

### Official (by Zoom)

| Type | Repository | Stars |
|------|------------|-------|
| Linux Headless | [meetingsdk-headless-linux-sample](https://github.com/zoom/meetingsdk-headless-linux-sample) | 4 |
| Linux Raw Data | [meetingsdk-linux-raw-recording-sample](https://github.com/zoom/meetingsdk-linux-raw-recording-sample) | 0 |
| Web | [meetingsdk-web-sample](https://github.com/zoom/meetingsdk-web-sample) | 643 |
| Web NPM | [meetingsdk-web](https://github.com/zoom/meetingsdk-web) | 324 |
| React | [meetingsdk-react-sample](https://github.com/zoom/meetingsdk-react-sample) | 177 |
| Auth | [meetingsdk-auth-endpoint-sample](https://github.com/zoom/meetingsdk-auth-endpoint-sample) | 124 |
| Angular | [meetingsdk-angular-sample](https://github.com/zoom/meetingsdk-angular-sample) | 60 |
| Vue.js | [meetingsdk-vuejs-sample](https://github.com/zoom/meetingsdk-vuejs-sample) | 42 |

**Full list**: See [general/references/community-repos.md](../general/references/community-repos.md)

## Resources

- **Official docs**: https://developers.zoom.us/docs/meeting-sdk/
- **Developer forum**: https://devforum.zoom.us/

## Environment Variables

- See [references/environment-variables.md](references/environment-variables.md) for standardized `.env` keys and where to find each value.
````

</details>
