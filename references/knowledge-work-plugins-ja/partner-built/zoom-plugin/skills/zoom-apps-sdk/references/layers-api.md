# Zoomアプリ SDK - レイヤー API リファレンス

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/references/layers-api.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/references/layers-api.md`

# Zoomアプリ SDK - レイヤー API リファレンス

レイヤー API を使用して、没入型ビデオレイアウトとカメラオーバーレイを作成できます。

## 概要

レイヤー API (v1.5) は、カスタムビジュアル体験のレンダリングモードを提供します。Zoom Client v5.10.6+ が必要です。

| モード | 説明 | ユースケース |
|------|-------------|----------|
| **チームメンバー** ( `immersive` + `person` 切り抜き) | 背景修正された参加者の切り口を持つキャンバス | Podcast、トークショー、教室 |
| **プレゼンテーション** ( `immersive` + `rectangle` 切り抜き) | キャンバスフル幅の参加者のビデオタイル | プレゼンテーション、ブランディング会議 |
| **アクセサリー** | ユーザーのカメラフィード(OSR)にオーバーレイ | ブランディング、名前タグ、エフェクト |
| **コントローラー** | レイヤーモードを調整するサイドバーアプリ | 上記のすべてのモードに必要な |

> **注意:** レイヤー API を使用する場合、アプリはマーケットプレイスの「没入型アプリ」として分類されます。

## 必須能力

``````text
await zoomSdk.config({
  capabilities: [
    'getRunningContext',
    'runRenderingContext', 'closeRenderingContext',
    'drawParticipant', 'clearParticipant',
    'drawImage', 'clearImage',
    'drawWebView', 'clearWebView',
    'postMessage', 'onMessage',
    'sendAppInvitationToAllParticipants',
    'onMyMediaChange',
    'onRenderedAppOpened'
  ],
  version: '0.16'
});
``````

> **ゴッチャ:** オフィシャルガイドリスト `clearWebview` ( 'v' の読み込み) を 1 つのコンフィグ例で指定します。 `clearWebView` (camelCase) は、実際のメソッド名にマッチする。

## 種類

### PixelValue

すべての位置/サイズパラメータは3つのフォーマットを受け入れます:

``````text
type PixelValue = `${string}px` | `${string}%` | number;
``````

| 形式 | 例 | 意味する |
|--------|---------|---------|
| `"Npx"` | `"100px"` | CSSリファレンスピクセル |
| `"N%"` | `"50%"` | コンテナ/ビューの割合 |
| `number` | `1280` | 生体的ピクセル |

### ParticipantCutoutShape

``````text
type ParticipantCutoutShape =
  | "person"             // v5.9.3+ — 背景をカット (AI のセグメンテーション)
  | "standard"           // v5.11.3+ — フルな無作画ビデオ(角)
  | "rectangle"          // v5.11.0+ — ラウンド長方形(30px)
  | "circle"             // v5.11.3+ — サークル
  | "square"             // v5.11.3+ — スクエア(30px)
  | "verticalRectangle"  // v5.11.3+ — 縦長方形(30px)
``````

丸角30pxの丸角は、すべての形状に `"standard"` 角を四角にしている。

### RenderingContextView

``````text
type RenderingContextView = "immersive" | "camera";
``````

## ライフサイクル

### レンダリングコンテキストを開始する

``````text
// チームモード(人切り) — 背景を取り除きます)
await zoomSdk.runRenderingContext({
  view: 'immersive',
  defaultCutout: 'person'
});

// プレゼンテーションモード(矩形切り出し — 背景を保持)
await zoomSdk.runRenderingContext({
  view: 'immersive',
  defaultCutout: 'rectangle'
});

// カメラモード(ビデオストリームのみ)
await zoomSdk.runRenderingContext({ view: 'camera' });
``````

**`runRenderingContext(options)`:**
- `view` (必須) `"immersive"` | `"camera"`
- `defaultCutout` (オプション): デフォルトのカットアウト形状をすべての`drawParticipant()`の呼び出しにこのコンテキストを設定します

### コンテキスト値の実行

| 背景 | 意味する |
|---------|---------|
| `inMeeting` | デフォルトサイドバーパネル |
| `inImmersive` | 没入型モード(チームまたはプレゼンテーション)で実行 |
| `inCamera` | 仮想カメラとして実行(画面のレンダリング) |

``````text
const { runningContext } = await zoomSdk.getRunningContext();
// runRenderingContext() が呼ばれるとき、context は自動的に変更されます。
``````

### コンテンツの更新

描画要素を移動、サイズ変更、または調整するには:最初にクリアしてから再描画します。

``````text
// 参加者の移動
await zoomSdk.clearParticipant({ participantUUID: uuid });
await zoomSdk.drawParticipant({ participantUUID: uuid, x: 100, y: 200, width: 640, height: 480, zIndex: 1 });
``````

> 常にクリア+再描画が解除されていない、

### オープニング

``````text
await zoomSdk.closeRenderingContext();
// サイドバーにアプリを返す、runContext は "inMeeting" になります。
``````

### 制約

- **ミーティングホスト** だけは、レンダリングコンテキストを没入型にセットできます。
- 一度に存在する**1つの没入型コンテキスト**のみ(2次試みはエラーで失敗します)
- **カメラモード+プレゼンテーションモードを同時に実行できます**
- ホストは使用しなければなりません `sendAppInvitationToAllParticipants` 参加者の他の参加者への移行
- `aomhost` パッケージがダウンロードする必要がある場合、 `runRenderingContext` は非成功を返します

## 描画方法

### drawParticipant

参加者の動画フィードをキャンバスに位置付けます。

``````text
drawParticipant(options: DrawParticipantOptions): Promise<GeneralMessageResponse>
``````

| パラメータ | 種類 | 既定値 | 説明 |
|-----------|------|---------|-------------|
| `participantUUID` | `string` | — | ミーティング固有の参加者識別子 |
| ~~`participantId`~~ | ~~`string`~~ | — | **DEPRECATED** — 利用 `participantUUID` |
| `x` | `PixelValue` | `"0px"` | 横の位置 |
| `y` | `PixelValue` | `"0px"` | 縦の位置 |
| `width` | `PixelValue` | `"100%"` | 幅(アスペクト比維持) |
| `height` | `PixelValue` | `"100%"` | 高さ(アスペクト比維持) |
| `zIndex` | `number` | `1` | 積み込み注文(上段=上) |
| `cutout` | `ParticipantCutoutShape` | コンテキストデフォルト | キュートアウト動作 (v5.9.3+) |
| `cameraModeMirroring` | `boolean` | `false` | カメラモードのミラービデオ(v5.13.5 +) |

**モードの相違:**
- **没入型:** 参加者の抽選は可能
- **カメラ:** 現在のユーザのみを描画できます(自分で)

``````text
// 没入型 — 参加者をカットアウトで引き出す
await zoomSdk.drawParticipant({
  participantUUID: 'uuid-from-getMeetingParticipants',
  x: 40, y: 100,
  width: 580, height: 500,
  zIndex: 1,
  cutout: 'person'
});

// カメラ — ミラーリングで自分を描きます
await zoomSdk.drawParticipant({
  participantUUID: myUUID,
  x: 0, y: 0,
  width: 1280, height: 720,
  zIndex: 1,
  cameraModeMirroring: true  // v5.13.5+
});
``````

### drawImage

静的画像(背景、オーバーレイ、境界)を描画します。

``````text
drawImage(options: DrawImageOptions): Promise<DrawImageResponse>
``````

| パラメータ | 種類 | 既定値 | 説明 |
|-----------|------|---------|-------------|
| `imageData` | `ImageData` | — | **必須.** 標準JS ImageDataオブジェクト(幅、高さ、ピクセルバイト) |
| `x` | `PixelValue` | `"0px"` | 横の位置 |
| `y` | `PixelValue` | `"0px"` | 縦の位置 |
| `zIndex` | `number` | `1` | 積み込み注文 |

**返品:** `{ imageId: string }` — このIDを`clearImage()`で使用してください。

> **重要:** `imageData` は、標準 JavaScript `ImageData` オブジェクト ([ `canvas.getImageData()` から]) で、ベース64 データ URL ではありません。

``````text
const canvas = document.createElement('canvas');
canvas.width = 1280;
canvas.height = 720;
const ctx = canvas.getContext('2d');
// ...キャンバスに描く...
const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);

const { imageId } = await zoomSdk.drawImage({
  imageData,
  x: 0, y: 0,
  zIndex: 0
});
``````

#### HiDPI 制約

`drawImage()` は、 **なし** HiDPI のイメージ サイズを直接支えて下さい。HiDPI/Retina のために:

1. スケール比率( `window.devicePixelRatio`)でキャンバスに描画する
2. 渡る時のx/y座標の比率を分岐させる`drawImage`
3. 縦横比と高さを保ち、
4. 必要事項 **タイル** フルスクリーン画像の画面

``````text
const dpr = window.devicePixelRatio || 1;
const canvas = document.createElement('canvas');
canvas.width = 1280 * dpr;
canvas.height = 720 * dpr;
const ctx = canvas.getContext('2d');
ctx.scale(dpr, dpr);
// ... 論理ピクセルで描画...
const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);

await zoomSdk.drawImage({
  imageData,
  x: 0, y: 0,
  zIndex: 0
});
``````

### drawWebView

レイヤーのキャンバス内のアプリのOSR(オフスクリーンレンダリング)Webビューを位置付けます。

``````text
drawWebView(options: DrawWebViewOptions): Promise<GeneralMessageResponse>
``````

| パラメータ | 種類 | 既定値 | 説明 |
|-----------|------|---------|-------------|
| `x` | `PixelValue` | `0` | OSRターゲットエリアの横位置 |
| `y` | `PixelValue` | `0` | OSRターゲットエリアの縦位置 |
| `width` | `PixelValue` | 完全なレンダリングの幅 | OSRターゲットエリアの幅 |
| `height` | `PixelValue` | 完全なレンダリングの高さ | OSRターゲットエリアの高さ |
| `zIndex` | `number` | `1` | 積み込み注文 |

> **⚠ ドキュメントの一貫性:** 公式Zoomガイドがショー `webviewId` パラメータは例で、TypeDoc 型定義 (v0.16.36) は **なし** 含めます。アプリごとに1つのWebviewしかないので、このパラメータはvestigialになるかもしれません。疑わしい場合は省略してください。

**webview がレンダリングする内容:** アプリのホーム URL を `zoomSdk.config()` で設定します。設定可能な URL ではなく、アプリの画面外レンダリングです。

**レンダリングコンテキストごとの 1 つの webview だけ。** 複数Webviewサポートはありません。

``````text
// カメラモードのフルスクリーンのWebview
const config = await zoomSdk.config({ /* ... */ });
await zoomSdk.runRenderingContext({ view: 'camera' });

await zoomSdk.drawWebView({
  x: 0,
  y: 0,
  width: config.media.renderTarget.width,   // デフォルト: 1280
  height: config.media.renderTarget.height,  // デフォルト: 720
  zIndex: 2
});
``````

``````text
// 部分的な webview オーバーレイ (カメラの 3 分の 1 番目の下)
await zoomSdk.drawWebView({
  x: 0,
  y: 480,
  width: 1280,
  height: 240,
  zIndex: 2
});
``````

#### Webビューコミュニケーション

サイドバーアプリとカメラ/没入型アプリは別々のインスタンスです。`postMessage()` と `onMessage` を使用して、それら間で通信します。

``````text
// Sidebarインスタンス → カメラインスタンス (connect() 不要)
zoomSdk.postMessage({ command: 'update-overlay', text: 'Q&A Time' });

// カメラインスタンスがリスニング
zoomSdk.addEventListener('onMessage', (eventInfo) => {
  if (eventInfo.command === 'update-overlay') {
    document.getElementById('overlay-text').textContent = eventInfo.text;
  }
});
``````

> **注意:** `connect()` レイヤー内のアプリ・ツー・アプリのメッセージングには必須ではありません。 `postMessage` は同じアプリのインスタンス間で動作します。

### クリアリング

``````text
// 参加者をクリア(非推奨の参加者ではなく、参加者UIDを使用)
await zoomSdk.clearParticipant({ participantUUID: 'uuid' });

// クリアイメージ(derawImageレスポンスからイメージを使用)
await zoomSdk.clearImage({ imageId: 'id-from-drawImage' });

// 明確な webview (それを隠す — アプリが実行し続けます)
await zoomSdk.clearWebView();
// Note: TypeDoc v0.16.36 はパラメーターが表示されない。
// ガイド例は、{ webviewId: "xxx" を提示しますが、これは古いかもしれません。
``````

## 座標系システム

- **起源:** 左上隅(0, 0)
- **X:** 右方向に増加
- **Y:** ダウンワードの増加
- **ユニット:** ピクセル変数 — サポート `"Npx"` , `"N%"` , または生 `number`

### 没入モード

- 座標は、会議のキャンバスに相対的にCSSピクセルです
- 異なるウィンドウサイズの自動スケーリング

### カメラモード

- 座標は、相対的に生ピクセルです `renderTarget` 寸法:
- デフォルトレンダーターゲット:1280×720(設定可能)
- 経由のアクセス: `config.media.renderTarget.width` / `.height`

``````text
const config = await zoomSdk.config({ /* ... */ });
const rtWidth = config.media.renderTarget.width;   // e.g. 1280
const rtHeight = config.media.renderTarget.height;  // e.g. 720
``````

## Z-Index の層

``````text
zIndex: 2+ ─ WebViews、インタラクティブなオーバーレイ (トップ)
zIndex: 1 ─ 参加動画
zIndex: 0 ─背景画像(ボトム)
``````

zIndex の値を上回る。3つの要素タイプ(participant、イメージ、webview)は同じ z-index 空間を共有し、重複することができます。

## イベント情報

### onRenderedAppOpened

レンダリングコンテキストが準備できたら、火をつけます。CESF がカメラモードで初期化される最高の信号です。

``````text
zoomSdk.addEventListener('onRenderedAppOpened', () => {
  // ドローを呼び出して安全パートピート、ドローイメージ、ドローウェブビュー
});
``````

### onMyMediaChange

ユーザーの動画変更(カメラスイッチ、Original Ratio)がトグル、HDの切り替えを解除すると、火災が発生します。 ソースビデオのデバイスピクセル寸法を返します。

``````text
zoomSdk.addEventListener('onMyMediaChange', (event) => {
  // event.media.video.width / height — ソースビデオのデバイスピクセル
  // 必要に応じてレイアウトを赤化
});
``````

### 窓のサイズ(没入型のみ)

Zoom会議ウィンドウが再サイズされると、アプリは参加者/画像の移動とサイズ変更をしなければなりません。カメラモード(固定レンダーターゲット)には関係ありません。

## 没入モードとカメラモード

| ビジョン | 没入型 | アクセサリー |
|--------|-----------|--------|
| 範囲 | 会議のビューを全体的に見る | ユーザーのカメラのみ |
| drawParticipant | 参加者全員 | セルフのみ |
| drawImage | はい | はい |
| drawWebView | はい | はい |
| 誰がそれを見るか | 参加者全員 | ユーザーのフィードですべて表示 |
| ブラウザエンジン | スタンダードWebView | CEF(Chromium Embedded Framework)の仕様 |
| レンダリング | 画面上の | オフスクリーン(OSR) |
| 座標空間 | CSS ピクセル | 生ピクセル(renderTarget) |
| 同時通訳 | 一度に1つの没入 | プレゼンテーションモードで実行できます |

## カメラモード: CEF の競争の状態

カメラモードは初期化に時間がかかるCEFを使用します。呼び出しを描画しても、呼び出しが早く呼び出せない場合に失敗する可能性があります。

**最良のアプローチ: `onRenderedAppOpened` を listen します。**

``````text
zoomSdk.addEventListener('onRenderedAppOpened', async () => {
  await zoomSdk.drawWebView({ x: 0, y: 0, width: 1280, height: 720, zIndex: 2 });
});
``````

**Fallback: 指数関数的なバックオフで再試行する:**

``````text
async function drawWithRetry(drawFn, maxRetries = 5) {
  for (let i = 0; i < maxRetries; i++) {
    try {
      await drawFn();
      return;
    } catch (error) {
      if (i === maxRetries - 1) throw error;
      await new Promise(r => setTimeout(r, 200 * Math.pow(2, i)));
    }
  }
}
``````

**代替:実行中のコンテキストをチェック:**

``````text
const { runningContext } = await zoomSdk.getRunningContext();
if (runningContext === 'inCamera') {
  // CEFは、引くために安全準備が整っています
}
``````

## パフォーマンスのヒント

- アニメーションに `requestAnimationFrame` を使用する
- ドローコールの最小化(可能な場合のバッチ更新)
- プレレンダリングの複雑な背景を単一のキャンバスイメージデータに
- zIndex 値が低く保って下さい(0-10 範囲)
- 未使用の要素を取り除き、リソースを解放
- バックエンドのハードウェアのテスト
- フルスクリーン画像の場合:画面をタイル化(HiDPI制限)

## 例: 2 パーソン Podcast レイアウト

``````text
// 背景:
const canvas = document.createElement('canvas');
canvas.width = 1280;
canvas.height = 720;
const ctx = canvas.getContext('2d');
const gradient = ctx.createLinearGradient(0, 0, 1280, 720);
gradient.addColorStop(0, '#1a1a2e');
gradient.addColorStop(1, '#16213e');
ctx.fillStyle = gradient;
ctx.fillRect(0, 0, 1280, 720);
const imageData = ctx.getImageData(0, 0, 1280, 720);

await zoomSdk.drawImage({ imageData, x: 0, y: 0, zIndex: 0 });

// ホスト(左) — 人切り抜きが背景を取り除きます
await zoomSdk.drawParticipant({
  participantUUID: hostUUID,
  x: 40, y: 100, width: 580, height: 500,
  zIndex: 1, cutout: 'person'
});

// ゲスト(右)
await zoomSdk.drawParticipant({
  participantUUID: guestUUID,
  x: 660, y: 100, width: 580, height: 500,
  zIndex: 1, cutout: 'person'
});
``````

## バージョン履歴

| 機能 | クライアントバージョン | SDKバージョン |
|---------|---------------|-------------|
| コアレイヤー API | 5.9.0 | 0.16 |
| `cutout: "person"` | 5.9.3 | 0.16 |
| `cutout: "rectangle"` | 5.11.0 | 0.16 |
| `cutout: "circle"`, `"square"`, `"verticalRectangle"` | 5.11.3 | 0.16 |
| `drawWebView()` / `clearWebView()` | 5.10.6 | 0.16.11+ |
| カメラモード | 5.13.1 | 0.16 |
| `cameraModeMirroring` | 5.13.5 | 0.16 |

## 参考資料

- **レイヤー API ドキュメント**: https://developers.zoom.us/docs/zoom-apps/guides/layers-api/
- **API の使用**: https://developers.zoom.us/docs/zoom-apps/guides/layers-using-api/
- **UIの操作**: https://developers.zoom.us/docs/zoom-apps/guides/layers-manipulating-ui/
- **カメラモード docs**: https://developers.zoom.us/docs/zoom-apps/guides/camera-mode/
- **サンプルアプリ**: https://github.com/zoom/zoomapps-customlayout-js
- **SDK TypeDoc(SDKタイプドキュメント)**: https://appssdk.zoom.us/classes/ZoomSdk.ZoomSdk.html
- **没入型例**: [../examples/layers-immersive.md](../examples/layers-immersive.md)
- **カメラ例**: [../examples/layers-camera.md](../examples/layers-camera.md)

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Apps SDK - Layers API Reference

Build immersive video layouts and camera overlays using the Layers API.

## Overview

The Layers API (v1.5) provides rendering modes for custom visual experiences. Requires Zoom Client v5.10.6+.

| Mode | Description | Use Case |
|------|-------------|----------|
| **Team** (`immersive` + `person` cutout) | Canvas with background-removed participant cutouts | Podcast, talk show, classroom |
| **Presentation** (`immersive` + `rectangle` cutout) | Canvas with full-width participant video tiles | Presentations, branded meetings |
| **Camera** | Overlay on user's own camera feed (OSR) | Branding, name tags, effects |
| **Controller** | Sidebar app that coordinates Layers modes | Required for all modes above |

> **Note:** When using the Layers API, your app is categorized as an "Immersive App" on the Marketplace.

## Required Capabilities

```javascript
await zoomSdk.config({
  capabilities: [
    'getRunningContext',
    'runRenderingContext', 'closeRenderingContext',
    'drawParticipant', 'clearParticipant',
    'drawImage', 'clearImage',
    'drawWebView', 'clearWebView',
    'postMessage', 'onMessage',
    'sendAppInvitationToAllParticipants',
    'onMyMediaChange',
    'onRenderedAppOpened'
  ],
  version: '0.16'
});
```

> **Gotcha:** The official guide lists `clearWebview` (lowercase 'v') in one config example. Use `clearWebView` (camelCase) to match the actual method name.

## Types

### PixelValue

All position/size parameters accept three formats:

```typescript
type PixelValue = `${string}px` | `${string}%` | number;
```

| Format | Example | Meaning |
|--------|---------|---------|
| `"Npx"` | `"100px"` | CSS reference pixels |
| `"N%"` | `"50%"` | Percentage of container/view |
| `number` | `1280` | Raw physical pixels |

### ParticipantCutoutShape

```typescript
type ParticipantCutoutShape =
  | "person"             // v5.9.3+  — Cut out background (AI segmentation)
  | "standard"           // v5.11.3+ — Full uncropped video (squared corners)
  | "rectangle"          // v5.11.0+ — Rounded rectangle (30px radius)
  | "circle"             // v5.11.3+ — Circle
  | "square"             // v5.11.3+ — Square (30px radius)
  | "verticalRectangle"  // v5.11.3+ — Vertical rectangle (30px radius)
```

All shapes have 30px rounded corners except `"standard"` which has squared corners.

### RenderingContextView

```typescript
type RenderingContextView = "immersive" | "camera";
```

## Lifecycle

### Starting a Rendering Context

```javascript
// Team mode (person cutout — removes backgrounds)
await zoomSdk.runRenderingContext({
  view: 'immersive',
  defaultCutout: 'person'
});

// Presentation mode (rectangle cutout — keeps backgrounds)
await zoomSdk.runRenderingContext({
  view: 'immersive',
  defaultCutout: 'rectangle'
});

// Camera mode (affects only your video stream)
await zoomSdk.runRenderingContext({ view: 'camera' });
```

**`runRenderingContext(options)`:**
- `view` (required): `"immersive"` | `"camera"`
- `defaultCutout` (optional): Sets the default cutout shape for all `drawParticipant()` calls in this context

### Running Context Values

| Context | Meaning |
|---------|---------|
| `inMeeting` | Default sidebar panel |
| `inImmersive` | Running in immersive mode (team or presentation) |
| `inCamera` | Running as virtual camera (off-screen rendering) |

```javascript
const { runningContext } = await zoomSdk.getRunningContext();
// runningContext changes automatically when runRenderingContext() is called
```

### Updating Content

To move, resize, or adjust a drawn element: clear it first, then redraw.

```javascript
// Move a participant
await zoomSdk.clearParticipant({ participantUUID: uuid });
await zoomSdk.drawParticipant({ participantUUID: uuid, x: 100, y: 200, width: 640, height: 480, zIndex: 1 });
```

> There is no in-place update — always clear + redraw.

### Closing

```javascript
await zoomSdk.closeRenderingContext();
// Returns app to sidebar, runningContext becomes "inMeeting"
```

### Constraints

- Only a **meeting host** can set the rendering context to immersive
- Only **one immersive context** can exist at a time (second attempt fails with error)
- **Camera mode + Presentation mode can run simultaneously**
- Host must use `sendAppInvitationToAllParticipants` to transition other participants
- If `aomhost` package needs download, `runRenderingContext` returns non-success

## Drawing Methods

### drawParticipant

Position a participant's video feed on the canvas.

```typescript
drawParticipant(options: DrawParticipantOptions): Promise<GeneralMessageResponse>
```

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `participantUUID` | `string` | — | Meeting-specific participant identifier |
| ~~`participantId`~~ | ~~`string`~~ | — | **DEPRECATED** — use `participantUUID` |
| `x` | `PixelValue` | `"0px"` | Horizontal position |
| `y` | `PixelValue` | `"0px"` | Vertical position |
| `width` | `PixelValue` | `"100%"` | Width (aspect ratio maintained) |
| `height` | `PixelValue` | `"100%"` | Height (aspect ratio maintained) |
| `zIndex` | `number` | `1` | Stacking order (higher = on top) |
| `cutout` | `ParticipantCutoutShape` | context default | Cutout behavior (v5.9.3+) |
| `cameraModeMirroring` | `boolean` | `false` | Mirror video in camera mode (v5.13.5+) |

**Mode differences:**
- **Immersive:** Can draw any participant
- **Camera:** Can only draw current user (self)

```javascript
// Immersive — draw any participant with person cutout
await zoomSdk.drawParticipant({
  participantUUID: 'uuid-from-getMeetingParticipants',
  x: 40, y: 100,
  width: 580, height: 500,
  zIndex: 1,
  cutout: 'person'
});

// Camera — draw self with mirroring
await zoomSdk.drawParticipant({
  participantUUID: myUUID,
  x: 0, y: 0,
  width: 1280, height: 720,
  zIndex: 1,
  cameraModeMirroring: true  // v5.13.5+
});
```

### drawImage

Draw static images (backgrounds, overlays, borders).

```typescript
drawImage(options: DrawImageOptions): Promise<DrawImageResponse>
```

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `imageData` | `ImageData` | — | **Required.** Standard JS ImageData object (width, height, pixel bytes) |
| `x` | `PixelValue` | `"0px"` | Horizontal position |
| `y` | `PixelValue` | `"0px"` | Vertical position |
| `zIndex` | `number` | `1` | Stacking order |

**Returns:** `{ imageId: string }` — use this ID with `clearImage()`.

> **Important:** `imageData` is a standard JavaScript `ImageData` object (from `canvas.getImageData()`), NOT a base64 data URL.

```javascript
const canvas = document.createElement('canvas');
canvas.width = 1280;
canvas.height = 720;
const ctx = canvas.getContext('2d');
// ... draw on canvas ...
const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);

const { imageId } = await zoomSdk.drawImage({
  imageData,
  x: 0, y: 0,
  zIndex: 0
});
```

#### HiDPI Constraints

`drawImage()` does **not** directly support HiDPI image sizes. For HiDPI/Retina:

1. Draw to canvas using the scaling ratio (`window.devicePixelRatio`)
2. Divide out the ratio for x/y coordinates when passing to `drawImage`
3. Keep the ratio for width and height
4. You may need to **tile** the screen for full-screen images

```javascript
const dpr = window.devicePixelRatio || 1;
const canvas = document.createElement('canvas');
canvas.width = 1280 * dpr;
canvas.height = 720 * dpr;
const ctx = canvas.getContext('2d');
ctx.scale(dpr, dpr);
// ... draw at logical pixels ...
const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);

await zoomSdk.drawImage({
  imageData,
  x: 0, y: 0,
  zIndex: 0
});
```

### drawWebView

Position the app's OSR (Off-Screen Rendering) webview within the Layers canvas.

```typescript
drawWebView(options: DrawWebViewOptions): Promise<GeneralMessageResponse>
```

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `x` | `PixelValue` | `0` | Horizontal position in OSR target area |
| `y` | `PixelValue` | `0` | Vertical position in OSR target area |
| `width` | `PixelValue` | full rendering width | Width in OSR target area |
| `height` | `PixelValue` | full rendering height | Height in OSR target area |
| `zIndex` | `number` | `1` | Stacking order |

> **⚠ Documentation inconsistency:** The official Zoom guides show a `webviewId` parameter in examples, but the TypeDoc type definition (v0.16.36) does **not** include it. Since there is only one webview per app, this parameter may be vestigial. If in doubt, omit it.

**What the webview renders:** Your app's home URL as configured in `zoomSdk.config()`. It's an off-screen rendering of your app — not a configurable URL.

**Only one webview per rendering context.** There is no multi-webview support.

```javascript
// Full-screen webview in camera mode
const config = await zoomSdk.config({ /* ... */ });
await zoomSdk.runRenderingContext({ view: 'camera' });

await zoomSdk.drawWebView({
  x: 0,
  y: 0,
  width: config.media.renderTarget.width,   // Default: 1280
  height: config.media.renderTarget.height,  // Default: 720
  zIndex: 2
});
```

```javascript
// Partial webview overlay (bottom third of camera)
await zoomSdk.drawWebView({
  x: 0,
  y: 480,
  width: 1280,
  height: 240,
  zIndex: 2
});
```

#### Webview Communication

The sidebar app and the camera/immersive app are separate instances. Use `postMessage()` and `onMessage` to communicate between them:

```javascript
// Sidebar instance → Camera instance (no connect() required)
zoomSdk.postMessage({ command: 'update-overlay', text: 'Q&A Time' });

// Camera instance listens
zoomSdk.addEventListener('onMessage', (eventInfo) => {
  if (eventInfo.command === 'update-overlay') {
    document.getElementById('overlay-text').textContent = eventInfo.text;
  }
});
```

> **Note:** `connect()` is NOT required for app-to-app messaging in Layers. `postMessage` works between instances of the same app.

### Clearing

```javascript
// Clear participant (use participantUUID, not the deprecated participantId)
await zoomSdk.clearParticipant({ participantUUID: 'uuid' });

// Clear image (use imageId from drawImage response)
await zoomSdk.clearImage({ imageId: 'id-from-drawImage' });

// Clear webview (hides it — app continues running)
await zoomSdk.clearWebView();
// Note: TypeDoc v0.16.36 shows no parameters.
// Guide examples show { webviewId: "xxx" } but this may be outdated.
```

## Coordinate System

- **Origin:** Top-left corner (0, 0)
- **X:** Increases rightward
- **Y:** Increases downward
- **Units:** PixelValue — supports `"Npx"`, `"N%"`, or raw `number`

### Immersive Mode

- Coordinates are CSS pixels relative to the meeting canvas
- Automatic scaling for different window sizes

### Camera Mode

- Coordinates are raw pixels relative to `renderTarget` dimensions
- Default renderTarget: 1280×720 (configurable)
- Access via: `config.media.renderTarget.width` / `.height`

```javascript
const config = await zoomSdk.config({ /* ... */ });
const rtWidth = config.media.renderTarget.width;   // e.g. 1280
const rtHeight = config.media.renderTarget.height;  // e.g. 720
```

## Z-Index Layering

```
zIndex: 2+  ─  WebViews, interactive overlays (top)
zIndex: 1   ─  Participant videos
zIndex: 0   ─  Background images (bottom)
```

Higher zIndex values render on top. All three element types (participant, image, webview) share the same z-index space and can overlap.

## Events

### onRenderedAppOpened

Fires when the rendering context is ready. Best signal that CEF is initialized in camera mode.

```javascript
zoomSdk.addEventListener('onRenderedAppOpened', () => {
  // Safe to call drawParticipant, drawImage, drawWebView
});
```

### onMyMediaChange

Fires when the user's video changes (camera switch, "Original ratio" toggle, "HD" toggle). Returns device pixel dimensions of the source video.

```javascript
zoomSdk.addEventListener('onMyMediaChange', (event) => {
  // event.media.video.width / height — device pixels of source video
  // Redraw your layout if needed
});
```

### Window Resize (Immersive Only)

When the Zoom meeting window is resized, the app must move and resize participants/images. Not relevant to Camera Mode (fixed renderTarget).

## Immersive Mode vs Camera Mode

| Aspect | Immersive | Camera |
|--------|-----------|--------|
| Scope | Entire meeting view | User's camera only |
| drawParticipant | Any participant | Self only |
| drawImage | Yes | Yes |
| drawWebView | Yes | Yes |
| Who sees it | All participants | All see it on this user's feed |
| Browser engine | Standard WebView | CEF (Chromium Embedded Framework) |
| Rendering | On-screen | Off-screen (OSR) |
| Coordinate space | CSS pixels | Raw pixels (renderTarget) |
| Simultaneous | One immersive at a time | Can run with Presentation mode |

## Camera Mode: CEF Race Condition

Camera mode uses CEF which takes time to initialize. Draw calls may fail if called too early.

**Best approach: Listen for `onRenderedAppOpened`:**

```javascript
zoomSdk.addEventListener('onRenderedAppOpened', async () => {
  await zoomSdk.drawWebView({ x: 0, y: 0, width: 1280, height: 720, zIndex: 2 });
});
```

**Fallback: Retry with exponential backoff:**

```javascript
async function drawWithRetry(drawFn, maxRetries = 5) {
  for (let i = 0; i < maxRetries; i++) {
    try {
      await drawFn();
      return;
    } catch (error) {
      if (i === maxRetries - 1) throw error;
      await new Promise(r => setTimeout(r, 200 * Math.pow(2, i)));
    }
  }
}
```

**Alternative: Check running context:**

```javascript
const { runningContext } = await zoomSdk.getRunningContext();
if (runningContext === 'inCamera') {
  // CEF is ready, safe to draw
}
```

## Performance Tips

- Use `requestAnimationFrame` for animations
- Minimize draw calls (batch updates when possible)
- Pre-render complex backgrounds to a single canvas ImageData
- Keep zIndex values low (0-10 range)
- Clear unused elements to free resources
- Test on lower-end hardware
- For full-screen images: tile the screen (HiDPI limitation)

## Example: Two-Person Podcast Layout

```javascript
// Background
const canvas = document.createElement('canvas');
canvas.width = 1280;
canvas.height = 720;
const ctx = canvas.getContext('2d');
const gradient = ctx.createLinearGradient(0, 0, 1280, 720);
gradient.addColorStop(0, '#1a1a2e');
gradient.addColorStop(1, '#16213e');
ctx.fillStyle = gradient;
ctx.fillRect(0, 0, 1280, 720);
const imageData = ctx.getImageData(0, 0, 1280, 720);

await zoomSdk.drawImage({ imageData, x: 0, y: 0, zIndex: 0 });

// Host (left) — person cutout removes background
await zoomSdk.drawParticipant({
  participantUUID: hostUUID,
  x: 40, y: 100, width: 580, height: 500,
  zIndex: 1, cutout: 'person'
});

// Guest (right)
await zoomSdk.drawParticipant({
  participantUUID: guestUUID,
  x: 660, y: 100, width: 580, height: 500,
  zIndex: 1, cutout: 'person'
});
```

## Version History

| Feature | Client Version | SDK Version |
|---------|---------------|-------------|
| Core Layers API | 5.9.0 | 0.16 |
| `cutout: "person"` | 5.9.3 | 0.16 |
| `cutout: "rectangle"` | 5.11.0 | 0.16 |
| `cutout: "circle"`, `"square"`, `"verticalRectangle"` | 5.11.3 | 0.16 |
| `drawWebView()` / `clearWebView()` | 5.10.6 | 0.16.11+ |
| Camera Mode | 5.13.1 | 0.16 |
| `cameraModeMirroring` | 5.13.5 | 0.16 |

## Resources

- **Layers API docs**: https://developers.zoom.us/docs/zoom-apps/guides/layers-api/
- **Using the API**: https://developers.zoom.us/docs/zoom-apps/guides/layers-using-api/
- **Manipulating UI**: https://developers.zoom.us/docs/zoom-apps/guides/layers-manipulating-ui/
- **Camera Mode docs**: https://developers.zoom.us/docs/zoom-apps/guides/camera-mode/
- **Sample app**: https://github.com/zoom/zoomapps-customlayout-js
- **SDK TypeDoc**: https://appssdk.zoom.us/classes/ZoomSdk.ZoomSdk.html
- **Immersive example**: [../examples/layers-immersive.md](../examples/layers-immersive.md)
- **Camera example**: [../examples/layers-camera.md](../examples/layers-camera.md)
````

</details>
