# 会議SDKでのAIのコンパニオン

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/references/ai-companion.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/references/ai-companion.md`

# 会議SDKでのAIのコンパニオン

埋め込まれたZoom会議でAI Companion機能を制御。

## 概要

ミーティングSDKは、会議内でAI Companion機能を管理するために `InMeetingAICompanionController`を提供します。これにより、ステータスと利用可能な機能を確認することができます。

**重要**: 会議SDKは人間ユースケースのみです。ボットやAIノートブックをサポートしていません。ボット/自動化されたAI処理については、 **トムス** を使用します。

## 利用条件

| プラットフォーム | コントローラー 利用できる |
|----------|---------------------|
| コンテンツ | 限定(設定ベース) |
| アンドロイド | ✅ `InMeetingAICompanionController` |
| iOS | ✅ `MobileRTCAICompanionController` |
| ウィンドウズ | ✅ `IMeetingAICompanionController` |
| macOS | ✅ `ZoomSDKMeetingAICompanionController` |

## AIのコンパニオンの特徴

| 機能 | 定常保証 | 説明 |
|---------|----------|-------------|
| クエリ | `QUERY` | 会議中にAI Companionの質問を依頼 |
| スマートサマリー | `SMART_SUMMARY` | オート生成ミーティングの要約 |
| スマート録画 | `SMART_RECORDING` | 録音時のキーの瞬間を強調 |

## アンドロイド

``````text
import us.zoom.sdk.*;

// AI Companion コントローラーを入手
InMeetingService inMeetingService = ZoomSDK.getInstance().getInMeetingService();
InMeetingAICompanionController aiController = inMeetingService.getInMeetingAICompanionController();

// ミーティングでAI Companionが有効になっているかどうかチェック
boolean isEnabled = aiController.isAICompanionEnabled();
Log.d("AICompanion", "Enabled: " + isEnabled);

// 利用可能な機能を入手
List<AICompanionFeature> features = aiController.getAvailableFeatures();
for (AICompanionFeature feature : features) {
    Log.d("AICompanion", "Feature available: " + feature.name());
}

// 特定の機能をチェックする
boolean hasSummary = aiController.isFeatureAvailable(AICompanionFeature.SMART_SUMMARY);
``````

### AIコンパニオンイベント(Android)

``````text
// AI Companionステータス変更を聴く
inMeetingService.addListener(new InMeetingServiceListener() {
    @Override
    public void onAICompanionActiveChanged(boolean isActive) {
        Log.d("AICompanion", "Active state changed: " + isActive);
    }
    
    @Override
    public void onAICompanionFeaturesChanged() {
        // 利用可能な機能を再確認する
        List<AICompanionFeature> features = aiController.getAvailableFeatures();
    }
});
``````

## iOS (Swift) の

``````text
import MobileRTC

// AI Companion コントローラーを入手
guard let meetingService = MobileRTC.shared().getMeetingService(),
      let aiController = meetingService.getInMeetingAICompanionController() else {
    return
}

// AI Companionが有効になっているかどうかチェック
let isEnabled = aiController.isAICompanionEnabled()
print("AI Companion enabled: \(isEnabled)")

// 利用可能な機能を入手
if let features = aiController.getAvailableFeatures() as? [MobileRTCAICompanionFeature] {
    for feature in features {
        print("Feature: \(feature.rawValue)")
    }
}

// 特定の機能をチェックする
let hasSummary = aiController.isFeatureAvailable(.smartSummary)
``````

### AI Companionイベント(iOS)

``````text
// デリゲートの実装
class MeetingDelegate: NSObject, MobileRTCMeetingServiceDelegate {
    func onAICompanionActiveChanged(_ isActive: Bool) {
        print("AI Companion active: \(isActive)")
    }
    
    func onAICompanionFeaturesChanged() {
        // 利用可能な機能がリフレッシュ
    }
}
``````

## Windows (C++)

``````text
#include "zoom_sdk.h"

// AI Companion コントローラーを入手
IMeetingService* meetingService = SDKInterfaceWrap::GetInst().GetMeetingService();
IMeetingAICompanionController* aiController = meetingService->GetMeetingAICompanionController();

// ステータスの確認
bool isEnabled = aiController->IsAICompanionEnabled();

// 機能の取得
IList<AICompanionFeature>* features = aiController->GetAvailableFeatures();
for (int i = 0; i < features->GetCount(); i++) {
    AICompanionFeature feature = features->GetItem(i);
    // プロセス機能
}
``````

## macOS(Objective-C)

``````text
#import <ZoomSDK/ZoomSDK.h>

// AI Companion コントローラーを入手
ZoomSDKMeetingService *meetingService = [[ZoomSDK sharedSDK] getMeetingService];
ZoomSDKMeetingAICompanionController *aiController = [meetingService getAICompanionController];

// ステータスの確認
BOOL isEnabled = [aiController isAICompanionEnabled];
NSLog(@"AI Companion enabled: %d", isEnabled);

// 機能の取得
NSArray *features = [aiController getAvailableFeatures];
for (NSNumber *feature in features) {
    NSLog(@"Feature: %@", feature);
}
``````

## Web SDK の

Web SDK は、直接 AI Companion 制御を明示しません。AI Companion の動作は、以下のとおりです。
- 口座設定
- 会議の設定
- ホスト制御

``````text
// 会議/アカウント設定でAI Companion機能が制御
// Web SDK は、これらの設定を自動的に尊重します。

// AI関連の設定のミーティング情報をチェックすることができます
ZoomMtg.getCurrentMeetingInfo(function(result) {
  console.log('Meeting info:', result);
});
``````

## 利用例

### ディスプレイAIのコンパニオン状態

``````text
// Android: AI Companion ステータスに基づく UI インジケーターを表示
public void updateAICompanionUI() {
    InMeetingAICompanionController aiController = getAIController();
    
    if (aiController.isAICompanionEnabled()) {
        aiIndicator.setVisibility(View.VISIBLE);
        
        if (aiController.isFeatureAvailable(AICompanionFeature.SMART_SUMMARY)) {
            summaryBadge.setVisibility(View.VISIBLE);
        }
    } else {
        aiIndicator.setVisibility(View.GONE);
    }
}
``````

### AIの特徴についてユーザーを情報化

``````text
// iOS:AIの機能に関するアラートを表示する
func showAICompanionInfo() {
    guard let aiController = getAIController() else { return }
    
    var features: [String] = []
    
    if aiController.isFeatureAvailable(.smartSummary) {
        features.append("Meeting Summary")
    }
    if aiController.isFeatureAvailable(.smartRecording) {
        features.append("Smart Recording")
    }
    
    if !features.isEmpty {
        let message = "AI Companion features active: \(features.joined(separator: ", "))"
        showAlert(title: "AI Companion", message: message)
    }
}
``````

## 制限事項

| 制限事項 | 補足 |
|------------|-------|
| ボットサポートなし | 会議SDKは、人間のみで利用する |
| 読書だけ | SDK による機能の有効化/無効化はできません。 |
| 設定に依存する | 機能 口座/ミーティングの設定に依存します |
| トランスクリプトアクセスなし | REST API または RTMS をトランスクリプトに使用 |

## 関連情報

- [AI Companionの統合の使用例](../../general/use-cases/ai-companion-integration.md) - 完全統合ガイド
- **トムス** - リアルタイムのトランスクリプトアクセスのために
- **zoom-rest-api** - 会議の開催後の要約と成績表の会談

---

<details>
<summary>原文を開く</summary>

````text
# AI Companion in Meeting SDK

Control AI Companion features in embedded Zoom meetings.

## Overview

The Meeting SDK provides `InMeetingAICompanionController` to manage AI Companion features within meetings. This allows you to check status and available features.

**Important**: The Meeting SDK is for human use cases only. It does NOT support bots or AI notetakers. For bot/automated AI processing, use **rtms**.

## Availability

| Platform | Controller Available |
|----------|---------------------|
| Web | Limited (settings-based) |
| Android | ✅ `InMeetingAICompanionController` |
| iOS | ✅ `MobileRTCAICompanionController` |
| Windows | ✅ `IMeetingAICompanionController` |
| macOS | ✅ `ZoomSDKMeetingAICompanionController` |

## AI Companion Features

| Feature | Constant | Description |
|---------|----------|-------------|
| Query | `QUERY` | Ask AI Companion questions during meeting |
| Smart Summary | `SMART_SUMMARY` | Auto-generate meeting summary |
| Smart Recording | `SMART_RECORDING` | Highlight key moments in recording |

## Android

```java
import us.zoom.sdk.*;

// Get AI Companion controller
InMeetingService inMeetingService = ZoomSDK.getInstance().getInMeetingService();
InMeetingAICompanionController aiController = inMeetingService.getInMeetingAICompanionController();

// Check if AI Companion is enabled for this meeting
boolean isEnabled = aiController.isAICompanionEnabled();
Log.d("AICompanion", "Enabled: " + isEnabled);

// Get available features
List<AICompanionFeature> features = aiController.getAvailableFeatures();
for (AICompanionFeature feature : features) {
    Log.d("AICompanion", "Feature available: " + feature.name());
}

// Check specific feature
boolean hasSummary = aiController.isFeatureAvailable(AICompanionFeature.SMART_SUMMARY);
```

### AI Companion Events (Android)

```java
// Listen for AI Companion status changes
inMeetingService.addListener(new InMeetingServiceListener() {
    @Override
    public void onAICompanionActiveChanged(boolean isActive) {
        Log.d("AICompanion", "Active state changed: " + isActive);
    }
    
    @Override
    public void onAICompanionFeaturesChanged() {
        // Re-check available features
        List<AICompanionFeature> features = aiController.getAvailableFeatures();
    }
});
```

## iOS (Swift)

```swift
import MobileRTC

// Get AI Companion controller
guard let meetingService = MobileRTC.shared().getMeetingService(),
      let aiController = meetingService.getInMeetingAICompanionController() else {
    return
}

// Check if AI Companion is enabled
let isEnabled = aiController.isAICompanionEnabled()
print("AI Companion enabled: \(isEnabled)")

// Get available features
if let features = aiController.getAvailableFeatures() as? [MobileRTCAICompanionFeature] {
    for feature in features {
        print("Feature: \(feature.rawValue)")
    }
}

// Check specific feature
let hasSummary = aiController.isFeatureAvailable(.smartSummary)
```

### AI Companion Events (iOS)

```swift
// Implement delegate
class MeetingDelegate: NSObject, MobileRTCMeetingServiceDelegate {
    func onAICompanionActiveChanged(_ isActive: Bool) {
        print("AI Companion active: \(isActive)")
    }
    
    func onAICompanionFeaturesChanged() {
        // Refresh available features
    }
}
```

## Windows (C++)

```cpp
#include "zoom_sdk.h"

// Get AI Companion controller
IMeetingService* meetingService = SDKInterfaceWrap::GetInst().GetMeetingService();
IMeetingAICompanionController* aiController = meetingService->GetMeetingAICompanionController();

// Check status
bool isEnabled = aiController->IsAICompanionEnabled();

// Get features
IList<AICompanionFeature>* features = aiController->GetAvailableFeatures();
for (int i = 0; i < features->GetCount(); i++) {
    AICompanionFeature feature = features->GetItem(i);
    // Process feature
}
```

## macOS (Objective-C)

```objc
#import <ZoomSDK/ZoomSDK.h>

// Get AI Companion controller
ZoomSDKMeetingService *meetingService = [[ZoomSDK sharedSDK] getMeetingService];
ZoomSDKMeetingAICompanionController *aiController = [meetingService getAICompanionController];

// Check status
BOOL isEnabled = [aiController isAICompanionEnabled];
NSLog(@"AI Companion enabled: %d", isEnabled);

// Get features
NSArray *features = [aiController getAvailableFeatures];
for (NSNumber *feature in features) {
    NSLog(@"Feature: %@", feature);
}
```

## Web SDK

The Web SDK doesn't expose direct AI Companion controls. AI Companion behavior is determined by:
- Account settings
- Meeting settings
- Host controls

```javascript
// AI Companion features are controlled by meeting/account settings
// The Web SDK respects these settings automatically

// You can check meeting info for AI-related settings
ZoomMtg.getCurrentMeetingInfo(function(result) {
  console.log('Meeting info:', result);
});
```

## Use Cases

### Display AI Companion Status

```java
// Android: Show UI indicator based on AI Companion status
public void updateAICompanionUI() {
    InMeetingAICompanionController aiController = getAIController();
    
    if (aiController.isAICompanionEnabled()) {
        aiIndicator.setVisibility(View.VISIBLE);
        
        if (aiController.isFeatureAvailable(AICompanionFeature.SMART_SUMMARY)) {
            summaryBadge.setVisibility(View.VISIBLE);
        }
    } else {
        aiIndicator.setVisibility(View.GONE);
    }
}
```

### Inform Users About AI Features

```swift
// iOS: Show alert about AI features
func showAICompanionInfo() {
    guard let aiController = getAIController() else { return }
    
    var features: [String] = []
    
    if aiController.isFeatureAvailable(.smartSummary) {
        features.append("Meeting Summary")
    }
    if aiController.isFeatureAvailable(.smartRecording) {
        features.append("Smart Recording")
    }
    
    if !features.isEmpty {
        let message = "AI Companion features active: \(features.joined(separator: ", "))"
        showAlert(title: "AI Companion", message: message)
    }
}
```

## Limitations

| Limitation | Notes |
|------------|-------|
| No bot support | Meeting SDK is for human use only |
| Read-only | Cannot enable/disable features via SDK |
| Settings-dependent | Features depend on account/meeting settings |
| No transcript access | Use REST API or RTMS for transcripts |

## Related

- **[AI Companion Integration Use Case](../../general/use-cases/ai-companion-integration.md)** - Full integration guide
- **rtms** - For real-time transcript access
- **zoom-rest-api** - For meeting summaries and transcripts after meeting
````

</details>
