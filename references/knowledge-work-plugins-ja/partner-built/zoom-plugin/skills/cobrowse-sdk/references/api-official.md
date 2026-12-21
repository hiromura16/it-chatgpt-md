# 参照コード:Cobrowse SDK

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/cobrowse-sdk/references/api-official.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/cobrowse-sdk/references/api-official.md`

# 参照コード:Cobrowse SDK

SDK のメソッドやイベント。

## 初期化

``````text
const cobrowse = new ZoomCobrowse(config);
``````

### Config オプション

| 選択オプション | 種類 | 説明 |
|--------|------|-------------|
| `sdkKey` | 文字列 | SDKキー |
| `token` | 文字列 | JWTトークン |
| `features.annotations` | ブーリアン | 注釈を有効にする |
| `masking.selectors` | 配列 | CSSセレクターをマスクする |
| `byop.enabled` | ブーリアン | カスタムPINを使用する |
| `byop.pin` | 文字列 | カスタムPIN値 |

## メソッド

### スタートセッション()

共同セッションを開始する。

``````text
const session = await cobrowse.startSession();
// 返し: { ピン: string, sessionId: string }
``````

### エンドセッション()

セッションを終了します。

``````text
await cobrowse.endSession();
``````

### 休止()

画面共有のパーユース

``````text
cobrowse.pause();
``````

### 履歴書()

画面共有を再開します。

``````text
cobrowse.resume();
``````

## イベント情報

### sessionStarted

``````text
cobrowse.on('sessionStarted', (session) => {
  // session.pin - エージェントが参加するPIN
  // session.sessionId - ユニークなセッションID
});
``````

### agentJoined

``````text
cobrowse.on('agentJoined', (agent) => {
  // エージェント名 - エージェント表示名
  // エージェントID - エージェントユーザーID
});
``````

### agentLeft

``````text
cobrowse.on('agentLeft', (agent) => {
  // エージェントの切断
});
``````

### sessionEnded

``````text
cobrowse.on('sessionEnded', () => {
  // セッション終了
});
``````

### エラー

``````text
cobrowse.on('error', (error) => {
  // error.code - エラーコード
  // error.message - エラーの説明
});
``````

## 参考資料

- **SDK リファレンス**: https://developers.zoom.us/docs/cobrowse-sdk/sdk-reference/

---

<details>
<summary>原文を開く</summary>

````text
# Cobrowse SDK - API Reference

SDK methods and events.

## Initialization

```javascript
const cobrowse = new ZoomCobrowse(config);
```

### Config Options

| Option | Type | Description |
|--------|------|-------------|
| `sdkKey` | string | Your SDK Key |
| `token` | string | JWT token |
| `features.annotations` | boolean | Enable annotations |
| `masking.selectors` | array | CSS selectors to mask |
| `byop.enabled` | boolean | Use custom PINs |
| `byop.pin` | string | Custom PIN value |

## Methods

### startSession()

Start a cobrowse session.

```javascript
const session = await cobrowse.startSession();
// Returns: { pin: string, sessionId: string }
```

### endSession()

End the current session.

```javascript
await cobrowse.endSession();
```

### pause()

Pause screen sharing.

```javascript
cobrowse.pause();
```

### resume()

Resume screen sharing.

```javascript
cobrowse.resume();
```

## Events

### sessionStarted

```javascript
cobrowse.on('sessionStarted', (session) => {
  // session.pin - PIN for agent to join
  // session.sessionId - Unique session ID
});
```

### agentJoined

```javascript
cobrowse.on('agentJoined', (agent) => {
  // agent.name - Agent display name
  // agent.userId - Agent user ID
});
```

### agentLeft

```javascript
cobrowse.on('agentLeft', (agent) => {
  // Agent disconnected
});
```

### sessionEnded

```javascript
cobrowse.on('sessionEnded', () => {
  // Session terminated
});
```

### error

```javascript
cobrowse.on('error', (error) => {
  // error.code - Error code
  // error.message - Error description
});
```

## Resources

- **SDK Reference**: https://developers.zoom.us/docs/cobrowse-sdk/sdk-reference/
````

</details>
