# アプリの種類

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/references/app-types.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/references/app-types.md`

# アプリの種類

統合に適したZoomアプリタイプを選択します。

## 概要

Zoomマーケットプレイスには3つのアプリタイプがあります。

| アプリの種類 | ユースケース |
|----------|----------|
| **一般的なアプリ** | 柔軟 - 表面、埋め込み、OAuth、webhooks の設定 |
| **サーバー・ツー・サーバー OAuth** | バックエンドの自動化、ユーザ権限なし |
| **Webhook のみ** | 受信イベントのみ、APIアクセスなし |

## 一般的なアプリ

モジュラーアプリタイプ。必要なものを選択します。

### OAuth 型(選択)

| 種類 | スコープ | 認可 |
|------|--------|---------------|
| **アドミン** | 管理者スコープ( `*:admin` ) | アカウントまたは特定のユーザーを紐づける |
| **ユーザー** | ユーザースコープ | 自分だけのサービス(セルフサービス) |

### 表面(製品コンテキスト)

アプリは、これらのZoom製品と相互作用することができます。

- 会議
- ウェビナー
- ルーム
- 電話
- チームチャット
- コンタクトセンター
- ホワイトボード
- バーチャルエージェント
- イベント情報
- 電子メール
- ワークフロー

### 埋め込む(SDK)

アプリのZoom機能を埋め込む:

| 埋め込む | 説明 |
|-------|-------------|
| **会議SDK** | Zoom会議を埋め込む |
| **コンタクトセンターSDK** | コンタクトセンター |
| **携帯電話SDK** | 電話機能の埋め込み |

### 交通アクセス

アクセスタブで設定します。

- **秘密トークン** - Webhook通知の確認
- **イベントの購読** - Webhooks(ウェブホック)
- **WebSockets** - リアルタイムイベント接続

### スコープ

アプリが呼び出すことができる API メソッドを定義します。スコープは以下です。
- 特定のリソースに制限される
- アプリの投稿中にZoomでレビュー

### 一般的なアプリの特徴

一般的なアプリには、以下が含まれます。
- **Zoomアプリ** - Zoomクライアント内で実行するアプリ

## サーバー・ツー・サーバー OAuth

ユーザ権限なしで自動化をバックエンドします。

- ユーザのやり取りは必要ありません。
- アカウントのデータをアクセス
- webhooks と zoom-websockets を含めることができます。
- 最適な:自動化、レポート、統合

## Webhook のみ

イベント通知のみ。

- イベントを受信し、API 呼び出しは行いません
- OAuthトークンは必要ありません
- 最適な:イベントログ、外部ワークフローのトリガー

イベントだけが必要な場合は、これを使用してください。 それ以外の場合は、WebhooksをGeneral AppまたはS2Sに追加します。

## 意思決定ガイド

| おすすめ | アプリの種類 |
|------|----------|
| アカウントのコール API (バックエンド) | サーバー・ツー・サーバー OAuth |
| ユーザの代わりに API を呼び出す | 一般アプリ(管理者またはユーザー OAuth) |
| Zoom会議を埋め込む | 一般的なアプリ+会議SDKが組み込まれています |
| コンタクトセンター | 一般的なアプリ+コンタクトセンターSDKを埋め込む |
| 埋め込む電話 | 一般的なアプリ+電話SDKが組み込まれています |
| クライアントアプリの構築 | 一般的なアプリ + Zoomアプリ |
| イベントのみの受け取り | Webhook のみ |
| イベントを受け取る + API を呼び出す | 一般アプリまたはS2S(Webhooks) |

## 参考資料

- **アプリの種類 docs**: https://developers.zoom.us/docs/integrations/
- **マーケットプレイス**: https://marketplace.zoom.us/

---

<details>
<summary>原文を開く</summary>

````text
# App Types

Choose the right Zoom app type for your integration.

## Overview

Zoom Marketplace has 3 app types:

| App Type | Use Case |
|----------|----------|
| **General App** | Flexible - configure surfaces, embeds, OAuth, webhooks |
| **Server-to-Server OAuth** | Backend automation, no user authorization |
| **Webhook Only** | Receive events only, no API access |

## General App

The modular app type. Pick what you need:

### OAuth Type (choose one)

| Type | Scopes | Authorization |
|------|--------|---------------|
| **Admin** | Admin scopes (`*:admin`) | Entire account OR specific users |
| **User** | User scopes | Only themselves (self-service) |

### Surfaces (product contexts)

Your app can interact with these Zoom products:

- Meetings
- Webinars
- Rooms
- Phone
- Team Chat
- Contact Center
- Whiteboard
- Virtual Agent
- Events
- Mail
- Workflows

### Embeds (SDKs)

Embed Zoom functionality in your app:

| Embed | Description |
|-------|-------------|
| **Meeting SDK** | Embed Zoom meetings |
| **Contact Center SDK** | Embed Contact Center |
| **Phone SDK** | Embed Phone functionality |

### Access

Configure in the Access tab:

- **Secret Token** - Verify webhook notifications
- **Event Subscription** - Webhooks
- **WebSockets** - Real-time event connections

### Scopes

Define which API methods the app can call. Scopes are:
- Restricted to specific resources
- Reviewed by Zoom during app submission

### Features in General App

General App can also include:
- **Zoom Apps** - Apps that run inside Zoom client

## Server-to-Server OAuth

Backend automation without user authorization.

- No user interaction required
- Access your account's data
- Can include webhooks and zoom-websockets
- Best for: automation, reporting, integrations

## Webhook Only

Event notifications only.

- Receive events, no API calls
- No OAuth tokens needed
- Best for: event logging, triggering external workflows

Use this when you ONLY need events. Otherwise, add webhooks to General App or S2S.

## Decision Guide

| Need | App Type |
|------|----------|
| Call APIs for your account (backend) | Server-to-Server OAuth |
| Call APIs on behalf of users | General App (Admin or User OAuth) |
| Embed Zoom meetings | General App + Meeting SDK embed |
| Embed Contact Center | General App + Contact Center SDK embed |
| Embed Phone | General App + Phone SDK embed |
| Build in-client app | General App + Zoom Apps |
| Receive events only | Webhook Only |
| Receive events + call APIs | General App or S2S (with webhooks) |

## Resources

- **App types docs**: https://developers.zoom.us/docs/integrations/
- **Marketplace**: https://marketplace.zoom.us/
````

</details>
