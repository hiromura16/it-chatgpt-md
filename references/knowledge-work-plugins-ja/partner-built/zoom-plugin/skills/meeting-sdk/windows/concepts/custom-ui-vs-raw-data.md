# カスタムUIへの2つのアプローチ:SDKレンダリングされた対の自己レンダリング

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/concepts/custom-ui-vs-raw-data.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/concepts/custom-ui-vs-raw-data.md`

# カスタムUIへの2つのアプローチ:SDKレンダリングされた対の自己レンダリング

> **スキル** : Zoom会議SDK(Windows) 
> **分類** : コンセプト 
> **プレシデント**: [カスタムUIアーキテクチャ](custom-ui-architecture.md), [未加工ビデオ捕獲](../examples/raw-video-capture.md)

## 概要

ZoomSDKでカスタムミーティングUIを作成するには、基本的には2つの異なる方法があります。どちらもカスタムUIモード( `ENABLE_CUSTOMIZED_UI_FLAG`)が必要ですが、ビデオをレンダリングする人によって異なります。

## アプローチ1:SDKレンダリング(ICustomizedVideoContainer)

SDK は、Direct3D を使用してウィンドウにビデオをレンダリングします。 レイアウトを制御すると、SDK はピクセルを制御します。

### 作品の使い方
``````text
Win32 ウィンドウ
  -> SDK は、内部で子 HWND を作成
    →SDKはD3D11を子供HWNDに書き込むビデオ
      -> 映像要素を位置づける SetPos(RECT) を呼び出す
``````

### 制御する
- 窓の作成、サイジング、位置
- 参加者が見える場所( `SetPos`)
- アクティブスピーカーとギャラリーのレイアウト
- 独自のUI制御(ボタン、ツールバー)
- 背景色( `SetBkColor`)

### SDK 制御
- 実際のビデオデコードとレンダリング
- D3Dパイプライン
- フレームのタイミング
- ビデオ品質/解像度のスケーリング

### キー API
- `CreateCustomizedUIMgr()` / `DestroyCustomizedUIMgr()`
- `ICustomizedUIMgr::CreateVideoContainer()` / `DestroyVideoContainer()`
- `ICustomizedVideoContainer::CreateVideoElement()`
- `IActiveVideoRenderElement::Start()` / `Stop()`
- `INormalVideoRenderElement::Subscribe(userId)`
- `IVideoRenderElement::SetPos(RECT)` / `Show()` / `Hide()`

### 最安値
- 標準的な会議の塗布
- ミーティングウィンドウをビデオで必要とするアプリ
- 急速な開発(コードを無くして下さい)
- ピクセルレベルのアクセスを必要としないとき

### 制限事項
- 未加工ビデオ フレームへのアクセス無し
- カスタムフィルタ/効果を適用できません
- 独自のグラフィックエンジンでビデオをレンダリングできません
- 個別のビデオを別のウィンドウに表示できません(要素は1つのコンテナ内の領域です)
- コンテナごとの単一のレンダリング面

---

## アプローチ2:自己レンダリング(IZoomSDKRenderer + 生データ)

参加者1人当たりのYUV420フレームを取得し、自分でレンダリングします。 最大制御。

### 作品の使い方
``````text
SDK は内部でビデオをデコードします
  -> IZoomSDKRendererDelegate:onRawDataFrameReceived(YUVRawDataI420*)
    -> 生ピクセルデータ(Y、U、V平面)を取得する
      -> 独自のエンジン(D3D11、OpenGL、GDIなど)でレンダリングできます。
``````

### 制御する
- アプローチ1、PLUSからすべて:
- 未加工ピクセル アクセス(YUV420 フレーム)
- 独自のレンダリングパイプライン(D3D11、OpenGL、Vulkan、GDIなど)
- カスタムビデオ処理(フィルタ、透かし、オーバーレイ、エフェクト)
- 参加者ごとの複数の別ウィンドウ
- 映像・映像
- 効果を応用した記録/ストリーミング
- 想像できるレイアウト

### SDK は提供致します
- としてデコードされたビデオ フレーム `YUVRawDataI420*`
- フレームメタデータ(幅、高さ、回転)
- パートごとのサブスクリプション

### キー API
- `createRenderer()` — 1人の参加者のためのレンダラーを作成します。
- `IZoomSDKRenderer::setRawDataResolution()` — 設定品質
- `IZoomSDKRenderer::subscribe(userId)` — 参加者にバインド
- `IZoomSDKRendererDelegate::onRawDataFrameReceived(YUVRawDataI420*)` — フレームコールバック
- `IZoomSDKRendererDelegate::onRawDataStatusChanged(RawDataStatus)` — ステータス変更
- 生の録音: `IMeetingRecordingController::StartRawRecording()`

### 最安値
- 注文のレンダリング エンジン
- ビデオ処理/効果
- 多窓レイアウト
- オーバーレイで録音
- アプリケーションのストリーミング
- コンピュータビジョン・研究

### 制限事項
- 書くためのコード(レンダリングをすべて処理する)
- YUV420をRGB/BGRAに表示するために変えなければならない
- フレームバッファとタイミングを管理する必要があります
- GPU が加速されていない場合、CPU使用率が高い
- 必須の呼び出し `StartRawRecording()` フレームの流れの前に

---

## アプローチ3:ハイブリッド(共にBoth Together)

同じアプリケーションで両方のアプローチを組み合わせることができます。

``````text
カスタムUIモードが有効
  |
  +--- 主要な会議ビューのためのICustomizedVideoContainer
  | (SDKレンダー、レイアウト)
  |
  +-- 特定の参加者のためのIZoomSDKRenderer
        (録画、処理、ポップアップウィンドウのフレームを描画)
``````

### ユースケース
- メインミーティングウィンドウでは、SDKレンダリング(効率的で簡単)を使用します。
- 透かしで録音するための生のフレームを同時キャプチャ
- 特定の参加者をカスタムレンダリングされたウィンドウにポップアップ表示
- コンピューターのビジョンを1人の参加者のフィードに、他の人が通常表示する

### 組み合わせる方法
1. 初期化 `ENABLE_CUSTOMIZED_UI_FLAG`
2. メインビューで`ICustomizedVideoContainer`を作成
3. お電話 `createRenderer()` + `subscribe()` 特定のユーザーに関する生データ
4. 両方同時に動くことができます

---

## 比較表

| 機能 | SDK レンダリング | 自己レンダリングされる | ハイブリッド |
|---------|-------------|---------------|--------|
| 未加工ピクセル アクセス | いいえ | はい | はい(選択されたユーザー) |
| カスタムフィルタ/効果 | いいえ | はい | はい(選択されたユーザー) |
| 複数の窓 | なし(コンテナ1個) | はい | はい |
| 人材の育成 | 最小限 | グレード | メディス |
| CPU使用量 | 低(SDKはD3Dを使用します) | ハイアー(GPUなし) | メディス |
| コード複雑性 | 低いです | グレード | メディス |
| レイアウトの柔軟性 | 地域別 | 無制限 | ミックス |
| アクティブスピーカートラッキング | ビルトイン( `VideoRenderElement_ACTIVE` ) | マニュアル | ミックス |
| スクリーンのシェアの表示 | ビルトイン( `ICustomizedShareRender` ) | 原発データからマニュアル | ミックス |
| 実装時間 | 営業品目 | 日报社(7月27日) | 時間 + 対象の生データ |

---

## 意思決定ガイド

**SDK レンダリング時に使用します。**
- ミーティングウィンドウをカスタムレイアウトで必要
- 自分のツールバー/コントロールを動画に追加したい
- 開発スピードの問題
- ビデオピクセルに触れる必要はありません

**セルフレンダリングをするときに使用します。**
- エフェクト/フィルタをビデオに適用する必要があります
- カスタムレンダリングエンジンの構築
- 別のウィンドウで参加者が必要
- パソコンのビジョン/MLを動画でやっています
- ピクセル制御をフルに必要

**ハイブリッドを使用する:**
- メインビューで簡単にSDKレンダリングをしたい
- しかし、特定の目的のために生のフレームが必要です(録画、1つのポップアップウィンドウなど)

---

**参照:**
- [カスタムUIアーキテクチャ](custom-ui-architecture.md) — 内部でSDKのレンダリングが機能する方法
- [カスタムUIビデオレンダリング例](../examples/custom-ui-video-rendering.md) — SDK レンダリングされたアプローチ
- [未加工ビデオ捕獲](../examples/raw-video-capture.md) — 自己レンダリングされたアプローチ

---

<details>
<summary>原文を開く</summary>

````text
# Two Approaches to Custom UI: SDK-Rendered vs Self-Rendered

> **Skill**: Zoom Meeting SDK (Windows)  
> **Category**: Concepts  
> **Prerequisite**: [Custom UI Architecture](custom-ui-architecture.md), [Raw Video Capture](../examples/raw-video-capture.md)

## Overview

There are two fundamentally different ways to build a custom meeting UI with the Zoom SDK. Both require Custom UI mode (`ENABLE_CUSTOMIZED_UI_FLAG`), but they differ in who renders the video.

## Approach 1: SDK-Rendered (ICustomizedVideoContainer)

The SDK renders video into your window using Direct3D. You control layout, the SDK controls pixels.

### How it works
```
Your Win32 Window
  -> SDK creates child HWND inside it
    -> SDK renders video via D3D11 into child HWND
      -> You call SetPos(RECT) to position video elements
```

### You control
- Window creation, sizing, positioning
- Which participants are visible and where (`SetPos`)
- Active speaker vs gallery layout
- Your own UI controls (buttons, toolbar)
- Background color (`SetBkColor`)

### SDK controls
- Actual video decoding and rendering
- D3D pipeline
- Frame timing
- Video quality / resolution scaling

### Key APIs
- `CreateCustomizedUIMgr()` / `DestroyCustomizedUIMgr()`
- `ICustomizedUIMgr::CreateVideoContainer()` / `DestroyVideoContainer()`
- `ICustomizedVideoContainer::CreateVideoElement()`
- `IActiveVideoRenderElement::Start()` / `Stop()`
- `INormalVideoRenderElement::Subscribe(userId)`
- `IVideoRenderElement::SetPos(RECT)` / `Show()` / `Hide()`

### Best for
- Standard meeting applications
- Apps that need a meeting window with video
- Rapid development (less code)
- When you don't need pixel-level access

### Limitations
- No access to raw video frames
- Cannot apply custom filters/effects
- Cannot render video in your own graphics engine
- Cannot pop individual videos into separate windows (elements are regions within one container)
- Single rendering surface per container

---

## Approach 2: Self-Rendered (IZoomSDKRenderer + Raw Data)

You get raw YUV420 frames per participant and render them yourself. Maximum control.

### How it works
```
SDK decodes video internally
  -> IZoomSDKRendererDelegate::onRawDataFrameReceived(YUVRawDataI420*)
    -> You get raw pixel data (Y, U, V planes)
      -> You render with your own engine (D3D11, OpenGL, GDI, etc.)
```

### You control
- Everything from Approach 1, PLUS:
- Raw pixel access (YUV420 frames)
- Your own rendering pipeline (D3D11, OpenGL, Vulkan, GDI, etc.)
- Custom video processing (filters, watermarks, overlays, effects)
- Multiple separate windows per participant
- Picture-in-picture
- Recording/streaming with effects applied
- Any layout imaginable

### SDK provides
- Decoded video frames as `YUVRawDataI420*`
- Frame metadata (width, height, rotation)
- Per-participant subscription

### Key APIs
- `createRenderer()` — creates a renderer for one participant
- `IZoomSDKRenderer::setRawDataResolution()` — set quality
- `IZoomSDKRenderer::subscribe(userId)` — bind to participant
- `IZoomSDKRendererDelegate::onRawDataFrameReceived(YUVRawDataI420*)` — frame callback
- `IZoomSDKRendererDelegate::onRawDataStatusChanged(RawDataStatus)` — status changes
- Raw recording: `IMeetingRecordingController::StartRawRecording()`

### Best for
- Custom rendering engines
- Video processing / effects
- Multi-window layouts
- Recording with overlays
- Streaming applications
- Research / computer vision

### Limitations
- More code to write (you handle all rendering)
- Must convert YUV420 to RGB/BGRA for display
- Must manage frame buffers and timing
- Higher CPU usage if not GPU-accelerated
- Must call `StartRawRecording()` before frames flow

---

## Approach 3: Hybrid (Both Together)

You can combine both approaches in the same application:

```
Custom UI mode enabled
  |
  +-- ICustomizedVideoContainer for main meeting view
  |     (SDK renders, you layout)
  |
  +-- IZoomSDKRenderer for specific participants
        (raw frames for recording, processing, pop-out windows)
```

### Use cases
- Main meeting window uses SDK rendering (efficient, easy)
- Simultaneously capture raw frames for recording with watermarks
- Pop out a specific participant into a custom-rendered window
- Apply computer vision to one participant's feed while showing others normally

### How to combine
1. Initialize with `ENABLE_CUSTOMIZED_UI_FLAG`
2. Create `ICustomizedVideoContainer` for the main view
3. Also call `createRenderer()` + `subscribe()` for raw data on specific users
4. Both can run simultaneously

---

## Comparison Table

| Feature | SDK-Rendered | Self-Rendered | Hybrid |
|---------|-------------|---------------|--------|
| Raw pixel access | No | Yes | Yes (selected users) |
| Custom filters/effects | No | Yes | Yes (selected users) |
| Multiple windows | No (regions in 1 container) | Yes | Yes |
| Rendering effort | Minimal | High | Medium |
| CPU usage | Low (SDK uses D3D) | Higher (unless GPU) | Medium |
| Code complexity | Low | High | Medium |
| Layout flexibility | RECT regions | Unlimited | Mix |
| Active speaker tracking | Built-in (`VideoRenderElement_ACTIVE`) | Manual | Mix |
| Screen share display | Built-in (`ICustomizedShareRender`) | Manual from raw data | Mix |
| Time to implement | Hours | Days | Hours + targeted raw data |

---

## Decision Guide

**Use SDK-Rendered when:**
- You just need a meeting window with custom layout
- You want to add your own toolbar/controls around the video
- Development speed matters
- You don't need to touch the video pixels

**Use Self-Rendered when:**
- You need to apply effects/filters to video
- You're building a custom rendering engine
- You need participants in separate windows
- You're doing computer vision / ML on the video
- You need full pixel control

**Use Hybrid when:**
- You want the easy SDK rendering for the main view
- But also need raw frames for specific purposes (recording, one pop-out window, etc.)

---

**See also:**
- [Custom UI Architecture](custom-ui-architecture.md) — How SDK rendering works internally
- [Custom UI Video Rendering Example](../examples/custom-ui-video-rendering.md) — SDK-rendered approach
- [Raw Video Capture](../examples/raw-video-capture.md) — Self-rendered approach
````

</details>
