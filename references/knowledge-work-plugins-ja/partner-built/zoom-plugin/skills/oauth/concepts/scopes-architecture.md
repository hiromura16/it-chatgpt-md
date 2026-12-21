# スコープアーキテクチャ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/oauth/concepts/scopes-architecture.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/oauth/concepts/scopes-architecture.md`

# スコープアーキテクチャ

Zoom OAuth は、スコープを使用して API アクセスを制限します。クラシックと粒状スコープの違いを理解することは重要なことです。

## スコープタイプ

| 種類 | 形式 | 例 | 状態 |
|------|--------|---------|--------|
| **古典** | `resource:level` | `meeting:write:admin` | アクティブ |
| **グラノーラ** | `service:action:data_claim:access` | `meeting:write:meeting:admin` | アクティブ(新規) |

## 従来のスコープ

### 形式

``````text
問い合わせ:{action}:{level}
``````

**例**
- `meeting:read` - ユーザーのミーティングを読んでください
- `meeting:write:admin` - すべてのアカウントユーザーのための作成/更新会議
- `recording:read:master` - すべてのサブアカウントで録画を読みます

### スコープレベル

| レベル | 交通アクセス | 誰が承認できるか | 例 |
|-------|--------|-------------------|---------|
| **(なし)** | 独自のデータのみ | ユーザ名 | `meeting:read` |
| `:admin` | 口座全体 | 必要な管理者の役割 | `meeting:write:admin` |
| `:master` | 多口座 | 口座所有者のみ | `user:master` |

### 一般的な古典的なスコープ

``````text
会議:read # ミーティングを表示
会議: # 作成/編集 ミーティング 
meeting:write:admin # すべてのアカウントミーティングを管理する

user:read # プロフィールを表示
user:write:admin # アカウント ユーザーを管理する

レコーディング:read # 自分の録音を見る
レコーディング:write:admin # アカウントの記録の管理

webinar:read # 独自のウェビナーを見る
webinar:write:admin # 管理アカウントのウェビナー

imchat:ボット#チームチャットボットアクセス
``````

## 詳細スコープ

### 形式

``````text
問い合わせ data_claim }:{ access_level }
``````

**例**
- `meeting:read:meeting:user` - ユーザーのミーティングを読んでください
- `meeting:write:invite_links:admin` - 招待状をアカウントに作成する
- `recording:delete:recording_file:admin` - 録画ファイルアカウントを全体的に削除する

### コンポーネント

1. **業務内容** : APIカテゴリ(ミーティング、ユーザー、録画など)
2. **アクション** : 操作(読み書き、削除等)
3. **data_claim** : 特定のデータ型(ミーティング、参加者、 invite_links 等)
4. **access_level** : 利用範囲(ユーザー、管理者、アカウント等)

### アクセスレベル(粒度)

| レベル | 交通アクセス | 例 |
|-------|--------|---------|
| `user` | 独自のデータ | `meeting:read:meeting:user` |
| `admin` | 口座全体 | `meeting:write:meeting:admin` |
| `account` | 口座設定 | `account:read:settings:account` |

## クラシック対粒比較

### 会議スコープ例

| 古典 | 粒状等価 |
|---------|---------------------|
| `meeting:read` | `meeting:read:meeting:user` + `meeting:read:list_meetings:user` |
| `meeting:write:admin` | `meeting:write:meeting:admin` + `meeting:write:settings:admin` + もっと |

### なぜ粒状スコープ試験

**クラシックスコープ** は、幅:
- `meeting:write:admin` 会議の書き込み権限を全文に付与
- 作成、更新、削除、設定などが含まれます。

**粒状スコープ** は特定のもの:
- `meeting:write:meeting:admin` - 作成/更新会議のみ
- `meeting:delete:meeting:admin` - 会議のみ削除 
- `meeting:write:settings:admin` - 更新設定のみ

**ライイースト・プリビレッジの原則:** 必要な範囲のみを要求します。

## クラシックとグラノーラのチョイス

### いつクラシックを使うか:
- 広いアクセス(例、会議の完全管理)が必要です。
- スコープ管理が優先される
- レガシーアプリの移行

### 粒状にするとき使用して下さい:
- 特定の権限のみが必要
- 最低限の特権の原則を実装する
- セキュリティに敏感なアプリの構築

### ミックスできますか?

✅ **はい** は、同じアプリでクラシックと粒状スコープの両方をリクエストできます。

``````text
scope=meeting:read user:write:admin ミーティング:write: invite_links :admin
``````

## スコープのリクエスト

### アプリ作成中(S2S OAuth、チャットボット)

スコープはZoom Marketplaceで設定されています。
1. アプリの検索 https://marketplace.zoom.us
2. 「スコープ」タブをクリックします
3. 必要なスコープ(クラシックまたはグラニュー)を選択します。
4. 「Continue」をクリック

トークンには、設定されたスコープがすべて含まれています。

### 認証中(ユーザー OAuth、デバイスフロー)

スコープは、認証URLでリクエストされます。

``````text
const authURL = new URL('https://zoom.us/oauth/authorize');
authURL.searchParams.set('response_type', 'code');
authURL.searchParams.set('client_id', CLIENT_ID);
authURL.searchParams.set('redirect_uri', REDIRECT_URI);

// 特定のスコープをリクエストする(スペース区切り)
authURL.searchParams.set('scope', 'meeting:read user:read recording:read');

// ユーザーは、これらのスコープをリストする同意画面が表示されます
``````

## スコープの一貫したスクリーン

ユーザーがアプリを承認すると、次のようになります。

``````text
[あなたのアプリ名] したい:

✓ 会議(ミーティング:read)を表示
✓ あなたのプロフィールを表示(user:read) 
✓ あなたの録音を表示(録画:読み込み)

[拒否] [認証]
``````

## スコープエラー

### エラー4711:スコープのMismatch

**原因:** トークンのスコープには、API エンドポイントに必要なスコープは含まれていません。

**事例:**
``````text
// トークンは: 会議:read
// API は、ミーティング:write を要求します。
await axios.post('https://api.zoom.us/v2/users/me/meetings', {...}, {
  headers: { Authorization: `Bearer ${token}` }
});
// エラー4711:不十分なスコープ
``````

**ソリューション:**
1. Zoomマーケットプレイス(S2S/Chatbot)で必要なスコープを追加
2. リクエスト URL の OR スコープ (User/Device)
3. 新規スコープを付与するユーザを再承認

## トークンスコープの確認

### アクセストークンスコープのデコード

``````text
// S2S OAuth:トークン応答で返されるスコープ
const { access_token, scope } = tokenResponse.data;
console.log('Scopes:', scope); // "meeting:read user:read の録音:write"

// ユーザー OAuth: トークン交換時に返されるスコープ
const { access_token, scope } = tokenResponse.data;
console.log('Granted scopes:', scope.split(' ')); // ['meeting:read', 'user:read',...]
``````

### トークンスコープを取得する API

``````text
curl -H "Authorization: Bearer {access_token}" \
  https://zoom.us/oauth/token
``````

## 推奨事項

### 1. 要求の最低の規模は必要としました

``````text
// 〇 AVOID: 必要なときに広い管理者アクセスを要求する
scope: "meeting:write:admin user:write:admin recording:write:admin"

// ✅ プレファー:必要なものをだけリクエストする
scope: "meeting:read user:read"
``````

### 2. 特定の操作のための粒状規模を使用して下さい

``````text
// 〇 クラシック(ブロード)
scope: "meeting:write:admin" // 作成、更新、削除、設定などが含まれます。

// ✅ 粒状(特異)
scope: "meeting:write:meeting:admin" // 作成/更新会議のみ
``````

### 3. 書類の必要範囲

``````text
/**
 * Create a meeting for a user
 * Required scope: meeting:write:admin (Classic) or meeting:write:meeting:admin (Granular)
 */
async function createMeeting(userId, meetingData) {
  // ...
}
``````

## 参照文書

- **従来のスコープ** → [../references/classic-scopes.md](../references/classic-scopes.md)
- **詳細スコープ** → [../references/granular-scopes.md](../references/granular-scopes.md)
- **スコープエラー** → [../troubleshooting/scope-issues.md](../troubleshooting/scope-issues.md)

---

<details>
<summary>原文を開く</summary>

````text
# Scopes Architecture

Zoom OAuth uses scopes to limit API access. Understanding Classic vs Granular scopes is critical.

## Scope Types

| Type | Format | Example | Status |
|------|--------|---------|--------|
| **Classic** | `resource:level` | `meeting:write:admin` | Active |
| **Granular** | `service:action:data_claim:access` | `meeting:write:meeting:admin` | Active (newer) |

## Classic Scopes

### Format

```
{resource}:{action}:{level}
```

**Examples:**
- `meeting:read` - Read user's own meetings
- `meeting:write:admin` - Create/update meetings for all account users
- `recording:read:master` - Read recordings across all sub-accounts

### Scope Levels

| Level | Access | Who Can Authorize | Example |
|-------|--------|-------------------|---------|
| **(none)** | Own data only | Any user | `meeting:read` |
| `:admin` | Account-wide | Admin role required | `meeting:write:admin` |
| `:master` | Multi-account | Account owner only | `user:master` |

### Common Classic Scopes

```
meeting:read               # View own meetings
meeting:write              # Create/edit own meetings  
meeting:write:admin        # Manage all account meetings

user:read                  # View own profile
user:write:admin           # Manage account users

recording:read             # View own recordings
recording:write:admin      # Manage account recordings

webinar:read               # View own webinars
webinar:write:admin        # Manage account webinars

imchat:bot                 # Team Chat bot access
```

## Granular Scopes

### Format

```
{service}:{action}:{data_claim}:{access_level}
```

**Examples:**
- `meeting:read:meeting:user` - Read user's own meetings
- `meeting:write:invite_links:admin` - Create invite links for account
- `recording:delete:recording_file:admin` - Delete recording files account-wide

### Components

1. **service**: API category (meeting, user, recording, etc.)
2. **action**: Operation (read, write, delete, etc.)
3. **data_claim**: Specific data type (meeting, participant, invite_links, etc.)
4. **access_level**: Scope of access (user, admin, account, etc.)

### Access Levels (Granular)

| Level | Access | Example |
|-------|--------|---------|
| `user` | Own data | `meeting:read:meeting:user` |
| `admin` | Account-wide | `meeting:write:meeting:admin` |
| `account` | Account settings | `account:read:settings:account` |

## Classic vs Granular Comparison

### Meetings Scope Example

| Classic | Granular Equivalent |
|---------|---------------------|
| `meeting:read` | `meeting:read:meeting:user` + `meeting:read:list_meetings:user` |
| `meeting:write:admin` | `meeting:write:meeting:admin` + `meeting:write:settings:admin` + more |

### Why Granular Scopes Exist

**Classic scopes** are broad:
- `meeting:write:admin` grants ALL meeting write permissions account-wide
- Includes create, update, delete, settings, etc.

**Granular scopes** are specific:
- `meeting:write:meeting:admin` - Only create/update meetings
- `meeting:delete:meeting:admin` - Only delete meetings  
- `meeting:write:settings:admin` - Only update settings

**Principle of Least Privilege:** Request only the granular scopes you need.

## Choosing Between Classic and Granular

### Use Classic When:
- You need broad access (e.g., full meeting management)
- Simpler scope management preferred
- Legacy app migration

### Use Granular When:
- You need specific permissions only
- Implementing principle of least privilege
- Building security-sensitive apps

### Can You Mix?

✅ **Yes**, you can request both Classic and Granular scopes in the same app.

```
scope=meeting:read user:write:admin meeting:write:invite_links:admin
```

## Requesting Scopes

### During App Creation (S2S OAuth, Chatbot)

Scopes are configured in Zoom Marketplace:
1. Go to your app in https://marketplace.zoom.us
2. Click "Scopes" tab
3. Select required scopes (Classic or Granular)
4. Click "Continue"

Token will include all configured scopes.

### During Authorization (User OAuth, Device Flow)

Scopes are requested in authorization URL:

```javascript
const authURL = new URL('https://zoom.us/oauth/authorize');
authURL.searchParams.set('response_type', 'code');
authURL.searchParams.set('client_id', CLIENT_ID);
authURL.searchParams.set('redirect_uri', REDIRECT_URI);

// Request specific scopes (space-separated)
authURL.searchParams.set('scope', 'meeting:read user:read recording:read');

// User sees consent screen listing these scopes
```

## Scope Consent Screen

When user authorizes your app, they see:

```
[Your App Name] wants to:

✓ View your meetings (meeting:read)
✓ View your profile (user:read)  
✓ View your recordings (recording:read)

[Deny] [Authorize]
```

## Scope Errors

### Error 4711: Scope Mismatch

**Cause:** Token's scopes don't include required scope for API endpoint.

**Example:**
```javascript
// Token has: meeting:read
// API requires: meeting:write
await axios.post('https://api.zoom.us/v2/users/me/meetings', {...}, {
  headers: { Authorization: `Bearer ${token}` }
});
// Error 4711: Insufficient scope
```

**Solution:**
1. Add required scope in Zoom Marketplace (S2S/Chatbot)
2. OR request scope in authorization URL (User/Device)
3. Re-authorize user to grant new scopes

## Checking Token Scopes

### Decode Access Token Scopes

```javascript
// S2S OAuth: scopes returned in token response
const { access_token, scope } = tokenResponse.data;
console.log('Scopes:', scope); // "meeting:read user:read recording:write"

// User OAuth: scopes returned during token exchange
const { access_token, scope } = tokenResponse.data;
console.log('Granted scopes:', scope.split(' ')); // ['meeting:read', 'user:read', ...]
```

### API to Get Token Scopes

```bash
curl -H "Authorization: Bearer {access_token}" \
  https://zoom.us/oauth/token
```

## Best Practices

### 1. Request Minimum Scopes Needed

```javascript
// ❌ AVOID: Requesting broad admin access when not needed
scope: "meeting:write:admin user:write:admin recording:write:admin"

// ✅ PREFER: Request only what you need
scope: "meeting:read user:read"
```

### 2. Use Granular Scopes for Specific Operations

```javascript
// ❌ Classic (broad)
scope: "meeting:write:admin" // Includes create, update, delete, settings, etc.

// ✅ Granular (specific)
scope: "meeting:write:meeting:admin" // Only create/update meetings
```

### 3. Document Required Scopes

```javascript
/**
 * Create a meeting for a user
 * Required scope: meeting:write:admin (Classic) or meeting:write:meeting:admin (Granular)
 */
async function createMeeting(userId, meetingData) {
  // ...
}
```

## Reference Documentation

- **Classic Scopes** → [../references/classic-scopes.md](../references/classic-scopes.md)
- **Granular Scopes** → [../references/granular-scopes.md](../references/granular-scopes.md)
- **Scope Errors** → [../troubleshooting/scope-issues.md](../troubleshooting/scope-issues.md)
````

</details>
