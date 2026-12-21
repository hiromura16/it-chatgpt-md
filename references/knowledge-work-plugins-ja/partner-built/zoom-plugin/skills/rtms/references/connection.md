# RTMS - 接続

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rtms/references/connection.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rtms/references/connection.md`

# RTMS - 接続

WebSocket接続プロトコルの詳細。

## 接続フロー

``````text
1. 受信 meeting/webinar/session.rtms_started webhook
           ↓
2. エキス server_urls , stream_id , meeting_uuid または session_id
           ↓
3. meeting_uuid または session_id を使用してシグネチャ(HMAC-SHA256)を生成します。
           ↓
4. シグナル伝達WebSocketに接続する
           ↓
5. ハンドシェイクリクエストを送信 (1 msg_type 1)
           ↓
6. ハンドシェイク応答を受信する ( msg_type 2) メディアサーバ URL で
           ↓
7. メディアWebSocket(s) に接続
           ↓
8. 媒体の手掛かりを送って下さい( msg_type3)
           ↓
9. 受信メディアハンドシェイク応答 ( msg_type 4)
           ↓
10. 受信する準備を送って下さい( msg_type 7)
           ↓
11. 受信メディアデータ ( msg_type 14-18)
           ↓
12. ハートビートに対応() msg_type 12 → 13)
           ↓
13. 必要に応じて`PARTICIPANT_VIDEO_ON/OFF`に反応し、`VIDEO_SUBSCRIPTION_REQ`を送信または`STREAM_CLOSE_REQ`で順調に終了します。
``````

## 署名生成

``````text
const crypto = require('crypto');

// 会議やウェビナー:使用 meeting_uuid
// ビデオSDKの場合:使用 session_id
// ウェビナーは利用しています。 meeting_uuid (NOT webinar_uuid )
function generateSignature(clientId, idValue, streamId, clientSecret) {
  const message = `${clientId},${idValue},${streamId}`;
  return crypto.createHmac('sha256', clientSecret).update(message).digest('hex');
}

// どの製品でも正しいIDを抽出する Webhookペイロード
const idValue = payload.meeting_uuid || payload.session_id;
``````

## シグナル伝達メッセージタイプ

| msg_type | 名称 | インフォメーション | 説明 |
|----------|------|-----------|-------------|
| 1 | ハンドシェイクリクエスト | クライアント → サーバー | 初期接続 |
| 2 | ハンドシェイク応答 | サーバ → クライアント | メディアサーバ URL を返す |
| 3 | メディアハンドシェイクリクエスト | クライアント → サーバー | 特定のメディアタイプを要求する |
| 4 | 媒体のHandshakeの応答 | サーバ → クライアント | メディアサブスクリプションの確認 |
| 7 | 受取の準備ができて | クライアント → サーバー | データの準備ができた信号 |
| 12 | ライブリクエストを保って下さい | サーバ → クライアント | ハートビート・ピング |
| 13 | 応答を生き続ける | クライアント → サーバー | ハートビートポン |

## メディアメッセージの種類

| msg_type | メディアタイプ |
|----------|------------|
| 14 | オーディオ |
| 15 | 映像ビデオ |
| 16 | スクリーンシェア |
| 17 | トランスクリプト |
| 18 | チャット |

## 重要なゴッチャ

### 1. ストリームごとのワンコネクションだけ!

``````text
// WRONG - 2回接続すると、最初の接続が始まります
connectToRTMS(serverUrl, streamId);  // 接続1
connectToRTMS(serverUrl, streamId);  // 接続2 - 接続1をキックアウト!

// CORRECT - 一度だけ接続
if (!activeConnections.has(streamId)) {
  connectToRTMS(serverUrl, streamId);
  activeConnections.set(streamId, ws);
}
``````

### 2. ハートビートは、人道

受取人の場合 msg_type 12 と回答しなければなりません msg_type 13:

``````text
ws.on('message', (data) => {
  const msg = JSON.parse(data);
  
  if (msg.msg_type === 12) {  // ライブリクエストを保って下さい
    ws.send(JSON.stringify({ 
      msg_type: 13,  // 応答を生き続ける
      timestamp: msg.timestamp 
    }));
  }
});
``````

### 3. 再接続はお客様の責任です

RTMS は自動再接続しません。独自のリトライロジックを実装します:

| サーバータイプ | タイムアウト |
|-------------|---------|
| メディアサーバー | 65秒はタイムアウトの前に許容を保ちます |
| シグナル伝達サーバー | 再接続する60秒 |

``````text
ws.on('close', () => {
  // 指数関数のバックオフを実装
  setTimeout(() => reconnect(), retryDelay);
  retryDelay = Math.min(retryDelay * 2, 30000);
});
``````

## トランスクリプト LID 制御

トランスクリプトメディアハンドシェイクは、明示的な言語識別制御をサポートしています。

``````text
mediaWs.send(JSON.stringify({
  msg_type: 3,
  protocol_version: 1,
  meeting_uuid: idValue,
  rtms_stream_id: streamId,
  signature,
  media_type: 8, // TRANSCRIPT
  media_params: {
    transcript: {
      content_type: 5,   // TEXT
      src_language: 9,   // 中国語(簡体)
      enable_lid: false  // ロッカー src_language オートスイッチングの代わりに
    }
  }
}));
``````

いつ`enable_lid: false`を使う:

- 会議は既知の言語に滞在する必要があります
- 言語スイッチングは望ましくない
- 予測可能な下流トランスクリプト処理をもっとしたい

## 単一個々のビデオサブスクリプションの流れ

RTMS は、サブスクライブをサポート **1回カメラのストリームを1回** .

1. ビデオメディアソケットを一緒に開く `data_opt = VIDEO_SINGLE_INDIVIDUAL_STREAM`
2. 会員規約 `PARTICIPANT_VIDEO_ON` とりあえず `PARTICIPANT_VIDEO_OFF`
3. イベントが到着したら、ご希望の`user_id`を選択します。
4. シグナル伝達ソケットで`VIDEO_SUBSCRIPTION_REQ`を送信
5. 待ち時間 `VIDEO_SUBSCRIPTION_RESP`
6. 以前の参加者のストリームを置き換える最新の成功したサブスクリプションを期待

``````text
// シグナル伝達ソケット:制御プレーンイベントへの登録
signalingWs.send(JSON.stringify({
  msg_type: 5, // EVENT_SUBSCRIPTION
  events: [
    { event_type: 8, subscribe: true }, // PARTICIPANT_VIDEO_ON
    { event_type: 9, subscribe: true }  // PARTICIPANT_VIDEO_OFF
  ]
}));

// シグナル伝達ソケット: 参加者のストリームを選択します
signalingWs.send(JSON.stringify({
  msg_type: 28, // VIDEO_SUBSCRIPTION_REQ
  user_id: selectedUserId,
  subscribe: true,
  timestamp: Date.now()
}));
``````

2026年3月、変更ログは新しいメッセージタイプに数値値を公開しなかった。 それらをハードコーディングする前にプロトコル定義を使用してください。

## グレースフルストリーム閉鎖

バックエンドは、シグナル伝達ソケットを上回るクリーンシャットダウンを要求できるようになりました。

``````text
signalingWs.send(JSON.stringify({
  msg_type: 21, // STREAM_CLOSE_REQ
  rtms_stream_id: streamId
}));
``````

期待:

- `STREAM_CLOSE_RESP`
- その後正常な関係の操業停止/クリーンアップ

ストップのWebhookやソケットの故障を待つ代わりに、アプリが決定的な涙を必要としているときにこれを使用してください。

## 分裂対ユニファイドモード

| モード | 説明 | 最もよいのための |
|------|-------------|----------|
| **ツイート** | メディアタイプごとの1つの関係 | ほとんどのユースケース。メディアサーバーは異なるメディアタイプで複数の接続をサポートしています |
| **インフォメーション** | すべてのメディアへのワンコネクション | リアルタイムの音声+ビデオストリーミング/同期が重要である |

## 低レベルの接続例

``````text
const WebSocket = require('ws');
const crypto = require('crypto');

async function connectRTMS(webhookPayload) {
  const { server_urls, rtms_stream_id } = webhookPayload;
  // meeting_uuid 会議/ウェビナー向け, session_id ビデオSDK用
  const idValue = webhookPayload.meeting_uuid || webhookPayload.session_id;
  
  // 署名を生成
  const signature = crypto
    .createHmac('sha256', process.env.ZOOM_CLIENT_SECRET)
    .update(`${process.env.ZOOM_CLIENT_ID},${idValue},${rtms_stream_id}`)
    .digest('hex');
  
  // シグナル伝達サーバーに接続する
  const signalingWs = new WebSocket(server_urls, {
    headers: {
      'X-Zoom-RTMS-Stream-Id': rtms_stream_id,
      'X-Zoom-RTMS-Signature': signature
    }
  });
  
  signalingWs.on('open', () => {
    // ハンドシェイクリクエストを送信する
    signalingWs.send(JSON.stringify({
      msg_type: 1,
      protocol_version: 1,
      client_id: process.env.ZOOM_CLIENT_ID,
      meeting_uuid: idValue,          // 両用作品 meeting_uuid session_id
      stream_id: rtms_stream_id,
      signature: signature,
      media_type: 9  // オーディオ(1) | トランスクリプト(8)
    }));
  });
  
  signalingWs.on('message', (data) => {
    const msg = JSON.parse(data);
    
    switch (msg.msg_type) {
      case 2:  // ハンドシェイク応答
        // からメディアサーバーに接続する msg.media_server_url
        connectMediaServer(msg.media_server_url);
        break;
      case 12:  // ライブリクエストを保って下さい
        signalingWs.send(JSON.stringify({ msg_type: 13, timestamp: msg.timestamp }));
        break;
    }
  });
  
  signalingWs.on('error', (error) => {
    console.error('Signaling error:', error);
  });
  
  signalingWs.on('close', (code, reason) => {
    console.log('Signaling closed:', code, reason);
    // 再接続ロジックの実装
  });
}
``````

## 参考資料

- **RTMS_CONNECTION_FLOW.md**: https://github.com/zoom/rtms-samples/blob/main/RTMS_CONNECTION_FLOW.md
- **ARCHITECTURE.md**: https://github.com/zoom/rtms-samples/blob/main/ARCHITECTURE.md
- **TROUBLESHOOTING.md**: https://github.com/zoom/rtms-samples/blob/main/TROUBLESHOOTING.md

---

<details>
<summary>原文を開く</summary>

````text
# RTMS - Connection

WebSocket connection protocol details.

## Connection Flow

```
1. Receive meeting/webinar/session.rtms_started webhook
           ↓
2. Extract server_urls, stream_id, and meeting_uuid or session_id
           ↓
3. Generate signature (HMAC-SHA256) using meeting_uuid or session_id
           ↓
4. Connect to signaling WebSocket
           ↓
5. Send handshake request (msg_type 1)
           ↓
6. Receive handshake response (msg_type 2) with media server URL
           ↓
7. Connect to media WebSocket(s)
           ↓
8. Send media handshake (msg_type 3)
           ↓
9. Receive media handshake response (msg_type 4)
           ↓
10. Send ready to receive (msg_type 7)
           ↓
11. Receive media data (msg_type 14-18)
           ↓
12. Respond to heartbeats (msg_type 12 → 13)
           ↓
13. Optionally react to `PARTICIPANT_VIDEO_ON/OFF`, send `VIDEO_SUBSCRIPTION_REQ`, or gracefully terminate with `STREAM_CLOSE_REQ`
```

## Signature Generation

```javascript
const crypto = require('crypto');

// For meetings and webinars: use meeting_uuid
// For Video SDK: use session_id
// Webinars still use meeting_uuid (NOT webinar_uuid)
function generateSignature(clientId, idValue, streamId, clientSecret) {
  const message = `${clientId},${idValue},${streamId}`;
  return crypto.createHmac('sha256', clientSecret).update(message).digest('hex');
}

// Extract the correct ID from any product's webhook payload
const idValue = payload.meeting_uuid || payload.session_id;
```

## Signaling Message Types

| msg_type | Name | Direction | Description |
|----------|------|-----------|-------------|
| 1 | Handshake Request | Client → Server | Initiate connection |
| 2 | Handshake Response | Server → Client | Returns media server URL |
| 3 | Media Handshake Request | Client → Server | Request specific media types |
| 4 | Media Handshake Response | Server → Client | Confirms media subscription |
| 7 | Ready to Receive | Client → Server | Signal ready for data |
| 12 | Keep Alive Request | Server → Client | Heartbeat ping |
| 13 | Keep Alive Response | Client → Server | Heartbeat pong |

## Media Message Types

| msg_type | Media Type |
|----------|------------|
| 14 | Audio |
| 15 | Video |
| 16 | Screen Share |
| 17 | Transcript |
| 18 | Chat |

## Critical Gotchas

### 1. Only ONE Connection Per Stream!

```javascript
// WRONG - Connecting twice kicks out first connection
connectToRTMS(serverUrl, streamId);  // Connection 1
connectToRTMS(serverUrl, streamId);  // Connection 2 - kicks out Connection 1!

// CORRECT - Only connect once
if (!activeConnections.has(streamId)) {
  connectToRTMS(serverUrl, streamId);
  activeConnections.set(streamId, ws);
}
```

### 2. Heartbeat is MANDATORY

When you receive msg_type 12, you MUST respond with msg_type 13:

```javascript
ws.on('message', (data) => {
  const msg = JSON.parse(data);
  
  if (msg.msg_type === 12) {  // Keep Alive Request
    ws.send(JSON.stringify({ 
      msg_type: 13,  // Keep Alive Response
      timestamp: msg.timestamp 
    }));
  }
});
```

### 3. Reconnection is YOUR Responsibility

RTMS does NOT auto-reconnect. Implement your own retry logic:

| Server Type | Timeout |
|-------------|---------|
| Media Server | 65 seconds keep-alive tolerance before timeout |
| Signaling Server | 60 seconds to reconnect |

```javascript
ws.on('close', () => {
  // Implement exponential backoff
  setTimeout(() => reconnect(), retryDelay);
  retryDelay = Math.min(retryDelay * 2, 30000);
});
```

## Transcript LID Control

The transcript media handshake now supports explicit Language Identification control.

```javascript
mediaWs.send(JSON.stringify({
  msg_type: 3,
  protocol_version: 1,
  meeting_uuid: idValue,
  rtms_stream_id: streamId,
  signature,
  media_type: 8, // TRANSCRIPT
  media_params: {
    transcript: {
      content_type: 5,   // TEXT
      src_language: 9,   // English
      enable_lid: false  // Lock to src_language instead of auto-switching
    }
  }
}));
```

Use `enable_lid: false` when:

- the meeting should stay on a known language
- language-switching is undesirable
- you want more predictable downstream transcript processing

## Single Individual Video Subscription Flow

RTMS now supports subscribing to **one participant camera stream at a time**.

1. Open a video media socket with `data_opt = VIDEO_SINGLE_INDIVIDUAL_STREAM`
2. Subscribe to `PARTICIPANT_VIDEO_ON` and `PARTICIPANT_VIDEO_OFF`
3. When an event arrives, choose the `user_id` you want
4. Send `VIDEO_SUBSCRIPTION_REQ` on the signaling socket
5. Wait for `VIDEO_SUBSCRIPTION_RESP`
6. Expect the newest successful subscription to replace the previous participant stream

```javascript
// Signaling socket: subscribe to control-plane events
signalingWs.send(JSON.stringify({
  msg_type: 5, // EVENT_SUBSCRIPTION
  events: [
    { event_type: 8, subscribe: true }, // PARTICIPANT_VIDEO_ON
    { event_type: 9, subscribe: true }  // PARTICIPANT_VIDEO_OFF
  ]
}));

// Signaling socket: select a participant stream
signalingWs.send(JSON.stringify({
  msg_type: 28, // VIDEO_SUBSCRIPTION_REQ
  user_id: selectedUserId,
  subscribe: true,
  timestamp: Date.now()
}));
```

The March 2026 changelog did not publish the numeric values for the new message types. Use the protocol definitions before hard-coding them.

## Graceful Stream Closure

The backend can now request clean shutdown over the signaling socket:

```javascript
signalingWs.send(JSON.stringify({
  msg_type: 21, // STREAM_CLOSE_REQ
  rtms_stream_id: streamId
}));
```

Expect:

- `STREAM_CLOSE_RESP`
- then normal connection shutdown / cleanup

Use this when your app wants deterministic teardown instead of waiting for a stop webhook or socket failure.

## Split vs Unified Mode

| Mode | Description | Best For |
|------|-------------|----------|
| **Split** | One connection per media type | Most use cases. Media server supports multiple connections with different media types |
| **Unified** | One connection for all media | Real-time audio+video streaming/muxing where sync matters |

## Low-Level Connection Example

```javascript
const WebSocket = require('ws');
const crypto = require('crypto');

async function connectRTMS(webhookPayload) {
  const { server_urls, rtms_stream_id } = webhookPayload;
  // meeting_uuid for meetings/webinars, session_id for Video SDK
  const idValue = webhookPayload.meeting_uuid || webhookPayload.session_id;
  
  // Generate signature
  const signature = crypto
    .createHmac('sha256', process.env.ZOOM_CLIENT_SECRET)
    .update(`${process.env.ZOOM_CLIENT_ID},${idValue},${rtms_stream_id}`)
    .digest('hex');
  
  // Connect to signaling server
  const signalingWs = new WebSocket(server_urls, {
    headers: {
      'X-Zoom-RTMS-Stream-Id': rtms_stream_id,
      'X-Zoom-RTMS-Signature': signature
    }
  });
  
  signalingWs.on('open', () => {
    // Send handshake request
    signalingWs.send(JSON.stringify({
      msg_type: 1,
      protocol_version: 1,
      client_id: process.env.ZOOM_CLIENT_ID,
      meeting_uuid: idValue,          // Works for both meeting_uuid and session_id
      stream_id: rtms_stream_id,
      signature: signature,
      media_type: 9  // AUDIO(1) | TRANSCRIPT(8)
    }));
  });
  
  signalingWs.on('message', (data) => {
    const msg = JSON.parse(data);
    
    switch (msg.msg_type) {
      case 2:  // Handshake response
        // Connect to media server from msg.media_server_url
        connectMediaServer(msg.media_server_url);
        break;
      case 12:  // Keep alive request
        signalingWs.send(JSON.stringify({ msg_type: 13, timestamp: msg.timestamp }));
        break;
    }
  });
  
  signalingWs.on('error', (error) => {
    console.error('Signaling error:', error);
  });
  
  signalingWs.on('close', (code, reason) => {
    console.log('Signaling closed:', code, reason);
    // Implement reconnection logic
  });
}
```

## Resources

- **RTMS_CONNECTION_FLOW.md**: https://github.com/zoom/rtms-samples/blob/main/RTMS_CONNECTION_FLOW.md
- **ARCHITECTURE.md**: https://github.com/zoom/rtms-samples/blob/main/ARCHITECTURE.md
- **TROUBLESHOOTING.md**: https://github.com/zoom/rtms-samples/blob/main/TROUBLESHOOTING.md
````

</details>
