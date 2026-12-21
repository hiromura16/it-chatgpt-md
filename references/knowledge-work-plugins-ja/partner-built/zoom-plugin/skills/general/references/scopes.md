# OAuthの権限範囲

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/references/scopes.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/references/scopes.md`

# OAuthの権限範囲

OAuth スコープは、アプリがアクセスできるものを定義します。

## 概要

スコープは、OAuth 認可時に要求される権限です。必要な範囲だけをリクエストします。

## 重要: スコープタイプ

**OAuth の異なる種類には、次のようなスコープがあります。**

| OAuth 型 | スコープサフィックス | アクセスレベル | 例 |
|------------|--------------|--------------|---------|
| **ユーザー OAuth** | (なし) | 現在のユーザーのデータのみ | `meeting:read` |
| **管理者 OAuth** | `:admin` | 口座の利用者全員 | `meeting:read:admin` |
| **サーバー・ツー・サーバー(S2S)** | `:admin` | 利用者全員がアカウントに(利用者の同意なし) | `meeting:read:admin` |

### 重要な違い

- **ユーザースコープ** ( `meeting:read` ):認証されたユーザーのデータのみにアクセス
- **管理者スコープ** ( `meeting:read:admin`) ):アカウント内のすべてのユーザーのためのアクセスデータ
- **S2S OAuthの特長** : 管理者レベルのスコープを使用するが、ユーザログインを必要としない - バックエンドの統合を意図

### スコープの正しい種類を選択する

| ユースケース | OAuth 型 | スコープ例 |
|----------|------------|---------------|
| ユーザーは、独自の会議を管理します | ユーザー OAuth | `meeting:write` |
| すべてのユーザーのための管理者ダッシュボード | 管理者 OAuth | `meeting:read:admin` |
| バックエンドの自動化(ユーザログインなし) | サーバー・ツー・サーバー | `meeting:write:admin` |
| ユーザーのミーティングを作成するボット | サーバー・ツー・サーバー | `meeting:write:admin` |

## 一般的なスコープ

### 会議

| ユーザースコープ | 管理者スコープ | 説明 |
|------------|-------------|-------------|
| `meeting:read` | `meeting:read:admin` | 会議の詳細を見る |
| `meeting:write` | `meeting:write:admin` | ミーティングの作成、更新、削除 |
| `meeting:master` | `meeting:master:admin` | 会議アクセス |

### ユーザー

| ユーザースコープ | 管理者スコープ | 説明 |
|------------|-------------|-------------|
| `user:read` | `user:read:admin` | ユーザープロフィールを表示 |
| `user:write` | `user:write:admin` | ユーザー設定の更新 |
| `user:master` | `user:master:admin` | 完全なユーザーアクセス |

### レコーディング

| ユーザースコープ | 管理者スコープ | 説明 |
|------------|-------------|-------------|
| `recording:read` | `recording:read:admin` | 録画の表示/ダウンロード |
| `recording:write` | `recording:write:admin` | 録画の削除 |
| `recording:master` | `recording:master:admin` | 録画アクセス |

### ウェビナー

| ユーザースコープ | 管理者スコープ | 説明 |
|------------|-------------|-------------|
| `webinar:read` | `webinar:read:admin` | ウェビナーの詳細を見る |
| `webinar:write` | `webinar:write:admin` | 作成、Webinarsを更新する |
| `webinar:master` | `webinar:master:admin` | 完全なウェビナーアクセス |

### レポート

| ユーザースコープ | 管理者スコープ | 説明 |
|------------|-------------|-------------|
| `report:read` | `report:read:admin` | レポートと分析の表示 |
| `report:master` | `report:master:admin` | レポートアクセス |

## スコープパターン

| パターン | 意味する |
|---------|---------|
| `resource:read` | 読み取り専用アクセス(現在のユーザー) |
| `resource:write` | アクセスを読んで書きます(現在のユーザー) |
| `resource:master` | 削除を含むフルアクセス(現在のユーザー) |
| `resource:read:admin` | 読み取り専用アクセス(アカウント利用者全員) |
| `resource:write:admin` | アクセスを読んで書き込みます(アカウントのユーザー全員) |
| `resource:master:admin` | 削除を含むフルアクセス(アカウントのユーザー全員) |

## 推奨事項

1. **最小限のスコープをリクエストする** - 必要なものだけ
2. **利用者に説明する** - それぞれのスコープが必要な理由
3. **ハンドル拒否されたスコープ** - グレースフルフォールバック

## 参考資料

- **スコープ参照**: https://developers.zoom.us/docs/integrations/oauth-scopes/

---

<details>
<summary>原文を開く</summary>

````text
# OAuth Scopes

OAuth scopes define what your app can access.

## Overview

Scopes are permissions requested during OAuth authorization. Request only the scopes you need.

## IMPORTANT: Scope Types

**Different OAuth types have different scopes available:**

| OAuth Type | Scope Suffix | Access Level | Example |
|------------|--------------|--------------|---------|
| **User OAuth** | (none) | Current user's data only | `meeting:read` |
| **Admin OAuth** | `:admin` | All users in account | `meeting:read:admin` |
| **Server-to-Server (S2S)** | `:admin` | All users in account (no user consent) | `meeting:read:admin` |

### Key Differences

- **User scopes** (`meeting:read`): Access only the authenticated user's data
- **Admin scopes** (`meeting:read:admin`): Access data for ALL users in the account
- **S2S OAuth**: Uses admin-level scopes but doesn't require user login - intended for backend integrations

### Choosing the Right Scope Type

| Use Case | OAuth Type | Scope Example |
|----------|------------|---------------|
| User manages their own meetings | User OAuth | `meeting:write` |
| Admin dashboard for all users | Admin OAuth | `meeting:read:admin` |
| Backend automation (no user login) | Server-to-Server | `meeting:write:admin` |
| Bot that creates meetings for users | Server-to-Server | `meeting:write:admin` |

## Common Scopes

### Meetings

| User Scope | Admin Scope | Description |
|------------|-------------|-------------|
| `meeting:read` | `meeting:read:admin` | View meeting details |
| `meeting:write` | `meeting:write:admin` | Create, update, delete meetings |
| `meeting:master` | `meeting:master:admin` | Full meeting access |

### Users

| User Scope | Admin Scope | Description |
|------------|-------------|-------------|
| `user:read` | `user:read:admin` | View user profile |
| `user:write` | `user:write:admin` | Update user settings |
| `user:master` | `user:master:admin` | Full user access |

### Recordings

| User Scope | Admin Scope | Description |
|------------|-------------|-------------|
| `recording:read` | `recording:read:admin` | View/download recordings |
| `recording:write` | `recording:write:admin` | Delete recordings |
| `recording:master` | `recording:master:admin` | Full recording access |

### Webinars

| User Scope | Admin Scope | Description |
|------------|-------------|-------------|
| `webinar:read` | `webinar:read:admin` | View webinar details |
| `webinar:write` | `webinar:write:admin` | Create, update webinars |
| `webinar:master` | `webinar:master:admin` | Full webinar access |

### Reports

| User Scope | Admin Scope | Description |
|------------|-------------|-------------|
| `report:read` | `report:read:admin` | View reports and analytics |
| `report:master` | `report:master:admin` | Full report access |

## Scope Patterns

| Pattern | Meaning |
|---------|---------|
| `resource:read` | Read-only access (current user) |
| `resource:write` | Read and write access (current user) |
| `resource:master` | Full access including delete (current user) |
| `resource:read:admin` | Read-only access (all account users) |
| `resource:write:admin` | Read and write access (all account users) |
| `resource:master:admin` | Full access including delete (all account users) |

## Best Practices

1. **Request minimum scopes** - Only what you need
2. **Explain to users** - Why you need each scope
3. **Handle denied scopes** - Graceful fallback

## Resources

- **Scopes reference**: https://developers.zoom.us/docs/integrations/oauth-scopes/
````

</details>
