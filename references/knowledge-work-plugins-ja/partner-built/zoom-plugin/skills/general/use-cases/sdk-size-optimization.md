# SDKのサイズ最適化

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/sdk-size-optimization.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/sdk-size-optimization.md`

# SDKのサイズ最適化

iOSとAndroidでZoom Meeting SDKまたはVideo SDKを統合する際に、モバイルアプリのバイナリサイズを削減します。

## 概要

ZoomSDKは、モバイルアプリに大きなサイズを追加します。このガイドでは、公式の開発者フォーラムとブログから**Zoomレンズ推奨技術**をカバーし、アプリのダウンロードサイズへの影響を最小限に抑えます。

## 必要なスキル

- **zoom-meeting-sdk** (iOS、Android)
- **zoom-video-sdk** (iOS、Android)

## SDKのサイズ 参照

### 会議SDK

| プラットフォーム | 設定 | 寸法: |
|----------|---------------|------|
| iOS | ユニバーサル(すべてのアーキテクチャ) | 107 MBの |
| アンドロイド | arm64-v8a + アームアビブv7a | 97-108 MBの |
| アンドロイド | arm64-v8a のみ | 71 MBの |
| アンドロイド | armeabi-v7a のみ | 日 時: 分 時: 時 |

### 映像SDK

| プラットフォーム | 寸法: |
|----------|------|
| iOS/Android | 日 時: 分: 時 |

---

## アンドロイド:Zoomおすすめ方法

### 1. ABIフィルタリング(公式推奨)

これは、APKサイズを削減するために **Zoomで推奨される主な方法**. あなたが必要とするCPUアーキテクチャだけにフィルタリング.

``````text
// build.gradle(appモジュール)
android {
    defaultConfig {
        ndk {
            // オプション1: モダンデバイスのみ(最小サイズ)
            abiFilters 'arm64-v8a'
            
            // オプション2:ブロードラーデバイスサポート
            // abiFilters 'arm64-v8a', 'armeabi-v7a', 'Armeabi-v7a', 'Armeabi-v8a', 'Armeabi-v7a', 'Armeabi-v8a', 'Armeabi-v8a', 'Armeabi-v8a', ', 'Armeabi-v8a', ', ', 'armeabi-v7a', , s, , '
        }
    }
}
``````

**サイズの影響(Zoomデベロッパーフォーラムから):**

| 設定 | APKサイズ |
|---------------|----------|
| ZoomSDKなし | 日 時: 時 分 分 分 時 分 分 時 分 時 時 時 分 分 分 時 時 時 分 分 時 時 時 時 時 |
| arm64-v8a + アームアビブv7a | 97 MB の |
| **arm64-v8a のみ** | **71 MBの** |
| armeabi-v7a のみ | 日 時: 分 時: 時 |

**注意:** ほとんどのAndroidデバイス(2017+)が使用 `arm64-v8a` . のみ `armeabi-v7a` 古い32ビットデバイスをサポートする必要がある場合.

### 2. Androidアプリバンドル(AAB)

プレイストアの配布のためにAndroidアプリバンドルを使用します。 Google Playは、デバイス固有のAPKを自動的に生成します:

``````text
android {
    bundle {
        abi {
            enableSplit = true
        }
    }
}
``````

ユーザーは、デバイスに合ったアーキテクチャをダウンロードし、ダウンロードサイズを削減します。

---

## iOS:Zoomおすすめのメソッド

### App Storeアプリのシンニング(自動)

iOS App StoreはApp Thinningを自動的に適用します:

- 各デバイスに必要なアーキテクチャのスライスのみを配信
- 手動構成は要求しません
- App Storeで配布する場合に自動的にハッスが付与されます

**Xcode で検証します。**
ウィンドウ → 主催者 → アーカイブ → アプリの薄化レポート

---

## 何がうまくいかないのか

Zoomは以下のアプローチが確認されています。 **未対応** :

### 機能なし/モジュール除外

Zoom開発者フォーラム(2024年8月):
> 「ある」 **SDKのサイズの縮小に関する新しいアップデートはありません** "

- 仮想背景モジュールを削除できません
- スクリーン共有モジュールを削除できません 
- 任意のバンドルされた機能を排除することはできません
- 全てがまとめてコンパイルされます

### 動的特徴モジュール サポート無し

Zoomは彼らが行うことを確認しました **サポートなし** 人間の特徴をもつ動的特徴モジュール:

- エラーをリンクするリソースが発生します
- `Resources$NotFoundException` 実行時間
- コミュニティの回避策はサポートされていないし、壊れる可能性があります

### ProGuard/R8 完全サポートなし

**警告:** ProGuard/R8 は、Zoom の規定により、Zoom SDK でクラッシュする原因です。ユーザーはランタイムのクラッシュを報告します。リスクは、ご自身の責任で使用してください。

### Bitcode 対応しない (iOS)

ZoomSDKは **NOT** 内部依存関係によりiOSビットコードをサポート。ただし、Apple(Xcode 15+)ではビットコードは不要。

---

## 代替アプローチ

SDK のサイズが使用ケースに禁止されている場合:

### 1. WebView の Web SDK

ネイティブ SDK を使用する代わりに、Web SDK をネイティブ WebView にロードします。

``````text
// iOS
let webView = WKWebView(frame: view.bounds)
webView.load(URLRequest(url: URL(string: "https://your-app.com/zoom-meeting")!))
``````

``````text
// アンドロイド
webView.loadUrl("https://your-app.com/zoom-meeting")
``````

**トレードオフ:**
- ネイティブSDKサイズの影響なし
- ネイティブ機能アクセスを削減
- WebViewのセットアップとWebホスティングが必要です

### 2.Zoomアプリへの深いリンク

埋め込む代わりに、ネイティブZoomアプリで会議を開きます。

``````text
// iOS
if let url = URL(string: "zoomus://zoom.us/join?confno=\(meetingNumber)") {
    UIApplication.shared.open(url)
}
``````

``````text
// アンドロイド
val intent = Intent(Intent.ACTION_VIEW, 
    Uri.parse("zoomus://zoom.us/join?confno=$meetingNumber"))
startActivity(intent)
``````

**トレードオフ:**
- ゼロSDKサイズの影響
- Zoomアプリをインストールする必要があります
- 統合されたユーザーエクスペリエンスを削減

---

## 要点

| プラットフォーム | 推奨方法 | 期待される貯蓄 |
|----------|-------------------|------------------|
| **アンドロイド** | `abiFilters 'arm64-v8a'` | 日 時: 分: 時 |
| **アンドロイド** | アプリバンドル(AAB) | デバイスごとの自動 |
| **iOS** | アプリの薄化(自動) | デバイスごとの自動 |

**主限定:** Zoomは、モジュール式SDKのダウンロードや機能の除外を提供していません。SDKには、すべての機能をまとめて提供します。

---

## 参考資料

- **Zoomブログ - APKサイズを削減**: https://developers.zoom.us/blog/reduce-apk-size-zoom-meeting-sdk-android/
- **Zoom開発者フォーラム - SDKサイズディスカッション**: https://devforum.zoom.us/t/reducing-the-size-of-the-zoom-meeting-sdk-ios-android/94302
- **Android ABI管理**: https://developer.android.com/ndk/guides/abis

---

<details>
<summary>原文を開く</summary>

````text
# SDK Size Optimization

Reduce mobile app binary size when integrating Zoom Meeting SDK or Video SDK on iOS and Android.

## Overview

Zoom SDKs add significant size to mobile apps. This guide covers **Zoom-recommended techniques** from the official developer forum and blog to minimize the impact on your app's download size.

## Skills Needed

- **zoom-meeting-sdk** (iOS, Android)
- **zoom-video-sdk** (iOS, Android)

## SDK Size Reference

### Meeting SDK

| Platform | Configuration | Size |
|----------|---------------|------|
| iOS | Universal (all architectures) | ~107 MB |
| Android | arm64-v8a + armeabi-v7a | ~97-108 MB |
| Android | arm64-v8a only | ~71 MB |
| Android | armeabi-v7a only | ~47 MB |

### Video SDK

| Platform | Size |
|----------|------|
| iOS/Android | ~75 MB |

---

## Android: Zoom-Recommended Methods

### 1. ABI Filtering (Official Recommendation)

This is the **primary method recommended by Zoom** to reduce APK size. Filter to only the CPU architectures you need.

```gradle
// build.gradle (app module)
android {
    defaultConfig {
        ndk {
            // Option 1: Modern devices only (smallest size)
            abiFilters 'arm64-v8a'
            
            // Option 2: Broader device support
            // abiFilters 'arm64-v8a', 'armeabi-v7a'
        }
    }
}
```

**Size Impact (from Zoom Dev Forum):**

| Configuration | APK Size |
|---------------|----------|
| No Zoom SDK | ~11 MB |
| arm64-v8a + armeabi-v7a | ~97 MB |
| **arm64-v8a only** | **~71 MB** |
| armeabi-v7a only | ~47 MB |

**Note:** Most modern Android devices (2017+) use `arm64-v8a`. Only include `armeabi-v7a` if you need to support older 32-bit devices.

### 2. Android App Bundle (AAB)

Use Android App Bundles for Play Store distribution. Google Play automatically generates device-specific APKs:

```gradle
android {
    bundle {
        abi {
            enableSplit = true
        }
    }
}
```

Users only download the architecture matching their device, reducing download size.

---

## iOS: Zoom-Recommended Methods

### App Store App Thinning (Automatic)

iOS App Store automatically applies App Thinning:

- Delivers only the architecture slice needed for each device
- No manual configuration required
- Happens automatically when distributing through App Store

**Verify in Xcode:**
Window → Organizer → Archives → App Thinning Report

---

## What Does NOT Work

Zoom has confirmed the following approaches are **NOT supported**:

### No Feature/Module Exclusion

From Zoom Developer Forum (August 2024):
> "There are **no new updates regarding reducing size of SDK**"

- Cannot remove virtual background module
- Cannot remove screen sharing module  
- Cannot exclude any bundled features
- All features are compiled together

### No Dynamic Feature Module Support

Zoom has confirmed they do **NOT support** Android Dynamic Feature Modules:

- Resource linking errors occur
- `Resources$NotFoundException` at runtime
- Community workarounds are unsupported and may break

### ProGuard/R8 Not Fully Supported

**Warning:** ProGuard/R8 causes crashes with Zoom SDK, even with Zoom's provided rules. Users report runtime crashes. Use at your own risk.

### Bitcode Not Supported (iOS)

Zoom SDK does **NOT** support iOS Bitcode due to internal dependencies. However, Bitcode is no longer required by Apple (Xcode 15+).

---

## Alternative Approaches

If SDK size is prohibitive for your use case:

### 1. Web SDK in WebView

Load the Web SDK in a native WebView instead of using the native SDK:

```swift
// iOS
let webView = WKWebView(frame: view.bounds)
webView.load(URLRequest(url: URL(string: "https://your-app.com/zoom-meeting")!))
```

```kotlin
// Android
webView.loadUrl("https://your-app.com/zoom-meeting")
```

**Trade-offs:**
- No native SDK size impact
- Reduced native feature access
- Requires WebView setup and web hosting

### 2. Deep Link to Zoom App

Open meetings in the native Zoom app instead of embedding:

```swift
// iOS
if let url = URL(string: "zoomus://zoom.us/join?confno=\(meetingNumber)") {
    UIApplication.shared.open(url)
}
```

```kotlin
// Android
val intent = Intent(Intent.ACTION_VIEW, 
    Uri.parse("zoomus://zoom.us/join?confno=$meetingNumber"))
startActivity(intent)
```

**Trade-offs:**
- Zero SDK size impact
- Requires Zoom app to be installed
- Less integrated user experience

---

## Summary

| Platform | Recommended Method | Expected Savings |
|----------|-------------------|------------------|
| **Android** | `abiFilters 'arm64-v8a'` | ~26 MB |
| **Android** | App Bundle (AAB) | Automatic per-device |
| **iOS** | App Thinning (automatic) | Automatic per-device |

**Key Limitation:** Zoom does not currently offer modular SDK downloads or feature exclusion. The SDK includes all features bundled together.

---

## Resources

- **Zoom Blog - Reduce APK Size**: https://developers.zoom.us/blog/reduce-apk-size-zoom-meeting-sdk-android/
- **Zoom Developer Forum - SDK Size Discussion**: https://devforum.zoom.us/t/reducing-the-size-of-the-zoom-meeting-sdk-ios-android/94302
- **Android ABI Management**: https://developer.android.com/ndk/guides/abis
````

</details>
