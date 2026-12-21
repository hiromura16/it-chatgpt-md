# AIのコンパニオンの特徴:スマートな概要及び照会

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/examples/ai-companion.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/examples/ai-companion.md`

# AIのコンパニオンの特徴:スマートな概要及び照会

## 概要

`IMeetingAICompanionController` は、AI によるミーティング機能の 3 サブヘルパーをレベル 3 に提供します。

| ヘルパー | ゲッター | 状態 | 目的 |
|--------|--------|--------|---------|
| `IMeetingSmartSummaryHelper` | `GetMeetingSmartSummaryHelper()` | **DEPRECATED** | レガシースマートサマリーAPI |
| `IMeetingAICompanionSmartSummaryHelper` | `GetMeetingAICompanionSmartSummaryHelper()` | 流れの | AIによる会議の要約 |
| `IMeetingAICompanionQueryHelper` | `GetMeetingAICompanionQueryHelper()` | 流れの | コンテンツのミーティングに関するAI Q&A |

---

## 運行道

``````text
IMeetingService
  └ ↑ ↑ ↓ ↑ ↑ ↑
        ─├ スマホでゲメットをゲットーMeetingSmartSummaryHelper() // DEPRECATED
        ─├ スマホアプリ「GetMeetingAICompanionSmartSummaryHelper()」 // スマートサマリー
        └ ↑ ↑ GetMeetingAICompanionQueryHelper() // AI クエリ/Q&A
``````

---

## 前提条件

AI Companion 機能には、以下のものが必要です。
1. Zoomアカウントの設定で機能を有効に
2. ホスト特典(開始機能用)
3. 進行状況の会議( `MEETING_STATUS_INMEETING` )

---

## 1. スマートサマリー(IMeetingAICompanionSmartSummaryHelper)

重要なポイント、アクションアイテム、決定を捉えるAIで生成されたミーティングの要約。

### ヘルパーを入手

``````text
IMeetingAICompanionController* aiCtrl = meetingService->GetMeetingAICompanionController();
if (!aiCtrl) return;

IMeetingAICompanionSmartSummaryHelper* summaryHelper = 
    aiCtrl->GetMeetingAICompanionSmartSummaryHelper();
if (!summaryHelper) return;
``````

### イベントハンドラの設定

``````text
class SmartSummaryEventHandler : public IMeetingAICompanionSmartSummaryHelperEvent {
public:
    void onSmartSummaryStateNotSupported() override {
        // 会議はスマートサマリーをサポートしていません
        // 口座が有効化されていない場合
    }
    
    void onSmartSummaryStateSupportedButDisabled(
        IMeetingEnableSmartSummaryHandler* handler) override 
    {
        // 機能がサポートされるが、有効化する必要がある
        if (handler) {
            if (handler->IsForRequest()) {
                // これは別のユーザーからのリクエストです
                // ホストは、有効にできるかどうかを決定する必要があります
            } else {
                // 現在のユーザは直接有効にすることができます
                handler->EnableSmartSummary();
            }
        }
    }
    
    void onSmartSummaryStateEnabledButNotStarted(
        IMeetingStartSmartSummaryHandler* handler) override 
    {
        // 特徴 、開始する準備ができた
        if (handler) {
            if (handler->IsForRequest()) {
                // 別のユーザーからリクエストをリクエストして、開始
            } else {
                // 直接始めることができます
                handler->StartSmartSummary();
            }
        }
    }
    
    void onSmartSummaryStateStarted(
        IMeetingStopSmartSummaryHandler* handler) override 
    {
        // スマートサマリーがアクティブに
        // ハンドラは、現在のユーザが停止できない場合にnullptrです。
        if (handler) {
            // 必要であれば停止できます
            // ハンドラ->StopSmartSummary();
        }
    }
    
    void onFailedToStartSmartSummary(bool bTimeout) override {
        if (bTimeout) {
            // リクエストはタイムアウト
        } else {
            // ホスト/ホストはリクエストを辞退しました
        }
    }
    
    void onSmartSummaryEnableRequestReceived(
        IMeetingApproveEnableSmartSummaryHandler* handler) override 
    {
        // スマートサマリーを有効にするために要求した別のユーザー
        // Host/cohost はこのコールバックを受け取ります
        if (handler) {
            unsigned int requesterId = handler->GetSenderUserID();
            // リクエストの承認または処理
            handler->ContinueApprove();
        }
    }
    
    void onSmartSummaryStartRequestReceived(
        IMeetingApproveStartSmartSummaryHandler* handler) override 
    {
        // 別のユーザーがスマートサマリーを開始するように要求しました
        if (handler) {
            unsigned int requesterId = handler->GetSenderUserID();
            handler->Approve();  // またはハンドラ->Decline();
        }
    }
    
    void onSmartSummaryEnableActionCallback(
        IMeetingEnableSmartSummaryActionHandler* handler) override 
    {
        // スマートサマリーを有効にする確認ダイアログ
        if (handler) {
            const zchar_t* title = handler->GetTipTitle();
            const zchar_t* tip = handler->GetTipString();
            // ヒントでUIを表示し、次に:
            handler->Confirm();  // またはハンドラ->Cancel();
        }
    }
};

// ハンドラを登録する
SmartSummaryEventHandler summaryHandler;
summaryHelper->SetEvent(&summaryHandler);
``````

---

## 2. AI の問い合わせ(IMeetingAICompanionQueryHelper)

ミーティング内容について質問をし、AIが生成した回答を得る。

### ヘルパーを入手

``````text
IMeetingAICompanionController* aiCtrl = meetingService->GetMeetingAICompanionController();
if (!aiCtrl) return;

IMeetingAICompanionQueryHelper* queryHelper = 
    aiCtrl->GetMeetingAICompanionQueryHelper();
if (!queryHelper) return;
``````

### イベントハンドラの設定

``````text
class AIQueryEventHandler : public IMeetingAICompanionQueryHelperEvent {
public:
    void onQueryStateNotSupported() override {
        // ミーティングはAIクエリをサポートしていません
    }
    
    void onQueryStateSupportedButDisabled(
        IMeetingEnableQueryHandler* pHandler) override 
    {
        // クエリはサポートされるが無効になっています
        if (pHandler && !pHandler->IsForRequest()) {
            pHandler->EnableQuery();
        }
    }
    
    void onQueryStateEnabledButNotStarted(
        IMeetingStartQueryHandler* pHandler) override 
    {
        // クエリを有効にしました。
        if (pHandler && !pHandler->IsForRequest()) {
            pHandler->StartMeetingQuery();
        }
    }
    
    void onQueryStateStarted(IMeetingSendQueryHandler* pHandler) override {
        // クエリはアクティブです - 質問を送信できるようになりました
        if (pHandler) {
            // 提案された質問を得られる
            IList<const zchar_t*>* defaultQuestions = 
                pHandler->GetDefaultQueryQuestions();
            if (defaultQuestions) {
                for (int i = 0; i < defaultQuestions->GetCount(); i++) {
                    const zchar_t* question = defaultQuestions->GetItem(i);
                    // UI で表示
                }
            }
            
            // 問い合わせを送れるかどうかチェック
            if (pHandler->CanSendQuery()) {
                // 質問を送る
                pHandler->SendQueryQuestion(L"What were the main action items?");
            } else {
                // 特権リクエストが必要な方
                pHandler->RequestSendQueryPrivilege();
            }
        }
    }
    
    void onReceiveQueryAnswer(IMeetingAICompanionQueryItem* pQueryItem) override {
        // ご質問に対する回答をいただきました
        if (pQueryItem) {
            const zchar_t* queryId = pQueryItem->GetQueryID();
            const zchar_t* question = pQueryItem->GetQustionContent();
            const zchar_t* answer = pQueryItem->GetAnswerContent();
            time_t timestamp = pQueryItem->GetTimeStamp();
            
            MeetingAICompanionQueryRequestError errorCode = pQueryItem->GetErrorCode();
            if (errorCode == MeetingAICompanionQueryRequestError_OK) {
                // ユーザへの回答を表示
                
                // ユーザが品質を示す場合フィードバックを送信します
                // pQueryItem->Feedback( MeetingAICompanionQueryFeedbackType_Good); ;
                // または
                // pQueryItem->Feedback( MeetingAICompanionQueryFeedbackType_Bad); ;
            } else {
                // ハンドルの間違い
                const zchar_t* errorMsg = pQueryItem->GetErrorMsg();
            }
        }
    }
    
    void onQuerySettingChanged(MeetingAICompanionQuerySettingOptions eSetting) override {
        // クエリ設定を変更
        switch (eSetting) {
            case MeetingAICompanionQuerySettingOptions_WhenQueryStarted:
                // AIが始めたので、すべては議論を尋ねることができます
                break;
            case MeetingAICompanionQuerySettingOptions_WhenParticipantsJoin:
                // 参加していただいたので、ディスカッションをお願いすることができます。
                break;
            case MeetingAICompanionQuerySettingOptions_OnlyHost:
                // ホストのみが質問をすることができます
                break;
            // ...他の設定を処理する
        }
    }
    
    void onFailedToStartQuery(bool bTimeout) override {
        if (bTimeout) {
            // リクエストはタイムアウト
        } else {
            // リクエストの拒否
        }
    }
    
    void onSendQueryPrivilegeChanged(bool canSendQuery) override {
        // クエリが変更された送信するPrivilege
        if (canSendQuery) {
            // 質問を送ることができます
        } else {
            // 質問を送る失われた能力
        }
    }
    
    void onFailedToRequestSendQuery(bool bTimeout) override {
        // 問い合わせ権限を送らなかった
    }
    
    // ... 処理のリクエストのための他のコールバック
    void onReceiveRequestToEnableQuery(
        IMeetingApproveEnableQueryHandler* pHandler) override {}
    void onReceiveRequestToStartQuery(
        IMeetingApproveStartQueryHandler* pHandler) override {}
    void onQueryEnableActionCallback(
        IMeetingEnableQueryActionHandler* pHandler) override {}
    void onReceiveRequestToSendQuery(
        IMeetingApproveSendQueryHandler* pHandler) override {}
};

// ハンドラを登録する
AIQueryEventHandler queryHandler;
queryHelper->SetEvent(&queryHandler);
``````

### クエリ設定を変更(ホストのみ)

``````text
bool canChange = false;
SDKError err = queryHelper->CanChangeQuerySetting(canChange);
if (err == SDKERR_SUCCESS && canChange) {
    // 質問をできるセット
    queryHelper->ChangeQuerySettings(
        MeetingAICompanionQuerySettingOptions_WhenParticipantsJoin);
    
    // 現在の設定をゲット
    MeetingAICompanionQuerySettingOptions currentSetting = 
        queryHelper->GetSelectedQuerySetting();
}
``````

### 法的通知

``````text
bool isAvailable = false;
queryHelper->IsAICompanionQueryLegalNoticeAvailable(isAvailable);
if (isAvailable) {
    const zchar_t* prompt = queryHelper->GetAICompanionQueryLegalNoticesPrompt();
    const zchar_t* explained = queryHelper->GetAICompanionQueryLegalNoticesExplained();
    // ユーザーに法的通知を表示する
}
``````

---

## 3. コントローラーレベルの操作

主要なコントローラーは全体的なAIのコンパニオン制御を提供します。

### すべてのAI機能をオン/オフにして下さい

``````text
IMeetingAICompanionController* aiCtrl = meetingService->GetMeetingAICompanionController();

// チェックサポート
if (aiCtrl->IsTurnoffAllAICompanionsSupported()) {
    // すべてのAI機能をオフにすることができます
    if (aiCtrl->CanTurnOffAllAICompanions()) {
        bool deleteAssets = false;  // ミーティングアセットの保存または削除
        aiCtrl->TurnOffAllAICompanions(deleteAssets);
    }
}

if (aiCtrl->IsTurnOnAllAICompanionsSupported()) {
    // すべてのAI機能を有効にすることができます
    if (aiCtrl->CanTurnOnAllAICompanions()) {
        aiCtrl->TurnOnAllAICompanions();
    }
}
``````

### 人工知能機能の切り替えをリクエストする

``````text
// ホスト以外のユーザーの場合
if (aiCtrl->CanRequestTurnoffAllAICompanions()) {
    aiCtrl->RequestTurnoffAllAICompanions();
}

if (aiCtrl->CanRequestTurnOnAllAICompanions()) {
    aiCtrl->RequestTurnOnAllAICompanions();
}
``````

### コントローラーイベントハンドラ

``````text
class AICompanionCtrlEventHandler : public IMeetingAICompanionCtrlEvent {
public:
    void onAICompanionFeatureTurnOffByParticipant(
        IAICompanionFeatureTurnOnAgainHandler* handler) override 
    {
        // 参加前のAI機能がオフになった参加者
        if (handler) {
            IList<AICompanionFeature>* features = handler->GetFeatureList();
            IList<AICompanionFeature>* deletedAssets = 
                handler->GetAssetsDeletedFeatureList();
            
            // ホストは機能を背部で回すことができます
            handler->TurnOnAgain();
            // またはそれらを保つことに同意する
            // ハンドラ->AgreeTurnOff();
        }
    }
    
    void onAICompanionFeatureSwitchRequested(
        IAICompanionFeatureSwitchHandler* handler) override 
    {
        // ユーザーがAI機能をトグルするために要求した
        if (handler) {
            unsigned int requesterId = handler->GetRequestUserID();
            bool isTurningOn = handler->IsTurnOn();
            
            bool deleteAssets = false;
            handler->Agree(deleteAssets);
            // またはハンドラ->Decline();
        }
    }
    
    void onAICompanionFeatureSwitchRequestResponse(
        bool bTimeout, bool bAgree, bool bTurnOn) override 
    {
        // リクエストに対する対応
        if (!bTimeout && bAgree) {
            // 承認された要求
        }
    }
    
    void onAICompanionFeatureCanNotBeTurnedOff(
        IList<AICompanionFeature>* features) override 
    {
        // これらの機能はオフにすることはできません
        if (features) {
            for (int i = 0; i < features->GetCount(); i++) {
                AICompanionFeature feature = features->GetItem(i);
                // 各機能のハンドル
            }
        }
    }
    
    void onHostUnsupportedStopNotesRequest() override {
        // ホストのクライアントは、ノートを停止するサポートをサポートしていません
    }
};

// コントローラーイベントハンドラを登録する
AICompanionCtrlEventHandler ctrlHandler;
aiCtrl->SetEvent(&ctrlHandler);
``````

---

## 完全な例: スマートサマリーフロー

``````text
class SmartSummaryManager {
private:
    IMeetingAICompanionController* m_aiCtrl = nullptr;
    IMeetingAICompanionSmartSummaryHelper* m_summaryHelper = nullptr;
    
    class SummaryHandler : public IMeetingAICompanionSmartSummaryHelperEvent {
    public:
        SmartSummaryManager* m_manager = nullptr;
        
        void onSmartSummaryStateNotSupported() override {
            m_manager->OnFeatureNotSupported();
        }
        
        void onSmartSummaryStateSupportedButDisabled(
            IMeetingEnableSmartSummaryHandler* handler) override {
            if (handler && !handler->IsForRequest()) {
                handler->EnableSmartSummary();
            }
        }
        
        void onSmartSummaryStateEnabledButNotStarted(
            IMeetingStartSmartSummaryHandler* handler) override {
            if (handler && !handler->IsForRequest()) {
                handler->StartSmartSummary();
            }
        }
        
        void onSmartSummaryStateStarted(
            IMeetingStopSmartSummaryHandler* handler) override {
            m_manager->OnSummaryStarted(handler);
        }
        
        void onFailedToStartSmartSummary(bool bTimeout) override {
            m_manager->OnStartFailed(bTimeout);
        }
        
        void onSmartSummaryEnableRequestReceived(
            IMeetingApproveEnableSmartSummaryHandler* handler) override {
            if (handler) handler->ContinueApprove();
        }
        
        void onSmartSummaryStartRequestReceived(
            IMeetingApproveStartSmartSummaryHandler* handler) override {
            if (handler) handler->Approve();
        }
        
        void onSmartSummaryEnableActionCallback(
            IMeetingEnableSmartSummaryActionHandler* handler) override {
            if (handler) handler->Confirm();
        }
    };
    
    SummaryHandler m_handler;
    IMeetingStopSmartSummaryHandler* m_stopHandler = nullptr;
    
public:
    bool Initialize(IMeetingService* meetingService) {
        m_aiCtrl = meetingService->GetMeetingAICompanionController();
        if (!m_aiCtrl) return false;
        
        m_summaryHelper = m_aiCtrl->GetMeetingAICompanionSmartSummaryHelper();
        if (!m_summaryHelper) return false;
        
        m_handler.m_manager = this;
        m_summaryHelper->SetEvent(&m_handler);
        return true;
    }
    
    void OnFeatureNotSupported() {
        // UIを更新 - 機能が利用できていない
    }
    
    void OnSummaryStarted(IMeetingStopSmartSummaryHandler* handler) {
        m_stopHandler = handler;
        // UIの更新 - 要約は記録されます
    }
    
    void OnStartFailed(bool timeout) {
        // エラーメッセージを表示する
    }
    
    void StopSummary() {
        if (m_stopHandler) {
            m_stopHandler->StopSmartSummary();
            m_stopHandler = nullptr;
        }
    }
};
``````

---

## AIコンパニオンの特徴

| 機能 | 説明 | アセット生成 |
|---------|-------------|------------------|
| `SMART_SUMMARY` | AI会議概要 | 概要文書 |
| `QUERY` | 会議に関するAI Q&A | トランスクリプト |
| `SMART_RECORDING` | AIによる録音 | AIインサイトでの記録 |

---

## 関連文書

- [シングルトン・ヒエルアーキシー](../concepts/singleton-hierarchy.md) - ナビゲーションマップの完全化
- [SDK 建築パターン](../concepts/sdk-architecture-pattern.md) - ユニバーサル3段パターン
- [こだわりとこだわり](captions-transcription.md) - 関連ライブ転写機能

---

<details>
<summary>原文を開く</summary>

````text
# AI Companion Features: Smart Summary & Query

## Overview

The `IMeetingAICompanionController` provides Level 3 sub-helpers for AI-powered meeting features:

| Helper | Getter | Status | Purpose |
|--------|--------|--------|---------|
| `IMeetingSmartSummaryHelper` | `GetMeetingSmartSummaryHelper()` | **DEPRECATED** | Legacy smart summary API |
| `IMeetingAICompanionSmartSummaryHelper` | `GetMeetingAICompanionSmartSummaryHelper()` | Current | AI-powered meeting summaries |
| `IMeetingAICompanionQueryHelper` | `GetMeetingAICompanionQueryHelper()` | Current | AI Q&A about meeting content |

---

## Navigation Path

```
IMeetingService
  └─► GetMeetingAICompanionController()
        ├─► GetMeetingSmartSummaryHelper()              // DEPRECATED
        ├─► GetMeetingAICompanionSmartSummaryHelper()   // Smart Summary
        └─► GetMeetingAICompanionQueryHelper()          // AI Query/Q&A
```

---

## Prerequisites

AI Companion features require:
1. Feature enabled in Zoom account settings
2. Host privileges (for starting features)
3. Meeting in progress (`MEETING_STATUS_INMEETING`)

---

## 1. Smart Summary (IMeetingAICompanionSmartSummaryHelper)

AI-generated meeting summaries that capture key points, action items, and decisions.

### Get the Helper

```cpp
IMeetingAICompanionController* aiCtrl = meetingService->GetMeetingAICompanionController();
if (!aiCtrl) return;

IMeetingAICompanionSmartSummaryHelper* summaryHelper = 
    aiCtrl->GetMeetingAICompanionSmartSummaryHelper();
if (!summaryHelper) return;
```

### Set Up Event Handler

```cpp
class SmartSummaryEventHandler : public IMeetingAICompanionSmartSummaryHelperEvent {
public:
    void onSmartSummaryStateNotSupported() override {
        // Meeting doesn't support smart summary
        // Account may not have the feature enabled
    }
    
    void onSmartSummaryStateSupportedButDisabled(
        IMeetingEnableSmartSummaryHandler* handler) override 
    {
        // Feature supported but needs to be enabled
        if (handler) {
            if (handler->IsForRequest()) {
                // This is a request from another user
                // Host should decide whether to enable
            } else {
                // Current user can enable directly
                handler->EnableSmartSummary();
            }
        }
    }
    
    void onSmartSummaryStateEnabledButNotStarted(
        IMeetingStartSmartSummaryHandler* handler) override 
    {
        // Feature enabled, ready to start
        if (handler) {
            if (handler->IsForRequest()) {
                // Request from another user to start
            } else {
                // Can start directly
                handler->StartSmartSummary();
            }
        }
    }
    
    void onSmartSummaryStateStarted(
        IMeetingStopSmartSummaryHandler* handler) override 
    {
        // Smart summary is now active
        // handler is nullptr if current user can't stop it
        if (handler) {
            // Can stop if needed
            // handler->StopSmartSummary();
        }
    }
    
    void onFailedToStartSmartSummary(bool bTimeout) override {
        if (bTimeout) {
            // Request timed out
        } else {
            // Host/cohost declined the request
        }
    }
    
    void onSmartSummaryEnableRequestReceived(
        IMeetingApproveEnableSmartSummaryHandler* handler) override 
    {
        // Another user requested to enable smart summary
        // Host/cohost receives this callback
        if (handler) {
            unsigned int requesterId = handler->GetSenderUserID();
            // Approve or handle the request
            handler->ContinueApprove();
        }
    }
    
    void onSmartSummaryStartRequestReceived(
        IMeetingApproveStartSmartSummaryHandler* handler) override 
    {
        // Another user requested to start smart summary
        if (handler) {
            unsigned int requesterId = handler->GetSenderUserID();
            handler->Approve();  // or handler->Decline();
        }
    }
    
    void onSmartSummaryEnableActionCallback(
        IMeetingEnableSmartSummaryActionHandler* handler) override 
    {
        // Confirmation dialog for enabling smart summary
        if (handler) {
            const zchar_t* title = handler->GetTipTitle();
            const zchar_t* tip = handler->GetTipString();
            // Show UI with tip, then:
            handler->Confirm();  // or handler->Cancel();
        }
    }
};

// Register the handler
SmartSummaryEventHandler summaryHandler;
summaryHelper->SetEvent(&summaryHandler);
```

---

## 2. AI Query (IMeetingAICompanionQueryHelper)

Ask questions about meeting content and get AI-generated answers.

### Get the Helper

```cpp
IMeetingAICompanionController* aiCtrl = meetingService->GetMeetingAICompanionController();
if (!aiCtrl) return;

IMeetingAICompanionQueryHelper* queryHelper = 
    aiCtrl->GetMeetingAICompanionQueryHelper();
if (!queryHelper) return;
```

### Set Up Event Handler

```cpp
class AIQueryEventHandler : public IMeetingAICompanionQueryHelperEvent {
public:
    void onQueryStateNotSupported() override {
        // Meeting doesn't support AI query
    }
    
    void onQueryStateSupportedButDisabled(
        IMeetingEnableQueryHandler* pHandler) override 
    {
        // Query supported but disabled
        if (pHandler && !pHandler->IsForRequest()) {
            pHandler->EnableQuery();
        }
    }
    
    void onQueryStateEnabledButNotStarted(
        IMeetingStartQueryHandler* pHandler) override 
    {
        // Query enabled, ready to start
        if (pHandler && !pHandler->IsForRequest()) {
            pHandler->StartMeetingQuery();
        }
    }
    
    void onQueryStateStarted(IMeetingSendQueryHandler* pHandler) override {
        // Query is active - can now send questions
        if (pHandler) {
            // Get suggested questions
            IList<const zchar_t*>* defaultQuestions = 
                pHandler->GetDefaultQueryQuestions();
            if (defaultQuestions) {
                for (int i = 0; i < defaultQuestions->GetCount(); i++) {
                    const zchar_t* question = defaultQuestions->GetItem(i);
                    // Display in UI
                }
            }
            
            // Check if we can send queries
            if (pHandler->CanSendQuery()) {
                // Send a question
                pHandler->SendQueryQuestion(L"What were the main action items?");
            } else {
                // Need to request privilege
                pHandler->RequestSendQueryPrivilege();
            }
        }
    }
    
    void onReceiveQueryAnswer(IMeetingAICompanionQueryItem* pQueryItem) override {
        // Received an answer to our question
        if (pQueryItem) {
            const zchar_t* queryId = pQueryItem->GetQueryID();
            const zchar_t* question = pQueryItem->GetQustionContent();
            const zchar_t* answer = pQueryItem->GetAnswerContent();
            time_t timestamp = pQueryItem->GetTimeStamp();
            
            MeetingAICompanionQueryRequestError errorCode = pQueryItem->GetErrorCode();
            if (errorCode == MeetingAICompanionQueryRequestError_OK) {
                // Display answer to user
                
                // Send feedback if user indicates quality
                // pQueryItem->Feedback(MeetingAICompanionQueryFeedbackType_Good);
                // or
                // pQueryItem->Feedback(MeetingAICompanionQueryFeedbackType_Bad);
            } else {
                // Handle error
                const zchar_t* errorMsg = pQueryItem->GetErrorMsg();
            }
        }
    }
    
    void onQuerySettingChanged(MeetingAICompanionQuerySettingOptions eSetting) override {
        // Query settings changed
        switch (eSetting) {
            case MeetingAICompanionQuerySettingOptions_WhenQueryStarted:
                // All can ask about discussions since AI started
                break;
            case MeetingAICompanionQuerySettingOptions_WhenParticipantsJoin:
                // Can ask about discussions since they joined
                break;
            case MeetingAICompanionQuerySettingOptions_OnlyHost:
                // Only host can ask questions
                break;
            // ... handle other settings
        }
    }
    
    void onFailedToStartQuery(bool bTimeout) override {
        if (bTimeout) {
            // Request timed out
        } else {
            // Request declined
        }
    }
    
    void onSendQueryPrivilegeChanged(bool canSendQuery) override {
        // Privilege to send queries changed
        if (canSendQuery) {
            // Can now send questions
        } else {
            // Lost ability to send questions
        }
    }
    
    void onFailedToRequestSendQuery(bool bTimeout) override {
        // Failed to get send query privilege
    }
    
    // ... other callbacks for request handling
    void onReceiveRequestToEnableQuery(
        IMeetingApproveEnableQueryHandler* pHandler) override {}
    void onReceiveRequestToStartQuery(
        IMeetingApproveStartQueryHandler* pHandler) override {}
    void onQueryEnableActionCallback(
        IMeetingEnableQueryActionHandler* pHandler) override {}
    void onReceiveRequestToSendQuery(
        IMeetingApproveSendQueryHandler* pHandler) override {}
};

// Register the handler
AIQueryEventHandler queryHandler;
queryHelper->SetEvent(&queryHandler);
```

### Change Query Settings (Host Only)

```cpp
bool canChange = false;
SDKError err = queryHelper->CanChangeQuerySetting(canChange);
if (err == SDKERR_SUCCESS && canChange) {
    // Set who can ask questions
    queryHelper->ChangeQuerySettings(
        MeetingAICompanionQuerySettingOptions_WhenParticipantsJoin);
    
    // Get current setting
    MeetingAICompanionQuerySettingOptions currentSetting = 
        queryHelper->GetSelectedQuerySetting();
}
```

### Legal Notices

```cpp
bool isAvailable = false;
queryHelper->IsAICompanionQueryLegalNoticeAvailable(isAvailable);
if (isAvailable) {
    const zchar_t* prompt = queryHelper->GetAICompanionQueryLegalNoticesPrompt();
    const zchar_t* explained = queryHelper->GetAICompanionQueryLegalNoticesExplained();
    // Display legal notice to user
}
```

---

## 3. Controller-Level Operations

The main controller provides global AI Companion controls.

### Turn All AI Features On/Off

```cpp
IMeetingAICompanionController* aiCtrl = meetingService->GetMeetingAICompanionController();

// Check support
if (aiCtrl->IsTurnoffAllAICompanionsSupported()) {
    // Can turn off all AI features
    if (aiCtrl->CanTurnOffAllAICompanions()) {
        bool deleteAssets = false;  // Keep or delete meeting assets
        aiCtrl->TurnOffAllAICompanions(deleteAssets);
    }
}

if (aiCtrl->IsTurnOnAllAICompanionsSupported()) {
    // Can turn on all AI features
    if (aiCtrl->CanTurnOnAllAICompanions()) {
        aiCtrl->TurnOnAllAICompanions();
    }
}
```

### Request Host to Toggle AI Features

```cpp
// For non-host users
if (aiCtrl->CanRequestTurnoffAllAICompanions()) {
    aiCtrl->RequestTurnoffAllAICompanions();
}

if (aiCtrl->CanRequestTurnOnAllAICompanions()) {
    aiCtrl->RequestTurnOnAllAICompanions();
}
```

### Controller Event Handler

```cpp
class AICompanionCtrlEventHandler : public IMeetingAICompanionCtrlEvent {
public:
    void onAICompanionFeatureTurnOffByParticipant(
        IAICompanionFeatureTurnOnAgainHandler* handler) override 
    {
        // Participant turned off AI feature before host joined
        if (handler) {
            IList<AICompanionFeature>* features = handler->GetFeatureList();
            IList<AICompanionFeature>* deletedAssets = 
                handler->GetAssetsDeletedFeatureList();
            
            // Host can turn features back on
            handler->TurnOnAgain();
            // Or agree to keep them off
            // handler->AgreeTurnOff();
        }
    }
    
    void onAICompanionFeatureSwitchRequested(
        IAICompanionFeatureSwitchHandler* handler) override 
    {
        // User requested to toggle AI features
        if (handler) {
            unsigned int requesterId = handler->GetRequestUserID();
            bool isTurningOn = handler->IsTurnOn();
            
            bool deleteAssets = false;
            handler->Agree(deleteAssets);
            // or handler->Decline();
        }
    }
    
    void onAICompanionFeatureSwitchRequestResponse(
        bool bTimeout, bool bAgree, bool bTurnOn) override 
    {
        // Response to our request
        if (!bTimeout && bAgree) {
            // Request approved
        }
    }
    
    void onAICompanionFeatureCanNotBeTurnedOff(
        IList<AICompanionFeature>* features) override 
    {
        // These features cannot be turned off
        if (features) {
            for (int i = 0; i < features->GetCount(); i++) {
                AICompanionFeature feature = features->GetItem(i);
                // Handle each feature
            }
        }
    }
    
    void onHostUnsupportedStopNotesRequest() override {
        // Host's client doesn't support stopping Notes
    }
};

// Register controller event handler
AICompanionCtrlEventHandler ctrlHandler;
aiCtrl->SetEvent(&ctrlHandler);
```

---

## Complete Example: Smart Summary Flow

```cpp
class SmartSummaryManager {
private:
    IMeetingAICompanionController* m_aiCtrl = nullptr;
    IMeetingAICompanionSmartSummaryHelper* m_summaryHelper = nullptr;
    
    class SummaryHandler : public IMeetingAICompanionSmartSummaryHelperEvent {
    public:
        SmartSummaryManager* m_manager = nullptr;
        
        void onSmartSummaryStateNotSupported() override {
            m_manager->OnFeatureNotSupported();
        }
        
        void onSmartSummaryStateSupportedButDisabled(
            IMeetingEnableSmartSummaryHandler* handler) override {
            if (handler && !handler->IsForRequest()) {
                handler->EnableSmartSummary();
            }
        }
        
        void onSmartSummaryStateEnabledButNotStarted(
            IMeetingStartSmartSummaryHandler* handler) override {
            if (handler && !handler->IsForRequest()) {
                handler->StartSmartSummary();
            }
        }
        
        void onSmartSummaryStateStarted(
            IMeetingStopSmartSummaryHandler* handler) override {
            m_manager->OnSummaryStarted(handler);
        }
        
        void onFailedToStartSmartSummary(bool bTimeout) override {
            m_manager->OnStartFailed(bTimeout);
        }
        
        void onSmartSummaryEnableRequestReceived(
            IMeetingApproveEnableSmartSummaryHandler* handler) override {
            if (handler) handler->ContinueApprove();
        }
        
        void onSmartSummaryStartRequestReceived(
            IMeetingApproveStartSmartSummaryHandler* handler) override {
            if (handler) handler->Approve();
        }
        
        void onSmartSummaryEnableActionCallback(
            IMeetingEnableSmartSummaryActionHandler* handler) override {
            if (handler) handler->Confirm();
        }
    };
    
    SummaryHandler m_handler;
    IMeetingStopSmartSummaryHandler* m_stopHandler = nullptr;
    
public:
    bool Initialize(IMeetingService* meetingService) {
        m_aiCtrl = meetingService->GetMeetingAICompanionController();
        if (!m_aiCtrl) return false;
        
        m_summaryHelper = m_aiCtrl->GetMeetingAICompanionSmartSummaryHelper();
        if (!m_summaryHelper) return false;
        
        m_handler.m_manager = this;
        m_summaryHelper->SetEvent(&m_handler);
        return true;
    }
    
    void OnFeatureNotSupported() {
        // Update UI - feature not available
    }
    
    void OnSummaryStarted(IMeetingStopSmartSummaryHandler* handler) {
        m_stopHandler = handler;
        // Update UI - summary is recording
    }
    
    void OnStartFailed(bool timeout) {
        // Show error message
    }
    
    void StopSummary() {
        if (m_stopHandler) {
            m_stopHandler->StopSmartSummary();
            m_stopHandler = nullptr;
        }
    }
};
```

---

## AI Companion Features Summary

| Feature | Description | Assets Generated |
|---------|-------------|------------------|
| `SMART_SUMMARY` | AI meeting summary | Summary document |
| `QUERY` | AI Q&A about meeting | Transcript |
| `SMART_RECORDING` | AI-enhanced recording | Recording with AI insights |

---

## Related Documentation

- [Singleton Hierarchy](../concepts/singleton-hierarchy.md) - Complete navigation map
- [SDK Architecture Pattern](../concepts/sdk-architecture-pattern.md) - Universal 3-step pattern
- [Captions & Transcription](captions-transcription.md) - Related live transcription features
````

</details>
