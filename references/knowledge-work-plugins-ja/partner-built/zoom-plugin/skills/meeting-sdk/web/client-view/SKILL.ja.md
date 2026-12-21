# 会議SDK（クライアント表示）

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/web/client-view/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/web/client-view/SKILL.md`

## 定義情報

- 登録名　`zoom-meeting-sdk-web-client-view`
用途
  Zoom会議SDK Web - クライアントビュー。 熟知したZoomインターフェイスでフルページのZoom会議体験。
  コールバックベースAPIでZoomMtgグローバルシングルトンを使用します。 最小限の統合に理想的
  カスタマイズ。Zoom Webクライアントと同じUIを提供します。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「sdkクライアントビューのミーティング」
  - Zoomレンズ
  - 「フルページZoomui」
  - 「パスワード」
  - "preparewebsdk" は、


# Zoom会議SDK Web - クライアントビュー

お使いのWebアプリケーションに埋め込まれたフルページZoom会議体験。クライアントビューは、必要な最小限のカスタマイズで、よくあるZoomインターフェイスを提供します。

## 概要

Client View は、Zoom Web Client と同じフルページミーティング体験をレンダリングするために、 `ZoomMtg` グローバルシングルトンを使用します。

| ビジョン | 詳細 |
|--------|---------|
| **API オブジェクト** | `ZoomMtg` (グローバルシングルトン) |
| **API スタイル** | コールバックベース |
| **UI** | フルページの買収 |
| **パスワードのパラメータ** | `passWord` (キャピタールW) |
| **イベント情報** | `inMeetingServiceListener()` |
| **最もよいのための** | クイック統合、標準ZoomUI |

## インストール

### NPM

``````text
npm install @zoom/meetingsdk --save
``````

``````text
import { ZoomMtg } from '@zoom/meetingsdk';
``````

### CDN

``````text
<script src="https://source.zoom.us/{VERSION}/lib/vendor/react.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/react-dom.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/redux.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/redux-thunk.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/lodash.min.js"></script>
<script src="https://source.zoom.us/zoom-meeting-{VERSION}.min.js"></script>
``````

## 完全な初期化の流れ

``````text
// ステップ1:ブラウザの互換性をチェックする
console.log('Requirements:', ZoomMtg.checkSystemRequirements());

// ステップ2:CDNパス(オプション - 中国またはカスタムホスティング)を設定します
// ZoomレンズMtg.setZoomJSLib(' https://source.zoom.us/{VERSION}/lib', '/av');

// ステップ3:WebAssemblyモジュールをプリロードする
ZoomMtg.preLoadWasm();
ZoomMtg.prepareWebSDK();

// ステップ4:言語リソースをロードする
ZoomMtg.i18n.load('en-US');
ZoomMtg.i18n.onLoad(() => {
  
  // ステップ5:SDKの初期化
  ZoomMtg.init({
    leaveUrl: '/meeting-ended',
    patchJsMedia: true,
    disableCORP: !window.crossOriginIsolated,
    success: () => {
      console.log('SDK initialized');
      
      // ステップ6:会議に参加
      const joinPayload = {
        signature: signature,
        meetingNumber: meetingNumber,
        userName: userName,
        passWord: passWord,
        success: (res) => {
          console.log('Joined meeting');

          // ステップ7: ポスト・ジョイント・オペレーション
          ZoomMtg.getAttendeeslist({});
          ZoomMtg.getCurrentUser({
            success: (res) => console.log('Current user:', res.result.currentUser)
          });
        },
        error: (err) => console.error('Join failed:', err)
      };

      // 重要: 実際の値を持っているときだけ、オプションフィールドを含む
      // 一部のオプションフィールドで未定義のパスを渡すと、ランタイムの参加エラーが発生する可能性があります。
      if (userEmail) joinPayload.userEmail = userEmail;
      if (tk) joinPayload.tk = tk;
      if (zak) joinPayload.zak = zak;

      ZoomMtg.join(joinPayload);
    },
    error: (err) => console.error('Init failed:', err)
  });
});
``````

## ZoomMtg.init() - すべてのオプション

### 必須

| パラメータ | 種類 | 説明 |
|-----------|------|-------------|
| `leaveUrl` | `string` | ミーティングを離れる際のURL |

### UIのカスタマイズ

| パラメータ | 種類 | 既定値 | 説明 |
|-----------|------|---------|-------------|
| `showMeetingHeader` | `boolean` | `true` | 会議番号とトピックを表示 |
| `disableInvite` | `boolean` | `false` | 招待ボタンを隠す |
| `disableCallOut` | `boolean` | `false` | コールアウトオプションを非表示 |
| `disableRecord` | `boolean` | `false` | レコードボタンを隠す |
| `disableJoinAudio` | `boolean` | `false` | オーディオオプションの参加を非表示 |
| `disablePreview` | `boolean` | `false` | オーディオ/ビデオプレビューをスキップ |
| `audioPanelAlwaysOpen` | `boolean` | `false` | オーディオパネルを開かせる |
| `showPureSharingContent` | `boolean` | `false` | 共有コンテンツのオーバーレイを防止 |
| `videoHeader` | `boolean` | `true` | ビデオタイルヘッダーを表示する |
| `isLockBottom` | `boolean` | `true` | ショー/非表示のフッター |
| `videoDrag` | `boolean` | `true` | ドラッグビデオタイルを有効にします。 |
| `sharingMode` | `string` | `'both'` | `'both'` または `'fit'` |
| `screenShare` | `boolean` | `true` | ブラウザ URL 共有を有効にします |
| `hideShareAudioOption` | `boolean` | `false` | 「共有タブオーディオ」のチェックボックスを非表示 |
| `disablePictureInPicture` | `boolean` | `false` | 無効なPiPモード |
| `disableZoomLogo` | `boolean` | `false` | Zoomロゴ(非推奨)を削除します。 |
| `defaultView` | `string` | `'speaker'` | `'gallery'`, `'speaker'`, `'multiSpeaker'` |

### 特集 トグル

| パラメータ | 種類 | 既定値 | 説明 |
|-----------|------|---------|-------------|
| `isSupportAV` | `boolean` | `true` | オーディオ/ビデオを有効にする |
| `isSupportChat` | `boolean` | `true` | ミーティングのチャットを有効にする |
| `isSupportQA` | `boolean` | `true` | Webinar の Q&A を有効にする |
| `isSupportCC` | `boolean` | `true` | クローズドキャプションを有効にします。 |
| `isSupportPolling` | `boolean` | `true` | ポーリングを有効にする |
| `isSupportBreakout` | `boolean` | `true` | ブレイクアウトルームを有効にする |
| `isSupportNonverbal` | `boolean` | `true` | 非バーバルのフィードバックを有効にします |
| `isSupportSimulive` | `boolean` | `false` | シンマルティブを有効にする |
| `disableVoIP` | `boolean` | `false` | 無効なVoIP |
| `disableReport` | `boolean` | `false` | レポート機能の無効化 |

### ビデオ品質

| パラメータ | 種類 | 既定値 | 説明 |
|-----------|------|---------|-------------|
| `enableHD` | `boolean` | `true` (≥2.8.0) | 720p ビデオを有効にする |
| `enableFullHD` | `boolean` | `false` | ウェビナー参加者の1080pを有効に |

### アドバンスト

| パラメータ | 種類 | 既定値 | 説明 |
|-----------|------|---------|-------------|
| `debug` | `boolean` | `false` | デバッグログを有効にする |
| `patchJsMedia` | `boolean` | `false` | 自動適用された媒体の修正 |
| `disableCORP` | `boolean` | `false` | 無効なWeb分離 |
| `helper` | `string` | `''` | Helper.html へのパス |
| `externalLinkPage` | `string` | - | 外部リンクのページ |
| `webEndpoint` | `string` | - | ZFG環境向け |
| `leaveOnPageUnload` | `boolean` | `false` | ページのクローズアップ自動クリーンアップ |
| `isShowJoiningErrorDialog` | `boolean` | `true` | 参加失敗時にエラーダイアログを表示する |
| `meetingInfo` | `Array&lt;string>` | `[...]` | 展示会情報 |
| `inviteUrlFormat` | `string` | `''` | クライアントはURL形式を招待 |
| `loginWindow` | `object` | `{width: 400, height: 380}` | ログイン ポップアップ サイズ |

### コールバック

| パラメータ | 種類 | 説明 |
|-----------|------|-------------|
| `success` | `Function` | 成功する init に電話をかけて下さい |
| `error` | `Function` | 入院障害にコール |

## ZoomMtg.join() - すべてのオプション

### 必須

| パラメータ | 種類 | 説明 |
|-----------|------|-------------|
| `signature` | `string` | バックエンドからSDK JWT (v5.0+: appKeyプレフィックスを含まなければなりません) |
| `meetingNumber` | `string \| number` | 会議またはウェビナー番号 |
| `userName` | `string` | ディスプレイ名 |
| `passWord` | `string` | ミーティングパスワード(キャピタールW!) |

### 認証

| パラメータ | 種類 | 必要事項 | 説明 |
|-----------|------|---------------|-------------|
| `zak` | `string` | ホストとして起動 | ホストのZoomアクセスキー |
| `tk` | `string` | 参加申込必須 | Registrantトークン |
| `userEmail` | `string` | ウェビナー | ユーザーメール |
| `obfToken` | `string` | 2018年3月20日+ | App Privilegeトークン |

### 任意

| パラメータ | 種類 | 説明 |
|-----------|------|-------------|
| `customerKey` | `string` | カスタムID(最大36文字) |
| `recordingToken` | `string` | ローカル録画許可 |

### コールバック

| パラメータ | 種類 | 説明 |
|-----------|------|-------------|
| `success` | `Function` | 成功の参加を呼びかけ |
| `error` | `Function` | 参加障害の呼び出し |

## イベントリスナー

### ユーザイベント

``````text
ZoomMtg.inMeetingServiceListener('onUserJoin', (data) => {
  console.log('User joined:', data);
  // ユーザID、ユーザー名、
});

ZoomMtg.inMeetingServiceListener('onUserLeave', (data) => {
  console.log('User left:', data);
  // 理由コード:
  // 0: その他
  // 1: HOST_ENDED_MEETING
  // 2: SELF_LEAVE_FROM_IN_MEETING
  // 3: SELF_LEAVE_FROM_WAITING_ROOM
  // 4: SELF_LEAVE_FROM_WAITING_FOR_HOST_START
  // 5: MEETING_TRANSFER
  // 6: KICK_OUT_FROM_MEETING
  // 7: KICK_OUT_FROM_WAITING_ROOM
  // 8: LEAVE_FROM_DISCLAIMER
});

ZoomMtg.inMeetingServiceListener('onUserUpdate', (data) => {
  console.log('User updated:', data);
});

ZoomMtg.inMeetingServiceListener('onUserIsInWaitingRoom', (data) => {
  console.log('User in waiting room:', data);
});
``````

### 会議状況

``````text
ZoomMtg.inMeetingServiceListener('onMeetingStatus', (data) => {
  // 状態: 1=接続、2=接続、3=切断、4 =再接続
  console.log('Status:', data.status);
});
``````

### 音声/ビデオイベント

``````text
ZoomMtg.inMeetingServiceListener('onActiveSpeaker', (data) => {
  // [{userId, userName}] の一覧を表示
  console.log('Active speaker:', data);
});

ZoomMtg.inMeetingServiceListener('onNetworkQualityChange', (data) => {
  // {level: 0-5, userId, type: 'uplink'} の
  // 0-1=bad、2=normal、3-5=good
  console.log('Network quality:', data);
});

ZoomMtg.inMeetingServiceListener('onAudioQos', (data) => {
  console.log('Audio QoS:', data);
});

ZoomMtg.inMeetingServiceListener('onVideoQos', (data) => {
  console.log('Video QoS:', data);
});
``````

### チャット&コミュニケーション

``````text
ZoomMtg.inMeetingServiceListener('onReceiveChatMsg', (data) => {
  console.log('Chat message:', data);
});

ZoomMtg.inMeetingServiceListener('onReceiveTranscriptionMsg', (data) => {
  console.log('Transcription:', data);
});

ZoomMtg.inMeetingServiceListener('onReceiveTranslateMsg', (data) => {
  console.log('Translation:', data);
});
``````

### レコーディング&共有

``````text
ZoomMtg.inMeetingServiceListener('onRecordingChange', (data) => {
  console.log('Recording status:', data);
});

ZoomMtg.inMeetingServiceListener('onShareContentChange', (data) => {
  console.log('Share content:', data);
});

ZoomMtg.inMeetingServiceListener('receiveSharingChannelReady', (data) => {
  console.log('Sharing channel ready:', data);
});
``````

### ブレイクアウトルーム

``````text
ZoomMtg.inMeetingServiceListener('onRoomStatusChange', (data) => {
  // ステータス: 2=InProgress、3 = クロージング、4 = 閉じる
  console.log('Breakout room status:', data);
});
``````

### その他のイベント

``````text
ZoomMtg.inMeetingServiceListener('onJoinSpeed', (data) => {
  console.log('Join metrics:', data);
});

ZoomMtg.inMeetingServiceListener('onVbStatusChange', (data) => {
  console.log('Virtual background status:', data);
});

ZoomMtg.inMeetingServiceListener('onFocusModeStatusChange', (data) => {
  console.log('Focus mode:', data);
});

ZoomMtg.inMeetingServiceListener('onPictureInPicture', (data) => {
  console.log('PiP status:', data);
});

ZoomMtg.inMeetingServiceListener('onClaimStatus', (data) => {
  console.log('Host claim status:', data);
});
``````

## 共通方法

### 会議情報

``````text
// 現在のユーザーを取得する
ZoomMtg.getCurrentUser({
  success: (res) => console.log(res.result.currentUser)
});

// 参加者全員に
ZoomMtg.getAttendeeslist({});

// ミーティング情報を入手
ZoomMtg.getCurrentMeetingInfo({
  success: (res) => console.log(res)
});

// SDKバージョンの取得
ZoomMtg.getWebSDKVersion({
  success: (version) => console.log(version)
});
``````

### 音声/ビデオ制御

``````text
// 特定のユーザーをミュート/アンミュート
ZoomMtg.mute({ userId, mute: true });

// ミュート/ノーム すべて
ZoomMtg.muteAll({ muteAll: true });

// オーディオの着信を停止する
ZoomMtg.stopIncomingAudio({ stop: true });

// ミラービデオ
ZoomMtg.mirrorVideo({ mirror: true });
``````

### チャット

``````text
// チャットメッセージを送信する
ZoomMtg.sendChat({
  message: 'Hello!',
  userId: 0  // 0 = 全員
});
``````

### 会議の制御

``````text
// 会議を休止する
ZoomMtg.leaveMeeting({});

// 終了ミーティング(ホストのみ)
ZoomMtg.endMeeting({});

// ロックミーティング
ZoomMtg.lockMeeting({ lock: true });
``````

### ホストコントロール

``````text
// ホストを作る
ZoomMtg.makeHost({ userId });

// 共同ホストを作る
ZoomMtg.makeCoHost({ userId });

// ホストを取除いて下さい
ZoomMtg.withdrawCoHost({ userId });

// 参加者の削除
ZoomMtg.expel({ userId });

// 持ち株を置きます
ZoomMtg.putOnHold({ userId, bHold: true });

// ホストキーでClaimホスト
ZoomMtg.claimHostWithHostKey({ hostKey: '123456' });

// ホストを宣言する
ZoomMtg.reclaimHost({});

// 待合室からすべて送信
ZoomMtg.admitAll({});
``````

### ライズハンド

``````text
// ライズハンド
ZoomMtg.raiseHand({ userId });

// 低い手
ZoomMtg.lowerHand({ oderId });

// すべての手を下げる
ZoomMtg.lowerAllHands({});
``````

### スポットライト&ピン

``````text
// スポットライトビデオ
ZoomMtg.operateSpotlight({ oderId, action: 'add' }); // または'remove'

// ピンビデオ
ZoomMtg.operatePin({ oderId, action: 'add' }); // または'remove'

// マルチピンを許可
ZoomMtg.allowMultiPin({ allow: true });
``````

### スクリーンシェア

``````text
// 画面共有の開始
ZoomMtg.startScreenShare({});

// 特定のソースを共有する(電子)
ZoomMtg.shareSource({ source });
``````

### 録画

``````text
// 開始/停止録音
ZoomMtg.record({ record: true }); // または false

// ショー/非表示のレコードボタン
ZoomMtg.showRecordFunction({ show: true });
``````

### ブレイクアウトルーム

``````text
// ブレイクアウトルームを作成する
ZoomMtg.createBreakoutRoom({
  rooms: [{ name: 'Room 1' }, { name: 'Room 2' }]
});

// 開放的なブレイクアウトルーム
ZoomMtg.openBreakoutRooms({});

// クローズ ブレイクアウト ルーム
ZoomMtg.closeBreakoutRooms({});

// ブレイクアウトルームに参加
ZoomMtg.joinBreakoutRoom({ roomId });

// 休憩室
ZoomMtg.leaveBreakoutRoom({});

// ユーザーが部屋を破棄するために移動
ZoomMtg.moveUserToBreakoutRoom({ oderId, roomId });

// ブレイクアウトルームステータスの取得
ZoomMtg.getBreakoutRoomStatus({
  success: (res) => console.log(res)
});
``````

### バーチャルの背景

``````text
// チェックサポート
ZoomMtg.isSupportVirtualBackground({
  success: (data) => console.log(data.result.isSupport)
});

// 仮想背景の設定
ZoomMtg.setVirtualBackground({ imageUrl: '...' });

// VBステータスの取得
ZoomMtg.getVirtualBackgroundStatus({
  success: (data) => console.log(data)
});

// 仮想背景(ホスト)をロックする
ZoomMtg.lockVirtualBackground({ lock: true });
``````

### UI 制御

``````text
// ミーティングヘッダーを表示/非表示
ZoomMtg.showMeetingHeader({ show: true });

// 招待ボタンを表示/非表示
ZoomMtg.showInviteFunction({ show: true });

// オーディオボタンをオン/非表示に表示
ZoomMtg.showJoinAudioFunction({ show: true });

// コールアウトボタンの表示/非表示
ZoomMtg.showCalloutFunction({ show: true });

// 新規オプションでリレンダー
ZoomMtg.reRender({ lang: 'de-DE' });
``````

### 中国語(簡体)

``````text
// 負荷言語
ZoomMtg.i18n.load('de-DE');

// 語学研修
ZoomMtg.i18n.reload('de-DE');

// 現行の言語をゲット
ZoomMtg.i18n.getCurrentLang();

// 翻訳を全て取得
ZoomMtg.i18n.getAll();
``````

## レート制限

| メソッド | 制限なし |
|--------|-------|
| `join()` | 10秒 |
| `callOut()` | 10秒 |
| `mute()` | 1秒目 |
| `muteAll()` | 5秒 |

## DOM要素

SDK は、これらの要素を自動的に追加します。
- `#zmmtg-root` - 主要な会議コンテナ
- `#aria-notify-area` - アクセシビリティの発表

手動で作成または削除しないでください。

### SPA(React/Next)オーバーレイゴッチャ

"join" が、ミーティング UI の代わりに空白/黒の領域またはアプリシェルが表示された場合、Zoom UI はレンダリングできます。 **後ろから** アプリのレイアウト。 確認 `#zmmtg-root` ビューポートを占め、他の固定要素の上にあります。

``````text
#zmmtg-root {
  position: fixed !important;
  inset: 0 !important;
  z-index: 9999 !important;
}
``````

### ペイロード・サニタイズメント・ゴッチャに参加

`ZoomMtg.join()` が部分的に成功すると、画面が黒色になり、コンソールは `Cannot read properties of undefined (reading 'toString')` のようなエラーを表示し、参加を呼び出す前にオプションのフィールドをサニタイズします。

任意のキーを`undefined`値(`userEmail`、`tk`、`zak`など)で渡さないでください。 ペイロードを作成して、エンピー文字列でないときにそれらのキーだけを添付してください。

好み `defaultView: 'speaker'` 開催時間 `ZoomMtg.init()` 共有ArrayBuffer/gallery-viewの前提条件が完全に構成されていない限り。

## 参考資料

- [主要なWeb SDKスキル](../SKILL.ja.md)
- [参照インデックス](references/README.ja.md)
- [エラーコード](../troubleshooting/error-codes.md)
- [よくある問題](../troubleshooting/common-issues.md)
- [共有配列バッファセットアップ](../concepts/sharedarraybuffer.md)
- [公式 API リファレンス](https://marketplacefront.zoom.us/sdk/meeting/web/index.html)

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-meeting-sdk-web-client-view
description: |
  Zoom Meeting SDK Web - Client View. Full-page Zoom meeting experience with the familiar Zoom interface.
  Uses ZoomMtg global singleton with callback-based API. Ideal for quick integration with minimal
  customization. Provides the same UI as Zoom Web Client.
user-invocable: false
triggers:
  - "meeting sdk client view"
  - "zoommtg"
  - "full page zoom ui"
  - "password"
  - "preparewebsdk"
---

# Zoom Meeting SDK Web - Client View

Full-page Zoom meeting experience embedded in your web application. Client View provides the familiar Zoom interface with minimal customization needed.

## Overview

Client View uses the `ZoomMtg` global singleton to render a full-page meeting experience identical to the Zoom Web Client.

| Aspect | Details |
|--------|---------|
| **API Object** | `ZoomMtg` (global singleton) |
| **API Style** | Callback-based |
| **UI** | Full-page takeover |
| **Password param** | `passWord` (capital W) |
| **Events** | `inMeetingServiceListener()` |
| **Best For** | Quick integration, standard Zoom UI |

## Installation

### NPM

```bash
npm install @zoom/meetingsdk --save
```

```javascript
import { ZoomMtg } from '@zoom/meetingsdk';
```

### CDN

```html
<script src="https://source.zoom.us/{VERSION}/lib/vendor/react.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/react-dom.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/redux.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/redux-thunk.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/lodash.min.js"></script>
<script src="https://source.zoom.us/zoom-meeting-{VERSION}.min.js"></script>
```

## Complete Initialization Flow

```javascript
// Step 1: Check browser compatibility
console.log('Requirements:', ZoomMtg.checkSystemRequirements());

// Step 2: Set CDN path (optional - for China or custom hosting)
// ZoomMtg.setZoomJSLib('https://source.zoom.us/{VERSION}/lib', '/av');

// Step 3: Preload WebAssembly modules
ZoomMtg.preLoadWasm();
ZoomMtg.prepareWebSDK();

// Step 4: Load language resources
ZoomMtg.i18n.load('en-US');
ZoomMtg.i18n.onLoad(() => {
  
  // Step 5: Initialize SDK
  ZoomMtg.init({
    leaveUrl: '/meeting-ended',
    patchJsMedia: true,
    disableCORP: !window.crossOriginIsolated,
    success: () => {
      console.log('SDK initialized');
      
      // Step 6: Join meeting
      const joinPayload = {
        signature: signature,
        meetingNumber: meetingNumber,
        userName: userName,
        passWord: passWord,
        success: (res) => {
          console.log('Joined meeting');

          // Step 7: Post-join operations
          ZoomMtg.getAttendeeslist({});
          ZoomMtg.getCurrentUser({
            success: (res) => console.log('Current user:', res.result.currentUser)
          });
        },
        error: (err) => console.error('Join failed:', err)
      };

      // IMPORTANT: only include optional fields when they have real values
      // Passing undefined for some optional fields can cause runtime join errors
      if (userEmail) joinPayload.userEmail = userEmail;
      if (tk) joinPayload.tk = tk;
      if (zak) joinPayload.zak = zak;

      ZoomMtg.join(joinPayload);
    },
    error: (err) => console.error('Init failed:', err)
  });
});
```

## ZoomMtg.init() - All Options

### Required

| Parameter | Type | Description |
|-----------|------|-------------|
| `leaveUrl` | `string` | URL to redirect after leaving meeting |

### UI Customization

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `showMeetingHeader` | `boolean` | `true` | Show meeting number and topic |
| `disableInvite` | `boolean` | `false` | Hide invite button |
| `disableCallOut` | `boolean` | `false` | Hide call out option |
| `disableRecord` | `boolean` | `false` | Hide record button |
| `disableJoinAudio` | `boolean` | `false` | Hide join audio option |
| `disablePreview` | `boolean` | `false` | Skip audio/video preview |
| `audioPanelAlwaysOpen` | `boolean` | `false` | Keep audio panel open |
| `showPureSharingContent` | `boolean` | `false` | Prevent overlays on shared content |
| `videoHeader` | `boolean` | `true` | Show video tile header |
| `isLockBottom` | `boolean` | `true` | Show/hide footer |
| `videoDrag` | `boolean` | `true` | Enable drag video tiles |
| `sharingMode` | `string` | `'both'` | `'both'` or `'fit'` |
| `screenShare` | `boolean` | `true` | Enable browser URL sharing |
| `hideShareAudioOption` | `boolean` | `false` | Hide "Share tab audio" checkbox |
| `disablePictureInPicture` | `boolean` | `false` | Disable PiP mode |
| `disableZoomLogo` | `boolean` | `false` | Remove Zoom logo (deprecated) |
| `defaultView` | `string` | `'speaker'` | `'gallery'`, `'speaker'`, `'multiSpeaker'` |

### Feature Toggles

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `isSupportAV` | `boolean` | `true` | Enable audio/video |
| `isSupportChat` | `boolean` | `true` | Enable in-meeting chat |
| `isSupportQA` | `boolean` | `true` | Enable webinar Q&A |
| `isSupportCC` | `boolean` | `true` | Enable closed captions |
| `isSupportPolling` | `boolean` | `true` | Enable polling |
| `isSupportBreakout` | `boolean` | `true` | Enable breakout rooms |
| `isSupportNonverbal` | `boolean` | `true` | Enable nonverbal feedback |
| `isSupportSimulive` | `boolean` | `false` | Enable Simulive |
| `disableVoIP` | `boolean` | `false` | Disable VoIP |
| `disableReport` | `boolean` | `false` | Disable report feature |

### Video Quality

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `enableHD` | `boolean` | `true` (≥2.8.0) | Enable 720p video |
| `enableFullHD` | `boolean` | `false` | Enable 1080p for webinar attendees |

### Advanced

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `debug` | `boolean` | `false` | Enable debug logging |
| `patchJsMedia` | `boolean` | `false` | Auto-apply media fixes |
| `disableCORP` | `boolean` | `false` | Disable web isolation |
| `helper` | `string` | `''` | Path to helper.html |
| `externalLinkPage` | `string` | - | Page for external links |
| `webEndpoint` | `string` | - | For ZFG environments |
| `leaveOnPageUnload` | `boolean` | `false` | Auto cleanup on page close |
| `isShowJoiningErrorDialog` | `boolean` | `true` | Show error dialog on join failure |
| `meetingInfo` | `Array<string>` | `[...]` | Meeting info to display |
| `inviteUrlFormat` | `string` | `''` | Custom invite URL format |
| `loginWindow` | `object` | `{width: 400, height: 380}` | Login popup size |

### Callbacks

| Parameter | Type | Description |
|-----------|------|-------------|
| `success` | `Function` | Called on successful init |
| `error` | `Function` | Called on init failure |

## ZoomMtg.join() - All Options

### Required

| Parameter | Type | Description |
|-----------|------|-------------|
| `signature` | `string` | SDK JWT from backend (v5.0+: must include appKey prefix) |
| `meetingNumber` | `string \| number` | Meeting or webinar number |
| `userName` | `string` | Display name |
| `passWord` | `string` | Meeting password (capital W!) |

### Authentication

| Parameter | Type | When Required | Description |
|-----------|------|---------------|-------------|
| `zak` | `string` | Starting as host | Host's Zoom Access Key |
| `tk` | `string` | Registration required | Registrant token |
| `userEmail` | `string` | Webinars | User email |
| `obfToken` | `string` | March 2026+ | App Privilege Token |

### Optional

| Parameter | Type | Description |
|-----------|------|-------------|
| `customerKey` | `string` | Custom ID (max 36 chars) |
| `recordingToken` | `string` | Local recording permission |

### Callbacks

| Parameter | Type | Description |
|-----------|------|-------------|
| `success` | `Function` | Called on successful join |
| `error` | `Function` | Called on join failure |

## Event Listeners

### User Events

```javascript
ZoomMtg.inMeetingServiceListener('onUserJoin', (data) => {
  console.log('User joined:', data);
  // { userId, userName, ... }
});

ZoomMtg.inMeetingServiceListener('onUserLeave', (data) => {
  console.log('User left:', data);
  // Reason codes:
  // 0: OTHER
  // 1: HOST_ENDED_MEETING
  // 2: SELF_LEAVE_FROM_IN_MEETING
  // 3: SELF_LEAVE_FROM_WAITING_ROOM
  // 4: SELF_LEAVE_FROM_WAITING_FOR_HOST_START
  // 5: MEETING_TRANSFER
  // 6: KICK_OUT_FROM_MEETING
  // 7: KICK_OUT_FROM_WAITING_ROOM
  // 8: LEAVE_FROM_DISCLAIMER
});

ZoomMtg.inMeetingServiceListener('onUserUpdate', (data) => {
  console.log('User updated:', data);
});

ZoomMtg.inMeetingServiceListener('onUserIsInWaitingRoom', (data) => {
  console.log('User in waiting room:', data);
});
```

### Meeting Status

```javascript
ZoomMtg.inMeetingServiceListener('onMeetingStatus', (data) => {
  // status: 1=connecting, 2=connected, 3=disconnected, 4=reconnecting
  console.log('Status:', data.status);
});
```

### Audio/Video Events

```javascript
ZoomMtg.inMeetingServiceListener('onActiveSpeaker', (data) => {
  // [{userId, userName}]
  console.log('Active speaker:', data);
});

ZoomMtg.inMeetingServiceListener('onNetworkQualityChange', (data) => {
  // {level: 0-5, userId, type: 'uplink'}
  // 0-1=bad, 2=normal, 3-5=good
  console.log('Network quality:', data);
});

ZoomMtg.inMeetingServiceListener('onAudioQos', (data) => {
  console.log('Audio QoS:', data);
});

ZoomMtg.inMeetingServiceListener('onVideoQos', (data) => {
  console.log('Video QoS:', data);
});
```

### Chat & Communication

```javascript
ZoomMtg.inMeetingServiceListener('onReceiveChatMsg', (data) => {
  console.log('Chat message:', data);
});

ZoomMtg.inMeetingServiceListener('onReceiveTranscriptionMsg', (data) => {
  console.log('Transcription:', data);
});

ZoomMtg.inMeetingServiceListener('onReceiveTranslateMsg', (data) => {
  console.log('Translation:', data);
});
```

### Recording & Sharing

```javascript
ZoomMtg.inMeetingServiceListener('onRecordingChange', (data) => {
  console.log('Recording status:', data);
});

ZoomMtg.inMeetingServiceListener('onShareContentChange', (data) => {
  console.log('Share content:', data);
});

ZoomMtg.inMeetingServiceListener('receiveSharingChannelReady', (data) => {
  console.log('Sharing channel ready:', data);
});
```

### Breakout Rooms

```javascript
ZoomMtg.inMeetingServiceListener('onRoomStatusChange', (data) => {
  // status: 2=InProgress, 3=Closing, 4=Closed
  console.log('Breakout room status:', data);
});
```

### Other Events

```javascript
ZoomMtg.inMeetingServiceListener('onJoinSpeed', (data) => {
  console.log('Join metrics:', data);
});

ZoomMtg.inMeetingServiceListener('onVbStatusChange', (data) => {
  console.log('Virtual background status:', data);
});

ZoomMtg.inMeetingServiceListener('onFocusModeStatusChange', (data) => {
  console.log('Focus mode:', data);
});

ZoomMtg.inMeetingServiceListener('onPictureInPicture', (data) => {
  console.log('PiP status:', data);
});

ZoomMtg.inMeetingServiceListener('onClaimStatus', (data) => {
  console.log('Host claim status:', data);
});
```

## Common Methods

### Meeting Info

```javascript
// Get current user
ZoomMtg.getCurrentUser({
  success: (res) => console.log(res.result.currentUser)
});

// Get all attendees
ZoomMtg.getAttendeeslist({});

// Get meeting info
ZoomMtg.getCurrentMeetingInfo({
  success: (res) => console.log(res)
});

// Get SDK version
ZoomMtg.getWebSDKVersion({
  success: (version) => console.log(version)
});
```

### Audio/Video Control

```javascript
// Mute/unmute specific user
ZoomMtg.mute({ userId, mute: true });

// Mute/unmute all
ZoomMtg.muteAll({ muteAll: true });

// Stop incoming audio
ZoomMtg.stopIncomingAudio({ stop: true });

// Mirror video
ZoomMtg.mirrorVideo({ mirror: true });
```

### Chat

```javascript
// Send chat message
ZoomMtg.sendChat({
  message: 'Hello!',
  userId: 0  // 0 = everyone
});
```

### Meeting Control

```javascript
// Leave meeting
ZoomMtg.leaveMeeting({});

// End meeting (host only)
ZoomMtg.endMeeting({});

// Lock meeting
ZoomMtg.lockMeeting({ lock: true });
```

### Host Controls

```javascript
// Make host
ZoomMtg.makeHost({ userId });

// Make co-host
ZoomMtg.makeCoHost({ userId });

// Remove co-host
ZoomMtg.withdrawCoHost({ userId });

// Remove participant
ZoomMtg.expel({ userId });

// Put on hold
ZoomMtg.putOnHold({ userId, bHold: true });

// Claim host with host key
ZoomMtg.claimHostWithHostKey({ hostKey: '123456' });

// Reclaim host
ZoomMtg.reclaimHost({});

// Admit all from waiting room
ZoomMtg.admitAll({});
```

### Raise Hand

```javascript
// Raise hand
ZoomMtg.raiseHand({ userId });

// Lower hand
ZoomMtg.lowerHand({ oderId });

// Lower all hands
ZoomMtg.lowerAllHands({});
```

### Spotlight & Pin

```javascript
// Spotlight video
ZoomMtg.operateSpotlight({ oderId, action: 'add' }); // or 'remove'

// Pin video
ZoomMtg.operatePin({ oderId, action: 'add' }); // or 'remove'

// Allow multi-pin
ZoomMtg.allowMultiPin({ allow: true });
```

### Screen Share

```javascript
// Start screen share
ZoomMtg.startScreenShare({});

// Share specific source (Electron)
ZoomMtg.shareSource({ source });
```

### Recording

```javascript
// Start/stop recording
ZoomMtg.record({ record: true }); // or false

// Show/hide record button
ZoomMtg.showRecordFunction({ show: true });
```

### Breakout Rooms

```javascript
// Create breakout room
ZoomMtg.createBreakoutRoom({
  rooms: [{ name: 'Room 1' }, { name: 'Room 2' }]
});

// Open breakout rooms
ZoomMtg.openBreakoutRooms({});

// Close breakout rooms
ZoomMtg.closeBreakoutRooms({});

// Join breakout room
ZoomMtg.joinBreakoutRoom({ roomId });

// Leave breakout room
ZoomMtg.leaveBreakoutRoom({});

// Move user to breakout room
ZoomMtg.moveUserToBreakoutRoom({ oderId, roomId });

// Get breakout room status
ZoomMtg.getBreakoutRoomStatus({
  success: (res) => console.log(res)
});
```

### Virtual Background

```javascript
// Check support
ZoomMtg.isSupportVirtualBackground({
  success: (data) => console.log(data.result.isSupport)
});

// Set virtual background
ZoomMtg.setVirtualBackground({ imageUrl: '...' });

// Get VB status
ZoomMtg.getVirtualBackgroundStatus({
  success: (data) => console.log(data)
});

// Lock virtual background (host)
ZoomMtg.lockVirtualBackground({ lock: true });
```

### UI Control

```javascript
// Show/hide meeting header
ZoomMtg.showMeetingHeader({ show: true });

// Show/hide invite button
ZoomMtg.showInviteFunction({ show: true });

// Show/hide join audio button
ZoomMtg.showJoinAudioFunction({ show: true });

// Show/hide callout button
ZoomMtg.showCalloutFunction({ show: true });

// Re-render with new options
ZoomMtg.reRender({ lang: 'de-DE' });
```

### Language

```javascript
// Load language
ZoomMtg.i18n.load('de-DE');

// Reload language
ZoomMtg.i18n.reload('de-DE');

// Get current language
ZoomMtg.i18n.getCurrentLang();

// Get all translations
ZoomMtg.i18n.getAll();
```

## Rate Limits

| Method | Limit |
|--------|-------|
| `join()` | 10 seconds |
| `callOut()` | 10 seconds |
| `mute()` | 1 second |
| `muteAll()` | 5 seconds |

## DOM Elements

The SDK automatically adds these elements:
- `#zmmtg-root` - Main meeting container
- `#aria-notify-area` - Accessibility announcements

Do NOT manually create or remove these.

### SPA (React/Next) Overlay Gotcha

If you "join" but see a blank/black area or your app shell instead of the meeting UI, the Zoom UI can be rendering **behind** your app layout. Ensure `#zmmtg-root` occupies the viewport and is above other fixed elements:

```css
#zmmtg-root {
  position: fixed !important;
  inset: 0 !important;
  z-index: 9999 !important;
}
```

### Join Payload Sanitization Gotcha

If `ZoomMtg.join()` succeeds partially but the screen turns black and console shows errors like `Cannot read properties of undefined (reading 'toString')`, sanitize optional fields before calling join.

Do not pass optional keys with `undefined` values (`userEmail`, `tk`, `zak`, etc.). Build a payload and only attach those keys when they are non-empty strings.

Also prefer `defaultView: 'speaker'` during `ZoomMtg.init()` unless you have SharedArrayBuffer/gallery-view prerequisites fully configured.

## Resources

- [Main Web SDK Skill](../SKILL.md)
- [Reference Index](references/README.md)
- [Error Codes](../troubleshooting/error-codes.md)
- [Common Issues](../troubleshooting/common-issues.md)
- [SharedArrayBuffer Setup](../concepts/sharedarraybuffer.md)
- [Official API Reference](https://marketplacefront.zoom.us/sdk/meeting/web/index.html)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
