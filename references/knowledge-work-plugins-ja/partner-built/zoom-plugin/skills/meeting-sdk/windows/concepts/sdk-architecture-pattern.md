# SDK アーキテクチャパターン: ユニバーサル実装方式

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/concepts/sdk-architecture-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/concepts/sdk-architecture-pattern.md`

# SDK アーキテクチャパターン: ユニバーサル実装方式

## コアコンセプト

Zoom Windows Meeting SDK は、全ての機能に適用される **一貫した建築パターン** を追記します。このパターンを理解したら、`.h` ヘッダーファイルを読み込むだけで、ANY の機能を実行できます。

---

## ユニバーサルパターン

それぞれのSDK機能は、この3ステップパターンに従っています。

### 1. コントローラー/ヘルパー(単板パターン)を手に入れよう

``````text
// パターン: meetingService->Get[Feature]Controller()
IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();
IMeetingChatController* chatCtrl = meetingService->GetMeetingChatController();
IMeetingVideoController* videoCtrl = meetingService->GetMeetingVideoController();
``````

### 2. イベントリスナーインターフェイス(Observer Pattern)の実装

``````text
// パターン: I[特徴]イベントまたはI[特徴]CtrlEvent
class MyAudioListener : public IMeetingAudioCtrlEvent {
    void onUserAudioStatusChange(IList<IUserAudioStatus*>* lstAudioStatusChange) override {
        // オーディオイベントへの反応
    }
    // ... 純粋な仮想メソッドをすべて実装する
};
``````

### 3. リスナーを登録し、コントローラーメソッドを使用する

``````text
// パターン: コントローラー->SetEvent(listener) は、メソッドを呼び出します
audioCtrl->SetEvent(new MyAudioListener());
audioCtrl->MuteAudio(userId, true);  // 機能の使用
``````

---

## 完全なアーキテクチャの概要

### シングルトンサービス

**トップレベルのサービス**(グローバル機能で作成)

``````text
// 認証サービス(JWT、ユーザログイン)
IAuthService* authService;
CreateAuthService(&authService);

// 会議サービス(共同、退去、アクセス機能)
IMeetingService* meetingService;
CreateMeetingService(&meetingService);
``````

### 機能コントローラー(35+あり)

**すべてのコントローラー** 通るアクセス `IMeetingService->Get[Feature]Controller()` :

``````text
// オーディオ機能
IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();

// ビデオ機能
IMeetingVideoController* videoCtrl = meetingService->GetMeetingVideoController();

// チャット機能
IMeetingChatController* chatCtrl = meetingService->GetMeetingChatController();

// 参加者管理
IMeetingParticipantsController* participantsCtrl = meetingService->GetMeetingParticipantsController();

// 記録機能
IMeetingRecordingController* recordingCtrl = meetingService->GetMeetingRecordingController();

// スクリーン共有
IMeetingShareController* shareCtrl = meetingService->GetMeetingShareController();

// 待合室
IMeetingWaitingRoomController* waitingRoomCtrl = meetingService->GetMeetingWaitingRoomController();

// Webinarの特徴
IMeetingWebinarController* webinarCtrl = meetingService->GetMeetingWebinarController();

// ブレイクアウトルーム
IMeetingBOController* boCtrl = meetingService->GetMeetingBOController();

// AIコンパニオン
IMeetingAICompanionController* aiCtrl = meetingService->GetMeetingAICompanionController();

// Q&A
IMeetingQAController* qaCtrl = meetingService->GetMeetingQAController();

// ポーリング
IMeetingPollingController* pollingCtrl = meetingService->GetMeetingPollingController();

// ホワイトボード
IMeetingWhiteboardController* whiteboardCtrl = meetingService->GetMeetingWhiteboardController();

// 閉鎖したキャプション
IClosedCaptionController* captionCtrl = meetingService->GetMeetingClosedCaptionController();

// ライブストリーミング
IMeetingLiveStreamController* liveStreamCtrl = meetingService->GetMeetingLiveStreamController();

// 絵文字の反応
IEmojiReactionController* emojiCtrl = meetingService->GetMeetingEmojiReactionController();

// 通訳
IMeetingInterpretationController* interpretCtrl = meetingService->GetMeetingInterpretationController();

// リモートサポート
IMeetingRemoteSupportController* remoteSupportCtrl = meetingService->GetMeetingRemoteSupportController();

// 暗号化
IMeetingEncryptionController* encryptionCtrl = meetingService->GetInMeetingEncryptionController();

// コントローラーは15以上のコントローラーです!
``````

**完全リスト**(SDK v6.7.2 の35コントローラー)
1. `GetMeetingAudioController()` - オーディオミュート/無ミュート
2. `GetMeetingVideoController()` - ビデオの開始/停止
3. `GetMeetingShareController()` - スクリーン共有
4. `GetMeetingChatController()` - ミーティングチャット
5. `GetMeetingParticipantsController()` - 参加管理
6. `GetMeetingRecordingController()` - 記録/データの抽出
7. `GetMeetingWaitingRoomController()` - 待合室管理
8. `GetMeetingWebinarController()` - Webinar の機能
9. `GetMeetingBOController()` - ブレイクアウトルーム
10. `GetMeetingAICompanionController()` - AI機能
11. `GetMeetingQAController()` - Q&A管理
12. `GetMeetingPollingController()` - ポル/シュルヴェース
13. `GetMeetingWhiteboardController()` - ホワイトボード
14. `GetMeetingClosedCaptionController()` - キャプション
15. `GetMeetingLiveStreamController()` - ライブストリーミング
16. `GetMeetingEmojiReactionController()` - 絵文字の反応
17. `GetMeetingInterpretationController()` - 言語通訳
18. `GetMeetingSignInterpretationController()` - 署名言語
19. `GetMeetingRemoteSupportController()` - リモートサポート
20. `GetMeetingEncryptionController()` - E2E 暗号化
21. `GetMeetingRawArchivingController()` - 生のアーカイブ
22. `GetMeetingReminderController()` - 会議のリマインダー
23. `GetMeetingSmartSummaryController()` - スマートサマリー(非推奨)
24. `GetUIController()` - UI 制御
25. `GetAnnotationController()` - 注釈
26. `GetMeetingRemoteController()` - リモートコントロール
27. `GetH323Helper()` - H.323 サポート
28. `GetMeetingPhoneHelper()` - 電話ダイヤルイン
29. `GetMeetingRealNameAuthController()` - 実名auth
30. `GetMeetingAANController()` - 自動通知の承認
31. `GetMeetingImmersiveController()` - 没入型ビュー
32. `GetMeetingDocsController()` - 書類
33. `GetMeetingIndicatorController()` - 会議指標
34. `GetMeetingProductionStudioController()` - 生産スタジオ
35. 今後は、より未来のバージョンで...

---

## ディープ・ダイブ: オーディオ機能例

パターンを演じるために、オーディオミュート/アンミュートを実行してみましょう。

### ステップ1:ヘッダファイルを読む

開園 `SDK/x64/h/meeting_service_components/meeting_audio_interface.h` :

``````text
// イベントリスナーインターフェイス
class IMeetingAudioCtrlEvent {
public:
    virtual void onUserAudioStatusChange(IList<IUserAudioStatus*>* lstAudioStatusChange) = 0;
    virtual void onUserActiveAudioChange(IList<unsigned int>* plstActiveAudioUser) = 0;
    // ... コールバックメソッド
};

// コントローラーインターフェイス
class IMeetingAudioController {
public:
    virtual SDKError SetEvent(IMeetingAudioCtrlEvent* pEvent) = 0;
    virtual SDKError JoinVoip() = 0;
    virtual SDKError MuteAudio(unsigned int userid, bool allowUnmuteBySelf = true) = 0;
    virtual SDKError UnMuteAudio(unsigned int userid) = 0;
    // ... より多くの制御方法
};
``````

### ステップ2:イベントリスナーの実装

**AudioEventListener.h**:
``````text
#pragma once
#include <windows.h>
#include <cstdint>
#include <meeting_service_components/meeting_audio_interface.h>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

class AudioEventListener : public IMeetingAudioCtrlEvent {
public:
    // IMeetingAudioCtrlEvent からすべての純粋な仮想メソッドを実装
    void onUserAudioStatusChange(IList<IUserAudioStatus*>* lstAudioStatusChange) override;
    void onUserActiveAudioChange(IList<unsigned int>* plstActiveAudioUser) override;
    void onHostRequestStartAudio(IRequestStartAudioHandler* handler) override;
    void onMuteOnEntryStatusChange(bool bEnabled) override;
    // ... 必要なすべてのメソッドを実装する
};
``````

**AudioEventListener.cpp**:
``````text
#include "AudioEventListener.h"

void AudioEventListener::onUserAudioStatusChange(IList<IUserAudioStatus*>* lstAudioStatusChange) {
    if (!lstAudioStatusChange) return;
    
    int count = lstAudioStatusChange->GetCount();
    for (int i = 0; i < count; i++) {
        IUserAudioStatus* audioStatus = lstAudioStatusChange->GetItem(i);
        unsigned int userId = audioStatus->GetUserId();
        AudioStatus status = audioStatus->GetStatus();
        
        std::cout << "[AUDIO] User " << userId << " status changed: " << status << std::endl;
    }
}

void AudioEventListener::onUserActiveAudioChange(IList<unsigned int>* plstActiveAudioUser) {
    if (!plstActiveAudioUser) return;
    
    int count = plstActiveAudioUser->GetCount();
    std::cout << "[AUDIO] Active speakers: " << count << std::endl;
}

void AudioEventListener::onHostRequestStartAudio(IRequestStartAudioHandler* handler) {
    std::cout << "[AUDIO] Host requests unmute" << std::endl;
    // ロジックに基づくオートアクセプトまたは無視
    if (handler) {
        handler->Accept();  // またはハンドラ->Ignore()
    }
}

void AudioEventListener::onMuteOnEntryStatusChange(bool bEnabled) {
    std::cout << "[AUDIO] Mute on entry: " << (bEnabled ? "enabled" : "disabled") << std::endl;
}
``````

### ステップ3:機能を使用する

**main.cpp**:
``````text
void SetupAudioFeatures() {
    // 1. コントローラー(シングルトン)を入手
    IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();
    if (!audioCtrl) {
        std::cerr << "Failed to get audio controller" << std::endl;
        return;
    }
    
    // 2. イベントリスナーの設定
    audioCtrl->SetEvent(new AudioEventListener());
    
    // 3. コントローラーメソッドを使用する
    
    // 音声(VoIPに接続する)
    SDKError err = audioCtrl->JoinVoip();
    if (err == SDKERR_SUCCESS) {
        std::cout << "[AUDIO] Joined VoIP successfully" << std::endl;
    }
    
    // 自分でミュート (userId = 0 または独自のユーザ ID)
    audioCtrl->MuteAudio(0, true);
    std::cout << "[AUDIO] Muted self" << std::endl;
    
    // 自分で無事
    audioCtrl->UnMuteAudio(0);
    std::cout << "[AUDIO] Unmuted self" << std::endl;
    
    // 参加者全員をミュート(ホストのみ、userId = 0)
    audioCtrl->MuteAudio(0, false);  // false = 自己のミュートを許可しない
    std::cout << "[AUDIO] Muted all participants" << std::endl;
}
``````

---

## パターンは、任意の機能に適用

### 例:チャットの実装

**ステップ1:ヘッダーを読みます** (`meeting_chat_interface.h`)

``````text
class IMeetingChatCtrlEvent {
    virtual void onChatMsgNotification(IChatMsgInfo* chatMsg) = 0;
    // ... より多くの方法
};

class IMeetingChatController {
    virtual SDKError SetEvent(IMeetingChatCtrlEvent* pEvent) = 0;
    virtual SDKError SendChatTo(const wchar_t* receiver, const wchar_t* content) = 0;
    // ... より多くの方法
};
``````

**ステップ2:リスナーの実装**

``````text
class ChatEventListener : public IMeetingChatCtrlEvent {
    void onChatMsgNotification(IChatMsgInfo* chatMsg) override {
        std::wcout << L"[CHAT] From: " << chatMsg->GetSenderDisplayName() 
                   << L", Message: " << chatMsg->GetContent() << std::endl;
    }
};
``````

**ステップ3:それを使用する**

``````text
IMeetingChatController* chatCtrl = meetingService->GetMeetingChatController();
chatCtrl->SetEvent(new ChatEventListener());
chatCtrl->SendChatTo(L"everyone", L"Hello from bot!");
``````

### 例:画面共有検出の実装

**ステップ1:ヘッダーを読みます** (`meeting_sharing_interface.h`)

``````text
class IMeetingShareCtrlEvent {
    virtual void onSharingStatus(SharingStatus status, unsigned int userId) = 0;
};
``````

**ステップ2:リスナーの実装**

``````text
class ShareEventListener : public IMeetingShareCtrlEvent {
    void onSharingStatus(SharingStatus status, unsigned int userId) override {
        if (status == Sharing_Self_Send_Begin) {
            std::cout << "[SHARE] User " << userId << " started sharing" << std::endl;
        } else if (status == Sharing_Self_Send_End) {
            std::cout << "[SHARE] User " << userId << " stopped sharing" << std::endl;
        }
    }
};
``````

**ステップ3:それを使用する**

``````text
IMeetingShareController* shareCtrl = meetingService->GetMeetingShareController();
shareCtrl->SetEvent(new ShareEventListener());
``````

---

## 主要建築の洞察

### 1. コントローラーは単トンです

各コントローラーは、アクセスされたシングルトンです `meetingService` :

``````text
// 常に SAME インスタンスを返す
IMeetingAudioController* ctrl1 = meetingService->GetMeetingAudioController();
IMeetingAudioController* ctrl2 = meetingService->GetMeetingAudioController();
// ctrl1 == ctrl2 (同じポインター)
``````

**こんなことなぜ** : 周りのポインタを渡すことなく、コード内のどこでもコントローラーを入手できます。

### 2. イベントリスナーは、Observerパターンを使用する

``````text
// SDKは内部でリスナーを維持します
audioCtrl->SetEvent(new AudioEventListener());

// イベントが発生したときにSDK呼び出しリスナーメソッド
// 自分では、このメソッドを呼びません!
``````

**こんなことなぜ** : SDKはリスナーのライフサイクルを管理します。 `new` を使用して、SDK のクリーンアップを実行します。

### 3. コントローラーは行為およびキーリーを両方持って来ます

**アクション** (変更状態):
``````text
audioCtrl->MuteAudio(userId, true);        // 何か
chatCtrl->SendChatTo(L"user", L"hello");   // 何か
``````

**キューリー**(情報項目):
``````text
bool isMuted = audioCtrl->IsAudioMuted(userId);    // 情報の取得
bool isHost = participantsCtrl->IsHost(userId);     // 情報の取得
``````

### 4. SDK App のタイプによる機能可用性の Varies

特定の権限を必要とする機能:

``````text
// 録音には、特別なSDKアプリの型が必要です
IMeetingRecordingController* recordingCtrl = meetingService->GetMeetingRecordingController();
if (recordingCtrl) {
    SDKError canRecord = recordingCtrl->CanStartRawRecording();
    if (canRecord == SDKERR_SUCCESS) {
        recordingCtrl->StartRawRecording();
    } else {
        // 利用不可(アプリの種類が不十分で、アクセス権限が不足している)
    }
}
``````

---

## どんな機能も実装する方法(普遍的なレシピ)

### 成功のためのレシピ:

1. **ヘッダファイルを見つける**:
   - 見る `SDK/x64/h/meeting_service_components/`
   - ファイルの名前: `meeting_[feature]_interface.h`
   - 例: `meeting_audio_interface.h` , `meeting_chat_interface.h`

2. **インターフェイスを特定する**:
   - `I[Feature]Event` または `I[Feature]CtrlEvent` を検索します。(コールバックの場合)
   - おすすめ `I[Feature]Controller` (アクション/クエリ)

3. **イベントリスナーの実装**:
   - `I[Feature]Event` から継承するクラスを作成する
   - 純粋な仮想メソッドをすべて実装する([インターフェース方法ガイド](../references/interface-methods.md)を使用します)
   - イベント火災時にログを追加

4. **コントローラーを入手**:
   - コールセンター `meetingService->Get[Feature]Controller()`
   - チェック `nullptr` (定員に達しません)

5. **リスナーを登録し、使用**:
   - コールセンター `controller->SetEvent(new YourListener())`
   - 機能を使用するコールコントローラメソッド

6. **増分テスト**:
   - イベントログのみで開始
   - 火災を正しく確認
   - アクションメソッドを一度に1つ追加する

---

## 完全な作業例:ミュートボット

ホストのunmuteリクエストに結合して応答するときに、このボットオートミュート:

``````text
#include <windows.h>
#include <cstdint>
#include <meeting_service_components/meeting_audio_interface.h>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

class MuteBotAudioListener : public IMeetingAudioCtrlEvent {
private:
    IMeetingAudioController* audioCtrl;
    
public:
    MuteBotAudioListener(IMeetingAudioController* ctrl) : audioCtrl(ctrl) {}
    
    void onUserAudioStatusChange(IList<IUserAudioStatus*>* lstAudioStatusChange) override {
        // デバッグのためのログだけ
        std::cout << "[AUDIO] Audio status changed" << std::endl;
    }
    
    void onUserActiveAudioChange(IList<unsigned int>* plstActiveAudioUser) override {
        // ボットが不要
    }
    
    void onHostRequestStartAudio(IRequestStartAudioHandler* handler) override {
        std::cout << "[AUDIO] Host requested unmute - auto accepting" << std::endl;
        if (handler) {
            handler->Accept();  // ホストリクエストを自動的に受け入れる
        }
    }
    
    void onMuteOnEntryStatusChange(bool bEnabled) override {
        std::cout << "[AUDIO] Mute on entry: " << bEnabled << std::endl;
    }
};

void SetupMuteBot() {
    // オーディオコントローラーを入手
    IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();
    if (!audioCtrl) return;
    
    // イベントリスナーを登録する
    audioCtrl->SetEvent(new MuteBotAudioListener(audioCtrl));
    
    // 参加する
    audioCtrl->JoinVoip();
    
    // すぐに自家をミュート
    audioCtrl->MuteAudio(0, true);
    
    std::cout << "[BOT] Mute bot active - will auto-accept host unmute requests" << std::endl;
}
``````

---

## 高度なパターン:複数の機能統合

実際のボットは、通常複数のコントローラーを使用します。

``````text
void SetupAdvancedBot() {
    // 音声:参加時にオートミュート
    IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();
    audioCtrl->SetEvent(new AudioEventListener());
    audioCtrl->JoinVoip();
    audioCtrl->MuteAudio(0, true);
    
    // ビデオ: ビデオを離れて保って下さい
    IMeetingVideoController* videoCtrl = meetingService->GetMeetingVideoController();
    videoCtrl->SetEvent(new VideoEventListener());
    // isVideoOff = true と結合したときにデフォルトでビデオオフ
    
    // チャット: コマンドの応答
    IMeetingChatController* chatCtrl = meetingService->GetMeetingChatController();
    chatCtrl->SetEvent(new ChatCommandListener());
    chatCtrl->SendChatTo(L"everyone", L"Bot is ready!");
    
    // 参加者:参加・リーダーのトラック
    IMeetingParticipantsController* participantsCtrl = meetingService->GetMeetingParticipantsController();
    participantsCtrl->SetEvent(new ParticipantsEventListener());
    
    // レコーディング: キャプチャミーティング
    IMeetingRecordingController* recordingCtrl = meetingService->GetMeetingRecordingController();
    if (recordingCtrl->CanStartRawRecording() == SDKERR_SUCCESS) {
        recordingCtrl->StartRawRecording();
    }
}
``````

---

## すべてのコントローラーを渡る共通のパターン

### パターン1:使用前に空室状況をチェック

``````text
IMeetingRecordingController* ctrl = meetingService->GetMeetingRecordingController();
if (ctrl) {  // コントローラーが存在します
    SDKError canUse = ctrl->CanStartRawRecording();
    if (canUse == SDKERR_SUCCESS) {  // 利用できる特徴
        ctrl->StartRawRecording();
    }
}
``````

### パターン2:ユーザーID = 0 多くの場合、「自己」を意味します

``````text
audioCtrl->MuteAudio(0, true);      // ミュートセルフ
audioCtrl->MuteAudio(userId, true); // 特定のユーザーをミュート
``````

### パターン3:イベントリスナーはオプションです

``````text
// 一部の機能ではイベントリスナーなしで動作します
IMeetingChatController* chatCtrl = meetingService->GetMeetingChatController();
// メッセージを送信するだけで、SetEvent() が不要な場合は、受信しない
chatCtrl->SendChatTo(L"everyone", L"Hello");
``````

### パターン4: IList `&lt;T>` コレクション

``````text
IList<unsigned int>* participantList = participantsCtrl->GetParticipantsList();
int count = participantList->GetCount();
for (int i = 0; i < count; i++) {
    unsigned int userId = participantList->GetItem(i);
    // userId を使う
}
``````

---

## 問題への対処

### コントローラーはnullptrです

**原因** : 本SDKアプリの種類やミーティング状態に利用できない機能

**解決方法**: 
- 会議にいるかどうか確認 ( `MEETING_STATUS_INMEETING` )
- Zoom MarketplaceでSDKアプリの許可を確認する
- ホスト/ホストのみに使用できるコントローラ

### SetEvent() 何もしない

**原因** : Windows メッセージのループを忘れた場合

**解決方法** : 参照 [Windowsメッセージループガイド](../troubleshooting/windows-message-loop.md)

### メソッドの返し SDKERR_WRONG_USAGE

**原因** : 不十分な時間または不十分な権限で呼び出される

**解決方法**:
- 前提条件のメソッドのドキュメントをチェック
- 正しい会議状態にあることを確認してください
- ホスト/ホスト/ホスト/ホスト(必須)かどうかをチェックする

---

## 概要:普遍的な方式

``````text
1. ヘッダーファイル → I[Feature] コントローラーと I[Feature] を検索します。イベント
2. イベントリスナーの実装 → I[Feature]Event では、全てのメソッドを実装
3. コントローラー → ミーティングサービス->Get[Feature]Controller() を取得する
4. リスナー登録 → コントローラ->SetEvent(新しい YourListener()))
5. 機能を使用する → コールコントローラメソッド
``````

**こちらのパターンは、35以上のコントローラーで動作します!**

---

## 次の手順

- すべての利用可能なコントローラーをブラウズ: `SDK/x64/h/meeting_service_interface.h` (ライン1103-1314)
- 実装したい機能を選ぶ
- ヘッダーを検索 `SDK/x64/h/meeting_service_components/`
- 上記ユニバーサルパターンをフォロー

---

## 関連文書

- [インターフェース方法ガイド](../references/interface-methods.md) - イベントリスナーの実装方法
- [認証パターン](../examples/authentication-pattern.md) - 会議の入手方法
- [未加工ビデオ捕獲](../examples/raw-video-capture.md) - 録画コントローラーの使用例
- [Windowsメッセージループ](../troubleshooting/windows-message-loop.md) - コールバックの必要

---

**更新履歴** : Zoomウィンドウ会議SDK v6.7.2.26830に基づく

---

<details>
<summary>原文を開く</summary>

````text
# SDK Architecture Pattern: The Universal Implementation Formula

## Core Concept

The Zoom Windows Meeting SDK follows a **consistent architectural pattern** that applies to EVERY feature. Once you understand this pattern, you can implement ANY feature just by reading the `.h` header files.

---

## The Universal Pattern

Every SDK feature follows this 3-step pattern:

### 1. Get the Controller/Helper (Singleton Pattern)

```cpp
// Pattern: meetingService->Get[Feature]Controller()
IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();
IMeetingChatController* chatCtrl = meetingService->GetMeetingChatController();
IMeetingVideoController* videoCtrl = meetingService->GetMeetingVideoController();
```

### 2. Implement the Event Listener Interface (Observer Pattern)

```cpp
// Pattern: I[Feature]Event or I[Feature]CtrlEvent
class MyAudioListener : public IMeetingAudioCtrlEvent {
    void onUserAudioStatusChange(IList<IUserAudioStatus*>* lstAudioStatusChange) override {
        // React to audio events
    }
    // ... implement all pure virtual methods
};
```

### 3. Register Listener and Use Controller Methods

```cpp
// Pattern: controller->SetEvent(listener), then call methods
audioCtrl->SetEvent(new MyAudioListener());
audioCtrl->MuteAudio(userId, true);  // Use feature
```

---

## Complete Architecture Overview

### The Singleton Services

**Top-level services** (created via global functions):

```cpp
// Authentication Service (JWT, user login)
IAuthService* authService;
CreateAuthService(&authService);

// Meeting Service (join, leave, access features)
IMeetingService* meetingService;
CreateMeetingService(&meetingService);
```

### Feature Controllers (35+ Available)

**All controllers** are accessed through `IMeetingService->Get[Feature]Controller()`:

```cpp
// Audio features
IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();

// Video features
IMeetingVideoController* videoCtrl = meetingService->GetMeetingVideoController();

// Chat features
IMeetingChatController* chatCtrl = meetingService->GetMeetingChatController();

// Participants management
IMeetingParticipantsController* participantsCtrl = meetingService->GetMeetingParticipantsController();

// Recording features
IMeetingRecordingController* recordingCtrl = meetingService->GetMeetingRecordingController();

// Screen sharing
IMeetingShareController* shareCtrl = meetingService->GetMeetingShareController();

// Waiting room
IMeetingWaitingRoomController* waitingRoomCtrl = meetingService->GetMeetingWaitingRoomController();

// Webinar features
IMeetingWebinarController* webinarCtrl = meetingService->GetMeetingWebinarController();

// Breakout rooms
IMeetingBOController* boCtrl = meetingService->GetMeetingBOController();

// AI Companion
IMeetingAICompanionController* aiCtrl = meetingService->GetMeetingAICompanionController();

// Q&A
IMeetingQAController* qaCtrl = meetingService->GetMeetingQAController();

// Polling
IMeetingPollingController* pollingCtrl = meetingService->GetMeetingPollingController();

// Whiteboard
IMeetingWhiteboardController* whiteboardCtrl = meetingService->GetMeetingWhiteboardController();

// Closed captions
IClosedCaptionController* captionCtrl = meetingService->GetMeetingClosedCaptionController();

// Live streaming
IMeetingLiveStreamController* liveStreamCtrl = meetingService->GetMeetingLiveStreamController();

// Emoji reactions
IEmojiReactionController* emojiCtrl = meetingService->GetMeetingEmojiReactionController();

// Interpretation
IMeetingInterpretationController* interpretCtrl = meetingService->GetMeetingInterpretationController();

// Remote support
IMeetingRemoteSupportController* remoteSupportCtrl = meetingService->GetMeetingRemoteSupportController();

// Encryption
IMeetingEncryptionController* encryptionCtrl = meetingService->GetInMeetingEncryptionController();

// ... and 15+ more controllers!
```

**Complete list** (35 controllers as of SDK v6.7.2):
1. `GetMeetingAudioController()` - Audio mute/unmute
2. `GetMeetingVideoController()` - Video start/stop
3. `GetMeetingShareController()` - Screen sharing
4. `GetMeetingChatController()` - Meeting chat
5. `GetMeetingParticipantsController()` - Participant management
6. `GetMeetingRecordingController()` - Recording/raw data
7. `GetMeetingWaitingRoomController()` - Waiting room management
8. `GetMeetingWebinarController()` - Webinar features
9. `GetMeetingBOController()` - Breakout rooms
10. `GetMeetingAICompanionController()` - AI features
11. `GetMeetingQAController()` - Q&A management
12. `GetMeetingPollingController()` - Polls/surveys
13. `GetMeetingWhiteboardController()` - Whiteboard
14. `GetMeetingClosedCaptionController()` - Captions
15. `GetMeetingLiveStreamController()` - Live streaming
16. `GetMeetingEmojiReactionController()` - Emoji reactions
17. `GetMeetingInterpretationController()` - Language interpretation
18. `GetMeetingSignInterpretationController()` - Sign language
19. `GetMeetingRemoteSupportController()` - Remote support
20. `GetMeetingEncryptionController()` - E2E encryption
21. `GetMeetingRawArchivingController()` - Raw archiving
22. `GetMeetingReminderController()` - Meeting reminders
23. `GetMeetingSmartSummaryController()` - Smart summary (deprecated)
24. `GetUIController()` - UI controls
25. `GetAnnotationController()` - Annotations
26. `GetMeetingRemoteController()` - Remote control
27. `GetH323Helper()` - H.323 support
28. `GetMeetingPhoneHelper()` - Phone dial-in
29. `GetMeetingRealNameAuthController()` - Real name auth
30. `GetMeetingAANController()` - Auto Accept Notification
31. `GetMeetingImmersiveController()` - Immersive view
32. `GetMeetingDocsController()` - Documents
33. `GetMeetingIndicatorController()` - Meeting indicators
34. `GetMeetingProductionStudioController()` - Production studio
35. And more in future versions...

---

## Deep Dive: Audio Feature Example

Let's implement audio mute/unmute to demonstrate the pattern:

### Step 1: Read the Header File

Open `SDK/x64/h/meeting_service_components/meeting_audio_interface.h`:

```cpp
// The event listener interface
class IMeetingAudioCtrlEvent {
public:
    virtual void onUserAudioStatusChange(IList<IUserAudioStatus*>* lstAudioStatusChange) = 0;
    virtual void onUserActiveAudioChange(IList<unsigned int>* plstActiveAudioUser) = 0;
    // ... more callback methods
};

// The controller interface
class IMeetingAudioController {
public:
    virtual SDKError SetEvent(IMeetingAudioCtrlEvent* pEvent) = 0;
    virtual SDKError JoinVoip() = 0;
    virtual SDKError MuteAudio(unsigned int userid, bool allowUnmuteBySelf = true) = 0;
    virtual SDKError UnMuteAudio(unsigned int userid) = 0;
    // ... more control methods
};
```

### Step 2: Implement the Event Listener

**AudioEventListener.h**:
```cpp
#pragma once
#include <windows.h>
#include <cstdint>
#include <meeting_service_components/meeting_audio_interface.h>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

class AudioEventListener : public IMeetingAudioCtrlEvent {
public:
    // Implement ALL pure virtual methods from IMeetingAudioCtrlEvent
    void onUserAudioStatusChange(IList<IUserAudioStatus*>* lstAudioStatusChange) override;
    void onUserActiveAudioChange(IList<unsigned int>* plstActiveAudioUser) override;
    void onHostRequestStartAudio(IRequestStartAudioHandler* handler) override;
    void onMuteOnEntryStatusChange(bool bEnabled) override;
    // ... implement all other required methods
};
```

**AudioEventListener.cpp**:
```cpp
#include "AudioEventListener.h"

void AudioEventListener::onUserAudioStatusChange(IList<IUserAudioStatus*>* lstAudioStatusChange) {
    if (!lstAudioStatusChange) return;
    
    int count = lstAudioStatusChange->GetCount();
    for (int i = 0; i < count; i++) {
        IUserAudioStatus* audioStatus = lstAudioStatusChange->GetItem(i);
        unsigned int userId = audioStatus->GetUserId();
        AudioStatus status = audioStatus->GetStatus();
        
        std::cout << "[AUDIO] User " << userId << " status changed: " << status << std::endl;
    }
}

void AudioEventListener::onUserActiveAudioChange(IList<unsigned int>* plstActiveAudioUser) {
    if (!plstActiveAudioUser) return;
    
    int count = plstActiveAudioUser->GetCount();
    std::cout << "[AUDIO] Active speakers: " << count << std::endl;
}

void AudioEventListener::onHostRequestStartAudio(IRequestStartAudioHandler* handler) {
    std::cout << "[AUDIO] Host requests unmute" << std::endl;
    // Auto-accept or ignore based on your logic
    if (handler) {
        handler->Accept();  // or handler->Ignore()
    }
}

void AudioEventListener::onMuteOnEntryStatusChange(bool bEnabled) {
    std::cout << "[AUDIO] Mute on entry: " << (bEnabled ? "enabled" : "disabled") << std::endl;
}
```

### Step 3: Use the Feature

**main.cpp**:
```cpp
void SetupAudioFeatures() {
    // 1. Get the controller (singleton)
    IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();
    if (!audioCtrl) {
        std::cerr << "Failed to get audio controller" << std::endl;
        return;
    }
    
    // 2. Set event listener
    audioCtrl->SetEvent(new AudioEventListener());
    
    // 3. Use controller methods
    
    // Join audio (connect to VoIP)
    SDKError err = audioCtrl->JoinVoip();
    if (err == SDKERR_SUCCESS) {
        std::cout << "[AUDIO] Joined VoIP successfully" << std::endl;
    }
    
    // Mute yourself (userId = 0 or your own user ID)
    audioCtrl->MuteAudio(0, true);
    std::cout << "[AUDIO] Muted self" << std::endl;
    
    // Unmute yourself
    audioCtrl->UnMuteAudio(0);
    std::cout << "[AUDIO] Unmuted self" << std::endl;
    
    // Mute all participants (host only, userId = 0 for all)
    audioCtrl->MuteAudio(0, false);  // false = don't allow self-unmute
    std::cout << "[AUDIO] Muted all participants" << std::endl;
}
```

---

## The Pattern Applied to ANY Feature

### Example: Implementing Chat

**Step 1: Read header** (`meeting_chat_interface.h`)

```cpp
class IMeetingChatCtrlEvent {
    virtual void onChatMsgNotification(IChatMsgInfo* chatMsg) = 0;
    // ... more methods
};

class IMeetingChatController {
    virtual SDKError SetEvent(IMeetingChatCtrlEvent* pEvent) = 0;
    virtual SDKError SendChatTo(const wchar_t* receiver, const wchar_t* content) = 0;
    // ... more methods
};
```

**Step 2: Implement listener**

```cpp
class ChatEventListener : public IMeetingChatCtrlEvent {
    void onChatMsgNotification(IChatMsgInfo* chatMsg) override {
        std::wcout << L"[CHAT] From: " << chatMsg->GetSenderDisplayName() 
                   << L", Message: " << chatMsg->GetContent() << std::endl;
    }
};
```

**Step 3: Use it**

```cpp
IMeetingChatController* chatCtrl = meetingService->GetMeetingChatController();
chatCtrl->SetEvent(new ChatEventListener());
chatCtrl->SendChatTo(L"everyone", L"Hello from bot!");
```

### Example: Implementing Screen Share Detection

**Step 1: Read header** (`meeting_sharing_interface.h`)

```cpp
class IMeetingShareCtrlEvent {
    virtual void onSharingStatus(SharingStatus status, unsigned int userId) = 0;
};
```

**Step 2: Implement listener**

```cpp
class ShareEventListener : public IMeetingShareCtrlEvent {
    void onSharingStatus(SharingStatus status, unsigned int userId) override {
        if (status == Sharing_Self_Send_Begin) {
            std::cout << "[SHARE] User " << userId << " started sharing" << std::endl;
        } else if (status == Sharing_Self_Send_End) {
            std::cout << "[SHARE] User " << userId << " stopped sharing" << std::endl;
        }
    }
};
```

**Step 3: Use it**

```cpp
IMeetingShareController* shareCtrl = meetingService->GetMeetingShareController();
shareCtrl->SetEvent(new ShareEventListener());
```

---

## Key Architectural Insights

### 1. Controllers are Singletons

Each controller is a singleton accessed through `meetingService`:

```cpp
// Always returns the SAME instance
IMeetingAudioController* ctrl1 = meetingService->GetMeetingAudioController();
IMeetingAudioController* ctrl2 = meetingService->GetMeetingAudioController();
// ctrl1 == ctrl2 (same pointer)
```

**Why this matters**: You can get the controller anywhere in your code without passing pointers around.

### 2. Event Listeners Use Observer Pattern

```cpp
// SDK maintains the listener internally
audioCtrl->SetEvent(new AudioEventListener());

// SDK calls listener methods when events occur
// You don't call these methods yourself!
```

**Why this matters**: The SDK manages listener lifecycle. Use `new` and let SDK handle cleanup.

### 3. Controllers Have Both Actions and Queries

**Actions** (change state):
```cpp
audioCtrl->MuteAudio(userId, true);        // DO something
chatCtrl->SendChatTo(L"user", L"hello");   // DO something
```

**Queries** (get information):
```cpp
bool isMuted = audioCtrl->IsAudioMuted(userId);    // GET information
bool isHost = participantsCtrl->IsHost(userId);     // GET information
```

### 4. Feature Availability Varies by SDK App Type

Some features require specific permissions:

```cpp
// Recording requires special SDK app type
IMeetingRecordingController* recordingCtrl = meetingService->GetMeetingRecordingController();
if (recordingCtrl) {
    SDKError canRecord = recordingCtrl->CanStartRawRecording();
    if (canRecord == SDKERR_SUCCESS) {
        recordingCtrl->StartRawRecording();
    } else {
        // Not available (wrong app type, insufficient permissions)
    }
}
```

---

## How to Implement Any Feature (Universal Recipe)

### Recipe for Success:

1. **Find the header file**:
   - Look in `SDK/x64/h/meeting_service_components/`
   - File naming: `meeting_[feature]_interface.h`
   - Examples: `meeting_audio_interface.h`, `meeting_chat_interface.h`

2. **Identify the interfaces**:
   - Find `I[Feature]Event` or `I[Feature]CtrlEvent` (for callbacks)
   - Find `I[Feature]Controller` (for actions/queries)

3. **Implement the event listener**:
   - Create class inheriting from `I[Feature]Event`
   - Implement ALL pure virtual methods (use [Interface Methods Guide](../references/interface-methods.md))
   - Add logging to see when events fire

4. **Get the controller**:
   - Call `meetingService->Get[Feature]Controller()`
   - Check for `nullptr` (might not be available)

5. **Register listener and use**:
   - Call `controller->SetEvent(new YourListener())`
   - Call controller methods to use features

6. **Test incrementally**:
   - Start with event logging only
   - Verify events fire correctly
   - Add action methods one at a time

---

## Complete Working Example: Mute Bot

This bot auto-mutes when joining and responds to host unmute requests:

```cpp
#include <windows.h>
#include <cstdint>
#include <meeting_service_components/meeting_audio_interface.h>
#include <iostream>

using namespace ZOOM_SDK_NAMESPACE;

class MuteBotAudioListener : public IMeetingAudioCtrlEvent {
private:
    IMeetingAudioController* audioCtrl;
    
public:
    MuteBotAudioListener(IMeetingAudioController* ctrl) : audioCtrl(ctrl) {}
    
    void onUserAudioStatusChange(IList<IUserAudioStatus*>* lstAudioStatusChange) override {
        // Just log for debugging
        std::cout << "[AUDIO] Audio status changed" << std::endl;
    }
    
    void onUserActiveAudioChange(IList<unsigned int>* plstActiveAudioUser) override {
        // Not needed for this bot
    }
    
    void onHostRequestStartAudio(IRequestStartAudioHandler* handler) override {
        std::cout << "[AUDIO] Host requested unmute - auto accepting" << std::endl;
        if (handler) {
            handler->Accept();  // Automatically accept host request
        }
    }
    
    void onMuteOnEntryStatusChange(bool bEnabled) override {
        std::cout << "[AUDIO] Mute on entry: " << bEnabled << std::endl;
    }
};

void SetupMuteBot() {
    // Get audio controller
    IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();
    if (!audioCtrl) return;
    
    // Register event listener
    audioCtrl->SetEvent(new MuteBotAudioListener(audioCtrl));
    
    // Join VoIP
    audioCtrl->JoinVoip();
    
    // Mute self immediately
    audioCtrl->MuteAudio(0, true);
    
    std::cout << "[BOT] Mute bot active - will auto-accept host unmute requests" << std::endl;
}
```

---

## Advanced Pattern: Multiple Feature Integration

Real bots typically use multiple controllers:

```cpp
void SetupAdvancedBot() {
    // Audio: Auto-mute on join
    IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();
    audioCtrl->SetEvent(new AudioEventListener());
    audioCtrl->JoinVoip();
    audioCtrl->MuteAudio(0, true);
    
    // Video: Keep video off
    IMeetingVideoController* videoCtrl = meetingService->GetMeetingVideoController();
    videoCtrl->SetEvent(new VideoEventListener());
    // Video off by default when joining with isVideoOff = true
    
    // Chat: Respond to commands
    IMeetingChatController* chatCtrl = meetingService->GetMeetingChatController();
    chatCtrl->SetEvent(new ChatCommandListener());
    chatCtrl->SendChatTo(L"everyone", L"Bot is ready!");
    
    // Participants: Track who joins/leaves
    IMeetingParticipantsController* participantsCtrl = meetingService->GetMeetingParticipantsController();
    participantsCtrl->SetEvent(new ParticipantsEventListener());
    
    // Recording: Capture meeting
    IMeetingRecordingController* recordingCtrl = meetingService->GetMeetingRecordingController();
    if (recordingCtrl->CanStartRawRecording() == SDKERR_SUCCESS) {
        recordingCtrl->StartRawRecording();
    }
}
```

---

## Common Patterns Across All Controllers

### Pattern 1: Check Availability Before Use

```cpp
IMeetingRecordingController* ctrl = meetingService->GetMeetingRecordingController();
if (ctrl) {  // Controller exists
    SDKError canUse = ctrl->CanStartRawRecording();
    if (canUse == SDKERR_SUCCESS) {  // Feature available
        ctrl->StartRawRecording();
    }
}
```

### Pattern 2: User ID = 0 Often Means "Self"

```cpp
audioCtrl->MuteAudio(0, true);      // Mute self
audioCtrl->MuteAudio(userId, true); // Mute specific user
```

### Pattern 3: Event Listeners Are Optional

```cpp
// Some features work without event listener
IMeetingChatController* chatCtrl = meetingService->GetMeetingChatController();
// Don't need SetEvent() if you only send messages, don't receive
chatCtrl->SendChatTo(L"everyone", L"Hello");
```

### Pattern 4: IList<T> Collections

```cpp
IList<unsigned int>* participantList = participantsCtrl->GetParticipantsList();
int count = participantList->GetCount();
for (int i = 0; i < count; i++) {
    unsigned int userId = participantList->GetItem(i);
    // Use userId...
}
```

---

## Troubleshooting

### Controller is nullptr

**Cause**: Feature not available in this SDK app type or meeting state

**Solution**: 
- Check if you're in a meeting (`MEETING_STATUS_INMEETING`)
- Verify SDK app permissions in Zoom Marketplace
- Some controllers only available to hosts/co-hosts

### SetEvent() Does Nothing

**Cause**: Forgot Windows message loop

**Solution**: See [Windows Message Loop Guide](../troubleshooting/windows-message-loop.md)

### Methods Return SDKERR_WRONG_USAGE

**Cause**: Called at wrong time or insufficient permissions

**Solution**:
- Check method documentation for prerequisites
- Verify you're in correct meeting state
- Check if you're host/co-host (if required)

---

## Summary: The Universal Formula

```
1. Read header file → Find I[Feature]Controller and I[Feature]Event
2. Implement event listener → Inherit I[Feature]Event, implement all methods
3. Get controller → meetingService->Get[Feature]Controller()
4. Register listener → controller->SetEvent(new YourListener())
5. Use features → Call controller methods
```

**This pattern works for ALL 35+ controllers!**

---

## Next Steps

- Browse all available controllers: `SDK/x64/h/meeting_service_interface.h` (lines 1103-1314)
- Pick a feature you want to implement
- Find its header in `SDK/x64/h/meeting_service_components/`
- Follow the universal pattern above

---

## Related Documentation

- [Interface Methods Guide](../references/interface-methods.md) - How to implement event listeners
- [Authentication Pattern](../examples/authentication-pattern.md) - How to get meetingService
- [Raw Video Capture](../examples/raw-video-capture.md) - Example using recording controller
- [Windows Message Loop](../troubleshooting/windows-message-loop.md) - Required for callbacks

---

**Last Updated**: Based on Zoom Windows Meeting SDK v6.7.2.26830
````

</details>
