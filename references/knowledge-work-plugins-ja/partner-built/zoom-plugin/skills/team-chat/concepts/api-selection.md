# API 選択ガイド

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/concepts/api-selection.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/concepts/api-selection.md`

# API 選択ガイド

Zoomチームチャットの提供 **2つの異なるAPI** 異なるユースケースで、建物を始める前に、右側を選択します。

## 重要な最初の決定

コードを書く前に、これらの統合タイプのいずれかを選択します。

- **ユーザタイプ** -> チームチャット API → ユーザー OAuth -> `/v2/chat/users/...`
- **ボットタイプ** -> チャットボット API → クライアント認証 → `/v2/im/chat/messages`

ほとんどの実装の問題は、ボットタイプのエンドポイント(または反対)でユーザータイプのauthを混合することから来ています。

## クイック意思決定のマトリックス

| ユースケース | API を使用する | メッセージは、 |
|----------|------------|-------------------|
| 通知を送信します。 scripts/CI/CD | **チームチャット API** | 認証されたユーザー |
| ユーザとしてメッセージの自動化 | **チームチャット API** | 認証されたユーザー |
| インタラクティブチャットボットの構築 | **チャットボット API** | ボット |
| slashコマンドへの対応 | **チャットボット API** | ボット |
| ボタン/フォームでメッセージを作成する | **チャットボット API** | ボット |
| ユーザのインタラクションを処理 | **チャットボット API** | ボット |

## チームチャット API (ユーザーレベルメッセージング)

### 何が

Teamチャット API では、アプリケーションがメッセージ **認証されたユーザーとして**を送信できるようにします。ユーザーが手動で送信したかのように、チームチャットにメッセージが表示されます。

### 使用する場面

✅ **チームチャット API を使用する:**
- テキストメッセージをプログラム的に送信したい
- 特定のユーザが送信するメッセージが表示されます。
- CI/CD通知をビルドする
- ユーザーレベルのメッセージングを自動化
- インタラクティブなコンポーネント(buttons、Form)を必要としません。

### 主な特徴

| ビジョン | 詳細 |
|--------|---------|
| **認証** | ユーザー OAuth () authorization_code フロー) |
| **エンドポイント** | `POST https://api.zoom.us/v2/chat/users/me/messages` |
| **メッセージ形式** | テキストやマークダウンをプレーする |
| **スコープ** | `chat_message:write`, `chat_channel:read` |
| **ユーザ体験** | 認証されたユーザーからメッセージが表示される |

### 事例 使用例

1. **CI/CD通知**
``````text
   ユーザ: "#123を正常にビルド"
``````

2. **自動レポート**
``````text
   利用者:「毎日販売報告:$10,000」
``````

3. **タスクリマインダー**
``````text
   ご利用者:「リマインダー:15分でチームミーティング」
``````

## Chatbot API (ボットレベルのインタラクション)

### 何が

Chatbot API は、アプリケーションがメッセージを送信することを可能にします。**ボットとして** 。ボットは、ボタン、フォーム、画像、およびユーザのやり取りを Webhook 経由で送信できます。

### 使用する場面

✅ **チャットボット API をいつ使うか:**
- インタラクティブなチャットボットを作成したい
- 豊富なメッセージのフォーマット(カード、ボタン、フォーム)が必要です。
- slash コマンドを処理したい(例: `/weather` )
- ボタンをクリックするか、送信をフォームに応答する必要があります
- LLM(クラウド、GPTなど)を組み込んだ方
- スケジュールされた通知をしたい

### 主な特徴

| ビジョン | 詳細 |
|--------|---------|
| **認証** | クライアント資格付与 |
| **エンドポイント** | `POST https://api.zoom.us/v2/im/chat/messages` |
| **メッセージ形式** | 豊富なカードとコンポーネント |
| **スコープ** | `imchat:bot`(自動追加) |
| **ユーザ体験** | ボットからメッセージが表示される |
| **インターアクティブ** | Buttons, forms, dropdowns, webhooks |

### 事例 使用例

1. **サポートボット**
``````text
   ボット:「助けてもらえるの?」
   [ヘルプセンター] [サポート担当者] [レポートバグ]
``````

2. **承認ワークフロー**
``````text
   ボット:「経費報告:$500」
   支店: 主要な
   リクエスト: ジョン
   [適用] [拒否]
``````

3. **AIアシスタント**
``````text
   ユーザ:「/ask 天気とは?」
   ボット:「サンフランシスコの天気は72°F、晴れた日」
``````

## 特徴の比較

| 機能 | チームチャット API | チャットボット API |
|---------|---------------|-------------|
| **テキストメッセージの平ら** | ✅ | ✅ |
| **マークダウン** | ✅ | ✅ |
| **豊富なカード** | ❌ | ✅ |
| **ボタン** | ❌ | ✅ |
| **フォーム** | ❌ | ✅ |
| **ドロップダウン** | ❌ | ✅ |
| **映像** | ✅ (基本) | ✅ (リッチ) |
| **コマンドをスラッシュする** | ❌ | ✅ |
| **ウェビオック** | ❌ | ✅ |
| **ボタンをクリック** | ❌ | ✅ |
| **フォーム提出** | ❌ | ✅ |

## 認証の比較

### チームチャット API (ユーザー OAuth)

**フローリング**: authorization_code  
**必須条件** : ユーザログインと同意 
**トークンスコープ** : ユーザーのデータのみ

``````text
// ステップ1: OAuthの同意ページへリダイレクトする
const authUrl = `https://zoom.us/oauth/authorize?response_type=code&client_id=${CLIENT_ID}&redirect_uri=${REDIRECT_URI}`;

// ステップ2:アクセストークンのコードを交換する
const tokens = await exchangeCodeForToken(code);

// ステップ3:アクセストークンを使用してメッセージを送信する
fetch('https://api.zoom.us/v2/chat/users/me/messages', {
  headers: { 'Authorization': `Bearer ${tokens.access_token}` }
});
``````

### Chatbot API(クライアント認証)

**フローリング**: client_credentials  
**必須条件** : ユーザログインなし 
**トークンスコープ** : ボットアクションのみ

``````text
// ステップ1:ボットトークンの取得(ユーザーインタラクションなし)
const credentials = Buffer.from(`${CLIENT_ID}:${CLIENT_SECRET}`).toString('base64');
const response = await fetch('https://zoom.us/oauth/token', {
  method: 'POST',
  headers: { 'Authorization': `Basic ${credentials}` },
  body: 'grant_type=client_credentials'
});

const { access_token } = await response.json();

// ステップ2:アクセストークンを使用してボットメッセージを送信する
fetch('https://api.zoom.us/v2/im/chat/messages', {
  headers: { 'Authorization': `Bearer ${access_token}` }
});
``````

## どちらでも使えますか?

**あり!** 同じアプリケーションで両方の API を使用できます。

**例** : タスク管理アプリ
- **チームチャット API** : ユーザはタスク→メッセージが「作成したタスク#123」として生成されます。
- **チャットボット API** : ボットがリマインダーを送ろう → 「タスク#123は今日のせいで[ビュー] [スヌーズ]」

## 決定の木

``````text
豊富なインタラクティブメッセージが必要ですか?
─├ はい → Chatbot API
└ ─ なし
   └ Webhooks(スラッシュコマンド、ボタンクリック)が必要ですか?
      ─├ はい → Chatbot API
      └ ─ なし
         └ ユーザとしてメッセージが表示されるべきですか?
            ─├ はい → チームチャット API
            └ なし → チャボット API
``````

## 共通の誤解

### 〇「サーバーからサーバへ、ボットでOAuthを使用する必要があります」
**リアルな** :チャットボットは、サーバーからサーバーへ OAuth ではなく、**一般的なアプリ(OAuth)** が必要です。S2S アプリはチャットボット機能をサポートしていません。

### 〇「チームチャットAPIでボタンを送れる」
**リアルな** : チャットボット API は、インタラクティブなコンポーネント (buttons, form, dropdowns) のみをサポートしています。

### 〇チャットボットAPIはユーザログインが必要です。
**リアルな** :チャットボットAPIは、client_credentialsフロー(ユーザログイン不要)を使用します。

### 〇「OAuthトークンエンドポイント」 `/oauth/token` "
**リアルな** : トークン交換には、 `https://zoom.us/oauth/token` を使用します。`https://zoom.us/oauth/authorize` をユーザーの同意を得て保存してください。

### 〇「1つのアプリにつき1つのAPIしか使えない」
**リアルな** : 同じアプリケーションで両方の API を使用できます。

## 次の手順

### ご希望の場合は、**チームチャット API** :
1. [環境設定](environment-setup.md) - 資格情報の取得
2. [OAuth セットアップ](../examples/oauth-setup.md) - OAuth フローの実装
3. [送信メッセージ](../examples/send-message.md) - 初めてのメッセージを送信する

### ご希望の場合は、**チャットボット API** :
1. [環境設定](environment-setup.md) - 資格情報の取得(ボットJIDを含む)
2. [チャットボットセットアップ](../examples/chatbot-setup.md) - 最初のボットをビルドする
3. [Webhook アーキテクチャ](webhooks.md) - Webhookイベントの理解

## 参考資料

- [公式チームチャットAPI Docs](https://developers.zoom.us/docs/api/rest/reference/chat/)
- [公式チャットボット API ドキュメント](https://developers.zoom.us/docs/api/rest/reference/chatbot/)
- [チャットボットクイックスタートサンプル](https://github.com/zoom/chatbot-nodejs-quickstart)

---

<details>
<summary>原文を開く</summary>

````text
# API Selection Guide

Zoom Team Chat offers **two distinct APIs** for different use cases. Choose the right one before you start building.

## Critical First Decision

Pick one of these integration types before writing code:

- **User type** -> Team Chat API -> User OAuth -> `/v2/chat/users/...`
- **Bot type** -> Chatbot API -> Client Credentials -> `/v2/im/chat/messages`

Most implementation issues come from mixing user-type auth with bot-type endpoints (or the opposite).

## Quick Decision Matrix

| Use Case | API to Use | Messages Appear As |
|----------|------------|-------------------|
| Send notifications from scripts/CI/CD | **Team Chat API** | Authenticated user |
| Automate messages as a user | **Team Chat API** | Authenticated user |
| Build an interactive chatbot | **Chatbot API** | Your bot |
| Respond to slash commands | **Chatbot API** | Your bot |
| Create messages with buttons/forms | **Chatbot API** | Your bot |
| Handle user interactions | **Chatbot API** | Your bot |

## Team Chat API (User-Level Messaging)

### What It Is

The Team Chat API allows your application to send messages **as an authenticated user**. Messages appear in Team Chat as if the user sent them manually.

### When to Use

✅ **Use Team Chat API when:**
- You want to send simple text messages programmatically
- Messages should appear as sent by a specific user
- You're building CI/CD notifications
- You're automating user-level messaging
- You don't need interactive components (buttons, forms)

### Key Characteristics

| Aspect | Details |
|--------|---------|
| **Authentication** | User OAuth (authorization_code flow) |
| **Endpoint** | `POST https://api.zoom.us/v2/chat/users/me/messages` |
| **Message Format** | Plain text or markdown |
| **Scopes** | `chat_message:write`, `chat_channel:read` |
| **User Experience** | Messages appear from the authenticated user |

### Example Use Cases

1. **CI/CD Notifications**
   ```
   User: "Build #123 completed successfully"
   ```

2. **Automated Reporting**
   ```
   User: "Daily sales report: $10,000"
   ```

3. **Task Reminders**
   ```
   User: "Reminder: Team meeting in 15 minutes"
   ```

## Chatbot API (Bot-Level Interactions)

### What It Is

The Chatbot API allows your application to send messages **as a bot**. Bots can send rich, interactive messages with buttons, forms, images, and handle user interactions via webhooks.

### When to Use

✅ **Use Chatbot API when:**
- You want to build an interactive chatbot
- You need rich message formatting (cards, buttons, forms)
- You want to handle slash commands (e.g., `/weather`)
- You need to respond to button clicks or form submissions
- You're integrating LLMs (Claude, GPT, etc.)
- You want scheduled notifications

### Key Characteristics

| Aspect | Details |
|--------|---------|
| **Authentication** | Client Credentials grant |
| **Endpoint** | `POST https://api.zoom.us/v2/im/chat/messages` |
| **Message Format** | Rich cards with components |
| **Scopes** | `imchat:bot` (auto-added) |
| **User Experience** | Messages appear from your bot |
| **Interactivity** | Buttons, forms, dropdowns, webhooks |

### Example Use Cases

1. **Support Bot**
   ```
   Bot: "How can I help you?"
   [Help Center] [Contact Support] [Report Bug]
   ```

2. **Approval Workflow**
   ```
   Bot: "Expense Report: $500"
   Branch: main
   Requester: John
   [Approve] [Reject]
   ```

3. **AI Assistant**
   ```
   User: "/ask What's the weather?"
   Bot: "The weather in San Francisco is 72°F and sunny."
   ```

## Feature Comparison

| Feature | Team Chat API | Chatbot API |
|---------|---------------|-------------|
| **Plain Text Messages** | ✅ | ✅ |
| **Markdown** | ✅ | ✅ |
| **Rich Cards** | ❌ | ✅ |
| **Buttons** | ❌ | ✅ |
| **Forms** | ❌ | ✅ |
| **Dropdowns** | ❌ | ✅ |
| **Images** | ✅ (basic) | ✅ (rich) |
| **Slash Commands** | ❌ | ✅ |
| **Webhooks** | ❌ | ✅ |
| **Button Click Handling** | ❌ | ✅ |
| **Form Submissions** | ❌ | ✅ |

## Authentication Comparison

### Team Chat API (User OAuth)

**Flow**: authorization_code  
**Requires**: User login and consent  
**Token Scope**: User's data only

```javascript
// Step 1: Redirect user to OAuth consent page
const authUrl = `https://zoom.us/oauth/authorize?response_type=code&client_id=${CLIENT_ID}&redirect_uri=${REDIRECT_URI}`;

// Step 2: Exchange auth code for access token
const tokens = await exchangeCodeForToken(code);

// Step 3: Use access token to send messages
fetch('https://api.zoom.us/v2/chat/users/me/messages', {
  headers: { 'Authorization': `Bearer ${tokens.access_token}` }
});
```

### Chatbot API (Client Credentials)

**Flow**: client_credentials  
**Requires**: No user login  
**Token Scope**: Bot actions only

```javascript
// Step 1: Get bot token (no user interaction)
const credentials = Buffer.from(`${CLIENT_ID}:${CLIENT_SECRET}`).toString('base64');
const response = await fetch('https://zoom.us/oauth/token', {
  method: 'POST',
  headers: { 'Authorization': `Basic ${credentials}` },
  body: 'grant_type=client_credentials'
});

const { access_token } = await response.json();

// Step 2: Use access token to send bot messages
fetch('https://api.zoom.us/v2/im/chat/messages', {
  headers: { 'Authorization': `Bearer ${access_token}` }
});
```

## Can I Use Both?

**Yes!** You can use both APIs in the same application.

**Example**: Task management app
- **Team Chat API**: User creates a task → message appears as "User created task #123"
- **Chatbot API**: Bot sends reminders → "Task #123 is due today [View] [Snooze]"

## Decision Tree

```
Need rich interactive messages?
├─ Yes → Chatbot API
└─ No
   └─ Need webhooks (slash commands, button clicks)?
      ├─ Yes → Chatbot API
      └─ No
         └─ Messages should appear as user?
            ├─ Yes → Team Chat API
            └─ No → Chatbot API
```

## Common Misconceptions

### ❌ "I need to use Server-to-Server OAuth for bots"
**Reality**: Chatbots require **General App (OAuth)**, not Server-to-Server OAuth. S2S apps don't support the Chatbot feature.

### ❌ "Team Chat API can send buttons"
**Reality**: Only Chatbot API supports interactive components (buttons, forms, dropdowns).

### ❌ "Chatbot API requires user login"
**Reality**: Chatbot API uses client_credentials flow (no user login needed).

### ❌ "OAuth token endpoint is `/oauth/token`"
**Reality**: Use `https://zoom.us/oauth/token` for token exchange. Keep `https://zoom.us/oauth/authorize` for the user consent step.

### ❌ "I can only use one API per app"
**Reality**: You can use both APIs in the same application.

## Next Steps

### If you chose **Team Chat API**:
1. [Environment Setup](environment-setup.md) - Get credentials
2. [OAuth Setup](../examples/oauth-setup.md) - Implement OAuth flow
3. [Send Message](../examples/send-message.md) - Send your first message

### If you chose **Chatbot API**:
1. [Environment Setup](environment-setup.md) - Get credentials (including Bot JID)
2. [Chatbot Setup](../examples/chatbot-setup.md) - Build your first bot
3. [Webhook Architecture](webhooks.md) - Understand webhook events

## Resources

- [Official Team Chat API Docs](https://developers.zoom.us/docs/api/rest/reference/chat/)
- [Official Chatbot API Docs](https://developers.zoom.us/docs/api/rest/reference/chatbot/)
- [Chatbot Quickstart Sample](https://github.com/zoom/chatbot-nodejs-quickstart)
````

</details>
