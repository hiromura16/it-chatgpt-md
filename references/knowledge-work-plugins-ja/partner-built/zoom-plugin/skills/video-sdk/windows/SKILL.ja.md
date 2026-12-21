# 映像SDK（Windows）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/windows/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/windows/SKILL.md`

## 定義情報

- 登録名　`video-sdk/windows`
- 用途　「Windows用ZoomビデオSDK - ビデオセッション、生のオーディオ/ビデオキャプチャ、画面共有、録画、リアルタイム通信のためのC++統合」
- 利用者による呼び出し　`false`
呼び出しの例
  - 「ビデオのsdk窓」
  - 「窓ビデオsdk」
  - 「ビデオsdkの生データ窓」
  - 「窓カスタムビデオ」
  - "c++ビデオsdk"


# ZoomビデオSDK - Windows開発

Windows上でZoom Video SDKを開発するためのエキスパートガイド。このSDKは、Windowsプラットフォーム上のカスタムビデオアプリケーション、生メディアキャプチャ/インジェクション、クラウド録画、ライブストリーミング、およびリアルタイムのトランスクリプションを可能にします。

**公式ドキュメント**: https://developers.zoom.us/docs/video-sdk/windows/
**API リファレンス**: https://marketplacefront.zoom.us/sdk/custom/windows/
**サンプルリポジトリ**: https://github.com/zoom/videosdk-windows-rawdata-sample

## クイックリンク

**Video SDK に新しいものがありますか?このパスに従ってください。**

1. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - ユニバーサル3段パターン(ANY機能用)
2. [セッション参加パターン](examples/session-join-pattern.md) - セッションに参加するための作業コードを完成
3. [Windowsメッセージループ](troubleshooting/windows-message-loop.md) - **CRITICAL** : コールバックが発砲しない問題を修正
4. [ビデオレンダリング](examples/video-rendering.md) - キャンバスAPIでビデオを表示する

**参照:**
- [シングルトン・ヒエルアーキシー](concepts/singleton-hierarchy.md) - 5レベルのSDKナビゲーションマップ
- [API リファレンス](references/windows-reference.md) - 方法、エラーコード、タイミングルール
- [委任方法](references/delegate-methods.md) - 80以上のコールバックメソッドをすべて
- [サンプルアプリケーション](references/samples.md) - 公式サンプルガイド
- [windows.md](windows.md) - 二次概要文書(ポインタースタイル)
- [SKILL.md](SKILL.ja.md) - 完全な文書のナビゲーション

**問題がありますか?**
- コールバックが発砲しない → [Windowsメッセージループ](troubleshooting/windows-message-loop.md)
- エラーをビルドする → [エラーガイドを作成する](troubleshooting/build-errors.md)
- 動画購読が失敗 → [ビデオレンダリング](examples/video-rendering.md) (配信中 `onUserVideoStatusChanged` )
- クイック診断 → [よくある問題](troubleshooting/common-issues.md)

**カスタムUIの構築**
- [キャンバスと生データ](concepts/canvas-vs-raw-data.md) - レンダリングのアプローチを選択する
- [未加工ビデオ捕獲](examples/raw-video-capture.md) - YUV420フレーム加工

## SDK の概要

Windows用のZoom Video SDKは、C++ライブラリです。
- **セッション管理** : 参加/ビデオSDKセッションを退場
- **生データアクセス** : 生のオーディオ/ビデオフレーム(YUV420、PCM)をキャプチャ
- **未加工データ注入** : セッションにカスタムオーディオ/ビデオを送信
- **スクリーン共有** : 画面をシェアしたり、カスタム共有ソースを注入したりする
- **クラウド録画** : Zoomクラウドへの記録セッション
- **ライブストリーミング** : RTMPエンドポイント(YouTubeなど)にストリームを配信
- **チャット&コマンド** : セッションメッセージングとコマンドチャネル
- **ライブトランスクリプション** : リアルタイムの音声をテキストに
- **サブセッション** : ブレイクアウトルームサポート
- **ホワイトボード** : コラボレーションホワイトボード機能
- **注釈** : スクリーン共有注釈
- **C# の統合** : C++/CLI .NET アプリケーション用ラッパー

## 前提条件

### システム要件

- **OS** : Windows 10 (1903以降) または Windows 11
- **建築設計** : x64(推奨)、x86、またはARM64
- **ビジュアルスタジオ** : 2019年または2022年(コミュニティ、プロフェッショナル、またはエンタープライズ)
- **Windows SDKの** : 10.0.19041.0以降
- **.NETフレームワーク** : 4.8以降(C#アプリケーション用)

### ビジュアルスタジオワーClaude

Visual StudioインストーラーでこれらのワーClaudeをインストールします。

1. **C++でデスクトップ開発**
   - MSVC v142 または v143 コンパイラ
   - Windows 10/11 SDK のリリース
   - C++ CMakeツール(オプション)

2. **.NETデスクトップ開発** (C#アプリケーション用)
   - .NET Framework 4.8 ターゲティングパック
   - C++/CLIサポート

## 最初の手順

### C++アプリケーション

``````text
#include <windows.h>
#include "zoom_video_sdk_api.h"
#include "zoom_video_sdk_interface.h"
#include "zoom_video_sdk_delegate_interface.h"

USING_ZOOM_VIDEO_SDK_NAMESPACE

// 1. SDKオブジェクトの作成
IZoomVideoSDK* video_sdk_obj = CreateZoomVideoSDKObj();

// 2. 初期化
ZoomVideoSDKInitParams init_params;
init_params.domain = L"https://zoom.us";
init_params.enableLog = true;
init_params.logFilePrefix = L"zoom_win_video";
init_params.videoRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.shareRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.audioRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;

ZoomVideoSDKErrors err = video_sdk_obj->initialize(init_params);

// 3. イベントリスナーの追加
video_sdk_obj->addListener(myDelegate);

// 4. セッションに参加(IMPORTANT: AudioOption.connect = false)
ZoomVideoSDKSessionContext session_context;
session_context.sessionName = L"my-session";
session_context.userName = L"Windows User";
session_context.token = L"your-jwt-token";
session_context.videoOption.localVideoOn = false;
session_context.audioOption.connect = false;  // 参加後にオーディオを接続
session_context.audioOption.mute = true;

IZoomVideoSDKSession* session = video_sdk_obj->joinSession(session_context);

// 5. CRITICAL: コールバックのためのWindowsメッセージ ポンプを仕事に加えて下さい
bool running = true;
while (running) {
    // Windows メッセージの処理(SDKコールバックの必須)
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    
    // アプリケーションロジックはこちら
    Sleep(10);
}
``````

### C# 応用

``````text
using ZoomVideoSDK;

var sdkManager = new ZoomSDKManager();
sdkManager.Initialize();
sdkManager.JoinSession("my-session", "jwt-token", "User Name", "");
``````

## 主な機能

| 機能 | 説明 |
|---------|-------------|
| **セッション管理** | 参加、退去、ビデオセッションの管理 |
| **生のビデオ(YUV I420)** | 生のビデオ フレームを捕獲し、注入して下さい |
| **生の可聴周波(PCM)** | 生のオーディオデータをキャプチャし、注入 |
| **スクリーン共有** | 画面やカスタムコンテンツを共有する |
| **クラウド録画** | クラウドをZoomする記録セッション |
| **ライブストリーミング** | RTMPエンドポイントへのストリーム |
| **チャット** | チャットメッセージの送信/受信 |
| **コマンド・チャネル** | カスタムコマンドメッセージング |
| **ライブトランスクリプション** | リアルタイムのスピーチ-テキスト |
| **C# サポート** | .NET Framework の完全統合 |

## サンプルアプリケーション

**オフィシャルリポジトリ**: https://github.com/zoom/videosdk-windows-rawdata-sample

| 仕様 | 説明 |
|--------|-------------|
| VSDK_SkeletonDemo | 最小限のセッションに参加 - **詳しくはこちら** |
| VSDK_getRawVideo | YUV420ビデオフレームをキャプチャ |
| VSDK_getRawAudio | PCMオーディオをキャプチャ |
| VSDK_sendRawVideo | カスタムビデオ(バーチャルカメラ)を注入 |
| VSDK_sendRawAudio | カスタムオーディオ(仮想マイク)を注入 |
| VSDK_CloudRecording | クラウド録画制御 |
| VSDK_CommandChannel | カスタムコマンドメッセージング |
| VSDK_TranscriptionAndTranslation | ライブキャプション |

**ガイドを完成させる**: [サンプル アプリケーション 参照](references/samples.md)

## 重要なゴッチャとベストプラクティス

### ⚠️ CRITICAL: Windows メッセージ ポンプ 必須

**セッションがコールバックなしでハングするのに、#1 の問題が発生します。**

ZoomSDKを使用したすべてのWindowsアプリケーション **MUST** Windows メッセージの処理。SDK は、Windows メッセージを使用して、コールバックをのような配信します。 `onSessionJoin()` , `onError()` など

**問題** : メッセージポンプがなければ、`joinSession()` は成功するが、コールバックは決して火を消さない。

**解決方法** : これをメインループに追加します。

``````text
while (running) {
    // 必要: Windows メッセージを処理する
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    
    // アプリケーションロジック
    Sleep(10);
}
``````

**おすすめ商品**:
- コンソールアプリケーション(自動メッセージポンプなし)
- カスタムメインループ
- 標準WinMain/WndProcを使用しないアプリケーション

**GUIアプリケーション** WinMain を使用して、標準メッセージループが既にこれを持っています。

### 音声接続戦略

**ベストプラクティス** : 参加時に`audioOption.connect = false`を設定し、`onSessionJoin()`コールバックで音声を接続します。

``````text
// 参加中
session_context.audioOption.connect = false;  // 接続しない
session_context.audioOption.mute = true;

// onSessionJoin() コールバック
void onSessionJoin() override {
    IZoomVideoSDKAudioHelper* audioHelper = video_sdk_obj->getAudioHelper();
    if (audioHelper) {
        audioHelper->startAudio();  // 今すぐ接続
    }
}
``````

**おすすめの理由** : このパターンは、すべての公式Zoomサンプルで使用されます。 セッションを音声の初期化から分離し、より信頼性とエラー処理が向上します。

### コールバックのデリゲートは、実装しなければならない

`IZoomVideoSDKDelegate` インターフェイスには 70 以上の純粋な仮想メソッドがあります。 **全てを実装する必要があります** 、空の場合も:

``````text
// 使わなくても必須
void onProxyDetectComplete() override {}
void onUserWhiteboardShareStatusChanged(IZoomVideoSDKUser*, IZoomVideoSDKWhiteboardHelper*) override {}
// ・・・等
``````

**ヒント** : SDKバージョンの `zoom_video_sdk_delegate_interface.h` を完全リストで確認します。SDKバージョン間のインタフェース変更を行います。

### 生データのための記憶モード

常に生データメモリにヒープモードを使用する:

``````text
init_params.videoRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.shareRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.audioRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
``````

スタックモードは、大きなビデオフレームで問題を引き起こす可能性があります。

### スレッドの安全

SDK のコールバックは、メインスレッドではなく、SDK スレッドで実行されます。
- コールバックで重なる操作を実行しないでください
- コールバック内で `cleanup()` を呼び出す必要はありません
- スレッドセーフなキューを使用して、データを UI スレッドに渡す
- 共有状態にアクセスする際に、mutexe を使用する

### コンサルティング公式サンプルを最初に

SDK の動作が予想外の場合、トラブルシューティングの前に **常に公式サンプルをチェック**:

**ローカルサンプル**:
- `C:\tempsdk\Zoom_VideoSDK_Windows_RawDataDemos\VSDK_SkeletonDemo\` (シンプル)
- `C:\tempsdk\sdksamples\zoom-video-sdk-windows-2.4.12\Sample-Libs\x64\demo\`

公式サンプルは正しいパターンをのための示します:
- メッセージポンプの実装 ✓
- 音声接続戦略 ✓
- エラー処理 ○
- メモリ管理 ✓

## ビデオレンダリング - 2つのアプローチ

ZoomSDKは提供します **2つの異なる方法** ビデオをレンダリングします。ニーズに基づいて選択してください。

### ブリカン・API(ほとんどのユースケースに推奨)

**最安値** : 標準アプリケーション、クリーンなビデオ品質、実装の容易さ

SDK は、HWND に直接ビデオをレンダリングします。 **YUV変換不要** 。

``````text
// Canvas API でユーザーのビデオを購読
IZoomVideoSDKCanvas* canvas = user->GetVideoCanvas();
if (canvas) {
    ZoomVideoSDKErrors ret = canvas->subscribeWithView(
        hwnd,                                    // ウィンドウハンドル
        ZoomVideoSDKVideoAspect_PanAndScan,     // 窓に合って下さい、作物をするかもしれません
        ZoomVideoSDKResolution_Auto              // SDK の最適な解像度を選択
    );
    
    if (ret == ZoomVideoSDKErrors_Success) {
        // SDK はウィンドウに直接レンダリングされます!
    }
}

// 終了時に退会
canvas->unSubscribeWithView(hwnd);
``````

**利点**:
- ✅ **最高品質の品質** - SDK は、最適化されたハードウェアアクセラレードのレンダリングを使用します。
- ✅ **工芸品なし** - プロフェッショナルなビデオ品質
- ✅ **シンプルなコード** - 3行目で購読
- ✅ **パフォーマンスの向上** - CPU 集中 YUV 変換なし
- ✅ **自動スケーリング** - SDK はウィンドウのリサイズを処理します
- ✅ **アスペクト比** - ビルトインアスペクト比処理

**.NET公式サンプルからのサンプルを抽出**:
``````text
// セルフビデオプレビュー
IZoomVideoSDKCanvas* canvas = myself->GetVideoCanvas();
canvas->subscribeWithView(selfVideoHwnd, aspect, resolution);

// リモートユーザービデオ
IZoomVideoSDKCanvas* remoteCanvas = remoteUser->GetVideoCanvas();
remoteCanvas->subscribeWithView(remoteVideoHwnd, aspect, resolution);
``````

**ビデオアスペクトオプション**:
- `ZoomVideoSDKVideoAspect_Original` - 手紙箱/ピラーボックス、クロップなし
- `ZoomVideoSDKVideoAspect_FullFilled` - ウィンドウを塗りつぶし、エッジを作ることができます
- `ZoomVideoSDKVideoAspect_PanAndScan` - ウィンドウを埋めるためにスマートクロップ
- `ZoomVideoSDKVideoAspect_LetterBox` - 黒いバーとフルビデオを表示する

**解像度オプション**:
- `ZoomVideoSDKResolution_90P`
- `ZoomVideoSDKResolution_180P`
- `ZoomVideoSDKResolution_360P` - バランスが良い
- `ZoomVideoSDKResolution_720P` - HDの品質
- `ZoomVideoSDKResolution_1080P`
- `ZoomVideoSDKResolution_Auto` - SDK決定をしましょう(推奨)

### ☑ 生データパイプ(高度ユースケース)

**最安値** : カスタムビデオ処理、エフェクト、録画、コンピュータビジョン

生のYUV420フレームを受け取り、レンダー処理を行います。

``````text
// 1. フレームを受け取るための委任状を作成する
class VideoRenderer : public IZoomVideoSDKRawDataPipeDelegate {
public:
    void onRawDataFrameReceived(YUVRawDataI420* data) override {
        int width = data->GetStreamWidth();
        int height = data->GetStreamHeight();
        
        char* yBuffer = data->GetYBuffer();
        char* uBuffer = data->GetUBuffer();
        char* vBuffer = data->GetVBuffer();
        
        // YUV420をRGBに変換し、レンダリング
        ConvertYUVToRGB(yBuffer, uBuffer, vBuffer, width, height);
        RenderToWindow(rgbBuffer, width, height);
    }
    
    void onRawDataStatusChanged(RawDataStatus status) override {
        // ハンドルのビデオオン/オフ
    }
};

// 2. 生データへの登録
IZoomVideoSDKRawDataPipe* pipe = user->GetVideoPipe();
VideoRenderer* renderer = new VideoRenderer();
pipe->subscribe(ZoomVideoSDKResolution_720P, renderer);
``````

**YUV420 から RGB への変換** (ITU-R BT.601):
``````text
void ConvertYUV420ToRGB(char* yBuffer, char* uBuffer, char* vBuffer, 
                        int width, int height) {
    for (int y = 0; y < height; y++) {
        for (int x = 0; x < width; x++) {
            int yIndex = y * width + x;
            int uvIndex = (y / 2) * (width / 2) + (x / 2);
            
            int Y = (unsigned char)yBuffer[yIndex];
            int U = (unsigned char)uBuffer[uvIndex];
            int V = (unsigned char)vBuffer[uvIndex];
            
            // YUV〜RGB変換
            int C = Y - 16;
            int D = U - 128;
            int E = V - 128;
            
            int R = (298 * C + 409 * E + 128) >> 8;
            int G = (298 * C - 100 * D - 208 * E + 128) >> 8;
            int B = (298 * C + 516 * D + 128) >> 8;
            
            // クランプから[0, 255]
            R = (R < 0) ? 0 : (R > 255) ? 255 : R;
            G = (G < 0) ? 0 : (G > 255) ? 255 : G;
            B = (B < 0) ? 0 : (B > 255) ? 255 : B;
            
            // RGB(Windows用BGR形式)を格納
            rgbBuffer[yIndex * 3 + 0] = (unsigned char)B;
            rgbBuffer[yIndex * 3 + 1] = (unsigned char)G;
            rgbBuffer[yIndex * 3 + 2] = (unsigned char)R;
        }
    }
}
``````

**GDI のレンダー**:
``````text
void RenderToWindow(unsigned char* rgbBuffer, int width, int height) {
    HDC hdc = GetDC(hwnd);
    
    BITMAPINFO bmi = {};
    bmi.bmiHeader.biSize = sizeof(BITMAPINFOHEADER);
    bmi.bmiHeader.biWidth = width;
    bmi.bmiHeader.biHeight = -height;  // 上下のネガティブ
    bmi.bmiHeader.biPlanes = 1;
    bmi.bmiHeader.biBitCount = 24;     // 24ビットRGB
    bmi.bmiHeader.biCompression = BI_RGB;
    
    RECT rect;
    GetClientRect(hwnd, &rect);
    
    StretchDIBits(hdc,
        0, 0, rect.right, rect.bottom,  // デリバリー
        0, 0, width, height,              // 出典
        rgbBuffer, &bmi,
        DIB_RGB_COLORS, SRCCOPY);
    
    ReleaseDC(hwnd, hdc);
}
``````

**欠点**:
- ⚠️ **CPU の集中力** - YUV変換はフレームドロップを引き起こす可能性があります
- ⚠️ **アーティファクト** - 手動レンダリングは涙/アーティファクトを表示できます
- ⚠️ **複合施設** - メンテナンスのためのより多くのコード
- ⚠️ **パフォーマンス** - キャンバス API よりも遅い

**生データを使用するときに**:
- ビデオフィルタ/効果を追加
- カスタムフォーマットへの録音
- コンピュータビジョン処理
- カスタムコンポジション
- 標準外出力にストリーム

### セルフビデオとリモートユーザー

**セルフビデオ**(カメラをお持ちの場合):

**オプション A: キャンバス API**
``````text
IZoomVideoSDKSession* session = sdk->getSessionInfo();
IZoomVideoSDKUser* myself = session->getMyself();
IZoomVideoSDKCanvas* canvas = myself->GetVideoCanvas();
canvas->subscribeWithView(selfVideoHwnd, aspect, resolution);
``````

**オプションB:ビデオプレビュー**(自用のみ)
``````text
IZoomVideoSDKVideoHelper* videoHelper = sdk->getVideoHelper();
videoHelper->startVideo();  // 送信開始

// プレビューレンダリング用
videoHelper->startVideoCanvasPreview(selfVideoHwnd, aspect, resolution);
``````

**リモートユーザー**(他の参加者)

**キャンバス API**(推奨):
``````text
// オンユーザーでコールバック
void onUserJoin(IZoomVideoSDKUserHelper*, IVideoSDKVector<IZoomVideoSDKUser*>* userList) {
    for (int i = 0; i < userList->GetCount(); i++) {
        IZoomVideoSDKUser* user = userList->GetItem(i);
        IZoomVideoSDKCanvas* canvas = user->GetVideoCanvas();
        canvas->subscribeWithView(userVideoHwnd, aspect, resolution);
    }
}
``````

### イベント駆動式サブスクリプションパターン

⚠️ **CRITICAL** : ビデオのサブスクリプションは、 **event-driven** と **マニュアル** でなければなりません。

**主なイベント**:

1. **`onSessionJoin`** - 自己ビデオの購読
2. **`onUserJoin`** - 新規リモートユーザーを購読する
3. **`onUserVideoStatusChanged`** - ビデオがオン/オフに変わるときの再購読
4. **`onUserLeave`** - 退会と清掃

**完全なパターン**:

``````text
class MainFrame : public IZoomVideoSDKDelegate {
private:
    std::map<IZoomVideoSDKUser*, IZoomVideoSDKCanvas*> subscribedUsers_;
    HWND videoWindow_;
    
public:
    void onSessionJoin() override {
        // 自分のビデオを始める
        IZoomVideoSDKVideoHelper* videoHelper = sdk->getVideoHelper();
        videoHelper->startVideo();
        
        // セルフビデオの購読
        IZoomVideoSDKUser* myself = sdk->getSessionInfo()->getMyself();
        SubscribeToUser(myself);
    }
    
    void onUserJoin(IZoomVideoSDKUserHelper*, 
                    IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // 自在ユーザを除外する
        IZoomVideoSDKUser* myself = sdk->getSessionInfo()->getMyself();
        
        for (int i = 0; i < userList->GetCount(); i++) {
            IZoomVideoSDKUser* user = userList->GetItem(i);
            
            // 重要:REMOTEユーザーのみ登録
            if (user != myself) {
                SubscribeToUser(user);
            }
        }
    }
    
    void onUserVideoStatusChanged(IZoomVideoSDKVideoHelper*, 
                                  IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        IZoomVideoSDKUser* myself = sdk->getSessionInfo()->getMyself();
        
        for (int i = 0; i < userList->GetCount(); i++) {
            IZoomVideoSDKUser* user = userList->GetItem(i);
            if (user != myself) {
                // ビデオステータスが変更されたときに再購読
                SubscribeToUser(user);
            }
        }
    }
    
    void onUserLeave(IZoomVideoSDKUserHelper*, 
                    IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        for (int i = 0; i < userList->GetCount(); i++) {
            IZoomVideoSDKUser* user = userList->GetItem(i);
            UnsubscribeFromUser(user);
        }
    }
    
    void onSessionLeave() override {
        // すべてのサブスクリプションをクリーンアップ
        for (auto& pair : subscribedUsers_) {
            IZoomVideoSDKCanvas* canvas = pair.second;
            if (canvas) {
                canvas->unSubscribeWithView(videoWindow_);
            }
        }
        subscribedUsers_.clear();
    }
    
private:
    void SubscribeToUser(IZoomVideoSDKUser* user) {
        if (!user || subscribedUsers_.find(user) != subscribedUsers_.end())
            return;
            
        IZoomVideoSDKCanvas* canvas = user->GetVideoCanvas();
        if (canvas) {
            ZoomVideoSDKErrors ret = canvas->subscribeWithView(
                videoWindow_,
                ZoomVideoSDKVideoAspect_PanAndScan,
                ZoomVideoSDKResolution_Auto
            );
            
            if (ret == ZoomVideoSDKErrors_Success) {
                subscribedUsers_[user] = canvas;
            }
        }
    }
    
    void UnsubscribeFromUser(IZoomVideoSDKUser* user) {
        auto it = subscribedUsers_.find(user);
        if (it != subscribedUsers_.end()) {
            IZoomVideoSDKCanvas* canvas = it->second;
            if (canvas) {
                canvas->unSubscribeWithView(videoWindow_);
            }
            subscribedUsers_.erase(it);
        }
    }
};
``````

**要点**:
- ✅ イベント(onUserJoin、onUserVideoStatusChanged)の応答で購読する
- ✅ リモートサブスクリプションから現在のユーザーを常に除外します
- ✅ OnUserLeave で退会
- ✅ onSessionLeave のすべてのサブスクリプションをクリーンアップ
- ✅ ライフサイクル管理のためのマップでサブスクリプションを追跡する

### ⚠️画面共有サブスクリプション(ビデオからDIFFERENT!)

**CRITICAL** : コールバックからスクリーンシェア利用 `IZoomVideoSDKShareAction` なし `user->GetShareCanvas()` !

``````text
// WRONG - これはリモート画面共有のために動作しません!
user->GetShareCanvas()->subscribeWithView(hwnd, ...);

// CORRECT - 利用 IZoomVideoSDKShareAction from onUserShareStatusChangedコールバック
void onUserShareStatusChanged(IZoomVideoSDKShareHelper* pShareHelper,
                               IZoomVideoSDKUser* pUser,
                               IZoomVideoSDKShareAction* pShareAction) {
    if (!pShareAction) return;
    
    ZoomVideoSDKShareStatus status = pShareAction->getShareStatus();
    
    if (status == ZoomVideoSDKShareStatus_Start || 
        status == ZoomVideoSDKShareStatus_Resume) {
        // キャンバスAPIを使用して共有を購読します
        IZoomVideoSDKCanvas* shareCanvas = pShareAction->getShareCanvas();
        if (shareCanvas) {
            shareCanvas->subscribeWithView(shareWindow_, 
                ZoomVideoSDKVideoAspect_Original);
        }
    }
    else if (status == ZoomVideoSDKShareStatus_Stop) {
        // 共有停止時に退会
        IZoomVideoSDKCanvas* shareCanvas = pShareAction->getShareCanvas();
        if (shareCanvas) {
            shareCanvas->unSubscribeWithView(shareWindow_);
        }
    }
}
``````

**なぜビデオとは違うのですか?**
- **映像ビデオ** : 各ユーザーは1つのビデオストリーム → 利用する `user->GetVideoCanvas()`
- **シェア** : 複数の共有アクション(マルチシェア)→コールバックから`IZoomVideoSDKShareAction*`を使うことができます。
- `IZoomVideoSDKShareAction` オブジェクトは特定の共有ストリームを表し、共有のステータス、タイプ、レンダリングインターフェイスが含まれています。

**参照**: [スクリーン共有サブスクリプション例](examples/screen-share-subscription.md)

### マルチユーザービデオレイアウト

複数の参加者に、必要 **1 ユーザーあたり 1 つの HWND** :

``````text
// 各ユーザごとに別々のウィンドウ/パネルを作成
HWND selfVideoWindow = CreateWindow(...);   // あなたのビデオ
HWND user1Window = CreateWindow(...);       // ユーザー1の動画
HWND user2Window = CreateWindow(...);       // ユーザー2の動画

// それぞれのユーザーが自分のウィンドウに各ユーザを購読する
myself->GetVideoCanvas()->subscribeWithView(selfVideoWindow, ...);
user1->GetVideoCanvas()->subscribeWithView(user1Window, ...);
user2->GetVideoCanvas()->subscribeWithView(user2Window, ...);
``````

**レイアウト戦略**:
- グリッドレイアウト(2x2、3x3)
- ギャラリービュー(スクロール可能)
- アクティブスピーカー(大)+サムネイル
- 映像・映像

### 一般的なビデオの問題

| 問題 | 原因 | 解決方法 |
|-------|-------|----------|
| 映像は示さない | 呼ばれない `startVideo()` | コール `videoHelper->startVideo()` に `onSessionJoin` |
| Artifacts/tearing | 生データパイプの使用 | キャンバス API への切り替え |
| 貧しいパフォーマンス | UIスレッドでのYUV変換 | キャンバス API を使うか、またはコンバージョンをワーカースレッドに移動して下さい |
| ビデオフリーズ | Windows メッセージの処理は行わない | メインループにメッセージポンプを追加 |
| 自分で見えない | 間違ったユーザーへのサブスクライブ | 利用条件 `session->getMyself()` セルフビデオ |
| リモートリストでセルフを見る | 自己を除外しない | サブスクライブの前にチェック `if (user != myself)` |

## 完全なドキュメントライブラリ

こちらのスキルは、カテゴリー別にまとめた総合ガイドを含みます。

### コアコンセプト(スタート!)
- [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - ユニバーサル3段パターン(ANY機能用)
- [シングルトン・ヒエルアーキシー](concepts/singleton-hierarchy.md) - 5レベルのナビゲーションガイド
- [キャンバスと生データ](concepts/canvas-vs-raw-data.md) - レンダリングのアプローチを選択する

### 完全な例
- [セッション参加パターン](examples/session-join-pattern.md) - JWT auth + セッションは、完全なコードで参加
- [ビデオレンダリング](examples/video-rendering.md) - キャンバスAPIビデオディスプレイ
- [スクリーン共有サブスクリプション](examples/screen-share-subscription.md) - リモート画面共有(動画からDIFFERENT)を見る
- [未加工ビデオ捕獲](examples/raw-video-capture.md) - YUV420フレームキャプチャ
- [生のオーディオキャプチャ](examples/raw-audio-capture.md) - PCM オーディオキャプチャ
- [生のビデオを送って下さい](examples/send-raw-video.md) - バーチャルカメラ(カスタムビデオを注入)
- [生の音声を送信します](examples/send-raw-audio.md) - 仮想マイク(カスタムオーディオを注入)
- [クラウド録画](examples/cloud-recording.md) - クラウド録画制御
- [コマンド・チャネル](examples/command-channel.md) - カスタムコマンドメッセージング
- [トランスクリプション](examples/transcription.md) - ライブトランスクリプション/キャプション

### UIフレームワークの統合
- [Win32 ネイティブ](examples/dotnet-winforms/README.ja.md) - キャンバスAPI(ベストパフォーマンス)でSDK直接使用
- [WinForms (.NET) の](examples/dotnet-winforms/README.ja.md) - C++/CLI のラッパー + 未加工データ管
- [WPF (.NET) の](examples/dotnet-winforms/README.ja.md) - C++/CLI のラッパー + BitmapSource の変換
- [生産品質ガイドライン](examples/dotnet-winforms/README.ja.md) - チェックリストと一般的な問題

### C++/CLI Wrapper パターン(ネイティブライブラリをラップ)
- [完全ガイド](examples/dotnet-winforms/README.ja.md) - ネイティブ→.NETインターロップ8パターン
- [パターン1:基本構造](examples/dotnet-winforms/README.ja.md) - プロジェクト設定、クラスレイアウト
- ** [パターン2:void*ポインター](examples/dotnet-winforms/README.ja.md) ** - ネイティブタイプを隠す
- [パターン3:gcrootコールバック](examples/dotnet-winforms/README.ja.md) - ネイティブ→管理イベント
- [パターン4:使い捨て可能](examples/dotnet-winforms/README.ja.md) - クリーンアップパターン
- [パターン5:弦](examples/dotnet-winforms/README.ja.md) - 文字列^ ↔ wstring/string
- [パターン6:配列](examples/dotnet-winforms/README.ja.md) - pin_ptr , マルサル::コピー
- [パターン7: ねじること](examples/dotnet-winforms/README.ja.md) - UIスレッドディスパッチ
- [パターン8:ロックビット](examples/dotnet-winforms/README.ja.md) - 速い画像変換
- [よくあるエラー](examples/dotnet-winforms/README.ja.md) - トラブルシューティング

### 問題への対処
- [Windowsメッセージループ](troubleshooting/windows-message-loop.md) - **CRITICAL** : コールバックが火をしない理由
- [エラーのビルド](troubleshooting/build-errors.md) - SDK ヘッダー依存性修正
- [よくある問題](troubleshooting/common-issues.md) - クイック診断とエラーコード

### 参考資料
- [API リファレンス](references/windows-reference.md) - 5レベルのAPI階層、メソッド、エラーコード
- [委任方法](references/delegate-methods.md) - 80以上のコールバックメソッドをすべて
- [SKILL.md](SKILL.ja.md) - 完全なナビゲーションガイド

### ほとんどの重要な問題(実際のデバッグから)

1. **コールバックが発砲しない** → Windows メッセージループを欠損(問題の99%)
   - 参照: [Windowsメッセージループガイド](troubleshooting/windows-message-loop.md)

2. **ビデオ購読のリターンエラー2** → 初期の割込み
   - 参照: [ビデオレンダリング](examples/video-rendering.md) - で購読します `onUserVideoStatusChanged`

3. **クラスエラーの抽象化** → 仮想メソッドの実装を欠く
   - 参照: [委任方法](references/delegate-methods.md)

### 主要インサイト

**3ステップパターンを学習したら、ANY機能を実行できます。**
1. シングルトン → 2. デリゲート → 3. サブスクリプション & 使用

参照: [SDK 建築パターン](concepts/sdk-architecture-pattern.md)

## 参考資料

- **公式ドキュメント**: https://developers.zoom.us/docs/video-sdk/windows/
- **API リファレンス**: https://marketplacefront.zoom.us/sdk/custom/windows/
- **フォーラム**: https://devforum.zoom.us/
- **GitHub サンプル**: https://github.com/zoom/videosdk-windows-rawdata-sample
- **働くサンプル** : `C:\tempsdk\zoom-video-sdk-windows-sample\` (完全実装)

---

**助けを必要として下さいか。** ナビゲーションを完全完了するために、 [SKILL.md](SKILL.ja.md) から開始します。


## から合併 video-sdk/windows/SKILL.md

# ZoomビデオSDK Windows - 完全なドキュメントインデックス

## クイックスタートパス

**SDK に新しい場合は、次の手順に従ってください。**

0. **概要** → [windows.md](windows.md)
1. **建築パターンを読む** → [concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md)
   - ユニバーサル式:シングルトン → デリゲート → サブスクリプション
   - これを理解したら、どんな機能も実装できます。

2. **Fix エラービルド** → [troubleshooting/build-errors.md](troubleshooting/build-errors.md)
   - SDK ヘッダーの依存関係
   - 必須 注文を含む

3. **セッションの実装** → [examples/session-join-pattern.md](examples/session-join-pattern.md)
   - 完全な作業 JWT + セッションの参加コード

4. **コールバックの問題の修正** → [troubleshooting/windows-message-loop.md](troubleshooting/windows-message-loop.md)
   - **CRITICAL** : Windows メッセージループなしでコールバックが消火しない理由

5. **ビデオを実装する** → [examples/video-rendering.md](examples/video-rendering.md)
   - キャンバス API (SDK-レンダリング) と未加工データ管

6. **問題のトラブルシューティング** → [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
   - 速い診断チェックリスト
   - エラーコードテーブル

---

## ドキュメント構造

``````text
video-sdk/windows/
├──SKILL.md # 主力の概要
├──SKILL.md # このファイル - ナビゲーションガイド
├── windows.md # 二次概要 doc (pointer-style)
│
├──コンセプト/ # 建築のコアパターン
│ ├── sdk-architecture-pattern.md # ANY 機能のユニバーサル式
│ ├── シングルトン・ヒアーキシー.md #5レベルのナビゲーションガイド
│ └──キャンバスvs-raw-data.md #SDK-レンダリングと自レンダリングされた選択
│
├──例/ # 完全な作業コード
│ ├──セッション・ジョイント・パターン・md # JWT auth + session 参加
│ ├──動画レンダリング.md # キャンバス API 動画表示
│ ├──画面共有サブスクリプション。md # リモート画面共有の表示
│ ├── 生ビデオキャプチャー # YUV420 生フレームキャプチャー
│ ├── 生のオーディオキャプチャー
│ ├── 送信-raw-video.md # バーチャルカメラ(動画を注入)
│ ├── 送信-raw-audio.md # 仮想マイク(音声を注入)
│ ├──クラウドレコーディング制御
│ ├── コマンドチャンネル.md # カスタムコマンドメッセージング
│ ├──translation.md # ライブトランスクリプション/キャプション
│ └── dotnet-winforms/ # UIフレームワークの統合
│ └── README.md # Win32、WinForms、WPF パターン
│ #C++/CLI ラッパーパターン
│ # 生産品質ガイドライン
│
├──トラブルシューティング/ #問題解決ガイド
│ ├── Windows-message-loop.md # CRITICAL - なぜコールバックが失敗するのか
│ ├── ビルドエラー # ヘッダー依存関係修正
│ └── 共通点.md # クイック診断ワークフロー
│
└──参考文献/ # リファレンスドキュメント
    ├── windows-reference.md # API 階層、メソッド、エラーコード
    ├── デリゲート・メソッドのmd # 80+コールバックメソッド
    └──サンプル.md # 公式サンプルガイド
``````

---

## 使用事例

### 映像アプリをビルドしたい
1. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - パターンを理解する
2. [セッション参加パターン](examples/session-join-pattern.md) - セッションに参加する
3. [ビデオレンダリング](examples/video-rendering.md) - ビデオを表示
4. [Windowsメッセージループ](troubleshooting/windows-message-loop.md) - コールバックの問題の修正

### ビルドエラーが発生している
1. [エラーガイドを作成する](troubleshooting/build-errors.md) - SDK ヘッダーの依存関係
2. [委任方法](references/delegate-methods.md) - クラスエラーの抽象化
3. [よくある問題](troubleshooting/common-issues.md) - リンカエラー

### 実行時のエラーが発生します
1. [Windowsメッセージループ](troubleshooting/windows-message-loop.md) - コールバックが発砲しない
2. [よくある問題](troubleshooting/common-issues.md) - エラーコード表

### 画面共有を表示したい
1. [スクリーン共有サブスクリプション](examples/screen-share-subscription.md) - **映像からDIFFERENT!**
2. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - イベント主導パターン
3. [ビデオレンダリング](examples/video-rendering.md) - ビデオサブスクリプションと比較

### 生のビデオ/オーディオをキャプチャしたい
1. [キャンバスと生データ](concepts/canvas-vs-raw-data.md) - あなたのアプローチを選択する
2. [未加工ビデオ捕獲](examples/raw-video-capture.md) - YUV420フレームキャプチャ
3. [生のオーディオキャプチャ](examples/raw-audio-capture.md) - PCM オーディオキャプチャ
4. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - サブスクリプションパターン

### カスタムビデオ/オーディオ(仮想カメラ/マイク)を送信したい
1. [生のビデオを送って下さい](examples/send-raw-video.md) - カスタムビデオフレームを注入
2. [生の音声を送信します](examples/send-raw-audio.md) - カスタムオーディオを注入する
3. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - 外部ソースパターン

### セッションを記録したい
1. [クラウド録画](examples/cloud-recording.md) - クラウドの録画の開始/停止
2. [API リファレンス](references/windows-reference.md) - ヘルパーメソッドの記録

### ライブトランスクリプションを使いたい
1. [トランスクリプション](examples/transcription.md) - ライブキャプションを有効にします
2. [委任方法](references/delegate-methods.md) - トランスクリプションコールバック

### 参加者間のカスタムメッセージングが欲しい
1. [コマンド・チャネル](examples/command-channel.md) - カスタムコマンドの送信
2. [API リファレンス](references/windows-reference.md) - コマンド・チャネル・メソッド

### Win32ネイティブアプリをビルドしたい
1. [Win32 の統合](examples/dotnet-winforms/README.ja.md) - 直接SDK +キャンバスAPI
2. [ビデオレンダリング](examples/video-rendering.md) - キャンバス API パターン
3. [生産ガイドライン](examples/dotnet-winforms/README.ja.md) - ベストプラクティス

### WinForms(.NET)アプリをビルドしたい
1. [WinFormsの統合](examples/dotnet-winforms/README.ja.md) - C++/CLI のラッパー + 未加工データ
2. [C++/CLI パターン](examples/dotnet-winforms/README.ja.md) - gcroot, ファイナイザー, ロックビット
3. [生産ガイドライン](examples/dotnet-winforms/README.ja.md) - 使い捨て可能、スレッド安全

### WPF(.NET)アプリをビルドしたい
1. [WPFの統合](examples/dotnet-winforms/README.ja.md) - C++/CLI + BitmapSource の使い方
2. [Bitmap変換](examples/dotnet-winforms/README.ja.md) - 凍結()、ディスパッチ
3. [生産ガイドライン](examples/dotnet-winforms/README.ja.md) - パフォーマンスの最適化

### C#/.NET Framework(一般) を使わせたい
1. [.NETインテグレーションの概要](examples/dotnet-winforms/README.ja.md) - **完全なC++/CLIのラッパー ガイド**
2. [未加工ビデオ捕獲](examples/raw-video-capture.md) - YUV→RGB変換パターン
3. [セッション参加パターン](examples/session-join-pattern.md) - SDK の初期化フロー

### .NET 用の ANY ネイティブ C++ ライブラリをラップしたい
1. [C++/CLI Wrapper パターン](examples/dotnet-winforms/README.ja.md) - **完全8パターンガイド**
2. [パターン1:基本構造](examples/dotnet-winforms/README.ja.md) - プロジェクト設定+クラスレイアウト
3. [パターン3:gcrootコールバック](examples/dotnet-winforms/README.ja.md) - ネイティブ→管理イベント
4. [パターン4:使い捨て可能](examples/dotnet-winforms/README.ja.md) - クリーンアップパターン
5. [よくあるエラー](examples/dotnet-winforms/README.ja.md) - トラブルシューティング

### 特定の機能を実装したい
1. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - **詳しくはこちら**
2. [シングルトン・ヒエルアーキシー](concepts/singleton-hierarchy.md) - 機能に移動
3. [API リファレンス](references/windows-reference.md) - メソッドの署名

---

## 重要な文書

### 1.SDKアーキテクチャパターン(マスタードキュメンテーション)
[concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md)

普遍的な3ステップ パターン:
1. シングルトン(SDK、ヘルパー、セッション、ユーザー)を入手
2. デリゲート(イベントコールバック)の実装
3. 購読と使用

### 2. Windowsメッセージループ(MOSTコモンズ)
[troubleshooting/windows-message-loop.md](troubleshooting/windows-message-loop.md)

「メッセージが発砲しない」問題の99%は、Windowsメッセージループを欠落させることで引き起こされます。

### 3. シングルトン階層(NAVIGATION MAP)
[concepts/singleton-hierarchy.md](concepts/singleton-hierarchy.md)

あらゆる機能に達する方法を示す5レベルのディープナビゲーション。

---

## 主要学習

### 重要な発見:

1. **Windowsメッセージループは、MANDATORYです**
   - SDK は、コールバック用の Windows メッセージ ポンプを使用します。
   - 何もなければ、コールバックはキューに入れられますが、決して火をつけません
   - 参照: [Windowsメッセージループガイド](troubleshooting/windows-message-loop.md)

2. **会員登録onUserVideoStatusChanged, なしonUserJoin**
   - ユーザーが参加したときにビデオが準備できない場合があります
   - ビデオステータス変更コールバックを待ちます
   - 参照: [ビデオレンダリング](examples/video-rendering.md)

3. **二つのレンダリングパス**
   - キャンバス API:SDKがHWND(推奨)にレンダリング
   - 未加工データ管:YUVフレーム(高度)を受け取ります
   - 参照: [キャンバスと生データ](concepts/canvas-vs-raw-data.md)

4. **ヘルパーは、ストリームをのみ制御**
   - `videoHelper->startVideo()` カメラの起動
   - 他の人を見るには、キャンバス/パイプを購読
   - 参照: [シングルトン・ヒエルアーキシー](concepts/singleton-hierarchy.md)

5. **プラットフォームによるUIフレームワークの統合ディフューザー**
   - **ウィン32** : 直接SDK、キャンバスAPI(SDKはHWNDにレンダリング) - 最高のパフォーマンス
   - **WinForms** : C++/CLI のラッパー、未加工データ管、YUV→Bitmap、Invokerequired
   - **WPF** : 同じラッパー+ビットマップ→BitmapSource、ディスパッチャ、フリーズ()
   - 参照: [UIフレームワークの統合](examples/dotnet-winforms/README.ja.md)

6. **C++/CLI Wrapper パターン(ANY ネイティブライブラリ → .NET)**
   - `void*` ポインタ - 管理されたヘッダーからネイティブタイプを隠す
   - `gcroot&lt;T^>` - GCがネイティブコードで管理された参照を収集するのを防ぐ
   - ファイナイザー+ディストラクタ - `~Class()` 使い捨てクリーンアップのための `!Class()`
   - `pin_ptr` + `Marshal::Copy` - 配列/バッファ変換
   - `LockBits` - 画像を操作するためのSetPixelよりも100倍高速
   - スレッドマーシャリング - Invokerequired (WinForms) / ディスパッチ (WPF)
   - 参照: [C++/CLI Wrapper ガイド](examples/dotnet-winforms/README.ja.md)

7. **オーディオ接続タイミング**
   - 設定 `audioOption.connect = false` 参加中
   - コールバック `startAudio()` で `onSessionJoin` コールバック
   - 参照: [生産ガイドライン](examples/dotnet-winforms/README.ja.md)

---

## 早見表

### 「コードがコンパイルされない」
→ [エラーガイドを作成する](troubleshooting/build-errors.md)

### 「コールバックは火をつけない」
→ [Windowsメッセージループ](troubleshooting/windows-message-loop.md)

### 「動画サブスクリプションはエラー2を返す」
→ [ビデオレンダリング](examples/video-rendering.md) - オンユーザーVideoStatusChanged の購読

### 「クラスエラーを抽象化」
→ [委任方法](references/delegate-methods.md)

### 「【成熟】を実装する方法」
→ [SDK 建築パターン](concepts/sdk-architecture-pattern.md)

### 「コントロールラーの操作方法は?」
→ [シングルトン・ヒエルアーキシー](concepts/singleton-hierarchy.md)

### 「エラーコードとは何か」
→ [よくある問題](troubleshooting/common-issues.md)

---

## ドキュメントバージョン

基本情報 **Windows v2.x用のZoomビデオSDK**

---

**ハッピーコーディング!**

覚えておいてください: [SDK 建築パターン](concepts/sdk-architecture-pattern.md)は、SDK全体をロック解除するための鍵です。 最初に読んでください!

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: video-sdk/windows
description: "Zoom Video SDK for Windows - C++ integration for video sessions, raw audio/video capture, screen sharing, recording, and real-time communication"
user-invocable: false
triggers:
  - "video sdk windows"
  - "windows video sdk"
  - "video sdk raw data windows"
  - "windows custom video"
  - "c++ video sdk"
---

# Zoom Video SDK - Windows Development

Expert guidance for developing with the Zoom Video SDK on Windows. This SDK enables custom video applications, raw media capture/injection, cloud recording, live streaming, and real-time transcription on Windows platforms.

**Official Documentation**: https://developers.zoom.us/docs/video-sdk/windows/
**API Reference**: https://marketplacefront.zoom.us/sdk/custom/windows/
**Sample Repository**: https://github.com/zoom/videosdk-windows-rawdata-sample

## Quick Links

**New to Video SDK? Follow this path:**

1. **[SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)** - Universal 3-step pattern for ANY feature
2. **[Session Join Pattern](examples/session-join-pattern.md)** - Complete working code to join a session
3. **[Windows Message Loop](troubleshooting/windows-message-loop.md)** - **CRITICAL**: Fix callbacks not firing
4. **[Video Rendering](examples/video-rendering.md)** - Display video with Canvas API

**Reference:**
- **[Singleton Hierarchy](concepts/singleton-hierarchy.md)** - 5-level SDK navigation map
- **[API Reference](references/windows-reference.md)** - Methods, error codes, timing rules
- **[Delegate Methods](references/delegate-methods.md)** - All 80+ callback methods
- **[Sample Applications](references/samples.md)** - Official samples guide
- **[windows.md](windows.md)** - Secondary overview doc (pointer-style)
- **[SKILL.md](SKILL.md)** - Complete documentation navigation

**Having issues?**
- Callbacks not firing → [Windows Message Loop](troubleshooting/windows-message-loop.md)
- Build errors → [Build Errors Guide](troubleshooting/build-errors.md)
- Video subscribe fails → [Video Rendering](examples/video-rendering.md) (subscribe in `onUserVideoStatusChanged`)
- Quick diagnostics → [Common Issues](troubleshooting/common-issues.md)

**Building a Custom UI?**
- [Canvas vs Raw Data](concepts/canvas-vs-raw-data.md) - Choose your rendering approach
- [Raw Video Capture](examples/raw-video-capture.md) - YUV420 frame processing

## SDK Overview

The Zoom Video SDK for Windows is a C++ library that provides:
- **Session Management**: Join/leave video SDK sessions
- **Raw Data Access**: Capture raw audio/video frames (YUV420, PCM)
- **Raw Data Injection**: Send custom audio/video into sessions
- **Screen Sharing**: Share screens or inject custom share sources
- **Cloud Recording**: Record sessions to Zoom cloud
- **Live Streaming**: Stream to RTMP endpoints (YouTube, etc.)
- **Chat & Commands**: In-session messaging and command channels
- **Live Transcription**: Real-time speech-to-text
- **Subsessions**: Breakout room support
- **Whiteboard**: Collaborative whiteboard features
- **Annotations**: Screen share annotations
- **C# Integration**: C++/CLI wrapper for .NET applications

## Prerequisites

### System Requirements

- **OS**: Windows 10 (1903 or later) or Windows 11
- **Architecture**: x64 (recommended), x86, or ARM64
- **Visual Studio**: 2019 or 2022 (Community, Professional, or Enterprise)
- **Windows SDK**: 10.0.19041.0 or later
- **.NET Framework**: 4.8 or later (for C# applications)

### Visual Studio Workloads

Install these workloads via Visual Studio Installer:

1. **Desktop development with C++**
   - MSVC v142 or v143 compiler
   - Windows 10/11 SDK
   - C++ CMake tools (optional)

2. **.NET desktop development** (for C# applications)
   - .NET Framework 4.8 targeting pack
   - C++/CLI support

## Quick Start

### C++ Application

```cpp
#include <windows.h>
#include "zoom_video_sdk_api.h"
#include "zoom_video_sdk_interface.h"
#include "zoom_video_sdk_delegate_interface.h"

USING_ZOOM_VIDEO_SDK_NAMESPACE

// 1. Create SDK object
IZoomVideoSDK* video_sdk_obj = CreateZoomVideoSDKObj();

// 2. Initialize
ZoomVideoSDKInitParams init_params;
init_params.domain = L"https://zoom.us";
init_params.enableLog = true;
init_params.logFilePrefix = L"zoom_win_video";
init_params.videoRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.shareRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.audioRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;

ZoomVideoSDKErrors err = video_sdk_obj->initialize(init_params);

// 3. Add event listener
video_sdk_obj->addListener(myDelegate);

// 4. Join session (IMPORTANT: set audioOption.connect = false)
ZoomVideoSDKSessionContext session_context;
session_context.sessionName = L"my-session";
session_context.userName = L"Windows User";
session_context.token = L"your-jwt-token";
session_context.videoOption.localVideoOn = false;
session_context.audioOption.connect = false;  // Connect audio after join
session_context.audioOption.mute = true;

IZoomVideoSDKSession* session = video_sdk_obj->joinSession(session_context);

// 5. CRITICAL: Add Windows message pump for callbacks to work
bool running = true;
while (running) {
    // Process Windows messages (required for SDK callbacks)
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    
    // Your application logic here
    Sleep(10);
}
```

### C# Application

```csharp
using ZoomVideoSDK;

var sdkManager = new ZoomSDKManager();
sdkManager.Initialize();
sdkManager.JoinSession("my-session", "jwt-token", "User Name", "");
```

## Key Features

| Feature | Description |
|---------|-------------|
| **Session Management** | Join, leave, and manage video sessions |
| **Raw Video (YUV I420)** | Capture and inject raw video frames |
| **Raw Audio (PCM)** | Capture and inject raw audio data |
| **Screen Sharing** | Share screens or custom content |
| **Cloud Recording** | Record sessions to Zoom cloud |
| **Live Streaming** | Stream to RTMP endpoints |
| **Chat** | Send/receive chat messages |
| **Command Channel** | Custom command messaging |
| **Live Transcription** | Real-time speech-to-text |
| **C# Support** | Full .NET Framework integration |

## Sample Applications

**Official Repository**: https://github.com/zoom/videosdk-windows-rawdata-sample

| Sample | Description |
|--------|-------------|
| VSDK_SkeletonDemo | Minimal session join - **start here** |
| VSDK_getRawVideo | Capture YUV420 video frames |
| VSDK_getRawAudio | Capture PCM audio |
| VSDK_sendRawVideo | Inject custom video (virtual camera) |
| VSDK_sendRawAudio | Inject custom audio (virtual mic) |
| VSDK_CloudRecording | Cloud recording control |
| VSDK_CommandChannel | Custom command messaging |
| VSDK_TranscriptionAndTranslation | Live captions |

**See complete guide**: [Sample Applications Reference](references/samples.md)

## Critical Gotchas and Best Practices

### ⚠️ CRITICAL: Windows Message Pump Required

**The #1 issue that causes session joins to hang with no callbacks:**

All Windows applications using the Zoom SDK **MUST** process Windows messages. The SDK uses Windows messages to deliver callbacks like `onSessionJoin()`, `onError()`, etc.

**Problem**: Without a message pump, `joinSession()` appears to succeed but callbacks never fire.

**Solution**: Add this to your main loop:

```cpp
while (running) {
    // REQUIRED: Process Windows messages
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    
    // Your application logic
    Sleep(10);
}
```

**Applies to**:
- Console applications (no automatic message pump)
- Custom main loops
- Applications that don't use standard WinMain/WndProc

**GUI applications** using WinMain with standard message loop already have this.

### Audio Connection Strategy

**Best Practice**: Set `audioOption.connect = false` when joining, then connect audio in the `onSessionJoin()` callback.

```cpp
// During join
session_context.audioOption.connect = false;  // Don't connect yet
session_context.audioOption.mute = true;

// In onSessionJoin() callback
void onSessionJoin() override {
    IZoomVideoSDKAudioHelper* audioHelper = video_sdk_obj->getAudioHelper();
    if (audioHelper) {
        audioHelper->startAudio();  // Connect now
    }
}
```

**Why**: This pattern is used in all official Zoom samples. It separates session join from audio initialization for better reliability and error handling.

### All Delegate Callbacks Must Be Implemented

The `IZoomVideoSDKDelegate` interface has 70+ pure virtual methods. **ALL must be implemented**, even if empty:

```cpp
// Required even if you don't use them
void onProxyDetectComplete() override {}
void onUserWhiteboardShareStatusChanged(IZoomVideoSDKUser*, IZoomVideoSDKWhiteboardHelper*) override {}
// ... etc
```

**Tip**: Check the SDK version's `zoom_video_sdk_delegate_interface.h` for the complete list. The interface changes between SDK versions.

### Memory Mode for Raw Data

Always use heap mode for raw data memory:

```cpp
init_params.videoRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.shareRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.audioRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
```

Stack mode can cause issues with large video frames.

### Thread Safety

SDK callbacks execute on SDK threads, not your main thread:
- Don't perform heavy operations in callbacks
- Don't call `cleanup()` from within callbacks
- Use thread-safe queues for passing data to UI thread
- Use mutexes when accessing shared state

### Consult Official Samples First

When SDK behavior is unexpected, **always check the official samples** before troubleshooting:

**Local samples**:
- `C:\tempsdk\Zoom_VideoSDK_Windows_RawDataDemos\VSDK_SkeletonDemo\` (simplest)
- `C:\tempsdk\sdksamples\zoom-video-sdk-windows-2.4.12\Sample-Libs\x64\demo\`

Official samples show correct patterns for:
- Message pump implementation ✓
- Audio connection strategy ✓
- Error handling ✓
- Memory management ✓

## Video Rendering - Two Approaches

The Zoom SDK provides **two different ways** to render video. Choose based on your needs.

### 🎯 Canvas API (Recommended for Most Use Cases)

**Best for**: Standard applications, clean video quality, ease of implementation

The SDK renders video directly to your HWND. **No YUV conversion needed**.

```cpp
// Subscribe to a user's video with Canvas API
IZoomVideoSDKCanvas* canvas = user->GetVideoCanvas();
if (canvas) {
    ZoomVideoSDKErrors ret = canvas->subscribeWithView(
        hwnd,                                    // Your window handle
        ZoomVideoSDKVideoAspect_PanAndScan,     // Fit to window, may crop
        ZoomVideoSDKResolution_Auto              // Let SDK choose best resolution
    );
    
    if (ret == ZoomVideoSDKErrors_Success) {
        // SDK is now rendering directly to your window!
    }
}

// Unsubscribe when done
canvas->unSubscribeWithView(hwnd);
```

**Advantages**:
- ✅ **Best quality** - SDK uses optimized, hardware-accelerated rendering
- ✅ **No artifacts** - Professional video quality
- ✅ **Simple code** - 3 lines to subscribe
- ✅ **Better performance** - No CPU-intensive YUV conversion
- ✅ **Automatic scaling** - SDK handles window resizing
- ✅ **Aspect ratio** - Built-in aspect ratio handling

**Example from official .NET sample**:
```cpp
// Self video preview
IZoomVideoSDKCanvas* canvas = myself->GetVideoCanvas();
canvas->subscribeWithView(selfVideoHwnd, aspect, resolution);

// Remote user video
IZoomVideoSDKCanvas* remoteCanvas = remoteUser->GetVideoCanvas();
remoteCanvas->subscribeWithView(remoteVideoHwnd, aspect, resolution);
```

**Video Aspect Options**:
- `ZoomVideoSDKVideoAspect_Original` - Letterbox/pillarbox, no cropping
- `ZoomVideoSDKVideoAspect_FullFilled` - Fill window, may crop edges
- `ZoomVideoSDKVideoAspect_PanAndScan` - Smart crop to fill window
- `ZoomVideoSDKVideoAspect_LetterBox` - Show full video with black bars

**Resolution Options**:
- `ZoomVideoSDKResolution_90P`
- `ZoomVideoSDKResolution_180P`
- `ZoomVideoSDKResolution_360P` - Good balance
- `ZoomVideoSDKResolution_720P` - HD quality
- `ZoomVideoSDKResolution_1080P`
- `ZoomVideoSDKResolution_Auto` - Let SDK decide (recommended)

### 🔧 Raw Data Pipe (Advanced Use Cases)

**Best for**: Custom video processing, effects, recording, computer vision

You receive raw YUV420 frames and handle rendering yourself.

```cpp
// 1. Create a delegate to receive frames
class VideoRenderer : public IZoomVideoSDKRawDataPipeDelegate {
public:
    void onRawDataFrameReceived(YUVRawDataI420* data) override {
        int width = data->GetStreamWidth();
        int height = data->GetStreamHeight();
        
        char* yBuffer = data->GetYBuffer();
        char* uBuffer = data->GetUBuffer();
        char* vBuffer = data->GetVBuffer();
        
        // Convert YUV420 to RGB and render
        ConvertYUVToRGB(yBuffer, uBuffer, vBuffer, width, height);
        RenderToWindow(rgbBuffer, width, height);
    }
    
    void onRawDataStatusChanged(RawDataStatus status) override {
        // Handle video on/off
    }
};

// 2. Subscribe to raw data
IZoomVideoSDKRawDataPipe* pipe = user->GetVideoPipe();
VideoRenderer* renderer = new VideoRenderer();
pipe->subscribe(ZoomVideoSDKResolution_720P, renderer);
```

**YUV420 to RGB Conversion** (ITU-R BT.601):
```cpp
void ConvertYUV420ToRGB(char* yBuffer, char* uBuffer, char* vBuffer, 
                        int width, int height) {
    for (int y = 0; y < height; y++) {
        for (int x = 0; x < width; x++) {
            int yIndex = y * width + x;
            int uvIndex = (y / 2) * (width / 2) + (x / 2);
            
            int Y = (unsigned char)yBuffer[yIndex];
            int U = (unsigned char)uBuffer[uvIndex];
            int V = (unsigned char)vBuffer[uvIndex];
            
            // YUV to RGB conversion
            int C = Y - 16;
            int D = U - 128;
            int E = V - 128;
            
            int R = (298 * C + 409 * E + 128) >> 8;
            int G = (298 * C - 100 * D - 208 * E + 128) >> 8;
            int B = (298 * C + 516 * D + 128) >> 8;
            
            // Clamp to [0, 255]
            R = (R < 0) ? 0 : (R > 255) ? 255 : R;
            G = (G < 0) ? 0 : (G > 255) ? 255 : G;
            B = (B < 0) ? 0 : (B > 255) ? 255 : B;
            
            // Store RGB (BGR format for Windows)
            rgbBuffer[yIndex * 3 + 0] = (unsigned char)B;
            rgbBuffer[yIndex * 3 + 1] = (unsigned char)G;
            rgbBuffer[yIndex * 3 + 2] = (unsigned char)R;
        }
    }
}
```

**Render with GDI**:
```cpp
void RenderToWindow(unsigned char* rgbBuffer, int width, int height) {
    HDC hdc = GetDC(hwnd);
    
    BITMAPINFO bmi = {};
    bmi.bmiHeader.biSize = sizeof(BITMAPINFOHEADER);
    bmi.bmiHeader.biWidth = width;
    bmi.bmiHeader.biHeight = -height;  // Negative for top-down
    bmi.bmiHeader.biPlanes = 1;
    bmi.bmiHeader.biBitCount = 24;     // 24-bit RGB
    bmi.bmiHeader.biCompression = BI_RGB;
    
    RECT rect;
    GetClientRect(hwnd, &rect);
    
    StretchDIBits(hdc,
        0, 0, rect.right, rect.bottom,  // Destination
        0, 0, width, height,              // Source
        rgbBuffer, &bmi,
        DIB_RGB_COLORS, SRCCOPY);
    
    ReleaseDC(hwnd, hdc);
}
```

**Disadvantages**:
- ⚠️ **CPU intensive** - YUV conversion can cause frame drops
- ⚠️ **Artifacts** - Manual rendering may show tearing/artifacts
- ⚠️ **Complex** - More code to maintain
- ⚠️ **Performance** - Slower than Canvas API

**Use Raw Data When**:
- Adding video filters/effects
- Recording to custom formats
- Computer vision processing
- Custom compositing
- Streaming to non-standard outputs

### Self Video vs Remote Users

**Self Video** (your own camera):

**Option A: Canvas API**
```cpp
IZoomVideoSDKSession* session = sdk->getSessionInfo();
IZoomVideoSDKUser* myself = session->getMyself();
IZoomVideoSDKCanvas* canvas = myself->GetVideoCanvas();
canvas->subscribeWithView(selfVideoHwnd, aspect, resolution);
```

**Option B: Video Preview** (for self only)
```cpp
IZoomVideoSDKVideoHelper* videoHelper = sdk->getVideoHelper();
videoHelper->startVideo();  // Start transmission

// For preview rendering
videoHelper->startVideoCanvasPreview(selfVideoHwnd, aspect, resolution);
```

**Remote Users** (other participants):

**Canvas API** (recommended):
```cpp
// In onUserJoin callback
void onUserJoin(IZoomVideoSDKUserHelper*, IVideoSDKVector<IZoomVideoSDKUser*>* userList) {
    for (int i = 0; i < userList->GetCount(); i++) {
        IZoomVideoSDKUser* user = userList->GetItem(i);
        IZoomVideoSDKCanvas* canvas = user->GetVideoCanvas();
        canvas->subscribeWithView(userVideoHwnd, aspect, resolution);
    }
}
```

### Event-Driven Subscription Pattern

⚠️ **CRITICAL**: Video subscription must be **event-driven** and **manual**.

**Key Events**:

1. **`onSessionJoin`** - Subscribe to self video
2. **`onUserJoin`** - Subscribe to new remote users
3. **`onUserVideoStatusChanged`** - Re-subscribe when video turns on/off
4. **`onUserLeave`** - Unsubscribe and cleanup

**Complete Pattern**:

```cpp
class MainFrame : public IZoomVideoSDKDelegate {
private:
    std::map<IZoomVideoSDKUser*, IZoomVideoSDKCanvas*> subscribedUsers_;
    HWND videoWindow_;
    
public:
    void onSessionJoin() override {
        // Start your own video
        IZoomVideoSDKVideoHelper* videoHelper = sdk->getVideoHelper();
        videoHelper->startVideo();
        
        // Subscribe to self video
        IZoomVideoSDKUser* myself = sdk->getSessionInfo()->getMyself();
        SubscribeToUser(myself);
    }
    
    void onUserJoin(IZoomVideoSDKUserHelper*, 
                    IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // Get current user to exclude self
        IZoomVideoSDKUser* myself = sdk->getSessionInfo()->getMyself();
        
        for (int i = 0; i < userList->GetCount(); i++) {
            IZoomVideoSDKUser* user = userList->GetItem(i);
            
            // IMPORTANT: Only subscribe to REMOTE users!
            if (user != myself) {
                SubscribeToUser(user);
            }
        }
    }
    
    void onUserVideoStatusChanged(IZoomVideoSDKVideoHelper*, 
                                  IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        IZoomVideoSDKUser* myself = sdk->getSessionInfo()->getMyself();
        
        for (int i = 0; i < userList->GetCount(); i++) {
            IZoomVideoSDKUser* user = userList->GetItem(i);
            if (user != myself) {
                // Re-subscribe when video status changes
                SubscribeToUser(user);
            }
        }
    }
    
    void onUserLeave(IZoomVideoSDKUserHelper*, 
                    IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        for (int i = 0; i < userList->GetCount(); i++) {
            IZoomVideoSDKUser* user = userList->GetItem(i);
            UnsubscribeFromUser(user);
        }
    }
    
    void onSessionLeave() override {
        // Cleanup all subscriptions
        for (auto& pair : subscribedUsers_) {
            IZoomVideoSDKCanvas* canvas = pair.second;
            if (canvas) {
                canvas->unSubscribeWithView(videoWindow_);
            }
        }
        subscribedUsers_.clear();
    }
    
private:
    void SubscribeToUser(IZoomVideoSDKUser* user) {
        if (!user || subscribedUsers_.find(user) != subscribedUsers_.end())
            return;
            
        IZoomVideoSDKCanvas* canvas = user->GetVideoCanvas();
        if (canvas) {
            ZoomVideoSDKErrors ret = canvas->subscribeWithView(
                videoWindow_,
                ZoomVideoSDKVideoAspect_PanAndScan,
                ZoomVideoSDKResolution_Auto
            );
            
            if (ret == ZoomVideoSDKErrors_Success) {
                subscribedUsers_[user] = canvas;
            }
        }
    }
    
    void UnsubscribeFromUser(IZoomVideoSDKUser* user) {
        auto it = subscribedUsers_.find(user);
        if (it != subscribedUsers_.end()) {
            IZoomVideoSDKCanvas* canvas = it->second;
            if (canvas) {
                canvas->unSubscribeWithView(videoWindow_);
            }
            subscribedUsers_.erase(it);
        }
    }
};
```

**Key Points**:
- ✅ Subscribe in response to events (onUserJoin, onUserVideoStatusChanged)
- ✅ Always exclude current user from remote subscriptions
- ✅ Unsubscribe on onUserLeave
- ✅ Clean up all subscriptions on onSessionLeave
- ✅ Track subscriptions in a map for lifecycle management

### ⚠️ Screen Share Subscription (DIFFERENT from Video!)

**CRITICAL**: Screen share subscription uses `IZoomVideoSDKShareAction` from the callback, NOT `user->GetShareCanvas()`!

```cpp
// WRONG - This won't work for remote screen shares!
user->GetShareCanvas()->subscribeWithView(hwnd, ...);

// CORRECT - Use IZoomVideoSDKShareAction from onUserShareStatusChanged callback
void onUserShareStatusChanged(IZoomVideoSDKShareHelper* pShareHelper,
                               IZoomVideoSDKUser* pUser,
                               IZoomVideoSDKShareAction* pShareAction) {
    if (!pShareAction) return;
    
    ZoomVideoSDKShareStatus status = pShareAction->getShareStatus();
    
    if (status == ZoomVideoSDKShareStatus_Start || 
        status == ZoomVideoSDKShareStatus_Resume) {
        // Subscribe to the share using Canvas API
        IZoomVideoSDKCanvas* shareCanvas = pShareAction->getShareCanvas();
        if (shareCanvas) {
            shareCanvas->subscribeWithView(shareWindow_, 
                ZoomVideoSDKVideoAspect_Original);
        }
    }
    else if (status == ZoomVideoSDKShareStatus_Stop) {
        // Unsubscribe when share stops
        IZoomVideoSDKCanvas* shareCanvas = pShareAction->getShareCanvas();
        if (shareCanvas) {
            shareCanvas->unSubscribeWithView(shareWindow_);
        }
    }
}
```

**Why is share different from video?**
- **Video**: Each user has one video stream → use `user->GetVideoCanvas()`
- **Share**: A user can have multiple share actions (multi-share) → use `IZoomVideoSDKShareAction*` from callback
- The `IZoomVideoSDKShareAction` object represents a specific share stream and contains the share status, type, and rendering interfaces

**See also**: [Screen Share Subscription Example](examples/screen-share-subscription.md)

### Multi-User Video Layout

For multiple participants, you need **one HWND per user**:

```cpp
// Create separate windows/panels for each user
HWND selfVideoWindow = CreateWindow(...);   // Your video
HWND user1Window = CreateWindow(...);       // User 1's video
HWND user2Window = CreateWindow(...);       // User 2's video

// Subscribe each user to their own window
myself->GetVideoCanvas()->subscribeWithView(selfVideoWindow, ...);
user1->GetVideoCanvas()->subscribeWithView(user1Window, ...);
user2->GetVideoCanvas()->subscribeWithView(user2Window, ...);
```

**Layout Strategies**:
- Grid layout (2x2, 3x3)
- Gallery view (scrollable)
- Active speaker (large) + thumbnails
- Picture-in-picture

### Common Video Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| Video not showing | Not calling `startVideo()` | Call `videoHelper->startVideo()` in `onSessionJoin` |
| Artifacts/tearing | Using Raw Data Pipe | Switch to Canvas API |
| Poor performance | YUV conversion on UI thread | Use Canvas API or move conversion to worker thread |
| Video freezes | Not processing Windows messages | Add message pump to main loop |
| Can't see self | Subscribing to wrong user | Use `session->getMyself()` for self video |
| Seeing self in remote list | Not excluding self | Check `if (user != myself)` before subscribing |

## Complete Documentation Library

This skill includes comprehensive guides organized by category:

### Core Concepts (Start Here!)
- **[SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)** - Universal 3-step pattern for ANY feature
- **[Singleton Hierarchy](concepts/singleton-hierarchy.md)** - 5-level navigation guide
- **[Canvas vs Raw Data](concepts/canvas-vs-raw-data.md)** - Choose your rendering approach

### Complete Examples
- **[Session Join Pattern](examples/session-join-pattern.md)** - JWT auth + session join with full code
- **[Video Rendering](examples/video-rendering.md)** - Canvas API video display
- **[Screen Share Subscription](examples/screen-share-subscription.md)** - View remote screen shares (DIFFERENT from video!)
- **[Raw Video Capture](examples/raw-video-capture.md)** - YUV420 frame capture
- **[Raw Audio Capture](examples/raw-audio-capture.md)** - PCM audio capture
- **[Send Raw Video](examples/send-raw-video.md)** - Virtual camera (inject custom video)
- **[Send Raw Audio](examples/send-raw-audio.md)** - Virtual mic (inject custom audio)
- **[Cloud Recording](examples/cloud-recording.md)** - Cloud recording control
- **[Command Channel](examples/command-channel.md)** - Custom command messaging
- **[Transcription](examples/transcription.md)** - Live transcription/captions

### UI Framework Integration
- **[Win32 Native](examples/dotnet-winforms/README.md#option-1-win32-native-c---direct-sdk)** - Direct SDK usage with Canvas API (best performance)
- **[WinForms (.NET)](examples/dotnet-winforms/README.md#option-2-winforms-c--ccli-wrapper)** - C++/CLI wrapper + Raw Data Pipe
- **[WPF (.NET)](examples/dotnet-winforms/README.md#option-3-wpf-c--ccli-wrapper)** - C++/CLI wrapper + BitmapSource conversion
- **[Production Quality Guidelines](examples/dotnet-winforms/README.md#production-quality-review)** - Checklist and common issues

### C++/CLI Wrapper Patterns (Wrapping ANY Native Library)
- **[Complete Guide](examples/dotnet-winforms/README.md#ccli-wrapper-patterns-for-net-integration)** - 8 patterns for native→.NET interop
- **[Pattern 1: Basic Structure](examples/dotnet-winforms/README.md#pattern-1-basic-wrapper-structure)** - Project setup, class layout
- **[Pattern 2: void* Pointers](examples/dotnet-winforms/README.md#pattern-2-opaque-void-pointers)** - Hide native types
- **[Pattern 3: gcroot Callbacks](examples/dotnet-winforms/README.md#pattern-3-gcrootT-for-nativemanaged-callbacks)** - Native→Managed events
- **[Pattern 4: IDisposable](examples/dotnet-winforms/README.md#pattern-4-destructor--finalizer-idisposable)** - Cleanup pattern
- **[Pattern 5: Strings](examples/dotnet-winforms/README.md#pattern-5-string-conversion)** - String^ ↔ wstring/string
- **[Pattern 6: Arrays](examples/dotnet-winforms/README.md#pattern-6-arraybuffer-conversion)** - pin_ptr, Marshal::Copy
- **[Pattern 7: Threading](examples/dotnet-winforms/README.md#pattern-7-thread-marshaling-native-thread--ui-thread)** - UI thread dispatch
- **[Pattern 8: LockBits](examples/dotnet-winforms/README.md#pattern-8-lockbits-for-fast-image-manipulation)** - Fast image conversion
- **[Common Errors](examples/dotnet-winforms/README.md#common-wrapper-errors)** - Troubleshooting

### Troubleshooting
- **[Windows Message Loop](troubleshooting/windows-message-loop.md)** - **CRITICAL**: Why callbacks don't fire
- **[Build Errors](troubleshooting/build-errors.md)** - SDK header dependency fixes
- **[Common Issues](troubleshooting/common-issues.md)** - Quick diagnostics & error codes

### References
- **[API Reference](references/windows-reference.md)** - 5-level API hierarchy, methods, error codes
- **[Delegate Methods](references/delegate-methods.md)** - All 80+ callback methods
- **[SKILL.md](SKILL.md)** - Complete navigation guide

### Most Critical Issues (From Real Debugging)

1. **Callbacks not firing** → Missing Windows message loop (99% of issues)
   - See: [Windows Message Loop Guide](troubleshooting/windows-message-loop.md)

2. **Video subscribe returns error 2** → Subscribing too early
   - See: [Video Rendering](examples/video-rendering.md) - Subscribe in `onUserVideoStatusChanged`

3. **Abstract class errors** → Missing virtual method implementations
   - See: [Delegate Methods](references/delegate-methods.md)

### Key Insight

**Once you learn the 3-step pattern, you can implement ANY feature:**
1. Get singleton → 2. Implement delegate → 3. Subscribe & use

See: [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)

## Resources

- **Official Docs**: https://developers.zoom.us/docs/video-sdk/windows/
- **API Reference**: https://marketplacefront.zoom.us/sdk/custom/windows/
- **Dev Forum**: https://devforum.zoom.us/
- **GitHub Samples**: https://github.com/zoom/videosdk-windows-rawdata-sample
- **Working Sample**: `C:\tempsdk\zoom-video-sdk-windows-sample\` (complete implementation)

---

**Need help?** Start with [SKILL.md](SKILL.md) for complete navigation.


## Merged from video-sdk/windows/SKILL.md

# Zoom Video SDK Windows - Complete Documentation Index

## Quick Start Path

**If you're new to the SDK, follow this order:**

0. **Overview** → [windows.md](windows.md)
1. **Read the architecture pattern** → [concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md)
   - Universal formula: Singleton → Delegate → Subscribe
   - Once you understand this, you can implement any feature

2. **Fix build errors** → [troubleshooting/build-errors.md](troubleshooting/build-errors.md)
   - SDK header dependencies
   - Required include order

3. **Implement session join** → [examples/session-join-pattern.md](examples/session-join-pattern.md)
   - Complete working JWT + session join code

4. **Fix callback issues** → [troubleshooting/windows-message-loop.md](troubleshooting/windows-message-loop.md)
   - **CRITICAL**: Why callbacks don't fire without Windows message loop

5. **Implement video** → [examples/video-rendering.md](examples/video-rendering.md)
   - Canvas API (SDK-rendered) vs Raw Data Pipe

6. **Troubleshoot any issues** → [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
   - Quick diagnostic checklist
   - Error code tables

---

## Documentation Structure

```
video-sdk/windows/
├── SKILL.md                           # Main skill overview
├── SKILL.md                           # This file - navigation guide
├── windows.md                          # Secondary overview doc (pointer-style)
│
├── concepts/                          # Core architectural patterns
│   ├── sdk-architecture-pattern.md   # Universal formula for ANY feature
│   ├── singleton-hierarchy.md        # 5-level navigation guide
│   └── canvas-vs-raw-data.md         # SDK-rendered vs self-rendered choice
│
├── examples/                          # Complete working code
│   ├── session-join-pattern.md       # JWT auth + session join
│   ├── video-rendering.md            # Canvas API video display
│   ├── screen-share-subscription.md  # View remote screen shares
│   ├── raw-video-capture.md          # YUV420 raw frame capture
│   ├── raw-audio-capture.md          # PCM audio capture
│   ├── send-raw-video.md             # Virtual camera (inject video)
│   ├── send-raw-audio.md             # Virtual mic (inject audio)
│   ├── cloud-recording.md            # Cloud recording control
│   ├── command-channel.md            # Custom command messaging
│   ├── transcription.md              # Live transcription/captions
│   └── dotnet-winforms/              # UI Framework integration
│       └── README.md                 # Win32, WinForms, WPF patterns
│                                     # C++/CLI wrapper patterns
│                                     # Production quality guidelines
│
├── troubleshooting/                   # Problem solving guides
│   ├── windows-message-loop.md       # CRITICAL - Why callbacks fail
│   ├── build-errors.md               # Header dependency fixes
│   └── common-issues.md              # Quick diagnostic workflow
│
└── references/                        # Reference documentation
    ├── windows-reference.md           # API hierarchy, methods, error codes
    ├── delegate-methods.md            # All 80+ callback methods
    └── samples.md                     # Official samples guide
```

---

## By Use Case

### I want to build a video app
1. [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - Understand the pattern
2. [Session Join Pattern](examples/session-join-pattern.md) - Join sessions
3. [Video Rendering](examples/video-rendering.md) - Display video
4. [Windows Message Loop](troubleshooting/windows-message-loop.md) - Fix callback issues

### I'm getting build errors
1. [Build Errors Guide](troubleshooting/build-errors.md) - SDK header dependencies
2. [Delegate Methods](references/delegate-methods.md) - Abstract class errors
3. [Common Issues](troubleshooting/common-issues.md) - Linker errors

### I'm getting runtime errors
1. [Windows Message Loop](troubleshooting/windows-message-loop.md) - Callbacks not firing
2. [Common Issues](troubleshooting/common-issues.md) - Error code tables

### I want to view screen shares
1. [Screen Share Subscription](examples/screen-share-subscription.md) - **DIFFERENT from video!**
2. [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - Event-driven pattern
3. [Video Rendering](examples/video-rendering.md) - Compare with video subscription

### I want to capture raw video/audio
1. [Canvas vs Raw Data](concepts/canvas-vs-raw-data.md) - Choose your approach
2. [Raw Video Capture](examples/raw-video-capture.md) - YUV420 frame capture
3. [Raw Audio Capture](examples/raw-audio-capture.md) - PCM audio capture
4. [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - Subscription pattern

### I want to send custom video/audio (virtual camera/mic)
1. [Send Raw Video](examples/send-raw-video.md) - Inject custom video frames
2. [Send Raw Audio](examples/send-raw-audio.md) - Inject custom audio
3. [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - External source pattern

### I want to record sessions
1. [Cloud Recording](examples/cloud-recording.md) - Start/stop cloud recording
2. [API Reference](references/windows-reference.md) - Recording helper methods

### I want to use live transcription
1. [Transcription](examples/transcription.md) - Enable live captions
2. [Delegate Methods](references/delegate-methods.md) - Transcription callbacks

### I want custom messaging between participants
1. [Command Channel](examples/command-channel.md) - Send custom commands
2. [API Reference](references/windows-reference.md) - Command channel methods

### I want to build a Win32 native app
1. [Win32 Integration](examples/dotnet-winforms/README.md#option-1-win32-native-c---direct-sdk) - Direct SDK + Canvas API
2. [Video Rendering](examples/video-rendering.md) - Canvas API patterns
3. [Production Guidelines](examples/dotnet-winforms/README.md#production-quality-review) - Best practices

### I want to build a WinForms (.NET) app
1. [WinForms Integration](examples/dotnet-winforms/README.md#option-2-winforms-c--ccli-wrapper) - C++/CLI wrapper + Raw Data
2. [C++/CLI Patterns](examples/dotnet-winforms/README.md#ccli-wrapper-patterns-for-net-integration) - gcroot, Finalizer, LockBits
3. [Production Guidelines](examples/dotnet-winforms/README.md#production-quality-review) - IDisposable, thread safety

### I want to build a WPF (.NET) app
1. [WPF Integration](examples/dotnet-winforms/README.md#option-3-wpf-c--ccli-wrapper) - C++/CLI + BitmapSource
2. [Bitmap Conversion](examples/dotnet-winforms/README.md#2-bitmap--bitmapsource-conversion) - Freeze(), Dispatcher
3. [Production Guidelines](examples/dotnet-winforms/README.md#production-quality-review) - Performance optimization

### I want to use C# / .NET Framework (general)
1. [.NET Integration Overview](examples/dotnet-winforms/README.md) - **Complete C++/CLI wrapper guide**
2. [Raw Video Capture](examples/raw-video-capture.md) - YUV→RGB conversion patterns
3. [Session Join Pattern](examples/session-join-pattern.md) - SDK initialization flow

### I want to wrap ANY native C++ library for .NET
1. [C++/CLI Wrapper Patterns](examples/dotnet-winforms/README.md#ccli-wrapper-patterns-for-net-integration) - **Complete 8-pattern guide**
2. [Pattern 1: Basic Structure](examples/dotnet-winforms/README.md#pattern-1-basic-wrapper-structure) - Project setup + class layout
3. [Pattern 3: gcroot Callbacks](examples/dotnet-winforms/README.md#pattern-3-gcrootT-for-nativemanaged-callbacks) - Native→Managed events
4. [Pattern 4: IDisposable](examples/dotnet-winforms/README.md#pattern-4-destructor--finalizer-idisposable) - Cleanup pattern
5. [Common Errors](examples/dotnet-winforms/README.md#common-wrapper-errors) - Troubleshooting

### I want to implement a specific feature
1. [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - **START HERE!**
2. [Singleton Hierarchy](concepts/singleton-hierarchy.md) - Navigate to the feature
3. [API Reference](references/windows-reference.md) - Method signatures

---

## Most Critical Documents

### 1. SDK Architecture Pattern (MASTER DOCUMENT)
**[concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md)**

The universal 3-step pattern:
1. Get singleton (SDK, helpers, session, users)
2. Implement delegate (event callbacks)
3. Subscribe and use

### 2. Windows Message Loop (MOST COMMON ISSUE)
**[troubleshooting/windows-message-loop.md](troubleshooting/windows-message-loop.md)**

99% of "callbacks not firing" issues are caused by missing Windows message loop.

### 3. Singleton Hierarchy (NAVIGATION MAP)
**[concepts/singleton-hierarchy.md](concepts/singleton-hierarchy.md)**

5-level deep navigation showing how to reach every feature.

---

## Key Learnings

### Critical Discoveries:

1. **Windows Message Loop is MANDATORY**
   - SDK uses Windows message pump for callbacks
   - Without it, callbacks are queued but never fire
   - See: [Windows Message Loop Guide](troubleshooting/windows-message-loop.md)

2. **Subscribe in onUserVideoStatusChanged, NOT onUserJoin**
   - Video may not be ready when user joins
   - Wait for video status change callback
   - See: [Video Rendering](examples/video-rendering.md)

3. **Two Rendering Paths**
   - Canvas API: SDK renders to your HWND (recommended)
   - Raw Data Pipe: You receive YUV frames (advanced)
   - See: [Canvas vs Raw Data](concepts/canvas-vs-raw-data.md)

4. **Helpers Control YOUR Streams Only**
   - `videoHelper->startVideo()` starts YOUR camera
   - To see others, subscribe to their Canvas/Pipe
   - See: [Singleton Hierarchy](concepts/singleton-hierarchy.md)

5. **UI Framework Integration Differs by Platform**
   - **Win32**: Direct SDK, Canvas API (SDK renders to HWND) - best performance
   - **WinForms**: C++/CLI wrapper, Raw Data Pipe, YUV→Bitmap, InvokeRequired
   - **WPF**: Same wrapper + Bitmap→BitmapSource, Dispatcher, Freeze()
   - See: [UI Framework Integration](examples/dotnet-winforms/README.md)

6. **C++/CLI Wrapper Patterns (for ANY native library → .NET)**
   - `void*` pointers - hide native types from managed headers
   - `gcroot<T^>` - prevent GC from collecting managed references in native code
   - Finalizer + Destructor - `~Class()` and `!Class()` for IDisposable cleanup
   - `pin_ptr` + `Marshal::Copy` - array/buffer conversion
   - `LockBits` - 100x faster than SetPixel for image manipulation
   - Thread marshaling - InvokeRequired (WinForms) / Dispatcher (WPF)
   - See: [C++/CLI Wrapper Guide](examples/dotnet-winforms/README.md#ccli-wrapper-patterns-for-net-integration)

7. **Audio Connection Timing**
   - Set `audioOption.connect = false` during join
   - Call `startAudio()` in `onSessionJoin` callback
   - See: [Production Guidelines](examples/dotnet-winforms/README.md#production-quality-review)

---

## Quick Reference

### "My code won't compile"
→ [Build Errors Guide](troubleshooting/build-errors.md)

### "Callbacks never fire"
→ [Windows Message Loop](troubleshooting/windows-message-loop.md)

### "Video subscription returns error 2"
→ [Video Rendering](examples/video-rendering.md) - Subscribe in onUserVideoStatusChanged

### "Abstract class error"
→ [Delegate Methods](references/delegate-methods.md)

### "How do I implement [feature]?"
→ [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)

### "How do I navigate to [controller]?"
→ [Singleton Hierarchy](concepts/singleton-hierarchy.md)

### "What error code means what?"
→ [Common Issues](troubleshooting/common-issues.md)

---

## Document Version

Based on **Zoom Video SDK for Windows v2.x**

---

**Happy coding!**

Remember: The [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) is your key to unlocking the entire SDK. Read it first!

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
