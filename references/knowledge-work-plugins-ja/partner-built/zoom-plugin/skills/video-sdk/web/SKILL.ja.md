# 映像SDK（ウェブ）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/web/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/web/SKILL.md`

## 定義情報

- 登録名　`video-sdk/web`
- 用途　「Zoom Video SDK for Web - ブラウザベースのビデオセッション、リアルタイムコミュニケーション、画面共有、録画、ライブトランスクリプションの JavaScript/TypeScript 統合」
- 利用者による呼び出し　`false`
呼び出しの例
  - 「動画sdkウェブ」
  - 「カスタムビデオウェブ」
  - 「アタッハビデオ」
  - 「ピアビデオステートチェンジ」
  - 「web動画」


# ZoomビデオSDK - Web開発

Web上でZoom Video SDKを開発するためのエキスパートガイド。このSDKは、リアルタイムのビデオ/オーディオ、画面共有、クラウド録画、ライブストリーミング、チャット、ライブトランスクリプションを備えたブラウザでカスタムビデオアプリケーションを可能にします。

埋め込まれたZoom会議ではなく、 **カスタムビデオセッション** のスキルです。
ユーザーが実際のZoom会議用のカスタムUIを望むなら、ルートを
[../../meeting-sdk/web/component-view/SKILL.md](../../meeting-sdk/web/component-view/SKILL.ja.md).

**公式ドキュメント**: https://developers.zoom.us/docs/video-sdk/web/
**API リファレンス**: https://marketplacefront.zoom.us/sdk/custom/web/modules.html
**サンプルリポジトリ**: https://github.com/zoom/videosdk-web-sample

## クイックリンク

**Video SDK に新しいものがありますか?このパスに従ってください。**

1. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - ユニバーサル3段パターン(ANY機能用)
2. [セッション参加パターン](examples/session-join-pattern.md) - セッションに参加するための作業コードを完成
3. [ビデオレンダリング](examples/video-rendering.md) - 添付動画でビデオを表示する()
4. [イベントの処理](examples/event-handling.md) - ビデオ/オーディオに必要なイベント

**参照:**
- [シングルトン・ヒエルアーキシー](concepts/singleton-hierarchy.md) - 4レベルのSDKナビゲーションマップ
- [API リファレンス](references/web-reference.md) - 方法、イベント、エラーコード
- [SKILL.md](SKILL.ja.md) - 完全な文書のナビゲーション
- [../../probe-sdk/SKILL.md](../../probe-sdk/SKILL.ja.md) - 参加前のbrowser/device/networkの信頼性診断

**問題がありますか?**
- 動画が表示されない → [ビデオレンダリング](examples/video-rendering.md) (advideo ではなく renderVideo を使用)
- getMediaStream() は未定義 → コールAFTERjoin() 完了を返します。
- クイック診断 → [よくある問題](troubleshooting/common-issues.md)

## SDK の概要

ZoomビデオSDKは、以下の機能を提供するJavaScriptライブラリです。
- **セッション管理** : 参加/ビデオSDKセッションを退場
- **Video/Audio** : スタート/ストップカメラとマイク
- **スクリーン共有** : 画面やブラウザタブの共有
- **クラウド録画** : Zoomクラウドへの記録セッション
- **ライブストリーミング** : RTMPエンドポイントへのストリーム
- **チャット** : セッション内メッセージング
- **コマンド・チャネル** : カスタムコマンドメッセージング
- **ライブトランスクリプション** : リアルタイムの音声をテキストに
- **サブセッション** : ブレイクアウトルームサポート
- **ホワイトボード** : コラボレーションホワイトボード機能
- **バーチャルの背景** : Blur またはカスタムイメージの背景

## 前提条件

### システム要件

- **モダンブラウザ** : クロム80+、Firefox 75+、Safari 14+、Edge 80+
- **ビデオSDKの資格情報** :SDKキーとシークレットから [マーケットプレイス](https://marketplace.zoom.us/)
- **JWTトークン** : サーバー側の生成されたシグネチャ

### ブラウザの機能要件

``````text
// ブラウザの互換性をチェックする init
const compatibility = ZoomVideo.checkSystemRequirements();
console.log('Audio:', compatibility.audio);
console.log('Video:', compatibility.video);
console.log('Screen:', compatibility.screen);

// 機能サポートをチェック
const features = ZoomVideo.checkFeatureRequirements();
console.log('Supported:', features.supportFeatures);
console.log('Unsupported:', features.unSupportFeatures);
``````

### 任意事前接合箇所の診断(信頼性のために推薦される)

失敗した開始を減らす必要がある場合の`client.join(...)`の前にプローブSDKを準備ゲートとして使用してください。

1. 診断を実行します。 [../../probe-sdk/SKILL.md](../../probe-sdk/SKILL.ja.md) .
2. 評価方針(`allow`、`warn`、`block`)。
3. 画面が有効になったときにのみ、ビデオSDKを起動します。

クロススキルの流れ: [../../general/use-cases/probe-sdk-preflight-readiness-gate.md](../../general/use-cases/probe-sdk-preflight-readiness-gate.md)

## インストール

### NPM(推奨)

``````text
npm install @zoom/videosdk
``````

``````text
import ZoomVideo from '@zoom/videosdk';
``````

### CDN(フォールバック戦略推奨)

> **注意:** : ブロックするネットワーク/アドブロック `source.zoom.us` . 不十分な負荷が見つかったら、まず環境のドメインを割り当てる試してみましょう。必要に応じて、使用ケースで許可されている場合にのみフォールバック(ミラー/セルフホスト)を検討し、同期中にバージョンを維持できます。

``````text
# SDKをローカルでダウンロード
curl "https://source.zoom.us/videosdk/zoom-video-2.3.12.min.js" -o public/js/zoom-video-sdk.min.js
``````

``````text
<!-- Use local copy instead of CDN -->
<script src="js/zoom-video-sdk.min.js"></script>
``````

``````text
// CDNはWebVideoSDK、ZoomVideoとしてエクスポートします
const ZoomVideo = WebVideoSDK.default;
``````

## 最初の手順

``````text
import ZoomVideo from '@zoom/videosdk';

// 1. クライアント(singleton - 同じインスタンスを返す)を作成する
const client = ZoomVideo.createClient();

// 2. SDKの初期化
await client.init('en-US', 'Global', { patchJsMedia: true });

// 3. セッションに参加する
await client.join(topic, signature, userName, password);

// 4. 臨床:AFTERのストリームを結合する
const stream = client.getMediaStream();

// 5. メディアの開始
await stream.startVideo();
await stream.startAudio();

// 6. DOM にビデオを添付
const videoElement = await stream.attachVideo(userId, VideoQuality.Video_360P);
document.getElementById('video-container').appendChild(videoElement);
``````

## SDK のライフサイクル(CRITICAL ORDER)

SDKには厳格なライフサイクルがあります。その原因を違反する**サイレント障害** です。

``````text
1. クライアントを作成します。: client = ZoomVideo.createClient()
2. 初期化: client.init('en-US', 'Global', オプション) を待ちます。
3. セッションに参加: client.join(トピック、シグネチャ、userName、パスワード)を待っています。
4. ストリームを取得する: stream = client.getMediaStream() ← AFTER JOINだけ
5. スタートメディア: await stream.startVideo() / await stream.startAudio()
``````

**共通の間違い:**

``````text
// WRONG:入社前のストリームを取得する
const stream = client.getMediaStream();  // 未定義の返事
await client.join(...);

// CORRECT:参加後、ストリームを取得
await client.join(...);
const stream = client.getMediaStream();  // 作品紹介
``````

## 重要なゴッチャとベストプラクティス

### getMediaStream() 参加後のみ

動画/オーディオが失敗する原因の1号の問題:

``````text
// WRONG
const stream = client.getMediaStream();  // 未定義!
await client.join(...);

// CORRECT
await client.join(...);
const stream = client.getMediaStream();  // 作品紹介
``````

### レンダリングビデオ() ではなく、adVideo() を使う

`renderVideo()` は **廃止予定** . `attachVideo()` を使用します。これは VideoPlayer 要素を返します:

``````text
import { VideoQuality } from '@zoom/videosdk';

// CORRECT: 添付Video は、追加する要素を返します
const videoElement = await stream.attachVideo(userId, VideoQuality.Video_360P);
document.getElementById('video-container').appendChild(videoElement);

// WRONG:renderVideoは非推奨です
await stream.renderVideo(canvas, userId, ...);  // ご利用になれ!
``````

### 映像レンダリングはイベント駆動(CRITICAL)です

参加者の動画を適切にレンダリングするためにイベントをリスニングする必要があります。

``````text
// 別の参加者の動画状態が変更されるとき
client.on('peer-video-state-change', async (payload) => {
  const { action, userId } = payload;
  
  if (action === 'Start') {
    // 参加動画をオンに - 添付
    const element = await stream.attachVideo(userId, VideoQuality.Video_360P);
    container.appendChild(element);
  } else if (action === 'Stop') {
    // 参加者はビデオをオフにしました - それを取り外します
    await stream.detachVideo(userId);
  }
});

// 参加者が参加/退会する際
client.on('user-added', (payload) => {
  // 参加した参加者が新規登録 - 動画がオンになっているかどうか確認
  const users = client.getAllUser();
  // bVideoOn ===true でユーザーのためのレンダリング動画
});

client.on('user-removed', (payload) => {
  // 左の参加者 - ビデオ要素をクリーンアップ
  stream.detachVideo(payload[0].userId);
});
``````

### 中世のピアビデオ 参加

**参加者の動画を主張すると、ミッドセッションに参加したときに自動レンダリングされません。**

``````text
// 参加後、既存の参加者の動画をレンダリング
const renderExistingVideos = async () => {
  await new Promise(resolve => setTimeout(resolve, 500));
  
  const users = client.getAllUser();
  const currentUserId = client.getCurrentUserInfo().userId;
  
  for (const user of users) {
    if (user.bVideoOn && user.userId !== currentUserId) {
      const element = await stream.attachVideo(user.userId, VideoQuality.Video_360P);
      document.getElementById(`video-${user.userId}`).appendChild(element);
    }
  }
};
``````

### ESモジュールによるCDNレース条件

CDN で `&lt;script type="module">` を使うと、SDK がまだ読み込まれない場合があります。

``````text
function waitForSDK(timeout = 10000) {
  return new Promise((resolve, reject) => {
    if (typeof WebVideoSDK !== 'undefined') {
      resolve();
      return;
    }
    const start = Date.now();
    const check = setInterval(() => {
      if (typeof WebVideoSDK !== 'undefined') {
        clearInterval(check);
        resolve();
      } else if (Date.now() - start > timeout) {
        clearInterval(check);
        reject(new Error('SDK failed to load'));
      }
    }, 100);
  });
}

await waitForSDK();
const ZoomVideo = WebVideoSDK.default;
``````

### 共有アレイバッファ HD ビデオ

最適なパフォーマンスとHDビデオでは、サーバー上でヘッダーを設定してください。

``````text
クロスオリジン・オーナイザー・ポリー: 同じオリジン
クロスオリジンエンブレッドダー - ポーシー: 必須
``````

**注意:** v1.11.2 の通り、SharedArrayBuffer は elective (厳密には必須ではありません) です。

### 機能を有効にする前に HD の機能をチェック

``````text
const stream = client.getMediaStream();

// 720pがサポートされているかどうか確認
const hdSupported = stream.isSupportHDVideo();

// 最高のビデオ品質を入手
const maxQuality = stream.getVideoMaxQuality();
// 0=90P, 1=180P, 2=360P, 3=720P, 4=1080P

// HDでビデオを始めよう
if (hdSupported) {
  await stream.startVideo({ hd: true });
}
``````

### スクリーン共有レンダリングモードチェック

``````text
const stream = client.getMediaStream();

// どの要素タイプを使うかチェック
if (stream.isStartShareScreenWithVideoElement()) {
  // ビデオ要素を使用する
  const video = document.getElementById('share-video');
  await stream.startShareScreen(video as unknown as HTMLCanvasElement);
} else {
  // キャンバス要素を使う
  const canvas = document.getElementById('share-canvas');
  await stream.startShareScreen(canvas);
}
``````

## 主な機能

### ビデオ品質列

``````text
import { VideoQuality } from '@zoom/videosdk';

VideoQuality.Video_90P   // 0
VideoQuality.Video_180P  // 1
VideoQuality.Video_360P  // 2(ほとんどの場合推奨)
VideoQuality.Video_720P  // 3
VideoQuality.Video_1080P // 4
``````

### バーチャルの背景

``````text
const stream = client.getMediaStream();

// 常にサポートを最初にチェック
if (stream.isSupportVirtualBackground()) {
  // Blurの背景
  await stream.updateVirtualBackgroundImage('blur');
  
  // カスタムイメージの背景
  await stream.updateVirtualBackgroundImage('https://example.com/bg.jpg');
  
  // 仮想背景を外す
  await stream.updateVirtualBackgroundImage(undefined);
}
``````

### ビデオ プロセッサ(注文の効果)

`VideoProcessor` クラスは、ビデオフレームの傍受と変更を可能にします。

``````text
// ビデオプロセッサー - ワーカー - js
class MyVideoProcessor extends VideoProcessor {
  processFrame(input, output) {
    const ctx = output.getContext('2d');
    ctx.drawImage(input, 0, 0);
    
    // オーバーレイを追加
    ctx.fillStyle = 'white';
    ctx.font = '24px Arial';
    ctx.fillText('Live', 20, 40);
    
    return true;
  }
}
``````

### WebRTCモード

ダイレクトピアツーピアストリーミング用のWebRTCモードを有効にします。 HDビデオサポート:

``````text
await client.init('en-US', 'Global', {
  patchJsMedia: true,
  webrtc: true  // WebRTC モードを有効にする
});
``````

## 機能クライアント

VideoClient から専用のクライアントにアクセス:

| クライアント | アクセス方法 | 目的 |
|--------|---------------|---------|
| **ストリーム** | `client.getMediaStream()` | ビデオ、オーディオ、画面共有、デバイス |
| **チャット** | `client.getChatClient()` | 送信/受信メッセージ |
| **コマンド** | `client.getCommandClient()` | カスタムコマンド(反応など) |
| **録画** | `client.getRecordingClient()` | クラウド録画制御 |
| **トランスクリプション** | `client.getLiveTranscriptionClient()` | ライブキャプション |
| **LiveStream** | `client.getLiveStreamClient()` | RTMP ストリーミング |
| **サブセッション** | `client.getSubsessionClient()` | ブレイクアウトルーム |
| **ホワイトボード** | `client.getWhiteboardClient()` | 折りたたみ式ホワイトボード |

## 共通タスク

### スタート/ストップビデオ

``````text
await stream.startVideo();
await stream.stopVideo();
``````

### オーディオの開始/停止

``````text
await stream.startAudio();
await stream.muteAudio();
await stream.unmuteAudio();
await stream.stopAudio();
``````

### スイッチ装置

``````text
// 利用可能なデバイスを入手
const cameras = stream.getCameraList();
const mics = stream.getMicList();
const speakers = stream.getSpeakerList();

// スイッチ装置
await stream.switchCamera(cameraId);
await stream.switchMicrophone(micId);
await stream.switchSpeaker(speakerId);
``````

### スクリーン共有

``````text
// 共有を開始
await stream.startShareScreen(canvas);

// 共有を中止する
await stream.stopShareScreen();

// 受取人数
client.on('active-share-change', async (payload) => {
  if (payload.state === 'Active') {
    await stream.startShareView(canvas, payload.userId);
  } else {
    await stream.stopShareView();
  }
});
``````

### チャット

``````text
const chatClient = client.getChatClient();

// みんなに送ろう
await chatClient.send('Hello, everyone!');

// 特定のユーザーへの送信
await chatClient.sendToUser(userId, 'Private message');

// メッセージを受け取る
client.on('chat-on-message', (payload) => {
  console.log(`${payload.sender.name}: ${payload.message}`);
});
``````

### 録画(ホストのみ)

``````text
const recordingClient = client.getRecordingClient();

await recordingClient.startCloudRecording();
await recordingClient.stopCloudRecording();

client.on('recording-change', (payload) => {
  console.log('Recording status:', payload.state);
});
``````

### 休息・終了セッション

``````text
// 休診(その他宿泊)
await client.leave();

// 参加者全員のセッション終了(ホストのみ)
await client.leave(true);
``````

## エラー処理

### 共通エラーを結合

| エラー | 原因 | 解決方法 |
|-------|-------|----------|
| `Invalid signature` | 期限切れまたは誤字 | 新規署名を生成 |
| `Session does not exist` | ホストはまだ起動していません | 「待って」メッセージを表示、再試行 |
| `Permission denied` | 利用者はカメラ/マイクを否定しました | リクエスト権限を再び |

### エラーハンドラの例

``````text
try {
  await client.join(topic, signature, userName, password);
} catch (error) {
  if (error.reason?.includes('signature')) {
    // 署名と再試行を再生する
  } else if (error.reason?.includes('Session')) {
    // ホスト待ち時間を表示...
  } else if (error.reason?.includes('Permission')) {
    // ユーザが許可を有効にするためのガイド
  }
  console.error('Join failed:', error);
}
``````

## ブラウザの互換性

| 機能 | クロム染料 | フィリッシュ | サファリ | エッジ |
|---------|--------|---------|--------|------|
| 映像ビデオ | 80+ | 75+ | 14+ | 80+ |
| オーディオ | 80+ | 75+ | 14+ | 80+ |
| スクリーンシェア | 80+ | 75+ | 15+ | 80+ |
| バーチャルBG | 80+ | 90+ | - | 80+ |

**サファリノート:**
- 仮想背景がサポートされていない
- スクリーン共有は、macOS 15 +が必要です

## CORS エラー(テレメトリー)

**CORS エラーを `log-external-gateway.zoom.us` に無害です。**

これらは、COOP/COEP ヘッダによってテレメトリーリクエストをブロックする原因です。SDK機能には影響しません。

## 完全なドキュメントライブラリ

### コアコンセプト
- [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - ユニバーサル3段パターン(ANY機能用)
- [シングルトン・ヒエルアーキシー](concepts/singleton-hierarchy.md) - 4レベルのナビゲーションガイド

### 完全な例
- [セッション参加パターン](examples/session-join-pattern.md) - JWT auth + セッションは、完全なコードで参加
- [ビデオレンダリング](examples/video-rendering.md) - 添付動画() パターン
- [スクリーンシェア](examples/screen-share.md) - 画面の株式を送受信する
- [イベントの処理](examples/event-handling.md) - 必須イベント
- [チャット](examples/chat.md) - セッションメッセージング
- [録画](examples/recording.md) - クラウド録画制御
- [トランスクリプション](examples/transcription.md) - ライブキャプション

### フレームワークの統合
- [React のホック](examples/react-hooks.md) - 公式 @zoom/videosdk-react ライブラリ
- [フレームワークの統合](examples/framework-integrations.md) - Next.js, Vue/Nuxt パターン

### 問題への対処
- [よくある問題](troubleshooting/common-issues.md) - クイック診断とエラーコード

### 参考資料
- [API リファレンス](references/web-reference.md) - 完全な方法署名
- [イベントの参照](references/events-reference.md) - すべてのイベントタイプ
- [SKILL.md](SKILL.ja.md) - 完全なナビゲーションガイド

## 公式サンプルリポジトリ

| 種類 | リポジトリ |
|------|------------|
| Webサンプル | [videosdk-web-sample](https://github.com/zoom/videosdk-web-sample) |
| 反応SDK | [videosdk-react](https://github.com/zoom/videosdk-react) |
| Next.js | [videosdk-nextjs-quickstart](https://github.com/zoom/videosdk-nextjs-quickstart) |
| Vue/Nuxt | [videosdk-vue-nuxt-quickstart](https://github.com/zoom/videosdk-vue-nuxt-quickstart) |
| Authエンドポイント | [videosdk-auth-endpoint-sample](https://github.com/zoom/videosdk-auth-endpoint-sample) |
| UIツールキット | [videosdk-zoom-ui-toolkit-react-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-react-sample) |

## 参考資料

- **公式ドキュメント**: https://developers.zoom.us/docs/video-sdk/web/
- **API リファレンス**: https://marketplacefront.zoom.us/sdk/custom/web/modules.html
- **フォーラム**: https://devforum.zoom.us/
- **GitHub サンプル**: https://github.com/zoom/videosdk-web-sample

---

**助けを必要として下さいか。** ナビゲーションを完全完了するために、 [SKILL.md](SKILL.ja.md) から開始します。


## から合併 video-sdk/web/SKILL.md

# ZoomビデオSDK Web - 完全なドキュメントインデックス

## クイックスタートパス

**SDK に新しい場合は、次の手順に従ってください。**

1. **建築パターンを読む** → [concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md)
   - ユニバーサル式:クライアントの作成 → Init → 参加 → ストリームの取得 → 使用
   - これを理解したら、どんな機能も実装できます。

2. **セッションの実装** → [examples/session-join-pattern.md](examples/session-join-pattern.md)
   - 完全な作業 JWT + セッションの参加コード

3. **イベントを聴く** → [examples/event-handling.md](examples/event-handling.md)
   - **CRITICAL** : SDKはイベント駆動で、イベントを聴く必要があります

4. **ビデオを実装する** → [examples/video-rendering.md](examples/video-rendering.md)
   - レンダリングビデオ() ではなく、adVideo() を使う

5. **問題のトラブルシューティング** → [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
   - 速い診断チェックリスト
   - エラーコードテーブル

---

## ドキュメント構造

``````text
video-sdk/web/
├──SKILL.md # 主力の概要
├──SKILL.md # このファイル - ナビゲーションガイド
│
├──コンセプト/ # 建築のコアパターン
│ ├── sdk-architecture-pattern.md # ANY 機能のユニバーサル式
│ └── シングルトン・ヒアーキシー.md #4レベルのナビゲーションガイド
│
├──例/ # 完全な作業コード
│ ├──セッション・ジョイント・パターン・md # JWT auth + session 参加
│ ├──動画レンダリング。md #アタッチビデオ() パターン
│ ├── スクリーンシェアーMd # 画面共有の送受信
│ ├── イベントハンドリング.md # 必須イベント
│ ├── chat.md # チャット実装
│ ├── コマンドチャンネル.md # コマンドチャネルメッセージング
│ ├── レコーディング。md # クラウド録画制御
│ ├──translation.md # ライブトランスクリプション/キャプション
│ ├── 反応ホクス.md # 公式 @zoom/videosdk-react ライブラリ
│ └──フレームワーク・インテグレーションズ.md # Next.js、Vue/Nuxt、ZF パターン
│
├──トラブルシューティング/ #問題解決ガイド
│ └── 共通点.md # クイック診断ワークフロー
│
└──参考文献/ # リファレンスドキュメント
    ├── web-reference.md # API 階層, メソッド, エラーコード
    └──イベント環境設定 # イベントタイプ
``````

---

## 使用事例

### 映像アプリをビルドしたい
1. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - パターンを理解する
2. [セッション参加パターン](examples/session-join-pattern.md) - セッションに参加する
3. [ビデオレンダリング](examples/video-rendering.md) - ビデオを表示
4. [イベントの処理](examples/event-handling.md) - 映像イベントのリスニング

### 実行時のエラーが発生します
1. [よくある問題](troubleshooting/common-issues.md) - エラーコード表
2. "getMediaStream() は未定義です" → AFTER Join() が完成しました

### 画面共有の受け取りを希望します
1. [スクリーンシェア](examples/screen-share.md) - startShareView() パターン
2. [イベントの処理](examples/event-handling.md) - アクティブシェア交換イベント

### 画面共有を送ろう
1. [スクリーンシェア](examples/screen-share.md) - startShareScreen() パターン
2. 要素型に対するStartShareScreenWithVideoElement() をチェックします。

### チャットを使いたい
1. [チャット](examples/chat.md) - 送信/受信メッセージ
2. ChatClient() の getChatClient() にアクセスする

### セッションを記録したい
1. [録画](examples/recording.md) - クラウド録画(ホストのみ)
2. getRecordingClient() の録音クライアントアクセス

### ライブトランスクリプションを使いたい
1. [トランスクリプション](examples/transcription.md) - ライブキャプションを有効にします
2. getLiveTranscriptionClient() の LiveTranscriptionClient アクセス

### コマンドチャンネルを使いたい
1. [コマンド・チャネル](examples/command-channel.md) - 参加者間のカスタム信号
2. 必須の呼び出しは getCommandClient() AFTER 参加 ()

### 特定の機能を実装したい
1. [SDK 建築パターン](concepts/sdk-architecture-pattern.md) - **詳しくはこちら**
2. [シングルトン・ヒエルアーキシー](concepts/singleton-hierarchy.md) - 機能に移動
3. [API リファレンス](references/web-reference.md) - メソッドの署名

### React を使っている
1. [React のホック](examples/react-hooks.md) - 公式 @zoom/videosdk-react ライブラリ
2. ホックを提供して下さい:useSession、使用SessionUsers、useVideoState、useAudioState
3. 事前ビルドされたコンポーネント: VideoPlayerComponent、ScreenSharePlayerComponent

### 次の.js や Vue/Nuxt を使っている
1. [フレームワークの統合](examples/framework-integrations.md) - SSR 検討
2. サーバーサイドJWT生成パターン
3. SDK の使用のみ

---

## 重要な文書

### 1.SDKアーキテクチャパターン(マスタードキュメンテーション)
[concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md)

普遍的な5段階パターン:
1. クライアントを作成する
2. SDKの初期化
3. セッションに参加する
4. ストリームをゲット
5. 機能を使う + イベントを聴く

### 2. 共通課題(MOSTコンモンプロブムス)
[troubleshooting/common-issues.md](troubleshooting/common-issues.md)

共通の問題:
- getMediaStream() は未定義を返します
- 映像は表示しない
- renderVideo() は非推奨

### 3. シングルトン階層(NAVIGATION MAP)
[concepts/singleton-hierarchy.md](concepts/singleton-hierarchy.md)

あらゆる機能に達する方法を示す4レベルのディープナビゲーション。

---

## 主要学習

### 重要な発見:

1. **getMediaStream() 参加後のみ動作します()**
   - セッションが結合されるまでストリームオブジェクトは利用できません
   - 参照: [SDK 建築パターン](concepts/sdk-architecture-pattern.md)

2. **レンダリングビデオ() ではなく、adVideo() を使う**
   - renderVideo() は非推奨です。
   - addVideo() は、DOM に付随する VideoPlayer 要素を返す
   - 参照: [ビデオレンダリング](examples/video-rendering.md)

3. **SDKはイベント駆動型です。**
   - 参加者の動画をレンダリングするイベントを聴く必要があります
   - キーイベント: ピアビデオ状態変更、ユーザー追加、ユーザ削除
   - 参照: [イベントの処理](examples/event-handling.md)

4. **中世のピア動画 参加**
   - 参加者の動画を自動レンダリングしない
   - getAllUser() とアタッチVideo() を手動で反復する必要があります。
   - 参照: [ビデオレンダリング](examples/video-rendering.md)

5. **CDN 対 NPM**
   - CDN は、 `WebVideoSDK.default` のようにエクスポートします。 `ZoomVideo`
   - 一部のネットワーク/アドブロッカーはブロックできます。 `source.zoom.us` - 許可リストまたは許可されたフォールバック戦略を使用する
   - 参照: [セッション参加パターン](examples/session-join-pattern.md)

6. **共有アレイバッファ HD**
   - 720p/1080pビデオに必要な
   - サーバー上での COOP/COEP ヘッダが必要です
   - チェックしてみる `stream.isSupportHDVideo()`

7. **スクリーン共有要素タイプ**
   - チェック `isStartShareScreenWithVideoElement()` 正しい要素タイプのため
   - 参照: [スクリーンシェア](examples/screen-share.md)

8. **コマンドチャンネル設定順**
   - getCommandClient() AFTER client.join() を呼び出す必要があります。
   - リスナー登録 AFTER参加、前回ではなく
   - Web は getCommandClient() ではなく getCmdChannel() を使用します。
   - 参照: [コマンド・チャネル](examples/command-channel.md)

9. **コマンド・チャネルはセッションスコープ**
   - 異なるセッションにスパンしません
   - 送信者と受信者は同じセッションでなければならない

---

## 早見表

### "getMediaStream() は未定義を返す"
→ AFTER参加() をリクエストする

### 「動画が見えない」
→ [ビデオレンダリング](examples/video-rendering.md) - 添付Video() を使用して、イベントをチェックする

### "renderVideo() は動作しません"
→ [ビデオレンダリング](examples/video-rendering.md) - 代わりにadVideo() を使う

### 「【成熟】を実装する方法」
→ [SDK 建築パターン](concepts/sdk-architecture-pattern.md)

### 「[client]に移動する方法」
→ [シングルトン・ヒエルアーキシー](concepts/singleton-hierarchy.md)

### 「エラーコードとは何か」
→ [よくある問題](troubleshooting/common-issues.md)

---

## ドキュメントバージョン

基本情報 **ZoomビデオSDKは、Web v2.3.xの**

---

**ハッピーコーディング!**

覚えておいてください: [SDK 建築パターン](concepts/sdk-architecture-pattern.md)は、SDK全体をロック解除するための鍵です。 最初に読んでください!

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: video-sdk/web
description: "Zoom Video SDK for Web - JavaScript/TypeScript integration for browser-based video sessions, real-time communication, screen sharing, recording, and live transcription"
user-invocable: false
triggers:
  - "video sdk web"
  - "custom video web"
  - "attachvideo"
  - "peer-video-state-change"
  - "web videosdk"
---

# Zoom Video SDK - Web Development

Expert guidance for developing with the Zoom Video SDK on Web. This SDK enables custom video applications in the browser with real-time video/audio, screen sharing, cloud recording, live streaming, chat, and live transcription.

This skill is for **custom video sessions**, not embedded Zoom meetings.
If the user wants a custom UI for a real Zoom meeting, route to
[../../meeting-sdk/web/component-view/SKILL.md](../../meeting-sdk/web/component-view/SKILL.md).

**Official Documentation**: https://developers.zoom.us/docs/video-sdk/web/
**API Reference**: https://marketplacefront.zoom.us/sdk/custom/web/modules.html
**Sample Repository**: https://github.com/zoom/videosdk-web-sample

## Quick Links

**New to Video SDK? Follow this path:**

1. **[SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)** - Universal 3-step pattern for ANY feature
2. **[Session Join Pattern](examples/session-join-pattern.md)** - Complete working code to join a session
3. **[Video Rendering](examples/video-rendering.md)** - Display video with attachVideo()
4. **[Event Handling](examples/event-handling.md)** - Required events for video/audio

**Reference:**
- **[Singleton Hierarchy](concepts/singleton-hierarchy.md)** - 4-level SDK navigation map
- **[API Reference](references/web-reference.md)** - Methods, events, error codes
- **[SKILL.md](SKILL.md)** - Complete documentation navigation
- **[../../probe-sdk/SKILL.md](../../probe-sdk/SKILL.md)** - Optional browser/device/network readiness diagnostics before join

**Having issues?**
- Video not showing → [Video Rendering](examples/video-rendering.md) (use attachVideo, not renderVideo)
- getMediaStream() returns undefined → Call AFTER join() completes
- Quick diagnostics → [Common Issues](troubleshooting/common-issues.md)

## SDK Overview

The Zoom Video SDK for Web is a JavaScript library that provides:
- **Session Management**: Join/leave video SDK sessions
- **Video/Audio**: Start/stop camera and microphone
- **Screen Sharing**: Share screens or browser tabs
- **Cloud Recording**: Record sessions to Zoom cloud
- **Live Streaming**: Stream to RTMP endpoints
- **Chat**: In-session messaging
- **Command Channel**: Custom command messaging
- **Live Transcription**: Real-time speech-to-text
- **Subsessions**: Breakout room support
- **Whiteboard**: Collaborative whiteboard features
- **Virtual Background**: Blur or custom image backgrounds

## Prerequisites

### System Requirements

- **Modern Browser**: Chrome 80+, Firefox 75+, Safari 14+, Edge 80+
- **Video SDK Credentials**: SDK Key and Secret from [Marketplace](https://marketplace.zoom.us/)
- **JWT Token**: Server-side generated signature

### Browser Feature Requirements

```javascript
// Check browser compatibility before init
const compatibility = ZoomVideo.checkSystemRequirements();
console.log('Audio:', compatibility.audio);
console.log('Video:', compatibility.video);
console.log('Screen:', compatibility.screen);

// Check feature support
const features = ZoomVideo.checkFeatureRequirements();
console.log('Supported:', features.supportFeatures);
console.log('Unsupported:', features.unSupportFeatures);
```

### Optional Pre-Join Diagnostics (Recommended for Reliability)

Use Probe SDK as a readiness gate before `client.join(...)` when you need to reduce failed starts:

1. Run diagnostics with [../../probe-sdk/SKILL.md](../../probe-sdk/SKILL.md).
2. Evaluate policy (`allow`, `warn`, `block`).
3. Start Video SDK join only when policy allows.

Cross-skill flow: [../../general/use-cases/probe-sdk-preflight-readiness-gate.md](../../general/use-cases/probe-sdk-preflight-readiness-gate.md)

## Installation

### NPM (Recommended)

```bash
npm install @zoom/videosdk
```

```javascript
import ZoomVideo from '@zoom/videosdk';
```

### CDN (Fallback Strategy Recommended)

> **Note**: Some networks/ad blockers can block `source.zoom.us`. If you see flaky loads, first try allowlisting the domain in your environment. If needed, consider a fallback (mirror/self-host) only if it's permitted for your use case and you can keep versions in sync.

```bash
# Download SDK locally
curl "https://source.zoom.us/videosdk/zoom-video-2.3.12.min.js" -o public/js/zoom-video-sdk.min.js
```

```html
<!-- Use local copy instead of CDN -->
<script src="js/zoom-video-sdk.min.js"></script>
```

```javascript
// CDN exports as WebVideoSDK, NOT ZoomVideo
const ZoomVideo = WebVideoSDK.default;
```

## Quick Start

```javascript
import ZoomVideo from '@zoom/videosdk';

// 1. Create client (singleton - returns same instance)
const client = ZoomVideo.createClient();

// 2. Initialize SDK
await client.init('en-US', 'Global', { patchJsMedia: true });

// 3. Join session
await client.join(topic, signature, userName, password);

// 4. CRITICAL: Get stream AFTER join
const stream = client.getMediaStream();

// 5. Start media
await stream.startVideo();
await stream.startAudio();

// 6. Attach video to DOM
const videoElement = await stream.attachVideo(userId, VideoQuality.Video_360P);
document.getElementById('video-container').appendChild(videoElement);
```

## SDK Lifecycle (CRITICAL ORDER)

The SDK has a strict lifecycle. Violating it causes **silent failures**.

```
1. Create client:     client = ZoomVideo.createClient()
2. Initialize:        await client.init('en-US', 'Global', options)
3. Join session:      await client.join(topic, signature, userName, password)
4. Get stream:        stream = client.getMediaStream()  ← ONLY AFTER JOIN
5. Start media:       await stream.startVideo() / await stream.startAudio()
```

**Common Mistake:**

```javascript
// WRONG: Getting stream before joining
const stream = client.getMediaStream();  // Returns undefined!
await client.join(...);

// CORRECT: Get stream after joining
await client.join(...);
const stream = client.getMediaStream();  // Works!
```

## Critical Gotchas and Best Practices

### getMediaStream() ONLY Works After join()

The #1 issue that causes video/audio to fail:

```javascript
// WRONG
const stream = client.getMediaStream();  // undefined!
await client.join(...);

// CORRECT
await client.join(...);
const stream = client.getMediaStream();  // Works
```

### Use attachVideo() NOT renderVideo()

`renderVideo()` is **deprecated**. Use `attachVideo()` which returns a VideoPlayer element:

```javascript
import { VideoQuality } from '@zoom/videosdk';

// CORRECT: attachVideo returns element to append
const videoElement = await stream.attachVideo(userId, VideoQuality.Video_360P);
document.getElementById('video-container').appendChild(videoElement);

// WRONG: renderVideo is deprecated
await stream.renderVideo(canvas, userId, ...);  // Don't use!
```

### Video Rendering is Event-Driven (CRITICAL)

You MUST listen for events to properly render participant videos:

```javascript
// When another participant's video state changes
client.on('peer-video-state-change', async (payload) => {
  const { action, userId } = payload;
  
  if (action === 'Start') {
    // Participant turned on video - attach it
    const element = await stream.attachVideo(userId, VideoQuality.Video_360P);
    container.appendChild(element);
  } else if (action === 'Stop') {
    // Participant turned off video - detach it
    await stream.detachVideo(userId);
  }
});

// When participants join/leave
client.on('user-added', (payload) => {
  // New participant joined - check if their video is on
  const users = client.getAllUser();
  // Render videos for users with bVideoOn === true
});

client.on('user-removed', (payload) => {
  // Participant left - clean up their video element
  stream.detachVideo(payload[0].userId);
});
```

### Peer Video on Mid-Session Join

**Existing participants' videos won't auto-render when you join mid-session.**

```javascript
// After joining, render existing participants' videos
const renderExistingVideos = async () => {
  await new Promise(resolve => setTimeout(resolve, 500));
  
  const users = client.getAllUser();
  const currentUserId = client.getCurrentUserInfo().userId;
  
  for (const user of users) {
    if (user.bVideoOn && user.userId !== currentUserId) {
      const element = await stream.attachVideo(user.userId, VideoQuality.Video_360P);
      document.getElementById(`video-${user.userId}`).appendChild(element);
    }
  }
};
```

### CDN Race Condition with ES Modules

When using `<script type="module">` with CDN, the SDK may not be loaded yet:

```javascript
function waitForSDK(timeout = 10000) {
  return new Promise((resolve, reject) => {
    if (typeof WebVideoSDK !== 'undefined') {
      resolve();
      return;
    }
    const start = Date.now();
    const check = setInterval(() => {
      if (typeof WebVideoSDK !== 'undefined') {
        clearInterval(check);
        resolve();
      } else if (Date.now() - start > timeout) {
        clearInterval(check);
        reject(new Error('SDK failed to load'));
      }
    }, 100);
  });
}

await waitForSDK();
const ZoomVideo = WebVideoSDK.default;
```

### SharedArrayBuffer for HD Video

For optimal performance and HD video, configure these headers on your server:

```
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Embedder-Policy: require-corp
```

**Note:** As of v1.11.2, SharedArrayBuffer is elective (not strictly required).

### Check HD Capability Before Enabling

```javascript
const stream = client.getMediaStream();

// Check if 720p is supported
const hdSupported = stream.isSupportHDVideo();

// Get maximum video quality
const maxQuality = stream.getVideoMaxQuality();
// 0=90P, 1=180P, 2=360P, 3=720P, 4=1080P

// Start video with HD
if (hdSupported) {
  await stream.startVideo({ hd: true });
}
```

### Screen Share Rendering Mode Check

```javascript
const stream = client.getMediaStream();

// Check which element type to use
if (stream.isStartShareScreenWithVideoElement()) {
  // Use video element
  const video = document.getElementById('share-video');
  await stream.startShareScreen(video as unknown as HTMLCanvasElement);
} else {
  // Use canvas element
  const canvas = document.getElementById('share-canvas');
  await stream.startShareScreen(canvas);
}
```

## Key Features

### Video Quality Enum

```javascript
import { VideoQuality } from '@zoom/videosdk';

VideoQuality.Video_90P   // 0
VideoQuality.Video_180P  // 1
VideoQuality.Video_360P  // 2 (recommended for most cases)
VideoQuality.Video_720P  // 3
VideoQuality.Video_1080P // 4
```

### Virtual Backgrounds

```javascript
const stream = client.getMediaStream();

// Always check support first
if (stream.isSupportVirtualBackground()) {
  // Blur background
  await stream.updateVirtualBackgroundImage('blur');
  
  // Custom image background
  await stream.updateVirtualBackgroundImage('https://example.com/bg.jpg');
  
  // Remove virtual background
  await stream.updateVirtualBackgroundImage(undefined);
}
```

### Video Processor (Custom Effects)

The `VideoProcessor` class allows you to intercept and modify video frames:

```javascript
// video-processor-worker.js
class MyVideoProcessor extends VideoProcessor {
  processFrame(input, output) {
    const ctx = output.getContext('2d');
    ctx.drawImage(input, 0, 0);
    
    // Add overlay
    ctx.fillStyle = 'white';
    ctx.font = '24px Arial';
    ctx.fillText('Live', 20, 40);
    
    return true;
  }
}
```

### WebRTC Mode

Enable WebRTC mode for direct peer-to-peer streaming with HD video support:

```javascript
await client.init('en-US', 'Global', {
  patchJsMedia: true,
  webrtc: true  // Enable WebRTC mode
});
```

## Feature Clients

Access specialized clients from the VideoClient:

| Client | Access Method | Purpose |
|--------|---------------|---------|
| **Stream** | `client.getMediaStream()` | Video, audio, screen share, devices |
| **Chat** | `client.getChatClient()` | Send/receive messages |
| **Command** | `client.getCommandClient()` | Custom commands (reactions, etc.) |
| **Recording** | `client.getRecordingClient()` | Cloud recording control |
| **Transcription** | `client.getLiveTranscriptionClient()` | Live captions |
| **LiveStream** | `client.getLiveStreamClient()` | RTMP streaming |
| **Subsession** | `client.getSubsessionClient()` | Breakout rooms |
| **Whiteboard** | `client.getWhiteboardClient()` | Collaborative whiteboard |

## Common Tasks

### Start/Stop Video

```javascript
await stream.startVideo();
await stream.stopVideo();
```

### Start/Stop Audio

```javascript
await stream.startAudio();
await stream.muteAudio();
await stream.unmuteAudio();
await stream.stopAudio();
```

### Switch Devices

```javascript
// Get available devices
const cameras = stream.getCameraList();
const mics = stream.getMicList();
const speakers = stream.getSpeakerList();

// Switch devices
await stream.switchCamera(cameraId);
await stream.switchMicrophone(micId);
await stream.switchSpeaker(speakerId);
```

### Screen Sharing

```javascript
// Start sharing
await stream.startShareScreen(canvas);

// Stop sharing
await stream.stopShareScreen();

// Receive share
client.on('active-share-change', async (payload) => {
  if (payload.state === 'Active') {
    await stream.startShareView(canvas, payload.userId);
  } else {
    await stream.stopShareView();
  }
});
```

### Chat

```javascript
const chatClient = client.getChatClient();

// Send to everyone
await chatClient.send('Hello, everyone!');

// Send to specific user
await chatClient.sendToUser(userId, 'Private message');

// Receive messages
client.on('chat-on-message', (payload) => {
  console.log(`${payload.sender.name}: ${payload.message}`);
});
```

### Recording (Host Only)

```javascript
const recordingClient = client.getRecordingClient();

await recordingClient.startCloudRecording();
await recordingClient.stopCloudRecording();

client.on('recording-change', (payload) => {
  console.log('Recording status:', payload.state);
});
```

### Leave/End Session

```javascript
// Leave session (others stay)
await client.leave();

// End session for ALL participants (host only)
await client.leave(true);
```

## Error Handling

### Common Join Errors

| Error | Cause | Solution |
|-------|-------|----------|
| `Invalid signature` | JWT expired or malformed | Generate new signature |
| `Session does not exist` | Host hasn't started yet | Show "waiting" message, retry |
| `Permission denied` | User denied camera/mic | Request permission again |

### Example Error Handler

```javascript
try {
  await client.join(topic, signature, userName, password);
} catch (error) {
  if (error.reason?.includes('signature')) {
    // Regenerate signature and retry
  } else if (error.reason?.includes('Session')) {
    // Show "Waiting for host..." and poll
  } else if (error.reason?.includes('Permission')) {
    // Guide user to enable permissions
  }
  console.error('Join failed:', error);
}
```

## Browser Compatibility

| Feature | Chrome | Firefox | Safari | Edge |
|---------|--------|---------|--------|------|
| Video | 80+ | 75+ | 14+ | 80+ |
| Audio | 80+ | 75+ | 14+ | 80+ |
| Screen Share | 80+ | 75+ | 15+ | 80+ |
| Virtual BG | 80+ | 90+ | - | 80+ |

**Safari Notes:**
- Virtual background not supported
- Screen sharing requires macOS 15+

## CORS Errors (Telemetry)

**CORS errors to `log-external-gateway.zoom.us` are harmless.**

These are caused by COOP/COEP headers blocking telemetry requests. They don't affect SDK functionality.

## Complete Documentation Library

### Core Concepts
- **[SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)** - Universal 3-step pattern for ANY feature
- **[Singleton Hierarchy](concepts/singleton-hierarchy.md)** - 4-level navigation guide

### Complete Examples
- **[Session Join Pattern](examples/session-join-pattern.md)** - JWT auth + session join with full code
- **[Video Rendering](examples/video-rendering.md)** - attachVideo() patterns
- **[Screen Share](examples/screen-share.md)** - Send and receive screen shares
- **[Event Handling](examples/event-handling.md)** - Required events
- **[Chat](examples/chat.md)** - In-session messaging
- **[Recording](examples/recording.md)** - Cloud recording control
- **[Transcription](examples/transcription.md)** - Live captions

### Framework Integrations
- **[React Hooks](examples/react-hooks.md)** - Official @zoom/videosdk-react library
- **[Framework Integrations](examples/framework-integrations.md)** - Next.js, Vue/Nuxt patterns

### Troubleshooting
- **[Common Issues](troubleshooting/common-issues.md)** - Quick diagnostics & error codes

### References
- **[API Reference](references/web-reference.md)** - Complete method signatures
- **[Events Reference](references/events-reference.md)** - All event types
- **[SKILL.md](SKILL.md)** - Complete navigation guide

## Official Sample Repositories

| Type | Repository |
|------|------------|
| Web Sample | [videosdk-web-sample](https://github.com/zoom/videosdk-web-sample) |
| React SDK | [videosdk-react](https://github.com/zoom/videosdk-react) |
| Next.js | [videosdk-nextjs-quickstart](https://github.com/zoom/videosdk-nextjs-quickstart) |
| Vue/Nuxt | [videosdk-vue-nuxt-quickstart](https://github.com/zoom/videosdk-vue-nuxt-quickstart) |
| Auth Endpoint | [videosdk-auth-endpoint-sample](https://github.com/zoom/videosdk-auth-endpoint-sample) |
| UI Toolkit | [videosdk-zoom-ui-toolkit-react-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-react-sample) |

## Resources

- **Official Docs**: https://developers.zoom.us/docs/video-sdk/web/
- **API Reference**: https://marketplacefront.zoom.us/sdk/custom/web/modules.html
- **Dev Forum**: https://devforum.zoom.us/
- **GitHub Samples**: https://github.com/zoom/videosdk-web-sample

---

**Need help?** Start with [SKILL.md](SKILL.md) for complete navigation.


## Merged from video-sdk/web/SKILL.md

# Zoom Video SDK Web - Complete Documentation Index

## Quick Start Path

**If you're new to the SDK, follow this order:**

1. **Read the architecture pattern** → [concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md)
   - Universal formula: Create Client → Init → Join → Get Stream → Use
   - Once you understand this, you can implement any feature

2. **Implement session join** → [examples/session-join-pattern.md](examples/session-join-pattern.md)
   - Complete working JWT + session join code

3. **Listen to events** → [examples/event-handling.md](examples/event-handling.md)
   - **CRITICAL**: The SDK is event-driven, you must listen for events

4. **Implement video** → [examples/video-rendering.md](examples/video-rendering.md)
   - Use attachVideo(), NOT renderVideo()

5. **Troubleshoot any issues** → [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
   - Quick diagnostic checklist
   - Error code tables

---

## Documentation Structure

```
video-sdk/web/
├── SKILL.md                           # Main skill overview
├── SKILL.md                           # This file - navigation guide
│
├── concepts/                          # Core architectural patterns
│   ├── sdk-architecture-pattern.md   # Universal formula for ANY feature
│   └── singleton-hierarchy.md        # 4-level navigation guide
│
├── examples/                          # Complete working code
│   ├── session-join-pattern.md       # JWT auth + session join
│   ├── video-rendering.md            # attachVideo() patterns
│   ├── screen-share.md               # Send and receive screen shares
│   ├── event-handling.md             # Required events
│   ├── chat.md                       # Chat implementation
│   ├── command-channel.md            # Command channel messaging
│   ├── recording.md                  # Cloud recording control
│   ├── transcription.md              # Live transcription/captions
│   ├── react-hooks.md                # Official @zoom/videosdk-react library
│   └── framework-integrations.md     # Next.js, Vue/Nuxt, ZFG patterns
│
├── troubleshooting/                   # Problem solving guides
│   └── common-issues.md              # Quick diagnostic workflow
│
└── references/                        # Reference documentation
    ├── web-reference.md              # API hierarchy, methods, error codes
    └── events-reference.md           # All event types
```

---

## By Use Case

### I want to build a video app
1. [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - Understand the pattern
2. [Session Join Pattern](examples/session-join-pattern.md) - Join sessions
3. [Video Rendering](examples/video-rendering.md) - Display video
4. [Event Handling](examples/event-handling.md) - Listen for video events

### I'm getting runtime errors
1. [Common Issues](troubleshooting/common-issues.md) - Error code tables
2. "getMediaStream() is undefined" → Call AFTER join() completes

### I want to receive screen shares
1. [Screen Share](examples/screen-share.md) - startShareView() patterns
2. [Event Handling](examples/event-handling.md) - active-share-change event

### I want to send screen shares
1. [Screen Share](examples/screen-share.md) - startShareScreen() patterns
2. Check isStartShareScreenWithVideoElement() for element type

### I want to use chat
1. [Chat](examples/chat.md) - Send/receive messages
2. getChatClient() for ChatClient access

### I want to record sessions
1. [Recording](examples/recording.md) - Cloud recording (host only)
2. getRecordingClient() for RecordingClient access

### I want to use live transcription
1. [Transcription](examples/transcription.md) - Enable live captions
2. getLiveTranscriptionClient() for LiveTranscriptionClient access

### I want to use command channel
1. [Command Channel](examples/command-channel.md) - Custom signaling between participants
2. Must call getCommandClient() AFTER join()

### I want to implement a specific feature
1. [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) - **START HERE!**
2. [Singleton Hierarchy](concepts/singleton-hierarchy.md) - Navigate to the feature
3. [API Reference](references/web-reference.md) - Method signatures

### I'm using React
1. [React Hooks](examples/react-hooks.md) - Official @zoom/videosdk-react library
2. Provides hooks: useSession, useSessionUsers, useVideoState, useAudioState
3. Pre-built components: VideoPlayerComponent, ScreenSharePlayerComponent

### I'm using Next.js or Vue/Nuxt
1. [Framework Integrations](examples/framework-integrations.md) - SSR considerations
2. Server-side JWT generation patterns
3. Client-side only SDK usage

---

## Most Critical Documents

### 1. SDK Architecture Pattern (MASTER DOCUMENT)
**[concepts/sdk-architecture-pattern.md](concepts/sdk-architecture-pattern.md)**

The universal 5-step pattern:
1. Create client
2. Initialize SDK
3. Join session
4. Get stream
5. Use features + listen to events

### 2. Common Issues (MOST COMMON PROBLEMS)
**[troubleshooting/common-issues.md](troubleshooting/common-issues.md)**

Common issues:
- getMediaStream() returns undefined
- Video not displaying
- renderVideo() deprecated

### 3. Singleton Hierarchy (NAVIGATION MAP)
**[concepts/singleton-hierarchy.md](concepts/singleton-hierarchy.md)**

4-level deep navigation showing how to reach every feature.

---

## Key Learnings

### Critical Discoveries:

1. **getMediaStream() ONLY works after join()**
   - The stream object is not available until session is joined
   - See: [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)

2. **Use attachVideo() NOT renderVideo()**
   - renderVideo() is deprecated
   - attachVideo() returns a VideoPlayer element to append to DOM
   - See: [Video Rendering](examples/video-rendering.md)

3. **The SDK is Event-Driven**
   - You MUST listen for events to render participant videos
   - key events: peer-video-state-change, user-added, user-removed
   - See: [Event Handling](examples/event-handling.md)

4. **Peer Videos on Mid-Session Join**
   - Existing participants' videos won't auto-render
   - Must manually iterate getAllUser() and attachVideo()
   - See: [Video Rendering](examples/video-rendering.md)

5. **CDN vs NPM**
   - CDN exports as `WebVideoSDK.default`, not `ZoomVideo`
   - Some networks/ad blockers may block `source.zoom.us` - allowlist or use a permitted fallback strategy
   - See: [Session Join Pattern](examples/session-join-pattern.md)

6. **SharedArrayBuffer for HD**
   - Required for 720p/1080p video
   - Need COOP/COEP headers on server
   - Check with `stream.isSupportHDVideo()`

7. **Screen Share Element Type**
   - Check `isStartShareScreenWithVideoElement()` for correct element type
   - See: [Screen Share](examples/screen-share.md)

8. **Command Channel Setup Order**
   - Must call getCommandClient() AFTER client.join()
   - Register listeners AFTER join, not before
   - Web uses getCommandClient() not getCmdChannel()
   - See: [Command Channel](examples/command-channel.md)

9. **Command Channel is Session-Scoped**
   - Does NOT span across different sessions
   - Both sender and receiver must be in the same session

---

## Quick Reference

### "getMediaStream() returns undefined"
→ Call AFTER join() completes

### "Video not showing"
→ [Video Rendering](examples/video-rendering.md) - Use attachVideo(), check events

### "renderVideo() doesn't work"
→ [Video Rendering](examples/video-rendering.md) - Use attachVideo() instead

### "How do I implement [feature]?"
→ [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md)

### "How do I navigate to [client]?"
→ [Singleton Hierarchy](concepts/singleton-hierarchy.md)

### "What error code means what?"
→ [Common Issues](troubleshooting/common-issues.md)

---

## Document Version

Based on **Zoom Video SDK for Web v2.3.x**

---

**Happy coding!**

Remember: The [SDK Architecture Pattern](concepts/sdk-architecture-pattern.md) is your key to unlocking the entire SDK. Read it first!

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
