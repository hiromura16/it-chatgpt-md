# リベット建築とライフサイクル

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rivet-sdk/concepts/architecture-and-lifecycle.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rivet-sdk/concepts/architecture-and-lifecycle.md`

# リベット建築とライフサイクル

## リベットが提供するもの

リベットは、複数のモジュールクライアントに3つの懸念をラップします。
- Auth/token のオーケストレーション
- Webhook受信機+イベントディスパッチ
- REST API エンドポイントラッパー

## 建築モデル

``````text
+--------------------+        +------------------------------+
| Zoomマーケットプレイス |        | あなたのリベットアプリ |
| App Config(アプリコンフィグ) |        | (Node.js/TypeScript) の |
+----------+---------+        +---------------+--------------+
           |                                  |
           | OAuth インストール/トークン交換 |
           |--------------------------------->|
           |                                  |
           | Webhooks(POST /Zoom/アヴェッツ) |
           |--------------------------------->|
           |                                  v
           |                        +------------------------+
           |                        | リベットモジュールクライアント |
           |                        | - ChatbotClient        |
           |                        | - TeamChatClient       |
           |                        | - 会議*クライアント |
           |                        | - ユーザ名*クライアント |
           |                        | - 携帯電話*クライアント |
           |                        | - VideoSdkClient       |
           |                        +-----+------------+-----+
           |                              |            |
           | | +--> webイベントコンシューマー
           |                              |
           | +--> エンドポイント。* (REST ラッパー)
           |                                           |
           |                                           v
           |                                  +------------------+
           +-----> | ZoomAPI |
                                              +------------------+
``````

## ライフサイクルワークフロー

1. モジュールの選択:
- 例: `ChatbotClient` + `TeamChatClient` ボット + チャンネルの検索.
- 例:管理者の自動化のために `UsersS2SAuthClient` + `MeetingsS2SAuthClient`

2. モジュールでauthモデルを選ぶ:
- チャットボット:クライアント認証
- チームChat/Meetings/Phone/Accounts/Users : ユーザーOAuthまたはS2S OAuth
- ビデオSDK:ビデオSDK APIのJWT auth

3. クライアントオプションの設定:
- 必須: `clientId` , `clientSecret`
- 多くの場合、必要: `webhooksSecretToken`
- 条件: `accountId` , `installerOptions` , `receiver` , `port` , `tokenStore`

4. リスナーを登録する:
- ジェネリック: `webEventConsumer.event("event_name", handler)`
- 利用可能なショートカット: `onSlashCommand` , `onButtonClick` , `onChannelMessagePosted`

5. サーバの起動:
- `await client.start()` サーバハンドラ/アドレスを返す
- マルチモジュールアプリの場合、ユニークなポートを割り当てる

6. ワイヤー市場サブスクリプション:
- エンドポイント URL は各モジュールの受信機ポートをターゲットにする必要があります
- エンドポイントパスには、 `/zoom/events`

7. プロセス API + イベント:
- API 呼び出しを経由して `client.endpoints.*`
- コールバックハンドラによるイベント主導のアクション

8. 操作し、改善して下さい:
- 安定した再起動のための永続的な OAuth トークン/状態
- 変更ログ+ TypeDocワークフローを使用して、バージョンアップのワークフローをアップグレードします。

## なぜマルチクライアントポート戦略のマター

サンプルパターンでは、各モジュールは独自の受信機ポートを実行します。複数のモジュールが誤って1つのポートを共有している場合は、Webhookルーティングと検証の動作は、非有害な方法で破ることができます。

---

<details>
<summary>原文を開く</summary>

````text
# Rivet Architecture and Lifecycle

## What Rivet Provides

Rivet wraps three concerns into one module client:
- Auth/token orchestration
- Webhook receiver + event dispatch
- Typed REST API endpoint wrappers

## Architecture Model

```text
+--------------------+        +------------------------------+
| Zoom Marketplace   |        | Your Rivet App               |
| App Config         |        | (Node.js/TypeScript)         |
+----------+---------+        +---------------+--------------+
           |                                  |
           | OAuth install / token exchange   |
           |--------------------------------->|
           |                                  |
           | Webhooks (POST /zoom/events)     |
           |--------------------------------->|
           |                                  v
           |                        +------------------------+
           |                        | Rivet Module Clients   |
           |                        | - ChatbotClient        |
           |                        | - TeamChatClient       |
           |                        | - Meetings*Client      |
           |                        | - Users*Client         |
           |                        | - Phone*Client         |
           |                        | - VideoSdkClient       |
           |                        +-----+------------+-----+
           |                              |            |
           |                              |            +--> webEventConsumer
           |                              |
           |                              +--> endpoints.* (REST wrappers)
           |                                           |
           |                                           v
           |                                  +------------------+
           +--------------------------------> | Zoom APIs        |
                                              +------------------+
```

## Lifecycle Workflow

1. Select module(s):
- Example: `ChatbotClient` + `TeamChatClient` for bot + channel lookup.
- Example: `UsersS2SAuthClient` + `MeetingsS2SAuthClient` for admin automation.

2. Pick auth model by module:
- Chatbot: Client Credentials
- Team Chat/Meetings/Phone/Accounts/Users: User OAuth or S2S OAuth
- Video SDK: JWT auth for Video SDK API

3. Configure client options:
- Required: `clientId`, `clientSecret`
- Often required: `webhooksSecretToken`
- Conditional: `accountId`, `installerOptions`, `receiver`, `port`, `tokenStore`

4. Register listeners:
- Generic: `webEventConsumer.event("event_name", handler)`
- Shortcuts where available: `onSlashCommand`, `onButtonClick`, `onChannelMessagePosted`

5. Start server(s):
- `await client.start()` returns server handler/address
- For multi-module apps, assign unique ports

6. Wire Marketplace subscriptions:
- Endpoint URL must target each module's receiver port
- Endpoint path should include `/zoom/events`

7. Process API + events:
- API calls via `client.endpoints.*`
- Event-driven actions via callback handlers

8. Operate and upgrade:
- Persist OAuth tokens/state for stable restarts
- Use changelog + TypeDoc workflow for version upgrades

## Why Multi-Client Port Strategy Matters

In sample patterns, each module runs its own receiver port. If multiple modules share one port by mistake, webhook routing and verification behavior can break in non-obvious ways.
````

</details>
