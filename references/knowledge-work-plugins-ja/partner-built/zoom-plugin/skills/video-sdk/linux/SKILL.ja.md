# 映像SDK（Linux）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/linux/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/linux/SKILL.md`

## 定義情報

- 登録名　`video-sdk/linux`
- 用途　「Zoom Video SDK for Linux - C++ ヘッドレスボット、生のオーディオ/ビデオキャプチャ/インジェクション、Qt/GTK統合、Docker サポート」
- 利用者による呼び出し　`false`
呼び出しの例
- linux ビデオ sdk
- Zoomレンズのlinux
- 生データ linux
- qtZoom
- ガットクZoom
- バーチャルオーディオLinux


# ZoomビデオSDK - Linux開発

Linux 上でZoomビデオ SDK の開発に関するエキスパートガイド。ヘッドレスボット、生メディアキャプチャ/インジェクションアプリケーション、Qt/GTK とのカスタム UI 統合の構築

**公式ドキュメント**: https://developers.zoom.us/docs/video-sdk/linux/
**API リファレンス**: https://marketplacefront.zoom.us/sdk/custom/linux/
**サンプルリポジトリ**: https://github.com/zoom/videosdk-linux-raw-recording-sample

## クイックリンク

**Video SDK に新しいものがありますか?このパスに従ってください。**

1. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - ユニバーサル3段パターン(ANY機能用)
2. [セッション参加パターン](examples/session-join-pattern.md) - セッションに参加するための作業コードを完成
3. [未加工データ対キャンバス](concepts/raw-data-vs-canvas.md) - **CRITICAL** : Linux はキャンバス API を含まない - 生データのみ
4. [未加工ビデオ捕獲](examples/raw-video-capture.md) - YUV420フレームのキャプチャと処理

**参照:**
- [シングルトン・ヒエルアーキシー](concepts/singleton-hierarchy.md) - 5レベルのSDKナビゲーションマップ
- [API リファレンス](references/linux-reference.md) - API のドキュメントを完成
- [Qt/GTK の統合](examples/qt-gtk-integration.md) - UIフレームワークのパターン
- [問題への対処](troubleshooting/common-issues.md) - クイック診断
- [SKILL.md](SKILL.ja.md) - 完全な文書のナビゲーション

**問題がありますか?**
- パルスアウディオ設定 → [パルスアウディガイド](troubleshooting/pulseaudio-setup.md)
- Qtの依存関係 → [Qt の依存関係](troubleshooting/qt-dependencies.md)
- エラーをビルドする → [エラーガイドを作成する](troubleshooting/build-errors.md)

## Windows/macOS のキーの違い

| 機能 | リリース | Windows/Mac |
|---------|-------|-------------|
| **キャンバス API** | 〇 不可 | ✅ あり |
| **未加工データ管** | ✅ **オプションのみ** | ✅ あり |
| **UIの統合** | Qt, GTK, SDL2, OpenGL | Win32/WinForms/WPF , ココア |
| **ヘッドレスサポート** | ✅ 優れ(ドッカー) | 限定商品 |
| **オーディオ** | 必要なPulseAudio | ネイティブ |
| **仮想デバイス** | ✅ ヘッドレスで必須 | 任意 |

## SDK の概要

Linux 用のZoomビデオ SDK は、C++ ライブラリとして最適化されています。
- **ヘッドレスボット** : Docker/WSL サポート、表示不要
- **生データアクセス** : YUV420 映像、PCM 音声のキャプチャ
- **未加工データ注入** : 仮想カメラ/マイク(カスタムメディア用)
- **スクリーン共有** : 共有データをキャプチャまたは注入する
- **クラウド録画** : Zoomクラウドへの記録セッション
- **ライブストリーミング** : RTMPエンドポイントへのストリーム
- **ライブトランスクリプション** : リアルタイムの音声をテキストに
- **Qt/GTK の統合** : 完全なUIフレームワークのサポート

## 前提条件

### システム要件

- **OS** : Ubuntu 20.04+, Debian 11+, または互換性のある
- **建築設計** : x64(推奨), ARM64
- **コンプライアンス** : GCC 9+, クラン 10+
- **CMake** : 3.14 以降
- **Qt5の特長** :SDKとバンドル(システムQt5)はインストールできません。

### 依存関係

``````text
sudo apt update
sudo apt install -y build-essential gcc cmake libglib2.0-dev liblzma-dev \
    libxcb-image0 libxcb-keysyms1 libxcb-xfixes0 libxcb-xkb1 libxcb-shape0 \
    libxcb-shm0 libxcb-randr0 libxcb-xtest0 libgbm1 libxtst6 libgl1 libnss3 \
    libasound2 libpulse0

# ヘッドレスLinux用
sudo apt install -y pulseaudio

# パルスアウディオ構成(音声用CRITICAL)
mkdir -p ~/.config
echo "[General]" > ~/.config/zoomus.conf
echo "system.audio.type=default" >> ~/.config/zoomus.conf

# ログディレクトリ
mkdir -p ~/.zoom/logs
``````

## 最初の手順

``````text
#include "zoom_video_sdk_api.h"
#include "zoom_video_sdk_interface.h"
#include "zoom_video_sdk_delegate_interface.h"

USING_ZOOM_VIDEO_SDK_NAMESPACE

// 1. SDKの作成
IZoomVideoSDK* sdk = CreateZoomVideoSDKObj();

// 2. 初期化
ZoomVideoSDKInitParams init_params;
init_params.domain = "https://zoom.us";
init_params.enableLog = true;
init_params.logFilePrefix = "bot";
init_params.videoRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.shareRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.audioRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;

sdk->initialize(init_params);

// 3. デリゲートを追加
sdk->addListener(myDelegate);

// 4. セッションに参加する
ZoomVideoSDKSessionContext ctx;
ctx.sessionName = "my-session";
ctx.userName = "Linux Bot";
ctx.token = "jwt-token";
ctx.audioOption.connect = true;
ctx.audioOption.mute = false;
ctx.videoOption.localVideoOn = false;

// ヘッドレス用:バーチャルオーディオスピーカー
ctx.virtualAudioSpeaker = new VirtualSpeaker();

IZoomVideoSDKSession* session = sdk->joinSession(ctx);
``````

完全なコードについては、 [セッション参加パターン](examples/session-join-pattern.md) を参照してください。

## 主な機能

| 機能 | Linuxサポート | ガイド |
|---------|---------------|-------|
| **セッション管理** | ✅ 完全 | [セッション参加](examples/session-join-pattern.md) |
| **生のビデオ(YUV420)** | ✅ レンダリングオプションのみ | [未加工ビデオ](examples/raw-video-capture.md) |
| **生の可聴周波(PCM)** | ✅ 完全 | [未加工可聴周波](examples/raw-audio-capture.md) |
| **バーチャルカメラ/マイク** | ✅ 完全 | [仮想デバイス](examples/virtual-audio-video.md) |
| **クラウド録画** | ✅ 完全 | [録画](examples/cloud-recording.md) |
| **ライブストリーミング** | ✅ 完全 | [ライブストリーム](examples/live-streaming.md) |
| **ライブトランスクリプション** | ✅ 完全 | [トランスクリプション](examples/transcription.md) |
| **コマンド・チャネル** | ✅ 完全 | [コマンド](examples/command-channel.md) |
| **チャット** | ✅ 完全 | [チャット](examples/chat.md) |
| **Qtの統合** | ✅ おすすめ | [Qt/GTK](examples/qt-gtk-integration.md) |
| **GTKインテグレーション** | ✅ 対応 | [Qt/GTK](examples/qt-gtk-integration.md) |
| **Docker/Headless** | ✅ 優れ | [仮想デバイス](examples/virtual-audio-video.md) |

## 重要なゴッチャ

### ⚠️ CRITICAL #1: Linux のキャンバス API なし

**問題** : Linux SDK は Windows/Mac のような Canvas API を持たない。

**解決方法** : 生データパイプを使用し、レンダリングを実装する必要がございます。

参照: [未加工データ対キャンバス](concepts/raw-data-vs-canvas.md)

### ⚠️ CRITICAL #2: オーディオに必要なPulseAudio

**問題** :SDKは、生の音声機能にPulseAudioを要求します。

**解決方法**:
``````text
sudo apt install -y pulseaudio
mkdir -p ~/.config
echo "[General]" > ~/.config/zoomus.conf
echo "system.audio.type=default" >> ~/.config/zoomus.conf
``````

参照: [パルスアウディオセットアップ](troubleshooting/pulseaudio-setup.md)

### ⚠️ CRITICAL #3: Qt5 依存関係

**問題** : SDK は Qt5 ライブラリ (bundled, NOT システム Qt5) が必要です。

**解決方法**:
``````text
# SDKパッケージからコピー
cp -r samples/qt_libs/Qt/lib/* lib/zoom_video_sdk/

# シンリンクを作成する
cd lib/zoom_video_sdk
for lib in libQt5*.so.5; do ln -sf $lib ${lib%.5}; done
``````

参照: [Qt の依存関係](troubleshooting/qt-dependencies.md)

### ⚠️ CRITICAL #4:ヒープメモリモード

常に生データにヒープモードを使用する:

``````text
init_params.videoRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.shareRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.audioRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
``````

### ⚠️ CRITICAL #5: ヘッドレスのバーチャルオーディオ

**問題** : ドッカー/ヘッドレス環境は、オーディオ機器がなくても使えます。

**解決方法** : 仮想音声スピーカーとマイクを使用する。

``````text
session_context.virtualAudioSpeaker = new VirtualSpeaker();
session_context.virtualAudioMic = new VirtualMic();
``````

参照: [バーチャルオーディオ/ビデオ](examples/virtual-audio-video.md)

## サンプルリポジトリ

### 公式サンプル

| リポジトリ | 説明 |
|-----------|-------------|
| [raw-recording-sample](https://github.com/zoom/videosdk-linux-raw-recording-sample) | 生のオーディオ/ビデオキャプチャ |
| [qt-quickstart](https://github.com/tanchunsiong/videosdk-linux-qt-quickstart) | Qt6 UI の統合 |
| [gtk-quickstart](https://github.com/tanchunsiong/videosdk-linux-gtk-quickstart) | GTK3 UI の統合 |

### サンプルアーキテクチャ

``````text
ヘッドレスボット(ドッカー):
┌──────────────────────────────────┐
│ バーチャルオーディオスピーカー/マイク │
├──────────────────────────────────┤
│ 生データ処理 │
│ - YUV420 → ファイル/ストリーム 


## から合併 video-sdk/linux/SKILL.md

# ZoomビデオSDK Linux - 完全なドキュメントインデックス

## クイックスタートパス

**SDK に新しい場合は、次の手順に従ってください。**

1. **建築パターンを読む** → [concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md)
   - ユニバーサル式:シングルトン → デリゲート → サブスクリプション
   - これを理解したら、どんな機能も実装できます。

2. **Linux の特定事項を把握** → [concepts/raw-data-vs-canvas.md](concepts/raw-data-vs-canvas.md)
   - **CRITICAL** : Linux は、キャンバス API が存在しない - 生データのみ

3. **セッションの実装** → [examples/session-join-pattern.md](examples/session-join-pattern.md)
   - 完全な作業 JWT + セッションの参加コード

4. **セットアップ環境** → [troubleshooting/pulseaudio-setup.md](troubleshooting/pulseaudio-setup.md)
   - パルスアウディオ構成(音声の入力必須)
   - [troubleshooting/qt-dependencies.md](troubleshooting/qt-dependencies.md)
   - Qt5ライブラリのセットアップ(SDKで公開)

5. **機能の実装** → 下記の例から選ぶ

---

## ドキュメント構造

``````
video-sdk/linux/
├──SKILL.md # 主力の概要
├──SKILL.md # このファイル - ナビゲーションガイド
├── linux.md # プラットフォームの概要
│
├──コンセプト/ # 建築のコアパターン
│ ├── sdk-architecture-pattern.md # ANY 機能のユニバーサル式
│ ├── シングルトン・ヒアーキシー.md #5レベルのナビゲーションガイド
│ └── 生データvs-canvas.md # Linux 特異: 生データのみ
│
├──例/ # 完全な作業コード
│ ├──セッション・ジョイント・パターン・md # JWT auth + session 参加
│ └── コマンドチャンネル.md # スレッドでコマンド・チャネル
│
├──トラブルシューティング/ #問題解決ガイド
│ ├── パルスオーディオ設定.md # 音声設定
│ ├── qt-dependencies.md # Qt5 ライブラリのセットアップ
│ ├── ビルド・エラーズ・md # 共通ビルドの問題
│ └── 共通点.md # クイック診断ワークフロー
│
└──参考文献/ # リファレンスドキュメント
    └── linux-reference.md # API 階層, メソッド, エラーコード
``````text

---

## 使用事例

### ヘッドレスボットをビルドしたい
1. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - パターンを理解する
2. [セッション参加パターン](examples/session-join-pattern.md) - セッションに参加する
3. [パルスアウディオセットアップ](troubleshooting/pulseaudio-setup.md) - オーディオの設定
4. [未加工データ対キャンバス](concepts/raw-data-vs-canvas.md) - Linux の違いを理解する

### ビルドエラーが発生している
1. [エラーガイドを作成する](troubleshooting/build-errors.md) - SDK ビルドの問題
2. [Qt の依存関係](troubleshooting/qt-dependencies.md) - Qt5 セットアップ
3. [よくある問題](troubleshooting/common-issues.md) - クイック診断

### 実行時のエラーが発生します
1. [パルスアウディオセットアップ](troubleshooting/pulseaudio-setup.md) - 音声が機能しない
2. [Qt の依存関係](troubleshooting/qt-dependencies.md) - 図書館が見つかりません
3. [よくある問題](troubleshooting/common-issues.md) - エラーコード表

### コマンドチャンネルを使いたい
1. [コマンド・チャネル](examples/command-channel.md) - 送信/受信コマンド
2. [よくある問題](troubleshooting/common-issues.md) - ネジ込み条件

### 特定の機能を実装したい
1. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - **詳しくはこちら**
2. [シングルトン・ヒエルアーキシー](concepts/singleton-hierarchy.md) - 機能に移動
3. [API リファレンス](references/linux-reference.md) - メソッドの署名

---

## 重要な文書

### 1.SDKアーキテクチャパターン(マスタードキュメンテーション)
[concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md)

普遍的な3ステップ パターン:
1. シングルトン(SDK、ヘルパー、セッション、ユーザー)を入手
2. デリゲート(イベントコールバック)の実装
3. 購読と使用

### 2. 未加工データ対キャンバス(LINUX-SPECIFIC)
[concepts/raw-data-vs-canvas.md](concepts/raw-data-vs-canvas.md)

**CRITICAL** : Windows/Macとは異なり、Linux SDKはキャンバスAPIがありません。 生データパイプを使用する必要があります。

### 3. パルスアウディオセットアップ(MOSTコンモンISSUE)
[troubleshooting/pulseaudio-setup.md](troubleshooting/pulseaudio-setup.md)

音声は、PulseAudio の設定が必要です。

### 4. Qtの依存関係
[troubleshooting/qt-dependencies.md](troubleshooting/qt-dependencies.md)

SDK は、Qt5 ライブラリをバンドルし、システム Qt5 を実装しない必要があります。

---

## 主要学習

### 重要な発見:

1. **Linux は、キャンバス API がない**
   - Windows/Mac は SDK レンダリングされたビデオのためのキャンバス API を持っています
   - Linux は、生データパイプを使用する必要があります。
   - 参照: [未加工データ対キャンバス](concepts/raw-data-vs-canvas.md)

2. **パルスアウディオは、MANDATORYです**
   - SDK は、生の音声のパルスオーディオを要求します
   - 設定する必要 ~/.config/zoomus.conf
   - 参照: [パルスアウディオセットアップ](troubleshooting/pulseaudio-setup.md)

3. **バンドルされたQt5、システムQt5を使用しないで下さい**
   - SDKには、特定のQt5バージョンが含まれています。
   - サンプルからコピーする/ qt_libs /
   - 参照: [Qt の依存関係](troubleshooting/qt-dependencies.md)

4. **ヘルパーは、ストリームをのみ制御**
   - `videoHelper->startVideo()` カメラの起動
   - 他の人を見るには、ビデオパイプを購読します
   - 参照: [シングルトン・ヒエルアーキシー](concepts/singleton-hierarchy.md)

5. **ヘッドレス用仮想デバイス**
   - Docker/headless は仮想音声スピーカー/mic を必要とします
   - セッションに参加する前に設定する
   - 参照: [セッション参加パターン](examples/session-join-pattern.md)

6. **常にヒープメモリモードを使用する**
``````
   init_params.videoRawDataMemoryMode = ZoomビデオSDKRAwDataMemoryModeHeap;
``````text

7. **GLib の本管は要求します**
   - while/sleep ループは SDK イベントをディスパッチしません
   - 利用する g_main_loop_run ()
   - 参照: [よくある問題](troubleshooting/common-issues.md)

8. **すべてのSDKコールは、メインスレッドでなければなりません**
   - 背景スレッドSDKは、リターンエラー2を呼び出します( Internal_Error )
   - GLibのメインスレッドをスケジュールするためにg_idle_add()を使用します
   - 参照: [コマンド・チャネル](examples/command-channel.md)

9. **コマンド・チャネルはセッションスコープ**
   - 異なるセッションにスパンしません
   - 送信者と受信者は同じセッションでなければならない
   - 参照: [コマンド・チャネル](examples/command-channel.md)

---

## サンプルリポジトリ

- [raw-recording-sample](https://github.com/zoom/videosdk-linux-raw-recording-sample) - 正式な生データサンプル
- [qt-quickstart](https://github.com/tanchunsiong/videosdk-linux-qt-quickstart) - Qt6 UI の統合
- [gtk-quickstart](https://github.com/tanchunsiong/videosdk-linux-gtk-quickstart) - GTK3 UI の統合

---

## 早見表

### 「コードがコンパイルされない」
→ [エラーガイドを作成する](troubleshooting/build-errors.md)

### 「未就業」
→ [パルスアウディオセットアップ](troubleshooting/pulseaudio-setup.md)

### 「図書館が見つかりません」
→ [Qt の依存関係](troubleshooting/qt-dependencies.md)

### 「【成熟】を実装する方法」
→ [SDK 建築パターン](concepts/sdk-architecture-pattern.md)

### 「エラーコードとは何か」
→ [よくある問題](troubleshooting/common-issues.md)

---

## ドキュメントバージョン

基本情報 **ZoomビデオSDKは、Linux v2.xの**

---

**ハッピーコーディング!**

覚えておいてください: [SDK 建築パターン](concepts/sdk-architecture-pattern.md)は、SDK全体をロック解除するための鍵です。 最初に読んでください!

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。
``````

---

<details>
<summary>原文を開く</summary>

````text
---
name: video-sdk/linux
description: "Zoom Video SDK for Linux - C++ headless bots, raw audio/video capture/injection, Qt/GTK integration, Docker support"
user-invocable: false
triggers:
- linux video sdk
- zoom linux
- raw data linux
- qt zoom
- gtk zoom
- virtual audio linux
---

# Zoom Video SDK - Linux Development

Expert guidance for developing with the Zoom Video SDK on Linux. Build headless bots, raw media capture/injection applications, and custom UI integrations with Qt/GTK.

**Official Documentation**: https://developers.zoom.us/docs/video-sdk/linux/
**API Reference**: https://marketplacefront.zoom.us/sdk/custom/linux/
**Sample Repository**: https://github.com/zoom/videosdk-linux-raw-recording-sample

## Quick Links

**New to Video SDK? Follow this path:**

1. **[SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)** - Universal 3-step pattern for ANY feature
2. **[Session Join Pattern](examples/session-join-pattern.md)** - Complete working code to join a session
3. **[Raw Data vs Canvas](concepts/raw-data-vs-canvas.md)** - **CRITICAL**: Linux has NO Canvas API - raw data ONLY
4. **[Raw Video Capture](examples/raw-video-capture.md)** - Capture and process YUV420 frames

**Reference:**
- **[Singleton Hierarchy](concepts/singleton-hierarchy.md)** - 5-level SDK navigation map
- **[API Reference](references/linux-reference.md)** - Complete API documentation
- **[Qt/GTK Integration](examples/qt-gtk-integration.md)** - UI framework patterns
- **[Troubleshooting](troubleshooting/common-issues.md)** - Quick diagnostics
- **[SKILL.md](SKILL.md)** - Complete documentation navigation

**Having issues?**
- PulseAudio setup → [PulseAudio Guide](troubleshooting/pulseaudio-setup.md)
- Qt dependencies → [Qt Dependencies](troubleshooting/qt-dependencies.md)
- Build errors → [Build Errors Guide](troubleshooting/build-errors.md)

## Key Differences from Windows/macOS

| Feature | Linux | Windows/Mac |
|---------|-------|-------------|
| **Canvas API** | ❌ Not available | ✅ Available |
| **Raw Data Pipe** | ✅ **ONLY option** | ✅ Available |
| **UI Integration** | Qt, GTK, SDL2, OpenGL | Win32/WinForms/WPF, Cocoa |
| **Headless Support** | ✅ Excellent (Docker) | Limited |
| **Audio** | PulseAudio required | Native |
| **Virtual Devices** | ✅ Required for headless | Optional |

## SDK Overview

The Zoom Video SDK for Linux is a C++ library optimized for:
- **Headless Bots**: Docker/WSL support, no display required
- **Raw Data Access**: Capture YUV420 video, PCM audio
- **Raw Data Injection**: Virtual camera/mic for custom media
- **Screen Sharing**: Capture or inject share data
- **Cloud Recording**: Record sessions to Zoom cloud
- **Live Streaming**: Stream to RTMP endpoints
- **Live Transcription**: Real-time speech-to-text
- **Qt/GTK Integration**: Full UI framework support

## Prerequisites

### System Requirements

- **OS**: Ubuntu 20.04+, Debian 11+, or compatible
- **Architecture**: x64 (recommended), ARM64
- **Compiler**: GCC 9+, Clang 10+
- **CMake**: 3.14 or later
- **Qt5**: Bundled with SDK (do NOT install system Qt5)

### Dependencies

```bash
sudo apt update
sudo apt install -y build-essential gcc cmake libglib2.0-dev liblzma-dev \
    libxcb-image0 libxcb-keysyms1 libxcb-xfixes0 libxcb-xkb1 libxcb-shape0 \
    libxcb-shm0 libxcb-randr0 libxcb-xtest0 libgbm1 libxtst6 libgl1 libnss3 \
    libasound2 libpulse0

# For headless Linux
sudo apt install -y pulseaudio

# PulseAudio configuration (CRITICAL for audio)
mkdir -p ~/.config
echo "[General]" > ~/.config/zoomus.conf
echo "system.audio.type=default" >> ~/.config/zoomus.conf

# Log directory
mkdir -p ~/.zoom/logs
```

## Quick Start

```cpp
#include "zoom_video_sdk_api.h"
#include "zoom_video_sdk_interface.h"
#include "zoom_video_sdk_delegate_interface.h"

USING_ZOOM_VIDEO_SDK_NAMESPACE

// 1. Create SDK
IZoomVideoSDK* sdk = CreateZoomVideoSDKObj();

// 2. Initialize
ZoomVideoSDKInitParams init_params;
init_params.domain = "https://zoom.us";
init_params.enableLog = true;
init_params.logFilePrefix = "bot";
init_params.videoRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.shareRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.audioRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;

sdk->initialize(init_params);

// 3. Add delegate
sdk->addListener(myDelegate);

// 4. Join session
ZoomVideoSDKSessionContext ctx;
ctx.sessionName = "my-session";
ctx.userName = "Linux Bot";
ctx.token = "jwt-token";
ctx.audioOption.connect = true;
ctx.audioOption.mute = false;
ctx.videoOption.localVideoOn = false;

// For headless: Virtual audio speaker
ctx.virtualAudioSpeaker = new VirtualSpeaker();

IZoomVideoSDKSession* session = sdk->joinSession(ctx);
```

See **[Session Join Pattern](examples/session-join-pattern.md)** for complete code.

## Key Features

| Feature | Linux Support | Guide |
|---------|---------------|-------|
| **Session Management** | ✅ Full | [Session Join](examples/session-join-pattern.md) |
| **Raw Video (YUV420)** | ✅ ONLY rendering option | [Raw Video](examples/raw-video-capture.md) |
| **Raw Audio (PCM)** | ✅ Full | [Raw Audio](examples/raw-audio-capture.md) |
| **Virtual Camera/Mic** | ✅ Full | [Virtual Devices](examples/virtual-audio-video.md) |
| **Cloud Recording** | ✅ Full | [Recording](examples/cloud-recording.md) |
| **Live Streaming** | ✅ Full | [Live Stream](examples/live-streaming.md) |
| **Live Transcription** | ✅ Full | [Transcription](examples/transcription.md) |
| **Command Channel** | ✅ Full | [Commands](examples/command-channel.md) |
| **Chat** | ✅ Full | [Chat](examples/chat.md) |
| **Qt Integration** | ✅ Recommended | [Qt/GTK](examples/qt-gtk-integration.md) |
| **GTK Integration** | ✅ Supported | [Qt/GTK](examples/qt-gtk-integration.md) |
| **Docker/Headless** | ✅ Excellent | [Virtual Devices](examples/virtual-audio-video.md) |

## Critical Gotchas

### ⚠️ CRITICAL #1: No Canvas API on Linux

**Problem**: Linux SDK does NOT have Canvas API like Windows/Mac.

**Solution**: You MUST use Raw Data Pipe and implement your own rendering.

See: **[Raw Data vs Canvas](concepts/raw-data-vs-canvas.md)**

### ⚠️ CRITICAL #2: PulseAudio Required for Audio

**Problem**: SDK requires PulseAudio for raw audio functions.

**Solution**:
```bash
sudo apt install -y pulseaudio
mkdir -p ~/.config
echo "[General]" > ~/.config/zoomus.conf
echo "system.audio.type=default" >> ~/.config/zoomus.conf
```

See: **[PulseAudio Setup](troubleshooting/pulseaudio-setup.md)**

### ⚠️ CRITICAL #3: Qt5 Dependencies

**Problem**: SDK requires Qt5 libraries (bundled, NOT system Qt5).

**Solution**:
```bash
# Copy from SDK package
cp -r samples/qt_libs/Qt/lib/* lib/zoom_video_sdk/

# Create symlinks
cd lib/zoom_video_sdk
for lib in libQt5*.so.5; do ln -sf $lib ${lib%.5}; done
```

See: **[Qt Dependencies](troubleshooting/qt-dependencies.md)**

### ⚠️ CRITICAL #4: Heap Memory Mode

Always use heap mode for raw data:

```cpp
init_params.videoRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.shareRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
init_params.audioRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
```

### ⚠️ CRITICAL #5: Virtual Audio for Headless

**Problem**: Docker/headless environments have no audio devices.

**Solution**: Use virtual audio speaker and mic.

```cpp
session_context.virtualAudioSpeaker = new VirtualSpeaker();
session_context.virtualAudioMic = new VirtualMic();
```

See: **[Virtual Audio/Video](examples/virtual-audio-video.md)**

## Sample Repositories

### Official Samples

| Repository | Description |
|-----------|-------------|
| **[raw-recording-sample](https://github.com/zoom/videosdk-linux-raw-recording-sample)** | Raw audio/video capture |
| **[qt-quickstart](https://github.com/tanchunsiong/videosdk-linux-qt-quickstart)** | Qt6 UI integration |
| **[gtk-quickstart](https://github.com/tanchunsiong/videosdk-linux-gtk-quickstart)** | GTK3 UI integration |

### Sample Architecture

```
Headless Bot (Docker):
┌──────────────────────────────────┐
│  Virtual Audio Speaker/Mic       │
├──────────────────────────────────┤
│  Raw Data Processing             │
│  - YUV420 → File/Stream   


## Merged from video-sdk/linux/SKILL.md

# Zoom Video SDK Linux - Complete Documentation Index

## Quick Start Path

**If you're new to the SDK, follow this order:**

1. **Read the architecture pattern** → [concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md)
   - Universal formula: Singleton → Delegate → Subscribe
   - Once you understand this, you can implement any feature

2. **Understand Linux specifics** → [concepts/raw-data-vs-canvas.md](concepts/raw-data-vs-canvas.md)
   - **CRITICAL**: Linux has NO Canvas API - raw data ONLY

3. **Implement session join** → [examples/session-join-pattern.md](examples/session-join-pattern.md)
   - Complete working JWT + session join code

4. **Setup environment** → [troubleshooting/pulseaudio-setup.md](troubleshooting/pulseaudio-setup.md)
   - PulseAudio configuration (required for audio)
   - [troubleshooting/qt-dependencies.md](troubleshooting/qt-dependencies.md)
   - Qt5 library setup (bundled with SDK)

5. **Implement features** → Choose from examples below

---

## Documentation Structure

```
video-sdk/linux/
├── SKILL.md                          # Main skill overview
├── SKILL.md                          # This file - navigation guide
├── linux.md                          # Platform summary
│
├── concepts/                         # Core architectural patterns
│   ├── sdk-architecture-pattern.md  # Universal formula for ANY feature
│   ├── singleton-hierarchy.md       # 5-level navigation guide
│   └── raw-data-vs-canvas.md        # Linux-specific: raw data ONLY
│
├── examples/                         # Complete working code
│   ├── session-join-pattern.md      # JWT auth + session join
│   └── command-channel.md           # Command channel with threading
│
├── troubleshooting/                  # Problem solving guides
│   ├── pulseaudio-setup.md          # Audio configuration
│   ├── qt-dependencies.md           # Qt5 library setup
│   ├── build-errors.md              # Common build issues
│   └── common-issues.md             # Quick diagnostic workflow
│
└── references/                       # Reference documentation
    └── linux-reference.md           # API hierarchy, methods, error codes
```

---

## By Use Case

### I want to build a headless bot
1. [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - Understand the pattern
2. [Session Join Pattern](examples/session-join-pattern.md) - Join sessions
3. [PulseAudio Setup](troubleshooting/pulseaudio-setup.md) - Configure audio
4. [Raw Data vs Canvas](concepts/raw-data-vs-canvas.md) - Understand Linux differences

### I'm getting build errors
1. [Build Errors Guide](troubleshooting/build-errors.md) - SDK build issues
2. [Qt Dependencies](troubleshooting/qt-dependencies.md) - Qt5 setup
3. [Common Issues](troubleshooting/common-issues.md) - Quick diagnostics

### I'm getting runtime errors
1. [PulseAudio Setup](troubleshooting/pulseaudio-setup.md) - Audio not working
2. [Qt Dependencies](troubleshooting/qt-dependencies.md) - Library not found
3. [Common Issues](troubleshooting/common-issues.md) - Error code tables

### I want to use command channel
1. [Command Channel](examples/command-channel.md) - Send/receive commands
2. [Common Issues](troubleshooting/common-issues.md) - Threading requirements

### I want to implement a specific feature
1. [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - **START HERE!**
2. [Singleton Hierarchy](concepts/singleton-hierarchy.md) - Navigate to the feature
3. [API Reference](references/linux-reference.md) - Method signatures

---

## Most Critical Documents

### 1. SDK Architecture Pattern (MASTER DOCUMENT)
**[concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md)**

The universal 3-step pattern:
1. Get singleton (SDK, helpers, session, users)
2. Implement delegate (event callbacks)
3. Subscribe and use

### 2. Raw Data vs Canvas (LINUX-SPECIFIC)
**[concepts/raw-data-vs-canvas.md](concepts/raw-data-vs-canvas.md)**

**CRITICAL**: Unlike Windows/Mac, Linux SDK has NO Canvas API. You MUST use raw data pipe.

### 3. PulseAudio Setup (MOST COMMON ISSUE)
**[troubleshooting/pulseaudio-setup.md](troubleshooting/pulseaudio-setup.md)**

Audio requires PulseAudio configuration.

### 4. Qt Dependencies
**[troubleshooting/qt-dependencies.md](troubleshooting/qt-dependencies.md)**

SDK requires bundled Qt5 libraries, NOT system Qt5.

---

## Key Learnings

### Critical Discoveries:

1. **Linux has NO Canvas API**
   - Windows/Mac have Canvas API for SDK-rendered video
   - Linux MUST use Raw Data Pipe
   - See: [Raw Data vs Canvas](concepts/raw-data-vs-canvas.md)

2. **PulseAudio is MANDATORY**
   - SDK requires PulseAudio for raw audio
   - Must configure ~/.config/zoomus.conf
   - See: [PulseAudio Setup](troubleshooting/pulseaudio-setup.md)

3. **Use Bundled Qt5, NOT System Qt5**
   - SDK includes specific Qt5 versions
   - Copy from samples/qt_libs/
   - See: [Qt Dependencies](troubleshooting/qt-dependencies.md)

4. **Helpers Control YOUR Streams Only**
   - `videoHelper->startVideo()` starts YOUR camera
   - To see others, subscribe to their VideoPipe
   - See: [Singleton Hierarchy](concepts/singleton-hierarchy.md)

5. **Virtual Devices for Headless**
   - Docker/headless needs virtual audio speaker/mic
   - Set before joining session
   - See: [Session Join Pattern](examples/session-join-pattern.md)

6. **Always Use Heap Memory Mode**
   ```cpp
   init_params.videoRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
   ```

7. **GLib Main Loop Required**
   - while/sleep loops don't dispatch SDK events
   - Must use g_main_loop_run()
   - See: [Common Issues](troubleshooting/common-issues.md)

8. **All SDK Calls Must Be on Main Thread**
   - Background thread SDK calls return error 2 (Internal_Error)
   - Use g_idle_add() to schedule on GLib main thread
   - See: [Command Channel](examples/command-channel.md)

9. **Command Channel is Session-Scoped**
   - Does NOT span across different sessions
   - Both sender and receiver must be in the same session
   - See: [Command Channel](examples/command-channel.md)

---

## Sample Repositories

- **[raw-recording-sample](https://github.com/zoom/videosdk-linux-raw-recording-sample)** - Official raw data sample
- **[qt-quickstart](https://github.com/tanchunsiong/videosdk-linux-qt-quickstart)** - Qt6 UI integration
- **[gtk-quickstart](https://github.com/tanchunsiong/videosdk-linux-gtk-quickstart)** - GTK3 UI integration

---

## Quick Reference

### "My code won't compile"
→ [Build Errors Guide](troubleshooting/build-errors.md)

### "Audio not working"
→ [PulseAudio Setup](troubleshooting/pulseaudio-setup.md)

### "Library not found"
→ [Qt Dependencies](troubleshooting/qt-dependencies.md)

### "How do I implement [feature]?"
→ [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)

### "What error code means what?"
→ [Common Issues](troubleshooting/common-issues.md)

---

## Document Version

Based on **Zoom Video SDK for Linux v2.x**

---

**Happy coding!**

Remember: The [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) is your key to unlocking the entire SDK. Read it first!

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
