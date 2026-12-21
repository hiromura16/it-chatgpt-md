# 会議SDK Linux用の高レベルシナリオ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/linux/concepts/high-level-scenarios.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/linux/concepts/high-level-scenarios.md`

# 会議SDK Linux用の高レベルシナリオ

一般的なボットアーキテクチャとパターンをSDKバージョン間で安定状態に保つためのガイドです。APIの変更を処理する柔軟なアプローチで説明します。

## シナリオ1: トランスクリプションボット

**ゴール** : リアルタイムで会話をトランジストするミーティングに参加

### 建築設計

``````text
┌─────────────┐    ┌──────────────┐    ┌─────────────────┐    ┌──────────────┐
│ │ │ ─ │ │ │ ─── │ 音声ストリーム │ │ │ │ │ 翻訳 │
│ スタート │ │ 参加 + Auth │ │ │ (PCM 32kHz) │ │ サービス │
└─────────────┘    └──────────────┘    └─────────────────┘    └──────────────┘
                           │                      │                     │
                           ▼                      ▼                     ▼
                   ┌──────────────┐    ┌─────────────────┐    ┌──────────────┐
                   │ スタートルー │ │ 店舗情報 │
                   │ 記録 │ │ │
                   └──────────────┘    └─────────────────┘    └──────────────┘
``````

### コアパターン(Version-Flexible)

``````text
// STEP1: 初期化(バージョン全体で安定)
InitParam init_params;
init_params.strWebDomain = "https://zoom.us";
init_params.enableLogByDefault = true;
init_params.rawdataOpts.audioRawDataMemoryMode = ZoomSDKRawDataMemoryModeHeap;
InitSDK(init_params);

// STEP2:認証(JWTトークン - 安定)
AuthContext auth_ctx;
auth_ctx.jwt_token = getJWTToken();  // SDK の認証情報から生成
CreateAuthService(&auth_service);
auth_service->SDKAuth(auth_ctx);

// STEP3: ミーティングに参加(柔軟で、フィールド名を正確にSDKバージョンをチェック)
JoinParam join_param;
join_param.userType = SDK_UT_WITHOUT_LOGIN;
auto& params = join_param.param.withoutloginuserJoin;
params.meetingNumber = meeting_number;
params.userName = "Transcription Bot";
params.psw = meeting_password;

// バージョン・柔軟:SDKバージョンに存在するフィールドがないかチェック
// params.app_privilege_token = obf_token;  // v5.15+
// params.onBehalfToken = obf_token ; // 一部のバージョン
// params.userZAK = zak_token ; // 代替

meeting_service->Join(join_param);

// STEP4: onMeetingStatusChangedコールバックで
if (status == MEETING_STATUS_INMEETING) {
    // 記録コントローラー(パターン安定)を手に入れよう
    auto* record_ctrl = meeting_service->GetMeetingRecordingController();
    
    // 生記録開始(生データアクセスを有効に)
    if (record_ctrl->CanStartRawRecording() == SDKERR_SUCCESS) {
        record_ctrl->StartRawRecording();
    }
    
    // 音声を購読する
    auto* audio_helper = GetAudioRawdataHelper();
    audio_helper->subscribe(new TranscriptionAudioDelegate());
}

// STEP5: プロセス音声
class TranscriptionAudioDelegate : public IZoomSDKAudioRawDataDelegate {
    void onMixedAudioRawDataReceived(AudioRawData* data) override {
        // PCMデータをトランスクリプションサービスに送信
        sendToTranscriptionAPI(data->GetBuffer(), data->GetBufferLen());
    }
};
``````

### バージョン処理戦略

**柔軟なフィールドアクセス**:
``````text
// コンパイル時にフィールドの存在を確認するマクロを定義する
#ifdef HAS_APP_PRIVILEGE_TOKEN
    params.app_privilege_token = token;
#elif defined(HAS_ON_BEHALF_TOKEN)
    params.onBehalfToken = token;
#else
    params.userZAK = token;
#endif
``````

**ランタイム機能の検出**:
``````text
SDKError canRecord = record_ctrl->CanStartRawRecording();
if (canRecord != SDKERR_SUCCESS) {
    // フォールバック:ローカル録画を試す
    if (record_ctrl->CanStartRecording(true) == SDKERR_SUCCESS) {
        record_ctrl->StartRecording(time, path);
    }
}
``````

### 主弾性パターン

1. **常にXXX()を呼び出しる前にCanXXX()をチェックします。**
2. **フォールバック認証方法** (OBF → ZAK → パスワードのみ)
3. **能力の検出** , 想定しない
4. **エラーコードを使用する** 行動を適応させる

---

## シナリオ2:録画ボット(ビデオ+オーディオ)

**ゴール** : 音声とビデオの同期による録音会議

### 建築設計

``````text
┌──────────────┐    ┌─────────────────┐    ┌──────────────┐
│ 参加する │ ─── ↑ │ スタート・ラフレコーディング │ ─── │ │ │
│ │ │
└──────────────┘    └─────────────────┘    └──────────────┘
                                                    │
                         ┌──────────────────────────┴─────────────────┐
                         ▼                                            ▼
                  ┌──────────────┐                           ┌──────────────┐
                  │ YUV420 を書く │ PCM を書く │
                  │ Video.yuv │ │ オーディオ・Pcm │
                  └──────────────┘                           └──────────────┘
                         │                                            │
                         └──────────────────────────────────────────┬─┘
                                                                     ▼
                                                            ┌──────────────┐
                                                            │ FFmpeg Merge │ FFmpeg Merge │ FFmpeg Merge │ FFmpeg メルジ │
                                                            │ 出力.mp4 │
                                                            └──────────────┘
``````

### コアパターン

``````text
// 生演奏会に参加して、レコーディングをスタート。

// ビデオサブスクリプション
class VideoRecorderDelegate : public IZoomSDKRendererDelegate {
    std::ofstream videoFile;
    
    void onRawDataFrameReceived(YUVRawDataI420* data) override {
        int width = data->GetStreamWidth();
        int height = data->GetStreamHeight();
        
        // YUV420形式:Y + U + V平面(連続)
        videoFile.write(data->GetYBuffer(), width * height);
        videoFile.write(data->GetUBuffer(), (width/2) * (height/2));
        videoFile.write(data->GetVBuffer(), (width/2) * (height/2));
    }
};

IZoomSDKRenderer* video_renderer;
createRenderer(&video_renderer, new VideoRecorderDelegate());
video_renderer->setRawDataResolution(ZoomSDKResolution_720P);
video_renderer->subscribe(user_id, RAW_DATA_TYPE_VIDEO);

// オーディオサブスクリプション
class AudioRecorderDelegate : public IZoomSDKAudioRawDataDelegate {
    std::ofstream audioFile;
    
    void onMixedAudioRawDataReceived(AudioRawData* data) override {
        audioFile.write((char*)data->GetBuffer(), data->GetBufferLen());
    }
};

auto* audio_helper = GetAudioRawdataHelper();
audio_helper->subscribe(new AudioRecorderDelegate());

// FFmpegで後処理
system("ffmpeg -video_size 1280x720 -pixel_format yuv420p -f rawvideo -i video.yuv "
       "-f s16le -ar 32000 -ac 1 -i audio.pcm "
       "-c:v libx264 -c:a aac -shortest output.mp4");
``````

### 処理の決断の変更

**柔軟な解像度選択**(SDKバージョンに適応)
``````text
// 可能な限り最高の解像度を試して、優雅に落ちる
ZoomSDKResolution resolutions[] = {
    ZoomSDKResolution_1080P,
    ZoomSDKResolution_720P,
    ZoomSDKResolution_360P
};

for (auto res : resolutions) {
    SDKError err = video_renderer->setRawDataResolution(res);
    if (err == SDKERR_SUCCESS) {
        std::cout << "Using resolution: " << res << std::endl;
        break;
    }
}
``````

---

## シナリオ3:AI会議アシスタント

**ゴール** : AI(感度、アクションアイテム、要約)によるリアルタイムミーティング解析

### 建築設計

``````text
┌──────────────┐    ┌─────────────────┐    ┌──────────────┐    ┌──────────────┐
│ 音声ストリーム │─── │ 翻訳 │ ─── │ 人工知能の分析 │ ─── │ 行動 │
│ (リアルタイム) │ │ │
└──────────────┘    └─────────────────┘    └──────────────┘    └──────────────┘
                             │                      │                    │
                             ▼                      ▼                    ▼
                    ┌─────────────────┐   ┌─────────────────┐  ┌──────────────┐
                    │ スピーカー │ │ センティメント │ │ │ │ 生成 │
                    │ ダイアライゼーション │ │ │ │ 概要 │
                    └─────────────────┘   └─────────────────┘  └──────────────┘
``````

### コアパターン

``````text
// リアルタイムストリーミングトランスクリプション
class AIAssistantAudioDelegate : public IZoomSDKAudioRawDataDelegate {
    WebSocketClient transcription_ws;  // アセンブリAI WebSocket
    AIClient ai_client;                 // Anthropic/OpenAI
    
    void onMixedAudioRawDataReceived(AudioRawData* data) override {
        // オーディオをリアルタイムに転送する
        transcription_ws.send_audio(data->GetBuffer(), data->GetBufferLen());
    }
};

// プロセスの転写結果
void onTranscriptReceived(const std::string& text, const std::string& speaker) {
    // コンテキストを蓄積
    meeting_context += speaker + ": " + text + "\n";
    
    // 毎時30秒、AIで解析
    if (should_analyze()) {
        std::string analysis = ai_client.analyze(meeting_context, {
            "extract_action_items",
            "detect_decisions",
            "identify_blockers"
        });
        
        // 結果の保存
        meeting_insights.push_back(analysis);
    }
}

// 投稿前記要約
void onMeetingEnded() {
    std::string summary = ai_client.summarize(meeting_context, meeting_insights);
    save_to_database(meeting_id, summary);
    send_email_summary(participants, summary);
}
``````

### バージョンの柔軟性:チャットの統合

SDK のバージョンによっては、ミーティング中のチャットをサポートしています。
``````text
// チャットにAIのインサイトを送ろう
auto* chat_ctrl = meeting_service->GetMeetingChatController();
if (chat_ctrl) {
    // 利用可能なかどうかをチェック
    if (chat_ctrl->CanSendChat()) {
        chat_ctrl->SendChatTo("AI detected action item: ...");
    }
}
``````

---

## シナリオ4:モニタリング&品質ボット

**ゴール** : 会議品質メトリックの監視と問題に対する警告

### コアパターン

``````text
// サービス品質情報を入手
auto* meeting_info = meeting_service->GetMeetingInfo();

// ポーリングループ(GLibタイムアウト)
gboolean check_quality(gpointer data) {
    // オーディオスタット
    auto* audio_stats = meeting_info->GetAudioStatistics();
    if (audio_stats) {
        int jitter = audio_stats->jitter;
        int packet_loss = audio_stats->packet_loss_percent;
        
        if (packet_loss > 5) {
            alert("High packet loss: " + std::to_string(packet_loss) + "%");
        }
    }
    
    // ビデオ統計
    auto* video_stats = meeting_info->GetVideoStatistics();
    if (video_stats) {
        int fps = video_stats->fps;
        int resolution_width = video_stats->width;
        
        if (fps < 15) {
            alert("Low FPS: " + std::to_string(fps));
        }
    }
    
    return TRUE;  // ポーリングを続ける
}

// セットアップポーリング
g_timeout_add_seconds(10, check_quality, nullptr);
``````

---

## バージョンの移行ガイド

### SDK の更新時

1. **リリースノートを読む** 変更を破るため
2. **ヘッダーファイルをチェックする** 実際の方法署名のために
3. **試験コンパイル** と `-Werror=deprecated`
4. **認証の更新** 新しいトークンタイプを追加した場合
5. **生データフローの検証** 作品はまだ

### 一般的なブレイク変更

| 変更の種類 | 例 | ミッション |
|-------------|---------|------------|
| シュルークフィールドの名前 | `withoutloginuserJoin` → `withoutLoginUserJoin` | 利用する `#ifdef` または更新 |
| 方法署名変更 | `subscribe(user_id)` → `subscribe(user_id, type)` | 戻りコードをチェック |
| 数値の名前をエンタム | `SDKERR_NORECORDINGINPROCESS` → `SDKERR_NO_RECORDING_IN_PROCESS` | 地図 古い → 新 |
| 新規必須項目 | `app_privilege_token` 必須項目 | 設定に追加 |

### 試験戦略

``````text
// コンパイル時のバージョン検出
#if ZOOM_SDK_VERSION >= 51500  // v5.15.0
    #define USE_OBF_TOKEN
#endif

// ランタイム機能テスト
bool test_raw_recording() {
    auto* ctrl = meeting_service->GetMeetingRecordingController();
    return ctrl && ctrl->CanStartRawRecording() == SDKERR_SUCCESS;
}
``````

---

## Docker の展開パターン

### マルチステージビルド(Version-Flexible)

``````text
FROM ubuntu:22.04 AS builder

# 依存関係(安定)をインストールする
RUN apt-get update && apt-get install -y \
    build-essential cmake \
    libx11-xcb1 libxcb-xfixes0 libxcb-shape0 \
    libglib2.0-dev libcurl4-openssl-dev

# SDK(任意のバージョン)をコピーする
COPY zoom-meeting-sdk-linux_*.tar.gz /tmp/
RUN cd /tmp && tar xzf zoom-meeting-sdk-linux_*.tar.gz

# アプリのビルド
COPY . /app
WORKDIR /app
RUN cmake -B build && cd build && make

# ランタイムステージ
FROM ubuntu:22.04
COPY --from=builder /app/build/meetingBot /usr/local/bin/
COPY --from=builder /tmp/lib*.so /usr/local/lib/

# パルスアウディオ設定(生のオーディオに必須)
RUN apt-get update && apt-get install -y pulseaudio && \
    mkdir -p ~/.config && \
    echo "[General]\nsystem.audio.type=default" > ~/.config/zoomus.conf

CMD ["meetingBot"]
``````

---

## 概要:弾力性のあるボットチェックリスト

✅ **常にチェック機能** メソッドを呼び出す前に 
✅ **ヒープメモリモードを使用する** 生データ用 
✅ **ハンドル認証フォールバック** (OBF → ZAK → パスワード) 
✅ **SDKバージョンの検出** コンパイル/実行時間 
✅ **実際のSDKヘッダーでテストする** , ドキュメント例ではない 
✅ **セットアップPulseAudio** Docker/headless 環境用 
✅ **エラーコードをパースする** 行動を適応させる 
✅ **認証トークンを新鮮に保つ** (expiry の前に再生) 
✅ **すべてをログに記録する** バージョン固有の問題のデバッグのために

---

<details>
<summary>原文を開く</summary>

````text
# High-Level Scenarios for Meeting SDK Linux

This guide covers common bot architectures and patterns that remain stable across SDK versions, with flexible approaches to handle API changes.

## Scenario 1: Transcription Bot

**Goal**: Join meetings to transcribe conversations in real-time.

### Architecture

```
┌─────────────┐    ┌──────────────┐    ┌─────────────────┐    ┌──────────────┐
│   Meeting   │───►│  Meeting SDK │───►│  Audio Stream   │───►│ Transcription│
│   Starts    │    │  Join + Auth │    │  (PCM 32kHz)    │    │   Service    │
└─────────────┘    └──────────────┘    └─────────────────┘    └──────────────┘
                           │                      │                     │
                           ▼                      ▼                     ▼
                   ┌──────────────┐    ┌─────────────────┐    ┌──────────────┐
                   │ StartRaw     │    │ onMixedAudio    │    │  Store       │
                   │ Recording    │    │ RawDataReceived │    │  Transcript  │
                   └──────────────┘    └─────────────────┘    └──────────────┘
```

### Core Pattern (Version-Flexible)

```cpp
// STEP 1: Initialize (stable across versions)
InitParam init_params;
init_params.strWebDomain = "https://zoom.us";
init_params.enableLogByDefault = true;
init_params.rawdataOpts.audioRawDataMemoryMode = ZoomSDKRawDataMemoryModeHeap;
InitSDK(init_params);

// STEP 2: Authenticate (JWT token - stable)
AuthContext auth_ctx;
auth_ctx.jwt_token = getJWTToken();  // Generate from SDK credentials
CreateAuthService(&auth_service);
auth_service->SDKAuth(auth_ctx);

// STEP 3: Join meeting (flexible - check SDK version for exact field names)
JoinParam join_param;
join_param.userType = SDK_UT_WITHOUT_LOGIN;
auto& params = join_param.param.withoutloginuserJoin;
params.meetingNumber = meeting_number;
params.userName = "Transcription Bot";
params.psw = meeting_password;

// Version-flexible: Check if these fields exist in your SDK version
// params.app_privilege_token = obf_token;  // v5.15+
// params.onBehalfToken = obf_token;        // Some versions
// params.userZAK = zak_token;              // Alternative

meeting_service->Join(join_param);

// STEP 4: In onMeetingStatusChanged callback
if (status == MEETING_STATUS_INMEETING) {
    // Get recording controller (pattern stable)
    auto* record_ctrl = meeting_service->GetMeetingRecordingController();
    
    // Start raw recording (enables raw data access)
    if (record_ctrl->CanStartRawRecording() == SDKERR_SUCCESS) {
        record_ctrl->StartRawRecording();
    }
    
    // Subscribe to audio
    auto* audio_helper = GetAudioRawdataHelper();
    audio_helper->subscribe(new TranscriptionAudioDelegate());
}

// STEP 5: Process audio
class TranscriptionAudioDelegate : public IZoomSDKAudioRawDataDelegate {
    void onMixedAudioRawDataReceived(AudioRawData* data) override {
        // Send PCM data to transcription service
        sendToTranscriptionAPI(data->GetBuffer(), data->GetBufferLen());
    }
};
```

### Version Handling Strategy

**Flexible field access**:
```cpp
// Define a macro to check field existence at compile time
#ifdef HAS_APP_PRIVILEGE_TOKEN
    params.app_privilege_token = token;
#elif defined(HAS_ON_BEHALF_TOKEN)
    params.onBehalfToken = token;
#else
    params.userZAK = token;
#endif
```

**Runtime capability detection**:
```cpp
SDKError canRecord = record_ctrl->CanStartRawRecording();
if (canRecord != SDKERR_SUCCESS) {
    // Fallback: Try local recording
    if (record_ctrl->CanStartRecording(true) == SDKERR_SUCCESS) {
        record_ctrl->StartRecording(time, path);
    }
}
```

### Key Resilience Patterns

1. **Always check CanXXX() before calling XXX()**
2. **Have fallback authentication methods** (OBF → ZAK → password-only)
3. **Detect capabilities**, don't assume
4. **Use error codes** to adapt behavior

---

## Scenario 2: Recording Bot (Video + Audio)

**Goal**: Record meetings with synchronized audio and video.

### Architecture

```
┌──────────────┐    ┌─────────────────┐    ┌──────────────┐
│ Join Meeting │───►│ StartRawRecording│───►│ Subscribe    │
│              │    │                  │    │ Audio+Video  │
└──────────────┘    └─────────────────┘    └──────────────┘
                                                    │
                         ┌──────────────────────────┴─────────────────┐
                         ▼                                            ▼
                  ┌──────────────┐                           ┌──────────────┐
                  │ Write YUV420 │                           │ Write PCM    │
                  │ video.yuv    │                           │ audio.pcm    │
                  └──────────────┘                           └──────────────┘
                         │                                            │
                         └──────────────────────────────────────────┬─┘
                                                                     ▼
                                                            ┌──────────────┐
                                                            │ FFmpeg Merge │
                                                            │   output.mp4 │
                                                            └──────────────┘
```

### Core Pattern

```cpp
// After joining and starting raw recording...

// Video subscription
class VideoRecorderDelegate : public IZoomSDKRendererDelegate {
    std::ofstream videoFile;
    
    void onRawDataFrameReceived(YUVRawDataI420* data) override {
        int width = data->GetStreamWidth();
        int height = data->GetStreamHeight();
        
        // YUV420 format: Y + U + V planes (contiguous)
        videoFile.write(data->GetYBuffer(), width * height);
        videoFile.write(data->GetUBuffer(), (width/2) * (height/2));
        videoFile.write(data->GetVBuffer(), (width/2) * (height/2));
    }
};

IZoomSDKRenderer* video_renderer;
createRenderer(&video_renderer, new VideoRecorderDelegate());
video_renderer->setRawDataResolution(ZoomSDKResolution_720P);
video_renderer->subscribe(user_id, RAW_DATA_TYPE_VIDEO);

// Audio subscription
class AudioRecorderDelegate : public IZoomSDKAudioRawDataDelegate {
    std::ofstream audioFile;
    
    void onMixedAudioRawDataReceived(AudioRawData* data) override {
        audioFile.write((char*)data->GetBuffer(), data->GetBufferLen());
    }
};

auto* audio_helper = GetAudioRawdataHelper();
audio_helper->subscribe(new AudioRecorderDelegate());

// Post-processing with FFmpeg
system("ffmpeg -video_size 1280x720 -pixel_format yuv420p -f rawvideo -i video.yuv "
       "-f s16le -ar 32000 -ac 1 -i audio.pcm "
       "-c:v libx264 -c:a aac -shortest output.mp4");
```

### Handling Resolution Changes

**Flexible resolution selection** (adapt to SDK version):
```cpp
// Try highest resolution available, fall back gracefully
ZoomSDKResolution resolutions[] = {
    ZoomSDKResolution_1080P,
    ZoomSDKResolution_720P,
    ZoomSDKResolution_360P
};

for (auto res : resolutions) {
    SDKError err = video_renderer->setRawDataResolution(res);
    if (err == SDKERR_SUCCESS) {
        std::cout << "Using resolution: " << res << std::endl;
        break;
    }
}
```

---

## Scenario 3: AI Meeting Assistant

**Goal**: Real-time meeting analysis with AI (sentiment, action items, summaries).

### Architecture

```
┌──────────────┐    ┌─────────────────┐    ┌──────────────┐    ┌──────────────┐
│ Audio Stream │───►│  Transcription  │───►│ AI Analysis  │───►│   Actions    │
│  (Real-time) │    │  (AssemblyAI)   │    │ (Anthropic)  │    │  Identified  │
└──────────────┘    └─────────────────┘    └──────────────┘    └──────────────┘
                             │                      │                    │
                             ▼                      ▼                    ▼
                    ┌─────────────────┐   ┌─────────────────┐  ┌──────────────┐
                    │  Speaker         │   │  Sentiment      │  │  Generate    │
                    │  Diarization     │   │  Analysis       │  │  Summary     │
                    └─────────────────┘   └─────────────────┘  └──────────────┘
```

### Core Pattern

```cpp
// Real-time streaming transcription
class AIAssistantAudioDelegate : public IZoomSDKAudioRawDataDelegate {
    WebSocketClient transcription_ws;  // AssemblyAI WebSocket
    AIClient ai_client;                 // Anthropic/OpenAI
    
    void onMixedAudioRawDataReceived(AudioRawData* data) override {
        // Stream audio to real-time transcription
        transcription_ws.send_audio(data->GetBuffer(), data->GetBufferLen());
    }
};

// Process transcription results
void onTranscriptReceived(const std::string& text, const std::string& speaker) {
    // Accumulate context
    meeting_context += speaker + ": " + text + "\n";
    
    // Every 30 seconds, analyze with AI
    if (should_analyze()) {
        std::string analysis = ai_client.analyze(meeting_context, {
            "extract_action_items",
            "detect_decisions",
            "identify_blockers"
        });
        
        // Store results
        meeting_insights.push_back(analysis);
    }
}

// Post-meeting summary
void onMeetingEnded() {
    std::string summary = ai_client.summarize(meeting_context, meeting_insights);
    save_to_database(meeting_id, summary);
    send_email_summary(participants, summary);
}
```

### Version Flexibility: Chat Integration

Some SDK versions support in-meeting chat:
```cpp
// Try to send AI insights to meeting chat
auto* chat_ctrl = meeting_service->GetMeetingChatController();
if (chat_ctrl) {
    // Check if available
    if (chat_ctrl->CanSendChat()) {
        chat_ctrl->SendChatTo("AI detected action item: ...");
    }
}
```

---

## Scenario 4: Monitoring & Quality Bot

**Goal**: Monitor meeting quality metrics and alert on issues.

### Core Pattern

```cpp
// Get service quality info
auto* meeting_info = meeting_service->GetMeetingInfo();

// Polling loop (GLib timeout)
gboolean check_quality(gpointer data) {
    // Audio stats
    auto* audio_stats = meeting_info->GetAudioStatistics();
    if (audio_stats) {
        int jitter = audio_stats->jitter;
        int packet_loss = audio_stats->packet_loss_percent;
        
        if (packet_loss > 5) {
            alert("High packet loss: " + std::to_string(packet_loss) + "%");
        }
    }
    
    // Video stats
    auto* video_stats = meeting_info->GetVideoStatistics();
    if (video_stats) {
        int fps = video_stats->fps;
        int resolution_width = video_stats->width;
        
        if (fps < 15) {
            alert("Low FPS: " + std::to_string(fps));
        }
    }
    
    return TRUE;  // Continue polling
}

// Setup polling
g_timeout_add_seconds(10, check_quality, nullptr);
```

---

## Version Migration Guide

### When SDK Updates

1. **Read release notes** for breaking changes
2. **Check header files** for actual method signatures
3. **Test compilation** with `-Werror=deprecated`
4. **Update authentication** if new token types added
5. **Verify raw data flow** still works

### Common Breaking Changes

| Change Type | Example | Mitigation |
|-------------|---------|------------|
| Struct field rename | `withoutloginuserJoin` → `withoutLoginUserJoin` | Use `#ifdef` or update |
| Method signature change | `subscribe(user_id)` → `subscribe(user_id, type)` | Check return codes |
| Enum value rename | `SDKERR_NORECORDINGINPROCESS` → `SDKERR_NO_RECORDING_IN_PROCESS` | Map old → new |
| New required field | `app_privilege_token` becomes mandatory | Add to config |

### Testing Strategy

```cpp
// Version detection at compile time
#if ZOOM_SDK_VERSION >= 51500  // v5.15.0
    #define USE_OBF_TOKEN
#endif

// Runtime capability testing
bool test_raw_recording() {
    auto* ctrl = meeting_service->GetMeetingRecordingController();
    return ctrl && ctrl->CanStartRawRecording() == SDKERR_SUCCESS;
}
```

---

## Docker Deployment Patterns

### Multi-Stage Build (Version-Flexible)

```dockerfile
FROM ubuntu:22.04 AS builder

# Install dependencies (stable)
RUN apt-get update && apt-get install -y \
    build-essential cmake \
    libx11-xcb1 libxcb-xfixes0 libxcb-shape0 \
    libglib2.0-dev libcurl4-openssl-dev

# Copy SDK (any version)
COPY zoom-meeting-sdk-linux_*.tar.gz /tmp/
RUN cd /tmp && tar xzf zoom-meeting-sdk-linux_*.tar.gz

# Build app
COPY . /app
WORKDIR /app
RUN cmake -B build && cd build && make

# Runtime stage
FROM ubuntu:22.04
COPY --from=builder /app/build/meetingBot /usr/local/bin/
COPY --from=builder /tmp/lib*.so /usr/local/lib/

# PulseAudio setup (required for raw audio)
RUN apt-get update && apt-get install -y pulseaudio && \
    mkdir -p ~/.config && \
    echo "[General]\nsystem.audio.type=default" > ~/.config/zoomus.conf

CMD ["meetingBot"]
```

---

## Summary: Resilient Bot Checklist

✅ **Always check capabilities** before calling methods  
✅ **Use heap memory mode** for raw data  
✅ **Handle authentication fallbacks** (OBF → ZAK → password)  
✅ **Detect SDK version** at compile/runtime  
✅ **Test with actual SDK headers**, not documentation examples  
✅ **Setup PulseAudio** for Docker/headless environments  
✅ **Parse error codes** to adapt behavior  
✅ **Keep authentication tokens fresh** (regenerate before expiry)  
✅ **Log everything** for debugging version-specific issues
````

</details>
