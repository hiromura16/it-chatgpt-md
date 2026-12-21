# 会議ボット

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/meeting-bots.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/meeting-bots.md`

# 会議ボット

Zoom会議に参加したボットをAI、転写、自動化に組み込む。

## 概要

ミーティングボットは、録画、転写、リアルタイムAI処理、自動インタラクションなどのタスクを実行する参加者としてZoom会議に参加するヘッドレスなアプリケーションです。

## 必要なスキル

- **meeting-sdk/linux** - 可視ボットは、フロー、生の録音、および生のメディアアクセスに参加します
- **zoom-rest-api** - 会議のルックアップとOBF/ZAK検索、オプションクラウド録画設定
- **zoom-webhooks** - 会議後にZoom管理クラウド録画のダウンロードが必要な場合は、オプション
- **zoom-rtms** - 可視的な参加者ボットではなく、見えないメディアアクセスを必要とする場合の代替

## 建築設計

``````text
会議ボットアーキテクチャ:
┌─────────────────┐     ┌─────────────────┐
│ Zoom会議 │──▶ │ ボット(Linux) │
│ │ │ 会議SDK │
│ ◀──│ - 生の音声 │
─── ─ 生の動画 │
                        └────────┬────────┘
                                 │
                        ┌────────▼────────┐
                        │ AIパイプライン │
                        │ - 翻訳 │
                        │ - 分析 │
                        └─────────────────┘
``````

## プラットフォーム

| プラットフォーム | 推奨 |
|----------|-------------|
| リリース | はい - ヘッドレス、サーバー側 |
| ウィンドウズ | 定番ではなく、 |
| macOS | 定番ではなく、 |

## 主な機能

- 会議プログラムに参加
- 生のオーディオ/ビデオデータにアクセス
- 生の録音を明示的に開始し、停止して下さい
- リアルタイムの転写
- AI処理(感度・要約)

## 自動結合+録音パターン

ユーザーがミーティングに参加して記録するボットを尋ねるときに、このチェーンを使用します。

``````text
zoom-rest-api
  -> ミーティングメタデータの取得
  -> ミントOBF/ZAKトークン
meeting-sdk/linux
  → 可視参加者として参加
  -> StartRawRecording() の検索結果
  -> 購読するオーディオ/ビデオの委任
  -> PCM/YUV を書いて、下流パイプラインに送る
任意Zoomアウトのwebhooks +ZoomレスAPI
  -> 録画を受信します。完了
  -> Zoom管理クラウド録画アセットのダウンロード
``````

### 未加工録音制御

``````text
void onMeetingStatusChanged(MeetingStatus status, int iResult) {
    if (status != MEETING_STATUS_INMEETING) return;

    auto* recordCtrl = m_meetingService->GetMeetingRecordingController();
    if (!recordCtrl) {
        throw std::runtime_error("recording_controller_unavailable");
    }

    if (recordCtrl->CanStartRawRecording() != SDKERR_SUCCESS) {
        throw std::runtime_error("raw_recording_not_permitted");
    }

    SDKError err = recordCtrl->StartRawRecording();
    if (err != SDKERR_SUCCESS) {
        throw std::runtime_error("start_raw_recording_failed");
    }

    GetAudioRawdataHelper()->subscribe(new AudioRawDataDelegate(), true);

    IZoomSDKRenderer* renderer = nullptr;
    createRenderer(&renderer, new VideoRawDataDelegate());
    renderer->setRawDataResolution(ZoomSDKResolution_720P);
    renderer->subscribe(activeSpeakerUserId, RAW_DATA_TYPE_VIDEO);
}
``````

### 適切な録音出力を選択します。

| 条件 | 正しいパス |
|-------------|--------------|
| 音声/ビデオファイルまたはリアルタイムのAI処理 | 会議SDK Linuxの原生記録 |
| Zoomホストされた MP4/M4A/transcript ミーティング終了後のファイル | クラウド録画設定 + webhooks + REST API を録画 |

`StartRawRecording()` 生媒体フローを有効にします。それ自体で完成したMP4を作成していません。あなたはまだ、あなたのパイプラインでPCM / YUVを持続するか、または後処理する必要があります。

## ボット実装パターン

### 1. ボット認証フロー

``````text
// ステップ1:SDK認証用のJWTを生成する
void generateJWT(const string& key, const string& secret) {
    auto iat = chrono::system_clock::now();
    auto exp = iat + chrono::hours{24};
    
    m_jwt = jwt::create()
        .set_type("JWT")
        .set_issued_at(iat)
        .set_expires_at(exp)
        .set_payload_claim("appKey", claim(key))
        .set_payload_claim("tokenExp", claim(exp))
        .sign(algorithm::hs256{secret});
}

// ステップ2:SDK認証
AuthContext ctx;
ctx.jwt_token = m_jwt;
m_authService->SDKAuth(ctx);
// onAuthenticationReturnコールバックを待ちます
``````

### 2. 会議をボットとして参加

``````text
JoinParam joinParam;
joinParam.userType = SDK_UT_WITHOUT_LOGIN;
JoinParam4WithoutLogin& param = joinParam.param.withoutloginuserJoin;
param.meetingNumber = meetingNumber;
param.userName = "My Transcription Bot";  // ディスプレイ名
param.psw = password;
param.isVideoOff = true;   // ボットは、通常ビデオを必要としません
param.isAudioOff = false;  // トランスクリプション用のオーディオが必要

// 独自の会議のために: ZAKトークンを使用する
param.userZAK = zakToken;

// 外部会議(2026)の場合:OBFトークンを使用する
param.onBehalfToken = obfToken;

err = m_meetingService->Join(joinParam);
``````

**トークン要件:**

| 会議の種類 | 必要なトークン |
|--------------|-----------------|
| 会議の開催 | ジェイ・ヴ・ザック |
| 外部会議(前期2月2026) | JWTのみ |
| 外部会議(2026)年2月以降 | JWT + OBF(日本語) |

### 3. オーディオストリームをキャプチャする

``````text
class AudioRawDataDelegate : public IZoomSDKAudioRawDataDelegate {
public:
    void onMixedAudioRawDataReceived(AudioRawData *data) override {
        // 参加者全員に混在するオーディオ
        // フォーマット: 16ビット PCM、16kHzまたは32kHzのモノラル
        
        // トランスクリプションサービスへの送信
        transcriptionService.process(
            data->GetBuffer(), 
            data->GetBufferLen(),
            data->GetSampleRate()
        );
    }
    
    void onOneWayAudioRawDataReceived(AudioRawData* data, uint32_t node_id) override {
        // 個々の参加者のオーディオ - スピーカー識別に役立ちます
        speakerIdentifier.process(node_id, data);
    }
};

// ミーティングに参加した後の購読
auto* pRawDataHelper = GetAudioRawdataHelper();
pRawDataHelper->subscribe(new AudioRawDataDelegate());
``````

### 4. ビデオ フレームを処理すること

``````text
class VideoRawDataDelegate : public IZoomSDKRendererDelegate {
public:
    void onRawDataFrameReceived(YUVRawDataI420 *data) override {
        // フォーマット: I420 (YUV 4:2:0) - 連続した平面データ
        int width = data->GetStreamWidth();
        int height = data->GetStreamHeight();
        
        // オプション1:後で処理するために未加工YUVを救いて下さい
        yuvFile.write(data->GetYBuffer(), width * height);
        yuvFile.write(data->GetUBuffer(), (width/2) * (height/2));
        yuvFile.write(data->GetVBuffer(), (width/2) * (height/2));
        
        // オプション2: リアルタイム処理のためのOpenCVに変換
        // (平面を連続したバッファにコピーする必要がまず)
    }
};

// 特定のユーザーのビデオに購読する
auto* pVideoHelper = GetRawdataRendererHelper();
pVideoHelper->setRawDataResolution(ZoomSDKResolution_720P);
pVideoHelper->subscribe(userId, RAW_DATA_TYPE_VIDEO, new VideoRawDataDelegate());
``````

### 5. 参加イベントの取扱い

``````text
class MeetingParticipantsDelegate : public IMeetingParticipantsCtrlEvent {
public:
    void onUserJoin(IList<unsigned int>* lstUserID, const wchar_t* strUserList) override {
        // 参加人数
        for (int i = 0; i < lstUserID->GetCount(); i++) {
            unsigned int userId = lstUserID->GetItem(i);
            auto userInfo = m_participantsCtrl->GetUserByUserID(userId);
            log("User joined: " + userInfo->GetUserName());
            
            // 必要に応じてビデオを購読
            subscribeToUserVideo(userId);
        }
    }
    
    void onUserLeft(IList<unsigned int>* lstUserID, const wchar_t* strUserList) override {
        // 参加者の左
    }
    
    void onHostChangeNotification(unsigned int userId) override {
        // ホスト変更
    }
};
``````

### 6. 優雅な切断

``````text
void Bot::leaveMeeting() {
    // 生データサブスクリプションを停止する
    GetAudioRawdataHelper()->unSubscribe();
    
    // アクティブになら録画を停止する
    auto recCtl = m_meetingService->GetMeetingRecordingController();
    recCtl->StopRawRecording();
    
    // 会議を休止する
    m_meetingService->Leave(LEAVE_MEETING);
    
    // オンメットStatusChanged( MEETING_STATUS_ENDED) を待ってください。
}

// 予期しない切断を処理する
void onMeetingStatusChanged(MeetingStatus status, int iResult) {
    if (status == MEETING_STATUS_ENDED || status == MEETING_STATUS_FAILED) {
        cleanup();
        // オプションで再接続
        if (shouldReconnect) {
            scheduleReconnect();
        }
    }
}
``````

## スケールの検討

| 検討事例 | おすすめ商品 |
|---------------|----------------|
| **会議ごとのボット** | ミーティングごとの1ボットインスタンス(SDK制限) |
| **コンテナの展開** | ボットごとの1ポッドでKubernetesを使う |
| **資源配分** | 2-4 GBのRAM、ボットごとの1-2 CPUの中心 |
| **キューイング管理** | ボット割込み用のメッセージキュー(Redis, RabbitMQ)を使う |
| **健康監視** | ボットインスタンスのハートビートチェックを実装 |

## Bots の SDK とビデオ SDK のミーティング

| ビジョン | 会議SDK | 映像SDK |
|--------|-------------|-----------|
| 参加する | Zoom会議 | ビデオSDKセッション |
| 仕様 | 会議の全機能 | コアビデオ機能 |
| ユースケース | 会議ボット、録音 | カスタムビデオアプリ、テレヘルス |

**ミーティングSDKの選択** 対象:既存のZoom会議に参加し、ボットを転写
**ビデオSDKの選択** 対象: 制御するカスタムビデオセッション、BYOS録画

## プラットフォームガイド

### ミーティングSDK(Linux) - Botsの推奨
- [SDK Linuxの会議 - クイックスタート](../../meeting-sdk/linux/linux.md) - セットアップガイドの完全化
- [高レベルボットシナリオ](../../meeting-sdk/linux/concepts/high-level-scenarios.md) - 生産建築
- [弾力性のあるボットパターン](../../meeting-sdk/linux/meeting-sdk-bot.md) - 論理、OBFトークンを再試行する
- [Linuxプラットフォームのリファレンス](../../meeting-sdk/linux/references/linux-reference.md) - 依存関係、ドッカー、トラブルシューティング

### 特定の使用場合
- [トランスクリプションボット(Linux)](transcription-bot-linux.md) - 段階的に転写したボットガイド
- [AIの統合](ai-integration.md) - AIによる会議解析
- [リアルタイムメディアストリーム](real-time-media-streams.md) - RTMS 代替 (見えないボット)

## 参考資料

- **SDK Linux ドキュメントのミーティング**: https://developers.zoom.us/docs/meeting-sdk/linux/
- **SDK Linux API のミーティング**: https://marketplacefront.zoom.us/sdk/meeting/linux/
- **ヘッドレスサンプル(モダン)**: https://github.com/zoom/meetingsdk-headless-linux-sample
- **未加工録音のサンプル(伝統)**: https://github.com/zoom/meetingsdk-linux-raw-recording-sample
- **RTMS(代替)**: https://developers.zoom.us/docs/rtms/

---

<details>
<summary>原文を開く</summary>

````text
# Meeting Bots

Build bots that join Zoom meetings for AI, transcription, and automation.

## Overview

Meeting bots are headless applications that join Zoom meetings as participants to perform tasks like recording, transcription, real-time AI processing, or automated interactions.

## Skills Needed

- **meeting-sdk/linux** - Visible bot join flow, raw recording, and raw media access
- **zoom-rest-api** - Meeting lookup plus OBF/ZAK retrieval, optional cloud-recording settings
- **zoom-webhooks** - Optional if you want Zoom-managed cloud recording download after the meeting
- **zoom-rtms** - Alternative when you need invisible media access instead of a visible participant bot

## Architecture

```
Meeting Bot Architecture:
┌─────────────────┐     ┌─────────────────┐
│   Zoom Meeting  │────▶│  Bot (Linux)    │
│                 │     │  - Meeting SDK  │
│                 │◀────│  - Raw audio    │
└─────────────────┘     │  - Raw video    │
                        └────────┬────────┘
                                 │
                        ┌────────▼────────┐
                        │  AI Pipeline    │
                        │  - Transcription│
                        │  - Analysis     │
                        └─────────────────┘
```

## Platform

| Platform | Recommended |
|----------|-------------|
| Linux | Yes - headless, server-side |
| Windows | Possible but not typical |
| macOS | Possible but not typical |

## Key Features

- Join meetings programmatically
- Access raw audio/video data
- Start and stop raw recording explicitly
- Real-time transcription
- AI processing (sentiment, summarization)

## Automatic Join + Recording Pattern

Use this chain when the user asks for a bot that automatically joins and records a meeting:

```text
zoom-rest-api
  -> fetch meeting metadata
  -> mint OBF/ZAK token
meeting-sdk/linux
  -> join as visible participant
  -> StartRawRecording()
  -> subscribe audio/video delegates
  -> write PCM/YUV or send to downstream pipeline
optional zoom-webhooks + zoom-rest-api
  -> receive recording.completed
  -> download Zoom-managed cloud recording assets
```

### Raw Recording Control

```cpp
void onMeetingStatusChanged(MeetingStatus status, int iResult) {
    if (status != MEETING_STATUS_INMEETING) return;

    auto* recordCtrl = m_meetingService->GetMeetingRecordingController();
    if (!recordCtrl) {
        throw std::runtime_error("recording_controller_unavailable");
    }

    if (recordCtrl->CanStartRawRecording() != SDKERR_SUCCESS) {
        throw std::runtime_error("raw_recording_not_permitted");
    }

    SDKError err = recordCtrl->StartRawRecording();
    if (err != SDKERR_SUCCESS) {
        throw std::runtime_error("start_raw_recording_failed");
    }

    GetAudioRawdataHelper()->subscribe(new AudioRawDataDelegate(), true);

    IZoomSDKRenderer* renderer = nullptr;
    createRenderer(&renderer, new VideoRawDataDelegate());
    renderer->setRawDataResolution(ZoomSDKResolution_720P);
    renderer->subscribe(activeSpeakerUserId, RAW_DATA_TYPE_VIDEO);
}
```

### Choose the Right Recording Output

| Requirement | Correct path |
|-------------|--------------|
| Bot-owned audio/video files or real-time AI processing | Meeting SDK Linux raw recording |
| Zoom-hosted MP4/M4A/transcript files after meeting end | Cloud recording settings + webhooks + recordings REST API |

`StartRawRecording()` enables raw media flow. It does not create a finished MP4 by itself. You still need to persist PCM/YUV or post-process it with your own pipeline.

## Bot Implementation Patterns

### 1. Bot Authentication Flow

```cpp
// Step 1: Generate JWT for SDK authentication
void generateJWT(const string& key, const string& secret) {
    auto iat = chrono::system_clock::now();
    auto exp = iat + chrono::hours{24};
    
    m_jwt = jwt::create()
        .set_type("JWT")
        .set_issued_at(iat)
        .set_expires_at(exp)
        .set_payload_claim("appKey", claim(key))
        .set_payload_claim("tokenExp", claim(exp))
        .sign(algorithm::hs256{secret});
}

// Step 2: Authenticate SDK
AuthContext ctx;
ctx.jwt_token = m_jwt;
m_authService->SDKAuth(ctx);
// Wait for onAuthenticationReturn callback
```

### 2. Joining a Meeting as a Bot

```cpp
JoinParam joinParam;
joinParam.userType = SDK_UT_WITHOUT_LOGIN;
JoinParam4WithoutLogin& param = joinParam.param.withoutloginuserJoin;
param.meetingNumber = meetingNumber;
param.userName = "My Transcription Bot";  // Display name
param.psw = password;
param.isVideoOff = true;   // Bots typically don't need video
param.isAudioOff = false;  // Need audio for transcription

// For own meetings: Use ZAK token
param.userZAK = zakToken;

// For external meetings (after Feb 2026): Use OBF token
param.onBehalfToken = obfToken;

err = m_meetingService->Join(joinParam);
```

**Token Requirements:**

| Meeting Type | Required Tokens |
|--------------|-----------------|
| Your own meetings | JWT + ZAK |
| External meetings (before Feb 2026) | JWT only |
| External meetings (after Feb 2026) | JWT + OBF |

### 3. Capturing Audio Streams

```cpp
class AudioRawDataDelegate : public IZoomSDKAudioRawDataDelegate {
public:
    void onMixedAudioRawDataReceived(AudioRawData *data) override {
        // Mixed audio from all participants
        // Format: 16-bit PCM, 16kHz or 32kHz, mono
        
        // Send to transcription service
        transcriptionService.process(
            data->GetBuffer(), 
            data->GetBufferLen(),
            data->GetSampleRate()
        );
    }
    
    void onOneWayAudioRawDataReceived(AudioRawData* data, uint32_t node_id) override {
        // Individual participant audio - useful for speaker identification
        speakerIdentifier.process(node_id, data);
    }
};

// Subscribe after joining meeting
auto* pRawDataHelper = GetAudioRawdataHelper();
pRawDataHelper->subscribe(new AudioRawDataDelegate());
```

### 4. Processing Video Frames

```cpp
class VideoRawDataDelegate : public IZoomSDKRendererDelegate {
public:
    void onRawDataFrameReceived(YUVRawDataI420 *data) override {
        // Format: I420 (YUV 4:2:0) - contiguous planar data
        int width = data->GetStreamWidth();
        int height = data->GetStreamHeight();
        
        // Option 1: Save raw YUV for later processing
        yuvFile.write(data->GetYBuffer(), width * height);
        yuvFile.write(data->GetUBuffer(), (width/2) * (height/2));
        yuvFile.write(data->GetVBuffer(), (width/2) * (height/2));
        
        // Option 2: Convert to OpenCV for real-time processing
        // (requires copying planes into contiguous buffer first)
    }
};

// Subscribe to specific user's video
auto* pVideoHelper = GetRawdataRendererHelper();
pVideoHelper->setRawDataResolution(ZoomSDKResolution_720P);
pVideoHelper->subscribe(userId, RAW_DATA_TYPE_VIDEO, new VideoRawDataDelegate());
```

### 5. Handling Participant Events

```cpp
class MeetingParticipantsDelegate : public IMeetingParticipantsCtrlEvent {
public:
    void onUserJoin(IList<unsigned int>* lstUserID, const wchar_t* strUserList) override {
        // New participants joined
        for (int i = 0; i < lstUserID->GetCount(); i++) {
            unsigned int userId = lstUserID->GetItem(i);
            auto userInfo = m_participantsCtrl->GetUserByUserID(userId);
            log("User joined: " + userInfo->GetUserName());
            
            // Subscribe to their video if needed
            subscribeToUserVideo(userId);
        }
    }
    
    void onUserLeft(IList<unsigned int>* lstUserID, const wchar_t* strUserList) override {
        // Participants left
    }
    
    void onHostChangeNotification(unsigned int userId) override {
        // Host changed
    }
};
```

### 6. Graceful Disconnection

```cpp
void Bot::leaveMeeting() {
    // Stop raw data subscriptions
    GetAudioRawdataHelper()->unSubscribe();
    
    // Stop recording if active
    auto recCtl = m_meetingService->GetMeetingRecordingController();
    recCtl->StopRawRecording();
    
    // Leave meeting
    m_meetingService->Leave(LEAVE_MEETING);
    
    // Wait for onMeetingStatusChanged(MEETING_STATUS_ENDED)
}

// Handle unexpected disconnection
void onMeetingStatusChanged(MeetingStatus status, int iResult) {
    if (status == MEETING_STATUS_ENDED || status == MEETING_STATUS_FAILED) {
        cleanup();
        // Optionally reconnect
        if (shouldReconnect) {
            scheduleReconnect();
        }
    }
}
```

## Scaling Considerations

| Consideration | Recommendation |
|---------------|----------------|
| **Bot per meeting** | 1 bot instance per meeting (SDK limitation) |
| **Container deployment** | Use Kubernetes with 1 pod per bot |
| **Resource allocation** | 2-4 GB RAM, 1-2 CPU cores per bot |
| **Queue management** | Use message queue (Redis, RabbitMQ) for bot assignments |
| **Health monitoring** | Implement heartbeat checks for bot instances |

## Meeting SDK vs Video SDK for Bots

| Aspect | Meeting SDK | Video SDK |
|--------|-------------|-----------|
| Joins | Zoom meetings | Video SDK sessions |
| Features | Full meeting features | Core video features |
| Use case | Meeting bots, recording | Custom video apps, telehealth |

**Choose Meeting SDK** for: Joining existing Zoom meetings, transcription bots
**Choose Video SDK** for: Custom video sessions you control, BYOS recording

## Detailed Platform Guides

### Meeting SDK (Linux) - Recommended for Bots
- **[Meeting SDK Linux - Quick Start](../../meeting-sdk/linux/linux.md)** - Complete setup guide
- **[High-Level Bot Scenarios](../../meeting-sdk/linux/concepts/high-level-scenarios.md)** - Production architectures
- **[Resilient Bot Pattern](../../meeting-sdk/linux/meeting-sdk-bot.md)** - Retry logic, OBF tokens
- **[Linux Platform Reference](../../meeting-sdk/linux/references/linux-reference.md)** - Dependencies, Docker, troubleshooting

### Specific Use Cases
- **[Transcription Bot (Linux)](transcription-bot-linux.md)** - Step-by-step transcription bot guide
- **[AI Integration](ai-integration.md)** - AI-powered meeting analysis
- **[Real-time Media Streams](real-time-media-streams.md)** - RTMS alternative (invisible bots)

## Resources

- **Meeting SDK Linux Docs**: https://developers.zoom.us/docs/meeting-sdk/linux/
- **Meeting SDK Linux API**: https://marketplacefront.zoom.us/sdk/meeting/linux/
- **Headless Sample (Modern)**: https://github.com/zoom/meetingsdk-headless-linux-sample
- **Raw Recording Sample (Traditional)**: https://github.com/zoom/meetingsdk-linux-raw-recording-sample
- **RTMS (Alternative)**: https://developers.zoom.us/docs/rtms/
````

</details>
