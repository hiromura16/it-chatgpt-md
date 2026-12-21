# リアルタイムメディアストリーム

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rtms/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rtms/SKILL.md`

## 定義情報

- 登録名　`zoom-rtms`
- 用途　ZoomRTMSのリファレンススキル。リアルタイムのオーディオ、ビデオ、チャット、トランスクリプト、画面共有、またはコンタクトセンターボイスストリームを処理するときに、ライブメディアワークフローにルーティングした後に使用します。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「リアルタイムメディア」
  - タイトル
  - 「ライブオーディオストリーム」
  - 「ライブビデオストリーム」
  - 「演算」
  - 「音声を描画」
  - 「動画を描画」
  - 「websocketメディア」
  - 「生きているトランスクリプト」
  - 「ストリーミングオーディオ」
  - 「動画をストリーミングする」
  - 「ボットメディアのミーティング」
  - 「コンタクトセンターボイスメディア」
  - 「参加動画」
  - 「参加者ビデオオフ」
  - 「シングル・個人映像ストリーム」


# Zoomリアルタイムメディアストリーム(RTMS)

ライブZoomメディアパイプラインの背景参照。 優先 `build-zoom-bot` まず、ストリームタイプ、機能、RTMS 固有の実装制約のこのスキルを使用します。

# Zoomリアルタイムメディアストリーム(RTMS)

Zoom会議、ウェビナー、ビデオSDKセッション、Zoomコンタクトセンターボイスからライブ音声、ビデオ、トランスクリプト、チャット、画面共有データにアクセスするためのエキスパートガイド。 RTMSはWebSocketベースのプロトコルを使用してオープン標準を使用し、ミーティングボットがメディアプレーをキャプチャする必要はありません。

## この最初の(気候)を読む

RTMS は主に **バックエンドメディアの摂取サービス** .

- バックエンドがライブメディアを受け取り、処理します。 **音声、ビデオ、画面共有、チャット、トランスクリプト** .
- RTMS は、フロントエンドの UI SDK ではなく、
- 処理は **event-triggered** : RTMS の起動時に、ストリーム処理が開始される前に、バックエンドが待ちます。

任意建築(共通):

- クライアントのUI/コントロール用の**ZoomアプリSDK**フロントエンドを追加します。
- バックエンド RTMS を出力してフロントエンドへ **WebSocket** (またはSSE、gRPC、キューワーカーなど)

プレゼンテーション+ユーザーインタラクションのフロントエンドフレームワーク/Zoomアプリを、メディア/データプレーンにRTMSを利用します。

**公式ドキュメント**: https://developers.zoom.us/docs/rtms/
**SDKリファレンス(JS)**: https://zoom.github.io/rtms/js/
**SDKリファレンス(Python)**: https://zoom.github.io/rtms/py/
**サンプルリポジトリ**: https://github.com/zoom/rtms-samples

## クイックリンク

**RTMS に新しい? このパスに従ってください:**

1. [接続アーキテクチャ](concepts/connection-architecture.md) - 二相Webソケットの設計
2. [SDK クイックスタート](examples/sdk-quickstart.md) - メディアを受信するための最速の方法(推奨)
3. [マニュアルWebSocket](examples/manual-websocket.md) - SDKなしでフルプロトコル制御
4. [メディアタイプ](references/media-types.md) - 音声、ビデオ、トランスクリプト、チャット、画面共有

**完全な実施:**
- [RTMSボット](examples/rtms-bot.md) - エンドツーエンドのボット実装ガイド

**参照:**
- [ライフサイクルフロー](concepts/lifecycle-flow.md) - 完全なwebhook-to-streamingの流れ
- [データ型](references/data-types.md) - すべての列と定数
- [ウェビオック](references/webhooks.md) - イベントのサブスクリプションの詳細
- [環境変数](references/environment-variables.md) - クレデンシャルモードとランタイムノブ
- [クイックスタートノート](references/quickstart.md) - 二次クイックスタートガイド
- **統合インデックス** - このファイルで下のセクションを参照してください。

**問題がありますか?**
- 接続が失敗する→ [よくある問題](troubleshooting/common-issues.md)
- 重複接続-> [ウェビオ・ゴッチャ](troubleshooting/common-issues.md)
- 音声/ビデオなし-> [メディア構成](references/media-types.md)
- プレッションライトチェックで開始 → [5分ランブック](RUNBOOK.md)

## 対応製品

| 産品展示 | Webhookイベント | ペイロードID | アプリの種類 |
|---------|--------------|------------|----------|
| **会議** | `meeting.rtms_started` / `meeting.rtms_stopped` | `meeting_uuid` | 一般的なアプリ |
| **ウェビナー** | `webinar.rtms_started` / `webinar.rtms_stopped` | `meeting_uuid` (正解!) | 一般的なアプリ |
| **映像SDK** | `session.rtms_started` / `session.rtms_stopped` | `session_id` | ビデオSDKアプリ |
| **Zoomコンタクトセンター音声** | 特異的なRTMS/ZCC音声イベント | 製品固有のストリーム/セッション識別子 | コンタクトセンター/公認RTMS統合 |

接続すると、コアのシグナル伝達/メディアソケットモデルは製品間で共有されます。会議、ウェビナー、ビデオSDKセッションは、使い慣れたスタート/ストップWebhookを使用します。Zoomコンタクトセンターボイスは、独自のRTMS / ZCCボイスイベントファミリを追加し、製品固有のイベントペイロードと同じトランスポートモデルとして扱われるべきです。

## RTMS の概要

RTMS は、Zoom ミーティング、ウェビナー、ビデオ SDK セッションからライブ メディアにアクセスできるデータパイプラインです。 **参加者ボットなしで** . 自動化されたクライアントがミーティングに参加している代わりに、RTMS を使用して、Zoomのインフラストラクチャから直接メディアデータを収集します。

### RTMS が提供するもの

| メディアタイプ | 形式 | 利用例 |
|------------|--------|-----------|
| **オーディオ** | PCM (L16), G.711, G.722, Opus | トランスクリプション、音声分析、録音 |
| **映像ビデオ** | H.264, JPG, PNG | 録音、AIの視野、サムネイル、アクティブな参加者の選択 |
| **スクリーンシェア** | H.264, JPG, PNG | コンテンツキャプチャ、スライド抽出 |
| **トランスクリプト** | JSON テキスト | 会議のメモ、検索、コンプライアンス |
| **チャット** | JSON テキスト | 郵送・発送分析 |

### 2026年3月 プロトコル変更

- **Zoomコンタクトセンター音声サポート** : RTMS はコンタクトセンター音声とトランスクリプトのシナリオをカバーしました。
- **トランスクリプト言語識別制御** : トランスクリプトメディアハンドシェイクは、現在サポートしている `src_language` と `enable_lid` . デフォルトの動作が LID を有効にします。 `enable_lid: false` を設定して、固定言語を強制的にします。
- **シングル個々のビデオストリームサブスクリプション** : RTMS は、 `data_opt` が [`VIDEO_SINGLE_INDIVIDUAL_STREAM` に設定されたときに、1 つの参加者のカメラフィードを 1 つずつストリーミングできるようになりました。
- **誠実なクライアント・イニシアチブ・シャットダウン** : バックエンドは、シグナル伝達ソケットの上に `STREAM_CLOSE_REQ` を送信し、[`STREAM_CLOSE_RESP`待ちます。
- **媒体の保留許容増加** : メディアソケットは、現在、タイムアウトを維持 **65秒** , ない 35.

### 2つのアプローチ

| アプローチ | 最もよいのための | 複雑さ |
|----------|----------|------------|
| **SDK** (`@zoom/rtms`) | ほとんどのユースケース | 低 - WebSocket の複雑性を扱います |
| **マニュアルWebSocket** | カスタムプロトコル、その他の言語 | 高完全プロトコル実装 |

## 前提条件

- **Node.js 20.3.0+ ノード**(推奨) JavaScript SDK 用 (24LTS)
- **Python 3.10+ の** Python SDK の
- Zoom全般アプリ(会議/ウェビナー用)、またはRTMS機能を搭載したビデオSDKアプリ(ビデオSDK用)
- RTMS イベントのWebhookエンドポイント
- WebSocketストリームを受信するサーバー

> **RTMSアクセスが必要ですか?** ご使用の場合、RTMS へのアクセスをリクエストする [Zoom開発者フォーラム](https://devforum.zoom.us/) に投稿します。

## クイックスタート(SDK - 推奨)

``````text
import rtms from "@zoom/rtms";

// 製品のRTMSの開始/停止イベント
const RTMS_EVENTS = ["meeting.rtms_started", "webinar.rtms_started", "session.rtms_started"];

// ハンドル webhook イベント
rtms.onWebhookEvent(({ event, payload }) => {
  if (!RTMS_EVENTS.includes(event)) return;

  const client = new rtms.Client();

  client.onAudioData((data, timestamp, metadata) => {
    console.log(`Audio from ${metadata.userName}: ${data.length} bytes`);
  });

  client.onTranscriptData((data, timestamp, metadata) => {
    const text = data.toString('utf8');
    console.log(`${metadata.userName}: ${text}`);
  });

  client.onJoinConfirm((reason) => {
    console.log(`Joined session: ${reason}`);
  });

  // SDK は、WebSocket のすべての接続を自動的に処理します。
  // 両方を受け入れます meeting_uuid と session_id 透明
  client.join(payload);
});
``````

## クイックスタート(マニュアルWebSocket)

完全な制御または非SDK言語の場合、二相WebSocketプロトコルを実行します。

``````text
const WebSocket = require('ws');
const crypto = require('crypto');

const RTMS_EVENTS = ['meeting.rtms_started', 'webinar.rtms_started', 'session.rtms_started'];

// 1. 署名を生成
// ミーティング/ウェビナー:meeting_uuidを使用します。ビデオSDKの場合:session_idを使用します。
function generateSignature(clientId, idValue, streamId, clientSecret) {
  const message = `${clientId},${idValue},${streamId}`;
  return crypto.createHmac('sha256', clientSecret).update(message).digest('hex');
}

// 2. ハンドル webhook
app.post('/webhook', (req, res) => {
  res.status(200).send();  // 臨床:すぐに答えて下さい!
  
  const { event, payload } = req.body;
  if (RTMS_EVENTS.includes(event)) {
    connectToRTMS(payload);
  }
});

// 3. シグナル伝達WebSocketに接続する
function connectToRTMS(payload) {
  const { server_urls, rtms_stream_id } = payload;
  // meeting_uuid 会議/ウェビナー向け, session_id ビデオSDK用
  const idValue = payload.meeting_uuid || payload.session_id;
  const signature = generateSignature(CLIENT_ID, idValue, rtms_stream_id, CLIENT_SECRET);
  
  const signalingWs = new WebSocket(server_urls);
  
  signalingWs.on('open', () => {
    signalingWs.send(JSON.stringify({
      msg_type: 1,  // ハンドシェイクリクエスト
      protocol_version: 1,
      meeting_uuid: idValue,
      rtms_stream_id,
      signature,
      media_type: 9  // オーディオ(1) | トランスクリプト(8)
    }));
  });
  
  // ... 応答を処理する、メディアWebSocketに接続
}
``````

**おすすめ** : [マニュアルWebソケットガイド](examples/manual-websocket.md) 完全な実装のため。

## メディアタイプ ビットマスク

型をビット単位で結合して下さい:

| 種類 | バリュー | 説明 |
|------|-------|-------------|
| オーディオ | 1 | PCMのオーディオサンプル |
| 映像ビデオ | 2 | H.264/JPGのビデオ フレーム |
| スクリーンシェア | 4 | **映像から分離!** |
| トランスクリプト | 8 | リアルタイムのスピーチ-テキスト |
| チャット | 16 | チャットメッセージの受信 |
| 全て すべて | 32 | すべてのメディアタイプ |

**例** : 音声+トランスクリプト = `1 | 8` = `9`

## 重要なゴッチャ

| 問題 | 解決方法 |
|-------|----------|
| **接続が1つだけ許可される** | 既存のコネクションが蹴り出します。アクティブなセッションを追跡しましょう! |
| **すぐに200応答** | Webhook遅延の場合、重複接続を作成するZoom解除 |
| **ハートビート必須** | 対応する msg_type 12 と msg_type 13, または接続の金型 |
| **再接続は、あなたの仕事です** | RTMS は自動再接続しません。メディアの継続的許容範囲が現在について **65s** ; 信号の残余 **60s** |
| **トランスクリプト言語のドリフト** | 固定言語の転写を自動言語切替ではなく、必要に応じて`src_language`+`enable_lid: false`を使用してください。 |
| **シングル参加者のビデオのみ** | `VIDEO_SINGLE_INDIVIDUAL_STREAM` 参加者は1名ずつサポートします。新規 `VIDEO_SUBSCRIPTION_REQ` 前の選択を上回ります |
| **グレースフルクローズは今、明示的です** | バックエンドがストリームをクリーンに終了したいときに`STREAM_CLOSE_REQ` / `STREAM_CLOSE_RESP`を使用します |

## 環境変数

### SDK環境変数

``````text
# 必須 - 認証
ZM_RTMS_CLIENT=your_client_id          # OAuthクライアントIDをZoom
ZM_RTMS_SECRET=your_client_secret      # OAuthクライアントシークレットのZoom

# オプション - Webhook サーバー
ZM_RTMS_PORT=8080                      # デフォルト: 8080
ZM_RTMS_PATH=/webhook                  # デフォルト:/

# 任意 - ログ
ZM_RTMS_LOG_LEVEL=info                 # error, warn, info, debug, trace
ZM_RTMS_LOG_FORMAT=progressive         # 進行またはjson
ZM_RTMS_LOG_ENABLED=true
``````

### 手動実装変数

``````text
ZOOM_CLIENT_ID=your_client_id
ZOOM_CLIENT_SECRET=your_client_secret
ZOOM_SECRET_TOKEN=your_webhook_token   # Webhook 検証のため
``````

## Zoomアプリのセットアップ

### 会議やウェビナー(一般アプリ)

1. [マーケットプレイス.zoom.us](https://marketplace.zoom.us)に移動します。 > 開発 -> アプリの構築
2. 選択する **一般的なアプリ** -> **ユーザー管理**
3. 機能 -> アクセス -> **イベントのサブスクリプションを有効にする**
4. イベントの追加 -> 「rtms」を検索 → 選択:
   - `meeting.rtms_started`
   - `meeting.rtms_stopped`
   - `webinar.rtms_started`(ウェビナーの使用の場合)
   - `webinar.rtms_stopped`(ウェビナーの使用の場合)
5. スコープ -> スコープの追加 → 「rtms」の検索 → 追加:
   - `meeting:read:meeting_audio`
   - `meeting:read:meeting_video`
   - `meeting:read:meeting_transcript`
   - `meeting:read:meeting_chat`
   - `webinar:read:webinar_audio`(ウェビナーの使用の場合)
   - `webinar:read:webinar_video`(ウェビナーの使用の場合)
   - `webinar:read:webinar_transcript`(ウェビナーの使用の場合)
   - `webinar:read:webinar_chat`(ウェビナーの使用の場合)

### ビデオSDK(ビデオSDKアプリ)

1. [マーケットプレイス.zoom.us](https://marketplace.zoom.us)に移動します。 > 開発 -> アプリの構築
2. 選択する **ビデオSDKアプリ**
3. SDKキーとSDKシークレット(OAuthクライアントID/Secret ではなく)
4. イベントの追加:
   - `session.rtms_started`
   - `session.rtms_stopped`

## サンプルリポジトリ

### 公式サンプル

| リポジトリ | 説明 |
|------------|-------------|
| [rtms-samples](https://github.com/zoom/rtms-samples) | RTMSManager、ボイラープレート、AIサンプル |
| [rtms-quickstart-js](https://github.com/zoom/rtms-quickstart-js) | JavaScript SDK のクイックスタート |
| [rtms-quickstart-py](https://github.com/zoom/rtms-quickstart-py) | Python SDK のクイックスタート |
| [rtms-sdk-cpp](https://github.com/zoom/rtms-sdk-cpp) | C++ SDK の |
| [zoom-rtms](https://github.com/zoom/rtms) | メインSDKリポジトリ |

### AIの統合のサンプル

| 仕様 | 説明 |
|--------|-------------|
| [rtms-meeting-assistant-starter-kit](https://github.com/zoom/rtms-meeting-assistant-starter-kit) | 要約でAI会議アシスタント |
| [arlo-meeting-assistant](https://github.com/zoom/arlo-meeting-assistant) | DBによる生産会議アシスタント |
| [videosdk-rtms-transcribe-audio](https://github.com/zoom/videosdk-rtms-transcribe-audio) | ウィスパーの転写 |

## 完全な文書

### コンセプト
- [接続アーキテクチャ](concepts/connection-architecture.md) - 二相Webソケットの設計
- [ライフサイクルフロー](concepts/lifecycle-flow.md) - ストリーミングフローへのWebhook

### 使用例
- [SDK クイックスタート](examples/sdk-quickstart.md) - @zoom/rtms SDK の使用
- [マニュアルWebSocket](examples/manual-websocket.md) - 生プロトコルの実装
- [RTMSボット](examples/rtms-bot.md) - ボット実装ガイドの完全化
- [AIの統合](examples/ai-integration.md) - 転写と解析パターン

### 参考資料
- [メディアタイプ](references/media-types.md) - 音声、ビデオ、トランスクリプト、チャット、画面共有
- [データ型](references/data-types.md) - すべての列と定数
- [接続方法](references/connection.md) - WebSocketプロトコルの詳細
- [ウェビオック](references/webhooks.md) - イベントのサブスクリプション

### 問題への対処
- [よくある問題](troubleshooting/common-issues.md) - よくある質問とソリューション

## 参考資料

- **公式ドキュメント**: https://developers.zoom.us/docs/rtms/
- **データ型**: https://developers.zoom.us/docs/rtms/data-types/
- **メディアのパラメータ**: https://developers.zoom.us/docs/rtms/media-parameter-definition/
- **開発者フォーラム**: https://devforum.zoom.us/

---

**助けを必要として下さいか。** 統合インデックスセクションで、完全なナビゲーションが始まります。

---

## 統合インデックス

_このセクションは`SKILL.md`から移行されました。_

RTMS は、Zoom ミーティング、ウェビナー、ビデオ SDK セッションからライブ音声、ビデオ、トランスクリプト、チャット、画面共有にリアルタイムでアクセスします。

## 重要な位置決め

RTMS をそのまま処理する **バックエンドサービス** 受信および処理媒体の流れのため。

- バックエンドの役割:ingest audio/video/share/chat/transcript、AI/analytics、persist/forwardデータを実行します。
- バックエンドのトランスポート(WebSocket/SSE/other)から処理されたストリームデータを消費する、Zoom App SDKまたはWebダッシュボード。
- Kickoffモデル: RTMS の起動 Webhook イベントのバックエンド待ち、ストリーム処理を開始します。

フロントエンド専用SDKとしてRTMSをモデル化しないでください。

## クイックスタートパス

**RTMS に新しい場合は、次の注文に従ってください。**

1. **プレッションライトチェックを最初に実行する** -> [RUNBOOK.md](RUNBOOK.md)
2. **建築の見解** -> [concepts/connection-architecture.md](concepts/connection-architecture.md)
   - 対相WebSocket:シグナル伝達+メディア
   - RTMS がボットを使用しない理由

3. **アプローチを選ぶ** -> SDK またはマニュアル
   - SDK(推奨): [examples/sdk-quickstart.md](examples/sdk-quickstart.md)
   - マニュアルWebSocket: [examples/manual-websocket.md](examples/manual-websocket.md)

4. **ライフサイクルを把握** -> [concepts/lifecycle-flow.md](concepts/lifecycle-flow.md)
   - Webhook -> シグナル伝達 -> メディア -> ストリーミング

5. **メディアの種類の設定** -> [references/media-types.md](references/media-types.md)
   - 音声、ビデオ、トランスクリプト、チャット、画面共有

6. **トラブルシュート問題** -> [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
   - 接続の問題、Webhookを複製、データが不足している

---

## ドキュメント構造

``````text
rtms/
├──SKILL.md # 主力の概要
├──SKILL.md # このファイル - ナビゲーションガイド
│
├──コンセプト/ # 建築のコアパターン
│ ├── 接続アーキテクチャーmd # 二相Webソケット設計
│ └── ライフサイクルの流れ。md # Webhook をストリーミングフローへ
│
├──例/ # 完全な作業コード
│ ├── sdk-quickstart.md # @zoom/rtms SDK の利用
│ ├── マニュアル・websocket.md # 生プロトコル実装
│ ├── rtms-bot.md # RTMS ボットの実装を完成
│ └── ai-integration.md # トランスクリプションと解析
│
├──参考文献/ # 参照文書
│ ├── メディアタイプ.md # 音声、ビデオ、トランスクリプト、チャット、シェア
│ ├── データ型.md # 全列と定数
│ ├── connect.md # WebSocket プロトコルの詳細
│ └── webhooks.md # イベント購読
│
└──トラブルシューティング/ # 問題解決ガイド
    └── 共通点のmd # よくある質問とソリューション
``````

---

## 使用事例

### トランスクリプトのミーティングをしたい
1. [SDK クイックスタート](examples/sdk-quickstart.md) - 最速のアプローチ
2. [メディアタイプ](references/media-types.md) - トランスクリプトの設定
3. [AIの統合](examples/ai-integration.md) - ウィスパー、ディープグラム、アセンブリ

### 会議を録画したい
1. [メディアタイプ](references/media-types.md) - 音声+ビデオ構成
2. [SDK クイックスタート](examples/sdk-quickstart.md) - 受信メディア
3. [AIの統合](examples/ai-integration.md) - ギャップに満ちた録音

### AIミーティングアシスタントをビルドしたい
1. [AIの統合](examples/ai-integration.md) - 完全なパターン
2. [SDK クイックスタート](examples/sdk-quickstart.md) - メディアの摂取
3. [ライフサイクルフロー](concepts/lifecycle-flow.md) ・イベントの取扱い

### 完全なRTMSボットをビルドしたい
1. [RTMSボット](examples/rtms-bot.md) - **完全な実装ガイド**
2. [ライフサイクルフロー](concepts/lifecycle-flow.md) - ストリーミングフローへのWebhook
3. [接続アーキテクチャ](concepts/connection-architecture.md) - 2相設計

### 完全なプロトコル制御が必要です
1. [マニュアルWebSocket](examples/manual-websocket.md) - **詳しくはこちら**
2. [接続アーキテクチャ](concepts/connection-architecture.md) - 2相設計
3. [データ型](references/data-types.md) - すべてのメッセージタイプと列
4. [接続方法](references/connection.md) - プロトコルの詳細

### 接続エラーが発生している
1. [よくある問題](troubleshooting/common-issues.md) - 診断チェックリスト
2. [接続アーキテクチャ](concepts/connection-architecture.md) - フローの検証
3. [ウェビオック](references/webhooks.md) - 検証とタイミング

### 建築を理解したい
1. [接続アーキテクチャ](concepts/connection-architecture.md) - 二相Webソケット
2. [ライフサイクルフロー](concepts/lifecycle-flow.md) - 完全なフロー図
3. [データ型](references/data-types.md) - プロトコルの定数

---

## 取扱製品

### Zoom会議の建設
- 標準RTMS設定。Webhookイベント: `meeting.rtms_started` . OAuthで一般的なアプリを使用します。
- まずは[SDK クイックスタート](examples/sdk-quickstart.md)または[マニュアルWebSocket](examples/manual-websocket.md)から始めましょう。

### Zoomウェビナーズのビルド
- 会議と同じですが、webhook イベントは `webinar.rtms_started` です。ペイロードはまだ使用しています `meeting_uuid` (NOT `webinar_uuid` )。
- webinarスコープとイベントサブスクリプションを追加します。[ウェビオック](references/webhooks.md)を参照してください。
- **パーソニスト** ストリームのみが確認されます。 参加者のストリームは個人ではできません。

### ZoomビデオSDKの構築
- Webhookイベント: `session.rtms_started` .ペイロードの使用 `session_id` (ノット) `meeting_uuid` ).
- SDK Key/Secret で **ビデオSDKアプリ** を要求します。(OAuth クライアント ID/Secret ではありません)
- 接続すると、プロトコルは**スタンダード**でミーティングに行われます。
- ペイロードの詳細は[ウェビオック](references/webhooks.md)を参照してください。

---

## 主要文書

### 1. 関係の建築(CRITICAL)
[concepts/connection-architecture.md](concepts/connection-architecture.md)

RTMS は、 **2つの別々のWebSocket接続** を使用します。
- **シグナル伝達WebSocket** : 認証、制御、ハートビート
- **メディアWebSocket** : 実際の audio/video/transcript データ

### 2. SDKとマニュアル(デシジョンポイント)
[examples/sdk-quickstart.md](examples/sdk-quickstart.md) 対 [examples/manual-websocket.md](examples/manual-websocket.md)

| SDK | マニュアル |
|-----|--------|
| WebSocketの複雑さを扱います | 完全なプロトコル制御 |
| 自動再接続 | DIYの再接続 |
| 少ないコード | より多くのコード |
| ほとんどのユースケースに最適 | 習慣の条件のためのベスト |

### 3. 重要なゴッチャ(MOSTのCOMMON ISSUES)
[troubleshooting/common-issues.md](troubleshooting/common-issues.md)

1. **すぐに200応答** - 遅延したWebhook応答は重複を引き起こします
2. **ストリームごとの接続のみ 1** - 既存の接続が蹴る
3. **ハートビート必須** - 継続的または接続の金型に応答する必要があります
4. **アクティブなセッションを追跡する** - 重複の試みを防止

---

## 主要学習

### 重要な発見:

1. **WebSocket の二相設計**
   - 信号:制御平面(手掛、心拍、開始/停止)
   - メディア:データ平面(オーディオ、ビデオ、トランスクリプト、チャット、共有)
   - 参照: [接続アーキテクチャ](concepts/connection-architecture.md)

2. **Webhook 応答タイミング**
   - 200BEFOREの処理を要求する
   - 遅延応答→Zoomレトリー→重複接続
   - 参照: [よくある問題](troubleshooting/common-issues.md)

3. **ハートビートは必須**
   - シグナル伝達:受給 msg_type 12、対応 msg_type 13
   - メディア: 同じパターン
   - 対応失敗=接続が閉じる
   - 参照: [接続方法](references/connection.md)

4. **署名生成**
   - フォーマット: `HMAC-SHA256(clientSecret, "clientId,meetingUuid,streamId")`
   - ビデオSDKの場合、 `session_id` を `meetingUuid` の場所に使用してください。
   - ウェビナーは利用しています。 `meeting_uuid` (未 `webinar_uuid`)
   - シグナル伝達とメディアハンドシェイクの両方に必要な
   - 参照: [マニュアルWebSocket](examples/manual-websocket.md)

5. **メディアタイプはビットマスクです**
   - Audio=1、Video=2、Share=4、Transcript=8、Chat=16、All=32
   - または: Audio+Transcript = 1|8 = 9 と組み合わせる
   - 参照: [メディアタイプ](references/media-types.md)

6. **画面共有は動画から分離**
   - 異なる msg_type (16対15)
   - 異なるメディアフラグ (4対2)
   - 個別に購読する
   - 参照: [メディアタイプ](references/media-types.md)

---

## 早見表

### 「コネクションが失敗する」
-> [よくある問題](troubleshooting/common-issues.md)

### 「重複接続」
-> [Webhookのタイミング](troubleshooting/common-issues.md)

### 「音声・動画データなし」
-> [メディアタイプ](references/media-types.md) - 設定をチェック

### 「手動で実装する方法」
-> [マニュアルWebSocket](examples/manual-websocket.md)

### 「メッセージの種類は存在しているのか」
-> [データ型](references/data-types.md)

### 「AIを一体化する方法」
-> [AIの統合](examples/ai-integration.md)

---

## ドキュメントバージョン

**Zoomレンズ RTMS SDK v1.x** に基づく、および 2026 の公式文書。

---

**ハッピーコーディング!**

覚えておいてください: 最速のパスで[SDK クイックスタート](examples/sdk-quickstart.md)から始めます。または、[マニュアルWebSocket](examples/manual-websocket.md)には、フルコントロールが必要な場合があります。

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-rtms
description: Reference skill for Zoom RTMS. Use after routing to a live-media workflow when processing real-time audio, video, chat, transcripts, screen share, or contact-center voice streams.
user-invocable: false
triggers:
  - "real-time media"
  - "rtms"
  - "live audio stream"
  - "live video stream"
  - "meeting transcription"
  - "raw audio"
  - "raw video"
  - "websocket media"
  - "live transcript"
  - "streaming audio"
  - "streaming video"
  - "meeting bot media"
  - "contact center voice media"
  - "participant video on"
  - "participant video off"
  - "single individual video stream"
---

# Zoom Realtime Media Streams (RTMS)

Background reference for live Zoom media pipelines. Prefer `build-zoom-bot` first, then use this skill for stream types, capabilities, and RTMS-specific implementation constraints.

# Zoom Realtime Media Streams (RTMS)

Expert guidance for accessing live audio, video, transcript, chat, and screen share data from Zoom meetings, webinars, Video SDK sessions, and Zoom Contact Center Voice in real-time. RTMS uses a WebSocket-based protocol with open standards and does not require a meeting bot to capture the media plane.

## Read This First (Critical)

RTMS is primarily a **backend media ingestion service**.

- Your backend receives and processes live media: **audio, video, screen share, chat, transcript**.
- RTMS is not a frontend UI SDK by itself.
- Processing is **event-triggered**: backend waits for RTMS start webhook events before stream handling begins.

Optional architecture (common):

- Add a **Zoom App SDK** frontend for in-client UI/controls.
- Stream backend RTMS outputs to frontend via **WebSocket** (or SSE, gRPC, queue workers, etc.).

Use RTMS for media/data plane, and use frontend frameworks/Zoom Apps for presentation + user interactions.

**Official Documentation**: https://developers.zoom.us/docs/rtms/
**SDK Reference (JS)**: https://zoom.github.io/rtms/js/
**SDK Reference (Python)**: https://zoom.github.io/rtms/py/
**Sample Repository**: https://github.com/zoom/rtms-samples

## Quick Links

**New to RTMS? Follow this path:**

1. **[Connection Architecture](concepts/connection-architecture.md)** - Two-phase WebSocket design
2. **[SDK Quickstart](examples/sdk-quickstart.md)** - Fastest way to receive media (recommended)
3. **[Manual WebSocket](examples/manual-websocket.md)** - Full protocol control without SDK
4. **[Media Types](references/media-types.md)** - Audio, video, transcript, chat, screen share

**Complete Implementation:**
- **[RTMS Bot](examples/rtms-bot.md)** - End-to-end bot implementation guide

**Reference:**
- **[Lifecycle Flow](concepts/lifecycle-flow.md)** - Complete webhook-to-streaming flow
- **[Data Types](references/data-types.md)** - All enums and constants
- **[Webhooks](references/webhooks.md)** - Event subscription details
- **[Environment Variables](references/environment-variables.md)** - credential modes and runtime knobs
- **[Quickstart Notes](references/quickstart.md)** - Secondary quickstart guide
- **Integrated Index** - see the section below in this file

**Having issues?**
- Connection fails -> [Common Issues](troubleshooting/common-issues.md)
- Duplicate connections -> [Webhook Gotchas](troubleshooting/common-issues.md#webhook-response-timing)
- No audio/video -> [Media Configuration](references/media-types.md)
- Start with preflight checks -> [5-Minute Runbook](RUNBOOK.md)

## Supported Products

| Product | Webhook Event | Payload ID | App Type |
|---------|--------------|------------|----------|
| **Meetings** | `meeting.rtms_started` / `meeting.rtms_stopped` | `meeting_uuid` | General App |
| **Webinars** | `webinar.rtms_started` / `webinar.rtms_stopped` | `meeting_uuid` (same!) | General App |
| **Video SDK** | `session.rtms_started` / `session.rtms_stopped` | `session_id` | Video SDK App |
| **Zoom Contact Center Voice** | Product-specific RTMS/ZCC Voice events | Product-specific stream/session identifiers | Contact Center / approved RTMS integration |

Once connected, the core signaling/media socket model is shared across products. Meetings, webinars, and Video SDK sessions use the familiar start/stop webhooks. Zoom Contact Center Voice adds its own RTMS/ZCC Voice event family and should be treated as the same transport model with product-specific event payloads.

## RTMS Overview

RTMS is a data pipeline that gives your app access to live media from Zoom meetings, webinars, and Video SDK sessions **without participant bots**. Instead of having automated clients join meetings, use RTMS to collect media data directly from Zoom's infrastructure.

### What RTMS Provides

| Media Type | Format | Use Cases |
|------------|--------|-----------|
| **Audio** | PCM (L16), G.711, G.722, Opus | Transcription, voice analysis, recording |
| **Video** | H.264, JPG, PNG | Recording, AI vision, thumbnails, active participant selection |
| **Screen Share** | H.264, JPG, PNG | Content capture, slide extraction |
| **Transcript** | JSON text | Meeting notes, search, compliance |
| **Chat** | JSON text | Archive, sentiment analysis |

### March 2026 Protocol Changes

- **Zoom Contact Center Voice support**: RTMS now covers Contact Center Voice audio and transcript scenarios.
- **Transcript Language Identification control**: transcript media handshakes now support `src_language` and `enable_lid`. Default behavior is LID enabled. Set `enable_lid: false` to force a fixed language.
- **Single individual video stream subscription**: RTMS can now stream one participant's camera feed at a time when `data_opt` is set to `VIDEO_SINGLE_INDIVIDUAL_STREAM`.
- **Graceful client-initiated shutdown**: backends can send `STREAM_CLOSE_REQ` over the signaling socket and wait for `STREAM_CLOSE_RESP`.
- **Media keep-alive tolerance increased**: media socket keep-alive timeout is now **65 seconds**, not 35.

### Two Approaches

| Approach | Best For | Complexity |
|----------|----------|------------|
| **SDK** (`@zoom/rtms`) | Most use cases | Low - handles WebSocket complexity |
| **Manual WebSocket** | Custom protocols, other languages | High - full protocol implementation |

## Prerequisites

- **Node.js 20.3.0+** (24 LTS recommended) for JavaScript SDK
- **Python 3.10+** for Python SDK
- Zoom General App (for meetings/webinars) or Video SDK App (for Video SDK) with RTMS feature enabled
- Webhook endpoint for RTMS events
- Server to receive WebSocket streams

> **Need RTMS access?** Post in [Zoom Developer Forum](https://devforum.zoom.us/) requesting RTMS access with your use case.

## Quick Start (SDK - Recommended)

```javascript
import rtms from "@zoom/rtms";

// All RTMS start/stop events across products
const RTMS_EVENTS = ["meeting.rtms_started", "webinar.rtms_started", "session.rtms_started"];

// Handle webhook events
rtms.onWebhookEvent(({ event, payload }) => {
  if (!RTMS_EVENTS.includes(event)) return;

  const client = new rtms.Client();

  client.onAudioData((data, timestamp, metadata) => {
    console.log(`Audio from ${metadata.userName}: ${data.length} bytes`);
  });

  client.onTranscriptData((data, timestamp, metadata) => {
    const text = data.toString('utf8');
    console.log(`${metadata.userName}: ${text}`);
  });

  client.onJoinConfirm((reason) => {
    console.log(`Joined session: ${reason}`);
  });

  // SDK handles all WebSocket connections automatically
  // Accepts both meeting_uuid and session_id transparently
  client.join(payload);
});
```

## Quick Start (Manual WebSocket)

For full control or non-SDK languages, implement the two-phase WebSocket protocol:

```javascript
const WebSocket = require('ws');
const crypto = require('crypto');

const RTMS_EVENTS = ['meeting.rtms_started', 'webinar.rtms_started', 'session.rtms_started'];

// 1. Generate signature
// For meetings/webinars: uses meeting_uuid. For Video SDK: uses session_id.
function generateSignature(clientId, idValue, streamId, clientSecret) {
  const message = `${clientId},${idValue},${streamId}`;
  return crypto.createHmac('sha256', clientSecret).update(message).digest('hex');
}

// 2. Handle webhook
app.post('/webhook', (req, res) => {
  res.status(200).send();  // CRITICAL: Respond immediately!
  
  const { event, payload } = req.body;
  if (RTMS_EVENTS.includes(event)) {
    connectToRTMS(payload);
  }
});

// 3. Connect to signaling WebSocket
function connectToRTMS(payload) {
  const { server_urls, rtms_stream_id } = payload;
  // meeting_uuid for meetings/webinars, session_id for Video SDK
  const idValue = payload.meeting_uuid || payload.session_id;
  const signature = generateSignature(CLIENT_ID, idValue, rtms_stream_id, CLIENT_SECRET);
  
  const signalingWs = new WebSocket(server_urls);
  
  signalingWs.on('open', () => {
    signalingWs.send(JSON.stringify({
      msg_type: 1,  // Handshake request
      protocol_version: 1,
      meeting_uuid: idValue,
      rtms_stream_id,
      signature,
      media_type: 9  // AUDIO(1) | TRANSCRIPT(8)
    }));
  });
  
  // ... handle responses, connect to media WebSocket
}
```

**See**: [Manual WebSocket Guide](examples/manual-websocket.md) for complete implementation.

## Media Type Bitmask

Combine types with bitwise OR:

| Type | Value | Description |
|------|-------|-------------|
| Audio | 1 | PCM audio samples |
| Video | 2 | H.264/JPG video frames |
| Screen Share | 4 | **Separate from video!** |
| Transcript | 8 | Real-time speech-to-text |
| Chat | 16 | In-meeting chat messages |
| All | 32 | All media types |

**Example**: Audio + Transcript = `1 | 8` = `9`

## Critical Gotchas

| Issue | Solution |
|-------|----------|
| **Only 1 connection allowed** | New connections kick out existing ones. Track active sessions! |
| **Respond 200 immediately** | If webhook delays, Zoom retries creating duplicate connections |
| **Heartbeat mandatory** | Respond to msg_type 12 with msg_type 13, or connection dies |
| **Reconnection is YOUR job** | RTMS doesn't auto-reconnect. Media keep-alive tolerance is now about **65s**; signaling remains around **60s** |
| **Transcript language drift** | Use `src_language` plus `enable_lid: false` when you want fixed-language transcription instead of automatic language switching |
| **Single participant video only** | `VIDEO_SINGLE_INDIVIDUAL_STREAM` supports one participant at a time. A new `VIDEO_SUBSCRIPTION_REQ` overrides the previous selection |
| **Graceful close is explicit now** | Use `STREAM_CLOSE_REQ` / `STREAM_CLOSE_RESP` when your backend wants to terminate the stream cleanly |

## Environment Variables

### SDK Environment Variables

```bash
# Required - Authentication
ZM_RTMS_CLIENT=your_client_id          # Zoom OAuth Client ID
ZM_RTMS_SECRET=your_client_secret      # Zoom OAuth Client Secret

# Optional - Webhook server
ZM_RTMS_PORT=8080                      # Default: 8080
ZM_RTMS_PATH=/webhook                  # Default: /

# Optional - Logging
ZM_RTMS_LOG_LEVEL=info                 # error, warn, info, debug, trace
ZM_RTMS_LOG_FORMAT=progressive         # progressive or json
ZM_RTMS_LOG_ENABLED=true
```

### Manual Implementation Variables

```bash
ZOOM_CLIENT_ID=your_client_id
ZOOM_CLIENT_SECRET=your_client_secret
ZOOM_SECRET_TOKEN=your_webhook_token   # For webhook validation
```

## Zoom App Setup

### For Meetings and Webinars (General App)

1. Go to [marketplace.zoom.us](https://marketplace.zoom.us) -> Develop -> Build App
2. Choose **General App** -> **User-Managed**
3. Features -> Access -> **Enable Event Subscription**
4. Add Events -> Search "rtms" -> Select:
   - `meeting.rtms_started`
   - `meeting.rtms_stopped`
   - `webinar.rtms_started` (if using webinars)
   - `webinar.rtms_stopped` (if using webinars)
5. Scopes -> Add Scopes -> Search "rtms" -> Add:
   - `meeting:read:meeting_audio`
   - `meeting:read:meeting_video`
   - `meeting:read:meeting_transcript`
   - `meeting:read:meeting_chat`
   - `webinar:read:webinar_audio` (if using webinars)
   - `webinar:read:webinar_video` (if using webinars)
   - `webinar:read:webinar_transcript` (if using webinars)
   - `webinar:read:webinar_chat` (if using webinars)

### For Video SDK (Video SDK App)

1. Go to [marketplace.zoom.us](https://marketplace.zoom.us) -> Develop -> Build App
2. Choose **Video SDK App**
3. Use your SDK Key and SDK Secret (not OAuth Client ID/Secret)
4. Add Events:
   - `session.rtms_started`
   - `session.rtms_stopped`

## Sample Repositories

### Official Samples

| Repository | Description |
|------------|-------------|
| [rtms-samples](https://github.com/zoom/rtms-samples) | RTMSManager, boilerplates, AI samples |
| [rtms-quickstart-js](https://github.com/zoom/rtms-quickstart-js) | JavaScript SDK quickstart |
| [rtms-quickstart-py](https://github.com/zoom/rtms-quickstart-py) | Python SDK quickstart |
| [rtms-sdk-cpp](https://github.com/zoom/rtms-sdk-cpp) | C++ SDK |
| [zoom-rtms](https://github.com/zoom/rtms) | Main SDK repository |

### AI Integration Samples

| Sample | Description |
|--------|-------------|
| [rtms-meeting-assistant-starter-kit](https://github.com/zoom/rtms-meeting-assistant-starter-kit) | AI meeting assistant with summaries |
| [arlo-meeting-assistant](https://github.com/zoom/arlo-meeting-assistant) | Production meeting assistant with DB |
| [videosdk-rtms-transcribe-audio](https://github.com/zoom/videosdk-rtms-transcribe-audio) | Whisper transcription |

## Complete Documentation

### Concepts
- **[Connection Architecture](concepts/connection-architecture.md)** - Two-phase WebSocket design
- **[Lifecycle Flow](concepts/lifecycle-flow.md)** - Webhook to streaming flow

### Examples
- **[SDK Quickstart](examples/sdk-quickstart.md)** - Using @zoom/rtms SDK
- **[Manual WebSocket](examples/manual-websocket.md)** - Raw protocol implementation
- **[RTMS Bot](examples/rtms-bot.md)** - Complete bot implementation guide
- **[AI Integration](examples/ai-integration.md)** - Transcription and analysis patterns

### References
- **[Media Types](references/media-types.md)** - Audio, video, transcript, chat, screen share
- **[Data Types](references/data-types.md)** - All enums and constants
- **[Connection](references/connection.md)** - WebSocket protocol details
- **[Webhooks](references/webhooks.md)** - Event subscription

### Troubleshooting
- **[Common Issues](troubleshooting/common-issues.md)** - FAQ and solutions

## Resources

- **Official docs**: https://developers.zoom.us/docs/rtms/
- **Data types**: https://developers.zoom.us/docs/rtms/data-types/
- **Media params**: https://developers.zoom.us/docs/rtms/media-parameter-definition/
- **Developer forum**: https://devforum.zoom.us/

---

**Need help?** Start with Integrated Index section below for complete navigation.

---

## Integrated Index

_This section was migrated from `SKILL.md`._

RTMS provides real-time access to live audio, video, transcript, chat, and screen share from Zoom meetings, webinars, and Video SDK sessions.

## Critical Positioning

Treat RTMS as a **backend service** for receiving and processing media streams.

- Backend role: ingest audio/video/share/chat/transcript, run AI/analytics, persist/forward data.
- Optional frontend role: Zoom App SDK or web dashboard that consumes processed stream data from backend transport (WebSocket/SSE/other).
- Kickoff model: backend waits for RTMS start webhook events, then starts stream processing.

Do not model RTMS as a frontend-only SDK.

## Quick Start Path

**If you're new to RTMS, follow this order:**

1. **Run preflight checks first** -> [RUNBOOK.md](RUNBOOK.md)
2. **Understand the architecture** -> [concepts/connection-architecture.md](concepts/connection-architecture.md)
   - Two-phase WebSocket: Signaling + Media
   - Why RTMS doesn't use bots

3. **Choose your approach** -> SDK or Manual
   - SDK (recommended): [examples/sdk-quickstart.md](examples/sdk-quickstart.md)
   - Manual WebSocket: [examples/manual-websocket.md](examples/manual-websocket.md)

4. **Understand the lifecycle** -> [concepts/lifecycle-flow.md](concepts/lifecycle-flow.md)
   - Webhook -> Signaling -> Media -> Streaming

5. **Configure media types** -> [references/media-types.md](references/media-types.md)
   - Audio, video, transcript, chat, screen share

6. **Troubleshoot issues** -> [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
   - Connection problems, duplicate webhooks, missing data

---

## Documentation Structure

```
rtms/
├── SKILL.md                           # Main skill overview
├── SKILL.md                           # This file - navigation guide
│
├── concepts/                          # Core architectural patterns
│   ├── connection-architecture.md     # Two-phase WebSocket design
│   └── lifecycle-flow.md              # Webhook to streaming flow
│
├── examples/                          # Complete working code
│   ├── sdk-quickstart.md              # Using @zoom/rtms SDK
│   ├── manual-websocket.md            # Raw protocol implementation
│   ├── rtms-bot.md                    # Complete RTMS bot implementation
│   └── ai-integration.md              # Transcription and analysis
│
├── references/                        # Reference documentation
│   ├── media-types.md                 # Audio, video, transcript, chat, share
│   ├── data-types.md                  # All enums and constants
│   ├── connection.md                  # WebSocket protocol details
│   └── webhooks.md                    # Event subscription
│
└── troubleshooting/                   # Problem solving guides
    └── common-issues.md               # FAQ and solutions
```

---

## By Use Case

### I want to get meeting transcripts
1. [SDK Quickstart](examples/sdk-quickstart.md) - Fastest approach
2. [Media Types](references/media-types.md#transcript) - Transcript configuration
3. [AI Integration](examples/ai-integration.md) - Whisper, Deepgram, AssemblyAI

### I want to record meetings
1. [Media Types](references/media-types.md) - Audio + Video configuration
2. [SDK Quickstart](examples/sdk-quickstart.md) - Receiving media
3. [AI Integration](examples/ai-integration.md#audio-recording) - Gap-filled recording

### I want to build an AI meeting assistant
1. [AI Integration](examples/ai-integration.md) - Complete patterns
2. [SDK Quickstart](examples/sdk-quickstart.md) - Media ingestion
3. [Lifecycle Flow](concepts/lifecycle-flow.md) - Event handling

### I want to build a complete RTMS bot
1. [RTMS Bot](examples/rtms-bot.md) - **Complete implementation guide**
2. [Lifecycle Flow](concepts/lifecycle-flow.md) - Webhook to streaming flow
3. [Connection Architecture](concepts/connection-architecture.md) - Two-phase design

### I need full protocol control
1. [Manual WebSocket](examples/manual-websocket.md) - **START HERE**
2. [Connection Architecture](concepts/connection-architecture.md) - Two-phase design
3. [Data Types](references/data-types.md) - All message types and enums
4. [Connection](references/connection.md) - Protocol details

### I'm getting connection errors
1. [Common Issues](troubleshooting/common-issues.md) - Diagnostic checklist
2. [Connection Architecture](concepts/connection-architecture.md) - Verify flow
3. [Webhooks](references/webhooks.md) - Validation and timing

### I want to understand the architecture
1. [Connection Architecture](concepts/connection-architecture.md) - Two-phase WebSocket
2. [Lifecycle Flow](concepts/lifecycle-flow.md) - Complete flow diagram
3. [Data Types](references/data-types.md) - Protocol constants

---

## By Product

### I'm building for Zoom Meetings
- Standard RTMS setup. Webhook event: `meeting.rtms_started`. Uses General App with OAuth.
- Start with [SDK Quickstart](examples/sdk-quickstart.md) or [Manual WebSocket](examples/manual-websocket.md).

### I'm building for Zoom Webinars
- Same as meetings, but webhook event is `webinar.rtms_started`. Payload still uses `meeting_uuid` (NOT `webinar_uuid`).
- Add webinar scopes and event subscriptions. See [Webhooks](references/webhooks.md).
- Only **panelist** streams are confirmed available. Attendee streams may not be individual.

### I'm building for Zoom Video SDK
- Webhook event: `session.rtms_started`. Payload uses `session_id` (NOT `meeting_uuid`).
- Requires a **Video SDK App** with SDK Key/Secret (not OAuth Client ID/Secret).
- Once connected, the protocol is **identical** to meetings.
- See [Webhooks](references/webhooks.md) for payload details.

---

## Key Documents

### 1. Connection Architecture (CRITICAL)
**[concepts/connection-architecture.md](concepts/connection-architecture.md)**

RTMS uses **two separate WebSocket connections**:
- **Signaling WebSocket**: Authentication, control, heartbeats
- **Media WebSocket**: Actual audio/video/transcript data

### 2. SDK vs Manual (DECISION POINT)
**[examples/sdk-quickstart.md](examples/sdk-quickstart.md)** vs **[examples/manual-websocket.md](examples/manual-websocket.md)**

| SDK | Manual |
|-----|--------|
| Handles WebSocket complexity | Full protocol control |
| Automatic reconnection | DIY reconnection |
| Less code | More code |
| Best for most use cases | Best for custom requirements |

### 3. Critical Gotchas (MOST COMMON ISSUES)
**[troubleshooting/common-issues.md](troubleshooting/common-issues.md)**

1. **Respond 200 immediately** - Delayed webhook responses cause duplicates
2. **Only 1 connection per stream** - New connections kick out existing
3. **Heartbeat required** - Must respond to keep-alive or connection dies
4. **Track active sessions** - Prevent duplicate join attempts

---

## Key Learnings

### Critical Discoveries:

1. **Two-Phase WebSocket Design**
   - Signaling: Control plane (handshake, heartbeat, start/stop)
   - Media: Data plane (audio, video, transcript, chat, share)
   - See: [Connection Architecture](concepts/connection-architecture.md)

2. **Webhook Response Timing**
   - MUST respond 200 BEFORE any processing
   - Delayed response -> Zoom retries -> duplicate connections
   - See: [Common Issues](troubleshooting/common-issues.md#webhook-response-timing)

3. **Heartbeat is Mandatory**
   - Signaling: Receive msg_type 12, respond with msg_type 13
   - Media: Same pattern
   - Failure to respond = connection closed
   - See: [Connection](references/connection.md#heartbeat)

4. **Signature Generation**
   - Format: `HMAC-SHA256(clientSecret, "clientId,meetingUuid,streamId")`
   - For Video SDK, use `session_id` in place of `meetingUuid`
   - Webinars still use `meeting_uuid` (not `webinar_uuid`)
   - Required for both signaling and media handshakes
   - See: [Manual WebSocket](examples/manual-websocket.md#signature-generation)

5. **Media Types are Bitmasks**
   - Audio=1, Video=2, Share=4, Transcript=8, Chat=16, All=32
   - Combine with OR: Audio+Transcript = 1|8 = 9
   - See: [Media Types](references/media-types.md)

6. **Screen Share is SEPARATE from Video**
   - Different msg_type (16 vs 15)
   - Different media flag (4 vs 2)
   - Must subscribe separately
   - See: [Media Types](references/media-types.md#screen-share)

---

## Quick Reference

### "Connection fails"
-> [Common Issues](troubleshooting/common-issues.md)

### "Duplicate connections"
-> [Webhook timing](troubleshooting/common-issues.md#webhook-response-timing)

### "No audio/video data"
-> [Media Types](references/media-types.md) - Check configuration

### "How do I implement manually?"
-> [Manual WebSocket](examples/manual-websocket.md)

### "What message types exist?"
-> [Data Types](references/data-types.md)

### "How do I integrate AI?"
-> [AI Integration](examples/ai-integration.md)

---

## Document Version

Based on **Zoom RTMS SDK v1.x** and official documentation as of 2026.

---

**Happy coding!**

Remember: Start with [SDK Quickstart](examples/sdk-quickstart.md) for the fastest path, or [Manual WebSocket](examples/manual-websocket.md) if you need full control.
````

</details>
