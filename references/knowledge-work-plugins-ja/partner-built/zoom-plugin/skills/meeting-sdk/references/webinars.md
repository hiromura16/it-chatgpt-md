# 会議SDK - Webinars

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/references/webinars.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/references/webinars.md`

# 会議SDK - Webinars

ミーティングSDKを使用したウェビナー体験を埋め込む

## 概要

ミーティングSDKは、会議だけでなく、ウェビナーに参加できます。このガイドでは、ウェビナー固有の機能や検討について説明します。

## ウェビナー対会議

| 機能 | 会議 | ウェビナー |
|---------|---------|---------|
| 定員 | 100-1000 | 500-50,000 |
| 参加する役割 | Host, co-host, participant | Host, panelist, attendee |
| 出席者のビデオ | はい | なし(ビューのみ) |
| 出席の音声 | はい | 手を無理に上げて |
| Q&A | いいえ | はい |
| 参加申込 | 任意 | シェア |
| 練習セッション | いいえ | はい |

## Webinars に参加する

### Web SDK の

``````text
const client = ZoomMtgEmbedded.createClient();

await client.init({
  zoomAppRoot: document.getElementById('meetingSDKElement'),
  language: 'en-US',
});

// ウェビナーに参加(会議として同じ)
await client.join({
  sdkKey: SDK_KEY,
  signature: signature,
  meetingNumber: webinarId,  // ウェビナーID
  userName: 'Attendee Name',
  userEmail: 'attendee@example.com',  // 参加登録に必要な事項
  passWord: password,
  tk: registrantToken,  // 会員登録が必要
});
``````

### 参加登録トークン

ウェビナーが登録を要求する場合:

``````text
// 1. API を最初に登録する
const response = await axios.post(
  `https://api.zoom.us/v2/webinars/${webinarId}/registrants`,
  {
    email: 'attendee@example.com',
    first_name: 'John',
    last_name: 'Doe'
  },
  { headers: { 'Authorization': `Bearer ${accessToken}` }}
);

// 2. 正規トークンを入手
const registrantToken = response.data.registrant_id;

// 3. 参加時にトークンを使用する
await client.join({
  // ... 他のパラム
  tk: registrantToken,
});
``````

### ネイティブ SDK (ネイティブSDK) iOS/Android/Windows )

``````text
// iOS - ウェビナーに参加する
let joinParam = ZoomSDKJoinWebinarParam()
joinParam.webinarNumber = webinarNumber
joinParam.userName = "Attendee"
joinParam.userEmail = "attendee@example.com"
joinParam.webinarPassword = password
joinParam.webinarToken = registrantToken  // 登録済みの場合

meetingService.joinWebinar(with: joinParam)
``````

``````text
// アンドロイド - Webinarに参加する
val joinParams = JoinMeetingParams().apply {
    meetingNo = webinarId
    displayName = "Attendee"
    password = webinarPassword
}

// Webinar は、同じjoinMeeting API を使用します。
meetingService.joinMeetingWithParams(context, joinParams, JoinMeetingOptions())
``````

## 出席者対パネリスト

### 役割の検出

``````text
// Web SDK の
client.on('user-updated', (payload) => {
  const { userId } = payload;
  const user = client.getUser(userId);
  
  // チェックロール
  if (user.isHost) {
    console.log('User is host');
  } else if (user.userRole === 'panelist') {
    console.log('User is panelist');
  } else {
    console.log('User is attendee');
  }
});
``````

### 参加者の制限

ウェビナーの出席者は、制限された機能を持っています。

| 対応 | 参加できますか? |
|--------|------------------|
| ビデオを見る | はい |
| 送信ビデオ | いいえ |
| 音声を聴く | はい |
| 自家を無事に | なし(推奨) |
| チャットを送信 | パネリスト/エビオーネ(有効) |
| Q&A を依頼 | はい |
| ライズハンド | はい |

## Q&Aの特徴

### Web SDK Q&A の使い方

``````text
// Q&Aが有効になっているかどうかチェック
const qaClient = client.getQAClient();
const isQAEnabled = qaClient.isQAEnabled();

// 質問をしてください
await qaClient.askQuestion('What is the pricing?', false);  // false = パブリック

// 質問に答える(パンリスト/ホストのみ)
await qaClient.answerQuestion(questionId, 'The pricing is...');

// 質問を投稿する
const questions = qaClient.getAllQuestions();
questions.forEach(q => {
  console.log(`Q: ${q.text}`);
  console.log(`A: ${q.answerText || 'Unanswered'}`);
});

// Q&Aイベント
client.on('question-created', (payload) => {
  console.log('New question:', payload.question.text);
});

client.on('answer-created', (payload) => {
  console.log('Answer:', payload.answer.text);
});
``````

### ネイティブSDK Q&A

``````text
// iOS
let qaController = meetingService.getWebinarQAController()

// 質問を依頼
qaController?.askQuestion("What is the pricing?", isAnonymous: false)

// 質問をします。 (ホスト/パネリスト)
let questions = qaController?.getAllQuestionList()
``````

## ライズハンド

### Web SDK の

``````text
// ライズハンド
client.raiseHand();

// 低い手
client.lowerHand();

// ステータスの確認
const myself = client.getCurrentUser();
console.log('Hand raised:', myself.bRaiseHand);

// イベント情報
client.on('user-updated', (payload) => {
  if (payload.bRaiseHand !== undefined) {
    console.log(`${payload.userId} ${payload.bRaiseHand ? 'raised' : 'lowered'} hand`);
  }
});
``````

### ネイティブSDK

``````text
// iOS
let webinarController = meetingService.getWebinarController()
webinarController?.raiseHand()
webinarController?.lowerHand()
``````

## プロモーション/デモ参加者

主催者は、パネリストに出席者を宣伝することができます。

``````text
// Web SDK(ホストのみ)
const webinarClient = client.getWebinarClient();

// パネリストへのプロモーション(ビデオ/オーディオを使用できます)
await webinarClient.promoteAttendee(userId);

// 参加者に戻ってデモ
await webinarClient.demoteAttendee(userId);

// 出席者を話すことを可能にします(一時停止)
await webinarClient.allowAttendeeTalk(userId);
await webinarClient.disallowAttendeeTalk(userId);
``````

## ポーリング

### Web SDK のポーリング

``````text
// クライアントをポーリングする
const pollingClient = client.getPollingClient();

// ポーリングが利用可能なかどうかをチェック
const isAvailable = pollingClient.isPollingEnabled();

// 投票依頼書(添付)を提出
await pollingClient.submitPollAnswer(pollId, [
  { questionId: 'q1', answerIds: ['a1'] }
]);

// 有料イベント
client.on('poll-started', (payload) => {
  console.log('Poll started:', payload.poll);
  displayPoll(payload.poll);
});

client.on('poll-ended', (payload) => {
  console.log('Poll ended');
});
``````

## 練習セッション

ウェビナーが起動する前に、ホストは練習セッションを実行できます。

``````text
// 練習セッションの検出
client.on('meeting-status-changed', (payload) => {
  if (payload.status === 'practice') {
    console.log('In practice session - attendees cannot join yet');
  } else if (payload.status === 'webinar') {
    console.log('Webinar is live');
  }
});
``````

## Webinars でチャット

チャット権限は、webinars で異なります。

``````text
// チャット特典
const chatClient = client.getChatClient();
const privilege = chatClient.getPrivilege();

// 特権値:
// 1 = 1 つ
// 2 = ホストとパネリストのみ 
// 3 = 誰もが公に
// 4 = 誰もが公に、個人的に

// パネリスト(アテンディー)に送信
await chatClient.send('Question about pricing', /* すべてのパネリストに*/);

// 全員に送信(許可されている場合)
await chatClient.sendToAll('Hello everyone!');
``````

## ウェビナー・スペクフィック・イベント

``````text
// Web SDKイベント
client.on('webinar-invite', (payload) => {
  // 参加者は、パネリストになるように招待
});

client.on('webinar-depromote', (payload) => {
  // パネリストからアテンペまでデモ
});

client.on('webinar-allow-attendee-chat', (payload) => {
  // チャット権限変更
});

client.on('webinar-attendee-status', (payload) => {
  // 参加者数の更新
  console.log('Attendees:', payload.attendeeCount);
});
``````

## 推奨事項

### 大型ウェビナー用

1. **障がい者ビデオ** - すでにWebinarsのデフォルト
2. **チャットではなくQ&Aを使う** - 大規模なオーディエンスのために組織されている
3. **事前参加登録者** - より良い追跡と制御
4. **練習セッションでのテスト** - ライブ前のセットアップの確認

### UIの検討

``````text
// 役割に基づいてUIを調整する
function setupUI(role) {
  if (role === 'attendee') {
    // ビデオコントロールを隠す(動画を送信できません)
    hideElement('#videoControls');
    
    // Q&Aと手を上げてみる
    showElement('#qaPanel');
    showElement('#raiseHandButton');
    
    // 不可解な(未進)
    disableElement('#unmuteButton');
  } else if (role === 'panelist' || role === 'host') {
    // 完全な制御
    showAllControls();
  }
}
``````

## 参考資料

- **Webinar API の使い方**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#tag/Webinars
- **SDKウェビナー**: https://developers.zoom.us/docs/meeting-sdk/web/webinar/
- **開発者フォーラム**: https://devforum.zoom.us/

---

<details>
<summary>原文を開く</summary>

````text
# Meeting SDK - Webinars

Embed webinar experiences using Meeting SDK.

## Overview

Meeting SDK can join webinars, not just meetings. This guide covers webinar-specific features and considerations.

## Webinar vs Meeting

| Feature | Meeting | Webinar |
|---------|---------|---------|
| Max participants | 100-1000 | 500-50,000 |
| Participant roles | Host, co-host, participant | Host, panelist, attendee |
| Attendee video | Yes | No (view-only) |
| Attendee audio | Yes | Raise hand to unmute |
| Q&A | No | Yes |
| Registration | Optional | Common |
| Practice session | No | Yes |

## Joining Webinars

### Web SDK

```javascript
const client = ZoomMtgEmbedded.createClient();

await client.init({
  zoomAppRoot: document.getElementById('meetingSDKElement'),
  language: 'en-US',
});

// Join webinar (same as meeting)
await client.join({
  sdkKey: SDK_KEY,
  signature: signature,
  meetingNumber: webinarId,  // Webinar ID
  userName: 'Attendee Name',
  userEmail: 'attendee@example.com',  // Required for registration
  passWord: password,
  tk: registrantToken,  // If registration required
});
```

### Registration Token

If the webinar requires registration:

```javascript
// 1. Register via API first
const response = await axios.post(
  `https://api.zoom.us/v2/webinars/${webinarId}/registrants`,
  {
    email: 'attendee@example.com',
    first_name: 'John',
    last_name: 'Doe'
  },
  { headers: { 'Authorization': `Bearer ${accessToken}` }}
);

// 2. Get registrant token
const registrantToken = response.data.registrant_id;

// 3. Use token when joining
await client.join({
  // ... other params
  tk: registrantToken,
});
```

### Native SDKs (iOS/Android/Windows)

```swift
// iOS - Join webinar
let joinParam = ZoomSDKJoinWebinarParam()
joinParam.webinarNumber = webinarNumber
joinParam.userName = "Attendee"
joinParam.userEmail = "attendee@example.com"
joinParam.webinarPassword = password
joinParam.webinarToken = registrantToken  // If registered

meetingService.joinWebinar(with: joinParam)
```

```kotlin
// Android - Join webinar
val joinParams = JoinMeetingParams().apply {
    meetingNo = webinarId
    displayName = "Attendee"
    password = webinarPassword
}

// Webinar uses same joinMeeting API
meetingService.joinMeetingWithParams(context, joinParams, JoinMeetingOptions())
```

## Attendee vs Panelist

### Role Detection

```javascript
// Web SDK
client.on('user-updated', (payload) => {
  const { userId } = payload;
  const user = client.getUser(userId);
  
  // Check role
  if (user.isHost) {
    console.log('User is host');
  } else if (user.userRole === 'panelist') {
    console.log('User is panelist');
  } else {
    console.log('User is attendee');
  }
});
```

### Attendee Limitations

Attendees in webinars have restricted capabilities:

| Action | Attendee Can Do? |
|--------|------------------|
| View video | Yes |
| Send video | No |
| Listen to audio | Yes |
| Unmute self | No (must be promoted) |
| Send chat | To panelists/everyone (if enabled) |
| Ask Q&A | Yes |
| Raise hand | Yes |

## Q&A Feature

### Web SDK Q&A

```javascript
// Check if Q&A is enabled
const qaClient = client.getQAClient();
const isQAEnabled = qaClient.isQAEnabled();

// Ask a question
await qaClient.askQuestion('What is the pricing?', false);  // false = public

// Answer a question (panelist/host only)
await qaClient.answerQuestion(questionId, 'The pricing is...');

// Get all questions
const questions = qaClient.getAllQuestions();
questions.forEach(q => {
  console.log(`Q: ${q.text}`);
  console.log(`A: ${q.answerText || 'Unanswered'}`);
});

// Q&A events
client.on('question-created', (payload) => {
  console.log('New question:', payload.question.text);
});

client.on('answer-created', (payload) => {
  console.log('Answer:', payload.answer.text);
});
```

### Native SDK Q&A

```swift
// iOS
let qaController = meetingService.getWebinarQAController()

// Ask question
qaController?.askQuestion("What is the pricing?", isAnonymous: false)

// Get questions (host/panelist)
let questions = qaController?.getAllQuestionList()
```

## Raise Hand

### Web SDK

```javascript
// Raise hand
client.raiseHand();

// Lower hand
client.lowerHand();

// Check status
const myself = client.getCurrentUser();
console.log('Hand raised:', myself.bRaiseHand);

// Event
client.on('user-updated', (payload) => {
  if (payload.bRaiseHand !== undefined) {
    console.log(`${payload.userId} ${payload.bRaiseHand ? 'raised' : 'lowered'} hand`);
  }
});
```

### Native SDK

```swift
// iOS
let webinarController = meetingService.getWebinarController()
webinarController?.raiseHand()
webinarController?.lowerHand()
```

## Promote/Demote Attendees

Hosts can promote attendees to panelists:

```javascript
// Web SDK (host only)
const webinarClient = client.getWebinarClient();

// Promote to panelist (allows video/audio)
await webinarClient.promoteAttendee(userId);

// Demote back to attendee
await webinarClient.demoteAttendee(userId);

// Allow attendee to talk (temporary unmute)
await webinarClient.allowAttendeeTalk(userId);
await webinarClient.disallowAttendeeTalk(userId);
```

## Polling

### Web SDK Polling

```javascript
// Get polling client
const pollingClient = client.getPollingClient();

// Check if polling available
const isAvailable = pollingClient.isPollingEnabled();

// Submit poll answer (attendee)
await pollingClient.submitPollAnswer(pollId, [
  { questionId: 'q1', answerIds: ['a1'] }
]);

// Poll events
client.on('poll-started', (payload) => {
  console.log('Poll started:', payload.poll);
  displayPoll(payload.poll);
});

client.on('poll-ended', (payload) => {
  console.log('Poll ended');
});
```

## Practice Session

Before a webinar starts, hosts can run a practice session:

```javascript
// Detect practice session
client.on('meeting-status-changed', (payload) => {
  if (payload.status === 'practice') {
    console.log('In practice session - attendees cannot join yet');
  } else if (payload.status === 'webinar') {
    console.log('Webinar is live');
  }
});
```

## Chat in Webinars

Chat permissions differ in webinars:

```javascript
// Get chat privilege
const chatClient = client.getChatClient();
const privilege = chatClient.getPrivilege();

// privilege values:
// 1 = No one
// 2 = Host and panelists only  
// 3 = Everyone publicly
// 4 = Everyone publicly and privately

// Send to panelists (attendee)
await chatClient.send('Question about pricing', /* to all panelists */);

// Send to everyone (if allowed)
await chatClient.sendToAll('Hello everyone!');
```

## Webinar-Specific Events

```javascript
// Web SDK events
client.on('webinar-invite', (payload) => {
  // Attendee invited to become panelist
});

client.on('webinar-depromote', (payload) => {
  // Demoted from panelist to attendee
});

client.on('webinar-allow-attendee-chat', (payload) => {
  // Chat permissions changed
});

client.on('webinar-attendee-status', (payload) => {
  // Attendee count updated
  console.log('Attendees:', payload.attendeeCount);
});
```

## Best Practices

### For Large Webinars

1. **Disable attendee video** - Already default for webinars
2. **Use Q&A instead of chat** - More organized for large audiences
3. **Pre-register attendees** - Better tracking and control
4. **Test with practice session** - Verify setup before going live

### UI Considerations

```javascript
// Adjust UI based on role
function setupUI(role) {
  if (role === 'attendee') {
    // Hide video controls (can't send video)
    hideElement('#videoControls');
    
    // Show Q&A and raise hand
    showElement('#qaPanel');
    showElement('#raiseHandButton');
    
    // Disable unmute (until promoted)
    disableElement('#unmuteButton');
  } else if (role === 'panelist' || role === 'host') {
    // Full controls
    showAllControls();
  }
}
```

## Resources

- **Webinar API**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#tag/Webinars
- **Meeting SDK Webinar**: https://developers.zoom.us/docs/meeting-sdk/web/webinar/
- **Developer Forum**: https://devforum.zoom.us/
````

</details>
