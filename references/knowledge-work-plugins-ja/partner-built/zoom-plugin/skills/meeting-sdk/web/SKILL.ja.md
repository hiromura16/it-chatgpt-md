# 会議SDK（ウェブ）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/web/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/web/SKILL.md`

## 定義情報

- 登録名　`zoom-meeting-sdk-web`
用途
  Web用Zoom会議SDK - Zoom会議機能をWebアプリケーションに埋め込む。 2つの統合
  オプション:クライアントビュー(フルページ、よくあるZoomUI)とコンポーネントビュー(埋め込み可能、PromiseベースAPI)。
  共有ArrayBufferはHDビデオ、ギャラリービュー、仮想背景の設定が含まれています。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「会議Web」を埋め込む
  - 「反応する」
  - "Nextjs でミーティングする"
  - 「 vue でミーティング」
  - 「角のメット」
  - 「常時観」
  - 「クライアントビュー」
  - 「webミーティングsdk」
  - 「Javascript会議」
  - 「シェアダーレーバー」


# Zoom会議SDK(Web)

Zoom会議機能をWebアプリケーションに2つの統合オプションを埋め込む: **クライアントビュー** (フルページ) または **コンポーネントビュー** (埋め込み可能).

## Web App でZoom会議用のカスタムビデオユーザーインターフェイスの実装方法

利用する **SDK の Web コンポーネントの表示**

ユーザーが非ミーティングセッションを明示的に構築しない限り、この質問にビデオSDKを使用しないでください
製品の

最小アーキテクチャ:

``````text
ブラウザページ
  -> バックエンドからミーティングSDKの署名を取得する
  -> ZoomMtgEmbedded.createClient() の
  → client.init({ zoomAppRoot }) の
  → client.join({署名、sdkKey、comendNumber、userName、パスワード)
  -> 埋め込まれた会議コンテナの周辺に layout/style/customize オプションを適用
``````

最小限の実装:

``````text
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

const client = ZoomMtgEmbedded.createClient();

export async function startEmbeddedMeeting(meetingNumber: string, userName: string, password: string) {
  const sigRes = await fetch('/api/signature', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ meetingNumber, role: 0 }),
  });

  if (!sigRes.ok) throw new Error(`signature_fetch_failed:${sigRes.status}`);

  const { signature, sdkKey } = await sigRes.json();

  await client.init({
    zoomAppRoot: document.getElementById('meetingSDKElement')!,
    language: 'en-US',
    patchJsMedia: true,
    leaveOnPageUnload: true,
    customize: {
      video: { isResizable: true, popper: { disableDraggable: false } },
    },
  });

  await client.join({
    signature,
    sdkKey,
    meetingNumber,
    userName,
    password,
  });
}
``````

共通の失敗ポイント:
- 間違ったルート:会議SDKコンポーネントビューではなくビデオSDK
- 欠損の署名エンドポイント
- 間違ったパスワードフィールド ( `password` ここで, ない `passWord`)
- OBF/ZAK がアプリアカウント外のミーティングの要件を欠落させる
- 上限のミーティング機能が期待されると、SharedArrayBufferヘッダーが見つかりません

## 硬いルーティングルール

ユーザーが**WebアプリでZoom会議用のカスタムビデオユーザーインターフェイス**を望むなら、
**コンポーネントビュー** ,ビデオSDKではなく.

- **SDK コンポーネントビュー** = 実際のZoom会議のためのカスタムUI
- **映像SDK Web** = ノンミーティングのビデオセッション製品用のカスタムUI

直接カスタム会議UIパスの場合、
[component-view/SKILL.md](component-view/SKILL.ja.md).

## Web SDK の新規登録はこちら

**SDK をマスターする最速の方法:**

1. **閲覧を選択** - クライアントビューとコンポーネントビュー - 重要な建築の違いを理解する
2. **最初の手順** - クライアントビュー または コンポーネントビュー - 数分で作業会議を入手
3. **SharedArrayBuffer** - [concepts/sharedarraybuffer.md](concepts/sharedarraybuffer.md) - HDビデオ、ギャラリービュー、仮想背景に必要な
4. **任意preflightの診断** - [../../probe-sdk/SKILL.md](../../probe-sdk/SKILL.ja.md) - 参加前に有効にして下さい browser/device/network

**カスタムインテグレーションの構築**
- コンポーネントビューは、PromiseベースのAPIと埋め込み可能なUIを提供します
- クライアントビューは、あなたの身近なフルページのZoom体験を提供します
- カスタムミーティングUIの場合、好み **コンポーネントビュー** 初めて
- 物品の交差ルーティング例: [../../general/use-cases/custom-meeting-ui-web.md](../../general/use-cases/custom-meeting-ui-web.md)
- [ブラウザのサポート](concepts/browser-support.md) - ブラウザによる機能行列
- 正確な深層パス: [component-view/SKILL.md](component-view/SKILL.ja.md)

**問題がありますか?**
- エラー → 署名生成とパスワードのスペルをチェック ( `passWord` 対 `password`)
- HDビデオが機能しない → 共有配列バッファヘッダーを有効にする
- 完全な運行 → [SKILL.md](SKILL.ja.md)

## 前提条件

- ミーティングSDK認証をベースとしたZoomアプリ [マーケットプレイス](https://marketplace.zoom.us/)
- SDKキー(クライアントID)とシークレット
- モダンブラウザ(Chrome、Firefox、Safari、Edge)
- 署名生成のためのバックエンドのauthエンドポイント

> **認証のヘルプが必要ですか?** JWT/署名生成のスキルは、 [zoom-oauth](../../oauth/SKILL.ja.md) を参照してください。
>
> **事前に検査をしたいですか?** チェーン [probe-sdk](../../probe-sdk/SKILL.ja.md) 前のページへ `init()` / `join()` 低い環境をゲートするために。

## 任意プレライトのゲート(プロブSDK)

不安定な最初の環境では、プローブSDKチェックを実行して`ZoomMtg.init()`または`client.join()`を呼び出します。

1. プローブを実行します。 permissions/device/network 診断.
2. 準備方針を適用します。 ( `allow` , `warn` , `block` ).
3. 今後もSDKの参加を継続して`allow`/approved `warn` に限定して開催します。

参照してください [../../probe-sdk/SKILL.md](../../probe-sdk/SKILL.ja.md) と [../../general/use-cases/probe-sdk-preflight-readiness-gate.md](../../general/use-cases/probe-sdk-preflight-readiness-gate.md) .

## クライアントビューとコンポーネントビュー

**臨床的相違** : これらは2つの異なるAPIで、異なるパターンが異なります。

| ビジョン | クライアントビュー | コンポーネントビュー |
|--------|-------------|----------------|
| **オブジェクト** | `ZoomMtg` (グローバルシングルトン) | `ZoomMtgEmbedded.createClient()`(インスタンス) |
| **API スタイル** | コールバック | 約束 |
| **UI** | フルページの買収 | 任意のコンテナで埋め込む |
| **パスワードのパラメータ** | `passWord` (キャピタールW) | `password` (大文字) |
| **イベント情報** | `inMeetingServiceListener()` | `on()`/`off()` |
| **インポート(npm)** | `import { ZoomMtg } from '@zoom/meetingsdk'` | `import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded'` |
| **CDN** | `zoom-meeting-{VERSION}.min.js` | `zoom-meeting-embedded-{VERSION}.min.js` |
| **最もよいのための** | クイック統合、標準ZoomUI | カスタムレイアウト、React/Vue アプリ |

### どの用途に使うか

**クライアントビューを使う場合:**
- よくあるZoom会議インターフェイスが欲しい
- クイック統合は、カスタマイズよりも優先的に
- フルページの会議の経験は受諾可能です

**コンポーネントビューを使用する:**
- 特定のページ領域で会議を埋め込む必要があります
- ビル・ビル React/Vue/Angular 用途:
- Promise ベースの async/await 構文を
- 注文位置決めと再サイズが必要です

## インストール

### NPM(推奨)

``````text
npm install @zoom/meetingsdk --save
``````

### CDN

``````text
<!-- Dependencies (required for both views) -->
<script src="https://source.zoom.us/{VERSION}/lib/vendor/react.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/react-dom.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/redux.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/redux-thunk.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/lodash.min.js"></script>

<!-- Client View -->
<script src="https://source.zoom.us/zoom-meeting-{VERSION}.min.js"></script>

<!-- OR Component View -->
<script src="https://source.zoom.us/zoom-meeting-embedded-{VERSION}.min.js"></script>
``````

`{VERSION}`を[最新版](https://www.npmjs.com/package/@zoom/meetingsdk)に置換します(例、 `3.11.0`)。

## クイックスタート(クライアントビュー)

``````text
import { ZoomMtg } from '@zoom/meetingsdk';

// ステップ1:ブラウザの互換性をチェックする
console.log('System requirements:', ZoomMtg.checkSystemRequirements());

// ステップ2:WebAssemblyをプリロードして初期化が高速化
ZoomMtg.preLoadWasm();
ZoomMtg.prepareWebSDK();

// ステップ3:言語ファイルをロードする(初期の入力が完了するまで)
ZoomMtg.i18n.load('en-US');
ZoomMtg.i18n.onLoad(() => {
  
  // ステップ4:SDKの初期化
  ZoomMtg.init({
    leaveUrl: 'https://yoursite.com/meeting-ended',
    disableCORP: !window.crossOriginIsolated, // オートデット共有ArrayBuffer
    patchJsMedia: true,           // 自動適用された媒体の依存性は修正します
    leaveOnPageUnload: true,      // ページアンロード時にクリーンアップ
    externalLinkPage: './external.html', // 外部リンクのページ
    success: () => {
      
      // ステップ5:会議に参加(注: 資本WでPassWord!)
      ZoomMtg.join({
        signature: signature,       // authエンドポイントから
        meetingNumber: '1234567890',
        userName: 'User Name',
        passWord: 'meeting-password', // 資本金W!
        success: (res) => {
          console.log('Joined meeting:', res);
          
          // 投稿:ミーティング情報を入手
          ZoomMtg.getAttendeeslist({});
          ZoomMtg.getCurrentUser({
            success: (res) => console.log('Current user:', res.result.currentUser)
          });
        },
        error: (err) => {
          console.error('Join error:', err);
        }
      });
    },
    error: (err) => {
      console.error('Init error:', err);
    }
  });
});
``````

## クイックスタート(コンポーネントビュー)

``````text
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

// クライアントインスタンスを作成する(この ONCE は、すべてのレンダーでありません!)
const client = ZoomMtgEmbedded.createClient();

async function startMeeting() {
  try {
    // コンテナ要素で初期化
    await client.init({
      zoomAppRoot: document.getElementById('meetingSDKElement'),
      language: 'en-US',
      debug: true,                  // デバッグログを有効にする
      patchJsMedia: true,           // 自動適用された媒体の修正
      leaveOnPageUnload: true,      // ページアンロードをクリーンアップ
    });

    // ミーティングに参加(ノート:パスワードの小文字!)
    await client.join({
      signature: signature,          // authエンドポイントから
      sdkKey: SDK_KEY,
      meetingNumber: '1234567890',
      userName: 'User Name',
      password: 'meeting-password',  // ロウアーケース!
    });
    
    console.log('Joined successfully!');
  } catch (error) {
    console.error('Failed to join:', error);
  }
}
``````

## 認証エンドポイント(必須)

どちらのビューもバックエンドサーバからJWT署名が必要です。 **バックエンドコードでSDKシークレットを露出しないように!**

``````text
# Zoomの公式のユースエンドポイントをクローンする
git clone https://github.com/zoom/meetingsdk-auth-endpoint-sample --depth 1
cd meetingsdk-auth-endpoint-sample
cp .env.example .env
# SDKキーとシークレットで.envを編集
npm install && npm run start
``````

### 署名生成

署名エンコード:
- `sdkKey` (または `clientId` 新規アプリの場合)
- `meetingNumber`
- `role` (0 = 参加者、1 = ホスト)
- `iat` (タイムスタンプにて発行)
- `exp` (延長タイムスタンプ)
- `tokenExp` (トークンの有効期限)

> **重要度 (月 2026)** : 自分のアカウントの外でミーティングに参加するアプリは、App Privilege Token(OBF)またはZAKトークンが必要になります。 参照してください 認証要件.

## コアワークフロー

``````text
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│ │ │ ─ │ │ │ ─ │ │ │
│ (バックエンドから) │ │ (SDK セットアップ ) │ │ │ (エンター mtg) │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │                       │
                              ▼                       ▼
                       成功/エラーの成功/エラー
                        コールバックコールバック
                     (または Promise の解決)(または Promise の解決)
``````

## クライアントビュー API リファレンス

### ZoomMtg.init() - 主要オプション

``````text
ZoomMtg.init({
  // 必須
  leaveUrl: string,              // 残った後にリダイレクトするURL

  // ディスプレイオプション
  showMeetingHeader: boolean,    // ミーティング番号/トピック(デフォルト:true)を表示
  disableInvite: boolean,        // 招待ボタンを非表示 (デフォルト: false)
  disableRecord: boolean,        // レコードボタンを非表示 (デフォルト: false)
  disableJoinAudio: boolean,     // オーディオオプションの参加を非表示 (デフォルト: false)
  disablePreview: boolean,       // A/V プレビューをスキップ (デフォルト: false)
  
  // HDビデオ(SharedArrayBufferが必要です)
  enableHD: boolean,             // 720p を有効にします (デフォルト: >=2.8.0 の場合)
  enableFullHD: boolean,         // Webinars の 1080p を有効にする (デフォルト: false)
  
  // オプションを見る
  defaultView: 'gallery' | 'speaker' | 'multiSpeaker',
  
  // 特集 トグル
  isSupportChat: boolean,        // チャットを有効にします (デフォルト: true)
  isSupportCC: boolean,          // 閉じたキャプションを有効にします (デフォルト: true)
  isSupportBreakout: boolean,    // ブレイクアウトルームを有効にします(デフォルト:true)
  isSupportPolling: boolean,     // ポーリングを有効にします(デフォルト:true)
  isSupportQA: boolean,          // Webinars の Q&A を有効にする (デフォルト: true)
  
  // クロスオリジン
  disableCORP: boolean,          // COOP/COEP ヘッダーのない dev の場合
  
  // コールバック
  success: Function,
  error: Function,
});
``````

### ZoomMtg.join() - 主要オプション

``````text
ZoomMtg.join({
  // 必須
  signature: string,             // バックエンドからJWTのシグネチャ
  meetingNumber: string | number,
  userName: string,
  
  // 認証
  passWord: string,              // ミーティングパスワード(キャピタールW!)
  zak: string,                   // ホストのZAKトークン(開始に必須)
  tk: string,                    // 参加登録トークン(必要であれば)
  obfToken: string,              // 応用特権トークン(2026の要件)
  
  // 任意
  userEmail: string,             // ウェビナーに必要な
  customerKey: string,           // カスタム識別子(最大36文字)
  
  // コールバック
  success: Function,
  error: Function,
});
``````

### イベントリスナー(クライアントビュー)

``````text
// ユーザイベント
ZoomMtg.inMeetingServiceListener('onUserJoin', (data) => {
  console.log('User joined:', data);
});

ZoomMtg.inMeetingServiceListener('onUserLeave', (data) => {
  console.log('User left:', data);
  // data.reasonCode の値:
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

// 会議状況
ZoomMtg.inMeetingServiceListener('onMeetingStatus', (data) => {
  // 状態: 1=接続、2=接続、3=切断、4 =再接続
  console.log('Meeting status:', data.status);
});

// 待合室
ZoomMtg.inMeetingServiceListener('onUserIsInWaitingRoom', (data) => {
  console.log('User in waiting room:', data);
});

// アクティブスピーカーの検出
ZoomMtg.inMeetingServiceListener('onActiveSpeaker', (data) => {
  // [{userId: 数値, userName: string}]
  console.log('Active speaker:', data);
});

// ネットワーク品質モニタリング
ZoomMtg.inMeetingServiceListener('onNetworkQualityChange', (data) => {
  // {level: 0-5, userId, type: 'uplink'} の
  // 0-1 = 悪い, 2 = 正常, 3-5 = 良い
  if (data.level <= 1) {
    console.warn('Poor network quality');
  }
});

// パフォーマンスメトリックの結合
ZoomMtg.inMeetingServiceListener('onJoinSpeed', (data) => {
  console.log('Join speed metrics:', data);
  // パフォーマンス監視ダッシュボードに便利な
});

// チャット
ZoomMtg.inMeetingServiceListener('onReceiveChatMsg', (data) => {
  console.log('Chat message:', data);
});

// 録画
ZoomMtg.inMeetingServiceListener('onRecordingChange', (data) => {
  console.log('Recording status:', data);
});

// スクリーン共有
ZoomMtg.inMeetingServiceListener('onShareContentChange', (data) => {
  console.log('Share content changed:', data);
});

// トランスクリプション(「閉じたキャプションを保存」)を有効にします。
ZoomMtg.inMeetingServiceListener('onReceiveTranscriptionMsg', (data) => {
  console.log('Transcription:', data);
});

// ブレイクアウトルームのステータス
ZoomMtg.inMeetingServiceListener('onRoomStatusChange', (data) => {
  // ステータス: 2=InProgress、3 = クロージング、4 = 閉じる
  console.log('Breakout room status:', data);
});
``````

### 共通方法(クライアントビュー)

``````text
// 現在のユーザー情報を取得する
ZoomMtg.getCurrentUser({
  success: (res) => console.log(res.result.currentUser)
});

// 参加者全員に
ZoomMtg.getAttendeeslist({});

// 音声/ビデオ制御
ZoomMtg.mute({ userId, mute: true });
ZoomMtg.muteAll({ muteAll: true });

// チャット
ZoomMtg.sendChat({ message: 'Hello!', userId: 0 }); // 0 = 全員

// Leave/End
ZoomMtg.leaveMeeting({});
ZoomMtg.endMeeting({});

// ホスト制御
ZoomMtg.makeHost({ userId });
ZoomMtg.makeCoHost({ oderId });
ZoomMtg.expel({ userId });  // 参加者の削除
ZoomMtg.putOnHold({ oderId, bHold: true });

// ブレイクアウトルーム
ZoomMtg.createBreakoutRoom({ rooms: [...] });
ZoomMtg.openBreakoutRooms({});
ZoomMtg.closeBreakoutRooms({});

// バーチャル背景
ZoomMtg.setVirtualBackground({ imageUrl: '...' });
``````

## コンポーネント ビュー API リファレンス

### client.init() - 主要オプション

``````text
await client.init({
  // 必須
  zoomAppRoot: HTMLElement,      // コンテナ要素

  // ディスプレイ
  language: string,              // 例:「en-US」
  debug: boolean,                // デバッグロギングを有効にします (デフォルト: false)
  
  // 媒体:
  patchJsMedia: boolean,         // 自動適用されたメディアの修正 (デフォルト: false)
  leaveOnPageUnload: boolean,    // ページアンロードをクリーンアップ (デフォルト: false)
  
  // 映像ビデオ
  enableHD: boolean,             // 720pを有効にする
  enableFullHD: boolean,         // 1080p を有効にする
  
  // カスタマイズ
  customize: {
    video: {
      isResizable: boolean,
      viewSizes: { default: { width, height } }
    },
    meetingInfo: ['topic', 'host', 'mn', 'pwd', 'telPwd', 'invite', 'participant', 'dc', 'enctype'],
    toolbar: {
      buttons: [
        {
          text: 'Custom Button',
          className: 'custom-btn',
          onClick: () => {
            console.log('Custom button clicked');
          }
        }
      ]
    }
  },
  
  // ZFG の
  webEndpoint: string,
  assetPath: string,             // AVライブラリのカスタムパス(セルフホスティング)
});
``````

### client.join() - 主要オプション

``````text
await client.join({
  // 必須
  signature: string,
  sdkKey: string,
  meetingNumber: string | number,
  userName: string,
  
  // 認証 
  password: string,              // ロウアーケース!(クライアントビューとは異なる)
  zak: string,                   // ホストのZAKトークン
  tk: string,                    // 会員登録トークン
  
  // 任意
  userEmail: string,
});
``````

### イベントリスナー(コンポーネントビュー)

``````text
// 接続状態
client.on('connection-change', (payload) => {
  // payload.state: 'Connecting'、'Connected'、'Reconnecting'、'Closed'
  console.log('Connection:', payload.state);
});

// ユーザイベント
client.on('user-added', (payload) => {
  console.log('Users added:', payload);
});

client.on('user-removed', (payload) => {
  console.log('Users removed:', payload);
});

client.on('user-updated', (payload) => {
  console.log('Users updated:', payload);
});

// アクティブスピーカー
client.on('active-speaker', (payload) => {
  console.log('Active speaker:', payload);
});

// ビデオ状態
client.on('video-active-change', (payload) => {
  console.log('Video active:', payload);
});

// 購読解除
client.off('connection-change', handler);
``````

### 共通方法(コンポーネントビュー)

``````text
// 現在のユーザーを取得する
const currentUser = client.getCurrentUser();

// 参加者全員にご参加ください
const participants = client.getParticipantsList();

// オーディオ制御
await client.mute(true);
await client.muteAudio(userId, true);

// ビデオ制御
await client.muteVideo(userId, true);

// ふりがな
client.leaveMeeting();

// 終了(ホストのみ)
client.endMeeting();
``````

## シェアドアレイバッファ(HD用CRITICAL)

SharedArrayBuffer は、高度な機能を可能にします。
- 720p/1080p ビデオ
- 画廊の風景
- バーチャル背景
- 背景騒音抑制

### HTTP ヘッダーを有効にします。

``````text
クロスオリジン・オーナイザー・ポリー: 同じオリジン
クロスオリジンエンブレッドダー - ポーシー: 必須
``````

### ブラウザで検証

``````text
if (typeof SharedArrayBuffer === 'function') {
  console.log('SharedArrayBuffer enabled!');
} else {
  console.warn('HD features will be limited');
}

// またはクロスオリジン分離をチェック
console.log('Cross-origin isolated:', window.crossOriginIsolated);
``````

### プラットフォーム固有のセットアップ

おすすめ [concepts/sharedarraybuffer.md](concepts/sharedarraybuffer.md) で:
- サーバ、Netlify、AWS CloudFront の設定
- nginx/Apache の設定
- GitHub ページでサービスワーカーフォールバック

### 開発セットアップ(2-Serverパターン)

正式なサンプルは、COOP/COEP ヘッダがナビゲーションを破ることができるため、開発のために **2 サーバパターン** を使用します。

``````text
// サーバー1:メインアプリ(ポート9999) - 分離ヘッダーなし
// セルフスindex.html、ナビゲーションは正常に動作します

// サーバー2:ミーティングページ(port 9998) - 分離ヘッダー付き
// SharedArrayBufferサポートでServes meeting.html

// サーバのミーティングをメインサーバープロキシ
proxy: [{
  path: '/meeting.html',
  target: 'http://YOUR_MEETING_SERVER_HOST:9998/'
}]
``````

**ヘッダーでViteコンフィグ:**
``````text
// .config.ts の一覧
export default defineConfig({
  server: {
    headers: {
      'Cross-Origin-Embedder-Policy': 'require-corp',
      'Cross-Origin-Opener-Policy': 'same-origin',
    }
  }
});
``````

## 一般的な問題とソリューション

| 問題 | 解決方法 |
|-------|----------|
| **署名エラーで失敗する** | 署名生成の確認、sdkKey 形式をチェック |
| **「passWord」のタイポ** | クライアントビューの使用 `passWord` (キャピタールW)、コンポーネントビューの使用 `password` |
| **HDビデオなし** | SharedArrayBufferヘッダーを有効にします。ブラウザのサポートを確認してください |
| **コールバックが発砲しない** | 成功の後に呼び出される `inMeetingServiceListener` を確実にする |
| **仮想背景が機能しない** | 共有配列バッファ + クロム/エッジ |
| **Safariで画面共有が失敗** | Safari 17 + macOS 14 + クライアントビューに必要な |

**トラブルシューティングを完了**: [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## ブラウザサポートマトリックス

| 機能 | クロム染料 | フィリッシュ | サファリ | エッジ | iOS | アンドロイド |
|---------|--------|---------|--------|------|-----|---------|
| 720p (受取) | はい | はい | はい | はい | はい | はい |
| 720p (送ります) | あり* | あり* | あり* | あり* | あり* | あり* |
| バーチャル背景 | はい | はい | いいえ | はい | いいえ | いいえ |
| スクリーンシェア(送信) | はい | はい | サファリ17 + | はい | いいえ | いいえ |
| 画廊の風景 | はい | はい | あり** | はい | はい | はい |

*お問い合わせSharedArrayBuffer
**サファリ17+とマックス・ソノマ

完全な行列の[concepts/browser-support.md](concepts/browser-support.md)を参照してください。

## 認可要件 (2026 更新)

> **IMPORTANT** : 開始 **2026年3月2日** 、アカウントの外部にミーティングに参加するアプリは承認されなければなりません。

### ソリューション

1. **App Privilegeトークン(OBF)** - ボットに推奨
``````text
   ZoomMtg.join({
     ...
     obfToken: 'your-app-privilege-token'
   });
``````

2. **ZAKトークン** - ホスト操作のため
``````text
   ZoomMtg.join({
     ...
     zak: 'host-zak-token'
   });
``````

## 政府向けZoom(ZFG)

### オプション1:ZFG固有のNPMパッケージ

``````text
{
  "dependencies": {
    "@zoom/meetingsdk": "3.11.2-zfg"
  }
}
``````

### オプション2:ZFGエンドポイントの設定

**クライアントビュー:**
``````text
ZoomMtg.setZoomJSLib('https://source.zoomgov.com/{VERSION}/lib', '/av');
ZoomMtg.init({
  webEndpoint: 'www.zoomgov.com',
  ...
});
``````

**コンポーネントビュー:**
``````text
await client.init({
  webEndpoint: 'www.zoomgov.com',
  assetPath: 'https://source.zoomgov.com/{VERSION}/lib/av',
  ...
});
``````

## 中国の CDN

``````text
// 前のセットLoadWasm()
ZoomMtg.setZoomJSLib('https://jssdk.zoomus.cn/{VERSION}/lib', '/av');
``````

## React の統合

### 公式パターン(Zoom/ミートリングスdk-react-sample)

React の公式サンプルは React のホックではなく **比例した初期化** を使用します。

``````text
import { ZoomMtg } from '@zoom/meetingsdk';

// モジュールレベル(コンポーネントの外側)でプリロード
ZoomMtg.preLoadWasm();
ZoomMtg.prepareWebSDK();

function App() {
  const authEndpoint = import.meta.env.VITE_AUTH_ENDPOINT;
  const meetingNumber = '';
  const passWord = '';
  const role = 0;
  const userName = 'React User';

  const getSignature = async () => {
    const response = await fetch(authEndpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        meetingNumber,
        role,
      }),
    });
    const data = await response.json();
    startMeeting(data.signature);
  };

  const startMeeting = (signature: string) => {
    document.getElementById('zmmtg-root')!.style.display = 'block';

    ZoomMtg.init({
      leaveUrl: window.location.origin,
      patchJsMedia: true,
      leaveOnPageUnload: true,
      success: () => {
        ZoomMtg.join({
          signature,
          meetingNumber,
          userName,
          passWord,
          success: (res) => console.log('Joined:', res),
          error: (err) => console.error('Join error:', err),
        });
      },
      error: (err) => console.error('Init error:', err),
    });
  };

  return (
    <button onClick={getSignature}>Join Meeting</button>
  );
}
``````

### React Gotchas(公式サンプルから)

| 問題 | 問題 | 解決方法 |
|-------|---------|----------|
| **クライアントのレクリエーション** | `createClient()` コンポーネントのボディはすべてのレンダーを実行します | 使います `useRef` 説得力のあるクライアントに |
| **使用効果なし** | 正規サンプルは React のライフサイクルのホックを使用しません | SDK の `leaveOnPageUnload` はクリーンアップを処理します。 |
| **直接 DOM** | サンプル使用 `getElementById` | 製造用途 `useRef&lt;HTMLDivElement>` |
| **エラー状態なし** | サイレント障害 | Add エラー処理のために `useState` |
| **モジュールスコープの副作用** | `preLoadWasm()` 最上位レベル | SSRの問題を引き起こす可能性があります |

### 生産準備の反応パターン

``````text
import { useEffect, useRef, useState, useCallback } from 'react';
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

type ZoomClient = ReturnType<typeof ZoomMtgEmbedded.createClient>;

function ZoomMeeting({ meetingNumber, password, userName }: Props) {
  const clientRef = useRef<ZoomClient | null>(null);
  const containerRef = useRef<HTMLDivElement>(null);
  const [isJoining, setIsJoining] = useState(false);
  const [error, setError] = useState<string | null>(null);

  // クライアントを一度作成
  useEffect(() => {
    if (!clientRef.current) {
      clientRef.current = ZoomMtgEmbedded.createClient();
    }
  }, []);

  const joinMeeting = useCallback(async () => {
    if (!clientRef.current || !containerRef.current) return;
    
    setIsJoining(true);
    setError(null);

    try {
      // バックエンドから署名を取得する
      const response = await fetch('/api/signature', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ meetingNumber, role: 0 }),
      });
      const { signature, sdkKey } = await response.json();
      
      await clientRef.current.init({
        zoomAppRoot: containerRef.current,
        language: 'en-US',
        patchJsMedia: true,
        leaveOnPageUnload: true,
      });

      await clientRef.current.join({
        signature,
        sdkKey,
        meetingNumber,
        password,
        userName,
      });
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to join');
    } finally {
      setIsJoining(false);
    }
  }, [meetingNumber, password, userName]);

  return (
    <div>
      <div ref={containerRef} style={{ width: '100%', height: '500px' }} />
      <button onClick={joinMeeting} disabled={isJoining}>
        {isJoining ? 'Joining...' : 'Join Meeting'}
      </button>
      {error && <div className="error">{error}</div>}
    </div>
  );
}
``````

### 環境変数(Vite)

``````text
# .env.local(エンヴ)
VITE_AUTH_ENDPOINT=http://YOUR_AUTH_SERVER_HOST:4000
VITE_SDK_KEY=your_sdk_key
``````

``````text
const authEndpoint = import.meta.env.VITE_AUTH_ENDPOINT;
const sdkKey = import.meta.env.VITE_SDK_KEY;
``````

## 詳細な参照

### コアドキュメント
- [SKILL.md](SKILL.ja.md) - 完全なナビゲーションガイド
- [client-view/SKILL.md](client-view/SKILL.ja.md) - フルクライアント参照
- [component-view/SKILL.md](component-view/SKILL.ja.md) - 完全なコンポーネント 参照を見る

### コンセプト
- [concepts/sharedarraybuffer.md](concepts/sharedarraybuffer.md) - HDビデオの要件
- [concepts/browser-support.md](concepts/browser-support.md) - ブラウザによる機能行列

### 問題への対処
- [troubleshooting/error-codes.md](troubleshooting/error-codes.md) - すべてのSDKエラーコード
- [troubleshooting/common-issues.md](troubleshooting/common-issues.md) - クイック診断

### 使用例
- [client-view/SKILL.md](client-view/SKILL.ja.md) - クライアントのビューガイドを完成
- [component-view/SKILL.md](component-view/SKILL.ja.md) - コンポーネント ビュー React の統合

## ヘルパーユーティリティ

### 招待状リンクから抽出会番号

``````text
// ユーザーは、フルZoomの招待リンクを貼り付けることができます
document.getElementById('meeting_number').addEventListener('input', (e) => {
  // 抽出の会議番号(9-11桁)
  let meetingNumber = e.target.value.replace(/([^0-9])+/i, '');
  if (meetingNumber.match(/([0-9]{9,11})/)) {
    meetingNumber = meetingNumber.match(/([0-9]{9,11})/)[1];
  }
  
  // 招待リンクから自動抽出パスワード
  const pwdMatch = e.target.value.match(/pwd=([\d,\w]+)/);
  if (pwdMatch) {
    document.getElementById('password').value = pwdMatch[1];
  }
});
``````

### ダイナミック言語切り替え

``````text
// ランタイムで言語を変更する
document.getElementById('language').addEventListener('change', (e) => {
  const lang = e.target.value;
  ZoomMtg.i18n.load(lang);
  ZoomMtg.i18n.reload(lang);
  ZoomMtg.reRender({ lang });
});
``````

### システム要件の確認

``````text
// 初期化前にブラウザの互換性をチェック
const requirements = ZoomMtg.checkSystemRequirements();
console.log('Browser info:', JSON.stringify(requirements));

if (!requirements.browserInfo.isChrome && !requirements.browserInfo.isFirefox) {
  alert('For best experience, use Chrome or Firefox');
}
``````

## サンプルリポジトリ

| リポジトリ | 説明 |
|------------|-------------|
| [meetingsdk-web-sample](https://github.com/zoom/meetingsdk-web-sample) | 公式サンプル(クライアントビュー&コンポーネントビュー) |
| [meetingsdk-react-sample](https://github.com/zoom/meetingsdk-react-sample) | TypeScript + Vite との React 連携 |
| [meetingsdk-web](https://github.com/zoom/meetingsdk-web) | ヘルパー.html で SDK ソース |
| [meetingsdk-auth-endpoint-sample](https://github.com/zoom/meetingsdk-auth-endpoint-sample) | 署名生成バックエンド |

## オフィシャル・リソース

- **公式ドキュメント**: https://developers.zoom.us/docs/meeting-sdk/web/
- **クライアントビュー API リファレンス**: https://marketplacefront.zoom.us/sdk/meeting/web/index.html
- **コンポーネント ビュー API リファレンス**: https://marketplacefront.zoom.us/sdk/meeting/web/components/index.html
- **開発者フォーラム**: https://devforum.zoom.us/

---

**ドキュメントバージョン** : Zoomウェブ会議SDK v3.11+に基づく

**助けを必要として下さいか。** ナビゲーションを完全完了するために、 [SKILL.md](SKILL.ja.md) から開始します。


## から合併 meeting-sdk/web/SKILL.md

# Zoom会議SDK(Web) - ドキュメントインデックス

すべてのWeb SDKのドキュメントのクイックナビゲーションガイド。

## 詳細はこちら

| ドキュメント | 説明 |
|----------|-------------|
| [SKILL.md](SKILL.ja.md) | 主エントリポイント - クライアントビューとコンポーネントビューの両方でクイックスタート |

## 参照のタイプ

### クライアントビュー(フルページ)
| ドキュメント | 説明 |
|----------|-------------|
| [client-view/SKILL.md](client-view/SKILL.ja.md) | 完全なクライアント 参照を眺めて下さい |

### コンポーネントビュー(埋め込み可能)
| ドキュメント | 説明 |
|----------|-------------|
| [component-view/SKILL.md](component-view/SKILL.ja.md) | 完全なコンポーネント 参照を見る |

## コンセプト

| ドキュメント | 説明 |
|----------|-------------|
| [concepts/sharedarraybuffer.md](concepts/sharedarraybuffer.md) | HDのビデオ要件、COOP/COEPヘッダー |
| [concepts/browser-support.md](concepts/browser-support.md) | ブラウザによる機能行列 |

## 使用例

| ドキュメント | 説明 |
|----------|-------------|
| [examples/client-view-basic.md](examples/client-view-basic.md) | 基本クライアントビューの統合 |
| [examples/component-view-react.md](examples/component-view-react.md) | コンポーネントビューとReactの統合 |

## 問題への対処

| ドキュメント | 説明 |
|----------|-------------|
| [troubleshooting/error-codes.md](troubleshooting/error-codes.md) | すべてのSDKエラーコード(3000-10000範囲) |
| [troubleshooting/common-issues.md](troubleshooting/common-issues.md) | 速い診断および修正 |

## トピック

### 認証
- [SKILL.md#authentication-endpoint(スキルムド)](SKILL.ja.md) - 署名生成
- [SKILL.md#authorization-requirements-2026-update のライセンスを発行](SKILL.ja.md) - OBFトークン

### HDのビデオ及び性能
- [concepts/sharedarraybuffer.md](concepts/sharedarraybuffer.md) - 720p/1080p を有効にします。

### イベント&コールバック
- [SKILL.md#event-listeners-client-view - エスケープ・エムド](SKILL.ja.md) - クライアントビューイベント
- [SKILL.md#event-listeners-component-view - エスケープ・エムド](SKILL.ja.md) - コンポーネント ビュー イベント

### 政府(ZFG)
- [SKILL.md#zoom-for-government-zfg(スケルン)](SKILL.ja.md) - ZFGの設定

### 中国の CDN
- [SKILL.md#china-cdn(キルムン)](SKILL.ja.md) - 中国固有のCDN

## 早見表

### クライアントビューとコンポーネントビュー

| ビジョン | クライアントビュー | コンポーネントビュー |
|--------|-------------|----------------|
| **オブジェクト** | `ZoomMtg` | `ZoomMtgEmbedded.createClient()` |
| **API スタイル** | コールバック | 約束 |
| **パスワードのパラメータ** | `passWord` (キャピタールW) | `password` (大文字) |
| **イベント情報** | `inMeetingServiceListener()` | `on()`/`off()` |

### キーゴッチャ

1. **パスワードのスペルはビューと異なる!**
   - クライアントビュー: `passWord` (キャピタールW)
   - コンポーネントビュー: `password` (下部)

2. **共有配列HD機能に必要なバッファ**
   - 720p/1080p ビデオ
   - ギャラリービュー (25 ビデオ)
   - バーチャル背景

3. **2026年3月 認可変更**
   - 外部ミーティングに参加しているアプリは、OBFやZAKトークンが必要です

## 外部リソース

- **公式ドキュメント**: https://developers.zoom.us/docs/meeting-sdk/web/
- **クライアントビュー API**: https://marketplacefront.zoom.us/sdk/meeting/web/index.html
- **コンポーネントビュー API**: https://marketplacefront.zoom.us/sdk/meeting/web/components/index.html
- **GitHub サンプル**: https://github.com/zoom/meetingsdk-web-sample

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-meeting-sdk-web
description: |
  Zoom Meeting SDK for Web - Embed Zoom meeting capabilities into web applications. Two integration
  options: Client View (full-page, familiar Zoom UI) and Component View (embeddable, Promise-based API).
  Includes SharedArrayBuffer setup for HD video, gallery view, and virtual backgrounds.
user-invocable: false
triggers:
  - "embed meeting web"
  - "meeting in react"
  - "meeting in nextjs"
  - "meeting in vue"
  - "meeting in angular"
  - "component view"
  - "client view"
  - "web meeting sdk"
  - "javascript meeting"
  - "sharedarraybuffer"
---

# Zoom Meeting SDK (Web)

Embed Zoom meeting capabilities into web applications with two integration options: **Client View** (full-page) or **Component View** (embeddable).

## How to Implement a Custom Video User Interface for a Zoom Meeting in a Web App

Use **Meeting SDK Web Component View**.

Do not use Video SDK for this question unless the user is explicitly building a non-meeting session
product.

Minimal architecture:

```text
Browser page
  -> fetch Meeting SDK signature from backend
  -> ZoomMtgEmbedded.createClient()
  -> client.init({ zoomAppRoot })
  -> client.join({ signature, sdkKey, meetingNumber, userName, password })
  -> apply layout/style/customize options around the embedded meeting container
```

Minimal implementation:

```ts
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

const client = ZoomMtgEmbedded.createClient();

export async function startEmbeddedMeeting(meetingNumber: string, userName: string, password: string) {
  const sigRes = await fetch('/api/signature', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ meetingNumber, role: 0 }),
  });

  if (!sigRes.ok) throw new Error(`signature_fetch_failed:${sigRes.status}`);

  const { signature, sdkKey } = await sigRes.json();

  await client.init({
    zoomAppRoot: document.getElementById('meetingSDKElement')!,
    language: 'en-US',
    patchJsMedia: true,
    leaveOnPageUnload: true,
    customize: {
      video: { isResizable: true, popper: { disableDraggable: false } },
    },
  });

  await client.join({
    signature,
    sdkKey,
    meetingNumber,
    userName,
    password,
  });
}
```

Common failure points:
- wrong route: Video SDK instead of Meeting SDK Component View
- missing backend signature endpoint
- wrong password field (`password` here, not `passWord`)
- missing OBF/ZAK requirements for meetings outside the app account
- missing SharedArrayBuffer headers when higher-end meeting features are expected

## Hard Routing Rule

If the user wants a **custom video user interface for a Zoom meeting in a web app**, route to
**Component View**, not Video SDK.

- **Meeting SDK Component View** = custom UI for a real Zoom meeting
- **Video SDK Web** = custom UI for a non-meeting video session product

For the direct custom-meeting-UI path, start with
[component-view/SKILL.md](component-view/SKILL.md).

## New to Web SDK? Start Here!

**The fastest way to master the SDK:**

1. **Choose Your View** - [Client View vs Component View](#client-view-vs-component-view) - Understand the key architectural differences
2. **Quick Start** - [Client View](#quick-start-client-view) or [Component View](#quick-start-component-view) - Get a working meeting in minutes
3. **SharedArrayBuffer** - [concepts/sharedarraybuffer.md](concepts/sharedarraybuffer.md) - Required for HD video, gallery view, virtual backgrounds
4. **Optional preflight diagnostics** - [../../probe-sdk/SKILL.md](../../probe-sdk/SKILL.md) - Validate browser/device/network before join

**Building a Custom Integration?**
- Component View gives you Promise-based API and embeddable UI
- Client View gives you the familiar full-page Zoom experience
- For a custom meeting UI, prefer **Component View** first
- Cross-product routing example: [../../general/use-cases/custom-meeting-ui-web.md](../../general/use-cases/custom-meeting-ui-web.md)
- [Browser Support](concepts/browser-support.md) - Feature matrix by browser
- Exact deep-dive path: [component-view/SKILL.md](component-view/SKILL.md)

**Having issues?**
- Join errors → Check signature generation and password spelling (`passWord` vs `password`)
- HD video not working → Enable SharedArrayBuffer headers
- Complete navigation → [SKILL.md](SKILL.md)

## Prerequisites

- Zoom app with Meeting SDK credentials from [Marketplace](https://marketplace.zoom.us/)
- SDK Key (Client ID) and Secret
- Modern browser (Chrome, Firefox, Safari, Edge)
- Backend auth endpoint for signature generation

> **Need help with authentication?** See the **[zoom-oauth](../../oauth/SKILL.md)** skill for JWT/signature generation.
>
> **Want pre-join diagnostics?** Chain **[probe-sdk](../../probe-sdk/SKILL.md)** before `init()`/`join()` to gate low-readiness environments.

## Optional Preflight Gate (Probe SDK)

For unstable first-join environments, run Probe SDK checks before calling `ZoomMtg.init()` or `client.join()`:

1. Run Probe permissions/device/network diagnostics.
2. Apply readiness policy (`allow`, `warn`, `block`).
3. Continue to Meeting SDK join only for `allow`/approved `warn`.

See [../../probe-sdk/SKILL.md](../../probe-sdk/SKILL.md) and [../../general/use-cases/probe-sdk-preflight-readiness-gate.md](../../general/use-cases/probe-sdk-preflight-readiness-gate.md).

## Client View vs Component View

**CRITICAL DIFFERENCE**: These are two completely different APIs with different patterns!

| Aspect | Client View | Component View |
|--------|-------------|----------------|
| **Object** | `ZoomMtg` (global singleton) | `ZoomMtgEmbedded.createClient()` (instance) |
| **API Style** | Callbacks | Promises |
| **UI** | Full-page takeover | Embeddable in any container |
| **Password param** | `passWord` (capital W) | `password` (lowercase) |
| **Events** | `inMeetingServiceListener()` | `on()`/`off()` |
| **Import (npm)** | `import { ZoomMtg } from '@zoom/meetingsdk'` | `import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded'` |
| **CDN** | `zoom-meeting-{VERSION}.min.js` | `zoom-meeting-embedded-{VERSION}.min.js` |
| **Best For** | Quick integration, standard Zoom UI | Custom layouts, React/Vue apps |

### When to Use Which

**Use Client View when:**
- You want the familiar Zoom meeting interface
- Quick integration is priority over customization
- Full-page meeting experience is acceptable

**Use Component View when:**
- You need to embed meetings in a specific area of your page
- Building React/Vue/Angular applications
- You want Promise-based async/await syntax
- Custom positioning and resizing is required

## Installation

### NPM (Recommended)

```bash
npm install @zoom/meetingsdk --save
```

### CDN

```html
<!-- Dependencies (required for both views) -->
<script src="https://source.zoom.us/{VERSION}/lib/vendor/react.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/react-dom.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/redux.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/redux-thunk.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/lodash.min.js"></script>

<!-- Client View -->
<script src="https://source.zoom.us/zoom-meeting-{VERSION}.min.js"></script>

<!-- OR Component View -->
<script src="https://source.zoom.us/zoom-meeting-embedded-{VERSION}.min.js"></script>
```

Replace `{VERSION}` with the [latest version](https://www.npmjs.com/package/@zoom/meetingsdk) (e.g., `3.11.0`).

## Quick Start (Client View)

```javascript
import { ZoomMtg } from '@zoom/meetingsdk';

// Step 1: Check browser compatibility
console.log('System requirements:', ZoomMtg.checkSystemRequirements());

// Step 2: Preload WebAssembly for faster initialization
ZoomMtg.preLoadWasm();
ZoomMtg.prepareWebSDK();

// Step 3: Load language files (MUST complete before init)
ZoomMtg.i18n.load('en-US');
ZoomMtg.i18n.onLoad(() => {
  
  // Step 4: Initialize SDK
  ZoomMtg.init({
    leaveUrl: 'https://yoursite.com/meeting-ended',
    disableCORP: !window.crossOriginIsolated, // Auto-detect SharedArrayBuffer
    patchJsMedia: true,           // Auto-apply media dependency fixes
    leaveOnPageUnload: true,      // Clean up when page unloads
    externalLinkPage: './external.html', // Page for external links
    success: () => {
      
      // Step 5: Join meeting (note: passWord with capital W!)
      ZoomMtg.join({
        signature: signature,       // From your auth endpoint
        meetingNumber: '1234567890',
        userName: 'User Name',
        passWord: 'meeting-password', // Capital W!
        success: (res) => {
          console.log('Joined meeting:', res);
          
          // Post-join: Get meeting info
          ZoomMtg.getAttendeeslist({});
          ZoomMtg.getCurrentUser({
            success: (res) => console.log('Current user:', res.result.currentUser)
          });
        },
        error: (err) => {
          console.error('Join error:', err);
        }
      });
    },
    error: (err) => {
      console.error('Init error:', err);
    }
  });
});
```

## Quick Start (Component View)

```javascript
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

// Create client instance (do this ONCE, not on every render!)
const client = ZoomMtgEmbedded.createClient();

async function startMeeting() {
  try {
    // Initialize with container element
    await client.init({
      zoomAppRoot: document.getElementById('meetingSDKElement'),
      language: 'en-US',
      debug: true,                  // Enable debug logging
      patchJsMedia: true,           // Auto-apply media fixes
      leaveOnPageUnload: true,      // Clean up on page unload
    });

    // Join meeting (note: password lowercase!)
    await client.join({
      signature: signature,          // From your auth endpoint
      sdkKey: SDK_KEY,
      meetingNumber: '1234567890',
      userName: 'User Name',
      password: 'meeting-password',  // Lowercase!
    });
    
    console.log('Joined successfully!');
  } catch (error) {
    console.error('Failed to join:', error);
  }
}
```

## Authentication Endpoint (Required)

Both views require a JWT signature from a backend server. **Never expose your SDK Secret in frontend code!**

```bash
# Clone Zoom's official auth endpoint
git clone https://github.com/zoom/meetingsdk-auth-endpoint-sample --depth 1
cd meetingsdk-auth-endpoint-sample
cp .env.example .env
# Edit .env with your SDK Key and Secret
npm install && npm run start
```

### Signature Generation

The signature encodes:
- `sdkKey` (or `clientId` for newer apps)
- `meetingNumber`
- `role` (0 = participant, 1 = host)
- `iat` (issued at timestamp)
- `exp` (expiration timestamp)
- `tokenExp` (token expiration)

> **IMPORTANT (March 2026)**: Apps joining meetings outside their account will require an App Privilege Token (OBF) or ZAK token. See [Authorization Requirements](#authorization-requirements-2026-update).

## Core Workflow

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Get Signature │───►│   init()        │───►│   join()        │
│   (from backend)│    │   (SDK setup)   │    │   (enter mtg)   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │                       │
                              ▼                       ▼
                       success/error            success/error
                        callback                 callback
                     (or Promise resolve)    (or Promise resolve)
```

## Client View API Reference

### ZoomMtg.init() - Key Options

```javascript
ZoomMtg.init({
  // Required
  leaveUrl: string,              // URL to redirect after leaving

  // Display Options
  showMeetingHeader: boolean,    // Show meeting number/topic (default: true)
  disableInvite: boolean,        // Hide invite button (default: false)
  disableRecord: boolean,        // Hide record button (default: false)
  disableJoinAudio: boolean,     // Hide join audio option (default: false)
  disablePreview: boolean,       // Skip A/V preview (default: false)
  
  // HD Video (requires SharedArrayBuffer)
  enableHD: boolean,             // Enable 720p (default: true for >=2.8.0)
  enableFullHD: boolean,         // Enable 1080p for webinars (default: false)
  
  // View Options
  defaultView: 'gallery' | 'speaker' | 'multiSpeaker',
  
  // Feature Toggles
  isSupportChat: boolean,        // Enable chat (default: true)
  isSupportCC: boolean,          // Enable closed captions (default: true)
  isSupportBreakout: boolean,    // Enable breakout rooms (default: true)
  isSupportPolling: boolean,     // Enable polling (default: true)
  isSupportQA: boolean,          // Enable Q&A for webinars (default: true)
  
  // Cross-Origin
  disableCORP: boolean,          // For dev without COOP/COEP headers
  
  // Callbacks
  success: Function,
  error: Function,
});
```

### ZoomMtg.join() - Key Options

```javascript
ZoomMtg.join({
  // Required
  signature: string,             // JWT signature from backend
  meetingNumber: string | number,
  userName: string,
  
  // Authentication
  passWord: string,              // Meeting password (capital W!)
  zak: string,                   // Host's ZAK token (required to start)
  tk: string,                    // Registration token (if required)
  obfToken: string,              // App Privilege Token (for 2026 requirement)
  
  // Optional
  userEmail: string,             // Required for webinars
  customerKey: string,           // Custom identifier (max 36 chars)
  
  // Callbacks
  success: Function,
  error: Function,
});
```

### Event Listeners (Client View)

```javascript
// User events
ZoomMtg.inMeetingServiceListener('onUserJoin', (data) => {
  console.log('User joined:', data);
});

ZoomMtg.inMeetingServiceListener('onUserLeave', (data) => {
  console.log('User left:', data);
  // data.reasonCode values:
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

// Meeting status
ZoomMtg.inMeetingServiceListener('onMeetingStatus', (data) => {
  // status: 1=connecting, 2=connected, 3=disconnected, 4=reconnecting
  console.log('Meeting status:', data.status);
});

// Waiting room
ZoomMtg.inMeetingServiceListener('onUserIsInWaitingRoom', (data) => {
  console.log('User in waiting room:', data);
});

// Active speaker detection
ZoomMtg.inMeetingServiceListener('onActiveSpeaker', (data) => {
  // [{userId: number, userName: string}]
  console.log('Active speaker:', data);
});

// Network quality monitoring
ZoomMtg.inMeetingServiceListener('onNetworkQualityChange', (data) => {
  // {level: 0-5, userId, type: 'uplink'}
  // 0-1 = bad, 2 = normal, 3-5 = good
  if (data.level <= 1) {
    console.warn('Poor network quality');
  }
});

// Join performance metrics
ZoomMtg.inMeetingServiceListener('onJoinSpeed', (data) => {
  console.log('Join speed metrics:', data);
  // Useful for performance monitoring dashboards
});

// Chat
ZoomMtg.inMeetingServiceListener('onReceiveChatMsg', (data) => {
  console.log('Chat message:', data);
});

// Recording
ZoomMtg.inMeetingServiceListener('onRecordingChange', (data) => {
  console.log('Recording status:', data);
});

// Screen sharing
ZoomMtg.inMeetingServiceListener('onShareContentChange', (data) => {
  console.log('Share content changed:', data);
});

// Transcription (requires "save closed captions" enabled)
ZoomMtg.inMeetingServiceListener('onReceiveTranscriptionMsg', (data) => {
  console.log('Transcription:', data);
});

// Breakout room status
ZoomMtg.inMeetingServiceListener('onRoomStatusChange', (data) => {
  // status: 2=InProgress, 3=Closing, 4=Closed
  console.log('Breakout room status:', data);
});
```

### Common Methods (Client View)

```javascript
// Get current user info
ZoomMtg.getCurrentUser({
  success: (res) => console.log(res.result.currentUser)
});

// Get all attendees
ZoomMtg.getAttendeeslist({});

// Audio/Video control
ZoomMtg.mute({ userId, mute: true });
ZoomMtg.muteAll({ muteAll: true });

// Chat
ZoomMtg.sendChat({ message: 'Hello!', userId: 0 }); // 0 = everyone

// Leave/End
ZoomMtg.leaveMeeting({});
ZoomMtg.endMeeting({});

// Host controls
ZoomMtg.makeHost({ userId });
ZoomMtg.makeCoHost({ oderId });
ZoomMtg.expel({ userId });  // Remove participant
ZoomMtg.putOnHold({ oderId, bHold: true });

// Breakout rooms
ZoomMtg.createBreakoutRoom({ rooms: [...] });
ZoomMtg.openBreakoutRooms({});
ZoomMtg.closeBreakoutRooms({});

// Virtual background
ZoomMtg.setVirtualBackground({ imageUrl: '...' });
```

## Component View API Reference

### client.init() - Key Options

```javascript
await client.init({
  // Required
  zoomAppRoot: HTMLElement,      // Container element

  // Display
  language: string,              // e.g., 'en-US'
  debug: boolean,                // Enable debug logging (default: false)
  
  // Media
  patchJsMedia: boolean,         // Auto-apply media fixes (default: false)
  leaveOnPageUnload: boolean,    // Clean up on page unload (default: false)
  
  // Video
  enableHD: boolean,             // Enable 720p
  enableFullHD: boolean,         // Enable 1080p
  
  // Customization
  customize: {
    video: {
      isResizable: boolean,
      viewSizes: { default: { width, height } }
    },
    meetingInfo: ['topic', 'host', 'mn', 'pwd', 'telPwd', 'invite', 'participant', 'dc', 'enctype'],
    toolbar: {
      buttons: [
        {
          text: 'Custom Button',
          className: 'custom-btn',
          onClick: () => {
            console.log('Custom button clicked');
          }
        }
      ]
    }
  },
  
  // For ZFG
  webEndpoint: string,
  assetPath: string,             // Custom path for AV libraries (self-hosting)
});
```

### client.join() - Key Options

```javascript
await client.join({
  // Required
  signature: string,
  sdkKey: string,
  meetingNumber: string | number,
  userName: string,
  
  // Authentication  
  password: string,              // Lowercase! (different from Client View)
  zak: string,                   // Host's ZAK token
  tk: string,                    // Registration token
  
  // Optional
  userEmail: string,
});
```

### Event Listeners (Component View)

```javascript
// Connection state
client.on('connection-change', (payload) => {
  // payload.state: 'Connecting', 'Connected', 'Reconnecting', 'Closed'
  console.log('Connection:', payload.state);
});

// User events
client.on('user-added', (payload) => {
  console.log('Users added:', payload);
});

client.on('user-removed', (payload) => {
  console.log('Users removed:', payload);
});

client.on('user-updated', (payload) => {
  console.log('Users updated:', payload);
});

// Active speaker
client.on('active-speaker', (payload) => {
  console.log('Active speaker:', payload);
});

// Video state
client.on('video-active-change', (payload) => {
  console.log('Video active:', payload);
});

// Unsubscribe
client.off('connection-change', handler);
```

### Common Methods (Component View)

```javascript
// Get current user
const currentUser = client.getCurrentUser();

// Get all participants
const participants = client.getParticipantsList();

// Audio control
await client.mute(true);
await client.muteAudio(userId, true);

// Video control
await client.muteVideo(userId, true);

// Leave
client.leaveMeeting();

// End (host only)
client.endMeeting();
```

## SharedArrayBuffer (CRITICAL for HD)

SharedArrayBuffer enables advanced features:
- 720p/1080p video
- Gallery view
- Virtual backgrounds
- Background noise suppression

### Enable with HTTP Headers

```
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Embedder-Policy: require-corp
```

### Verify in Browser

```javascript
if (typeof SharedArrayBuffer === 'function') {
  console.log('SharedArrayBuffer enabled!');
} else {
  console.warn('HD features will be limited');
}

// Or check cross-origin isolation
console.log('Cross-origin isolated:', window.crossOriginIsolated);
```

### Platform-Specific Setup

See [concepts/sharedarraybuffer.md](concepts/sharedarraybuffer.md) for:
- Vercel, Netlify, AWS CloudFront configuration
- nginx/Apache configuration
- Service worker fallback for GitHub Pages

### Development Setup (Two-Server Pattern)

The official samples use a **two-server pattern** for development because COOP/COEP headers can break navigation:

```javascript
// Server 1: Main app (port 9999) - NO isolation headers
// Serves index.html, navigation works normally

// Server 2: Meeting page (port 9998) - WITH isolation headers
// Serves meeting.html with SharedArrayBuffer support

// Main server proxies to meeting server
proxy: [{
  path: '/meeting.html',
  target: 'http://YOUR_MEETING_SERVER_HOST:9998/'
}]
```

**Vite config with headers:**
```typescript
// vite.config.ts
export default defineConfig({
  server: {
    headers: {
      'Cross-Origin-Embedder-Policy': 'require-corp',
      'Cross-Origin-Opener-Policy': 'same-origin',
    }
  }
});
```

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| **Join fails with signature error** | Verify signature generation, check sdkKey format |
| **"passWord" typo** | Client View uses `passWord` (capital W), Component View uses `password` |
| **No HD video** | Enable SharedArrayBuffer headers, check browser support |
| **Callbacks not firing** | Ensure `inMeetingServiceListener` called after init success |
| **Virtual background not working** | Requires SharedArrayBuffer + Chrome/Edge |
| **Screen share fails on Safari** | Safari 17+ with macOS 14+ required for client view |

**Complete troubleshooting**: [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## Browser Support Matrix

| Feature | Chrome | Firefox | Safari | Edge | iOS | Android |
|---------|--------|---------|--------|------|-----|---------|
| 720p (receive) | Yes | Yes | Yes | Yes | Yes | Yes |
| 720p (send) | Yes* | Yes* | Yes* | Yes* | Yes* | Yes* |
| Virtual background | Yes | Yes | No | Yes | No | No |
| Screen share (send) | Yes | Yes | Safari 17+ | Yes | No | No |
| Gallery view | Yes | Yes | Yes** | Yes | Yes | Yes |

*Requires SharedArrayBuffer
**Safari 17+ with macOS Sonoma

See [concepts/browser-support.md](concepts/browser-support.md) for complete matrix.

## Authorization Requirements (2026 Update)

> **IMPORTANT**: Beginning **March 2, 2026**, apps joining meetings outside their account must be authorized.

### Options

1. **App Privilege Token (OBF)** - Recommended for bots
   ```javascript
   ZoomMtg.join({
     ...
     obfToken: 'your-app-privilege-token'
   });
   ```

2. **ZAK Token** - For host operations
   ```javascript
   ZoomMtg.join({
     ...
     zak: 'host-zak-token'
   });
   ```

## Zoom for Government (ZFG)

### Option 1: ZFG-specific NPM Package

```json
{
  "dependencies": {
    "@zoom/meetingsdk": "3.11.2-zfg"
  }
}
```

### Option 2: Configure ZFG Endpoints

**Client View:**
```javascript
ZoomMtg.setZoomJSLib('https://source.zoomgov.com/{VERSION}/lib', '/av');
ZoomMtg.init({
  webEndpoint: 'www.zoomgov.com',
  ...
});
```

**Component View:**
```javascript
await client.init({
  webEndpoint: 'www.zoomgov.com',
  assetPath: 'https://source.zoomgov.com/{VERSION}/lib/av',
  ...
});
```

## China CDN

```javascript
// Set before preLoadWasm()
ZoomMtg.setZoomJSLib('https://jssdk.zoomus.cn/{VERSION}/lib', '/av');
```

## React Integration

### Official Pattern (from zoom/meetingsdk-react-sample)

The official React sample uses **imperative initialization** rather than React hooks:

```tsx
import { ZoomMtg } from '@zoom/meetingsdk';

// Preload at module level (outside component)
ZoomMtg.preLoadWasm();
ZoomMtg.prepareWebSDK();

function App() {
  const authEndpoint = import.meta.env.VITE_AUTH_ENDPOINT;
  const meetingNumber = '';
  const passWord = '';
  const role = 0;
  const userName = 'React User';

  const getSignature = async () => {
    const response = await fetch(authEndpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        meetingNumber,
        role,
      }),
    });
    const data = await response.json();
    startMeeting(data.signature);
  };

  const startMeeting = (signature: string) => {
    document.getElementById('zmmtg-root')!.style.display = 'block';

    ZoomMtg.init({
      leaveUrl: window.location.origin,
      patchJsMedia: true,
      leaveOnPageUnload: true,
      success: () => {
        ZoomMtg.join({
          signature,
          meetingNumber,
          userName,
          passWord,
          success: (res) => console.log('Joined:', res),
          error: (err) => console.error('Join error:', err),
        });
      },
      error: (err) => console.error('Init error:', err),
    });
  };

  return (
    <button onClick={getSignature}>Join Meeting</button>
  );
}
```

### React Gotchas (from official samples)

| Issue | Problem | Solution |
|-------|---------|----------|
| **Client Recreation** | `createClient()` in component body runs every render | Use `useRef` to persist client |
| **No useEffect** | Official sample doesn't use React lifecycle hooks | SDK's `leaveOnPageUnload` handles cleanup |
| **Direct DOM** | Sample uses `getElementById` | Use `useRef<HTMLDivElement>` in production |
| **No Error State** | Silent failures | Add `useState` for error handling |
| **Module-Scope Side Effects** | `preLoadWasm()` at top level | May cause issues with SSR |

### Production-Ready React Pattern

```tsx
import { useEffect, useRef, useState, useCallback } from 'react';
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

type ZoomClient = ReturnType<typeof ZoomMtgEmbedded.createClient>;

function ZoomMeeting({ meetingNumber, password, userName }: Props) {
  const clientRef = useRef<ZoomClient | null>(null);
  const containerRef = useRef<HTMLDivElement>(null);
  const [isJoining, setIsJoining] = useState(false);
  const [error, setError] = useState<string | null>(null);

  // Create client once
  useEffect(() => {
    if (!clientRef.current) {
      clientRef.current = ZoomMtgEmbedded.createClient();
    }
  }, []);

  const joinMeeting = useCallback(async () => {
    if (!clientRef.current || !containerRef.current) return;
    
    setIsJoining(true);
    setError(null);

    try {
      // Get signature from your backend
      const response = await fetch('/api/signature', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ meetingNumber, role: 0 }),
      });
      const { signature, sdkKey } = await response.json();
      
      await clientRef.current.init({
        zoomAppRoot: containerRef.current,
        language: 'en-US',
        patchJsMedia: true,
        leaveOnPageUnload: true,
      });

      await clientRef.current.join({
        signature,
        sdkKey,
        meetingNumber,
        password,
        userName,
      });
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to join');
    } finally {
      setIsJoining(false);
    }
  }, [meetingNumber, password, userName]);

  return (
    <div>
      <div ref={containerRef} style={{ width: '100%', height: '500px' }} />
      <button onClick={joinMeeting} disabled={isJoining}>
        {isJoining ? 'Joining...' : 'Join Meeting'}
      </button>
      {error && <div className="error">{error}</div>}
    </div>
  );
}
```

### Environment Variables (Vite)

```bash
# .env.local
VITE_AUTH_ENDPOINT=http://YOUR_AUTH_SERVER_HOST:4000
VITE_SDK_KEY=your_sdk_key
```

```tsx
const authEndpoint = import.meta.env.VITE_AUTH_ENDPOINT;
const sdkKey = import.meta.env.VITE_SDK_KEY;
```

## Detailed References

### Core Documentation
- **[SKILL.md](SKILL.md)** - Complete navigation guide
- **[client-view/SKILL.md](client-view/SKILL.md)** - Full Client View reference
- **[component-view/SKILL.md](component-view/SKILL.md)** - Full Component View reference

### Concepts
- **[concepts/sharedarraybuffer.md](concepts/sharedarraybuffer.md)** - HD video requirements
- **[concepts/browser-support.md](concepts/browser-support.md)** - Feature matrix by browser

### Troubleshooting
- **[troubleshooting/error-codes.md](troubleshooting/error-codes.md)** - All SDK error codes
- **[troubleshooting/common-issues.md](troubleshooting/common-issues.md)** - Quick diagnostics

### Examples
- **[client-view/SKILL.md](client-view/SKILL.md)** - Complete Client View guide
- **[component-view/SKILL.md](component-view/SKILL.md)** - Component View React integration

## Helper Utilities

### Extract Meeting Number from Invite Link

```javascript
// Users can paste full Zoom invite links
document.getElementById('meeting_number').addEventListener('input', (e) => {
  // Extract meeting number (9-11 digits)
  let meetingNumber = e.target.value.replace(/([^0-9])+/i, '');
  if (meetingNumber.match(/([0-9]{9,11})/)) {
    meetingNumber = meetingNumber.match(/([0-9]{9,11})/)[1];
  }
  
  // Auto-extract password from invite link
  const pwdMatch = e.target.value.match(/pwd=([\d,\w]+)/);
  if (pwdMatch) {
    document.getElementById('password').value = pwdMatch[1];
  }
});
```

### Dynamic Language Switching

```javascript
// Change language at runtime
document.getElementById('language').addEventListener('change', (e) => {
  const lang = e.target.value;
  ZoomMtg.i18n.load(lang);
  ZoomMtg.i18n.reload(lang);
  ZoomMtg.reRender({ lang });
});
```

### Check System Requirements

```javascript
// Check browser compatibility before initializing
const requirements = ZoomMtg.checkSystemRequirements();
console.log('Browser info:', JSON.stringify(requirements));

if (!requirements.browserInfo.isChrome && !requirements.browserInfo.isFirefox) {
  alert('For best experience, use Chrome or Firefox');
}
```

## Sample Repositories

| Repository | Description |
|------------|-------------|
| [meetingsdk-web-sample](https://github.com/zoom/meetingsdk-web-sample) | Official samples (Client View & Component View) |
| [meetingsdk-react-sample](https://github.com/zoom/meetingsdk-react-sample) | React integration with TypeScript + Vite |
| [meetingsdk-web](https://github.com/zoom/meetingsdk-web) | SDK source with helper.html |
| [meetingsdk-auth-endpoint-sample](https://github.com/zoom/meetingsdk-auth-endpoint-sample) | Signature generation backend |

## Official Resources

- **Official docs**: https://developers.zoom.us/docs/meeting-sdk/web/
- **Client View API Reference**: https://marketplacefront.zoom.us/sdk/meeting/web/index.html
- **Component View API Reference**: https://marketplacefront.zoom.us/sdk/meeting/web/components/index.html
- **Developer forum**: https://devforum.zoom.us/

---

**Documentation Version**: Based on Zoom Web Meeting SDK v3.11+

**Need help?** Start with [SKILL.md](SKILL.md) for complete navigation.


## Merged from meeting-sdk/web/SKILL.md

# Zoom Meeting SDK (Web) - Documentation Index

Quick navigation guide for all Web SDK documentation.

## Start Here

| Document | Description |
|----------|-------------|
| **[SKILL.md](SKILL.md)** | Main entry point - Quick starts for both Client View and Component View |

## By View Type

### Client View (Full-Page)
| Document | Description |
|----------|-------------|
| **[client-view/SKILL.md](client-view/SKILL.md)** | Complete Client View reference |

### Component View (Embeddable)
| Document | Description |
|----------|-------------|
| **[component-view/SKILL.md](component-view/SKILL.md)** | Complete Component View reference |

## Concepts

| Document | Description |
|----------|-------------|
| **[concepts/sharedarraybuffer.md](concepts/sharedarraybuffer.md)** | HD video requirements, COOP/COEP headers |
| **[concepts/browser-support.md](concepts/browser-support.md)** | Feature matrix by browser |

## Examples

| Document | Description |
|----------|-------------|
| [examples/client-view-basic.md](examples/client-view-basic.md) | Basic Client View integration |
| [examples/component-view-react.md](examples/component-view-react.md) | React integration with Component View |

## Troubleshooting

| Document | Description |
|----------|-------------|
| **[troubleshooting/error-codes.md](troubleshooting/error-codes.md)** | All SDK error codes (3000-10000 range) |
| **[troubleshooting/common-issues.md](troubleshooting/common-issues.md)** | Quick diagnostics and fixes |

## By Topic

### Authentication
- [SKILL.md#authentication-endpoint](SKILL.md#authentication-endpoint-required) - Signature generation
- [SKILL.md#authorization-requirements-2026-update](SKILL.md#authorization-requirements-2026-update) - OBF tokens

### HD Video & Performance
- [concepts/sharedarraybuffer.md](concepts/sharedarraybuffer.md) - Enable 720p/1080p

### Events & Callbacks
- [SKILL.md#event-listeners-client-view](SKILL.md#event-listeners-client-view) - Client View events
- [SKILL.md#event-listeners-component-view](SKILL.md#event-listeners-component-view) - Component View events

### Government (ZFG)
- [SKILL.md#zoom-for-government-zfg](SKILL.md#zoom-for-government-zfg) - ZFG configuration

### China CDN
- [SKILL.md#china-cdn](SKILL.md#china-cdn) - China-specific CDN

## Quick Reference

### Client View vs Component View

| Aspect | Client View | Component View |
|--------|-------------|----------------|
| **Object** | `ZoomMtg` | `ZoomMtgEmbedded.createClient()` |
| **API Style** | Callbacks | Promises |
| **Password param** | `passWord` (capital W) | `password` (lowercase) |
| **Events** | `inMeetingServiceListener()` | `on()`/`off()` |

### Key Gotchas

1. **Password spelling differs between views!**
   - Client View: `passWord` (capital W)
   - Component View: `password` (lowercase)

2. **SharedArrayBuffer required for HD features**
   - 720p/1080p video
   - Gallery view (25 videos)
   - Virtual backgrounds

3. **March 2026 Authorization Change**
   - Apps joining external meetings need OBF or ZAK tokens

## External Resources

- **Official docs**: https://developers.zoom.us/docs/meeting-sdk/web/
- **Client View API**: https://marketplacefront.zoom.us/sdk/meeting/web/index.html
- **Component View API**: https://marketplacefront.zoom.us/sdk/meeting/web/components/index.html
- **GitHub samples**: https://github.com/zoom/meetingsdk-web-sample

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
