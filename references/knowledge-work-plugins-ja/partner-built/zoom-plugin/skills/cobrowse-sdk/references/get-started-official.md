# 共同利用SDK - 開始

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/cobrowse-sdk/references/get-started-official.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/cobrowse-sdk/references/get-started-official.md`

# 共同利用SDK - 開始

当ウェブサイトで共同閲覧を設定

## 概要

顧客開始セッションのコブラウスSDKを統合することで、ガイドを歩く。

## 前提条件

1. SDK Zoomアカウントでユニバーサルクレジット
2. SDKキーとシークレット
3. JWT生成用トークンサーバ

## ステップ1:SDK認証情報を入手

1. Zoomワークプレイスで、**アドバンスト**→**ZoomCPaaS**→**管理する**に移動します
2. クリック **アプリのビルド**
3. ロケート **SDKキー** と **SDK シークレット**

## ステップ2:トークンサーバーを設定する

SDK の秘密を保護するために、JWTs サーバー側を生成します。

``````text
const jwt = require('jsonwebtoken');

function generateCobrowseToken(userId, userName, roleType) {
  const iat = Math.floor(Date.now() / 1000);
  const exp = iat + 3600; // 1時間
  
  const payload = {
    user_id: userId,
    app_key: SDK_KEY,
    role_type: roleType,  // 1 = 顧客、2 = 代理店
    user_name: userName,
    iat: iat,
    exp: exp
  };
  
  return jwt.sign(payload, SDK_SECRET, { algorithm: 'HS256' });
}
``````

## ステップ3:顧客SDKを統合する

ウェブサイトに追加:

``````text
<script src="https://cobrowse.zoom.us/sdk.js"></script>

<script>
async function startCobrowse() {
  // サーバからトークンを取得する
  const token = await fetch('/api/cobrowse-token').then(r => r.json());
  
  const cobrowse = new ZoomCobrowse({
    sdkKey: 'YOUR_SDK_KEY',
    token: token.jwt
  });
  
  const session = await cobrowse.startSession();
  
  // 顧客へのPINを表示して下さい
  alert(`Your session PIN: ${session.pin}`);
}
</script>

<button onclick="startCobrowse()">Start Support Session</button>
``````

## ステップ4:エージェントビューを設定する

iframe でエージェントが参加:

``````text
<iframe
  src="https://cobrowse.zoom.us/agent?pin={PIN}"
  allow="camera; microphone"
></iframe>
``````

## 次の手順

- 構成 [プライバシーのマスキング](features.md)
- セットアップ [注釈](features.md)
- 導入事例 [自分のPINを持参](features.md)

## 参考資料

- **書込み書箱**: https://developers.zoom.us/docs/cobrowse-sdk/get-started/

---

<details>
<summary>原文を開く</summary>

````text
# Cobrowse SDK - Get Started

Set up collaborative browsing on your website.

## Overview

This guide walks through integrating the Cobrowse SDK for customer-initiated sessions.

## Prerequisites

1. SDK Universal Credit on your Zoom account
2. SDK Key and Secret
3. Token server for JWT generation

## Step 1: Get SDK Credentials

1. In Zoom Workplace, go to **Advanced** → **Zoom CPaaS** → **Manage**
2. Click **Build App**
3. Locate **SDK Key** and **SDK Secret**

## Step 2: Set Up Token Server

Generate JWTs server-side to protect your SDK Secret.

```javascript
const jwt = require('jsonwebtoken');

function generateCobrowseToken(userId, userName, roleType) {
  const iat = Math.floor(Date.now() / 1000);
  const exp = iat + 3600; // 1 hour
  
  const payload = {
    user_id: userId,
    app_key: SDK_KEY,
    role_type: roleType,  // 1 = customer, 2 = agent
    user_name: userName,
    iat: iat,
    exp: exp
  };
  
  return jwt.sign(payload, SDK_SECRET, { algorithm: 'HS256' });
}
```

## Step 3: Integrate Customer SDK

Add to your website:

```html
<script src="https://cobrowse.zoom.us/sdk.js"></script>

<script>
async function startCobrowse() {
  // Get token from your server
  const token = await fetch('/api/cobrowse-token').then(r => r.json());
  
  const cobrowse = new ZoomCobrowse({
    sdkKey: 'YOUR_SDK_KEY',
    token: token.jwt
  });
  
  const session = await cobrowse.startSession();
  
  // Display PIN to customer
  alert(`Your session PIN: ${session.pin}`);
}
</script>

<button onclick="startCobrowse()">Start Support Session</button>
```

## Step 4: Set Up Agent View

Agents join via iframe:

```html
<iframe
  src="https://cobrowse.zoom.us/agent?pin={PIN}"
  allow="camera; microphone"
></iframe>
```

## Next Steps

- Configure [privacy masking](features.md#masking)
- Set up [annotations](features.md#annotations)
- Implement [Bring Your Own PIN](features.md#byop)

## Resources

- **Cobrowse docs**: https://developers.zoom.us/docs/cobrowse-sdk/get-started/
````

</details>
