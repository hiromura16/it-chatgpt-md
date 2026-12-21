# サービス品質監視

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/examples/service-quality.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/examples/service-quality.md`

# サービス品質監視

## 概要

会議中にビデオ、オーディオ、画面共有の品質を監視し、ネットワークの問題を検出し、不安定な条件のユーザーを通知します。 **デフォルトUI** と **カスタムUI** の両方で動作します。

---

## 関係の質 Enum

すべての品質メソッドは`ConnectionQuality`値を返します。

``````text
enum ConnectionQuality {
    Conn_Quality_Unknown,    // 未知の接続状況
    Conn_Quality_Very_Bad,   // 非常に悪い品質
    Conn_Quality_Bad,        // 貧しい品質
    Conn_Quality_Not_Good,   // 良質ではない
    Conn_Quality_Normal,     // 正常な質
    Conn_Quality_Good,       // 良質
    Conn_Quality_Excellent,  // 優秀な質
};
``````

---

## ビデオ品質

ローカルユーザーのためのビデオ接続品質を取得します。

``````text
// 送信するビデオの品質を取得する
ConnectionQuality sentQuality = meetingService->GetVideoConnQuality(true);
std::cout << "Sent video quality: " << sentQuality << std::endl;

// あなたも受け取るビデオの品質を得る
ConnectionQuality receivedQuality = meetingService->GetVideoConnQuality(false);
std::cout << "Received video quality: " << receivedQuality << std::endl;
``````

**条件:** : 少なくとも2人のユーザーは、送信/受信ビデオが必要です。

---

## 可聴周波質

ローカルユーザーのための音声接続品質を取得します。

``````text
// 音声のクオリティを手に入れよう
ConnectionQuality sentQuality = meetingService->GetAudioConnQuality(true);
std::cout << "Sent audio quality: " << sentQuality << std::endl;

// オーディオの品質を受け取ります 受信
ConnectionQuality receivedQuality = meetingService->GetAudioConnQuality(false);
std::cout << "Received audio quality: " << receivedQuality << std::endl;
``````

**条件:** : 少なくとも2人のユーザーが積極的に音声を送らなければならない。

---

## スクリーン共有の品質

ローカルユーザーのための画面共有接続品質を取得します。

``````text
// 画面共有の品質を把握する
ConnectionQuality sentQuality = meetingService->GetSharingConnQuality(true);
std::cout << "Sent share quality: " << sentQuality << std::endl;

// 画面共有の品質を把握 受信
ConnectionQuality receivedQuality = meetingService->GetSharingConnQuality(false);
std::cout << "Received share quality: " << receivedQuality << std::endl;
``````

**条件:** : 少なくとも2人のセッションで、少なくとも1つの画面を共有します。

---

## リアルタイム品質コールバック

`onUserNetworkStatusChanged` コールバックで、すべてのユーザーの品質更新(ローカルユーザーのみ)を取得:

``````text
class MeetingServiceEventListener : public IMeetingServiceEvent {
public:
    void onUserNetworkStatusChanged(
        MeetingComponentType type,    // どのようなタイプ: 音声、ビデオ、または共有
        ConnectionQuality level,       // 品質レベル
        unsigned int userId,           // どのユーザがいるか
        bool uplink                    // true=sending, false=receiving ディレクティブ
    ) override {
        const char* typeStr = "";
        switch (type) {
            case MeetingComponentType_AUDIO: typeStr = "Audio"; break;
            case MeetingComponentType_VIDEO: typeStr = "Video"; break;
            case MeetingComponentType_SHARE: typeStr = "Share"; break;
            default: typeStr = "Unknown"; break;
        }
        
        std::cout << "[QUALITY] User " << userId 
                  << " " << typeStr 
                  << " " << (uplink ? "send" : "receive")
                  << " quality: " << level << std::endl;
        
        // 質の悪い場合の警告ユーザー
        if (level <= Conn_Quality_Bad) {
            std::cout << "[WARNING] Poor " << typeStr << " quality detected!" << std::endl;
        }
    }
    
    // ... その他のIMEEtingServiceEventメソッド
};
``````

**MeetingComponentType 列挙**:
``````text
enum MeetingComponentType {
    MeetingComponentType_Def = 0,   // Default/unknown
    MeetingComponentType_AUDIO,     // オーディオコンポーネント
    MeetingComponentType_VIDEO,     // ビデオコンポーネント
    MeetingComponentType_SHARE,     // スクリーンシェアコンポーネント
};
``````

---

## 詳細な統計情報

詳細な統計情報(遅延、パケットロスなど)を`ISettingService`から入手してください。

``````text
// 設定サービス
ISettingService* settingService = nullptr;
CreateSettingService(&settingService);

if (settingService) {
    IStatisticSettingContext* statsSettings = settingService->GetStatisticSettings();
    
    if (statsSettings) {
        // ビデオ統計
        ASVSessionStatisticInfo videoInfo;
        statsSettings->QueryVideoStatisticInfo(videoInfo);
        std::cout << "Video latency: " << videoInfo.latency << "ms" << std::endl;
        std::cout << "Video packet loss: " << videoInfo.packetLossAvg << "%" << std::endl;
        
        // 音声統計
        ASVSessionStatisticInfo audioInfo;
        statsSettings->QueryAudioStatisticInfo(audioInfo);
        std::cout << "Audio latency: " << audioInfo.latency << "ms" << std::endl;
        
        // 統計情報を共有する
        ASVSessionStatisticInfo shareInfo;
        statsSettings->QueryShareStatisticInfo(shareInfo);
        std::cout << "Share latency: " << shareInfo.latency << "ms" << std::endl;
    }
}
``````

---

## 完全な例: 質のモニター

``````text
class QualityMonitor : public IMeetingServiceEvent {
public:
    QualityMonitor(IMeetingService* meetingService) 
        : m_meetingService(meetingService) {}
    
    void CheckQuality() {
        // ビデオ品質をチェック
        ConnectionQuality videoSend = m_meetingService->GetVideoConnQuality(true);
        ConnectionQuality videoRecv = m_meetingService->GetVideoConnQuality(false);
        
        // オーディオ品質をチェック
        ConnectionQuality audioSend = m_meetingService->GetAudioConnQuality(true);
        ConnectionQuality audioRecv = m_meetingService->GetAudioConnQuality(false);
        
        // 現在のステータスをログに記録する
        std::cout << "=== Connection Quality ===" << std::endl;
        std::cout << "Video: Send=" << QualityToString(videoSend) 
                  << ", Recv=" << QualityToString(videoRecv) << std::endl;
        std::cout << "Audio: Send=" << QualityToString(audioSend) 
                  << ", Recv=" << QualityToString(audioRecv) << std::endl;
        
        // どんな品質が悪いか警告
        if (videoSend <= Conn_Quality_Bad || videoRecv <= Conn_Quality_Bad) {
            std::cout << "[!] Video quality issues detected" << std::endl;
        }
        if (audioSend <= Conn_Quality_Bad || audioRecv <= Conn_Quality_Bad) {
            std::cout << "[!] Audio quality issues detected" << std::endl;
        }
    }
    
    // リアルタイムコールバック
    void onUserNetworkStatusChanged(
        MeetingComponentType type,
        ConnectionQuality level,
        unsigned int userId,
        bool uplink
    ) override {
        if (level <= Conn_Quality_Bad) {
            std::cout << "[ALERT] Poor network quality for user " << userId << std::endl;
            // UI通知をトリガーできます。
        }
    }
    
private:
    IMeetingService* m_meetingService;
    
    const char* QualityToString(ConnectionQuality q) {
        switch (q) {
            case Conn_Quality_Unknown:   return "Unknown";
            case Conn_Quality_Very_Bad:  return "Very Bad";
            case Conn_Quality_Bad:       return "Bad";
            case Conn_Quality_Not_Good:  return "Not Good";
            case Conn_Quality_Normal:    return "Normal";
            case Conn_Quality_Good:      return "Good";
            case Conn_Quality_Excellent: return "Excellent";
            default: return "Unknown";
        }
    }
    
    // ... 必要な他のimeetingServiceEventメソッドを実装する
};
``````

---

## 利用例

1. **ユーザ通知** : 接続品質が低下したときにユーザーに警告
2. **適応性のある品質** : 品質が悪いときに自動的にビデオ解像度を下げる
3. **デバッグ** : トラブルシューティングのためのログ品質メトリック
4. **分析** : 分析のための品質メトリックの追跡
5. **ボット健康モニタリング** : 処理の前にボットが安定した接続を持っていることを確認してください

---

## 関連文書

- [よくある問題](../troubleshooting/common-issues.md) - ネットワークエラーコード
- [未加工ビデオ捕獲](raw-video-capture.md) - ビデオ品質はフレームレートに影響します
- [インターフェイス方法](../references/interface-methods.md) - IMeetingServiceEvent メソッド

---

**更新履歴** : Zoomウィンドウ会議SDK v6.7.2.26830に基づく

---

<details>
<summary>原文を開く</summary>

````text
# Service Quality Monitoring

## Overview

Monitor video, audio, and screen sharing quality during meetings to detect network issues and notify users of unstable conditions. Works with both **Default UI** and **Custom UI**.

---

## Connection Quality Enum

All quality methods return a `ConnectionQuality` value:

```cpp
enum ConnectionQuality {
    Conn_Quality_Unknown,    // Unknown connection status
    Conn_Quality_Very_Bad,   // Very poor quality
    Conn_Quality_Bad,        // Poor quality
    Conn_Quality_Not_Good,   // Not good quality
    Conn_Quality_Normal,     // Normal quality
    Conn_Quality_Good,       // Good quality
    Conn_Quality_Excellent,  // Excellent quality
};
```

---

## Video Quality

Get video connection quality for the local user:

```cpp
// Get quality of video YOU ARE SENDING
ConnectionQuality sentQuality = meetingService->GetVideoConnQuality(true);
std::cout << "Sent video quality: " << sentQuality << std::endl;

// Get quality of video YOU ARE RECEIVING
ConnectionQuality receivedQuality = meetingService->GetVideoConnQuality(false);
std::cout << "Received video quality: " << receivedQuality << std::endl;
```

**Requirements**: At least 2 users must be sending/receiving video.

---

## Audio Quality

Get audio connection quality for the local user:

```cpp
// Get quality of audio YOU ARE SENDING
ConnectionQuality sentQuality = meetingService->GetAudioConnQuality(true);
std::cout << "Sent audio quality: " << sentQuality << std::endl;

// Get quality of audio YOU ARE RECEIVING
ConnectionQuality receivedQuality = meetingService->GetAudioConnQuality(false);
std::cout << "Received audio quality: " << receivedQuality << std::endl;
```

**Requirements**: At least 2 users must be actively sending audio.

---

## Screen Share Quality

Get screen sharing connection quality for the local user:

```cpp
// Get quality of screen share YOU ARE SENDING
ConnectionQuality sentQuality = meetingService->GetSharingConnQuality(true);
std::cout << "Sent share quality: " << sentQuality << std::endl;

// Get quality of screen share YOU ARE RECEIVING
ConnectionQuality receivedQuality = meetingService->GetSharingConnQuality(false);
std::cout << "Received share quality: " << receivedQuality << std::endl;
```

**Requirements**: At least 2 users in session, with at least one sharing their screen.

---

## Real-Time Quality Callback

Get quality updates for ALL users (not just local user) via the `onUserNetworkStatusChanged` callback:

```cpp
class MeetingServiceEventListener : public IMeetingServiceEvent {
public:
    void onUserNetworkStatusChanged(
        MeetingComponentType type,    // What type: audio, video, or share
        ConnectionQuality level,       // Quality level
        unsigned int userId,           // Which user
        bool uplink                    // true=sending, false=receiving
    ) override {
        const char* typeStr = "";
        switch (type) {
            case MeetingComponentType_AUDIO: typeStr = "Audio"; break;
            case MeetingComponentType_VIDEO: typeStr = "Video"; break;
            case MeetingComponentType_SHARE: typeStr = "Share"; break;
            default: typeStr = "Unknown"; break;
        }
        
        std::cout << "[QUALITY] User " << userId 
                  << " " << typeStr 
                  << " " << (uplink ? "send" : "receive")
                  << " quality: " << level << std::endl;
        
        // Alert user if quality is poor
        if (level <= Conn_Quality_Bad) {
            std::cout << "[WARNING] Poor " << typeStr << " quality detected!" << std::endl;
        }
    }
    
    // ... other IMeetingServiceEvent methods
};
```

**MeetingComponentType enum**:
```cpp
enum MeetingComponentType {
    MeetingComponentType_Def = 0,   // Default/unknown
    MeetingComponentType_AUDIO,     // Audio component
    MeetingComponentType_VIDEO,     // Video component
    MeetingComponentType_SHARE,     // Screen share component
};
```

---

## Detailed Statistics

Get detailed statistics (latency, packet loss, etc.) via `ISettingService`:

```cpp
// Get setting service
ISettingService* settingService = nullptr;
CreateSettingService(&settingService);

if (settingService) {
    IStatisticSettingContext* statsSettings = settingService->GetStatisticSettings();
    
    if (statsSettings) {
        // Video statistics
        ASVSessionStatisticInfo videoInfo;
        statsSettings->QueryVideoStatisticInfo(videoInfo);
        std::cout << "Video latency: " << videoInfo.latency << "ms" << std::endl;
        std::cout << "Video packet loss: " << videoInfo.packetLossAvg << "%" << std::endl;
        
        // Audio statistics
        ASVSessionStatisticInfo audioInfo;
        statsSettings->QueryAudioStatisticInfo(audioInfo);
        std::cout << "Audio latency: " << audioInfo.latency << "ms" << std::endl;
        
        // Share statistics
        ASVSessionStatisticInfo shareInfo;
        statsSettings->QueryShareStatisticInfo(shareInfo);
        std::cout << "Share latency: " << shareInfo.latency << "ms" << std::endl;
    }
}
```

---

## Complete Example: Quality Monitor

```cpp
class QualityMonitor : public IMeetingServiceEvent {
public:
    QualityMonitor(IMeetingService* meetingService) 
        : m_meetingService(meetingService) {}
    
    void CheckQuality() {
        // Check video quality
        ConnectionQuality videoSend = m_meetingService->GetVideoConnQuality(true);
        ConnectionQuality videoRecv = m_meetingService->GetVideoConnQuality(false);
        
        // Check audio quality
        ConnectionQuality audioSend = m_meetingService->GetAudioConnQuality(true);
        ConnectionQuality audioRecv = m_meetingService->GetAudioConnQuality(false);
        
        // Log current status
        std::cout << "=== Connection Quality ===" << std::endl;
        std::cout << "Video: Send=" << QualityToString(videoSend) 
                  << ", Recv=" << QualityToString(videoRecv) << std::endl;
        std::cout << "Audio: Send=" << QualityToString(audioSend) 
                  << ", Recv=" << QualityToString(audioRecv) << std::endl;
        
        // Warn if any quality is poor
        if (videoSend <= Conn_Quality_Bad || videoRecv <= Conn_Quality_Bad) {
            std::cout << "[!] Video quality issues detected" << std::endl;
        }
        if (audioSend <= Conn_Quality_Bad || audioRecv <= Conn_Quality_Bad) {
            std::cout << "[!] Audio quality issues detected" << std::endl;
        }
    }
    
    // Real-time callback
    void onUserNetworkStatusChanged(
        MeetingComponentType type,
        ConnectionQuality level,
        unsigned int userId,
        bool uplink
    ) override {
        if (level <= Conn_Quality_Bad) {
            std::cout << "[ALERT] Poor network quality for user " << userId << std::endl;
            // Could trigger UI notification here
        }
    }
    
private:
    IMeetingService* m_meetingService;
    
    const char* QualityToString(ConnectionQuality q) {
        switch (q) {
            case Conn_Quality_Unknown:   return "Unknown";
            case Conn_Quality_Very_Bad:  return "Very Bad";
            case Conn_Quality_Bad:       return "Bad";
            case Conn_Quality_Not_Good:  return "Not Good";
            case Conn_Quality_Normal:    return "Normal";
            case Conn_Quality_Good:      return "Good";
            case Conn_Quality_Excellent: return "Excellent";
            default: return "Unknown";
        }
    }
    
    // ... implement other required IMeetingServiceEvent methods
};
```

---

## Use Cases

1. **User Notifications**: Alert users when their connection quality drops
2. **Adaptive Quality**: Automatically lower video resolution when quality is poor
3. **Debugging**: Log quality metrics for troubleshooting
4. **Analytics**: Track meeting quality metrics for analysis
5. **Bot Health Monitoring**: Ensure bot has stable connection before processing

---

## Related Documentation

- [Common Issues](../troubleshooting/common-issues.md) - Network error codes
- [Raw Video Capture](raw-video-capture.md) - Video quality affects frame rate
- [Interface Methods](../references/interface-methods.md) - IMeetingServiceEvent methods

---

**Last Updated**: Based on Zoom Windows Meeting SDK v6.7.2.26830
````

</details>
