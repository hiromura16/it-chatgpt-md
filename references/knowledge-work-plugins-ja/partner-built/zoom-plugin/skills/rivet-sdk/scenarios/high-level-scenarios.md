# リベットハイレベルシナリオ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rivet-sdk/scenarios/high-level-scenarios.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rivet-sdk/scenarios/high-level-scenarios.md`

# リベットハイレベルシナリオ

## 1) チームチャットスタンドアップは、チャネルインテリジェンスでボット

- モジュール: `ChatbotClient` + `TeamChatClient`
- Auth: クライアント認証 (chatbot) + チームチャット API のユーザー OAuth または S2S
- 流れ:
1. Slashコマンドはチャットボットのwebhookを入力します。
2. チームチャットエンドポイント経由でチャネルとメンバーリストをボットで問い合わせます。
3. 投稿/更新をボットで編集するインタラクティブなメッセージカード。
- リスク:
- スコープをマイコン化することでエンドポイントの失敗を引き起こします。
- マーケットプレースイベントのサブスクリプションでポートが間違っているとコールバックがなくなります。

## 2) ISVの管理者オートメーション サービス

- モジュール: `UsersS2SAuthClient` , `MeetingsS2SAuthClient` , オプションで `AccountsS2SAuthClient`
- Auth: S2S OAuth の
- 流れ:
1. バックエンドは、内部リクエストを受信して、Zoomリソースを作成/更新します。
2. リベットエンドポイントは、REST 呼び出しをラップします。
3. Webhooks は補完状態を確認します。
- リスク:
- `accountId` を欠くか、S2S の認証情報を失います。
- 画面全体でイベントやAPIスキーマの不一致

## 3)ビデオSDK APIの操作とワークフローの記録

- モジュール: `VideoSdkClient`
- Auth: ビデオSDK JWT
- 流れ:
1. Create/list/manage セッション
2. recording/BYOS/report エンドポイントの管理
3. Webhooks のセッション/録画に反応します。
- リスク:
- クレデンシャル型(OAuth クライアントとビデオ SDK キー/シークレット)が間違っています。
- アップグレード後に録画とBYOSエンドポイントフィールドの変更を無視します。

## 4) AWS Lambda イベント受信機の展開

- モジュール:製品固有のクライアント + `AwsLambdaReceiver`
- 流れ:
1. クライアントを即時に `receiver: new AwsLambdaReceiver(...)` .
2. ハンドラを`await client.start()`に委任するランバダハンドラーをエクスポートします。
3. ローカルパシティーで API Gateway/serverless-offline を利用します。
- リスク:
- 未サポートの受信機フローでユーザー OAuth の期待。
- ラムダ環境を横断したシークレットトークンの不一致。

## 5) 多テナントでき事のルーター

- モジュール: 外部トークン/ステート店と1つ以上
- 流れ:
1. 受信する webhook.
2. テナントとトークンのコンテキストを解決します。
3. ルートされた API アクションを実行します。
4. 永続監査と再試行状態。
- リスク:
- メモリートークンストアのみ(再開時に失われたトークン)。
- 取得されたWebhookイベントの出欠可能性

---

<details>
<summary>原文を開く</summary>

````text
# Rivet High-Level Scenarios

## 1) Team Chat Standup Bot with Channel Intelligence

- Modules: `ChatbotClient` + `TeamChatClient`
- Auth: Client Credentials (chatbot) + User OAuth or S2S for Team Chat APIs
- Flow:
1. Slash command enters chatbot webhook.
2. Bot queries channel and member lists via Team Chat endpoints.
3. Bot posts/updates interactive message cards.
- Risks:
- Misaligned scopes cause endpoint failures.
- Wrong port in Marketplace event subscription prevents callbacks.

## 2) ISV Admin Automation Service

- Modules: `UsersS2SAuthClient`, `MeetingsS2SAuthClient`, optionally `AccountsS2SAuthClient`
- Auth: S2S OAuth
- Flow:
1. Backend receives internal request to create/update Zoom resources.
2. Rivet endpoints wrap REST calls.
3. Webhooks confirm completion state.
- Risks:
- Missing `accountId` or stale S2S credentials.
- Event and API schema mismatch across versions.

## 3) Video SDK API Operations and Recording Workflow

- Module: `VideoSdkClient`
- Auth: Video SDK JWT
- Flow:
1. Create/list/manage sessions.
2. Manage recording/BYOS/report endpoints.
3. React to session/recording webhooks.
- Risks:
- Wrong credential type (OAuth client vs Video SDK key/secret).
- Ignoring recording and BYOS endpoint field changes after upgrades.

## 4) AWS Lambda Event Receiver Deployment

- Module: product-specific client + `AwsLambdaReceiver`
- Flow:
1. Instantiate client with `receiver: new AwsLambdaReceiver(...)`.
2. Export Lambda handler that delegates to `await client.start()` handler.
3. Use API Gateway/serverless-offline for local parity.
- Risks:
- User OAuth expectations with unsupported receiver flow.
- Secret token mismatch across Lambda environments.

## 5) Multi-Tenant Event Router

- Modules: one or more, with external token/state stores
- Flow:
1. Receive webhook.
2. Resolve tenant and token context.
3. Execute routed API action.
4. Persist audit and retry state.
- Risks:
- In-memory token store only (tokens lost on restart).
- Missing idempotency for retried webhook events.
````

</details>
