# メソッドの参照を委任する

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/windows/references/delegate-methods.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/windows/references/delegate-methods.md`

# メソッドの参照を委任する

すべての `IZoomVideoSDKDelegate` コールバックメソッドの完全なリスト。 **80以上のメソッドを実装する必要があります。** 、空であっても。

> **注意:** : コールバックカウントはSDK v2.4.xで大幅に成長し、サブセッション(ブレイクアウトルーム)の追加、放送ストリーミング、ホワイトボード、RTMS、および強化アノテーションのサポートが追加されました。

---

## クイックテンプレート

このテンプレートをコピーして、実装を追加します。

``````text
class MyDelegate : public IZoomVideoSDKDelegate {
public:
    // ═══════════════════════════════════════════════════════════════════════
    // セッションライフサイクル
    // ═══════════════════════════════════════════════════════════════════════
    
    void onSessionJoin() override {
        // セッションに成功したときの呼び出し
    }
    
    void onSessionLeave() override {
        // 左セッション(理由なし)時に呼び出される
    }
    
    void onSessionLeave(ZoomVideoSDKSessionLeaveReason reason) override {
        // 左セッション(理由あり)で呼ばれる
    }
    
    void onError(ZoomVideoSDKErrors errorCode, int detailErrorCode) override {
        // SDK エラーで呼び出される
    }
    
    void onSessionNeedPassword(IZoomVideoSDKPasswordHandler* handler) override {
        // セッションがパスワードを必要とするときに呼び出される
    }
    
    void onSessionPasswordWrong(IZoomVideoSDKPasswordHandler* handler) override {
        // パスワードが間違っているときに呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // ユーザイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onUserJoin(IZoomVideoSDKUserHelper* helper,
                    IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // ユーザーがセッションに参加するときに呼び出される
    }
    
    void onUserLeave(IZoomVideoSDKUserHelper* helper,
                     IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // ユーザーがセッションを離れるときに呼び出される
    }
    
    void onUserHostChanged(IZoomVideoSDKUserHelper* helper,
                           IZoomVideoSDKUser* user) override {
        // ホストが変更した時に呼び出される
    }
    
    void onUserManagerChanged(IZoomVideoSDKUser* user) override {
        // 管理者のステータス変更時に呼び出される
    }
    
    void onUserNameChanged(IZoomVideoSDKUser* user) override {
        // ユーザ名変更時に呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // ヴィデオイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onUserVideoStatusChanged(IZoomVideoSDKVideoHelper* helper,
                                  IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // 重要: オンユーザーではなく、ここにビデオを購読します。
    }
    
    void onSpotlightVideoChanged(IZoomVideoSDKVideoHelper* helper,
                                 IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // スポットライトが変化する時に呼び出される
    }
    
    void onVideoCanvasSubscribeFail(ZoomVideoSDKSubscribeFailReason reason,
                                    IZoomVideoSDKUser* user, void* handle) override {
        // ビデオサブスクリプションが失敗したときに呼び出される
    }
    
    void onVideoAlphaChannelStatusChanged(bool isAlphaModeOn) override {
        // アルファチャンネルモードが変更されたときに呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // オーディオイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onUserAudioStatusChanged(IZoomVideoSDKAudioHelper* helper,
                                  IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // 音声ステータスが変更されたときに呼び出される(ミュート/アンミュート)
    }
    
    void onUserActiveAudioChanged(IZoomVideoSDKAudioHelper* helper,
                                  IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // アクティブスピーカーが変更されたときに呼び出される
    }
    
    void onHostAskUnmute() override {
        // ホストリクエストが不正なリクエストに要求されるとき
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // RAWオーディオイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onMixedAudioRawDataReceived(AudioRawData* data) override {
        // 参加者全員からミックスされた音声を呼びかけます
    }
    
    void onOneWayAudioRawDataReceived(AudioRawData* data,
                                      IZoomVideoSDKUser* user) override {
        // 特定のユーザーから音声で呼び出される
    }
    
    void onSharedAudioRawDataReceived(AudioRawData* data) override {
        // 共有音声で通話
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // シェアイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onUserShareStatusChanged(IZoomVideoSDKShareHelper* helper,
                                  IZoomVideoSDKUser* user,
                                  IZoomVideoSDKShareAction* shareAction) override {
        // 共有ステータス変更時に呼び出される - shareAction を使って購読する
    }
    
    void onShareContentChanged(IZoomVideoSDKShareHelper* helper,
                               IZoomVideoSDKUser* user,
                               IZoomVideoSDKShareAction* shareAction) override {
        // コンテンツタイプ変更を共有するときに呼び出される
    }
    
    void onFailedToStartShare(IZoomVideoSDKShareHelper* helper,
                              IZoomVideoSDKUser* user) override {
        // 共有が失敗したときに呼び出される
    }
    
    void onShareContentSizeChanged(IZoomVideoSDKShareHelper* helper,
                                   IZoomVideoSDKUser* user,
                                   IZoomVideoSDKShareAction* shareAction) override {
        // 共有サイズ変更時に呼び出される
    }
    
    void onShareCanvasSubscribeFail(IZoomVideoSDKUser* user, void* handle,
                                    IZoomVideoSDKShareAction* shareAction) override {
        // サブスクリプションが失敗したときに呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // チャットイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onChatNewMessageNotify(IZoomVideoSDKChatHelper* helper,
                                IZoomVideoSDKChatMessage* messageItem) override {
        // チャットメッセージが新しい受信されたときに呼び出される
    }
    
    void onChatMsgDeleteNotification(IZoomVideoSDKChatHelper* helper,
                                     const zchar_t* msgID,
                                     ZoomVideoSDKChatMessageDeleteType deleteBy) override {
        // チャットメッセージが削除されたときに呼び出される
    }
    
    void onChatPrivilegeChanged(IZoomVideoSDKChatHelper* helper,
                                ZoomVideoSDKChatPrivilegeType privilege) override {
        // チャット特典が変更されたときに電話をかけます
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // コミュニティ・チャンネル・イベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onCommandReceived(IZoomVideoSDKUser* sender, const zchar_t* strCmd) override {
        // コマンドが受信した時に呼び出される
    }
    
    void onCommandChannelConnectResult(bool isSuccess) override {
        // コマンド・チャネル接続の結果が発生したときに呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // 研究開発イベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onCloudRecordingStatus(RecordingStatus status,
                                IZoomVideoSDKRecordingConsentHandler* handler) override {
        // クラウド録画状況が変化する際の呼び出し
    }
    
    void onUserRecordingConsent(IZoomVideoSDKUser* user) override {
        // ユーザーが記録同意をしたときに呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // ライブストリームイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onLiveStreamStatusChanged(IZoomVideoSDKLiveStreamHelper* helper,
                                   ZoomVideoSDKLiveStreamStatus status) override {
        // ライブストリームステータス変更時に呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // ライブトランスクリプションイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onLiveTranscriptionStatus(ZoomVideoSDKLiveTranscriptionStatus status) override {
        // 転写状況が変化する時に呼び出される
    }
    
    void onLiveTranscriptionMsgInfoReceived(ILiveTranscriptionMessageInfo* info) override {
        // 転写メッセージが受け取ったときに呼び出される
    }
    
    void onOriginalLanguageMsgReceived(ILiveTranscriptionMessageInfo* info) override {
        // 元の言語メッセージが受け取られたとき呼ばれる
    }
    
    void onLiveTranscriptionMsgError(ILiveTranscriptionLanguage* spokenLanguage,
                                     ILiveTranscriptionLanguage* transcriptLanguage) override {
        // 転写エラーで呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // PHONEイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onInviteByPhoneStatus(PhoneStatus status, PhoneFailedReason reason) override {
        // 電話がステータス変更を招待したときに電話が呼び出される
    }
    
    void onCalloutJoinSuccess(IZoomVideoSDKUser* user, const zchar_t* phoneNumber) override {
        // コールアウトユーザが参加したときに呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // カメラコントロールイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onCameraControlRequestResult(IZoomVideoSDKUser* user, bool isApproved) override {
        // カメラ制御リクエスト結果が要求されると呼び出される
    }
    
    void onCameraControlRequestReceived(IZoomVideoSDKUser* user,
                                        ZoomVideoSDKCameraControlRequestType requestType,
                                        IZoomVideoSDKCameraControlRequestHandler* handler) override {
        // カメラ制御の要求が受け取ったとき呼ばれる
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // リモートコントロールイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onRemoteControlStatus(IZoomVideoSDKUser* user,
                               IZoomVideoSDKShareAction* shareAction,
                               ZoomVideoSDKRemoteControlStatus status) override {
        // リモートコントロール状態が変更されたときに呼び出される
    }
    
    void onRemoteControlRequestReceived(IZoomVideoSDKUser* user,
                                        IZoomVideoSDKShareAction* shareAction,
                                        IZoomVideoSDKRemoteControlRequestHandler* handler) override {
        // リモートコントロールリクエストが受け取ったときに呼び出される
    }
    
    void onRemoteControlServiceInstallResult(bool bSuccess) override {
        // リモート・コントロール サービスが結果をインストールするとき呼ばれる
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // マルティカメライベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onMultiCameraStreamStatusChanged(ZoomVideoSDKMultiCameraStreamStatus status,
                                          IZoomVideoSDKUser* user,
                                          IZoomVideoSDKRawDataPipe* pipe) override {
        // マルチカメラストリームステータス変更時に呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // イベント情報
    // ═══════════════════════════════════════════════════════════════════════
    
    void onMicSpeakerVolumeChanged(unsigned int micVolume,
                                   unsigned int speakerVolume) override {
        // マイク/スピーカーの音量変更時に呼び出される
    }
    
    void onAudioDeviceStatusChanged(ZoomVideoSDKAudioDeviceType type,
                                    ZoomVideoSDKAudioDeviceStatus status) override {
        // 音声デバイスの状態が変化したときに呼び出される
    }
    
    void onTestMicStatusChanged(ZoomVideoSDK_TESTMIC_STATUS status) override {
        // マイクステータス変更のテスト時に呼び出される
    }
    
    void onSelectedAudioDeviceChanged() override {
        // 選択したオーディオデバイスが変更されたときに呼び出される
    }
    
    void onCameraListChanged() override {
        // カメラリストが変更されたときに呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // ネットワークイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onUserVideoNetworkStatusChanged(ZoomVideoSDKNetworkStatus status,
                                         IZoomVideoSDKUser* user) override {
        // ビデオネットワークの状態が変更されたときに呼び出される
    }
    
    void onProxyDetectComplete() override {
        // プロキシ検出が完了したときに呼び出される
    }
    
    void onProxySettingNotification(IZoomVideoSDKProxySettingHandler* handler) override {
        // プロキシ設定通知時に呼び出される
    }
    
    void onSSLCertVerifiedFailNotification(IZoomVideoSDKSSLCertificateInfo* info) override {
        // SSL認証が失敗したときに呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // クルーズイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onCallCRCDeviceStatusChanged(ZoomVideoSDKCRCCallStatus status) override {
        // CRCデバイスの状態が変化する時に呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // イベント情報
    // ═══════════════════════════════════════════════════════════════════════
    
    void onAnnotationHelperCleanUp(IZoomVideoSDKAnnotationHelper* helper) override {
        // 注釈ヘルパーのクリーンアップ時に呼び出される
    }
    
    void onAnnotationPrivilegeChange(IZoomVideoSDKUser* user,
                                     IZoomVideoSDKShareAction* shareAction) override {
        // 注釈の特権が変更されたときに呼び出される
    }
    
    void onAnnotationHelperActived(void* handle) override {
        // 注釈ヘルパーがアクティブにしたときに呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // フェリートランスファーイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onSendFileStatus(IZoomVideoSDKSendFile* file,
                          const FileTransferStatus& status) override {
        // ファイルのステータス変更を送信する際に呼び出される
    }
    
    void onReceiveFileStatus(IZoomVideoSDKReceiveFile* file,
                             const FileTransferStatus& status) override {
        // ファイルのステータス変更を受け取ったときに呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // ライブストリームイベントに参加する
    // ═══════════════════════════════════════════════════════════════════════
    
    void onBindIncomingLiveStreamResponse(bool bSuccess, const zchar_t* strStreamKeyID) override {
        // ライブストリーム応答を結合するときに呼び出される
    }
    
    void onUnbindIncomingLiveStreamResponse(bool bSuccess, const zchar_t* strStreamKeyID) override {
        // ライブストリーム応答を非結合するときに呼び出される
    }
    
    void onIncomingLiveStreamStatusResponse(bool bSuccess,
                                            IVideoSDKVector<IncomingLiveStreamStatus>* list) override {
        // ライブストリームステータス応答を着けたときに呼び出される
    }
    
    void onStartIncomingLiveStreamResponse(bool bSuccess, const zchar_t* strStreamKeyID) override {
        // ライブストリーム応答の受信を開始するときに呼び出される
    }
    
    void onStopIncomingLiveStreamResponse(bool bSuccess, const zchar_t* strStreamKeyID) override {
        // ライブストリーム応答の受信を停止したときに呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // シェア設定とコンテンツイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onShareSettingChanged(ZoomVideoSDKShareSetting setting) override {
        // 共有設定変更時に呼び出される
    }
    
    void onUnsharingWindowsChanged(IVideoSDKVector<void*>* windowsList,
                                   IZoomVideoSDKShareHelper* pShareHelper,
                                   IZoomVideoSDKUser* pUser,
                                   IZoomVideoSDKShareAction* pShareAction) override {
        // 未共有ウィンドウの変更(macOSのみ)のリストを呼び出される
    }
    
    void onSharingActiveMonitorChanged(IVideoSDKVector<void*>* monitorIDs,
                                       IZoomVideoSDKShareHelper* pShareHelper,
                                       IZoomVideoSDKUser* pUser,
                                       IZoomVideoSDKShareAction* pShareAction) override {
        // 共有変更を表示したアクティブモニターが表示されるときに呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // オーディオ・レヴェル&ネットワーク・イベント(NEW)
    // ═══════════════════════════════════════════════════════════════════════
    
    void onAudioLevelChanged(unsigned int level, bool bAudioSharing,
                            IZoomVideoSDKUser* pUser) override {
        // 音声レベルが変化したときに呼び出される(0-9)
    }
    
    void onUserNetworkStatusChanged(ZoomVideoSDKDataType type,
                                    ZoomVideoSDKNetworkStatus level,
                                    IZoomVideoSDKUser* pUser) override {
        // 特定のデータ型に対するネットワークの状態が変化する時に呼び出される
    }
    
    void onUserOverallNetworkStatusChanged(ZoomVideoSDKNetworkStatus level,
                                           IZoomVideoSDKUser* pUser) override {
        // ネットワーク全体のステータスが変更されたときに呼び出される
    }
    
    void onShareNetworkStatusChanged(ZoomVideoSDKNetworkStatus shareNetworkStatus,
                                     bool isSendingShare) override {
        // ネットワークステータス変更(廃止)を発行する際に呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // LIVE TRANSCRIPTION イベント(ADDITIONAL)
    // ═══════════════════════════════════════════════════════════════════════
    
    void onSpokenLanguageChanged(ILiveTranscriptionLanguage* spokenLanguage) override {
        // 話された言語が変更されるときの呼び出し
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // 催し物イベント(ADDITIONAL)
    // ═══════════════════════════════════════════════════════════════════════
    
    void onAnnotationToolTypeChanged(IZoomVideoSDKAnnotationHelper* helper,
                                     void* handle,
                                     ZoomVideoSDKAnnotationToolType toolType) override {
        // 注釈ツールタイプ変更時に呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // WHITEBOARDイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onUserWhiteboardShareStatusChanged(IZoomVideoSDKUser* user,
                                            IZoomVideoSDKWhiteboardHelper* helper) override {
        // ホワイトボードの共有状態が変更されたときに呼び出される
    }
    
    void onWhiteboardExported(ZoomVideoSDKExportFormat format,
                              unsigned char* data, long length) override {
        // ホワイトボードのエクスポートが完了したときに呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // セッション(客室内)
    // ═══════════════════════════════════════════════════════════════════════
    
    void onSubSessionStatusChanged(ZoomVideoSDKSubSessionStatus status,
                                   IVideoSDKVector<ISubSessionKit*>* pSubSessionKitList) override {
        // サブセッション状態が変更されたときに呼び出される
    }
    
    void onSubSessionManagerHandle(IZoomVideoSDKSubSessionManager* pManager) override {
        // ユーザーがサブセッションマネージャー権限を獲得したときに呼び出される
    }
    
    void onSubSessionParticipantHandle(IZoomVideoSDKSubSessionParticipant* pParticipant) override {
        // ユーザーがサブセッション参加者の権限を獲得/損失したときに呼び出される
    }
    
    void onSubSessionUsersUpdate(ISubSessionKit* pSubSessionKit) override {
        // サブセッションユーザーが更新されたときに呼び出される
    }
    
    void onBroadcastMessageFromMainSession(const zchar_t* sMessage,
                                           const zchar_t* sUserName) override {
        // メインセッションから放送メッセージを受信する際に呼び出される
    }
    
    void onSubSessionUserHelpRequest(ISubSessionUserHelpRequestHandler* pHandler) override {
        // サブセッションからヘルプリクエストを受信する際に呼び出される
    }
    
    void onSubSessionUserHelpRequestResult(ZoomVideoSDKUserHelpRequestResult eResult) override {
        // ヘルプリクエスト結果で呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // ブルロードキャストのストリーミングイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onStartBroadcastResponse(bool bSuccess, const zchar_t* channelID) override {
        // 放送応答を受信した時に呼び出される
    }
    
    void onStopBroadcastResponse(bool bSuccess) override {
        // 放送応答が受信を停止したときに呼び出される
    }
    
    void onGetBroadcastControlStatus(bool bSuccess,
                                     ZoomVideoSDKBroadcastControlStatus status) override {
        // 放送状況の応答を受信したときに呼び出される
    }
    
    void onStreamingJoinStatusChanged(ZoomVideoSDKStreamingJoinStatus status) override {
        // ビューアの参加状況変更時に呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // RTMS(リアルタイムメディアストリーム)イベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onRealTimeMediaStreamsStatus(RealTimeMediaStreamsStatus status) override {
        // RTMSステータスが変更されたときに呼び出される
    }
    
    void onRealTimeMediaStreamsFail(RealTimeMediaStreamsFailReason failReason) override {
        // RTMS が失敗したときに呼び出される
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // キャンバス・スナプショットイベント
    // ═══════════════════════════════════════════════════════════════════════
    
    void onCanvasSnapshotTaken(IZoomVideoSDKUser* pUser, bool isShare) override {
        // キャンバススナップショットが正常に撮影されたときに呼び出される
    }
    
    void onCanvasSnapshotIncompatible(IZoomVideoSDKUser* pUser) override {
        // 可視性のためにスナップショットが撮影できないときの呼び出し
    }
};
``````

---

## 最も重要なコールバック

| コールバック | 使用する場面 |
|----------|-------------|
| `onSessionJoin` | オーディオ/ビデオの開始、セルフへの購読 |
| `onSessionLeave` | クリーンアップリソース |
| `onError` | エラーの処理 |
| `onUserJoin` | 新規ユーザーを追跡(ただし、動画を購読しないでください!) |
| `onUserLeave` | クリーンアップユーザーリソース |
| `onUserVideoStatusChanged` | **ビデオを購読する** |
| `onUserAudioStatusChanged` | ミュート/ミュートを追跡 |
| `onChatNewMessageNotify` | チャットメッセージの処理 |
| `onUserShareStatusChanged` | 画面共有を購読する |
| `onVideoCanvasSubscribeFail` | サブスクリプションの失敗を処理する |

---

## 関連文書

- [SDK 建築パターン](../concepts/sdk-architecture-pattern.md) - イベント主導のデザイン
- [ビデオレンダリング](../examples/video-rendering.md) - ビデオコールバックの使用
- [エラーのビルド](../troubleshooting/build-errors.md) - クラスエラーの抽象化
- [API リファレンス](windows-reference.md) - フルメソッドのシグネチャ

---

**TL;DR** : 上記テンプレートをコピーして、全てのメソッドを実行します。セッション、ユーザー、ビデオ、およびオーディオイベントの基本的な機能に焦点を当てます。

---

<details>
<summary>原文を開く</summary>

````text
# Delegate Methods Reference

Complete list of all `IZoomVideoSDKDelegate` callback methods. **All 80+ methods must be implemented**, even if empty.

> **Note**: The callback count has grown significantly in SDK v2.4.x with additions for subsessions (breakout rooms), broadcast streaming, whiteboard, RTMS, and enhanced annotation support.

---

## Quick Template

Copy this template and add your implementation:

```cpp
class MyDelegate : public IZoomVideoSDKDelegate {
public:
    // ═══════════════════════════════════════════════════════════════════════
    // SESSION LIFECYCLE
    // ═══════════════════════════════════════════════════════════════════════
    
    void onSessionJoin() override {
        // Called when successfully joined session
    }
    
    void onSessionLeave() override {
        // Called when left session (no reason)
    }
    
    void onSessionLeave(ZoomVideoSDKSessionLeaveReason reason) override {
        // Called when left session (with reason)
    }
    
    void onError(ZoomVideoSDKErrors errorCode, int detailErrorCode) override {
        // Called on SDK errors
    }
    
    void onSessionNeedPassword(IZoomVideoSDKPasswordHandler* handler) override {
        // Called when session requires password
    }
    
    void onSessionPasswordWrong(IZoomVideoSDKPasswordHandler* handler) override {
        // Called when password is incorrect
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // USER EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onUserJoin(IZoomVideoSDKUserHelper* helper,
                    IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // Called when users join session
    }
    
    void onUserLeave(IZoomVideoSDKUserHelper* helper,
                     IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // Called when users leave session
    }
    
    void onUserHostChanged(IZoomVideoSDKUserHelper* helper,
                           IZoomVideoSDKUser* user) override {
        // Called when host changes
    }
    
    void onUserManagerChanged(IZoomVideoSDKUser* user) override {
        // Called when manager status changes
    }
    
    void onUserNameChanged(IZoomVideoSDKUser* user) override {
        // Called when user name changes
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // VIDEO EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onUserVideoStatusChanged(IZoomVideoSDKVideoHelper* helper,
                                  IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // IMPORTANT: Subscribe to video here, not in onUserJoin
    }
    
    void onSpotlightVideoChanged(IZoomVideoSDKVideoHelper* helper,
                                 IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // Called when spotlight changes
    }
    
    void onVideoCanvasSubscribeFail(ZoomVideoSDKSubscribeFailReason reason,
                                    IZoomVideoSDKUser* user, void* handle) override {
        // Called when video subscription fails
    }
    
    void onVideoAlphaChannelStatusChanged(bool isAlphaModeOn) override {
        // Called when alpha channel mode changes
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // AUDIO EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onUserAudioStatusChanged(IZoomVideoSDKAudioHelper* helper,
                                  IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // Called when audio status changes (mute/unmute)
    }
    
    void onUserActiveAudioChanged(IZoomVideoSDKAudioHelper* helper,
                                  IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
        // Called when active speaker changes
    }
    
    void onHostAskUnmute() override {
        // Called when host requests you to unmute
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // RAW AUDIO EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onMixedAudioRawDataReceived(AudioRawData* data) override {
        // Called with mixed audio from all participants
    }
    
    void onOneWayAudioRawDataReceived(AudioRawData* data,
                                      IZoomVideoSDKUser* user) override {
        // Called with audio from specific user
    }
    
    void onSharedAudioRawDataReceived(AudioRawData* data) override {
        // Called with shared audio
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // SHARE EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onUserShareStatusChanged(IZoomVideoSDKShareHelper* helper,
                                  IZoomVideoSDKUser* user,
                                  IZoomVideoSDKShareAction* shareAction) override {
        // Called when share status changes - use shareAction to subscribe
    }
    
    void onShareContentChanged(IZoomVideoSDKShareHelper* helper,
                               IZoomVideoSDKUser* user,
                               IZoomVideoSDKShareAction* shareAction) override {
        // Called when share content type changes
    }
    
    void onFailedToStartShare(IZoomVideoSDKShareHelper* helper,
                              IZoomVideoSDKUser* user) override {
        // Called when share fails to start
    }
    
    void onShareContentSizeChanged(IZoomVideoSDKShareHelper* helper,
                                   IZoomVideoSDKUser* user,
                                   IZoomVideoSDKShareAction* shareAction) override {
        // Called when share size changes
    }
    
    void onShareCanvasSubscribeFail(IZoomVideoSDKUser* user, void* handle,
                                    IZoomVideoSDKShareAction* shareAction) override {
        // Called when share subscription fails
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // CHAT EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onChatNewMessageNotify(IZoomVideoSDKChatHelper* helper,
                                IZoomVideoSDKChatMessage* messageItem) override {
        // Called when new chat message received
    }
    
    void onChatMsgDeleteNotification(IZoomVideoSDKChatHelper* helper,
                                     const zchar_t* msgID,
                                     ZoomVideoSDKChatMessageDeleteType deleteBy) override {
        // Called when chat message deleted
    }
    
    void onChatPrivilegeChanged(IZoomVideoSDKChatHelper* helper,
                                ZoomVideoSDKChatPrivilegeType privilege) override {
        // Called when chat privilege changes
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // COMMAND CHANNEL EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onCommandReceived(IZoomVideoSDKUser* sender, const zchar_t* strCmd) override {
        // Called when command received
    }
    
    void onCommandChannelConnectResult(bool isSuccess) override {
        // Called when command channel connection result
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // RECORDING EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onCloudRecordingStatus(RecordingStatus status,
                                IZoomVideoSDKRecordingConsentHandler* handler) override {
        // Called when cloud recording status changes
    }
    
    void onUserRecordingConsent(IZoomVideoSDKUser* user) override {
        // Called when user gives recording consent
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // LIVE STREAM EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onLiveStreamStatusChanged(IZoomVideoSDKLiveStreamHelper* helper,
                                   ZoomVideoSDKLiveStreamStatus status) override {
        // Called when live stream status changes
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // LIVE TRANSCRIPTION EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onLiveTranscriptionStatus(ZoomVideoSDKLiveTranscriptionStatus status) override {
        // Called when transcription status changes
    }
    
    void onLiveTranscriptionMsgInfoReceived(ILiveTranscriptionMessageInfo* info) override {
        // Called when transcription message received
    }
    
    void onOriginalLanguageMsgReceived(ILiveTranscriptionMessageInfo* info) override {
        // Called when original language message received
    }
    
    void onLiveTranscriptionMsgError(ILiveTranscriptionLanguage* spokenLanguage,
                                     ILiveTranscriptionLanguage* transcriptLanguage) override {
        // Called on transcription error
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // PHONE EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onInviteByPhoneStatus(PhoneStatus status, PhoneFailedReason reason) override {
        // Called when phone invite status changes
    }
    
    void onCalloutJoinSuccess(IZoomVideoSDKUser* user, const zchar_t* phoneNumber) override {
        // Called when callout user joins
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // CAMERA CONTROL EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onCameraControlRequestResult(IZoomVideoSDKUser* user, bool isApproved) override {
        // Called when camera control request result
    }
    
    void onCameraControlRequestReceived(IZoomVideoSDKUser* user,
                                        ZoomVideoSDKCameraControlRequestType requestType,
                                        IZoomVideoSDKCameraControlRequestHandler* handler) override {
        // Called when camera control request received
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // REMOTE CONTROL EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onRemoteControlStatus(IZoomVideoSDKUser* user,
                               IZoomVideoSDKShareAction* shareAction,
                               ZoomVideoSDKRemoteControlStatus status) override {
        // Called when remote control status changes
    }
    
    void onRemoteControlRequestReceived(IZoomVideoSDKUser* user,
                                        IZoomVideoSDKShareAction* shareAction,
                                        IZoomVideoSDKRemoteControlRequestHandler* handler) override {
        // Called when remote control request received
    }
    
    void onRemoteControlServiceInstallResult(bool bSuccess) override {
        // Called when remote control service install result
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // MULTI-CAMERA EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onMultiCameraStreamStatusChanged(ZoomVideoSDKMultiCameraStreamStatus status,
                                          IZoomVideoSDKUser* user,
                                          IZoomVideoSDKRawDataPipe* pipe) override {
        // Called when multi-camera stream status changes
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // DEVICE EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onMicSpeakerVolumeChanged(unsigned int micVolume,
                                   unsigned int speakerVolume) override {
        // Called when mic/speaker volume changes
    }
    
    void onAudioDeviceStatusChanged(ZoomVideoSDKAudioDeviceType type,
                                    ZoomVideoSDKAudioDeviceStatus status) override {
        // Called when audio device status changes
    }
    
    void onTestMicStatusChanged(ZoomVideoSDK_TESTMIC_STATUS status) override {
        // Called when test mic status changes
    }
    
    void onSelectedAudioDeviceChanged() override {
        // Called when selected audio device changes
    }
    
    void onCameraListChanged() override {
        // Called when camera list changes
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // NETWORK EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onUserVideoNetworkStatusChanged(ZoomVideoSDKNetworkStatus status,
                                         IZoomVideoSDKUser* user) override {
        // Called when video network status changes
    }
    
    void onProxyDetectComplete() override {
        // Called when proxy detection completes
    }
    
    void onProxySettingNotification(IZoomVideoSDKProxySettingHandler* handler) override {
        // Called when proxy settings notification
    }
    
    void onSSLCertVerifiedFailNotification(IZoomVideoSDKSSLCertificateInfo* info) override {
        // Called when SSL cert verification fails
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // CRC EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onCallCRCDeviceStatusChanged(ZoomVideoSDKCRCCallStatus status) override {
        // Called when CRC device status changes
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // ANNOTATION EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onAnnotationHelperCleanUp(IZoomVideoSDKAnnotationHelper* helper) override {
        // Called when annotation helper cleanup
    }
    
    void onAnnotationPrivilegeChange(IZoomVideoSDKUser* user,
                                     IZoomVideoSDKShareAction* shareAction) override {
        // Called when annotation privilege changes
    }
    
    void onAnnotationHelperActived(void* handle) override {
        // Called when annotation helper activated
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // FILE TRANSFER EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onSendFileStatus(IZoomVideoSDKSendFile* file,
                          const FileTransferStatus& status) override {
        // Called when send file status changes
    }
    
    void onReceiveFileStatus(IZoomVideoSDKReceiveFile* file,
                             const FileTransferStatus& status) override {
        // Called when receive file status changes
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // INCOMING LIVE STREAM EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onBindIncomingLiveStreamResponse(bool bSuccess, const zchar_t* strStreamKeyID) override {
        // Called when bind incoming live stream response
    }
    
    void onUnbindIncomingLiveStreamResponse(bool bSuccess, const zchar_t* strStreamKeyID) override {
        // Called when unbind incoming live stream response
    }
    
    void onIncomingLiveStreamStatusResponse(bool bSuccess,
                                            IVideoSDKVector<IncomingLiveStreamStatus>* list) override {
        // Called when incoming live stream status response
    }
    
    void onStartIncomingLiveStreamResponse(bool bSuccess, const zchar_t* strStreamKeyID) override {
        // Called when start incoming live stream response
    }
    
    void onStopIncomingLiveStreamResponse(bool bSuccess, const zchar_t* strStreamKeyID) override {
        // Called when stop incoming live stream response
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // SHARE SETTING & CONTENT EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onShareSettingChanged(ZoomVideoSDKShareSetting setting) override {
        // Called when share settings change
    }
    
    void onUnsharingWindowsChanged(IVideoSDKVector<void*>* windowsList,
                                   IZoomVideoSDKShareHelper* pShareHelper,
                                   IZoomVideoSDKUser* pUser,
                                   IZoomVideoSDKShareAction* pShareAction) override {
        // Called when list of unsharing windows changes (macOS only)
    }
    
    void onSharingActiveMonitorChanged(IVideoSDKVector<void*>* monitorIDs,
                                       IZoomVideoSDKShareHelper* pShareHelper,
                                       IZoomVideoSDKUser* pUser,
                                       IZoomVideoSDKShareAction* pShareAction) override {
        // Called when active monitors displaying share changes
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // AUDIO LEVEL & NETWORK EVENTS (NEW)
    // ═══════════════════════════════════════════════════════════════════════
    
    void onAudioLevelChanged(unsigned int level, bool bAudioSharing,
                            IZoomVideoSDKUser* pUser) override {
        // Called when audio level changes (range 0-9)
    }
    
    void onUserNetworkStatusChanged(ZoomVideoSDKDataType type,
                                    ZoomVideoSDKNetworkStatus level,
                                    IZoomVideoSDKUser* pUser) override {
        // Called when network status changes for specific data type
    }
    
    void onUserOverallNetworkStatusChanged(ZoomVideoSDKNetworkStatus level,
                                           IZoomVideoSDKUser* pUser) override {
        // Called when overall network status changes
    }
    
    void onShareNetworkStatusChanged(ZoomVideoSDKNetworkStatus shareNetworkStatus,
                                     bool isSendingShare) override {
        // Called when share network status changes (deprecated)
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // LIVE TRANSCRIPTION EVENTS (ADDITIONAL)
    // ═══════════════════════════════════════════════════════════════════════
    
    void onSpokenLanguageChanged(ILiveTranscriptionLanguage* spokenLanguage) override {
        // Called when spoken language changes
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // ANNOTATION EVENTS (ADDITIONAL)
    // ═══════════════════════════════════════════════════════════════════════
    
    void onAnnotationToolTypeChanged(IZoomVideoSDKAnnotationHelper* helper,
                                     void* handle,
                                     ZoomVideoSDKAnnotationToolType toolType) override {
        // Called when annotation tool type changes
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // WHITEBOARD EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onUserWhiteboardShareStatusChanged(IZoomVideoSDKUser* user,
                                            IZoomVideoSDKWhiteboardHelper* helper) override {
        // Called when whiteboard share status changes
    }
    
    void onWhiteboardExported(ZoomVideoSDKExportFormat format,
                              unsigned char* data, long length) override {
        // Called when whiteboard export completes
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // SUBSESSION (BREAKOUT ROOM) EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onSubSessionStatusChanged(ZoomVideoSDKSubSessionStatus status,
                                   IVideoSDKVector<ISubSessionKit*>* pSubSessionKitList) override {
        // Called when subsession status changes
    }
    
    void onSubSessionManagerHandle(IZoomVideoSDKSubSessionManager* pManager) override {
        // Called when user gains subsession manager privilege
    }
    
    void onSubSessionParticipantHandle(IZoomVideoSDKSubSessionParticipant* pParticipant) override {
        // Called when user gains/loses subsession participant privileges
    }
    
    void onSubSessionUsersUpdate(ISubSessionKit* pSubSessionKit) override {
        // Called when subsession users are updated
    }
    
    void onBroadcastMessageFromMainSession(const zchar_t* sMessage,
                                           const zchar_t* sUserName) override {
        // Called when receiving broadcast message from main session
    }
    
    void onSubSessionUserHelpRequest(ISubSessionUserHelpRequestHandler* pHandler) override {
        // Called when receiving help request from subsession
    }
    
    void onSubSessionUserHelpRequestResult(ZoomVideoSDKUserHelpRequestResult eResult) override {
        // Called with help request result
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // BROADCAST STREAMING EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onStartBroadcastResponse(bool bSuccess, const zchar_t* channelID) override {
        // Called when start broadcast response received
    }
    
    void onStopBroadcastResponse(bool bSuccess) override {
        // Called when stop broadcast response received
    }
    
    void onGetBroadcastControlStatus(bool bSuccess,
                                     ZoomVideoSDKBroadcastControlStatus status) override {
        // Called when get broadcast status response received
    }
    
    void onStreamingJoinStatusChanged(ZoomVideoSDKStreamingJoinStatus status) override {
        // Called when viewer's join status changes
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // RTMS (REAL-TIME MEDIA STREAMS) EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onRealTimeMediaStreamsStatus(RealTimeMediaStreamsStatus status) override {
        // Called when RTMS status changes
    }
    
    void onRealTimeMediaStreamsFail(RealTimeMediaStreamsFailReason failReason) override {
        // Called when RTMS fails
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // CANVAS SNAPSHOT EVENTS
    // ═══════════════════════════════════════════════════════════════════════
    
    void onCanvasSnapshotTaken(IZoomVideoSDKUser* pUser, bool isShare) override {
        // Called when canvas snapshot is taken successfully
    }
    
    void onCanvasSnapshotIncompatible(IZoomVideoSDKUser* pUser) override {
        // Called when snapshot cannot be taken due to compatibility
    }
};
```

---

## Most Important Callbacks

| Callback | When to Use |
|----------|-------------|
| `onSessionJoin` | Start audio/video, subscribe to self |
| `onSessionLeave` | Cleanup resources |
| `onError` | Handle errors |
| `onUserJoin` | Track new users (but don't subscribe video here!) |
| `onUserLeave` | Cleanup user resources |
| `onUserVideoStatusChanged` | **Subscribe to video here** |
| `onUserAudioStatusChanged` | Track mute/unmute |
| `onChatNewMessageNotify` | Handle chat messages |
| `onUserShareStatusChanged` | Subscribe to screen share |
| `onVideoCanvasSubscribeFail` | Handle subscription failures |

---

## Related Documentation

- [SDK Architecture Pattern](../concepts/sdk-architecture-pattern.md) - Event-driven design
- [Video Rendering](../examples/video-rendering.md) - Using video callbacks
- [Build Errors](../troubleshooting/build-errors.md) - Abstract class errors
- [API Reference](windows-reference.md) - Full method signatures

---

**TL;DR**: Copy the template above and implement all methods. Focus on session, user, video, and audio events for basic functionality.
````

</details>
