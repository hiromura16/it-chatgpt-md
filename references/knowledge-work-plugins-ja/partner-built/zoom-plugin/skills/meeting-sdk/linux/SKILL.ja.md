# 会議SDK（Linux）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/linux/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/linux/SKILL.md`

## 定義情報

- 登録名　`meeting-sdk/linux`
- 用途　「Linux用Zoom Meeting SDK - C++ヘッドレスミーティングボットと、サーバー側の自動化のための生のオーディオ/ビデオアクセス、トランスクリプション、録画、AI統合」
- 利用者による呼び出し　`false`
呼び出しの例
  - 「linuxミーティングボット」
  - 「ヘッドレスZoomボット」
  - 「食用スドク・リン」
  - 「Zoom生記録linux」
  - 「転写ボットを前へ」
  - 「Zoomドッカーボット」
  - 「プーソーディオZoom」
  - 「sdk の生データを食事する」


# Zoom会議SDK - Linux開発

Linux 上でのZoom会議 SDK でヘッドレスミーティングボットを構築するエキスパートガイド。このSDKは、サーバー側のミーティング参加、生媒体キャプチャ、転写、AI によるミーティング自動化を可能にします。

## 自動的に結合し、記録するミーティングボットを作成する方法

要件が次の場合、このスキルを使用してください。
- 目に見えないボットが実際のZoom会議に参加
- ボットは、生媒体自体を記録します
- またはボットは、参加後にZoom管理クラウド録画ワークフローをトリガーします

スキルチェーン:
- プライマリ: `meeting-sdk/linux`
- OBF/ZAKの検索、スケジューリング、クラウド録画設定に `zoom-rest-api`を追加
- クラウド録画の検索を追記する際には `zoom-webhooks` を追加

最小の未加工記録の流れ:

``````text
JoinParam join_param;
join_param.userType = SDK_UT_WITHOUT_LOGIN;
auto& params = join_param.param.withoutloginuserJoin;
params.meetingNumber = meeting_number;
params.userName = "Recording Bot";
params.psw = meeting_password.c_str();
params.app_privilege_token = obf_token.c_str();

SDKError join_err = meeting_service->Join(join_param);
if (join_err != SDKERR_SUCCESS) {
    throw std::runtime_error("join_failed");
}

// でん MEETING_STATUS_INMEETING コールバック:
auto* record_ctrl = meeting_service->GetMeetingRecordingController();
if (!record_ctrl) {
    throw std::runtime_error("recording_controller_unavailable");
}

if (record_ctrl->CanStartRawRecording() != SDKERR_SUCCESS) {
    throw std::runtime_error("raw_recording_not_permitted");
}

SDKError record_err = record_ctrl->StartRawRecording();
if (record_err != SDKERR_SUCCESS) {
    throw std::runtime_error("start_raw_recording_failed");
}

GetAudioRawdataHelper()->subscribe(new MyAudioDelegate());
``````

PCM/YUV 媒体を所有しなければならず、または AI パイプラインを直接供給する必要がある場合は、**生の録音** を使用します。 
要件がZoom管理されている場合は **クラウド録画+ウェブホック**を使用します。 MP4/M4A/transcript 会議の後の資産.

**公式ドキュメント**: https://developers.zoom.us/docs/meeting-sdk/linux/  
**API リファレンス**: https://marketplacefront.zoom.us/sdk/meeting/linux/  
**サンプルリポジトリ(未加工記録)**: https://github.com/zoom/meetingsdk-linux-raw-recording-sample  
**サンプルリポジトリ(Headless)**: https://github.com/zoom/meetingsdk-headless-linux-sample

## クイックリンク

**SDK Linux のミーティングに新しい? このパスに従ってください。**

1. [linux.md](linux.md) - ワークフローを完全で素早く開始するガイド
2. [concepts/high-level-scenarios.md](concepts/high-level-scenarios.md) - 生産ボットアーキテクチャ
3. [ミーティング・スドク・ボット.md](meeting-sdk-bot.md) - 再試行ロジックでレジリエントボット
4. [references/linux-reference.md](references/linux-reference.md) - 依存関係、ドッカー、CMake

**共通の使用場合:**
- **トランスクリプションボット** → [レベル・シナリオ・md#scenario-1-transcription-bot](concepts/high-level-scenarios.md)
- **記録ボット** → [高レベルシナリオ.md#scenario-2録画-ボット](concepts/high-level-scenarios.md)
- **AI会議アシスタント** → [高レベル・シナリオ・md#scenario-3-ai-meeting-assistant](concepts/high-level-scenarios.md)
- **品質モニタリング** → [高品質シナリオ.md#scenario-4-monitoring品質ボット](concepts/high-level-scenarios.md)
- **自動ジョイント+録音ボット** → [ミーティング・スドク・ボット.md](meeting-sdk-bot.md) 生演奏会、再試行、クラウド録画ハンドオフ

**問題がありますか?**
- ドッカーの音声の問題 → [references/linux-reference.md#pulseaudio-setup](references/linux-reference.md)
- 生の記録許可を拒否 → [会議-sdk-bot.md#raw-recording-permission-denied](meeting-sdk-bot.md)
- エラーをビルドする → [references/linux-reference.md#troubleshooting](references/linux-reference.md)

## ボットのためのルーティングルール

ユーザーがボットをビルドするように要求した場合 **Zoom会議に参加し、それを記録する** 、開始
[ミーティング・スドク・ボット.md](meeting-sdk-bot.md).

- 利用条件 **SDK の Linux を会議** 可視部、入流、生記録制御。
- チェーン **zoom-rest-api** ボットがOBF/ZAKトークンを獲得する必要がある場合、会議のスケジュール、またはアカウント側の録画設定を有効にする必要があります。
- チェーン **zoom-webhooks** 要件がZoomクラウド録画の検索終了後に行われます。

## SDK の概要

Linux 用のZoom会議SDKは **C++ライブラリは、ヘッドレスサーバー環境に最適**です。
- **ヘッドレス操作** : GUI不要、Docker/cloudに最適
- **生データアクセス** : YUV420ビデオ、32kHzでのPCMオーディオ
- **GLibイベントループ** : コールバックの非同期イベント処理
- **ドッカー-Ready** : あらかじめ設定した Dockerfiles を CentOS/Ubuntu に指定します。
- **パルスアウディオ統合** : ヘッドレス環境用の仮想オーディオ機器

### ビデオSDKによる主な違い

| 機能 | ミーティングSDK(Linux) | 映像SDK |
|---------|-------------------|-----------|
| **プライマリ使用** | 既存の会議をボットとして参加 | ホストカスタムビデオセッション |
| **可視性** | 可視参加者 | セッション参加者 |
| **UI** | ヘッドレス(UIなし) | 任意注文のUI |
| **認証** | 外部会議用JWT+OBF/ZAK | JWTのみ |
| **記録制御** | `StartRawRecording()` 必須条件 | 生データアクセスを直接 |
| **プラットフォーム** | Linux のみ | Windows, macOS, iOS, Android |

## 前提条件

### システム要件
- **OS** : Ubuntu 22+, CentOS 8/9, Oracle Linux 8
- **建築設計**: x86_64
- **コンプライアンス** : gcc/g++ と C++11 のサポート
- **ツールの構築** : cmake 3.16+

### 開発の依存関係
``````text
# ユーチューブ
apt-get install -y build-essential cmake \
    libx11-xcb1 libxcb-xfixes0 libxcb-shape0 libxcb-shm0 \
    libxcb-randr0 libxcb-image0 libxcb-keysyms1 libxcb-xtest0 \
    libglib2.0-dev libcurl4-openssl-dev pulseaudio

# CentOS
yum install -y cmake gcc gcc-c++ \
    libxcb-devel xcb-util-image xcb-util-keysyms \
    glib2-devel libcurl-devel pulseaudio
``````

### 必須資格情報
1. **Zoom会議SDKアプリ** (クライアントID&シークレット) → [マーケットプレイスで作成](https://marketplace.zoom.us/)
2. **JWTトークン** → クライアントID/シークレットから生成
3. **外部会議用** : OBFトークンまたはZAKトークン → [REST API 経由で取得](../references/bot-authentication.md)
4. **未加工録音のため** : 会議記録トークン(オプション) → [API で取得](https://developers.zoom.us/docs/meeting-sdk/apis/#operation/meetingLocalRecordingJoinToken)

## 最初の手順

### 1. SDKのダウンロードと抽出

``````text
# からダウンロード https://marketplace.zoom.us/
tar xzf zoom-meeting-sdk-linux_x86_64-{version}.tar

# ファイルの整理
mkdir -p demo/include/h demo/lib/zoom_meeting_sdk
cp -r h/* demo/include/h/
cp lib*.so demo/lib/zoom_meeting_sdk/
cp -r qt_libs demo/lib/zoom_meeting_sdk/
cp translation.json demo/lib/zoom_meeting_sdk/json/

# 必要なシンリンクを作成する
cd demo/lib/zoom_meeting_sdk && ln -s libmeetingsdk.so libmeetingsdk.so.1
``````

### 2. 初期化とAuth

``````text
#include "zoom_sdk.h"

USING_ZOOM_SDK_NAMESPACE

// SDKの初期化
InitParam init_params;
init_params.strWebDomain = "https://zoom.us";
init_params.enableLogByDefault = true;
init_params.rawdataOpts.audioRawDataMemoryMode = ZoomSDKRawDataMemoryModeHeap;
InitSDK(init_params);

// JWT で認証
AuthContext auth_ctx;
auth_ctx.jwt_token = your_jwt_token;
CreateAuthService(&auth_service);
auth_service->SDKAuth(auth_ctx);
``````

### 3. 会議に参加する

``````text
// onAuthenticationReturnコールバック
void onAuthenticationReturn(AuthResult ret) {
    if (ret == AUTHRET_SUCCESS) {
        JoinParam join_param;
        join_param.userType = SDK_UT_WITHOUT_LOGIN;
        
        auto& params = join_param.param.withoutloginuserJoin;
        params.meetingNumber = 1234567890;
        params.userName = "Bot";
        params.psw = "password";
        params.isVideoOff = true;
        params.isAudioOff = false;
        
        meeting_service->Join(join_param);
    }
}
``````

### 4. 未加工データにアクセスして下さい

``````text
// onMeetingStatusChangedコールバック
void onMeetingStatusChanged(MeetingStatus status, int iResult) {
    if (status == MEETING_STATUS_INMEETING) {
        auto* record_ctrl = meeting_service->GetMeetingRecordingController();
        
        // 生記録開始(生データアクセスを有効に)
        if (record_ctrl->CanStartRawRecording() == SDKERR_SUCCESS) {
            record_ctrl->StartRawRecording();
            
            // 音声を購読する
            auto* audio_helper = GetAudioRawdataHelper();
            audio_helper->subscribe(new MyAudioDelegate());
            
            // ビデオを購読する
            IZoomSDKRenderer* video_renderer;
            createRenderer(&video_renderer, new MyVideoDelegate());
            video_renderer->setRawDataResolution(ZoomSDKResolution_720P);
            video_renderer->subscribe(user_id, RAW_DATA_TYPE_VIDEO);
        }
    }
}
``````

## 主な機能

| 機能 | 説明 |
|---------|-------------|
| **ヘッドレス操作** | GUI なし、Docker/server のデプロイメントに最適 |
| **生の可聴周波(PCM)** | 32kHzで混合または1人あたりのオーディオをキャプチャ |
| **生のビデオ(YUV420)** | 連続した平面形式のビデオフレームをキャプチャ |
| **GLibイベントループ** | Asyncコールバック処理 |
| **ドッカーサポート** | CentOS/Ubuntu 用のあらかじめ作られた Dockerfile |
| **パルスオーディオ仮想デバイス** | ヘッドレス環境での音声 |
| **ブレイクアウトルーム** | プログラマティックブレイクアウトルーム管理 |
| **チャット** | チャットでの送信/受信 |
| **記録制御** | ローカル、クラウド、および生の録音 |

## 重要なゴッチャとベストプラクティス

### ⚠️ CRITICAL: Docker/Headless のパルスオーディオ

**Docker の生オーディオの #1 の問題:**

生のオーディオは、ヘッドレス環境でも、PulseAudioとconfigファイルが必要です。

**解決方法**:
``````text
# インストールPulseAudio
apt-get install -y pulseaudio pulseaudio-utils

# configファイルを作成する
mkdir -p ~/.config
cat > ~/.config/zoomus.conf << EOF
[General]
system.audio.type=default
EOF

# 仮想デバイスでPulseAudioを起動する
pulseaudio --start --exit-idle-time=-1
pactl load-module module-null-sink sink_name=virtual_speaker
pactl load-module module-null-sink sink_name=virtual_mic
``````

参照: [references/linux-reference.md#pulseaudio-setup](references/linux-reference.md)

### 生の記録の許可 必須

Video SDKとは異なり、ミーティングSDKは、生データにアクセスするための明示的な許可が必要です。

``````text
// まずはStartRawRecording() を呼び出します。
auto* record_ctrl = meeting_service->GetMeetingRecordingController();

SDKError can_record = record_ctrl->CanStartRawRecording();
if (can_record == SDKERR_SUCCESS) {
    record_ctrl->StartRawRecording();
    // オーディオ/ビデオの購読はできません
} else {
    // 必要:ホスト/ホストの状態または記録トークン
}
``````

**許可を得る方法**:
1. Bot はホスト/ホスト
2. ホストは記録許可を付与します
3. 利用する `recording_token` パラメータ (経由して取得します。 [REST API の](https://developers.zoom.us/docs/meeting-sdk/apis/#operation/meetingLocalRecordingJoinToken))
4. 参加時に利用する `app_privilege_token`(OBF)

### GLib の本管は要求します

GLibイベントループでSDKコールバックを実行します。

``````text
#include <glib.h>

// セットアップ メインループ
GMainLoop* loop = g_main_loop_new(NULL, FALSE);

// 定期的なタスクのタイムアウトを追加する
g_timeout_add_seconds(10, check_meeting_status, NULL);

// ループを実行(終了までブロック)
g_main_loop_run(loop);
``````

**GLibループなし** : コールバックは火をつけず、無期限にハングアップします。

### Heap の記憶モード 推薦される

常にヒープモードを使用して、大きなフレームでスタックオーバーフローを回避します。

``````text
init_params.rawdataOpts.videoRawDataMemoryMode = ZoomSDKRawDataMemoryModeHeap;
init_params.rawdataOpts.shareRawDataMemoryMode = ZoomSDKRawDataMemoryModeHeap;
init_params.rawdataOpts.audioRawDataMemoryMode = ZoomSDKRawDataMemoryModeHeap;
``````

### スレッドの安全

SDK スレッドで SDK コールバックを実行します。
- コールバックで重なる操作を実行しないでください
- コールバック内で `CleanUPSDK()` を呼び出す必要はありません
- データを渡すためのスレッドセーフなキューを使用する
- 共有状態のmutexesを使う

## 生産建築

### トランスクリプションボット

**おすすめ**: [concepts/high-level-scenarios.md#scenario-1](concepts/high-level-scenarios.md)

``````text
ミーティングに参加 → StartRawRecording → 購読するオーディオ → 
アセンブリにストリーム/ウィスパー → リアルタイムのトランスクリプトを生成する
``````

### 記録ボット

**おすすめ**: [concepts/high-level-scenarios.md#scenario-2](concepts/high-level-scenarios.md)

``````text
ミーティングに参加 → StartRawRecording → 購読する Audio+Video → 
YUV+PCM → FFmpeg Merge → ストレージへのアップロード
``````

### AI会議アシスタント

**おすすめ**: [concepts/high-level-scenarios.md#scenario-3](concepts/high-level-scenarios.md)

``````text
ミーティング → リアルタイムのトランスクリプション → AI分析 → 
抽出アクション項目 → まとめを生成する
``````

## サンプルアプリケーション

**オフィシャルリポジトリ**:

| 仕様 | 説明 | リンク集 |
|--------|-------------|------|
| **未加工録音のサンプル** | config.txt による C++ の従来のアプローチ | [GitHub](https://github.com/zoom/meetingsdk-linux-raw-recording-sample) |
| **ヘッドレスサンプル** | モダンTOMLをCLI、Docker Composeと組み合わせる | [GitHub](https://github.com/zoom/meetingsdk-headless-linux-sample) |

**それぞれの宣言**:

- **未加工録音のサンプル** : 完全な生データワークフロー、PulseAudio のセットアップ、Docker の多ディスト サポート
- **ヘッドレスサンプル** : アセンブリAI統合、Anthropic AI、生産準備完了コンフィグ管理

## ドキュメントライブラリ

### コアコンセプト
- [linux.md](linux.md) - クイックスタート&コアワークフロー
- [concepts/high-level-scenarios.md](concepts/high-level-scenarios.md) - 生産ボットアーキテクチャ
- [ミーティング・スドク・ボット.md](meeting-sdk-bot.md) - 再試行ロジックでレジリエントボット

### プラットフォームの参照
- [references/linux-reference.md](references/linux-reference.md) - 依存関係、CMake、ドッカー、トラブルシューティング

### 認証
- [../references/authorization.md](../references/authorization.md) - SDK JWT 生成
- [../references/bot-authentication.md](../references/bot-authentication.md) - ボットトークンタイプ(ZAK、OBF、JWT)

### 高度な機能
- [../references/breakout-rooms.md](../references/breakout-rooms.md) - プログラマティック・ブレイクアウト・ルーム
- [../references/ai-companion.md](../references/ai-companion.md) - AIコンパニオン制御

## よくある問題

| 問題 | 原因 | 解決方法 |
|-------|-------|----------|
| **Docker で音声が表示されない** | ミス・パルスアウディオの設定 | 作成する `~/.config/zoomus.conf` |
| **生の録音は否定しました** | 許可なし | ホスト/ホストまたは録音トークンを使用する |
| **コールバックが発砲しない** | GLibの主ループを欠くこと | 追加された `g_main_loop_run()` |
| **エラー(XCB)の構築** | X11ライブラリの欠損 | libxcb パッケージをインストール |
| **authのSegfault** | OpenSSL バージョンの不正なマッチ | libssl1.1をインストール |

**トラブルシューティングを完了**: [references/linux-reference.md#troubleshooting](references/linux-reference.md)

## 参考資料

- **公式ドキュメント**: https://developers.zoom.us/docs/meeting-sdk/linux/
- **API リファレンス**: https://marketplacefront.zoom.us/sdk/meeting/linux/
- **フォーラム**: https://devforum.zoom.us/
- **GitHub サンプル**: 
  - https://github.com/zoom/meetingsdk-linux-raw-recording-sample
  - https://github.com/zoom/meetingsdk-headless-linux-sample

---

**助けを必要として下さいか。** まずは [linux.md](linux.md) クイックスタートのために、その後、探索 [レベル・シナリオ](concepts/high-level-scenarios.md) 生産パターンのため。

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: meeting-sdk/linux
description: "Zoom Meeting SDK for Linux - C++ headless meeting bots with raw audio/video access, transcription, recording, and AI integration for server-side automation"
user-invocable: false
triggers:
  - "linux meeting bot"
  - "headless zoom bot"
  - "meeting sdk linux"
  - "zoom raw recording linux"
  - "meeting transcription bot"
  - "zoom docker bot"
  - "pulseaudio zoom"
  - "meeting sdk raw data"
---

# Zoom Meeting SDK - Linux Development

Expert guidance for building headless meeting bots with the Zoom Meeting SDK on Linux. This SDK enables server-side meeting participation, raw media capture, transcription, and AI-powered meeting automation.

## How to Build a Meeting Bot That Automatically Joins and Records

Use this skill when the requirement is:
- visible bot joins a real Zoom meeting
- the bot records raw media itself
- or the bot triggers a Zoom-managed cloud-recording workflow after join

Skill chain:
- primary: `meeting-sdk/linux`
- add `zoom-rest-api` for OBF/ZAK lookup, scheduling, or cloud-recording settings
- add `zoom-webhooks` when post-meeting cloud recording retrieval is required

Minimal raw-recording flow:

```cpp
JoinParam join_param;
join_param.userType = SDK_UT_WITHOUT_LOGIN;
auto& params = join_param.param.withoutloginuserJoin;
params.meetingNumber = meeting_number;
params.userName = "Recording Bot";
params.psw = meeting_password.c_str();
params.app_privilege_token = obf_token.c_str();

SDKError join_err = meeting_service->Join(join_param);
if (join_err != SDKERR_SUCCESS) {
    throw std::runtime_error("join_failed");
}

// In MEETING_STATUS_INMEETING callback:
auto* record_ctrl = meeting_service->GetMeetingRecordingController();
if (!record_ctrl) {
    throw std::runtime_error("recording_controller_unavailable");
}

if (record_ctrl->CanStartRawRecording() != SDKERR_SUCCESS) {
    throw std::runtime_error("raw_recording_not_permitted");
}

SDKError record_err = record_ctrl->StartRawRecording();
if (record_err != SDKERR_SUCCESS) {
    throw std::runtime_error("start_raw_recording_failed");
}

GetAudioRawdataHelper()->subscribe(new MyAudioDelegate());
```

Use **raw recording** when the bot must own PCM/YUV media or feed an AI pipeline directly.  
Use **cloud recording + webhooks** when the requirement is Zoom-managed MP4/M4A/transcript assets after the meeting.

**Official Documentation**: https://developers.zoom.us/docs/meeting-sdk/linux/  
**API Reference**: https://marketplacefront.zoom.us/sdk/meeting/linux/  
**Sample Repository (Raw Recording)**: https://github.com/zoom/meetingsdk-linux-raw-recording-sample  
**Sample Repository (Headless)**: https://github.com/zoom/meetingsdk-headless-linux-sample

## Quick Links

**New to Meeting SDK Linux? Follow this path:**

1. **[linux.md](linux.md)** - Quick start guide with complete workflow
2. **[concepts/high-level-scenarios.md](concepts/high-level-scenarios.md)** - Production bot architectures
3. **[meeting-sdk-bot.md](meeting-sdk-bot.md)** - Resilient bot with retry logic
4. **[references/linux-reference.md](references/linux-reference.md)** - Dependencies, Docker, CMake

**Common Use Cases:**
- **Transcription Bot** → [high-level-scenarios.md#scenario-1-transcription-bot](concepts/high-level-scenarios.md)
- **Recording Bot** → [high-level-scenarios.md#scenario-2-recording-bot](concepts/high-level-scenarios.md)
- **AI Meeting Assistant** → [high-level-scenarios.md#scenario-3-ai-meeting-assistant](concepts/high-level-scenarios.md)
- **Quality Monitoring** → [high-level-scenarios.md#scenario-4-monitoring-quality-bot](concepts/high-level-scenarios.md)
- **Auto-Join + Recording Bot** → [meeting-sdk-bot.md](meeting-sdk-bot.md) for raw recording orchestration, retry, and cloud-recording handoff

**Having issues?**
- Docker audio issues → [references/linux-reference.md#pulseaudio-setup](references/linux-reference.md)
- Raw recording permission denied → [meeting-sdk-bot.md#raw-recording-permission-denied](meeting-sdk-bot.md)
- Build errors → [references/linux-reference.md#troubleshooting](references/linux-reference.md)

## Routing Rule for Bots

If the user asks to build a bot that **automatically joins a Zoom meeting and records it**, start with
[meeting-sdk-bot.md](meeting-sdk-bot.md).

- Use **Meeting SDK Linux** for the visible participant, join flow, and raw recording control.
- Chain **zoom-rest-api** when the bot must fetch OBF/ZAK tokens, schedule meetings, or enable account-side recording settings.
- Chain **zoom-webhooks** when the requirement is Zoom cloud recording retrieval after meeting end.

## SDK Overview

The Zoom Meeting SDK for Linux is a **C++ library optimized for headless server environments**:
- **Headless Operation**: No GUI required, perfect for Docker/cloud
- **Raw Data Access**: YUV420 video, PCM audio at 32kHz
- **GLib Event Loop**: Async event handling for callbacks
- **Docker-Ready**: Pre-configured Dockerfiles for CentOS/Ubuntu
- **PulseAudio Integration**: Virtual audio devices for headless environments

### Key Differences from Video SDK

| Feature | Meeting SDK (Linux) | Video SDK |
|---------|-------------------|-----------|
| **Primary Use** | Join existing meetings as bot | Host custom video sessions |
| **Visibility** | Visible participant | Session participant |
| **UI** | Headless (no UI) | Optional custom UI |
| **Authentication** | JWT + OBF/ZAK for external meetings | JWT only |
| **Recording Control** | `StartRawRecording()` required | Direct raw data access |
| **Platform** | Linux only | Windows, macOS, iOS, Android |

## Prerequisites

### System Requirements
- **OS**: Ubuntu 22+, CentOS 8/9, Oracle Linux 8
- **Architecture**: x86_64
- **Compiler**: gcc/g++ with C++11 support
- **Build Tools**: cmake 3.16+

### Development Dependencies
```bash
# Ubuntu
apt-get install -y build-essential cmake \
    libx11-xcb1 libxcb-xfixes0 libxcb-shape0 libxcb-shm0 \
    libxcb-randr0 libxcb-image0 libxcb-keysyms1 libxcb-xtest0 \
    libglib2.0-dev libcurl4-openssl-dev pulseaudio

# CentOS
yum install -y cmake gcc gcc-c++ \
    libxcb-devel xcb-util-image xcb-util-keysyms \
    glib2-devel libcurl-devel pulseaudio
```

### Required Credentials
1. **Zoom Meeting SDK App** (Client ID & Secret) → [Create at Marketplace](https://marketplace.zoom.us/)
2. **JWT Token** → Generate from Client ID/Secret
3. **For External Meetings**: OBF token OR ZAK token → [Get via REST API](../references/bot-authentication.md)
4. **For Raw Recording**: Meeting Recording Token (optional) → [Get via API](https://developers.zoom.us/docs/meeting-sdk/apis/#operation/meetingLocalRecordingJoinToken)

## Quick Start

### 1. Download & Extract SDK

```bash
# Download from https://marketplace.zoom.us/
tar xzf zoom-meeting-sdk-linux_x86_64-{version}.tar

# Organize files
mkdir -p demo/include/h demo/lib/zoom_meeting_sdk
cp -r h/* demo/include/h/
cp lib*.so demo/lib/zoom_meeting_sdk/
cp -r qt_libs demo/lib/zoom_meeting_sdk/
cp translation.json demo/lib/zoom_meeting_sdk/json/

# Create required symlink
cd demo/lib/zoom_meeting_sdk && ln -s libmeetingsdk.so libmeetingsdk.so.1
```

### 2. Initialize & Auth

```cpp
#include "zoom_sdk.h"

USING_ZOOM_SDK_NAMESPACE

// Initialize SDK
InitParam init_params;
init_params.strWebDomain = "https://zoom.us";
init_params.enableLogByDefault = true;
init_params.rawdataOpts.audioRawDataMemoryMode = ZoomSDKRawDataMemoryModeHeap;
InitSDK(init_params);

// Authenticate with JWT
AuthContext auth_ctx;
auth_ctx.jwt_token = your_jwt_token;
CreateAuthService(&auth_service);
auth_service->SDKAuth(auth_ctx);
```

### 3. Join Meeting

```cpp
// In onAuthenticationReturn callback
void onAuthenticationReturn(AuthResult ret) {
    if (ret == AUTHRET_SUCCESS) {
        JoinParam join_param;
        join_param.userType = SDK_UT_WITHOUT_LOGIN;
        
        auto& params = join_param.param.withoutloginuserJoin;
        params.meetingNumber = 1234567890;
        params.userName = "Bot";
        params.psw = "password";
        params.isVideoOff = true;
        params.isAudioOff = false;
        
        meeting_service->Join(join_param);
    }
}
```

### 4. Access Raw Data

```cpp
// In onMeetingStatusChanged callback
void onMeetingStatusChanged(MeetingStatus status, int iResult) {
    if (status == MEETING_STATUS_INMEETING) {
        auto* record_ctrl = meeting_service->GetMeetingRecordingController();
        
        // Start raw recording (enables raw data access)
        if (record_ctrl->CanStartRawRecording() == SDKERR_SUCCESS) {
            record_ctrl->StartRawRecording();
            
            // Subscribe to audio
            auto* audio_helper = GetAudioRawdataHelper();
            audio_helper->subscribe(new MyAudioDelegate());
            
            // Subscribe to video
            IZoomSDKRenderer* video_renderer;
            createRenderer(&video_renderer, new MyVideoDelegate());
            video_renderer->setRawDataResolution(ZoomSDKResolution_720P);
            video_renderer->subscribe(user_id, RAW_DATA_TYPE_VIDEO);
        }
    }
}
```

## Key Features

| Feature | Description |
|---------|-------------|
| **Headless Operation** | No GUI, perfect for Docker/server deployments |
| **Raw Audio (PCM)** | Capture mixed or per-user audio at 32kHz |
| **Raw Video (YUV420)** | Capture video frames in contiguous planar format |
| **GLib Event Loop** | Async callback handling |
| **Docker Support** | Pre-built Dockerfiles for CentOS/Ubuntu |
| **PulseAudio Virtual Devices** | Audio in headless environments |
| **Breakout Rooms** | Programmatic breakout room management |
| **Chat** | Send/receive in-meeting chat |
| **Recording Control** | Local, cloud, and raw recording |

## Critical Gotchas & Best Practices

### ⚠️ CRITICAL: PulseAudio for Docker/Headless

**The #1 issue for raw audio in Docker:**

Raw audio requires PulseAudio and a config file, even in headless environments.

**Solution**:
```bash
# Install PulseAudio
apt-get install -y pulseaudio pulseaudio-utils

# Create config file
mkdir -p ~/.config
cat > ~/.config/zoomus.conf << EOF
[General]
system.audio.type=default
EOF

# Start PulseAudio with virtual devices
pulseaudio --start --exit-idle-time=-1
pactl load-module module-null-sink sink_name=virtual_speaker
pactl load-module module-null-sink sink_name=virtual_mic
```

See: [references/linux-reference.md#pulseaudio-setup](references/linux-reference.md)

### Raw Recording Permission Required

Unlike Video SDK, Meeting SDK requires explicit permission to access raw data:

```cpp
// MUST call StartRawRecording() first
auto* record_ctrl = meeting_service->GetMeetingRecordingController();

SDKError can_record = record_ctrl->CanStartRawRecording();
if (can_record == SDKERR_SUCCESS) {
    record_ctrl->StartRawRecording();
    // NOW you can subscribe to audio/video
} else {
    // Need: host/co-host status OR recording token
}
```

**Ways to get permission**:
1. Bot is host/co-host
2. Host grants recording permission
3. Use `recording_token` parameter (get via [REST API](https://developers.zoom.us/docs/meeting-sdk/apis/#operation/meetingLocalRecordingJoinToken))
4. Use `app_privilege_token` (OBF) when joining

### GLib Main Loop Required

SDK callbacks execute via GLib event loop:

```cpp
#include <glib.h>

// Setup main loop
GMainLoop* loop = g_main_loop_new(NULL, FALSE);

// Add timeout for periodic tasks
g_timeout_add_seconds(10, check_meeting_status, NULL);

// Run loop (blocks until quit)
g_main_loop_run(loop);
```

**Without GLib loop**: Callbacks never fire, join hangs indefinitely.

### Heap Memory Mode Recommended

Always use heap mode for raw data to avoid stack overflow with large frames:

```cpp
init_params.rawdataOpts.videoRawDataMemoryMode = ZoomSDKRawDataMemoryModeHeap;
init_params.rawdataOpts.shareRawDataMemoryMode = ZoomSDKRawDataMemoryModeHeap;
init_params.rawdataOpts.audioRawDataMemoryMode = ZoomSDKRawDataMemoryModeHeap;
```

### Thread Safety

SDK callbacks execute on SDK threads:
- Don't perform heavy operations in callbacks
- Don't call `CleanUPSDK()` from within callbacks
- Use thread-safe queues for data passing
- Use mutexes for shared state

## Production Architectures

### Transcription Bot

**See**: [concepts/high-level-scenarios.md#scenario-1](concepts/high-level-scenarios.md)

```
Join Meeting → StartRawRecording → Subscribe Audio → 
Stream to AssemblyAI/Whisper → Generate Real-time Transcript
```

### Recording Bot

**See**: [concepts/high-level-scenarios.md#scenario-2](concepts/high-level-scenarios.md)

```
Join Meeting → StartRawRecording → Subscribe Audio+Video → 
Write YUV+PCM → FFmpeg Merge → Upload to Storage
```

### AI Meeting Assistant

**See**: [concepts/high-level-scenarios.md#scenario-3](concepts/high-level-scenarios.md)

```
Join Meeting → Real-time Transcription → AI Analysis → 
Extract Action Items → Generate Summary
```

## Sample Applications

**Official Repositories**:

| Sample | Description | Link |
|--------|-------------|------|
| **Raw Recording Sample** | Traditional C++ approach with config.txt | [GitHub](https://github.com/zoom/meetingsdk-linux-raw-recording-sample) |
| **Headless Sample** | Modern TOML-based with CLI, Docker Compose | [GitHub](https://github.com/zoom/meetingsdk-headless-linux-sample) |

**What Each Demonstrates**:

- **Raw Recording Sample**: Complete raw data workflow, PulseAudio setup, Docker multi-distro support
- **Headless Sample**: AssemblyAI integration, Anthropic AI, production-ready config management

## Documentation Library

### Core Concepts
- **[linux.md](linux.md)** - Quick start & core workflow
- **[concepts/high-level-scenarios.md](concepts/high-level-scenarios.md)** - Production bot architectures
- **[meeting-sdk-bot.md](meeting-sdk-bot.md)** - Resilient bot with retry logic

### Platform Reference
- **[references/linux-reference.md](references/linux-reference.md)** - Dependencies, CMake, Docker, troubleshooting

### Authentication
- **[../references/authorization.md](../references/authorization.md)** - SDK JWT generation
- **[../references/bot-authentication.md](../references/bot-authentication.md)** - Bot token types (ZAK, OBF, JWT)

### Advanced Features
- **[../references/breakout-rooms.md](../references/breakout-rooms.md)** - Programmatic breakout rooms
- **[../references/ai-companion.md](../references/ai-companion.md)** - AI Companion controls

## Common Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| **No audio in Docker** | Missing PulseAudio config | Create `~/.config/zoomus.conf` |
| **Raw recording denied** | No permission | Use host/co-host OR recording token |
| **Callbacks not firing** | Missing GLib main loop | Add `g_main_loop_run()` |
| **Build errors (XCB)** | Missing X11 libraries | Install libxcb packages |
| **Segfault on auth** | OpenSSL version mismatch | Install libssl1.1 |

**Complete troubleshooting**: [references/linux-reference.md#troubleshooting](references/linux-reference.md)

## Resources

- **Official Docs**: https://developers.zoom.us/docs/meeting-sdk/linux/
- **API Reference**: https://marketplacefront.zoom.us/sdk/meeting/linux/
- **Dev Forum**: https://devforum.zoom.us/
- **GitHub Samples**: 
  - https://github.com/zoom/meetingsdk-linux-raw-recording-sample
  - https://github.com/zoom/meetingsdk-headless-linux-sample

---

**Need help?** Start with [linux.md](linux.md) for quick start, then explore [high-level-scenarios.md](concepts/high-level-scenarios.md) for production patterns.

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
