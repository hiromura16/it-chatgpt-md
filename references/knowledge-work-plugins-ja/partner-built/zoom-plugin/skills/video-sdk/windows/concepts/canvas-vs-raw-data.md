# キャンバス API と未加工データパイプ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/windows/concepts/canvas-vs-raw-data.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/windows/concepts/canvas-vs-raw-data.md`

# キャンバス API と未加工データパイプ

## 二つのレンダリングパス

Zoom Video SDK は、ビデオをレンダリングするために **2つの異なる方法** を提供します。 選択は品質、性能、および機能に影響を与えます。

``````text
┌─────────────────────────────────────────────────────────────────┐
│ レンダリング・ディシジョン │
├─────────────────────────────────────────────────────────────────┤
│ キャンバス API(SDK-レンダリング) │ 生データパイプ(自動レンダリング) │
│  ─────────────────────────────│──────────────────────────────── │
│ SDK は HWND にレンダリングします │ YUV420 フレーム │
│ 最高品質のゼロ努力 │ 完全制御、より多くの作業 │
│ スタンダードビデオアプリ │ AI、エフェクト、録画 │
└─────────────────────────────────────────────────────────────────┘
``````

---

## クイック意思決定ガイド

| ユースケース | 推奨する方法 |
|----------|---------------------|
| UIを囲む標準的なビデオ | **キャンバス API** |
| ビデオグリッド/ギャラリーレイアウト | **キャンバス API** |
| シンプルなビデオディスプレイ | **キャンバス API** |
| カスタムビデオエフェクト/フィルタ | 未加工データ管 |
| AI/ML映像処理 | 未加工データ管 |
| カスタム録画形式 | 未加工データ管 |
| ビデオコンポジション | 未加工データ管 |

**デフォルト推奨:キャンバスAPI** フレームレベルのアクセスを必要としないと

---

## キャンバス API (SDK-レンダリング)

### 仕組み

``````text
IZoomVideoSDKUser
    └── GetVideoCanvas() の動画を撮る
        └──IZoomVideoSDKCanvas(イZoomビデオSDKCanvas)
            └──購読WithView(HWND、アスペクト、解像度)
                └──SDKは、直接ウィンドウにレンダリングします。
                    └──ハードウェアアクセラレーテッド、最適化
``````

### コード例

``````text
// ユーザーのキャンバスをゲット
IZoomVideoSDKCanvas* canvas = user->GetVideoCanvas();

// 購読 - SDK がウィンドウにレンダリングされます
ZoomVideoSDKErrors err = canvas->subscribeWithView(
    hwnd,                                    // ウィンドウハンドル
    ZoomVideoSDKVideoAspect_PanAndScan,     // 側面の比率の処理
    ZoomVideoSDKResolution_Auto              // SDK の選定
);

if (err == ZoomVideoSDKErrors_Success) {
    // 完了! SDK はウィンドウにレンダリングされます
}

// 停止する
canvas->unSubscribeWithView(hwnd);
``````

### アスペクト比オプション

| 選択オプション | ビーキャビター |
|--------|----------|
| `ZoomVideoSDKVideoAspect_Original` | 手紙箱/ピラーボックス、作らない |
| `ZoomVideoSDKVideoAspect_FullFilled` | ウィンドウを埋める、縁を作ることができます |
| `ZoomVideoSDKVideoAspect_PanAndScan` | ウィンドウを埋めるためにスマートな作物 |
| `ZoomVideoSDKVideoAspect_LetterBox` | 黒いバーとフルビデオを表示する |

### 解像度オプション

| 選択オプション | ソリューション |
|--------|------------|
| `ZoomVideoSDKResolution_90P` | 160x90 |
| `ZoomVideoSDKResolution_180P` | 320x180 |
| `ZoomVideoSDKResolution_360P` | 640x360 |
| `ZoomVideoSDKResolution_720P` | 1280x720 |
| `ZoomVideoSDKResolution_1080P` | 1920x1080 |
| `ZoomVideoSDKResolution_Auto` | SDK は(推奨) |

### 利点

- **最高品質の品質** - ハードウェアアクセラレーテッドレンダリング
- **工芸品なし** - プロフェッショナルなビデオ品質
- **シンプルなコード** - 3 行を購読する
- **パフォーマンスの向上** - CPU 集中 YUV 変換なし
- **自動スケーリング** - SDK はウィンドウのリサイズを処理します
- **アスペクト比** - 組み込みの処理

### 欠点

- 生フレームへのアクセスは不要
- カスタム効果を適用できません
- AI/ML の動画処理はできない

---

## 未加工データ管(自己レンダリングされる)

### 仕組み

``````text
IZoomVideoSDKUser
    └── GetVideoPipe()
        └──IZoomVideoSDKRAwDataPipe(イZoom)
            └──購読(解散・解散)
                └──IZoomVideoSDKRAwDataPipeDelegateの使い方
                    └── onRawDataFrameReceived(YUVRawDataI420*)
                        └── YUV→RGBとレンダリングを変換
``````

### コード例

``````text
// フレームを受け取るために委任を遂行して下さい
class VideoRenderer : public IZoomVideoSDKRawDataPipeDelegate {
public:
    void onRawDataFrameReceived(YUVRawDataI420* data) override {
        if (!data) return;
        
        int width = data->GetStreamWidth();
        int height = data->GetStreamHeight();
        
        char* yBuffer = data->GetYBuffer();
        char* uBuffer = data->GetUBuffer();
        char* vBuffer = data->GetVBuffer();
        
        // YUV420をRGBに変換する
        ConvertYUVToRGB(yBuffer, uBuffer, vBuffer, width, height);
        
        // レンダリングをウィンドウへ(GDI、DirectX、OpenGLなど)
        RenderToWindow(rgbBuffer, width, height);
    }
    
    void onRawDataStatusChanged(RawDataStatus status) override {
        if (status == RawData_On) {
            std::cout << "Video started" << std::endl;
        } else {
            std::cout << "Video stopped" << std::endl;
        }
    }
};

// 生フレームを購読
IZoomVideoSDKRawDataPipe* pipe = user->GetVideoPipe();
VideoRenderer* renderer = new VideoRenderer();
pipe->subscribe(ZoomVideoSDKResolution_720P, renderer);

// 停止する
pipe->unSubscribe(renderer);
``````

### YUV420 から RGB への変換

``````text
void ConvertYUV420ToRGB(char* yBuffer, char* uBuffer, char* vBuffer, 
                        int width, int height, unsigned char* rgbBuffer) {
    for (int y = 0; y < height; y++) {
        for (int x = 0; x < width; x++) {
            int yIndex = y * width + x;
            int uvIndex = (y / 2) * (width / 2) + (x / 2);
            
            int Y = (unsigned char)yBuffer[yIndex];
            int U = (unsigned char)uBuffer[uvIndex];
            int V = (unsigned char)vBuffer[uvIndex];
            
            // ITU-R BT.601変換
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
            
            // BGR(Windows形式)として保存
            rgbBuffer[yIndex * 3 + 0] = (unsigned char)B;
            rgbBuffer[yIndex * 3 + 1] = (unsigned char)G;
            rgbBuffer[yIndex * 3 + 2] = (unsigned char)R;
        }
    }
}
``````

### GDIレンダリング

``````text
void RenderToWindow(unsigned char* rgbBuffer, int width, int height, HWND hwnd) {
    HDC hdc = GetDC(hwnd);
    
    BITMAPINFO bmi = {};
    bmi.bmiHeader.biSize = sizeof(BITMAPINFOHEADER);
    bmi.bmiHeader.biWidth = width;
    bmi.bmiHeader.biHeight = -height;  // 上下のネガティブ
    bmi.bmiHeader.biPlanes = 1;
    bmi.bmiHeader.biBitCount = 24;
    bmi.bmiHeader.biCompression = BI_RGB;
    
    RECT rect;
    GetClientRect(hwnd, &rect);
    
    StretchDIBits(hdc,
        0, 0, rect.right, rect.bottom,  // デリバリー
        0, 0, width, height,             // 出典
        rgbBuffer, &bmi,
        DIB_RGB_COLORS, SRCCOPY);
    
    ReleaseDC(hwnd, hdc);
}
``````

### 利点

- 生YUVフレームへのフルアクセス
- カスタムビデオエフェクトを適用できます
- AI/ML の処理が可能
- カスタムフォーマットに記録できます
- 複数のストリームを合成することができます。

### 欠点

- **CPU の集中力** - YUV変換はフレームドロップを引き起こす可能性があります
- **アーティファクト** - 手動レンダリングは涙を示すかもしれません
- **複合施設** - 維持するためのより多くのコード
- **パフォーマンス** - キャンバスAPIよりも遅い

---

## 比較表

| ビジョン | キャンバス API | 未加工データ管 |
|--------|------------|---------------|
| **複雑さ** | 3 行のコード | コードの 50 行 + 行 |
| **パフォーマンス** | ハードウェアアクセラレーテッド | CPU-boundの |
| **品質保証** | プロフェッショナル | 導入状況に応じて |
| **フレームアクセス** | いいえ | はい(YUV420) |
| **カスタム効果** | いいえ | はい |
| **AI処理** | いいえ | はい |
| **録画** | いいえ | はい |
| **推薦されたのための** | 標準的なアプリ | 高度な処理 |

---

## ハイブリッドアプローチ

同時に**両方とも**を使うことができます:

``````text
// ディスプレイ用キャンバスを使用する
user->GetVideoCanvas()->subscribeWithView(displayHwnd, aspect, resolution);

// 処理のための未加工データを使用して下さい(別のdelegate)
user->GetVideoPipe()->subscribe(ZoomVideoSDKResolution_360P, processingDelegate);
``````

**ヒント** :CPU負荷を削減するために処理の低解像度を使用します。

---

## パフォーマンスの考慮事項

### キャンバス API
- レンダリングのためのゼロCPUの頭上
- SDK は、すべての最適化を処理します。
- ウィンドウのサイズ変更で自動的にスケール

### 未加工データ管
- YUV変換:720pでフレームあたり5〜10ms
- メモリ割り当て: 事前配置されたバッファを検討する
- スレッド:UIスレッドから変換を移動
- フレームの低下:高リゾリューションでいくつかを期待して下さい

### 生データ最適化のヒント

``````text
// 事前割り当てバッファ
class OptimizedRenderer : public IZoomVideoSDKRawDataPipeDelegate {
    unsigned char* rgbBuffer = nullptr;
    int bufferWidth = 0;
    int bufferHeight = 0;
    
    void onRawDataFrameReceived(YUVRawDataI420* data) override {
        int w = data->GetStreamWidth();
        int h = data->GetStreamHeight();
        
        // 解像度が変更された場合のみ、
        if (w != bufferWidth || h != bufferHeight) {
            delete[] rgbBuffer;
            rgbBuffer = new unsigned char[w * h * 3];
            bufferWidth = w;
            bufferHeight = h;
        }
        
        // 変換とレンダリング
        ConvertYUV420ToRGB(..., rgbBuffer);
        RenderToWindow(rgbBuffer, w, h);
    }
};
``````

---

## 関連文書

- [ビデオレンダリング例](../examples/video-rendering.md) - キャンバス API コード
- [未加工ビデオ キャプチャの例](../examples/raw-video-capture.md) - 生データコード
- [シングルトン・ヒエルアーキシー](singleton-hierarchy.md) - キャンバス/パイプナビゲーション
- [API リファレンス](../references/windows-reference.md) - 方法詳細

---

**TL;DR** : 標準のビデオディスプレイ用のキャンバスAPIを使用します。 AI、エフェクト、カスタム録画のフレームレベルのアクセスが必要な場合のみ、未加工データパイプを使用してください。

---

<details>
<summary>原文を開く</summary>

````text
# Canvas API vs Raw Data Pipe

## The Two Rendering Paths

The Zoom Video SDK provides **two distinct ways** to render video. Your choice affects quality, performance, and capabilities.

```
┌─────────────────────────────────────────────────────────────────┐
│                     RENDERING DECISION                          │
├─────────────────────────────────────────────────────────────────┤
│  Canvas API (SDK-Rendered)     │  Raw Data Pipe (Self-Rendered) │
│  ─────────────────────────────│──────────────────────────────── │
│  SDK renders to your HWND      │  You receive YUV420 frames     │
│  Best quality, zero effort     │  Full control, more work       │
│  Standard video apps           │  AI, effects, recording        │
└─────────────────────────────────────────────────────────────────┘
```

---

## Quick Decision Guide

| Use Case | Recommended Approach |
|----------|---------------------|
| Standard video conferencing UI | **Canvas API** |
| Video grid/gallery layout | **Canvas API** |
| Simple video display | **Canvas API** |
| Custom video effects/filters | Raw Data Pipe |
| AI/ML video processing | Raw Data Pipe |
| Custom recording format | Raw Data Pipe |
| Video compositing | Raw Data Pipe |

**Default recommendation: Canvas API** unless you need frame-level access.

---

## Canvas API (SDK-Rendered)

### How It Works

```
IZoomVideoSDKUser
    └── GetVideoCanvas()
        └── IZoomVideoSDKCanvas
            └── subscribeWithView(HWND, aspect, resolution)
                └── SDK renders directly to your window
                    └── Hardware-accelerated, optimized
```

### Code Example

```cpp
// Get user's canvas
IZoomVideoSDKCanvas* canvas = user->GetVideoCanvas();

// Subscribe - SDK renders to your window
ZoomVideoSDKErrors err = canvas->subscribeWithView(
    hwnd,                                    // Your window handle
    ZoomVideoSDKVideoAspect_PanAndScan,     // Aspect ratio handling
    ZoomVideoSDKResolution_Auto              // Let SDK choose
);

if (err == ZoomVideoSDKErrors_Success) {
    // Done! SDK is now rendering to your window
}

// To stop
canvas->unSubscribeWithView(hwnd);
```

### Aspect Ratio Options

| Option | Behavior |
|--------|----------|
| `ZoomVideoSDKVideoAspect_Original` | Letterbox/pillarbox, no cropping |
| `ZoomVideoSDKVideoAspect_FullFilled` | Fill window, may crop edges |
| `ZoomVideoSDKVideoAspect_PanAndScan` | Smart crop to fill window |
| `ZoomVideoSDKVideoAspect_LetterBox` | Show full video with black bars |

### Resolution Options

| Option | Resolution |
|--------|------------|
| `ZoomVideoSDKResolution_90P` | 160x90 |
| `ZoomVideoSDKResolution_180P` | 320x180 |
| `ZoomVideoSDKResolution_360P` | 640x360 |
| `ZoomVideoSDKResolution_720P` | 1280x720 |
| `ZoomVideoSDKResolution_1080P` | 1920x1080 |
| `ZoomVideoSDKResolution_Auto` | SDK chooses (recommended) |

### Advantages

- **Best quality** - Hardware-accelerated rendering
- **No artifacts** - Professional video quality
- **Simple code** - 3 lines to subscribe
- **Better performance** - No CPU-intensive YUV conversion
- **Automatic scaling** - SDK handles window resizing
- **Aspect ratio** - Built-in handling

### Disadvantages

- No access to raw frames
- Can't apply custom effects
- Can't process video for AI/ML

---

## Raw Data Pipe (Self-Rendered)

### How It Works

```
IZoomVideoSDKUser
    └── GetVideoPipe()
        └── IZoomVideoSDKRawDataPipe
            └── subscribe(resolution, delegate)
                └── Your IZoomVideoSDKRawDataPipeDelegate
                    └── onRawDataFrameReceived(YUVRawDataI420*)
                        └── You convert YUV→RGB and render
```

### Code Example

```cpp
// Implement delegate to receive frames
class VideoRenderer : public IZoomVideoSDKRawDataPipeDelegate {
public:
    void onRawDataFrameReceived(YUVRawDataI420* data) override {
        if (!data) return;
        
        int width = data->GetStreamWidth();
        int height = data->GetStreamHeight();
        
        char* yBuffer = data->GetYBuffer();
        char* uBuffer = data->GetUBuffer();
        char* vBuffer = data->GetVBuffer();
        
        // Convert YUV420 to RGB
        ConvertYUVToRGB(yBuffer, uBuffer, vBuffer, width, height);
        
        // Render to window (GDI, DirectX, OpenGL, etc.)
        RenderToWindow(rgbBuffer, width, height);
    }
    
    void onRawDataStatusChanged(RawDataStatus status) override {
        if (status == RawData_On) {
            std::cout << "Video started" << std::endl;
        } else {
            std::cout << "Video stopped" << std::endl;
        }
    }
};

// Subscribe to raw frames
IZoomVideoSDKRawDataPipe* pipe = user->GetVideoPipe();
VideoRenderer* renderer = new VideoRenderer();
pipe->subscribe(ZoomVideoSDKResolution_720P, renderer);

// To stop
pipe->unSubscribe(renderer);
```

### YUV420 to RGB Conversion

```cpp
void ConvertYUV420ToRGB(char* yBuffer, char* uBuffer, char* vBuffer, 
                        int width, int height, unsigned char* rgbBuffer) {
    for (int y = 0; y < height; y++) {
        for (int x = 0; x < width; x++) {
            int yIndex = y * width + x;
            int uvIndex = (y / 2) * (width / 2) + (x / 2);
            
            int Y = (unsigned char)yBuffer[yIndex];
            int U = (unsigned char)uBuffer[uvIndex];
            int V = (unsigned char)vBuffer[uvIndex];
            
            // ITU-R BT.601 conversion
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
            
            // Store as BGR (Windows format)
            rgbBuffer[yIndex * 3 + 0] = (unsigned char)B;
            rgbBuffer[yIndex * 3 + 1] = (unsigned char)G;
            rgbBuffer[yIndex * 3 + 2] = (unsigned char)R;
        }
    }
}
```

### GDI Rendering

```cpp
void RenderToWindow(unsigned char* rgbBuffer, int width, int height, HWND hwnd) {
    HDC hdc = GetDC(hwnd);
    
    BITMAPINFO bmi = {};
    bmi.bmiHeader.biSize = sizeof(BITMAPINFOHEADER);
    bmi.bmiHeader.biWidth = width;
    bmi.bmiHeader.biHeight = -height;  // Negative for top-down
    bmi.bmiHeader.biPlanes = 1;
    bmi.bmiHeader.biBitCount = 24;
    bmi.bmiHeader.biCompression = BI_RGB;
    
    RECT rect;
    GetClientRect(hwnd, &rect);
    
    StretchDIBits(hdc,
        0, 0, rect.right, rect.bottom,  // Destination
        0, 0, width, height,             // Source
        rgbBuffer, &bmi,
        DIB_RGB_COLORS, SRCCOPY);
    
    ReleaseDC(hwnd, hdc);
}
```

### Advantages

- Full access to raw YUV frames
- Can apply custom video effects
- Can process for AI/ML
- Can record to custom formats
- Can composite multiple streams

### Disadvantages

- **CPU intensive** - YUV conversion can cause frame drops
- **Artifacts** - Manual rendering may show tearing
- **Complex** - More code to maintain
- **Performance** - Slower than Canvas API

---

## Comparison Table

| Aspect | Canvas API | Raw Data Pipe |
|--------|------------|---------------|
| **Complexity** | 3 lines of code | 50+ lines of code |
| **Performance** | Hardware-accelerated | CPU-bound |
| **Quality** | Professional | Depends on implementation |
| **Frame Access** | No | Yes (YUV420) |
| **Custom Effects** | No | Yes |
| **AI Processing** | No | Yes |
| **Recording** | No | Yes |
| **Recommended For** | Standard apps | Advanced processing |

---

## Hybrid Approach

You can use **both** simultaneously:

```cpp
// Use Canvas for display
user->GetVideoCanvas()->subscribeWithView(displayHwnd, aspect, resolution);

// Use Raw Data for processing (different delegate)
user->GetVideoPipe()->subscribe(ZoomVideoSDKResolution_360P, processingDelegate);
```

**Tip**: Use lower resolution for processing to reduce CPU load.

---

## Performance Considerations

### Canvas API
- Zero CPU overhead for rendering
- SDK handles all optimization
- Scales automatically with window resize

### Raw Data Pipe
- YUV conversion: ~5-10ms per frame at 720p
- Memory allocation: Consider pre-allocated buffers
- Threading: Move conversion off UI thread
- Frame drops: Expect some at high resolutions

### Optimization Tips for Raw Data

```cpp
// Pre-allocate buffers
class OptimizedRenderer : public IZoomVideoSDKRawDataPipeDelegate {
    unsigned char* rgbBuffer = nullptr;
    int bufferWidth = 0;
    int bufferHeight = 0;
    
    void onRawDataFrameReceived(YUVRawDataI420* data) override {
        int w = data->GetStreamWidth();
        int h = data->GetStreamHeight();
        
        // Reallocate only if resolution changed
        if (w != bufferWidth || h != bufferHeight) {
            delete[] rgbBuffer;
            rgbBuffer = new unsigned char[w * h * 3];
            bufferWidth = w;
            bufferHeight = h;
        }
        
        // Convert and render
        ConvertYUV420ToRGB(..., rgbBuffer);
        RenderToWindow(rgbBuffer, w, h);
    }
};
```

---

## Related Documentation

- [Video Rendering Example](../examples/video-rendering.md) - Canvas API code
- [Raw Video Capture Example](../examples/raw-video-capture.md) - Raw Data code
- [Singleton Hierarchy](singleton-hierarchy.md) - Canvas/Pipe navigation
- [API Reference](../references/windows-reference.md) - Method details

---

**TL;DR**: Use Canvas API for standard video display. Use Raw Data Pipe only when you need frame-level access for AI, effects, or custom recording.
````

</details>
