# AI のコンパニオンの統合

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/ai-companion-integration.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/ai-companion-integration.md`

# AI のコンパニオンの統合

ZoomAIのコンパニオンと統合し、会議の要約、トランスクリプト、およびAI搭載機能を統合します。

## 概要

ZoomAI Companionは、以下のようなAI機能を提供します。
- 会議要約(自動生成)
- 会議の成績表
- リアルタイムの転写
- スマート録画ハイライト
- 会話アーカイブ

## API で利用可能なもの

| 機能 | APIアクセス | メソッド |
|---------|------------|--------|
| 会議の要約 | ✅ はい | REST API の |
| 会議の成績表 | ✅ はい | REST API(クラウド録画) |
| リアルタイムのトランスクリプト | ✅ はい | RTMS SDK の |
| AIコンパニオンパネル | ✨ 限定 | アーカイブのみ |
| 会話アーカイブ | ✅ はい | REST API の |
| 会議におけるAI制御 | ✅ はい | 会議SDK |

## 必要なスキル

| ユースケース | スキル |
|----------|--------|
| Zoom会議のコンテキスト上でAIエージェント検索とツール呼び出し | **zoom-mcp** |
| 会議の後にミーティングの要約を入手 | **zoom-rest-api** |
| 決定的なバックエンドパイプラインでトランスクリプトを会議する | **zoom-rest-api** + **zoom-webhooks** |
| リアルタイムのトランスクリプトストリーミング | **トムス** |
| 組込み会議でAI機能を制御 | **zoom-meeting-sdk** |

## ルーティングモード

- 決定的なバックエンドジョブ、厳格なリトライ動作、および明示的なエンドポイント制御が必要な場合は、**zoom-rest-api**を使用します。
- 動的にAIシステムが発見し、Zoomツールを呼び起こす必要がある場合は、**zoom-mcp**を使用してください。
- アーキテクチャが安定した API の自動化と AI 主導の検索と支援を必要とするときの両方を使用してください。

---

## ミーティングの概要(REST API)を取得する

### エンドポイント

``````text
GET /v2/meetings/{meetingUUID}/meeting_summary
``````

### 前提条件

1. ミーティング 集計機能がアカウント設定で有効
2. 管理者スコープでサーバー・ツー・サーバー OAuth アプリ
3. 会議は集計生成で終了しなければならない

### 例

``````text
// 会議要約をゲット
async function getMeetingSummary(meetingUUID) {
  // 含まれている場合は、UID をダブルクリックします。 / または //
  const encodedUUID = meetingUUID.startsWith('/') 
    ? encodeURIComponent(encodeURIComponent(meetingUUID))
    : encodeURIComponent(meetingUUID);
  
  const response = await fetch(
    `https://api.zoom.us/v2/meetings/${encodedUUID}/meeting_summary`,
    {
      headers: { 'Authorization': `Bearer ${accessToken}` }
    }
  );
  
  return response.json();
}

// 応答例
{
  "meeting_uuid": "abc123...",
  "meeting_id": 12345678901,
  "meeting_topic": "Weekly Team Sync",
  "meeting_start_time": "2024-01-15T10:00:00Z",
  "meeting_end_time": "2024-01-15T10:45:00Z",
  "summary_start_time": "2024-01-15T10:00:00Z",
  "summary_end_time": "2024-01-15T10:45:00Z",
  "summary_content": {
    "summary": "The team discussed Q1 roadmap priorities...",
    "next_steps": [
      "John to finalize design specs by Friday",
      "Sarah to schedule customer interviews"
    ],
    "keywords": ["roadmap", "Q1", "design", "customers"]
  }
}
``````

### 注意事項

- **必要な管理者の役割** : スタンダードなユーザーはアクセスできない
- **アプリの管理管理を行なう** : 権限の問題の解決
- **UUIDエンコーディング** : 二重エンコード UUID が始まる `/`

---

## 会議のTranscript(REST API)を取得する

クラウド録画API経由でTranscriptsにアクセスします。

### エンドポイント

``````text
GET /v2/meetings/{meetingId}/recordings
``````

### 例

``````text
async function getMeetingTranscript(meetingId) {
  const response = await fetch(
    `https://api.zoom.us/v2/meetings/${meetingId}/recordings`,
    {
      headers: { 'Authorization': `Bearer ${accessToken}` }
    }
  );
  
  const data = await response.json();
  
  // トランスクリプトファイルを見つける
  const transcriptFiles = data.recording_files.filter(
    file => file.file_type === 'TRANSCRIPT' || 
            file.file_type === 'CC' ||
            file.file_type === 'SUMMARY'
  );
  
  // トランスクリプトをダウンロード
  for (const file of transcriptFiles) {
    const transcriptResponse = await fetch(file.download_url, {
      headers: { 'Authorization': `Bearer ${accessToken}` }
    });
    
    if (file.file_extension === 'VTT') {
      const vttContent = await transcriptResponse.text();
      console.log('VTT Transcript:', vttContent);
    } else if (file.file_extension === 'JSON') {
      const jsonContent = await transcriptResponse.json();
      console.log('JSON Transcript:', jsonContent);
    }
  }
  
  return transcriptFiles;
}
``````

### トランスクリプトファイルタイプ

| ファイルの種類 | エクステンション | 説明 |
|-----------|-----------|-------------|
| `TRANSCRIPT` | VTT、JSON の | 完全な会議の成績表 |
| `CC` | VTT | 閉鎖したキャプション |
| `SUMMARY` | JSON | AI 生成要約 |

---

## AIコンテンツのWebhook

AIコンテンツの準備が整ったら、聴く:

``````text
// Webhookハンドラ
app.post('/webhook', (req, res) => {
  const { event, payload } = req.body;
  
  switch (event) {
    case 'recording.transcript_completed':
      // トランスクリプトは準備が整います
      console.log('Transcript ready for meeting:', payload.object.uuid);
      fetchAndStoreTranscript(payload.object.uuid);
      break;
      
    case 'recording.completed':
      // 記録処理完了(要約を含む)
      console.log('Recording ready:', payload.object.uuid);
      break;
      
    case 'meeting.ended':
      // 会議終了 - 集計はすぐに生成されます
      console.log('Meeting ended:', payload.object.uuid);
      break;
  }
  
  res.sendStatus(200);
});
``````

---

## リアルタイムのトランスクリプト(RTMS)

ミーティング中にライブトランスクリプトのストリーミングを行うには、RTMS SDK を使用します。

### 前提条件

- ZoomからのRTMSアクセス承認
- WebSocket接続用のサーバーインフラ

### 例

``````text
import { RTMSClient } from "@zoom/rtms";

const client = new RTMSClient({
  clientId: process.env.ZOOM_CLIENT_ID,
  clientSecret: process.env.ZOOM_CLIENT_SECRET,
  secretToken: process.env.ZOOM_SECRET_TOKEN
});

// 会議への接続
await client.joinMeeting({
  meetingUuid: meetingUUID,
  streamId: streamId,
  serverUrl: "wss://rtms.zoom.us"
});

// トランスクリプトイベントを聴く
client.on('transcript', (data) => {
  console.log(`[${data.speakerName}]: ${data.text}`);
  
  // リアルタイムのトランスクリプトを処理する
  // - 送信分析のためのAIへの送信
  // - ライブキャプションの表示
  // - コンプライアンスのログ
});
``````

おすすめ **トムス** RTMS のフルドキュメントのスキル

---

## 会議SDK - AIコンパニオン制御

組込み会議でAI Companion機能を制御する

### Web SDK の

``````text
// AI Companionが利用可能かどうかチェック
const aiCompanionStatus = ZoomMtg.getAICompanionStatus();

// 会議設定でAI Companion機能が制御
// SDK は、アカウント/ミーティングレベルの AI のコンパニオン設定を尊重します。
``````

### ネイティブ SDK (ネイティブSDK) Android/iOS/Desktop )

利用する `InMeetingAICompanionController` :

``````text
// Android の例
InMeetingAICompanionController aiController = 
    ZoomSDK.getInstance().getInMeetingService().getInMeetingAICompanionController();

// AI Companion ステータスを確認する
boolean isEnabled = aiController.isAICompanionEnabled();

// 利用可能な機能を入手
AICompanionFeature[] features = aiController.getAvailableFeatures();
// 特長: QUERY, SMART_SUMMARY , SMART_RECORDING
``````

``````text
// iOS の例
let aiController = MobileRTC.shared().getMeetingService()?.getInMeetingAICompanionController()

if let isEnabled = aiController?.isAICompanionEnabled() {
    print("AI Companion enabled: \(isEnabled)")
}
``````

### 機能 定数

| 機能 | 説明 |
|---------|-------------|
| `QUERY` | AI Companion の質問 |
| `SMART_SUMMARY` | 会議要約生成 |
| `SMART_RECORDING` | スマート録画ハイライト |

---

## 会話アーカイブ API

AI Companion パネルの会話をアーカイブする(新しい9月2025日)

``````text
// 会話アーカイブを入手
async function getConversationArchives(userId) {
  const response = await fetch(
    `https://api.zoom.us/v2/users/${userId}/conversation_archive`,
    {
      headers: { 'Authorization': `Bearer ${accessToken}` }
    }
  );
  
  return response.json();
}
``````

---

## 共通統合パターン

### パターン1:ポストミーティングサマリーパイプライン

``````text
// 1. ミーティングエンドを聴く
webhooks.on('meeting.ended', async (meeting) => {
  // 2. 準備が整えるトランスクリプトを待ちます(または webhook を使用する)
  await delay(60000); // 処理時間が異なります
  
  // 3. バッチの要約
  const summary = await getMeetingSummary(meeting.uuid);
  
  // 4. 店舗・店舗
  await saveSummaryToDatabase(summary);
  await sendSummaryToParticipants(meeting.participants, summary);
});
``````

### パターン2:リアルタイムAI処理

``````text
// ライブ処理用RTMS
rtmsClient.on('transcript', async (data) => {
  // 分析のためにAIサービスに送信
  const sentiment = await analyzesentiment(data.text);
  const actionItems = await extractActionItems(data.text);
  
  // ライブダッシュボードの更新
  updateDashboard({ sentiment, actionItems });
});
``````

### パターン3:コンプライアンスのアーカイブ

``````text
// AI 生成されたコンテンツのアーカイブ
async function archiveMeetingAIContent(meetingId) {
  const [summary, transcript, archives] = await Promise.all([
    getMeetingSummary(meetingId),
    getMeetingTranscript(meetingId),
    getConversationArchives(meetingId)
  ]);
  
  await complianceStore.save({
    meetingId,
    summary,
    transcript,
    aiConversations: archives,
    archivedAt: new Date()
  });
}
``````

---

## 必要なスコープ

| 範囲 | 説明 |
|-------|-------------|
| `meeting:read:admin` | 会議データ(要約を含む)を読む |
| `recording:read:admin` | アクセス記録とトランスクリプト |
| `user:read:admin` | ユーザデータをアーカイブに読み込む |

---

## 制限事項

| 制限事項 | 補足 |
|------------|-------|
| AIコンパニオンパネル | ほとんどのパネルはAPIで利用できません |
| 管理者アクセス | エンドポイントによっては管理者権限が必要 |
| 処理時間 | 会議終了後、仮説/トランスクリプトは瞬くことはありません |
| RTMS の承認 | リアルタイムアクセスにはZoomの承認が必要です |
| ボット制限 | ミーティングSDKはボットをサポートしていません(RTMSを使用) |

---

## 参考資料

- **AI Companion API の使い方**: https://developers.zoom.us/docs/api/ai-companion/
- **会議サマリー API**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingSummary
- **クラウド録画API**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#tag/Cloud-Recording
- **RTMS ドキュメント**: https://developers.zoom.us/docs/rtms/

---

<details>
<summary>原文を開く</summary>

````text
# AI Companion Integration

Integrate with Zoom AI Companion for meeting summaries, transcripts, and AI-powered features.

## Overview

Zoom AI Companion provides AI-powered features including:
- Meeting summaries (auto-generated)
- Meeting transcripts
- Real-time transcription
- Smart recording highlights
- Conversation archives

## What's Available via API

| Feature | API Access | Method |
|---------|------------|--------|
| Meeting Summaries | ✅ Yes | REST API |
| Meeting Transcripts | ✅ Yes | REST API (Cloud Recording) |
| Real-Time Transcripts | ✅ Yes | RTMS SDK |
| AI Companion Panel | ⚠️ Limited | Archive only |
| Conversation Archives | ✅ Yes | REST API |
| AI Controls in Meeting | ✅ Yes | Meeting SDK |

## Skills Needed

| Use Case | Skills |
|----------|--------|
| AI-agent search and tool invocation over Zoom meeting context | **zoom-mcp** |
| Get meeting summaries after meeting | **zoom-rest-api** |
| Get meeting transcripts in deterministic backend pipeline | **zoom-rest-api** + **zoom-webhooks** |
| Real-time transcript streaming | **rtms** |
| Control AI features in embedded meetings | **zoom-meeting-sdk** |

## Routing Modes

- Use **zoom-rest-api** when you need deterministic backend jobs, strict retry behavior, and explicit endpoint control.
- Use **zoom-mcp** when an AI system must discover and invoke Zoom tools dynamically.
- Use both when your architecture requires stable API automation plus AI-driven retrieval and assistance.

---

## Get Meeting Summary (REST API)

### Endpoint

```
GET /v2/meetings/{meetingUUID}/meeting_summary
```

### Prerequisites

1. Meeting Summary feature enabled in account settings
2. Server-to-Server OAuth app with admin scopes
3. Meeting must have ended with summary generated

### Example

```javascript
// Get meeting summary
async function getMeetingSummary(meetingUUID) {
  // Double-encode UUID if it contains / or //
  const encodedUUID = meetingUUID.startsWith('/') 
    ? encodeURIComponent(encodeURIComponent(meetingUUID))
    : encodeURIComponent(meetingUUID);
  
  const response = await fetch(
    `https://api.zoom.us/v2/meetings/${encodedUUID}/meeting_summary`,
    {
      headers: { 'Authorization': `Bearer ${accessToken}` }
    }
  );
  
  return response.json();
}

// Response example
{
  "meeting_uuid": "abc123...",
  "meeting_id": 12345678901,
  "meeting_topic": "Weekly Team Sync",
  "meeting_start_time": "2024-01-15T10:00:00Z",
  "meeting_end_time": "2024-01-15T10:45:00Z",
  "summary_start_time": "2024-01-15T10:00:00Z",
  "summary_end_time": "2024-01-15T10:45:00Z",
  "summary_content": {
    "summary": "The team discussed Q1 roadmap priorities...",
    "next_steps": [
      "John to finalize design specs by Friday",
      "Sarah to schedule customer interviews"
    ],
    "keywords": ["roadmap", "Q1", "design", "customers"]
  }
}
```

### Important Notes

- **Admin role required**: Standard users may not have access
- **Make app admin-managed**: Resolves permission issues
- **UUID encoding**: Double-encode UUIDs starting with `/`

---

## Get Meeting Transcript (REST API)

Transcripts are accessed via the Cloud Recording API.

### Endpoint

```
GET /v2/meetings/{meetingId}/recordings
```

### Example

```javascript
async function getMeetingTranscript(meetingId) {
  const response = await fetch(
    `https://api.zoom.us/v2/meetings/${meetingId}/recordings`,
    {
      headers: { 'Authorization': `Bearer ${accessToken}` }
    }
  );
  
  const data = await response.json();
  
  // Find transcript files
  const transcriptFiles = data.recording_files.filter(
    file => file.file_type === 'TRANSCRIPT' || 
            file.file_type === 'CC' ||
            file.file_type === 'SUMMARY'
  );
  
  // Download transcript
  for (const file of transcriptFiles) {
    const transcriptResponse = await fetch(file.download_url, {
      headers: { 'Authorization': `Bearer ${accessToken}` }
    });
    
    if (file.file_extension === 'VTT') {
      const vttContent = await transcriptResponse.text();
      console.log('VTT Transcript:', vttContent);
    } else if (file.file_extension === 'JSON') {
      const jsonContent = await transcriptResponse.json();
      console.log('JSON Transcript:', jsonContent);
    }
  }
  
  return transcriptFiles;
}
```

### Transcript File Types

| File Type | Extension | Description |
|-----------|-----------|-------------|
| `TRANSCRIPT` | VTT, JSON | Full meeting transcript |
| `CC` | VTT | Closed captions |
| `SUMMARY` | JSON | AI-generated summary |

---

## Webhooks for AI Content

Listen for when AI content is ready:

```javascript
// Webhook handler
app.post('/webhook', (req, res) => {
  const { event, payload } = req.body;
  
  switch (event) {
    case 'recording.transcript_completed':
      // Transcript is ready
      console.log('Transcript ready for meeting:', payload.object.uuid);
      fetchAndStoreTranscript(payload.object.uuid);
      break;
      
    case 'recording.completed':
      // Recording processing complete (may include summary)
      console.log('Recording ready:', payload.object.uuid);
      break;
      
    case 'meeting.ended':
      // Meeting ended - summary will be generated soon
      console.log('Meeting ended:', payload.object.uuid);
      break;
  }
  
  res.sendStatus(200);
});
```

---

## Real-Time Transcripts (RTMS)

For live transcript streaming during meetings, use RTMS SDK.

### Prerequisites

- RTMS access approval from Zoom
- Server infrastructure for WebSocket connections

### Example

```javascript
import { RTMSClient } from "@zoom/rtms";

const client = new RTMSClient({
  clientId: process.env.ZOOM_CLIENT_ID,
  clientSecret: process.env.ZOOM_CLIENT_SECRET,
  secretToken: process.env.ZOOM_SECRET_TOKEN
});

// Connect to meeting
await client.joinMeeting({
  meetingUuid: meetingUUID,
  streamId: streamId,
  serverUrl: "wss://rtms.zoom.us"
});

// Listen for transcript events
client.on('transcript', (data) => {
  console.log(`[${data.speakerName}]: ${data.text}`);
  
  // Process real-time transcript
  // - Send to AI for sentiment analysis
  // - Display live captions
  // - Log for compliance
});
```

See **rtms** skill for full RTMS documentation.

---

## Meeting SDK - AI Companion Controls

Control AI Companion features in embedded meetings.

### Web SDK

```javascript
// Check if AI Companion is available
const aiCompanionStatus = ZoomMtg.getAICompanionStatus();

// AI Companion features are controlled by meeting settings
// The SDK respects account/meeting-level AI Companion settings
```

### Native SDKs (Android/iOS/Desktop)

Use `InMeetingAICompanionController`:

```java
// Android example
InMeetingAICompanionController aiController = 
    ZoomSDK.getInstance().getInMeetingService().getInMeetingAICompanionController();

// Check AI Companion status
boolean isEnabled = aiController.isAICompanionEnabled();

// Get available features
AICompanionFeature[] features = aiController.getAvailableFeatures();
// Features: QUERY, SMART_SUMMARY, SMART_RECORDING
```

```swift
// iOS example
let aiController = MobileRTC.shared().getMeetingService()?.getInMeetingAICompanionController()

if let isEnabled = aiController?.isAICompanionEnabled() {
    print("AI Companion enabled: \(isEnabled)")
}
```

### Feature Constants

| Feature | Description |
|---------|-------------|
| `QUERY` | Ask AI Companion questions |
| `SMART_SUMMARY` | Meeting summary generation |
| `SMART_RECORDING` | Smart recording highlights |

---

## Conversation Archives API

Archive AI Companion panel conversations (new September 2025).

```javascript
// Get conversation archives
async function getConversationArchives(userId) {
  const response = await fetch(
    `https://api.zoom.us/v2/users/${userId}/conversation_archive`,
    {
      headers: { 'Authorization': `Bearer ${accessToken}` }
    }
  );
  
  return response.json();
}
```

---

## Common Integration Patterns

### Pattern 1: Post-Meeting Summary Pipeline

```javascript
// 1. Listen for meeting end
webhooks.on('meeting.ended', async (meeting) => {
  // 2. Wait for transcript to be ready (or use webhook)
  await delay(60000); // Processing time varies
  
  // 3. Fetch summary
  const summary = await getMeetingSummary(meeting.uuid);
  
  // 4. Store or distribute
  await saveSummaryToDatabase(summary);
  await sendSummaryToParticipants(meeting.participants, summary);
});
```

### Pattern 2: Real-Time AI Processing

```javascript
// Using RTMS for live processing
rtmsClient.on('transcript', async (data) => {
  // Send to your AI service for analysis
  const sentiment = await analyzesentiment(data.text);
  const actionItems = await extractActionItems(data.text);
  
  // Update live dashboard
  updateDashboard({ sentiment, actionItems });
});
```

### Pattern 3: Compliance Archival

```javascript
// Archive all AI-generated content
async function archiveMeetingAIContent(meetingId) {
  const [summary, transcript, archives] = await Promise.all([
    getMeetingSummary(meetingId),
    getMeetingTranscript(meetingId),
    getConversationArchives(meetingId)
  ]);
  
  await complianceStore.save({
    meetingId,
    summary,
    transcript,
    aiConversations: archives,
    archivedAt: new Date()
  });
}
```

---

## Required Scopes

| Scope | Description |
|-------|-------------|
| `meeting:read:admin` | Read meeting data including summaries |
| `recording:read:admin` | Access recordings and transcripts |
| `user:read:admin` | Read user data for archives |

---

## Limitations

| Limitation | Notes |
|------------|-------|
| AI Companion Panel | Most panel features NOT available via API |
| Admin access | Some endpoints require admin role |
| Processing time | Summaries/transcripts not instant after meeting |
| RTMS approval | Real-time access requires Zoom approval |
| Bot restrictions | Meeting SDK does NOT support bots (use RTMS) |

---

## Resources

- **AI Companion APIs**: https://developers.zoom.us/docs/api/ai-companion/
- **Meeting Summary API**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingSummary
- **Cloud Recording API**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#tag/Cloud-Recording
- **RTMS Documentation**: https://developers.zoom.us/docs/rtms/
````

</details>
