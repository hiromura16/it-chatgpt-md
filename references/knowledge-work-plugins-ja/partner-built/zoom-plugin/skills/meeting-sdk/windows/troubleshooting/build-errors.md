# 一般的なビルドエラーとソリューション

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/troubleshooting/build-errors.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/troubleshooting/build-errors.md`

# 一般的なビルドエラーとソリューション

## SDK ヘッダー依存性の問題

Zoom Windows SDKには、コンパイルエラーを引き起こすいくつかのヘッダー依存のバグがあります。このガイドでは、最も一般的な問題とその解決策について説明します。

---

## エラー1: `uint32_t` 未定義

### 症状

``````text
エラーC2061:構文エラー:識別子 ' uint32_t '
エラーC3646:'GetAudioJoinType':未知のオーバーライドスペクチャ
エラーC2059:構文エラー:')'
エラーC2238:予期しないトークンは、';'
``````

SDK ヘッダーでエラーが発生します。
- `rawdata/rawdata_renderer_interface.h` (ライン 57, 65)
- `meeting_service_components/meeting_participants_ctrl_interface.h` (ライン 139)

### 根本原因

SDK ヘッダーは `uint32_t` を使用しますが、定義される `&lt;cstdint>` は含まれません。

### 解決方法

**すべてのヘッダーファイルに `#include &lt;cstdint>` を追加** , 直後 `&lt;windows.h>` :

``````text
// YourListener.h
#pragma once
#include <windows.h>
#include <cstdint>  // CRITICAL:SDKヘッダーの前に来るべき!
#include <auth_service_interface.h>
``````

**必須項目**:
- SDKヘッダを含む全ての `.h` ファイルを
- `main.cpp` または、SDK ヘッダーを直接含む `.cpp`

### 重要な順序を含んで下さい

``````text
// 1. Windowsのヘッダー ファースト
#include <windows.h>

// 2. 標準的なintのタイプSECOND (for uint32_t )
#include <cstdint>

// 3. その他の標準ヘッダー
#include <iostream>
#include <vector>

// 4. ZoomSDKヘッダー LAST
#include <zoom_sdk.h>
#include <meeting_service_interface.h>
``````

**こちらの注文はMANDATORYで、全てのファイルで続けてください!**

---

## エラー2: `AudioType` 未定義

### 症状

``````text
エラーC3646:'GetAudioJoinType':未知のオーバーライドスペクチャ
エラーC2059:構文エラー:')'
``````

エラーは、次の場合に発生します。
``````text
#include <meeting_service_components/meeting_participants_ctrl_interface.h>
``````

### 根本原因

`meeting_participants_ctrl_interface.h` 利用条件 `AudioType` enum (ライン139) は含まません `meeting_audio_interface.h` どこまでも `AudioType` 定義します。

### 解決方法

**'meeting_audio_interface.h` BEFORE `meeting_participants_ctrl_interface.h` を含める**:

``````text
// 正しい順序
#include <meeting_service_components/meeting_audio_interface.h>      // FIRST
#include <meeting_service_components/meeting_participants_ctrl_interface.h>  // SECOND
``````

**間違った注文が失敗します**:
``````text
// ・・・これはエラーの原因となります!
#include <meeting_service_components/meeting_participants_ctrl_interface.h>
#include <meeting_service_components/meeting_audio_interface.h>
``````

---

## エラー3: `YUVRawDataI420` 不完全なタイプ

### 症状

``````text
エラー:未定義型の「YUVRawDataI420」の使用
エラー:不完全なタイプは許可されていません
``````

### 根本原因

`rawdata/rawdata_renderer_interface.h` 前売のみ `YUVRawDataI420` :
``````text
class YUVRawDataI420;  // フォワード宣言のみ!
``````

完全なクラス定義は `zoom_sdk_raw_data_def.h` です。

### 解決方法

**レンダラーの `zoom_sdk_raw_data_def.h` をレンダラーのデリーゲートヘッダーに含める**:

``````text
// YourRendererDelegate.h
#pragma once
#include <windows.h>
#include <cstdint>
#include <rawdata/rawdata_renderer_interface.h>
#include <zoom_sdk_raw_data_def.h>  // YUVRawDataI420 の完全定義
``````

---

## 間違い4: 抽象的なクラスは即刻化できません

### 症状

``````text
エラーC2259:「MeetingServiceEventListener」:抽象クラスをインスタンス化できません
エラー: 純粋な仮想関数 "IMeetingServiceEvent::onUserNetworkStatusChanged" は、オーバーライダーがありません
エラー: 純粋な仮想関数 "IMeetingServiceEvent::onAppSignalPanelUpdated" は、オーバーライダーがありません
``````

### 根本原因

SDK インターフェイスで必要な、純粋な仮想メソッド(`= 0` でマークされているメソッド)の実装を欠く。

### 解決方法

**純粋な仮想メソッドをすべて実装** SDK インターフェイスから。

のために `IMeetingServiceEvent` (SDK v6.7.2.26830):
``````text
class MyMeetingListener : public IMeetingServiceEvent {
public:
    // 全てバージョンで必須
    void onMeetingStatusChanged(MeetingStatus status, int iResult) override;
    void onMeetingStatisticsWarningNotification(StatisticsWarningType type) override;
    void onMeetingParameterNotification(const MeetingParameter* param) override;
    void onSuspendParticipantsActivities() override;
    void onAICompanionActiveChangeNotice(bool isActive) override;
    void onMeetingTopicChanged(const zchar_t* sTopic) override;
    void onMeetingFullToWatchLiveStream(const zchar_t* sLiveStreamUrl) override;
    void onUserNetworkStatusChanged(MeetingComponentType type, ConnectionQuality level, 
                                   unsigned int userId, bool uplink) override;
    
    // WIN32が定義される場合必須
    #if defined(WIN32)
    void onAppSignalPanelUpdated(IMeetingAppSignalHandler* pHandler) override;
    #endif
};
``````

### 必要なすべての方法を見つける方法

1. SDK ヘッダーファイルを開きます(例: `meeting_service_interface.h` )
2. インターフェイスクラスを検索します(例: `class IMeetingServiceEvent` )
3. マークされているすべてのメソッドを探します。 `= 0` (pure virtual)
4. ひとつの実装

**SDK ヘッダーの例**:
``````text
class IMeetingServiceEvent {
public:
    virtual void onMeetingStatusChanged(...) = 0;  // 実装しなければならない!
    virtual void onMeetingStatisticsWarningNotification(...) = 0;  // 実装しなければならない!
    // ・・・等
};
``````

---

## エラー5: オーバーライドの指定者は上書きしなかった

### 症状

``````text
Error C3668: オーバーライドスペクチャ付きメソッド 'override' は、任意のベースクラスのメソッドを上書きしませんでした
``````

### 根本原因

メソッドシグネチャは、ベースクラスと一致しないか、SDKインターフェイスにメソッドが存在しません(通常、条件付きコンパイルによる)。

### 解決方法

**条件付きコンパイルをチェック**:

``````text
// 〇 間違った:WIN32が定義されていない場合、失敗します
void onNotificationServiceStatus(...) override;

// ✅ 正しい:SDKの条件付きコンパイルを一致させる
#if defined(WIN32)
void onNotificationServiceStatus(...) override;
#endif
``````

**メソッドのシグニチャマッチを正確に検証する**:
- 変数タイプは丁度一致しなければなりません
- `const` 修飾子は一致しなければなりません
- パラメータ名は問題ありませんが、型はしません

---

## テンプレートを完全に含ま

### 主要な適用ファイルのため

``````text
// main.cpp
#include <windows.h>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <string>
#include <thread>
#include <chrono>

// ZoomSDKヘッダー - ORDER MATTERS!
#include <zoom_sdk.h>
#include <auth_service_interface.h>
#include <meeting_service_interface.h>
#include <meeting_service_components/meeting_recording_interface.h>
#include <meeting_service_components/meeting_audio_interface.h>  // 参加者募集中!
#include <meeting_service_components/meeting_participants_ctrl_interface.h>
#include <rawdata/zoom_rawdata_api.h>
#include <rawdata/rawdata_renderer_interface.h>

// サードパーティのライブラリ
#include <json/json.h>

// ヘッダー
#include "AuthServiceEventListener.h"
#include "MeetingServiceEventListener.h"
#include "ZoomSDKRendererDelegate.h"
``````

### イベントリスナーのヘッダー

``````text
// AuthServiceEventListener.h
#pragma once
#include <windows.h>
#include <cstdint>
#include <auth_service_interface.h>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

class AuthServiceEventListener : public IAuthServiceEvent {
public:
    // ... 方法...
};
``````

### レンダー・デリゲート・ヘッダのため

``````text
// ZoomSDKRendererDelegate.h
#pragma once
#include <windows.h>
#include <cstdint>
#include <rawdata/rawdata_renderer_interface.h>
#include <zoom_sdk_raw_data_def.h>
#include <fstream>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

class ZoomSDKRendererDelegate : public IZoomSDKRendererDelegate {
public:
    // ... 方法...
};
``````

---

## プリプロセッサ定義

### 必須定義:WIN32

SDK インターフェイスの正しい動作については、プロジェクト設定で `WIN32` を定義します。

**ビジュアルスタジオ `.vcxproj`**:
``````text
<PreprocessorDefinitions>WIN32;_DEBUG;_CONSOLE;%(PreprocessorDefinitions)</PreprocessorDefinitions>
``````

**CMake**:
``````text
target_compile_definitions(YourTarget PRIVATE WIN32)
``````

**おすすめの理由** : SDK は、プラットフォーム固有のメソッドを条件として使用するために `#if defined(WIN32)` を使用します。それなしでは、必要なメソッドを逃したり、インターフェイスに存在しないメソッドがあります。

---

## クイックトラブルシューティングチェックリスト

ビルドエラーを取得する場合:

- [ ] `&lt;windows.h>` ファーストは?
- [ ] `&lt;cstdint>` ヘッダーの全てに `&lt;windows.h>` が含まれているか?
- [ ] `&lt;cstdint>` 任意のSDKヘッダーのBEFOREは含まれていますか?
- [ ] `meeting_audio_interface.h` 前に含まれています `meeting_participants_ctrl_interface.h` ?
- [ ] `zoom_sdk_raw_data_def.h` 生データが委任されるのは?
- [ ] 純粋な仮想メソッドは、すべて実装されていますか?
- [ ] `WIN32` は、プリプロセッサ定義で定義されていますか?
- [ ] SDK インターフェイス( `const` を含む)と正確に一致するメソッドのシグネチャは?
- [ ] 条件付きメソッド( `#if defined(WIN32)`)は正しく処理されますか?

---

## 各エラーの共通パターン

### パターン: "識別子"X'は未定義です"
→ ヘッダーのミッシングには、 `X`を定義するヘッダが含まれます
→ 間違った順序(SDKのヘッダーは前に発注します)を `&lt;cstdint>` )

### パターン:「未知の過度分光器」
→ メソッドシグネチャで使用されるタイプは未定義です
→ 通常、欠落がない場合や誤った場合、注文を含む

### パターン: 「抽象クラスをインスタンス化できない」
→ 純粋な仮想メソッドの実装を欠損
→ すべてのメソッドでSDKヘッダーをチェックする `= 0`

### パターン:「不完全なタイプ」
→ 事前宣言のみが利用可能
→ 完全な定義のヘッダーを含める必要があります

### パターン:「ベースクラスのメソッドを上書きしない」
→ インターフェイスにメソッドが存在しません(条件コンパイルをチェック)
→ メソッドのシグネチャは正確に一致しません

---

## SDKバージョンの違い

SDKバージョンは、異なる方法がある場合があります。特定のSDKバージョンのヘッダーを必ずご確認ください。

**必要な方法をチェックする**:
``````text
# インターフェイスで純粋な仮想方法を検索
grep "= 0" SDK/x64/h/meeting_service_interface.h
``````

**SDK v6.7.2.26830 の要件**:
- `IMeetingServiceEvent` : 9 メソッド(8 + 1 WIN32 仕様)
- `IAuthServiceEvent` : 6 メソッド(+ 1 WIN32 仕様)
- `IZoomSDKRendererDelegate` : 3 メソッド

---

---

## MSBuildコマンドパターン

Windows 上で git bash からビルドするときは、この呼び出しパターンを使用します。

``````text
# Git bashは、exeと//p:(double slash) のスイッチ用のunixスタイルのパスが必要です。
"/c/Program Files (x86)/Microsoft Visual Studio/2022/BuildTools/MSBuild/Current/Bin/MSBuild.exe" \
  "C:\tempsdk\zoom-windows-sdk-sample\ZoomSDKSample.vcxproj" \
  //p:Configuration=Release //p:Platform=x64
``````

**主ロッチャ:**
- MSBuild の実行パス( `/c/Program Files/...` ) で転送スラッシュを使用する
- 利用条件 `//p:` なし `/p:` — git bashはシングルを解釈します `/p` パスとして
- クリーンな再建のために `//t:Rebuild` を使用する
- `.vcxproj` パスは、フォワードまたはバックスラッシュのいずれかを使用できます

**から cmd.exe / パワーシェル** (通常のWindowsパス):
``````text
"C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\MSBuild\Current\Bin\MSBuild.exe" ^
  ZoomSDKSample.vcxproj /p:Configuration=Release /p:Platform=x64
``````

---

## 関連資料

- [Windowsメッセージループ](windows-message-loop.md) - 実行時間コールバックの問題
- [バーチャルメソッドの実装](../references/interface-methods.md) - 完全な方法リスト
- [認証パターン](../examples/authentication-pattern.md) - はじめに

---

<details>
<summary>原文を開く</summary>

````text
# Common Build Errors and Solutions

## SDK Header Dependency Issues

The Zoom Windows SDK has several header dependency bugs that cause compilation errors. This guide covers the most common issues and their solutions.

---

## Error 1: `uint32_t` Undefined

### Symptoms

```
Error C2061: syntax error: identifier 'uint32_t'
Error C3646: 'GetAudioJoinType': unknown override specifier
Error C2059: syntax error: ')'
Error C2238: unexpected token(s) preceding ';'
```

Errors occur in SDK headers:
- `rawdata/rawdata_renderer_interface.h` (lines 57, 65)
- `meeting_service_components/meeting_participants_ctrl_interface.h` (line 139)

### Root Cause

The SDK headers use `uint32_t` but don't include `<cstdint>` where it's defined.

### Solution

**Add `#include <cstdint>` to ALL your header files**, right after `<windows.h>`:

```cpp
// YourListener.h
#pragma once
#include <windows.h>
#include <cstdint>  // CRITICAL: Must come before SDK headers!
#include <auth_service_interface.h>
```

**Required in**:
- All `.h` files that include SDK headers
- `main.cpp` or any `.cpp` that includes SDK headers directly

### Critical Include Order

```cpp
// 1. Windows header FIRST
#include <windows.h>

// 2. Standard int types SECOND (for uint32_t)
#include <cstdint>

// 3. Other standard headers
#include <iostream>
#include <vector>

// 4. Zoom SDK headers LAST
#include <zoom_sdk.h>
#include <meeting_service_interface.h>
```

**This order is MANDATORY and must be followed in every file!**

---

## Error 2: `AudioType` Undefined

### Symptoms

```
Error C3646: 'GetAudioJoinType': unknown override specifier
Error C2059: syntax error: ')'
```

Error occurs when including:
```cpp
#include <meeting_service_components/meeting_participants_ctrl_interface.h>
```

### Root Cause

`meeting_participants_ctrl_interface.h` uses `AudioType` enum (line 139) but doesn't include `meeting_audio_interface.h` where `AudioType` is defined.

### Solution

**Include `meeting_audio_interface.h` BEFORE `meeting_participants_ctrl_interface.h`**:

```cpp
// Correct order
#include <meeting_service_components/meeting_audio_interface.h>      // FIRST
#include <meeting_service_components/meeting_participants_ctrl_interface.h>  // SECOND
```

**Wrong order will fail**:
```cpp
// ❌ This will cause errors!
#include <meeting_service_components/meeting_participants_ctrl_interface.h>
#include <meeting_service_components/meeting_audio_interface.h>
```

---

## Error 3: `YUVRawDataI420` Incomplete Type

### Symptoms

```
Error: use of undefined type 'YUVRawDataI420'
Error: incomplete type is not allowed
```

### Root Cause

`rawdata/rawdata_renderer_interface.h` only forward-declares `YUVRawDataI420`:
```cpp
class YUVRawDataI420;  // Forward declaration only!
```

The full class definition is in `zoom_sdk_raw_data_def.h`.

### Solution

**Include `zoom_sdk_raw_data_def.h` in your renderer delegate header**:

```cpp
// YourRendererDelegate.h
#pragma once
#include <windows.h>
#include <cstdint>
#include <rawdata/rawdata_renderer_interface.h>
#include <zoom_sdk_raw_data_def.h>  // Full YUVRawDataI420 definition
```

---

## Error 4: Abstract Class Cannot Be Instantiated

### Symptoms

```
Error C2259: 'MeetingServiceEventListener': cannot instantiate abstract class
Error: pure virtual function "IMeetingServiceEvent::onUserNetworkStatusChanged" has no overrider
Error: pure virtual function "IMeetingServiceEvent::onAppSignalPanelUpdated" has no overrider
```

### Root Cause

Missing implementation of pure virtual methods (methods marked with `= 0`) required by SDK interfaces.

### Solution

**Implement ALL pure virtual methods** from the SDK interface.

For `IMeetingServiceEvent` (SDK v6.7.2.26830):
```cpp
class MyMeetingListener : public IMeetingServiceEvent {
public:
    // Required by ALL versions
    void onMeetingStatusChanged(MeetingStatus status, int iResult) override;
    void onMeetingStatisticsWarningNotification(StatisticsWarningType type) override;
    void onMeetingParameterNotification(const MeetingParameter* param) override;
    void onSuspendParticipantsActivities() override;
    void onAICompanionActiveChangeNotice(bool isActive) override;
    void onMeetingTopicChanged(const zchar_t* sTopic) override;
    void onMeetingFullToWatchLiveStream(const zchar_t* sLiveStreamUrl) override;
    void onUserNetworkStatusChanged(MeetingComponentType type, ConnectionQuality level, 
                                   unsigned int userId, bool uplink) override;
    
    // Required when WIN32 is defined
    #if defined(WIN32)
    void onAppSignalPanelUpdated(IMeetingAppSignalHandler* pHandler) override;
    #endif
};
```

### How to Find All Required Methods

1. Open the SDK header file (e.g., `meeting_service_interface.h`)
2. Search for the interface class (e.g., `class IMeetingServiceEvent`)
3. Look for all methods marked with `= 0` (pure virtual)
4. Implement every single one

**Example from SDK header**:
```cpp
class IMeetingServiceEvent {
public:
    virtual void onMeetingStatusChanged(...) = 0;  // Must implement!
    virtual void onMeetingStatisticsWarningNotification(...) = 0;  // Must implement!
    // ... etc
};
```

---

## Error 5: Override Specifier Did Not Override

### Symptoms

```
Error C3668: method with override specifier 'override' did not override any base class methods
```

### Root Cause

Method signature doesn't exactly match the base class, or the method doesn't exist in the SDK interface (usually due to conditional compilation).

### Solution

**Check for conditional compilation**:

```cpp
// ❌ Wrong: Will fail if WIN32 is not defined
void onNotificationServiceStatus(...) override;

// ✅ Correct: Match SDK's conditional compilation
#if defined(WIN32)
void onNotificationServiceStatus(...) override;
#endif
```

**Verify method signature matches exactly**:
- Parameter types must match exactly
- `const` qualifiers must match
- Parameter names don't matter, but types do

---

## Complete Include Template

### For Main Application File

```cpp
// main.cpp
#include <windows.h>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <string>
#include <thread>
#include <chrono>

// Zoom SDK headers - ORDER MATTERS!
#include <zoom_sdk.h>
#include <auth_service_interface.h>
#include <meeting_service_interface.h>
#include <meeting_service_components/meeting_recording_interface.h>
#include <meeting_service_components/meeting_audio_interface.h>  // BEFORE participants!
#include <meeting_service_components/meeting_participants_ctrl_interface.h>
#include <rawdata/zoom_rawdata_api.h>
#include <rawdata/rawdata_renderer_interface.h>

// Third-party libraries
#include <json/json.h>

// Your headers
#include "AuthServiceEventListener.h"
#include "MeetingServiceEventListener.h"
#include "ZoomSDKRendererDelegate.h"
```

### For Event Listener Headers

```cpp
// AuthServiceEventListener.h
#pragma once
#include <windows.h>
#include <cstdint>
#include <auth_service_interface.h>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

class AuthServiceEventListener : public IAuthServiceEvent {
public:
    // ... methods ...
};
```

### For Renderer Delegate Headers

```cpp
// ZoomSDKRendererDelegate.h
#pragma once
#include <windows.h>
#include <cstdint>
#include <rawdata/rawdata_renderer_interface.h>
#include <zoom_sdk_raw_data_def.h>
#include <fstream>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

class ZoomSDKRendererDelegate : public IZoomSDKRendererDelegate {
public:
    // ... methods ...
};
```

---

## Preprocessor Definitions

### Required Definition: WIN32

For correct SDK interface behavior, define `WIN32` in project settings:

**Visual Studio `.vcxproj`**:
```xml
<PreprocessorDefinitions>WIN32;_DEBUG;_CONSOLE;%(PreprocessorDefinitions)</PreprocessorDefinitions>
```

**CMake**:
```cmake
target_compile_definitions(YourTarget PRIVATE WIN32)
```

**Why**: SDK uses `#if defined(WIN32)` to conditionally include platform-specific methods. Without it, you'll miss required methods or have methods that don't exist in the interface.

---

## Quick Troubleshooting Checklist

When you get build errors:

- [ ] Is `<windows.h>` the FIRST include?
- [ ] Is `<cstdint>` included after `<windows.h>` in ALL headers?
- [ ] Is `<cstdint>` included BEFORE any SDK headers?
- [ ] Is `meeting_audio_interface.h` included before `meeting_participants_ctrl_interface.h`?
- [ ] Is `zoom_sdk_raw_data_def.h` included for raw data delegates?
- [ ] Are ALL pure virtual methods implemented?
- [ ] Is `WIN32` defined in preprocessor definitions?
- [ ] Do method signatures exactly match the SDK interface (including `const`)?
- [ ] Are conditional methods (`#if defined(WIN32)`) handled correctly?

---

## Common Patterns for Each Error

### Pattern: "identifier 'X' is undefined"
→ Missing include for header that defines `X`
→ Wrong include order (SDK header before `<cstdint>`)

### Pattern: "unknown override specifier"
→ Type used in method signature is undefined
→ Usually means missing include or wrong include order

### Pattern: "cannot instantiate abstract class"
→ Missing pure virtual method implementation
→ Check SDK header for ALL methods with `= 0`

### Pattern: "incomplete type"
→ Only forward declaration available
→ Need to include header with full definition

### Pattern: "did not override any base class methods"
→ Method doesn't exist in interface (check conditional compilation)
→ Method signature doesn't match exactly

---

## SDK Version Differences

SDK versions may have different required methods. Always check your specific SDK version's headers.

**To check required methods**:
```bash
# Search for pure virtual methods in interface
grep "= 0" SDK/x64/h/meeting_service_interface.h
```

**SDK v6.7.2.26830 requirements**:
- `IMeetingServiceEvent`: 9 methods (8 + 1 WIN32-specific)
- `IAuthServiceEvent`: 6 methods (5 + 1 WIN32-specific)
- `IZoomSDKRendererDelegate`: 3 methods

---

---

## MSBuild Command Pattern

When building from git bash on Windows, use this invocation pattern:

```bash
# Git bash requires unix-style path for the exe and //p: (double slash) for switches
"/c/Program Files (x86)/Microsoft Visual Studio/2022/BuildTools/MSBuild/Current/Bin/MSBuild.exe" \
  "C:\tempsdk\zoom-windows-sdk-sample\ZoomSDKSample.vcxproj" \
  //p:Configuration=Release //p:Platform=x64
```

**Key gotchas:**
- Use forward slashes for the MSBuild exe path (`/c/Program Files/...`)
- Use `//p:` not `/p:` — git bash interprets single `/p` as a path
- Use `//t:Rebuild` for clean rebuilds
- The `.vcxproj` path can use either forward or backslashes

**From cmd.exe / PowerShell** (normal Windows paths):
```cmd
"C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\MSBuild\Current\Bin\MSBuild.exe" ^
  ZoomSDKSample.vcxproj /p:Configuration=Release /p:Platform=x64
```

---

## See Also

- [Windows Message Loop](windows-message-loop.md) - Runtime callback issues
- [Virtual Method Implementation](../references/interface-methods.md) - Complete method listings
- [Authentication Pattern](../examples/authentication-pattern.md) - Getting started
````

</details>
