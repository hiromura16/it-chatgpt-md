# エラーガイドを作成する

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/windows/troubleshooting/build-errors.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/windows/troubleshooting/build-errors.md`

# エラーガイドを作成する

Windows用のZoom Video SDKと、それらを修正する方法を操作するときによく作成するエラー。

---

## 注文(CRITICAL)を同梱

SDK ヘッダーは依存関係の問題があります。 **この厳密な順序で含んでいます** :

``````text
#include <windows.h>           // まずは
#include <cstdint>             // 第二にする必要があります(のために uint32_t )

// 標準ライブラリ
#include <iostream>
#include <string>
#include <vector>
#include <map>
#include <fstream>
#include <thread>

// SDKヘッダー
#include "zoom_video_sdk_api.h"
#include "zoom_video_sdk_interface.h"
#include "zoom_video_sdk_delegate_interface.h"
#include "zoom_sdk_raw_data_def.h"    // YUVRawDataI420 の特長
``````

---

## エラー: ' uint32_t ' は 'std' の会員ではありません。

### シンプトム

``````text
エラーC2039: ' uint32_t ': 'std' のメンバーではありません
``````

### 原因

SDKヘッダーの使用 `uint32_t` 含まず `&lt;cstdint>` .

### 修正方法

Add `#include &lt;cstdint>` **前のページへ** SDK ヘッダー:

``````text
#include <windows.h>
#include <cstdint>      // 詳細はこちら
#include "zoom_video_sdk_api.h"
``````

---

## エラー:'YUVRawDataI420' 宣言されていない識別子

### シンプトム

``````text
エラーC2065:'YUVRawDataI420':未定の識別子
``````

### 原因

クラスの先頭は、ヘッダの先方だけに決定されます。

### 修正方法

生データ定義ヘッダーを含んで下さい:

``````text
#include "zoom_sdk_raw_data_def.h"
``````

---

## エラー: 'json/json.h' を含むファイルを開くことができません

### シンプトム

``````text
致命的なエラーC1083: 'json/json.h': そのようなファイルやディレクトリは含まれません
``````

### 原因

jsoncppライブラリはインストールされていないか、パスを含まない。

### 修正方法

vcpkg でインストールし、パスを含む設定を行います。

``````text
# vcpkg をインストール
git clone https://github.com/Microsoft/vcpkg.git C:\vcpkg
cd C:\vcpkg
.\bootstrap-vcpkg.bat
.\vcpkg integrate install

# jsoncppをインストール
.\vcpkg install jsoncpp:x64-windows
``````

次に、次へ追加します。 **追加 ディレクトリを含む** :
``````text
C:\vcpkg\packages\ jsoncpp_x64-windows \ 含まれる
``````

---

## エラー: 未解決の外部シンボル「CreateZoomVideoSDKObj」

### シンプトム

``````text
エラーLNK2019:未解決の外部シンボル「CreateZoomVideoSDKObj」
``````

### 原因

SDKライブラリがリンクされていない。

### 修正方法

1. に加算 **追加の図書館ディレクトリ** :
``````text
   $(ソリューションDir)SDK\lib
``````

2. に加算 **追加の依存関係** :
``````text
   sdk.lib
``````

---

## エラー: sdk.dllが見つかりません

### シンプトム

``````text
sdk.dllが見つからなかったため、コードの実行は進められません。
``````

### 原因

出力ディレクトリにSDK DLLは使用していません。

### 修正方法

ポストビルイベントを追加:

``````text
xcopy /Y /D "$(SolutionDir)SDK\bin\*.*" "$(OutDir)"
``````

または手動ですべての DLL をコピーします。 `SDK\bin\` 出力ディレクトリへ。

---

## エラー:クラスを抽象化することはインスタンス化できません

### シンプトム

``````text
error C2259: 'MyDelegate': 抽象的なクラスをインスタンス化できません
``````

### 原因

デリゲートクラスで実装されているすべての純粋な仮想メソッドではありません。

### 修正方法

80以上のメソッドを全て実装 `IZoomVideoSDKDelegate` .未使用のメソッドでも空の実装が必要です。

``````text
class MyDelegate : public IZoomVideoSDKDelegate {
public:
    // 空の場合でも、すべてのメソッドを実装
    void onSessionJoin() override { /* 郵便番号 *
    void onSessionLeave() override {}
    void onError(ZoomVideoSDKErrors, int) override {}
    void onUserJoin(IZoomVideoSDKUserHelper*, IVideoSDKVector<IZoomVideoSDKUser*>*) override {}
    // ... 80以上の方法
};
``````

リストの一覧は[委任方法](../references/delegate-methods.md)を参照してください。

---

## エラー:'IZoomVideoSDK' は未定義です

### シンプトム

``````text
error C2027: 未定義型 ' ZOOMVIDEOSDK_NAMESPACE ::IZoomVideoSDK' の使用
``````

### 原因

ミスは、名前空間または名前空間を含みます。

### 修正方法

``````text
#include "zoom_video_sdk_interface.h"

// ネームスペースを使う
using namespace ZOOMVIDEOSDK_NAMESPACE;
// または
USING_ZOOM_VIDEO_SDK_NAMESPACE
``````

---

## ビジュアルスタジオプロジェクト構成

### ディレクトリーを含める

**C/C++ → 一般 → 追加のディレクトリーを含む:**

``````text
$(ソリューションDir)SDK\h
$(ソリューションDir)SDK\h\ヘルパー
C:\vcpkg\packages\ jsoncpp_x64-windows \ 含まれる
``````

### 図書館長所

**リンガー → 一般 → 追加図書館 ディレクトリ:**

``````text
$(ソリューションDir)SDK\lib
C:\vcpkg\packages\ jsoncpp_x64-windows \lib
``````

### 追加の依存関係

**リンガー → 入力 → 追加依存関係:**

``````text
sdk.lib
jsoncpp.lib
``````

### ポストビルイベント

**イベントのビルド → ポストビルド イベント → コマンドライン:**

``````text
xcopy /Y /D "$(SolutionDir)SDK\bin\*.*" "$(OutDir)"
xcopy /Y /D "$(ProjectDir)config.json" "$(OutDir)"
``````

### ランタイム・ライブラリー

**C/C++ → コード生成 → ランタイムライブラリ:**

- デバッグ:マルチスレッドデブグDLL(/MDd)
- リリース:マルチスレッドDLL(/MD)

---

## Git BashからMSBuild

Git Bashからビルドするときは、このパターンを使用します。

``````text
MSYS_NO_PATHCONV=1 "/c/Program Files/Microsoft Visual Studio/2022/Community/MSBuild/Current/Bin/MSBuild.exe" \
    YourProject.vcxproj \
    /p:Configuration=Release \
    /p:Platform=x64 \
    /t:Build \
    /verbosity:minimal
``````

**重要なポイント:**
- `MSYS_NO_PATHCONV=1` パス変換の問題を防ぐ
- 引用符でMSBuild.exeにフルパスを使用する
- スペースでパスをエスケープまたは引用

---

## SDK ディレクトリー構造

期待される構造:

``````text
YourProject/
├──SDK/SDK
│ ├── bin/ # DLLs(出力へのコピー)
│ ├── sdk.dll
│ ├── *.dll #その他多くのDLLs
│ ├── h/ # ヘッダー
│   │   ├── zoom_video_sdk_api.h
│   │   ├── zoom_video_sdk_interface.h
│   │   ├── zoom_video_sdk_delegate_interface.h
│   │   ├── zoom_sdk_raw_data_def.h
│ │ └── ヘルパー/
│   │       └── *.h
│ └── lib/ # ライブラリ
│ └── sdk.lib
├──あなたのプロジェクト。cpp
├──あなたのプロジェクト。vcxproj
└── config.json の使い方
``````

---

## 関連文書

- [Windows の参照](../references/windows-reference.md) - フルプロジェクト設定
- [委任方法](../references/delegate-methods.md) - 必要なコールバックの全て
- [よくある問題](common-issues.md) - 実行時のトラブルシューティング

---

**TL;DR** : 最初に`&lt;windows.h>`を、次に`&lt;cstdint>`、[SDKヘッダー]に含めます。 `sdk.lib`リンク] 。 DLLをコピーして出力します。 80 +のデリゲートメソッドをすべて実装します。

---

<details>
<summary>原文を開く</summary>

````text
# Build Errors Guide

Common build errors when working with the Zoom Video SDK for Windows and how to fix them.

---

## Include Order (CRITICAL)

SDK headers have dependency issues. **Include in this exact order**:

```cpp
#include <windows.h>           // MUST be first
#include <cstdint>             // MUST be second (for uint32_t)

// Standard library
#include <iostream>
#include <string>
#include <vector>
#include <map>
#include <fstream>
#include <thread>

// SDK headers
#include "zoom_video_sdk_api.h"
#include "zoom_video_sdk_interface.h"
#include "zoom_video_sdk_delegate_interface.h"
#include "zoom_sdk_raw_data_def.h"    // For YUVRawDataI420
```

---

## Error: 'uint32_t' is not a member of 'std'

### Symptom

```
error C2039: 'uint32_t': is not a member of 'std'
```

### Cause

SDK headers use `uint32_t` without including `<cstdint>`.

### Fix

Add `#include <cstdint>` **before** SDK headers:

```cpp
#include <windows.h>
#include <cstdint>      // Add this!
#include "zoom_video_sdk_api.h"
```

---

## Error: 'YUVRawDataI420' undeclared identifier

### Symptom

```
error C2065: 'YUVRawDataI420': undeclared identifier
```

### Cause

The class is only forward-declared in some headers.

### Fix

Include the raw data definition header:

```cpp
#include "zoom_sdk_raw_data_def.h"
```

---

## Error: Cannot open include file 'json/json.h'

### Symptom

```
fatal error C1083: Cannot open include file: 'json/json.h': No such file or directory
```

### Cause

jsoncpp library not installed or not in include path.

### Fix

Install via vcpkg and configure include paths:

```powershell
# Install vcpkg
git clone https://github.com/Microsoft/vcpkg.git C:\vcpkg
cd C:\vcpkg
.\bootstrap-vcpkg.bat
.\vcpkg integrate install

# Install jsoncpp
.\vcpkg install jsoncpp:x64-windows
```

Then add to **Additional Include Directories**:
```
C:\vcpkg\packages\jsoncpp_x64-windows\include
```

---

## Error: unresolved external symbol 'CreateZoomVideoSDKObj'

### Symptom

```
error LNK2019: unresolved external symbol "CreateZoomVideoSDKObj"
```

### Cause

SDK library not linked.

### Fix

1. Add to **Additional Library Directories**:
   ```
   $(SolutionDir)SDK\lib
   ```

2. Add to **Additional Dependencies**:
   ```
   sdk.lib
   ```

---

## Error: sdk.dll not found

### Symptom

```
The code execution cannot proceed because sdk.dll was not found.
```

### Cause

SDK DLLs not in output directory.

### Fix

Add Post-Build Event:

```cmd
xcopy /Y /D "$(SolutionDir)SDK\bin\*.*" "$(OutDir)"
```

Or manually copy all DLLs from `SDK\bin\` to your output directory.

---

## Error: Abstract class cannot be instantiated

### Symptom

```
error C2259: 'MyDelegate': cannot instantiate abstract class
```

### Cause

Not all pure virtual methods implemented in your delegate class.

### Fix

Implement ALL 80+ methods in `IZoomVideoSDKDelegate`. Even unused methods need empty implementations:

```cpp
class MyDelegate : public IZoomVideoSDKDelegate {
public:
    // Implement all methods, even if empty
    void onSessionJoin() override { /* your code */ }
    void onSessionLeave() override {}
    void onError(ZoomVideoSDKErrors, int) override {}
    void onUserJoin(IZoomVideoSDKUserHelper*, IVideoSDKVector<IZoomVideoSDKUser*>*) override {}
    // ... all 80+ methods
};
```

See [Delegate Methods](../references/delegate-methods.md) for complete list.

---

## Error: 'IZoomVideoSDK' is undefined

### Symptom

```
error C2027: use of undefined type 'ZOOMVIDEOSDK_NAMESPACE::IZoomVideoSDK'
```

### Cause

Missing include or namespace.

### Fix

```cpp
#include "zoom_video_sdk_interface.h"

// Use namespace
using namespace ZOOMVIDEOSDK_NAMESPACE;
// Or
USING_ZOOM_VIDEO_SDK_NAMESPACE
```

---

## Visual Studio Project Configuration

### Include Directories

**C/C++ → General → Additional Include Directories:**

```
$(SolutionDir)SDK\h
$(SolutionDir)SDK\h\helpers
C:\vcpkg\packages\jsoncpp_x64-windows\include
```

### Library Directories

**Linker → General → Additional Library Directories:**

```
$(SolutionDir)SDK\lib
C:\vcpkg\packages\jsoncpp_x64-windows\lib
```

### Additional Dependencies

**Linker → Input → Additional Dependencies:**

```
sdk.lib
jsoncpp.lib
```

### Post-Build Event

**Build Events → Post-Build Event → Command Line:**

```cmd
xcopy /Y /D "$(SolutionDir)SDK\bin\*.*" "$(OutDir)"
xcopy /Y /D "$(ProjectDir)config.json" "$(OutDir)"
```

### Runtime Library

**C/C++ → Code Generation → Runtime Library:**

- Debug: Multi-threaded Debug DLL (/MDd)
- Release: Multi-threaded DLL (/MD)

---

## MSBuild from Git Bash

When building from Git Bash, use this pattern:

```bash
MSYS_NO_PATHCONV=1 "/c/Program Files/Microsoft Visual Studio/2022/Community/MSBuild/Current/Bin/MSBuild.exe" \
    YourProject.vcxproj \
    /p:Configuration=Release \
    /p:Platform=x64 \
    /t:Build \
    /verbosity:minimal
```

**Key points:**
- `MSYS_NO_PATHCONV=1` prevents path conversion issues
- Use full path to MSBuild.exe in quotes
- Escape or quote paths with spaces

---

## SDK Directory Structure

Expected structure:

```
YourProject/
├── SDK/
│   ├── bin/           # DLLs (copy to output)
│   │   ├── sdk.dll
│   │   ├── *.dll      # Many other DLLs
│   ├── h/             # Headers
│   │   ├── zoom_video_sdk_api.h
│   │   ├── zoom_video_sdk_interface.h
│   │   ├── zoom_video_sdk_delegate_interface.h
│   │   ├── zoom_sdk_raw_data_def.h
│   │   └── helpers/
│   │       └── *.h
│   └── lib/           # Libraries
│       └── sdk.lib
├── YourProject.cpp
├── YourProject.vcxproj
└── config.json
```

---

## Related Documentation

- [Windows Reference](../references/windows-reference.md) - Full project setup
- [Delegate Methods](../references/delegate-methods.md) - All required callbacks
- [Common Issues](common-issues.md) - Runtime troubleshooting

---

**TL;DR**: Include `<windows.h>` first, then `<cstdint>`, then SDK headers. Link `sdk.lib`. Copy DLLs to output. Implement all 80+ delegate methods.
````

</details>
