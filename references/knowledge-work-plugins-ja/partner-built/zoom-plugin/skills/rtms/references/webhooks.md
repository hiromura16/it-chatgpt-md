# RTMS - Webhooks の使い方

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rtms/references/webhooks.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rtms/references/webhooks.md`

# RTMS - Webhooks の使い方

RTMS関連のWebhookイベントと構成。

## 臨床:200のインメディアテルを答えて下さい!

**ランダムな切断の原因:**

Webhookハンドラが応答に時間がかかりすぎると、Zoomは失敗とレトリーを想定しています。リトライは2つ目の接続を作成します。最初の接続(ストリームごとに1つの接続のみ)が始まります。

``````text
// CORRECT: 最初に応答, プロセス非同期
app.post('/webhook', (req, res) => {
  res.status(200).send();  // インフォメーション
  
  // それから非同期的に処理して下さい
  handleRTMSEvent(req.body);
});

// WRONG: 応答する前に処理
app.post('/webhook', async (req, res) => {
  await heavyProcessing(req.body);  // 待ち合わせ時にZoomが再試すことができます!
  res.status(200).send();
});
``````

## URL 検証チャレンジ

Webhook URL の設定時に、Zoom は検証チャレンジを送信します。

``````text
app.post('/webhook', (req, res) => {
  const { event, payload } = req.body;
  
  // URL の検証を処理します
  if (event === 'endpoint.url_validation') {
    const hash = crypto
      .createHmac('sha256', process.env.ZOOM_SECRET_TOKEN)
      .update(payload.plainToken)
      .digest('hex');
    
    return res.json({ 
      plainToken: payload.plainToken, 
      encryptedToken: hash 
    });
  }
  
  res.status(200).send();
  // ... 他のイベントを扱います
});
``````

## イベント情報

### meeting.rtms_started

RTMS ストリームがミーティングの準備ができたら、送信してください。

``````text
{
  "event": "meeting.rtms_started",
  "payload": {
    "account_id": "account_id",
    "object": {
      "meeting_id": "meeting_id",
      "meeting_uuid": "meeting_uuid",
      "host_id": "host_user_id",
      "rtms_stream_id": "stream_id",
      "server_urls": "wss://rtms-sjc1.zoom.us/...",
      "signature": "auth_signature"
    }
  }
}
``````

### meeting.rtms_stopped

RTMS ストリームが終了したときに送信される。

``````text
{
  "event": "meeting.rtms_stopped",
  "payload": {
    "account_id": "account_id",
    "object": {
      "meeting_id": "meeting_id",
      "rtms_stream_id": "stream_id"
    }
  }
}
``````

### webinar.rtms_started

RTMS ストリームが webinar の準備ができているときに送信.

``````text
{
  "event": "webinar.rtms_started",
  "payload": {
    "account_id": "account_id",
    "object": {
      "meeting_id": "meeting_id",
      "meeting_uuid": "meeting_uuid",
      "host_id": "host_user_id",
      "rtms_stream_id": "stream_id",
      "server_urls": "wss://rtms-sjc1.zoom.us/...",
      "signature": "auth_signature"
    }
  }
}
``````

> **重要** : Webinar のペイロードは、 `meeting_uuid` ではなく `webinar_uuid` を使用します。署名と接続フローは、会議と同一です。

**ウェビナー固有の検討:**
- **パーソナリスト** : パネリストにフルオーディオ/ビデオストリームが利用できます。
- **参加学生** : 参加者のみの閲覧、個人ストリームは利用できません。
- **練習セッション** : RTMS のドキュメントは行いません。
- **Q&A/ポール** : RTMS で公開されていない

### webinar.rtms_stopped

RTMS ストリームが webinar の終了時に送信される。

``````text
{
  "event": "webinar.rtms_stopped",
  "payload": {
    "account_id": "account_id",
    "object": {
      "meeting_id": "meeting_id",
      "rtms_stream_id": "stream_id"
    }
  }
}
``````

### session.rtms_started

RTMS ストリームがビデオ SDK セッションの準備ができたら、送信します。

``````text
{
  "event": "session.rtms_started",
  "payload": {
    "account_id": "account_id",
    "object": {
      "session_id": "session_id",
      "rtms_stream_id": "stream_id",
      "server_urls": "wss://rtms-sjc1.zoom.us/...",
      "signature": "auth_signature"
    }
  }
}
``````

> **重要** : ビデオSDKのペイロードの使用 `session_id` 代わりに `meeting_uuid` . HMAC署名は使用しなければなりません `session_id` の場所に `meeting_uuid` .

**ビデオSDK固有の検討:**
- 利用方法 **SDKキー/シークレット** (認証の OAuth クライアント ID/Secret ではなく)
- Zoomマーケットプレイスでは、 **ビデオSDKアプリ** (一般アプリではありません) が必要です。
- 接続すると、WebSocketプロトコルはミーティングと同一です。

### session.rtms_stopped

RTMS ストリームがビデオ SDK セッションで終了したときに送信されます。

``````text
{
  "event": "session.rtms_stopped",
  "payload": {
    "account_id": "account_id",
    "object": {
      "session_id": "session_id",
      "rtms_stream_id": "stream_id"
    }
  }
}
``````

### 画面共有イベント(ビア msg_type 5)

参加者がスタート/ストップ画面共有時に`SHARING_START`と`SHARING_STOP`イベントを受け取ります。

## ペイロードフィールド

| 項目 | 説明 |
|-------|-------------|
| `rtms_stream_id` | 独自のストリーム識別子 |
| `server_urls` | WebSocket シグナル伝達サーバー URL |
| `meeting_uuid` | 独自の識別子を会議(署名が必要) |
| `signature` | 事前入力されたauth署名(自己生成への代替) |

## サーバー URL ジオ・ルーティング

サーバー URL には、空港/地域コードが含まれます。

| コード | 所在地:東京都 |
|------|----------|
| `sjc` | サンノゼ, カリフォルニア |
| `iad` | ワシントンDC |
| `sin` | シンガポール |
| `fra` | フランクフルト, ドイツ |
| `syd` | シドニー、オーストラリア |

``````text
// サーバ URL から抽出領域
const hostname = new URL(serverUrl).hostname;  // rtms-sjc1.zoom.usの
const region = hostname.split('-')[1].replace(/[0-9]/g, '');  // sjcの
``````

**ヒント** : 制作のために、Zoomサーバと同じ領域で作業者へwebhooksをルートします。

## RTMS イベントへのサブスクライブ

### Zoomマーケットプレイス(一般アプリ - 会議およびウェビナー)

1. アプリの設定に移動
2. ナビゲート **仕様** → **交通アクセス**
3. **イベントのサブスクリプションを有効にする**
4. クリック **イベントのサブスクリプションを追加**
5. ウェビホックエンドポイントURLを入力してください
6. "rtms" を検索し、選択します。
   - `meeting.rtms_started`
   - `meeting.rtms_stopped`
   - `webinar.rtms_started`(ウェビナーの使用の場合)
   - `webinar.rtms_stopped`(ウェビナーの使用の場合)
7. **ドネ** をクリックし、**保存する** をクリックします。

### Zoomマーケットプレイス(動画SDKアプリ)

1. ビデオSDKアプリの設定
2. イベントサブスクリプションの追加:
   - `session.rtms_started`
   - `session.rtms_stopped`

### 必要なスコープ

**会議用** (特集→スコープ → スコープの追加 → 検索 "rtms"):

| 範囲 | 目的 |
|-------|---------|
| `meeting:read:meeting_audio` | アクセス会議の音声 |
| `meeting:read:meeting_video` | アクセスミーティングビデオ |
| `meeting:read:meeting_transcript` | アクセストランスクリプト |
| `meeting:read:meeting_chat` | チャットメッセージへのアクセス |

**ウェビナー**(会議スコープの追加)

| 範囲 | 目的 |
|-------|---------|
| `webinar:read:webinar_audio` | Webinar オーディオにアクセス |
| `webinar:read:webinar_video` | ウェビナービデオにアクセス |
| `webinar:read:webinar_transcript` | ウェビナートランスクリプトにアクセス |
| `webinar:read:webinar_chat` | Webinarチャットメッセージにアクセス |

**ビデオSDKの場合** : OAuth スコープではなく SDK キー/シークレット認証を使用します。

## RTMS を支えるプロダクト

| 産品展示 | スタートイベント | イベントを中止する | ペイロードID | アプリの種類 |
|---------|-------------|------------|------------|----------|
| **Zoom会議** | `meeting.rtms_started` | `meeting.rtms_stopped` | `meeting_uuid` | 一般的なアプリ |
| **Zoomウェビナー** | `webinar.rtms_started` | `webinar.rtms_stopped` | `meeting_uuid` (ノット) webinar_uuid !) | 一般的なアプリ |
| **Zoom Video SDK** | `session.rtms_started` | `session.rtms_stopped` | `session_id` | ビデオSDKアプリ |
| Zoomコンタクトセンター | `contactcenter.rtms_*` | `contactcenter.rtms_*` | Zoomドキュメントを見る | コンタクトセンターアプリ |
| Zoom電話 | `phone.rtms_*` | `phone.rtms_*` | Zoomドキュメントを見る | 一般的なアプリ |

> **重要な違い** : ミーティングとウェビナーは、OAuth認証で全般アプリを使用します。 Video SDKは、SDK Key/Secret を使用したビデオSDK App を使用しています。接続すると、WebSocketプロトコルはすべての製品間で同一です。

## 参考資料

- **イベントの参照**: https://developers.zoom.us/docs/rtms/event-reference/
- **RTMS ドキュメント**: https://developers.zoom.us/docs/rtms/

---

<details>
<summary>原文を開く</summary>

````text
# RTMS - Webhooks

RTMS-related webhook events and configuration.

## CRITICAL: Respond 200 IMMEDIATELY!

**The #1 cause of random disconnects:**

If your webhook handler takes too long to respond, Zoom assumes failure and retries. The retry creates a second connection, which kicks out your first connection (only 1 connection allowed per stream).

```javascript
// CORRECT: Respond first, process async
app.post('/webhook', (req, res) => {
  res.status(200).send();  // IMMEDIATELY!
  
  // Then process asynchronously
  handleRTMSEvent(req.body);
});

// WRONG: Processing before responding
app.post('/webhook', async (req, res) => {
  await heavyProcessing(req.body);  // Zoom may retry while waiting!
  res.status(200).send();
});
```

## URL Validation Challenge

When configuring your webhook URL, Zoom sends a validation challenge:

```javascript
app.post('/webhook', (req, res) => {
  const { event, payload } = req.body;
  
  // Handle URL validation
  if (event === 'endpoint.url_validation') {
    const hash = crypto
      .createHmac('sha256', process.env.ZOOM_SECRET_TOKEN)
      .update(payload.plainToken)
      .digest('hex');
    
    return res.json({ 
      plainToken: payload.plainToken, 
      encryptedToken: hash 
    });
  }
  
  res.status(200).send();
  // ... handle other events
});
```

## Events

### meeting.rtms_started

Sent when RTMS stream is ready for a meeting.

```json
{
  "event": "meeting.rtms_started",
  "payload": {
    "account_id": "account_id",
    "object": {
      "meeting_id": "meeting_id",
      "meeting_uuid": "meeting_uuid",
      "host_id": "host_user_id",
      "rtms_stream_id": "stream_id",
      "server_urls": "wss://rtms-sjc1.zoom.us/...",
      "signature": "auth_signature"
    }
  }
}
```

### meeting.rtms_stopped

Sent when RTMS stream ends.

```json
{
  "event": "meeting.rtms_stopped",
  "payload": {
    "account_id": "account_id",
    "object": {
      "meeting_id": "meeting_id",
      "rtms_stream_id": "stream_id"
    }
  }
}
```

### webinar.rtms_started

Sent when RTMS stream is ready for a webinar.

```json
{
  "event": "webinar.rtms_started",
  "payload": {
    "account_id": "account_id",
    "object": {
      "meeting_id": "meeting_id",
      "meeting_uuid": "meeting_uuid",
      "host_id": "host_user_id",
      "rtms_stream_id": "stream_id",
      "server_urls": "wss://rtms-sjc1.zoom.us/...",
      "signature": "auth_signature"
    }
  }
}
```

> **Important**: Webinar payloads use `meeting_uuid`, NOT `webinar_uuid`. The signature and connection flow are identical to meetings.

**Webinar-specific considerations:**
- **Panelists**: Full audio/video streams are available for panelists.
- **Attendees**: View-only participants; individual streams may not be available.
- **Practice sessions**: Not documented for RTMS.
- **Q&A/Polls**: Not exposed via RTMS.

### webinar.rtms_stopped

Sent when RTMS stream ends for a webinar.

```json
{
  "event": "webinar.rtms_stopped",
  "payload": {
    "account_id": "account_id",
    "object": {
      "meeting_id": "meeting_id",
      "rtms_stream_id": "stream_id"
    }
  }
}
```

### session.rtms_started

Sent when RTMS stream is ready for a Video SDK session.

```json
{
  "event": "session.rtms_started",
  "payload": {
    "account_id": "account_id",
    "object": {
      "session_id": "session_id",
      "rtms_stream_id": "stream_id",
      "server_urls": "wss://rtms-sjc1.zoom.us/...",
      "signature": "auth_signature"
    }
  }
}
```

> **Important**: Video SDK payloads use `session_id` instead of `meeting_uuid`. The HMAC signature must use `session_id` in place of `meeting_uuid`.

**Video SDK-specific considerations:**
- Uses **SDK Key/Secret** (not OAuth Client ID/Secret) for authentication.
- Requires a **Video SDK App** (not a General App) in Zoom Marketplace.
- Once connected, the WebSocket protocol is identical to meetings.

### session.rtms_stopped

Sent when RTMS stream ends for a Video SDK session.

```json
{
  "event": "session.rtms_stopped",
  "payload": {
    "account_id": "account_id",
    "object": {
      "session_id": "session_id",
      "rtms_stream_id": "stream_id"
    }
  }
}
```

### Screen Share Events (via msg_type 5)

Subscribe to receive `SHARING_START` and `SHARING_STOP` events when participants start/stop screen sharing.

## Payload Fields

| Field | Description |
|-------|-------------|
| `rtms_stream_id` | Unique stream identifier |
| `server_urls` | WebSocket signaling server URL |
| `meeting_uuid` | Meeting unique identifier (needed for signature) |
| `signature` | Pre-computed auth signature (alternative to self-generating) |

## Server URL Geo-Routing

Server URLs contain airport/region codes:

| Code | Location |
|------|----------|
| `sjc` | San Jose, California |
| `iad` | Washington DC |
| `sin` | Singapore |
| `fra` | Frankfurt, Germany |
| `syd` | Sydney, Australia |

```javascript
// Extract region from server URL
const hostname = new URL(serverUrl).hostname;  // rtms-sjc1.zoom.us
const region = hostname.split('-')[1].replace(/[0-9]/g, '');  // sjc
```

**Tip**: For production, route webhooks to workers in the same region as the Zoom server.

## Subscribing to RTMS Events

### In Zoom Marketplace (General App - Meetings and Webinars)

1. Go to your app settings
2. Navigate to **Features** → **Access**
3. **Enable Event Subscription**
4. Click **Add Event Subscription**
5. Enter your webhook endpoint URL
6. Search "rtms" and select:
   - `meeting.rtms_started`
   - `meeting.rtms_stopped`
   - `webinar.rtms_started` (if using webinars)
   - `webinar.rtms_stopped` (if using webinars)
7. Click **Done** then **Save**

### In Zoom Marketplace (Video SDK App)

1. Go to your Video SDK app settings
2. Add Event Subscription:
   - `session.rtms_started`
   - `session.rtms_stopped`

### Required Scopes

**For Meetings** (Features → Scopes → Add Scopes → search "rtms"):

| Scope | Purpose |
|-------|---------|
| `meeting:read:meeting_audio` | Access meeting audio |
| `meeting:read:meeting_video` | Access meeting video |
| `meeting:read:meeting_transcript` | Access transcripts |
| `meeting:read:meeting_chat` | Access chat messages |

**For Webinars** (add these in addition to meeting scopes):

| Scope | Purpose |
|-------|---------|
| `webinar:read:webinar_audio` | Access webinar audio |
| `webinar:read:webinar_video` | Access webinar video |
| `webinar:read:webinar_transcript` | Access webinar transcripts |
| `webinar:read:webinar_chat` | Access webinar chat messages |

**For Video SDK**: Uses SDK Key/Secret credentials instead of OAuth scopes.

## Products Supporting RTMS

| Product | Start Event | Stop Event | Payload ID | App Type |
|---------|-------------|------------|------------|----------|
| **Zoom Meetings** | `meeting.rtms_started` | `meeting.rtms_stopped` | `meeting_uuid` | General App |
| **Zoom Webinars** | `webinar.rtms_started` | `webinar.rtms_stopped` | `meeting_uuid` (not webinar_uuid!) | General App |
| **Zoom Video SDK** | `session.rtms_started` | `session.rtms_stopped` | `session_id` | Video SDK App |
| Zoom Contact Center | `contactcenter.rtms_*` | `contactcenter.rtms_*` | See Zoom docs | Contact Center App |
| Zoom Phone | `phone.rtms_*` | `phone.rtms_*` | See Zoom docs | General App |

> **Key differences**: Meetings and webinars use a General App with OAuth credentials. Video SDK uses a Video SDK App with SDK Key/Secret. Once connected, the WebSocket protocol is identical across all products.

## Resources

- **Event reference**: https://developers.zoom.us/docs/rtms/event-reference/
- **RTMS docs**: https://developers.zoom.us/docs/rtms/
````

</details>
