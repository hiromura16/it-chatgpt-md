# 一般的な問題とソリューション

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/troubleshooting/common-issues.md`

# 一般的な問題とソリューション

Zoomチームチャット開発のための迅速な診断とソリューション。

## 認証の問題

### 「無効 client_id または client_secret」

**原因** : 認証が適切でない、または間違った環境(dev vs production)を使用する

**解決方法**:
1. `.env` の認証資格を検証する Zoom Marketplace
2. 開発資格情報(制作していない)を使用していることを確認してください。
3. 必要に応じてクライアントシークレットを再生

### 「ボットトークンの取得」は404ページまたはHTMLページを返します。

**原因** : 間違ったトークンエンドポイントを使用する。

**修正方法**:
- トークン交換には、 `https://zoom.us/oauth/token` を使用します。
- チャットボットトークンリクエストには `https://zoom.us/oauth/token` を使用しないでください。

クイックチェック:
``````text
curl -X POST https://zoom.us/oauth/token \
  -H "Authorization: Basic <base64(client_id:client_secret)>" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=client_credentials"
``````

### 「トークンが期限切れ」

**原因** : アクセストークンが期限切れになりました(1時間)

**解決方法**:
``````text
// トークンのリフレッシュを実装
if (error.message.includes('token expired')) {
  const newToken = await refreshAccessToken(refreshToken);
  // 新規トークンのリクエストを繰り返します
}
``````

### 「スコープが承認されていない」

**原因** : アプリ構成の必須スコープを欠く

**解決方法**:
1. Zoomマーケットプレイス → アプリ → スコープ
2. 行方不明スコープの追加(例: `chat_message:write` )
3. ユーザーはアプリを再承認する必要があります

## Webhook の問題

### 「GET/webhook」 (ブラウザ)

**期待される行動** : ノーマルアル

**エクスポーラ** : Webhooks は POST のみです。ブラウザーは GET リクエストを送信します。

**正しくテストする**:
``````text
WEBHOOK_BASE_URL="http://YOUR_DEV_HOST:4000"

# 代わりにPOSTを使う
curl -X POST "$WEBHOOK_BASE_URL/webhook" \
  -H "Content-Type: application/json" \
  -d '{"event":"test"}'
``````

### 「無効なWebhookシグネチャ」

**原因** : 秘密トークンとZoomのミズマッチ

**解決方法**:
1. 検証する `ZOOM_VERIFICATION_TOKEN` に `.env`
2. Zoomマーケットプレイスのシークレットトークンをチェック → 特徴 → チームチャットサブスクリプション
3. トークンにスペース/文字を付加しない

**デリバリー**:
``````text
console.log('Expected token:', process.env.ZOOM_VERIFICATION_TOKEN);
console.log('Signature from Zoom:', req.headers['x-zm-signature']);
``````

### URL 検証失敗

**原因** : 応答の不適切な形式

**正しい応答**:
``````text
{
  "plainToken": "xyz123",
  "encryptedToken": "hmac_sha256_hash"
}
``````

**誤り**:
``````text
{ "success": true }  // うつわ!
``````

### ノー・ウェブホックの受け取り

**チェックリスト**:
- [ ] ngrok が実行中: `ngrok http 4000`
- [ ] ZoomマーケットプレイスのボットエンドポイントURLは、ngrok URLと一致します
- [ ] サーバーが稼働している: `node server.js`
- [ ] Zoomマーケットプレイスで設定されたSlashコマンド
- [ ] アカウントにインストールされたボット

**試験結果**:
``````text
# Zoomチームチャットでは、タイプ:
/yourbot test

# サーバログで webhook を見る
``````

## ボットJIDの問題

### 「ボットJIDが見つかりません」

**原因** : チャットボット機能が有効でない

**解決方法**:
1. Zoomマーケットプレイス → アプリ → 特徴
2. トーグル **チャットボット** ON
3. ボットJIDが表示される **ボット認証** セクション

### 「Bot JID が送信されないメッセージが表示されます」

**原因** : 間違ったボットJID形式または環境の不一致

**解決方法**:
1. フォーマットを検証する: `v1abc123xyz@xmpp.zoom.us`
2. 開発ボットJIDを使用してテスト
3. ボットのアカウントIDが一致することを確認します。

## 課題の送信メッセージ

### 「チームチャットで表示されないメッセージ」

**一般的な原因**:

1. **間違った `to_jid`**
``````text
   // webhookペイロードからtoJidを使う
   await sendMessage(payload.toJid, accountId, content);
``````

2. **ミス `account_id`**
``````text
   // チャットボットメッセージに必要な
   {
     "account_id": process.env.ZOOM_ACCOUNT_ID,  // 忘れて!
     "robot_jid": process.env.ZOOM_BOT_JID,
     "to_jid": toJid
   }
``````

3. **コンテンツの誤り**
``````text
   // ❌ Wrong
   { "text": "Hello" }
   
   // ✅ 正しい
   {
     "content": {
       "body": [
         { "type": "message", "text": "Hello" }
       ]
     }
   }
``````

### 「メッセージが切り捨てられたり、飾られたりする」

**原因** : 特殊文字または4096文字を超える文字制限

**解決方法**:
``````text
function sanitizeMessage(message) {
  return message
    .trim()
    .replace(/[\x00-\x1F\x7F]/g, '')  // 制御文字を削除します。
    .substring(0, 4096);                // 強制制限
}
``````

## ボタン/フォームの問題

### 「ボタンがクリックできない」

**原因** : 見守る `value` フィールド

**誤り**:
``````text
{
  "type": "actions",
  "items": [
    { "text": "Click Me" }  // 価値を逃すこと!
  ]
}
``````

**修正しました**:
``````text
{
  "type": "actions",
  "items": [
    { "text": "Click Me", "value": "clicked" }
  ]
}
``````

### 「ボタンをクリックすると、Webhooksをトリガーしない」

**チェックリスト**:
- [ ] Webhookハンドラは `interactive_message_actions` ケース
- [ ] エンドポイント URL を正しく設定する
- [ ] 200ステータスに対応したサーバー
- [ ] Webhook 署名検証

## ノーグリッチの問題

### 「ngrok session が無効になりました」

**原因** : 2時間後には、ngrok URLが無効となります。

**ソリューション**:
1. **短期短期** : ngrok を再起動し、ボットエンドポイント URL を更新する
2. **長期長期** : 有料プランのngrok使用、または生産に展開

### "ngrok URL が再起動ごとに変更されます。"

**プランの動作を無料化** : URL は各回変更されます

**ソリューション**:
1. 永続URL(有料)のngrok authトークンを使用する
2. 柔軟性のために環境変数を使用して下さい:
``````text
   const WEBHOOK_URL = process.env.WEBHOOK_URL || 'https://YOUR_PUBLIC_WEBHOOK_URL/webhook';
``````

## 展開課題

### 「生産ではなく、ローカルで仕事」

**一般的な原因**:

1. **環境変数が設定されていない**
``````text
   # すべてのvarsが存在していることを確認します
   echo $ZOOM_CLIENT_ID
   echo $ZOOM_CLIENT_SECRET
   echo $ZOOM_BOT_JID
``````

2. **HTTPS ではなく HTTP の**
   - 製造はHTTPSを使用する必要があります
   - ZoomはHTTPエンドポイントを拒否します

3. **ポート結合の問題**
``````text
   // 環境からPORTを使う
    const PORT = process.env.PORT || 4000;
``````

4. **認証は存在しますが、誤った `.env` ファイルが読み込まれます**
   - アプリがモードの env ファイルを保存している場合 (例 `project/team-chat-api/.env` と `project/chatbot-api/.env` ), 実行時にこれらのファイルを明示的にロードしてください。
   - OAuth ロジックをデバッグする前に、読み込まれたコンフィグを Health/config エンドポイント経由で検証します。

### `404` に `/team-chat/api/channel/*`

**原因** : 旧デモと新デモ構造のルートの不一致

**修正方法**:
- 新規ページを使用する必要があります。
  - `/team-chat/user-demo`
  - `/team-chat/bot-demo`
- 古いUIがまだ呼び出していると、バックエンドで互換性のルートを保持します。
  - `/api/channel/list`
  - `/api/channel/messages`
  - `/api/channel/message`

### ブラウザのショー `ERR_BLOCKED_BY_CLIENT`

**原因** : ブラウザ extension/adblock/privacy フィルターはリクエストをブロックしました。

**対応方法**:
- ホストに不慣れな、または拡張機能が無効になっているかテストします。
- サーバの故障としてこれを扱う前に、バックエンドのルートを`curl`で確認します。

## レート制限

### 「レート制限を超えた」

**Zoom制限**:
- ユーザごとの10リクエスト/秒
- アプリ毎のリクエスト数/秒 100

**解決方法**:
``````text
// 指数関数のバックオフを実装
async function retryWithBackoff(fn, maxRetries = 3) {
  for (let i = 0; i < maxRetries; i++) {
    try {
      return await fn();
    } catch (error) {
      if (error.status === 429) {
        const delay = Math.pow(2, i) * 1000;
        await new Promise(resolve => setTimeout(resolve, delay));
      } else {
        throw error;
      }
    }
  }
  throw new Error('Max retries exceeded');
}
``````

## 一般的なアプリの問題

### 「チームチャットで表示されないアプリ」

**原因** : チームチャット面が有効でない

**解決方法**:
1. Zoomマーケットプレイス → アプリ → 特徴 → 表面
2. チェック **チームチャット**
3. ホーム URL とドメインの許可リストの設定
4. 変更を保存

### 「アプリをインストールできません」

**原因** : ローカルテストでアプリが表示されない、または公開されていない

**ソリューション**:
1. **試験用** : ローカルテスト → 正規化 URL → チームと共有する
2. **生産のため** : Zoomレビューと公開のためのアプリを提出

## デバッグツール

### すべてのWebhooksをログに記録する

``````text
app.post('/webhook', (req, res) => {
  console.log('=== Webhook Received ===');
  console.log('Event:', req.body.event);
  console.log('Payload:', JSON.stringify(req.body.payload, null, 2));
  console.log('Headers:', req.headers);
  // ... ハンドル webhook
});
``````

### トークン生成をテスト

``````text
// スクリプトをテスト: test-token.js
require('dotenv').config();
const { getChatbotToken } = require('./utils/auth');

(async () => {
  try {
    const token = await getChatbotToken();
    console.log('✅ Token generated successfully');
    console.log('Token:', token.substring(0, 20) + '...');
  } catch (error) {
    console.error('❌ Token error:', error.message);
  }
})();
``````

### 認証資格

``````text
// 認証設定.js
require('dotenv').config();

const required = [
  'ZOOM_CLIENT_ID',
  'ZOOM_CLIENT_SECRET',
  'ZOOM_BOT_JID',
  'ZOOM_VERIFICATION_TOKEN',
  'ZOOM_ACCOUNT_ID'
];

console.log('=== Credential Check ===');
required.forEach(key => {
  const value = process.env[key];
  if (!value) {
    console.error(`❌ Missing: ${key}`);
  } else {
    console.log(`✅ ${key}: ${value.substring(0, 10)}...`);
  }
});
``````

## サポートの利用

### 助けを求める前に

1. コンソール/ログのエラーメッセージをチェックする
2. すべての資格情報を確認する
3. カールまたはポストマンでのテスト
4. レビュー [公式サンプル](https://github.com/zoom?q=chatbot)

### ヘルプを取得する場所

- [Zoom開発者フォーラム](https://devforum.zoom.us/)
- [GitHub の問題](https://github.com/zoom/chatbot-nodejs-quickstart/issues)
- [開発者サポート](https://devsupport.zoom.us)

### サポートリクエストに含める

1. Zoomアプリタイプ(一般アプリ OAuth)
2. エラーメッセージ(全文)
3. コードスニペット(認可なし)
4. 再現する工程
5. 期待される対実際の行動

## 次の手順

- [Webhook アーキテクチャ](../concepts/webhooks.md) - ディープダイブをWebhooksに
- [チャットボットセットアップ](../examples/chatbot-setup.md) - 作業例の完全化
- [API リファレンス](../references/api-reference.md) - エンドポイントのドキュメント

---

<details>
<summary>原文を開く</summary>

````text
# Common Issues and Solutions

Quick diagnostics and solutions for Zoom Team Chat development.

## Authentication Issues

### "Invalid client_id or client_secret"

**Cause**: Incorrect credentials or using wrong environment (dev vs production)

**Solution**:
1. Verify credentials in `.env` match Zoom Marketplace
2. Check you're using Development credentials (not Production)
3. Regenerate Client Secret if needed

### "Get Bot Token" returns 404 or HTML page

**Cause**: Using wrong token endpoint.

**Fix**:
- Use `https://zoom.us/oauth/token` for token exchange.
- Do not use `https://zoom.us/oauth/token` for chatbot token requests.

Quick check:
```bash
curl -X POST https://zoom.us/oauth/token \
  -H "Authorization: Basic <base64(client_id:client_secret)>" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=client_credentials"
```

### "Token expired"

**Cause**: Access token has expired (1 hour for user tokens)

**Solution**:
```javascript
// Implement token refresh
if (error.message.includes('token expired')) {
  const newToken = await refreshAccessToken(refreshToken);
  // Retry request with new token
}
```

### "Scope not authorized"

**Cause**: Missing required scope in app configuration

**Solution**:
1. Go to Zoom Marketplace → Your App → Scopes
2. Add missing scope (e.g., `chat_message:write`)
3. Users must re-authorize the app

## Webhook Issues

### "Cannot GET /webhook" (Browser)

**Expected Behavior**: This is NORMAL

**Explanation**: Webhooks are POST-only. Browsers send GET requests.

**Test properly**:
```bash
WEBHOOK_BASE_URL="http://YOUR_DEV_HOST:4000"

# Use POST instead
curl -X POST "$WEBHOOK_BASE_URL/webhook" \
  -H "Content-Type: application/json" \
  -d '{"event":"test"}'
```

### "Invalid webhook signature"

**Cause**: Mismatch between your Secret Token and Zoom's

**Solution**:
1. Verify `ZOOM_VERIFICATION_TOKEN` in `.env`
2. Check Secret Token in Zoom Marketplace → Features → Team Chat Subscriptions
3. Ensure no extra spaces/characters in token

**Debug**:
```javascript
console.log('Expected token:', process.env.ZOOM_VERIFICATION_TOKEN);
console.log('Signature from Zoom:', req.headers['x-zm-signature']);
```

### URL Validation Fails

**Cause**: Incorrect response format

**Correct response**:
```javascript
{
  "plainToken": "xyz123",
  "encryptedToken": "hmac_sha256_hash"
}
```

**Incorrect**:
```javascript
{ "success": true }  // Wrong!
```

### No Webhooks Received

**Checklist**:
- [ ] ngrok is running: `ngrok http 4000`
- [ ] Bot Endpoint URL in Zoom Marketplace matches ngrok URL
- [ ] Server is running: `node server.js`
- [ ] Slash command configured in Zoom Marketplace
- [ ] Bot installed in your account

**Test**:
```bash
# In Zoom Team Chat, type:
/yourbot test

# Should see webhook in server logs
```

## Bot JID Issues

### "Bot JID not found"

**Cause**: Chatbot feature not enabled

**Solution**:
1. Go to Zoom Marketplace → Your App → Features
2. Toggle **Chatbot** ON
3. Bot JID will appear in **Bot Credentials** section

### "Bot JID appears but messages not sending"

**Cause**: Wrong Bot JID format or environment mismatch

**Solution**:
1. Verify format: `v1abc123xyz@xmpp.zoom.us`
2. Use Development Bot JID for testing
3. Check Account ID matches the bot's account

## Message Sending Issues

### "Messages not appearing in Team Chat"

**Common causes**:

1. **Wrong `to_jid`**
   ```javascript
   // Use toJid from webhook payload
   await sendMessage(payload.toJid, accountId, content);
   ```

2. **Missing `account_id`**
   ```javascript
   // Required for chatbot messages
   {
     "account_id": process.env.ZOOM_ACCOUNT_ID,  // Don't forget!
     "robot_jid": process.env.ZOOM_BOT_JID,
     "to_jid": toJid
   }
   ```

3. **Incorrect content format**
   ```javascript
   // ❌ Wrong
   { "text": "Hello" }
   
   // ✅ Correct
   {
     "content": {
       "body": [
         { "type": "message", "text": "Hello" }
       ]
     }
   }
   ```

### "Message truncated or garbled"

**Cause**: Special characters or exceeding 4096 char limit

**Solution**:
```javascript
function sanitizeMessage(message) {
  return message
    .trim()
    .replace(/[\x00-\x1F\x7F]/g, '')  // Remove control chars
    .substring(0, 4096);                // Enforce limit
}
```

## Button/Form Issues

### "Buttons not clickable"

**Cause**: Missing `value` field

**Incorrect**:
```javascript
{
  "type": "actions",
  "items": [
    { "text": "Click Me" }  // Missing value!
  ]
}
```

**Correct**:
```javascript
{
  "type": "actions",
  "items": [
    { "text": "Click Me", "value": "clicked" }
  ]
}
```

### "Button clicks not triggering webhooks"

**Checklist**:
- [ ] Webhook handler has `interactive_message_actions` case
- [ ] Bot Endpoint URL configured correctly
- [ ] Server responding with 200 status
- [ ] Webhook signature verification passing

## ngrok Issues

### "ngrok session expired"

**Cause**: Free ngrok URLs expire after 2 hours

**Solutions**:
1. **Short-term**: Restart ngrok, update Bot Endpoint URL
2. **Long-term**: Use ngrok paid plan or deploy to production

### "ngrok URL changes every restart"

**Free plan behavior**: URL changes each time

**Solutions**:
1. Use ngrok auth token for persistent URLs (paid)
2. Use environment variable for flexibility:
   ```javascript
   const WEBHOOK_URL = process.env.WEBHOOK_URL || 'https://YOUR_PUBLIC_WEBHOOK_URL/webhook';
   ```

## Deployment Issues

### "Works locally but not in production"

**Common causes**:

1. **Environment variables not set**
   ```bash
   # Verify all vars exist
   echo $ZOOM_CLIENT_ID
   echo $ZOOM_CLIENT_SECRET
   echo $ZOOM_BOT_JID
   ```

2. **HTTP instead of HTTPS**
   - Production MUST use HTTPS
   - Zoom rejects HTTP endpoints

3. **Port binding issues**
   ```javascript
   // Use PORT from environment
    const PORT = process.env.PORT || 4000;
    ```

4. **Credentials exist, but wrong `.env` file is loaded**
   - If your app keeps per-mode env files (for example `project/team-chat-api/.env` and `project/chatbot-api/.env`), make sure runtime loads those files explicitly.
   - Verify loaded config via a health/config endpoint before debugging OAuth logic.

### `404` on `/team-chat/api/channel/*`

**Cause**: Route mismatch between old and new demo structure.

**Fix**:
- New pages should use:
  - `/team-chat/user-demo`
  - `/team-chat/bot-demo`
- Keep compatibility routes in backend if older UI still calls:
  - `/api/channel/list`
  - `/api/channel/messages`
  - `/api/channel/message`

### Browser shows `ERR_BLOCKED_BY_CLIENT`

**Cause**: Browser extension/adblock/privacy filter blocked a request.

**What to do**:
- Test in Incognito or with extensions disabled for your host.
- Confirm backend route with `curl` before treating this as server failure.

## Rate Limiting

### "Rate limit exceeded"

**Zoom Limits**:
- 10 requests/second per user
- 100 requests/second per app

**Solution**:
```javascript
// Implement exponential backoff
async function retryWithBackoff(fn, maxRetries = 3) {
  for (let i = 0; i < maxRetries; i++) {
    try {
      return await fn();
    } catch (error) {
      if (error.status === 429) {
        const delay = Math.pow(2, i) * 1000;
        await new Promise(resolve => setTimeout(resolve, delay));
      } else {
        throw error;
      }
    }
  }
  throw new Error('Max retries exceeded');
}
```

## General App Issues

### "App not appearing in Team Chat"

**Cause**: Team Chat surface not enabled

**Solution**:
1. Go to Zoom Marketplace → Your App → Features → Surface
2. Check **Team Chat**
3. Configure Home URL and Domain Allow List
4. Save changes

### "Users can't install the app"

**Cause**: App not in Local Test or not published

**Solutions**:
1. **For testing**: Go to Local Test → Generate Authorization URL → Share with team
2. **For production**: Submit app for Zoom review and publish

## Debugging Tools

### Log All Webhooks

```javascript
app.post('/webhook', (req, res) => {
  console.log('=== Webhook Received ===');
  console.log('Event:', req.body.event);
  console.log('Payload:', JSON.stringify(req.body.payload, null, 2));
  console.log('Headers:', req.headers);
  // ... handle webhook
});
```

### Test Token Generation

```javascript
// Test script: test-token.js
require('dotenv').config();
const { getChatbotToken } = require('./utils/auth');

(async () => {
  try {
    const token = await getChatbotToken();
    console.log('✅ Token generated successfully');
    console.log('Token:', token.substring(0, 20) + '...');
  } catch (error) {
    console.error('❌ Token error:', error.message);
  }
})();
```

### Verify Credentials

```javascript
// verify-setup.js
require('dotenv').config();

const required = [
  'ZOOM_CLIENT_ID',
  'ZOOM_CLIENT_SECRET',
  'ZOOM_BOT_JID',
  'ZOOM_VERIFICATION_TOKEN',
  'ZOOM_ACCOUNT_ID'
];

console.log('=== Credential Check ===');
required.forEach(key => {
  const value = process.env[key];
  if (!value) {
    console.error(`❌ Missing: ${key}`);
  } else {
    console.log(`✅ ${key}: ${value.substring(0, 10)}...`);
  }
});
```

## Getting Help

### Before Asking for Help

1. Check error messages in console/logs
2. Verify all credentials are correct
3. Test with curl or Postman
4. Review [official samples](https://github.com/zoom?q=chatbot)

### Where to Get Help

- [Zoom Developer Forum](https://devforum.zoom.us/)
- [GitHub Issues](https://github.com/zoom/chatbot-nodejs-quickstart/issues)
- [Developer Support](https://devsupport.zoom.us)

### Include in Support Requests

1. Zoom app type (General App OAuth)
2. Error message (full text)
3. Code snippet (sanitized - no credentials!)
4. Steps to reproduce
5. Expected vs actual behavior

## Next Steps

- [Webhook Architecture](../concepts/webhooks.md) - Deep dive into webhooks
- [Chatbot Setup](../examples/chatbot-setup.md) - Complete working example
- [API Reference](../references/api-reference.md) - Endpoint documentation
````

</details>
