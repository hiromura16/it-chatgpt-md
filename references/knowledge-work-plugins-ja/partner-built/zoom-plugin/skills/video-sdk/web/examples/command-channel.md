# コマンド・チャネル

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/web/examples/command-channel.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/web/examples/command-channel.md`

# コマンド・チャネル

Web の参加者間のカスタムコマンドメッセージングのための完全な作業コード。

---

## 概要

コマンド・チャネルは、同じセッション内で参加者間でカスタムデータ交換を可能にします。例:
- アプリケーション固有のシグナル伝達
- セッション転送/待合室コーディネート
- リアルタイムコラボレーションデータ
- カスタム制御メッセージ

``````text
+-------------------------------------------------------------------+
|                    コマンド・チャンネル・フロー(Web) |
+-------------------------------------------------------------------+
|  セットアップ: |
|    client.join() -> Client.getCommandClient() の一覧 |
|                                                                   |
|  送信者: |
|    cmdClient.send(メッセージ) [すべての放送] |
|    cmdClient.send(メッセージ、userId) [対象] |
|                                                                   |
|  受信機: |
|    client.on('command-channel-message', callback) のコマンド |
|                                                                   |
|  重要:コマンド・チャネルはSESSION-SCOPEDです。 |
|  異なるセッションでは、スパンしません。 |
+-------------------------------------------------------------------+
``````

**ネイティブ SDK のキーの違い** : Web の使用 `getCommandClient()` (ノット) `getCmdChannel()` Linux/Windows ネイティブ SDK のような

---

## 制限事項

| 制限なし | バリュー |
|-------|-------|
| 最高のメッセージ率 | 60 メッセージ/秒 |
| 最高のメッセージ サイズ | ～1KB おすすめ |
| 信頼性 | 最善の努力(保証なし) |
| 範囲 | 同じセッションのみ |

**注意:** : コマンドは、永続化されていない - 以前のコマンドを受信しない

---

## セットアップオーダー(Critical)

`getCommandClient()` を呼び出して、リスナー AFTER `client.join()` を登録する必要があります。 セッションに参加した後に、コマンド・チャネルのサブシステムがアクティブでない。

``````text
// 参加後のすべて
await client.join(topic, jwt, userName);
const cmdClient = client.getCommandClient();
client.on('command-channel-status', (status) => { /* ... */ });
client.on('command-channel-message', (payload) => { /* ... */ });
``````

``````text
// WRONG: 参加前に登録 — コマンド・チャネルはまだアクティブでない
await client.init('en-US', 'Global', { patchJsMedia: true });
client.on('command-channel-message', handler);  // 返信メッセージはありません
await client.join(topic, jwt, userName);
``````

呼び出しなし `getCommandClient()` 参加後、コマンドチャネルは接続しず、 `command-channel-status` 火をつけない。

---

## 完全な働く例

``````text
import ZoomVideo from '@zoom/videosdk';

const client = ZoomVideo.createClient();

async function joinAndSetupCommandChannel(topic, jwt, userName) {
    // 1. 初期化
    await client.init('en-US', 'Global', { patchJsMedia: true });

    // 2. セッションに参加する
    await client.join(topic, jwt, userName);

    // 3. コマンドチャンネルをアクティブ化(参加後MUST)
    const cmdClient = client.getCommandClient();

    // 4. 接続状況を把握する
    client.on('command-channel-status', (status) => {
        console.log('Command channel status:', status);
        if (status === true) {
            console.log('Command channel connected - ready to send');
        }
    });

    // 5. コマンドの入力を解除
    client.on('command-channel-message', (payload) => {
        try {
            const data = JSON.parse(payload.text);
            console.log('Command received:', data);
            handleCommand(data);
        } catch (e) {
            console.log('Raw command received:', payload.text);
        }
    });

    return cmdClient;
}

// コマンドを送信する(セッション中の参加者全員にブロードキャスト)
function sendCommand(cmdClient, type, data) {
    const message = JSON.stringify({ type, data });
    cmdClient.send(message);
}

// 特定の参加者に送信する
function sendCommandToUser(cmdClient, userId, type, data) {
    const message = JSON.stringify({ type, data });
    cmdClient.send(message, userId);
}

// コマンドの着信処理
function handleCommand(data) {
    switch (data.type) {
        case 'ping':
            console.log('Received ping');
            break;
        case 'transfer':
            console.log('Transfer info:', data);
            break;
        default:
            console.log('Unknown command type:', data.type);
    }
}
``````

---

## イベントの参照

### command-channel-status

コマンドチャネル接続の状態が変更されたときに火をつけます。

``````text
client.on('command-channel-status', (status) => {
    // status: boolean - 接続時にtrue、切断時にfalse
    if (status) {
        // コマンドを安全に送信する
    }
});
``````

### command-channel-message

別の参加者からコマンドが受信されたときに火をつけます。

``````text
client.on('command-channel-message', (payload) => {
    // payload.text: string - コマンドメッセージのコンテンツ
    // payload.senderId: 送信者のユーザID
    const message = payload.text;
    console.log('Received:', message);
});
``````

---

## クロスプラットフォームの互換性

Web と Linux/Windows のネイティブ SDK 間でコマンドを送信する際には、

| プロパティ | Web SDK の | Linux SDK のリリース | Windows SDKの |
|----------|---------|-----------|-------------|
| チャンネルをゲット | `getCommandClient()` | `getCmdChannel()` | `getCmdChannel()` |
| 放送を送る | `cmdClient.send(msg)` | `sendCommand(nullptr, msg)` | `sendCommand(NULL, msg)` |
| ターゲットを絞る | `cmdClient.send(msg, userId)` | `sendCommand(user, msg)` | `sendCommand(user, msg)` |
| 文字列型 | JavaScript 文字列 | `const char*` (UTF-8) | `const wchar_t*` (全) |
| 受取イベント | `command-channel-message` | `onCommandReceived`コールバック | `onCommandReceived`コールバック |

JSON 文字列をクロスプラットフォームの互換性のためのメッセージ形式として使用します。

---

## よくある問題

### コマンドが受信されない

**原因** : `getCommandClient()` 参加後、または参加前に登録されたリスナーは呼び出されません。

**修正方法** : セットアップの順番が正しいことを確認します。最初に参加してから、getCommandClient() を続けてリスナーを登録します。

### コマンド・チャネル・スタタスは火を燃やさない

**原因** : `getCommandClient()` 呼ばれなかった

**修正方法** : 明示的に電話をかける必要があります `client.getCommandClient()` チャンネルをアクティブにするために参加した後。

### クロスSDKメッセージが到着しない

**原因** : 異なるSDKプラットフォーム間でバージョンの不一致やタイミングの問題

**修正方法** : サーバー側のポーリングフォールバックを追加します。
``````text
const pollTimer = setInterval(async () => {
    const res = await fetch(`/api/status/${sessionName}`);
    const data = await res.json();
    if (data.ready) {
        clearInterval(pollTimer);
        handleData(data);
    }
}, 3000);
``````

---

## 関連文書

- [セッション参加パターン](session-join-pattern.md) - セッションのセットアップ
- [イベントの処理](event-handling.md) - イベントリスナーパターン
- [Linux コマンド チャネル](../../linux/examples/command-channel.md) - Linux ネイティブ等価
- [Windowsのコマンド チャネル](../../windows/examples/command-channel.md) - Windows のネイティブ等価
- [認可](../../references/authorization.md) - JWT のホスト/ホストのためのロールタイプ

---

<details>
<summary>原文を開く</summary>

````text
# Command Channel

Complete working code for custom command messaging between participants on Web.

---

## Overview

The command channel enables custom data exchange between participants within the same session. Use cases:
- Application-specific signaling
- Session transfer / waiting room coordination
- Real-time collaboration data
- Custom control messages

```
+-------------------------------------------------------------------+
|                    COMMAND CHANNEL FLOW (Web)                      |
+-------------------------------------------------------------------+
|  Setup:                                                           |
|    client.join() -> client.getCommandClient()                     |
|                                                                   |
|  Sender:                                                          |
|    cmdClient.send(message)           [broadcast to all]           |
|    cmdClient.send(message, userId)   [targeted]                   |
|                                                                   |
|  Receiver:                                                        |
|    client.on('command-channel-message', callback)                 |
|                                                                   |
|  IMPORTANT: Command channel is SESSION-SCOPED.                    |
|  It does NOT span across different sessions.                      |
+-------------------------------------------------------------------+
```

**Key difference from native SDKs**: Web uses `getCommandClient()` (NOT `getCmdChannel()` like Linux/Windows native SDKs).

---

## Limitations

| Limit | Value |
|-------|-------|
| Max message rate | 60 messages/second |
| Max message size | ~1KB recommended |
| Reliability | Best effort (not guaranteed) |
| Scope | Same session only |

**Note**: Commands are not persisted - late joiners won't receive previous commands.

---

## Setup Order (Critical)

You MUST call `getCommandClient()` and register listeners AFTER `client.join()`. The command channel subsystem is not active until after joining a session.

```javascript
// CORRECT: Everything after join
await client.join(topic, jwt, userName);
const cmdClient = client.getCommandClient();
client.on('command-channel-status', (status) => { /* ... */ });
client.on('command-channel-message', (payload) => { /* ... */ });
```

```javascript
// WRONG: Registering before join — command channel not active yet
await client.init('en-US', 'Global', { patchJsMedia: true });
client.on('command-channel-message', handler);  // WILL NOT RECEIVE MESSAGES
await client.join(topic, jwt, userName);
```

Without calling `getCommandClient()` after join, the command channel may never connect and `command-channel-status` will never fire.

---

## Complete Working Example

```javascript
import ZoomVideo from '@zoom/videosdk';

const client = ZoomVideo.createClient();

async function joinAndSetupCommandChannel(topic, jwt, userName) {
    // 1. Initialize
    await client.init('en-US', 'Global', { patchJsMedia: true });

    // 2. Join session
    await client.join(topic, jwt, userName);

    // 3. Activate command channel (MUST be after join)
    const cmdClient = client.getCommandClient();

    // 4. Listen for connection status
    client.on('command-channel-status', (status) => {
        console.log('Command channel status:', status);
        if (status === true) {
            console.log('Command channel connected - ready to send');
        }
    });

    // 5. Listen for incoming commands
    client.on('command-channel-message', (payload) => {
        try {
            const data = JSON.parse(payload.text);
            console.log('Command received:', data);
            handleCommand(data);
        } catch (e) {
            console.log('Raw command received:', payload.text);
        }
    });

    return cmdClient;
}

// Send a command (broadcast to all participants in session)
function sendCommand(cmdClient, type, data) {
    const message = JSON.stringify({ type, data });
    cmdClient.send(message);
}

// Send to a specific participant
function sendCommandToUser(cmdClient, userId, type, data) {
    const message = JSON.stringify({ type, data });
    cmdClient.send(message, userId);
}

// Handle incoming commands
function handleCommand(data) {
    switch (data.type) {
        case 'ping':
            console.log('Received ping');
            break;
        case 'transfer':
            console.log('Transfer info:', data);
            break;
        default:
            console.log('Unknown command type:', data.type);
    }
}
```

---

## Events Reference

### command-channel-status

Fires when the command channel connection status changes.

```javascript
client.on('command-channel-status', (status) => {
    // status: boolean - true when connected, false when disconnected
    if (status) {
        // Safe to send commands now
    }
});
```

### command-channel-message

Fires when a command is received from another participant.

```javascript
client.on('command-channel-message', (payload) => {
    // payload.text: string - the command message content
    // payload.senderId: number - user ID of the sender
    const message = payload.text;
    console.log('Received:', message);
});
```

---

## Cross-Platform Compatibility

When sending commands between Web and Linux/Windows native SDKs:

| Property | Web SDK | Linux SDK | Windows SDK |
|----------|---------|-----------|-------------|
| Get channel | `getCommandClient()` | `getCmdChannel()` | `getCmdChannel()` |
| Send broadcast | `cmdClient.send(msg)` | `sendCommand(nullptr, msg)` | `sendCommand(NULL, msg)` |
| Send targeted | `cmdClient.send(msg, userId)` | `sendCommand(user, msg)` | `sendCommand(user, msg)` |
| String type | JavaScript string | `const char*` (UTF-8) | `const wchar_t*` (wide) |
| Receive event | `command-channel-message` | `onCommandReceived` callback | `onCommandReceived` callback |

Use JSON strings as the message format for cross-platform compatibility.

---

## Common Issues

### Commands Not Received

**Cause**: `getCommandClient()` not called after join, or listeners registered before join

**Fix**: Ensure setup order is correct — join first, then getCommandClient(), then register listeners.

### command-channel-status Never Fires

**Cause**: `getCommandClient()` was not called

**Fix**: You must explicitly call `client.getCommandClient()` after join to activate the channel.

### Cross-SDK Messages Not Arriving

**Cause**: Version mismatch or timing issues between different SDK platforms

**Fix**: Add a server-side polling fallback:
```javascript
const pollTimer = setInterval(async () => {
    const res = await fetch(`/api/status/${sessionName}`);
    const data = await res.json();
    if (data.ready) {
        clearInterval(pollTimer);
        handleData(data);
    }
}, 3000);
```

---

## Related Documentation

- [Session Join Pattern](session-join-pattern.md) - Session setup
- [Event Handling](event-handling.md) - Event listener patterns
- [Linux Command Channel](../../linux/examples/command-channel.md) - Linux native equivalent
- [Windows Command Channel](../../windows/examples/command-channel.md) - Windows native equivalent
- [Authorization](../../references/authorization.md) - JWT roleType for host/co-host
````

</details>
