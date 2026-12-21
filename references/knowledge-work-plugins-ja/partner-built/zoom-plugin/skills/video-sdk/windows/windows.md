# ZoomビデオSDK(Windows)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/windows/windows.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/windows/windows.md`

## 定義情報

- 登録名　`video-sdk/windows`
- 用途　「Windows用ZoomビデオSDK - ビデオセッション、生のオーディオ/ビデオキャプチャ、画面共有、録画、リアルタイム通信のためのC++統合」


# ZoomビデオSDK(Windows)

Windowsプラットフォームは、Zoom Video SDK のサポートを提供します。C++ または C#/.NET の統合でカスタムビデオアプリケーションを構築します。

完全なドキュメントについては、 [SKILL.md](SKILL.ja.md)を参照してください。

## クイックリンク

- [Windows SDK ガイド](SKILL.ja.md) - 完全なWindows開発ガイド
- [API リファレンス](references/windows-reference.md) - API のドキュメントを完成
- **公式ドキュメント**: https://developers.zoom.us/docs/video-sdk/windows/

## 仕様

- フルビデオセッション制御
- 生のオーディオ/ビデオキャプチャ(PCM、YUV I420)
- 未加工媒体の注入(バーチャル オーディオ/ビデオ)
- クラウド録画とライブストリーミング
- マルチプラットフォーム対応(x64、x86、ARM64)

## UIフレームワークの統合

| フレームワーク | アプローチ | ガイド |
|-----------|----------|-------|
| **ウィン32** | 直接SDK +キャンバスAPI | [Win32ガイド](examples/dotnet-winforms/README.ja.md) |
| **WinForms** | C++/CLI のラッパー + 未加工データ | [WinFormsガイド](examples/dotnet-winforms/README.ja.md) |
| **WPF** | C++/CLI のラッパー + BitmapSource | [WPFガイド](examples/dotnet-winforms/README.ja.md) |

## C++/CLI Wrapper パターン (ネイティブライブラリ → .NET)

ネイティブC++ライブラリをラップするための8パターンガイドを完了します。
- [ガイド](examples/dotnet-winforms/README.ja.md)
- パターン: void*、gcroot `&lt;T^>`、Finalizer、ひも、配列、通る、LockBits

## サンプルリポジトリ

- **GitHub**: https://github.com/zoom/videosdk-windows-rawdata-sample
- **ローカルサンプル**: 
  - `C:\tempsdk\Zoom_VideoSDK_Windows_RawDataDemos\` - C++ デモ
  - `C:\tempsdk\videosdk-windows-dotnet-desktop-framework-quickstart\` - C# デモ
  - `C:\tempsdk\sdksamples\zoom-video-sdk-windows-2.4.12\` - 公式SDKサンプル

---

<details>
<summary>原文を開く</summary>

````text
---
name: video-sdk/windows
description: "Zoom Video SDK for Windows - C++ integration for video sessions, raw audio/video capture, screen sharing, recording, and real-time communication"
---

# Zoom Video SDK (Windows)

Windows platform support for Zoom Video SDK. Build custom video applications with C++ or C#/.NET integration.

For complete documentation, see **[SKILL.md](SKILL.md)**

## Quick Links

- **[Windows SDK Guide](SKILL.md)** - Complete Windows development guide
- **[API Reference](references/windows-reference.md)** - Complete API documentation
- **Official Docs**: https://developers.zoom.us/docs/video-sdk/windows/

## Features

- Full video session control
- Raw audio/video capture (PCM, YUV I420)
- Raw media injection (virtual audio/video)
- Cloud recording & live streaming
- Multi-platform support (x64, x86, ARM64)

## UI Framework Integration

| Framework | Approach | Guide |
|-----------|----------|-------|
| **Win32** | Direct SDK + Canvas API | [Win32 Guide](examples/dotnet-winforms/README.md#option-1-win32-native-c---direct-sdk) |
| **WinForms** | C++/CLI wrapper + Raw Data | [WinForms Guide](examples/dotnet-winforms/README.md#option-2-winforms-c--ccli-wrapper) |
| **WPF** | C++/CLI wrapper + BitmapSource | [WPF Guide](examples/dotnet-winforms/README.md#option-3-wpf-c--ccli-wrapper) |

## C++/CLI Wrapper Patterns (Any Native Library → .NET)

Complete 8-pattern guide for wrapping native C++ libraries:
- [Full Guide](examples/dotnet-winforms/README.md#ccli-wrapper-patterns-for-net-integration)
- Patterns: void*, gcroot<T^>, Finalizer, Strings, Arrays, Threading, LockBits

## Sample Repositories

- **GitHub**: https://github.com/zoom/videosdk-windows-rawdata-sample
- **Local Samples**: 
  - `C:\tempsdk\Zoom_VideoSDK_Windows_RawDataDemos\` - C++ demos
  - `C:\tempsdk\videosdk-windows-dotnet-desktop-framework-quickstart\` - C# demos
  - `C:\tempsdk\sdksamples\zoom-video-sdk-windows-2.4.12\` - Official SDK samples
````

</details>
