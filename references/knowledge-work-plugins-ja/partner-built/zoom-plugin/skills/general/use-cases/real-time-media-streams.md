# リアルタイムメディアストリーム

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/real-time-media-streams.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/real-time-media-streams.md`

# リアルタイムメディアストリーム

WebSocket を介してZoom会議からライブオーディオ、ビデオ、トランスクリプト、チャット、および画面共有にアクセスします。

## 概要

Zoom RTMS(リアルタイムメディアストリーム)は、リアルタイムAI処理、転写、解析、録画のためのライブミーティング メディアへのアクセスをWebSocketベースのアクセスを提供します。 **ボットを会議することなく** .

> **包括的なRTMSスキルを見る**: [rtms/SKILL.md](../../rtms/SKILL.ja.md)

## 必要なスキル

- [zoom-rtms](../../rtms/SKILL.ja.md) - 第一次(包括的な文書)
- **ウェビオク** - RTMS の開始/停止イベントを受け取る

## 2つのアプローチ

| アプローチ | 最もよいのための | ドキュメント |
|----------|----------|---------------|
| **SDK** (`@zoom/rtms`) | ほとんどのユースケース | [SDK クイックスタート](../../rtms/examples/sdk-quickstart.md) |
| **マニュアルWebSocket** | 完全なプロトコル制御 | [マニュアルWebSocket](../../rtms/examples/manual-websocket.md) |

## 仕組み

``````text
RTMSの流れ:
1. RTMS 対応のミーティング開始
        ↓
2. Webhook: meeting.rtms_started
        ↓
3. シグナル伝達WebSocketに接続する
        ↓
4. メディアWebSocketに接続する
        ↓
5. 受給ライブ audio/video/transcript/chat/share
``````

## メディアタイプ

| 種類 | 形式 | ユースケース |
|------|--------|----------|
| オーディオ | PCM 16ビット | トランスクリプション、解析 |
| 映像ビデオ | H.264 | ビジュアルAI、録音 |
| トランスクリプト | JSON | リアルタイムキャプション |

## 前提条件

- RTMS 機能がアプリで有効
- Webhookエンドポイント
- WebSocketクライアント

## 最初の手順

``````text
// ハンドル RTMS webhook
app.post('/webhook', (req, res) => {
  if (req.body.event === 'meeting.rtms_started') {
    const { server_urls, signature } = req.body.payload;
    
    // RTMS に接続
    const ws = new WebSocket(server_urls);
    ws.on('message', (data) => {
      // プロセスライブメディア
    });
  }
  res.status(200).send();
});
``````

## 共通タスク

### RTMS WebSocket に接続

``````text
const WebSocket = require('ws');
const crypto = require('crypto');

// WebhookハンドラはRTMS接続情報を受信します
app.post('/webhook', (req, res) => {
  const { event, payload } = req.body;
  
  if (event === 'meeting.rtms_started') {
    const { server_urls, stream_id, signature } = payload;
    
    // RTMS WebSocket に接続
    connectToRTMS(server_urls[0], stream_id, signature);
  }
  
  res.status(200).send();
});

function connectToRTMS(url, streamId, signature) {
  const ws = new WebSocket(url);
  
  ws.on('open', () => {
    // 認証
    ws.send(JSON.stringify({
      type: 'auth',
      stream_id: streamId,
      signature: signature
    }));
  });
  
  ws.on('message', (data) => {
    const message = JSON.parse(data);
    handleRTMSMessage(message);
  });
  
  ws.on('error', (err) => {
    console.error('RTMS error:', err);
    // 再接続ロジックの実装
  });
}
``````

### オーディオストリームの処理

``````text
function handleRTMSMessage(message) {
  switch (message.type) {
    case 'audio':
      processAudio(message);
      break;
    case 'video':
      processVideo(message);
      break;
    case 'transcript':
      processTranscript(message);
      break;
  }
}

function processAudio(message) {
  // 可聴周波フォーマット: PCM 16ビット、16kHzのモノラル
  const audioBuffer = Buffer.from(message.data, 'base64');
  
  // 転写サービス(OpenAI Whisper、Deepgramなど)への送付
  transcriptionService.processChunk(audioBuffer, {
    sampleRate: 16000,
    channels: 1,
    format: 'pcm_s16le'
  });
}
``````

### ビデオフレームの処理

``````text
function processVideo(message) {
  // ビデオフォーマット:H.264は刻まれます
  const videoFrame = Buffer.from(message.data, 'base64');
  
  // 解読 H.264 フレーム(ffmpeg か同じような要求します)
  const decodedFrame = h264Decoder.decode(videoFrame);
  
  // AI(顔検出、感情解析など)のプロセス
  aiProcessor.analyzeFrame(decodedFrame, {
    width: message.width,
    height: message.height,
    timestamp: message.timestamp
  });
}
``````

### リアルタイムのトランスクリプション統合

``````text
// Zoomの組み込みトランスクリプトストリームを使用する
function processTranscript(message) {
  const { text, speaker_id, timestamp, is_final } = message;
  
  if (is_final) {
    // 最終成績表セグメント
    saveTranscript({
      speaker: speaker_id,
      text: text,
      timestamp: timestamp
    });
    
    // 任意にAIで分析
    analyzeWithAI(text);
  } else {
    // 部分的なトランスクリプト - UIをリアルタイムで更新する
    updateLiveCaption(text);
  }
}

// 外部AIとの統合によるサバライゼーション
async function analyzeWithAI(transcript) {
  const response = await openai.chat.completions.create({
    model: 'gpt-4',
    messages: [{
      role: 'system',
      content: 'Extract action items from this meeting segment.'
    }, {
      role: 'user',
      content: transcript
    }]
  });
  
  return response.choices[0].message.content;
}
``````

### エラー処理と再接続

``````text
class RTMSClient {
  constructor(config) {
    this.config = config;
    this.reconnectAttempts = 0;
    this.maxReconnectAttempts = 5;
  }
  
  connect() {
    this.ws = new WebSocket(this.config.url);
    
    this.ws.on('close', () => {
      if (this.reconnectAttempts < this.maxReconnectAttempts) {
        const delay = Math.pow(2, this.reconnectAttempts) * 1000;
        setTimeout(() => this.connect(), delay);
        this.reconnectAttempts++;
      }
    });
    
    this.ws.on('open', () => {
      this.reconnectAttempts = 0;
      this.authenticate();
    });
  }
}
``````

## 参考資料

- **RTMS ドキュメント**: https://developers.zoom.us/docs/rtms/
- **RTMS の速い開始**: https://developers.zoom.us/docs/rtms/getting-started/

---

<details>
<summary>原文を開く</summary>

````text
# Real-Time Media Streams

Access live audio, video, transcripts, chat, and screen share from Zoom meetings via WebSocket.

## Overview

Zoom RTMS (Realtime Media Streams) provides WebSocket-based access to live meeting media for real-time AI processing, transcription, analysis, and recording - **without meeting bots**.

> **See the comprehensive RTMS skill**: [rtms/SKILL.md](../../rtms/SKILL.md)

## Skills Needed

- **[zoom-rtms](../../rtms/SKILL.md)** - Primary (comprehensive documentation)
- **webhooks** - Receive RTMS start/stop events

## Two Approaches

| Approach | Best For | Documentation |
|----------|----------|---------------|
| **SDK** (`@zoom/rtms`) | Most use cases | [SDK Quickstart](../../rtms/examples/sdk-quickstart.md) |
| **Manual WebSocket** | Full protocol control | [Manual WebSocket](../../rtms/examples/manual-websocket.md) |

## How It Works

```
RTMS Flow:
1. Meeting starts with RTMS enabled
        ↓
2. Webhook: meeting.rtms_started
        ↓
3. Connect to Signaling WebSocket
        ↓
4. Connect to Media WebSocket
        ↓
5. Receive live audio/video/transcript/chat/share
```

## Media Types

| Type | Format | Use Case |
|------|--------|----------|
| Audio | PCM 16-bit | Transcription, analysis |
| Video | H.264 | Visual AI, recording |
| Transcript | JSON | Real-time captions |

## Prerequisites

- RTMS feature enabled on app
- Webhook endpoint
- WebSocket client

## Quick Start

```javascript
// Handle RTMS webhook
app.post('/webhook', (req, res) => {
  if (req.body.event === 'meeting.rtms_started') {
    const { server_urls, signature } = req.body.payload;
    
    // Connect to RTMS
    const ws = new WebSocket(server_urls);
    ws.on('message', (data) => {
      // Process live media
    });
  }
  res.status(200).send();
});
```

## Common Tasks

### Connecting to RTMS WebSocket

```javascript
const WebSocket = require('ws');
const crypto = require('crypto');

// Webhook handler receives RTMS connection info
app.post('/webhook', (req, res) => {
  const { event, payload } = req.body;
  
  if (event === 'meeting.rtms_started') {
    const { server_urls, stream_id, signature } = payload;
    
    // Connect to RTMS WebSocket
    connectToRTMS(server_urls[0], stream_id, signature);
  }
  
  res.status(200).send();
});

function connectToRTMS(url, streamId, signature) {
  const ws = new WebSocket(url);
  
  ws.on('open', () => {
    // Authenticate
    ws.send(JSON.stringify({
      type: 'auth',
      stream_id: streamId,
      signature: signature
    }));
  });
  
  ws.on('message', (data) => {
    const message = JSON.parse(data);
    handleRTMSMessage(message);
  });
  
  ws.on('error', (err) => {
    console.error('RTMS error:', err);
    // Implement reconnection logic
  });
}
```

### Processing Audio Streams

```javascript
function handleRTMSMessage(message) {
  switch (message.type) {
    case 'audio':
      processAudio(message);
      break;
    case 'video':
      processVideo(message);
      break;
    case 'transcript':
      processTranscript(message);
      break;
  }
}

function processAudio(message) {
  // Audio format: PCM 16-bit, 16kHz, mono
  const audioBuffer = Buffer.from(message.data, 'base64');
  
  // Send to transcription service (e.g., OpenAI Whisper, Deepgram)
  transcriptionService.processChunk(audioBuffer, {
    sampleRate: 16000,
    channels: 1,
    format: 'pcm_s16le'
  });
}
```

### Handling Video Frames

```javascript
function processVideo(message) {
  // Video format: H.264 encoded
  const videoFrame = Buffer.from(message.data, 'base64');
  
  // Decode H.264 frame (requires ffmpeg or similar)
  const decodedFrame = h264Decoder.decode(videoFrame);
  
  // Process for AI (face detection, emotion analysis, etc.)
  aiProcessor.analyzeFrame(decodedFrame, {
    width: message.width,
    height: message.height,
    timestamp: message.timestamp
  });
}
```

### Real-Time Transcription Integration

```javascript
// Using Zoom's built-in transcript stream
function processTranscript(message) {
  const { text, speaker_id, timestamp, is_final } = message;
  
  if (is_final) {
    // Final transcript segment
    saveTranscript({
      speaker: speaker_id,
      text: text,
      timestamp: timestamp
    });
    
    // Optionally analyze with AI
    analyzeWithAI(text);
  } else {
    // Partial transcript - update UI in real-time
    updateLiveCaption(text);
  }
}

// Integration with external AI for summarization
async function analyzeWithAI(transcript) {
  const response = await openai.chat.completions.create({
    model: 'gpt-4',
    messages: [{
      role: 'system',
      content: 'Extract action items from this meeting segment.'
    }, {
      role: 'user',
      content: transcript
    }]
  });
  
  return response.choices[0].message.content;
}
```

### Error Handling & Reconnection

```javascript
class RTMSClient {
  constructor(config) {
    this.config = config;
    this.reconnectAttempts = 0;
    this.maxReconnectAttempts = 5;
  }
  
  connect() {
    this.ws = new WebSocket(this.config.url);
    
    this.ws.on('close', () => {
      if (this.reconnectAttempts < this.maxReconnectAttempts) {
        const delay = Math.pow(2, this.reconnectAttempts) * 1000;
        setTimeout(() => this.connect(), delay);
        this.reconnectAttempts++;
      }
    });
    
    this.ws.on('open', () => {
      this.reconnectAttempts = 0;
      this.authenticate();
    });
  }
}
```

## Resources

- **RTMS docs**: https://developers.zoom.us/docs/rtms/
- **RTMS Quick Start**: https://developers.zoom.us/docs/rtms/getting-started/
````

</details>
