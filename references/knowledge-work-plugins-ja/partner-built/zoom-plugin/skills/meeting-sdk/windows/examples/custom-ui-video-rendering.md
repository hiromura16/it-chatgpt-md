# カスタムUIビデオレンダリング — 完全な作業例

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/examples/custom-ui-video-rendering.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/examples/custom-ui-video-rendering.md`

# カスタムUIビデオレンダリング — 完全な作業例

> **スキル** : Zoom会議SDK(Windows) 
> **分類** : 事例 
> **プレシデント**: [カスタムUIアーキテクチャ](../concepts/custom-ui-architecture.md), [認証パターン](authentication-pattern.md)

## 概要

この例では、カスタムUIミーティングアプリを作成する方法を示します。
1. 独自のWin32ウィンドウを作成する
2. SDK レンダリングされたビデオの `ICustomizedVideoContainer` を使用する
3. アクティブスピーカー要素(話している自動フォロー)を表示
4. 各参加者のギャラリー要素を表示
5. 画面共有を操作 `ICustomizedShareRender`

## フローリング

``````text
InitSDK (with と) ENABLE_CUSTOMIZED_UI_FLAG )
  -> AuthSDK (JWT)
    -> JoinMeeting に参加
      -> OnConnecting: ウィンドウを作成 + カスタムUIMgr + VideoContainer
        -> OnInMeeting:ビデオ要素を作成+参加者に購読する
          →メッセージループ(ウィンドウイベント+SDKコールバック)
            -> オンエンド: すべてを破壊する
``````

## ステップ1: InitParamでカスタムUIを有効にする

``````text
InitParam initParam;
initParam.strWebDomain = L"https://zoom.us";
initParam.emLanguageID = LANGUAGE_English;
initParam.enableLogByDefault = true;

// 臨床: これはそれがカスタムUIモードを作るものです
initParam.obConfigOpts.optionalFeatures = ENABLE_CUSTOMIZED_UI_FLAG;

SDKError err = InitSDK(initParam);
``````

## ステップ2:カスタムUIマネージャ(接続)を作成する

`onMeetingStatusChanged` が `MEETING_STATUS_CONNECTING` で火を発する時、ウィンドウとカスタム UI マネージャーを作成します。

``````text
#include <customized_ui/zoom_customized_ui.h>
#include <customized_ui/customized_ui_mgr.h>
#include <customized_ui/customized_video_container.h>
#include <customized_ui/customized_share_render.h>

ICustomizedUIMgr* pCustomUIMgr = nullptr;
ICustomizedVideoContainer* pVideoContainer = nullptr;

// マネージャー(グローバルSDK機能)の作成
SDKError err = CreateCustomizedUIMgr(&pCustomUIMgr);

// オプション: ライセンス(ログ警告、中止)をチェック
err = pCustomUIMgr->HasLicense();
if (err != SDKERR_SUCCESS) {
    std::cout << "WARNING: HasLicense returned " << err << std::endl;
}

// 通知を破壊するための登録
pCustomUIMgr->SetEvent(&myUIMgrEventListener);

// Win32ウィンドウ内のビデオコンテナを作成する
RECT rc;
::GetClientRect(hMyWindow, &rc);
err = pCustomUIMgr->CreateVideoContainer(&pVideoContainer, hMyWindow, rc);

pVideoContainer->SetEvent(&myVideoContainerEventListener);
pVideoContainer->Show();
pVideoContainer->SetBkColor(RGB(30, 30, 30)); // ダーク背景
``````

## ステップ3:ビデオ要素を作成する(オン) IN_MEETING )

`onMeetingStatusChanged` 火事 `MEETING_STATUS_INMEETING` :

### アクティブスピーカー要素(自動フォロー電流スピーカー)

``````text
IVideoRenderElement* pElement = nullptr;
err = pVideoContainer->CreateVideoElement(&pElement, VideoRenderElement_ACTIVE);

IActiveVideoRenderElement* pActive = dynamic_cast<IActiveVideoRenderElement*>(pElement);
RECT activeRect = { 0, 0, windowWidth, (int)(windowHeight * 0.7) };
pActive->SetPos(activeRect);
pActive->Show();
pActive->Start();  // アクティブスピーカーの自動追跡を開始
``````

### ノーマル要素(特定の参加者)

``````text
IMeetingParticipantsController* pParticipants =
    pMeetingService->GetMeetingParticipantsController();
IList<unsigned int>* pUserList = pParticipants->GetParticipantsList();

for (int i = 0; i < pUserList->GetCount() && i < MAX_GALLERY; i++) {
    unsigned int userId = pUserList->GetItem(i);

    IVideoRenderElement* pNormElement = nullptr;
    err = pVideoContainer->CreateVideoElement(&pNormElement, VideoRenderElement_NORMAL);

    INormalVideoRenderElement* pNormal =
        dynamic_cast<INormalVideoRenderElement*>(pNormElement);

    pNormal->Subscribe(userId);
    pNormal->SetResolution(VideoRenderResolution_360p);
    pNormal->Show();

    // 画廊のストリップの位置
    int elemWidth = windowWidth / galleryCount;
    RECT r = { i * elemWidth, galleryTop, (i+1) * elemWidth, windowHeight };
    pNormal->SetPos(r);
}
``````

## ステップ4:ハンドルレイアウト

`onLayoutNotification` および `WM_SIZE` に応答して、要素を再レイアウトします。

``````text
void LayoutVideoElements() {
    RECT clientRect;
    ::GetClientRect(hMyWindow, &clientRect);
    int totalWidth = clientRect.right - clientRect.left;
    int totalHeight = clientRect.bottom - clientRect.top;

    // コンテナのサイズ変更 ウィンドウを埋める
    pVideoContainer->Resize(clientRect);

    if (galleryElements.empty()) {
        // アクティブスピーカーのみ — フルウィンドウ
        RECT activeRect = { 0, 0, totalWidth, totalHeight };
        pActiveElement->SetPos(activeRect);
    } else {
        // 活動的なスピーカー:上70%のギャラリー:最下の30%
        int activeHeight = (int)(totalHeight * 0.7);
        RECT activeRect = { 0, 0, totalWidth, activeHeight };
        pActiveElement->SetPos(activeRect);

        int elemWidth = totalWidth / (int)galleryElements.size();
        for (int i = 0; i < galleryElements.size(); i++) {
            RECT r = { i * elemWidth, activeHeight, (i+1) * elemWidth, totalHeight };
            galleryElements[i]->SetPos(r);
        }
    }
}
``````

## ステップ5: ハンドル スクリーンの共有

``````text
// 共有レンダー(株式が誰かに限るまで隠される)を作成する
ICustomizedShareRender* pShareRender = nullptr;
RECT rc;
::GetClientRect(hMyWindow, &rc);
pCustomUIMgr->CreateShareRender(&pShareRender, hMyWindow, rc);
pShareRender->SetEvent(&myShareEventListener);
pShareRender->Hide();

// シェアレンダーイベントリスナー:
void onSharingSourceNotification(unsigned int nShareSourceID) {
    if (nShareSourceID > 0) {
        pShareRender->SetShareSourceID(nShareSourceID);
        pShareRender->SetViewMode(CSM_FULLFILL);
        pShareRender->Show();
    } else {
        pShareRender->Hide();
    }
}
``````

## ステップ6:クリーンアップ(ミーティング終了時)

``````text
void Cleanup() {
    if (pVideoContainer) {
        pVideoContainer->DestroyAllVideoElement();
        pCustomUIMgr->DestroyVideoContainer(pVideoContainer);
        pVideoContainer = nullptr;
    }
    if (pShareRender) {
        pCustomUIMgr->DestroyShareRender(pShareRender);
        pShareRender = nullptr;
    }
    if (pCustomUIMgr) {
        DestroyCustomizedUIMgr(pCustomUIMgr);
        pCustomUIMgr = nullptr;
    }
    if (hMyWindow) {
        DestroyWindow(hMyWindow);
        hMyWindow = nullptr;
    }
}
``````

## 完全なイベントリスナーの実装

必要な仮想メソッドの完全なリストは[インターフェイス方法 参照](../references/interface-methods.md)を参照してください。
- `ICustomizedUIMgrEvent` (3メソッド)
- `ICustomizedVideoContainerEvent`(6メソッド)
- `ICustomizedShareRenderEvent` (3メソッド)

## 必須 SDK ヘッダー

``````text
#include <windows.h>
#include <cstdint>
#include <zoom_sdk.h>
#include <customized_ui/zoom_customized_ui.h>          // CreateCustomizedUIMgr () の
#include <customized_ui/customized_ui_mgr.h>           // ICustomizedUIMgr、ICustomizedUIMgrEventの
#include <customized_ui/customized_video_container.h>   // ICustomizedVideoContainer、要素
#include <customized_ui/customized_share_render.h>      // ICustomizedShareRender
#include <meeting_service_interface.h>
#include <meeting_service_components/meeting_audio_interface.h>          // 参加者の皆さまへ
#include <meeting_service_components/meeting_participants_ctrl_interface.h>
``````

## キーゴッチャ

1. **接続時にカスタムUIを作成、IN_MEETINGではなく** — レンダリングを開始する前に、SDK はビデオコンテナを準備する必要があります
2. **アクティブ要素は `Start()` が必要です** — `Show()` 一人では十分ではありません。`Start()`を呼び出して、アクティブなスピーカーの追跡を開始する必要があります
3. **通常の要素は `Subscribe(userId)` が必要です** — 何も見せない
4. **`SetPos()` 座標はコンテナに対して相対的** 、画面または親ウィンドウではなく
5. **ウィンドウのサイズ変更時にコンテナを「Resize()」に** — または D3D 表面がウィンドウにマッチしない
6. **破壊的な注文事項** — 要素は最初に、コンテナー、その後の管理者

---

**参照:**
- [カスタムUIアーキテクチャ](../concepts/custom-ui-architecture.md) — レンダリングが内部でどのように機能するか
- [2つのアプローチ:SDK-レンダリングされた対の自己レンダリングされる](../concepts/custom-ui-vs-raw-data.md)
- [未加工ビデオ捕獲](raw-video-capture.md) — 自己レンダリングされたアプローチのために

---

<details>
<summary>原文を開く</summary>

````text
# Custom UI Video Rendering — Complete Working Example

> **Skill**: Zoom Meeting SDK (Windows)  
> **Category**: Examples  
> **Prerequisite**: [Custom UI Architecture](../concepts/custom-ui-architecture.md), [Authentication Pattern](authentication-pattern.md)

## Overview

This example shows how to create a Custom UI meeting app that:
1. Creates its own Win32 window
2. Uses `ICustomizedVideoContainer` for SDK-rendered video
3. Shows an active speaker element (auto-follows who's talking)
4. Shows gallery elements for each participant
5. Handles screen sharing via `ICustomizedShareRender`

## Flow

```
InitSDK (with ENABLE_CUSTOMIZED_UI_FLAG)
  -> AuthSDK (JWT)
    -> JoinMeeting
      -> OnConnecting: Create window + CustomUIMgr + VideoContainer
        -> OnInMeeting: Create video elements + subscribe to participants
          -> Message loop (window events + SDK callbacks)
            -> OnEnded: Destroy everything
```

## Step 1: Enable Custom UI in InitParam

```cpp
InitParam initParam;
initParam.strWebDomain = L"https://zoom.us";
initParam.emLanguageID = LANGUAGE_English;
initParam.enableLogByDefault = true;

// CRITICAL: This is what makes it Custom UI mode
initParam.obConfigOpts.optionalFeatures = ENABLE_CUSTOMIZED_UI_FLAG;

SDKError err = InitSDK(initParam);
```

## Step 2: Create the Custom UI Manager (on CONNECTING)

When `onMeetingStatusChanged` fires with `MEETING_STATUS_CONNECTING`, create your window and the Custom UI manager:

```cpp
#include <customized_ui/zoom_customized_ui.h>
#include <customized_ui/customized_ui_mgr.h>
#include <customized_ui/customized_video_container.h>
#include <customized_ui/customized_share_render.h>

ICustomizedUIMgr* pCustomUIMgr = nullptr;
ICustomizedVideoContainer* pVideoContainer = nullptr;

// Create the manager (global SDK function)
SDKError err = CreateCustomizedUIMgr(&pCustomUIMgr);

// Optional: check license (log warning, don't abort)
err = pCustomUIMgr->HasLicense();
if (err != SDKERR_SUCCESS) {
    std::cout << "WARNING: HasLicense returned " << err << std::endl;
}

// Register for destroy notifications
pCustomUIMgr->SetEvent(&myUIMgrEventListener);

// Create video container inside your Win32 window
RECT rc;
::GetClientRect(hMyWindow, &rc);
err = pCustomUIMgr->CreateVideoContainer(&pVideoContainer, hMyWindow, rc);

pVideoContainer->SetEvent(&myVideoContainerEventListener);
pVideoContainer->Show();
pVideoContainer->SetBkColor(RGB(30, 30, 30)); // Dark background
```

## Step 3: Create Video Elements (on IN_MEETING)

When `onMeetingStatusChanged` fires with `MEETING_STATUS_INMEETING`:

### Active Speaker Element (auto-follows current speaker)

```cpp
IVideoRenderElement* pElement = nullptr;
err = pVideoContainer->CreateVideoElement(&pElement, VideoRenderElement_ACTIVE);

IActiveVideoRenderElement* pActive = dynamic_cast<IActiveVideoRenderElement*>(pElement);
RECT activeRect = { 0, 0, windowWidth, (int)(windowHeight * 0.7) };
pActive->SetPos(activeRect);
pActive->Show();
pActive->Start();  // Begin auto-tracking active speaker
```

### Normal Elements (specific participants)

```cpp
IMeetingParticipantsController* pParticipants =
    pMeetingService->GetMeetingParticipantsController();
IList<unsigned int>* pUserList = pParticipants->GetParticipantsList();

for (int i = 0; i < pUserList->GetCount() && i < MAX_GALLERY; i++) {
    unsigned int userId = pUserList->GetItem(i);

    IVideoRenderElement* pNormElement = nullptr;
    err = pVideoContainer->CreateVideoElement(&pNormElement, VideoRenderElement_NORMAL);

    INormalVideoRenderElement* pNormal =
        dynamic_cast<INormalVideoRenderElement*>(pNormElement);

    pNormal->Subscribe(userId);
    pNormal->SetResolution(VideoRenderResolution_360p);
    pNormal->Show();

    // Position in gallery strip
    int elemWidth = windowWidth / galleryCount;
    RECT r = { i * elemWidth, galleryTop, (i+1) * elemWidth, windowHeight };
    pNormal->SetPos(r);
}
```

## Step 4: Handle Layout

Respond to `onLayoutNotification` and `WM_SIZE` to re-layout elements:

```cpp
void LayoutVideoElements() {
    RECT clientRect;
    ::GetClientRect(hMyWindow, &clientRect);
    int totalWidth = clientRect.right - clientRect.left;
    int totalHeight = clientRect.bottom - clientRect.top;

    // Resize container to fill window
    pVideoContainer->Resize(clientRect);

    if (galleryElements.empty()) {
        // Active speaker only — full window
        RECT activeRect = { 0, 0, totalWidth, totalHeight };
        pActiveElement->SetPos(activeRect);
    } else {
        // Active speaker: top 70%, gallery: bottom 30%
        int activeHeight = (int)(totalHeight * 0.7);
        RECT activeRect = { 0, 0, totalWidth, activeHeight };
        pActiveElement->SetPos(activeRect);

        int elemWidth = totalWidth / (int)galleryElements.size();
        for (int i = 0; i < galleryElements.size(); i++) {
            RECT r = { i * elemWidth, activeHeight, (i+1) * elemWidth, totalHeight };
            galleryElements[i]->SetPos(r);
        }
    }
}
```

## Step 5: Handle Screen Sharing

```cpp
// Create share render (hidden until someone shares)
ICustomizedShareRender* pShareRender = nullptr;
RECT rc;
::GetClientRect(hMyWindow, &rc);
pCustomUIMgr->CreateShareRender(&pShareRender, hMyWindow, rc);
pShareRender->SetEvent(&myShareEventListener);
pShareRender->Hide();

// In ShareRenderEventListener:
void onSharingSourceNotification(unsigned int nShareSourceID) {
    if (nShareSourceID > 0) {
        pShareRender->SetShareSourceID(nShareSourceID);
        pShareRender->SetViewMode(CSM_FULLFILL);
        pShareRender->Show();
    } else {
        pShareRender->Hide();
    }
}
```

## Step 6: Cleanup (on meeting end)

```cpp
void Cleanup() {
    if (pVideoContainer) {
        pVideoContainer->DestroyAllVideoElement();
        pCustomUIMgr->DestroyVideoContainer(pVideoContainer);
        pVideoContainer = nullptr;
    }
    if (pShareRender) {
        pCustomUIMgr->DestroyShareRender(pShareRender);
        pShareRender = nullptr;
    }
    if (pCustomUIMgr) {
        DestroyCustomizedUIMgr(pCustomUIMgr);
        pCustomUIMgr = nullptr;
    }
    if (hMyWindow) {
        DestroyWindow(hMyWindow);
        hMyWindow = nullptr;
    }
}
```

## Complete Event Listener Implementations

See [Interface Methods Reference](../references/interface-methods.md) for the full list of required virtual methods for:
- `ICustomizedUIMgrEvent` (3 methods)
- `ICustomizedVideoContainerEvent` (6 methods)
- `ICustomizedShareRenderEvent` (3 methods)

## Required SDK Headers

```cpp
#include <windows.h>
#include <cstdint>
#include <zoom_sdk.h>
#include <customized_ui/zoom_customized_ui.h>          // CreateCustomizedUIMgr()
#include <customized_ui/customized_ui_mgr.h>           // ICustomizedUIMgr, ICustomizedUIMgrEvent
#include <customized_ui/customized_video_container.h>   // ICustomizedVideoContainer, elements
#include <customized_ui/customized_share_render.h>      // ICustomizedShareRender
#include <meeting_service_interface.h>
#include <meeting_service_components/meeting_audio_interface.h>          // Before participants!
#include <meeting_service_components/meeting_participants_ctrl_interface.h>
```

## Key Gotchas

1. **Create Custom UI on CONNECTING, not IN_MEETING** — the SDK needs the video container ready before it starts rendering
2. **Active element needs `Start()`** — `Show()` alone is not enough, you must call `Start()` to begin active speaker tracking
3. **Normal elements need `Subscribe(userId)`** — without this they show nothing
4. **`SetPos()` coordinates are relative to container**, not screen or parent window
5. **`Resize()` the container when window resizes** — or the D3D surface won't match the window
6. **Destroy order matters** — elements first, then container, then manager

---

**See also:**
- [Custom UI Architecture](../concepts/custom-ui-architecture.md) — How rendering works internally
- [Two Approaches: SDK-Rendered vs Self-Rendered](../concepts/custom-ui-vs-raw-data.md)
- [Raw Video Capture](raw-video-capture.md) — For self-rendered approach
````

</details>
