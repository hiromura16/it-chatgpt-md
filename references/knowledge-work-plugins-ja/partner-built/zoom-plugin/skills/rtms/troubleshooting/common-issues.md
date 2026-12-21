# よくある問題

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rtms/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rtms/troubleshooting/common-issues.md`

# よくある問題

ZoomRTMSのトラブルシューティングガイド。

## クイック診断

| シンプトム | 同様に原因 | 解決方法 |
|---------|--------------|----------|
| 接続が失敗する | 無効な署名 | 署名生成をチェックする |
| 重複接続 | スローwebhook応答 | すぐに200応答 |
| データの受信が不要 | 間違ったメディアタイプ | チェック media_type ビットマスク |
| 接続のクローズ | 心拍を逃すこと | 対応機種: msg_type 12 |
| 区分の欠陥 | 古いNode.js | アップグレードは20.3.0+ |

## 関係の問題

### Webhook 応答タイミング

**問題** : ランダムな接続、重複接続

**原因** : もし、webhookハンドラが応答に時間がかかりすぎると、Zoomの検索結果が生成されます。リトライは2つ目の接続を生成し、最初の1つ(ストリームごとに1つの接続のみ)が起動します。

**解決方法** : 処理前に200点の対応

``````text
// CORRECT
app.post('/webhook', (req, res) => {
  res.status(200).send();  // スタッフ
  
  // それから非同期的に処理して下さい
  setImmediate(() => {
    handleRTMSEvent(req.body);
  });
});

// WRONG
app.post('/webhook', async (req, res) => {
  await heavyProcessing(req.body);  // 待ち合わせしながらZoomレトリー!
  res.status(200).send();
});
``````

### 接続の防止を重複

**問題** : 同じストリームへの複数の接続

**解決方法** : アクティブなセッションを追跡:

``````text
const activeSessions = new Map();

function handleRTMSStarted(payload) {
  const streamId = payload.rtms_stream_id;
  
  if (activeSessions.has(streamId)) {
    console.log('Already connected, ignoring duplicate');
    return;
  }
  
  activeSessions.set(streamId, Date.now());
  connectToRTMS(payload);
}

function handleRTMSStopped(payload) {
  activeSessions.delete(payload.rtms_stream_id);
}
``````

### 無効な署名

**問題** : ハンドシェイクは2で失敗します。 status_code 3

**原因** : 署名生成が誤り

**解決方法** : フォーマットを検証します。

``````text
// メッセージ形式:「clientId,meetingUuid,streamId」
const message = `${clientId},${meetingUuid},${streamId}`;
const signature = crypto.createHmac('sha256', clientSecret)
  .update(message)
  .digest('hex');
``````

**チェックリスト**:
- [ ] 正しい clientId を使う (アプリ名ではなく)
- [ ] 正しいクライアントを使用してSecret
- [ ] 追加のスペースはメッセージにありません
- [ ] hex 出力(ベースなし)

### 接続タイムアウト

**問題** : WebSocket接続時間外

**原因**:
- ネットワークの問題
- ファイアウォールブロックWebSocket
- サーバー URL が期限切れになりました

**解決方法**:
1. ネットワーク接続をチェック
2. ファイアウォールがWSSを使用可能にする
3. 新規のwebhookペイロード(URLをキャッシュしない)

## ハートビートの問題

### 接続は、予想外に閉じます

**問題** : 接続が閉じる ~60秒

**原因** : 心拍に反応しない

**解決方法** : 対応機種: msg_type 12 付 msg_type 13:

``````text
ws.on('message', (data) => {
  const msg = JSON.parse(data);
  
  if (msg.msg_type === 12) {
    ws.send(JSON.stringify({
      msg_type: 13,
      timestamp: msg.timestamp
    }));
  }
});
``````

**タイムアウト**:
- 信号:~60秒
- 媒体:~65秒

## メディアデータの問題

### 音声データなし

**原因**:
1. 間違った media_type 手で
2. 参加者の話はありません
3. 会議で音声が有効でない

**解決方法**:
1. Verify media_typeには、オーディオ (1) が含まれています。
``````text
   media_type: 1  // オーディオだけ
   media_type: 9  // 音声+トランスクリプト
   media_type: 32 // すべてのメディア
``````
2. 参加者が話すのを待ちます
3. ミーティングの音声設定をチェックする

### ビデオデータなし

**原因**:
1. 間違った media_type
2. ビデオが有効になっていません
3. FPS のコードが間違っている
4. 個々のビデオモードが有効にされているが、参加者のサブスクリプションは送信されません

**解決方法**:
1. にビデオを含める (2) で media_type
2. fpsでH.264を使う > 5:
``````text
   video: {
     codec: 7,        // H.264
     resolution: 2,   // HD
     fps: 25          // > 5 は H.264 を要求します
   }
``````
3. ご利用の場合 `VIDEO_SINGLE_INDIVIDUAL_STREAM` , も:
   - 購読する `PARTICIPANT_VIDEO_ON` / `PARTICIPANT_VIDEO_OFF`
   - ライブで `VIDEO_SUBSCRIPTION_REQ`を送って下さい `user_id`
   - 以前の参加者のストリームを置き換える新しいリクエストを覚えます

### 画面共有データなし

**問題** : アクティブ時でも画面共有を受けていない

**原因** : 画面共有は動画から分離

**解決方法** : DESKSHARE (4) に media_type を含ま :
``````text
media_type: 4   // 画面共有だけ
media_type: 5   // 可聴周波+スクリーンの共有
media_type: 32  // すべてのメディア
``````

### トランスクリプト言語遅延

**問題** : 転写前の起動遅延が安定化

**原因** : 言語識別(LID)が有効で、RTMSは自動検出/自動スイッチング言語です。

**解決方法** : ソース言語を設定し、固定言語が必要な場合はLIDを無効にします。
``````text
transcript: {
  content_type: 5,
  src_language: 9,   // 中国語(簡体)
  enable_lid: false  // 固定言語、自動スイッチ無し
}
``````

**語学ID**:
| ID | 中国語(簡体) |
|----|----------|
| 9 | 中国語(簡体) |
| 4 | 中国語(簡体) |
| 20 | 日系料理 |
| 21 | 韓国語 |
| 28 | スペイン語 |

リスト全体で [データ型](../references/data-types.md) を参照してください。

### 参加型ビデオイベントが到着しましたが、ビデオストリームはフォローしません

**問題** : 受取人 `PARTICIPANT_VIDEO_ON` 実際の参加者の動画フレームが届かない

**原因** : 現時点でカメラが利用できるイベントのみに通知します。データソケットを自動で切り替えて、その参加者に通知しません。

**解決方法**:

1. ビデオ媒体のソケットをと開けて下さい `VIDEO_SINGLE_INDIVIDUAL_STREAM`
2. ハンドル `PARTICIPANT_VIDEO_ON` / `PARTICIPANT_VIDEO_OFF`
3. 選択する `user_id`
4. 送信する `VIDEO_SUBSCRIPTION_REQ`
5. 待ち合わせ `VIDEO_SUBSCRIPTION_RESP`

記憶:

- 参加者のストリームは1回のみサポートされます。
- 新規登録は、以前の参加者のストリームをオーバーライドします

### ストリームは、バックエンドからきれいに閉じることはありません

**問題** : お使いのアプリは処理を終了しますが、RTMSストリームは外部の停止イベントが到着するまで開いたままです。

**解決方法** : シグナルソケットに新しい優雅なクローズコントロールメッセージを使用します。

``````text
signalingWs.send(JSON.stringify({
  msg_type: 21, // STREAM_CLOSE_REQ
  rtms_stream_id: streamId
}));
``````

治療 `STREAM_CLOSE_RESP` 承認として, その後、ローカルのクリーンアップを続行.

## SDK-Specific の問題

### 区分の欠陥

**問題** : セグメント障害でアプリがクラッシュする

**原因** : Node.js バージョン &lt; 20.3.0

**解決方法**:
``````text
# バージョンをチェックする
node --version

# nvm でアップグレード
nvm install 24
nvm use 24

# キャッシュをクリアし、再インストール
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
``````

### オーディオメタデータ ユーザIDを欠損

**問題** : `onAudioData` メタデータはスピーカー userId は含まません

**原因** : 利用する AUDIO_MIXED_STREAM (全音声を組み合わせて)

**解決方法** : スピーカーの識別のために使用 `onActiveSpeakerEvent`:
``````text
client.onActiveSpeakerEvent((timestamp, userId, userName) => {
  console.log(`Current speaker: ${userName}`);
});
``````

または使用して下さい AUDIO_MULTI_STREAMS :
``````text
client.setAudioParams({
  dataOpt: 2  // パーパニシパントストリーム
});
``````

### ビデオ パラメータは無視しました

**問題** : `setVideoParams` 効果を取らない

**原因** : 音声パラメータの後にはSDKバグ - ビデオパラメータが無視

**ワークアラウンド** : コール `setVideoParams` ビーフォア `setAudioParams` :
``````text
// コールレック・オーダー
client.setVideoParams({ codec: 7, fps: 25 });
client.setAudioParams({ codec: 4, sampleRate: 3 });
client.join(payload);
``````

### SDK 無効状態

**問題** : 「無効な状態」のエラーがオンに

**原因**:SDKは、以前のセッションからクリーンアップ

**解決方法** : 遅延のリトライ:
``````text
try {
  client.join(payload);
} catch (error) {
  if (error.message?.includes('Invalid status')) {
    console.warn('SDK cleaning up, retrying in 2s');
    
    setTimeout(() => {
      client.join(payload);
    }, 2000);
  }
}
``````

## プラットフォームの問題

### プラットフォームがサポートされていない

**問題** : SDKのインストールが失敗

**現時点でサポート**:
- ダーウィンアーム64(アップルシリコン)
- linux-x64

**対応しない**:
- ウィンドウズ
- darwin-x64 (Intel Mac) - デスクトップPC
- linux-arm64

**ワークアラウンド** : 使用 [マニュアルWebSocket](../examples/manual-websocket.md) 実装.

## ステータスコード参照

| コード | 名称 | 説明 |
|------|------|-------------|
| 0 | STATUS_OK | 成功事例 |
| 3 | STATUS_INVALID_SIGNATURE | 無効な署名 |
| 8 | STATUS_DUPLICATE_SIGNAL_REQUEST | 既に接続されている(署名) |
| 16 | STATUS_DUPLICATE_MEDIA_DATA_CONNECTION | 既に接続されている(メディア) |
| 40 | STATUS_INVALID_RTMS_SESSION_ID | 無効なRTMSセッションID |
| 43 | STATUS_INVALID_MEDIA_TRANSCRIPT_SROUCE_LANGUAGE | 無効な成績証明書のソース言語 |

リストの一覧は[データ型](../references/data-types.md)を参照してください。

## 製品固有の問題

### ビデオSDKの問題

**問題** : ビデオSDKセッションのシグネチャ検証が失敗

**原因** : SDK Key/Secret ではなく OAuth クライアント ID/Secret を使用して、または `session_id` の代わりに `meeting_uuid` を使用します。

**解決方法**:
- ビデオSDKアプリの使用 **SDKキー** (例) `clientId` ) と **SDK シークレット** (例) `clientSecret` ).
- ビデオSDKのwebhookのペイロードには、 `session_id` , NOT `meeting_uuid` が含まれています。
- HMAC 署名は使用しなければなりません `session_id` : `HMAC-SHA256(sdkSecret, "sdkKey,sessionId,streamId")`

``````text
// 製品の正しいIDを抽出する
const idValue = payload.meeting_uuid || payload.session_id;
const signature = generateSignature(clientId, idValue, streamId, clientSecret);
``````

### ウェビナーの問題

**問題** : ペイロードで `webinar_uuid` 探し

**原因** : ウェビナー固有のUUIDフィールドを期待する。

**解決方法** : Webinar RTMS のペイロードは、まだ使用しています。 `meeting_uuid` (NOT `webinar_uuid` ). これは、一般的なドッチャです. 署名, 接続フロー, プロトコルは、会議と同一です.

**問題** : 参加者を見逃す

**原因** : ウェビナー参加者は、来場者のみで参加できます。

**解決方法** : のみ **パーソニスト** RTMS で音声/ビデオストリームが使用可能であることが確認されています。 参加者のストリームは個別に利用できなくなる場合があります。 アプリケーションをパネリストストリームのみで動作するように設計します。

**問題** : RTMS をトリガーしない練習セッション

**原因** : RTMS のサポートについては、練習セッションはドキュメント化されていません。

**解決方法**: 練習会では、ウェビナーが参加者にライブを行なうとRTMSイベントが予想されます。Q&AやPollsデータはRTMSで公開されることはありません。

## サポートの利用

1. **開発者フォーラム**: https://devforum.zoom.us/
2. **GitHub の問題**: https://github.com/zoom/rtms/issues
3. **公式ドキュメント**: https://developers.zoom.us/docs/rtms/

## 次の手順

- [接続アーキテクチャ](../concepts/connection-architecture.md) - プロトコルの理解
- [ライフサイクルフロー](../concepts/lifecycle-flow.md) - 正しい接続シーケンス
- [データ型](../references/data-types.md) - すべてのステータスコードと列

---

<details>
<summary>原文を開く</summary>

````text
# Common Issues

Troubleshooting guide for Zoom RTMS.

## Quick Diagnostics

| Symptom | Likely Cause | Solution |
|---------|--------------|----------|
| Connection fails | Invalid signature | Check signature generation |
| Duplicate connections | Slow webhook response | Respond 200 immediately |
| No data received | Wrong media type | Check media_type bitmask |
| Connection closes | Missing heartbeat | Respond to msg_type 12 |
| Segmentation fault | Old Node.js | Upgrade to 20.3.0+ |

## Connection Issues

### Webhook Response Timing

**Problem**: Random disconnections, duplicate connections

**Cause**: If your webhook handler takes too long to respond, Zoom retries. The retry creates a second connection, which kicks out the first (only 1 connection allowed per stream).

**Solution**: Respond 200 IMMEDIATELY before any processing:

```javascript
// CORRECT
app.post('/webhook', (req, res) => {
  res.status(200).send();  // FIRST!
  
  // Then process asynchronously
  setImmediate(() => {
    handleRTMSEvent(req.body);
  });
});

// WRONG
app.post('/webhook', async (req, res) => {
  await heavyProcessing(req.body);  // Zoom retries while waiting!
  res.status(200).send();
});
```

### Duplicate Connection Prevention

**Problem**: Multiple connections to same stream

**Solution**: Track active sessions:

```javascript
const activeSessions = new Map();

function handleRTMSStarted(payload) {
  const streamId = payload.rtms_stream_id;
  
  if (activeSessions.has(streamId)) {
    console.log('Already connected, ignoring duplicate');
    return;
  }
  
  activeSessions.set(streamId, Date.now());
  connectToRTMS(payload);
}

function handleRTMSStopped(payload) {
  activeSessions.delete(payload.rtms_stream_id);
}
```

### Invalid Signature

**Problem**: Handshake fails with status_code 3

**Cause**: Signature generation incorrect

**Solution**: Verify format:

```javascript
// Message format: "clientId,meetingUuid,streamId"
const message = `${clientId},${meetingUuid},${streamId}`;
const signature = crypto.createHmac('sha256', clientSecret)
  .update(message)
  .digest('hex');
```

**Checklist**:
- [ ] Using correct clientId (not app name)
- [ ] Using correct clientSecret
- [ ] No extra spaces in message
- [ ] Using hex output (not base64)

### Connection Timeout

**Problem**: WebSocket connection times out

**Causes**:
- Network issues
- Firewall blocking WebSocket
- Server URL expired

**Solution**:
1. Check network connectivity
2. Ensure firewall allows WSS
3. Use fresh webhook payload (don't cache URLs)

## Heartbeat Issues

### Connection Closes Unexpectedly

**Problem**: Connection closes after ~60 seconds

**Cause**: Not responding to heartbeat

**Solution**: Respond to msg_type 12 with msg_type 13:

```javascript
ws.on('message', (data) => {
  const msg = JSON.parse(data);
  
  if (msg.msg_type === 12) {
    ws.send(JSON.stringify({
      msg_type: 13,
      timestamp: msg.timestamp
    }));
  }
});
```

**Timeouts**:
- Signaling: ~60 seconds
- Media: ~65 seconds

## Media Data Issues

### No Audio Data

**Causes**:
1. Wrong media_type in handshake
2. No participants speaking
3. Audio not enabled in meeting

**Solution**:
1. Verify media_type includes AUDIO (1):
   ```javascript
   media_type: 1  // Just audio
   media_type: 9  // Audio + Transcript
   media_type: 32 // All media
   ```
2. Wait for participant to speak
3. Check meeting audio settings

### No Video Data

**Causes**:
1. Wrong media_type
2. No video enabled
3. Wrong codec for FPS
4. Individual video mode enabled but no participant subscription sent

**Solution**:
1. Include VIDEO (2) in media_type
2. Use H.264 for fps > 5:
   ```javascript
   video: {
     codec: 7,        // H.264
     resolution: 2,   // HD
     fps: 25          // > 5 requires H.264
   }
   ```
3. If using `VIDEO_SINGLE_INDIVIDUAL_STREAM`, also:
   - subscribe to `PARTICIPANT_VIDEO_ON` / `PARTICIPANT_VIDEO_OFF`
   - send `VIDEO_SUBSCRIPTION_REQ` with a live `user_id`
   - remember a new request replaces the previous participant stream

### No Screen Share Data

**Problem**: Not receiving screen share even when active

**Cause**: Screen share is SEPARATE from video

**Solution**: Include DESKSHARE (4) in media_type:
```javascript
media_type: 4   // Just screen share
media_type: 5   // Audio + screen share
media_type: 32  // All media
```

### Transcript Language Delay

**Problem**: noticeable startup delay before transcription stabilizes

**Cause**: Language Identification (LID) is enabled and RTMS is auto-detecting / auto-switching languages

**Solution**: Set a source language and disable LID when you want a fixed language:
```javascript
transcript: {
  content_type: 5,
  src_language: 9,   // English
  enable_lid: false  // Fixed language, no auto-switch
}
```

**Language IDs**:
| ID | Language |
|----|----------|
| 9 | English |
| 4 | Chinese (Simplified) |
| 20 | Japanese |
| 21 | Korean |
| 28 | Spanish |

See [Data Types](../references/data-types.md#transcript-languages) for full list.

### Participant Video Events Arrive But No Video Stream Follows

**Problem**: You receive `PARTICIPANT_VIDEO_ON`, but no actual participant video frames arrive.

**Cause**: Those events only tell you whose camera is currently available. They do not automatically switch the data socket to that participant.

**Solution**:

1. open the video media socket with `VIDEO_SINGLE_INDIVIDUAL_STREAM`
2. handle `PARTICIPANT_VIDEO_ON` / `PARTICIPANT_VIDEO_OFF`
3. choose one `user_id`
4. send `VIDEO_SUBSCRIPTION_REQ`
5. wait for `VIDEO_SUBSCRIPTION_RESP`

Also remember:

- only one participant stream is supported at a time
- a newer subscription overrides the previous participant stream

### Stream Never Closes Cleanly From Backend

**Problem**: Your app finishes processing, but the RTMS stream remains open until external stop events arrive.

**Solution**: Use the new graceful-close control message on the signaling socket:

```javascript
signalingWs.send(JSON.stringify({
  msg_type: 21, // STREAM_CLOSE_REQ
  rtms_stream_id: streamId
}));
```

Treat `STREAM_CLOSE_RESP` as acknowledgement, then continue with local cleanup.

## SDK-Specific Issues

### Segmentation Fault

**Problem**: App crashes with segmentation fault

**Cause**: Node.js version < 20.3.0

**Solution**:
```bash
# Check version
node --version

# Upgrade with nvm
nvm install 24
nvm use 24

# Clear cache and reinstall
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

### Audio Metadata Missing userId

**Problem**: `onAudioData` metadata doesn't include speaker userId

**Cause**: Using AUDIO_MIXED_STREAM (all audio combined)

**Solution**: Use `onActiveSpeakerEvent` for speaker identification:
```javascript
client.onActiveSpeakerEvent((timestamp, userId, userName) => {
  console.log(`Current speaker: ${userName}`);
});
```

Or use AUDIO_MULTI_STREAMS:
```javascript
client.setAudioParams({
  dataOpt: 2  // Per-participant streams
});
```

### Video Parameters Ignored

**Problem**: `setVideoParams` not taking effect

**Cause**: SDK bug - video params ignored after audio params

**Workaround**: Call `setVideoParams` BEFORE `setAudioParams`:
```javascript
// CORRECT ORDER
client.setVideoParams({ codec: 7, fps: 25 });
client.setAudioParams({ codec: 4, sampleRate: 3 });
client.join(payload);
```

### SDK Invalid State

**Problem**: "Invalid status" error on join

**Cause**: SDK still cleaning up from previous session

**Solution**: Retry with delay:
```javascript
try {
  client.join(payload);
} catch (error) {
  if (error.message?.includes('Invalid status')) {
    console.warn('SDK cleaning up, retrying in 2s');
    
    setTimeout(() => {
      client.join(payload);
    }, 2000);
  }
}
```

## Platform Issues

### Platform Not Supported

**Problem**: SDK installation fails

**Currently Supported**:
- darwin-arm64 (Apple Silicon)
- linux-x64

**Not Yet Supported**:
- Windows
- darwin-x64 (Intel Mac)
- linux-arm64

**Workaround**: Use [Manual WebSocket](../examples/manual-websocket.md) implementation.

## Status Code Reference

| Code | Name | Description |
|------|------|-------------|
| 0 | STATUS_OK | Success |
| 3 | STATUS_INVALID_SIGNATURE | Invalid signature |
| 8 | STATUS_DUPLICATE_SIGNAL_REQUEST | Already connected (signaling) |
| 16 | STATUS_DUPLICATE_MEDIA_DATA_CONNECTION | Already connected (media) |
| 40 | STATUS_INVALID_RTMS_SESSION_ID | Invalid RTMS session ID |
| 43 | STATUS_INVALID_MEDIA_TRANSCRIPT_SROUCE_LANGUAGE | Invalid transcript source language |

See [Data Types](../references/data-types.md) for complete list.

## Product-Specific Issues

### Video SDK Issues

**Problem**: Signature validation fails for Video SDK sessions

**Cause**: Using OAuth Client ID/Secret instead of SDK Key/Secret, or using `meeting_uuid` instead of `session_id`.

**Solution**:
- Video SDK apps use **SDK Key** (as `clientId`) and **SDK Secret** (as `clientSecret`).
- Video SDK webhook payloads contain `session_id`, NOT `meeting_uuid`.
- The HMAC signature must use `session_id`: `HMAC-SHA256(sdkSecret, "sdkKey,sessionId,streamId")`

```javascript
// Extract the correct ID based on product
const idValue = payload.meeting_uuid || payload.session_id;
const signature = generateSignature(clientId, idValue, streamId, clientSecret);
```

### Webinar Issues

**Problem**: Looking for `webinar_uuid` in the payload

**Cause**: Expecting a webinar-specific UUID field.

**Solution**: Webinar RTMS payloads still use `meeting_uuid` (NOT `webinar_uuid`). This is a common gotcha. The signature, connection flow, and protocol are identical to meetings.

**Problem**: Missing attendee streams in webinars

**Cause**: Webinar attendees are view-only participants.

**Solution**: Only **panelist** audio/video streams are confirmed to be available via RTMS. Attendee streams may not be available individually. Design your application to work with panelist streams only.

**Problem**: Practice session not triggering RTMS

**Cause**: Practice sessions are not documented for RTMS support.

**Solution**: RTMS events are expected when the webinar goes live to attendees, not during practice sessions. Q&A and Polls data are also not exposed via RTMS.

## Getting Help

1. **Developer Forum**: https://devforum.zoom.us/
2. **GitHub Issues**: https://github.com/zoom/rtms/issues
3. **Official Docs**: https://developers.zoom.us/docs/rtms/

## Next Steps

- **[Connection Architecture](../concepts/connection-architecture.md)** - Understand the protocol
- **[Lifecycle Flow](../concepts/lifecycle-flow.md)** - Correct connection sequence
- **[Data Types](../references/data-types.md)** - All status codes and enums
````

</details>
