# シングルトン・ヒエラルキー:ナビゲーションガイド

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/concepts/singleton-hierarchy.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/concepts/singleton-hierarchy.md`

# シングルトン・ヒエラルキー:ナビゲーションガイド

## 概要

ZoomウィンドウズミーティングSDKは、 **サービスロケータパターン** - 特定の機能に根元サービスから移動するシングルトンのツリー。オブジェクトを構成しない、それらに悪影響を及ぼす。

``````text
行きたい... ナビゲートする...
─────────────────────────────────────────────────────
ミュートオーディオの受信サービス → IMeetingAudioController
ブレイクアウトルームの生成 IMeetingService → IMeetingBOController → IBOCreator
リモートカメラの受信制御サービス → IMeetingVideoController → IMeetingCameraHelper
ライブストリームを開始 IMeetingService → IMeetingLiveStreamController
質問を追加 IMeetingService → IMeetingQAController
通訳の入力を有効にします。サービス → 受信設定コントロール
バッチは、連絡先IAuthService → INotificationServiceHelper → IPresenceHelper → IBatchRequestContactHelperを招待します
``````

---

## 完全な階層 (4 レベル深い)

``````text
レベル0:グローバルファクトリー機能( zoom_sdk.h)
│
─├ 壁紙レベル1: IAuthService
│ ├─ レベル2: IDirectShareServiceHelper [LEAF]
│ └─ レベル2: 通知サービスヘルパー
│ └─ レベル3:IPresenceHelper
│ └─ レベル4: IBatchRequestContactHelper [LEAF - MAX DEPTH]
│
─├ 壁紙レベル1: 入試サービス
│   │
│   │   ══════════════════════════════════════════════════════════════
│ CROSS-PLATFORM CONTROLLERS(全プラットフォーム)
│   │   ══════════════════════════════════════════════════════════════
│   │
│ ├─ レベル2: 映像制御
│ ├─ │ ├─ │ │
│ ├─ │ ├─ │ │
│ └─ 壁紙レベル3:ICameraController [LEAF - Windows]
│   │
│ ├─ レベル2: オーディオコントロールラー [LEAF]
│ ├─ レベル2: インポートコンストラクタ [LEAF]
│ ├─ レベル2: チャットコントロールラー [LEAF]
│ ├─ ├─ レベル2: 記録制御器 [LEAF]
│ ├─ ├─ レベル2: コンポーネントのコントロールラー [LEAF]
│ ├─ ├─ レベル2: 会議室コントロールラー【LEAF】
│ ├─ レベル2: メーリングウェビナーコントロールラー [LEAF]
│ ├─ レベル2: 入出力用ルーラ [LEAF]
│ ├─ ├─ レベル2: インポートレマインダーコントロールラー [LEAF]
│ ├─ ├─ レベル2: 暗号化制御器 [LEAF]
│ ├─ レベル2: 設定の入力 [LEAF]
│ ├─ ├─ レベル2: IListFactory [LEAF - ユーティリティ]
│   │
│ ├─ レベル2: 入江BOController(ブレイクアウトルーム)
│ ├─ │ │ │
│ │ └─ 壁紙レベル4: IBatchCreateBOHelper [LEAF - MAX DEPTH]
│ ├─ │ ├─ │ │
│ ├─ │ ├─ │ │
│ ├─ │ ├─ │ │
│ └─ 圧力 3: IBOData [LEAF]
│   │
│ ├─ レベル2: 帝国制御器
│ ├─ ├─ 壁紙・DVD・
│ ├─ │ ├─ │ │
│ └─ 圧力レベル3: 数値化AICompanionQueryHelper [LEAF]
│   │
│   │   ══════════════════════════════════════════════════════════════
│ WINDOWS-ONLY CONTROLLERS(#if define(WIN32)) の使い方
│   │   ══════════════════════════════════════════════════════════════
│   │
│ ├─ レベル2: 入出力UIコントロールラー [LEAF - Windows]
│   │
│ ├─ ├─ レベル2: イノテーションコントロールラー
│ └─ 壁紙レベル3: ICustomizedAnnotationController [LEAF - カスタムUI]
│   │
│ ├─ ├─ リモートコントロールラー(LEAF - Windows)
│ ├─ レベル2: パワーアップH323ヘルパー [LEAF - Windows]
│ ├─ レベル2: 携帯電話ヘパ[LEAF - Windows]
│ ├─ レベル2: ライブストリームコントロールラー [LEAF - Windows]
│ ├─ ├─ レベル2: IClosedCaptionController [LEAF - Windows]
│ ├─ ├─ レベル2: IZoomRealNameAuthMeetingHelper [LEAF - Windows]
│ ├─ レベル2: 品質管理ツール「LEAF - Windows」
│ ├─ レベル2: 受信通訳コントロールラー [LEAF - Windows]
│ ├─ レベル2: 暗黙の通訳コントロールラー [LEAF - Windows]
│ ├─ IEmojiReactionController [LEAF - Windows] を 読みます。
│ ├─ レベル2: 伊予制御器 [LEAF - Windows]
│ ├─ ├─ レベル2: 入植ホワイトボードコントロールラー [LEAF - Windows]
│ ├─ ├─ レベル2: ドキュメントコントロールラー [LEAF - Windows]
│ ├─ レベル2: 天井板(ImeetingPollingController) [LEAF - Windows]
│ ├─ ├─ レベル2: リモートサポート制御器 [LEAF - Windows]
│ ├─ ├─ レベル2: 暗記者コントロールラー [LEAF - Windows]
│ ├─ ├─ 映像・
│   │
│ └─ レベル2: ICustomImmersiveController
│ └─ レベル3: ICustomImmersivePreLayoutHelper [LEAF]
│
─├ 壁紙レベル1: ISettingService
│ ├─ レベル2: I GeneralSettingContext [LEAF]
│ ├─ ├─ レベル2: IAudioSettingContext [LEAF]
│ ├─ レベル2: IVideoSettingContext [LEAF]
│ ├─ ├─ レベル2: 記録設定コンテキスト [LEAF]
│ ├─ レベル2: IShareSettingContext [LEAF]
│ ├─ ├─ レベル2: 統計設定コンテキスト [LEAF]
│ └─ レベル2: IWallpaperSettingContext [LEAF]
│
─├ 壁紙レベル1:INetworkConnectionHelper [LEAF]
│
└ 壁紙レベル1:ICustomizedUIMgr(カスタムUIモード)
    ─├ 壁紙レベル2:ICustomizedVideoContainer(工場製作)
    ─├ 壁紙レベル2:ICustomizedShareRender(工場作成)
    └ 壁紙レベル2:ICustomizedImmersiveContainer(工場製作)
``````

---

## 機能ドメインによるコントローラーの参照

### クロスプラットフォームコントローラ

| コントローラー | ゲッター方法 | 目的 |
|------------|---------------|---------|
| `IMeetingVideoController` | `GetMeetingVideoController()` | ビデオオン/オフ、スポットライト、ピン、バーチャル背景 |
| `IMeetingAudioController` | `GetMeetingAudioController()` | ミュート/アンミュート、VoIP、オーディオデバイス選択 |
| `IMeetingShareController` | `GetMeetingShareController()` | スクリーン/アプリ共有、設定を共有する |
| `IMeetingChatController` | `GetMeetingChatController()` | チャット、ファイル転送 |
| `IMeetingRecordingController` | `GetMeetingRecordingController()` | ローカル/クラウドの録音制御 |
| `IMeetingParticipantsController` | `GetMeetingParticipantsController()` | ユーザーリスト、名前変更、削除、ロール |
| `IMeetingWaitingRoomController` | `GetMeetingWaitingRoomController()` | ドミトリー/拒否、待合室設定 |
| `IMeetingWebinarController` | `GetMeetingWebinarController()` | ウェビナー固有の制御、ペパニスト |
| `IMeetingRawArchivingController` | `GetMeetingRawArchivingController()` | コンプライアンスのための生のアーカイブ |
| `IMeetingReminderController` | `GetMeetingReminderController()` | 会議のリマインダーおよび通知 |
| `IMeetingEncryptionController` | `GetInMeetingEncryptionController()` | E2E暗号化ステータス |
| `IMeetingConfiguration` | `GetMeetingConfiguration()` | 会議の行動構成 |
| `IMeetingBOController` | `GetMeetingBOController()` | ブレイクアウトルーム(レベル3ヘルパー) |
| `IMeetingAICompanionController` | `GetMeetingAICompanionController()` | AI Companion 機能 (レベル 3 ヘルパー) |
| `IListFactory` | `GetListFactory()` | SDKリストオブジェクトを作成する工場 |

### Windows のみのコントローラー

| コントローラー | ゲッター方法 | 目的 |
|------------|---------------|---------|
| `IMeetingUIController` | `GetUIController()` | SDK UIウィンドウ制御、ツールバーカスタマイズ |
| `IAnnotationController` | `GetAnnotationController()` | 共有コンテンツのドローイング/注釈 |
| `IMeetingRemoteController` | `GetMeetingRemoteController()` | 共有コンテンツのリモートコントロール |
| `IMeetingH323Helper` | `GetH323Helper()` | H.323/SIP ルーム システム統合 |
| `IMeetingPhoneHelper` | `GetMeetingPhoneHelper()` | PSTNダイヤルイン/ダイヤルアウト |
| `IMeetingLiveStreamController` | `GetMeetingLiveStreamController()` | YouTube/Facebook/custom RTMPストリーミング |
| `IClosedCaptionController` | `GetMeetingClosedCaptionController()` | クローズドキャプション、ライブトランスクリプション |
| `IZoomRealNameAuthMeetingHelper` | `GetMeetingRealNameAuthController()` | 中国リアルタイム認証 |
| `IMeetingQAController` | `GetMeetingQAController()` | ウェビナーQ&A機能 |
| `IMeetingInterpretationController` | `GetMeetingInterpretationController()` | 通訳通訳チャンネル |
| `IMeetingSignInterpretationController` | `GetMeetingSignInterpretationController()` | 署名言語通訳 |
| `IEmojiReactionController` | `GetMeetingEmojiReactionController()` | 申し訳ありません、このコンテンツはただ今 アメリカ英語 のみです。 |
| `IMeetingAANController` | `GetMeetingAANController()` | 高度なオーディオネットワーク |
| `ICustomImmersiveController` | `GetMeetingImmersiveController()` | 没入型ビュー/セン(レベル3ヘルパー) |
| `IMeetingWhiteboardController` | `GetMeetingWhiteboardController()` | 折りたたみ式ホワイトボード |
| `IMeetingDocsController` | `GetMeetingDocsController()` | ミーティング文書共有 |
| `IMeetingPollingController` | `GetMeetingPollingController()` | ポルズとクイズ |
| `IMeetingRemoteSupportController` | `GetMeetingRemoteSupportController()` | リモートサポート機能 |
| `IMeetingIndicatorController` | `GetMeetingIndicatorController()` | UIインジケータとステータス |
| `IMeetingProductionStudioController` | `GetMeetingProductionStudioController()` | 生産スタジオ/ブロードキャスト機能 |

---

## 各レベルを使用するとき

| レベル | いつか | 例 |
|-------|------|---------|
| **レベル1** | 参加前にアプリの起動 | `CreateMeetingService()`, `CreateAuthService()` |
| **レベル2** | ミーティングに参加した後、機能 | `meetingService->GetMeetingAudioController()` |
| **レベル3** | 専門サブフィード | `boController->GetBOCreatorHelper()` |
| **レベル4** | バッチ/バルク操作のため | `boCreator->GetBatchCreateBOHelper()` |

---

## 使い方(ユニバーサルパターン)

それぞれの機能が次のようになります。 **同じ3ステップパターン** :

``````text
// ステップ1:コントローラー(シングルトン)に移動
IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();

// ステップ2:イベントリスナーを登録する(observerパターン)
audioCtrl->SetEvent(new MyAudioEventListener());

// ステップ3:コールメソッド
audioCtrl->MuteAudio(userId, true);
``````

---

## 深さによる例

### レベル2 - 基本機能(オーディオ)

``````text
// コントローラーを入手
IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();

// 利用する
audioCtrl->JoinVoip();
audioCtrl->MuteAudio(0, true);  // 0 = 自己
``````

### レベル3 - サブ機能(ブレイクアウトルーム作成)

``````text
// ナビゲート:レベル1 → レベル2 → レベル3
IMeetingBOController* boCtrl = meetingService->GetMeetingBOController();
IBOCreator* creator = boCtrl->GetBOCreatorHelper();

// 利用する
creator->CreateBreakoutRoom(L"Room 1");
creator->AssignUserToBO(strUserID, strBOID);
``````

### レベル4 - バッチ操作(バルクルーム作成)

``````text
// ナビゲート:レベル1→レベル2→レベル3→レベル4
IMeetingBOController* boCtrl = meetingService->GetMeetingBOController();
IBOCreator* creator = boCtrl->GetBOCreatorHelper();
IBatchCreateBOHelper* batch = creator->GetBatchCreateBOHelper();

// 使う(transactionパターン)
batch->CreateBOTransactionBegin();
batch->AddNewBoToList(L"Room 1");
batch->AddNewBoToList(L"Room 2");
batch->AddNewBoToList(L"Room 3");
batch->CreateBoTransactionCommit();  // 一度に3つすべてを作成
``````

---

## なぜ階層外科学者

| 奥行 奥行 | 設計目的 |
|-------|----------------|
| **レベル1**(サービス) | ライフサイクル管理 - 一度作成され、クリーンアップで破壊される |
| **レベル2** (管理者) | 機能グループ - 1つのドメインごとのコントローラー |
| **レベル3** (ヘラーパー) | 役割ベースのアクセス - ホスト対出席者のための異なるヘルパー |
| **レベル4** (バッチ) | パフォーマンスの最適化 - N個人呼び出しではなくバルクオプス |

---

## 実践的なルール

### 1. 早期に東へキャッシュしないでください

コントローラは、会議でない場合`nullptr`を返します。

``````text
// WRONG - 会議が参加する前にキャッシュ
IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();
meetingService->Join(joinParam);
audioCtrl->MuteAudio(0, true);  // オーディオCtrlはnullptrになるかもしれません!

// 右 - 参加後取得
meetingService->Join(joinParam);
// ... MEETING_STATUS_INMEETINGコールバック待ち...
IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();
if (audioCtrl) {
    audioCtrl->MuteAudio(0, true);
}
``````

### 2. 状態の変更後のリゲット

参加/退会後、コントローラーを再度入手してください。前のポインタは無効です。

### 3. nullptr のチェック

ホストのみで利用可能ないくつかのヘルパー:

``````text
IBOCreator* creator = boCtrl->GetBOCreatorHelper();
if (creator) {
    // ホストのみが有効なクリエイターを取得します
    creator->CreateBreakoutRoom(L"Room 1");
}
``````

### 4. 可能になる場合のバッチ

レベル4ヘルパーは、パフォーマンスのために特に存在します。

``````text
// SLOW - 個人コール10個
for (int i = 0; i < 10; i++) {
    creator->CreateBreakoutRoom(roomNames[i]);
}

// FAST - 1バッチコール
IBatchCreateBOHelper* batch = creator->GetBatchCreateBOHelper();
batch->CreateBOTransactionBegin();
for (int i = 0; i < 10; i++) {
    batch->AddNewBoToList(roomNames[i]);
}
batch->CreateBoTransactionCommit();
``````

---

## 最深部のパス(最大深さ=4)

| パス | ユースケース |
|------|----------|
| `IMeetingService` → `IMeetingBOController` → `IBOCreator` → `IBatchCreateBOHelper` | バルクブレイクアウトルーム作成 |
| `IAuthService` → `INotificationServiceHelper` → `IPresenceHelper` → `IBatchRequestContactHelper` | バルク接触操作 |

---

## クイック参照: 共通の運行道

### コア会議の特徴

| 機能 | 運行道 |
|---------|-----------------|
| オーディオ制御 | `IMeetingService` → `GetMeetingAudioController()` |
| ビデオ制御 | `IMeetingService` → `GetMeetingVideoController()` |
| スクリーン共有 | `IMeetingService` → `GetMeetingShareController()` |
| チャット | `IMeetingService` → `GetMeetingChatController()` |
| 録画 | `IMeetingService` → `GetMeetingRecordingController()` |
| 参加人数 | `IMeetingService` → `GetMeetingParticipantsController()` |
| 待合室 | `IMeetingService` → `GetMeetingWaitingRoomController()` |
| ブレイクアウトルーム | `IMeetingService` → `GetMeetingBOController()` → `GetBO*Helper()` |
| AIコンパニオン | `IMeetingService` → `GetMeetingAICompanionController()` |
| AIスマートサマリー | `IMeetingService` → `GetMeetingAICompanionController()` → `GetMeetingAICompanionSmartSummaryHelper()` |
| AI の問い合わせ | `IMeetingService` → `GetMeetingAICompanionController()` → `GetMeetingAICompanionQueryHelper()` |
| リモートカメラ | `IMeetingService` → `GetMeetingVideoController()` → `GetMeetingCameraHelper()` |
| 映像注文(ギャラリー) | `IMeetingService` → `GetMeetingVideoController()` → `GetSetVideoOrderHelper()` |
| ローカルカメラデバイス | `IMeetingService` → `GetMeetingVideoController()` → `GetMyCameraController()` |

### Windowsのみの機能

| 機能 | 運行道 |
|---------|-----------------|
| ライブストリーミング | `IMeetingService` → `GetMeetingLiveStreamController()` |
| Q&A(ウェビナー) | `IMeetingService` → `GetMeetingQAController()` |
| 通訳 | `IMeetingService` → `GetMeetingInterpretationController()` |
| 署名言語 | `IMeetingService` → `GetMeetingSignInterpretationController()` |
| 閉鎖したキャプション | `IMeetingService` → `GetMeetingClosedCaptionController()` |
| 注釈 | `IMeetingService` → `GetAnnotationController()` |
| 注釈(カスタムUI) | `IMeetingService` → `GetAnnotationController()` → `GetCustomizedAnnotationController()` |
| 絵文字の反応 | `IMeetingService` → `GetMeetingEmojiReactionController()` |
| ポーリング | `IMeetingService` → `GetMeetingPollingController()` |
| ホワイトボード | `IMeetingService` → `GetMeetingWhiteboardController()` |
| ドキュメント | `IMeetingService` → `GetMeetingDocsController()` |
| H.323/SIP | `IMeetingService` → `GetH323Helper()` |
| 電話ダイヤルイン/アウト | `IMeetingService` → `GetMeetingPhoneHelper()` |
| リモート・コントロール | `IMeetingService` → `GetMeetingRemoteController()` |
| 没入型ビュー | `IMeetingService` → `GetMeetingImmersiveController()` |
| UI 制御 | `IMeetingService` → `GetUIController()` |

### 設定と事前ミーティング

| 機能 | 運行道 |
|---------|-----------------|
| オーディオ設定 | `ISettingService` → `GetAudioSettings()` |
| ビデオ設定 | `ISettingService` → `GetVideoSettings()` |
| 記録設定 | `ISettingService` → `GetRecordingSettings()` |
| 共有設定 | `ISettingService` → `GetShareSettings()` |
| Presence/contacts | `IAuthService` → `GetNotificationServiceHelper()` → `GetPresenceHelper()` |

---

## 推奨コントローラとヘルパー

| 推奨される | 交換用 |
|------------|-------------|
| `IMeetingSmartSummaryController` | 利用条件 `IMeetingAICompanionController` |
| `IMeetingSmartSummaryHelper` | 利用条件 `IMeetingAICompanionSmartSummaryHelper` ビア `GetMeetingAICompanionSmartSummaryHelper()` |

---

## プラットフォームの可用性の概要

| 分類 | カウント数 | プラットフォーム |
|----------|-------|----------|
| クロスプラットフォームコントローラ | 15 | Windows, macOS, Linux |
| Windows 専用コントローラー | 20 | Windowsのみ ( `#if defined(WIN32)` ) |
| **総合TOP** | **35** | — |

> **注意:** : プラットフォーム横断アプリの開発時、Windows専用コントローラーアクセスの周りにある`#if defined(WIN32)`ガードを使用する。

---

## 関連文書

- [SDK 建築パターン](sdk-architecture-pattern.md) - ユニバーサル3段パターン
- [カスタムUIアーキテクチャ](custom-ui-architecture.md) - カスタムUI固有の階層
- [ブレイクアウトルーム例](../examples/breakout-rooms.md) - 行動中のレベル3ヘルパー
- [チャット例](../examples/chat.md) - チャットコントロールの使用方法
- [キャプション/トランスクリプション例](../examples/captions-transcription.md) - IClosedCaptionController の使用状況
- [ローカル録画例](../examples/local-recording.md) - インポート記録制御子の使用
- [ビデオ高度の例](../examples/video-advanced.md) - カメラ制御、ビデオ注文(レベル3ヘルパー)
- [AIのコンパニオン例](../examples/ai-companion.md) - スマートサマリー、AI クエリ(レベル3ヘルパー)

---

**TL;DR** : 階層はナビゲーションマップです。サービスを開始し、必要な機能にドリルダウンしてメソッドを呼び出します。より深いレベル=より専門的な操作。Windowsには他のプラットフォームでは利用できない20の追加のコントローラーがあります。

---

<details>
<summary>原文を開く</summary>

````text
# Singleton Hierarchy: Navigation Guide

## Overview

The Zoom Windows Meeting SDK uses a **service locator pattern** - a tree of singletons where you navigate from root services down to specific features. You don't construct objects; you traverse to them.

```
You want to...              You navigate to...
─────────────────────────────────────────────────────
Mute audio                  IMeetingService → IMeetingAudioController
Create breakout rooms       IMeetingService → IMeetingBOController → IBOCreator
Control remote camera       IMeetingService → IMeetingVideoController → IMeetingCameraHelper
Start live stream           IMeetingService → IMeetingLiveStreamController
Add Q&A questions           IMeetingService → IMeetingQAController
Enable interpretation       IMeetingService → IMeetingInterpretationController
Batch invite contacts       IAuthService → INotificationServiceHelper → IPresenceHelper → IBatchRequestContactHelper
```

---

## Complete Hierarchy (4 Levels Deep)

```
Level 0: Global Factory Functions (zoom_sdk.h)
│
├─► Level 1: IAuthService
│   ├─► Level 2: IDirectShareServiceHelper                              [LEAF]
│   └─► Level 2: INotificationServiceHelper
│       └─► Level 3: IPresenceHelper
│           └─► Level 4: IBatchRequestContactHelper                     [LEAF - MAX DEPTH]
│
├─► Level 1: IMeetingService
│   │
│   │   ══════════════════════════════════════════════════════════════
│   │   CROSS-PLATFORM CONTROLLERS (All platforms)
│   │   ══════════════════════════════════════════════════════════════
│   │
│   ├─► Level 2: IMeetingVideoController
│   │   ├─► Level 3: IMeetingCameraHelper                               [LEAF]
│   │   ├─► Level 3: ISetVideoOrderHelper                               [LEAF - Windows]
│   │   └─► Level 3: ICameraController                                  [LEAF - Windows]
│   │
│   ├─► Level 2: IMeetingAudioController                                [LEAF]
│   ├─► Level 2: IMeetingShareController                                [LEAF]
│   ├─► Level 2: IMeetingChatController                                 [LEAF]
│   ├─► Level 2: IMeetingRecordingController                            [LEAF]
│   ├─► Level 2: IMeetingParticipantsController                         [LEAF]
│   ├─► Level 2: IMeetingWaitingRoomController                          [LEAF]
│   ├─► Level 2: IMeetingWebinarController                              [LEAF]
│   ├─► Level 2: IMeetingRawArchivingController                         [LEAF]
│   ├─► Level 2: IMeetingReminderController                             [LEAF]
│   ├─► Level 2: IMeetingEncryptionController                           [LEAF]
│   ├─► Level 2: IMeetingConfiguration                                  [LEAF]
│   ├─► Level 2: IListFactory                                           [LEAF - utility]
│   │
│   ├─► Level 2: IMeetingBOController (Breakout Rooms)
│   │   ├─► Level 3: IBOCreator
│   │   │   └─► Level 4: IBatchCreateBOHelper                           [LEAF - MAX DEPTH]
│   │   ├─► Level 3: IBOAdmin                                           [LEAF]
│   │   ├─► Level 3: IBOAssistant                                       [LEAF]
│   │   ├─► Level 3: IBOAttendee                                        [LEAF]
│   │   └─► Level 3: IBOData                                            [LEAF]
│   │
│   ├─► Level 2: IMeetingAICompanionController
│   │   ├─► Level 3: IMeetingSmartSummaryHelper                         [LEAF - DEPRECATED]
│   │   ├─► Level 3: IMeetingAICompanionSmartSummaryHelper              [LEAF]
│   │   └─► Level 3: IMeetingAICompanionQueryHelper                     [LEAF]
│   │
│   │   ══════════════════════════════════════════════════════════════
│   │   WINDOWS-ONLY CONTROLLERS (#if defined(WIN32))
│   │   ══════════════════════════════════════════════════════════════
│   │
│   ├─► Level 2: IMeetingUIController                                   [LEAF - Windows]
│   │
│   ├─► Level 2: IAnnotationController
│   │   └─► Level 3: ICustomizedAnnotationController                    [LEAF - Custom UI]
│   │
│   ├─► Level 2: IMeetingRemoteController                               [LEAF - Windows]
│   ├─► Level 2: IMeetingH323Helper                                     [LEAF - Windows]
│   ├─► Level 2: IMeetingPhoneHelper                                    [LEAF - Windows]
│   ├─► Level 2: IMeetingLiveStreamController                           [LEAF - Windows]
│   ├─► Level 2: IClosedCaptionController                               [LEAF - Windows]
│   ├─► Level 2: IZoomRealNameAuthMeetingHelper                         [LEAF - Windows]
│   ├─► Level 2: IMeetingQAController                                   [LEAF - Windows]
│   ├─► Level 2: IMeetingInterpretationController                       [LEAF - Windows]
│   ├─► Level 2: IMeetingSignInterpretationController                   [LEAF - Windows]
│   ├─► Level 2: IEmojiReactionController                               [LEAF - Windows]
│   ├─► Level 2: IMeetingAANController                                  [LEAF - Windows]
│   ├─► Level 2: IMeetingWhiteboardController                           [LEAF - Windows]
│   ├─► Level 2: IMeetingDocsController                                 [LEAF - Windows]
│   ├─► Level 2: IMeetingPollingController                              [LEAF - Windows]
│   ├─► Level 2: IMeetingRemoteSupportController                        [LEAF - Windows]
│   ├─► Level 2: IMeetingIndicatorController                            [LEAF - Windows]
│   ├─► Level 2: IMeetingProductionStudioController                     [LEAF - Windows]
│   │
│   └─► Level 2: ICustomImmersiveController
│       └─► Level 3: ICustomImmersivePreLayoutHelper                    [LEAF]
│
├─► Level 1: ISettingService
│   ├─► Level 2: IGeneralSettingContext                                 [LEAF]
│   ├─► Level 2: IAudioSettingContext                                   [LEAF]
│   ├─► Level 2: IVideoSettingContext                                   [LEAF]
│   ├─► Level 2: IRecordingSettingContext                               [LEAF]
│   ├─► Level 2: IShareSettingContext                                   [LEAF]
│   ├─► Level 2: IStatisticSettingContext                               [LEAF]
│   └─► Level 2: IWallpaperSettingContext                               [LEAF]
│
├─► Level 1: INetworkConnectionHelper                                   [LEAF]
│
└─► Level 1: ICustomizedUIMgr (Custom UI Mode)
    ├─► Level 2: ICustomizedVideoContainer (factory-created)
    ├─► Level 2: ICustomizedShareRender (factory-created)
    └─► Level 2: ICustomizedImmersiveContainer (factory-created)
```

---

## Controller Reference by Feature Domain

### Cross-Platform Controllers

| Controller | Getter Method | Purpose |
|------------|---------------|---------|
| `IMeetingVideoController` | `GetMeetingVideoController()` | Video on/off, spotlight, pin, virtual background |
| `IMeetingAudioController` | `GetMeetingAudioController()` | Mute/unmute, VoIP, audio device selection |
| `IMeetingShareController` | `GetMeetingShareController()` | Screen/app sharing, share settings |
| `IMeetingChatController` | `GetMeetingChatController()` | In-meeting chat, file transfer |
| `IMeetingRecordingController` | `GetMeetingRecordingController()` | Local/cloud recording control |
| `IMeetingParticipantsController` | `GetMeetingParticipantsController()` | User list, rename, remove, roles |
| `IMeetingWaitingRoomController` | `GetMeetingWaitingRoomController()` | Admit/deny users, waiting room settings |
| `IMeetingWebinarController` | `GetMeetingWebinarController()` | Webinar-specific controls, panelists |
| `IMeetingRawArchivingController` | `GetMeetingRawArchivingController()` | Raw archiving for compliance |
| `IMeetingReminderController` | `GetMeetingReminderController()` | Meeting reminders and notifications |
| `IMeetingEncryptionController` | `GetInMeetingEncryptionController()` | E2E encryption status |
| `IMeetingConfiguration` | `GetMeetingConfiguration()` | Meeting behavior configuration |
| `IMeetingBOController` | `GetMeetingBOController()` | Breakout rooms (has Level 3 helpers) |
| `IMeetingAICompanionController` | `GetMeetingAICompanionController()` | AI Companion features (has Level 3 helpers) |
| `IListFactory` | `GetListFactory()` | Factory for creating SDK list objects |

### Windows-Only Controllers

| Controller | Getter Method | Purpose |
|------------|---------------|---------|
| `IMeetingUIController` | `GetUIController()` | SDK UI window control, toolbar customization |
| `IAnnotationController` | `GetAnnotationController()` | Drawing/annotation on shared content |
| `IMeetingRemoteController` | `GetMeetingRemoteController()` | Remote control of shared content |
| `IMeetingH323Helper` | `GetH323Helper()` | H.323/SIP room system integration |
| `IMeetingPhoneHelper` | `GetMeetingPhoneHelper()` | PSTN dial-in/dial-out |
| `IMeetingLiveStreamController` | `GetMeetingLiveStreamController()` | YouTube/Facebook/custom RTMP streaming |
| `IClosedCaptionController` | `GetMeetingClosedCaptionController()` | Closed captions, live transcription |
| `IZoomRealNameAuthMeetingHelper` | `GetMeetingRealNameAuthController()` | China real-name authentication |
| `IMeetingQAController` | `GetMeetingQAController()` | Webinar Q&A feature |
| `IMeetingInterpretationController` | `GetMeetingInterpretationController()` | Language interpretation channels |
| `IMeetingSignInterpretationController` | `GetMeetingSignInterpretationController()` | Sign language interpretation |
| `IEmojiReactionController` | `GetMeetingEmojiReactionController()` | Emoji reactions (👍 🎉 etc.) |
| `IMeetingAANController` | `GetMeetingAANController()` | Advanced Audio Networking |
| `ICustomImmersiveController` | `GetMeetingImmersiveController()` | Immersive view/scenes (has Level 3 helper) |
| `IMeetingWhiteboardController` | `GetMeetingWhiteboardController()` | Collaborative whiteboard |
| `IMeetingDocsController` | `GetMeetingDocsController()` | In-meeting document sharing |
| `IMeetingPollingController` | `GetMeetingPollingController()` | Polls and quizzes |
| `IMeetingRemoteSupportController` | `GetMeetingRemoteSupportController()` | Remote support features |
| `IMeetingIndicatorController` | `GetMeetingIndicatorController()` | UI indicators and status |
| `IMeetingProductionStudioController` | `GetMeetingProductionStudioController()` | Production studio/broadcast features |

---

## When to Use Each Level

| Level | When | Example |
|-------|------|---------|
| **Level 1** | App startup, before joining | `CreateMeetingService()`, `CreateAuthService()` |
| **Level 2** | After joining meeting, for features | `meetingService->GetMeetingAudioController()` |
| **Level 3** | For specialized sub-features | `boController->GetBOCreatorHelper()` |
| **Level 4** | For batch/bulk operations | `boCreator->GetBatchCreateBOHelper()` |

---

## How to Use (Universal Pattern)

Every feature follows the **same 3-step pattern**:

```cpp
// Step 1: Navigate to the controller (singleton)
IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();

// Step 2: Register event listener (observer pattern)
audioCtrl->SetEvent(new MyAudioEventListener());

// Step 3: Call methods
audioCtrl->MuteAudio(userId, true);
```

---

## Examples by Depth

### Level 2 - Basic Feature (Audio)

```cpp
// Get controller
IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();

// Use it
audioCtrl->JoinVoip();
audioCtrl->MuteAudio(0, true);  // 0 = self
```

### Level 3 - Sub-Feature (Breakout Room Creation)

```cpp
// Navigate: Level 1 → Level 2 → Level 3
IMeetingBOController* boCtrl = meetingService->GetMeetingBOController();
IBOCreator* creator = boCtrl->GetBOCreatorHelper();

// Use it
creator->CreateBreakoutRoom(L"Room 1");
creator->AssignUserToBO(strUserID, strBOID);
```

### Level 4 - Batch Operations (Bulk Room Creation)

```cpp
// Navigate: Level 1 → Level 2 → Level 3 → Level 4
IMeetingBOController* boCtrl = meetingService->GetMeetingBOController();
IBOCreator* creator = boCtrl->GetBOCreatorHelper();
IBatchCreateBOHelper* batch = creator->GetBatchCreateBOHelper();

// Use it (transaction pattern)
batch->CreateBOTransactionBegin();
batch->AddNewBoToList(L"Room 1");
batch->AddNewBoToList(L"Room 2");
batch->AddNewBoToList(L"Room 3");
batch->CreateBoTransactionCommit();  // Creates all 3 at once
```

---

## Why the Hierarchy Exists

| Depth | Design Purpose |
|-------|----------------|
| **Level 1** (Services) | Lifecycle management - created once, destroyed at cleanup |
| **Level 2** (Controllers) | Feature grouping - one controller per domain |
| **Level 3** (Helpers) | Role-based access - different helpers for host vs attendee |
| **Level 4** (Batch) | Performance optimization - bulk ops instead of N individual calls |

---

## Practical Rules

### 1. Don't Cache Too Early

Controllers return `nullptr` if not in meeting:

```cpp
// WRONG - cached before meeting joined
IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();
meetingService->Join(joinParam);
audioCtrl->MuteAudio(0, true);  // audioCtrl might be nullptr!

// RIGHT - get after joining
meetingService->Join(joinParam);
// ... wait for MEETING_STATUS_INMEETING callback ...
IMeetingAudioController* audioCtrl = meetingService->GetMeetingAudioController();
if (audioCtrl) {
    audioCtrl->MuteAudio(0, true);
}
```

### 2. Re-get After State Changes

After joining/leaving meeting, get controllers again - previous pointers may be invalid.

### 3. Check for nullptr

Some helpers only available for hosts:

```cpp
IBOCreator* creator = boCtrl->GetBOCreatorHelper();
if (creator) {
    // Only hosts get a valid creator
    creator->CreateBreakoutRoom(L"Room 1");
}
```

### 4. Batch When Possible

Level 4 helpers exist specifically for performance:

```cpp
// SLOW - 10 individual calls
for (int i = 0; i < 10; i++) {
    creator->CreateBreakoutRoom(roomNames[i]);
}

// FAST - 1 batch call
IBatchCreateBOHelper* batch = creator->GetBatchCreateBOHelper();
batch->CreateBOTransactionBegin();
for (int i = 0; i < 10; i++) {
    batch->AddNewBoToList(roomNames[i]);
}
batch->CreateBoTransactionCommit();
```

---

## Deepest Paths (Maximum Depth = 4)

| Path | Use Case |
|------|----------|
| `IMeetingService` → `IMeetingBOController` → `IBOCreator` → `IBatchCreateBOHelper` | Bulk breakout room creation |
| `IAuthService` → `INotificationServiceHelper` → `IPresenceHelper` → `IBatchRequestContactHelper` | Bulk contact operations |

---

## Quick Reference: Common Navigation Paths

### Core Meeting Features

| Feature | Navigation Path |
|---------|-----------------|
| Audio control | `IMeetingService` → `GetMeetingAudioController()` |
| Video control | `IMeetingService` → `GetMeetingVideoController()` |
| Screen sharing | `IMeetingService` → `GetMeetingShareController()` |
| Chat | `IMeetingService` → `GetMeetingChatController()` |
| Recording | `IMeetingService` → `GetMeetingRecordingController()` |
| Participants | `IMeetingService` → `GetMeetingParticipantsController()` |
| Waiting room | `IMeetingService` → `GetMeetingWaitingRoomController()` |
| Breakout rooms | `IMeetingService` → `GetMeetingBOController()` → `GetBO*Helper()` |
| AI Companion | `IMeetingService` → `GetMeetingAICompanionController()` |
| AI Smart Summary | `IMeetingService` → `GetMeetingAICompanionController()` → `GetMeetingAICompanionSmartSummaryHelper()` |
| AI Query | `IMeetingService` → `GetMeetingAICompanionController()` → `GetMeetingAICompanionQueryHelper()` |
| Remote camera | `IMeetingService` → `GetMeetingVideoController()` → `GetMeetingCameraHelper()` |
| Video order (gallery) | `IMeetingService` → `GetMeetingVideoController()` → `GetSetVideoOrderHelper()` |
| Local camera device | `IMeetingService` → `GetMeetingVideoController()` → `GetMyCameraController()` |

### Windows-Only Features

| Feature | Navigation Path |
|---------|-----------------|
| Live streaming | `IMeetingService` → `GetMeetingLiveStreamController()` |
| Q&A (webinars) | `IMeetingService` → `GetMeetingQAController()` |
| Interpretation | `IMeetingService` → `GetMeetingInterpretationController()` |
| Sign language | `IMeetingService` → `GetMeetingSignInterpretationController()` |
| Closed captions | `IMeetingService` → `GetMeetingClosedCaptionController()` |
| Annotations | `IMeetingService` → `GetAnnotationController()` |
| Annotations (Custom UI) | `IMeetingService` → `GetAnnotationController()` → `GetCustomizedAnnotationController()` |
| Emoji reactions | `IMeetingService` → `GetMeetingEmojiReactionController()` |
| Polling | `IMeetingService` → `GetMeetingPollingController()` |
| Whiteboard | `IMeetingService` → `GetMeetingWhiteboardController()` |
| Docs | `IMeetingService` → `GetMeetingDocsController()` |
| H.323/SIP | `IMeetingService` → `GetH323Helper()` |
| Phone dial-in/out | `IMeetingService` → `GetMeetingPhoneHelper()` |
| Remote control | `IMeetingService` → `GetMeetingRemoteController()` |
| Immersive view | `IMeetingService` → `GetMeetingImmersiveController()` |
| UI control | `IMeetingService` → `GetUIController()` |

### Settings & Pre-Meeting

| Feature | Navigation Path |
|---------|-----------------|
| Audio settings | `ISettingService` → `GetAudioSettings()` |
| Video settings | `ISettingService` → `GetVideoSettings()` |
| Recording settings | `ISettingService` → `GetRecordingSettings()` |
| Share settings | `ISettingService` → `GetShareSettings()` |
| Presence/contacts | `IAuthService` → `GetNotificationServiceHelper()` → `GetPresenceHelper()` |

---

## Deprecated Controllers & Helpers

| Deprecated | Replacement |
|------------|-------------|
| `IMeetingSmartSummaryController` | Use `IMeetingAICompanionController` |
| `IMeetingSmartSummaryHelper` | Use `IMeetingAICompanionSmartSummaryHelper` via `GetMeetingAICompanionSmartSummaryHelper()` |

---

## Platform Availability Summary

| Category | Count | Platform |
|----------|-------|----------|
| Cross-platform controllers | 15 | Windows, macOS, Linux |
| Windows-only controllers | 20 | Windows only (`#if defined(WIN32)`) |
| **Total** | **35** | — |

> **Note**: When developing cross-platform apps, use `#if defined(WIN32)` guards around Windows-only controller access.

---

## Related Documentation

- [SDK Architecture Pattern](sdk-architecture-pattern.md) - The universal 3-step pattern
- [Custom UI Architecture](custom-ui-architecture.md) - Custom UI specific hierarchy
- [Breakout Rooms Example](../examples/breakout-rooms.md) - Level 3 helpers in action
- [Chat Example](../examples/chat.md) - IMeetingChatController usage
- [Captions/Transcription Example](../examples/captions-transcription.md) - IClosedCaptionController usage
- [Local Recording Example](../examples/local-recording.md) - IMeetingRecordingController usage
- [Video Advanced Example](../examples/video-advanced.md) - Camera control, video order (Level 3 helpers)
- [AI Companion Example](../examples/ai-companion.md) - Smart Summary, AI Query (Level 3 helpers)

---

**TL;DR**: The hierarchy is your navigation map. Start at a service, drill down to the feature you need, then call methods. Deeper levels = more specialized operations. Windows has 20 additional controllers not available on other platforms.
````

</details>
