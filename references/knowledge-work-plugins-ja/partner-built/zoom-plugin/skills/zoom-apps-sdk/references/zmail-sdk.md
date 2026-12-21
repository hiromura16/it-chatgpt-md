# Zoomメールの統合

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/references/zmail-sdk.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/references/zmail-sdk.md`

# Zoomメールの統合

REST API と Zoom Apps SDK を使って、メールプラグインのZoom Mail と連携します。

## 概要

**重要** : スタンドアローン「ZMail JS SDK」はありません。Zoomメール統合では、以下の機能を使用します。
1. **ZoomメールREST API** - サーバー側のメール操作
2. **ZoomアプリSDK** - Zoomクライアント内で実行するメールプラグインの構築

## 前提条件

- Zoomワークプレース プロ、標準プロ、ビジネス、またはエンタープライズアカウント
- Zoomメールを有効にしました(プロアカウントはデフォルトでそれを持っています。 ビジネス/エンタープライズを有効にする必要があります)
- OAuth アプリとメールスコープ

## ZoomメールREST API

### ベースURL

``````text
https://api.zoom.us/v2/emails
``````

### 主エンドポイント

| メソッド | エンドポイント | 説明 |
|--------|----------|-------------|
| POST | `/emails/mailboxes/{email}/messages/send` | メッセージを送信する |
| POST | `/emails/mailboxes/{email}/messages` | メールボックスにメッセージを作成/追加 |
| POST | `/emails/mailboxes/{email}/drafts` | 草案の作成 |
| POST | `/emails/mailboxes/{email}/labels` | ラベルを作成する |
| GET | `/emails/mailboxes/me/profile` | メールボックスプロファイルの取得 |

### メール例の送信

電子メールはRFC 2822のフォーマット、base64で符号化されなければなりません:

``````text
// RFC 2822 準拠メッセージを生成する
function generateEmailMessage(from, to, subject, body) {
  const message = `From: ${from}\nTo: ${to}\nSubject: ${subject}\n\n${body}`;
  return btoa(message);  // Base64 エンコード
}

// API でメールを送る
async function sendEmail(mailbox, toEmail, subject, body) {
  const encodedMessage = generateEmailMessage(mailbox, toEmail, subject, body);
  
  const response = await fetch(
    `https://api.zoom.us/v2/emails/mailboxes/${mailbox}/messages/send`,
    {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${accessToken}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        raw: encodedMessage
      })
    }
  );
  
  return response.json();
}

// 使い方
await sendEmail(
  'sender@company.zmail.com',
  'recipient@example.com',
  'Meeting Follow-up',
  'Thank you for attending today\'s meeting.'
);
``````

### ドラフトの作成

``````text
async function createDraft(mailbox, to, subject, body) {
  const encodedMessage = generateEmailMessage(mailbox, to, subject, body);
  
  await fetch(
    `https://api.zoom.us/v2/emails/mailboxes/${mailbox}/drafts`,
    {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${accessToken}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        raw: encodedMessage
      })
    }
  );
}
``````

### メールボックスプロファイルの取得

``````text
const profile = await fetch(
  'https://api.zoom.us/v2/emails/mailboxes/me/profile',
  {
    headers: { 'Authorization': `Bearer ${accessToken}` }
  }
).then(r => r.json());

console.log('Email:', profile.email);
``````

## ZoomアプリSDK - メールプラグイン

Zoom Apps SDK を使用して、Zoom Mail タブ内で実行するアプリを作成できます。

### インストール

``````text
npm install @zoom/appssdk
``````

または CDN を経由して:
``````text
<script src="https://appssdk.zoom.us/sdk.js"></script>
``````

### メールコンテキストの初期化

``````text
// 重要: "let zoomSdk" を宣言しないでください - 再宣言エラーを引き起こします
// SDK は、window.zoomSdk をグローバルに定義します。
let sdk = window.zoomSdk;

async function init() {
  try {
    const configResponse = await sdk.config({
      popout: true,
      capabilities: ['insertContentToMailActiveEditor'],
      version: '0.16'
    });
    
    console.log('Running in context:', configResponse.runningContext);
    // Zoomメールで実行すると「mailTab」が
  } catch (error) {
    console.error('Not running inside Zoom client:', error);
  }
}
``````

### メールエディタにコンテンツをインサートする

アクティブなメールのコンポーザーに HTML コンテンツを入力:

``````text
// コンテンツをメールエディタに入力(Tiptap HTML specs に準拠する)
await sdk.insertContentToMailActiveEditor({
  html: '<p>This content will be inserted into the email body.</p>'
});
``````

### メールプラグイン ケースを使用する

| ユースケース | 説明 |
|----------|-------------|
| **メールテンプレート** | 事前ビルドされたメールテンプレートをインサート |
| **署名マネージャー** | 動的メール署名 |
| **会議リンク** | 自動インサートZoom会議リンク |
| **CRMの統合** | 電子メールへの連絡先情報を引き出す |
| **翻訳:** | 電子メールコンテンツの翻訳 |

## 認証

### Server-to-Server OAuth (REST API 用)

``````text
async function getAccessToken() {
  const response = await fetch('https://zoom.us/oauth/token', {
    method: 'POST',
    headers: {
      'Authorization': 'Basic ' + btoa(`${clientId}:${clientSecret}`),
      'Content-Type': 'application/x-www-form-urlencoded'
    },
    body: 'grant_type=client_credentials'
  });
  
  const data = await response.json();
  return data.access_token;  // 1時間有効
}
``````

## 必要なスコープ

| 範囲 | 説明 |
|-------|-------------|
| `mail:read` | メールボックスのデータを読む |
| `mail:write` | 電子メールを送信し、草案を作成 |
| `mail:read:admin` | 管理者アクセス |
| `mail:write:admin` | 管理者の書き込みアクセス |

## 制限事項

| 制限事項 | 補足 |
|------------|-------|
| 口座の要件 | Zoomワークプレイス Pro + Zoomメール |
| メール形式 | 必須 RFC 2822準拠、ベース64エンコード |
| プラグインのコンテキスト | ZoomアプリSDKメール機能がメールタブでのみ機能 |
| エディタでHTML | ティップ仕様に準拠しなければならない |

## 参考資料

- **Zoomメール API ドキュメント**: https://developers.zoom.us/docs/api/rest/zoom-mail/
- **Zoomメールの概要**: https://developers.zoom.us/docs/mail/
- **ZoomアプリSDK**: https://github.com/zoom/appssdk
- **NPMパッケージ**: https://www.npmjs.com/package/@zoom/appssdk
- **サンプル実装**: https://github.com/Wrightlab1/ZoomMailAPI

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Mail Integration

Integrate with Zoom Mail via REST API and Zoom Apps SDK for mail plugins.

## Overview

**Important**: There is no standalone "ZMail JS SDK". Zoom Mail integration uses:
1. **Zoom Mail REST API** - Server-side email operations
2. **Zoom Apps SDK** - Build mail plugins that run inside Zoom client

## Prerequisites

- Zoom Workplace Pro, Standard Pro, Business, or Enterprise account
- Zoom Mail enabled (Pro accounts have it by default; Business/Enterprise must enable)
- OAuth app with mail scopes

## Zoom Mail REST API

### Base URL

```
https://api.zoom.us/v2/emails
```

### Key Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/emails/mailboxes/{email}/messages/send` | Send a message |
| POST | `/emails/mailboxes/{email}/messages` | Create/add message to mailbox |
| POST | `/emails/mailboxes/{email}/drafts` | Create draft |
| POST | `/emails/mailboxes/{email}/labels` | Create label |
| GET | `/emails/mailboxes/me/profile` | Get mailbox profile |

### Send Email Example

Emails must be in RFC 2822 format, base64 encoded:

```javascript
// Generate RFC 2822 compliant message
function generateEmailMessage(from, to, subject, body) {
  const message = `From: ${from}\nTo: ${to}\nSubject: ${subject}\n\n${body}`;
  return btoa(message);  // Base64 encode
}

// Send email via API
async function sendEmail(mailbox, toEmail, subject, body) {
  const encodedMessage = generateEmailMessage(mailbox, toEmail, subject, body);
  
  const response = await fetch(
    `https://api.zoom.us/v2/emails/mailboxes/${mailbox}/messages/send`,
    {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${accessToken}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        raw: encodedMessage
      })
    }
  );
  
  return response.json();
}

// Usage
await sendEmail(
  'sender@company.zmail.com',
  'recipient@example.com',
  'Meeting Follow-up',
  'Thank you for attending today\'s meeting.'
);
```

### Create Draft

```javascript
async function createDraft(mailbox, to, subject, body) {
  const encodedMessage = generateEmailMessage(mailbox, to, subject, body);
  
  await fetch(
    `https://api.zoom.us/v2/emails/mailboxes/${mailbox}/drafts`,
    {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${accessToken}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        raw: encodedMessage
      })
    }
  );
}
```

### Get Mailbox Profile

```javascript
const profile = await fetch(
  'https://api.zoom.us/v2/emails/mailboxes/me/profile',
  {
    headers: { 'Authorization': `Bearer ${accessToken}` }
  }
).then(r => r.json());

console.log('Email:', profile.email);
```

## Zoom Apps SDK - Mail Plugins

Build apps that run inside Zoom Mail tab using Zoom Apps SDK.

### Installation

```bash
npm install @zoom/appssdk
```

Or via CDN:
```html
<script src="https://appssdk.zoom.us/sdk.js"></script>
```

### Initialize for Mail Context

```javascript
// IMPORTANT: Do NOT declare "let zoomSdk" - causes redeclaration error
// The SDK defines window.zoomSdk globally
let sdk = window.zoomSdk;

async function init() {
  try {
    const configResponse = await sdk.config({
      popout: true,
      capabilities: ['insertContentToMailActiveEditor'],
      version: '0.16'
    });
    
    console.log('Running in context:', configResponse.runningContext);
    // Will be "mailTab" when running in Zoom Mail
  } catch (error) {
    console.error('Not running inside Zoom client:', error);
  }
}
```

### Insert Content to Mail Editor

Insert HTML content into the active mail composer:

```javascript
// Insert content into mail editor (must comply with Tiptap HTML specs)
await sdk.insertContentToMailActiveEditor({
  html: '<p>This content will be inserted into the email body.</p>'
});
```

### Mail Plugin Use Cases

| Use Case | Description |
|----------|-------------|
| **Email Templates** | Insert pre-built email templates |
| **Signature Manager** | Dynamic email signatures |
| **Meeting Links** | Auto-insert Zoom meeting links |
| **CRM Integration** | Pull contact info into emails |
| **Translation** | Translate email content |

## Authentication

### Server-to-Server OAuth (for REST API)

```javascript
async function getAccessToken() {
  const response = await fetch('https://zoom.us/oauth/token', {
    method: 'POST',
    headers: {
      'Authorization': 'Basic ' + btoa(`${clientId}:${clientSecret}`),
      'Content-Type': 'application/x-www-form-urlencoded'
    },
    body: 'grant_type=client_credentials'
  });
  
  const data = await response.json();
  return data.access_token;  // Valid for 1 hour
}
```

## Required Scopes

| Scope | Description |
|-------|-------------|
| `mail:read` | Read mailbox data |
| `mail:write` | Send emails, create drafts |
| `mail:read:admin` | Admin read access |
| `mail:write:admin` | Admin write access |

## Limitations

| Limitation | Notes |
|------------|-------|
| Account requirement | Zoom Workplace Pro+ with Zoom Mail |
| Email format | Must be RFC 2822 compliant, base64 encoded |
| Plugin context | Zoom Apps SDK mail features only work in Mail tab |
| HTML in editor | Must comply with Tiptap specifications |

## Resources

- **Zoom Mail API Docs**: https://developers.zoom.us/docs/api/rest/zoom-mail/
- **Zoom Mail Overview**: https://developers.zoom.us/docs/mail/
- **Zoom Apps SDK**: https://github.com/zoom/appssdk
- **NPM Package**: https://www.npmjs.com/package/@zoom/appssdk
- **Sample Implementation**: https://github.com/Wrightlab1/ZoomMailAPI
````

</details>
