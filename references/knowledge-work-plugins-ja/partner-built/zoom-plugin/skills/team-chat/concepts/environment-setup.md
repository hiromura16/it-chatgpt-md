# 環境設定

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/concepts/environment-setup.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/concepts/environment-setup.md`

# 環境設定

Zoomチームチャット開発環境の設定、認証情報の取得、アプリの設定を完全ガイド

## 前提条件

- Zoomアカウント
- 口座所有者、管理者、または **開発者のためのZoom** 役割が有効

### 「開発者のためのZoom」を有効にします ロール

所有者/管理者権限を持たない場合:

1. 管理者に依頼して、管理者に許可を申請 **開発者のためのZoom** インフォメーション
2. ナビゲーション: **ユーザー管理** → **役割の** → **ロール設定** → **高度な機能**
3. 有効活用 **プロフィール** とりあえず **編集** チェックボックス **開発者のためのZoom**

[開発者の役割のためのZoom](https://developers.zoom.us/img/nextImageExportOptimizer/UBF-role-prerequisite-opt-1080.WEBP)

## ステップ1:Zoomアプリを作成する

### 1.1 App の市場にアクセスして下さい

1. 行き方 [Zoomアプリマーケットプレイス](https://marketplace.zoom.us/)
2. クリック **開発** → **アプリのビルド**

### 1.2 アプリの種類を選択

**選択する** : **一般的なアプリ** (OAuth)

> ⚠️ **CRITICAL** : 「サーバーからサーバーへ OAuth」を選択しないでください。
> 
> **おすすめの理由** : Server-to-Server OAuth アプリは、Teamチャット/チャットボット機能をサポートしていません。一般的なアプリ(OAuth)のみがチャットボットとチームチャット統合をサポートしています。

## ステップ2:基本情報

**基本情報** ページに、アプリの設定を行います。

### 2.1 お名前

自動生成されたアプリ名を更新します。
- 編集アイコン(鉛筆)をクリック
- お名前(例:「マイチームチャットボット」)を入力してください。
- フィールドの外で保存する

### 2.2 アプリ管理タイプ

アプリが管理される方法を選択します。

| 種類 | ユースケース | トークンフロー |
|------|----------|------------|
| **管理者管理** | 社内ボット、通知、ヘルプデスク | チャットボットにおすすめ |
| **ユーザー管理** | 個人ボット、個々のユーザーツール | ユーザー固有のアプリ |

**ほとんどのチャットボット** : 選択する **管理者管理**

**重要** : 利用可能な機能とスコープにアプリ管理タイプが影響します。後で変更する場合は、選択した機能とスコープを再確認します。

### 2.3 アプリ認証(自動生成)

ビルドフローは、自動的に生成します。

| 資格情報 | 環境 |
|------------|-------------|
| **クライアントID** | 開発・生産 |
| **クライアントシークレット** | 開発・生産 |

**注意:** : 開発資格と生産資格は異なります。

### 2.4 OAuth情報

#### OAuth 再送信 URL (必須)

OAuth コールバックエンドポイントを入力してください。

**ローカル開発**:
``````text
http://YOUR_DEV_HOST:4000/auth/callback
``````

**産品展示**:
``````text
https://yourdomain.com/auth/callback
``````

#### OAuth 許可リスト (必須)

有効な OAuth リダイレクトとして許可されるべきすべての URL を追加します。

**使用例**:
- 完全なURL: `https://subdomain.domain.tld/path/oauth/callback`
- ベース URL: `https://subdomain.domain.tld`

## ステップ3:チームチャットを有効にする(チャットボットAPIのみ)

> **このページをスキップ** チームチャットAPIのみを使用している場合(ユーザーレベルのメッセージング)

### 3.1 特徴のページに移動

**仕様**ページ→**表面を覆う**タブに移動

### 3.2 チームチャット製品を選択

**アプリを使用する場所を選択します** で、**チームチャット** をチェックします。

### 3.3 App URL の設定

| 項目 | バリュー | 例 |
|-------|-------|---------|
| **ページのURL** | アプリのホームページ | `https://yourdomain.com` |
| **ドメイン許可リスト** | URL Zoomクライアントは、 | `https://yourdomain.com` |

### 3.4 チームチャットサブスクリプションを有効にする

webhookの設定:

| 項目 | バリュー | 例 |
|-------|-------|---------|
| **コマンドをスラッシュ** | ボットを呼び出すコマンド | `/mybot` |
| **ボットエンドポイント URL** | Webhookエンドポイント | `https://yourdomain.com/webhook` |

> **重要なポイント** : チームチャットのサブスクリプションを有効にしない限り、ボットはチームチャットには表示されません!

## ステップ4: 認証情報を入手

### 4.1 アプリ認証 (Both API)

ナビゲート **アプリの認証** → **開発実績**

| 資格情報 | どこからでも見つけられる |
|------------|---------------|
| **クライアントID** | アプリの認証 → 開発 |
| **クライアントシークレット** | アプリの認証 → 開発 (「表示」をクリック) |
| **口座ID** | アプリの認証 → 開発 |

### 4.2 ボットJID (チャットボット APIのみ)

> **注意:** : ボットJIDは、機能タブでチャットボットを有効にするAFTERのみ表示されます

**ボットJIDを見つける**:

1. 左サイドバーの**仕様**タブに移動
2. 必ず **チャットボット** トグルがオンにされていること **ON**
3. **チャットボット**セクションをクリックして拡大します
4. スクロールして**ボット認証**セクションに
5. 二つの JID が表示されます。
   - **ボット・ジャパンド(開発)** : 試験用
   - **ボット・ジェイド(生産)** : ライブアプリの活用

**形式**: `v1abc123xyz@xmpp.zoom.us`

### 4.3 Webhookシークレットトークン(チャットボットAPIのみ)

ナビゲート **仕様** → **チームチャットサブスクリプション** → **秘密トークン**

このトークンは、webhook 署名を検証するために使われます。

### 4.4 認証情報

| 資格情報 | チームチャット API | チャットボット API | 所在地:東京都 |
|------------|---------------|-------------|----------|
| クライアントID | ✅ 必須 | ✅ 必須 | アプリの認証 → 開発 |
| クライアントシークレット | ✅ 必須 | ✅ 必須 | アプリの認証 → 開発 |
| 口座ID | ❌ | ✅ 必須 | アプリの認証 → 開発 |
| ボット・ジェイド | ❌ | ✅ 必須 | 機能 → チャットボット → ボット認証 |
| 秘密トークン | ❌ | ✅ 必須 | 機能 → チームチャットサブスクリプション |

## ステップ5:スコープの設定

アプリの**スコープ**ページに移動します。

### チームチャット API スコープ

手動でこれらのスコープを追加します。

- `chat_message:write` - メッセージの送信
- `chat_message:read` - メッセージを読んでください
- `chat_channel:read` - リストチャンネル
- `chat_channel:write` - チャンネルの作成/管理

### Chatbot API スコープ

Teamチャットサブスクリプションを有効にすると、これらのスコープは**自動的に加えられる**です。

- `imchat:bot` - チャットボットの基本機能
- `team_chat:read:list_user_channels:admin` - リストチャンネル
- `team_chat:read:list_members:admin` - リストメンバー

## ステップ6:.envファイルを作成する

### チームチャットAPI(ユーザーレベル)

``````text
# .env ファイル
ZOOM_CLIENT_ID=your_client_id_here
ZOOM_CLIENT_SECRET=your_client_secret_here
ZOOM_REDIRECT_URI=http://YOUR_DEV_HOST:4000/auth/callback

PORT=4000
``````

### Chatbot API (ボットレベル) の場合

``````text
# .env ファイル
ZOOM_CLIENT_ID=your_client_id_here
ZOOM_CLIENT_SECRET=your_client_secret_here
ZOOM_BOT_JID=v1abc123xyz@xmpp.zoom.us
ZOOM_VERIFICATION_TOKEN=your_webhook_secret_token
ZOOM_ACCOUNT_ID=your_account_id

PORT=4000
``````

### .env.exampleテンプレート

プロジェクトルートでこのファイルを作成します。

``````text
# Zoomアプリの認証(API両方必須)
ZOOM_CLIENT_ID=
ZOOM_CLIENT_SECRET=
ZOOM_REDIRECT_URI=http://YOUR_DEV_HOST:4000/auth/callback

# チャットボット認証 (チャットボット API のみ必須)
ZOOM_BOT_JID=
ZOOM_VERIFICATION_TOKEN=
ZOOM_ACCOUNT_ID=

# サーバー構成
PORT=4000
``````

## ステップ7:アプリをテストする

**ローカルテスト** のページで:

### 7.1 アプリをアカウントに追加する

1. クリック **今すぐアプリを追加**
2. **許可する** をクリックして、アプリを承認します
3. OAuth リダイレクトURLにリダイレクトされます

### 7.2 プレビューアプリリスト

**アプリリストページをプレビュー** をクリックして、アプリが市場にあるかを確認します。

### 7.3 チームメンバーと共有

ユーザーのアカウントで他のユーザーとアプリを共有するために:

1. **認証URL**セクションに移動
2. クリック **生成する**
3. クリック **コピー**
4. チームメンバーとURLを共有

> **注意:**:ベータアプリは、開発者のZoomアカウント(セキュリティ制限)のメンバーがインストールできるだけ。

## 共通設定の問題

| 問題 | 原因 | 解決方法 |
|-------|-------|----------|
| ボットJIDは表示されません | チャットボット機能が有効でない | 機能タブに移動し、チャットボットをオンに切り替えます |
| 秘密トークンが見つからない | チームチャットのサブスクリプションが有効でない | チームチャットのサブスクリプションを有効にします 特徴 → 表面 |
| OAuth リダイレクトエラー | リストを許可しない URL をリダイレクトする | リストを OAuth にフルリダイレクト URL を追加 |
| スコープが表示されない | 間違ったアプリタイプ | S2Sではなく、一般的なアプリ(OAuth)を作成したことを確認してください |
| アプリを追加することはできません | 必須構成を欠く | 基本情報と機能のすべてのステップを完了 |

## 検証チェックリスト

開発を進める前に、以下の確認を行ってください。

- [ ] 作成 **一般的なアプリ(OAuth)** (サーバーからサーバーへアクセスしない)
- [ ] 適切なアプリ管理タイプを選択
- [ ] OAuth リダイレクトURLの設定
- [ ] OAuth に URL を追加することでリストが許可される
- [ ] SurfaceタブでTeamチャットを有効にしました(チャットボット用)
- [ ] チームチャットサブスクリプションの設定(チャットボット用)
- [ ] 必要なスコープをすべて追加
- [ ] 必要なすべての資格情報を取得
- [ ] .env ファイルを認証情報で作成
- [ ] 成功してアカウントにアプリを追加

## 次の手順

### チームチャット API の場合:
1. [認証フロー](authentication.md) - OAuth の理解
2. [OAuth セットアップ例](../examples/oauth-setup.md) - OAuth の実装
3. [送信メッセージ例](../examples/send-message.md) - 送信最初のメッセージ

### Chatbot API の場合:
1. [Webhook アーキテクチャ](webhooks.md) - Webhooks の理解
2. [チャットボット設定例](../examples/chatbot-setup.md) - ボットをビルドする
3. [メッセージカード参照](../references/message-cards.md) - リッチメッセージを作成する

## 参考資料

- [Zoomアプリマーケットプレイス](https://marketplace.zoom.us/)
- [OAuth ドキュメント](https://developers.zoom.us/docs/integrations/oauth/)
- [チャットボットドキュメント](https://developers.zoom.us/docs/team-chat/chatbot/extend/)
- [ロールマネジメントの活用](https://support.zoom.us/hc/en-us/articles/115001078646)

---

<details>
<summary>原文を開く</summary>

````text
# Environment Setup

Complete guide to configuring your Zoom Team Chat development environment, obtaining credentials, and setting up your app.

## Prerequisites

- Zoom account
- Account owner, admin, or **Zoom for developers** role enabled

### Enable "Zoom for developers" Role

If you don't have owner/admin privileges:

1. Ask your admin to enable the **Zoom for developers** role
2. Navigate to: **User Management** → **Roles** → **Role Settings** → **Advanced features**
3. Enable **View** and **Edit** checkboxes for **Zoom for developers**

![Zoom for developers role](https://developers.zoom.us/img/nextImageExportOptimizer/UBF-role-prerequisite-opt-1080.WEBP)

## Step 1: Create Zoom App

### 1.1 Access App Marketplace

1. Go to [Zoom App Marketplace](https://marketplace.zoom.us/)
2. Click **Develop** → **Build App**

### 1.2 Select App Type

**Select**: **General App** (OAuth)

> ⚠️ **CRITICAL**: Do NOT select "Server-to-Server OAuth"
> 
> **Why**: Server-to-Server OAuth apps do NOT support the Team Chat/Chatbot features. Only General App (OAuth) supports chatbots and team chat integrations.

## Step 2: Basic Information

On the **Basic Info** page, configure your app:

### 2.1 App Name

Update the auto-generated app name:
- Click the edit icon (pencil)
- Enter your app name (e.g., "My Team Chat Bot")
- Click outside the field to save

### 2.2 App Management Type

Choose how your app is managed:

| Type | Use Case | Token Flow |
|------|----------|------------|
| **Admin-managed** | Company-wide bots, notifications, helpdesk | Recommended for chatbots |
| **User-managed** | Personal bots, individual user tools | For user-specific apps |

**For most chatbots**: Choose **Admin-managed**

**Important**: App management type affects available features and scopes. If you change it later, reconfirm your selected features and scopes.

### 2.3 App Credentials (Auto-generated)

The build flow automatically generates:

| Credential | Environment |
|------------|-------------|
| **Client ID** | Development & Production |
| **Client Secret** | Development & Production |

**Note**: Development and production credentials are different.

### 2.4 OAuth Information

#### OAuth Redirect URL (Required)

Enter your OAuth callback endpoint:

**Local development**:
```
http://YOUR_DEV_HOST:4000/auth/callback
```

**Production**:
```
https://yourdomain.com/auth/callback
```

#### OAuth Allow Lists (Required)

Add all URLs that Zoom should allow as valid OAuth redirects:

**Examples**:
- Complete URL: `https://subdomain.domain.tld/path/oauth/callback`
- Base URL: `https://subdomain.domain.tld`

## Step 3: Enable Team Chat (Chatbot API Only)

> **Skip this step** if you're only using Team Chat API (user-level messaging)

### 3.1 Navigate to Features Page

Go to **Features** page → **Surface** tab

### 3.2 Select Team Chat Product

In **Select where to use your app**, check **Team Chat**

### 3.3 Configure App URLs

| Field | Value | Example |
|-------|-------|---------|
| **Home URL** | Your app's home page | `https://yourdomain.com` |
| **Domain Allow List** | URLs Zoom client should accept | `https://yourdomain.com` |

### 3.4 Enable Team Chat Subscription

Configure webhook settings:

| Field | Value | Example |
|-------|-------|---------|
| **Slash Command** | Command to invoke bot | `/mybot` |
| **Bot Endpoint URL** | Webhook endpoint | `https://yourdomain.com/webhook` |

> **Critical**: Your bot will NOT appear in Team Chat unless you enable Team Chat Subscription!

## Step 4: Get Credentials

### 4.1 App Credentials (Both APIs)

Navigate to **App Credentials** → **Development**:

| Credential | Where to Find |
|------------|---------------|
| **Client ID** | App Credentials → Development |
| **Client Secret** | App Credentials → Development (Click "View") |
| **Account ID** | App Credentials → Development |

### 4.2 Bot JID (Chatbot API Only)

> **Note**: Bot JID only appears AFTER enabling Chatbot in Features tab

**To find Bot JID**:

1. Go to **Features** tab in left sidebar
2. Ensure **Chatbot** toggle is **ON**
3. Click **Chatbot** section to expand
4. Scroll to **Bot Credentials** section
5. You'll see two JIDs:
   - **Bot JID (Development)**: Use for testing
   - **Bot JID (Production)**: Use for live apps

**Format**: `v1abc123xyz@xmpp.zoom.us`

### 4.3 Webhook Secret Token (Chatbot API Only)

Navigate to **Features** → **Team Chat Subscriptions** → **Secret Token**

This token is used to verify webhook signatures.

### 4.4 Credentials Summary

| Credential | Team Chat API | Chatbot API | Location |
|------------|---------------|-------------|----------|
| Client ID | ✅ Required | ✅ Required | App Credentials → Development |
| Client Secret | ✅ Required | ✅ Required | App Credentials → Development |
| Account ID | ❌ | ✅ Required | App Credentials → Development |
| Bot JID | ❌ | ✅ Required | Features → Chatbot → Bot Credentials |
| Secret Token | ❌ | ✅ Required | Features → Team Chat Subscriptions |

## Step 5: Configure Scopes

Navigate to **Scopes** page in your app.

### Team Chat API Scopes

Manually add these scopes:

- `chat_message:write` - Send messages
- `chat_message:read` - Read messages
- `chat_channel:read` - List channels
- `chat_channel:write` - Create/manage channels

### Chatbot API Scopes

When you enable Team Chat Subscription, these scopes are **automatically added**:

- `imchat:bot` - Basic chatbot functionality
- `team_chat:read:list_user_channels:admin` - List channels
- `team_chat:read:list_members:admin` - List members

## Step 6: Create .env File

### For Team Chat API (User-Level)

```bash
# .env file
ZOOM_CLIENT_ID=your_client_id_here
ZOOM_CLIENT_SECRET=your_client_secret_here
ZOOM_REDIRECT_URI=http://YOUR_DEV_HOST:4000/auth/callback

PORT=4000
```

### For Chatbot API (Bot-Level)

```bash
# .env file
ZOOM_CLIENT_ID=your_client_id_here
ZOOM_CLIENT_SECRET=your_client_secret_here
ZOOM_BOT_JID=v1abc123xyz@xmpp.zoom.us
ZOOM_VERIFICATION_TOKEN=your_webhook_secret_token
ZOOM_ACCOUNT_ID=your_account_id

PORT=4000
```

### .env.example Template

Create this file in your project root:

```bash
# Zoom App Credentials (Required for both APIs)
ZOOM_CLIENT_ID=
ZOOM_CLIENT_SECRET=
ZOOM_REDIRECT_URI=http://YOUR_DEV_HOST:4000/auth/callback

# Chatbot Credentials (Required for Chatbot API only)
ZOOM_BOT_JID=
ZOOM_VERIFICATION_TOKEN=
ZOOM_ACCOUNT_ID=

# Server Configuration
PORT=4000
```

## Step 7: Test Your App

On the **Local Test** page:

### 7.1 Add App to Your Account

1. Click **Add App Now**
2. Click **Allow** to authorize the app
3. You'll be redirected to your OAuth redirect URL

### 7.2 Preview App Listing

Click **Preview Your App Listing Page** to see how your app appears in the marketplace.

### 7.3 Share with Team Members

To share your app with other users on your account:

1. Go to **Authorization URL** section
2. Click **Generate**
3. Click **Copy**
4. Share the URL with your team members

> **Note**: Beta apps can only be installed by members of the developer's Zoom account (security restriction).

## Common Setup Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| Bot JID not visible | Chatbot feature not enabled | Go to Features tab, toggle Chatbot ON |
| Can't find Secret Token | Team Chat Subscription not enabled | Enable Team Chat Subscription in Features → Surface |
| OAuth redirect error | Redirect URL not in allow list | Add full redirect URL to OAuth allow lists |
| Scopes not appearing | Wrong app type | Verify you created General App (OAuth), not S2S |
| App can't be added | Missing required configuration | Complete all steps in Basic Info and Features |

## Verification Checklist

Before proceeding to development, verify:

- [ ] Created **General App (OAuth)** (not Server-to-Server)
- [ ] Selected appropriate App Management Type
- [ ] Configured OAuth redirect URL
- [ ] Added URLs to OAuth allow lists
- [ ] Enabled Team Chat in Surface tab (for chatbots)
- [ ] Configured Team Chat Subscription (for chatbots)
- [ ] Added all required scopes
- [ ] Obtained all required credentials
- [ ] Created .env file with credentials
- [ ] Successfully added app to your account

## Next Steps

### For Team Chat API:
1. [Authentication Flows](authentication.md) - Understand OAuth
2. [OAuth Setup Example](../examples/oauth-setup.md) - Implement OAuth
3. [Send Message Example](../examples/send-message.md) - Send first message

### For Chatbot API:
1. [Webhook Architecture](webhooks.md) - Understand webhooks
2. [Chatbot Setup Example](../examples/chatbot-setup.md) - Build your bot
3. [Message Cards Reference](../references/message-cards.md) - Create rich messages

## Resources

- [Zoom App Marketplace](https://marketplace.zoom.us/)
- [OAuth Documentation](https://developers.zoom.us/docs/integrations/oauth/)
- [Chatbot Documentation](https://developers.zoom.us/docs/team-chat/chatbot/extend/)
- [Using Role Management](https://support.zoom.us/hc/en-us/articles/115001078646)
````

</details>
