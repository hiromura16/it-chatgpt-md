# カスタムUIアーキテクチャ — 実際にどのように機能するか

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/concepts/custom-ui-architecture.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/concepts/custom-ui-architecture.md`

# カスタムUIアーキテクチャ — 実際にどのように機能するか

> **スキル** : Zoom会議SDK(Windows) 
> **分類** : コンセプト 
> **プレシデント**: [SDK 建築パターン](sdk-architecture-pattern.md)

## 概要

カスタムUIモードでは、SDKのデフォルトのミーティングUIではなく、OWNミーティングウィンドウを作成できます。SDKはDirect3Dを使用して画面にビデオをレンダリングしますが、すべてのレイアウト、ウィンドウ管理、UI要素を制御できます。

**つまり「HWNDハイジャック」ではありません。** SDKは、親ウィンドウ内の子ウィンドウを作成し、独自のD3Dパイプラインを使用してレンダーします。 ウィンドウとWndProcは、未処理のままです。

## カスタムUIモードを有効にする

SDK の初期化中に `ENABLE_CUSTOMIZED_UI_FLAG` を設定:

``````text
InitParam initParam;
initParam.strWebDomain = L"https://zoom.us";
initParam.emLanguageID = LANGUAGE_English;

// CRITICAL: カスタムUIモードを有効にして下さい
initParam.obConfigOpts.optionalFeatures = ENABLE_CUSTOMIZED_UI_FLAG;

SDKError err = InitSDK(initParam);
``````

このフラグがなければ、SDK は独自の既定のミーティングウィンドウを作成します。それでは、SDK は UI を作成せず、すべての機能を提供しなければなりません。

## 社内アーキテクチャ

``````text
窓(窓) WS_OVERLAPPEDWINDOW ) — あなた自身がこれを所有している、あなたのWndProc
  |
  +-- [SDK チャイルド HWND] — CreateVideoContainer() によって内部で作成
       | - SDKはWndProcを所有しています
       | - D3D11 スワップチェーンがこの子供HWNDに拘束
       | - 1つの表面にすべてのビデオを合成します
       |
       +-- VideoElement:アクティブ(論理的RECT領域、ウィンドウなし)
       +-- VideoElement: Normal0 (論理RECT領域、ウィンドウなし)
       +-- VideoElement: Normal1(論理的RECT領域、ウィンドウなし)
       +-- ...
  |
  +-- [SDK 共有用 子供 HWND] — CreateShareRender() によって作成
       | - スクリーンシェアコンテンツの分割D3D表面
       | - DWM 再同期のための HandleWindowsMoveMsg() を要求して下さい
``````

### 重要な建築事実

1. **`CreateVideoContainer(hParentWnd, rc)`** — SDK は、親の中で **チャイルドHWND** 作成されます。この子 HWND を直接確認または管理することはありません。

2. **ビデオ要素は別ウィンドウではありません** — それらは、単一のD3D表面内で **論理レンダー領域** です。 `SetPos(RECT)` は、コンテナ内の各ビデオテクスチャを配置するSDKのコンポジタを指示します。

3. **アプリはZEROレンダリングを行います** — いいえ `WM_PAINT` , GDI 呼び出しなし, いいえ `BitBlt` . SDK は、内部で描画するビデオの 100% を処理します。.

## レンダリング技術

SDK は、複数のレンダーバックエンドをサポートし、`InitParam.renderOpts.videoRenderMode` で設定可能:

``````text
enum ZoomSDKVideoRenderMode {
    ZoomSDKVideoRenderMode_None = 0,       // 自動 (デフォルト)
    ZoomSDKVideoRenderMode_Auto,
    ZoomSDKVideoRenderMode_D3D11EnableFLIP, // D3D11 DXGI フリップモデル (ベスト)
    ZoomSDKVideoRenderMode_D3D11,           // D3D11標準
    ZoomSDKVideoRenderMode_D3D9,            // D3D9フォールバック
    ZoomSDKVideoRenderMode_GDI,             // GDIソフトウェアフォールバック(VM)
};
``````

**ヒアーキシー** : D3D11 FLIP > D3D11 > D3D9 > GDI

D3D11 FLIPモデルは `DXGI_SWAP_EFFECT_FLIP_SEQUENTIAL` 専用子供HWND(子供ウィンドウアーキテクチャの確認)が必要です。

## なぜonWindowMsgNotificationの試験

SDKの子HWNDは、独自のWndProcを持っています **入力メッセージの傍受** . 親ウィンドウのWndProcは、ビデオエリアに着陸するマウス/キーボードイベントが表示されない。SDKはコールバックを通してあなたに転送します。

``````text
転送されたメッセージ:
  WM_MOUSEMOVE, WM_MOUSEENTER, WM_MOUSELEAVE,
  WM_LBUTTONDOWN, WM_LBUTTONUP, WM_RBUTTONUP,
  WM_LBUTTONDBLCLK, WM_KEYDOWN
``````

ビデオのクリック(例:参加者をクリックして選択してください)を処理する必要がある場合は、親のWndProcではなく`onWindowMsgNotification`で処理する必要があります。

## なぜ HandleWindowsMoveMsg() の試験者 (共有レンダリングのみ)

``````text
// ICustomizedShareRender のみ
virtual SDKError HandleWindowsMoveMsg() = 0;
``````

Direct3D を使うと、スワップチェーンのプレゼンテーションは DWM (Desktop Window Manager) の構成でウィンドウの画面位置に結び付けられます。親ウィンドウが移動したときに:

1. 子HWNDが自動的に動かします
2. D3D スワップチェーンを BUT すると、DWM の表面座標がすぐに更新されない
3. これにより「ゴーストフレーム」/「スタレ組成」が生じる

`HandleWindowsMoveMsg()` SDK は、新しい座標で再表現する機能を示します。

**これは `ICustomizedShareRender` にのみ存在します。** , ない `ICustomizedVideoContainer` — 映像コンテナは、内部でこの処理をしたり、この問題がないFLIPモデルを使用する可能性があります。

## HasLicense() チェック

`ICustomizedUIMgr` インターフェイスは `HasLicense()` メソッドです。公式 SDK デモでは、ハードゲートとしてチェックします。

``````text
SDKError err = m_pCustomUIMgr->HasLicense();
if (err != SDKERR_SUCCESS) {
    // デモのボアはこちら
}
``````

慣行では、現代のSDKライセンスはデフォルトでカスタムUIを含む場合があります。警告をログにしても安全ですが、失敗すると続行します。つまり、ライセンスが本当に欠落しているとSDKは実際のAPI呼び出しのエラーを返します。

## カスタムUIオブジェクトのライフサイクル

### 作成順序(会議の接続をあけること):
1. `CreateCustomizedUIMgr(&pMgr)` — グローバルで、マネージャーを作成
2. `pMgr->SetEvent(&listener)` — 通知を破壊するために登録
3. `pMgr->CreateVideoContainer(&pContainer, hParentWnd, rc)` — レンダリング面を作成する
4. `pContainer->SetEvent(&containerListener)` — レイアウト/レンダリングイベントの登録
5. `pContainer->Show()` / `SetBkColor()` — 外観の構成
6. `pContainer->CreateVideoElement(&pElement, type)` — レンダリングスロットを作成する

### 破壊命令順序(会合の端時):
1. `pContainer->DestroyAllVideoElement()` — レンダースロットをすべて削除
2. `pMgr->DestroyVideoContainer(pContainer)` — レンダリング面を破壊する
3. `pMgr->DestroyShareRender(pShareRender)` — 作成時に共有レンダーを破壊する
4. `DestroyCustomizedUIMgr(pMgr)` — グローバルクリーンアップ

### 重要:SDKは、コンテナを自分で破壊する(例、ミーティングエンド)。そのため `ICustomizedUIMgrEvent` とある `onVideoContainerDestroyed` とりあえず `onShareRenderDestroyed` コールバック — なので、ポインタを除外できます。

## ビデオ要素タイプ

### 活動的なスピーカー要素( `VideoRenderElement_ACTIVE` )
- 現在、誰が話しているか自動フォロー
- 特定のユーザーを購読する必要はありません
- コール `Start()` 開始, `Stop()` 停止する

``````text
IVideoRenderElement* pElement = nullptr;
pContainer->CreateVideoElement(&pElement, VideoRenderElement_ACTIVE);
IActiveVideoRenderElement* pActive = dynamic_cast<IActiveVideoRenderElement*>(pElement);
pActive->SetPos(rect);
pActive->Show();
pActive->Start();
``````

### ノーマルエレメント(Normal Element) `VideoRenderElement_NORMAL` )
- 特定の参加者のビデオを表示
- 必須の呼び出し `Subscribe(userId)` ユーザに結合する
- 解像度の設定 `SetResolution()`

``````text
IVideoRenderElement* pElement = nullptr;
pContainer->CreateVideoElement(&pElement, VideoRenderElement_NORMAL);
INormalVideoRenderElement* pNormal = dynamic_cast<INormalVideoRenderElement*>(pElement);
pNormal->Subscribe(userId);
pNormal->SetResolution(VideoRenderResolution_360p);
pNormal->SetPos(rect);
pNormal->Show();
``````

### プレビュー要素() `VideoRenderElement_PREVIEW` )
- 参加前にローカルカメラプレビューを表示します
- 事前ミーティングカメラのセットアップに使用されます

## レイアウト管理

動画要素の位置は**コンテナのクライアントエリアに相対的に RECTs**で、画面座標ではなく、

コンテナが`onLayoutNotification(RECT wnd_client_rect)`を受け取ると、すべての要素の位置を再計算し再適用する必要があります。

``````text
void OnLayoutNotification(RECT clientRect) {
    int width = clientRect.right - clientRect.left;
    int height = clientRect.bottom - clientRect.top;

    // 活動的なスピーカー:上70%
    RECT activeRect = { 0, 0, width, (int)(height * 0.7) };
    pActiveElement->SetPos(activeRect);

    // 画廊:底30%、均等に水平に割れて下さい
    int galleryTop = (int)(height * 0.7);
    int elemWidth = width / galleryCount;
    for (int i = 0; i < galleryCount; i++) {
        RECT r = { i * elemWidth, galleryTop, (i+1) * elemWidth, height };
        normalElements[i]->SetPos(r);
    }
}
``````

## シェア・レンダリング

共有レンダーは、画面の共有を表示するには **SDK の子ウィンドウを別々に分けて下さい** です。

``````text
pMgr->CreateShareRender(&pShareRender, hParentWnd, rc);
pShareRender->SetEvent(&shareListener);
pShareRender->Hide(); // 誰かが株式を離れるまで

// 共有が始まるとき(onSharingSourceNotification 経由):
pShareRender->SetShareSourceID(shareSourceID);
pShareRender->Show();
pShareRender->SetViewMode(CSM_FULLFILL); // または CSM_LETTER_BOX
``````

## 関連するSDK DLL

- `zVideoUI.dll` , `zVideoApp.dll` , `zVideoAppFrame.dll` — コアビデオレンダリング
- `avcodec_zm-59.dll` , `avutil_zm-57.dll` , `swscale_zm-6.dll` — FFmpegデコーダ
- `clDNN64.dll` , `mkldnn.dll` — 人工知能機能用インテルDNN (背景ブラーなど)

---

**参照:**
- [カスタムUIワーキングコード例](../examples/custom-ui-video-rendering.md)
- [2つのアプローチ:SDK-レンダリングされた対の自己レンダリングされる](custom-ui-vs-raw-data.md)
- [カスタムUIインターフェイスメソッド](../references/interface-methods.md)

---

<details>
<summary>原文を開く</summary>

````text
# Custom UI Architecture — How It Actually Works

> **Skill**: Zoom Meeting SDK (Windows)  
> **Category**: Concepts  
> **Prerequisite**: [SDK Architecture Pattern](sdk-architecture-pattern.md)

## Overview

Custom UI mode lets you create your OWN meeting window instead of the SDK's default meeting UI. The SDK renders video into your window using Direct3D, but you control all layout, window management, and UI elements.

**This is NOT "HWND hijacking."** The SDK creates child windows inside your parent window and renders into those using its own D3D pipeline. Your window and WndProc remain untouched.

## Enabling Custom UI Mode

Set `ENABLE_CUSTOMIZED_UI_FLAG` during SDK initialization:

```cpp
InitParam initParam;
initParam.strWebDomain = L"https://zoom.us";
initParam.emLanguageID = LANGUAGE_English;

// CRITICAL: Enable Custom UI mode
initParam.obConfigOpts.optionalFeatures = ENABLE_CUSTOMIZED_UI_FLAG;

SDKError err = InitSDK(initParam);
```

Without this flag, the SDK creates its own default meeting window. With it, the SDK creates NO UI — you must provide everything.

## Internal Architecture

```
Your Window (WS_OVERLAPPEDWINDOW) — you own this, your WndProc
  |
  +-- [SDK Child HWND] — created internally by CreateVideoContainer()
       |   - SDK owns the WndProc
       |   - D3D11 swap chain bound to this child HWND
       |   - Composites all video onto one surface
       |
       +-- VideoElement: Active   (logical RECT region, NOT a window)
       +-- VideoElement: Normal0  (logical RECT region, NOT a window)
       +-- VideoElement: Normal1  (logical RECT region, NOT a window)
       +-- ...
  |
  +-- [SDK Child HWND for Share] — created by CreateShareRender()
       |   - Separate D3D surface for screen share content
       |   - Requires HandleWindowsMoveMsg() for DWM resync
```

### Key architectural facts

1. **`CreateVideoContainer(hParentWnd, rc)`** — SDK creates a **child HWND** inside your parent. You never see or manage this child HWND directly.

2. **Video elements are NOT separate windows** — they are **logical render regions** within a single D3D surface. `SetPos(RECT)` tells the SDK's compositor where to place each video texture within the container.

3. **Your app does ZERO rendering** — no `WM_PAINT`, no GDI calls, no `BitBlt`. The SDK handles 100% of video drawing internally.

## Rendering Technology

The SDK supports multiple rendering backends, configurable via `InitParam.renderOpts.videoRenderMode`:

```cpp
enum ZoomSDKVideoRenderMode {
    ZoomSDKVideoRenderMode_None = 0,       // Auto (default)
    ZoomSDKVideoRenderMode_Auto,
    ZoomSDKVideoRenderMode_D3D11EnableFLIP, // D3D11 with DXGI flip model (best)
    ZoomSDKVideoRenderMode_D3D11,           // D3D11 standard
    ZoomSDKVideoRenderMode_D3D9,            // D3D9 fallback
    ZoomSDKVideoRenderMode_GDI,             // GDI software fallback (VMs)
};
```

**Hierarchy**: D3D11 FLIP > D3D11 > D3D9 > GDI

The D3D11 FLIP model uses `DXGI_SWAP_EFFECT_FLIP_SEQUENTIAL` — this requires a dedicated child HWND (further confirming the child window architecture).

## Why onWindowMsgNotification Exists

The SDK's child HWND has its own WndProc that **intercepts input messages**. Your parent window's WndProc never sees mouse/keyboard events that land on the video area. The SDK forwards them back to you through callbacks:

```
Forwarded messages:
  WM_MOUSEMOVE, WM_MOUSEENTER, WM_MOUSELEAVE,
  WM_LBUTTONDOWN, WM_LBUTTONUP, WM_RBUTTONUP,
  WM_LBUTTONDBLCLK, WM_KEYDOWN
```

If you need to handle clicks on the video (e.g., click a participant to select them), you must handle them in `onWindowMsgNotification`, not in your parent WndProc.

## Why HandleWindowsMoveMsg() Exists (Share Render Only)

```cpp
// On ICustomizedShareRender only
virtual SDKError HandleWindowsMoveMsg() = 0;
```

When using Direct3D, the swap chain's presentation is tied to the window's screen position via DWM (Desktop Window Manager) composition. When the parent window moves:

1. Child HWND moves with it automatically
2. BUT the D3D swap chain may not update its DWM surface coordinates immediately
3. This causes "ghost frame" / "stale composition" artifacts

`HandleWindowsMoveMsg()` tells the SDK to force re-present at the new coordinates.

**This only exists on `ICustomizedShareRender`**, not on `ICustomizedVideoContainer` — the video container likely handles this internally or uses the FLIP model which doesn't have this issue.

## HasLicense() Check

The `ICustomizedUIMgr` interface has a `HasLicense()` method. The official SDK demo checks it as a hard gate:

```cpp
SDKError err = m_pCustomUIMgr->HasLicense();
if (err != SDKERR_SUCCESS) {
    // Demo aborts here
}
```

In practice, modern SDK licenses may include Custom UI by default. It's safe to log a warning but continue if it fails — the SDK will return errors on actual API calls if the license is truly missing.

## Custom UI Object Lifecycle

### Creation order (during meeting connect):
1. `CreateCustomizedUIMgr(&pMgr)` — global, creates the manager
2. `pMgr->SetEvent(&listener)` — register for destroy notifications
3. `pMgr->CreateVideoContainer(&pContainer, hParentWnd, rc)` — creates the rendering surface
4. `pContainer->SetEvent(&containerListener)` — register for layout/render events
5. `pContainer->Show()` / `SetBkColor()` — configure appearance
6. `pContainer->CreateVideoElement(&pElement, type)` — create render slots

### Destruction order (when meeting ends):
1. `pContainer->DestroyAllVideoElement()` — remove all render slots
2. `pMgr->DestroyVideoContainer(pContainer)` — destroy the rendering surface
3. `pMgr->DestroyShareRender(pShareRender)` — destroy share render if created
4. `DestroyCustomizedUIMgr(pMgr)` — global cleanup

### Important: The SDK may also destroy containers on its own (e.g., meeting ends). That's why `ICustomizedUIMgrEvent` has `onVideoContainerDestroyed` and `onShareRenderDestroyed` callbacks — so you can null out your pointers.

## Video Element Types

### Active Speaker Element (`VideoRenderElement_ACTIVE`)
- Auto-follows whoever is currently speaking
- No need to subscribe to a specific user
- Call `Start()` to begin, `Stop()` to pause

```cpp
IVideoRenderElement* pElement = nullptr;
pContainer->CreateVideoElement(&pElement, VideoRenderElement_ACTIVE);
IActiveVideoRenderElement* pActive = dynamic_cast<IActiveVideoRenderElement*>(pElement);
pActive->SetPos(rect);
pActive->Show();
pActive->Start();
```

### Normal Element (`VideoRenderElement_NORMAL`)
- Shows a specific participant's video
- Must call `Subscribe(userId)` to bind it to a user
- Set resolution with `SetResolution()`

```cpp
IVideoRenderElement* pElement = nullptr;
pContainer->CreateVideoElement(&pElement, VideoRenderElement_NORMAL);
INormalVideoRenderElement* pNormal = dynamic_cast<INormalVideoRenderElement*>(pElement);
pNormal->Subscribe(userId);
pNormal->SetResolution(VideoRenderResolution_360p);
pNormal->SetPos(rect);
pNormal->Show();
```

### Preview Element (`VideoRenderElement_PREVIEW`)
- Shows the local camera preview before joining
- Used for pre-meeting camera setup

## Layout Management

Video element positions are **RECTs relative to the container's client area**, not screen coordinates.

When the container receives `onLayoutNotification(RECT wnd_client_rect)`, you should recalculate and re-apply all element positions:

```cpp
void OnLayoutNotification(RECT clientRect) {
    int width = clientRect.right - clientRect.left;
    int height = clientRect.bottom - clientRect.top;

    // Active speaker: top 70%
    RECT activeRect = { 0, 0, width, (int)(height * 0.7) };
    pActiveElement->SetPos(activeRect);

    // Gallery: bottom 30%, evenly split horizontally
    int galleryTop = (int)(height * 0.7);
    int elemWidth = width / galleryCount;
    for (int i = 0; i < galleryCount; i++) {
        RECT r = { i * elemWidth, galleryTop, (i+1) * elemWidth, height };
        normalElements[i]->SetPos(r);
    }
}
```

## Share Render

The share render is a **separate SDK child window** for displaying screen shares:

```cpp
pMgr->CreateShareRender(&pShareRender, hParentWnd, rc);
pShareRender->SetEvent(&shareListener);
pShareRender->Hide(); // Hidden until someone shares

// When sharing starts (via onSharingSourceNotification):
pShareRender->SetShareSourceID(shareSourceID);
pShareRender->Show();
pShareRender->SetViewMode(CSM_FULLFILL); // or CSM_LETTER_BOX
```

## Relevant SDK DLLs

- `zVideoUI.dll`, `zVideoApp.dll`, `zVideoAppFrame.dll` — core video rendering
- `avcodec_zm-59.dll`, `avutil_zm-57.dll`, `swscale_zm-6.dll` — FFmpeg decoders
- `clDNN64.dll`, `mkldnn.dll` — Intel DNN for AI features (background blur, etc.)

---

**See also:**
- [Custom UI Working Code Example](../examples/custom-ui-video-rendering.md)
- [Two Approaches: SDK-Rendered vs Self-Rendered](custom-ui-vs-raw-data.md)
- [Custom UI Interface Methods](../references/interface-methods.md)
````

</details>
